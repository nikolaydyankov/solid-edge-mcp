"""Editing existing part features: details (extent, parameters, dimensions), changing their size/extent, rename,
reorder and roll back. Works on any ordered part, not only on features made by this server.

Verified live on Solid Edge 2026:
* Extrudes/cutouts: GetDirection1Extent() -> (type, side, depth); ApplyDirection1Extent(type, side, depth, None, 0)
  changes them (the 5th argument is a by-ref flag and must be given). Reading .Depth fails; writing it works.
  Revolves: the same with an angle.
* Round.SetConstantRadii(n, radii) needs one radius per edge set (GetConstantRadii's count);
  Chamfer.ChamferSetbackValue1, Thinwall.Thickness, Rib.Thickness, Hole.Depth, Draft.SetDraftAngles(n, angles).
* Feature.GetDimensions() -> (n, raw dispatch tuple): the feature's own driving dimensions, named like
  "ExtrudedProtrusion_1_FiniteDepth"; Profile.Dimensions holds the sketch dimensions. Both are variables
  (se_variables can set them).
* Feature.Name is writable; Feature.Reorder(target, insert_before); Model.RollToFeature(feature, True) rolls the
  model back (later features become igFeatureRolledBack) and rolling to the last feature rolls forward again.
* Patterns: Pattern.Profile.RectangularPatterns2d.Item(1) has XCount, YCount, XSpace, YSpace and
  CircularPatterns2d.Item(1) has Count, AngularSpacing; setting them updates the pattern at once (calling
  Profile.End afterwards leaves it in a warning state). Get/SetRectangularPatternData raise.
* Sketch geometry: Feature.GetProfiles() gives the profile; deleting its Dimensions, Lines2d, Circles2d and Arcs2d
  (in reverse), drawing new shapes and Profile.End(closed | nested) updates the feature and the features after it.
* Synchronous features have no editable extent or order: they change through their 3D dimensions and faces
  (sync_ops / se_sync_edit).
"""
from __future__ import annotations

import math

from win32com.client import dynamic

from solid_edge_mcp import sketch_dims
from solid_edge_mcp.inspect_ops import com_type, fmt, items, safe
from solid_edge_mcp.com_worker import error_text
from solid_edge_mcp.model_ops import (ARC_END, ARC_START, FEATURE_FAILED, FEATURE_OK, LINE_END, LINE_START,
                                      PROFILE_ALLOW_NESTED, PROFILE_CLOSED, SIDE, FaceFrame, _cross,
                                      _feature_by_name, _part, _scale, _status_name, _vec, body_summary,
                                      draw_shapes, drawing_view, failed_features, quiet, resolve_plane)
from solid_edge_mcp.sync_ops import feature_is_sync

IG_FINITE, IG_THROUGH_ALL, IG_360, IG_BOTH = 13, 16, 17, 6
EXTENT_NAMES = {13: "finite", 14: "to_next", 15: "from_to", 16: "through_all", 17: "full_360", 0: None}
SIDE_NAMES = {1: "reverse", 2: "normal", 3: "symmetric", 6: "symmetric"}
EXTRUDES = ("ExtrudedProtrusion", "ExtrudedCutout")
REVOLVES = ("RevolvedProtrusion", "RevolvedCutout")
ROLLED_BACK = 1216476314


def _ctype(f) -> str:
    """COM type name, normalised ("ThinWall" -> "Thinwall")."""
    t = com_type(f) or ""
    return {"thinwall": "Thinwall"}.get(t.lower(), t)


def _wrap(seq):
    return [dynamic.Dispatch(x) for x in (seq or ())]


def _table_var(d, v) -> dict:
    """A variable-table entry as feature info shows it."""
    out = {"name": safe(v, "DisplayName") or safe(v, "Name"), "value_si": safe(v, "Value")}
    ut = safe(v, "UnitsType")
    if ut:
        out["value"] = fmt(d, ut, out["value_si"])
    if safe(v, "Formula"):
        out["formula"] = safe(v, "Formula")
    return out


def _var(d, dim) -> dict | None:
    """A dimension of a feature or its sketch as the variable table has it; None when the table (and so
    se_variables) does not have it, like the circle a hole's own sketch is drawn with."""
    name = safe(dim, "DisplayName") or safe(dim, "Name")
    try:
        lst = d.Variables.Query(name, 2, 3, True)
        if safe(lst, "Count", 0):
            return {**_table_var(d, lst.Item(1)), "name": name, "value_si": safe(dim, "Value")}
    except Exception:  # noqa: BLE001
        pass
    return None


def _feature_dims(d, f) -> list[dict]:
    """The feature's own dimensions, then the variables Solid Edge names after it (Hole_1_Diameter,
    Hole_1_CounterBoreDiameter, ...), which GetDimensions leaves out."""
    try:
        _, arr = f.GetDimensions()
    except Exception:  # noqa: BLE001
        arr = ()
    out = [v for v in (_var(d, x) for x in _wrap(arr)) if v]
    have = {v["name"] for v in out}
    try:
        for _, v in items(d.Variables.Query(f"{safe(f, 'Name')}_*", 2, 3, True)):
            e = _table_var(d, v)
            if e["name"] not in have:
                have.add(e["name"])
                out.append(e)
    except Exception:  # noqa: BLE001
        pass
    return out


def _sketch_dims(d, f) -> list[dict]:
    try:
        _, profs = f.GetProfiles()
    except Exception:  # noqa: BLE001
        return []
    out = []
    for pr in _wrap(profs):
        out += [v for v in (_var(d, x) for _, x in items(pr.Dimensions)) if v]
    return out


def _extent(f, ctype: str, s: float, units: str) -> dict | None:
    out = {}
    for k, getter in (("direction1", "GetDirection1Extent"), ("direction2", "GetDirection2Extent")):
        try:
            t, side, value = getattr(f, getter)()
        except Exception:  # noqa: BLE001
            continue
        if not t:
            continue
        e = {"type": EXTENT_NAMES.get(t, t), "direction": SIDE_NAMES.get(side, side)}
        if t == IG_FINITE:
            if ctype in REVOLVES:
                e["angle_deg"] = round(math.degrees(value), 6)
            else:
                e[f"distance_{units}"] = round(value / s, 6)
        out[k] = e
    return out or None


def _params(f, ctype: str, s: float, units: str) -> dict:
    p = {}
    if ctype == "Round":
        try:
            _, radii = f.GetConstantRadii()
            p[f"radii_{units}"] = [round(r / s, 6) for r in radii]
        except Exception:  # noqa: BLE001
            pass
    elif ctype == "Chamfer":
        p[f"setback_{units}"] = round((safe(f, "ChamferSetbackValue1") or 0.0) / s, 6)
    elif ctype in ("Thinwall", "Rib"):
        p[f"thickness_{units}"] = round((safe(f, "Thickness") or 0.0) / s, 6)
        if ctype == "Thinwall":
            p["side"] = {4: "inside", 5: "outside"}.get(safe(f, "ThicknessSide"), safe(f, "ThicknessSide"))
    elif ctype == "Draft":
        try:
            _, angles = f.GetDraftAngles()
            p["angles_deg"] = [round(math.degrees(a), 6) for a in angles]
        except Exception:  # noqa: BLE001
            pass
    elif ctype == "Pattern":
        p.update(_pattern_params(f, s, units))
    elif ctype == "Hole":
        hd = safe(f, "HoleData")
        t = safe(f, "ExtentType")
        if hd is not None:
            ht = safe(hd, "HoleType")
            p["kind"] = HOLE_KINDS.get(ht, ht)
            p[f"diameter_{units}"] = round((safe(hd, "HoleDiameter") or 0.0) / s, 6)
            if ht == 34:
                p[f"counterbore_diameter_{units}"] = round((safe(hd, "CounterboreDiameter") or 0.0) / s, 6)
                p[f"counterbore_depth_{units}"] = round((safe(hd, "CounterboreDepth") or 0.0) / s, 6)
            elif ht == 35:
                p[f"countersink_diameter_{units}"] = round((safe(hd, "CountersinkDiameter") or 0.0) / s, 6)
                p["countersink_angle_deg"] = _deg(safe(hd, "CountersinkAngle"))
            if safe(hd, "TreatmentType") == 37:
                p["thread"] = safe(hd, "ThreadDescription")
        p["extent"] = EXTENT_NAMES.get(t, t)
        if t == IG_FINITE:
            p[f"depth_{units}"] = round((safe(f, "Depth") or 0.0) / s, 6)
            if hd is not None and safe(hd, "BottomAngle"):
                p["drill_point_angle_deg"] = _deg(safe(hd, "BottomAngle"))
    return p


HOLE_KINDS = {33: "simple", 34: "counterbore", 35: "countersink"}   # FeaturePropertyConstants, as se_hole's kind


def _deg(a):
    """An angle of hole data in degrees. They are stored the way they were written: degrees by se_hole, radians
    by Solid Edge's own hole command; no hole angle is as small as 3.2 degrees or as large as 3.2 radians."""
    if a is None:
        return None
    return round(float(a) if abs(a) > 3.2 else math.degrees(a), 6)


def _pattern2d(f):
    """('rectangular' | 'circular', the 2D pattern object) of an ordered pattern, or (None, None)."""
    pr = safe(f, "Profile")
    if pr is None:
        return None, None
    for kind, coll in (("rectangular", "RectangularPatterns2d"), ("circular", "CircularPatterns2d")):
        c = safe(pr, coll)
        if c is not None and safe(c, "Count", 0):
            return kind, c.Item(1)
    return None, None


def _circ_full(p2) -> bool:
    return abs((safe(p2, "AngularSpacing") or 0.0) * (safe(p2, "Count") or 0) - 2 * math.pi) < 1e-6


def _pattern_params(f, s: float, units: str) -> dict:
    kind, p2 = _pattern2d(f)
    if kind == "rectangular":
        return {"pattern": kind, "count_u": safe(p2, "XCount"), "count_v": safe(p2, "YCount"),
                f"spacing_u_{units}": round((safe(p2, "XSpace") or 0.0) / s, 6),
                f"spacing_v_{units}": round((safe(p2, "YSpace") or 0.0) / s, 6)}
    if kind == "circular":
        n, sp = safe(p2, "Count") or 0, safe(p2, "AngularSpacing") or 0.0
        total = sp * n if _circ_full(p2) else sp * (n - 1)
        return {"pattern": kind, "count": n, "angle_deg": round(math.degrees(total), 6),
                "spacing_deg": round(math.degrees(sp), 6)}
    return {}


EDITABLE = {"ExtrudedProtrusion": ["distance", "direction"], "ExtrudedCutout": ["distance", "direction", "through_all"],
            "RevolvedProtrusion": ["angle_deg", "direction"], "RevolvedCutout": ["angle_deg", "direction"],
            "Hole": ["distance"], "Round": ["size (radius)"], "Chamfer": ["size (setback)"],
            "Thinwall": ["size (thickness)"], "Rib": ["size (thickness)"], "Draft": ["angle_deg"],
            "Pattern": ["count_u", "count_v", "spacing_u", "spacing_v", "count", "angle_deg"]}
SKETCH_EDITABLE = EXTRUDES


def _editable(f, ctype: str) -> list[str]:
    """The se_features edit arguments that apply to this feature."""
    if ctype == "Hole":   # only a blind hole has a depth to change
        return ["distance"] if safe(f, "ExtentType") == IG_FINITE else []
    if ctype == "Pattern":
        kind, _ = _pattern2d(f)
        return {"rectangular": ["count_u", "count_v", "spacing_u", "spacing_v"],
                "circular": ["count", "angle_deg"]}.get(kind, [])
    return EDITABLE.get(ctype, [])


def feature_info(app, document, name: str, units: str = "mm") -> dict:
    s = _scale(units)
    d = _part(app, document)
    f = _feature_by_name(d, name)
    ctype = _ctype(f)
    out = {"document": safe(d, "Name"), "feature": safe(f, "Name"), "com_type": ctype,
           "status": _status_name(safe(f, "Status")), "suppressed": safe(f, "Suppress")}
    ext = _extent(f, ctype, s, units)
    if ext:
        out["extent"] = ext
    params = _params(f, ctype, s, units)
    if params:
        out["parameters"] = params
    out["dimensions"] = _feature_dims(d, f)
    sk = _sketch_dims(d, f)
    if sk:
        out["sketch_dimensions"] = sk
    if feature_is_sync(f):
        out["modeling_mode"] = "synchronous"
        out["edit"] = []
        out["note"] = ("a synchronous feature has no editable extent or sketch: change it with se_sync_edit (3D "
                       "dimensions: action 'dimensions' / 'set_dimension'; faces: 'move', 'rotate', 'radius', "
                       "'delete')")
        return out
    out["edit"] = _editable(f, ctype)
    if ctype in SKETCH_EDITABLE:
        out["edit_sketch"] = True
    out["note"] = ("change any listed dimension with se_variables action 'set' (name, value with units)"
                   + ("; se_features action 'edit' changes the extent/size arguments listed in 'edit'"
                      if out["edit"] else "")
                   + ("; action 'edit_sketch' redraws the sketch" if ctype in SKETCH_EDITABLE else ""))
    return out


def _apply_extent(f, t, side, value):
    f.ApplyDirection1Extent(t, side, value, None, 0)


def _sync_refused(f, what: str):
    if feature_is_sync(f):
        raise ValueError(f"{safe(f, 'Name')} is a synchronous feature: it can't be {what}. Change synchronous "
                         "geometry with se_sync_edit (3D dimensions or faces).")


FEATURE_WARNED = 1216476312  # igFeatureWarned: built, but not all of it (e.g. pattern instances off the body)


def _troubled(d) -> dict:
    """{feature name: status} of the features that failed or carry a warning."""
    out = {}
    for i in range(1, d.DesignEdgebarFeatures.Count + 1):
        f = d.DesignEdgebarFeatures.Item(i)
        st = safe(f, "Status")
        if st in (FEATURE_FAILED, FEATURE_WARNED):
            out[safe(f, "Name")] = st
    return out


def edit_feature(app, document, name: str, distance: float | None = None, direction: str | None = None,
                 through_all: bool | None = None, angle_deg: float | None = None, size: float | None = None,
                 units: str = "mm", count_u: int | None = None, count_v: int | None = None,
                 spacing_u: float | None = None, spacing_v: float | None = None, count: int | None = None) -> dict:
    s = _scale(units)
    if direction is not None and direction not in SIDE:
        raise ValueError("direction must be normal, reverse or symmetric")
    d = _part(app, document)
    f = _feature_by_name(d, name)
    ctype = _ctype(f)
    given = {k for k, v in (("distance", distance), ("direction", direction), ("through_all", through_all),
                            ("angle_deg", angle_deg), ("size", size), ("count_u", count_u), ("count_v", count_v),
                            ("spacing_u", spacing_u), ("spacing_v", spacing_v), ("count", count)) if v is not None}
    if not given:
        raise ValueError("give at least one of distance, direction, through_all, angle_deg, size (patterns: "
                         "count_u, count_v, spacing_u, spacing_v, count, angle_deg)")
    _sync_refused(f, "edited with action 'edit'")
    allowed = {e.split(" ")[0] for e in EDITABLE.get(ctype, [])}
    if not allowed:
        dims = [x["name"] for x in _feature_dims(d, f) + _sketch_dims(d, f)]
        raise ValueError(f"{name} is a {ctype}; its size can't be edited with action 'edit'. Change its dimensions "
                         f"with se_variables action 'set' instead: {dims}")
    extra = given - allowed
    if extra:
        raise ValueError(f"{name} is a {ctype}: {sorted(extra)} don't apply (editable: {EDITABLE[ctype]})")
    for k, v in (("distance", distance), ("size", size), ("spacing_u", spacing_u), ("spacing_v", spacing_v)):
        if v is not None and v <= 0:
            raise ValueError(f"{k} must be > 0")
    before = _troubled(d)

    if ctype in EXTRUDES or ctype in REVOLVES:
        old = f.GetDirection1Extent()
        t, side, value = old
        if direction is not None:
            side = SIDE[direction]
        elif side == IG_BOTH:
            side = SIDE["symmetric"]
        if ctype in EXTRUDES:
            if through_all:
                t, value = IG_THROUGH_ALL, 0.0
                side = IG_BOTH if side == SIDE["symmetric"] else side
            elif distance is not None:
                t, value = IG_FINITE, distance * s
            elif through_all is False and t == IG_THROUGH_ALL:
                raise ValueError("through_all=false needs a distance")
            elif t == IG_THROUGH_ALL and side == SIDE["symmetric"]:
                side = IG_BOTH
        else:
            if angle_deg is not None:
                if not 0 < angle_deg <= 360:
                    raise ValueError("angle_deg must be in (0, 360]")
                t, value = (IG_360, 2 * math.pi) if abs(angle_deg - 360) < 1e-9 else (IG_FINITE,
                                                                                      math.radians(angle_deg))
        apply, revert = (lambda: _apply_extent(f, t, side, value)), (lambda: _apply_extent(f, *old))
    elif ctype == "Hole":
        if safe(f, "ExtentType") != IG_FINITE:
            raise ValueError(f"{name} is not a finite-depth hole; re-create it with se_hole to change its extent")
        old = f.Depth
        apply, revert = (lambda: setattr(f, "Depth", distance * s)), (lambda: setattr(f, "Depth", old))
    elif ctype == "Round":
        n, old = f.GetConstantRadii()
        apply = lambda: f.SetConstantRadii(n, [size * s] * n)  # noqa: E731
        revert = lambda: f.SetConstantRadii(n, list(old))  # noqa: E731
    elif ctype == "Chamfer":
        old = f.ChamferSetbackValue1
        apply = lambda: setattr(f, "ChamferSetbackValue1", size * s)  # noqa: E731
        revert = lambda: setattr(f, "ChamferSetbackValue1", old)  # noqa: E731
    elif ctype in ("Thinwall", "Rib"):
        old = f.Thickness
        apply, revert = (lambda: setattr(f, "Thickness", size * s)), (lambda: setattr(f, "Thickness", old))
    elif ctype == "Pattern":
        apply, revert = _pattern_edit(f, name, s, count_u, count_v, spacing_u, spacing_v, count, angle_deg)
    elif ctype == "Draft":
        if not 0 < angle_deg < 89:
            raise ValueError("angle_deg must be in (0, 89)")
        n, old = f.GetDraftAngles()
        apply = lambda: f.SetDraftAngles(n, [math.radians(angle_deg)] * n)  # noqa: E731
        revert = lambda: f.SetDraftAngles(n, list(old))  # noqa: E731
    with quiet(app):
        try:
            apply()
        except Exception:
            try:
                revert()
            except Exception:  # noqa: BLE001
                pass
            raise
        status = safe(f, "Status")
        after = _troubled(d)
        new_fail = [n for n, st in after.items() if st == FEATURE_FAILED and before.get(n) != FEATURE_FAILED]
        new_warn = [n for n, st in after.items() if st == FEATURE_WARNED and n not in before]
        if status == FEATURE_FAILED or new_fail or new_warn:
            try:
                revert()
            except Exception:  # noqa: BLE001
                pass
            if status == FEATURE_FAILED or new_fail:
                raise ValueError(f"The change made {new_fail or [name]} fail, so it was undone. The new size may be "
                                 "too large for the neighbouring geometry, or a later feature depends on faces the "
                                 "change removes.")
            raise ValueError(f"The change left {new_warn} with a warning (igFeatureWarned: Solid Edge could not "
                             "build all of it), so it was undone. " +
                             ("Pattern instances that fall outside the body make nothing: lower the count or the "
                              "spacing so that every instance lands on the body." if ctype == "Pattern" else
                              "The new size may not fit the neighbouring geometry."))
    out = feature_info(app, document, name, units)
    out["body"] = body_summary(d, units)
    if name in after:
        out["warning"] = (f"{name} had a warning before this change and still has one ({_status_name(after[name])}): "
                          "Solid Edge does not build all of it")
    return out


def _pattern_edit(f, name, s, count_u, count_v, spacing_u, spacing_v, count, angle_deg):
    kind, p2 = _pattern2d(f)
    if kind is None:
        raise ValueError(f"{name} has no editable pattern layout (only rectangular and circular patterns made in "
                         "ordered mode can be edited); re-create it with se_pattern")
    if kind == "rectangular":
        wrong = [k for k, v in (("count", count), ("angle_deg", angle_deg)) if v is not None]
        if wrong:
            raise ValueError(f"{name} is a rectangular pattern: {wrong} apply to circular patterns "
                             "(use count_u, count_v, spacing_u, spacing_v)")
        props = ("XCount", "YCount", "XSpace", "YSpace")
        old = {k: getattr(p2, k) for k in props}
        new = dict(old)
        if count_u is not None:
            new["XCount"] = int(count_u)
        if count_v is not None:
            new["YCount"] = int(count_v)
        if new["XCount"] < 1 or new["YCount"] < 1 or new["XCount"] * new["YCount"] < 2:
            raise ValueError("count_u x count_v must give at least 2 instances")
        if spacing_u is not None:
            new["XSpace"] = spacing_u * s
        if spacing_v is not None:
            new["YSpace"] = spacing_v * s
    else:
        wrong = [k for k, v in (("count_u", count_u), ("count_v", count_v), ("spacing_u", spacing_u),
                                ("spacing_v", spacing_v)) if v is not None]
        if wrong:
            raise ValueError(f"{name} is a circular pattern: {wrong} apply to rectangular patterns "
                             "(use count, angle_deg)")
        props = ("AngularSpacing", "Count")  # spacing first: only a Count change rebuilds the pattern
        old = {k: getattr(p2, k) for k in props}
        full = _circ_full(p2)
        total = old["AngularSpacing"] * (old["Count"] if full else old["Count"] - 1)
        n = int(count) if count is not None else old["Count"]
        if n < 2:
            raise ValueError("count must be >= 2")
        if angle_deg is not None:
            if not 0 < angle_deg <= 360:
                raise ValueError("angle_deg must be in (0, 360]")
            total, full = math.radians(angle_deg), abs(angle_deg - 360) < 1e-9
        new = {"Count": n, "AngularSpacing": total / n if full else total / (n - 1)}

    def put(vals, check=False):
        if kind == "rectangular":
            for k in props:
                if getattr(p2, k) != vals[k]:
                    setattr(p2, k, vals[k])
            return
        n, sp = int(vals["Count"]), vals["AngularSpacing"]
        if n < p2.Count and sp > p2.AngularSpacing:
            # fewer copies, further apart: Solid Edge drops a spacing that takes the old count past a full turn,
            # so the count goes first
            p2.Count = n
        spacing_changed = abs(p2.AngularSpacing - sp) > 1e-12
        if spacing_changed:
            p2.AngularSpacing = sp
        if p2.Count != n:
            p2.Count = n
        elif spacing_changed:
            # a new AngularSpacing alone isn't applied until the count is set again; step to a count that stays
            # within a full turn
            other = n - 1 if n > 2 and (n + 1) * sp > 2 * math.pi + 1e-9 else n + 1
            p2.Count = other
            p2.Count = n
        if check and (p2.Count != n or abs(p2.AngularSpacing - sp) > 1e-9):
            got = (p2.Count, round(math.degrees(p2.AngularSpacing), 6))
            raise ValueError(f"Solid Edge did not take the new pattern layout (asked for {n} copies "
                             f"{round(math.degrees(sp), 6)} degrees apart, got {got[0]} copies {got[1]} degrees "
                             "apart), so the change was undone")
    return (lambda: put(new, True)), (lambda: put(old))


# ---------------------------------------------------------------- sketch geometry
class _PlaneStub:
    """Duck-typed reference plane (root point, normal, reference direction) for FaceFrame."""

    def __init__(self, o, n, u):
        self._o, self._n, self._u = o, n, u

    def GetRootPoint(self):
        return self._o

    def GetNormal(self):
        return self._n

    def GetReferenceDirection(self):
        return self._u


def _profile_frame(pr):
    """FaceFrame from the profile's own 2D axes: the coordinates the sketch was drawn in (model coordinates on
    planes parallel to a base plane, whose native origin is the model origin for base-plane sketches but the face
    centre for face sketches; u horizontal / v up the slope from the plane's root on inclined planes)."""
    o = list(pr.Convert2DCoordinate(0, 0))
    u, v = _vec(o, pr.Convert2DCoordinate(1, 0)), _vec(o, pr.Convert2DCoordinate(0, 1))
    n = _cross(u, v)
    return FaceFrame({"_normal": n, "_point": o, "id": None}, _PlaneStub(o, n, u), 0.0)


def _is_construction(pr, el) -> bool:
    try:
        return bool(pr.IsConstructionElement(el))
    except Exception:  # noqa: BLE001
        return False


def _geometry(pr) -> dict:
    """The profile's lines, arcs and circles in its native 2D coordinates, each with its construction flag (to
    restore them)."""
    g = {"lines": [], "arcs": [], "circles": []}
    for _, ln in items(pr.Lines2d):
        g["lines"].append((tuple(ln.GetStartPoint()), tuple(ln.GetEndPoint()), _is_construction(pr, ln)))
    for _, a in items(pr.Arcs2d):
        st, en = tuple(a.GetStartPoint()), tuple(a.GetEndPoint())
        if (safe(a, "SweepAngle") or 0.0) < 0:
            st, en = en, st
        g["arcs"].append((tuple(a.GetCenterPoint()), st, en, _is_construction(pr, a)))
    for _, c in items(pr.Circles2d):
        g["circles"].append((tuple(c.GetCenterPoint()), c.Radius, _is_construction(pr, c)))
    return g


def _clear(pr):
    for coll in ("Dimensions", "Relations2d", "Lines2d", "Arcs2d", "Circles2d"):
        c = safe(pr, coll)
        if c is None:
            continue
        for i in range(safe(c, "Count", 0), 0, -1):
            try:
                c.Item(i).Delete()
            except Exception:  # noqa: BLE001
                pass


def _restore(pr, g: dict):
    """Redraw saved geometry (construction elements as construction again: as ordinary lines they would cross the
    outline and make the profile invalid) and connect end points that meet. The old dimensions are not restored."""
    ends = []

    def made(el, construction):
        if construction:
            pr.ToggleConstruction(el)
        return el
    for a, b, cons in g["lines"]:
        ln = made(pr.Lines2d.AddBy2Points(*a, *b), cons)
        ends += [(ln, LINE_START, a), (ln, LINE_END, b)]
    for c, a, b, cons in g["arcs"]:
        arc = made(pr.Arcs2d.AddByCenterStartEnd(*c, *a, *b), cons)
        ends += [(arc, ARC_START, a), (arc, ARC_END, b)]
    for c, r, cons in g["circles"]:
        made(pr.Circles2d.AddByCenterRadius(*c, r), cons)
    for i, (o1, k1, p1) in enumerate(ends):
        for o2, k2, p2 in ends[i + 1:]:
            if o1 is not o2 and abs(p1[0] - p2[0]) < 1e-9 and abs(p1[1] - p2[1]) < 1e-9:
                try:
                    pr.Relations2d.AddKeypoint(o1, k1, o2, k2)
                except Exception:  # noqa: BLE001
                    pass


def _put_back(d, f, pr, old: dict, flags: int, failed_before: set) -> str | None:
    """Put the saved sketch back after a refused redraw. Returns None when the feature is as before, else why not."""
    why = None
    try:
        _clear(pr)
        _restore(pr, old)
        st = pr.End(flags)
        if st != 0:
            why = f"Profile.End returned {st}"
    except Exception as e:  # noqa: BLE001
        why = error_text(e)
    if why is None:
        left = [x["feature"] for x in failed_features(d) if x["feature"] not in failed_before]
        if safe(f, "Status") == FEATURE_FAILED or left:
            why = f"{left or [safe(f, 'Name')]} still fail"
    return why


def edit_sketch(app, document, name: str, shapes, constrain: bool = True, units: str = "mm") -> dict:
    s = _scale(units)
    d = _part(app, document)
    f = _feature_by_name(d, name)
    ctype = _ctype(f)
    _sync_refused(f, "redrawn (its sketch was consumed)")
    if ctype not in SKETCH_EDITABLE:
        raise ValueError(f"{name} is a {ctype}: only the sketches of extrudes and extruded cuts can be redrawn "
                         "(re-create other features, or change their dimensions with se_variables)")
    if not shapes:
        raise ValueError("shapes is empty: give the new closed shapes, as for se_extrude")
    try:
        _, profs = f.GetProfiles()
    except Exception as e:  # noqa: BLE001
        raise ValueError(f"{name}: Solid Edge doesn't give its sketch ({e})") from None
    profs = _wrap(profs)
    if len(profs) != 1:
        raise ValueError(f"{name} is built from {len(profs)} sketch profiles; only single-profile sketches can be "
                         "redrawn")
    pr = profs[0]
    fr = _profile_frame(pr)
    old = _geometry(pr)
    failed_before = {x["feature"] for x in failed_features(d)}
    flags = PROFILE_CLOSED | PROFILE_ALLOW_NESTED
    with quiet(app):
        _clear(pr)
        try:
            recs = draw_shapes(drawing_view(pr, fr), shapes, s)
            sk = sketch_dims.constrain(d, pr, fr, recs, s, resolve_plane) if constrain else None
            st = pr.End(flags)
            if st != 0 and sk is not None and sk.created:
                sketch_dims.rollback(sk)
                st = pr.End(flags)
            if st != 0:
                raise ValueError(f"The new sketch is not valid (Profile.End returned {st}): shapes must be closed "
                                 "loops that don't intersect each other.")
            new_fail = [x["feature"] for x in failed_features(d) if x["feature"] not in failed_before]
            if safe(f, "Status") == FEATURE_FAILED or new_fail:
                raise ValueError(f"The new sketch made {new_fail or [name]} fail: a cut must still intersect the "
                                 "body, and later features may depend on edges of the old shape.")
        except Exception as e:
            why = _put_back(d, f, pr, old, flags, failed_before)
            try:
                pr.Visible = False
            except Exception:  # noqa: BLE001
                pass
            if why is None:
                after = "The old sketch was restored (without its dimensions)."
            else:
                after = (f"The old sketch could NOT be put back ({why}): {name} is left with a broken sketch. Undo "
                         "in Solid Edge, or redraw it with edit_sketch.")
            raise ValueError(f"{e if isinstance(e, ValueError) else error_text(e)} {after}") from e
        try:
            pr.Visible = False
        except Exception:  # noqa: BLE001
            pass
    out = {"document": safe(d, "Name"), "feature": safe(f, "Name"), "status": _status_name(safe(f, "Status")),
           "shapes": len(shapes)}
    if sk is not None:
        out["sketch_dimensions"] = sk.dims
        if sk.notes:
            out["sketch_notes"] = sk.notes
    out["body"] = body_summary(d, units)
    return out


def rename_feature(app, document, name: str, new_name: str) -> dict:
    d = _part(app, document)
    f = _feature_by_name(d, name)
    new_name = (new_name or "").strip()
    if not new_name:
        raise ValueError("new_name is empty")
    if new_name.lower() != name.lower():
        for _, g in items(d.DesignEdgebarFeatures):
            if (safe(g, "Name") or "").lower() == new_name.lower():
                raise ValueError(f"A feature named {new_name!r} already exists")
    with quiet(app):
        f.Name = new_name
    return {"document": safe(d, "Name"), "renamed": name, "name": safe(f, "Name")}


def _order(d) -> list[str]:
    return [safe(f, "Name") for _, f in items(d.DesignEdgebarFeatures) if com_type(f) != "RefPlane"]


def reorder_feature(app, document, name: str, target: str, before: bool = True, units: str = "mm") -> dict:
    d = _part(app, document)
    f = _feature_by_name(d, name)
    tgt = _feature_by_name(d, target)
    if safe(f, "Name") == safe(tgt, "Name"):
        raise ValueError("target must be another feature")
    for g in (f, tgt):
        _sync_refused(g, "reordered (synchronous features have no order)")
    order = _order(d)
    i = order.index(safe(f, "Name"))
    nxt = order[i + 1] if i + 1 < len(order) else None
    prev = order[i - 1] if i > 0 else None
    failed_before = {x["feature"] for x in failed_features(d)}
    with quiet(app):
        try:
            f.Reorder(tgt, bool(before))
        except Exception as e:  # noqa: BLE001
            raise ValueError(f"Solid Edge refused to move {name} {'before' if before else 'after'} {target} ({e}). "
                             "A feature can't move above a feature it is built on (its sketch plane's face, the "
                             "features it patterns, ...).") from None
        new_fail = [x for x in failed_features(d) if x["feature"] not in failed_before]
        if new_fail:
            try:
                if nxt:
                    f.Reorder(_feature_by_name(d, nxt), True)
                elif prev:
                    f.Reorder(_feature_by_name(d, prev), False)
            except Exception:  # noqa: BLE001
                pass
            raise ValueError(f"Moving {name} made {[x['feature'] for x in new_fail]} fail, so it was moved back.")
    return {"document": safe(d, "Name"), "moved": name, "order": _order(d), "body": body_summary(d, units)}


def rollback(app, document, name: str | None = None, units: str = "mm") -> dict:
    d = _part(app, document)
    if d.Models.Count == 0:
        raise ValueError("The part has no features to roll back")
    model = d.Models.Item(1)
    feats = [f for _, f in items(d.DesignEdgebarFeatures) if com_type(f) != "RefPlane"]
    f = _feature_by_name(d, name) if name else feats[-1]
    if name:
        _sync_refused(f, "rolled to (synchronous features have no order)")
    elif feature_is_sync(f):
        ordered = [g for g in feats if not feature_is_sync(g)]
        if not ordered:
            raise ValueError("The part has only synchronous features; they have no order to roll back")
        f = ordered[-1]
    was = {safe(g, "Name") for g in feats if safe(g, "Status") == ROLLED_BACK}
    with quiet(app):
        model.RollToFeature(f, True)
    rolled = [safe(g, "Name") for g in feats if safe(g, "Status") == ROLLED_BACK]
    forward = [safe(g, "Name") for g in feats if safe(g, "Name") in was and safe(g, "Name") not in rolled]
    out = {"document": safe(d, "Name"), "rolled_to": safe(f, "Name"), "rolled_back": rolled,
           "rolled_forward": forward, "body": body_summary(d, units)}
    if rolled:
        out["note"] = ("new features are inserted after the rolled-to feature; roll forward with action 'rollback' "
                       "and no name")
    elif forward:
        out["note"] = f"rolled forward over {len(forward)} feature(s); the model is at its end"
    else:
        out["note"] = "the model was already at its end (nothing to roll forward)"
    return out


