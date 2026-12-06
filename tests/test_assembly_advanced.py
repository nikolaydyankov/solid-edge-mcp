"""Live test for the v0.8 assembly tools: needs Solid Edge running. Builds plate.par (one hole + a 2x2 hole
pattern), pin.par, bar.par and a subassembly sub.asm in a scratch folder, then in a new assembly checks
interference (pairs, exact volume), assembly patterns (follow the hole pattern, duplicate onto another plate,
delete), faces and relations of parts inside the subassembly (mate, angle) and tangent relations, plus the error
paths. Closes everything it opened without saving the top assembly. The user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_assembly_advanced.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import math
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters


def close(a, b, tol=1e-3):
    return len(a) == len(b) and all(abs(x - y) < tol for x, y in zip(a, b))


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

        # ---- parts and subassembly
        P = {n: os.path.join(out_dir, n) for n in ("plate.par", "pin.par", "bar.par", "sub.asm")}
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 10,
                                  "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}]},
                   label="plate block")
        hole = await call("se_hole", {"document": doc, "plane": "face:+z", "positions": [[20, 20]], "diameter": 10},
                          label="plate hole at (20,20)")
        await call("se_pattern", {"document": doc, "features": [hole["feature"]], "kind": "rectangular",
                                  "count_u": 2, "count_v": 2, "spacing_u": 80, "spacing_v": 40},
                   label="2x2 hole pattern")
        await call("se_document", {"action": "save", "document": doc, "path": P["plate.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "plate"})
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 30,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 10}]}, label="pin shank")
        await call("se_extrude", {"document": doc, "distance": 4, "offset": 30,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 16}]}, label="pin head")
        await call("se_document", {"action": "save", "document": doc, "path": P["pin.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "pin"})
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 10,
                                  "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 100, "height": 20}]},
                   label="bar")
        await call("se_document", {"action": "save", "document": doc, "path": P["bar.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "bar"})
        sub = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        await call("se_occurrences", {"action": "place", "document": sub, "path": P["plate.par"]}, label="sub: plate")
        await call("se_occurrences", {"action": "place", "document": sub, "path": P["pin.par"], "position": [20, 20, -20],
                                     "grounded": True}, label="sub: pin in hole (20,20)")
        await call("se_document", {"action": "save", "document": sub, "path": P["sub.asm"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "sub"})

        # ---- interference
        asm = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        A = {"document": asm}
        await call("se_occurrences", {"action": "place", **A, "path": P["plate.par"]}, label="place plate (grounded)")
        await call("se_occurrences", {"action": "place", **A, "path": P["pin.par"], "position": [60, 40, -5]},
                   label="pin 1 through the solid middle of the plate")
        await call("se_occurrences", {"action": "place", **A, "path": P["pin.par"], "position": [300, 0, 0]}, label="pin 2 far away")
        vol = math.pi * 5 ** 2 * 10  # pin d10 through the 10 mm plate

        def one_pair(r, a, b):
            expect(r["interferes"] and r["count"] == 1 and len(r["interferences"]) == 1, r)
            p = r["interferences"][0]
            expect({p["occurrence1"], p["occurrence2"]} == {a, b}, p)
            expect(abs(p["volume_mm3"] - vol) < 0.01, f"volume {p['volume_mm3']} != {vol:.3f}")
            expect(close(p["center_mm"], [60, 40, 5], 0.01), p["center_mm"])
            return f"volume {p['volume_mm3']} mm3"

        await call("se_check_interference", A, check=lambda r: one_pair(r, "plate.par:1", "pin.par:1"),
                   label="whole assembly: plate/pin 1, exact volume and centre")
        await call("se_check_interference", {**A, "occurrences": ["pin.par:2"]},
                   check=lambda r: expect(not r["interferes"] and r["count"] == 0 and
                                          r["status"] == "seInterferenceStatusNoInterference", r),
                   label="pin 2 against the others: none")
        await call("se_check_interference", {**A, "occurrences": ["plate.par:1"], "against": ["pin.par:1", "pin.par:2"]},
                   check=lambda r: one_pair(r, "plate.par:1", "pin.par:1"), label="plate against a list")
        await call("se_check_interference", {**A, "occurrences": ["pin.par:1", "pin.par:2"], "against": "itself"},
                   check=lambda r: expect(not r["interferes"], r), label="the two pins among themselves: none")
        await call("se_check_interference", {**A, "against": ["pin.par:1"]}, expect_error=True,
                   label="list without occurrences rejected")
        await call("se_check_interference", {**A, "occurrences": ["nope.par:1"]}, expect_error=True,
                   label="unknown occurrence rejected")

        # ---- assembly patterns
        await call("se_occurrences", {"action": "move", **A, "occurrence": "pin.par:1", "position": [20, 20, -20]},
                   label="pin 1 into hole (20,20)")
        holes = [[20, 60, -20], [100, 20, -20], [100, 60, -20]]
        await call("se_assembly_pattern", {**A, "action": "create", "occurrences": ["pin.par:1"],
                                           "pattern_occurrence": "plate.par:1", "name": "Pins"},
                   check=lambda r: expect(r["pattern"]["instances"] == 3 and r["feature_pattern"] == "Pattern_1" and
                                          r["reference_feature"] == hole["feature"] and
                                          sorted(o["position_mm"] for o in r["new_occurrences"]) == holes, r),
                   label="pattern pin 1 along the plate's hole pattern: 3 copies in the other holes")
        await call("se_assembly_pattern", {**A, "action": "create", "occurrences": ["pin.par:1"],
                                           "pattern_occurrence": "plate.par:1", "name": "Pins"}, expect_error=True,
                   label="duplicate pattern name rejected")
        await call("se_assembly_pattern", {**A, "action": "create", "occurrences": ["pin.par:1"],
                                           "pattern_occurrence": "plate.par:1", "feature_pattern": "nope"},
                   expect_error=True, label="unknown feature pattern rejected")
        await call("se_assembly_pattern", {**A, "action": "create", "occurrences": ["pin.par:1"]}, expect_error=True,
                   label="feature pattern without pattern_occurrence rejected")
        await call("se_occurrences", {"action": "place", **A, "path": P["plate.par"], "position": [0, 0, 100], "rotation_deg": [0, 0, 90]},
                   label="second plate, rotated 90 deg")
        await call("se_assembly_pattern", {**A, "action": "create", "kind": "duplicate", "occurrences": ["pin.par:1"],
                                           "from_occurrence": "plate.par:1", "to_occurrences": ["plate.par:2"]},
                   check=lambda r: expect(len(r["new_occurrences"]) == 1 and
                                          close(r["new_occurrences"][0]["position_mm"], [-20, 20, 80]), r),
                   label="duplicate pin 1 onto the rotated plate: at (-20, 20, 80)")
        await call("se_assembly_pattern", {**A}, check=lambda r: expect(
            r["count"] == 2 and sorted(p["type"] for p in r["patterns"]) == ["duplicate", "feature"], r),
                   label="list: feature + duplicate pattern")
        await call("se_assembly_pattern", {**A, "action": "delete", "name": "Pins"},
                   check=lambda r: expect(r["occurrences_removed"] == 3, r), label="delete the feature pattern")
        await call("se_assembly_pattern", {**A, "action": "delete", "name": "Pattern_1"},
                   check=lambda r: expect(r["occurrences_removed"] == 1 and r["patterns"] == 0, r),
                   label="delete the duplicate pattern")
        await call("se_occurrences", {"action": "delete", **A, "occurrence": "plate.par:2"}, label="remove second plate")

        # ---- subassembly faces and relations
        await call("se_occurrences", {"action": "place", **A, "path": P["sub.asm"], "position": [0, 200, 0], "grounded": True},
                   label="place sub.asm at y=200, grounded")
        await call("se_list_faces", {**A, "occurrence": "sub.asm:1/pin.par:1", "geometry": "cylinder", "radius": 5},
                   check=lambda r: expect(r["count"] == 1 and close(r["faces"][0]["axis_point_mm"][:2], [20, 220]), r),
                   label="pin inside the subassembly: axis at (20, 220)")
        await call("se_list_faces", {**A, "occurrence": "sub.asm:1"}, expect_error=True,
                   label="faces of a subassembly need a path")
        await call("se_list_faces", {**A, "occurrence": "plate.par:1/pin.par:1"}, expect_error=True,
                   label="path through a part rejected")
        top = await call("se_list_faces", {**A, "occurrence": "sub.asm:1/plate.par:1", "normal": [0, 0, 1]},
                         check=lambda r: expect(r["count"] == 1 and abs(r["faces"][0]["plane_offset_mm"] - 10) < 1e-6,
                                                r), label="top of the plate inside the subassembly")
        await call("se_occurrences", {"action": "place", **A, "path": P["bar.par"], "position": [0, 150, 100]}, label="place bar")
        bar_bottom = await call("se_list_faces", {**A, "occurrence": "bar.par:1", "normal": [0, 0, -1]},
                                label="bar bottom face")
        bar_front = await call("se_list_faces", {**A, "occurrence": "bar.par:1", "normal": [0, -1, 0]},
                               label="bar front face")
        await call("se_relations", {"action": "add", **A, "kind": "mate", "occurrence1": "sub.asm:1/plate.par:1",
                                       "element1": {"face": top["faces"][0]["id"]}, "occurrence2": "bar.par:1",
                                       "element2": {"face": bar_bottom["faces"][0]["id"]}},
                   check=lambda r: expect(r["relation"]["occurrence1"] == "sub.asm:1" and
                                          abs(r["occurrence2"]["position_mm"][2] - 10) < 1e-6, r),
                   label="mate bar onto the plate inside the subassembly: bar at z=10")
        await call("se_relations", {"action": "add", **A, "kind": "angle", "angle_deg": 30, "occurrence1": "sub.asm:1/plate.par:1",
                                       "element1": "plane:front", "occurrence2": "bar.par:1",
                                       "element2": {"face": bar_front["faces"][0]["id"]}},
                   check=lambda r: expect(r["measure_element"] == {"plane": "top"} and
                                          abs(abs(r["occurrence2"]["rotation_deg"][2]) - 30) < 1e-4 and
                                          close(r["occurrence1"]["rotation_deg"], [0, 0, 0]) and
                                          r["relation"]["angle_deg"] == 30, r),
                   label="angle 30 deg (auto measure plane = top): bar turned 30 deg about Z, sub unmoved")
        await call("se_relations", {"action": "add", **A, "kind": "angle", "occurrence1": "sub.asm:1/plate.par:1",
                                       "element1": "plane:front", "occurrence2": "bar.par:1",
                                       "element2": {"face": bar_front["faces"][0]["id"]}}, expect_error=True,
                   label="angle without angle_deg rejected")
        await call("se_relations", {"action": "add", **A, "kind": "mate", "occurrence1": "sub.asm:1/plate.par:1",
                                       "element1": "plane:top", "occurrence2": "sub.asm:1/pin.par:1",
                                       "element2": "plane:top"}, expect_error=True,
                   label="relation inside one subassembly rejected")

        # ---- tangent
        shank = await call("se_list_faces", {**A, "occurrence": "pin.par:2", "geometry": "cylinder", "radius": 5},
                           label="pin 2 shank")
        ptop = await call("se_list_faces", {**A, "occurrence": "plate.par:1", "normal": [0, 0, 1]}, label="plate top")
        await call("se_relations", {"action": "add", **A, "kind": "tangent", "occurrence1": "plate.par:1",
                                       "element1": {"face": ptop["faces"][0]["id"]}, "occurrence2": "pin.par:2",
                                       "element2": {"face": shank["faces"][0]["id"]}, "offset": 2},
                   check=lambda r: expect(r["relation"]["type"] == "Tangent" and r["relation"]["offset_mm"] == 2, r),
                   label="pin 2 lying on the plate, 2 mm gap")
        await call("se_list_faces", {**A, "occurrence": "pin.par:2", "geometry": "cylinder", "radius": 5},
                   check=lambda r: expect(abs(r["faces"][0]["axis"][2]) < 1e-6 and
                                          abs(r["faces"][0]["axis_point_mm"][2] - 17) < 1e-4, r["faces"][0]),
                   label="pin 2 axis horizontal at z = 10 + 2 + 5")
        await call("se_relations", {"action": "add", **A, "kind": "tangent", "occurrence1": "plate.par:1",
                                       "element1": {"face": ptop["faces"][0]["id"]}, "occurrence2": "bar.par:1",
                                       "element2": {"face": bar_bottom["faces"][0]["id"]}}, expect_error=True,
                   label="tangent between two planes rejected")
        await call("se_relations", A,
                   check=lambda r: expect(sorted(x["type"] for x in r["relations"]) ==
                                          ["Angular", "Ground", "Ground", "Planar", "Tangent"] and
                                          all(x["status"] == "igRelation3dStatusSolved" for x in r["relations"]),
                                          [(x["type"], x["status"]) for x in r["relations"]]),
                   label="relations: 2 grounds, planar, angular, tangent, all solved")
        await call("se_check_interference", A, check=lambda r: expect(not r["interferes"], r),
                   label="final assembly has no interference")
        await call("se_screenshot", {**A, "view": "iso", "overwrite": True, "save_to": os.path.join(out_dir, "assembly_advanced.png")},
                   label="screenshot")
        if not keep:
            await call("se_document", {"action": "close", "document": asm, "discard_changes": True}, label="close (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_asm_adv_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
