"""Live test for driving sketch dimensions: needs Solid Edge running. Builds a plate with a hole, a slot and a tab
(on a mirrored face) in a NEW part, with named shapes, then resizes and moves them through se_set_variable and
checks the exact volume / bounding box changes. Also a revolve and a sketch on an inclined face. The parts are
closed without saving; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_sketch_dims.py [--stdio] [--keep] [--out DIR]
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

        def dims(expected: dict, absent=()):
            """check: sketch_dimensions has these variable -> value pairs (and none of `absent`)."""
            def check(r):
                got = {x["variable"]: x["value"] for x in r["sketch_dimensions"]}
                for k, v in expected.items():
                    expect(k in got and abs(got[k] - v) < 1e-6, f"{k}={v} not in {got}")
                for k in absent:
                    expect(k not in got, f"{k} should not be dimensioned: {got}")
                vol["v"] = r["body"]["volume_m3"] * 1e9
                return f"{len(got)} dimensions"
            return check

        def changes(expected):
            def check(r):
                v = r["body"]["volume_m3"] * 1e9
                dv = v - vol["v"]
                expect(abs(dv - expected) < 0.05, f"volume changed {dv:.3f} mm3, expected {expected:.3f}")
                vol["v"] = v
                return f"{dv:+.2f} mm3"
            return check

        async def x_range(lo, hi, label):
            def check(r):
                mn, mx = r["models"][0]["range_min_m"], r["models"][0]["range_max_m"]
                expect(abs(mn[0] * 1000 - lo) < 1e-6 and abs(mx[0] * 1000 - hi) < 1e-6, [mn, mx])
            await call("se_part_geometry", D, check=check, label=label)

        async def setvar(name, value, expected_dv, label):
            await call("se_variables", {"action": "set", **D, "name": name, "value": value}, check=changes(expected_dv), label=label)

        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        D = {"document": doc}
        # centred plate, centre (30, 0): y = 0 is a point-on relation, not a dimension
        await call("se_extrude", {**D, "distance": 10, "shapes": [
            {"type": "rectangle", "center": [30, 0], "width": 120, "height": 80, "name": "plate"}]},
            check=dims({"plate_width": 120, "plate_height": 80, "plate_x": 30}, absent=["plate_y"]),
            label="centred plate 120 x 80 (named)")
        await call("se_extrude", {**D, "operation": "cut", "through_all": True, "shapes": [
            {"type": "circle", "center": [0, 25], "diameter": 10, "name": "hole"}]},
            check=dims({"hole_diameter": 10, "hole_y": 25}, absent=["hole_x"]), label="d10 hole at (0, 25)")
        await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "distance": 3, "shapes": [
            {"type": "slot", "start": [-10, -25], "end": [50, -25], "width": 8, "name": "slot"}]},
            check=dims({"slot_width": 8, "slot_length": 60, "slot_x": 10, "slot_y": 25}), label="slot on face:+z")
        # back face (y = 40): mirrored native axes; sketch coordinates are (x, z)
        await call("se_extrude", {**D, "plane": "face:+y", "distance": 4, "shapes": [
            {"type": "rectangle", "corner": [40, 2], "width": 20, "height": 5, "name": "tab"}]},
            check=dims({"tab_width": 20, "tab_height": 5, "tab_x": 40, "tab_z": 2}), label="tab on face:+y (mirrored)")
        await call("se_extrude", {**D, "operation": "cut", "distance": 2, "plane": "face:+z", "constrain": False,
                                  "shapes": [{"type": "circle", "center": [60, 20], "diameter": 4}]},
                   check=lambda r: expect("sketch_dimensions" not in r, r) or changes(-PI * 4 * 2)(r),
                   label="constrain=false: no sketch dimensions")
        await call("se_extrude", {**D, "operation": "cut", "distance": 2, "plane": "face:+z", "shapes": [
            {"type": "regular_polygon", "center": [80, 20], "radius": 3, "sides": 6}]},
            check=lambda r: expect(r["sketch_dimensions"] == [] and r["sketch_notes"], r) or
            changes(-6 * 3 * 3 * math.sqrt(3) / 4 * 2)(r), label="hexagon: not dimensioned, says so")
        n = len((await call("se_features", D, label="feature tree"))["features"])
        await call("se_extrude", {**D, "operation": "cut", "distance": 1, "shapes": [
            {"type": "circle", "center": [70, -20], "diameter": 3, "name": "plate"}]},
            expect_error=True, label="duplicate variable name rejected")
        await call("se_extrude", {**D, "operation": "cut", "distance": 1, "shapes": [
            {"type": "circle", "center": [70, -20], "diameter": 3, "name": "1st"}]},
            expect_error=True, label="invalid name rejected")
        await call("se_features", D, check=lambda r: expect(len(r["features"]) == n, r),
                   label="rejected sketches were rolled back")

        # edits through the variable table
        await setvar("plate_width", "150 mm", 30 * 80 * 10, "plate_width 120 -> 150")
        await x_range(-45, 105, "centre stays at x = 30 (x -45..105)")
        await setvar("hole_diameter", "12 mm", -PI * (36 - 25) * 10, "hole_diameter 10 -> 12")
        await setvar("slot_length", "40 mm", 20 * 8 * 3, "slot_length 60 -> 40")
        await setvar("slot_width", "6 mm", (40 * 2 + PI * (16 - 9)) * 3, "slot_width 8 -> 6")
        await setvar("plate_x", "40 mm", 0, "plate_x 30 -> 40 (moves the plate)")
        await x_range(-35, 115, "plate now x -35..115")
        await setvar("tab_height", "6 mm", 20 * 1 * 4, "tab_height 5 -> 6")
        await call("se_variables", {**D, "pattern": "tab_*"},
                   check=lambda r: expect(len(r["variables"]) == 4, r), label="se_variables lists tab_*")
        await call("se_features", D, check=lambda r: expect(all(f.get("status") in (None, "igFeatureOK")
                                                                    for f in r["features"]),
                                                                [(f["name"], f.get("status")) for f in r["features"]]),
                   label="all features OK after the edits")
        await call("se_screenshot", {**D, "view": "iso", "renderer": "model",
                                     "overwrite": True, "save_to": os.path.join(out_dir, "sketch_dims.png")}, label="screenshot")
        if not keep:
            await call("se_document", {"action": "close", **D, "discard_changes": True}, label="close (discard)")

        # ---- revolve: a shaft on the front plane about X; the corner at the origin is tied by relations
        sdoc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part for the shaft"))["name"]
        D = {"document": sdoc}
        await call("se_revolve", {**D, "plane": "front", "axis": [[0, 0], [50, 0]], "shapes": [
            {"type": "rectangle", "corner": [0, 0], "width": 50, "height": 10, "name": "shaft"}]},
            check=dims({"shaft_width": 50, "shaft_height": 10}, absent=["shaft_x", "shaft_z"]), label="revolved shaft")
        await setvar("shaft_height", "12 mm", PI * (144 - 100) * 50, "shaft radius 10 -> 12")
        await setvar("shaft_width", "60 mm", PI * 144 * 10, "shaft length 50 -> 60")
        # an inclined face: no base plane gives both directions, so the circle is fixed in place but sized
        r = await call("se_extrude", {**D, "plane": "front", "distance": 20, "direction": "symmetric", "shapes": [
            {"type": "polygon", "points": [[0, 10], [60, 10], [60, 20], [0, 40]]}]}, label="wedge on the shaft")
        if r:
            vol["v"] = r["body"]["volume_m3"] * 1e9
        faces = (await call("se_list_faces", {**D, "geometry": "plane"}, label="faces"))["faces"]
        slope = next(f for f in faces if 0.1 < abs(f["normal"][2]) < 0.99)
        await call("se_extrude", {**D, "plane": f"face:{slope['id']}", "operation": "cut", "distance": 2, "shapes": [
            {"type": "circle", "center": [0, 0], "diameter": 6, "name": "ramp"}]},
            check=dims({"ramp_diameter": 6}), label="d6 cut on the inclined face")
        await setvar("ramp_diameter", "8 mm", -PI * (16 - 9) * 2, "ramp_diameter 6 -> 8")
        if not keep:
            await call("se_document", {"action": "close", **D, "discard_changes": True}, label="close shaft (discard)")

        # ---- formulas: Solid Edge takes a unit only on a value that stands alone, so units inside a formula are
        # converted to plain numbers in the document's units
        F = {"document": (await call("se_document", {"action": "new", "kind": "part"}, label="new part"))["name"]}
        await call("se_extrude", {**F, "distance": 10, "shapes": [
            {"type": "rectangle", "name": "fp", "corner": [0, 0], "width": 80, "height": 40}]}, label="plate 80 x 40")
        await call("se_variables", {**F, "action": "set", "name": "margin", "value": "5 mm", "create": True},
                   check=lambda r: expect(r["created"] and abs(r["value_si"] - 0.005) < 1e-9, r),
                   label="user variable margin = 5 mm")

        def formula(mm, note=True):
            def check(r):
                expect(abs(r["value_si"] * 1000 - mm) < 1e-6, r["value_si"])
                expect(abs(r["body"]["range_max_mm"][1] - mm) < 1e-6, r["body"])
                expect(("note" in r) == note, r.get("note"))
                return f"{r['value']} formula {r['formula']!r}"
            return check
        S = {**F, "action": "set", "name": "fp_height"}
        await call("se_variables", {**S, "value": "30 mm + margin"}, check=formula(35),
                   label="formula with a length and a variable: 30 mm + margin = 35")
        await call("se_variables", {**S, "value": "fp_width / 2 + 0.5 cm"}, check=formula(45),
                   label="fp_width / 2 + 0.5 cm = 45")
        await call("se_variables", {**S, "value": "1 in + margin * 2"}, check=formula(35.4),
                   label="1 in + margin * 2 = 35.4")
        await call("se_variables", {**F, "action": "set", "name": "margin", "value": "10 mm"},
                   check=lambda r: expect(abs(r["body"]["range_max_mm"][1] - 45.4) < 1e-6, r["body"]),
                   label="the formula stays live: margin 10 mm makes the plate 45.4 deep")
        await call("se_variables", {**S, "value": "margin + 30"}, check=formula(40, note=False),
                   label="plain numbers are in the document's units: margin + 30 = 40")
        await call("se_variables", {**S, "value": "margin +* 3 mm"}, expect_error=True,
                   check=lambda t: expect("did not accept" in t and "formula" in t, t),
                   label="a formula Solid Edge can't read: explained, not a bare COM error")
        await call("se_variables", {**S, "value": "42 mm"}, check=formula(42, note=False),
                   label="a value that stands alone goes in as written")
        if not keep:
            await call("se_document", {"action": "close", **F, "discard_changes": True}, label="close (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_sketch_dims_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
