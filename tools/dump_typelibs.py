"""Dump Solid Edge COM type libraries into Markdown + JSON reference docs.

Usage: .venv\\Scripts\\python tools\\dump_typelibs.py [SE_PROGRAM_DIR] [OUT_DIR]
"""
import json
import os
import re
import sys

import pythoncom

SE_PROGRAM = sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files\Siemens\Solid Edge 2026\Program"
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "..", "docs", "api-reference")

# Main automation libraries (the ones the SDK documents), plus useful extras.
LIBS = [
    "framewrk.tlb", "fwksupp.tlb", "Part.tlb", "assembly.tlb", "draft.tlb",
    "geometry.tlb", "constant.tlb", "RevMgr.tlb", "DesMgr.tlb", "StructureEditor.tlb",
    "ddmseapi.tlb", "CAEInterfaces.tlb", "FEAAnalysisAdaptor.tlb", "FEAnalysisAdaptor.tlb",
    "InstallData.tlb", "partattr.tlb", "REFATTR.tlb", "SEPreview.tlb", "SeThumbnail.tlb",
    "SE3Dtrans.tlb", "SEAcisTrans.tlb", "EdgeManager.tlb", "StdParts\\StdParts.tlb",
    "StdParts\\PFCOM.tlb", "SERecordAndPublish\\SERecordAndPublish.tlb", "DataPath.tlb",
    "SolidEdgeGateway.tlb", "iCnct.tlb", "SEElectricalConnector.tlb",
]

VT = {
    pythoncom.VT_EMPTY: "Empty", pythoncom.VT_NULL: "Null", pythoncom.VT_I2: "Short",
    pythoncom.VT_I4: "Long", pythoncom.VT_R4: "Single", pythoncom.VT_R8: "Double",
    pythoncom.VT_CY: "Currency", pythoncom.VT_DATE: "Date", pythoncom.VT_BSTR: "String",
    pythoncom.VT_DISPATCH: "Object", pythoncom.VT_ERROR: "SCODE", pythoncom.VT_BOOL: "Boolean",
    pythoncom.VT_VARIANT: "Variant", pythoncom.VT_UNKNOWN: "IUnknown", pythoncom.VT_DECIMAL: "Decimal",
    pythoncom.VT_I1: "Char", pythoncom.VT_UI1: "Byte", pythoncom.VT_UI2: "UShort",
    pythoncom.VT_UI4: "ULong", pythoncom.VT_I8: "LongLong", pythoncom.VT_UI8: "ULongLong",
    pythoncom.VT_INT: "Int", pythoncom.VT_UINT: "UInt", pythoncom.VT_VOID: "void",
    pythoncom.VT_HRESULT: "HRESULT", pythoncom.VT_LPSTR: "LPSTR", pythoncom.VT_LPWSTR: "LPWSTR",
    pythoncom.VT_SAFEARRAY: "SAFEARRAY",
}
TKIND = {
    pythoncom.TKIND_ENUM: "enum", pythoncom.TKIND_RECORD: "struct", pythoncom.TKIND_MODULE: "module",
    pythoncom.TKIND_INTERFACE: "interface", pythoncom.TKIND_DISPATCH: "dispinterface",
    pythoncom.TKIND_COCLASS: "coclass", pythoncom.TKIND_ALIAS: "alias", pythoncom.TKIND_UNION: "union",
}
INVKIND = {pythoncom.INVOKE_FUNC: "method", pythoncom.INVOKE_PROPERTYGET: "get",
           pythoncom.INVOKE_PROPERTYPUT: "put", pythoncom.INVOKE_PROPERTYPUTREF: "putref"}
PARAMFLAG_FIN, PARAMFLAG_FOUT, PARAMFLAG_FRETVAL, PARAMFLAG_FOPT, PARAMFLAG_FHASDEFAULT = 1, 2, 8, 16, 32


def type_name(ti, tdesc):
    """tdesc is either an int VT or a tuple (VT, sub)."""
    if isinstance(tdesc, int):
        return VT.get(tdesc, f"VT_{tdesc}")
    vt, sub = tdesc[0], tdesc[1]
    if vt == pythoncom.VT_PTR:
        return type_name(ti, sub) + "*"
    if vt == pythoncom.VT_SAFEARRAY:
        return "SAFEARRAY(" + type_name(ti, sub) + ")"
    if vt == pythoncom.VT_CARRAY:
        return "CARRAY(" + type_name(ti, sub[0] if isinstance(sub, tuple) else sub) + ")"
    if vt == pythoncom.VT_USERDEFINED:
        try:
            return ti.GetRefTypeInfo(sub).GetDocumentation(-1)[0]
        except pythoncom.com_error:
            return f"<userdefined {sub}>"
    return VT.get(vt, f"VT_{vt}")


def clean(s):
    return (s or "").strip()


def dump_func(ti, fd, names_cache):
    names = ti.GetNames(fd.memid)
    name = names[0]
    doc = ti.GetDocumentation(fd.memid)
    params = []
    for i, arg in enumerate(fd.args):
        tdesc, flags, default = arg
        pname = names[i + 1] if i + 1 < len(names) else f"arg{i}"
        p = {"name": pname, "type": type_name(ti, tdesc)}
        dirs = []
        if flags & PARAMFLAG_FIN: dirs.append("in")
        if flags & PARAMFLAG_FOUT: dirs.append("out")
        if flags & PARAMFLAG_FRETVAL: dirs.append("retval")
        if dirs: p["dir"] = dirs
        if flags & PARAMFLAG_FOPT or (fd.cParamsOpt and i >= len(fd.args) - fd.cParamsOpt):
            p["optional"] = True
        if flags & PARAMFLAG_FHASDEFAULT and default is not None:
            p["default"] = repr(default)
        params.append(p)
    ret = type_name(ti, fd.rettype[0])
    # For vtable interfaces the logical return is the [retval] param.
    retvals = [p for p in params if "retval" in p.get("dir", [])]
    if retvals:
        ret = retvals[0]["type"].rstrip("*")
        params = [p for p in params if "retval" not in p.get("dir", [])]
    if ret == "HRESULT":
        ret = "void"
    return {
        "name": name, "kind": INVKIND.get(fd.invkind, str(fd.invkind)), "dispid": fd.memid,
        "params": params, "returns": ret, "doc": clean(doc[1]),
        "hidden": bool(fd.wFuncFlags & pythoncom.FUNCFLAG_FHIDDEN),
        "restricted": bool(fd.wFuncFlags & pythoncom.FUNCFLAG_FRESTRICTED),
    }


def dump_type(tlb, idx):
    ti = tlb.GetTypeInfo(idx)
    ta = ti.GetTypeAttr()
    name, doc, _, _ = tlb.GetDocumentation(idx)
    kind = TKIND.get(ta.typekind, str(ta.typekind))
    entry = {"name": name, "kind": kind, "guid": str(ta.iid), "doc": clean(doc)}
    if ta.typekind == pythoncom.TKIND_ENUM:
        entry["values"] = []
        for i in range(ta.cVars):
            vd = ti.GetVarDesc(i)
            vname, vdoc, _, _ = ti.GetDocumentation(vd.memid)
            entry["values"].append({"name": vname, "value": vd.value, "doc": clean(vdoc)})
    elif ta.typekind == pythoncom.TKIND_RECORD:
        entry["fields"] = []
        for i in range(ta.cVars):
            vd = ti.GetVarDesc(i)
            vname, vdoc, _, _ = ti.GetDocumentation(vd.memid)
            entry["fields"].append({"name": vname, "type": type_name(ti, vd.elemdescVar[0]), "doc": clean(vdoc)})
    elif ta.typekind == pythoncom.TKIND_COCLASS:
        entry["implements"] = []
        for i in range(ta.cImplTypes):
            flags = ti.GetImplTypeFlags(i)
            ref = ti.GetRefTypeInfo(ti.GetRefTypeOfImplType(i))
            entry["implements"].append({
                "name": ref.GetDocumentation(-1)[0],
                "default": bool(flags & pythoncom.IMPLTYPEFLAG_FDEFAULT),
                "source": bool(flags & pythoncom.IMPLTYPEFLAG_FSOURCE),
            })
    elif ta.typekind == pythoncom.TKIND_ALIAS:
        entry["aliasOf"] = type_name(ti, ta.tdescAlias)
    elif ta.typekind in (pythoncom.TKIND_DISPATCH, pythoncom.TKIND_INTERFACE):
        entry["dual"] = bool(ta.wTypeFlags & pythoncom.TYPEFLAG_FDUAL)
        entry["hidden"] = bool(ta.wTypeFlags & pythoncom.TYPEFLAG_FHIDDEN)
        if ta.cImplTypes:
            try:
                entry["inherits"] = ti.GetRefTypeInfo(ti.GetRefTypeOfImplType(0)).GetDocumentation(-1)[0]
            except pythoncom.com_error:
                pass
        members, seen = [], set()
        base_skip = {"QueryInterface", "AddRef", "Release", "GetTypeInfoCount", "GetTypeInfo",
                     "GetIDsOfNames", "Invoke"}
        for i in range(ta.cFuncs):
            fd = ti.GetFuncDesc(i)
            f = dump_func(ti, fd, None)
            if f["name"] in base_skip:
                continue
            members.append(f)
        # Dispinterface properties declared as variables
        for i in range(ta.cVars):
            vd = ti.GetVarDesc(i)
            vname, vdoc, _, _ = ti.GetDocumentation(vd.memid)
            members.append({"name": vname, "kind": "property", "dispid": vd.memid, "params": [],
                            "returns": type_name(ti, vd.elemdescVar[0]), "doc": clean(vdoc),
                            "hidden": False, "restricted": False})
        entry["members"] = merge_props(members)
    return entry


def merge_props(members):
    """Collapse get/put/putref pairs into one 'property' entry."""
    out, props = [], {}
    for m in members:
        if m["kind"] in ("get", "put", "putref"):
            key = m["name"]
            p = props.get(key)
            if p is None:
                p = {"name": key, "kind": "property", "dispid": m["dispid"], "access": [],
                     "params": [], "returns": None, "doc": m["doc"], "hidden": m["hidden"],
                     "restricted": m["restricted"]}
                props[key] = p
                out.append(p)
            p["access"].append(m["kind"])
            if m["kind"] == "get":
                p["returns"] = m["returns"]
                p["params"] = m["params"]
            elif p["returns"] is None and m["params"]:
                p["returns"] = m["params"][-1]["type"]
                if not p["params"]:
                    p["params"] = m["params"][:-1]
            if not p["doc"]:
                p["doc"] = m["doc"]
        else:
            out.append(m)
    for p in props.values():
        acc = p["access"]
        p["access"] = "read/write" if "get" in acc and ("put" in acc or "putref" in acc) else (
            "read-only" if "get" in acc else "write-only")
    return out


def sig(m):
    ps = []
    for p in m["params"]:
        s = f'{p["name"]} As {p["type"]}'
        if "out" in p.get("dir", []) and "in" not in p.get("dir", []):
            s = "[out] " + s
        elif "out" in p.get("dir", []):
            s = "[in,out] " + s
        if p.get("optional"):
            s = "[" + s + (f' = {p["default"]}' if "default" in p else "") + "]"
        ps.append(s)
    return f'{m["name"]}({", ".join(ps)})'


def md_escape(s):
    return s.replace("|", "\\|").replace("\n", " ")


ORDER = ["coclass", "dispinterface", "interface", "enum", "struct", "alias", "module", "union"]


def is_vtable_dup(t, disp_names):
    m = re.match(r"^_I(.+)Auto$", t["name"])
    return t["kind"] == "interface" and m and m.group(1) in disp_names


def type_body(t, link):
    """Markdown body for one type. link(name) -> markdown link or code span."""
    k = t["kind"]
    L = [f'## {t["name"]}\n']
    meta = f'*{k}*'
    if t.get("inherits") and t["inherits"] not in ("IDispatch", "IUnknown"):
        meta += f' · inherits {link(t["inherits"])}'
    if t.get("hidden"): meta += " · hidden"
    meta += f' · `{t["guid"]}`'
    L.append(meta + "\n")
    if t["doc"]: L.append(t["doc"] + "\n")
    if k == "enum":
        L.append("| Name | Value | Description |\n|---|---|---|")
        for v in t["values"]:
            L.append(f'| {v["name"]} | {v["value"]} | {md_escape(v["doc"])} |')
    elif k == "struct":
        L.append("| Field | Type | Description |\n|---|---|---|")
        for f in t["fields"]:
            L.append(f'| {f["name"]} | {link(f["type"])} | {md_escape(f["doc"])} |')
    elif k == "coclass":
        for im in t["implements"]:
            tags = [x for x in ("default", "source") if im[x]]
            L.append(f'- {link(im["name"])}' + (f' ({", ".join(tags)})' if tags else ""))
    elif k == "alias":
        L.append(f'Alias of `{t["aliasOf"]}`')
    elif "members" in t:
        props = [m for m in t["members"] if m["kind"] == "property"]
        meths = [m for m in t["members"] if m["kind"] != "property"]
        if props:
            L.append("### Properties\n\n| Name | Type | Access | Description |\n|---|---|---|---|")
            for m in props:
                nm = sig(m) if m["params"] else m["name"]
                flag = " *(hidden)*" if m["hidden"] else ""
                L.append(f'| `{md_escape(nm)}`{flag} | {link(m["returns"])} | {m.get("access", "")} | {md_escape(m["doc"])} |')
            L.append("")
        if meths:
            L.append("### Methods\n\n| Signature | Returns | Description |\n|---|---|---|")
            for m in meths:
                flag = " *(hidden)*" if m["hidden"] else ""
                L.append(f'| `{md_escape(sig(m))}`{flag} | {link(m["returns"])} | {md_escape(m["doc"])} |')
    L.append("")
    return "\n".join(L)


def write_markdown(lib, outdir, global_types):
    """One folder per library: README.md index, one file per class/interface, enums.md."""
    base = re.sub(r"[^A-Za-z0-9_]+", "_", lib["name"])
    d = os.path.join(outdir, base)
    os.makedirs(d, exist_ok=True)
    disp_names = {t["name"] for t in lib["types"] if t["kind"] == "dispinterface"}

    def link(name):
        if not name:
            return ""
        bare = name.rstrip("*")
        bare = re.sub(r"^SAFEARRAY\((.*)\)$", r"\1", bare).rstrip("*")
        loc = global_types.get(bare)
        if loc is None:
            return f"`{name}`"
        tlib, tkind = loc
        target = f"enums.md#{bare.lower()}" if tkind == "enum" else f"{bare}.md"
        if tlib != base:
            target = f"../{tlib}/{target}"
        return f"[{name}]({target})"

    by_kind = {}
    skipped = []
    for t in lib["types"]:
        if is_vtable_dup(t, disp_names):
            skipped.append(t["name"])
            continue
        by_kind.setdefault(t["kind"], []).append(t)

    readme = [f'# {lib["name"]}', "", lib["doc"] or "", "",
              f'- Type library: `{lib["file"]}`', f'- LIBID: `{lib["guid"]}` (version {lib["version"]})',
              "",
              "> Auto-generated from the installed Solid Edge 2026 type library by `tools/dump_typelibs.py`. "
              "Descriptions are the library's own help strings. Signatures use VB-style notation; "
              "`[x]` marks optional parameters, `[out]` marks by-reference outputs.", ""]
    for k in ORDER:
        items = sorted(by_kind.get(k, []), key=lambda t: t["name"])
        if not items:
            continue
        readme.append(f"## {k} ({len(items)})\n")
        if k == "enum":
            readme.append("All enums are in [enums.md](enums.md).\n")
            for t in items:
                readme.append(f'- [{t["name"]}](enums.md#{t["name"].lower()}) — {md_escape(t["doc"])[:150]}')
        else:
            for t in items:
                n = len(t.get("members", []))
                extra = f" ({n} members)" if n else ""
                readme.append(f'- [{t["name"]}]({t["name"]}.md){extra} — {md_escape(t["doc"])[:150]}')
        readme.append("")
    if skipped:
        readme.append(f"## Omitted vtable interfaces ({len(skipped)})\n")
        readme.append("These `_I<Name>Auto` interfaces are the early-bound vtable twins of the dispinterfaces above "
                      "(same members); see the JSON dump for them.\n")
    with open(os.path.join(d, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme))

    enums = by_kind.get("enum", [])
    if enums:
        with open(os.path.join(d, "enums.md"), "w", encoding="utf-8") as f:
            f.write(f'# {lib["name"]} — enums\n\n')
            for t in sorted(enums, key=lambda t: t["name"]):
                f.write(type_body(t, link) + "\n")
    for k, items in by_kind.items():
        if k == "enum":
            continue
        for t in items:
            with open(os.path.join(d, t["name"] + ".md"), "w", encoding="utf-8") as f:
                f.write(f'<!-- {lib["name"]} ({lib["file"]}) -->\n[{lib["name"]}](README.md) / {t["name"]}\n\n')
                f.write(type_body(t, link))
    return base


def main():
    os.makedirs(os.path.join(OUT, "json"), exist_ok=True)
    libs = []
    for rel in LIBS:
        path = os.path.join(SE_PROGRAM, rel)
        if not os.path.exists(path):
            print("missing", path)
            continue
        try:
            tlb = pythoncom.LoadTypeLib(path)
        except pythoncom.com_error as e:
            print("failed", path, e)
            continue
        la = tlb.GetLibAttr()
        name, doc, _, _ = tlb.GetDocumentation(-1)
        lib = {"name": name, "doc": clean(doc), "file": rel, "guid": str(la[0]),
               "version": f"{la[3]}.{la[4]}", "types": []}
        for i in range(tlb.GetTypeInfoCount()):
            try:
                lib["types"].append(dump_type(tlb, i))
            except pythoncom.com_error as e:
                print("  type", i, "failed", e)
        libs.append(lib)

    # name -> (libfolder, kind); first library wins (framework before part etc.)
    global_types = {}
    for lib in libs:
        base = re.sub(r"[^A-Za-z0-9_]+", "_", lib["name"])
        for t in lib["types"]:
            if t["kind"] == "interface" and re.match(r"^_I.+Auto$", t["name"]):
                continue
            global_types.setdefault(t["name"], (base, t["kind"]))

    index = []
    for lib in libs:
        base = write_markdown(lib, OUT, global_types)
        with open(os.path.join(OUT, "json", base + ".json"), "w", encoding="utf-8") as f:
            json.dump(lib, f, indent=1)
        counts = {}
        for t in lib["types"]:
            counts[t["kind"]] = counts.get(t["kind"], 0) + 1
        nmem = sum(len(t.get("members", [])) for t in lib["types"] if t["kind"] != "interface")
        index.append({"lib": lib["name"], "file": lib["file"], "doc": lib["doc"], "folder": base,
                      "counts": counts, "members": nmem, "guid": lib["guid"], "version": lib["version"]})
        print(f'{lib["name"]:32s} {counts} dispatch-members={nmem}')
    with open(os.path.join(OUT, "json", "_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1)

    L = ["# Solid Edge 2026 COM API reference (generated)", "",
         "Generated from the type libraries in `C:\\Program Files\\Siemens\\Solid Edge 2026\\Program` "
         "by `tools/dump_typelibs.py`. Machine-readable JSON for every library is in [json/](json/).", "",
         "| Library | Type library file | Description | Classes/interfaces | Enums | Members |",
         "|---|---|---|---|---|---|"]
    for e in index:
        c = e["counts"]
        L.append(f'| [{e["lib"]}]({e["folder"]}/README.md) | `{e["file"]}` | {md_escape(e["doc"])} | '
                 f'{c.get("dispinterface", 0) + c.get("coclass", 0)} | {c.get("enum", 0)} | {e["members"]} |')
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
