"""Single STA thread that owns the Solid Edge COM connection.

Solid Edge is an out-of-process STA COM server; the proxy obtained on one thread must only be used on that
thread. MCP tool handlers run on arbitrary threads, so every COM operation is submitted to this worker as a
callable ``fn(app)`` and executed in order.
"""
from __future__ import annotations

import concurrent.futures
import logging
import queue
import threading
from typing import Any, Callable, TypeVar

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


class ComWorker:
    def __init__(self, call_timeout_s: float = 300.0):
        self.call_timeout_s = call_timeout_s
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
                try:
                    app = self._connect() if needs_app else None
                    fut.set_result(fn(app))
                except BaseException as e:  # noqa: BLE001 - forwarded to caller
                    if _hresult(e) in HR_DISCONNECTED:
                        self._app = None
                    fut.set_exception(e)
                finally:
                    pythoncom.PumpWaitingMessages()
        finally:
            self._app = None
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
                self._app = None
        try:
            unk = pythoncom.GetActiveObject(PROGID)
            self._app = win32com.client.dynamic.Dispatch(unk.QueryInterface(pythoncom.IID_IDispatch))
        except pythoncom.com_error as e:
            if not start_if_needed:
                raise SolidEdgeNotRunning(
                    "Solid Edge is not running. Start it, or call se_connect with start=true."
                ) from e
            self._app = win32com.client.dynamic.Dispatch(PROGID)
            self._app.Visible = True
        return self._app

    # ------------------------------------------------------------------ public API
    def call(self, fn: Callable[[Any], T], *, needs_app: bool = True, timeout: float | None = None) -> T:
        """Run ``fn(app)`` on the COM thread and return its result (re-raising its exception)."""
        self.start()
        fut: concurrent.futures.Future = concurrent.futures.Future()
        self._q.put((fn, fut, needs_app))
        return fut.result(timeout or self.call_timeout_s)

    def connect(self, start_if_needed: bool = False):
        """Connect (optionally launching Solid Edge) and return basic info."""
        def _do(_):
            app = self._connect(start_if_needed)
            return {"version": app.Version, "visible": bool(app.Visible)}
        return self.call(_do, needs_app=False)


def _hresult(e: BaseException) -> int | None:
    args = getattr(e, "args", ())
    if args and isinstance(args[0], int):
        return args[0]
    return getattr(e, "hresult", None)


_worker: ComWorker | None = None


def get_worker() -> ComWorker:
    global _worker
    if _worker is None:
        _worker = ComWorker()
    return _worker
