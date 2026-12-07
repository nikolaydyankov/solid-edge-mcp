"""Live test for read-outs that have to agree: needs Solid Edge running. Builds a spring, a loft and a plate with
holes in a scratch folder and a drawing of the plate, then through the MCP tools: exact bounding boxes of bodies
with spline faces, the same field names for the same thing in every tool, feature info of holes and patterns
(kind, sizes, only names se_variables knows, only the edits that apply), the working sheets of a draft, balloons
counted apart from callouts and hole-table tags, and a section view's size and direction (without its caption,
the same after an update). Everything is closed without saving at the end; the user's own documents are not
touched.

    .venv\\Scripts\\python tests\\test_readouts.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters

PRINCIPAL = {"front": [0, -1, 0], "back": [0, 1, 0], "top": [0, 0, 1], "bottom": [0, 0, -1], "right": [1, 0, 0],
             "left": [-1, 0, 0]}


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
        plate = os.path.join(out_dir, "holes.par")
        try:
            # ---- F17: the box of a body with spline faces is exact
            doc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part (spring)"))["name"]
            opened.append(doc)
            S = {"document": doc}

            def spring_box(b):
                expect(close(b["range_min_mm"], [-9.5, -9.5, 0.5], 1e-3) and
                       close(b["range_max_mm"], [9.5, 9.5, 33.5], 1e-3), (b["range_min_mm"], b["range_max_mm"]))
                expect(abs(b["volume_m3"] * 1e9 - b["volume_mm3"]) < 1e-3, b)
                return f"{b['range_min_mm']} .. {b['range_max_mm']}"

            await call("se_sketch_feature", {**S, "kind": "helix", "axis": [[0, 0], [0, 10]], "turns": 5, "height": 30,
                                             "sections": [{"plane": "front", "shapes": [
                                                 {"type": "circle", "center": [8, 2], "radius": 1.5}]}]},
                       check=lambda r: spring_box(r["body"]), label="helix: box 19 x 19 x 33, not wider in y")

            def spring_geometry(r):
                m = r["models"][0]
                spring_box(m)
                expect(close(m["size_mm"], [19, 19, 33], 1e-3), m["size_mm"])
                expect(close([v * 1000 for v in m["range_min_m"]], m["range_min_mm"], 1e-6) and
                       close([v * 1000 for v in m["size_m"]], m["size_mm"], 1e-6), m)
                return f"size {m['size_mm']}"

            await call("se_part_geometry", S, check=spring_geometry,
                       label="part geometry: the same box, in mm and in m, volume in m3 and mm3")
            doc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part (loft)"))["name"]
            opened.append(doc)
            await call("se_sketch_feature", {"document": doc, "kind": "loft", "sections": [
                {"plane": "top", "shapes": [{"type": "rectangle", "center": [0, 0], "width": 40, "height": 40}]},
                {"plane": "top", "offset": 37, "shapes": [{"type": "circle", "center": [0, 0], "radius": 10}]}]},
                check=lambda r: expect(abs(r["body"]["range_max_mm"][2] - 37) < 1e-3 and
                                       close(r["body"]["range_min_mm"], [-20, -20, 0], 1e-3), r["body"]),
                label="loft 37 high: z max 37.000")

            # ---- the plate: counterbore, blind, tapped and countersunk holes, two patterns
            doc = (await call("se_document", {"action": "new", "kind": "part"}, label="new part (plate)"))["name"]
            opened.append(doc)
            D = {"document": doc}
            await call("se_extrude", {**D, "distance": 10, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}]}, label="plate 120 x 80 x 10")
            top = {**D, "plane": "top", "offset": 10}
            cb = await call("se_hole", {**top, "positions": [[15, 15]], "diameter": 6.6, "kind": "counterbore",
                                        "counterbore_diameter": 11, "counterbore_depth": 4.4}, label="counterbore")
            blind = await call("se_hole", {**top, "positions": [[105, 15]], "diameter": 8, "depth": 6,
                                           "drill_point_angle": 118}, label="blind hole")
            tap = await call("se_hole", {**top, "positions": [[60, 15]], "thread": "M8"}, label="M8")
            csk = await call("se_hole", {**top, "positions": [[105, 65]], "diameter": 6.6, "kind": "countersink",
                                         "countersink_diameter": 13, "countersink_angle": 90}, label="countersink")
            rect = await call("se_pattern", {**D, "features": [cb["feature"]], "count_u": 3, "count_v": 2,
                                             "spacing_u": 30, "spacing_v": 25}, label="rectangular pattern")
            small = await call("se_hole", {**top, "positions": [[60, 70]], "diameter": 3}, label="d3 hole")
            circ = await call("se_pattern", {**D, "features": [small["feature"]], "kind": "circular", "count": 3,
                                             "angle_deg": 90, "center": [60, 60]}, label="circular pattern")

            # ---- F22: feature info of holes and patterns
            names = {v["name"] for v in (await call("se_variables", D, label="variables"))["variables"]}
            INFO = {**D, "action": "info"}

            def info(kind, edit, has=(), **params):
                def check(r):
                    p = r["parameters"]
                    expect(p.get("kind") == kind, p)
                    for k, want in params.items():
                        got = p.get(k)
                        expect(got == want if isinstance(want, str) else got is not None and abs(got - want) < 1e-6,
                               f"{k}: {got}, expected {want} ({p})")
                    listed = [x["name"] for x in r["dimensions"] + r.get("sketch_dimensions", [])]
                    expect(set(listed) <= names, f"not in se_variables: {sorted(set(listed) - names)}")
                    expect(all("value" in x for x in r["dimensions"] + r.get("sketch_dimensions", [])), r)
                    expect(all(any(n.endswith(h) for n in listed) for h in has), (has, listed))
                    expect(r["edit"] == edit, r["edit"])
                    return f"{p} / {listed} / edit {r['edit']}"
                return check

            await call("se_features", {**INFO, "name": cb["feature"]},
                       check=info("counterbore", [], has=("_Diameter", "_CounterBoreDiameter", "_CounterBoreDepth"),
                                  diameter_mm=6.6, counterbore_diameter_mm=11, counterbore_depth_mm=4.4,
                                  extent="through_all"),
                       label="info counterbore: kind, sizes, variable names; nothing to edit on a through hole")
            await call("se_features", {**INFO, "name": blind["feature"]},
                       check=info("simple", ["distance"], has=("_Diameter", "_FiniteDepth"), diameter_mm=8,
                                  depth_mm=6, drill_point_angle_deg=118, extent="finite"),
                       label="info blind hole: depth, drill point, distance editable")
            await call("se_features", {**INFO, "name": tap["feature"]},
                       check=info("simple", [], diameter_mm=8, thread="M8"), label="info tapped hole: thread M8")
            await call("se_features", {**INFO, "name": csk["feature"]},
                       check=info("countersink", [], diameter_mm=6.6, countersink_diameter_mm=13,
                                  countersink_angle_deg=90), label="info countersink: diameter and angle")
            await call("se_features", {**INFO, "name": rect["feature"]},
                       check=lambda r: expect(r["edit"] == ["count_u", "count_v", "spacing_u", "spacing_v"] and
                                              r["parameters"]["pattern"] == "rectangular", r),
                       label="info rectangular pattern: counts and spacings editable, no count / angle")
            await call("se_features", {**INFO, "name": circ["feature"]},
                       check=lambda r: expect(r["edit"] == ["count", "angle_deg"] and
                                              r["parameters"]["pattern"] == "circular", r),
                       label="info circular pattern: count and angle editable")
            dia = next(n for n in names if n == f"{cb['feature']}_Diameter")
            await call("se_variables", {**D, "action": "set", "name": dia, "value": "7 mm"},
                       label=f"set {dia} = 7 mm (a name from feature info)")
            await call("se_features", {**INFO, "name": cb["feature"]},
                       check=lambda r: expect(abs(r["parameters"]["diameter_mm"] - 7) < 1e-6, r["parameters"]),
                       label="the counterbore's hole is now d7")

            # ---- F23: one name for one thing
            feats = await call("se_features", D, label="feature list")
            await call("se_document_info", D,
                       check=lambda r: expect(r["features"] == len(feats["features"]) and "path" not in r and
                                              r["folder"] is None and
                                              abs(r["volume_m3"] * 1e9 - r["volume_mm3"]) < 1e-3, r),
                       label="document info: features as se_features lists them, folder, volume in m3 and mm3")
            await call("se_variables", D,
                       check=lambda r: expect({v["kind"] for v in r["variables"]} <= {"variable", "dimension"},
                                              {v["kind"] for v in r["variables"]}),
                       label="variable kinds: variable / dimension")
            geo = (await call("se_part_geometry", D, label="plate geometry"))["models"][0]

            def physical(r):
                expect(abs(r["volume_m3"] - geo["volume_m3"]) < 1e-12 and
                       abs(r["volume_mm3"] - geo["volume_mm3"]) < 1e-3, (r["volume_m3"], geo["volume_m3"]))
                expect("center_of_mass_mm" in r and "principal_moments_about_com_kg_m2" in r and
                       not any("gravity" in k or "cog" in k for k in r), sorted(r))
                return f"volume {r['volume_mm3']} mm3"

            await call("se_physical_properties", {**D, "density": 7850}, check=physical,
                       label="physical properties: the same volume fields, centre of mass")
            await call("se_document", {"action": "save", "document": doc, "path": plate, "overwrite": True},
                       label="save holes.par")
            opened[-1] = "holes.par"
            await call("se_document_info", {"document": "holes.par"},
                       check=lambda r: expect(os.path.normcase(r["folder"].rstrip("\\/")) ==
                                              os.path.normcase(out_dir.rstrip("\\/")), r["folder"]),
                       label="document info: folder of the saved part")

            # ---- F18: a draft's sheets
            r = await call("se_create_drawing", {"model": plate, "views": ["front", "top"], "sheet_size": "A3",
                                                 "scale": 0.5}, label="drawing: front and top at 1:2")
            dft = r["document"]["name"]
            opened.append(dft)
            A = {"document": dft}
            views = {v["orientation"]: v for v in r["views"]}
            topv = views["top"]
            di = await call("se_drawing_info", A, label="drawing info")
            await call("se_document_info", A,
                       check=lambda r: expect(r["sheets"] == [s["name"] for s in di["sheets"]] == ["Sheet1"],
                                              r["sheets"]),
                       label="document info lists the working sheets only")

            # ---- F24: balloons, callouts and hole-table tags counted apart
            co = await call("se_dimension", {**A, "view": topv["name"], "kind": "hole_callout"}, label="hole callouts")
            ht = await call("se_hole_table", {**A, "view": topv["name"]}, label="hole table")
            n_callouts = len(co.get("callouts") or co.get("dimensions") or co.get("added") or [])
            n_rows = (ht.get("hole_table") or {}).get("row_count")

            def counts(r):
                s = r["sheets"][0]
                expect(s["balloons"] == 0 and s["callouts"] > 0 and s["hole_table_tags"] > 0, s)
                expect(not n_callouts or s["callouts"] == n_callouts, (s["callouts"], n_callouts))
                expect(not n_rows or s["hole_table_tags"] == n_rows, (s["hole_table_tags"], n_rows))
                return f"{s['callouts']} callouts, {s['hole_table_tags']} hole-table tags, no balloons"

            await call("se_drawing_info", A, check=counts, label="callouts and hole-table tags are not balloons")

            # ---- F24: a section view's size and direction
            x0, y0, x1, y1 = topv["range_mm"]
            my = (y0 + y1) / 2
            state = {}

            def section(r):
                v = r["view"] if "view" in r else next(x for x in r["sheets"][0]["views"] if x["name"] == state["name"])
                expect(close(v["model_size_mm"], [120, 10], 0.01), f"model size {v['model_size_mm']}, plate 120 x 10")
                expect(v["orientation"] in PRINCIPAL and close(v["view_vector"], PRINCIPAL[v["orientation"]], 1e-6),
                       (v["orientation"], v.get("view_vector")))
                if state:
                    expect((v["orientation"], v["view_vector"]) == state["dir"], (v["orientation"], state["dir"]))
                else:
                    state.update(name=v["name"], dir=(v["orientation"], v["view_vector"]))
                return f"{v['caption']}: {v['model_size_mm']} mm, {v['orientation']} {v['view_vector']}"

            await call("se_drawing_view", {**A, "parent": topv["name"], "section_line": [[x0, my], [x1, my]]},
                       check=section, label="section view: 120 x 10 without its caption, a principal direction")
            await call("se_drawing_view", {"action": "update", **A, "force": True},
                       check=lambda r: expect(state["name"] not in r["changed"], r["changed"]),
                       label="update every view: the new section already showed the side its arrows point to")
            await call("se_drawing_info", A, check=section, label="after the update: the same size and direction")
            k = (x1 - x0 - 12.7) / 120.0
            bent = [[x0 + 6.35 + mx * k, y0 + 6.35 + myy * k] for mx, myy in ((-5, 60), (60, 60), (105, 15))]
            await call("se_drawing_view", {**A, "parent": topv["name"], "section_line": bent,
                                           "section_type": "aligned"},
                       check=lambda r: expect(isinstance(r["view"]["orientation"], str) and
                                              abs(r["view"]["model_size_mm"][1] - 10) < 0.01, r["view"]),
                       label="aligned section: orientation is a name, 10 high")

            # ---- F24: a folded view says which side of the model it shows
            await call("se_drawing_view", {**A, "parent": views["front"]["name"], "fold": "right"},
                       check=lambda r: expect("angle projection" in r.get("note", "") and
                                              r["view"]["orientation"] in ("left", "right") and
                                              r["note"].endswith(r["view"]["orientation"]), r.get("note")),
                       label="fold right: the note names the projection and the side shown")
        finally:
            if not keep:
                for name in reversed(opened):
                    await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                               label=f"close {name}")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_readouts_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
