"""Live test for synchronous modelling (se_document mode, se_features action "mode", se_sync_edit and the feature
tools in a synchronous part): needs Solid Edge running. Builds NEW parts, checks exact volumes after every 3D
dimension change and face edit, the guards on synchronous features and the error paths. The parts are closed
without saving; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_sync.py [--stdio] [--keep] [--out DIR]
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
                expect(abs(v - expected) < max(tol, abs(expected) * 1e-7), f"volume {v:.3f} mm3, expected "
                                                                           f"{expected:.3f}")
                return f"volume {v:.2f} mm3"
            return check

        def error_has(*words):
            def check(t):
                expect(all(w.lower() in t.lower() for w in words), t)
            return check

        async def new_part(mode="synchronous"):
            r = await call("se_document", {"action": "new", "kind": "part", "mode": mode},
                           check=lambda r: expect(r["modeling_mode"] == mode, r), label=f"new {mode} part")
            docs.append(r["name"])
            return {"document": r["name"]}

        async def vol_now(D):
            return (await call("se_part_geometry", D, label="volume"))["models"][0]["volume_m3"] * 1e9

        async def face_ids(D, geometry):
            r = await call("se_list_faces", {**D, "limit": 200}, label=f"{geometry} faces")
            return [f["id"] for f in r["faces"] if f.get("geometry") == geometry]

        await call("se_document", {"action": "new", "kind": "assembly", "mode": "synchronous"}, expect_error=True,
                   check=error_has("part"), label="mode on an assembly refused")

        # ---- a synchronous block: 3D dimensions
        D = await new_part()
        await call("se_features", {**D, "action": "mode"},
                   check=lambda r: expect(r["modeling_mode"] == "synchronous" and r["features"]["synchronous"] == 0,
                                          r), label="mode shows synchronous, no features")
        b = await call("se_extrude", {**D, "distance": 20, "shapes": [
            {"type": "rectangle", "name": "plate", "corner": [0, 0], "width": 100, "height": 60}]},
                       check=volume(100 * 60 * 20), label="sync base extrude 100 x 60 x 20")
        expect_dims = lambda r: expect(r["modeling_mode"] == "synchronous" and  # noqa: E731
                                       {"plate_width", "plate_height"} <= {d["name"] for d in r["dimensions"]}, r)
        try:
            expect_dims(b)
            print("[ok] sketch dimensions became 3D dimensions", [d["name"] for d in b["dimensions"]])
        except (AssertionError, KeyError, TypeError) as e:
            failures += 1
            print("[FAIL] sketch dimensions became 3D dimensions", repr(e))
        dims = await call("se_sync_edit", {**D, "action": "dimensions"},
                          check=lambda r: expect(any(d["name"] == "plate_width" and d["drivable"] and
                                                     abs(d["value_mm"] - 100) < 1e-6 for d in r["dimensions"]), r)
                          or f"{r['count']} dimensions", label="list 3D dimensions")
        await call("se_sync_edit", {**D, "action": "set_dimension", "name": "plate_width", "value": 110},
                   check=lambda r: volume(110 * 60 * 20)(r) or expect(abs(r["old_value"] - 100) < 1e-6
                                                                      and not r["dimension"]["locked"], r),
                   label="plate_width 100 -> 110 moves the face (lock state restored)")
        await call("se_sync_edit", {**D, "action": "set_dimension", "name": "plate_width", "value": 120,
                                    "move": "symmetric", "lock": True},
                   check=lambda r: volume(120 * 60 * 20)(r) or expect(
                       r["dimension"]["locked"] and abs(r["body"]["range_min_mm"][0] + 5) < 1e-6, r["body"]),
                   label="plate_width 120 symmetric (both sides move 5), kept locked")
        await call("se_variables", {**D, "action": "set", "name": "plate_height", "value": "70 mm"},
                   check=lambda r: None, label="se_variables sets a 3D dimension")
        await call("se_part_geometry", D, check=lambda r: expect(
            abs(r["models"][0]["volume_m3"] * 1e9 - 120 * 70 * 20) < 0.05, r["models"][0]), label="volume 120x70x20")
        fixed = [d for d in (dims or {}).get("dimensions", []) if not d["drivable"]]
        if fixed:
            await call("se_sync_edit", {**D, "action": "set_dimension", "name": fixed[0]["name"], "value": 5},
                       expect_error=True, check=error_has("not drivable"), label="not drivable dimension refused")
        await call("se_sync_edit", {**D, "action": "set_dimension", "name": "nope", "value": 5}, expect_error=True,
                   check=error_has("No 3D dimension"), label="unknown dimension refused")
        await call("se_sync_edit", {**D, "action": "set_dimension", "name": "999", "value": 5}, expect_error=True,
                   check=error_has("out of range"), label="dimension index out of range refused")
        await call("se_sync_edit", {**D, "action": "set_dimension", "name": "plate_width", "value": -3},
                   expect_error=True, check=error_has("> 0"), label="negative length refused")

        # ---- face edits
        box = 120 * 70 * 20
        await call("se_sync_edit", {**D, "action": "move", "faces": ["face:+z"], "distance": 5},
                   check=volume(120 * 70 * 25), label="move top face up 5")
        await call("se_sync_edit", {**D, "action": "move", "faces": ["face:+z"], "distance": -5},
                   check=volume(box), label="move it back (negative distance)")
        await call("se_sync_edit", {**D, "action": "move", "faces": ["face:+z"], "distance": 4,
                                    "direction": [0, 0, 1]}, check=volume(120 * 70 * 24),
                   label="move with an explicit direction")
        await call("se_sync_edit", {**D, "action": "move", "faces": ["face:+z"], "distance": 4,
                                    "direction": [0, 0, -1]}, check=volume(box), label="and back down")
        await call("se_sync_edit", {**D, "action": "move", "faces": ["face:+z"], "distance": 0}, expect_error=True,
                   label="zero distance refused")
        await call("se_sync_edit", {**D, "action": "move", "faces": ["face:+z"], "distance": 2,
                                    "direction": [0, 0, 0]}, expect_error=True, check=error_has("zero length"),
                   label="zero direction refused")
        await call("se_sync_edit", {**D, "action": "move", "faces": [9999], "distance": 2}, expect_error=True,
                   check=error_has("9999"), label="unknown face refused")
        await call("se_hole", {**D, "positions": [[55, 35]], "plane": "face:+z", "diameter": 10},
                   check=volume(box - PI * 25 * 20), label="sync through hole d10")
        cyl = await face_ids(D, "cylinder")
        # Solid Edge answers a radius change on a hole feature's face with a modal "cannot be made" box (Design
        # Intent); the dialog guard clicks it away and the tool reports it instead of hanging
        await call("se_sync_edit", {**D, "action": "radius", "faces": cyl[:1], "distance": 2}, expect_error=True,
                   check=error_has("refused", "modification cannot be made"),
                   label="radius change on a hole feature refused with Solid Edge's message (no hang)")
        await call("se_sync_edit", {**D, "action": "delete", "faces": cyl[:1]},
                   check=lambda r: volume(box)(r) or expect(r["faces"]["after"] < r["faces"]["before"], r),
                   label="delete the hole face heals the body")
        await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "through_all": True,
                                  "shapes": [{"type": "circle", "center": [55, 35], "radius": 5}]},
                   check=volume(box - PI * 25 * 20), label="sync cut d10")
        cyl = await face_ids(D, "cylinder")
        await call("se_sync_edit", {**D, "action": "radius", "faces": cyl[:1], "distance": 2},
                   check=volume(box - PI * 49 * 20), label="cut radius +2 (d14)")
        await call("se_sync_edit", {**D, "action": "radius", "faces": cyl[:1], "distance": -1},
                   check=volume(box - PI * 36 * 20), label="cut radius -1 (d12)")
        await call("se_sync_edit", {**D, "action": "delete", "faces": cyl[:1]},
                   check=volume(box), label="delete the cut's face heals the body")
        await call("se_sync_edit", {**D, "action": "radius", "faces": ["face:+z"], "distance": 2}, expect_error=True,
                   check=error_has("plane"), label="radius change on a plane refused")
        await call("se_edges", {**D, "action": "round", "radius": 3, "parallel_to": "z"},
                   check=volume(box - 4 * (9 - PI * 9 / 4) * 20), label="sync rounds r3 on the vertical edges")
        r_ = await call("se_features", D, label="feature tree")
        rounds = [f["name"] for f in (r_ or {}).get("features", []) if f["com_type"] == "Round"]
        cyl = await face_ids(D, "cylinder")
        await call("se_sync_edit", {**D, "action": "delete", "faces": cyl},
                   check=volume(box), label="delete the four round faces")

        # ---- features in synchronous mode
        await call("se_extrude", {**D, "plane": "face:+z", "operation": "cut", "through_all": True,
                                  "shapes": [{"type": "circle", "center": [20, 20], "radius": 3}]},
                   check=volume(box - PI * 9 * 20), label="sync cut through all")
        tree = await call("se_features", D, label="tree")
        cut = [f["name"] for f in tree["features"] if f["com_type"] == "ExtrudedCutout"][-1]
        await call("se_pattern", {**D, "features": [cut], "plane": "top", "count_u": 2, "spacing_u": 30},
                   check=volume(box - 2 * PI * 9 * 20), label="sync pattern of the cut (2 copies)")
        await call("se_mirror", {**D, "features": [cut], "plane": "right", "offset": 55},
                   check=volume(box - 3 * PI * 9 * 20), label="sync mirror of the cut about x = 55")
        before = await vol_now(D)
        n_feats = len((await call("se_features", D, label="tree"))["features"])
        await call("se_extrude", {**D, "plane": "face:+z", "distance": 5, "operation": "cut",
                                  "shapes": [{"type": "circle", "center": [-200, 0], "radius": 3}]},
                   expect_error=True, label="sync cut that misses the body refused")
        await call("se_part_geometry", D, check=lambda r: expect(
            abs(r["models"][0]["volume_m3"] * 1e9 - before) < 1e-6, r), label="nothing left behind")
        await call("se_features", D, check=lambda r: expect(len(r["features"]) == n_feats, r),
                   label="no extra feature")
        await call("se_extrude", {**D, "distance": 10, "thin_wall": 2,
                                  "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 10, "height": 10}]},
                   expect_error=True, check=error_has("synchronous"), label="thin wall refused in synchronous mode")

        # ---- guards on synchronous features
        base = tree["features"][0]["name"]
        await call("se_features", {**D, "action": "info", "name": base},
                   check=lambda r: expect(r["modeling_mode"] == "synchronous" and r["edit"] == [], r),
                   label="info marks a synchronous feature")
        await call("se_features", {**D, "action": "edit", "name": base, "distance": 30}, expect_error=True,
                   check=error_has("synchronous", "se_sync_edit"), label="edit refused on a synchronous feature")
        await call("se_features", {**D, "action": "edit_sketch", "name": base, "shapes": [
            {"type": "circle", "center": [0, 0], "radius": 5}]}, expect_error=True, check=error_has("synchronous"),
                   label="edit_sketch refused on a synchronous feature")
        await call("se_features", {**D, "action": "reorder", "name": cut, "target": base}, expect_error=True,
                   check=error_has("synchronous"), label="reorder refused")
        await call("se_features", {**D, "action": "rollback", "name": base}, expect_error=True,
                   check=error_has("synchronous"), label="rollback to a synchronous feature refused")
        await call("se_features", {**D, "action": "rollback"}, expect_error=True,
                   check=error_has("only synchronous"), label="rollback in an all-synchronous part refused")

        # ---- mixed part: switch to ordered and add an ordered feature on top
        await call("se_features", {**D, "action": "mode", "mode": "ordered"},
                   check=lambda r: expect(r["modeling_mode"] == "ordered" and r["features"]["synchronous"] > 0, r),
                   label="switch to ordered")
        before = await vol_now(D)
        o = await call("se_extrude", {**D, "plane": "face:+z", "distance": 5,
                                      "shapes": [{"type": "rectangle", "corner": [80, 10], "width": 20,
                                                  "height": 20}]},
                       check=lambda r: volume(before + 2000)(r) or expect("modeling_mode" not in r, r),
                       label="ordered boss on the synchronous body")
        await call("se_features", {**D, "action": "edit", "name": o["feature"], "distance": 8},
                   check=volume(before + 3200), label="the ordered feature is editable")
        await call("se_features", {**D, "action": "mode"},
                   check=lambda r: expect(r["features"]["ordered"] == 1, r), label="1 ordered feature counted")
        await call("se_document_info", D, check=lambda r: expect(r["modeling_mode"] == "ordered", r),
                   label="document info reports the mode")
        await call("se_sync_edit", {**D, "action": "move", "faces": ["face:+z"], "distance": 1}, expect_error=True,
                   check=error_has("synchronous mode"), label="face moves need synchronous mode")
        await call("se_features", {**D, "action": "rollback"}, check=lambda r: expect(
            r["rolled_to"] == o["feature"], r), label="rollback without name skips synchronous features")

        # ---- revolve and helix in a synchronous part
        D = await new_part()
        await call("se_revolve", {**D, "plane": "front", "axis": [[0, 0], [0, 30]], "shapes": [
            {"type": "rectangle", "corner": [0, 0], "width": 10, "height": 30}]},
                   check=volume(PI * 100 * 30), label="sync revolve: cylinder r10 h30")
        await call("se_revolve", {**D, "plane": "front", "axis": [[0, 0], [0, 30]], "operation": "cut", "shapes": [
            {"type": "rectangle", "corner": [0, 25], "width": 5, "height": 5}]},
                   check=volume(PI * 100 * 30 - PI * 25 * 5), label="sync revolve cut: pocket r5 x 5 at the top")
        await call("se_sketch_feature", {**D, "kind": "helix", "operation": "cut", "axis": [[0, 0], [0, 30]],
                                         "pitch": 2, "turns": 5, "sections": [
            {"plane": "front", "shapes": [{"type": "rectangle", "center": [9.6, 5], "width": 1, "height": 1}]}]},
                   check=volume(PI * 100 * 30 - PI * 25 * 5 - 0.9 * 1 * 2 * PI * 9.55 * 5, 1.0),
                   label="sync helix cut: thread groove")
        D = await new_part()
        await call("se_sketch_feature", {**D, "kind": "helix", "axis": [[0, 0], [0, 10]], "pitch": 4, "turns": 3,
                                         "sections": [{"plane": "front", "shapes": [
                                             {"type": "circle", "center": [5, 2], "radius": 1}]}]},
                   check=lambda r: volume(PI * 1 * 2 * PI * 5 * 3, 0.2)(r) or expect(
                       r["modeling_mode"] == "synchronous", r), label="sync base helix (coil)")
        await call("se_screenshot", {**D, "view": "iso", "renderer": "model",
                                     "overwrite": True, "save_to": os.path.join(out_dir, "sync_coil.png")}, label="screenshot")
        if not keep:
            for name in docs:
                await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                           label=f"close {name} (discard)")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_sync_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
