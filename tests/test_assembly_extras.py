"""Live test for the v0.11 assembly additions: needs Solid Edge running. Builds a plate with a 2x2 hole pattern, a
headed pin, a bar and a subassembly (plate + pin) in a scratch folder, then through the MCP tools: rigid sets,
centre-plane and gear relations (with their error paths), interference checks naming parts inside a subassembly,
and an assembly pattern along a polyline curve. Closes everything it opened without saving; the user's own
documents are not touched.

    .venv\\Scripts\\python tests\\test_assembly_extras.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters


def close(a, b, tol=1e-3):
    return len(a) == len(b) and all(abs(x - y) < tol for x, y in zip(a, b))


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

        P = {n: os.path.join(out_dir, n) for n in ("plate.par", "pin.par", "bar.par", "sub.asm")}
        opened = []

        # ---- fixtures
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 10,
                                  "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 120, "height": 80}]},
                   label="plate block")
        hole = await call("se_hole", {"document": doc, "plane": "face:+z", "positions": [[20, 20]], "diameter": 10},
                          label="plate hole at (20,20)")
        await call("se_pattern", {"document": doc, "features": [hole["feature"]], "kind": "rectangular",
                                  "count_u": 2, "count_v": 2, "spacing_u": 80, "spacing_v": 40}, label="2x2 holes")
        await call("se_document", {"action": "save", "document": doc, "path": P["plate.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "plate"})
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 30,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 10}]}, label="pin shank")
        await call("se_extrude", {"document": doc, "distance": 4, "offset": 30,
                                  "shapes": [{"type": "circle", "center": [0, 0], "diameter": 16}]}, label="pin head")
        await call("se_document", {"action": "save", "document": doc, "path": P["pin.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "pin"})
        doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
        await call("se_extrude", {"document": doc, "distance": 10,
                                  "shapes": [{"type": "rectangle", "corner": [0, 0], "width": 100, "height": 20}]},
                   label="bar 100 x 20 x 10")
        await call("se_document", {"action": "save", "document": doc, "path": P["bar.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "bar"})
        sub = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        await call("se_occurrences", {"action": "place", "document": sub, "path": P["plate.par"]}, label="sub: plate")
        await call("se_occurrences", {"action": "place", "document": sub, "path": P["pin.par"], "position": [20, 20, -20],
                                     "grounded": True}, label="sub: pin in hole (20,20)")
        await call("se_document", {"action": "save", "document": sub, "path": P["sub.asm"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "sub"})

        asm = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        opened.append(asm)
        A = {"document": asm}
        try:
            await call("se_occurrences", {"action": "place", **A, "path": P["plate.par"]}, label="plate at the origin (grounded)")
            await call("se_occurrences", {"action": "place", **A, "path": P["bar.par"], "position": [10, 5, 40]}, label="bar loose above")
            await call("se_occurrences", {"action": "place", **A, "path": P["pin.par"], "position": [200, 0, 0]}, label="pin loose aside")

            async def where(name):
                r = await call("se_occurrences", A, label=f"position of {name}")
                return next([round(v, 3) for v in o["position_mm"]] for o in r["occurrences"] if o["name"] == name)

            async def face(occ, **flt):
                r = await call("se_list_faces", {**A, "occurrence": occ, **flt}, label=f"faces of {occ} {flt}")
                return {"face": r["faces"][0]["id"]}

            # ---- rigid set: bar + pin move together
            await call("se_relations", {"action": "add", **A, "kind": "rigid_set", "occurrence1": "bar.par:1",
                                           "occurrence2": ["pin.par:1"]},
                       check=lambda r: expect(r["relation"]["members"] == ["bar.par:1", "pin.par:1"] and
                                              r["relation"]["status"] == "igRelation3dStatusSolved", r),
                       label="rigid set bar + pin")
            await call("se_relations", {"action": "add", **A, "kind": "rigid_set", "occurrence1": "bar.par:1",
                                           "occurrence2": "bar.par:1"}, expect_error=True,
                       label="rigid set of one occurrence rejected")
            await call("se_relations", {"action": "add", **A, "kind": "rigid_set", "occurrence1": "bar.par:1",
                                           "occurrence2": "sub.asm:1/pin.par:1"}, expect_error=True,
                       label="rigid set with a path rejected")
            ptop = await face("plate.par:1", normal=[0, 0, 1])
            bbot = await face("bar.par:1", normal=[0, 0, -1])
            await call("se_relations", {"action": "add", **A, "kind": "mate", "occurrence1": "plate.par:1", "element1": ptop,
                                           "occurrence2": "bar.par:1", "element2": bbot},
                       label="mate the bar onto the plate")
            bar_at, pin_at = await where("bar.par:1"), await where("pin.par:1")
            expect_ok = close(bar_at, [10, 5, 10]) and close(pin_at, [200, 0, -30])
            await call("se_status", {}, check=lambda r: expect(expect_ok, (bar_at, pin_at)),
                       label="the pin moved down with the bar (rigid set): bar z 40 -> 10, pin z 0 -> -30")

            # ---- centre plane: the bar's front/back faces centred between the plate's
            pair_plate = [await face("plate.par:1", normal=[0, -1, 0]), await face("plate.par:1", normal=[0, 1, 0])]
            pair_bar = [await face("bar.par:1", normal=[0, -1, 0]), await face("bar.par:1", normal=[0, 1, 0])]
            await call("se_relations", {"action": "add", **A, "kind": "center_plane", "occurrence1": "plate.par:1",
                                           "element1": pair_plate[0], "occurrence2": "bar.par:1",
                                           "element2": pair_bar}, expect_error=True,
                       label="centre plane with a single face rejected")
            cp = await call("se_relations", {"action": "add", **A, "kind": "center_plane", "occurrence1": "plate.par:1",
                                                "element1": pair_plate, "occurrence2": "bar.par:1",
                                                "element2": pair_bar},
                            check=lambda r: expect(r["relation"]["status"] == "igRelation3dStatusSolved", r),
                            label="centre plane: bar centred across the plate")
            bar_at = await where("bar.par:1")
            await call("se_status", {}, check=lambda r: expect(close(bar_at, [10, 30, 10]), bar_at),
                       label="bar now spans y 30..50 (centre 40 = plate centre)")
            if cp:
                await call("se_relations", {"action": "delete", **A, "index": cp["relation"]["index"]}, label="delete it")
            await call("se_relations", {"action": "add", **A, "kind": "center_plane", "occurrence1": "plate.par:1",
                                           "element1": pair_plate, "occurrence2": "bar.par:1",
                                           "element2": pair_bar[0]},
                       check=lambda r: expect(r["relation"]["status"] == "igRelation3dStatusSolved", r),
                       label="centre plane with one face: the bar's front face centred")
            bar_at = await where("bar.par:1")
            await call("se_status", {}, check=lambda r: expect(close(bar_at, [10, 40, 10]), bar_at),
                       label="bar front face now at y 40 (bar spans 40..60)")

            # ---- gear between two pins standing in two holes
            for xy in ([20, 60], [100, 60]):
                await call("se_occurrences", {"action": "place", **A, "path": P["pin.par"], "position": [xy[0], xy[1], -20]},
                           label=f"pin in hole {xy}")
            holes = (await call("se_list_faces", {**A, "occurrence": "plate.par:1", "geometry": "cylinder"},
                                label="plate holes"))["faces"]

            def hole_at(x, y):
                return {"face": next(f["id"] for f in holes if abs(f["axis_point_mm"][0] - x) < 1e-3 and
                                     abs(f["axis_point_mm"][1] - y) < 1e-3)}

            for occ, xy in (("pin.par:2", (20, 60)), ("pin.par:3", (100, 60))):
                shank = await face(occ, geometry="cylinder", radius=5)
                await call("se_relations", {"action": "add", **A, "kind": "axial", "occurrence1": "plate.par:1",
                                               "element1": hole_at(*xy), "occurrence2": occ, "element2": shank},
                           label=f"{occ} axial in hole {xy}")
            s2 = await face("pin.par:2", geometry="cylinder", radius=5)
            s3 = await face("pin.par:3", geometry="cylinder", radius=5)
            await call("se_relations", {"action": "add", **A, "kind": "gear", "occurrence1": "pin.par:2", "element1": s2,
                                           "occurrence2": "pin.par:3", "element2": s3, "gear_ratio": [1, 2],
                                           "gear_teeth": [20, 40]}, expect_error=True,
                       label="gear_ratio and gear_teeth together rejected")
            await call("se_relations", {"action": "add", **A, "kind": "gear", "occurrence1": "pin.par:2", "element1": s2,
                                           "occurrence2": "pin.par:3", "element2": s3, "gear_teeth": [20, 40]},
                       check=lambda r: expect(r["relation"]["type"] == "Gear" and
                                              r["relation"]["status"] == "igRelation3dStatusSolved", r),
                       label="gear 20:40 teeth between the two pins")
            await call("se_relations", A,
                       check=lambda r: expect({"RigidSet", "CenterPlane", "Gear"} <=
                                              {x["type"] for x in r["relations"]}, [x["type"] for x in r["relations"]]),
                       label="relations list rigid set, centre plane and gear")

            def named(r):
                """Every relation says which occurrences it holds; a gear echoes its ratio."""
                by = {}
                for x in r["relations"]:
                    by.setdefault(x["type"], []).append(x)
                expect(by["Ground"][0].get("occurrence") == "plate.par:1", by["Ground"])
                expect(by["RigidSet"][0].get("members") == ["bar.par:1", "pin.par:1"], by["RigidSet"])
                cpl = by["CenterPlane"][0]
                expect((cpl.get("occurrence1"), cpl.get("occurrence2")) == ("plate.par:1", "bar.par:1"), cpl)
                g = by["Gear"][0]
                expect((g.get("occurrence1"), g.get("occurrence2")) == ("pin.par:2", "pin.par:3") and
                       g.get("ratio") == [20, 40], g)
                expect(all(any(k in x for k in ("occurrence", "occurrence1", "members")) for x in r["relations"]),
                       [x for x in r["relations"] if not any(k in x for k in ("occurrence", "occurrence1", "members"))])
                return "ground, rigid set, centre plane and gear name their occurrences"

            await call("se_relations", A, check=named, label="relations list: occurrences, members, gear ratio")

            # ---- interference with parts inside a subassembly
            await call("se_occurrences", {"action": "place", **A, "path": P["sub.asm"], "position": [0, 0, 100]},
                       label="subassembly at z=100 (its pin spans z 80..114)")
            await call("se_occurrences", {"action": "place", **A, "path": P["bar.par"], "position": [0, 10, 85]},
                       label="second bar at z 85..95, through the sub's pin")
            await call("se_check_interference", {**A, "occurrences": ["sub.asm:1/pin.par:1"],
                                                 "against": ["bar.par:2"]},
                       check=lambda r: expect(r["interferes"] and r["checked"] == ["sub.asm:1/pin.par:1"] and
                                              r["interferences"][0]["occurrence1"] == "sub.asm:1/pin.par:1" and
                                              abs(r["interferences"][0]["volume_mm3"] - 3.14159265 * 25 * 10) < 0.01,
                                              r), label="sub's pin against the bar: one interference, exact volume")
            await call("se_check_interference", {**A, "occurrences": ["sub.asm:1/plate.par:1"],
                                                 "against": ["bar.par:2"]},
                       check=lambda r: expect(not r["interferes"], r), label="sub's plate against the bar: none")
            await call("se_check_interference", {**A, "occurrences": ["bar.par:2"],
                                                 "against": ["sub.asm:1/pin.par:1"]},
                       check=lambda r: expect(r["interferes"] and r["against"] == ["sub.asm:1/pin.par:1"], r),
                       label="path in the against list")

            # ---- pattern along a curve: a pin at (0, 0, 200), polyline on a top plane at z=200
            await call("se_occurrences", {"action": "place", **A, "path": P["pin.par"], "position": [0, 0, 200]},
                       label="pin at (0, 0, 200)")
            curve = [[0, 0], [100, 0], [100, 60]]
            want = [[30, 0, 200], [60, 0, 200], [90, 0, 200], [100, 20, 200]]
            await call("se_assembly_pattern", {**A, "action": "create", "kind": "along_curve",
                                               "occurrences": ["pin.par:4"], "curve": curve, "curve_offset": 200,
                                               "count": 5, "spacing": 30, "name": "Along"},
                       check=lambda r: expect(r["pattern"]["type"] == "along_curve" and
                                              sorted(o["position_mm"] for o in r["new_occurrences"]) == want and
                                              r["curve_length_mm"] == 160, r),
                       label="5 pins 30 mm apart along an L-shaped curve (round the corner)")
            await call("se_assembly_pattern", {**A, "action": "create", "kind": "along_curve",
                                               "occurrences": ["pin.par:4"], "curve": curve, "count": 3}, expect_error=True,
                       label="along_curve without spacing rejected")
            await call("se_assembly_pattern", {**A, "action": "delete", "name": "Along"},
                       check=lambda r: expect(r["occurrences_removed"] == 4 and
                                              r.get("also_removed") == ["Along curve", "Along plane"], r),
                       label="delete the curve pattern with its sketch and plane")
            arc = [[0, 0], [60, 0], {"arc_to": [100, 40], "center": [60, 40]}]
            want = [[25, 0, 200], [50, 0, 200], [74.651, 2.78, 200], [93.659, 18.388, 200]]
            await call("se_assembly_pattern", {**A, "action": "create", "kind": "along_curve",
                                               "occurrences": ["pin.par:4"], "curve": arc, "curve_offset": 200,
                                               "count": 5, "spacing": 25, "rotate": True, "name": "Arc"},
                       check=lambda r: expect(
                           all(close(a, b, 0.01) for a, b in zip(sorted(o["position_mm"] for o in r["new_occurrences"]),
                                                                 want)) and
                           abs(r["curve_length_mm"] - (60 + 3.14159265 * 20)) < 1e-3 and
                           close(sorted(r["new_occurrences"], key=lambda o: o["position_mm"])[-1]["rotation_deg"],
                                 [0, 0, 57.296], 0.01), r),
                       label="line + quarter arc: copies 25 mm apart, measured along the arc, turned with it")
            await call("se_assembly_pattern", {**A, "action": "create", "kind": "along_curve",
                                               "occurrences": ["pin.par:4"], "count": 3, "spacing": 10,
                                               "curve": [[0, 0], {"arc_to": [50, 0], "center": [20, 0]}]},
                       expect_error=True, label="arc whose ends are not equidistant from its centre rejected")
            await call("se_assembly_pattern", {**A, "action": "delete", "name": "Arc"},
                       check=lambda r: expect(r["occurrences_removed"] == 4, r), label="delete the arc pattern")
            await call("se_screenshot", {**A, "renderer": "model", "overwrite": True, "save_to": os.path.join(out_dir, "extras.png")},
                       label="screenshot")
        finally:
            if not keep:
                for name in opened:
                    await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                               label=f"close {name}")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_asm_extras_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
