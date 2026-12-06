"""Live test for shell, draft, rib, loft (also between polygons and with guide curves) and sweep (also through
several sections) (se_face_feature, se_sketch_feature): needs Solid Edge running.
Builds each in NEW parts and checks exact volumes, edits of their sizes, and the error paths and their rollback.
The parts are closed without saving; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_shapes.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import math
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters

PI = math.pi


async def main(stdio: bool, keep: bool, out_dir: str) -> int:
    target = (StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"]) if stdio
              else __import__("solid_edge_mcp.server", fromlist=["mcp"]).mcp)
    os.makedirs(out_dir, exist_ok=True)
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

        async def vol_now(D):
            return (await call("se_part_geometry", D, label="volume"))["models"][0]["volume_m3"] * 1e9

        box = 100 * 60 * 40
        # ---- shell and draft on a 100 x 60 x 40 box
        D = await new_part()
        await call("se_extrude", {**D, "distance": 40, "shapes": [{"type": "rectangle", "corner": [0, 0],
                                                                    "width": 100, "height": 60}]},
                   check=volume(box), label="box 100 x 60 x 40")
        sh = await call("se_face_feature", {**D, "kind": "shell", "thickness": 3, "faces": ["face:+z"]},
                        check=volume(box - 94 * 54 * 37), label="shell 3 mm, open top")
        await call("se_features", {**D, "action": "info", "name": sh["feature"]},
                   check=lambda r: expect(r["parameters"]["thickness_mm"] == 3 and r["parameters"]["side"] == "inside"
                                          and any(d["name"].endswith("Thickness") for d in r["dimensions"]), r),
                   label="shell info")
        await call("se_features", {**D, "action": "edit", "name": sh["feature"], "size": 2},
                   check=volume(box - 96 * 56 * 38), label="edit shell thickness to 2")
        await call("se_features", {**D, "action": "edit", "name": sh["feature"], "size": 40}, expect_error=True,
                   label="shell thickness 40 refused and undone")
        await call("se_part_geometry", D, check=lambda r: expect(
            abs(r["models"][0]["volume_m3"] * 1e9 - (box - 96 * 56 * 38)) < 0.05, r), label="still 2 mm walls")
        await call("se_features", {**D, "action": "delete", "name": sh["feature"]}, label="delete shell")
        await call("se_face_feature", {**D, "kind": "shell", "thickness": 3},
                   check=volume(box - 94 * 54 * 34), label="closed shell (no open faces)")
        await call("se_features", {**D, "action": "delete", "name": "Thinwall_2"}, label="delete closed shell")
        await call("se_face_feature", {**D, "kind": "shell", "thickness": 35, "faces": ["face:+z"]},
                   expect_error=True, label="shell too thick refused")

        wedge = 0.5 * 40 * 40 * math.tan(math.radians(5)) * 60
        dr = await call("se_face_feature", {**D, "kind": "draft", "faces": ["face:+x"], "angle_deg": 5,
                                            "plane": "top"},
                        check=volume(box - wedge), label="draft +x face 5 deg inward about the bottom plane")
        await call("se_features", {**D, "action": "edit", "name": dr["feature"], "angle_deg": 10},
                   check=volume(box - 0.5 * 40 * 40 * math.tan(math.radians(10)) * 60), label="edit draft to 10 deg")
        await call("se_features", {**D, "action": "delete", "name": dr["feature"]}, label="delete draft")
        await call("se_face_feature", {**D, "kind": "draft", "faces": ["face:+x", "face:-x"], "angle_deg": 5,
                                       "plane": "top", "taper": "outward"},
                   check=volume(box + 2 * wedge), label="draft both x faces 5 deg outward")
        await call("se_face_feature", {**D, "kind": "draft", "faces": ["face:+y"], "angle_deg": 5, "plane": "face:-z"},
                   check=lambda r: expect(6900 < box + 2 * wedge - r["body"]["volume_m3"] * 1e9 < 7500
                                          and abs(r["body"]["range_max_mm"][1] - 60) < 1e-6, r["body"]),
                   label="draft +y face inward about the bottom face (removes ~7000 mm3)")
        await call("se_face_feature", {**D, "kind": "draft", "faces": ["face:+z"], "angle_deg": 5, "plane": "top"},
                   expect_error=True, label="face parallel to the neutral plane refused")
        await call("se_face_feature", {**D, "kind": "draft", "faces": [9999], "angle_deg": 5}, expect_error=True,
                   label="unknown face id refused")

        # ---- rib in the corner of an L
        D = await new_part()
        await call("se_extrude", {**D, "distance": 10, "shapes": [{"type": "rectangle", "corner": [0, 0],
                                                                    "width": 100, "height": 60}]}, label="plate")
        await call("se_extrude", {**D, "plane": "face:+z", "distance": 50,
                                  "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 10, "height": 60}]},
                   check=volume(90000), label="wall -> L section")
        rb = await call("se_sketch_feature", {**D, "kind": "rib", "thickness": 5, "path": {
            "plane": "front", "offset": -30, "start": [10, 50], "segments": [{"line_to": [90, 10]}]}},
                        check=volume(90000 + 0.5 * 80 * 40 * 5), label="rib 5 mm, diagonal at y = 30")
        await call("se_features", {**D, "action": "edit", "name": rb["feature"], "size": 8},
                   check=volume(90000 + 0.5 * 80 * 40 * 8), label="edit rib thickness to 8")
        before = await vol_now(D)
        await call("se_sketch_feature", {**D, "kind": "rib", "thickness": 5, "path": {
            "plane": "front", "offset": -300, "start": [10, 50], "segments": [{"line_to": [90, 10]}]}},
                   expect_error=True, label="rib on a plane outside the body refused")
        await call("se_part_geometry", D, check=lambda r: expect(
            abs(r["models"][0]["volume_m3"] * 1e9 - before) < 1e-6, r), label="failed rib left nothing behind")

        # ---- lofts
        D = await new_part()
        lo = await call("se_sketch_feature", {**D, "kind": "loft", "sections": [
            {"plane": "top", "shapes": [{"type": "rectangle", "center": [0, 0], "width": 40, "height": 40}]},
            {"plane": "top", "offset": 50, "shapes": [{"type": "circle", "center": [0, 0], "radius": 10}]}]},
                        check=lambda r: expect(abs(r["body"]["range_max_mm"][2] - 50) < 0.01 and
                                               abs(r["body"]["range_min_mm"][0] + 20) < 0.01 and 40000 < r["body"]["volume_m3"] * 1e9 < 48000, r["body"]),
                        label="base loft: square 40 -> circle r10 over 50")
        base = lo["body"]["volume_m3"] * 1e9
        await call("se_sketch_feature", {**D, "kind": "loft", "operation": "cut", "sections": [
            {"plane": "top", "shapes": [{"type": "circle", "center": [0, 0], "radius": 5}]},
            {"plane": "top", "offset": 30, "shapes": [{"type": "circle", "center": [0, 0], "radius": 2}]}]},
                   check=volume(base - PI * 30 / 3 * (25 + 10 + 4)), label="loft cut: cone r5 -> r2 over 30")
        await call("se_sketch_feature", {**D, "kind": "loft", "sections": [
            {"plane": "top", "offset": 50, "shapes": [{"type": "circle", "center": [0, 0], "radius": 10}]},
            {"plane": "top", "offset": 70, "shapes": [{"type": "regular_polygon", "center": [0, 0], "radius": 6,
                                                       "sides": 6}]}]},
                   check=lambda r: expect(abs(r["body"]["range_max_mm"][2] - 70) < 0.01, r["body"]),
                   label="added loft: circle -> hexagon on top")
        await call("se_sketch_feature", {**D, "kind": "loft", "sections": [
            {"plane": "top", "shapes": [{"type": "circle", "center": [0, 0], "radius": 5}]}]}, expect_error=True,
                   label="loft with one section refused")
        await call("se_sketch_feature", {**D, "kind": "loft", "sections": [
            {"plane": "top", "offset": 80, "shapes": [{"type": "circle", "center": [0, 0], "radius": 5},
                                                      {"type": "circle", "center": [20, 0], "radius": 5}]},
            {"plane": "top", "offset": 90, "shapes": [{"type": "circle", "center": [0, 0], "radius": 5}]}]},
                   expect_error=True, label="section with two shapes refused")
        await call("se_features", D, check=lambda r: expect(
            [f["com_type"] for f in r["features"]].count("LoftedProtrusion") == 2 and len(r["features"]) == 3, r),
                   label="3 loft features, failed attempts left nothing")

        # ---- loft between polygons, and with a guide curve
        D = await new_part()
        await call("se_sketch_feature", {**D, "kind": "loft", "sections": [
            {"plane": "top", "shapes": [{"type": "regular_polygon", "center": [0, 0], "radius": 20, "sides": 4,
                                         "rotation_deg": 45}]},
            {"plane": "top", "offset": 30, "shapes": [{"type": "regular_polygon", "center": [0, 0], "radius": 20,
                                                       "sides": 4, "rotation_deg": 45}]}]},
                   check=volume(2 * 20 ** 2 * 30, 0.5), label="loft square -> square (polygons) = prism")
        await call("se_sketch_feature", {**D, "kind": "loft", "sections": [
            {"plane": "top", "offset": 30, "shapes": [{"type": "regular_polygon", "center": [0, 0], "radius": 10,
                                                       "sides": 4, "rotation_deg": 45}]},
            {"plane": "top", "offset": 50, "shapes": [{"type": "regular_polygon", "center": [0, 0], "radius": 10,
                                                       "sides": 6}]}]},
                   check=lambda r: expect(abs(r["body"]["range_max_mm"][2] - 50) < 0.01, r["body"]),
                   label="added loft square -> hexagon (polygons)")
        D = await new_part()
        guide = {"plane": "front", "start": [20, 0],
                 "segments": [{"arc_to": [20, 50], "center": [0, 25], "clockwise": False}]}
        await call("se_sketch_feature", {**D, "kind": "loft", "guides": [{"start": [0, 0]}], "sections": [
            {"plane": "top", "shapes": [{"type": "rectangle", "center": [0, 0], "width": 40, "height": 40}]},
            {"plane": "top", "offset": 50, "shapes": [{"type": "rectangle", "center": [0, 0], "width": 40,
                                                       "height": 40}]}]},
                   expect_error=True, label="guide without segments refused")
        await call("se_sketch_feature", {**D, "kind": "loft", "guides": [guide], "sections": [
            {"plane": "top", "shapes": [{"type": "rectangle", "center": [0, 0], "width": 40, "height": 40}]},
            {"plane": "top", "offset": 50, "shapes": [{"type": "rectangle", "center": [0, 0], "width": 40,
                                                       "height": 40}]}]},
                   check=lambda r: expect(r["guides"] == 1 and abs(r["body"]["range_max_mm"][0] - 32.0156) < 0.5
                                          and abs(r["body"]["range_min_mm"][0] + 20) < 0.01
                                          and r["body"]["volume_m3"] * 1e9 > 40 * 40 * 50, r["body"]),
                   label="loft with an arc guide bulges the +x side out to ~32")

        # ---- sweeps
        D = await new_part()
        path = {"plane": "front", "start": [0, 0],
                "segments": [{"line_to": [0, 50]}, {"arc_to": [30, 80], "center": [30, 50], "clockwise": True}]}
        length = 50 + PI / 2 * 30
        await call("se_sketch_feature", {**D, "kind": "sweep", "path": path, "sections": [
            {"plane": "top", "shapes": [{"type": "circle", "center": [0, 0], "radius": 5}]}]},
                   check=volume(PI * 25 * length), label="base sweep: circle r5 along line + quarter arc")
        await call("se_sketch_feature", {**D, "kind": "sweep", "operation": "cut", "path": path, "sections": [
            {"plane": "top", "shapes": [{"type": "circle", "center": [0, 0], "radius": 3}]}]},
                   check=volume(PI * (25 - 9) * length), label="sweep cut r3 along the same path (a tube)")
        D2 = await new_part()
        await call("se_sketch_feature", {**D2, "kind": "sweep", "sections": [
            {"plane": "top", "shapes": [{"type": "circle", "center": [0, 0], "radius": 5}]},
            {"plane": "top", "offset": 50, "shapes": [{"type": "circle", "center": [0, 0], "radius": 10}]}],
                                         "path": {"plane": "front", "start": [0, 0], "segments": [
                                             {"line_to": [0, 50]}]}},
                   check=lambda r: expect(r["sections"] == 2 and abs(r["body"]["range_max_mm"][0] - 10) < 0.2 and
                                          PI * 25 * 50 < r["body"]["volume_m3"] * 1e9 < PI * 100 * 50, r),
                   label="sweep through two sections: circle r5 -> r10 along a 50 line")
        await call("se_sketch_feature", {**D, "kind": "sweep", "sections": [
            {"plane": "top", "shapes": [{"type": "circle", "center": [0, 0], "radius": 3}]}]}, expect_error=True,
                   label="sweep without path refused")
        await call("se_screenshot", {**D, "view": "iso", "renderer": "model",
                                     "overwrite": True, "save_to": os.path.join(out_dir, "sweep.png")}, label="screenshot")
        if not keep:
            for name in docs:
                await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                           label=f"close {name} (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_shapes_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
