"""Part modelling operations: sketch profiles, extrude/revolve (add or cut), rounds, chamfers, variables,
feature delete/suppress. All functions run on the COM worker thread and take the Application as first argument.

Conventions (verified live on Solid Edge 2026, see docs/guides/02-python-com-automation.md):
* Lengths are given in the caller's `units` (default mm) and converted to meters; angles in degrees.
* Sketch coordinates (u, v) are the plane's own 2D axes. Base planes: top/xy -> (X, Y), front/xz -> (X, Z),
  right/yz -> (Y, Z). The plane normal is u x v (top +Z, front -Y, right +X).
* direction "normal" extrudes along that normal (igRight), "reverse" against it (igLeft), "symmetric" splits the
  distance evenly to both sides (distance is the total).
* Sketches can also sit on planar body faces ("face:<id>" / "face:+z"); see sketch_plane. A face plane's normal
  points out of the body.
* Feature creation is atomic: if Solid Edge rejects the profile, raises, or creates the feature with a failed
  status, everything this call created (feature, profile, offset plane) is deleted again.
* In a synchronous part (PartDocument.ModelingMode 1) the same calls build synchronous features, except revolves
  (Models.AddFiniteRevolvedProtrusionSync / RevolvedProtrusions.AddFiniteSync / RevolvedCutouts.AddFiniteSync).
  The sketch dimensions become 3D dimensions when the feature consumes the sketch; unnamed ones are renamed, so
  the 3D dimensions the feature added are reported instead. A synchronous feature that leaves the body unchanged is
  treated as failed. Thin-wall extrudes crash Solid Edge in synchronous mode and are refused.
* Thin-wall extrudes (ordered): ExtrudedProtrusions.AddWithThinWall / Models.AddExtrudedProtrusionWithThinWall
  (40 arguments; ThinWall True, ThicknessSide igLeft = inside the sketched outline) on closed profiles make tubes.
  Open profiles gave inconsistent volumes and fail as a base feature, so they are not offered.
"""
from __future__ import annotations

import math
import re
from contextlib import contextmanager
from typing import Any

from solid_edge_mcp import api_docs, sketch_dims
from solid_edge_mcp.com_worker import error_text
from solid_edge_mcp.dialogs import DialogGuard
from solid_edge_mcp.inspect_ops import (PART_LIKE, UNIT_DISTANCE, UNIT_VOLUME, body_range, fmt, items,
                                        resolve_document, safe)

UNIT_SCALE = {"mm": 1e-3, "cm": 1e-2, "m": 1.0, "in": 0.0254}

# FeaturePropertyConstants
IG_LEFT, IG_RIGHT, IG_SYMMETRIC, IG_BOTH = 1, 2, 3, 6
SIDE = {"normal": IG_RIGHT, "reverse": IG_LEFT, "symmetric": IG_SYMMETRIC}
# ReferenceElementConstants
IG_REVERSE_NORMAL_SIDE, IG_NORMAL_SIDE = 1, 2
# ProfileValidationType
PROFILE_CLOSED, PROFILE_REFAXIS_REQUIRED, PROFILE_ALLOW_NESTED = 1, 16, 8192
# KeypointIndexConstants
LINE_START, LINE_END, ARC_START, ARC_END = 0, 1, 1, 2
FEATURE_OK = 1216476310  # igFeatureOK
FEATURE_FAILED = 1216476311  # igFeatureFailed
IG_NONE = 44
SYNC_MODE = 1  # ModelingModeConstants.seModelingModeSynchronous

BASE_PLANES = {"top": "top", "xy": "top", "front": "front", "xz": "front", "right": "right", "yz": "right"}
# normal of each base plane, used to find it regardless of template ordering
BASE_NORMALS = {"top": (0, 0, 1), "front": (0, -1, 0), "right": (1, 0, 0)}


# ---------------------------------------------------------------- helpers
def _scale(units: str) -> float:
    try:
        return UNIT_SCALE[units]
    except KeyError:
        raise ValueError(f"units must be one of {sorted(UNIT_SCALE)}") from None


def _part(app, document):
    d = resolve_document(app, document)
    if safe(d, "Type") not in PART_LIKE:
        raise ValueError(f"{safe(d, 'Name')} is not a part/sheet metal document")
    return d


def is_sync(d) -> bool:
    return safe(d, "ModelingMode") == SYNC_MODE


def sync_snapshot(d) -> dict | None:
    """Before a feature in a synchronous part: the 3D dimension names and the volume, to report the dimensions the
    feature adds and to notice a feature that changed nothing."""
    if not is_sync(d):
        return None
    from solid_edge_mcp.sync_ops import dim_names  # local: sync_ops imports this module
    vol = None
    if d.Models.Count:
        try:
            vol = d.Models.Item(1).Body.Volume
        except Exception:  # noqa: BLE001
            pass
    return {"dims": dim_names(d), "volume": vol}


def sync_finish(d, undo, feature, snap: dict | None, units: str) -> list | None:
    """After a feature in a synchronous part: remove it and raise if the body didn't change, else return the 3D
    dimensions it added."""
    if snap is None:
        return None
    from solid_edge_mcp.sync_ops import new_dims
    try:
        vol = d.Models.Item(1).Body.Volume
    except Exception:  # noqa: BLE001
        vol = None
    if snap["volume"] is not None and vol is not None and abs(vol - snap["volume"]) < 1e-13:
        name = safe(feature, "Name")
        undo.add(feature)
        undo.rollback()
        raise ValueError(f"Solid Edge created {name} but the body did not change, so it was removed. A cut must "
                         "intersect the body and added material must touch it.")
    return new_dims(d, snap["dims"], units)


@contextmanager
def quiet(app):
    """Suppress Solid Edge message boxes (they block automation) for the duration of a write operation:
    DisplayAlerts off, and a box Solid Edge opens anyway is acknowledged when its only button is OK. Its text goes
    to an enclosing DialogGuard (raise_if_refused), else into the tool's error or result (solid_edge_messages)."""
    prev = safe(app, "DisplayAlerts")
    try:
        if prev:
            app.DisplayAlerts = False
    except Exception:  # noqa: BLE001
        prev = None
    try:
        with DialogGuard(app):
            yield
    finally:
        if prev:
            try:
                app.DisplayAlerts = prev
            except Exception:  # noqa: BLE001
                pass


def _status_name(value) -> str | None:
    return api_docs.enum_name("FeatureStatusConstants", value) if value is not None else None


def _vec(a, b):
    return tuple(y - x for x, y in zip(a, b))


def _round(v, nd=9):
    return [round(x, nd) for x in v]


def body_summary(d, units: str = "mm") -> dict:
    """Volume and bounding box of the first model's body (re-fetched: Body proxies go stale after recompute)."""
    if d.Models.Count == 0:
        return {"has_body": False}
    s = _scale(units)
    body = d.Models.Item(1).Body
    try:
        mn, mx = body_range(body)
        vol = body.Volume
    except Exception:  # noqa: BLE001
        return {"has_body": False, "note": "model has no valid body"}
    return {"volume": fmt(d, UNIT_VOLUME, vol), f"volume_{units}3": round(vol / s ** 3, 6), "volume_m3": vol,
            f"range_min_{units}": _round([x / s for x in mn], 6), f"range_max_{units}": _round([x / s for x in mx], 6),
            "size": [fmt(d, UNIT_DISTANCE, b - a) for a, b in zip(mn, mx)]}


def _find_base_plane(d, key: str):
    want = BASE_NORMALS[key]
    for _, p in items(d.RefPlanes):
        try:
            n = p.GetNormal()
            n = n[0] if isinstance(n, tuple) and len(n) == 1 else n
            if all(abs(a - b) < 1e-9 for a, b in zip(n, want)):
                return p
        except Exception:  # noqa: BLE001
            break
    return d.RefPlanes.Item({"top": 1, "right": 2, "front": 3}[key])  # default template order


def resolve_plane(d, plane: str | int):
    if isinstance(plane, int) or (isinstance(plane, str) and plane.isdigit()):
        return d.RefPlanes.Item(int(plane))
    key = BASE_PLANES.get(str(plane).lower())
    if key:
        return _find_base_plane(d, key)
    for _, p in items(d.RefPlanes):
        if (safe(p, "Name") or "").lower() == str(plane).lower():
            return p
    if is_face_spec(plane):
        raise ValueError("a face is not a reference plane here; use it as a sketch plane (se_extrude, se_hole, ...)")
    raise ValueError(f"Unknown plane {plane!r}: use top/front/right (xy/xz/yz), face:<id> / face:+z, a reference "
                     "plane name or a 1-based RefPlanes index")


# ---------------------------------------------------------------- sketch planes on model faces
# Verified live: a RefPlane on a planar face (RefPlanes.AddParallelByDistance(face, d, igNormalSide); profiles can't
# be added on the face itself) has its normal pointing out of the body whatever the side flag, its origin
# (GetRootPoint) at the face centre, its u axis = GetReferenceDirection and v = normal x u. For faces parallel to a
# base plane the native axes are that base plane's with one possibly flipped (bottom (X, -Y), left (-Y, Z), back
# (-X, Z)); on inclined faces they are rotated arbitrarily. To keep coordinates predictable:
# * a face parallel to a base plane uses that base plane's (u, v) and origin, i.e. model coordinates: top/bottom
#   (X, Y), front/back (X, Z), left/right (Y, Z);
# * another face uses u = horizontal along the face (Z x normal), v = normal x u (up the slope), origin at the face
#   centre.
# _MappedProfile converts to the native axes. Face planes are associative (they follow the face when the model
# changes). Solid Edge deletes an unused face plane on the next recompute, and after that new planes on the same
# face come out degenerate (origin 0, normal +Z, status OK); RefPlane.Delete on an unused face plane fails, while
# deleting the profile set that uses it takes the plane along. So a face plane is created right before the feature
# that uses it, inside the same rollback, and checked before use.
FACE_DIRS = {"+x": (1, 0, 0), "-x": (-1, 0, 0), "+y": (0, 1, 0), "-y": (0, -1, 0), "+z": (0, 0, 1),
             "-z": (0, 0, -1)}
# (u, v) axes of the base planes, verified live: top (X, Y), front (X, Z), right (Y, Z); keyed by the normal's axis
BASE_AXES = {2: ((1, 0, 0), (0, 1, 0)), 1: ((1, 0, 0), (0, 0, 1)), 0: ((0, 1, 0), (0, 0, 1))}


def is_face_spec(plane) -> bool:
    return isinstance(plane, str) and plane.strip().lower().startswith("face:")


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _unit(v):
    n = math.sqrt(_dot(v, v))
    return [c / n for c in v]


def face_aligned_axis(n) -> int | None:
    """0/1/2 if the normal is along X/Y/Z, else None."""
    axis = max(range(3), key=lambda k: abs(n[k]))
    return axis if abs(abs(n[axis]) - 1.0) < 1e-9 else None


def find_face(d, spec: str):
    """Planar body face for 'face:<id>' or 'face:+z' (the outermost planar face whose outward normal is +Z; ties go to
    the largest face). Returns (face, info) with info = asm_ops face data (normal, point, id)."""
    from solid_edge_mcp.asm_ops import _face_raw, _faces_of  # local: asm_ops imports this module

    key = spec.strip()[5:].strip().lower()
    if d.Models.Count == 0:
        raise ValueError("The part has no body yet, so there are no faces to sketch on.")
    faces = [(f, _face_raw(f)) for f in _faces_of(d)]
    if key.lstrip("-").isdigit():
        for f, info in faces:
            if info["id"] == int(key):
                if "_normal" not in info:
                    raise ValueError(f"face {key} is a {info['geometry']}, not a plane; sketches need a planar face")
                return f, info
        raise ValueError(f"No face with id {key} on the body (ids come from se_list_faces and change when the "
                         "topology changes)")
    if key not in FACE_DIRS:
        raise ValueError(f"face spec {spec!r}: use face:<id> (from se_list_faces) or face:+x/-x/+y/-y/+z/-z")
    want = FACE_DIRS[key]
    cands = [(f, i) for f, i in faces if "_normal" in i and _dot(i["_normal"], want) > 0.9999 and "_point" in i]
    if not cands:
        near = sorted(((_dot(i["_normal"], want), i) for _, i in faces if "_normal" in i), key=lambda t: -t[0])
        near = [f"face:{i['id']} (normal {_round(i['_normal'], 3)})" for dot, i in near[:3] if dot > 0.5]
        raise ValueError(f"No planar face points exactly {key} on the body (face:{key} needs a normal along the "
                         "axis; a tilted or rotated face is chosen by its id, face:<id> from se_list_faces)"
                         + (f". Planar faces leaning {key}: {', '.join(near)}" if near else ""))
    best = max(_dot(i["_point"], want) for _, i in cands)
    top = [(f, i) for f, i in cands if _dot(i["_point"], want) > best - 1e-9]
    return max(top, key=lambda fi: fi[1].get("area_m2") or 0.0)


class FaceFrame:
    """User sketch frame on a face plane (see the section comment) and its map to the plane's native 2D axes."""

    def __init__(self, info: dict, pl, offset_m: float):
        n = list(info["_normal"])
        self.face_id, self.normal = info["id"], n
        level = _dot(n, info["_point"]) + offset_m  # the sketch plane is n . x = level
        o, N, U = list(pl.GetRootPoint()), list(pl.GetNormal()), list(pl.GetReferenceDirection())
        if _dot(N, n) < 0.9999 or abs(_dot(o, n) - level) > 1e-7:
            raise ValueError(f"Solid Edge returned a broken reference plane for face {info['id']} (this happens on a "
                             "face whose earlier reference plane was deleted). Sketch on a base plane with an offset "
                             "instead (e.g. plane \"top\", offset = the face height).")
        V = _cross(N, U)
        axis = face_aligned_axis(n)
        self.aligned = axis is not None
        if self.aligned:
            Ub, Vb = BASE_AXES[axis]
            origin = [c * level for c in n]  # the model origin projected onto the plane
        else:
            Ub = _unit(_cross((0.0, 0.0, 1.0), n))
            Vb = _cross(n, Ub)
            origin = o
        self.origin, self.u_axis, self.v_axis = origin, list(Ub), list(Vb)
        self.m = ((_dot(Ub, U), _dot(Vb, U)), (_dot(Ub, V), _dot(Vb, V)))
        rel = [a - b for a, b in zip(origin, o)]
        self.t = (_dot(rel, U), _dot(rel, V))
        self.mirrored = self.m[0][0] * self.m[1][1] - self.m[0][1] * self.m[1][0] < 0

    def map(self, a: float, b: float):
        (m00, m01), (m10, m11) = self.m
        return self.t[0] + m00 * a + m01 * b, self.t[1] + m10 * a + m11 * b


class _Flipped:
    """A line or arc drawn end -> start because the face frame is mirrored; keypoint indices are swapped back."""

    def __init__(self, obj, swap: dict):
        self.obj, self.swap = obj, swap


def _native(o):
    return o.obj if isinstance(o, _Flipped) else o


class _Mapped2d:
    def __init__(self, coll, fr: FaceFrame):
        self._c, self._fr = coll, fr

    # A mirrored frame reverses the winding of every loop, and Solid Edge decides which side of a closed profile is
    # material from the winding (a slot cut on a mirrored face removed everything *outside* it). So on a mirrored
    # frame lines and arcs are drawn backwards, which restores the winding they have on a base plane (circles keep
    # their own orientation and need nothing).
    def AddBy2Points(self, u1, v1, u2, v2):  # Lines2d
        a, b = self._fr.map(u1, v1), self._fr.map(u2, v2)
        if self._fr.mirrored:
            return _Flipped(self._c.AddBy2Points(*b, *a), {LINE_START: LINE_END, LINE_END: LINE_START})
        return self._c.AddBy2Points(*a, *b)

    def AddByCenterRadius(self, u, v, r):  # Circles2d
        return self._c.AddByCenterRadius(*self._fr.map(u, v), r)

    def AddByCenterStartEnd(self, cu, cv, su, sv, eu, ev):  # Arcs2d: counter-clockwise from start to end
        c, s, e = self._fr.map(cu, cv), self._fr.map(su, sv), self._fr.map(eu, ev)
        if self._fr.mirrored:  # the same arc (counter-clockwise natively) runs from the mapped end to the start
            return _Flipped(self._c.AddByCenterStartEnd(*c, *e, *s), {ARC_START: ARC_END, ARC_END: ARC_START})
        return self._c.AddByCenterStartEnd(*c, *s, *e)

    def Add(self, u, v):  # Holes2d
        return self._c.Add(*self._fr.map(u, v))

    def AddKeypoint(self, a, ia, b, ib):  # Relations2d
        ia = a.swap.get(ia, ia) if isinstance(a, _Flipped) else ia
        ib = b.swap.get(ib, ib) if isinstance(b, _Flipped) else ib
        return self._c.AddKeypoint(_native(a), ia, _native(b), ib)


class _MappedProfile:
    """Drawing view of a profile on a face plane: takes user (u, v), draws in the plane's native axes."""

    def __init__(self, pr, fr: FaceFrame):
        self._pr, self._fr = pr, fr

    def __getattr__(self, name):
        if name in ("Lines2d", "Circles2d", "Arcs2d", "Holes2d", "Relations2d"):
            return _Mapped2d(getattr(self._pr, name), self._fr)
        return getattr(self._pr, name)

    def Convert2DCoordinate(self, u, v):
        return self._pr.Convert2DCoordinate(*self._fr.map(u, v))

    def SetAxisOfRevolution(self, line):
        return self._pr.SetAxisOfRevolution(_native(line))


def sketch_plane(d, undo: _Undo, plane, offset: float, s: float):
    """Plane to sketch on: base plane / named / index (+ parallel offset), or a planar face ('face:<id>', 'face:+z';
    offset > 0 moves away from the body). Returns (refplane, FaceFrame or None); created planes go into undo."""
    if is_face_spec(plane):
        face, info = find_face(d, plane)
        pl = undo.add(d.RefPlanes.AddParallelByDistance(face, abs(offset) * s,
                                                        IG_NORMAL_SIDE if offset >= 0 else IG_REVERSE_NORMAL_SIDE))
        return pl, FaceFrame(info, pl, offset * s)
    base = resolve_plane(d, plane)
    if not offset:
        return base, None
    return undo.add(d.RefPlanes.AddParallelByDistance(base, abs(offset) * s,
                                                      IG_NORMAL_SIDE if offset > 0 else IG_REVERSE_NORMAL_SIDE)), None


def drawing_view(pr, fr: FaceFrame | None):
    """The object to draw on: the profile itself, or a _MappedProfile for a face plane."""
    return _MappedProfile(pr, fr) if fr is not None else pr


def plane_info(view, pl, fr: FaceFrame | None) -> dict:
    o, u, v = (view.Convert2DCoordinate(0, 0), view.Convert2DCoordinate(1, 0), view.Convert2DCoordinate(0, 1))
    out = {"name": safe(pl, "Name") or None, "u_axis": _round(_vec(o, u), 6), "v_axis": _round(_vec(o, v), 6),
           "origin_m": _round(o, 9)}
    if fr is not None:
        out.update(face=fr.face_id, normal=_round(fr.normal, 6),
                   coordinates="model coordinates, as on the parallel base plane" if fr.aligned else
                   "u along the face horizontally, v up the slope, origin at the face centre")
    return out


# ---------------------------------------------------------------- sketching
def _pt(p, s, what):
    if not (isinstance(p, (list, tuple)) and len(p) == 2):
        raise ValueError(f"{what} must be [u, v]")
    return float(p[0]) * s, float(p[1]) * s


def _chain(rel, elems):
    """Keypoint-connect consecutive elements of a closed chain: elems = [(obj, start_idx, end_idx), ...]."""
    for (a, _, a_end), (b, b_start, _) in zip(elems, elems[1:] + elems[:1]):
        rel.AddKeypoint(a, a_end, b, b_start)


def _polyline(pr, pts):
    if len(pts) < 3:
        raise ValueError("a polygon needs at least 3 points")
    L = pr.Lines2d
    elems = [(L.AddBy2Points(*pts[i], *pts[(i + 1) % len(pts)]), LINE_START, LINE_END) for i in range(len(pts))]
    _chain(pr.Relations2d, elems)
    return [e[0] for e in elems]


def _path(pr, shape, s):
    """Closed path of line/arc segments. Arcs: {"arc_to": [u,v], "center": [u,v], "clockwise": false}."""
    cur = _pt(shape.get("start"), s, "path.start")
    start = cur
    elems = []
    segs = list(shape.get("segments") or [])
    if not segs:
        raise ValueError("path needs segments")
    for i, seg in enumerate(segs):
        if "line_to" in seg:
            nxt = _pt(seg["line_to"], s, f"segments[{i}].line_to")
            elems.append((pr.Lines2d.AddBy2Points(*cur, *nxt), LINE_START, LINE_END))
        elif "arc_to" in seg:
            nxt = _pt(seg["arc_to"], s, f"segments[{i}].arc_to")
            c = _pt(seg.get("center"), s, f"segments[{i}].center")
            r1, r2 = math.dist(c, cur), math.dist(c, nxt)
            if abs(r1 - r2) > 1e-6 * max(1.0, r1):
                raise ValueError(f"segments[{i}]: start and end are not equidistant from center "
                                 f"({r1 / s:g} vs {r2 / s:g})")
            if seg.get("clockwise"):  # Arcs2d.AddByCenterStartEnd is counter-clockwise from start to end
                elems.append((pr.Arcs2d.AddByCenterStartEnd(*c, *nxt, *cur), ARC_END, ARC_START))
            else:
                elems.append((pr.Arcs2d.AddByCenterStartEnd(*c, *cur, *nxt), ARC_START, ARC_END))
        else:
            raise ValueError(f"segments[{i}] needs line_to or arc_to")
        cur = nxt
    if math.dist(cur, start) > 1e-9:
        elems.append((pr.Lines2d.AddBy2Points(*cur, *start), LINE_START, LINE_END))
    _chain(pr.Relations2d, elems)
    return elems


def draw_shapes(pr, shapes: list[dict], s: float) -> list[dict]:
    """Draw the shapes; returns one record per shape (its elements and sizes) for sketch_dims.constrain."""
    if not shapes:
        raise ValueError("shapes is empty")
    recs = []
    for i, sh in enumerate(shapes):
        t = (sh.get("type") or "").lower()
        rec = {"index": i, "type": t, "name": sh.get("name")}
        if t == "rectangle":
            w, h = float(sh["width"]) * s, float(sh["height"]) * s
            if w <= 0 or h <= 0:
                raise ValueError(f"shapes[{i}]: width and height must be > 0")
            if "center" in sh:
                cu, cv = _pt(sh["center"], s, "rectangle.center")
                u0, v0 = cu - w / 2, cv - h / 2
            else:
                u0, v0 = _pt(sh.get("corner", [0, 0]), s, "rectangle.corner")
            corners = [(u0, v0), (u0 + w, v0), (u0 + w, v0 + h), (u0, v0 + h)]
            rec.update(lines=_polyline(pr, corners), corners=corners, size=(w, h), centered="center" in sh)
        elif t == "circle":
            cu, cv = _pt(sh["center"], s, "circle.center")
            r = float(sh["radius"]) * s if "radius" in sh else float(sh["diameter"]) * s / 2
            rec.update(circle=pr.Circles2d.AddByCenterRadius(cu, cv, r), center=(cu, cv), radius=r)
        elif t == "polygon":
            rec["lines"] = _polyline(pr, [_pt(p, s, "polygon.points[]") for p in sh["points"]])
        elif t == "regular_polygon":
            cu, cv = _pt(sh["center"], s, "regular_polygon.center")
            r, n = float(sh["radius"]) * s, int(sh["sides"])
            a0 = math.radians(float(sh.get("rotation_deg", 90)))
            rec["lines"] = _polyline(pr, [(cu + r * math.cos(a0 + 2 * math.pi * k / n),
                                           cv + r * math.sin(a0 + 2 * math.pi * k / n)) for k in range(n)])
        elif t == "slot":
            (u1, v1), (u2, v2) = _pt(sh["start"], s, "slot.start"), _pt(sh["end"], s, "slot.end")
            r = float(sh["width"]) * s / 2
            ang = math.atan2(v2 - v1, u2 - u1)
            nu, nv = -math.sin(ang) * r, math.cos(ang) * r
            rec.update(elems=_path(pr, {"start": [(u1 - nu) / s, (v1 - nv) / s], "segments": [
                {"line_to": [(u2 - nu) / s, (v2 - nv) / s]},
                {"arc_to": [(u2 + nu) / s, (v2 + nv) / s], "center": [u2 / s, v2 / s]},
                {"line_to": [(u1 + nu) / s, (v1 + nv) / s]},
                {"arc_to": [(u1 - nu) / s, (v1 - nv) / s], "center": [u1 / s, v1 / s]}]}, s),
                start=(u1, v1), width=2 * r, length=math.dist((u1, v1), (u2, v2)))
        elif t == "path":
            rec["lines"] = [e[0] for e in _path(pr, sh, s) if e[1] == LINE_START]
        else:
            raise ValueError(f"shapes[{i}]: unknown type {t!r} (rectangle, circle, polygon, regular_polygon, slot, "
                             "path)")
        recs.append(rec)
    return recs


class _Undo:
    """Objects created by one tool call, deleted in reverse order if the call fails."""

    def __init__(self):
        self.objs = []

    def add(self, o):
        self.objs.append(o)
        return o

    def rollback(self):
        for o in reversed(self.objs):
            try:
                o.Delete()
            except Exception:  # noqa: BLE001
                pass
        self.objs.clear()


def _profile(d, undo: _Undo, plane, offset: float, shapes, s: float, axis=None, constrain: bool = True):
    snap = sync_snapshot(d)
    pl, fr = sketch_plane(d, undo, plane, offset, s)
    ps = undo.add(d.ProfileSets.Add())
    pr = ps.Profiles.Add(pl)
    view = drawing_view(pr, fr)
    recs = draw_shapes(view, shapes, s)
    sk = sketch_dims.constrain(d, pr, fr, recs, s, resolve_plane) if constrain else None
    axis_obj = None
    flags = PROFILE_CLOSED | PROFILE_ALLOW_NESTED
    if axis is not None:
        if not (isinstance(axis, (list, tuple)) and len(axis) == 2):
            raise ValueError("axis must be [[u1, v1], [u2, v2]]")
        a1, a2 = _pt(axis[0], s, "axis[0]"), _pt(axis[1], s, "axis[1]")
        axis_obj = view.SetAxisOfRevolution(view.Lines2d.AddBy2Points(*a1, *a2))
        flags |= PROFILE_REFAXIS_REQUIRED
    info = plane_info(view, pl, fr)
    st = pr.End(flags)
    if st != 0 and sk is not None and sk.created:
        # the shapes may be fine and only the added relations/dimensions conflict: try once more without them
        sketch_dims.rollback(sk)
        st = pr.End(flags)
        if st == 0:
            sk.note("the sketch was left without dimensions/relations (Solid Edge rejected the profile with them)")
    if st != 0:
        raise ValueError(f"Profile is not valid (Profile.End returned {st}). Shapes must be closed loops that don't "
                         "intersect each other; holes go inside an outer loop. For revolve the axis must not cross "
                         "the profile.")
    if sk is not None:
        info = {**info, "dimensions": sk.dims}
        if sk.notes:
            info["notes"] = sk.notes
    if snap is not None:
        info = {**info, "_sync": snap}
    return pr, axis_obj, info, ps


def _finish(d, undo: _Undo, feature, kind: str, units: str, plane_info: dict, profile_set) -> dict:
    status = safe(feature, "Status")
    if status is not None and status != FEATURE_OK:
        name = safe(feature, "Name")
        undo.add(feature)
        undo.rollback()
        hint = (" A cut must intersect the body (try the other direction, through_all, or a different plane/offset);"
                " an added feature that doesn't touch the body creates a disjoint body; a revolve axis must lie in the"
                " sketch plane outside the profile.")
        raise ValueError(f"Solid Edge created {name} but it failed ({_status_name(status)}); it was removed.{hint}")
    plane_info = dict(plane_info)
    dims3d = sync_finish(d, undo, feature, plane_info.pop("_sync", None), units)
    # Solid Edge splits disjoint loops into separate profiles of the set; hide them all
    try:
        for _, pr in items(profile_set.Profiles):
            try:
                pr.Visible = False
            except Exception:  # noqa: BLE001
                pass
    except Exception:  # noqa: BLE001  (a synchronous feature consumes its sketch)
        pass
    dims, notes = plane_info.pop("dimensions", None), plane_info.pop("notes", None)
    out = {"document": safe(d, "Name"), "feature": safe(feature, "Name"), "kind": kind,
           "status": _status_name(status), "sketch_plane": plane_info}
    if dims3d is not None:
        out["modeling_mode"] = "synchronous"
        out["dimensions"] = dims3d
        out["dimensions_note"] = ("3D dimensions of the synchronous feature: change them with se_sync_edit action "
                                  "'set_dimension' (or se_variables); 'not drivable' ones can't move faces")
    elif dims is not None:
        # driving sketch dimensions: change them with se_variables(action="set", name=..., value=...) to resize the feature
        out["sketch_dimensions"] = dims
    if notes:
        out["sketch_notes"] = notes
    out["body"] = body_summary(d, units)
    return out


# ---------------------------------------------------------------- features
def _thin_wall_args(pr, side: int, depth: float, thickness: float) -> tuple:
    """Arguments of AddWithThinWall / AddExtrudedProtrusionWithThinWall: finite extent in direction 1, nothing in
    direction 2, no treatments, thin wall inside the sketched outline (igLeft)."""
    none2 = (IG_NONE, 0.0, IG_NONE, IG_NONE, 0.0, 0, IG_NONE, IG_NONE, 0.0, 0.0)
    return ((1, [pr], IG_RIGHT, 13, side, depth, None, 0, None) + none2 + (IG_NONE, IG_NONE, 0.0, None, 0, None)
            + none2 + (True, False, False, thickness, IG_LEFT))


def extrude(app, document, shapes, plane="top", offset: float = 0.0, distance: float | None = None,
            direction: str | None = None, operation: str = "add", through_all: bool = False,
            units: str = "mm", constrain: bool = True, thin_wall: float | None = None) -> dict:
    s = _scale(units)
    if direction is None:  # on a face the normal points out of the body, so cuts default into it
        direction = "reverse" if operation == "cut" and is_face_spec(plane) else "normal"
    if direction not in SIDE:
        raise ValueError("direction must be normal, reverse or symmetric")
    if operation not in ("add", "cut"):
        raise ValueError("operation must be add or cut")
    if not through_all and (distance is None or distance <= 0):
        raise ValueError("distance must be > 0 (or through_all=true for cuts)")
    d = _part(app, document)
    base = d.Models.Count == 0
    if base and operation == "cut":
        raise ValueError("The part has no body yet; the first feature must be operation='add'.")
    if through_all and operation != "cut":
        raise ValueError("through_all is only for cuts")
    if thin_wall is not None:
        if thin_wall <= 0:
            raise ValueError("thin_wall (the wall thickness) must be > 0")
        if operation != "add":
            raise ValueError("thin_wall is for added material (operation 'add')")
        if is_sync(d):
            raise ValueError("thin-wall extrudes crash Solid Edge in synchronous mode; switch the part to ordered "
                             "(se_features action 'mode') or extrude solid and shell it (se_face_feature)")
    undo = _Undo()
    with quiet(app):
        try:
            pr, _, info, ps = _profile(d, undo, plane, offset, shapes, s, constrain=constrain)
            side = SIDE[direction]
            if thin_wall is not None:
                args = _thin_wall_args(pr, side, distance * s, thin_wall * s)
                feat = (d.Models.AddExtrudedProtrusionWithThinWall(*args).ExtrudedProtrusions.Item(1) if base
                        else d.Models.Item(1).ExtrudedProtrusions.AddWithThinWall(*args))
                out = _finish(d, undo, feat, "extrude-thin-wall", units, info, ps)
                out["thin_wall"] = thin_wall
                return out
            if base:
                model = d.Models.AddFiniteExtrudedProtrusion(1, [pr], side, distance * s)
                feat = model.ExtrudedProtrusions.Item(1)
            else:
                model = d.Models.Item(1)
                if operation == "add":
                    feat = model.ExtrudedProtrusions.AddFinite(pr, IG_RIGHT, side, distance * s)
                elif through_all:
                    feat = model.ExtrudedCutouts.AddThroughAll(pr, IG_LEFT, IG_BOTH if side == IG_SYMMETRIC else side)
                else:
                    feat = model.ExtrudedCutouts.AddFinite(pr, IG_LEFT, side, distance * s)
            return _finish(d, undo, feat, f"extrude-{operation}", units, info, ps)
        except Exception:
            undo.rollback()
            raise


def revolve(app, document, shapes, axis, plane="front", offset: float = 0.0, angle_deg: float = 360.0,
            direction: str = "normal", operation: str = "add", units: str = "mm", constrain: bool = True) -> dict:
    s = _scale(units)
    if direction not in SIDE:
        raise ValueError("direction must be normal, reverse or symmetric")
    if operation not in ("add", "cut"):
        raise ValueError("operation must be add or cut")
    if not 0 < angle_deg <= 360:
        raise ValueError("angle_deg must be in (0, 360]")
    d = _part(app, document)
    base = d.Models.Count == 0
    if base and operation == "cut":
        raise ValueError("The part has no body yet; the first feature must be operation='add'.")
    undo = _Undo()
    with quiet(app):
        try:
            pr, ax, info, ps = _profile(d, undo, plane, offset, shapes, s, axis=axis, constrain=constrain)
            side, ang = SIDE[direction], math.radians(angle_deg)
            if is_sync(d):
                if base:
                    feat = d.Models.AddFiniteRevolvedProtrusionSync(1, [pr], ax, side, ang).RevolvedProtrusions.Item(1)
                elif operation == "add":
                    feat = d.Models.Item(1).RevolvedProtrusions.AddFiniteSync(pr, ax, IG_RIGHT, side, ang)
                else:
                    feat = d.Models.Item(1).RevolvedCutouts.AddFiniteSync(pr, ax, IG_LEFT, side, ang)
            elif base:
                model = d.Models.AddFiniteRevolvedProtrusion(1, [pr], ax, side, ang)
                feat = model.RevolvedProtrusions.Item(1)
            elif operation == "add":
                feat = d.Models.Item(1).RevolvedProtrusions.AddFinite(pr, ax, IG_RIGHT, side, ang)
            else:
                feat = d.Models.Item(1).RevolvedCutouts.AddFinite(pr, ax, IG_LEFT, side, ang)
            return _finish(d, undo, feat, f"revolve-{operation}", units, info, ps)
        except Exception:
            undo.rollback()
            raise


# ---------------------------------------------------------------- edges, rounds, chamfers
AXES = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}


def _feature_by_name(d, name: str):
    for _, f in items(d.DesignEdgebarFeatures):
        if (safe(f, "Name") or "").lower() == name.lower():
            return f
    names = [safe(f, "Name") for _, f in items(d.DesignEdgebarFeatures)]
    raise ValueError(f"No feature named {name!r}. Features: {names}")


def _edge_info(e, s: float, units: str) -> dict:
    g = safe(e, "Geometry")
    gtype = None
    if g is not None:
        try:
            gtype = g._oleobj_.GetTypeInfo().GetDocumentation(-1)[0]
        except Exception:  # noqa: BLE001
            pass
    info: dict[str, Any] = {"geometry": (gtype or "unknown").lower()}
    try:
        a, b = e.GetEndPoints()
        info[f"start_{units}"], info[f"end_{units}"] = _round([x / s for x in a], 6), _round([x / s for x in b], 6)
        info["_dir"] = _vec(a, b)
    except Exception:  # noqa: BLE001
        pass
    try:
        mn, mx = e.GetRange()
        info["_range"] = (mn, mx)
    except Exception:  # noqa: BLE001
        pass
    if gtype in ("Circle", "Arc") and g is not None:
        try:
            info[f"radius_{units}"] = round(g.Radius / s, 6)
            c = g.GetCenterPoint()
            c = c[0] if isinstance(c, tuple) and len(c) == 1 and isinstance(c[0], tuple) else c
            info[f"center_{units}"] = _round([x / s for x in c], 6)
        except Exception:  # noqa: BLE001
            pass
    return info


def find_edges(d, feature: str | None = None, geometry: str | None = None, parallel_to: str | None = None,
               within_box: list | None = None, edge_ids: list[int] | None = None, units: str = "mm",
               limit: int = 500, edge_radius: float | None = None):
    """Returns (list of (id, edge, info)). ids index Body.Edges (or the feature's Edges when feature is given)."""
    s = _scale(units)
    if d.Models.Count == 0:
        raise ValueError("The part has no body yet")
    src = _feature_by_name(d, feature).Edges(1) if feature else d.Models.Item(1).Body.Edges(1)
    box = None
    if within_box:
        if len(within_box) != 2 or any(len(p) != 3 for p in within_box):
            raise ValueError("within_box must be [[xmin, ymin, zmin], [xmax, ymax, zmax]]")
        box = ([float(v) * s for v in within_box[0]], [float(v) * s for v in within_box[1]])
    axis = AXES.get(parallel_to.lower()) if parallel_to else None
    if parallel_to and axis is None:
        raise ValueError("parallel_to must be x, y or z")
    want_ids = set(edge_ids) if edge_ids else None
    out = []
    tol = 1e-7
    for i, e in items(src):
        if want_ids is not None and i not in want_ids:
            continue
        info = _edge_info(e, s, units)
        if geometry and info["geometry"] != geometry.lower():
            continue
        if edge_radius is not None:   # circles and arcs of this radius (e.g. both end rims of a shaft)
            r = info.get(f"radius_{units}")
            if r is None or abs(r - float(edge_radius)) > 1e-6 + 1e-6 * abs(float(edge_radius)):
                continue
        if axis is not None:
            dv = info.get("_dir")
            if info["geometry"] != "line" or not dv:
                continue
            n = math.sqrt(sum(c * c for c in dv)) or 1.0
            if abs(abs(sum(a * b for a, b in zip(dv, axis))) / n - 1.0) > 1e-6:
                continue
        if box is not None:
            rng = info.get("_range")
            if not rng or any(rng[0][k] < box[0][k] - tol or rng[1][k] > box[1][k] + tol for k in range(3)):
                continue
        out.append((i, e, info))
        if len(out) >= limit:
            break
    if want_ids is not None:
        missing = want_ids - {i for i, _, _ in out}
        if missing:
            raise ValueError(f"edge ids not found or filtered out: {sorted(missing)}")
    return out


def list_edges(app, document=None, feature=None, geometry=None, parallel_to=None, within_box=None,
               units: str = "mm", limit: int = 200, edge_radius: float | None = None) -> dict:
    d = _part(app, document)
    found = find_edges(d, feature, geometry, parallel_to, within_box, None, units, limit, edge_radius)
    edges = [{"id": i, **{k: v for k, v in info.items() if not k.startswith("_")}} for i, _, info in found]
    return {"document": safe(d, "Name"), "source": f"{feature}.Edges" if feature else "Body.Edges",
            "count": len(edges), "edges": edges,
            "note": "ids are valid until the model changes; pass the same feature/filter arguments with edge_ids "
                    "to se_edges round / chamfer"}


def _edge_feature(app, document, kind: str, size: float, feature, geometry, parallel_to, within_box, edge_ids,
                  units, edge_radius: float | None = None) -> dict:
    s = _scale(units)
    if size <= 0:
        raise ValueError("size must be > 0")
    if not any((feature, geometry, parallel_to, within_box, edge_ids)) and edge_radius is None:
        raise ValueError("Refusing to apply to every edge of the body without a filter; give edge_ids or a filter")
    d = _part(app, document)
    found = find_edges(d, feature, geometry, parallel_to, within_box, edge_ids, units, edge_radius=edge_radius)
    if not found:
        raise ValueError("No edges matched the filter; use se_edges action 'list' to see the edges")
    edges = [e for _, e, _ in found]
    model = d.Models.Item(1)
    undo = _Undo()
    with quiet(app):
        try:
            if kind == "round":
                feat = model.Rounds.Add(len(edges), edges, [size * s] * len(edges))
            else:
                feat = model.Chamfers.AddEqualSetback(len(edges), edges, size * s)
            status = safe(feat, "Status")
            if status is not None and status != FEATURE_OK:
                name = safe(feat, "Name")
                undo.add(feat)
                undo.rollback()
                raise ValueError(f"{name} failed ({_status_name(status)}) and was removed; the size may be too large "
                                 "for the adjacent faces, or an edge is tangent/neutral.")
        except Exception:
            undo.rollback()
            raise
    return {"document": safe(d, "Name"), "feature": safe(feat, "Name"), "kind": kind,
            "status": _status_name(status), "edges": [i for i, _, _ in found], "body": body_summary(d, units)}


def round_edges(app, document=None, radius: float = 1.0, **kw) -> dict:
    return _edge_feature(app, document, "round", radius, **kw)


def chamfer_edges(app, document=None, setback: float = 1.0, **kw) -> dict:
    return _edge_feature(app, document, "chamfer", setback, **kw)


# ---------------------------------------------------------------- variables & features
def failed_features(d) -> list[dict]:
    return [{"feature": safe(f, "Name"), "status": _status_name(safe(f, "Status"))}
            for _, f in items(d.DesignEdgebarFeatures) if safe(f, "Status") == FEATURE_FAILED]


def newly_failed(d, before: set) -> list[str]:
    """Names of the features that fail now and are not in `before` (names from failed_features)."""
    return [x["feature"] for x in failed_features(d) if x["feature"] not in before]


def _find_variable(V, name: str):
    """(the variable or dimension with exactly this name or None, other names the pattern matched).
    Variables.Query reads the name as a wildcard pattern, so its matches are compared again."""
    hits = [v for _, v in items(V.Query(name, 2, 3, True))]  # NamedBy=both, dimensions and variables

    def names(v):
        return {str(n).lower() for n in (safe(v, "DisplayName"), safe(v, "SystemName"), safe(v, "Name")) if n}
    exact = [v for v in hits if name.lower() in names(v)]
    if len(exact) > 1:
        raise ValueError(f"{len(exact)} variables or dimensions are named {name!r}; rename one in Solid Edge first")
    if exact:
        return exact[0], []
    return None, [safe(v, "DisplayName") or safe(v, "Name") for v in hits]


# Solid Edge takes a unit only on a value that stands alone ("25 mm"). In a formula ("Width/2 + 5 mm") every
# number has to be a plain one in the document's units, and a unit anywhere gives a bare COM error.
_NUMBER = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
_UNIT_TYPES = {"mm": 1, "cm": 1, "m": 1, "in": 1, "ft": 1, "deg": 2, "rad": 2, "°": 2}   # igUnitDistance, igUnitAngle
_PLAIN_VALUE = re.compile(rf"^\s*[+-]?\s*{_NUMBER}\s*[A-Za-z°\"']*\s*$")
_LITERAL = re.compile(rf"(?<![\w.])({_NUMBER})\s*(mm|cm|m|in|ft|deg|rad|°)(?![\w(])")


def _formula(d, value: str) -> tuple[str, str | None]:
    """(what to hand to Solid Edge, note). A formula's "5 mm" becomes the same length as a plain number in the
    document's units; a value that stands alone is passed on untouched."""
    text = str(value)
    if _PLAIN_VALUE.match(text) or not _LITERAL.search(text):
        return text, None
    U = d.UnitsOfMeasure

    def plain(m):
        t = _UNIT_TYPES[m.group(2)]
        return format(U.ParseUnit(t, f"{m.group(1)} {m.group(2)}") / U.ParseUnit(t, "1"), ".12g")
    try:
        new = _LITERAL.sub(plain, text)
    except Exception:  # noqa: BLE001
        return text, None
    return new, (f"Solid Edge formulas take plain numbers in the document's units, so {text!r} was entered as "
                 f"{new!r}")


def _formula_refused(what: str, value, e: Exception):
    return ValueError(f"Solid Edge did not accept {str(value)!r} for {what} ({error_text(e)}). Use a value with a "
                      "unit (\"25 mm\", \"30 deg\") or a formula of variable names, numbers and + - * / ( ) "
                      "(\"plate_width / 2 + 5 mm\"); names are those listed by se_variables.")


def set_variable(app, document, name: str, value: str, create: bool = False, units: str = "mm") -> dict:
    d = resolve_document(app, document)
    name = (name or "").strip()
    if not name or any(c in name for c in "*?"):
        raise ValueError("name must be one exact variable or dimension name, without wildcards (se_variables "
                         "action 'list' takes a pattern)")
    V = d.Variables
    it, near = _find_variable(V, name)
    if it is None and not create:
        hint = f" Similar names: {near[:8]}." if near else ""
        raise ValueError(f"No variable or dimension named {name!r}; pass create=true to add a user variable "
                         f"(se_variables lists existing names).{hint}")
    created = it is None
    is_part = safe(d, "Type") in PART_LIKE
    entered, formula_note = _formula(d, value)
    with quiet(app), DialogGuard(app) as guard:
        if created:
            try:
                V.Add(name, entered)
            except Exception as e:
                guard.raise_if_refused(f"adding {name}")
                raise _formula_refused(name, value, e) from None
        else:
            from solid_edge_mcp.sync_ops import edit_locked, pmi_dim  # local: sync_ops imports this module

            display = safe(it, "DisplayName") or name
            old_value, old_formula = safe(it, "Value"), safe(it, "Formula")
            failed = {x["feature"] for x in failed_features(d)} if is_part else set()
            # a synchronous 3D dimension drives the faces only while it is locked
            dim = pmi_dim(d, display) if is_part else None

            def run(fn):
                edit_locked(dim, fn) if dim is not None else fn()

            def undo():
                if old_formula:
                    V.Edit(display, old_formula)
                elif old_value is not None:
                    it.Value = old_value
            try:
                run(lambda: V.Edit(display, entered))
            except Exception as e:
                guard.raise_if_refused(f"setting {display}")
                raise _formula_refused(display, value, e) from None
            broke = newly_failed(d, failed) if is_part else []
            if broke:
                try:
                    run(undo)
                except Exception:  # noqa: BLE001
                    pass
                left = newly_failed(d, failed)
                raise ValueError(
                    f"Setting {display} to {value} made {broke} fail, "
                    + ("so the old value was restored." if not left else
                       f"and the old value could not be restored: {left} still fail (undo in Solid Edge).")
                    + " The new size may not fit the neighbouring geometry, or later features depend on faces or "
                      "edges that the change removes.")
            guard.raise_if_refused(f"setting {display}")
    it, _ = _find_variable(V, name)
    out = {"document": safe(d, "Name"), "name": safe(it, "DisplayName"), "created": created,
           "value_si": safe(it, "Value"), "formula": safe(it, "Formula") or None}
    try:
        out["value"] = fmt(d, safe(it, "UnitsType"), safe(it, "Value"))
    except Exception:  # noqa: BLE001
        pass
    if formula_note:
        out["note"] = formula_note
    if is_part:
        out["body"] = body_summary(d, units)
    return out


def _dependents_note(d, failed: set, out: dict, fix: str) -> dict:
    broke = newly_failed(d, failed)
    if broke:
        out["failed_features"] = broke
        out["warning"] = f"{broke} depended on it and now fail; {fix}"
    return out


def delete_feature(app, document, name: str, units: str = "mm") -> dict:
    d = _part(app, document)
    f = _feature_by_name(d, name)
    failed = {x["feature"] for x in failed_features(d)}
    with quiet(app):
        f.Delete()
    return _dependents_note(d, failed, {"document": safe(d, "Name"), "deleted": name,
                                        "features": d.DesignEdgebarFeatures.Count, "body": body_summary(d, units)},
                            "delete or redefine them too (or undo the delete in Solid Edge)")


def suppress_feature(app, document, name: str, suppress: bool = True, units: str = "mm") -> dict:
    d = _part(app, document)
    f = _feature_by_name(d, name)
    failed = {x["feature"] for x in failed_features(d)}
    with quiet(app):
        f.Suppress = bool(suppress)
    return _dependents_note(d, failed, {"document": safe(d, "Name"), "feature": name,
                                        "suppressed": safe(f, "Suppress"),
                                        "status": _status_name(safe(f, "Status")), "body": body_summary(d, units)},
                            "suppress them too, or unsuppress this feature")
