"""COM worker and dialog guard test: needs no Solid Edge. Checks that a call that can't finish is reported instead
of hanging the server (timeout, fail-fast while the worker is stuck, queued calls cancelled, the dialog box named),
that the dialog guard acknowledges only new OK-only boxes inside a write operation, how message-box texts reach the
caller, the error texts, and the screenshot file checks.

It opens a few real message boxes titled "se-mcp test" in this process for a moment; they close by themselves.

    .venv\\Scripts\\python tests\\test_worker.py
"""
from __future__ import annotations

import ctypes
import os
import sys
import tempfile
import threading
import time

import win32con
import win32gui

from solid_edge_mcp import dialogs, doc_ops
from solid_edge_mcp.com_worker import ComWorker, SolidEdgeBusy, SolidEdgeNotRunning, error_text

TITLE = "se-mcp test"
PID = os.getpid()
MB_OK, MB_YESNO = 0, 4


def box(text: str, flags: int = MB_OK) -> int:
    """Show a message box of this process and wait for its answer (blocks like a Solid Edge dialog)."""
    return ctypes.windll.user32.MessageBoxW(None, text, TITLE, flags)


def find(text: str) -> dict | None:
    for h in dialogs.boxes(PID):
        b = dialogs.describe(h)
        if b["title"] == TITLE and text in b["text"]:
            return b
    return None


def wait_for(cond, seconds: float = 5.0) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if cond():
            return True
        time.sleep(0.02)
    return bool(cond())


def click(text: str, button: str) -> bool:
    b = find(text)
    for h, label in (b or {}).get("buttons", []):
        if label.lower() == button.lower():
            win32gui.PostMessage(h, win32con.BM_CLICK, 0, 0)
            return True
    return False


class FakeApp:
    DisplayAlerts = True
    hWnd = 0


class Worker(ComWorker):
    """A worker whose "Solid Edge" is this process: no COM connection, dialog boxes of this process count."""

    def _connect(self, start_if_needed: bool = False):
        self._pid = PID
        return FakeApp()


def main() -> int:
    failures = 0

    def report(ok, label, note=""):
        nonlocal failures
        failures += not ok
        print(f"[{'ok' if ok else 'FAIL'}] {label} {str(note)[:300]}")

    def busy(fn, **kw):
        """(SolidEdgeBusy text or None, seconds) of a call."""
        t = time.monotonic()
        try:
            fn(**kw)
        except SolidEdgeBusy as e:
            return str(e), time.monotonic() - t
        return None, time.monotonic() - t

    # ---- plain calls, timeout, fail-fast, recovery
    w = Worker(call_timeout_s=0.6, dialog_after_s=0.5, poll_s=0.02)
    report(w.call(lambda app: 7, needs_app=False) == 7, "a call returns its result")
    try:
        w.call(lambda app: (_ for _ in ()).throw(ValueError("boom")), needs_app=False)
        report(False, "a call re-raises its exception")
    except ValueError as e:
        report(str(e) == "boom", "a call re-raises its exception")

    gate, ran = threading.Event(), []
    text, secs = busy(lambda: w.call(lambda app: gate.wait(20), needs_app=False))
    report(text is not None and "did not finish this call within 0.6 s" in text and "still running" in text
           and 0.5 < secs < 3, "a call that doesn't return times out with an explanation", f"{secs:.2f} s: {text}")
    text, secs = busy(lambda: w.call(lambda app: ran.append(1), needs_app=False))
    report(text is not None and "earlier call" in text and "not started" in text and secs < 0.3 and not ran,
           "while the worker is stuck, the next call fails at once and is not queued", f"{secs:.2f} s: {text}")
    gate.set()
    report(wait_for(lambda: w._abandoned is not None and w._abandoned.fut.done()),
           "the blocked call finishes when it is released")
    report(w.call(lambda app: 8, needs_app=False) == 8 and w._abandoned is None, "calls work again afterwards")

    # ---- a call queued behind a long one is cancelled when its caller gives up
    gate, ran, first = threading.Event(), [], []
    t = threading.Thread(target=lambda: first.append(w.call(lambda app: gate.wait(20), needs_app=False, timeout=10)))
    t.start()
    wait_for(lambda: w._current is not None)
    text, secs = busy(lambda: w.call(lambda app: ran.append(1), needs_app=False, timeout=0.3))
    report(text is not None and "not started" in text, "a queued call times out as 'not started'", text)
    gate.set()
    t.join(5)
    report(first == [True], "the long call itself still returns its result", first)
    w.call(lambda app: None, needs_app=False)  # the queue has moved past the cancelled call
    report(not ran, "the cancelled call never runs later")

    # ---- a question box blocks the call: reported after dialog_after_s, not after the full timeout
    w = Worker(call_timeout_s=30, dialog_after_s=0.5, poll_s=0.02)
    answers = []
    text, secs = busy(lambda: w.call(lambda app: answers.append(box("Replace the file?", MB_YESNO))))
    report(text is not None and "Replace the file?" in text and "[Yes] [No]" in text and TITLE in text
           and "waiting for an answer" in text and secs < 5,
           "a question box that blocks a call is reported with its text and buttons", f"{secs:.2f} s: {text}")
    report(find("Replace the file?") is not None, "the question box is left open (it is the user's to answer)")
    text, secs = busy(lambda: w.call(lambda app: 1))
    report(text is not None and "Replace the file?" in text and "not started" in text and secs < 0.5,
           "the next call fails at once and names the box", f"{secs:.2f} s: {text}")
    report(click("Replace the file?", "No") and wait_for(lambda: answers == [7]),
           "answering the box lets the blocked call finish (No = 7)", answers)
    report(wait_for(lambda: w._current is None) and w.call(lambda app: 2) == 2, "calls work again after the answer")

    # ---- reads only watch: an OK-only box is not clicked outside a write operation
    answers = []
    text, secs = busy(lambda: w.call(lambda app: answers.append(box("Read-only notice"))))
    report(text is not None and "Read-only notice" in text and "[OK]" in text and find("Read-only notice") is not None,
           "outside a write operation an OK box is reported, not clicked", text)
    report(click("Read-only notice", "OK") and wait_for(lambda: answers == [1]) and wait_for(
        lambda: w._current is None), "closing it releases the call")

    # ---- write operations (a nested acknowledging guard, as model_ops.quiet opens) click OK boxes away
    def write(app, then=None):
        with dialogs.DialogGuard(app) as g:
            box("The requested modification cannot be made.")
            if then == "refuse":
                g.raise_if_refused("the edit")
            if then == "error":
                raise RuntimeError("edit failed")
        return {"done": True}

    t0 = time.monotonic()
    r = w.call(write)
    report(r.get("done") and r.get("solid_edge_messages") == [f"{TITLE}: The requested modification cannot be made."]
           and time.monotonic() - t0 < 3,
           "an OK box during a write is acknowledged; an unreported text is added to the result", r)
    try:
        w.call(lambda app: write(app, "refuse"))
        report(False, "raise_if_refused raises")
    except ValueError as e:
        report(error_text(e) == f"ValueError: Solid Edge refused the edit: {TITLE}: The requested modification "
                                "cannot be made.", "raise_if_refused reports the text once", error_text(e))
    try:
        w.call(lambda app: write(app, "error"))
        report(False, "an error after a box is raised")
    except RuntimeError as e:
        report(error_text(e) == f"RuntimeError: edit failed (Solid Edge said: {TITLE}: The requested modification "
                                "cannot be made.)", "another error carries the box text", error_text(e))

    # ---- a box that was open before the call is never touched; a question during a write is not clicked
    threading.Thread(target=lambda: box("The user's own box"), daemon=True).start()
    report(wait_for(lambda: find("The user's own box") is not None), "(a box is open before the call)")
    r = w.call(write)
    report(r.get("solid_edge_messages") and find("The user's own box") is not None,
           "a box that was already open is left alone", r)
    click("The user's own box", "OK")
    wait_for(lambda: find("The user's own box") is None)

    def ask(app):
        with dialogs.DialogGuard(app):
            return box("Overwrite?", MB_YESNO)
    text, secs = busy(lambda: w.call(ask))
    report(text is not None and "Overwrite?" in text and find("Overwrite?") is not None,
           "a question during a write is reported, not answered", text)
    click("Overwrite?", "No")
    report(wait_for(lambda: w._current is None) and w.call(lambda app: 3) == 3, "and the worker recovers")

    # ---- guards used without the worker: one watcher thread, inner guards share it
    with dialogs.DialogGuard(pid=PID) as outer:
        with dialogs.DialogGuard(pid=PID) as inner:
            box("standalone")
        report(inner.messages == [f"{TITLE}: standalone"] and outer.messages == inner.messages
               and inner._thread is None and outer._thread is not None, "nested guards share one watcher",
               (inner.messages, outer.messages))
        try:
            inner.raise_if_refused("x")
        except ValueError:
            pass
        report(outer.messages == [], "a reported message leaves the outer guard")
    report(dialogs.DialogGuard(pid=PID)._outer is None, "the thread's guard is cleared on exit")
    w.stop()

    # ---- error texts
    report(error_text(TimeoutError()) == "TimeoutError", "an exception without text shows its type", error_text(TimeoutError()))
    report(error_text(ValueError("bad")) == "ValueError: bad", "ValueError text")
    com = Exception(-2147352567, "Exception occurred.", (0, "Solid Edge", "No profile", None, 0, -2147467259), None)
    report(error_text(com) == "COM error 0x80020009 Exception occurred.: No profile", "COM error text", error_text(com))
    report(error_text(SolidEdgeNotRunning("not running")) == "not running" and error_text(SolidEdgeBusy("busy")) == "busy",
           "worker errors are passed on as written")

    # ---- screenshot file checks (before anything is rendered)
    folder = tempfile.mkdtemp(prefix="se_mcp_test_")
    existing = os.path.join(folder, "old.png")
    open(existing, "wb").close()
    for label, args, words in [
        ("a relative save_to is refused", ("shot.png", False), "absolute"),
        ("a save_to that is not .png is refused", (os.path.join(folder, "notes.txt"), True), ".png"),
        ("an existing file is refused without overwrite", (existing, False), "overwrite=true"),
    ]:
        try:
            doc_ops._png_target(*args)
            report(False, label)
        except ValueError as e:
            report(words in str(e), label, e)
    report(doc_ops._png_target(existing, True) == existing and doc_ops._png_target(None, False) is None
           and doc_ops._png_target(os.path.join(folder, "new.PNG"), False).endswith("new.PNG"),
           "overwrite=true, no save_to and a new .PNG path are accepted")
    os.remove(existing)
    os.rmdir(folder)

    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    sys.exit(main())
