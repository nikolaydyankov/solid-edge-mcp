"""Single STA thread that owns the Solid Edge COM connection.

Solid Edge is an out-of-process STA COM server; the proxy obtained on one thread must only be used on that
thread. MCP tool handlers run on arbitrary threads, so every COM operation is submitted to this worker as a
callable ``fn(app)`` and executed in order.

A COM call can block for as long as Solid Edge shows a dialog box (even with DisplayAlerts off), and nothing can
interrupt it. The worker therefore watches every call (dialogs.DialogGuard): the caller gets a SolidEdgeBusy error
naming the dialog once it has been open for ``dialog_after_s``, or when ``call_timeout_s`` runs out. Until the
blocked call returns, new calls fail at once with the same explanation instead of queueing up behind it, and calls
that were still queued are cancelled, so nothing runs later behind the caller's back.
"""
from __future__ import annotations

import concurrent.futures
import logging
import os
import queue
import threading
import time
from typing import Any, Callable, TypeVar

from solid_edge_mcp import dialogs

log = logging.getLogger(__name__)
T = TypeVar("T")

PROGID = "SolidEdge.Application"

# HRESULTs that mean the proxy is dead (Solid Edge closed or crashed) or not running.
HR_DISCONNECTED = {
    -2147023174,  # RPC_S_SERVER_UNAVAILABLE
    -2147417848,  # RPC_E_DISCONNECTED
    -2147023170,  # RPC_S_CALL_FAILED
}
HR_NOT_RUNNING = {-2147221021}  # MK_E_UNAVAILABLE from GetActiveObject


class SolidEdgeNotRunning(RuntimeError):
    pass


class SolidEdgeBusy(RuntimeError):
    """Solid Edge did not answer: it waits for a dialog box, or is still working on an earlier call."""


class _Running:
    """The call the COM thread is working on."""
    __slots__ = ("fut", "started", "guard")

    def __init__(self, fut):
        self.fut, self.started, self.guard = fut, time.monotonic(), None


def _with_messages(result, messages: list[str]):
    """Add the texts of message boxes Solid Edge showed during a call (and nobody reported) to its result."""
    target = result[-1] if isinstance(result, tuple) and result else result
    if messages and isinstance(target, dict):
        target.setdefault("solid_edge_messages", list(messages))
    return result


class ComWorker:
    def __init__(self, call_timeout_s: float = 300.0, dialog_after_s: float = 20.0, poll_s: float = 0.25):
        self.call_timeout_s = call_timeout_s
        self.dialog_after_s = dialog_after_s  # report a dialog that blocks a call after this long; 0 = never
        self.poll_s = poll_s
        self._pid: int | None = None  # the Solid Edge process (to find its dialog boxes without COM)
        self._current: _Running | None = None
        self._abandoned: _Running | None = None  # a blocked call whose caller gave up
        self._q: "queue.Queue[tuple[Callable[[Any], Any], concurrent.futures.Future, bool] | None]" = queue.Queue()
        self._thread: threading.Thread | None = None
        self._app = None
        self._lock = threading.Lock()
        self.message_filter = None

    # ------------------------------------------------------------------ lifecycle
    def start(self) -> None:
        with self._lock:
            if self._thread and self._thread.is_alive():
                return
            ready = threading.Event()
            self._thread = threading.Thread(target=self._run, args=(ready,), name="solid-edge-com", daemon=True)
            self._thread.start()
            ready.wait(10)

    def stop(self) -> None:
        if self._thread and self._thread.is_alive():
            self._q.put(None)
            self._thread.join(5)

    def _run(self, ready: threading.Event) -> None:
        import pythoncom

        from solid_edge_mcp.message_filter import MessageFilter

        pythoncom.CoInitialize()  # STA
        try:
            try:
                self.message_filter = MessageFilter()
                self.message_filter.register()
            except Exception:  # pragma: no cover - never fatal
                log.exception("could not register IMessageFilter; busy calls will fail instead of retrying")
            ready.set()
            while True:
                item = self._q.get()
                if item is None:
                    break
                fn, fut, needs_app = item
                if not fut.set_running_or_notify_cancel():
                    continue
                run = self._current = _Running(fut)
                try:
                    app = self._connect() if needs_app else None
                    if app is not None and self._pid:
                        # watch only: write operations switch on acknowledging (model_ops.quiet)
                        with dialogs.DialogGuard(pid=self._pid, acknowledge=False) as guard:
                            run.guard = guard
                            result = fn(app)
                        result = _with_messages(result, guard.messages)
                    else:
                        result = fn(app)
                    fut.set_result(result)
                except BaseException as e:  # noqa: BLE001 - forwarded to caller
                    if _hresult(e) in HR_DISCONNECTED:
                        self._app = self._pid = None
                    if run.guard is not None and run.guard.messages:
                        e.solid_edge_messages = list(run.guard.messages)
                    fut.set_exception(e)
                finally:
                    self._current = None
                    pythoncom.PumpWaitingMessages()
        finally:
            self._app = self._pid = None
            if self.message_filter:
                self.message_filter.revoke()
            pythoncom.CoUninitialize()

    # ------------------------------------------------------------------ connection (worker thread only)
    def _connect(self, start_if_needed: bool = False):
        import pythoncom
        import win32com.client.dynamic

        # Always late-bound: if a makepy (gen_py) cache exists for a Solid Edge type library, the plain
        # win32com.client.GetActiveObject/Dispatch would return early-bound wrappers whose out-parameter handling
        # differs (e.g. Occurrence.GetMatrix then demands an argument). Objects returned by a dynamic dispatch stay
        # dynamic, so forcing it on the Application is enough.
        if self._app is not None:
            try:
                self._app.Version  # cheap liveness probe
                return self._app
            except pythoncom.com_error:
                self._app = self._pid = None
        try:
            unk = pythoncom.GetActiveObject(PROGID)
            self._app = win32com.client.dynamic.Dispatch(unk.QueryInterface(pythoncom.IID_IDispatch))
        except pythoncom.com_error as e:
            if not start_if_needed:
                raise SolidEdgeNotRunning(
                    "Solid Edge is not running. Start it, or call se_status with start=true."
                ) from e
            self._app = win32com.client.dynamic.Dispatch(PROGID)
            self._app.Visible = True
        try:
            self._pid = dialogs.process_id(self._app.hWnd)
        except Exception:  # noqa: BLE001 - only costs the dialog report
            self._pid = None
        return self._app

    # ------------------------------------------------------------------ public API
    def call(self, fn: Callable[[Any], T], *, needs_app: bool = True, timeout: float | None = None) -> T:
        """Run ``fn(app)`` on the COM thread and return its result (re-raising its exception).

        Raises SolidEdgeBusy when Solid Edge doesn't answer: a dialog box has blocked the running call for
        ``dialog_after_s``, the timeout ran out, or an earlier call is still blocked."""
        self.start()
        limit = timeout or self.call_timeout_s
        stuck = self._abandoned
        if stuck is not None:
            if not stuck.fut.done():
                raise SolidEdgeBusy(self._busy_text(stuck, None, started=False))
            self._abandoned = None
        fut: concurrent.futures.Future = concurrent.futures.Future()
        self._q.put((fn, fut, needs_app))
        deadline = time.monotonic() + limit
        while True:
            if concurrent.futures.wait([fut], timeout=self.poll_s)[0]:
                return fut.result()
            run = self._current
            waiting = (run.guard.waiting(self.dialog_after_s)
                       if run is not None and run.guard is not None and self.dialog_after_s else [])
            if not waiting and time.monotonic() < deadline:
                continue
            if fut.cancel():  # still queued behind another call: it will never run
                raise SolidEdgeBusy(self._busy_text(run, waiting, started=False))
            if fut.done():
                return fut.result()
            if run is not None and run.fut is fut:
                self._abandoned = run
            raise SolidEdgeBusy(self._busy_text(run, waiting, started=True, limit=None if waiting else limit))

    def _busy_text(self, run: _Running | None, waiting: list[str] | None, started: bool,
                   limit: float | None = None) -> str:
        """What Solid Edge is waiting for, for the caller of a call that can't finish (or start)."""
        age = f"{time.monotonic() - run.started:.0f} s" if run is not None else "a while"
        if started:
            head = (f"Solid Edge did not finish this call within {limit:g} s." if limit is not None
                    else f"Solid Edge has been waiting for an answer for {age}.")
            tail = ("The call is still running in Solid Edge and completes once Solid Edge continues; until then "
                    "every tool call fails with this message. Check the result afterwards (se_status, "
                    "se_document_info) before repeating the call.")
        else:
            head = f"Solid Edge is still busy with an earlier call (running for {age}); this call was not started."
            tail = "Retry once Solid Edge continues."
        if not waiting:
            waiting = dialogs.open_boxes(self._pid)
        if waiting:
            what = "It shows a dialog box that needs an answer in Solid Edge: " + " | ".join(waiting) + "."
        else:
            what = "It shows no dialog box, so it may still be computing (or a window without buttons is open)."
        return f"{head} {what} {tail}"

    def connect(self, start_if_needed: bool = False):
        """Connect (optionally launching Solid Edge) and return basic info."""
        def _do(_):
            app = self._connect(start_if_needed)
            return {"version": app.Version, "visible": bool(app.Visible)}
        return self.call(_do, needs_app=False)


def error_text(e: BaseException) -> str:
    """Readable message for the model: pywin32 com_error tuples become 'COM error 0x...: text: detail', ValueErrors
    (the operations' own explanations) and the worker's errors are passed on as written. Texts of message boxes
    Solid Edge showed during the call are appended."""
    args = getattr(e, "args", ())
    if isinstance(e, (SolidEdgeNotRunning, SolidEdgeBusy)):
        text = str(e)
    elif len(args) >= 3 and isinstance(args[0], int):
        hr, what, excep = args[0], args[1], args[2]
        detail = f": {excep[2]}" if isinstance(excep, tuple) and len(excep) > 2 and excep[2] else ""
        text = f"COM error {hr & 0xFFFFFFFF:#010x} {what}{detail}"
    else:
        text = f"{type(e).__name__}: {e}" if str(e) else type(e).__name__
    said = getattr(e, "solid_edge_messages", None)
    return f"{text} (Solid Edge said: {' | '.join(said)})" if said else text


def _hresult(e: BaseException) -> int | None:
    args = getattr(e, "args", ())
    if args and isinstance(args[0], int):
        return args[0]
    return getattr(e, "hresult", None)


_worker: ComWorker | None = None


def _env_seconds(name: str, default: float) -> float:
    try:
        return max(0.0, float(os.environ[name]))
    except (KeyError, ValueError):
        return default


def get_worker() -> ComWorker:
    """The process-wide worker. SE_MCP_CALL_TIMEOUT (seconds, default 300) limits one call; SE_MCP_DIALOG_TIMEOUT
    (default 20, 0 = off) is how long a dialog box may block a call before the caller is told about it."""
    global _worker
    if _worker is None:
        _worker = ComWorker(_env_seconds("SE_MCP_CALL_TIMEOUT", 300.0) or 300.0,
                            _env_seconds("SE_MCP_DIALOG_TIMEOUT", 20.0))
    return _worker
