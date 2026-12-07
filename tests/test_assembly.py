"""Live assembly test: needs Solid Edge running. Builds plate.par and pin.par in a scratch folder, assembles two
pins into the plate's holes with mates + axial aligns through the MCP tools, checks solved positions, exercises
the error paths, saves the assembly in the scratch folder and closes everything it opened. The user's own
documents are not touched.

    .venv\\Scripts\\python tests\\test_assembly.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters


def close(a, b, tol=1e-3):
    return all(abs(x - y) < tol for x, y in zip(a, b))


async def main(stdio: bool, keep: bool, out_dir: str) -> int:
    target = (StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"]) if stdio
              else __import__("solid_edge_mcp.server", fromlist=["mcp"]).mcp)
    os.makedirs(out_dir, exist_ok=True)
    failures = 0

    async with Client(target) as client:
        async def call(name, args, expect_error=False, check=None, label=""):
            nonlocal failures
            res = await client.call_tool(name, args)
            texts = [getattr(c, "text", "") for c in res.content]
            data = None
            if not res.is_error and texts:
                try:
                    data = json.loads(texts[-1])
                except ValueError:
                    data = texts[-1]
            ok, note = bool(res.is_error) == expect_error, ""
            if ok and check and not res.is_error:
                try:
                    note = check(data) or ""
                except (AssertionError, KeyError, IndexError, TypeError) as e:
                    ok, note = False, f"check failed: {e!r}"
            failures += not ok
            shown = (texts[-1] if texts else "")[:240].replace("\n", " ")
            print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        # ---- parts
        plate_path, pin_path = os.path.join(out_dir, "plate.par"), os.path.join(out_dir, "pin.par")
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 10, "shapes":
                                  [{"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}] +
                                  [{"type": "circle", "center": c, "diameter": 10}
                                   for c in ([20, 20], [100, 20], [20, 60], [100, 60])]}, label="plate")
        await call("se_document", {"action": "save", "document": doc, "path": plate_path, "overwrite": True})
        await call("se_document", {"action": "close", "document": "plate"})
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 30,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 10}]}, label="pin shank")
        await call("se_extrude", {"document": doc, "distance": 4, "offset": 30,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 16}]}, label="pin head")
        await call("se_document", {"action": "save", "document": doc, "path": pin_path, "overwrite": True})
        await call("se_document", {"action": "close", "document": "pin"})

        # ---- assembly
        asm = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        A = {"document": asm}
        await call("se_occurrences", {"action": "place", **A, "path": plate_path},
                   check=lambda r: expect(r["occurrence"]["grounded"], "first part should be grounded"),
                   label="place plate (grounded)")
        await call("se_occurrences", {"action": "place", **A, "path": pin_path, "position": [200, 0, 0]},
                   check=lambda r: expect(not r["occurrence"]["grounded"], "second part should be free"),
                   label="place pin 1 (free)")
        await call("se_occurrences", {"action": "place", **A, "path": pin_path, "position": [250, 0, 0], "rotation_deg": [90, 0, 0]},
                   check=lambda r: expect(close(r["occurrence"]["rotation_deg"], [90, 0, 0]), r["occurrence"]),
                   label="place pin 2 rotated")

        top = await call("se_list_faces", {**A, "occurrence": "plate.par:1", "normal": [0, 0, 1]},
                         check=lambda r: expect(r["count"] == 1 and abs(r["faces"][0]["plane_offset_mm"] - 10) < 1e-6,
                                                r), label="plate top face")
        top_id = top["faces"][0]["id"]
        holes = await call("se_list_faces", {**A, "occurrence": "plate.par:1", "geometry": "cylinder", "radius": 5},
                           check=lambda r: expect(r["count"] == 4, r["count"]), label="plate holes")
        hole = {tuple(round(v) for v in f["axis_point_mm"][:2]): f["id"] for f in holes["faces"]}

        async def pin_ids(occ):
            down = await call("se_list_faces", {**A, "occurrence": occ, "geometry": "plane"}, label=f"{occ} planes")
            shank = await call("se_list_faces", {**A, "occurrence": occ, "geometry": "cylinder", "radius": 5},
                               label=f"{occ} shank")
            # the pin's -Z faces are its bottom (circle, 78.5 mm2) and the head underside (annulus, 122.5 mm2)
            under = [f for f in down["faces"] if abs(f["area_mm2"] - 122.522) < 0.1]
            expect(len(under) == 1, f"head underside not found in {down}")
            return under[0]["id"], shank["faces"][0]["id"]

        u1, s1 = await pin_ids("pin.par:1")
        await call("se_relations", {"action": "add", **A, "kind": "mate", "occurrence1": "plate.par:1", "element1": {"face": top_id},
                                       "occurrence2": "pin.par:1", "element2": {"face": u1}}, label="mate pin1 head")
        await call("se_relations", {"action": "add", **A, "kind": "axial", "occurrence1": "plate.par:1",
                                       "element1": f"face:{hole[(20, 20)]}", "occurrence2": "pin.par:1",
                                       "element2": f"face:{s1}"},
                   check=lambda r: expect(close(r["occurrence2"]["position_mm"], [20, 20, -20]), r["occurrence2"]),
                   label="axial pin1 -> hole (20,20): pin at [20,20,-20]")

        u2, s2 = await pin_ids("pin.par:2")
        await call("se_relations", {"action": "add", **A, "kind": "mate", "occurrence1": "plate", "element1": {"face": top_id},
                                       "occurrence2": "pin.par:2", "element2": {"face": u2}, "offset": 2},
                   label="mate pin2 head with 2 mm gap")
        await call("se_relations", {"action": "add", **A, "kind": "axial", "occurrence1": "plate", "element1": {"face": hole[(100, 60)]},
                                       "occurrence2": "pin.par:2", "element2": {"face": s2}},
                   check=lambda r: expect(close(r["occurrence2"]["position_mm"][:3], [100, 60, -18]),
                                          r["occurrence2"]),
                   label="axial pin2 -> hole (100,60): pin at z=-18")

        await call("se_relations", {"action": "add", **A, "kind": "axial", "occurrence1": "plate", "element1": {"face": top_id},
                                       "occurrence2": "pin.par:2", "element2": {"face": s2}}, expect_error=True,
                   label="axial on a planar face rejected")
        await call("se_relations", {"action": "add", **A, "kind": "mate", "occurrence1": "plate", "element1": "plane:top",
                                       "occurrence2": "pin.par:1", "element2": "plane:top"}, expect_error=True,
                   label="conflicting mate rejected and removed")
        await call("se_relations", A,
                   check=lambda r: expect(r["count"] == 5 and all(x["status"] == "igRelation3dStatusSolved"
                                                                  for x in r["relations"]),
                                          [(x["type"], x["status"]) for x in r["relations"]]),
                   label="5 relations, all solved")

        # ---- free occurrence: move / ground / delete
        await call("se_occurrences", {"action": "place", **A, "path": pin_path, "position": [0, 0, 100]}, label="place pin 3")
        await call("se_occurrences", {"action": "move", **A, "occurrence": "pin.par:3", "translate": [10, 0, 0]},
                   check=lambda r: expect(close(r["occurrence"]["position_mm"], [10, 0, 100]), r),
                   label="translate pin 3")
        await call("se_occurrences", {"action": "move", **A, "occurrence": "pin.par:3", "position": [60, 40, 50],
                                          "rotation_deg": [180, 0, 0]},
                   check=lambda r: expect(close(r["occurrence"]["position_mm"], [60, 40, 50]), r),
                   label="position pin 3 upside down")
        await call("se_occurrences", {"action": "ground", **A, "occurrence": "pin.par:3"},
                   check=lambda r: expect(r["occurrence"]["grounded"], r), label="ground pin 3")
        # two grounded parts: Solid Edge reports such a relation "solved" (detail BetweenFixed) without solving it
        await call("se_relations", {"action": "add", **A, "kind": "mate", "occurrence1": "plate", "element1": {"face": top_id},
                                       "occurrence2": "pin.par:3", "element2": "plane:top", "unground_second": False},
                   expect_error=True, label="mate between two grounded parts refused (it would do nothing)")
        await call("se_relations", A, check=lambda r: expect(r["count"] == 6, r["count"]),
                   label="the refused relation is gone: 6 as before (5 and pin 3's ground)")
        await call("se_occurrences", {**A, "action": "list"},
                   check=lambda r: expect(any(o["name"] == "pin.par:3" and close(o["position_m"], [0.06, 0.04, 0.05], 1e-6)
                                              and close(o["position_mm"], [60, 40, 50], 1e-3)
                                              and close(o["rotation_deg"], [180, 0, 0], 1e-3)
                                              and o["status"] == "seOccurrenceStatusFixed"
                                              for o in r["occurrences"]), r["occurrences"][-1]),
                   label="pin 3 still grounded where it was")
        await call("se_list_faces", {**A, "occurrence": "pin.par:3", "geometry": "cylinder", "radius": 5},
                   check=lambda r: expect(close(r["faces"][0]["axis"], [0, 0, 1]) or
                                          close(r["faces"][0]["axis"], [0, 0, -1]), r),
                   label="faces of rotated pin in assembly coordinates")
        await call("se_occurrences", {"action": "delete", **A, "occurrence": "pin.par:3"},
                   check=lambda r: expect(r["occurrences"] == 3, r), label="delete pin 3")
        await call("se_occurrences", A, check=lambda r: f"{r['returned']} occurrences",
                   label="occurrence tree")
        await call("se_screenshot", {**A, "view": "iso", "overwrite": True, "save_to": os.path.join(out_dir, "assembly.png")},
                   label="screenshot")
        await call("se_screenshot", {**A, "view": "iso", "renderer": "model",
                                     "overwrite": True, "save_to": os.path.join(out_dir, "assembly_model.png")},
                   check=lambda r: expect(r["renderer"] == "model" and r["parts_drawn"] == 3, r),
                   label="screenshot with the offscreen model renderer (plate + 2 pins)")
        await call("se_document", {"action": "save", **A, "path": os.path.join(out_dir, "pins.asm"), "overwrite": True},
                   label="save assembly")
        if not keep:
            await call("se_document", {"action": "close", "document": "pins"}, label="close assembly")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_asm_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
