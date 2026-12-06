"""Live test for drawing content (v0.7): needs Solid Edge running. Builds a plate with holes and a boss, a pin and an
assembly of them in a scratch folder, then through the MCP tools: section views (straight, stepped, explicit
direction, deletion, error paths), centre marks/lines, dimensions on an (independent) detail view, model
dimensions, file properties for the title block, and a parts list with balloons on the assembly drawing. Everything
is closed without saving at the end; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_drawing_content.py [--stdio] [--keep] [--out DIR]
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

        before = [d["name"] for d in (await call("se_status", {}))["documents"]]
        opened = []   # documents this test opened, closed by exact name at the end

        # ---- parts: plate 120 x 80 x 10 with four d10 holes and a d30 boss; a d10 pin
        plate, pin, asm = (os.path.join(out_dir, f) for f in ("plate.par", "pin.par", "pins.asm"))
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 10, "constrain": False, "shapes":
                                  [{"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}] +
                                  [{"type": "circle", "center": c, "diameter": 10}
                                   for c in ([20, 20], [100, 20], [20, 60], [100, 60])]}, label="plate")
        await call("se_extrude", {"document": doc, "distance": 15, "offset": 10, "constrain": False, "shapes":
                                  [{"type": "circle", "center": [60, 40], "diameter": 30}]}, label="boss")
        await call("se_document", {"action": "save", "document": doc, "path": plate, "overwrite": True})
        await call("se_document", {"action": "close", "document": "plate.par"})
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 30, "constrain": False,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 10}]}, label="pin")
        await call("se_document", {"action": "save", "document": doc, "path": pin, "overwrite": True})
        await call("se_document", {"action": "close", "document": "pin.par"})
        doc = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        await call("se_occurrences", {"action": "place", "document": doc, "path": plate}, label="place plate")
        for xy in ([20, 20], [100, 60]):
            await call("se_occurrences", {"action": "place", "document": doc, "path": pin, "position": [xy[0], xy[1], -10]},
                       label=f"place pin at {xy}")
        await call("se_document", {"action": "save", "document": doc, "path": asm, "overwrite": True})
        await call("se_document", {"action": "close", "document": "pins.asm"})

        # ---- part drawing with centre marks
        r = await call("se_create_drawing", {"model": plate, "views": ["front", "top"], "sheet_size": "A3",
                                             "scale": 0.5, "centerlines": True},
                       check=lambda r: expect(r["sheet"]["center_marks"] >= 5 and r["sheet"]["center_lines"] >= 1,
                                              r["sheet"]) or
                       f"{r['sheet']['center_marks']} centre marks, {r['sheet']['center_lines']} centre lines",
                       label="create drawing with centerlines")
        dft = r["document"]["name"]
        opened.append(dft)
        A = {"document": dft}
        sheet_box = [0, 0, r["sheet"]["width_mm"], r["sheet"]["height_mm"]]
        views = {v["orientation"]: v for v in r["views"]}
        top, front = views["top"], views["front"]
        tb = top["range_mm"]
        ty = (tb[1] + tb[3]) / 2   # the plate's y = 40 line: through the boss, between the holes
        tx = (tb[0] + tb[2]) / 2

        def layout_ok(info):
            vs = info["sheets"][0]["views"]
            for v in vs:
                expect(inside(v["range_mm"], sheet_box), f"{v['name']} off the sheet: {v['range_mm']}")
            for i, a in enumerate(vs):
                for b in vs[i + 1:]:
                    expect(not overlap(a["range_mm"], b["range_mm"]), f"{a['name']} overlaps {b['name']}")
            return f"{len(vs)} views, on the sheet, no overlaps"

        # ---- section views
        def section_ok(r, parent, label_letter):
            v = r["view"]
            expect(v["type"] == "igXSectionView", v)
            expect(v["source_view"] == parent, v)
            expect(v["caption"] == f"SECTION {label_letter}-{label_letter}", v["caption"])
            expect(v["geometry"]["lines"] > 0, v["geometry"])
            expect(inside(v["range_mm"], sheet_box), v["range_mm"])
            expect("warnings" not in r, r.get("warnings"))
            return f"{v['caption']} at {v['origin_mm']}, view vector {v.get('view_vector')}"

        s1 = await call("se_drawing_view", {**A, "parent": top["name"], "section_line": [[tx - 10, ty],
                                                                                             [tx + 10, ty]]},
                        check=lambda r: section_ok(r, top["name"], "A"), label="horizontal section, auto side")
        sec_a = s1["view"]
        await call("se_drawing_info", A, check=lambda r: expect(
            any(cp["section_view"] == sec_a["name"] and cp["label"] == "A"
                for v in r["sheets"][0]["views"] if v["name"] == top["name"] for cp in v["cutting_planes"]), r)
            or layout_ok(r), label="cutting line listed on the plan view, layout clean")
        await call("se_drawing_view", {**A, "parent": top["name"], "section_line": [[tx, ty - 5], [tx, ty + 5]],
                                           "section_direction": "left"},
                   check=lambda r: section_ok(r, top["name"], "B") and
                   expect(r["view"]["view_vector"][0] > 0.99, r["view"]["view_vector"]),
                   label="vertical section looking left (sees the part from +x)")
        await call("se_drawing_view", {**A, "parent": top["name"], "section_line": [[tx, ty - 5], [tx, ty + 5]],
                                           "section_direction": "right"},
                   check=lambda r: section_ok(r, top["name"], "C") and
                   expect(r["view"]["view_vector"][0] < -0.99, r["view"]["view_vector"]),
                   label="same cut looking right (sees the part from -x)")
        # stepped: through hole (20, 60) then over to the boss centre line; plate x/y -> sheet via the top view box
        px = lambda x: tb[0] + 6.35 + x / 2  # noqa: E731  (1:2, range includes 6.35 mm padding)
        py = lambda y: tb[1] + 6.35 + y / 2  # noqa: E731
        stepped = await call("se_drawing_view", {**A, "parent": top["name"], "section_line": [
            [px(-8), py(60)], [px(40), py(60)], [px(40), py(40)], [px(128), py(40)]]},
            check=lambda r: section_ok(r, top["name"], "D"), label="stepped section")
        await call("se_drawing_info", A, check=layout_ok, label="layout after 4 sections")
        await call("se_screenshot", {**A, "overwrite": True, "save_to": os.path.join(out_dir, "sections.png")}, label="screenshot")
        await call("se_drawing_view", {"action": "delete", **A, "view": stepped["view"]["name"]},
                   check=lambda r: expect(r["deleted"] == stepped["view"]["name"], r), label="delete stepped section")
        await call("se_drawing_info", A, check=lambda r: expect(
            not any(cp["section_view"] == stepped["view"]["name"] for v in r["sheets"][0]["views"]
                    for cp in v.get("cutting_planes", [])) and
            len(next(v for v in r["sheets"][0]["views"] if v["name"] == top["name"])["cutting_planes"]) == 3, r),
            label="its cutting line went with it")
        await call("se_drawing_view", {**A, "parent": top["name"], "section_line": [[0, 5], [10, 5]]},
                   expect_error=True, check=lambda t: expect("does not cross" in t, t), label="line missing the view")
        await call("se_drawing_view", {**A, "parent": top["name"], "section_line": [[tx - 10, ty], [tx + 10, ty]],
                                           "section_direction": "left"},
                   expect_error=True, check=lambda t: expect("along the cutting line" in t, t),
                   label="direction along the line rejected")
        await call("se_drawing_view", {**A, "section_line": [[tx - 10, ty], [tx + 10, ty]]}, expect_error=True,
                   label="section without parent rejected")
        await call("se_drawing_info", A, check=lambda r: expect(len(r["sheets"][0]["views"]) == 5, r),
                   label="failed attempts left nothing behind")

        # ---- annotations on views
        await call("se_dimension", {**A, "view": sec_a["name"], "kind": "centerlines"},
                   check=lambda r: expect(r["center_lines_added"] >= 1, r) or
                   f"{r['center_lines_added']} centre lines", label="centre lines on section A-A")
        await call("se_dimension", {**A, "view": front["name"], "kind": "model"},
                   check=lambda r: f"{len(r['added'])} model dimensions", label="retrieve model dimensions")
        hole = [px(100), py(20)]
        det = await call("se_drawing_view", {**A, "parent": top["name"], "detail_center": hole,
                                                 "detail_radius": 6},
                         check=lambda r: expect(r["view"]["type"] == "igDetailView" and
                                                r["view"]["source_view"] == top["name"] and
                                                r["view"]["geometry"]["circles"] >= 1, r["view"]),
                         label="detail view has its own geometry")
        g = await call("se_list_view_geometry", {**A, "view": det["view"]["name"]},
                       check=lambda r: expect(any(abs(c["diameter"] - 10) < 1e-6 for c in r["circles"]), r),
                       label="detail geometry: the d10 hole")
        c = next(c for c in g["circles"] if abs(c["diameter"] - 10) < 1e-6)
        await call("se_dimension", {**A, "view": det["view"]["name"], "kind": "diameter", "element1": c["id"]},
                   check=lambda r: expect(r["added"][0]["value"] == 10.0, r), label="dimension on the detail view")

        # ---- file properties -> title block
        await call("se_properties", {"action": "set", **A, "properties": {"Title": "PLATE WITH BOSS", "Author": "MCP test",
                                                             "Document Number": "DWG-0042", "Revision": "B",
                                                             "Material Note": "S235", "Weight Note": 1.25}},
                   check=lambda r: expect(len(r["changed"]) == 6 and r["dirty"] and
                                          r["property_sets"]["ProjectInformation"]["Document Number"] == "DWG-0042"
                                          and r["property_sets"]["Custom"]["Material Note"] == "S235", r),
                   label="set summary, project and custom properties")
        await call("se_properties", A, check=lambda r: expect(
            r["property_sets"]["SummaryInformation"]["Title"] == "PLATE WITH BOSS" and
            r["property_sets"]["ProjectInformation"]["Revision"] == "B", r), label="read back")
        await call("se_properties", {"action": "set", **A, "properties": {"Weight Note": None, "Custom/Material Note": "S355"}},
                   check=lambda r: expect(r["changed"][0].get("deleted") and
                                          r["property_sets"]["Custom"] == {"Material Note": "S355"}, r),
                   label="delete a custom property, set one explicitly")
        await call("se_properties", {"action": "set", **A, "properties": {"ProjectInformation/Nope": "x"}}, expect_error=True,
                   label="unknown standard property rejected")
        await call("se_properties", {"action": "set", **A, "properties": {"Title": None}}, expect_error=True,
                   label="standard property cannot be deleted")
        await call("se_screenshot", {**A, "overwrite": True, "save_to": os.path.join(out_dir, "title_block.png")},
                   label="screenshot (title block)")

        # ---- assembly drawing: parts list + balloons
        r = await call("se_create_drawing", {"model": asm, "views": ["front", "top", "iso"], "sheet_size": "A3"},
                       label="assembly drawing")
        adft = r["document"]["name"]
        opened.append(adft)
        B = {"document": adft}
        iso = next(v for v in r["views"] if v["orientation"] == "iso")

        def bom_ok(r):
            pl = r["parts_list"]
            qty = {row.get("File Name (no extension)"): row.get("Quantity") for row in pl["rows"]}
            expect(qty == {"pin": "2", "plate": "1"}, pl["rows"])
            expect(len(r["balloons"]) == 2, r["balloons"])
            boxes = [b["range_mm"] for b in r["balloons"]] + [pl["range_mm"]]
            for i, a in enumerate(boxes):
                for b in boxes[i + 1:]:
                    expect(not overlap(a, b), f"overlap {a} {b}")
            for b in boxes:
                expect(inside(b, [0, 0, 420, 297]), b)
            expect("warnings" not in r, r.get("warnings"))
            return f"{pl['columns']} / {pl['rows']}"

        await call("se_parts_list", {**B, "view": iso["name"]}, check=bom_ok,
                   label="parts list + balloons on the iso view")
        await call("se_drawing_info", B, check=lambda r: expect(len(r["parts_lists"]) == 1 and
                                                                r["sheets"][0]["balloons"] == 2, r),
                   label="drawing info lists it")
        await call("se_screenshot", {**B, "overwrite": True, "save_to": os.path.join(out_dir, "parts_list.png")},
                   label="screenshot (parts list)")
        await call("se_parts_list", {**B, "action": "delete"}, expect_error=True, label="delete needs an index")
        await call("se_parts_list", {**B, "action": "delete", "index": 1},
                   check=lambda r: expect(r["parts_lists"] == [], r), label="delete the parts list")

        if not keep:
            for name in opened:
                await call("se_document", {"action": "close", "document": name, "discard_changes": True}, label=f"close {name}")
            await call("se_status", {}, check=lambda r: expect([d["name"] for d in r["documents"]] == before,
                                                               r["documents"]), label="only the user's documents open")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_drawing_content_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
