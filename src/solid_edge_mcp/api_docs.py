"""Searchable index over the generated API reference (docs/api-reference/json) and the SDK help mirror
(docs/sdk-2022/reference). Loaded lazily, once per process."""
from __future__ import annotations

import functools
import json
import os
import re
from dataclasses import dataclass, field
from pathlib import Path

DOCS = Path(os.environ.get("SE_MCP_DOCS", Path(__file__).resolve().parents[2] / "docs"))
JSON_DIR = DOCS / "api-reference" / "json"
SDK_DIR = DOCS / "sdk-2022" / "reference"
ENUM_SIBLINGS = 40   # describe of one enum value: at most this many values of its enum


@dataclass
class TypeEntry:
    lib: str
    name: str
    kind: str
    doc: str
    raw: dict
    members: dict = field(default_factory=dict)  # lower name -> member dict


@dataclass
class Index:
    types: dict  # lower type name -> TypeEntry (dispinterface/coclass/enum/struct; vtable twins skipped)
    enum_values: dict  # enum member name (exact) -> (enum type, value)
    enum_by_type: dict  # enum type name -> {value: member name}


def _sig(m: dict) -> str:
    ps = []
    for p in m.get("params", []):
        s = f'{p["name"]}: {p["type"]}'
        d = p.get("dir", [])
        if "out" in d:
            s = ("[in,out] " if "in" in d else "[out] ") + s
        if p.get("optional"):
            s = "[" + s + (f' = {p["default"]}' if "default" in p else "") + "]"
        ps.append(s)
    ret = m.get("returns") or "void"
    if m["kind"] == "property":
        args = f'({", ".join(ps)})' if ps else ""
        return f'{m["name"]}{args}: {ret}  ({m.get("access", "")} property)'
    return f'{m["name"]}({", ".join(ps)}) -> {ret}'


@functools.lru_cache(maxsize=1)
def index() -> Index:
    types, enum_values, enum_by_type = {}, {}, {}
    for f in sorted(JSON_DIR.glob("*.json")):
        if f.name.startswith("_"):
            continue
        lib = json.loads(f.read_text(encoding="utf-8"))
        for t in lib["types"]:
            if t["kind"] == "interface" and re.match(r"^_I.+Auto$", t["name"]):
                continue
            key = t["name"].lower()
            if key in types and types[key].kind == "dispinterface":
                continue  # keep the first dispinterface definition
            e = TypeEntry(lib["name"], t["name"], t["kind"], t.get("doc", ""), t)
            for m in t.get("members", []):
                e.members.setdefault(m["name"].lower(), m)
            types[key] = e
            if t["kind"] == "enum":
                by_val = enum_by_type.setdefault(t["name"], {})
                for v in t["values"]:
                    enum_values.setdefault(v["name"], (t["name"], v["value"]))
                    by_val.setdefault(v["value"], v["name"])
    return Index(types, enum_values, enum_by_type)


# ---------------------------------------------------------------- enums
def enum_name(enum_type: str, value) -> str | None:
    try:
        return index().enum_by_type.get(enum_type, {}).get(int(value))
    except (TypeError, ValueError):
        return None


def enum_value(name: str) -> int | None:
    hit = index().enum_values.get(name)
    return hit[1] if hit else None


# ---------------------------------------------------------------- search
def search(query: str, kind: str | None = None, library: str | None = None, limit: int = 25) -> list[dict]:
    """Rank types, members and enum values by how well their names (and docs) match the query words."""
    words = [w.lower() for w in re.findall(r"[A-Za-z0-9_]+", query)]
    if not words:
        return []
    ix = index()
    results = []

    def score(name: str, doc: str) -> float:
        n, d = name.lower(), (doc or "").lower()
        s = 0.0
        for w in words:
            if n == w:
                s += 10
            elif w in n:
                s += 4 + (2 if n.startswith(w) else 0)
            elif w in d:
                s += 1
            else:
                return 0.0
        return s - len(name) / 200

    for e in ix.types.values():
        if library and e.lib.lower() != library.lower():
            continue
        if kind in (None, "type") or kind == e.kind:
            s = score(e.name, e.doc)
            if s:
                results.append((s + 1, {"kind": e.kind, "name": e.name, "library": e.lib, "doc": e.doc[:200]}))
        if kind in (None, "member") and e.kind in ("dispinterface", "interface"):
            for m in e.raw.get("members", []):
                if m.get("hidden"):
                    continue
                s = score(f'{e.name} {m["name"]}', m.get("doc", ""))
                if s:
                    results.append((s, {"kind": m["kind"], "name": f'{e.name}.{m["name"]}', "library": e.lib,
                                        "signature": _sig(m), "doc": (m.get("doc") or "")[:200]}))
        if kind in (None, "enum_value") and e.kind == "enum":
            for v in e.raw["values"]:
                s = score(v["name"], v.get("doc", ""))
                if s:
                    results.append((s - 0.5, {"kind": "enum_value", "name": v["name"], "enum": e.name,
                                              "value": v["value"], "doc": (v.get("doc") or "")[:200]}))
    results.sort(key=lambda r: -r[0])
    return [r for _, r in results[:limit]]


# ---------------------------------------------------------------- describe
def _sdk_section(lib: str, type_name: str, member: str | None) -> str | None:
    p = SDK_DIR / lib / f"{type_name}.md"
    if not p.exists():
        hits = list(SDK_DIR.glob(f"*/{type_name}.md"))
        if not hits:
            return None
        p = hits[0]
    text = p.read_text(encoding="utf-8")
    if member is None:
        first = text.find('<a id="')
        return text[:first].strip() if first > 0 else text[:6000]
    m = re.search(rf'<a id="{re.escape(member.lower())}"></a>(.*?)(?=<a id="|\Z)', text, re.S)
    return m.group(1).strip() if m else None


def describe(name: str, include_example: bool = True, max_chars: int = 12000) -> dict:
    """Describe 'Type', 'Type.Member', an enum type, or an enum value name like 'igSymmetric'."""
    ix = index()
    name = name.strip()
    type_name, _, member = name.partition(".")
    e = ix.types.get(type_name.lower())
    if e is None:
        if name in ix.enum_values:
            enum_t, val = ix.enum_values[name]
            sib = sorted(ix.enum_by_type[enum_t].items())
            out = {"kind": "enum_value", "name": name, "enum": enum_t, "value": val, "values_in_enum": len(sib)}
            te = ix.types.get(enum_t.lower())
            raw = next((v for v in te.raw.get("values", []) if v["name"] == name), None) if te else None
            if raw and raw.get("doc"):
                out["doc"] = raw["doc"]
            if len(sib) <= ENUM_SIBLINGS:
                out["siblings"] = {v: n for v, n in sib}
            else:   # a big enum (some have hundreds of values): only the neighbours by value
                at = next((k for k, (v, _) in enumerate(sib) if v == val), 0)
                near = sib[max(0, at - ENUM_SIBLINGS // 2):at + ENUM_SIBLINGS // 2 + 1]
                out["siblings"] = {v: n for v, n in near}
                out["note"] = (f"{len(near)} of {len(sib)} values shown (the nearest by value); se_api action "
                               f"'describe' name '{enum_t}' lists all")
            return out
        import difflib
        names = [t.name for t in ix.types.values()]
        close = difflib.get_close_matches(type_name, names, n=8, cutoff=0.7)
        return {"error": f"Unknown type '{type_name}'. Try se_api (action 'search').",
                "suggestions": close or [r["name"] for r in search(type_name, limit=8)]}

    if not member:
        out = {"kind": e.kind, "name": e.name, "library": e.lib, "doc": e.doc}
        if e.kind == "enum":
            out["values"] = {v["name"]: v["value"] for v in e.raw["values"]}
        elif e.kind == "coclass":
            out["implements"] = e.raw.get("implements")
        else:
            ms = [m for m in e.raw.get("members", []) if not m.get("hidden")]
            out["properties"] = [_sig(m) for m in ms if m["kind"] == "property"]
            out["methods"] = [_sig(m) for m in ms if m["kind"] != "property"]
        sdk = _sdk_section(e.lib, e.name, None)
        if sdk:
            out["sdk_help"] = sdk[:max_chars]
        return out

    m = e.members.get(member.lower())
    if m is None:
        close = [k for k in e.members if member.lower() in k][:10]
        return {"error": f"'{e.name}' has no member '{member}'.", "similar": [e.members[k]["name"] for k in close]}
    out = {"kind": m["kind"], "name": f'{e.name}.{m["name"]}', "library": e.lib, "signature": _sig(m),
           "doc": m.get("doc", ""), "dispid": m.get("dispid")}
    enum_params = {}
    for p in m.get("params", []) + ([{"type": m.get("returns") or ""}]):
        t = (p.get("type") or "").rstrip("*")
        if t in ix.enum_by_type and len(ix.enum_by_type[t]) <= 300:
            enum_params[t] = {n: v for v, n in sorted(ix.enum_by_type[t].items())}
    if enum_params:
        out["enum_values"] = enum_params
    sdk = _sdk_section(e.lib, e.name, m["name"])
    if sdk:
        if not include_example:
            sdk = re.split(r"\*\*Example", sdk)[0]
        out["sdk_help"] = sdk[:max_chars] + ("\n…(truncated)" if len(sdk) > max_chars else "")
    return out
