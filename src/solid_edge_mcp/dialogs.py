"""Dialog boxes of the Solid Edge process, seen through the Win32 window list (no COM: usable while a COM call is
blocked).

A box Solid Edge opens during a COM call blocks that call until someone answers it, even with DisplayAlerts off
(a refused synchronous edit, an overwrite question). DialogGuard watches for boxes that appear during a call:
* inside a write operation (model_ops.quiet, or an explicit ``with DialogGuard(app)``) it clicks OK on boxes whose
  only button is OK and keeps their text, so the operation fails with Solid Edge's own message;
* every other new box (a question, or any box during a read) is left alone and reported by `waiting`, so the COM
  worker can tell the caller what Solid Edge is waiting for instead of hanging.
Boxes that were open before the call (the user's own) are never touched.
"""
from __future__ import annotations

import threading
import time

import win32con
import win32gui
import win32process

DIALOG_CLASS = "#32770"
_local = threading.local()


def process_id(hwnd) -> int | None:
    try:
        return win32process.GetWindowThreadProcessId(int(hwnd))[1] or None
    except Exception:  # noqa: BLE001
        return None


def boxes(pid: int | None) -> list[int]:
    """Visible dialog boxes of a process (window handles)."""
    out: list[int] = []
    if not pid:
        return out

    def cb(h, _):
        try:
            if (win32gui.IsWindowVisible(h) and win32gui.GetClassName(h) == DIALOG_CLASS
                    and win32process.GetWindowThreadProcessId(h)[1] == pid):
                out.append(h)
        except Exception:  # noqa: BLE001  (windows come and go)
            pass
        return True
    try:
        win32gui.EnumWindows(cb, None)
    except Exception:  # noqa: BLE001
        pass
    return out


def children(h) -> list[tuple[int, str, str]]:
    """(handle, class, text) of a window's child controls."""
    out = []

    def cb(c, _):
        try:
            out.append((c, win32gui.GetClassName(c), win32gui.GetWindowText(c)))
        except Exception:  # noqa: BLE001
            pass
        return True
    try:
        win32gui.EnumChildWindows(h, cb, None)
    except Exception:  # noqa: BLE001
        pass
    return out


def _label(t: str) -> str:
    return t.replace("&", "").strip()


def describe(h) -> dict:
    """A box's title, message text and buttons; "progress" for a progress window (not waiting for an answer)."""
    kids = children(h)
    try:
        title = win32gui.GetWindowText(h)
    except Exception:  # noqa: BLE001
        title = ""
    return {"handle": h, "title": title,
            "text": " ".join(t.strip() for _, cls, t in kids if cls == "Static" and t.strip()),
            "buttons": [(c, _label(t)) for c, cls, t in kids if cls == "Button" and _label(t)],
            "progress": any(cls == "msctls_progress32" for _, cls, _t in kids),
            "task_dialog": any(cls == "DirectUIHWND" for _, cls, _t in kids)}


def as_text(box: dict) -> str:
    head = f"{box['title']}: {box['text']}" if box["title"] and box["text"] else box["text"] or box["title"]
    buttons = " ".join(f"[{t}]" for _, t in box["buttons"])
    return f"{head or '(no text)'} {buttons}".strip()


def open_boxes(pid: int | None) -> list[str]:
    """Readable descriptions of every dialog box the process shows now."""
    return [as_text(describe(h)) for h in boxes(pid)]


class DialogGuard:
    """Watch the Solid Edge process for dialog boxes that appear while the guard is entered.

    Guards nest on a thread: the outermost one owns the watcher thread, inner ones (model_ops.quiet, explicit
    guards around an edit) only switch on acknowledging and read the messages collected while they were entered.
    ``DialogGuard(app)`` acknowledges; ``DialogGuard(pid=..., acknowledge=False)`` only watches (the COM worker
    wraps every call in one). A message belongs to whoever reports it: raise_if_refused takes it out of the
    outermost guard, whose owner reports what is left."""

    def __init__(self, app=None, poll: float = 0.2, pid: int | None = None, acknowledge: bool = True):
        self._outer: DialogGuard | None = getattr(_local, "guard", None)
        if self._outer is not None:
            self.pid = self._outer.pid
        elif pid is not None:
            self.pid = pid
        else:
            try:
                self.pid = process_id(app.hWnd)
            except Exception:  # noqa: BLE001
                self.pid = None
        self.poll, self.acknowledge = poll, acknowledge
        self._entries: list[list[str]] = []  # one [text] per acknowledged box (a list: compared by identity)
        self._root: DialogGuard = self._outer or self
        self._start = 0
        self._mine: list[list[str]] | None = None  # an inner guard's entries, fixed when it exits
        self._ack = 0
        self._waiting: dict[int, tuple[float, str]] = {}
        self._stop = threading.Event()
        self._before: set[int] = set()
        self._thread = None

    # ------------------------------------------------------------ watcher thread (outermost guard only)
    def _run(self):
        handled: set[int] = set()
        while not self._stop.wait(self.poll):  # the first look comes after one poll: short calls see no windows
            now = time.monotonic()
            seen = set()
            for h in boxes(self.pid):
                if h in self._before or h in handled:
                    continue
                seen.add(h)
                box = describe(h)
                if self._ack > 0 and len(box["buttons"]) == 1 and box["buttons"][0][1].lower() == "ok":
                    handled.add(h)
                    self._waiting.pop(h, None)
                    self._entries.append([as_text({**box, "buttons": []})])
                    try:
                        win32gui.PostMessage(box["buttons"][0][0], win32con.BM_CLICK, 0, 0)
                    except Exception:  # noqa: BLE001
                        pass
                elif not box["progress"] and (box["buttons"] or box["task_dialog"]) and h not in self._waiting:
                    self._waiting[h] = (now, as_text(box))
            for h in [h for h in self._waiting if h not in seen]:
                del self._waiting[h]

    def __enter__(self):
        if self._outer is not None:
            self._start = len(self._outer._entries)
            if self.acknowledge:
                self._outer._ack += 1
            return self
        _local.guard = self
        if self.acknowledge:
            self._ack += 1
        if self.pid:
            self._before = set(boxes(self.pid))
            self._thread = threading.Thread(target=self._run, name="se-dialog-guard", daemon=True)
            self._thread.start()
        return self

    def __exit__(self, *exc):
        if self._outer is not None:
            if self.acknowledge:
                self._outer._ack -= 1
            self._mine = self._outer._entries[self._start:]
            self._outer = None
            return False
        _local.guard = None
        self._stop.set()
        if self._thread is not None:
            self._thread.join(2)
        return False

    # ------------------------------------------------------------ results
    def _own(self) -> list[list[str]]:
        if self._root is self:
            return self._entries
        return self._mine if self._mine is not None else self._root._entries[self._start:]

    @property
    def messages(self) -> list[str]:
        """Texts of the boxes acknowledged while this guard was entered (and not reported by an inner guard)."""
        return [e[0] for e in self._own()]

    def waiting(self, min_age: float = 0.0) -> list[str]:
        """New boxes that need an answer and have been open for at least min_age seconds."""
        now = time.monotonic()
        return [text for since, text in list(self._waiting.values()) if now - since >= min_age]

    def raise_if_refused(self, what: str):
        mine = list(self._own())
        if mine:
            self._root._entries[:] = [e for e in self._root._entries if not any(e is m for m in mine)]
            raise ValueError(f"Solid Edge refused {what}: {' | '.join(e[0] for e in mine)}")
