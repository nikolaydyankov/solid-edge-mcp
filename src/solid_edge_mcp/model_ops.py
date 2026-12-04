"""Part modelling operations: sketch profiles, extrude/revolve (add or cut), rounds, chamfers, variables,
feature delete/suppress. All functions run on the COM worker thread and take the Application as first argument.

Conventions (verified live on Solid Edge 2026, see docs/guides/02-python-com-automation.md):
* Lengths are given in the caller's `units` (default mm) and converted to meters; angles in degrees.
* Sketch coordinates (u, v) are the plane's own 2D axes. Base planes: top/xy -> (X, Y), front/xz -> (X, Z),
  right/yz -> (Y, Z). The plane normal is u x v (top +Z, front -Y, right +X).
* direction "normal" extrudes along that normal (igRight), "reverse" against it (igLeft), "symmetric" splits the
  distance evenly to both sides (distance is the total).
* Feature creation is atomic: if Solid Edge rejects the profile, raises, or creates the feature with a failed
  status, everything this call created (feature, profile, offset plane) is deleted again.
"""
from __future__ import annotations

import math
from contextlib import contextmanager
from typing import Any

from solid_edge_mcp import api_docs
from solid_edge_mcp.inspect_ops import (PART_LIKE, UNIT_DISTANCE, UNIT_VOLUME, fmt, items, resolve_document,
                                        safe)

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


@contextmanager
def quiet(app):
    """Suppress Solid Edge message boxes (they block automation) for the duration of a write operation."""
    prev = safe(app, "DisplayAlerts")
    try:
        if prev:
            app.DisplayAlerts = False
    except Exception:  # noqa: BLE001
        prev = None
    try:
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
        mn, mx = body.GetRange()
        vol = body.Volume
    except Exception:  # noqa: BLE001
        return {"has_body": False, "note": "model has no valid body"}
    return {"volume": fmt(d, UNIT_VOLUME, vol), "volume_m3": vol,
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
    raise ValueError(f"Unknown plane {plane!r}: use top/front/right (xy/xz/yz), a reference plane name or a "
                     "1-based RefPlanes index")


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


def draw_shapes(pr, shapes: list[dict], s: float) -> int:
    if not shapes:
        raise ValueError("shapes is empty")
    for i, sh in enumerate(shapes):
        t = (sh.get("type") or "").lower()
        if t == "rectangle":
            w, h = float(sh["width"]) * s, float(sh["height"]) * s
            if "center" in sh:
                cu, cv = _pt(sh["center"], s, "rectangle.center")
                u0, v0 = cu - w / 2, cv - h / 2
            else:
                u0, v0 = _pt(sh.get("corner", [0, 0]), s, "rectangle.corner")
            _polyline(pr, [(u0, v0), (u0 + w, v0), (u0 + w, v0 + h), (u0, v0 + h)])
        elif t == "circle":
            cu, cv = _pt(sh["center"], s, "circle.center")
            r = float(sh["radius"]) * s if "radius" in sh else float(sh["diameter"]) * s / 2
            pr.Circles2d.AddByCenterRadius(cu, cv, r)
        elif t == "polygon":
            _polyline(pr, [_pt(p, s, "polygon.points[]") for p in sh["points"]])
        elif t == "regular_polygon":
            cu, cv = _pt(sh["center"], s, "regular_polygon.center")
            r, n = float(sh["radius"]) * s, int(sh["sides"])
            a0 = math.radians(float(sh.get("rotation_deg", 90)))
            _polyline(pr, [(cu + r * math.cos(a0 + 2 * math.pi * k / n), cv + r * math.sin(a0 + 2 * math.pi * k / n))
                           for k in range(n)])
        elif t == "slot":
            (u1, v1), (u2, v2) = _pt(sh["start"], s, "slot.start"), _pt(sh["end"], s, "slot.end")
            r = float(sh["width"]) * s / 2
            ang = math.atan2(v2 - v1, u2 - u1)
            nu, nv = -math.sin(ang) * r, math.cos(ang) * r
            _path(pr, {"start": [(u1 - nu) / s, (v1 - nv) / s], "segments": [
                {"line_to": [(u2 - nu) / s, (v2 - nv) / s]},
                {"arc_to": [(u2 + nu) / s, (v2 + nv) / s], "center": [u2 / s, v2 / s]},
                {"line_to": [(u1 + nu) / s, (v1 + nv) / s]},
                {"arc_to": [(u1 - nu) / s, (v1 - nv) / s], "center": [u1 / s, v1 / s]}]}, s)
        elif t == "path":
            _path(pr, sh, s)
        else:
            raise ValueError(f"shapes[{i}]: unknown type {t!r} (rectangle, circle, polygon, regular_polygon, slot, "
                             "path)")
    return len(shapes)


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


def _profile(d, undo: _Undo, plane, offset: float, shapes, s: float, axis=None):
    base = resolve_plane(d, plane)
    pl = base
    if offset:
        pl = undo.add(d.RefPlanes.AddParallelByDistance(base, abs(offset) * s,
                                                         IG_NORMAL_SIDE if offset > 0 else IG_REVERSE_NORMAL_SIDE))
    ps = undo.add(d.ProfileSets.Add())
    pr = ps.Profiles.Add(pl)
    draw_shapes(pr, shapes, s)
    axis_obj = None
    flags = PROFILE_CLOSED | PROFILE_ALLOW_NESTED
    if axis is not None:
        if not (isinstance(axis, (list, tuple)) and len(axis) == 2):
            raise ValueError("axis must be [[u1, v1], [u2, v2]]")
        a1, a2 = _pt(axis[0], s, "axis[0]"), _pt(axis[1], s, "axis[1]")
        axis_obj = pr.SetAxisOfRevolution(pr.Lines2d.AddBy2Points(*a1, *a2))
        flags |= PROFILE_REFAXIS_REQUIRED
    o, u, v = (pr.Convert2DCoordinate(0, 0), pr.Convert2DCoordinate(1, 0), pr.Convert2DCoordinate(0, 1))
    plane_info = {"name": safe(pl, "Name") or None, "u_axis": _round(_vec(o, u), 6), "v_axis": _round(_vec(o, v), 6),
                  "origin_m": _round(o, 9)}
    st = pr.End(flags)
    if st != 0:
        raise ValueError(f"Profile is not valid (Profile.End returned {st}). Shapes must be closed loops that don't "
                         "intersect each other; holes go inside an outer loop. For revolve the axis must not cross "
                         "the profile.")
    return pr, axis_obj, plane_info, ps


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
    # Solid Edge splits disjoint loops into separate profiles of the set; hide them all
    for _, pr in items(profile_set.Profiles):
        try:
            pr.Visible = False
        except Exception:  # noqa: BLE001
            pass
    return {"document": safe(d, "Name"), "feature": safe(feature, "Name"), "kind": kind,
            "status": _status_name(status), "sketch_plane": plane_info, "body": body_summary(d, units)}


# ---------------------------------------------------------------- features
def extrude(app, document, shapes, plane="top", offset: float = 0.0, distance: float | None = None,
            direction: str = "normal", operation: str = "add", through_all: bool = False, units: str = "mm") -> dict:
    s = _scale(units)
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
    undo = _Undo()
    with quiet(app):
        try:
            pr, _, info, ps = _profile(d, undo, plane, offset, shapes, s)
            side = SIDE[direction]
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
            direction: str = "normal", operation: str = "add", units: str = "mm") -> dict:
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
            pr, ax, info, ps = _profile(d, undo, plane, offset, shapes, s, axis=axis)
            side, ang = SIDE[direction], math.radians(angle_deg)
            if base:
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
               limit: int = 500):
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
               units: str = "mm", limit: int = 200) -> dict:
    d = _part(app, document)
    found = find_edges(d, feature, geometry, parallel_to, within_box, None, units, limit)
    edges = [{"id": i, **{k: v for k, v in info.items() if not k.startswith("_")}} for i, _, info in found]
    return {"document": safe(d, "Name"), "source": f"{feature}.Edges" if feature else "Body.Edges",
            "count": len(edges), "edges": edges,
            "note": "ids are valid until the model changes; pass the same feature/filter arguments with edge_ids "
                    "to se_round / se_chamfer"}


def _edge_feature(app, document, kind: str, size: float, feature, geometry, parallel_to, within_box, edge_ids,
                  units) -> dict:
    s = _scale(units)
    if size <= 0:
        raise ValueError("size must be > 0")
    if not any((feature, geometry, parallel_to, within_box, edge_ids)):
        raise ValueError("Refusing to apply to every edge of the body without a filter; give edge_ids or a filter")
    d = _part(app, document)
    found = find_edges(d, feature, geometry, parallel_to, within_box, edge_ids, units)
    if not found:
        raise ValueError("No edges matched the filter; use se_list_edges to see the edges")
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
def set_variable(app, document, name: str, value: str, create: bool = False, units: str = "mm") -> dict:
    d = resolve_document(app, document)
    V = d.Variables
    lst = V.Query(name, 2, 3, True)
    exists = safe(lst, "Count", 0) > 0
    with quiet(app):
        if exists:
            V.Edit(safe(lst.Item(1), "DisplayName") or name, str(value))
        elif create:
            V.Add(name, str(value))
        else:
            raise ValueError(f"No variable or dimension named {name!r}; pass create=true to add a user variable "
                             "(se_variables lists existing names)")
    it = V.Query(name, 2, 3, True).Item(1)
    out = {"document": safe(d, "Name"), "name": safe(it, "DisplayName"), "created": not exists,
           "value_si": safe(it, "Value"), "formula": safe(it, "Formula") or None}
    try:
        out["value"] = fmt(d, safe(it, "UnitsType"), safe(it, "Value"))
    except Exception:  # noqa: BLE001
        pass
    if safe(d, "Type") in PART_LIKE:
        out["body"] = body_summary(d, units)
    return out


def delete_feature(app, document, name: str, units: str = "mm") -> dict:
    d = _part(app, document)
    f = _feature_by_name(d, name)
    with quiet(app):
        f.Delete()
    return {"document": safe(d, "Name"), "deleted": name, "features": d.DesignEdgebarFeatures.Count,
            "body": body_summary(d, units)}


def suppress_feature(app, document, name: str, suppress: bool = True, units: str = "mm") -> dict:
    d = _part(app, document)
    f = _feature_by_name(d, name)
    with quiet(app):
        f.Suppress = bool(suppress)
    return {"document": safe(d, "Name"), "feature": name, "suppressed": safe(f, "Suppress"),
            "status": _status_name(safe(f, "Status")), "body": body_summary(d, units)}
