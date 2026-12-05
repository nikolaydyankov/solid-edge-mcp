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
"""
from __future__ import annotations

import math

from win32com.client import dynamic

from solid_edge_mcp.inspect_ops import com_type, fmt, items, safe
from solid_edge_mcp.model_ops import (FEATURE_OK, SIDE, _feature_by_name, _part, _scale, _status_name, body_summary,
                                      quiet)

IG_FINITE, IG_THROUGH_ALL, IG_360, IG_BOTH = 13, 16, 17, 6
EXTENT_NAMES = {13: "finite", 14: "to_next", 15: "from_to", 16: "through_all", 17: "full_360", 0: None}
SIDE_NAMES = {1: "reverse", 2: "normal", 3: "symmetric", 6: "symmetric"}
EXTRUDES = ("ExtrudedProtrusion", "ExtrudedCutout")
REVOLVES = ("RevolvedProtrusion", "RevolvedCutout")
FAILED = 1216476311
ROLLED_BACK = 1216476314


def _ctype(f) -> str:
    """COM type name, normalised ("ThinWall" -> "Thinwall")."""
    t = com_type(f) or ""
    return {"thinwall": "Thinwall"}.get(t.lower(), t)


def _wrap(seq):
    return [dynamic.Dispatch(x) for x in (seq or ())]


def _var(d, dim) -> dict:
    name = safe(dim, "DisplayName") or safe(dim, "Name")
    out = {"name": name, "value_si": safe(dim, "Value")}
    try:
        lst = d.Variables.Query(name, 2, 3, True)
        if safe(lst, "Count", 0):
            v = lst.Item(1)
            ut = safe(v, "UnitsType")
            if ut:
                out["value"] = fmt(d, ut, out["value_si"])
            if safe(v, "Formula"):
                out["formula"] = safe(v, "Formula")
    except Exception:  # noqa: BLE001
        pass
    return out


def _feature_dims(d, f) -> list[dict]:
    try:
        _, arr = f.GetDimensions()
    except Exception:  # noqa: BLE001
        return []
    return [_var(d, x) for x in _wrap(arr)]


def _sketch_dims(d, f) -> list[dict]:
    try:
        _, profs = f.GetProfiles()
    except Exception:  # noqa: BLE001
        return []
    out = []
    for pr in _wrap(profs):
        out += [_var(d, x) for _, x in items(pr.Dimensions)]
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
    elif ctype == "Hole":
        hd = safe(f, "HoleData")
        if hd is not None:
            p[f"diameter_{units}"] = round((safe(hd, "HoleDiameter") or 0.0) / s, 6)
            if safe(hd, "TreatmentType") == 37:
                p["thread"] = safe(hd, "ThreadDescription")
        t = safe(f, "ExtentType")
        p["extent"] = EXTENT_NAMES.get(t, t)
        if t == IG_FINITE:
            p[f"depth_{units}"] = round((safe(f, "Depth") or 0.0) / s, 6)
    return p


EDITABLE = {"ExtrudedProtrusion": ["distance", "direction"], "ExtrudedCutout": ["distance", "direction", "through_all"],
            "RevolvedProtrusion": ["angle_deg", "direction"], "RevolvedCutout": ["angle_deg", "direction"],
            "Hole": ["distance"], "Round": ["size (radius)"], "Chamfer": ["size (setback)"],
            "Thinwall": ["size (thickness)"], "Rib": ["size (thickness)"], "Draft": ["angle_deg"]}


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
    out["edit"] = EDITABLE.get(ctype, [])
    out["note"] = ("change any listed dimension with se_variables action 'set' (name, value with units); "
                   "se_features action 'edit' changes the extent/size arguments listed in 'edit'")
    return out


def _failures(d) -> list[dict]:
    return [{"feature": safe(f, "Name"), "status": _status_name(safe(f, "Status"))}
            for _, f in items(d.DesignEdgebarFeatures) if safe(f, "Status") == FAILED]


def _apply_extent(f, t, side, value):
    f.ApplyDirection1Extent(t, side, value, None, 0)


def edit_feature(app, document, name: str, distance: float | None = None, direction: str | None = None,
                 through_all: bool | None = None, angle_deg: float | None = None, size: float | None = None,
                 units: str = "mm") -> dict:
    s = _scale(units)
    if direction is not None and direction not in SIDE:
        raise ValueError("direction must be normal, reverse or symmetric")
    d = _part(app, document)
    f = _feature_by_name(d, name)
    ctype = _ctype(f)
    given = {k for k, v in (("distance", distance), ("direction", direction), ("through_all", through_all),
                            ("angle_deg", angle_deg), ("size", size)) if v is not None}
    if not given:
        raise ValueError("give at least one of distance, direction, through_all, angle_deg, size")
    allowed = {e.split(" ")[0] for e in EDITABLE.get(ctype, [])}
    if not allowed:
        dims = [x["name"] for x in _feature_dims(d, f) + _sketch_dims(d, f)]
        raise ValueError(f"{name} is a {ctype}; its size can't be edited with action 'edit'. Change its dimensions "
                         f"with se_variables action 'set' instead: {dims}")
    extra = given - allowed
    if extra:
        raise ValueError(f"{name} is a {ctype}: {sorted(extra)} don't apply (editable: {EDITABLE[ctype]})")
    for k, v in (("distance", distance), ("size", size)):
        if v is not None and v <= 0:
            raise ValueError(f"{k} must be > 0")
    before = {x["feature"] for x in _failures(d)}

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
    elif ctype == "Draft":
        if not 0 < angle_deg < 89:
            raise ValueError("angle_deg must be in (0, 89)")
        n, old = f.GetDraftAngles()
        apply = lambda: f.SetDraftAngles(n, [math.radians(angle_deg)] * n)  # noqa: E731
        revert = lambda: f.SetDraftAngles(n, list(old))  # noqa: E731
    with quiet(app):
        apply()
        status = safe(f, "Status")
        new_fail = [x for x in _failures(d) if x["feature"] not in before]
        if status == FAILED or new_fail:
            try:
                revert()
            except Exception:  # noqa: BLE001
                pass
            raise ValueError(f"The change made {[x['feature'] for x in new_fail] or [name]} fail, so it was undone. "
                             "The new size may be too large for the neighbouring geometry, or a later feature "
                             "depends on faces the change removes.")
    out = feature_info(app, document, name, units)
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
    order = _order(d)
    i = order.index(safe(f, "Name"))
    nxt = order[i + 1] if i + 1 < len(order) else None
    prev = order[i - 1] if i > 0 else None
    failed_before = {x["feature"] for x in _failures(d)}
    with quiet(app):
        try:
            f.Reorder(tgt, bool(before))
        except Exception as e:  # noqa: BLE001
            raise ValueError(f"Solid Edge refused to move {name} {'before' if before else 'after'} {target} ({e}). "
                             "A feature can't move above a feature it is built on (its sketch plane's face, the "
                             "features it patterns, ...).") from None
        new_fail = [x for x in _failures(d) if x["feature"] not in failed_before]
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
    with quiet(app):
        model.RollToFeature(f, True)
    rolled = [safe(g, "Name") for g in feats if safe(g, "Status") == ROLLED_BACK]
    out = {"document": safe(d, "Name"), "rolled_to": safe(f, "Name"), "rolled_back": rolled,
           "body": body_summary(d, units)}
    out["note"] = ("new features are inserted after the rolled-to feature; roll forward with action 'rollback' "
                   "and no name" if rolled else "the model is at its end (nothing rolled back)")
    return out


