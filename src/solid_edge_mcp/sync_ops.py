"""Synchronous modelling: the part's modelling mode, 3D (PMI) dimensions and direct face edits (move, rotate,
change radius, delete). All functions run on the COM worker thread and take the Application as first argument.

Verified live on Solid Edge 2026 (see docs/guides/03-recipes-python.md):
* PartDocument.ModelingMode: 1 synchronous, 2 ordered; new features follow the current mode, and a part can hold
  both kinds. The feature tools (extrude, cut, revolve via the *Sync calls, holes via Holes.AddSync, rounds,
  chamfers, patterns, draft, rib, loft, sweep, shell, helix) build synchronous features in a synchronous part.
* Sketch dimensions turn into 3D PMI dimensions when the feature consumes the sketch (PartDocument.PMI_ByModelState
  -> PMI.Dimensions). Named ones keep their names (plate_width); unnamed ones are renamed (Linear_3,
  Circle_Diameter_1). They come out unlocked (StatusOfDimension seDimStatusDriven 4): setting their value or the
  variable then does nothing. Locking (Constraint = True, status driving 3) makes the value drive the faces;
  SetPMIEditDirection(1 origin / 2 measure / 3 symmetric) picks the side that moves. Position dimensions to base
  planes are seNonDrivablePMI (6) and can't drive anything. PMI.Dimensions.Add* returns None and adds nothing, so
  new 3D dimensions can't be made through the API.
* Model.SyncLinearMove(n, faces, connected 0, precedence 1, None, start xyz, direction xyz, None, distance, False,
  False) moves faces; SyncRotate(n, faces, 0, 1, None, axis start xyz, None, axis end xyz, angle rad, False, False)
  rotates them. SyncRadiate needs all 8 arguments (by-ref out arrays), so it goes through a raw Invoke.
* DeleteFaces.Add(face or Body.CreateCollection(1, n, faces)) removes the faces and heals the body, but raises
  E_NOINTERFACE afterwards; the result is checked on the geometry instead. FaceMoves / FaceOffsets / DeleteHoles
  had no effect.
* A sync edit Solid Edge can't make (e.g. SyncRadiate on a hole feature's face: "The requested modification cannot
  be made. Change the Design Intent settings...") shows a modal message box despite DisplayAlerts = False, and the
  COM call waits until someone clicks OK. DialogGuard clicks OK on such new OK-only boxes of the Solid Edge
  process and the edit fails with their text.
"""
from __future__ import annotations

import math
import threading
import time

import pythoncom
import win32con
import win32gui
import win32process
from win32com.client import VARIANT

from solid_edge_mcp import api_docs
from solid_edge_mcp.inspect_ops import UNIT_ANGLE, UNIT_DISTANCE, fmt, items, safe
from solid_edge_mcp.model_ops import _part, _scale, body_summary, quiet

SYNC, ORDERED = 1, 2
MODES = {"synchronous": SYNC, "ordered": ORDERED}
DRIVING, DRIVEN, NON_DRIVABLE = 3, 4, 6
STATUS = {1: "detached", 2: "error", 3: "driving (locked)", 4: "driven (unlocked)", 5: "one end detached",
          6: "not drivable"}
EDIT_DIR = {"origin": 1, "measure": 2, "symmetric": 3}
CONNECTED = {"extend": 0, "tip": 1, "lift": 2}
E_NOINTERFACE = -2147467262


# ---------------------------------------------------------------- modal message boxes
def _boxes(pid: int) -> list[int]:
    out = []

    def cb(h, _):
        try:
            if (win32gui.IsWindowVisible(h) and win32gui.GetClassName(h) == "#32770"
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


def _children(h) -> list[tuple[int, str, str]]:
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


class DialogGuard:
    """While a COM call runs, click OK on message boxes that Solid Edge opens (they would block the call until the
    user answers) and keep their text. Only boxes that appear during the call and have a single OK button are
    touched; questions (Yes/No) and the user's own dialogs are left alone."""

    def __init__(self, app, poll: float = 0.2):
        try:
            self.pid = win32process.GetWindowThreadProcessId(int(app.hWnd))[1]
        except Exception:  # noqa: BLE001
            self.pid = None
        self.poll, self.messages = poll, []
        self._stop = threading.Event()
        self._before = set(_boxes(self.pid)) if self.pid else set()
        self._thread = None

    def _run(self):
        handled = set()
        while not self._stop.is_set():
            for h in _boxes(self.pid):
                if h in self._before or h in handled:
                    continue
                kids = _children(h)
                buttons = [(c, t.replace("&", "").strip().lower()) for c, cls, t in kids if cls == "Button"]
                if len(buttons) != 1 or buttons[0][1] != "ok":
                    continue
                handled.add(h)
                text = " ".join(t.strip() for _, cls, t in kids if cls == "Static" and t.strip())
                title = win32gui.GetWindowText(h)
                self.messages.append(f"{title}: {text}" if title and text else text or title)
                try:
                    win32gui.PostMessage(buttons[0][0], win32con.BM_CLICK, 0, 0)
                except Exception:  # noqa: BLE001
                    pass
            time.sleep(self.poll)

    def __enter__(self):
        if self.pid:
            self._thread = threading.Thread(target=self._run, name="se-dialog-guard", daemon=True)
            self._thread.start()
        return self

    def __exit__(self, *exc):
        self._stop.set()
        if self._thread is not None:
            self._thread.join(2)
        return False

    def raise_if_refused(self, what: str):
        if self.messages:
            raise ValueError(f"Solid Edge refused {what}: {' | '.join(self.messages)}")


# ---------------------------------------------------------------- mode
def is_sync(d) -> bool:
    return safe(d, "ModelingMode") == SYNC


def mode_name(d) -> str | None:
    return {SYNC: "synchronous", ORDERED: "ordered"}.get(safe(d, "ModelingMode"))


def feature_is_sync(f) -> bool:
    return safe(f, "ModelingModeType") == SYNC


def set_mode(app, document, mode: str | None = None) -> dict:
    d = _part(app, document)
    if mode is not None:
        if mode not in MODES:
            raise ValueError("mode must be synchronous or ordered")
        with quiet(app):
            d.ModelingMode = MODES[mode]
        if safe(d, "ModelingMode") != MODES[mode]:
            raise ValueError(f"Solid Edge kept the part in {mode_name(d)} mode")
    counts = {"synchronous": 0, "ordered": 0}
    for _, f in items(d.DesignEdgebarFeatures):
        if safe(f, "Type") == 732824896:  # reference planes
            continue
        m = safe(f, "ModelingModeType")
        if m in (SYNC, ORDERED):
            counts["synchronous" if m == SYNC else "ordered"] += 1
    return {"document": safe(d, "Name"), "modeling_mode": mode_name(d), "features": counts,
            "note": "new features are built in this mode; synchronous features are edited with se_sync_edit "
                    "(3D dimensions, face moves), ordered ones with se_features"}


def require_sync(d, what: str):
    if not is_sync(d):
        raise ValueError(f"{what} needs the part in synchronous mode (it is {mode_name(d)}); switch with "
                         "se_features action 'mode', mode 'synchronous'")


# ---------------------------------------------------------------- 3D dimensions
def pmi(d):
    p = d.PMI_ByModelState()
    return p[0] if isinstance(p, tuple) else p


def _dims(d) -> list:
    try:
        return [x for _, x in items(pmi(d).Dimensions)]
    except Exception:  # noqa: BLE001
        return []


def _dim_name(x) -> str | None:
    return safe(x, "VariableTableName") or safe(x, "DisplayName")


def _is_angle(x) -> bool:
    t = api_docs.enum_name("DimTypeConstants", safe(x, "DimensionType")) or ""
    return "angle" in t.lower() or "angular" in t.lower()


def dim_info(d, i: int, x, units: str = "mm") -> dict:
    s = _scale(units)
    v = safe(x, "Value")
    st = safe(x, "StatusOfDimension")
    out = {"index": i, "name": _dim_name(x), "status": STATUS.get(st, st), "locked": bool(safe(x, "Constraint")),
           "drivable": st not in (NON_DRIVABLE, 1, 2)}
    if v is not None:
        if _is_angle(x):
            out["value_deg"] = round(math.degrees(v), 6)
            out["display"] = fmt(d, UNIT_ANGLE, v)
        else:
            out[f"value_{units}"] = round(v / s, 6)
            out["display"] = fmt(d, UNIT_DISTANCE, v)
    t = api_docs.enum_name("DimTypeConstants", safe(x, "DimensionType"))
    if t:
        out["type"] = t
    return out


def dim_names(d) -> set:
    return {_dim_name(x) for x in _dims(d)}


def new_dims(d, before: set, units: str = "mm") -> list[dict]:
    """3D dimensions added since `before` (a dim_names snapshot)."""
    return [dim_info(d, i, x, units) for i, x in enumerate(_dims(d), 1) if _dim_name(x) not in before]


def list_dimensions(app, document, units: str = "mm") -> dict:
    d = _part(app, document)
    dims = [dim_info(d, i, x, units) for i, x in enumerate(_dims(d), 1)]
    return {"document": safe(d, "Name"), "modeling_mode": mode_name(d), "count": len(dims), "dimensions": dims,
            "note": "set_dimension changes a drivable one (it is locked while it drives the faces); locked "
                    "dimensions hold their value when other faces move"}


def find_dim(d, name):
    dims = _dims(d)
    if isinstance(name, int) or str(name).isdigit():
        i = int(name)
        if not 1 <= i <= len(dims):
            raise ValueError(f"dimension index {i} out of range 1..{len(dims)}")
        return i, dims[i - 1]
    for i, x in enumerate(dims, 1):
        if (_dim_name(x) or "").lower() == str(name).lower():
            return i, x
    raise ValueError(f"No 3D dimension named {name!r}. Dimensions: {[_dim_name(x) for x in dims]}")


def pmi_dim(d, name: str):
    """The 3D (PMI) dimension behind a variable name, or None (ordered parts, sketch dimensions, user variables)."""
    for x in _dims(d):
        if (_dim_name(x) or "").lower() == str(name).lower():
            return x
    return None


def _check_drivable(x):
    st = safe(x, "StatusOfDimension")
    if st == NON_DRIVABLE:
        raise ValueError(f"{_dim_name(x)} can't drive the model (Solid Edge marks it not drivable, e.g. a position "
                         "measured from a base plane); move the faces with se_sync_edit action 'move' instead")
    if st in (1, 2):
        raise ValueError(f"{_dim_name(x)} is {STATUS[st]}; it can't drive the model")


def edit_locked(x, fn, lock: bool | None = None):
    """Run fn (which changes the dimension's value) with the dimension locked, then restore its lock state (or set
    it to `lock`). An unlocked synchronous dimension ignores value changes."""
    _check_drivable(x)
    was_locked = bool(safe(x, "Constraint"))
    if not was_locked:
        x.Constraint = True
    try:
        fn()
    finally:
        keep = was_locked if lock is None else lock
        if bool(safe(x, "Constraint")) != keep:
            try:
                x.Constraint = keep
            except Exception:  # noqa: BLE001
                pass


def drive_dimension(d, x, value_si: float, move: str | None = None, lock: bool | None = None):
    """Set a PMI dimension's value so that it moves the faces. Returns (old value, new value)."""
    old = x.Value

    def run():
        if move is not None:
            x.SetPMIEditDirection(EDIT_DIR[move])
        x.Value = value_si
    edit_locked(x, run, lock)
    return old, x.Value


def set_dimension(app, document, name, value: float, move: str | None = None, lock: bool | None = None,
                  units: str = "mm") -> dict:
    s = _scale(units)
    if move is not None and move not in EDIT_DIR:
        raise ValueError("move must be origin, measure or symmetric")
    d = _part(app, document)
    i, x = find_dim(d, name)
    target = math.radians(value) if _is_angle(x) else value * s
    if not _is_angle(x) and target <= 0:
        raise ValueError("value must be > 0")
    with quiet(app), DialogGuard(app) as guard:
        old, new = drive_dimension(d, x, target, move, lock)
    guard.raise_if_refused(f"changing {_dim_name(x)}")
    if abs(new - target) > 1e-9:
        raise ValueError(f"Solid Edge kept {_dim_name(x)} at {new / (1 if _is_angle(x) else s):g}: the faces it "
                         "measures may be held by other locked dimensions or by the live rules")
    return {"document": safe(d, "Name"), "dimension": dim_info(d, i, x, units),
            "old_value": round(math.degrees(old), 6) if _is_angle(x) else round(old / s, 6),
            "body": body_summary(d, units)}


# ---------------------------------------------------------------- face edits
def _faces(d, faces):
    from solid_edge_mcp.shape_ops import resolve_faces  # local: shape_ops imports model_ops

    if not faces:
        raise ValueError("faces must list at least one face (ids from se_list_faces or 'face:+x')")
    return resolve_faces(d, faces)


def _info(f):
    from solid_edge_mcp.asm_ops import _face_raw
    return _face_raw(f)


def _unit(v, what):
    if not (isinstance(v, (list, tuple)) and len(v) == 3):
        raise ValueError(f"{what} must be [x, y, z]")
    n = math.sqrt(sum(float(c) ** 2 for c in v))
    if n < 1e-12:
        raise ValueError(f"{what} has zero length")
    return [float(c) / n for c in v]


def _shape(d):
    b = body_summary(d)
    return b.get("volume_m3"), b.get("range_min_mm"), b.get("range_max_mm")


def _changed(before, after) -> bool:
    if before[0] is None or after[0] is None:
        return before != after
    if abs(before[0] - after[0]) > 1e-12:
        return True
    return any(abs(a - b) > 1e-6 for p, q in ((before[1], after[1]), (before[2], after[2])) for a, b in zip(p, q))


def _edit(app, d, label: str, fn, units: str, **extra) -> dict:
    before = _shape(d)
    with quiet(app), DialogGuard(app) as guard:
        try:
            fn()
        except Exception:
            guard.raise_if_refused(label)
            raise
    guard.raise_if_refused(label)
    if not _changed(before, _shape(d)):
        raise ValueError(f"Solid Edge made no change ({label}). The faces may be held by locked dimensions or live "
                         "rules, or the move is blocked by neighbouring geometry; try other faces, the other "
                         "direction, or connected='tip'/'lift'.")
    return {"document": safe(d, "Name"), "edit": label, **extra, "body": body_summary(d, units)}


def move_faces(app, document, faces, distance: float, direction=None, connected: str = "extend",
               units: str = "mm") -> dict:
    s = _scale(units)
    if connected not in CONNECTED:
        raise ValueError("connected must be extend, tip or lift")
    if not distance:
        raise ValueError("distance must not be 0")
    d = _part(app, document)
    require_sync(d, "Moving faces")
    flist = _faces(d, faces)
    first = _info(flist[0])
    if direction is None:
        if "_normal" not in first:
            raise ValueError("direction is required when the first face isn't planar (its normal is the default)")
        dv = _unit(first["_normal"], "normal")
    else:
        dv = _unit(direction, "direction")
    if distance < 0:
        dv, distance = [-c for c in dv], -distance
    p = first.get("_point") or first.get("_center")
    model = d.Models.Item(1)
    return _edit(app, d, f"move {len(flist)} face(s) {distance:g} {units}",
                 lambda: model.SyncLinearMove(len(flist), flist, CONNECTED[connected], 1, None, *p, *dv, None,
                                              distance * s, False, False),
                 units, direction=[round(c, 6) for c in dv])


def rotate_faces(app, document, faces, angle_deg: float, axis, connected: str = "extend",
                 units: str = "mm") -> dict:
    s = _scale(units)
    if connected not in CONNECTED:
        raise ValueError("connected must be extend, tip or lift")
    if not angle_deg:
        raise ValueError("angle_deg must not be 0")
    if not (isinstance(axis, (list, tuple)) and len(axis) == 2 and all(len(p) == 3 for p in axis)):
        raise ValueError("axis must be [[x1, y1, z1], [x2, y2, z2]] (in units), the rotation axis")
    a, b = [[float(c) * s for c in p] for p in axis]
    if math.dist(a, b) < 1e-9:
        raise ValueError("the axis points coincide")
    d = _part(app, document)
    require_sync(d, "Rotating faces")
    flist = _faces(d, faces)
    model = d.Models.Item(1)
    return _edit(app, d, f"rotate {len(flist)} face(s) {angle_deg:g} deg",
                 lambda: model.SyncRotate(len(flist), flist, CONNECTED[connected], 1, None, *a, None, *b,
                                          math.radians(angle_deg), False, False), units)


def change_radius(app, document, faces, delta: float, units: str = "mm") -> dict:
    s = _scale(units)
    if not delta:
        raise ValueError("distance (the radius change) must not be 0")
    d = _part(app, document)
    require_sync(d, "Changing a radius")
    flist = _faces(d, faces)
    for f in flist:
        g = _info(f)["geometry"]
        if g not in ("cylinder", "cone", "sphere", "torus"):
            raise ValueError(f"face {safe(f, 'ID')} is a {g}; radius changes need cylinders, cones, spheres or tori")
    model = d.Models.Item(1)
    ole = model._oleobj_
    dispid = ole.GetIDsOfNames("SyncRadiate")

    def run():
        ole.Invoke(dispid, 0, 1, True, len(flist),
                   VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, tuple(f._oleobj_ for f in flist)),
                   delta * s, True, VARIANT(pythoncom.VT_BYREF | pythoncom.VT_I4, 0),
                   VARIANT(pythoncom.VT_BYREF | pythoncom.VT_ARRAY | pythoncom.VT_R8, ()),
                   VARIANT(pythoncom.VT_BYREF | pythoncom.VT_ARRAY | pythoncom.VT_I4, ()),
                   VARIANT(pythoncom.VT_BYREF | pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, ()))
    return _edit(app, d, f"radius {'+' if delta > 0 else ''}{delta:g} {units} on {len(flist)} face(s)", run, units)


def delete_faces(app, document, faces, units: str = "mm") -> dict:
    d = _part(app, document)
    require_sync(d, "Deleting faces")
    flist = _faces(d, faces)
    model = d.Models.Item(1)
    n_before = safe(model.Body.Faces(1), "Count")

    def run():
        target = flist[0] if len(flist) == 1 else model.Body.CreateCollection(1, len(flist), flist)
        try:
            model.DeleteFaces.Add(target)
        except pythoncom.com_error as e:  # the faces go, then the call raises E_NOINTERFACE
            exc = e.args[2] if len(e.args) > 2 else None
            if not (isinstance(exc, tuple) and len(exc) > 5 and exc[5] == E_NOINTERFACE):
                raise
    out = _edit(app, d, f"delete {len(flist)} face(s)", run, units)
    out["faces"] = {"before": n_before, "after": safe(d.Models.Item(1).Body.Faces(1), "Count")}
    return out
