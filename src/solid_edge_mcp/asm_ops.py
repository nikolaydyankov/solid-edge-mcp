"""Assembly operations: place/move/delete occurrences, ground, faces of parts or occurrences (also inside
subassemblies), assembly relations (mate, align, axial, angle, tangent, ground) with rollback, interference checks
and assembly patterns. All functions run on the COM worker thread and take the Application.

Verified live on Solid Edge 2026 (see docs/guides/03-recipes-python.md):
* Occurrences.AddByFilename / AddWithTransform ground every new occurrence (a GroundRelation3d); grounded
  occurrences can still be repositioned with PutTransform / Move.
* PutTransform(x, y, z, ax, ay, az): rotate about the fixed assembly X, then Y, then Z axes (R = Rz*Ry*Rx).
* GetMatrix() -> 16 doubles, row-major, rows = images of the part X/Y/Z axes, translation in [12:15].
* Relations take references made with AssemblyDocument.CreateReference(occurrence, face_or_refplane).
  Relations3d.AddPlanar(r1, r2, True, p1, p2) mates (faces opposed, PlanarRelation3d.NormalsAligned then reads
  False); False aligns. AddAxial(r1, r2, True) aligns cylinder/cone axes. Occurrence2 is the one that moves.
* Parts inside subassemblies: an Occurrence's GetMatrix is relative to its own (sub)assembly; references nest:
  sub_doc.CreateReference(part_occ_in_sub, face) wrapped by asm.CreateReference(sub_occ, inner_reference).
* AddAngular needs a measure element (a plane, None is refused); AddTangent takes constraining points + offset.
* CheckInterference / GetInputFeatures / GetOccurrences only work through raw IDispatch.Invoke with VARIANTs of the
  exact type: Set1 VT_BYREF|VT_ARRAY|VT_DISPATCH, Status VT_BYREF|VT_I4, outputs VT_BYREF|VT_VARIANT holding 0 or
  typed empty arrays (pywin32's own conversion gives DISP_E_TYPEMISMATCH / E_INVALIDARG).
"""
from __future__ import annotations

import math
import os
import re
import shutil
import tempfile
from typing import Any

import pythoncom
import win32com.client.dynamic
from win32com.client import VARIANT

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


def resolve_path(asm, spec) -> list:
    """Occurrence chain, top level first: "pin.par:1" -> [pin]; "sub.asm:1/plate.par:1" -> [sub, plate-in-sub]."""
    parts = [p.strip() for p in spec.split("/")] if isinstance(spec, str) and "/" in spec else [spec]
    if any(p == "" for p in parts):
        raise ValueError(f"bad occurrence path {spec!r}; use 'sub.asm:1/plate.par:1'")
    chain, doc = [], asm
    for i, p in enumerate(parts):
        if i and safe(doc, "Type") not in ASSEMBLY_LIKE:
            raise ValueError(f"{safe(chain[-1], 'Name')} is not a subassembly; cannot go into it ({spec!r})")
        o = resolve_occurrence(doc, p)
        chain.append(o)
        doc = o.OccurrenceDocument
    return chain


def _path_name(chain) -> str:
    return "/".join(safe(o, "Name") or "?" for o in chain)


def _mat_mul(a, b):
    """4x4 row-major product a*b (row-vector convention: p * a * b)."""
    return [sum(a[r * 4 + k] * b[k * 4 + c] for k in range(4)) for r in range(4) for c in range(4)]


def _chain_matrix(chain):
    """Matrix of the last occurrence in the chain, in top-level assembly coordinates."""
    m = list(chain[-1].GetMatrix())
    for o in reversed(chain[:-1]):
        m = _mat_mul(m, list(o.GetMatrix()))
    return m


def _reference(asm, chain, entity):
    """Reference to entity (face / ref plane of the last part in the chain) usable in the top-level assembly."""
    docs = [asm] + [o.OccurrenceDocument for o in chain[:-1]]
    ref = docs[-1].CreateReference(chain[-1], entity)
    for i in range(len(chain) - 2, -1, -1):
        ref = docs[i].CreateReference(chain[i], ref)
    return ref


def _leaf_part(chain):
    part = chain[-1].OccurrenceDocument
    if safe(part, "Type") not in PART_LIKE:
        subs = [safe(o, "Name") for _, o in items(part.Occurrences)] if safe(part, "Type") in ASSEMBLY_LIKE else []
        raise ValueError(f"{_path_name(chain)} is a subassembly; address a part inside it with a path like "
                         f"'{_path_name(chain)}/{subs[0] if subs else 'part.par:1'}' (its occurrences: {subs})")
    return part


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
    """Faces of a part document, or of an occurrence in an assembly (reported in assembly coordinates); occurrences
    inside subassemblies are addressed with a path "sub.asm:1/plate.par:1"."""
    s = _scale(units)
    d = resolve_document(app, document)
    m = None
    if safe(d, "Type") in ASSEMBLY_LIKE:
        chain = resolve_path(d, occurrence)
        part = _leaf_part(chain)
        m = _chain_matrix(chain)
        src = _path_name(chain)
    elif safe(d, "Type") in PART_LIKE:
        part, src = d, safe(d, "Name")
    else:
        raise ValueError("faces need a part or an assembly (with occurrence)")
    out = []
    for f in _faces_of(part):
        info = _face_raw(f)
        if _match(info, geometry, normal, radius, s, m):
            out.append(_present(info, s, units, m))
            if len(out) >= limit:
                break
    return {"source": src, "coordinates": "assembly" if m else "part", "count": len(out), "faces": out,
            "note": "face ids are Solid Edge Face.ID values (stable while the part's topology is unchanged); "
                    "use them as {\"face\": id} in se_relations, or in a part as plane \"face:<id>\" to "
                    "sketch on a planar face"}


# ---------------------------------------------------------------- relations
BASE_PLANE_NORMALS = {"top": (0, 0, 1), "front": (0, -1, 0), "right": (1, 0, 0)}


def _element(asm, chain, spec):
    """spec: {"face": id} | {"plane": "top"} | "face:12" | "plane:top" on the last part of the occurrence chain ->
    (reference, point_in_assembly_m, kind, normal_in_assembly or None)."""
    if isinstance(spec, str):
        if ":" not in spec:
            raise ValueError(f"element {spec!r} must look like 'face:<id>' or 'plane:<top|front|right|name>'")
        k, v = spec.split(":", 1)
        spec = {k.strip().lower(): v.strip()}
    if not isinstance(spec, dict) or len(spec) != 1:
        raise ValueError("element must be {\"face\": id} or {\"plane\": name}")
    (kind, val), = spec.items()
    part = _leaf_part(chain)
    m = _chain_matrix(chain)
    if kind == "face":
        fid = int(val)
        for f in _faces_of(part):
            if safe(f, "ID") == fid:
                info = _face_raw(f)
                pt = _xf_point(m, info.get("_point") or info.get("_center") or [0, 0, 0])
                n = _xf_dir(m, info["_normal"]) if "_normal" in info else None
                return _reference(asm, chain, f), pt, info["geometry"], n
        raise ValueError(f"{_path_name(chain)} has no face with id {fid}; use se_list_faces")
    if kind == "plane":
        pl = resolve_plane(part, val)
        n = BASE_PLANE_NORMALS.get(str(val).lower())
        return _reference(asm, chain, pl), _xf_point(m, [0, 0, 0]), "refplane", _xf_dir(m, n) if n else None
    raise ValueError(f"unknown element kind {kind!r}; use face or plane")


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _norm(v):
    return math.sqrt(sum(c * c for c in v))


def _auto_measure_plane(asm, chain1, n1, n2):
    """A base plane of occurrence1's part perpendicular to both elements (it holds the angle's rotation axis)."""
    m = _chain_matrix(chain1)
    axis = _cross(n1, n2) if n1 and n2 else None
    best = None
    for name, n in BASE_PLANE_NORMALS.items():
        na = _xf_dir(m, n)
        if n1 and abs(sum(a * b for a, b in zip(na, n1))) > 1e-6:
            continue  # must be perpendicular to element1
        score = abs(sum(a * b for a, b in zip(na, axis))) / _norm(axis) if axis and _norm(axis) > 1e-9 else 0.0
        if best is None or score > best[0] + 1e-9:
            best = (score, name)
    if best is None:
        raise ValueError("could not pick a measure plane for the angle: give measure_element (a plane or face on "
                         "occurrence1 perpendicular to both elements, e.g. \"plane:top\")")
    return best[1]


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
    o = safe(r, "Occurrence")            # ground
    if o is not None:
        out["occurrence"] = safe(o, "Name")
    if safe(r, "OccurrenceCount") is not None:   # rigid set
        try:
            out["members"] = [safe(m, "Name") for m in r.Occurrences]
        except Exception:  # noqa: BLE001
            pass
    if not {"occurrence1", "occurrence", "members"} & set(out):
        # a centre-plane relation only knows its elements: 1 and 2 are on the part that was centred (occurrence2
        # of se_relations add), 3 and 4 on the one it was centred on
        owners = []
        for g in ("GetElement3", "GetElement4", "GetElement1", "GetElement2"):
            try:
                e = getattr(r, g)()
                n = safe(safe(e[0] if isinstance(e, tuple) else e, "Parent"), "Name")
            except Exception:  # noqa: BLE001
                n = None
            if n and n not in owners:
                owners.append(n)
        for k, n in zip(("occurrence1", "occurrence2"), owners):
            out[k] = n
    r1, r2 = safe(r, "RatioValue1"), safe(r, "RatioValue2")
    if r1 is not None and r2 is not None:   # gear: turns or teeth of occurrence1 : occurrence2, as entered
        out["ratio"] = [round(r1, 6), round(r2, 6)]
    off = safe(r, "Offset")
    if off is not None:
        out[f"offset_{units}"] = round(off / s, 6)
    ang = safe(r, "Angle")
    if ang is not None:
        out["angle_deg"] = round(math.degrees(ang), 6)
    na = safe(r, "NormalsAligned")
    if na is not None:
        out["normals_aligned"] = na
    return out


def list_relations(app, document=None, occurrence=None, units: str = "mm") -> dict:
    asm = _asm(app, document)
    src = resolve_occurrence(asm, occurrence).Relations3d if occurrence else asm.Relations3d
    rels = [relation_brief(r, units) for _, r in items(src)]
    return {"document": safe(asm, "Name"), "count": len(rels), "relations": rels}


RELATION_KINDS = ("mate", "align", "axial", "angle", "tangent", "gear", "center_plane", "rigid_set")
GEAR_TYPES = {"rotary": 0, "rack": 1, "linear": 2}   # Relation3dGearTypeConstants
GEAR_RATIO_TURNS, GEAR_RATIO_TEETH = 0, 1           # Relation3dGearRatioTypeConstants
CURVED = {"cylinder", "cone", "sphere", "torus"}
# Relation3dDetailedStatusConstants that come with Status "solved" although nothing was solved
INERT_DETAIL = {3: "both occurrences belong to the same rigid set",
                4: "both occurrences are already fixed (grounded, or fully positioned by other relations)"}


def _rigid_set(app, asm, occurrence1, occurrence2, units) -> dict:
    others = occurrence2 if isinstance(occurrence2, (list, tuple)) else [occurrence2]
    specs = [occurrence1] + [o for o in others if o is not None]
    bad = [o for o in specs if isinstance(o, str) and "/" in o]
    if bad:
        raise ValueError(f"a rigid set takes top-level occurrences (a subassembly counts as a whole): {bad}")
    occs = [resolve_occurrence(asm, o) for o in specs]
    names = [safe(o, "Name") for o in occs]
    if len(set(names)) < 2:
        raise ValueError("a rigid set needs at least two different occurrences (occurrence1 + occurrence2, which "
                         "may be a list)")
    with quiet(app):
        rel = asm.Relations3d.AddRigidSet(len(occs), occs)
        if safe(rel, "Status") != 1:
            detail = api_docs.enum_name(REL_DETAIL, safe(rel, "DetailedStatus"))
            try:
                rel.Delete()
            except Exception:  # noqa: BLE001
                pass
            raise ValueError(f"Solid Edge could not solve the rigid set ({detail}); it was removed")
    return {"document": safe(asm, "Name"), "relation": {**relation_brief(rel, units), "members": names},
            "note": "the members now move together as one body; relations to any member position the whole set"}


def add_relation(app, document, kind: str, occurrence1, element1, occurrence2, element2, offset: float = 0.0,
                 flip: bool = False, unground_second: bool = True, angle_deg: float | None = None,
                 measure_element=None, units: str = "mm", gear_type: str = "rotary", gear_ratio=None,
                 gear_teeth=None) -> dict:
    """kind: mate | align | axial | angle | tangent | gear | center_plane | rigid_set. occurrence1 stays put
    (reference), occurrence2 moves (if occurrence2 is a path into a subassembly, the whole top-level subassembly
    moves)."""
    s = _scale(units)
    if kind not in RELATION_KINDS:
        raise ValueError(f"kind must be one of {', '.join(RELATION_KINDS)} (use se_occurrences action 'ground' for ground)")
    if kind == "angle" and angle_deg is None:
        raise ValueError("angle needs angle_deg")
    asm = _asm(app, document)
    if kind == "rigid_set":
        return _rigid_set(app, asm, occurrence1, occurrence2, units)
    if isinstance(occurrence2, (list, tuple)):
        raise ValueError("a list of occurrences is only accepted for rigid_set")
    if element1 is None or element2 is None:
        raise ValueError(f"{kind} needs element1 and element2")
    pair = kind == "center_plane"
    if pair:
        if not isinstance(element2, (list, tuple)):   # one face centred: Solid Edge takes it twice
            element2 = [element2, element2]
        for nm, e in (("element1", element1), ("element2", element2)):
            if not isinstance(e, (list, tuple)) or len(e) != 2:
                raise ValueError(f"center_plane needs two planar faces/planes in element1 and one or two in "
                                 f"element2 (got {nm}={e!r}): occurrence2's face, or the middle of its pair, is "
                                 "centred between occurrence1's pair")
    elif isinstance(element1, (list, tuple)) and not isinstance(element1, dict) or             isinstance(element2, (list, tuple)) and not isinstance(element2, dict):
        raise ValueError("lists of elements are only accepted for center_plane")
    if kind == "gear":
        if gear_type not in GEAR_TYPES:
            raise ValueError(f"gear_type must be one of {list(GEAR_TYPES)}")
        if gear_ratio is not None and gear_teeth is not None:
            raise ValueError("give gear_ratio or gear_teeth, not both")
        ratio = gear_teeth if gear_teeth is not None else (gear_ratio if gear_ratio is not None else [1, 1])
        if len(ratio) != 2 or min(ratio) <= 0:
            raise ValueError("gear_ratio / gear_teeth must be two positive numbers [occurrence1, occurrence2]")
    c1, c2 = resolve_path(asm, occurrence1), resolve_path(asm, occurrence2)
    o1, o2 = c1[0], c2[0]
    if safe(o1, "Name") == safe(o2, "Name"):
        raise ValueError("occurrence1 and occurrence2 must belong to different top-level occurrences "
                         f"(both are in {safe(o1, 'Name')})")
    with quiet(app):
        planar = {"plane", "refplane"}
        if pair:
            e1 = [_element(asm, c1, e) for e in element1]
            e2 = [_element(asm, c2, e) for e in element2]
            if {e[2] for e in e1 + e2} - planar:
                raise ValueError(f"center_plane needs planar faces or reference planes (got "
                                 f"{[e[2] for e in e1 + e2]})")
            (r1, p1, k1, n1), (r2, p2, k2, n2) = e1[0], e2[0]
        else:
            r1, p1, k1, n1 = _element(asm, c1, element1)
            r2, p2, k2, n2 = _element(asm, c2, element2)
        if kind in ("mate", "align", "angle") and {k1, k2} - planar:
            raise ValueError(f"{kind} needs planar faces or reference planes (got {k1}, {k2})")
        if kind == "axial" and {k1, k2} - {"cylinder", "cone"}:
            raise ValueError(f"axial needs cylindrical/conical faces (got {k1}, {k2})")
        if kind == "tangent" and not ({k1, k2} & CURVED):
            raise ValueError(f"tangent needs at least one cylindrical/conical/spherical/toroidal face (got {k1}, {k2})")
        measure = None
        if kind == "angle":
            spec = measure_element if measure_element is not None else \
                {"plane": _auto_measure_plane(asm, c1, n1, n2)}
            rm, _, km, _ = _element(asm, c1, spec)
            if km not in planar:
                raise ValueError(f"measure_element must be planar (got {km})")
            measure = spec
        reground = _is_grounded(o2) and unground_second and _set_grounded(asm, o2, False)
        rel = None
        try:
            R = asm.Relations3d
            if kind == "axial":
                rel = R.AddAxial(r1, r2, not flip)
            elif kind == "angle":
                rel = R.AddAngular(r1, r2, False, False, rm, None, math.radians(float(angle_deg)), True, True,
                                   not flip)
            elif kind == "tangent":
                rel = R.AddTangent(r1, r2, p1, p2, float(offset) * s, not flip)
            elif kind == "gear":
                rel = R.AddGear(r1, r2, GEAR_TYPES[gear_type],
                                GEAR_RATIO_TEETH if gear_teeth is not None else GEAR_RATIO_TURNS,
                                float(ratio[0]), float(ratio[1]), bool(flip))
            elif kind == "center_plane":
                # placement = occurrence2's pair (moves), target = occurrence1's pair
                rel = R.AddCenterPlane(e2[0][0], e2[1][0], e1[0][0], e1[1][0], e2[0][1], e2[1][1], e1[0][1],
                                       e1[1][1])
            else:
                rel = R.AddPlanar(r1, r2, (kind == "mate") != bool(flip), p1, p2)
                if offset:
                    rel.Offset = float(offset) * s
            status = safe(rel, "Status")
            dcode = safe(rel, "DetailedStatus")
            detail = api_docs.enum_name(REL_DETAIL, dcode)
            if status == 1 and dcode in INERT_DETAIL:
                # Solid Edge calls these "solved" without checking them: neither part can move, so the relation
                # positions nothing and may not even hold
                raise ValueError(f"The {kind} relation would do nothing: {INERT_DETAIL[dcode]}. Solid Edge does "
                                 "not solve or check such a relation, so it was removed. " +
                                 (f"{safe(o2, 'Name')} is grounded: leave unground_second at true, or unground it "
                                  "(se_occurrences action 'ground', grounded=false)." if _is_grounded(o2) else
                                  f"Delete a relation that holds {safe(o2, 'Name')} first (se_relations action "
                                  "'list' with occurrence), or leave this one out."))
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
    out = {"document": safe(asm, "Name"), "relation": relation_brief(rel, units),
           "ungrounded": safe(o2, "Name") if reground else None,
           "occurrence1": occurrence_brief(o1, units), "occurrence2": occurrence_brief(o2, units)}
    if measure is not None:
        out["measure_element"] = measure
    if not _is_grounded(o1):
        out["note"] = (f"{safe(o1, 'Name')} (occurrence1) is not grounded, so the solver may have moved it instead "
                       "of occurrence2; ground it (se_occurrences action 'ground') to keep it in place.")
    return out


def delete_relation(app, document, index: int, units: str = "mm") -> dict:
    asm = _asm(app, document)
    rels = asm.Relations3d
    if not 1 <= int(index) <= rels.Count:
        raise ValueError(f"relation index must be 1..{rels.Count} (see se_relations action 'list')")
    r = rels.Item(int(index))
    brief = relation_brief(r, units)
    with quiet(app):
        r.Delete()
    return {"document": safe(asm, "Name"), "deleted": brief, "relations": asm.Relations3d.Count}


# ---------------------------------------------------------------- raw IDispatch helpers
_PARAM_NOT_FOUND = -2147352572  # DISP_E_PARAMNOTFOUND: an omitted optional argument


def _raw(obj, method: str, *args):
    ole = obj._oleobj_
    return ole.Invoke(ole.GetIDsOfNames(method), 0, pythoncom.DISPATCH_METHOD, True, *args)


def _obj_array(objs, byref: bool = True):
    vt = (pythoncom.VT_BYREF if byref else 0) | pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH
    return VARIANT(vt, tuple(o._oleobj_ for o in objs))


def _wrap(x):
    if x is None:
        return None
    return x if hasattr(x, "_oleobj_") else win32com.client.dynamic.Dispatch(x)


def _out_objects(obj, method: str, *pre) -> list:
    """Call a method whose last argument is an [in,out] SAFEARRAY(Object)* and return the objects."""
    out = _obj_array([])
    _raw(obj, method, *pre, out)
    return [_wrap(x) for x in (out.value or ())]


# ---------------------------------------------------------------- interference
COMPARISON = {"set2": 1, "others": 2, "visible": 3, "itself": 4}
INTERFERENCE_STATUS = "InterferenceStatusConstants"
_LEN_UNITS = {"mm": 1e-3, "cm": 1e-2, "m": 1.0, "in": 0.0254, "ft": 0.3048}
_NUM = r"(-?\d+(?:[.,]\d+)?(?:[eE][-+]?\d+)?)"


def _num(t: str) -> float:
    return float(t.replace(",", "."))


def _parse_report(text: str) -> list[dict]:
    """Interference blocks of Solid Edge's text report (ReportType 15): parts, volume, interference centroid (SI)."""
    blocks, cur = [], None
    for ln in text.splitlines():
        t = ln.strip()
        if re.match(r"^\d+\s+of\s+\d+$", t):
            cur = {"parts": [], "locations": []}
            blocks.append(cur)
            continue
        if cur is None or not t:
            continue
        mv = re.match(r"^Interference Volume\s+" + _NUM + r"\s*([a-z]+)\^3", t, re.I)
        ml = re.match(r"^Located at:\s+" + _NUM + r"\s*([a-z]+)\s+" + _NUM + r"\s*[a-z]+\s+" + _NUM, t, re.I)
        if mv:
            cur["volume_m3"] = _num(mv.group(1)) * _LEN_UNITS.get(mv.group(2).lower(), 1e-3) ** 3
        elif ml:
            k = _LEN_UNITS.get(ml.group(2).lower(), 1e-3)
            cur["locations"].append([_num(ml.group(1)) * k, _num(ml.group(3)) * k, _num(ml.group(4)) * k])
        elif "Interferences Detected" in t:
            cur = None
        elif not t.endswith(":"):
            cur["parts"].append(t)
    return blocks


def check_interference(app, document=None, occurrences=None, against="others", ignore_threads: bool = False,
                       units: str = "mm") -> dict:
    """occurrences (top-level, or parts inside subassemblies by path) are checked against: "others" (all other
    occurrences), "visible" (other visible ones), "itself" (only among each other) or a list of occurrences/paths.
    No occurrences = the whole assembly."""
    s = _scale(units)
    asm = _asm(app, document)
    every = [o for _, o in items(asm.Occurrences)]
    labels: dict[int, str] = {}

    def member(spec):
        """A top-level occurrence, or a reference to an occurrence inside a subassembly (path "sub.asm:1/x.par:1")."""
        chain = resolve_path(asm, spec)
        obj = chain[0] if len(chain) == 1 else _reference(asm, chain[:-1], chain[-1])
        labels[id(obj)] = _path_name(chain)
        return obj

    def label(o):
        return labels.get(id(o)) or safe(o, "Name")

    if occurrences:
        if isinstance(occurrences, (str, int)):
            occurrences = [occurrences]
        set1 = [member(o) for o in occurrences]
    else:
        if isinstance(against, list):
            raise ValueError("give occurrences to check against that list")
        set1, against = every, "itself"
    if len(set1) == 0:
        raise ValueError("the assembly has no occurrences")
    set2 = None
    if isinstance(against, (list, tuple)):
        set2 = [member(o) for o in against]
        method = COMPARISON["set2"]
        if not set2:
            raise ValueError("against must list at least one occurrence")
    elif against in COMPARISON and against != "set2":
        method = COMPARISON[against]
        if method == 4 and len(set1) < 2:
            raise ValueError("'itself' needs at least two occurrences")
    else:
        raise ValueError('against must be "others", "visible", "itself" or a list of occurrences')

    nf = VARIANT(pythoncom.VT_ERROR, _PARAM_NOT_FOUND)
    status = VARIANT(pythoncom.VT_BYREF | pythoncom.VT_I4, 0)
    num = VARIANT(pythoncom.VT_BYREF | pythoncom.VT_VARIANT, 0)
    parts1, parts2 = _obj_array([]), _obj_array([])
    confirmed = VARIANT(pythoncom.VT_BYREF | pythoncom.VT_VARIANT, pythoncom.Empty)
    occ_out = VARIANT(pythoncom.VT_BYREF | pythoncom.VT_VARIANT, pythoncom.Empty)
    tmp = tempfile.mkdtemp(prefix="se_mcp_interference_")
    report = os.path.join(tmp, "interference.txt")
    try:
        with quiet(app):
            _raw(asm, "CheckInterference", len(set1), _obj_array(set1), status, method,
                 len(set2) if set2 else nf, _obj_array(set2, byref=False) if set2 else nf,
                 False, report, 15, num, parts1, parts2, confirmed, occ_out, bool(ignore_threads))
        text = ""
        if os.path.exists(report):
            with open(report, encoding="utf-8-sig", errors="replace") as f:
                text = f.read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    a = [_wrap(x) for x in (parts1.value or ())]
    b = [_wrap(x) for x in (parts2.value or ())]
    blocks = _parse_report(text)
    pairs = []
    for i in range(max(len(a), len(b), len(blocks))):
        blk = blocks[i] if i < len(blocks) else {}
        names = blk.get("parts", [])
        # parts inside subassemblies come back as references without a name: fall back to the report's names
        n1 = safe(a[i], "Name") if i < len(a) else None
        n2 = safe(b[i], "Name") if i < len(b) else None
        if n1 is None and len(set1) == 1:
            n1 = label(set1[0])
        if n2 is None and set2 and len(set2) == 1:
            n2 = label(set2[0])
        e = {"occurrence1": n1 or (names[0] if names else None),
             "occurrence2": n2 or (names[1] if len(names) > 1 else None)}
        if "volume_m3" in blk:
            e[f"volume_{units}3"] = round(blk["volume_m3"] / s ** 3, 6)
        locs = blk.get("locations", [])
        if len(locs) >= 3:
            e[f"center_{units}"] = _r([c / s for c in locs[2]], 4)
        pairs.append(e)
    st = status.value
    return {"document": safe(asm, "Name"),
            "checked": [label(o) for o in set1],
            "against": [label(o) for o in set2] if set2 else against,
            "status": api_docs.enum_name(INTERFERENCE_STATUS, st) or st,
            "interferes": st in (2, 3, 4), "count": num.value if isinstance(num.value, int) else len(pairs),
            "interferences": pairs,
            "note": "volumes/centres come from Solid Edge's interference report (display precision)"
            if pairs else None}


# ---------------------------------------------------------------- assembly patterns
PATTERN_TYPES = {1: "feature", 2: "duplicate", 3: "along_curve"}


def _pattern_brief(p, units: str = "mm") -> dict:
    out = {"name": safe(p, "Name"), "type": None, "instances": safe(p, "Count")}
    try:
        out["type"] = PATTERN_TYPES.get(p.PatternType(), p.PatternType())
    except Exception:  # noqa: BLE001
        pass
    try:
        out["occurrences"] = [safe(o, "Name") for o in _out_objects(p, "GetOccurrences")]
    except Exception:  # noqa: BLE001
        pass
    return out


def _part_pattern(part, name):
    pats = [p for _, p in items(part.Models.Item(1).Patterns)] if part.Models.Count else []
    names = [safe(p, "Name") for p in pats]
    if name is None:
        if len(pats) != 1:
            raise ValueError(f"{safe(part, 'Name')} has {len(pats)} feature patterns {names}; name one with "
                             "feature_pattern")
        return pats[0]
    for p in pats:
        if (safe(p, "Name") or "").lower() == str(name).lower():
            return p
    raise ValueError(f"{safe(part, 'Name')} has no feature pattern {name!r}; patterns: {names}")


ASM_PLANE_INDEX = {"top": 1, "right": 2, "front": 3}   # AsmRefPlanes: Top (xy), Right (yz), Front (xz)


def _layout_point(plane: str, u: float, v: float, off: float):
    """Model point of layout sketch coordinates (u, v) on a base plane offset along its normal (top +Z, right +X,
    front -Y), the same convention as part sketches."""
    return {"top": (u, v, off), "right": (off, u, v), "front": (u, -off, v)}[plane]


def _curve_segments(curve, s):
    """Parse a curve spec: a start point [u, v] followed by points [u, v] (straight segments) and/or arc segments
    {"arc_to": [u, v], "center": [u, v], "clockwise": false}. Returns (start, [(kind, end, center, cw)], length) in
    model m."""
    if not curve or len(curve) < 2:
        raise ValueError("curve needs a start point and at least one more point or arc segment")

    def pt(p, what):
        try:
            u, v = (float(c) * s for c in p)
        except (TypeError, ValueError):
            raise ValueError(f"curve {what} must be [u, v], got {p!r}") from None
        return (u, v)

    if isinstance(curve[0], dict):
        raise ValueError("curve must start with a point [u, v]")
    start = cur = pt(curve[0], "start")
    segs, length = [], 0.0
    for i, item in enumerate(curve[1:], 1):
        if isinstance(item, dict):
            if "arc_to" not in item or "center" not in item:
                raise ValueError(f"curve[{i}]: an arc segment needs arc_to and center")
            end, c = pt(item["arc_to"], f"[{i}].arc_to"), pt(item["center"], f"[{i}].center")
            r1, r2 = math.dist(c, cur), math.dist(c, end)
            if r1 < 1e-7 or abs(r1 - r2) > 1e-6 * max(1.0, r1 / s):
                raise ValueError(f"curve[{i}]: arc start and end are not equidistant from its center "
                                 f"({r1 / s:g} vs {r2 / s:g})")
            cw = bool(item.get("clockwise"))
            a = (math.atan2(end[1] - c[1], end[0] - c[0]) - math.atan2(cur[1] - c[1], cur[0] - c[0])) % (2 * math.pi)
            if cw:
                a = (2 * math.pi - a) % (2 * math.pi)
            if a < 1e-9:
                raise ValueError(f"curve[{i}]: zero-length arc")
            segs.append(("arc", end, c, cw))
            length += r1 * a
        else:
            end = pt(item, f"[{i}]")
            if math.dist(cur, end) < 1e-7:
                raise ValueError(f"curve[{i}]: two identical consecutive points")
            segs.append(("line", end, None, False))
            length += math.dist(cur, end)
        cur = end
    return start, segs, length


def _curve_layout(asm, curve, plane: str, offset: float, s: float, name: str):
    """Assembly layout (sketch) holding the curve (see _curve_segments), on a base plane or a parallel plane offset
    along its normal; the layout and plane are named after the pattern so deleting the pattern can remove them.
    Returns (layout, offset plane or None, curves, anchor vertex at the start point, length m)."""
    if plane not in ASM_PLANE_INDEX:
        raise ValueError(f"curve_plane must be one of {list(ASM_PLANE_INDEX)}")
    start, segs, length = _curve_segments(curve, s)
    base = asm.AsmRefPlanes.Item(ASM_PLANE_INDEX[plane])
    extra = None
    if offset:
        extra = asm.AsmRefPlanes.AddParallelByDistance(base, abs(offset), 2 if offset > 0 else 1)
        try:
            extra.Name = f"{name} plane"
        except Exception:  # noqa: BLE001
            pass
    st = VARIANT(pythoncom.VT_BYREF | pythoncom.VT_VARIANT, pythoncom.Empty)
    lay = _wrap(_raw(asm.Layouts, "Add", (extra or base)._oleobj_, False, st))
    try:
        try:
            lay.Name = f"{name} curve"
        except Exception:  # noqa: BLE001
            pass
        pr = lay.Profile
        elems, cur = [], start   # (element, keypoint at the segment start, keypoint at its end)
        for kind, end, c, cw in segs:
            if kind == "line":
                elems.append((pr.Lines2d.AddBy2Points(cur[0], cur[1], end[0], end[1]), 0, 1))
            elif cw:   # Arcs2d.AddByCenterStartEnd runs counter-clockwise from start to end
                elems.append((pr.Arcs2d.AddByCenterStartEnd(c[0], c[1], end[0], end[1], cur[0], cur[1]), 2, 1))
            else:
                elems.append((pr.Arcs2d.AddByCenterStartEnd(c[0], c[1], cur[0], cur[1], end[0], end[1]), 1, 2))
            cur = end
        for (e1, _, k1), (e2, k2, _) in zip(elems, elems[1:]):
            pr.Relations2d.AddKeypoint(e1, k1, e2, k2)
        # finish the sketch (no validation: the curve is open); without End the pattern fails intermittently
        pr.End(0)
        cb = pr.CurveBody
        curves = [cb.Curves.Item(i) for i in range(1, cb.Curves.Count + 1)]
        want = _layout_point(plane, start[0], start[1], offset)
        best = None
        for c in curves:
            cv = c.CurveVertices
            for k in range(1, cv.Count + 1):
                vx = cv.Item(k)
                dd = math.dist(vx.GetPointData(), want)
                if best is None or dd < best[0]:
                    best = (dd, vx)
        if best is None or best[0] > 1e-6:
            raise ValueError("could not find the curve's start point")
    except Exception:
        _delete_layout(lay, extra)
        raise
    return lay, extra, curves, best[1], length


def _delete_layout(lay, extra):
    for o in (lay, extra):
        try:
            if o is not None:
                o.Delete()
        except Exception:  # noqa: BLE001
            pass


def assembly_pattern(app, document=None, action: str = "list", name: str | None = None, occurrences=None,
                     kind: str = "feature", pattern_occurrence=None, feature_pattern: str | None = None,
                     reference_feature: str | None = None, from_occurrence=None, to_occurrences=None,
                     units: str = "mm", curve=None, curve_plane: str = "top", curve_offset: float = 0.0,
                     count: int | None = None, spacing: float | None = None, rotate: bool = False) -> dict:
    asm = _asm(app, document)
    AP = asm.AssemblyPatterns
    if action == "list":
        pats = [_pattern_brief(p, units) for _, p in items(AP)]
        return {"document": safe(asm, "Name"), "count": len(pats), "patterns": pats}
    if action == "delete":
        names = [safe(p, "Name") for _, p in items(AP)]
        match = [n for n in names if n and name and n.lower() == str(name).lower()]
        if not match:
            raise ValueError(f"no assembly pattern {name!r}; patterns: {names}")
        before = asm.Occurrences.Count
        removed = []
        with quiet(app):
            AP.Delete(match[0])
            # the layout sketch (and offset plane) made for an along_curve pattern are named after it
            for coll, label in ((asm.Layouts, f"{match[0]} curve"), (asm.AsmRefPlanes, f"{match[0]} plane")):
                for _, o in items(coll):
                    if safe(o, "Name") == label:
                        try:
                            o.Delete()
                            removed.append(label)
                        except Exception:  # noqa: BLE001
                            pass
                        break
        out = {"document": safe(asm, "Name"), "deleted": match[0],
               "occurrences_removed": before - asm.Occurrences.Count, "patterns": AP.Count}
        if removed:
            out["also_removed"] = removed
        return out
    if action != "create":
        raise ValueError("action must be list, create or delete")
    if not occurrences:
        raise ValueError("occurrences (the source occurrences to pattern) are required")
    if isinstance(occurrences, (str, int)):
        occurrences = [occurrences]
    src = [resolve_occurrence(asm, o) for o in occurrences]
    existing = {safe(p, "Name") for _, p in items(AP)}
    if name is None:
        k = 1
        while f"Pattern_{k}" in existing:
            k += 1
        name = f"Pattern_{k}"
    elif name in existing:
        raise ValueError(f"an assembly pattern named {name!r} already exists")
    before = {safe(o, "Name") for _, o in items(asm.Occurrences)}
    info: dict[str, Any] = {"kind": kind}
    with quiet(app):
        if kind == "feature":
            if pattern_occurrence is None:
                raise ValueError("pattern_occurrence (the part occurrence holding the feature pattern) is required")
            chain = resolve_path(asm, pattern_occurrence)
            part = _leaf_part(chain)
            fp = _part_pattern(part, feature_pattern)
            if reference_feature is None:
                try:
                    inputs = _out_objects(fp, "GetInputFeatures")
                except Exception:  # noqa: BLE001
                    inputs = []
                if not inputs:
                    raise ValueError("could not read the pattern's input features; give reference_feature")
                rf = inputs[0]
            else:
                from solid_edge_mcp.model_ops import _feature_by_name
                rf = _feature_by_name(part, reference_feature)
            info.update({"pattern_occurrence": _path_name(chain), "feature_pattern": safe(fp, "Name"),
                         "reference_feature": safe(rf, "Name")})
            try:
                p = AP.CreateEx(name, src, _reference(asm, chain, fp), _reference(asm, chain, rf))
            except Exception as e:
                raise ValueError(f"Solid Edge refused the pattern ({e}). The source occurrences should sit on the "
                                 "reference feature (e.g. a pin in the pattern's first hole).") from e
        elif kind == "duplicate":
            if from_occurrence is None or not to_occurrences:
                raise ValueError("duplicate needs from_occurrence and to_occurrences")
            if isinstance(to_occurrences, (str, int)):
                to_occurrences = [to_occurrences]
            fo = resolve_occurrence(asm, from_occurrence)
            tos = [resolve_occurrence(asm, o) for o in to_occurrences]
            info.update({"from_occurrence": safe(fo, "Name"), "to_occurrences": [safe(o, "Name") for o in tos]})
            try:
                p = AP.CreateDuplicateEx(name, len(src), src, fo, len(tos), tos)
            except Exception as e:
                raise ValueError(f"Solid Edge refused the duplicate pattern ({e}). from_occurrence and every "
                                 "to_occurrence must be occurrences of the same part.") from e
        elif kind == "along_curve":
            if not curve or count is None or spacing is None:
                raise ValueError("along_curve needs curve ([[u, v], ...] on curve_plane, arcs as {arc_to, center}), "
                                 "count (positions including the source) and spacing")
            if int(count) < 2 or spacing <= 0:
                raise ValueError("count must be >= 2 and spacing > 0")
            s = _scale(units)
            lay, extra, curves, anchor, length = _curve_layout(asm, curve, curve_plane, float(curve_offset) * s, s,
                                                               name)
            occs = _obj_array(src)
            nothing = VARIANT(pythoncom.VT_DISPATCH, None)
            try:
                # fixed spacing from the anchor (the curve's first point), copies on the curve's right side;
                # the second direction is unused. "Fit"/"fill" spacing modes fail or crash Solid Edge here.
                p = _wrap(_raw(AP, "CreateAlongCurveEx2", len(src), occs, len(curves), _obj_array(curves),
                               anchor._oleobj_, 2, 0.0, 2, int(count), float(spacing) * s,
                               0, occs, nothing, 0, 0.0, 0, 0, 0.0, 1 if rotate else 0, 0, nothing, name))
            except Exception as e:
                _delete_layout(lay, extra)
                raise ValueError(f"Solid Edge refused the pattern along the curve ({e})") from e
            info.update({"curve_plane": curve_plane, "curve_offset": curve_offset, "count": int(count),
                         "spacing": spacing, "rotate": bool(rotate), "layout": safe(lay, "Name"),
                         f"curve_length_{units}": round(length / s, 6)})
            if (int(count) - 1) * float(spacing) * s > length + 1e-9:
                info["note"] = "count x spacing is longer than the curve: Solid Edge keeps only the copies that fit"
        else:
            raise ValueError("kind must be feature (follow a part's feature pattern), duplicate (copy onto other "
                             "occurrences of a part) or along_curve; rectangular/circular assembly patterns are not "
                             "exposed by the API: make a feature pattern in the part (se_pattern) and follow it")
    new = [occurrence_brief(o, units) for _, o in items(asm.Occurrences) if safe(o, "Name") not in before]
    return {"document": safe(asm, "Name"), "pattern": _pattern_brief(p, units), **info,
            "sources": [safe(o, "Name") for o in src], "new_occurrences": new}
