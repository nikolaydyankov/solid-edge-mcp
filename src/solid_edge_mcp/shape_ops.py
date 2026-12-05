"""Shell (thin wall), draft, rib, loft and sweep features. All functions run on the COM worker thread and take the
Application as first argument.

Verified live on Solid Edge 2026 (see docs/guides/03-recipes-python.md):
* Thinwalls.Add(igInside/igOutside, thickness, [open faces]) hollows the body; the open faces are removed.
* Drafts.Add(plane, n, [faces], [angles rad], igInside/igOutside): plane is a RefPlane or a planar Face (the neutral
  plane). igInside makes the part grow going along the plane's normal, igOutside makes it shrink; draft_side()
  picks the one that tapers the part inward away from the plane, towards the side the body lies on.
* Ribs.Add(open profile, igExtend, igThkNormalToProfilePlane, material side, igSymmetric, thickness): the material
  side (igLeft / igRight of the line) that reaches the body depends on the line direction, so both are tried.
  The profile is ended with validation 0 (open).
* Lofts: LoftedProtrusions/LoftedCutouts.AddSimple(n, profiles, [igProfileBasedCrossSection]*n, origins, igLeft,
  igNone, igNone); Models.AddLoftedProtrusion(...) for a base feature. Origins are a vertex per section in the
  profile's 2D coordinates (0 for circles); matching origins keep the loft from twisting.
* Sweeps: SweptProtrusions/SweptCutouts.Add(1, [path], [igProfileBased...], 1, [section], [...], [0], 0, igLeft,
  igNone, 0, None, igNone, 0, None); Models.AddSweptProtrusion(...) for a base feature. The path is an open profile.
* Loft/sweep origins must be a VARIANT array of VARIANTs (a [u, v] array per section, 0 for circles): a plain
  list of [u, v] lists goes over as a 2D array, and a loft between two polygons then fails with E_FAIL.
* Loft guide curves: the trailing NumGuideCurves, [open profiles] arguments of AddSimple / AddLoftedProtrusion; a
  guide runs from section to section through their outlines. Sweeps take several sections along one path.
* Helix: the section and the axis line share one profile (SetAxisOfRevolution), as for a revolve.
  Models.AddFiniteBaseHelix / HelixProtrusions.AddFinite / HelixCutouts.AddFinite(axis, igStart, 1, [profile],
  side, height, pitch, turns, igRight/igLeft); the *Sync variants take the same arguments in synchronous parts.
* Synchronous parts: draft, rib, loft, sweep and shell work with the same calls, but the shell's open faces must be
  a face collection (Body.CreateCollection(1, n, faces)); a list makes Solid Edge throw.
* External threads (Threads.Add on a cylinder) are refused with E_INVALIDARG for every argument form tried (lists,
  typed VARIANT arrays, raw Invoke, nested arrays, edges as ends, all HoleData settings); not supported.
"""
from __future__ import annotations

import math

import pythoncom
from win32com.client import VARIANT

from solid_edge_mcp.inspect_ops import safe
from solid_edge_mcp.model_ops import (ARC_END, ARC_START, FEATURE_OK, LINE_END, LINE_START, PROFILE_ALLOW_NESTED,
                                      PROFILE_CLOSED, _part, _profile, _pt, _scale, _status_name, _Undo,
                                      body_summary, draw_shapes, drawing_view, find_face, is_face_spec, is_sync,
                                      plane_info, quiet, resolve_plane, sketch_plane, sync_finish, sync_snapshot)

IG_LEFT, IG_RIGHT, IG_SYMMETRIC, IG_INSIDE, IG_OUTSIDE = 1, 2, 3, 4, 5
IG_EXTEND, IG_THK_NORMAL = 9, 12
IG_NONE, PROFILE_BASED = 44, 48
IG_START = 29


# ---------------------------------------------------------------- helpers
def resolve_faces(d, specs) -> list:
    """Body faces for a list of ids (se_list_faces) or specs ("face:<id>", "face:+x"); any geometry for ids."""
    from solid_edge_mcp.asm_ops import _face_raw, _faces_of  # local: asm_ops imports model_ops

    if d.Models.Count == 0:
        raise ValueError("The part has no body yet")
    by_id = None
    out = []
    for spec in specs:
        key = str(spec).strip()
        if key.lower().startswith("face:") and not key[5:].strip().lstrip("-").isdigit():
            out.append(find_face(d, key)[0])
            continue
        fid = key[5:].strip() if key.lower().startswith("face:") else key
        if not fid.lstrip("-").isdigit():
            raise ValueError(f"face {spec!r}: use a face id from se_list_faces, 'face:<id>' or 'face:+x/-x/+y/-y/+z/-z'")
        if by_id is None:
            by_id = {safe(f, "ID"): f for f in _faces_of(d)}
        f = by_id.get(int(fid))
        if f is None:
            raise ValueError(f"No face with id {fid} on the body (ids come from se_list_faces and change when the "
                             "topology changes)")
        out.append(f)
    return out


def _check(undo: _Undo, feature, hint: str):
    status = safe(feature, "Status")
    if status is not None and status != FEATURE_OK:
        name = safe(feature, "Name")
        undo.add(feature)
        undo.rollback()
        raise ValueError(f"Solid Edge created {name} but it failed ({_status_name(status)}); it was removed. {hint}")
    return status


def _result(d, feat, kind: str, units: str, dims3d=None, **extra) -> dict:
    out = {"document": safe(d, "Name"), "feature": safe(feat, "Name"), "kind": kind,
           "status": _status_name(safe(feat, "Status")), **extra}
    if dims3d is not None:
        out["modeling_mode"] = "synchronous"
        if dims3d:
            out["dimensions"] = dims3d
    out["body"] = body_summary(d, units)
    return out


def _origins(origins):
    """Loft/sweep origins as a VARIANT array of VARIANTs ([u, v] doubles per section, 0 for circles)."""
    return VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_VARIANT,
                   [VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, o) if isinstance(o, (list, tuple))
                    else VARIANT(pythoncom.VT_I4, int(o)) for o in origins])


def _hide(profiles):
    for pr in profiles:
        try:
            pr.Visible = False
        except Exception:  # noqa: BLE001
            pass


def _open_path(view, path: dict, s: float):
    """Draw an open chain of line/arc segments ({"start": [u,v], "segments": [{"line_to"}, {"arc_to", "center",
    "clockwise"}]}) and connect it; a path ending at its start is closed."""
    if not isinstance(path, dict):
        raise ValueError('path must be {"start": [u, v], "segments": [...]}')
    cur = start = _pt(path.get("start"), s, "path.start")
    segs = list(path.get("segments") or [])
    if not segs:
        raise ValueError("path needs at least one segment")
    elems = []
    for i, seg in enumerate(segs):
        if "line_to" in seg:
            nxt = _pt(seg["line_to"], s, f"path.segments[{i}].line_to")
            if math.dist(cur, nxt) < 1e-9:
                raise ValueError(f"path.segments[{i}] has zero length")
            elems.append((view.Lines2d.AddBy2Points(*cur, *nxt), LINE_START, LINE_END))
        elif "arc_to" in seg:
            nxt = _pt(seg["arc_to"], s, f"path.segments[{i}].arc_to")
            c = _pt(seg.get("center"), s, f"path.segments[{i}].center")
            r1, r2 = math.dist(c, cur), math.dist(c, nxt)
            if abs(r1 - r2) > 1e-6 * max(1.0, r1):
                raise ValueError(f"path.segments[{i}]: start and end are not equidistant from center "
                                 f"({r1 / s:g} vs {r2 / s:g})")
            if seg.get("clockwise"):
                elems.append((view.Arcs2d.AddByCenterStartEnd(*c, *nxt, *cur), ARC_END, ARC_START))
            else:
                elems.append((view.Arcs2d.AddByCenterStartEnd(*c, *cur, *nxt), ARC_START, ARC_END))
        else:
            raise ValueError(f"path.segments[{i}] needs line_to or arc_to")
        cur = nxt
    rel = view.Relations2d
    for (a, _, a_end), (b, b_start, _) in zip(elems, elems[1:]):
        rel.AddKeypoint(a, a_end, b, b_start)
    if len(elems) > 1 and math.dist(cur, start) < 1e-9:
        rel.AddKeypoint(elems[-1][0], elems[-1][2], elems[0][0], elems[0][1])
    return elems


def _sketch(d, undo: _Undo, spec: dict, s: float, what: str):
    """Profile on spec["plane"] (+ spec["offset"]): returns (profile, view, plane info)."""
    if not isinstance(spec, dict):
        raise ValueError(f"{what} must be an object with plane, offset and shapes/segments")
    pl, fr = sketch_plane(d, undo, spec.get("plane", "top"), float(spec.get("offset", 0.0) or 0.0), s)
    ps = undo.add(d.ProfileSets.Add())
    pr = ps.Profiles.Add(pl)
    view = drawing_view(pr, fr)
    return pr, view, (pl, fr)


def _closed_section(d, undo: _Undo, spec: dict, s: float, what: str):
    """One closed loop on a plane. Returns (profile, origin for loft/sweep, plane info)."""
    pr, view, (pl, fr) = _sketch(d, undo, spec, s, what)
    shapes = spec.get("shapes")
    if not shapes or len(shapes) != 1:
        raise ValueError(f"{what} needs exactly one closed shape in 'shapes'")
    recs = draw_shapes(view, shapes, s)
    info = plane_info(view, pl, fr)
    st = pr.End(PROFILE_CLOSED | PROFILE_ALLOW_NESTED)
    if st != 0:
        raise ValueError(f"{what}: the shape is not a valid closed profile (Profile.End returned {st})")
    if recs[0]["type"] == "circle":
        origin = 0
    else:
        coll = pr.Lines2d if pr.Lines2d.Count else pr.Arcs2d
        p = coll.Item(1).GetStartPoint()
        origin = [float(p[0]), float(p[1])]
    return pr, origin, info


def _path_profile(d, undo: _Undo, spec: dict, s: float, what: str):
    pr, view, (pl, fr) = _sketch(d, undo, spec, s, what)
    _open_path(view, spec, s)
    info = plane_info(view, pl, fr)
    st = pr.End(0)
    if st != 0:
        raise ValueError(f"{what}: the path is not a valid open chain (Profile.End returned {st}); consecutive "
                         "segments must share their end points")
    return pr, info


# ---------------------------------------------------------------- shell & draft
def shell(app, document, thickness: float, open_faces=None, side: str = "inside", units: str = "mm") -> dict:
    s = _scale(units)
    if not thickness or thickness <= 0:
        raise ValueError("thickness must be > 0")
    if side not in ("inside", "outside"):
        raise ValueError("side must be inside or outside")
    d = _part(app, document)
    faces = resolve_faces(d, open_faces or [])
    model = d.Models.Item(1)
    undo = _Undo()
    snap = sync_snapshot(d)
    with quiet(app):
        try:
            ig = IG_INSIDE if side == "inside" else IG_OUTSIDE
            if faces and snap is not None:  # synchronous: a face collection (a list makes Solid Edge throw)
                feat = model.Thinwalls.Add(ig, thickness * s, model.Body.CreateCollection(1, len(faces), faces))
            elif faces:
                feat = model.Thinwalls.Add(ig, thickness * s, faces)
            else:
                feat = model.Thinwalls.Add(ig, thickness * s)
            _check(undo, feat, "The wall may be too thick for the part (walls must not overlap), or an open face "
                               "would cut off part of the body.")
            dims3d = sync_finish(d, undo, feat, snap, units)
        except Exception:
            undo.rollback()
            raise
    return _result(d, feat, "shell", units, dims3d, thickness=thickness, side=side, open_faces=len(faces))


def draft_side(d, plane_obj, normal, point, taper: str) -> int:
    """igInside / igOutside so that the faces taper inward away from the neutral plane, towards the body's side."""
    mn, mx = d.Models.Item(1).Body.GetRange()
    centre = [(a + b) / 2 for a, b in zip(mn, mx)]
    along = sum((c - p) * n for c, p, n in zip(centre, point, normal))
    inward = IG_OUTSIDE if along >= 0 else IG_INSIDE
    return inward if taper == "inward" else (IG_INSIDE if inward == IG_OUTSIDE else IG_OUTSIDE)


def draft(app, document, faces, angle_deg: float, plane="top", taper: str = "inward", units: str = "mm") -> dict:
    from solid_edge_mcp.asm_ops import _face_raw

    if not faces:
        raise ValueError("faces must list the faces to draft (ids from se_list_faces or 'face:+x')")
    if not 0 < angle_deg < 89:
        raise ValueError("angle_deg must be in (0, 89)")
    if taper not in ("inward", "outward"):
        raise ValueError("taper must be inward or outward")
    d = _part(app, document)
    if d.Models.Count == 0:
        raise ValueError("The part has no body yet")
    if is_face_spec(plane):
        pl_obj, info = find_face(d, plane)
        normal, point = info["_normal"], info["_point"]
    else:
        pl_obj = resolve_plane(d, plane)
        normal, point = list(pl_obj.GetNormal()), list(pl_obj.GetRootPoint())
    flist = resolve_faces(d, faces)
    for f in flist:
        fi = _face_raw(f)
        if fi.get("_normal") and abs(sum(a * b for a, b in zip(fi["_normal"], normal))) > 0.9999:
            raise ValueError(f"face {fi['id']} is parallel to the neutral plane; draft faces must be side faces")
    side = draft_side(d, pl_obj, normal, point, taper)
    model = d.Models.Item(1)
    undo = _Undo()
    snap = sync_snapshot(d)
    with quiet(app):
        try:
            feat = model.Drafts.Add(pl_obj, len(flist), flist, [math.radians(angle_deg)] * len(flist), side)
            _check(undo, feat, "Drafted faces must meet the neutral plane or run across it; a smaller angle may "
                               "help when adjacent faces would vanish.")
            dims3d = sync_finish(d, undo, feat, snap, units)
        except Exception:
            undo.rollback()
            raise
    return _result(d, feat, "draft", units, dims3d, angle_deg=angle_deg, taper=taper, faces=len(flist),
                   neutral_plane=plane)


# ---------------------------------------------------------------- rib, loft, sweep
def rib(app, document, path: dict, thickness: float, units: str = "mm") -> dict:
    s = _scale(units)
    if not thickness or thickness <= 0:
        raise ValueError("thickness must be > 0")
    d = _part(app, document)
    if d.Models.Count == 0:
        raise ValueError("A rib needs an existing body to run between; create the body first.")
    model = d.Models.Item(1)
    last = None
    with quiet(app):
        for mat in (IG_RIGHT, IG_LEFT):
            undo = _Undo()
            snap = sync_snapshot(d)
            try:
                pr, info = _path_profile(d, undo, path, s, "path")
                feat = model.Ribs.Add(pr, IG_EXTEND, IG_THK_NORMAL, mat, IG_SYMMETRIC, thickness * s)
                status = safe(feat, "Status")
                if status is None or status == FEATURE_OK:
                    try:
                        dims3d = sync_finish(d, _Undo(), feat, snap, units)
                    except ValueError:
                        last = (safe(feat, "Name"), "the body did not change")
                        undo.rollback()
                        continue
                    _hide([pr])
                    return _result(d, feat, "rib", units, dims3d, thickness=thickness, sketch_plane=info)
                last = (safe(feat, "Name"), _status_name(status))
                undo.add(feat)
                undo.rollback()
            except Exception:
                undo.rollback()
                raise
    raise ValueError(f"Solid Edge created {last[0]} but it failed ({last[1]}); it was removed. The rib line must lie "
                     "in a plane that cuts through the body, with both ends on or near the body faces it connects "
                     "(it is extended to meet them).")


def _sections(d, undo, sections, s, n_min, n_max=None):
    if not sections or len(sections) < n_min or (n_max and len(sections) > n_max):
        want = f"exactly {n_min}" if n_max == n_min else f"at least {n_min}"
        raise ValueError(f"sections needs {want} entries ({{plane, offset, shapes: [one closed shape]}})")
    out = [_closed_section(d, undo, sec, s, f"sections[{i}]") for i, sec in enumerate(sections)]
    return [p for p, _, _ in out], [o for _, o, _ in out], [i for _, _, i in out]


def loft(app, document, sections, operation: str = "add", units: str = "mm", guides=None) -> dict:
    s = _scale(units)
    if operation not in ("add", "cut"):
        raise ValueError("operation must be add or cut")
    d = _part(app, document)
    base = d.Models.Count == 0
    if base and operation == "cut":
        raise ValueError("The part has no body yet; the first feature must be operation='add'.")
    undo = _Undo()
    snap = sync_snapshot(d)
    with quiet(app):
        try:
            profs, origins, infos = _sections(d, undo, sections, s, 2)
            gprofs = [_path_profile(d, undo, g, s, f"guides[{i}]")[0] for i, g in enumerate(guides or [])]
            extra = (len(gprofs), gprofs) if gprofs else ()
            n = len(profs)
            types = [PROFILE_BASED] * n
            if base:
                model = d.Models.AddLoftedProtrusion(n, profs, types, _origins(origins), 0, IG_LEFT, IG_NONE, 0.0,
                                                     None, IG_NONE, 0.0, None, IG_NONE, 0.0, IG_NONE, 0.0, *extra)
                feat = model.LoftedProtrusions.Item(1)
            else:
                coll = d.Models.Item(1).LoftedProtrusions if operation == "add" else d.Models.Item(1).LoftedCutouts
                feat = coll.AddSimple(n, profs, types, _origins(origins), IG_LEFT, IG_NONE, IG_NONE, *extra)
            _check(undo, feat, "Sections must lie on distinct, non-intersecting planes in order; a cut must "
                               "intersect the body and an added loft must touch it; guide curves must run from "
                               "section to section through their outlines.")
            dims3d = sync_finish(d, undo, feat, snap, units)
            _hide(profs + gprofs)
        except Exception:
            undo.rollback()
            raise
    return _result(d, feat, f"loft-{operation}", units, dims3d, sections=len(profs), guides=len(gprofs),
                   sketch_planes=[i.get("name") for i in infos])


def sweep(app, document, path: dict, sections, operation: str = "add", units: str = "mm") -> dict:
    s = _scale(units)
    if operation not in ("add", "cut"):
        raise ValueError("operation must be add or cut")
    d = _part(app, document)
    base = d.Models.Count == 0
    if base and operation == "cut":
        raise ValueError("The part has no body yet; the first feature must be operation='add'.")
    undo = _Undo()
    snap = sync_snapshot(d)
    with quiet(app):
        try:
            pth, pinfo = _path_profile(d, undo, path, s, "path")
            profs, origins, _ = _sections(d, undo, sections, s, 1)
            n = len(profs)
            args = (1, [pth], [PROFILE_BASED], n, profs, [PROFILE_BASED] * n, _origins(origins), 0, IG_LEFT,
                    IG_NONE, 0.0, None, IG_NONE, 0.0, None)
            if base:
                feat = d.Models.AddSweptProtrusion(*args).SweptProtrusions.Item(1)
            else:
                coll = d.Models.Item(1).SweptProtrusions if operation == "add" else d.Models.Item(1).SweptCutouts
                feat = coll.Add(*args)
            _check(undo, feat, "The cross-section should sit at the start of the path, roughly perpendicular to it "
                               "(further sections along the path, in order); the path must not bend tighter than "
                               "the section's size; a cut must intersect the body.")
            dims3d = sync_finish(d, undo, feat, snap, units)
            _hide([pth, *profs])
        except Exception:
            undo.rollback()
            raise
    return _result(d, feat, f"sweep-{operation}", units, dims3d, path_plane=pinfo.get("name"), sections=n)


def helix(app, document, sections, axis, pitch: float | None = None, turns: float | None = None,
          height: float | None = None, hand: str = "right", operation: str = "add", units: str = "mm") -> dict:
    s = _scale(units)
    if operation not in ("add", "cut"):
        raise ValueError("operation must be add or cut")
    if hand not in ("right", "left"):
        raise ValueError("hand must be right or left")
    given = [v for v in (pitch, turns, height) if v is not None]
    if len(given) < 2:
        raise ValueError("give two of pitch, turns and height (the third follows: height = pitch x turns)")
    if any(v <= 0 for v in given):
        raise ValueError("pitch, turns and height must be > 0")
    if height is None:
        height = pitch * turns
    elif turns is None:
        turns = height / pitch
    elif pitch is None:
        pitch = height / turns
    elif abs(pitch * turns - height) > 1e-6 * max(1.0, height):
        raise ValueError(f"pitch x turns ({pitch * turns:g}) doesn't equal height ({height:g}); give only two")
    if not sections or len(sections) != 1 or not isinstance(sections[0], dict):
        raise ValueError("helix needs exactly one section {plane, offset, shapes: [one closed shape]} on a plane "
                         "containing the axis")
    sec = sections[0]
    if not sec.get("shapes") or len(sec["shapes"]) != 1:
        raise ValueError("the helix section needs exactly one closed shape")
    d = _part(app, document)
    base = d.Models.Count == 0
    if base and operation == "cut":
        raise ValueError("The part has no body yet; the first feature must be operation='add'.")
    sync = is_sync(d)
    hand_ig = IG_RIGHT if hand == "right" else IG_LEFT
    undo = _Undo()
    with quiet(app):
        try:
            pr, ax, info, ps = _profile(d, undo, sec.get("plane", "front"), float(sec.get("offset", 0.0) or 0.0),
                                        sec["shapes"], s, axis=axis, constrain=False)
            snap = info.pop("_sync", None)
            args = (ax, IG_START, 1, [pr], IG_RIGHT if operation == "add" else IG_LEFT, height * s, pitch * s,
                    float(turns), hand_ig)
            if base:
                model = d.Models.AddFiniteBaseHelixSync(*args) if sync else d.Models.AddFiniteBaseHelix(*args)
                feat = model.HelixProtrusions.Item(1)
            else:
                coll = (d.Models.Item(1).HelixProtrusions if operation == "add"
                        else d.Models.Item(1).HelixCutouts)
                feat = coll.AddFiniteSync(*args) if sync else coll.AddFinite(*args)
            _check(undo, feat, "The section must not cross the axis, and a pitch smaller than the section's size "
                               "along the axis makes the turns overlap; a cut must intersect the body and added "
                               "coils must touch it (or start an empty part).")
            dims3d = sync_finish(d, undo, feat, snap, units)
            if not sync:
                _hide([ps.Profiles.Item(i) for i in range(1, ps.Profiles.Count + 1)])
        except Exception:
            undo.rollback()
            raise
    return _result(d, feat, f"helix-{operation}", units, dims3d, pitch=pitch, turns=round(turns, 6),
                   height=height, hand=hand, sketch_plane=info)
