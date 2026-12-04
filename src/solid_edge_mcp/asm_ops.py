"""Assembly operations: place/move/delete occurrences, ground, faces of parts or occurrences, assembly relations
(mate, align, axial, ground) with rollback. All functions run on the COM worker thread and take the Application.

Verified live on Solid Edge 2026 (see docs/guides/03-recipes-python.md):
* Occurrences.AddByFilename / AddWithTransform ground every new occurrence (a GroundRelation3d); grounded
  occurrences can still be repositioned with PutTransform / Move.
* PutTransform(x, y, z, ax, ay, az): rotate about the fixed assembly X, then Y, then Z axes (R = Rz*Ry*Rx).
* GetMatrix() -> 16 doubles, row-major, rows = images of the part X/Y/Z axes, translation in [12:15].
* Relations take references made with AssemblyDocument.CreateReference(occurrence, face_or_refplane).
  Relations3d.AddPlanar(r1, r2, True, p1, p2) mates (faces opposed, PlanarRelation3d.NormalsAligned then reads
  False); False aligns. AddAxial(r1, r2, True) aligns cylinder/cone axes. Occurrence2 is the one that moves.
"""
from __future__ import annotations

import math
import os
from typing import Any

from solid_edge_mcp import api_docs
from solid_edge_mcp.inspect_ops import (ASSEMBLY_LIKE, PART_LIKE, UNIT_DISTANCE, fmt, items, resolve_document,
                                        safe)
from solid_edge_mcp.doc_ops import _abs as _abs_path
from solid_edge_mcp.model_ops import _scale, quiet, resolve_plane

REL_STATUS = "Relation3dStatusConstants"
REL_DETAIL = "Relation3dDetailedStatusConstants"
GROUND_TYPE = "igGroundRelation3d"


# ---------------------------------------------------------------- small math helpers
def _xf_point(m, p):
    return [p[0] * m[0] + p[1] * m[4] + p[2] * m[8] + m[12],
            p[0] * m[1] + p[1] * m[5] + p[2] * m[9] + m[13],
            p[0] * m[2] + p[1] * m[6] + p[2] * m[10] + m[14]]


def _xf_dir(m, v):
    return [v[0] * m[0] + v[1] * m[4] + v[2] * m[8],
            v[0] * m[1] + v[1] * m[5] + v[2] * m[9],
            v[0] * m[2] + v[1] * m[6] + v[2] * m[10]]


def _r(v, nd=6):
    return [round(x, nd) + 0.0 for x in v]


def _last(t):
    """pywin32 returns [in,out] arrays as (inputs..., output); take the output array."""
    return t[-1] if isinstance(t, tuple) and t and isinstance(t[0], tuple) else t


def _type_name(obj) -> str | None:
    t = safe(obj, "Type")
    return api_docs.enum_name("ObjectType", t) if t is not None else None


# ---------------------------------------------------------------- documents & occurrences
def _asm(app, document):
    d = resolve_document(app, document)
    if safe(d, "Type") not in ASSEMBLY_LIKE:
        raise ValueError(f"{safe(d, 'Name')} is not an assembly document")
    return d


def resolve_occurrence(asm, occ):
    occs = asm.Occurrences
    if occ is None or occ == "":
        raise ValueError("occurrence is required")
    if isinstance(occ, int) or (isinstance(occ, str) and occ.isdigit()):
        return occs.Item(int(occ))
    want = str(occ).lower()
    names = []
    for _, o in items(occs):
        n = safe(o, "Name") or ""
        names.append(n)
        if n.lower() == want:
            return o
    for _, o in items(occs):  # "pin" or "pin.par" -> first occurrence of that file
        n = (safe(o, "Name") or "").lower()
        if n.split(":")[0] in (want, want + ".par", want + ".psm", want + ".asm"):
            return o
    raise ValueError(f"No occurrence {occ!r}. Occurrences: {names}")


def _is_grounded(o) -> bool:
    return any(_type_name(r) == GROUND_TYPE for _, r in items(o.Relations3d))


def _set_grounded(asm, o, grounded: bool) -> bool:
    """Returns True if anything changed."""
    if grounded:
        if _is_grounded(o):
            return False
        asm.Relations3d.AddGround(o)
        return True
    changed = False
    rs = o.Relations3d
    for i in range(rs.Count, 0, -1):
        r = rs.Item(i)
        if _type_name(r) == GROUND_TYPE:
            r.Delete()
            changed = True
    return changed


def occurrence_brief(o, units: str = "mm") -> dict:
    s = _scale(units)
    try:
        x, y, z, ax, ay, az = o.GetTransform()
        pos, rot = _r([x / s, y / s, z / s]), _r([math.degrees(a) for a in (ax, ay, az)], 4)
    except Exception:  # noqa: BLE001
        pos = rot = None
    return {"name": safe(o, "Name"), "file": safe(o, "OccurrenceFileName"), f"position_{units}": pos,
            "rotation_deg": rot, "grounded": _is_grounded(o), "relations": safe(o.Relations3d, "Count"),
            "visible": safe(o, "Visible")}


def place_part(app, document, path: str, position=None, rotation_deg=None, grounded: bool | None = None,
               units: str = "mm") -> dict:
    asm = _asm(app, document)
    p = _abs_path(path)
    if not os.path.exists(p):
        raise ValueError(f"File not found: {p}")
    s = _scale(units)
    x, y, z = [float(v) * s for v in (position or (0, 0, 0))]
    ax, ay, az = [math.radians(float(v)) for v in (rotation_deg or (0, 0, 0))]
    first = asm.Occurrences.Count == 0
    with quiet(app):
        o = asm.Occurrences.AddWithTransform(p, x, y, z, ax, ay, az)
        _set_grounded(asm, o, first if grounded is None else bool(grounded))
    return {"document": safe(asm, "Name"), "occurrence": occurrence_brief(o, units),
            "occurrences": asm.Occurrences.Count}


def move_occurrence(app, document, occurrence, position=None, rotation_deg=None, translate=None,
                    units: str = "mm") -> dict:
    asm = _asm(app, document)
    o = resolve_occurrence(asm, occurrence)
    s = _scale(units)
    if position is None and rotation_deg is None and translate is None:
        raise ValueError("give position and/or rotation_deg (absolute) or translate (relative)")
    with quiet(app):
        if position is not None or rotation_deg is not None:
            cx, cy, cz, cax, cay, caz = o.GetTransform()
            x, y, z = ([float(v) * s for v in position] if position is not None else (cx, cy, cz))
            ax, ay, az = ([math.radians(float(v)) for v in rotation_deg] if rotation_deg is not None
                          else (cax, cay, caz))
            o.PutTransform(x, y, z, ax, ay, az)
        if translate is not None:
            # Occurrence.Move raises E_FAIL on ungrounded occurrences; PutTransform works in both states
            cx, cy, cz, cax, cay, caz = o.GetTransform()
            dx, dy, dz = [float(v) * s for v in translate]
            o.PutTransform(cx + dx, cy + dy, cz + dz, cax, cay, caz)
    out = {"document": safe(asm, "Name"), "occurrence": occurrence_brief(o, units)}
    if safe(o.Relations3d, "Count", 0) > (1 if _is_grounded(o) else 0):
        out["note"] = "This occurrence has assembly relations; the solver may override the requested position."
    return out


def ground_occurrence(app, document, occurrence, grounded: bool = True, units: str = "mm") -> dict:
    asm = _asm(app, document)
    o = resolve_occurrence(asm, occurrence)
    with quiet(app):
        changed = _set_grounded(asm, o, grounded)
    return {"document": safe(asm, "Name"), "changed": changed, "occurrence": occurrence_brief(o, units)}


def delete_occurrence(app, document, occurrence) -> dict:
    asm = _asm(app, document)
    o = resolve_occurrence(asm, occurrence)
    name = safe(o, "Name")
    with quiet(app):
        o.Delete()
    return {"document": safe(asm, "Name"), "deleted": name, "occurrences": asm.Occurrences.Count}


# ---------------------------------------------------------------- faces
def _geom_name(g) -> str:
    try:
        return g._oleobj_.GetTypeInfo().GetDocumentation(-1)[0].lower()
    except Exception:  # noqa: BLE001
        return "unknown"


def _face_raw(f) -> dict:
    """Geometry of a face in its part's coordinates (meters)."""
    g = safe(f, "Geometry")
    info: dict[str, Any] = {"id": safe(f, "ID"), "geometry": _geom_name(g) if g is not None else "unknown",
                            "area_m2": safe(f, "Area")}
    try:
        mn, mx = f.GetRange()
        info["_range"] = (list(mn), list(mx))
        info["_center"] = [(a + b) / 2 for a, b in zip(mn, mx)]
    except Exception:  # noqa: BLE001
        pass
    try:
        pmn, pmx = f.GetParamRange()
        mid = [(a + b) / 2 for a, b in zip(pmn, pmx)]
        info["_point"] = list(_last(f.GetPointAtParam(1, mid)))
        if info["geometry"] == "plane":
            info["_normal"] = list(_last(f.GetNormal(1, mid)))
    except Exception:  # noqa: BLE001
        pass
    if info["geometry"] in ("cylinder", "cone") and g is not None:
        try:
            info["_axis"] = list(_last(g.GetAxisVector()))
            info["_base"] = list(_last(g.GetBasePoint()))
            info["radius_m"] = g.Radius
        except Exception:  # noqa: BLE001
            pass
    return info


def _faces_of(part_doc):
    if part_doc.Models.Count == 0:
        return []
    return [f for _, f in items(part_doc.Models.Item(1).Body.Faces(1))]


def _present(info: dict, s: float, units: str, m=None) -> dict:
    """Public view of a face, in units; m = occurrence matrix to report assembly coordinates."""
    P = (lambda p: _xf_point(m, p)) if m else (lambda p: p)
    D = (lambda v: _xf_dir(m, v)) if m else (lambda v: v)
    out = {"id": info["id"], "geometry": info["geometry"], f"area_{units}2": round(info["area_m2"] / s / s, 4)
           if info.get("area_m2") is not None else None}
    if "_center" in info:
        out[f"center_{units}"] = _r([c / s for c in P(info["_center"])], 4)
    if "_normal" in info:
        n = D(info["_normal"])
        out["normal"] = _r(n, 4)
        if "_point" in info:
            out[f"plane_offset_{units}"] = round(sum(a * b for a, b in zip(n, P(info["_point"]))) / s, 4)
    if "_axis" in info:
        out["axis"] = _r(D(info["_axis"]), 4)
        out[f"axis_point_{units}"] = _r([c / s for c in P(info["_base"])], 4)
        out[f"radius_{units}"] = round(info["radius_m"] / s, 4)
    return out


def _match(info: dict, geometry, normal, radius, s, m=None) -> bool:
    if geometry and info["geometry"] != geometry.lower():
        return False
    if normal is not None:
        n = info.get("_normal")
        if n is None:
            return False
        n = _xf_dir(m, n) if m else n
        ln = math.sqrt(sum(c * c for c in normal)) or 1.0
        if sum(a * b / ln for a, b in zip(n, normal)) < 0.999:
            return False
    if radius is not None:
        if info.get("radius_m") is None or abs(info["radius_m"] - float(radius) * s) > 1e-7:
            return False
    return True


def list_faces(app, document=None, occurrence=None, geometry=None, normal=None, radius=None, units: str = "mm",
               limit: int = 200) -> dict:
    """Faces of a part document, or of an occurrence in an assembly (reported in assembly coordinates)."""
    s = _scale(units)
    d = resolve_document(app, document)
    m = None
    if safe(d, "Type") in ASSEMBLY_LIKE:
        o = resolve_occurrence(d, occurrence)
        part = o.OccurrenceDocument
        m = list(o.GetMatrix())
        src = safe(o, "Name")
    elif safe(d, "Type") in PART_LIKE:
        part, src = d, safe(d, "Name")
    else:
        raise ValueError("faces need a part or an assembly (with occurrence)")
    if safe(part, "Type") not in PART_LIKE:
        raise ValueError(f"{src} is not a part (subassembly faces are not supported yet)")
    out = []
    for f in _faces_of(part):
        info = _face_raw(f)
        if _match(info, geometry, normal, radius, s, m):
            out.append(_present(info, s, units, m))
            if len(out) >= limit:
                break
    return {"source": src, "coordinates": "assembly" if m else "part", "count": len(out), "faces": out,
            "note": "face ids are Solid Edge Face.ID values (stable while the part's topology is unchanged); "
                    "use them as {\"face\": id} in se_add_relation, or in a part as plane \"face:<id>\" to "
                    "sketch on a planar face"}


# ---------------------------------------------------------------- relations
def _element(asm, o, spec):
    """spec: {"face": id} | {"plane": "top"} | "face:12" | "plane:top" -> (reference, point_in_assembly_m, kind)."""
    if isinstance(spec, str):
        if ":" not in spec:
            raise ValueError(f"element {spec!r} must look like 'face:<id>' or 'plane:<top|front|right|name>'")
        k, v = spec.split(":", 1)
        spec = {k.strip().lower(): v.strip()}
    if not isinstance(spec, dict) or len(spec) != 1:
        raise ValueError("element must be {\"face\": id} or {\"plane\": name}")
    (kind, val), = spec.items()
    part = o.OccurrenceDocument
    m = list(o.GetMatrix())
    if kind == "face":
        fid = int(val)
        for f in _faces_of(part):
            if safe(f, "ID") == fid:
                info = _face_raw(f)
                pt = _xf_point(m, info.get("_point") or info.get("_center") or [0, 0, 0])
                return asm.CreateReference(o, f), pt, info["geometry"]
        raise ValueError(f"{safe(o, 'Name')} has no face with id {fid}; use se_list_faces")
    if kind == "plane":
        pl = resolve_plane(part, val)
        return asm.CreateReference(o, pl), _xf_point(m, [0, 0, 0]), "refplane"
    raise ValueError(f"unknown element kind {kind!r}; use face or plane")


def relation_brief(r, units: str = "mm") -> dict:
    s = _scale(units)
    out = {"index": safe(r, "Index"), "type": (_type_name(r) or "").replace("ig", "", 1).replace("Relation3d", ""),
           "status": api_docs.enum_name(REL_STATUS, safe(r, "Status")),
           "detail": api_docs.enum_name(REL_DETAIL, safe(r, "DetailedStatus")),
           "suppressed": safe(r, "Suppress")}
    for k in ("Occurrence1", "Occurrence2"):
        o = safe(r, k)
        if o is not None:
            out[k.lower()] = safe(o, "Name")
    off = safe(r, "Offset")
    if off is not None:
        out[f"offset_{units}"] = round(off / s, 6)
    na = safe(r, "NormalsAligned")
    if na is not None:
        out["normals_aligned"] = na
    return out


def list_relations(app, document=None, occurrence=None, units: str = "mm") -> dict:
    asm = _asm(app, document)
    src = resolve_occurrence(asm, occurrence).Relations3d if occurrence else asm.Relations3d
    rels = [relation_brief(r, units) for _, r in items(src)]
    return {"document": safe(asm, "Name"), "count": len(rels), "relations": rels}


def add_relation(app, document, kind: str, occurrence1, element1, occurrence2, element2, offset: float = 0.0,
                 flip: bool = False, unground_second: bool = True, units: str = "mm") -> dict:
    """kind: mate | align | axial. occurrence1 stays put (reference), occurrence2 moves."""
    s = _scale(units)
    if kind not in ("mate", "align", "axial"):
        raise ValueError("kind must be mate, align or axial (use se_ground_occurrence for ground)")
    asm = _asm(app, document)
    o1, o2 = resolve_occurrence(asm, occurrence1), resolve_occurrence(asm, occurrence2)
    if safe(o1, "Name") == safe(o2, "Name"):
        raise ValueError("occurrence1 and occurrence2 must differ")
    with quiet(app):
        r1, p1, k1 = _element(asm, o1, element1)
        r2, p2, k2 = _element(asm, o2, element2)
        if kind in ("mate", "align") and {k1, k2} - {"plane", "refplane"}:
            raise ValueError(f"{kind} needs planar faces or reference planes (got {k1}, {k2})")
        if kind == "axial" and {k1, k2} - {"cylinder", "cone"}:
            raise ValueError(f"axial needs cylindrical/conical faces (got {k1}, {k2})")
        reground = _is_grounded(o2) and unground_second and _set_grounded(asm, o2, False)
        rel = None
        try:
            if kind == "axial":
                rel = asm.Relations3d.AddAxial(r1, r2, not flip)
            else:
                rel = asm.Relations3d.AddPlanar(r1, r2, (kind == "mate") != bool(flip), p1, p2)
                if offset:
                    rel.Offset = float(offset) * s
            status = safe(rel, "Status")
            detail = api_docs.enum_name(REL_DETAIL, safe(rel, "DetailedStatus"))
            if status != 1:
                raise ValueError(f"Solid Edge could not solve the {kind} relation ({detail}); it was removed. "
                                 "The parts may be over-constrained (e.g. occurrence2 still grounded or already "
                                 "fully positioned) or the elements are incompatible.")
        except Exception:
            if rel is not None:
                try:
                    rel.Delete()
                except Exception:  # noqa: BLE001
                    pass
            if reground:
                _set_grounded(asm, o2, True)
            raise
    return {"document": safe(asm, "Name"), "relation": relation_brief(rel, units),
            "ungrounded": safe(o2, "Name") if reground else None,
            "occurrence1": occurrence_brief(o1, units), "occurrence2": occurrence_brief(o2, units)}


def delete_relation(app, document, index: int, units: str = "mm") -> dict:
    asm = _asm(app, document)
    rels = asm.Relations3d
    if not 1 <= int(index) <= rels.Count:
        raise ValueError(f"relation index must be 1..{rels.Count} (see se_list_relations)")
    r = rels.Item(int(index))
    brief = relation_brief(r, units)
    with quiet(app):
        r.Delete()
    return {"document": safe(asm, "Name"), "deleted": brief, "relations": asm.Relations3d.Count}
