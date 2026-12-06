"""Live test for holes, patterns and mirror copies: needs Solid Edge running. Builds a plate in a NEW part and checks
every feature by the volume it removes (exact analytic values), plus the error paths and their rollback. The part
is closed without saving; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_features.py [--stdio] [--keep] [--out DIR]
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


def cyl(d, h):
    return PI * (d / 2) ** 2 * h


def countersink(d, D, angle, t):
    h = (D - d) / 2 / math.tan(math.radians(angle / 2))
    R, r = D / 2, d / 2
    return cyl(d, t) + PI * h / 3 * (R * R + R * r + r * r) - cyl(d, h)


def drill_point(d, depth, angle):
    return cyl(d, depth) + PI * (d / 2) ** 2 * (d / 2 / math.tan(math.radians(angle / 2))) / 3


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
                except (AssertionError, KeyError, IndexError, TypeError) as e:
                    ok, note = False, f"check failed: {e!r}"
            failures += not ok
            shown = (texts[-1] if texts else "")[:200].replace("\n", " ")
            print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        def removes(expected, **fields):
            """check: the body lost `expected` mm3 since the last feature (and optional result fields match)."""
            def check(r):
                v = r["body"]["volume_m3"] * 1e9
                dv = vol["v"] - v
                expect(abs(dv - expected) < 0.05, f"removed {dv:.3f} mm3, expected {expected:.3f}")
                for path, want in fields.items():
                    got = r
                    for k in path.split("__"):
                        got = got[k]
                    expect(got == want, f"{path} = {got!r}, expected {want!r}")
                vol["v"] = v
                return f"removed {dv:.2f} mm3"
            return check

        async def unchanged(label):
            r = await call("se_part_geometry", D, label=label)
            v = r["models"][0]["volume_m3"] * 1e9
            expect(abs(v - vol["v"]) < 1e-6, f"volume changed: {v} vs {vol['v']}")

        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        D = {"document": doc}
        r = await call("se_extrude", {**D, "distance": 10, "shapes": [{"type": "rectangle", "corner": [0, 0],
                                                                        "width": 120, "height": 80}]}, label="plate")
        vol["v"] = r["body"]["volume_m3"] * 1e9
        top = {**D, "plane": "top", "offset": 10}

        # ---- holes
        h1 = await call("se_hole", {**top, "positions": [[15, 15]], "diameter": 8},
                        check=removes(cyl(8, 10), hole__direction="reverse"), label="through hole d8 (drills down)")
        await call("se_hole", {**top, "positions": [[105, 15]], "diameter": 8, "depth": 6, "drill_point_angle": 118},
                   check=removes(drill_point(8, 6, 118)), label="blind d8 x 6 with 118 deg drill point")
        await call("se_hole", {**top, "positions": [[15, 65]], "diameter": 6.6, "kind": "counterbore",
                               "counterbore_diameter": 11, "counterbore_depth": 4.4},
                   check=removes(cyl(6.6, 10) + (cyl(11, 4.4) - cyl(6.6, 4.4))), label="counterbore 6.6 / 11 x 4.4")
        await call("se_hole", {**top, "positions": [[105, 65]], "diameter": 6.6, "kind": "countersink",
                               "countersink_diameter": 13, "countersink_angle": 90},
                   check=removes(countersink(6.6, 13, 90, 10)), label="countersink 6.6 / 13 x 90")
        await call("se_hole", {**top, "positions": [[60, 15]], "thread": "M8"},
                   check=removes(cyl(6.647, 10), hole__thread="M8", hole__tap_drill=6.647,
                                 hole__thread_depth="full"), label="threaded M8 (tap drill 6.647, full depth)")
        await call("se_hole", {**D, "plane": "top", "positions": [[60, 65]], "diameter": 5, "depth": 4},
                   check=removes(cyl(5, 4), hole__direction="normal"),
                   label="auto direction from the bottom face drills up")
        await call("se_hole", {**top, "positions": [[40, 52], [80, 52]], "diameter": 4},
                   check=removes(2 * cyl(4, 10), hole__count=2), label="two holes in one feature")
        await call("se_hole", {**top, "positions": [[40, 15]], "thread": "M7.3"}, expect_error=True,
                   label="unknown thread size rejected")
        await call("se_hole", {**top, "positions": [[300, 300]], "diameter": 5}, expect_error=True,
                   label="hole off the body rejected")
        await call("se_hole", {**top, "positions": [[30, 30]], "diameter": 5, "kind": "counterbore"},
                   expect_error=True, label="counterbore without sizes rejected")
        await unchanged("errors left the body unchanged")
        tree = await call("se_features", D, label="feature tree")
        n_features = len(tree["features"])

        # ---- patterns
        await call("se_pattern", {**D, "features": [h1["feature"]], "count_u": 3, "count_v": 2, "spacing_u": 30,
                                  "spacing_v": 25},
                   check=removes(5 * cyl(8, 10)), label="rectangular 3 x 2 of the d8 hole (5 new copies)")
        await call("se_extrude", {**D, "offset": 10, "distance": 10,
                                  "shapes": [{"type": "circle", "center": [60, 40], "diameter": 20}]},
                   label="boss d20")
        vol["v"] = (await call("se_part_geometry", D))["models"][0]["volume_m3"] * 1e9
        bh = await call("se_hole", {**D, "plane": "top", "offset": 20, "positions": [[66, 40]], "diameter": 3,
                                    "depth": 5}, check=removes(cyl(3, 5)), label="d3 hole in the boss")
        await call("se_pattern", {**D, "features": [bh["feature"]], "kind": "circular", "count": 4,
                                  "center": [60, 40]},
                   check=removes(3 * cyl(3, 5)), label="circular x4 about the boss axis")
        await call("se_pattern", {**D, "features": [bh["feature"]], "kind": "circular", "count": 3, "angle_deg": 60,
                                  "center": [60, 40]},
                   check=removes(2 * cyl(3, 5)), label="circular x3 over 60 deg (30 and 60 deg copies are new)")
        await call("se_pattern", {**D, "features": [h1["feature"]], "count_u": 2, "spacing_u": 500},
                   expect_error=True, label="pattern off the body rejected")
        await call("se_pattern", {**D, "features": ["NoSuchFeature"], "count_u": 2, "spacing_u": 10},
                   expect_error=True, label="unknown feature rejected")

        # ---- mirror
        mh = await call("se_hole", {**top, "positions": [[6, 28]], "diameter": 6},
                        check=removes(cyl(6, 10)), label="d6 hole at x=6")
        await call("se_mirror", {**D, "features": [mh["feature"]], "plane": "right", "offset": 60},
                   check=removes(cyl(6, 10)), label="mirror about x = 60 (copy at x = 114)")
        await call("se_edges", {**D, "geometry": "circle", "limit": 1000},
                   check=lambda r: expect(any(abs(e.get("center_mm", [0])[0] - 114) < 1e-6
                                              for e in r["edges"]), "no circle edge at x = 114"),
                   label="mirrored hole is at x = 114")
        await call("se_features", D, check=lambda r: expect(len(r["features"]) == n_features + 7,
                                                                [f["name"] for f in r["features"]]),
                   label="7 more features, none failed")
        await call("se_screenshot", {**D, "view": "iso", "overwrite": True, "save_to": os.path.join(out_dir, "features.png")},
                   label="screenshot")
        await call("se_screenshot", {**D, "view": "top", "renderer": "model",
                                     "overwrite": True, "save_to": os.path.join(out_dir, "features_model.png")},
                   check=lambda r: expect(r["renderer"] == "model" and r["triangles"] > 100 and r["bytes"] > 5000, r),
                   label="screenshot with the offscreen model renderer")
        if not keep:
            await call("se_document", {"action": "close", **D, "discard_changes": True}, label="close (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_features_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
