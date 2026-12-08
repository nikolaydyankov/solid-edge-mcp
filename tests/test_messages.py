"""Live test for messages, conventions and response sizes: needs Solid Edge running. In scratch documents, through
the MCP tools: the selection with no document open, se_inspect by document name and the step an inspect path fails
at, se_run_python results as JSON and its errors as tool errors, the hint for a face selector after a rotation,
"kind" in the message of a kind tool, rolling forward, the mirror plane of se_mirror, the edge_radius filter of
se_edges, the sign of an align offset, which end a 3D dimension moves by default, materials listed closest first
with a limit, one enum value described without its whole enum, a view edit that returns the edited view and the
views that followed, and a second parts list on a view. Everything is closed without saving at the end; the
user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_messages.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import math
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters


def close(a, b, tol):
    return len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b))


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
        P = {n: os.path.join(out_dir, n) for n in ("base.par", "block.par", "pair.asm")}
        try:
            # ---- F19: the selection with no document open
            st = await call("se_status", {}, label="status")
            if st and not st["documents"]:
                await call("se_status", {"selection": True},
                           check=lambda r: expect(r["selection"]["count"] == 0 and r["selection"]["items"] == [] and
                                                  "no document" in r["selection"]["note"], r["selection"]),
                           label="selection with no document open: empty, and says why")
            else:
                print("[skip] selection with no document open (documents are open)")

            # ---- F27: one enum value, materials (no document needed)
            await call("se_api", {"action": "describe", "name": "igSymmetric"},
                       check=lambda r: expect(r["value"] == 3 and r["values_in_enum"] > 200 and
                                              len(r["siblings"]) <= 41 and "igSymmetric" in r["siblings"].values() and
                                              r["enum"] in r["note"] and len(json.dumps(r)) < 2500, r)
                       or f"{len(r['siblings'])} of {r['values_in_enum']} values, {len(json.dumps(r))} chars",
                       label="describe one value of a 257-value enum: its neighbours only")
            await call("se_api", {"action": "describe", "name": "igByDrawingView"},
                       check=lambda r: expect(len(r["siblings"]) == r["values_in_enum"] and "note" not in r, r),
                       label="describe a value of a small enum: every value")

            def steel(limit):
                def chk(r):
                    names = [m["material"] for m in r["materials"]]
                    expect(names[0] == "Steel", names[:3])
                    expect(len(names) == min(limit, r["matches"]) and r["truncated"] == (r["matches"] > limit),
                           (len(names), r["matches"], r["truncated"]))
                    expect(not r["truncated"] or str(r["matches"]) in r["note"], r.get("note"))
                    rest = [n.lower() for n in names[1:]]
                    starts = [n.startswith("steel") for n in rest]
                    expect(starts == sorted(starts, reverse=True), "names starting with the text come first")
                    return f"{len(names)} of {r['matches']}: {names[:3]}"
                return chk

            await call("se_physical_properties", {"list_materials": "Steel"}, check=steel(100),
                       label='materials "Steel": the exact name first, cut at 100 with a note')
            await call("se_physical_properties", {"list_materials": "steel", "limit": 5}, check=steel(5),
                       label="limit 5")
            await call("se_physical_properties", {"list_materials": "Steel", "limit": 1000},
                       check=lambda r: expect(not r["truncated"] and len(r["materials"]) == r["matches"] and
                                              "note" not in r, r) or f"{r['matches']} materials",
                       label="limit 1000: all of them, no note")

            # ---- an ordered part: inspect, run_python, kind message, roll forward, mirror
            doc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part (base)"))["name"]
            opened.append(doc)
            D = {"document": doc}
            await call("se_extrude", {**D, "distance": 10, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}]}, label="plate 120 x 80 x 10")
            cut = await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "through_all": True,
                                            "shapes": [{"type": "circle", "center": [20, 20], "radius": 5}]},
                             label="hole at (20, 20)")
            vol = 120 * 80 * 10 - math.pi * 25 * 10

            await call("se_inspect", {"path": f'Documents.Item("{doc}").Models.Item(1).Body.Volume'},
                       check=lambda r: expect(abs(r["value"] * 1e9 - vol) < 1e-3, r),
                       label="inspect: a document by name")
            await call("se_inspect", {"path": f'Documents.Item("{doc}").Models.Item(9).Body.Volume'},
                       expect_error=True,
                       check=lambda t: expect("Models.Item(9) failed" in t and "1 item" in t and
                                              f"Documents.Item('{doc}').Models" in t, t),
                       label="inspect: the error names the step that failed and what was reached")
            await call("se_inspect", {"path": 'Documents.Item("no such document").Name'}, expect_error=True,
                       check=lambda t: expect("No open document matches" in t and doc in t, t),
                       label="inspect: an unknown document name lists the open documents")

            code = (f"d = next(x for x in app.Documents if x.Name == {doc!r})\n"
                    "result = {'features': [f.Name for f in d.DesignEdgebarFeatures], 'box': d.Models.Item(1).Body."
                    "GetRange(), 'n': {'models': d.Models.Count}}\nprint('hello')")
            await call("se_run_python", {"code": code},
                       check=lambda r: expect(isinstance(r["result"], dict) and isinstance(r["result"]["features"], list)
                                              and r["result"]["n"] == {"models": 1} and
                                              close(r["result"]["box"][1], [0.12, 0.08, 0.01], 1e-9) and
                                              r["stdout"].strip() == "hello", r),
                       label="run_python: a dict result comes back as JSON, not as a repr string")
            await call("se_run_python", {"code": "print('before')\nx = 1\ny = x / 0\n"}, expect_error=True,
                       check=lambda t: expect("ZeroDivisionError" in t and "line 3" in t and "before" in t and
                                              "solid_edge_mcp" not in t and "doc_ops" not in t, t),
                       label="run_python: an exception is a tool error with the script's own traceback")
            await call("se_run_python", {"code": "result = ("}, expect_error=True,
                       check=lambda t: expect("SyntaxError" in t, t), label="run_python: a syntax error is a tool error")

            await call("se_sketch_feature", {**D, "kind": "sweep", "sections": [
                {"plane": "top", "shapes": [{"type": "circle", "center": [0, 0], "radius": 2}]}]}, expect_error=True,
                check=lambda t: expect("kind 'sweep' needs path" in t and "action" not in t, t),
                label='a missing argument of a kind tool: "kind", not "action"')

            mir = await call("se_mirror", {**D, "features": [cut["feature"]], "plane": "right", "offset": 60},
                             check=lambda r: expect("right" in r["mirror_plane"] and "60" in r["mirror_plane"], r),
                             label="mirror about x = 60: the mirror plane is named")
            await call("se_mirror", {**D, "features": [cut["feature"]], "plane": "front", "offset": -40},
                       check=lambda r: expect("front" in r["mirror_plane"] and
                                              abs(r["body"]["volume_mm3"] - (vol - 2 * math.pi * 250)) < 1e-3, r),
                       label="mirror about y = 40 (front, offset -40: the front plane's normal is -Y)")
            names = [f["name"] for f in (await call("se_features", D, label="features"))["features"]]
            first = names[0]
            await call("se_features", {**D, "action": "rollback", "name": first},
                       check=lambda r: expect(len(r["rolled_back"]) == len(names) - 1 and r["rolled_forward"] == [] and
                                              "inserted after" in r["note"], r),
                       label="roll back to the first feature")
            await call("se_features", {**D, "action": "rollback"},
                       check=lambda r: expect(r["rolled_back"] == [] and r["rolled_forward"] == names[1:] and
                                              f"rolled forward over {len(names) - 1}" in r["note"], r),
                       label="roll forward: the features rolled forward are named")
            await call("se_features", {**D, "action": "rollback"},
                       check=lambda r: expect(r["rolled_forward"] == [] and "already at its end" in r["note"], r),
                       label="roll forward again: already at the end")
            await call("se_document", {"action": "save", **D, "path": P["base.par"], "overwrite": True},
                       label="save base.par")
            opened[-1] = "base.par"
            assert mir is not None

            # ---- F26: a radius filter picks both end rims of a shaft
            doc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part (shaft)"))["name"]
            opened.append(doc)
            S = {"document": doc}
            await call("se_extrude", {**S, "distance": 50, "shapes": [
                {"type": "circle", "center": [0, 0], "radius": 10}]}, label="shaft r 10 x 50")
            await call("se_extrude", {**S, "plane": "face:+z", "distance": 20, "shapes": [
                {"type": "circle", "center": [0, 0], "radius": 6}]}, label="journal r 6 x 20")
            await call("se_edges", {**S, "edge_radius": 10},
                       check=lambda r: expect(r["count"] == 2 and all(e["radius_mm"] == 10 for e in r["edges"]), r),
                       label="edges with radius 10: the two rims of the shaft")
            ring = 2 * math.pi * 0.5   # a 1 x 1 chamfer on a rim of radius R removes ring * (R - 1/3)
            await call("se_edges", {**S, "action": "chamfer", "setback": 1, "edge_radius": 10},
                       check=lambda r: expect(len(r["edges"]) == 2 and abs(
                           r["body"]["volume_mm3"] - (math.pi * (100 * 50 + 36 * 20) - 2 * ring * (10 - 1 / 3)))
                           < 1e-2, r),
                       label="chamfer by edge_radius alone: both rims in one feature")
            await call("se_edges", {**S, "action": "round", "radius": 1, "edge_radius": 7}, expect_error=True,
                       check=lambda t: expect("No edges matched" in t, t), label="no edge of radius 7")

            # ---- a synchronous part: the default end of set_dimension, a face selector after a rotation
            doc = (await call("se_document", {"action": "new", "kind": "part", "mode": "synchronous"},
                              label="new synchronous part"))["name"]
            opened.append(doc)
            Y = {"document": doc}
            await call("se_extrude", {**Y, "distance": 20, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 100, "height": 60, "name": "plate"}]},
                label="block 100 x 60 x 20")
            await call("se_sync_edit", {**Y, "action": "set_dimension", "name": "plate_width", "value": 110},
                       check=lambda r: expect(close(r["body"]["range_min_mm"], [0, 0, 0], 1e-6) and
                                              close(r["body"]["range_max_mm"], [110, 60, 20], 1e-6), r["body"]),
                       label="set_dimension without move: the measured-to end moves (the origin side stays)")
            await call("se_sync_edit", {**Y, "action": "set_dimension", "name": "plate_width", "value": 120,
                                        "move": "origin"},
                       check=lambda r: expect(close(r["body"]["range_min_mm"], [-10, 0, 0], 1e-6) and
                                              close(r["body"]["range_max_mm"], [110, 60, 20], 1e-6), r["body"]),
                       label='move "origin": the origin end moves')
            await call("se_sync_edit", {**Y, "action": "set_dimension", "name": "plate_width", "value": 110},
                       check=lambda r: expect(close(r["body"]["range_min_mm"], [-10, 0, 0], 1e-6) and
                                              close(r["body"]["range_max_mm"], [100, 60, 20], 1e-6), r["body"]),
                       label="without move again: the measured-to end, whatever the last call used")
            await call("se_sync_edit", {**Y, "action": "rotate", "faces": ["face:+x"], "angle_deg": 10,
                                        "axis": [[100, 0, 0], [100, 60, 0]]}, label="tilt the +x face by 10 degrees")

            def tilted(t):
                expect("face:<id>" in t and "se_list_faces" in t and "leaning +x" in t, t)
                return t.split("leaning +x: ")[1][:40]

            await call("se_sync_edit", {**Y, "action": "move", "faces": ["face:+x"], "distance": 5},
                       expect_error=True, check=tilted,
                       label="face:+x after the rotation: says to use an id and names the tilted face")

            # ---- F26: the sign of an align offset
            doc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part (block)"))["name"]
            opened.append(doc)
            await call("se_extrude", {"document": doc, "distance": 20, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 40, "height": 40}]}, label="block 40 x 40 x 20")
            await call("se_document", {"action": "save", "document": doc, "path": P["block.par"], "overwrite": True},
                       label="save block.par")
            opened[-1] = "block.par"
            asm = (await call("se_document", {"action": "new", "kind": "assembly"}, label="new assembly"))["name"]
            opened.append(asm)
            A = {"document": asm}
            await call("se_occurrences", {"action": "place", **A, "path": P["base.par"]}, label="place base")
            await call("se_occurrences", {"action": "place", **A, "path": P["block.par"], "position": [200, 0, 50]},
                       label="place block")

            async def top_face(occ):
                r = await call("se_list_faces", {**A, "occurrence": occ, "normal": [0, 0, 1]}, label=f"{occ} top")
                return r["faces"][0]

            base_top = await top_face("base.par:1")
            for offset, z in ((0, 10), (20, 30), (-5, 5)):
                if offset:
                    await call("se_relations", {"action": "delete", **A, "index": 2}, label="delete the align")
                await call("se_relations", {"action": "add", **A, "kind": "align", "occurrence1": "base.par:1",
                                            "element1": {"face": base_top["id"]}, "occurrence2": "block.par:1",
                                            "element2": {"face": (await top_face("block.par:1"))["id"]},
                                            "offset": offset}, label=f"align the tops, offset {offset}")
                f = await top_face("block.par:1")
                ok = abs(f["plane_offset_mm"] - z) < 1e-6
                failures += not ok
                print(f"[{'ok' if ok else 'FAIL'}] align offset {offset}: the block's top is at z = "
                      f"{f['plane_offset_mm']} (base top at 10; + is along the base face's outward normal)")
            await call("se_document", {"action": "save", **A, "path": P["pair.asm"], "overwrite": True},
                       label="save pair.asm")
            opened[-1] = "pair.asm"

            # ---- F27 / F26: a view edit returns the edited view and names the views that followed
            r = await call("se_create_drawing", {"model": P["base.par"], "views": ["front", "top"],
                                                 "sheet_size": "A2", "scale": 1}, label="drawing of the base")
            dft = r["document"]["name"]
            opened.append(dft)
            G = {"document": dft}
            views = {v["orientation"]: v for v in r["views"]}
            front, top = views["front"], views["top"]
            x0, y0, x1, y1 = top["range_mm"]
            sec = (await call("se_drawing_view", {**G, "parent": top["name"],
                                                  "section_line": [[x0, (y0 + y1) / 2], [x1, (y0 + y1) / 2]]},
                              label="section A-A of the top view"))["view"]
            await call("se_drawing_view", {"action": "edit", **G, "view": sec["name"], "caption": "CUT"},
                       check=lambda r: expect(r["view"]["name"] == sec["name"] and r["view"]["caption"] == "CUT" and
                                              "views" not in r and "also_changed" not in r, r)
                       or f"{len(json.dumps(r))} chars",
                       label="caption edit: only the edited view comes back")
            sx, sy = sec["origin_mm"]

            def dragged(r):
                expect(abs(r["view"]["origin_mm"][0] - (sx + 30)) < 1e-3, r["view"]["origin_mm"])
                moved = {v["name"]: v for v in r["also_changed"]}
                expect(set(moved) == {top["name"], front["name"]}, sorted(moved))
                expect(all(v["change"] == "moved" for v in moved.values()), moved)
                expect(abs(moved[top["name"]]["origin_mm"][0] - (top["origin_mm"][0] + 30)) < 1e-3 and
                       abs(moved[front["name"]]["origin_mm"][0] - (front["origin_mm"][0] + 30)) < 1e-3, moved)
                return f"also moved: {sorted(moved)}"

            await call("se_drawing_view", {"action": "edit", **G, "view": sec["name"], "position": [sx + 30, sy]},
                       check=dragged, label="moving the section sideways: its parent and the front view are named")
            await call("se_drawing_view", {"action": "edit", **G, "view": front["name"], "scale": 0.5},
                       check=lambda r: expect(r["view"]["scale"] == 0.5 and
                                              {v["name"] for v in r["also_changed"]} >= {top["name"]} and
                                              all("rescaled" in v["change"] for v in r["also_changed"]
                                                  if v["name"] == top["name"]), r),
                       label="rescaling the front view: the top view is named as rescaled")

            # ---- F21: a second parts list on the same view
            r = await call("se_create_drawing", {"model": P["pair.asm"], "views": ["iso"], "sheet_size": "A3"},
                           label="drawing of the assembly")
            adft = r["document"]["name"]
            opened.append(adft)
            B = {"document": adft, "view": r["views"][0]["name"]}
            await call("se_parts_list", B, check=lambda r: expect(len(r["balloons"]) == 2 and "note" not in r, r),
                       label="parts list with 2 balloons")
            await call("se_parts_list", {**B, "position": [200, 250], "item_start": 10, "item_increment": 10},
                       check=lambda r: expect(r["balloons"] == [] and "no new balloons" in r["note"] and
                                              "2 item balloon" in r["note"] and
                                              [x["Item Number"] for x in r["parts_list"]["rows"]] == ["10", "20"], r)
                       or r["note"],
                       label="a second parts list on the view: no new balloons, and the note says what happened")
            await call("se_drawing_info", B,
                       check=lambda r: expect(r["sheets"][0]["balloons"] == 2, r["sheets"][0]),
                       label="still 2 balloons on the sheet")
            # item balloons only, and only members that are safe to read on them
            texts = (f"d = next(x for x in app.Documents if x.Name == {adft!r})\n"
                     "bs = [d.ActiveSheet.Balloons.Item(i) for i in range(1, d.ActiveSheet.Balloons.Count + 1)]\n"
                     "result = sorted(b.BalloonDisplayedText for b in bs if not b.Callout and b.BalloonType == 1)")
            await call("se_run_python", {"code": texts},
                       check=lambda r: expect(r["result"] == ["10", "20"], r["result"]),
                       label="the balloons show the second list's item numbers, as the note says")
        finally:
            if not keep:
                for name in reversed(opened):
                    await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                               label=f"close {name}")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_messages_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(1 if asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)) else 0)
