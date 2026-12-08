"""Live draft test: needs Solid Edge running. Builds plate.par in a scratch folder, makes a drawing of it through
the MCP tools (auto-scaled standard views, dimensions, detail view, second sheet), checks positions and values,
exercises the error paths, exports PDF/DXF, saves the drawing in the scratch folder and closes everything it
opened. The user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_draft.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters


def inside(box, outer, tol=0.5):
    return box[0] >= outer[0] - tol and box[1] >= outer[1] - tol and box[2] <= outer[2] + tol and \
        box[3] <= outer[3] + tol


def overlap(a, b):
    return not (a[2] <= b[0] or a[0] >= b[2] or a[3] <= b[1] or a[1] >= b[3])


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

        # ---- the part
        plate = os.path.join(out_dir, "plate.par")
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 10, "shapes":
                                  [{"type": "rectangle", "name": "plate", "corner": [0, 0], "width": 120,
                                    "height": 80}] +
                                  [{"type": "circle", "center": c, "diameter": 10}
                                   for c in ([20, 20], [100, 20], [20, 60], [100, 60])]}, label="plate")
        await call("se_extrude", {"document": doc, "distance": 15, "offset": 10, "shapes":
                                  [{"type": "circle", "center": [60, 40], "diameter": 30}]}, label="boss")
        await call("se_document", {"action": "save", "document": doc, "path": plate, "overwrite": True})
        await call("se_document", {"action": "close", "document": "plate"})

        # ---- error paths that must not leave a draft behind
        await call("se_create_drawing", {"model": plate, "views": ["front", "back"]}, expect_error=True,
                   label="back view cannot be folded from front")
        await call("se_create_drawing", {"model": os.path.join(out_dir, "missing.par")}, expect_error=True,
                   label="missing model rejected")
        await call("se_status", {}, check=lambda r: expect([d["name"] for d in r["documents"]] == before,
                                                           r["documents"]), label="no leftover drafts")

        # ---- drawing
        r = await call("se_create_drawing", {"model": plate, "sheet_size": "A3"},
                       check=lambda r: expect(len(r["views"]) == 4 and r["scale"] == 1 and
                                              r["sheet"]["size"] == "A3", (r["scale"], r["sheet"])),
                       label="create drawing A3: 4 views at 1:1")
        dft = r["document"]["name"]
        A = {"document": dft}
        sheet_box = [0, 0, r["sheet"]["width_mm"], r["sheet"]["height_mm"]]
        views = {v["orientation"]: v for v in r["views"]}
        expect(set(views) == {"front", "top", "right", "iso"}, views.keys())

        def layout_ok(v_list):
            for v in v_list:
                expect(inside(v["range_mm"], sheet_box), f"{v['name']} off the sheet: {v['range_mm']}")
            for i, a in enumerate(v_list):
                for b in v_list[i + 1:]:
                    expect(not overlap(a["range_mm"], b["range_mm"]), f"{a['name']} overlaps {b['name']}")
            return f"{len(v_list)} views on the sheet, no overlaps"

        await call("se_drawing_info", A, check=lambda r: layout_ok(r["sheets"][0]["views"]), label="layout")
        front, top = views["front"]["name"], views["top"]["name"]
        aligned = abs(views["front"]["origin_mm"][0] - views["top"]["origin_mm"][0]) < 1e-6
        print(f"    projection={r['projection']} front/top aligned={aligned}")
        expect(aligned, "top view must be aligned with the front view")

        # ---- geometry + dimensions
        g = await call("se_list_view_geometry", {**A, "view": top},
                       check=lambda r: expect(sum(abs(c["diameter"] - 10) < 1e-6 for c in r["circles"]) == 4 and
                                              any(abs(c["diameter"] - 30) < 1e-6 for c in r["circles"]),
                                              r["circles"]), label="plan view: 4 holes + boss")
        hole = next(c for c in g["circles"] if abs(c["diameter"] - 10) < 1e-6)
        hole_id = hole["id"]
        left = min((l for l in g["lines"] if l["direction"] == "vertical"), key=lambda l: l["start_mm"][0])
        want = round(hole["center_mm"][0] - left["start_mm"][0], 3)
        fbox = views["front"]["range_mm"]

        def outside_front(r):
            w, h = r["added"]
            expect((w["value"], h["value"]) == (120.0, 25.0), r["added"])
            # a dimension's range includes its extension lines, so check its far edge against the geometry box
            expect(w["range_mm"][3] >= fbox[3] - 6.35 + 8, f"width dim not above the view: {w['range_mm']} {fbox}")
            expect(h["range_mm"][0] <= fbox[0] + 6.35 - 8, f"height dim not left of the view: {h['range_mm']} {fbox}")

        await call("se_dimension", {**A, "view": front, "kind": "overall"}, check=outside_front,
                   label="front overall: 120 above, 25 left of the view")
        await call("se_dimension", {**A, "view": top, "kind": "overall"},
                   check=lambda r: expect(sorted(d["value"] for d in r["added"]) == [80.0, 120.0], r["added"]),
                   label="plan overall: 120 x 80")
        await call("se_dimension", {**A, "view": top, "kind": "diameter", "element1": hole_id},
                   check=lambda r: expect(r["added"][0]["value"] == 10.0, r), label="hole diameter 10")
        await call("se_dimension", {**A, "view": top, "kind": "distance", "element1": left["id"],
                                        "element2": hole_id, "orientation": "horizontal", "offset": 22},
                   check=lambda r: expect(abs(r["added"][0]["value"] - want) < 1e-3, (want, r["added"])),
                   label=f"edge -> hole center = {want}")
        await call("se_dimension", {**A, "view": top, "kind": "diameter", "element1": left["id"]},
                   expect_error=True, label="diameter of a line rejected")
        await call("se_dimension", {**A, "view": top, "kind": "length", "element1": "line:999"},
                   expect_error=True, label="unknown element rejected")
        info = await call("se_drawing_info", A, check=lambda r: expect(len(r["sheets"][0]["dimensions"]) == 6,
                                                                       r["sheets"][0]["dimensions"]),
                          label="6 dimensions")
        await call("se_dimension", {"action": "delete", **A, "index": 6},
                   check=lambda r: expect(r["dimensions_on_sheet"] == 5, r), label="delete dimension 6")

        # ---- more views
        det = await call("se_drawing_view", {**A, "parent": top, "detail_center": hole["center_mm"],
                                                 "detail_radius": 12},
                         check=lambda r: expect(r["view"]["type"] == "igDetailView" and
                                                inside(r["view"]["range_mm"], sheet_box), r["view"]),
                         label="detail view placed on the sheet")
        await call("se_drawing_view", {**A, "parent": front, "orientation": "left"},
                   check=lambda r: expect(r["view"]["orientation"] == "left", r["view"]),
                   label="projected left view (folded to the right side for the standard)")
        await call("se_drawing_view", {"action": "delete", **A, "view": "6"},
                   check=lambda r: expect(r["views_on_sheet"] == 5, r), label="delete it")
        await call("se_drawing_view", {"action": "edit", **A, "view": front, "scale": 0.5},
                   check=lambda r: expect(r["view"]["name"] == front and r["view"]["scale"] == 0.5 and "views" not in r
                                          and next(v for v in r["also_changed"] if v["name"] == top)["scale"] == 0.5
                                          and "rescaled" in next(v for v in r["also_changed"]
                                                                 if v["name"] == top)["change"], r),
                   label="scale 1:2 on front: the edited view comes back, top is named as rescaled with it")
        await call("se_drawing_view", {"action": "edit", **A, "view": views["iso"]["name"], "position": [120, 85],
                                            "caption": "ISOMETRIC"},
                   check=lambda r: expect(r["view"]["orientation"] == "iso" and r["view"]["caption"] == "ISOMETRIC"
                                          and "also_changed" not in r, r), label="move iso view + caption")
        await call("se_drawing_view", {"action": "edit", **A, "view": front, "scale": 1.0}, label="back to 1:1")
        await call("se_drawing_view", {"action": "update", **A, "force": True},
                   check=lambda r: expect(len(r["updated"]) == 5, r), label="force update")

        await call("se_sheet", {**A, "action": "add", "name": "Iso", "size": "A4"},
                   check=lambda r: expect(r["sheet"]["size"] == "A4" and r["sheets"] == ["Sheet1", "Iso"], r),
                   label="add A4 sheet")
        await call("se_drawing_view", {**A, "orientation": "iso", "scale": 1.0},
                   check=lambda r: expect(r["sheet"] == "Iso", r), label="iso view on sheet 2 (model link reused)")
        await call("se_screenshot", {**A, "sheet": "Iso", "overwrite": True, "save_to": os.path.join(out_dir, "sheet2.png")},
                   label="screenshot sheet 2")
        shot2 = os.path.join(out_dir, "sheet2.png")
        await call("se_screenshot", {**A, "sheet": "Iso", "save_to": shot2}, expect_error=True,
                   label="screenshot onto an existing file refused without overwrite")
        await call("se_screenshot", {**A, "sheet": "Iso", "save_to": os.path.join(out_dir, "sheet2.jpg")},
                   expect_error=True, label="screenshot to a file that is not .png refused")
        await call("se_sheet", {**A, "action": "edit", "sheet": "Sheet1"},
                   check=lambda r: expect(r["sheet"]["name"] == "Sheet1" and r["active_sheet"] == "Iso", r),
                   label="editing a sheet doesn't make it the active one")
        other1 = os.path.join(out_dir, "sheet1_while_iso_active.png")
        await call("se_screenshot", {**A, "sheet": "Sheet1", "overwrite": True, "save_to": other1},
                   check=lambda r: expect(r["sheet"] == "Sheet1", r), label="screenshot of the other sheet")
        other1i = os.path.join(out_dir, "sheet1_by_index.png")
        await call("se_screenshot", {**A, "sheet": "1", "overwrite": True, "save_to": other1i},
                   label="screenshot of the other sheet by index")
        await call("se_drawing_info", A, check=lambda r: expect(r["active_sheet"] == "Iso", r["active_sheet"]),
                   label="the screenshot left the active sheet alone")
        other = (await call("se_document", {"action": "new", "kind": "part"}, label="another document"))["name"]
        await call("se_extrude", {"document": other, "distance": 5, "shapes": [
            {"type": "circle", "center": [0, 0], "radius": 10}]}, label="a disk in it")

        async def active_is(name, label):
            await call("se_status", {}, check=lambda r: expect(r["active_document"] == name, r["active_document"]),
                       label=label)
        await call("se_screenshot", A, label="screenshot of the draft while the part is active")
        await active_is(other, "the draft screenshot left the part active")
        await call("se_document", {"action": "export", **A, "path": os.path.join(out_dir, "background.pdf"),
                                   "overwrite": True},
                   check=lambda r: expect(r["pages"] == 2 and "warning" not in r, r),
                   label="PDF of the draft while the part is active: both sheets")
        await active_is(other, "the PDF export left the part active")
        await call("se_document", {"action": "activate", **A}, label="activate the draft")
        for renderer in ("model", "auto"):  # auto captures the window when Solid Edge is on screen
            await call("se_screenshot", {"document": other, "renderer": renderer},
                       label=f"screenshot of the part ({renderer}) while the draft is active")
            await active_is(A["document"], f"the draft is still the active document ({renderer})")
        await call("se_document", {"action": "close", "document": other, "discard_changes": True},
                   label="close the other document (discard)")
        await call("se_sheet", {**A, "action": "edit", "sheet": "Sheet1", "activate": True}, label="back to sheet 1")
        await call("se_screenshot", {**A, "overwrite": True, "save_to": os.path.join(out_dir, "drawing.png")},
                   label="screenshot sheet 1")

        def same(a, b):
            with open(a, "rb") as fa, open(b, "rb") as fb:
                return fa.read() == fb.read()

        ok = (same(other1, os.path.join(out_dir, "drawing.png")) and same(other1i, other1)
              and not same(other1, shot2))
        failures += not ok
        print(f"[{'ok' if ok else 'FAIL'}] a screenshot with sheet=... shows that sheet, not the active one "
              "(same picture as when it is active; differs from sheet 2)")

        # ---- output
        for ext in ("pdf", "dxf"):
            await call("se_document", {"action": "export", **A, "path": os.path.join(out_dir, f"plate.{ext}"), "overwrite": True},
                       check=lambda r, ext=ext: expect(r["bytes"] > 1000 and (ext != "pdf" or r["pages"] == 2), r),
                       label=f"export {ext}")
        import pypdfium2

        pdf = pypdfium2.PdfDocument(os.path.join(out_dir, "plate.pdf"))
        pages = len(pdf)
        pdf.close()
        failures += pages != 2
        print(f"[{'ok' if pages == 2 else 'FAIL'}] the exported PDF has a page per sheet ({pages} pages, 2 sheets)")
        await call("se_document", {"action": "save", **A, "path": os.path.join(out_dir, "plate.dft"), "overwrite": True},
                   label="save drawing")

        # ---- the model changes while the drawing is open: Solid Edge keeps calling the views up to date
        def widths(r):
            return sorted(v["model_size_mm"][0] for v in r["sheets"][0]["views"]
                          if v["orientation"] in ("front", "top") and v["type"] == "igPrincipleView")

        DFT = {"document": "plate.dft"}
        await call("se_sheet", {**DFT, "action": "edit", "sheet": "Sheet1", "activate": True})
        await call("se_drawing_info", DFT, check=lambda r: expect(widths(r) == [120, 120], widths(r)),
                   label="front and top views are 120 wide")
        await call("se_document", {"action": "open", "path": plate}, label="open the part")
        await call("se_variables", {"document": "plate.par", "action": "set", "name": "plate_width", "value": "130 mm"},
                   label="plate 130 wide")
        await call("se_document", {"action": "save", "document": "plate.par"}, label="save the part")
        await call("se_document", {"action": "close", "document": "plate.par"}, label="close the part")
        await call("se_drawing_view", {"action": "update", **DFT},
                   check=lambda r: expect(len(r["updated"]) >= 5 and len(r["changed"]) >= 2, r),
                   label="update without force refreshes the views and names the changed ones")
        await call("se_drawing_info", DFT, check=lambda r: expect(widths(r) == [130, 130], widths(r)),
                   label="front and top views are 130 wide now")
        await call("se_drawing_view", {"action": "update", **DFT},
                   check=lambda r: expect(r["changed"] == [], r["changed"]),
                   label="a second update changes nothing")
        await call("se_document", {"action": "save", **DFT}, label="save drawing again")
        if not keep:
            await call("se_document", {"action": "close", "document": "plate.dft"}, label="close drawing")
            await call("se_status", {}, check=lambda r: expect([d["name"] for d in r["documents"]] == before,
                                                               r["documents"]), label="only the user's documents open")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_draft_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
