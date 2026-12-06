"""Live test for sketching on model faces: needs Solid Edge running. Builds a plate in a NEW part and puts features
on all six faces with plane "face:+z" etc. (three of them have mirrored native sketch axes), checking volumes and
where the geometry lands in model coordinates, then thickens the plate to check that the face sketches follow. The
part is closed without saving; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_faces.py [--stdio] [--keep] [--out DIR]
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
    vol = {"v": None}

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
                except (AssertionError, KeyError, IndexError, TypeError, StopIteration) as e:
                    ok, note = False, f"check failed: {e!r}"
            failures += not ok
            shown = (texts[-1] if texts else "")[:220].replace("\n", " ")
            print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        def changes(expected, face=None):
            """check: body volume changed by `expected` mm3 (+ added, - removed); the sketch was on `face`."""
            def check(r):
                v = r["body"]["volume_m3"] * 1e9
                dv = v - vol["v"]
                expect(abs(dv - expected) < 0.05, f"volume changed {dv:.3f} mm3, expected {expected:.3f}")
                if face:
                    expect(r["sketch_plane"].get("face") is not None, f"no face in {r['sketch_plane']}")
                vol["v"] = v
                return f"{dv:+.2f} mm3"
            return check

        async def circle_at(center, label, d=None, tol=1e-4):
            def check(r):
                hits = [e for e in r["edges"] if e.get("center_mm") and
                        all(abs(a - b) < tol for a, b in zip(e["center_mm"], center)) and
                        (d is None or abs(e.get("radius_mm", 0) * 2 - d) < 1e-4)]
                expect(hits, f"no circle edge centred at {center}")
                return f"{len(hits)} circle edge(s) at {center}"
            await call("se_edges", {**D, "geometry": "circle", "limit": 2000}, check=check, label=label)

        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        D = {"document": doc}
        r = await call("se_extrude", {**D, "distance": 10, "shapes": [{"type": "rectangle", "corner": [0, 0],
                                                                        "width": 120, "height": 80}]}, label="plate")
        vol["v"] = r["body"]["volume_m3"] * 1e9

        # top face: model (x, y); boss grows up out of the face
        await call("se_extrude", {**D, "plane": "face:+z", "distance": 10,
                                      "shapes": [{"type": "circle", "center": [60, 40], "diameter": 20}]},
                       check=changes(PI * 100 * 10, face=True), label="boss d20 on face:+z")
        await call("se_part_geometry", D, check=lambda r: expect(abs(r["models"][0]["range_max_m"][2] * 1000 - 20) < 1e-6,
                                                                 [r["models"][0]["range_min_m"], r["models"][0]["range_max_m"]]), label="boss top at z=20")
        # right face (x = 120): model (y, z); block grows in +x
        await call("se_extrude", {**D, "plane": "face:+x", "distance": 5,
                                  "shapes": [{"type": "rectangle", "center": [20, 5], "width": 20, "height": 6}]},
                   check=changes(20 * 6 * 5, face=True), label="block on face:+x")
        await call("se_part_geometry", D, check=lambda r: expect(abs(r["models"][0]["range_max_m"][0] * 1000 - 125) < 1e-6,
                                                                 [r["models"][0]["range_min_m"], r["models"][0]["range_max_m"]]), label="block reaches x=125")
        # left face (x = 0, mirrored native axes): cut defaults into the body
        cut = await call("se_extrude", {**D, "plane": "face:-x", "distance": 5, "operation": "cut",
                                        "shapes": [{"type": "circle", "center": [40, 5], "diameter": 4}]},
                         check=changes(-PI * 4 * 5, face=True), label="d4 x 5 cut into face:-x (default direction)")
        await circle_at([0, 40, 5], "cut is at y=40, z=5 on the left face", 4)
        # back face (y = 80, mirrored): slot = arcs, exercises the flipped arc keypoints
        await call("se_extrude", {**D, "plane": "face:+y", "distance": 3, "operation": "cut",
                                  "shapes": [{"type": "slot", "start": [20, 5], "end": [40, 5], "width": 4}]},
                   check=changes(-(20 * 4 + PI * 4) * 3, face=True), label="slot cut into face:+y")
        await circle_at([20, 80, 5], "slot end at x=20, z=5 on the back face")
        await circle_at([40, 77, 5], "slot end at x=40, 3 mm deep")
        # front face (y = 0)
        fh = await call("se_hole", {**D, "plane": "face:-y", "positions": [[100, 5]], "diameter": 3, "depth": 6},
                        check=changes(-PI * 2.25 * 6, face=True), label="hole d3 x 6 into face:-y")
        await circle_at([100, 6, 5], "front hole bottom at x=100, y=6")
        # bottom face (z = 0, mirrored)
        bh = await call("se_hole", {**D, "plane": "face:-z", "positions": [[100, 60], [20, 60]], "diameter": 5,
                                    "depth": 4},
                        check=changes(-2 * PI * 6.25 * 4, face=True), label="two d5 x 4 holes into face:-z")
        await circle_at([100, 60, 4], "bottom hole 1 at x=100, y=60, 4 deep")
        await circle_at([20, 60, 4], "bottom hole 2 at x=20, y=60, 4 deep")
        # an offset from a face: 2 mm above the boss top, a d6 hole down into the boss
        await call("se_hole", {**D, "plane": "face:+z", "offset": 2, "positions": [[60, 40]], "diameter": 6,
                               "depth": 5},
                   check=changes(-PI * 9 * 3, face=True), label="d6 hole from 2 mm above the boss face (3 mm deep)")
        # pattern / mirror on faces
        await call("se_pattern", {**D, "features": [fh["feature"]], "plane": "face:-y", "count_u": 2,
                                  "spacing_u": 12},
                   check=changes(-PI * 2.25 * 6), label="pattern the front hole +12 in x (face:-y = front axes)")
        await circle_at([112, 6, 5], "pattern copy at x=112")
        await call("se_pattern", {**D, "features": [bh["feature"]], "plane": "face:-z", "count_u": 2,
                                  "spacing_u": 5}, expect_error=True, label="multi-position hole can't be patterned")
        await call("se_mirror", {**D, "features": [cut["feature"]], "plane": "face:-x", "offset": -60},
                   check=changes(-PI * 4 * 5), label="mirror the left cut about face:-x offset -60 (x = 60)")
        await circle_at([115, 40, 5], "mirrored cut bottom at x=115")
        # revolve on the back face (x, z): a 2 x 4 rectangle 1 mm from a vertical axis at x = 100 sweeps a ring
        # (r 1..3, z 3..7) round (100, 80); the half inside the body is cut
        await call("se_revolve", {**D, "plane": "face:+y", "operation": "cut", "axis": [[100, 0], [100, 10]],
                                  "shapes": [{"type": "rectangle", "corner": [101, 3], "width": 2, "height": 4}]},
                   check=changes(-PI * (9 - 1) * 4 / 2, face=True), label="revolved ring groove on face:+y")

        # errors
        await call("se_extrude", {**D, "plane": "face:+w", "distance": 1,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 1}]},
                   expect_error=True, label="bad face direction rejected")
        await call("se_extrude", {**D, "plane": "face:987654", "distance": 1,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 1}]},
                   expect_error=True, label="unknown face id rejected")
        cyl = await call("se_list_faces", {**D, "geometry": "cylinder", "limit": 1}, label="a cylindrical face")
        await call("se_hole", {**D, "plane": f"face:{cyl['faces'][0]['id']}", "positions": [[0, 0]], "diameter": 1},
                   expect_error=True, label="cylindrical face rejected")
        await call("se_part_geometry", D, check=lambda r: expect(abs(r["models"][0]["volume_m3"] * 1e9 - vol["v"])
                                                                 < 1e-6, "volume changed"),
                   label="errors left the body unchanged")

        # associativity: a thicker plate lifts the boss (sketched on the plate's top face)
        await call("se_variables", {"action": "set", **D, "name": "ExtrudedProtrusion_1_FiniteDepth", "value": "15 mm"},
                   label="plate 10 -> 15 mm")
        await call("se_part_geometry", D, check=lambda r: expect(abs(r["models"][0]["range_max_m"][2] * 1000 - 25) < 1e-6,
                                                                 [r["models"][0]["range_min_m"], r["models"][0]["range_max_m"]]), label="boss top now z=25")
        await call("se_features", D, check=lambda r: expect(all(f.get("status") in (None, "igFeatureOK")
                                                                    for f in r["features"]),
                                                                [(f["name"], f.get("status")) for f in r["features"]]),
                   label="all features OK after the change")
        await call("se_screenshot", {**D, "view": "iso", "overwrite": True, "save_to": os.path.join(out_dir, "faces.png")},
                   label="screenshot")
        if not keep:
            await call("se_document", {"action": "close", **D, "discard_changes": True}, label="close (discard)")

        # ---- an inclined face: u runs horizontally along it, v up the slope, origin at the face centre
        wdoc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part for the wedge"))["name"]
        W = {"document": wdoc}
        r = await call("se_extrude", {**W, "plane": "front", "distance": 40, "shapes": [
            {"type": "polygon", "points": [[0, 0], [80, 0], [80, 20], [0, 50]]}]}, label="wedge")
        vol["v"] = r["body"]["volume_m3"] * 1e9
        faces = (await call("se_list_faces", {**W, "geometry": "plane"}, label="wedge faces"))["faces"]
        slope = next(f for f in faces if 0.1 < abs(f["normal"][2]) < 0.99)
        n, c = slope["normal"], slope["center_mm"]
        up = [-n[2], 0.0, n[0]]  # n x (0, 1, 0): up the slope

        def frame_ok(r):
            sp = r["sketch_plane"]
            expect(all(abs(a - b) < 1e-3 for a, b in zip(sp["u_axis"], [0, 1, 0])), f"u {sp['u_axis']}")
            expect(all(abs(a - b) < 1e-3 for a, b in zip(sp["v_axis"], up)), f"v {sp['v_axis']} vs {up}")
            return changes(PI * 25 * 5, face=True)(r)

        await call("se_extrude", {**W, "plane": f"face:{slope['id']}", "distance": 5,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 10}]},
                   check=frame_ok, label="d10 boss at the centre of the inclined face (u = +Y, v = up the slope)")
        D = W
        await circle_at([c[k] + 5 * n[k] for k in range(3)], "boss top centred 5 mm off the face centre", 10, tol=0.01)
        await call("se_hole", {**W, "plane": f"face:{slope['id']}", "positions": [[0, 12]], "diameter": 4,
                               "depth": 6},
                   check=changes(-PI * 4 * 6, face=True), label="d4 x 6 hole 12 mm up the slope")
        await circle_at([c[k] + 12 * up[k] for k in range(3)], "hole entry 12 mm up the slope", 4, tol=0.01)
        await call("se_pattern", {**W, "features": ["Hole_1"], "plane": f"face:{slope['id']}", "count_u": 2,
                                  "spacing_u": 10}, expect_error=True, label="pattern on an inclined face refused")
        if not keep:
            await call("se_document", {"action": "close", **W, "discard_changes": True}, label="close wedge (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_faces_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
