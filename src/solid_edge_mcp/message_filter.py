"""A minimal OLE IMessageFilter implemented with ctypes.

Solid Edge rejects incoming COM calls while it is busy (recomputing, modal dialog, user mid-command) with
RPC_E_CALL_REJECTED / RPC_E_SERVERCALL_RETRYLATER. Registering a message filter on the calling STA thread makes
COM retry those calls transparently (see docs/sdk-2022/guide/OleMessageFilterUsage.md). pywin32 does not wrap
IMessageFilter, so the vtable is built by hand here.
"""
from __future__ import annotations

import ctypes
from ctypes import wintypes

_ole32 = ctypes.OleDLL("ole32")

S_OK = 0
E_NOINTERFACE = 0x80004002 - (1 << 32)
SERVERCALL_ISHANDLED = 0
SERVERCALL_REJECTED = 1
SERVERCALL_RETRYLATER = 2
PENDINGMSG_WAITDEFPROCESS = 2
CANCEL_CALL = 0xFFFFFFFF


class GUID(ctypes.Structure):
    _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD), ("Data3", wintypes.WORD),
                ("Data4", ctypes.c_ubyte * 8)]

    @classmethod
    def parse(cls, s: str) -> "GUID":
        g = cls()
        _ole32.CLSIDFromString(ctypes.c_wchar_p(s), ctypes.byref(g))
        return g

    def __eq__(self, other):  # noqa: D105
        return bytes(self) == bytes(other)


IID_IUnknown = GUID.parse("{00000000-0000-0000-C000-000000000046}")
IID_IMessageFilter = GUID.parse("{00000016-0000-0000-C000-000000000046}")

_QI = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.POINTER(GUID), ctypes.POINTER(ctypes.c_void_p))
_ADDREF = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)
_HANDLE_IN = ctypes.WINFUNCTYPE(wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD,
                                ctypes.c_void_p)
_RETRY = ctypes.WINFUNCTYPE(wintypes.DWORD, ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD)
_PENDING = ctypes.WINFUNCTYPE(wintypes.DWORD, ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD)


class _Vtbl(ctypes.Structure):
    _fields_ = [("QueryInterface", _QI), ("AddRef", _ADDREF), ("Release", _ADDREF),
                ("HandleInComingCall", _HANDLE_IN), ("RetryRejectedCall", _RETRY), ("MessagePending", _PENDING)]


class _Obj(ctypes.Structure):
    _fields_ = [("lpVtbl", ctypes.POINTER(_Vtbl))]


class MessageFilter:
    """Retries calls Solid Edge rejects as busy, for up to ``timeout_ms`` per call."""

    def __init__(self, timeout_ms: int = 120_000, retry_delay_ms: int = 100):
        self.timeout_ms = timeout_ms
        self.retry_delay_ms = retry_delay_ms
        self.rejections = 0

        def query_interface(this, riid, ppv):
            if riid.contents == IID_IUnknown or riid.contents == IID_IMessageFilter:
                ppv[0] = this
                return S_OK
            ppv[0] = None
            return E_NOINTERFACE

        def add_ref(this):  # lifetime is managed by Python; keep a constant count
            return 1

        def handle_incoming(this, call_type, htask, tick, info):
            return SERVERCALL_ISHANDLED

        def retry_rejected(this, htask, tick_count, reject_type):
            self.rejections += 1
            if reject_type == SERVERCALL_RETRYLATER and tick_count < self.timeout_ms:
                return self.retry_delay_ms
            return CANCEL_CALL

        def message_pending(this, htask, tick, pending_type):
            return PENDINGMSG_WAITDEFPROCESS

        # keep every ctypes callback alive for the lifetime of this object
        self._vtbl = _Vtbl(_QI(query_interface), _ADDREF(add_ref), _ADDREF(add_ref),
                           _HANDLE_IN(handle_incoming), _RETRY(retry_rejected), _PENDING(message_pending))
        self._obj = _Obj(ctypes.pointer(self._vtbl))
        self._previous = ctypes.c_void_p()
        self.registered = False

    def register(self) -> None:
        """Register on the current thread (must be an STA thread after CoInitialize)."""
        _ole32.CoRegisterMessageFilter(ctypes.byref(self._obj), ctypes.byref(self._previous))
        self.registered = True

    def revoke(self) -> None:
        if self.registered:
            _ole32.CoRegisterMessageFilter(None, ctypes.byref(ctypes.c_void_p()))
            self.registered = False
