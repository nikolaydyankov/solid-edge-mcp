"""Live modelling test: needs Solid Edge running. Creates a NEW part document, builds a small bracket through the
MCP tools, checks volumes, exercises the failure/rollback paths, then closes the document without saving.
The user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_modeling.py [--stdio] [--keep] [--out DIR]

--keep leaves the test part open; --out writes a screenshot and a STEP export there (default: %TEMP%).
"""
from __future__ import annotations

import asyncio
import json
import math
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters

MM3 = 1e-9


def vol(r):
    return r["body"]["volume_m3"] / MM3


async def main(stdio: bool, keep: bool, out_dir: str) -> int:
    if stdio:
        target = StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"])
    else:
        from solid_edge_mcp.server import mcp
        target = mcp
    failures = 0
    doc = None

    async with Client(target) as client:
        async def call(name, args, expect_error=False, check=None, label=""):
            nonlocal failures
            if doc and "document" not in args and name != "se_run_python" and args.get("action") != "new":
                args = {**args, "document": doc}
            res = await client.call_tool(name, args)
            texts = [getattr(c, "text", "") for c in res.content]
            images = [c for c in res.content if getattr(c, "type", "") == "image"]
            data = None
            if not res.is_error and texts:
                try:
                    data = json.loads(texts[-1])
                except ValueError:
                    data = texts[-1]
            ok = bool(res.is_error) == expect_error
            note = ""
            if ok and check and not res.is_error:
                try:
                    note = check(data, images) or ""
                except AssertionError as e:
                    ok, note = False, f"check failed: {e}"
            failures += not ok
            shown = (texts[-1] if texts else "")[:260].replace("\n", " ")
            print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        r = await call("se_document", {"action": "new", "kind": "part"})
        doc = r["name"]
        print("test document:", doc)

        def approx(expected, tol=0.5):
            def chk(r, _):
                v = vol(r)
                assert abs(v - expected) < tol, f"volume {v:.1f} mm3, expected {expected:.1f}"
                return f"volume {v:.1f} mm3"
            return chk

        plate = 120 * 80 * 10 - 4 * math.pi * 4 ** 2 * 10
        await call("se_extrude", {
            "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}] +
                      [{"type": "circle", "center": c, "diameter": 8} for c in ([10, 10], [110, 10], [10, 70], [110, 70])],
            "distance": 10}, check=approx(plate), label="base plate with 4 holes (nested profile)")

        boss = math.pi * 15 ** 2 * 20
        await call("se_extrude", {"shapes": [{"type": "circle", "center": [60, 40], "radius": 15}],
                                  "offset": 10, "distance": 20}, check=approx(plate + boss), label="boss on offset plane")

        hole = math.pi * 5 ** 2 * 30
        await call("se_extrude", {"shapes": [{"type": "circle", "center": [60, 40], "radius": 5}],
                                  "offset": 30, "operation": "cut", "through_all": True, "direction": "reverse"},
                   check=approx(plate + boss - hole), label="through-all hole down the boss")

        groove = math.pi * (15 ** 2 - 13 ** 2) * 3
        await call("se_revolve", {"shapes": [{"type": "rectangle", "corner": [73, 22], "width": 3, "height": 3}],
                                  "axis": [[60, 0], [60, 40]], "plane": "front", "offset": -40, "operation": "cut"},
                   check=approx(plate + boss - hole - groove, 1.0), label="revolved groove (front plane offset -40)")

        await call("se_extrude", {"shapes": [{"type": "slot", "start": [20, 40], "end": [20, 60], "width": 8}],
                                  "plane": "top", "operation": "cut", "distance": 10, "offset": 10,
                                  "direction": "reverse"},
                   check=approx(plate + boss - hole - groove - (20 * 8 + math.pi * 4 ** 2) * 10, 1.0),
                   label="slot cut")

        await call("se_extrude", {"shapes": [{"type": "circle", "center": [60, 40], "radius": 5}],
                                  "offset": -5, "operation": "cut", "distance": 2, "direction": "reverse"},
                   expect_error=True, label="cut that misses the body -> rolled back")
        await call("se_features", {}, check=lambda r, _: (
            None if [f["name"] for f in r["features"]][-1].startswith("ExtrudedCutout") and r["count"] == 5
            else (_ for _ in ()).throw(AssertionError(f"unexpected tree {[f['name'] for f in r['features']]}"))),
            label="tree unchanged after rollback")
        await call("se_extrude", {"shapes": [{"type": "polygon", "points": [[0, 0], [10, 10], [10, 0], [0, 10]]}],
                                  "distance": 5}, expect_error=True, label="self-intersecting profile rejected")

        await call("se_edges", {"parallel_to": "z", "within_box": [[-1, -1, -1], [121, 81, 11]]},
                   check=lambda r, _: f"{r['count']} vertical plate edges", label="list vertical plate edges")
        await call("se_edges", {"action": "round", "radius": 5}, expect_error=True, label="round without filter refused")
        r = await call("se_edges", {"action": "round", "radius": 5, "parallel_to": "z", "within_box": [[-1, -1, -1], [121, 81, 0.1 + 10]]},
                       label="round plate corners")
        await call("se_edges", {"geometry": "circle", "within_box": [[44, 24, 29.9], [76, 56, 30.1]]},
                   check=lambda r, _: f"{r['count']} circles on boss top", label="list boss top circles")
        await call("se_edges", {"action": "chamfer", "setback": 1, "geometry": "circle", "within_box": [[44, 24, 29.9], [76, 56, 30.1]]},
                   label="chamfer boss top")

        await call("se_variables", {"action": "set", "name": "ExtrudedProtrusion_2_FiniteDepth", "value": "25 mm"},
                   check=lambda r, _: (None if abs(r["body"]["range_max_mm"][2] - 35) < 1e-6
                                       else (_ for _ in ()).throw(AssertionError(r["body"]))),
                   label="boss height 20 -> 25 mm via variable")
        await call("se_variables", {"action": "set", "name": "Plate_T", "value": "10 mm", "create": True}, label="add user variable")
        await call("se_variables", {"action": "set", "name": "Nope_Var", "value": "1 mm"}, expect_error=True,
                   label="unknown variable rejected")
        await call("se_features", {"action": "suppress", "name": "Chamfer_1"}, label="suppress chamfer")
        await call("se_features", {"action": "suppress", "name": "Chamfer_1", "suppress": False}, label="unsuppress chamfer")
        await call("se_features", {}, check=lambda r, _: ", ".join(
            f"{f['name']}:{f.get('status')}" for f in r["features"]), label="feature tree")

        shot = os.path.join(out_dir, "se_mcp_test_bracket.png")
        await call("se_screenshot", {"view": "iso", "save_to": shot, "overwrite": True},
                   check=lambda r, imgs: (f"{len(imgs)} image(s)" if imgs else
                                          (_ for _ in ()).throw(AssertionError("no image"))), label="screenshot")
        step = os.path.join(out_dir, "se_mcp_test_bracket.stp")
        await call("se_document", {"action": "export", "path": step, "overwrite": True},
                   check=lambda r, _: f"{r['bytes']} bytes", label="export STEP")
        await call("se_run_python", {"code": f"d = app.Documents.Item('{doc}')\nresult = d.Models.Item(1).Body.Volume\n"
                                             "print('features', d.DesignEdgebarFeatures.Count)"},
                   check=lambda r, _: f"result={r['result']} stdout={r['stdout'].strip()}", label="run_python")
        await call("se_run_python", {"code": "1/0"},
                   check=lambda r, _: None if "ZeroDivisionError" in r.get("error", "") else
                   (_ for _ in ()).throw(AssertionError(r)), label="run_python error is reported")

        if not keep:
            await call("se_document", {"action": "close"}, expect_error=True, label="close refuses unsaved changes")
            await call("se_document", {"action": "close", "discard_changes": True}, label="close test document (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = tempfile.gettempdir()
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
