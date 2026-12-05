"""Live test for editing existing features (se_features info / edit / rename / reorder / rollback): needs Solid Edge
running. Builds parts in NEW documents, then changes extents, sizes, order and roll-back state and checks exact
volumes, the undo of changes that make features fail, and the error paths. The parts are closed without saving.

    .venv\\Scripts\\python tests\\test_editing.py [--stdio] [--keep]
"""
from __future__ import annotations

import asyncio
import json
import math
import sys

from mcp import Client, StdioServerParameters

PI = math.pi


def corner_round(r, h):
    return (r * r - PI * r * r / 4) * h


async def main(stdio: bool, keep: bool) -> int:
    target = (StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"]) if stdio
              else __import__("solid_edge_mcp.server", fromlist=["mcp"]).mcp)
    failures = 0
    docs = []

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
            shown = (texts[-1] if texts else "")[:200].replace("\n", " ")
            print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        def volume(expected, tol=0.05):
            def check(r):
                v = r["body"]["volume_m3"] * 1e9
                expect(abs(v - expected) < tol, f"volume {v:.3f} mm3, expected {expected:.3f}")
                return f"volume {v:.2f} mm3"
            return check

        async def new_part():
            name = (await call("se_document", {"action": "new", "kind": "part"}, label="new part"))["name"]
            docs.append(name)
            return {"document": name}

        F = "se_features"
        D = await new_part()
        await call("se_extrude", {**D, "distance": 20, "shapes": [{"type": "rectangle", "corner": [0, 0],
                                                                    "width": 100, "height": 60, "name": "plate"}]},
                   check=volume(120000), label="plate 100 x 60 x 20")
        cut = await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "distance": 10,
                                        "shapes": [{"type": "circle", "center": [50, 30], "radius": 10}]},
                         check=volume(120000 - PI * 100 * 10), label="bore r10 x 10 from the top face")
        bore = PI * 100

        await call(F, {**D, "action": "info", "name": "ExtrudedProtrusion_1"}, check=lambda r: expect(
            r["extent"]["direction1"] == {"type": "finite", "direction": "normal", "distance_mm": 20.0}
            and r["dimensions"][0]["name"] == "ExtrudedProtrusion_1_FiniteDepth"
            and {d["name"] for d in r["sketch_dimensions"]} >= {"plate_width", "plate_height"}
            and "distance" in r["edit"], r), label="info: extent, own and sketch dimensions")
        await call(F, {**D, "action": "edit", "name": "ExtrudedProtrusion_1", "distance": 30},
                   check=volume(180000 - bore * 10), label="edit plate distance 20 -> 30 (bore follows the face)")
        await call(F, {**D, "action": "edit", "name": "ExtrudedProtrusion_1", "direction": "symmetric"},
                   check=lambda r: expect(abs(r["body"]["range_min_mm"][2] + 15) < 1e-6 and
                                          r["extent"]["direction1"]["direction"] == "symmetric", r["body"]),
                   label="edit plate direction symmetric (z -15 .. 15)")
        await call(F, {**D, "action": "edit", "name": cut["feature"], "through_all": True},
                   check=volume(180000 - bore * 30), label="edit bore through all")
        await call(F, {**D, "action": "edit", "name": cut["feature"], "through_all": False}, expect_error=True,
                   label="through_all=false without distance refused")
        await call(F, {**D, "action": "edit", "name": cut["feature"], "distance": 5},
                   check=volume(180000 - bore * 5), label="edit bore back to 5 deep")
        await call(F, {**D, "action": "edit", "name": cut["feature"], "angle_deg": 30}, expect_error=True,
                   label="angle_deg on an extrude refused")
        await call(F, {**D, "action": "rename", "name": cut["feature"], "new_name": "Bore"},
                   check=lambda r: expect(r["name"] == "Bore", r), label="rename the cut to Bore")
        await call(F, {**D, "action": "rename", "name": "Bore", "new_name": "ExtrudedProtrusion_1"},
                   expect_error=True, label="rename to an existing name refused")

        v = 180000 - bore * 5
        rd = await call("se_edges", {**D, "action": "round", "radius": 2, "parallel_to": "z"},
                        check=volume(v - 4 * corner_round(2, 30)), label="round the 4 vertical edges r2")
        await call(F, {**D, "action": "edit", "name": rd["feature"], "size": 4},
                   check=volume(v - 4 * corner_round(4, 30)), label="edit round radius 2 -> 4")
        await call(F, {**D, "action": "edit", "name": rd["feature"], "size": 1000}, expect_error=True,
                   label="round radius 1000 refused and undone")
        await call(F, {**D, "action": "info", "name": rd["feature"]},
                   check=lambda r: expect(r["parameters"]["radii_mm"] == [4.0] * 4, r), label="radius is still 4")
        v -= 4 * corner_round(4, 30)
        h = await call("se_hole", {**D, "plane": "face:+z", "positions": [[15, 15]], "diameter": 6, "depth": 8},
                       check=volume(v - PI * 9 * 8), label="hole d6 x 8")
        await call(F, {**D, "action": "edit", "name": h["feature"], "distance": 12},
                   check=volume(v - PI * 9 * 12), label="edit hole depth 8 -> 12")
        await call(F, {**D, "action": "edit", "name": h["feature"], "size": 3}, expect_error=True,
                   label="size on a hole refused")
        v -= PI * 9 * 12
        await call(F, {**D, "action": "edit", "name": "ExtrudedProtrusion_1"}, expect_error=True,
                   label="edit without changes refused")

        # ---- reorder and roll back
        order = lambda want: lambda r: expect(r["order"] == want, r["order"])  # noqa: E731
        await call(F, {**D, "action": "reorder", "name": rd["feature"], "target": "Bore"},
                   check=order(["ExtrudedProtrusion_1", rd["feature"], "Bore", h["feature"]]),
                   label="move the round before Bore")
        await call(F, {**D, "action": "reorder", "name": "Bore", "target": "ExtrudedProtrusion_1"},
                   expect_error=True, label="moving Bore above the plate it sits on refused")
        await call(F, D, check=lambda r: expect(
            [f["name"] for f in r["features"]] == ["ExtrudedProtrusion_1", rd["feature"], "Bore", h["feature"]]
            and all(f["status"] == "igFeatureOK" for f in r["features"]), r["features"]),
                   label="order unchanged, nothing failed")
        await call(F, {**D, "action": "rollback", "name": "ExtrudedProtrusion_1"},
                   check=lambda r: expect(set(r["rolled_back"]) == {rd["feature"], "Bore", h["feature"]} and
                                          abs(r["body"]["volume_m3"] * 1e9 - 180000) < 0.05, r),
                   label="roll back to the plate")
        ins = await call("se_extrude", {**D, "plane": "face:-z", "operation": "cut", "distance": 2,
                                        "shapes": [{"type": "rectangle", "corner": [40, 20], "width": 20,
                                                    "height": 20}]},
                         check=volume(180000 - 800), label="cut a pocket while rolled back")
        await call(F, D, check=lambda r: expect(
            [f["name"] for f in r["features"]][:2] == ["ExtrudedProtrusion_1", ins["feature"]], r["features"]),
                   label="the pocket went in right after the plate")
        await call(F, {**D, "action": "rollback"},
                   check=lambda r: expect(r["rolled_back"] == [] and
                                          abs(r["body"]["volume_m3"] * 1e9 - (v - 800)) < 0.05, r),
                   label="roll forward to the end")

        # ---- revolve extent
        D = await new_part()
        rv = await call("se_revolve", {**D, "plane": "front", "angle_deg": 90, "axis": [[0, 0], [0, 20]],
                                       "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 10,
                                                   "height": 20}]},
                        check=volume(PI * 100 * 20 / 4), label="quarter cylinder r10 x 20 (revolve 90)")
        await call(F, {**D, "action": "edit", "name": rv["feature"], "angle_deg": 180},
                   check=volume(PI * 100 * 20 / 2), label="edit revolve angle 90 -> 180")
        await call(F, {**D, "action": "edit", "name": rv["feature"], "angle_deg": 360},
                   check=volume(PI * 100 * 20), label="edit revolve angle -> 360")
        await call(F, {**D, "action": "info", "name": rv["feature"]},
                   check=lambda r: expect(r["extent"]["direction1"]["type"] == "full_360", r["extent"]),
                   label="revolve info shows 360")
        await call(F, {**D, "action": "info", "name": "NoSuchFeature"}, expect_error=True,
                   label="unknown feature refused")
        if not keep:
            for name in docs:
                await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                           label=f"close {name} (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv)))
