"""Live test for drawing layout: needs Solid Edge running. Builds a stepped block, a pin and an assembly of them in a
scratch folder, then through the MCP tools: dimensions of every kind on every side of a view (each must land
outside the view on the side asked for), views added without a position (free spot, fitting scale, warnings),
moves off the sheet, balloons clear of the parts list and the title block, and the parts list's row order through
edits. Everything is closed without saving at the end; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_drawing_layout.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters

PAD = 6.35   # mm Solid Edge adds around a view's geometry in its range


def overlap(a, b, gap=0.0):
    return not (a[2] <= b[0] + gap or a[0] >= b[2] - gap or a[3] <= b[1] + gap or a[1] >= b[3] - gap)


def inside(box, outer, tol=0.5):
    return box[0] >= outer[0] - tol and box[1] >= outer[1] - tol and box[2] <= outer[2] + tol and \
        box[3] <= outer[3] + tol


async def main(stdio: bool, keep: bool, out_dir: str) -> int:
    target = (StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"]) if stdio
              else __import__("solid_edge_mcp.server", fromlist=["mcp"]).mcp)
    os.makedirs(out_dir, exist_ok=True)
    failures = 0

    async with Client(target) as client:
        async def call(name, args, expect_error=False, check=None, label="", quiet=False):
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
            if not ok or not quiet:
                shown = (texts[-1] if texts else "")[:240].replace("\n", " ")
                print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        def report(ok, label, note=""):
            nonlocal failures
            failures += not ok
            print(f"[{'ok' if ok else 'FAIL'}] {label} {note}")

        opened = []   # documents this test opened, closed by exact name at the end
        block, plate, pin, anvil, asm = (os.path.join(out_dir, f) for f in (
            "block.par", "long.par", "pin.par", "anvil.par", "layout.asm"))
        try:
            # ---- parts: block 100 x 60 x 20 with a 40 x 30 x 15 step on top and two d10 holes; a d10 pin
            doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
            opened.append(doc)
            await call("se_extrude", {"document": doc, "distance": 20, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 100, "height": 60}]}, label="block")
            await call("se_extrude", {"document": doc, "plane": "face:+z", "distance": 15, "shapes": [
                {"type": "rectangle", "corner": [20, 15], "width": 40, "height": 30}]}, label="step")
            await call("se_document", {"action": "save", "document": doc, "path": block, "overwrite": True})
            opened[-1] = "block.par"

            # ---- F07: dimensions land outside the view on the side asked for
            r = await call("se_create_drawing", {"model": block, "views": ["front", "top"], "sheet_size": "A3"},
                           label="drawing: front and top")
            dft = r["document"]["name"]
            opened.append(dft)
            A = {"document": dft}
            views = {v["orientation"]: v for v in r["views"]}

            def placed(dim, box, side, off):
                """The dimension's far edge is `off` (+ its text, at most 10 mm) outside the geometry box."""
                g = [box[0] + PAD, box[1] + PAD, box[2] - PAD, box[3] - PAD]
                b = dim["range_mm"]
                edge, want, out = {"above": (b[3], g[3] + off, 1), "below": (b[1], g[1] - off, -1),
                                   "left": (b[0], g[0] - off, -1), "right": (b[2], g[2] + off, 1)}[side]
                expect(-0.1 <= (edge - want) * out <= 10,
                       f"dimension {dim['value']} not {off} mm {side} of the view: box {b}, geometry {g}")

            async def dim(view, label, sides, n=1, off=12, **args):
                """Add the dimension(s) once per side; sides: {side asked: [side expected per dimension]}."""
                for side, wants in sides.items():
                    def check(r, wants=wants):
                        expect(len(r["added"]) == n, r["added"])
                        for dm, want in zip(r["added"], wants):
                            placed(dm, views[view]["range_mm"], want, off)
                        return f"{[d['value'] for d in r['added']]} {wants}"
                    a = {**A, "view": views[view]["name"], "offset": off, **args}
                    if side:
                        a["side"] = side
                    r = await call("se_dimension", a, check=check, label=f"{view}: {label}, side {side}")
                    for _ in (r or {}).get("added", []):   # keep the sheet clear for the next one
                        await call("se_dimension", {"action": "delete", **A, "index": r["dimensions_on_sheet"]},
                                   quiet=True)
                        r["dimensions_on_sheet"] -= 1

            lines = {}
            for name in ("front", "top"):
                g = await call("se_list_view_geometry", {**A, "view": views[name]["name"], "kind": "line"},
                               quiet=True)
                lines[name] = g["lines"]
                await dim(name, "overall", {None: ["above", "left"], "above": ["above", "left"],
                                            "below": ["below", "left"], "left": ["above", "left"],
                                            "right": ["above", "right"]}, n=2, kind="overall")

            def pick(view, direction, key, last=False):
                ls = sorted((l for l in lines[view] if l["direction"] == direction), key=key)
                return ls[-1 if last else 0]["id"]

            x, y = (lambda l: l["start_mm"][0]), (lambda l: l["start_mm"][1])
            for name in ("front", "top"):
                bottom, top_ = pick(name, "horizontal", y), pick(name, "horizontal", y, True)
                left, right = pick(name, "vertical", x), pick(name, "vertical", x, True)
                for e1, e2, tag in ((bottom, top_, "bottom -> top"), (top_, bottom, "top -> bottom")):
                    await dim(name, f"vertical distance {tag}", {None: ["left"], "left": ["left"],
                                                                 "right": ["right"], "above": ["left"]},
                              kind="distance", element1=e1, element2=e2)
                for e1, e2, tag in ((left, right, "left -> right"), (right, left, "right -> left")):
                    await dim(name, f"horizontal distance {tag}", {None: ["above"], "above": ["above"],
                                                                   "below": ["below"], "right": ["above"]},
                              kind="distance", element1=e1, element2=e2)
                # a line's own length: on the side asked for, else on the side of the view it is nearest to
                for l in lines[name]:
                    hor = l["direction"] == "horizontal"
                    box = views[name]["range_mm"]
                    c = l["start_mm"][1 if hor else 0]
                    lo, hi = (box[1], box[3]) if hor else (box[0], box[2])
                    near = (("below" if c - lo < hi - c - 1e-6 else "above") if hor else
                            ("right" if hi - c < c - lo - 1e-6 else "left"))
                    sides = ({None: [near], "above": ["above"], "below": ["below"], "left": [near]} if hor else
                             {None: [near], "left": ["left"], "right": ["right"], "below": [near]})
                    await dim(name, f"length of {l['id']} ({l['direction']})", sides, off=20, kind="length",
                              element1=l["id"])
            await call("se_drawing_info", A, check=lambda r: expect(not r["sheets"][0]["dimensions"],
                                                                    r["sheets"][0]["dimensions"]),
                       label="every test dimension deleted again")

            # ---- F13: a base view added without a position goes into free space, or the result says there is none
            async def view_boxes(sheet=0):
                info = await call("se_drawing_info", A, quiet=True)
                return {v["name"]: v["range_mm"] for v in info["sheets"][sheet]["views"]}

            def geometry_on_sheet(b, size, border=10.0):
                return inside([b[0] + PAD, b[1] + PAD, b[2] - PAD, b[3] - PAD],
                              [border, border, size[0] - border, size[1] - border], tol=0.01)

            A3, A4 = (420.0, 297.0), (297.0, 210.0)
            title_a3 = [267.1, 0.0, 420.0, 60.8]   # the template's title block on an A3 sheet
            added, warned = [], None
            for n in range(1, 11):
                r = await call("se_drawing_view", {**A, "orientation": "iso"}, quiet=True)
                if not r:
                    break
                if r.get("warnings"):
                    warned = r["warnings"]
                    break
                others = {k: b for k, b in (await view_boxes()).items() if k != r["view"]["name"]}
                b = r["view"]["range_mm"]
                hits = [k for k, o in others.items() if overlap(b, o)]
                report(not hits and geometry_on_sheet(b, A3) and not overlap(b, title_a3),
                       f"iso view {n} without a position is in free space",
                       f"{b}" + (f" overlaps {hits}" if hits else ""))
                added.append(r["view"]["name"])
            report(len(added) >= 1 and warned is not None and "no free space" in warned[0],
                   f"after {len(added)} iso views the sheet is full and the result says so", f"{warned}")
            fb = views["front"]["range_mm"]
            await call("se_drawing_view", {**A, "orientation": "iso",
                                           "position": [(fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2]},
                       check=lambda r: expect(any("overlaps" in w and views["front"]["name"] in w
                                                  for w in r.get("warnings", [])), r.get("warnings")),
                       label="a view put over the front view by position: warned")

            # ---- F14: the first view of a sheet gets a scale that fits; views off the sheet are reported
            doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
            opened.append(doc)
            await call("se_extrude", {"document": doc, "distance": 20, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 400, "height": 150}]}, label="long plate")
            await call("se_document", {"action": "save", "document": doc, "path": plate, "overwrite": True})
            opened[-1] = "long.par"
            await call("se_sheet", {**A, "action": "add", "name": "Small", "size": "A4"}, label="an empty A4 sheet")

            def fitted(r):
                v = r["view"]
                expect(v["scale"] == 0.5, f"scale {v['scale']}")
                expect(geometry_on_sheet(v["range_mm"], A4), v["range_mm"])
                expect(any("1:2" in w for w in r.get("warnings", [])), r.get("warnings"))
                return f"scale {v['scale']}, {v['range_mm']}"

            r = await call("se_drawing_view", {**A, "sheet": "Small", "orientation": "top", "model": plate},
                           check=fitted, label="400 mm plate on A4 without a scale: 1:2, on the sheet, and says so")
            small = r["view"]["name"]
            await call("se_drawing_view", {"action": "edit", **A, "sheet": "Small", "view": small,
                                           "position": [-50, 100]},
                       check=lambda r: expect(any("off the" in w and small in w for w in r.get("warnings", [])), r),
                       label="moving the view off the sheet: warned")
            await call("se_drawing_view", {"action": "edit", **A, "sheet": "Small", "view": small,
                                           "position": [120, 130]},
                       check=lambda r: expect(not r.get("warnings"), r.get("warnings")),
                       label="moving it back: no warning")
            await call("se_drawing_view", {"action": "edit", **A, "sheet": "Small", "view": small, "scale": 1},
                       check=lambda r: expect(any("off the" in w for w in r.get("warnings", [])), r),
                       label="scale 1:1 by edit: runs off the sheet, warned")
            await call("se_sheet", {**A, "action": "add", "name": "Forced", "size": "A4"}, label="another A4 sheet")
            await call("se_drawing_view", {**A, "sheet": "Forced", "orientation": "top", "model": plate, "scale": 1},
                       check=lambda r: expect(r["view"]["scale"] == 1 and
                                              any("runs off the sheet" in w for w in r.get("warnings", [])), r),
                       label="the same view with scale 1 given: kept, and warned that it runs off the sheet")

            # ---- assembly: pin (placed first), block, anvil: the order of placement is not the alphabetical one
            for path, shape, dist in ((pin, {"type": "circle", "center": [0, 0], "diameter": 10}, 40),
                                      (anvil, {"type": "rectangle", "corner": [0, 0], "width": 20, "height": 20}, 20)):
                doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
                opened.append(doc)
                await call("se_extrude", {"document": doc, "distance": dist, "shapes": [shape]}, quiet=True)
                await call("se_document", {"action": "save", "document": doc, "path": path, "overwrite": True},
                           label=f"save {os.path.basename(path)}")
                opened[-1] = os.path.basename(path)
            adoc = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
            opened.append(adoc)
            for path, pos in ((pin, [10, 10, 20]), (block, [0, 0, 0]), (pin, [90, 50, 20]), (anvil, [70, 5, 20]),
                              (anvil, [5, 35, 20])):
                await call("se_occurrences", {"action": "place", "document": adoc, "path": path, "position": pos},
                           quiet=True)
            await call("se_document", {"action": "save", "document": adoc, "path": asm, "overwrite": True},
                       label="save the assembly")
            opened[-1] = "layout.asm"
            r = await call("se_create_drawing", {"model": asm, "views": ["front", "top", "iso"], "sheet_size": "A3"},
                           label="assembly drawing")
            adft = r["document"]["name"]
            opened.append(adft)
            B = {"document": adft}
            aviews = {v["orientation"]: v for v in r["views"]}
            border_a3 = [10.0, 10.0, 410.0, 287.0]
            blocks_a3 = {"title block": title_a3, "revision block": [283.0, 274.3, 420.0, 297.0]}
            ORDER = ["pin", "block", "anvil"]
            NAME = "File Name (no extension)"

            def rows_are(pl, numbers):
                got = [(row.get("Item Number"), row.get(NAME)) for row in pl["rows"]]
                expect(got == list(zip(numbers, ORDER)), f"rows {got}, want {list(zip(numbers, ORDER))}")

            def balloons_clear(r, view, pl_box, n):
                """F15: every balloon is inside the border and clear of the tables, blocks, views and the others."""
                expect(len(r["balloons"]) == n, r["balloons"])
                expect("warnings" not in r, r.get("warnings"))
                things = {"parts list": pl_box, **blocks_a3,
                          **{f"{k} view": v["range_mm"] for k, v in aviews.items()}}
                boxes = [b["range_mm"] for b in r["balloons"]]
                for i, b in enumerate(boxes):
                    expect(b[2] - b[0] < 16 and b[3] - b[1] < 16, f"balloon box {b} is more than the balloon")
                    expect(inside(b, border_a3, tol=0), f"balloon {b} crosses the border")
                    for what, o in things.items():
                        expect(not overlap(b, o), f"balloon {b} over the {what} {o}")
                    for o in boxes[i + 1:]:
                        expect(not overlap(b, o), f"balloons {b} and {o} overlap")
                return f"{n} balloons clear"

            def added(r):
                pl = r["parts_list"]
                rows_are(pl, ["1", "2", "3"])
                qty = {row.get(NAME): row.get("Quantity") for row in pl["rows"]}
                expect(qty == {"pin": "2", "block": "1", "anvil": "2"}, qty)
                expect(sorted(b["text"] for b in r["balloons"]) == ["1", "2", "3"], r["balloons"])
                return balloons_clear(r, "iso", pl["range_mm"], 3) + f", rows {[row.get(NAME) for row in pl['rows']]}"

            r = await call("se_parts_list", {**B, "view": aviews["iso"]["name"]}, check=added,
                           label="parts list on the iso view: rows in assembly order, balloons clear of everything")
            pl_box = r["parts_list"]["range_mm"] if r else [0, 0, 0, 0]
            # ---- F16: an edit keeps the rows where they are
            await call("se_parts_list", {**B, "action": "edit", "columns": ["Item Number", NAME, "Quantity"],
                                         "item_start": 10, "item_increment": 10},
                       check=lambda r: rows_are(r["parts_list"], ["10", "20", "30"]),
                       label="edit columns and numbering: same row order, items 10, 20, 30")
            await call("se_parts_list", {**B, "action": "edit", "columns": ["Item Number", NAME, "Author", "Quantity"]},
                       check=lambda r: rows_are(r["parts_list"], ["10", "20", "30"]),
                       label="edit the columns again: unchanged rows")
            await call("se_parts_list", {**B, "action": "balloons", "view": aviews["top"]["name"]},
                       check=lambda r: (rows_are(r["parts_list"], ["10", "20", "30"]),
                                        balloons_clear(r, "top", r["parts_list"]["range_mm"], 3))[1],
                       label="balloons on the top view: clear of everything, list unchanged")
            await call("se_parts_list", {**B, "action": "delete", "index": 1}, quiet=True)
            await call("se_parts_list", {**B, "view": aviews["iso"]["name"], "balloons": False},
                       check=lambda r: rows_are(r["parts_list"], ["1", "2", "3"]),
                       label="a new parts list after deleting the first: the same order")
            await call("se_screenshot", {**B, "overwrite": True, "save_to": os.path.join(out_dir, "balloons.png")},
                       label="screenshot (balloons)")

            # ---- F15: no room for balloons is reported
            r = await call("se_create_drawing", {"model": asm, "views": ["iso"], "sheet_size": "A4", "scale": 5},
                           check=lambda r: expect(r.get("warnings"), "a view larger than the sheet: no warning"),
                           label="iso view at 5:1 on A4: larger than the sheet, warned")
            cdft = r["document"]["name"]
            opened.append(cdft)
            await call("se_drawing_view", {"action": "edit", "document": cdft, "view": r["views"][0]["name"],
                                           "position": [148.5, 105]},
                       check=lambda r: expect(r.get("warnings"), "a view moved over the whole sheet: no warning"),
                       label="the view moved to the sheet centre covers the whole sheet, warned")
            await call("se_parts_list", {"document": cdft, "view": r["views"][0]["name"]},
                       check=lambda r: expect(any("balloon" in w and "no free place" in w
                                                  for w in r.get("warnings", [])), r.get("warnings")),
                       label="balloons around a view that fills the sheet: warned")
        finally:
            if not keep:
                for name in reversed(opened):
                    await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                               label=f"close {name}")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_drawing_layout_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
