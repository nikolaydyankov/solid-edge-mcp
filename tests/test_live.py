"""Live smoke test: needs Solid Edge running with at least one document open.

    .venv\\Scripts\\python tests\\test_live.py [--stdio]

Calls every tool through a real MCP client (in-process by default, or by launching the server over stdio)
and prints a short result for each. Read-only: nothing in Solid Edge is modified.
"""
from __future__ import annotations

import asyncio
import json
import sys

from mcp import Client, StdioServerParameters

CALLS = [
    ("se_status", {}),
    ("se_document_info", {}),
    ("se_feature_tree", {}),
    ("se_variables", {}),
    ("se_properties", {"property_set": "SummaryInformation"}),
    ("se_part_geometry", {}),
    ("se_assembly_occurrences", {}),  # expected error on a part
    ("se_selection", {}),
    ("se_inspect", {"path": "ActiveDocument.Models.Item(1).Body"}),
    ("se_inspect", {"path": "ActiveDocument.Close()"}),  # expected refusal
    ("se_api_search", {"query": "occurrence transform", "limit": 3}),
    ("se_api_describe", {"name": "Models.AddFiniteExtrudedProtrusion", "include_example": False}),
]


async def main(stdio: bool) -> int:
    if stdio:
        target = StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"])
    else:
        from solid_edge_mcp.server import mcp
        target = mcp
    failures = 0
    async with Client(target) as client:
        tools = await client.list_tools()
        print(f"{len(tools.tools)} tools:", ", ".join(t.name for t in tools.tools))
        for name, args in CALLS:
            res = await client.call_tool(name, args)
            text = " ".join(getattr(c, "text", "") for c in res.content)
            expected_error = name == "se_assembly_occurrences" or args.get("path", "").endswith("Close()")
            ok = bool(res.is_error) == expected_error
            failures += not ok
            print(f"[{'ok' if ok else 'FAIL'}] {name} {json.dumps(args)} error={res.is_error}\n    {text[:300]}")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    sys.exit(asyncio.run(main("--stdio" in sys.argv)))
