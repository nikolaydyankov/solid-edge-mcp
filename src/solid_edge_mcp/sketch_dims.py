"""Driving dimensions and relations for generated sketches, so a part can be changed later by editing a sketch
dimension (se_variables action "set") instead of only feature extents.

Verified live on Solid Edge 2026:
* Dimensions are added to the profile before Profile.End: Dimensions.AddLength(line) / AddCircularDiameter(circle
  or arc) / AddDistanceBetweenObjects(...), then `Constraint = True` makes them driving. Editing them later through
  Variables.Edit(name, value) recomputes the feature.
* Positions are measured from the base reference planes projected into the sketch (Profile.ProjectRefPlane gives a
  line for each base plane perpendicular to the sketch plane). AddDistanceBetweenObjects measures horizontally by
  default, even between a point and a horizontal line, so every distance gets SetOrientation(0 = horizontal,
  1 = vertical) in the profile's native axes. A distance of 0 doesn't work as a dimension (it measures some other
  keypoint), so zero positions are point-on relations instead.
* Relations2d.AddSymmetric fails against a projected reference plane. A centred rectangle gets a construction
  diagonal instead; its midpoint (keypoint index 2 of a line) is the centre that gets positioned, so width/height
  edits keep the centre.
* Keypoint indices: line start 0 / end 1 / middle 2; arc and circle centre 0.
"""
from __future__ import annotations

import math
import re

from solid_edge_mcp.inspect_ops import safe

LINE_START, LINE_END, LINE_MID = 0, 1, 2
CENTER = 0
HORIZONTAL, VERTICAL = 0, 1  # Dimension.SetOrientation
# base plane -> model axis its projected line measures (the plane's normal)
PLANE_AXIS = {"right": "x", "front": "y", "top": "z"}
NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")


def _native(o):
    return getattr(o, "obj", o)


def _kp(o, idx):
    """(native object, native keypoint index) for a possibly flipped element (see model_ops._Flipped)."""
    swap = getattr(o, "swap", None)
    return _native(o), (swap.get(idx, idx) if swap else idx)


def _ends(line):
    x1, y1 = line.GetStartPoint()
    x2, y2 = line.GetEndPoint()
    return (x1, y1), (x2, y2)


def _direction(line):
    """'h' / 'v' if the line is horizontal / vertical in the profile's native axes, else None."""
    (x1, y1), (x2, y2) = _ends(line)
    tol = 1e-9 + 1e-7 * math.hypot(x2 - x1, y2 - y1)
    if abs(y2 - y1) <= tol:
        return "h"
    if abs(x2 - x1) <= tol:
        return "v"
    return None


class _Sketch:
    def __init__(self, d, pr, fr, s: float):
        self.d, self.pr, self.s = d, pr, s
        self.map = fr.map if fr is not None else (lambda u, v: (u, v))
        self.R, self.D = pr.Relations2d, pr.Dimensions
        self.created = []  # everything added here, deleted again if the profile is invalid with it
        self.dims, self.notes = [], []
        self.refs = {}  # "v" (vertical line, measures native x) / "h" -> (line, coordinate, model axis)

    def add(self, o):
        self.created.append(o)
        return o

    def note(self, msg):
        if msg not in self.notes:
            self.notes.append(msg)

    def project_base_planes(self, resolve_plane):
        for name, axis in PLANE_AXIS.items():
            try:
                line = self.pr.ProjectRefPlane(resolve_plane(self.d, name))
            except Exception:  # noqa: BLE001 - parallel to the sketch plane
                continue
            if line is None:
                continue
            kind = _direction(line)
            if kind and kind not in self.refs:
                (x1, y1), _ = _ends(line)
                self.refs[kind] = (self.add(line), x1 if kind == "v" else y1, axis)
            else:
                try:
                    line.Delete()
                except Exception:  # noqa: BLE001
                    pass

    def orient(self, lines):
        """Horizontal / vertical relations for lines that are (in the profile's native axes)."""
        for ln in lines:
            o = _native(ln)
            kind = _direction(o)
            try:
                if kind == "h":
                    self.add(self.R.AddHorizontal(o))
                elif kind == "v":
                    self.add(self.R.AddVertical(o))
            except Exception:  # noqa: BLE001 - already implied by other relations
                pass
        return [_direction(_native(ln)) for ln in lines]

    def dim(self, create, expected: float, shape: int, measures: str, name: str | None, orientation=None):
        """Create a dimension, check it measures `expected` (meters), make it driving and name it."""
        try:
            dm = create()
        except Exception as e:  # noqa: BLE001
            self.note(f"shapes[{shape}]: no {measures} dimension ({e.__class__.__name__})")
            return None
        if orientation is not None:
            dm.SetOrientation(orientation)
        if abs(safe(dm, "Value", 0.0) - expected) > 1e-7:
            try:
                dm.Delete()
            except Exception:  # noqa: BLE001
                pass
            self.note(f"shapes[{shape}]: {measures} dimension measured the wrong thing; left out")
            return None
        self.add(dm)
        dm.Constraint = True
        if name:
            var = f"{name}_{measures}"
            try:
                self.d.Variables.PutName(dm, var)
            except Exception:  # noqa: BLE001
                raise ValueError(f"Could not name the {measures} dimension of shapes[{shape}] {var!r}: the name is "
                                 "probably in use already (se_variables lists them); names must be unique per "
                                 "part.") from None
        self.dims.append({"shape": shape, "measures": measures, "variable": safe(dm, "DisplayName"),
                          "value": round(expected / self.s, 9)})
        return dm

    def position(self, obj, idx, point, shape: int, name: str | None):
        """Fix a keypoint (native coordinates `point`) relative to the projected base planes."""
        if "v" not in self.refs or "h" not in self.refs:
            try:
                self.add(self.R.AddKeypointFix(obj, idx))
                self.note(f"shapes[{shape}]: position fixed (no base planes perpendicular to this sketch to dimension "
                          "it from)")
            except Exception:  # noqa: BLE001
                pass
            return
        x, y = point
        for kind, orientation in (("v", HORIZONTAL), ("h", VERTICAL)):
            line, c, axis = self.refs[kind]
            value = abs((x if kind == "v" else y) - c)
            if value < 1e-9:
                try:
                    self.add(self.R.AddPointOn(obj, idx, line))
                except Exception:  # noqa: BLE001
                    self.note(f"shapes[{shape}]: not tied to {axis} = 0")
                continue
            on_ref = (c, y) if kind == "v" else (x, c)
            self.dim(lambda: self.D.AddDistanceBetweenObjects(obj, x, y, 0.0, True, line, *on_ref, 0.0, False),
                     value, shape, axis, name, orientation)


def constrain(d, pr, fr, records, s: float, resolve_plane) -> _Sketch:
    """Add relations and driving dimensions to a drawn profile (before Profile.End). records: from draw_shapes.
    Returns the _Sketch (dims, notes, created objects)."""
    sk = _Sketch(d, pr, fr, s)
    for rec in records:
        name = rec.get("name")
        if name is not None and not NAME_RE.match(str(name)):
            raise ValueError(f"shapes[{rec['index']}].name {name!r}: use letters, digits and _ (start with a letter)")
    sk.project_base_planes(resolve_plane)
    for rec in records:
        i, t, name = rec["index"], rec["type"], rec.get("name")
        if t == "rectangle":
            ls = rec["lines"]
            kinds = sk.orient(ls)
            if None in kinds:  # rectangle on an inclined face: keep it rectangular without fixing its angle
                for a, b in zip(ls, ls[1:]):
                    try:
                        sk.add(sk.R.AddPerpendicular(_native(a), _native(b)))
                    except Exception:  # noqa: BLE001
                        pass
            w, h = rec["size"]
            sk.dim(lambda: sk.D.AddLength(_native(ls[0])), w, i, "width", name)
            sk.dim(lambda: sk.D.AddLength(_native(ls[1])), h, i, "height", name)
            c0, c2 = (sk.map(*p) for p in (rec["corners"][0], rec["corners"][2]))
            if rec["centered"]:
                try:
                    dg = sk.add(pr.Lines2d.AddBy2Points(*c0, *c2))
                    pr.ToggleConstruction(dg)
                    sk.add(sk.R.AddKeypoint(dg, LINE_START, *_kp(ls[0], LINE_START)))
                    sk.add(sk.R.AddKeypoint(dg, LINE_END, *_kp(ls[2], LINE_START)))
                    sk.position(dg, LINE_MID, ((c0[0] + c2[0]) / 2, (c0[1] + c2[1]) / 2), i, name)
                except Exception:  # noqa: BLE001
                    sk.note(f"shapes[{i}]: centre not positioned")
            else:
                sk.position(*_kp(ls[0], LINE_START), c0, i, name)
        elif t == "circle":
            c = rec["circle"]
            sk.dim(lambda: sk.D.AddCircularDiameter(c), 2 * rec["radius"], i, "diameter", name)
            sk.position(c, CENTER, sk.map(*rec["center"]), i, name)
        elif t == "slot":
            (l1, _, _), (a_end, _, _), (l2, _, _), (a_start, _, _) = rec["elems"]
            sk.orient([l1, l2])
            for a, b in ((l1, a_end), (a_end, l2), (l2, a_start), (a_start, l1)):
                try:
                    sk.add(sk.R.AddTangent(_native(a), _native(b)))
                except Exception:  # noqa: BLE001
                    sk.note(f"shapes[{i}]: a slot tangency is missing")
            try:
                sk.add(sk.R.AddEqual(_native(a_end), _native(a_start)))
            except Exception:  # noqa: BLE001
                pass
            sk.dim(lambda: sk.D.AddCircularDiameter(_native(a_start)), rec["width"], i, "width", name)
            sk.dim(lambda: sk.D.AddLength(_native(l1)), rec["length"], i, "length", name)
            sk.position(_native(a_start), CENTER, sk.map(*rec["start"]), i, name)
        else:  # polygon, regular_polygon, path: keep axis-aligned lines aligned, no dimensions
            sk.orient(rec.get("lines", []))
            sk.note(f"shapes[{i}] ({t}): not dimensioned (only rectangles, circles and slots are)")
    return sk


def rollback(sk: _Sketch):
    for o in reversed(sk.created):
        try:
            o.Delete()
        except Exception:  # noqa: BLE001
            pass
    sk.created.clear()
    sk.dims.clear()
