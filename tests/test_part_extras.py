"""Live test for helixes, thin-wall extrudes, pattern edits and sketch redraws (se_sketch_feature kind "helix",
se_extrude thin_wall, se_features action "edit" on patterns and "edit_sketch"): needs Solid Edge running. Builds
NEW ordered parts, checks exact volumes, the error paths and that failed edits are undone. The parts are closed
without saving; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_part_extras.py [--stdio] [--keep] [--out DIR]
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
            if ok and check:
                try:
                    note = check(data if not res.is_error else texts[-1]) or ""
                except (AssertionError, KeyError, IndexError, TypeError, StopIteration) as e:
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

        def error_has(*words):
            def check(t):
                expect(all(w.lower() in t.lower() for w in words), t)
            return check

        async def new_part():
            name = (await call("se_document", {"action": "new", "kind": "part"}, label="new part"))["name"]
            docs.append(name)
            return {"document": name}

        async def vol_is(D, expected, label, tol=0.05):
            await call("se_part_geometry", D, check=lambda r: expect(
                abs(r["models"][0]["volume_m3"] * 1e9 - expected) < tol,
                f"{r['models'][0]['volume_m3'] * 1e9:.3f} != {expected:.3f}"), label=label)

        def helix_args(D, **kw):
            return {**D, "kind": "helix", "axis": [[0, 0], [0, 10]], **kw}

        coil_section = [{"plane": "front", "shapes": [{"type": "circle", "center": [5, 2], "radius": 1}]}]
        coil = 1 * PI * 2 * PI * 5 * 3  # section area x centroid circumference x turns

        # ---- helix: a coil, then argument checks
        D = await new_part()
        await call("se_sketch_feature", helix_args(D, pitch=4, sections=coil_section), expect_error=True, check=error_has("two of"),
                   label="helix with only pitch refused")
        await call("se_sketch_feature", helix_args(D, pitch=4, turns=3, height=10, sections=coil_section),
                   expect_error=True, check=error_has("doesn't equal"), label="pitch x turns != height refused")
        await call("se_sketch_feature", helix_args(D, pitch=-4, turns=3, sections=coil_section), expect_error=True,
                   check=error_has("> 0"), label="negative pitch refused")
        await call("se_sketch_feature", helix_args(D, pitch=4, turns=3, operation="cut", sections=coil_section),
                   expect_error=True, check=error_has("no body"), label="helix cut in an empty part refused")
        await call("se_sketch_feature", helix_args(D, pitch=4, turns=3, sections=[
            {"plane": "front", "shapes": [{"type": "circle", "center": [5, 2], "radius": 1},
                                          {"type": "circle", "center": [8, 2], "radius": 1}]}]),
                   expect_error=True, check=error_has("exactly one closed shape"), label="two shapes refused")
        await call("se_sketch_feature", helix_args(D, pitch=4, turns=3, sections=coil_section * 2),
                   expect_error=True, check=error_has("exactly one section"), label="two sections refused")
        await call("se_features", D, check=lambda r: expect(len(r["features"]) == 0, r),
                   label="refused helixes left nothing")
        await call("se_sketch_feature", helix_args(D, pitch=4, turns=3, sections=coil_section),
                   check=lambda r: volume(coil, 0.2)(r) or expect(
                       r["height"] == 12 and r["turns"] == 3 and r["hand"] == "right" and r["kind"] == "helix-add"
                       and abs(r["body"]["range_max_mm"][2] - 15) < 0.01, r),
                   label="base helix: coil r1 at radius 5, pitch 4 x 3 turns (height 12)")
        D = await new_part()
        await call("se_sketch_feature", helix_args(D, height=12, turns=3, hand="left", sections=coil_section),
                   check=lambda r: volume(coil, 0.2)(r) or expect(r["pitch"] == 4 and r["hand"] == "left", r),
                   label="left-handed coil from height + turns (pitch 4)")

        # ---- helix on a cylinder: thread groove and an added coil
        D = await new_part()
        cyl = PI * 100 * 30
        await call("se_extrude", {**D, "distance": 30, "shapes": [{"type": "circle", "center": [0, 0],
                                                                    "radius": 10}]},
                   check=volume(cyl), label="cylinder r10 h30")
        groove = 0.9 * 1 * 2 * PI * 9.55 * 5  # the part of the 1 x 1 square inside r10
        await call("se_sketch_feature", {**D, "kind": "helix", "operation": "cut", "axis": [[0, 0], [0, 30]],
                                         "pitch": 2, "turns": 5, "sections": [
            {"plane": "front", "shapes": [{"type": "rectangle", "center": [9.6, 5], "width": 1, "height": 1}]}]},
                   check=volume(cyl - groove, 1.0), label="helix cut: square thread groove, 5 turns")
        ridge = 0.9 * 1 * 2 * PI * 10.45 * 3  # the part outside r10
        await call("se_sketch_feature", {**D, "kind": "helix", "axis": [[0, 0], [0, 30]], "pitch": 2, "turns": 3,
                                         "sections": [{"plane": "front", "shapes": [
                                             {"type": "rectangle", "center": [10.4, 20], "width": 1,
                                              "height": 1}]}]},
                   check=volume(cyl - groove + ridge, 1.5), label="helix add: ridge on the cylinder, 3 turns")
        await call("se_features", D, check=lambda r: expect(
            [f["com_type"] for f in r["features"]][-2:] == ["HelixCutout", "HelixProtrusion"], r),
                   label="helix features in the tree")
        await call("se_screenshot", {**D, "view": "iso", "renderer": "model",
                                     "overwrite": True, "save_to": os.path.join(out_dir, "thread.png")}, label="screenshot")

        # ---- thin-wall extrudes
        D = await new_part()
        ring = 40 * 30 - 36 * 26
        await call("se_extrude", {**D, "distance": 10, "thin_wall": 0, "shapes": [
            {"type": "rectangle", "corner": [0, 0], "width": 40, "height": 30}]}, expect_error=True,
                   check=error_has("> 0"), label="thin_wall 0 refused")
        tw = await call("se_extrude", {**D, "distance": 10, "thin_wall": 2, "shapes": [
            {"type": "rectangle", "corner": [0, 0], "width": 40, "height": 30}]},
                        check=lambda r: volume(ring * 10)(r) or expect(
                            r["kind"] == "extrude-thin-wall" and r["thin_wall"] == 2, r),
                        label="base thin-wall extrude: 40 x 30 tube, wall 2, height 10")
        await call("se_features", {**D, "action": "edit", "name": tw["feature"], "distance": 20},
                   check=volume(ring * 20), label="edit its height to 20")
        await call("se_extrude", {**D, "plane": "face:+z", "distance": 5, "thin_wall": 2, "shapes": [
            {"type": "rectangle", "corner": [0, 0], "width": 40, "height": 30}]},
                   check=volume(ring * 25), label="added thin-wall extrude on the rim (height 25)")
        await call("se_extrude", {**D, "plane": "face:+z", "distance": 5, "thin_wall": 1, "operation": "cut",
                                  "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 40, "height": 30}]},
                   expect_error=True, check=error_has("add"), label="thin-wall cut refused")

        # ---- pattern edits
        D = await new_part()
        box = 100 * 60 * 10
        hole3 = PI * 9 * 10
        await call("se_extrude", {**D, "distance": 10, "shapes": [{"type": "rectangle", "corner": [0, 0],
                                                                    "width": 100, "height": 60}]},
                   check=volume(box), label="plate 100 x 60 x 10")
        c = await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "through_all": True,
                                      "shapes": [{"type": "circle", "center": [10, 10], "radius": 3}]},
                       check=volume(box - hole3), label="hole r3 at (10, 10)")
        p = await call("se_pattern", {**D, "features": [c["feature"]], "count_u": 3, "count_v": 2,
                                      "spacing_u": 20, "spacing_v": 20},
                       check=volume(box - 6 * hole3), label="rectangular pattern 3 x 2")
        P = {**D, "action": "edit", "name": p["feature"]}
        await call("se_features", {**D, "action": "info", "name": p["feature"]},
                   check=lambda r: expect(r["parameters"]["pattern"] == "rectangular" and
                                          r["parameters"]["count_u"] == 3 and r["parameters"]["count_v"] == 2 and
                                          abs(r["parameters"]["spacing_u_mm"] - 20) < 1e-6 and
                                          "count_u" in r["edit"], r), label="pattern info: counts and spacing")
        await call("se_features", {**P, "count_u": 4}, check=volume(box - 8 * hole3), label="count_u 3 -> 4")
        await call("se_features", {**P, "spacing_u": 25, "spacing_v": 30},
                   check=lambda r: volume(box - 8 * hole3)(r) or expect(
                       abs(r["parameters"]["spacing_u_mm"] - 25) < 1e-6 and
                       abs(r["parameters"]["spacing_v_mm"] - 30) < 1e-6, r["parameters"]),
                   label="spacing 25 x 30")
        await call("se_features", {**P, "count_v": 1}, check=volume(box - 4 * hole3), label="count_v 2 -> 1")
        await call("se_features", {**P, "count": 5}, expect_error=True, check=error_has("rectangular"),
                   label="count on a rectangular pattern refused")
        await call("se_features", {**P, "count_u": 1}, expect_error=True, check=error_has("at least 2"),
                   label="1 x 1 refused")
        await call("se_features", {**P, "spacing_u": -5}, expect_error=True, check=error_has("> 0"),
                   label="negative spacing refused")
        await vol_is(D, box - 4 * hole3, "refused edits changed nothing")
        # holes at x = 10, 35, 60, 85: a fifth one would be at 110, off the 100 mm plate. Solid Edge makes the four,
        # sets the pattern to "warned" and says nothing
        await call("se_features", {**P, "count_u": 5}, expect_error=True, check=error_has("outside the body"),
                   label="an instance off the body: refused and undone")
        await call("se_features", {**D, "action": "info", "name": p["feature"]},
                   check=lambda r: expect(r["status"] == "igFeatureOK" and r["parameters"]["count_u"] == 4, r),
                   label="the pattern is as before: 4 x 1, no warning")
        await vol_is(D, box - 4 * hole3, "and so is the body")
        c2 = await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "through_all": True,
                                       "shapes": [{"type": "circle", "center": [70, 40], "radius": 2}]},
                        label="hole r2 at (70, 40)")
        base = c2["body"]["volume_m3"] * 1e9
        hole2 = PI * 4 * 10
        cp = await call("se_pattern", {**D, "features": [c2["feature"]], "kind": "circular", "count": 6,
                                       "center": [70, 30]},
                        check=volume(base - 5 * hole2), label="circular pattern of 6 about (70, 30)")
        CP = {**D, "action": "edit", "name": cp["feature"]}
        await call("se_features", {**CP, "count": 8},
                   check=lambda r: volume(base - 7 * hole2)(r) or expect(
                       r["parameters"]["count"] == 8 and abs(r["parameters"]["angle_deg"] - 360) < 1e-6 and
                       abs(r["parameters"]["spacing_deg"] - 45) < 1e-6, r["parameters"]),
                   label="count 6 -> 8 (still evenly round)")

        def ring(n):
            def check(r):
                got = sorted(round(math.degrees(math.atan2(f["axis_point_mm"][1] - 30, f["axis_point_mm"][0] - 70))
                                   ) % 360 for f in r["faces"])
                expect(got == sorted(round(90 + 360 / n * i) % 360 for i in range(n)), got)
            return check

        await call("se_features", {**CP, "count": 6},
                   check=lambda r: volume(base - 5 * hole2)(r) or expect(
                       r["parameters"]["count"] == 6 and abs(r["parameters"]["angle_deg"] - 360) < 1e-6 and
                       abs(r["parameters"]["spacing_deg"] - 60) < 1e-6, r["parameters"]),
                   label="count 8 -> 6: back to 60 degrees apart, all the way round")
        await call("se_list_faces", {**D, "geometry": "cylinder", "radius": 2}, check=ring(6),
                   label="the 6 holes sit every 60 degrees")
        await call("se_features", {**CP, "count": 8}, check=volume(base - 7 * hole2), label="count 6 -> 8 again")
        await call("se_list_faces", {**D, "geometry": "cylinder", "radius": 2}, check=ring(8),
                   label="the 8 holes sit every 45 degrees")
        await call("se_features", {**CP, "count": 3, "angle_deg": 90},
                   check=lambda r: volume(base - 2 * hole2)(r) or expect(
                       abs(r["parameters"]["angle_deg"] - 90) < 1e-6 and
                       abs(r["parameters"]["spacing_deg"] - 45) < 1e-6, r["parameters"]),
                   label="3 copies over 90 degrees")
        await call("se_features", {**CP, "angle_deg": 180},
                   check=lambda r: volume(base - 2 * hole2)(r) or expect(
                       r["parameters"]["count"] == 3 and abs(r["parameters"]["spacing_deg"] - 90) < 1e-6, r),
                   label="spacing-only change (3 copies over 180 degrees) is applied")
        await call("se_features", {**CP, "count_u": 3}, expect_error=True, check=error_has("circular"),
                   label="count_u on a circular pattern refused")
        await call("se_features", {**CP, "count": 1}, expect_error=True, check=error_has(">= 2"),
                   label="count 1 refused")

        # ---- sketch redraws
        D = await new_part()
        b = await call("se_extrude", {**D, "distance": 10, "shapes": [
            {"type": "rectangle", "name": "plate", "corner": [0, 0], "width": 100, "height": 60}]},
                       check=volume(60000), label="plate 100 x 60 x 10")
        await call("se_features", {**D, "action": "info", "name": b["feature"]},
                   check=lambda r: expect(r.get("edit_sketch") is True, r), label="info offers edit_sketch")
        disk = PI * 900 * 10
        await call("se_features", {**D, "action": "edit_sketch", "name": b["feature"], "shapes": [
            {"type": "circle", "name": "disk", "center": [50, 30], "radius": 30}]},
                   check=lambda r: volume(disk)(r) or expect(
                       any(d["name"].startswith("disk") for d in r["sketch_dimensions"]), r),
                   label="redraw the base sketch as a disk r30 (with dimensions)")
        cut = await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "distance": 5, "shapes": [
            {"type": "rectangle", "corner": [40, 20], "width": 20, "height": 20}]},
                         check=volume(disk - 2000), label="pocket 20 x 20 x 5 on the top face")
        target = disk - PI * 25 * 5
        await call("se_features", {**D, "action": "edit_sketch", "name": cut["feature"], "shapes": [
            {"type": "circle", "center": [50, 30], "radius": 5}]},
                   check=volume(target), label="redraw the pocket (face sketch, model coordinates) as a circle r5")
        await call("se_features", {**D, "action": "edit_sketch", "name": cut["feature"], "shapes": [
            {"type": "rectangle", "corner": [300, 300], "width": 10, "height": 10}]}, expect_error=True,
                   check=error_has("restored"), label="pocket moved off the body: refused, old sketch restored")
        await call("se_features", {**D, "action": "info", "name": cut["feature"]},
                   check=lambda r: expect(r["status"] == "igFeatureOK", r), label="pocket still OK")
        await vol_is(D, target, "volume unchanged after the failed redraw")
        await call("se_features", {**D, "action": "edit_sketch", "name": cut["feature"], "shapes": [
            {"type": "blob", "center": [50, 30]}]}, expect_error=True,
                   label="unknown shape type refused (after the old sketch was cleared)")
        await vol_is(D, target, "volume unchanged again")
        await call("se_features", {**D, "action": "edit_sketch", "name": cut["feature"], "shapes": [
            {"type": "circle", "center": [50, 30], "radius": 8}]}, check=volume(disk - PI * 64 * 5),
                   label="the restored sketch can be redrawn again (r8)")
        await call("se_features", {**D, "action": "edit_sketch", "name": cut["feature"], "shapes": [
            {"type": "rectangle", "corner": [40, 20], "width": 20, "height": 20},
            {"type": "rectangle", "corner": [50, 30], "width": 20, "height": 20}]},
                   check=volume(disk - (800 - 100) * 5), label="two overlapping rectangles cut their union")
        await call("se_features", {**D, "action": "edit_sketch", "name": cut["feature"], "shapes": [
            {"type": "circle", "center": [50, 30], "radius": 8}]}, expect_error=True,
                   check=error_has("2 sketch profiles"), label="a sketch Solid Edge split into 2 profiles refused")
        h = await call("se_hole", {**D, "positions": [[30, 30]], "plane": "face:+z", "diameter": 4, "depth": 3},
                       label="hole")
        await call("se_features", {**D, "action": "edit_sketch", "name": h["feature"], "shapes": [
            {"type": "circle", "center": [0, 0], "radius": 1}]}, expect_error=True,
                   check=error_has("only the sketches of extrudes"), label="edit_sketch on a hole refused")
        await call("se_features", {**D, "action": "edit_sketch", "name": cut["feature"], "shapes": []},
                   expect_error=True, check=error_has("empty"), label="empty shapes refused")
        await call("se_features", {**D, "action": "edit_sketch", "name": "Nope_1", "shapes": [
            {"type": "circle", "center": [0, 0], "radius": 1}]}, expect_error=True, label="unknown feature refused")

        # ---- a refused redraw puts a centred rectangle back (its construction diagonal stays construction)
        D = await new_part()
        blk = await call("se_extrude", {**D, "distance": 10, "shapes": [
            {"type": "rectangle", "name": "blk", "center": [0, 0], "width": 40, "height": 20}]},
                         check=volume(8000), label="block 40 x 20 x 10 from a centred rectangle")
        await call("se_features", {**D, "action": "edit_sketch", "name": blk["feature"], "shapes": [
            {"type": "blob"}]}, expect_error=True, check=error_has("unknown type", "was restored"),
                   label="refused redraw of the centred rectangle: old sketch restored")
        await call("se_features", {**D, "action": "info", "name": blk["feature"]},
                   check=lambda r: expect(r["status"] == "igFeatureOK", r), label="block still OK")
        await vol_is(D, 8000, "block volume unchanged after the refused redraw")
        await call("se_features", {**D, "action": "edit_sketch", "name": blk["feature"], "shapes": [
            {"type": "rectangle", "name": "blk", "center": [0, 0], "width": 50, "height": 20}]},
                   check=volume(10000), label="the restored block can be redrawn (50 x 20)")

        # ---- changes that break later features: variables are undone, delete / suppress say what failed
        D = await new_part()
        await call("se_extrude", {**D, "distance": 10, "shapes": [
            {"type": "rectangle", "name": "plate", "corner": [0, 0], "width": 100, "height": 60}]},
                   check=volume(60000), label="plate 100 x 60 x 10")
        pocket = await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "distance": 5, "shapes": [
            {"type": "rectangle", "corner": [80, 20], "width": 10, "height": 10}]}, check=volume(59500),
                            label="pocket near the right edge")
        await call("se_variables", {**D, "action": "set", "name": "plate_width", "value": "50 mm"},
                   expect_error=True, check=error_has(pocket["feature"], "fail", "old value was restored"),
                   label="a variable change that leaves the pocket off the plate is undone")
        await call("se_variables", {**D, "pattern": "plate_width"},
                   check=lambda r: expect(abs(r["variables"][0]["value"] - 0.1) < 1e-12, r),
                   label="plate_width is 100 mm again")
        await vol_is(D, 59500, "volume unchanged after the undone change")
        await call("se_features", {**D, "action": "info", "name": pocket["feature"]},
                   check=lambda r: expect(r["status"] == "igFeatureOK", r), label="pocket still OK")
        await call("se_variables", {**D, "action": "set", "name": "plate_*", "value": "50 mm"}, expect_error=True,
                   check=error_has("exact", "wildcards"), label="a wildcard name is refused (no first-match edit)")
        await vol_is(D, 59500, "the wildcard changed nothing")
        await call("se_variables", {**D, "action": "set", "name": "PLATE_WIDTH", "value": "110 mm"},
                   check=lambda r: volume(65500)(r) or expect(r["name"] == "plate_width" and not r["created"], r),
                   label="the exact name is matched without case")
        boss = await call("se_extrude", {**D, "plane": "face:+z", "distance": 10, "shapes": [
            {"type": "circle", "center": [30, 30], "radius": 10}]}, label="boss")
        hole = await call("se_hole", {**D, "positions": [[30, 30]], "plane": "face:+z", "diameter": 5, "depth": 5},
                          label="hole in the boss")
        await call("se_features", {**D, "action": "suppress", "name": boss["feature"]},
                   check=lambda r: expect(r["failed_features"] == [hole["feature"]] and "depended" in r["warning"],
                                          r), label="suppressing the boss reports the hole that now fails")
        await call("se_features", {**D, "action": "suppress", "name": boss["feature"], "suppress": False},
                   check=lambda r: expect("failed_features" not in r and "warning" not in r, r),
                   label="unsuppressing it reports nothing")
        await call("se_features", {**D, "action": "delete", "name": boss["feature"]},
                   check=lambda r: expect(r["failed_features"] == [hole["feature"]], r),
                   label="deleting the boss reports the hole that now fails")
        await call("se_features", {**D, "action": "delete", "name": hole["feature"]},
                   check=lambda r: expect("failed_features" not in r, r), label="deleting the hole reports nothing")

        if not keep:
            for name in docs:
                await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                           label=f"close {name} (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_part_extras_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
