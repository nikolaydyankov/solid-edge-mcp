"""Live test for the v0.10 drawing additions: needs Solid Edge running. Builds a plate with simple, counterbore,
countersink and tapped holes plus a boss, and a plate-and-pins assembly, in a scratch folder, then through the MCP
tools: hole callouts, centre marks on chosen circles, hole tables (whole view and chosen holes), aligned and
section-only section views, broken-out sections, and parts-list options (saved settings, columns, item numbering,
balloons on a second view). Everything is closed without saving at the end; the user's own documents are not
touched.

    .venv\\Scripts\\python tests\\test_drawing_extras.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters


def overlap(a, b):
    return not (a[2] <= b[0] or a[0] >= b[2] or a[3] <= b[1] or a[1] >= b[3])


def inside(box, outer, tol=0.5):
    return box[0] >= outer[0] - tol and box[1] >= outer[1] - tol and box[2] <= outer[2] + tol and \
        box[3] <= outer[3] + tol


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
            if ok and check:
                try:
                    note = check(data if not res.is_error else texts[-1]) or ""
                except (AssertionError, KeyError, IndexError, TypeError, StopIteration) as e:
                    ok, note = False, f"check failed: {e!r}"
            failures += not ok
            shown = (texts[-1] if texts else "")[:240].replace("\n", " ")
            print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        opened = []   # documents this test opened, closed by exact name at the end
        plate, pin, asm = (os.path.join(out_dir, f) for f in ("holes.par", "pin.par", "pins.asm"))
        try:
            # ---- part: 120 x 80 x 10 plate, holes, then a d12 boss (not a hole) at (60, 62)
            doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
            D = {"document": doc}
            await call("se_extrude", {**D, "distance": 10, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}]}, label="plate")
            await call("se_hole", {**D, "positions": [[20, 20], [100, 20]], "diameter": 8, "plane": "face:+z"},
                       label="two d8 through holes")
            await call("se_hole", {**D, "positions": [[20, 60]], "diameter": 6.6, "plane": "face:+z",
                                   "kind": "counterbore", "counterbore_diameter": 11, "counterbore_depth": 6.8},
                       label="counterbore")
            await call("se_hole", {**D, "positions": [[100, 60]], "plane": "face:+z", "thread": "M8", "depth": 9},
                       label="M8 tapped")
            await call("se_hole", {**D, "positions": [[60, 25]], "diameter": 10, "plane": "face:+z",
                                   "kind": "countersink", "countersink_diameter": 20}, label="countersink")
            await call("se_extrude", {**D, "distance": 5, "offset": 10, "constrain": False, "shapes": [
                {"type": "circle", "center": [60, 62], "diameter": 12}]}, label="boss")
            await call("se_document", {"action": "save", **D, "path": plate, "overwrite": True})
            await call("se_document", {"action": "close", "document": "holes.par"})
            doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
            await call("se_extrude", {"document": doc, "distance": 30, "constrain": False,
                                      "shapes": [{"type": "circle", "center": [0, 0], "diameter": 8}]}, label="pin")
            await call("se_document", {"action": "save", "document": doc, "path": pin, "overwrite": True})
            await call("se_document", {"action": "close", "document": "pin.par"})
            doc = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
            await call("se_occurrences", {"action": "place", "document": doc, "path": plate}, label="place plate")
            for xy in ([20, 20], [100, 20]):
                await call("se_occurrences", {"action": "place", "document": doc, "path": pin, "position": [xy[0], xy[1], -10]},
                           label=f"place pin at {xy}")
            await call("se_document", {"action": "save", "document": doc, "path": asm, "overwrite": True})
            await call("se_document", {"action": "close", "document": "pins.asm"})

            # ---- part drawing
            r = await call("se_create_drawing", {"model": plate, "views": ["front", "top"], "sheet_size": "A3",
                                                 "scale": 1}, label="drawing 1:1, front + top")
            dft = r["document"]["name"]
            opened.append(dft)
            A = {"document": dft}
            sheet_box = [0, 0, r["sheet"]["width_mm"], r["sheet"]["height_mm"]]
            views = {v["orientation"]: v for v in r["views"]}
            top, front = views["top"], views["front"]
            T = {**A, "view": top["name"]}
            geo = await call("se_list_view_geometry", {**T, "kind": "circle"}, label="top view circles")
            circles = geo["circles"]

            def circle_at(x, y, dia=None):   # model (x, y) -> id; top view at 1:1, origin = view's lower-left
                x0, y0 = top["range_mm"][0] + 6.35, top["range_mm"][1] + 6.35
                hits = [c for c in circles if abs(c["center_mm"][0] - x0 - x) < 0.5 and
                        abs(c["center_mm"][1] - y0 - y) < 0.5 and (dia is None or abs(c["diameter"] - dia) < 0.01)]
                expect(hits, f"no circle at {x}, {y}")
                return hits[0]["id"]

            boss = circle_at(60, 62, 12)

            # hole callouts
            def callouts(r):
                texts = [c["text"] for c in r["callouts"]]
                expect(len(texts) == 5, texts)
                expect(sum("8" in t and "⌀" in t and "C'" not in t for t in texts) == 2, texts)
                expect(any("C'BORE" in t and "11" in t for t in texts), texts)
                expect(any("C'SINK" in t and "20" in t for t in texts), texts)
                expect(any(t.startswith("M8") and "9" in t for t in texts), texts)   # thread as deep as the hole
                expect(r["skipped_not_holes"] == [boss], r.get("skipped_not_holes"))
                boxes = [c["text_box_mm"] for c in r["callouts"]]
                for b in boxes:
                    expect(inside(b, sheet_box), b)
                    expect(not overlap(b, top["range_mm"]) and not overlap(b, front["range_mm"]), b)
                expect(not any(overlap(a, b) for i, a in enumerate(boxes) for b in boxes[i + 1:]), boxes)
                return f"{texts}"

            await call("se_dimension", {**T, "kind": "hole_callout"}, check=callouts,
                       label="hole callouts on every hole (boss skipped), outside the view")
            await call("se_dimension", {**T, "kind": "hole_callout", "element1": boss}, expect_error=True,
                       label="hole callout on the boss rejected")
            await call("se_dimension", {**T, "kind": "hole_callout", "element1": "line:1"}, expect_error=True,
                       label="hole callout on a line rejected")

            # centre marks on chosen circles
            two = [circle_at(20, 20), circle_at(100, 20)]
            await call("se_dimension", {**T, "kind": "center_mark", "element1": two},
                       check=lambda r: expect(r["center_marks_added"] == 2, r), label="centre marks on two circles")
            await call("se_dimension", {**T, "kind": "center_mark"}, expect_error=True,
                       label="centre mark without element rejected")

            # hole tables
            def table_all(r):
                t = r["hole_table"]
                expect(t["row_count"] == 5 and t["type"] == "view", t)
                xy = {(row["X"], row["Y"]) for row in t["rows"]}
                want = {("20 mm", "20 mm"), ("100 mm", "20 mm"), ("20 mm", "60 mm"), ("100 mm", "60 mm"),
                        ("60 mm", "25 mm")}
                expect(xy == want, xy)
                expect(inside(t["range_mm"], sheet_box), t["range_mm"])
                expect("warnings" not in r, r.get("warnings"))
                return f"{sorted(xy)}"

            await call("se_hole_table", T, check=table_all,
                       label="hole table of the view: 5 holes, X/Y from the lower-left corner, clear of the views")
            await call("se_hole_table", {**T, "holes": two, "origin": circle_at(20, 20)},
                       check=lambda r: expect(r["hole_table"]["row_count"] == 2 and
                                              {(x["X"], x["Y"]) for x in r["hole_table"]["rows"]} ==
                                              {("0 mm", "0 mm"), ("80 mm", "0 mm")}, r["hole_table"]),
                       label="hole table of two chosen holes, origin at a hole centre")
            await call("se_hole_table", {**T, "saved_settings": "nope"}, expect_error=True,
                       check=lambda t: expect("ISO" in t, t), label="unknown saved settings lists them")
            await call("se_drawing_info", A, check=lambda r: expect(len(r["hole_tables"]) == 2, r.get("hole_tables")),
                       label="drawing info lists 2 hole tables")
            await call("se_hole_table", {**A, "action": "delete", "index": 2},
                       check=lambda r: expect(len(r["hole_tables"]) == 1, r), label="delete hole table 2")

            # section types (vertical cut through the middle of the top view)
            mx = (top["range_mm"][0] + top["range_mm"][2]) / 2
            line = [[mx, top["range_mm"][1]], [mx, top["range_mm"][3]]]
            # a cut with an angled segment: (-5,60) -> (60,60) -> (105,15) in model mm on the plan view
            x0, y0, x1, _ = top["range_mm"]
            k = (x1 - x0) / 120.0
            bent = [[x0 + mx * k, y0 + my * k] for mx, my in ((-5, 60), (60, 60), (105, 15))]
            widths = {}
            for kind in ("standard", "aligned"):
                r = await call("se_drawing_view", {**A, "parent": top["name"], "section_line": bent,
                                                       "section_type": kind},
                               check=lambda r, kind=kind: expect((r["view"].get("aligned_section") is True) ==
                                                                 (kind == "aligned"), r["view"]),
                               label=f"{kind} section along a bent cutting line")
                if r:
                    widths[kind] = r["view"]["model_size_mm"][0]
                    await call("se_drawing_view", {"action": "delete", **A, "view": r["view"]["name"]}, label=f"delete {kind}")
            await call("se_status", {}, check=lambda r: expect(
                15 < widths.get("aligned", 0) - widths.get("standard", 0) < 25, widths),
                label="aligned section ~20 mm wider: the 45-degree segment unrolled (63.6 mm) vs projected (45 mm)")
            r = await call("se_drawing_view", {**A, "parent": top["name"], "section_line": line,
                                                   "section_only": True},
                           check=lambda r: expect(r["view"].get("section_only") is True and
                                                  "aligned_section" not in r["view"], r["view"]),
                           label="section-only view")
            sec = r["view"]["name"] if r else None

            # broken-out section on the front view around the counterbore at x=20
            fx0, fy0, fx1, fy1 = front["range_mm"]
            box = [[fx0 + 6.35 + 8, fy0 + 3], [fx0 + 6.35 + 32, fy1 - 3]]
            await call("se_drawing_view", {"action": "edit", **A, "view": front["name"], "broken_out": box,
                                                "broken_out_depth": 60},
                       check=lambda r: expect(r["view"]["name"] == front["name"]
                                              and r["view"]["broken_out_sections"] == 1, r),
                       label="broken-out section 60 mm deep")
            await call("se_drawing_view", {"action": "edit", **A, "view": front["name"], "broken_out": box}, expect_error=True,
                       label="broken-out without depth rejected")
            await call("se_drawing_view", {"action": "edit", **A, "view": front["name"], "broken_out": [[1, 1], [5, 5]],
                                                "broken_out_depth": 5}, expect_error=True,
                       label="broken-out outside the view rejected")
            await call("se_screenshot", {**A, "overwrite": True, "save_to": os.path.join(out_dir, "part_drawing.png")},
                       label="screenshot of the part drawing")
            await call("se_drawing_view", {"action": "edit", **A, "view": front["name"], "remove_broken_out": True},
                       check=lambda r: expect(r["view"]["name"] == front["name"]
                                              and "broken_out_sections" not in r["view"], r),
                       label="broken-out section removed")
            if sec:
                await call("se_drawing_view", {"action": "delete", **A, "view": sec}, label="delete section-only view")

            # ---- hole table of a plate with rounded corners: no point at the corner to measure from
            doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
            opened.append(doc)
            R = {"document": doc}
            await call("se_extrude", {**R, "distance": 8, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 100, "height": 60}]}, label="plate 100 x 60")
            await call("se_edges", {**R, "action": "round", "radius": 10, "parallel_to": "z"}, label="R10 corners")
            await call("se_hole", {**R, "positions": [[20, 20], [80, 40]], "diameter": 6, "plane": "face:+z"},
                       label="two holes")
            await call("se_hole", {**R, "positions": [[50, 30]], "plane": "face:+z", "thread": "M6"},
                       check=lambda r: expect(r["hole"]["thread_depth"] == "full" and
                                              r["hole"]["depth"] == "through all", r["hole"]),
                       label="M6 tapped through")
            rounded = os.path.join(out_dir, "rounded.par")
            await call("se_document", {"action": "save", **R, "path": rounded, "overwrite": True})
            await call("se_document", {"action": "close", "document": "rounded.par"})
            opened.remove(doc)
            r = await call("se_create_drawing", {"model": rounded, "views": ["top"], "sheet_size": "A3", "scale": 2},
                           label="drawing 2:1 of the rounded plate")
            rdft = r["document"]["name"]
            opened.append(rdft)
            RT = {"document": rdft, "view": r["views"][0]["name"]}

            def table_rounded(r):
                off = r["origin_offset_mm"]
                expect(sorted(off) == [0, 10], off)   # the nearest line end is one corner radius along an edge
                expect(any("origin_offset_mm" in w for w in r["warnings"]), r["warnings"])
                xy = {(round(float(row["X"].split()[0]) + off[0], 3), round(float(row["Y"].split()[0]) + off[1], 3))
                      for row in r["hole_table"]["rows"]}
                expect(xy == {(20, 20), (80, 40), (50, 30)}, xy)
                return f"offset {off}, corrected {sorted(xy)}"

            await call("se_hole_table", RT, check=table_rounded,
                       label="rounded corner: X/Y + origin_offset_mm are the distances from the true corner")
            geo = await call("se_list_view_geometry", {**RT, "kind": "circle"}, label="rounded plate circles")
            first = min(geo["circles"], key=lambda c: c["center_mm"][0])["id"]
            await call("se_hole_table", {**RT, "origin": first},
                       check=lambda r: expect("origin_offset_mm" not in r and "warnings" not in r and
                                              {(x["X"], x["Y"]) for x in r["hole_table"]["rows"]} ==
                                              {("0 mm", "0 mm"), ("60 mm", "20 mm"), ("30 mm", "10 mm")}, r),
                       label="rounded corner, origin at a hole: no offset, no warning")
            await call("se_dimension", {**RT, "kind": "hole_callout"},
                       check=lambda r: expect(sorted(c["text"].strip() for c in r["callouts"])[0] == "M6" and
                                              not any("DEEP" in c["text"] for c in r["callouts"]),
                                              [c["text"] for c in r["callouts"]]),
                       label="a through tapped hole is threaded all the way: callout M6, no depth")

            # ---- assembly drawing: parts list options
            r = await call("se_create_drawing", {"model": asm, "views": ["front", "top", "iso"], "sheet_size": "A3"},
                           label="assembly drawing")
            adft = r["document"]["name"]
            opened.append(adft)
            B = {"document": adft}
            av = {v["orientation"]: v for v in r["views"]}
            iso = next(v for k, v in av.items() if k not in ("front", "top"))
            cols = ["Item Number", "File Name (no extension)", "Quantity"]
            await call("se_parts_list", {**B, "view": av["top"]["name"], "saved_settings": "nope"}, expect_error=True,
                       check=lambda t: expect("ISO" in t and "ANSI" in t, t), label="unknown saved settings lists them")
            await call("se_parts_list", {**B, "view": av["top"]["name"], "columns": ["Item Number", "Colour"]},
                       expect_error=True, label="unknown column rejected")
            await call("se_parts_list", {**B, "view": av["top"]["name"], "saved_settings": "iso", "columns": cols,
                                         "item_start": 10, "item_increment": 10},
                       check=lambda r: expect(r["parts_list"]["columns"] == cols and
                                              [x["Item Number"] for x in r["parts_list"]["rows"]] == ["10", "20"] and
                                              r["saved_settings"] == "ISO" and len(r["balloons"]) == 2, r),
                       label="parts list: ISO settings, 3 columns, items 10/20, balloons on the top view")
            await call("se_parts_list", {**B, "action": "balloons", "view": iso["name"]},
                       check=lambda r: expect(sorted(b["text"] for b in r["balloons"]) == ["10", "20"], r),
                       label="balloons for the same list on the iso view")
            await call("se_parts_list", {**B, "action": "edit", "item_start": 1, "item_increment": 1,
                                         "columns": ["Item Number", "Quantity"]},
                       check=lambda r: expect(r["parts_list"]["columns"] == ["Item Number", "Quantity"] and
                                              [x["Item Number"] for x in r["parts_list"]["rows"]] == ["1", "2"], r),
                       label="edit: renumber 1, 2 and show 2 columns")
            await call("se_drawing_info", B,
                       check=lambda r: expect(r["sheets"][0]["balloons"] == 4, r["sheets"][0]),
                       label="4 balloons on the sheet")
            await call("se_screenshot", {**B, "overwrite": True, "save_to": os.path.join(out_dir, "assembly_drawing.png")},
                       label="screenshot of the assembly drawing")
        finally:
            if not keep:
                for name in opened:
                    await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                               label=f"close {name}")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_drawing_extras_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
