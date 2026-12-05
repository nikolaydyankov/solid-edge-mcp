"""Tool list test: needs no Solid Edge. Starts the server over stdio once per tool set (SE_MCP_TOOLSETS) and checks
which tools are listed, that the advertised schemas are compact (no generated titles, optional arguments without
`anyOf [X, null]`), the help topics, and that action tools reject missing arguments before touching Solid Edge.

    .venv\\Scripts\\python tests\\test_tools.py [--stdio]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys

from mcp import Client, StdioServerParameters

CORE = {"se_status", "se_document", "se_document_info", "se_properties", "se_variables", "se_screenshot", "se_api",
        "se_inspect", "se_run_python", "se_help"}
PART = {"se_features", "se_part_geometry", "se_extrude", "se_revolve", "se_edges", "se_hole", "se_pattern",
        "se_mirror", "se_face_feature", "se_sketch_feature", "se_sync_edit", "se_list_faces",
        "se_physical_properties"}
ASSEMBLY = {"se_occurrences", "se_relations", "se_check_interference", "se_measure", "se_assembly_pattern",
            "se_list_faces", "se_physical_properties"}
DRAWING = {"se_create_drawing", "se_drawing_info", "se_drawing_view", "se_list_view_geometry", "se_dimension",
           "se_parts_list", "se_hole_table", "se_sheet"}
CASES = [
    ("all", CORE | PART | ASSEMBLY | DRAWING),
    ("", CORE | PART | ASSEMBLY | DRAWING),
    ("part", CORE | PART),
    ("assembly", CORE | ASSEMBLY),
    ("drawing", CORE | DRAWING),
    ("part, Drawing", CORE | PART | DRAWING),
    ("core", CORE),
]


def _titles_or_null_unions(schema, path="") -> list[str]:
    bad = []
    if isinstance(schema, dict):
        for k, v in schema.items():
            if k == "title" and isinstance(v, str):
                bad.append(f"{path}.title")
            elif k == "properties" and isinstance(v, dict):
                for name, sub in v.items():
                    if isinstance(sub, dict) and sub.get("default", 0) is None:
                        bad.append(f"{path}.{name}: default null")
                    if isinstance(sub, dict) and {"type": "null"} in sub.get("anyOf", []):
                        bad.append(f"{path}.{name}: anyOf null")
                    bad += _titles_or_null_unions(sub, f"{path}.{name}")
            else:
                bad += _titles_or_null_unions(v, f"{path}.{k}")
    elif isinstance(schema, list):
        for i, s in enumerate(schema):
            bad += _titles_or_null_unions(s, f"{path}[{i}]")
    return bad


async def main() -> int:
    failures = 0

    def report(ok, label, note=""):
        nonlocal failures
        failures += not ok
        print(f"[{'ok' if ok else 'FAIL'}] {label} {note}")

    for toolsets, expected in CASES:
        env = {**os.environ, "SE_MCP_TOOLSETS": toolsets}
        target = StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"], env=env)
        async with Client(target) as client:
            tools = (await client.list_tools()).tools
            names = [t.name for t in tools]
            got = set(names)
            report(got == expected and len(names) == len(got), f"tool set {toolsets!r}: {len(names)} tools",
                   f"missing {sorted(expected - got)} extra {sorted(got - expected)}" if got != expected else "")
            if toolsets != "all":
                continue
            size = sum(len(json.dumps(t.model_dump(exclude_none=True))) for t in tools)
            report(size < 60000, "advertised size", f"{size} chars")
            bad = [f"{t.name}{b}" for t in tools for b in _titles_or_null_unions(t.input_schema)]
            report(not bad, "input schemas compact", "; ".join(bad[:5]))
            bad = [t.name for t in tools if "title" in (t.output_schema or {})]
            report(not bad, "output schemas without titles", ", ".join(bad))

            res = await client.call_tool("se_help", {"topic": "assembly"})
            text = " ".join(getattr(c, "text", "") for c in res.content)
            report(not res.is_error and "se_relations" in text, "se_help assembly", text[:80].replace("\n", " "))
            res = await client.call_tool("se_help", {"topic": "synchronous"})
            text = " ".join(getattr(c, "text", "") for c in res.content)
            report(not res.is_error and "se_sync_edit" in text, "se_help synchronous", text[:80].replace("\n", " "))
            res = await client.call_tool("se_help", {"topic": "nonsense"})
            report(bool(res.is_error), "se_help unknown topic refused")

            for name, args, needs in [
                ("se_document", {"action": "open"}, "path"),
                ("se_document", {"action": "export"}, "path"),
                ("se_document", {"action": "activate"}, "document"),
                ("se_properties", {"action": "set"}, "properties"),
                ("se_variables", {"action": "set", "name": "x"}, "value"),
                ("se_features", {"action": "delete"}, "name"),
                ("se_edges", {"action": "round"}, "radius"),
                ("se_edges", {"action": "chamfer"}, "setback"),
                ("se_occurrences", {"action": "place"}, "path"),
                ("se_occurrences", {"action": "move"}, "occurrence"),
                ("se_relations", {"action": "add", "occurrence1": "a"}, "kind"),
                ("se_relations", {"action": "delete"}, "index"),
                ("se_drawing_view", {"action": "edit"}, "view"),
                ("se_dimension", {"action": "add", "view": "1"}, "kind"),
                ("se_dimension", {"action": "delete"}, "index"),
                ("se_api", {"action": "describe"}, "name"),
                ("se_features", {"action": "info"}, "name"),
                ("se_features", {"action": "rename", "name": "x"}, "new_name"),
                ("se_features", {"action": "reorder", "name": "x"}, "target"),
                ("se_face_feature", {"kind": "shell"}, "thickness"),
                ("se_face_feature", {"kind": "draft", "faces": ["face:+x"]}, "angle_deg"),
                ("se_sketch_feature", {"kind": "loft"}, "sections"),
                ("se_sketch_feature", {"kind": "sweep", "sections": []}, "path"),
                ("se_sketch_feature", {"kind": "rib", "path": {}}, "thickness"),
                ("se_sketch_feature", {"kind": "helix"}, "sections"),
                ("se_sketch_feature", {"kind": "helix", "sections": [{}]}, "axis"),
                ("se_features", {"action": "edit_sketch", "name": "x"}, "shapes"),
                ("se_features", {"action": "edit_sketch"}, "name"),
                ("se_sync_edit", {"action": "set_dimension"}, "name"),
                ("se_sync_edit", {"action": "set_dimension", "name": "x"}, "value"),
                ("se_sync_edit", {"action": "move"}, "faces"),
                ("se_sync_edit", {"action": "move", "faces": ["face:+z"]}, "distance"),
                ("se_sync_edit", {"action": "rotate", "faces": ["face:+z"]}, "angle_deg"),
                ("se_sync_edit", {"action": "rotate", "faces": ["face:+z"], "angle_deg": 5}, "axis"),
                ("se_sync_edit", {"action": "radius", "faces": ["face:+z"]}, "distance"),
                ("se_sync_edit", {"action": "delete"}, "faces"),
            ]:
                res = await client.call_tool(name, args)
                text = " ".join(getattr(c, "text", "") for c in res.content)
                report(bool(res.is_error) and needs in text, f"{name} {args} needs {needs}", text[:100])
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
