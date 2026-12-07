"""Live test for physical properties, materials and minimum-distance measuring: needs Solid Edge running. Builds
100 x 50 x 10 mm blocks in a scratch folder (steel, aluminium, no material) and a subassembly, checks mass, centre
of gravity and inertia against hand calculations, assembly totals, the parts-without-density warning, clearances
between occurrences, faces and a part inside the subassembly, and the error paths. Closes everything it opened;
the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_physical.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters

VOL = 0.1 * 0.05 * 0.01  # m^3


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
            if ok and check and not res.is_error:
                try:
                    note = check(data) or ""
                except (AssertionError, KeyError, IndexError, TypeError) as e:
                    ok, note = False, f"check failed: {e!r}"
            failures += not ok
            shown = (texts[-1] if texts else "")[:240].replace("\n", " ")
            print(f"[{'ok' if ok else 'FAIL'}] {label or name} {note}\n    {shown}")
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        P = {n: os.path.join(out_dir, n) for n in ("block_steel.par", "block_alu.par", "block_none.par", "sub.asm",
                                                  "totals.asm")}

        async def block(material=None):
            d = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
            await call("se_extrude", {"document": d, "distance": 10, "shapes": [
                {"type": "rectangle", "corner": [0, 0], "width": 100, "height": 50}]}, label="block 100 x 50 x 10")
            if material:
                await call("se_physical_properties", {"document": d, "material": material},
                           check=lambda r: expect(r["material"] == material and r["status"] == "up to date", r),
                           label=f"material {material}")
            return d

        # ---- one part: no density, density, material
        d = await block()
        D = {"document": d}
        await call("se_physical_properties", D,
                   check=lambda r: expect(r["status"] == "no density" and abs(r["volume_mm3"] - 50000) < 1e-6 and
                                          "hint" in r, r), label="no material: volume only, hint")
        await call("se_physical_properties", {"list_materials": "6061"},
                   check=lambda r: expect({"material": "Aluminum, 6061-T6", "library": "Materials"} in r["materials"],
                                          r), label="list materials matching 6061")
        m = 7850 * VOL

        def steel_box(r):
            expect(abs(r["mass_kg"] - m) < 1e-9 and r["density_kg_m3"] == 7850, r)
            expect(close(r["center_of_mass_mm"], [50, 25, 5], 1e-6), r["center_of_mass_mm"])
            expect(abs(r["volume_m3"] * 1e9 - r["volume_mm3"]) < 1e-3 and "center_of_gravity_mm" not in r, r)
            i = r["inertia_about_origin_kg_m2"]
            expect(abs(i["Ixx"] - m / 3 * (0.05 ** 2 + 0.01 ** 2)) < 1e-9, i)
            expect(abs(i["Izz"] - m / 3 * (0.1 ** 2 + 0.05 ** 2)) < 1e-9, i)
            expect(abs(i["Ixy"] - m * 0.1 * 0.05 / 4) < 1e-9, i)
            pm = sorted(r["principal_moments_about_com_kg_m2"])
            expect(abs(pm[0] - m / 12 * (0.05 ** 2 + 0.01 ** 2)) < 1e-9, pm)
            return f"mass {r['mass_kg']} kg"

        await call("se_physical_properties", {**D, "density": 7850}, check=steel_box,
                   label="density 7850: mass, cog, inertia match the hand calculation")
        await call("se_physical_properties", D, check=lambda r: expect(r["status"] == "up to date", r) or steel_box(r),
                   label="stored values read back")
        await call("se_physical_properties", {**D, "material": "Unobtainium"}, expect_error=True,
                   label="unknown material rejected")
        await call("se_physical_properties", {**D, "material": "Steel", "density": 1000}, expect_error=True,
                   label="material and density together rejected")
        await call("se_physical_properties", {**D, "density": -1}, expect_error=True, label="negative density rejected")
        steel = await call("se_physical_properties", {**D, "material": "Steel"},
                           check=lambda r: expect(r["material"] == "Steel" and
                                                  abs(r["mass_kg"] - r["density_kg_m3"] * VOL) < 1e-9, r),
                           label="material Steel: mass = library density x volume")
        await call("se_document", {"action": "save", **D, "path": P["block_steel.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "block_steel"})
        d = await block("Aluminum, 6061-T6")
        alu = await call("se_physical_properties", {"document": d}, label="aluminium block")
        await call("se_document", {"action": "save", "document": d, "path": P["block_alu.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "block_alu"})
        d = await block()
        await call("se_document", {"action": "save", "document": d, "path": P["block_none.par"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "block_none"})
        sub = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        await call("se_occurrences", {"action": "place", "document": sub, "path": P["block_alu.par"]}, label="sub: aluminium block")
        await call("se_document", {"action": "save", "document": sub, "path": P["sub.asm"], "overwrite": True})
        await call("se_document", {"action": "close", "document": "sub"})

        # ---- assembly totals
        asm = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
        A = {"document": asm}
        await call("se_occurrences", {"action": "place", **A, "path": P["block_steel.par"]}, label="steel block at the origin")
        await call("se_occurrences", {"action": "place", **A, "path": P["block_alu.par"], "position": [0, 0, 30]},
                   label="aluminium block 20 mm above")
        ms, ma = steel["mass_kg"], alu["mass_kg"]
        zc = (ms * 5 + ma * 35) / (ms + ma)
        await call("se_physical_properties", A,
                   check=lambda r: expect(abs(r["mass_kg"] - (ms + ma)) < 1e-6 and
                                          close(r["center_of_mass_mm"], [50, 25, zc], 1e-3) and
                                          "parts_without_density" not in r, r),
                   label="assembly: total mass and centre of mass")
        def asm_inertia(r):
            # blocks 0.1 x 0.05 x 0.01 with a corner at the origin: steel at z 0..0.01, aluminium at z 0.03..0.04
            a, b, c, z0, z1 = 0.1, 0.05, 0.01, 0.03, 0.04
            zz = (z1 ** 3 - z0 ** 3) / (3 * c)
            want = {"Ixx": ms / 3 * (b * b + c * c) + ma * (b * b / 3 + zz),
                    "Iyy": ms / 3 * (a * a + c * c) + ma * (a * a / 3 + zz),
                    "Izz": (ms + ma) / 3 * (a * a + b * b),
                    "Ixy": (ms + ma) * a * b / 4,
                    "Ixz": ms * a * c / 4 + ma * a / 2 * (z0 + z1) / 2,
                    "Iyz": ms * b * c / 4 + ma * b / 2 * (z0 + z1) / 2}
            got = r["inertia_about_origin_kg_m2"]
            bad = {k: (got[k], round(v, 12)) for k, v in want.items() if abs(got[k] - v) > 1e-8}
            expect(not bad and list(got) == ["Ixx", "Iyy", "Izz", "Ixy", "Ixz", "Iyz"], bad or list(got))

        await call("se_physical_properties", A, check=asm_inertia,
                   label="assembly: inertia about the origin under the right names (hand calculation)")
        await call("se_physical_properties", {**A, "material": "Steel"}, expect_error=True,
                   label="material on an assembly rejected")

        # ---- measuring
        await call("se_measure", {**A, "occurrence1": "block_steel.par:1", "occurrence2": "block_alu.par:1"},
                   check=lambda r: expect(abs(r["distance_mm"] - 20) < 1e-6 and abs(r["point1_mm"][2] - 10) < 1e-6
                                          and abs(r["point2_mm"][2] - 30) < 1e-6, r),
                   label="steel to aluminium block: 20 mm")
        top = await call("se_list_faces", {**A, "occurrence": "block_steel.par:1", "normal": [0, 0, 1]},
                         label="steel top face")
        await call("se_measure", {**A, "occurrence1": "block_steel.par:1", "element1": {"face": top["faces"][0]["id"]},
                                  "occurrence2": "block_alu.par:1", "element2": "plane:top"},
                   check=lambda r: expect(abs(r["distance_mm"] - 20) < 1e-3, r),
                   label="steel top face to the aluminium block's top plane (its bottom): 20 mm")
        await call("se_occurrences", {"action": "place", **A, "path": P["block_none.par"], "position": [300, 0, 0]},
                   label="block without material at x=300")
        await call("se_measure", {**A, "occurrence1": "block_steel.par:1", "occurrence2": "block_none.par:1"},
                   check=lambda r: expect(abs(r["distance_mm"] - 200) < 1e-6 and
                                          close(r["delta_mm"], [200, 0, 0], 1e-6) or
                                          abs(r["distance_mm"] - 200) < 1e-6 and abs(r["delta_mm"][0] - 200) < 1e-6, r),
                   label="steel to the plain block: 200 mm along X")
        await call("se_physical_properties", A,
                   check=lambda r: expect(any("block_none" in f.lower() for f in r["parts_without_density"]) and
                                          "warning" in r, r),
                   label="warning lists the part without density")
        await call("se_physical_properties", A,
                   check=lambda r: expect(r["status"] == "up to date" and "note" not in r and
                                          any("block_none" in f.lower() for f in r["parts_without_density"]), r),
                   label="asked again: read without updating, the part without density still listed")
        await call("se_occurrences", {"action": "place", **A, "path": P["sub.asm"], "position": [0, 100, 0]},
                   label="subassembly with an aluminium block at y=100")
        await call("se_measure", {**A, "occurrence1": "block_steel.par:1", "occurrence2": "sub.asm:1/block_alu.par:1"},
                   check=lambda r: expect(abs(r["distance_mm"] - 50) < 1e-6, r),
                   label="steel block to the block inside the subassembly: 50 mm")
        await call("se_measure", {**A, "occurrence1": "block_steel.par:1", "occurrence2": "sub.asm:1"},
                   check=lambda r: expect(abs(r["distance_mm"] - 50) < 1e-6 and
                                          r["to"] == "sub.asm:1/block_alu.par:1", r),
                   label="steel block to the whole subassembly: 50 mm, nearest part named")
        await call("se_measure", {**A, "occurrence1": "block_steel.par:1", "occurrence2": "nope:1"}, expect_error=True,
                   label="unknown occurrence rejected")
        # ---- a read leaves a saved assembly clean, once its stored properties are up to date
        async def dirty_is(want, label):
            await call("se_document_info", {"document": "totals.asm"},
                       check=lambda r: expect(r["dirty"] is want, r["dirty"]), label=label)
        await call("se_document", {"action": "save", **A, "path": P["totals.asm"], "overwrite": True},
                   label="save the assembly (the subassembly was added since the last update)")
        T = {"document": "totals.asm"}
        await call("se_physical_properties", T,
                   check=lambda r: expect(r["status"] == "updated" and "unsaved changes" in r["note"], r),
                   label="out-of-date properties are updated and the result says the assembly changed")
        await dirty_is(True, "the assembly has unsaved changes after that update")
        await call("se_document", {"action": "save", **T}, label="save again")
        await call("se_physical_properties", T,
                   check=lambda r: expect(r["status"] == "up to date" and "note" not in r and
                                          r["occurrences"] == 4, r),
                   label="up-to-date properties are read as stored")
        await dirty_is(False, "reading them left the assembly clean")
        if not keep:
            await call("se_document", {"action": "close", **T}, label="close without discarding: nothing to lose")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_physical_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
