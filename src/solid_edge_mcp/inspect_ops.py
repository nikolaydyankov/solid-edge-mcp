"""Read-only Solid Edge operations. Every public function takes the Application proxy as its first argument and
must run on the COM worker thread (see com_worker.ComWorker.call)."""
from __future__ import annotations

import ast
import datetime as _dt
import math
import re
from typing import Any

import pythoncom

from solid_edge_mcp import api_docs

DOC_TYPES = {1: "part", 2: "draft", 3: "assembly", 4: "sheet_metal", 5: "unknown", 6: "weldment",
             7: "weldment_assembly", 8: "sync_part", 9: "sync_sheet_metal", 10: "sync_assembly",
             11: "assembly_viewer", 12: "part_viewer", 13: "draft_viewer"}
PART_LIKE = {1, 4, 6, 8, 9}
ASSEMBLY_LIKE = {3, 7, 10}
UNIT_DISTANCE, UNIT_ANGLE, UNIT_MASS, UNIT_AREA, UNIT_VOLUME, UNIT_DENSITY = 1, 2, 3, 13, 56, 16

SCALAR_TYPES = {"String", "Long", "Int", "Short", "Double", "Single", "Boolean", "Byte", "ULong", "UInt",
                "LongLong", "Date", "Currency", "Decimal", "Char", "UShort"}
# Get* methods that open dialogs or are otherwise unsafe for a read-only inspector.
UNSAFE_GETTERS = {"getopenfilename", "getsaveasfilename", "getdirectoryname", "getopenfilenamewithoptions",
                  "getdraftprintutility"}


# ---------------------------------------------------------------- helpers
def com_type(obj) -> str | None:
    try:
        return obj._oleobj_.GetTypeInfo().GetDocumentation(-1)[0]
    except Exception:  # noqa: BLE001
        return None


def safe(obj, attr: str, default=None):
    try:
        return getattr(obj, attr)
    except Exception:  # noqa: BLE001
        return default


def object_type_name(obj) -> str | None:
    t = safe(obj, "Type")
    if t is None:
        return None
    return (api_docs.enum_name("ObjectType", t) or api_docs.enum_name("FeatureTypeConstants", t)
            or api_docs.enum_name("DocumentTypeConstants", t) or str(t))


def jsonable(v: Any, depth: int = 0) -> Any:
    if v is None or isinstance(v, (bool, int, float, str)):
        return v
    if depth > 20:
        return str(v)
    if isinstance(v, (list, tuple, set, frozenset)):
        return [jsonable(x, depth + 1) for x in v]
    if isinstance(v, dict):
        return {k if isinstance(k, str) else str(k): jsonable(x, depth + 1) for k, x in v.items()}
    if isinstance(v, _dt.datetime) or type(v).__name__ == "TimeType":
        try:
            return v.isoformat()
        except Exception:  # noqa: BLE001
            return str(v)
    if hasattr(v, "_oleobj_"):
        t = com_type(v)
        name = safe(v, "Name")
        return {"_object": t, "Name": name} if isinstance(name, str) else {"_object": t}
    if isinstance(v, (bytes, memoryview)):
        return f"<{len(v)} bytes>"
    return str(v)


def items(coll, limit: int | None = None):
    n = safe(coll, "Count", 0) or 0
    for i in range(1, n + 1):
        if limit is not None and i > limit:
            break
        yield i, coll.Item(i)


def fmt(doc, unit_type: int, value):
    try:
        return doc.UnitsOfMeasure.FormatUnit(unit_type, value)
    except Exception:  # noqa: BLE001
        return None


def body_range(body):
    """(min, max) corner of a body in m. GetRange is a loose box on spline faces (a loft comes out 0.002 mm too
    high, a 19 mm helix 21.9 mm wide); GetExactRange is tight."""
    try:
        mn, mx = body.GetExactRange()
        if len(mn) == 3 and len(mx) == 3:
            return tuple(mn), tuple(mx)
    except Exception:  # noqa: BLE001
        pass
    return body.GetRange()


def resolve_document(app, document: str | int | None):
    """None -> active document; int or digit string -> 1-based index; otherwise name or full path."""
    docs = app.Documents
    if document is None or document == "":
        if docs.Count == 0:
            raise ValueError("No documents are open in Solid Edge.")
        return app.ActiveDocument
    if isinstance(document, int) or (isinstance(document, str) and document.isdigit()):
        return docs.Item(int(document))
    want = str(document).lower()
    for _, d in items(docs):
        if want in ((safe(d, "Name") or "").lower(), (safe(d, "FullName") or "").lower()):
            return d
    for _, d in items(docs):  # name without extension
        if (safe(d, "Name") or "").lower().rsplit(".", 1)[0] == want:
            return d
    names = [safe(d, "Name") for _, d in items(docs)]
    raise ValueError(f"No open document matches {document!r}. Open documents: {names}")


def doc_brief(app, d) -> dict:
    t = safe(d, "Type")
    active = safe(app, "ActiveDocument")
    return {"name": safe(d, "Name"), "full_name": safe(d, "FullName") or None, "type": DOC_TYPES.get(t, t),
            "dirty": safe(d, "Dirty"), "read_only": safe(d, "ReadOnly"),
            "active": active is not None and safe(active, "FullName") == safe(d, "FullName")
            and safe(active, "Name") == safe(d, "Name")}


# ---------------------------------------------------------------- tools
def status(app) -> dict:
    return {
        "connected": True,
        "version": app.Version,
        "visible": safe(app, "Visible"),
        "active_environment": safe(app, "ActiveEnvironment"),
        "active_document": safe(safe(app, "ActiveDocument"), "Name") if app.Documents.Count else None,
        "documents": [doc_brief(app, d) for _, d in items(app.Documents)],
    }


def document_info(app, document=None) -> dict:
    d = resolve_document(app, document)
    t = safe(d, "Type")
    out = doc_brief(app, d)
    out["folder"] = safe(d, "Path") or None
    if t in PART_LIKE:
        models = safe(d, "Models")
        out["models"] = safe(models, "Count")
        # as se_features lists them: without the reference planes, which are in the same collection
        out["features"] = sum(1 for _, f in items(safe(d, "DesignEdgebarFeatures")) if com_type(f) != "RefPlane")
        out["ref_planes"] = safe(safe(d, "RefPlanes"), "Count")
        out["sketches"] = safe(safe(d, "Sketches"), "Count")
        mm = {1: "synchronous", 2: "ordered"}.get(safe(d, "ModelingMode"))
        if mm:
            out["modeling_mode"] = mm
        if models is not None and models.Count:
            body = safe(models.Item(1), "Body")
            vol = safe(body, "Volume")
            out["volume_m3"] = vol
            out["volume_mm3"] = round(vol * 1e9, 6) if vol is not None else None
            out["volume"] = fmt(d, UNIT_VOLUME, vol) if vol is not None else None
    elif t in ASSEMBLY_LIKE:
        out["occurrences"] = safe(safe(d, "Occurrences"), "Count")
        out["relations"] = safe(safe(d, "Relations3d"), "Count")
        out["configurations"] = safe(safe(d, "Configurations"), "Count")
    elif t == 2:
        try:    # the working sheets, as se_drawing_info lists them: no backgrounds, 2D model or view sheets
            sheets = [s for _, s in items(d.Sections.WorkingSection.Sheets)]
        except Exception:  # noqa: BLE001
            sheets = [s for _, s in items(d.Sheets) if safe(s, "SectionType", 0) == 0]
        out["sheets"] = [safe(s, "Name") for s in sheets]
        out["active_sheet"] = safe(safe(d, "ActiveSheet"), "Name")
        out["model_links"] = [safe(m, "FileName") for _, m in items(d.ModelLinks)]
    try:
        summary = d.Properties.Item("SummaryInformation")
        out["title"] = safe(summary.Item("Title"), "Value")
        out["author"] = safe(summary.Item("Author"), "Value")
    except Exception:  # noqa: BLE001
        pass
    return out


def feature_tree(app, document=None, include_ref_planes: bool = False) -> dict:
    d = resolve_document(app, document)
    t = safe(d, "Type")
    if t not in PART_LIKE:
        hint = (" (use se_occurrences / se_relations)" if t in ASSEMBLY_LIKE else
                " (use se_drawing_info)" if t == 2 else "")
        raise ValueError(f"feature_tree needs a part/sheet metal document; {safe(d, 'Name')} is "
                         f"{DOC_TYPES.get(t, t)}{hint}")
    feats = []
    for i, f in items(d.DesignEdgebarFeatures):
        ctype = com_type(f)
        if ctype == "RefPlane" and not include_ref_planes:
            continue
        st = safe(f, "Status")
        feats.append({
            "index": i, "name": safe(f, "Name"), "display_name": safe(f, "EdgebarName") or safe(f, "DisplayName"),
            "com_type": ctype, "type": object_type_name(f),
            "status": api_docs.enum_name("FeatureStatusConstants", st) if st is not None else None,
            "suppressed": safe(f, "Suppress"),
            "modeling_mode": api_docs.enum_name("ModelingModeConstants", safe(f, "ModelingModeType")),
        })
    out = {"document": safe(d, "Name"), "count": len(feats), "features": feats}
    mm = {1: "synchronous", 2: "ordered"}.get(safe(d, "ModelingMode"))
    if mm:
        out["modeling_mode"] = mm
    return out


def variables(app, document=None, pattern: str = "*", kind: str = "both") -> dict:
    d = resolve_document(app, document)
    var_type = {"dimensions": 1, "variables": 2, "both": 3}[kind]
    vl = d.Variables.Query(pattern, 2, var_type, True)  # NamedBy=both, case-insensitive
    out = []
    for _, v in items(vl):
        units = safe(v, "UnitsType")
        val = safe(v, "Value")
        out.append({
            "name": safe(v, "DisplayName") or safe(v, "Name"), "system_name": safe(v, "SystemName"),
            "value": val, "display_value": fmt(d, units, val) if units and val is not None else None,
            "formula": safe(v, "Formula") or None,
            "units": api_docs.enum_name("UnitTypeConstants", units) if units else None,
            "kind": (com_type(v) or "").lower() or None, "read_only": safe(v, "IsReadOnly"),
        })
    return {"document": safe(d, "Name"), "count": len(out), "variables": out}


def properties(app, document=None, property_set: str | None = None, include_empty: bool = False) -> dict:
    d = resolve_document(app, document)
    out = {}
    for _, ps in items(d.Properties):
        name = safe(ps, "Name")
        if property_set and name.lower() != property_set.lower():
            continue
        vals = {}
        for _, p in items(ps):
            v = jsonable(safe(p, "Value"))
            if include_empty or v not in (None, ""):
                vals[safe(p, "Name")] = v
        out[name] = vals
    return {"document": safe(d, "Name"), "property_sets": out}


def part_geometry(app, document=None) -> dict:
    d = resolve_document(app, document)
    if safe(d, "Type") not in PART_LIKE:
        raise ValueError("part_geometry needs a part/sheet metal document")
    res = {"document": safe(d, "Name"), "models": []}
    for i, m in items(d.Models):
        body = m.Body
        mn, mx = body_range(body)
        size = [b - a for a, b in zip(mn, mx)]
        vol = safe(body, "Volume")

        def mm(v):
            return [round(x * 1000, 6) for x in v]

        entry = {
            "index": i, "is_solid": safe(body, "IsSolid"),
            "volume_m3": vol, "volume_mm3": round(vol * 1e9, 6) if vol is not None else None,
            "volume": fmt(d, UNIT_VOLUME, vol),
            "range_min_m": list(mn), "range_max_m": list(mx), "size_m": size,
            "range_min_mm": mm(mn), "range_max_mm": mm(mx), "size_mm": mm(size),
            "size": [fmt(d, UNIT_DISTANCE, s) for s in size],
            "faces": safe(body.Faces(1), "Count"), "edges": safe(body.Edges(1), "Count"),
        }
        try:
            pp = m.GetPhysicalProperties()
            status_, density, accuracy, volume, area, mass, cog = pp[0], pp[1], pp[2], pp[3], pp[4], pp[5], pp[6]
            entry["physical_properties"] = (
                {"density_kg_m3": density, "mass_kg": mass, "area_m2": area, "volume_m3": volume,
                 "center_of_mass_m": jsonable(cog)} if density else
                {"note": "not computed yet (no density set); set a material or density with "
                         "se_physical_properties"})
        except Exception as e:  # noqa: BLE001
            entry["physical_properties"] = {"error": str(e)}
        res["models"].append(entry)
    return res


def occurrences(app, document=None, max_depth: int = 1, limit: int = 500) -> dict:
    d = resolve_document(app, document)
    if safe(d, "Type") not in ASSEMBLY_LIKE:
        raise ValueError("occurrences needs an assembly document")
    count = [0]

    def walk(coll, depth):
        out = []
        for _, o in items(coll):
            if count[0] >= limit:
                break
            count[0] += 1
            e = {"name": safe(o, "Name"), "file": safe(o, "OccurrenceFileName"),
                 "subassembly": safe(o, "Subassembly"), "visible": safe(o, "Visible"),
                 "include_in_bom": safe(o, "IncludeInBom"), "quantity": safe(o, "Quantity"),
                 "status": api_docs.enum_name("OccurrenceStatusConstants", safe(o, "Status"))}
            try:
                x, y, z, ax, ay, az = o.GetTransform()
                # the same two fields as se_occurrences place / move return, then the SI values
                e["position_mm"] = [round(c * 1000, 6) for c in (x, y, z)]
                e["rotation_deg"] = [round(math.degrees(a), 4) for a in (ax, ay, az)]
                e["position_m"] = [x, y, z]
                e["rotation_rad"] = [ax, ay, az]
            except Exception:  # noqa: BLE001
                pass
            if e["subassembly"] and depth < max_depth:
                subs = safe(o, "SubOccurrences")
                if subs is not None:
                    e["children"] = walk(subs, depth + 1)
            out.append(e)
        return out

    tree = walk(d.Occurrences, 1)
    return {"document": safe(d, "Name"), "returned": count[0], "truncated": count[0] >= limit, "occurrences": tree}


def selection(app) -> dict:
    if not safe(app.Documents, "Count"):   # ActiveSelectSet raises a bare COM error without a document
        return {"count": 0, "items": [], "note": "no document is open"}
    ss = app.ActiveSelectSet
    out = []
    for i, o in items(ss, limit=200):
        out.append({"index": i, "com_type": com_type(o), "type": object_type_name(o), "name": safe(o, "Name")})
    return {"count": safe(ss, "Count"), "items": out}


# ---------------------------------------------------------------- generic read-only inspector
_SEG = re.compile(r"\s*([A-Za-z_][A-Za-z0-9_]*)\s*(\((.*?)\))?\s*(?:\.|$)")


def _parse_path(path: str):
    path = path.strip()
    if path.startswith("app."):
        path = path[4:]
    pos, segs = 0, []
    while pos < len(path):
        m = _SEG.match(path, pos)
        if not m or m.end() == pos:
            raise ValueError(f"Cannot parse path near: {path[pos:]!r}")
        args = ()
        if m.group(2) is not None:
            raw = m.group(3).strip()
            args = ast.literal_eval(f"({raw},)") if raw else ()
        segs.append((m.group(1), m.group(2) is not None, tuple(args)))
        pos = m.end()
    return segs


def _member_info(obj, name: str):
    t = com_type(obj)
    e = api_docs.index().types.get((t or "").lower())
    return t, (e.members.get(name.lower()) if e else None)


def _snapshot(obj, max_props: int = 60) -> dict:
    t = com_type(obj)
    e = api_docs.index().types.get((t or "").lower())
    out: dict[str, Any] = {"_object": t}
    if e is None:
        return out
    n = 0
    for m in e.raw.get("members", []):
        if m["kind"] != "property" or m.get("hidden") or m.get("params") or m.get("access") == "write-only":
            continue
        rtype = (m.get("returns") or "").rstrip("*")
        is_enum = rtype in api_docs.index().enum_by_type
        if rtype not in SCALAR_TYPES and not is_enum:
            continue
        val = safe(obj, m["name"], "<error>")
        if is_enum and isinstance(val, int):
            val = api_docs.enum_name(rtype, val) or val
        out[m["name"]] = jsonable(val)
        n += 1
        if n >= max_props:
            break
    if "Count" in out and e.members.get("item"):
        out["_items"] = [{"index": i, "_object": com_type(x), "Name": safe(x, "Name")}
                         for i, x in items(obj, limit=25)]
    return out


def inspect_path(app, path: str, snapshot: bool = True) -> dict:
    """Evaluate a dotted path from Application, read-only. Calls are allowed only for Item(...), Get*(...)
    (minus dialog-opening ones) and properties that take arguments."""
    from solid_edge_mcp.com_worker import error_text  # local: com_worker is the lower layer

    obj = app
    walked = "Application"
    for name, called, args in _parse_path(path):
        tname, info = _member_info(obj, name)
        kind = info["kind"] if info else None
        lname = name.lower()
        step = f".{name}" + (f"({', '.join(map(repr, args))})" if called else "")
        if called:
            ok = (lname == "item" or kind == "property"
                  or (lname.startswith("get") and lname not in UNSAFE_GETTERS)
                  or lname in ("query",))
            if not ok:
                raise PermissionError(f"{tname}.{name}(...) is not allowed in the read-only inspector")
            if tname == "Documents" and lname == "item" and len(args) == 1 and isinstance(args[0], str):
                # Documents.Item takes an index only; a name (or path) is looked up among the open documents
                obj = resolve_document(app, args[0])
                walked += step
                continue
        else:
            if kind == "method" and lname != "item":
                raise ValueError(f"{tname}.{name} is a method; call it with parentheses (only Get*/Item allowed)")
            if info is None and tname is not None and api_docs.index().types.get(tname.lower()):
                raise AttributeError(f"{tname} has no member {name!r} (check se_api action='describe' name='{tname}')")
        try:
            nxt = getattr(obj, name)(*args) if called else getattr(obj, name)
        except Exception as e:  # noqa: BLE001
            hint = ""
            if lname == "item" and safe(obj, "Count") is not None:
                hint = f"; {tname or 'the collection'} has {safe(obj, 'Count')} item(s), indexed from 1"
            raise ValueError(f"{walked}{step} failed: {error_text(e)}{hint} (reached {walked}, a "
                             f"{tname or 'value'})") from e
        if not called and callable(nxt) and not hasattr(nxt, "_oleobj_"):
            raise ValueError(f"{tname}.{name} needs arguments; use {name}(...)")
        obj = nxt
        walked += step
    if hasattr(obj, "_oleobj_"):
        return {"path": walked, "value": _snapshot(obj) if snapshot else {"_object": com_type(obj)}}
    return {"path": walked, "value": jsonable(obj)}
