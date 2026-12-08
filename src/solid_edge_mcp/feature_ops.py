"""Hole features (simple / counterbore / countersink, optional thread), feature patterns (rectangular, circular)
and mirror copies. All functions run on the COM worker thread and take the Application as first argument.

Verified live on Solid Edge 2026 (see docs/guides/03-recipes-python.md):
* Holes are placed with Profile.Holes2d.Add(u, v) on a sketch plane (Profile.End(igProfileClosed)), then
  Model.Holes.AddFinite(profile, side, depth, holeData) / AddThroughAll(profile, side, holeData).
  side igLeft (1) drills against the plane normal (into the body below a top face), igRight (2) along it.
* HoleDataCollection.Add(type, diameter, ...) ignores most optional sizes (it falls back to the user's saved hole
  defaults even with IgnoreSavedDefaultValues), so sizes are set as HoleData properties instead. Angles are degrees.
* Threads are a treatment on a simple hole: TreatmentType = igTappedHole (37), Standard = "ISO Metric",
  Size = "M8" fills in the tap drill / minor diameter. The thread depth defaults to igFinite, 2 mm (drawing
  callout "M6 - 2 DEEP"). ThreadDepthMethod = igFull (99) is not taken (it reads back igNone and the 2 mm stay);
  igThroughAll (16), set before the hole is made, threads a through hole all the way (callout "M6"); a blind
  hole gets igFinite with the hole depth. Changing the HoleData of an existing hole does not reach the callout.
  Unknown sizes are accepted silently (e.g. "M7.3" -> a 0.25 mm hole), so the result is validated.
  HoleType = igTappedHole itself is turned into a counterdrill hole.
* Patterns: Patterns.AddByRectangularEx / AddByCircularEx with PatternType seSmartPattern (0). The default fast
  pattern fails as soon as copies leave the parent's immediate neighbourhood. Directions are the plane's +u / +v
  (same axes as sketches). AngleSpacing is radians; AxisPoint is a 3D point.
* MirrorCopies.Add(plane, n, [features]).
* Synchronous parts: Holes.AddSync(n, [profiles], side, igThroughAll 16 / igFinite 13, depth, holeData) takes all
  the position profiles at once (the ordered Holes.Add* make a hole feature that cuts nothing there);
  MirrorCopies.AddSync(n, [features], plane, False); patterns use the ordered calls. A synchronous feature that
  leaves the body unchanged is removed and reported as failed.
"""
from __future__ import annotations

import math
import re

import pywintypes

from solid_edge_mcp.inspect_ops import safe
from solid_edge_mcp.model_ops import (FEATURE_OK, IG_LEFT, IG_RIGHT, PROFILE_CLOSED, _feature_by_name, _part, _pt,
                                      _scale, _status_name, _Undo, body_summary, drawing_view, face_aligned_axis,
                                      find_face, is_face_spec, is_sync, plane_info, quiet, resolve_plane,
                                      sketch_plane, sync_finish, sync_snapshot)

# FeaturePropertyConstants
HOLE_TYPES = {"simple": 33, "counterbore": 34, "countersink": 35}
IG_TAPPED, IG_FULL, IG_FINITE, IG_THROUGH_ALL = 37, 99, 13, 16
SMART_PATTERN, FIXED_OFFSET = 0, 2


def _refused(create):
    try:
        return create()
    except pywintypes.com_error as e:
        raise ValueError(f"Solid Edge refused to create the copies ({e.args[1] if len(e.args) > 1 else e}). A known "
                         "cause: a hole made from several positions in one se_hole call cannot be patterned or "
                         "mirrored; pattern a single-position hole instead, or give all positions in se_hole.") from None


def _pattern_plane(d, plane):
    """Plane for pattern directions. A face parallel to a base plane stands for that base plane (same directions and
    the same model coordinates for the center)."""
    if not is_face_spec(plane):
        return resolve_plane(d, plane)
    _, info = find_face(d, plane)
    axis = face_aligned_axis(info["_normal"])
    if axis is None:
        raise ValueError("patterns on inclined faces are not supported; use a base plane or a reference plane "
                         "parallel to the face")
    return resolve_plane(d, ("right", "front", "top")[axis])


def _to_3d(d, pl, uv):
    """Model coordinates of a point given in a plane's sketch (u, v) coordinates (meters)."""
    ps = d.ProfileSets.Add()
    try:
        return list(ps.Profiles.Add(pl).Convert2DCoordinate(*uv))
    finally:
        try:
            ps.Delete()
        except Exception:  # noqa: BLE001
            pass


def _hide(ps):
    for i in range(1, ps.Profiles.Count + 1):
        try:
            ps.Profiles.Item(i).Visible = False
        except Exception:  # noqa: BLE001
            pass


def _check(d, undo: _Undo, feature, hint: str):
    status = safe(feature, "Status")
    if status is not None and status != FEATURE_OK:
        name = safe(feature, "Name")
        undo.add(feature)
        undo.rollback()
        raise ValueError(f"Solid Edge created {name} but it failed ({_status_name(status)}); it was removed. {hint}")


# ---------------------------------------------------------------- holes
def _hole_data(d, undo, kind, diameter, s, counterbore_diameter, counterbore_depth, countersink_diameter,
               countersink_angle, drill_point_angle, thread, thread_standard, thread_depth, hole_depth=None):
    if kind not in HOLE_TYPES:
        raise ValueError(f"kind must be one of {sorted(HOLE_TYPES)}")
    if thread is None and not diameter:
        raise ValueError("diameter is required (or give thread, e.g. 'M8')")
    if thread is not None and kind != "simple":
        raise ValueError("threads are only supported on simple holes")
    hd = d.HoleDataCollection.Add(HOLE_TYPES[kind], (diameter or 8.0) * s)
    try:
        undo.add(hd)
    except Exception:  # noqa: BLE001
        pass
    if kind == "counterbore":
        if not counterbore_diameter or not counterbore_depth:
            raise ValueError("counterbore needs counterbore_diameter and counterbore_depth")
        if counterbore_diameter <= diameter:
            raise ValueError("counterbore_diameter must be larger than diameter")
        hd.CounterboreDiameter = counterbore_diameter * s
        hd.CounterboreDepth = counterbore_depth * s
    elif kind == "countersink":
        if not countersink_diameter:
            raise ValueError("countersink needs countersink_diameter")
        if countersink_diameter <= diameter:
            raise ValueError("countersink_diameter must be larger than diameter")
        hd.CountersinkDiameter = countersink_diameter * s
        hd.CountersinkAngle = float(countersink_angle)
    if drill_point_angle:
        hd.BottomAngle = float(drill_point_angle)
    out = {"type": kind}
    if thread is not None:
        hd.Standard = thread_standard
        hd.TreatmentType = IG_TAPPED
        hd.Size = thread
        nominal = float(safe(hd, "ThreadNominalDiameter", 0.0) or 0.0)
        m = re.match(r"^M(\d+(?:\.\d+)?)", thread.strip(), re.I)
        if (safe(hd, "Size") or "") != thread or nominal <= 0 or (m and abs(nominal * 1000 - float(m.group(1))) > 0.01):
            raise ValueError(f"{thread!r} is not a size in the {thread_standard!r} thread table (Solid Edge resolved "
                             f"it to {safe(hd, 'ThreadDescription')!r}); use e.g. 'M3', 'M8', 'M10'")
        if thread_depth:
            hd.ThreadDepthMethod = IG_FINITE
            hd.ThreadDepth = thread_depth * s
        elif hole_depth:
            # igFull reads back igNone on a blind hole and keeps the 2 mm default thread depth (also in hole
            # callouts): thread the whole hole depth explicitly
            hd.ThreadDepthMethod = IG_FINITE
            hd.ThreadDepth = hole_depth * s
        else:
            hd.ThreadDepthMethod = IG_THROUGH_ALL   # a through hole: threaded all the way
        out.update(thread=safe(hd, "ThreadDescription"), thread_standard=thread_standard,
                   tap_drill=round(float(safe(hd, "ThreadMinorDiameter", 0.0)) / s, 4),
                   thread_depth="full" if not thread_depth else thread_depth)
    out["diameter"] = round(float(safe(hd, "HoleDiameter", 0.0)) / s, 4)
    if kind == "counterbore":
        out.update(counterbore_diameter=counterbore_diameter, counterbore_depth=counterbore_depth)
    if kind == "countersink":
        out.update(countersink_diameter=countersink_diameter, countersink_angle=countersink_angle)
    if drill_point_angle:
        out["drill_point_angle"] = drill_point_angle
    return hd, out


def hole(app, document, positions, diameter: float | None = None, plane="top", offset: float = 0.0,
         depth: float | None = None, direction: str = "auto", kind: str = "simple",
         counterbore_diameter: float | None = None, counterbore_depth: float | None = None,
         countersink_diameter: float | None = None, countersink_angle: float = 90.0,
         drill_point_angle: float | None = None, thread: str | None = None, thread_standard: str = "ISO Metric",
         thread_depth: float | None = None, units: str = "mm") -> dict:
    s = _scale(units)
    if direction not in ("auto", "normal", "reverse"):
        raise ValueError("direction must be auto, normal or reverse")
    if not positions:
        raise ValueError("positions must list at least one [u, v] point")
    pts = [_pt(p, s, f"positions[{i}]") for i, p in enumerate(positions)]
    if depth is not None and depth <= 0:
        raise ValueError("depth must be > 0 (omit it for a through-all hole)")
    d = _part(app, document)
    if d.Models.Count == 0:
        raise ValueError("The part has no body yet; create one (se_extrude) before adding holes.")
    model = d.Models.Item(1)
    sync = is_sync(d)
    sides = {"reverse": [IG_LEFT], "normal": [IG_RIGHT], "auto": [IG_LEFT, IG_RIGHT]}[direction]
    with quiet(app):
        undo = _Undo()
        try:
            last = tries = None
            for side in sides:
                # Everything of one attempt is rolled back before the next direction is tried, and rebuilt: deleting
                # a failed hole also disconnects its HoleData and its (offset) sketch plane.
                tries = _Undo()
                # hole data first: it validates the arguments, and an orphaned face plane can't be deleted
                hd, data = _hole_data(d, tries, kind, diameter, s, counterbore_diameter, counterbore_depth,
                                      countersink_diameter, countersink_angle, drill_point_angle, thread,
                                      thread_standard, thread_depth, depth)
                pl, fr = sketch_plane(d, tries, plane, offset, s)
                ps = tries.add(d.ProfileSets.Add())
                pr = ps.Profiles.Add(pl)
                view = drawing_view(pr, fr)
                for u, v in pts:
                    view.Holes2d.Add(u, v)
                info = plane_info(view, pl, fr)
                st = pr.End(PROFILE_CLOSED)
                if st != 0:
                    tries.rollback()
                    raise ValueError(f"Hole profile is not valid (Profile.End returned {st})")
                # End() splits the points into one profile each and a hole only drills its own profile; the other
                # points are added as a user-defined pattern of that hole, which merges into the same feature.
                profiles = [ps.Profiles.Item(i) for i in range(1, ps.Profiles.Count + 1)]
                if sync:
                    snap = sync_snapshot(d)
                    feat = model.Holes.AddSync(len(profiles), profiles, side,
                                               IG_FINITE if depth is not None else IG_THROUGH_ALL,
                                               depth * s if depth is not None else 0.0, hd)
                    try:
                        sync_finish(d, _Undo(), feat, snap, units)
                    except ValueError:  # nothing drilled: try the other direction
                        last = (safe(feat, "Name"), "the body did not change")
                        tries.rollback()
                        continue
                    undo.objs += tries.objs
                    data.update(count=len(pts), depth="through all" if depth is None else depth,
                                direction="reverse" if side == IG_LEFT else "normal")
                    return {"document": safe(d, "Name"), "feature": safe(feat, "Name"), "kind": "hole",
                            "status": _status_name(safe(feat, "Status")), "modeling_mode": "synchronous",
                            "hole": data, "sketch_plane": info, "body": body_summary(d, units)}
                feat = (model.Holes.AddFinite(profiles[0], side, depth * s, hd) if depth is not None
                        else model.Holes.AddThroughAll(profiles[0], side, hd))
                status = safe(feat, "Status")
                failed = feat
                if (status is None or status == FEATURE_OK) and len(profiles) > 1:
                    tries.add(feat)
                    failed = model.UserDefinedPatterns.AddByProfiles(len(profiles), profiles, feat)
                    status = safe(failed, "Status")
                if status is None or status == FEATURE_OK:
                    undo.objs += tries.objs
                    _hide(ps)
                    data.update(count=len(pts), depth="through all" if depth is None else depth,
                                direction="reverse" if side == IG_LEFT else "normal")
                    return {"document": safe(d, "Name"), "feature": safe(feat, "Name"), "kind": "hole",
                            "status": _status_name(status), "hole": data, "sketch_plane": info,
                            "body": body_summary(d, units)}
                last = (safe(failed, "Name"), _status_name(status))
                tries.add(failed)
                tries.rollback()
            raise ValueError(f"Solid Edge created {last[0]} but it failed ({last[1]}); it was removed. The holes must "
                             "start on or above the body and go into it, and must not coincide with or just touch "
                             "existing holes: check the plane/offset, the positions and the direction.")
        except Exception:
            if tries is not None:
                tries.rollback()
            undo.rollback()
            raise


# ---------------------------------------------------------------- patterns & mirror
def _features(d, names):
    if not names:
        raise ValueError("features must name at least one feature (see se_features)")
    return [_feature_by_name(d, n) for n in names]


def pattern(app, document, features: list[str], kind: str = "rectangular", plane="top",
            count_u: int = 2, count_v: int = 1, spacing_u: float | None = None, spacing_v: float | None = None,
            count: int | None = None, angle_deg: float = 360.0, center=None, units: str = "mm") -> dict:
    s = _scale(units)
    d = _part(app, document)
    feats = _features(d, features)
    P = d.Models.Item(1).Patterns
    undo = _Undo()
    snap = sync_snapshot(d)
    with quiet(app):
        try:
            pl = _pattern_plane(d, plane)
            if kind == "rectangular":
                if count_u < 1 or count_v < 1 or count_u * count_v < 2:
                    raise ValueError("count_u x count_v must give at least 2 instances")
                if ((count_u > 1 and not (spacing_u and spacing_u > 0))
                        or (count_v > 1 and not (spacing_v and spacing_v > 0))):
                    raise ValueError("spacing_u / spacing_v are required (> 0) for directions with count > 1; "
                                     "copies go along +u / +v, so to go the other way pattern from the other end")
                feat = _refused(lambda: P.AddByRectangularEx(len(feats), feats, pl, int(count_u), int(count_v),
                                            (spacing_u or 1.0) * s, (spacing_v or 1.0) * s, 0.0, FIXED_OFFSET, 1,
                                            SMART_PATTERN))
                info = {"kind": "rectangular", "count_u": count_u, "count_v": count_v, "spacing_u": spacing_u,
                        "spacing_v": spacing_v, "instances": count_u * count_v}
            elif kind == "circular":
                if not count or count < 2:
                    raise ValueError("count (>= 2) is required for a circular pattern")
                if center is None:
                    raise ValueError("center [u, v] (the rotation axis, in the plane's sketch coordinates) is required")
                if not 0 < angle_deg <= 360:
                    raise ValueError("angle_deg must be in (0, 360]")
                full = abs(angle_deg - 360) < 1e-9
                spacing = math.radians(angle_deg / count if full else angle_deg / (count - 1))
                axis = _to_3d(d, pl, _pt(center, s, "center"))
                feat = _refused(lambda: P.AddByCircularEx(len(feats), feats, pl, int(count), spacing, axis,
                                                          FIXED_OFFSET, 1, not full, SMART_PATTERN))
                info = {"kind": "circular", "count": count, "angle_deg": angle_deg,
                        "spacing_deg": round(math.degrees(spacing), 6), "center": list(center)}
            else:
                raise ValueError("kind must be rectangular or circular")
            _check(d, undo, feat, "Pattern copies must stay on the body (check spacing/center against the part, and "
                                  "that the plane is parallel to the features' sketch plane).")
            sync_finish(d, undo, feat, snap, units)
            return {"document": safe(d, "Name"), "feature": safe(feat, "Name"), "kind": "pattern",
                    "status": _status_name(safe(feat, "Status")), "pattern": {**info, "features": features},
                    "body": body_summary(d, units)}
        except Exception:
            undo.rollback()
            raise


def mirror(app, document, features: list[str], plane="right", offset: float = 0.0, units: str = "mm") -> dict:
    s = _scale(units)
    d = _part(app, document)
    feats = _features(d, features)
    undo = _Undo()
    snap = sync_snapshot(d)
    with quiet(app):
        try:
            pl, _ = sketch_plane(d, undo, plane, offset, s)
            mc = d.Models.Item(1).MirrorCopies
            feat = _refused(lambda: mc.AddSync(len(feats), feats, pl, False) if snap is not None
                            else mc.Add(pl, len(feats), feats))
            _check(d, undo, feat, "The mirrored copies must touch the body.")
            sync_finish(d, undo, feat, snap, units)
            return {"document": safe(d, "Name"), "feature": safe(feat, "Name"), "kind": "mirror",
                    "status": _status_name(safe(feat, "Status")),
                    # base planes and new parallel planes have no name: say which plane was asked for
                    "mirror_plane": safe(pl, "Name") or (f"{plane}, offset {offset:g} {units}" if offset
                                                         else str(plane)),
                    "features": features, "body": body_summary(d, units)}
        except Exception:
            undo.rollback()
            raise
