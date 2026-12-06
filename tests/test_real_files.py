"""Read-only live test against real Solid Edge files: needs Solid Edge running. Opens each file, runs the read-only
tools (feature tree, variables, properties, geometry, faces, edges, occurrences, relations, drawing info) and both
screenshot renderers, then closes it without saving. Checks that every file is unchanged on disk afterwards and
that no document is left open. The user's own open documents are not touched.

Default files: the Siemens training files that ship with Solid Edge, copied to scratchpad/Training (scratchpad/ is
git-ignored; never point this at the install folder itself):

    Copy-Item -Recurse "C:\\Program Files\\Siemens\\Solid Edge 2026\\Training" scratchpad\\
    .venv\\Scripts\\python tests\\test_real_files.py [--stdio] [--dir DIR] [--out DIR]

With --dir pointing elsewhere, every .par/.psm/.asm/.dft file directly in DIR is used instead.
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile
import time

from mcp import Client, StdioServerParameters

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scratchpad", "Training")
# a spread of the training files: parts (inch and mm, 1 to 67 features), sheet metal, assemblies up to the
# JigSaw (27 components, subassemblies), one with every component hidden, and drawings (with and without views)
TRAINING = ["Coffee Pot.par", "Engine1.par", "Housing Base.par", "AllenScrewM8.par", "Try It/Pedal.par",
            "FanPlate.psm", "chassis.psm", "Sheet Metal/SE_Transition_RR.psm",
            "Coffee Pot.asm", "Engine1.asm", "Try It/BrakePedalAssy.asm", "seaabwh.asm", "JigSaw/JigSaw.asm",
            "Test Drive_Part_QS1.dft", "Test Drive_Asm_QS1.dft", "seddasc.dft", "sbddaak.dft"]
KIND = {".par": "part", ".psm": "sheet_metal", ".asm": "assembly", ".dft": "draft"}


def stamp(p):
    st = os.stat(p)
    return st.st_size, st.st_mtime_ns


async def main(stdio: bool, root: str, files: list[str], out_dir: str) -> int:
    target = (StdioServerParameters(command=sys.executable, args=["-m", "solid_edge_mcp"]) if stdio
              else __import__("solid_edge_mcp.server", fromlist=["mcp"]).mcp)
    os.makedirs(out_dir, exist_ok=True)
    failures = 0

    async with Client(target) as client:
        async def call(name, args, expect_error=False, check=None, label=""):
            nonlocal failures
            t = time.time()
            res = await client.call_tool(name, args)
            dt = time.time() - t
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
            shown = "" if ok else (texts[-1] if texts else "")[:300].replace("\n", " ")
            print(f"  [{'ok' if ok else 'FAIL'}] {label or name} ({dt:.2f} s) {note}" + (f"\n      {shown}" if shown else ""))
            return data

        def expect(cond, msg):
            if not cond:
                raise AssertionError(msg)

        async def open_docs():
            return (await call("se_status", {}, label="status"))["documents"]

        def names(docs):
            return sorted(d["name"] if isinstance(d, dict) else d for d in docs)

        initial = names(await open_docs())
        for rel in files:
            path = os.path.join(root, rel)
            if not os.path.exists(path):
                print(f"--- {rel}: not found, skipped")
                continue
            kind = KIND[os.path.splitext(path)[1].lower()]
            before = stamp(path)
            print(f"--- {rel} ({kind})")
            o = await call("se_document", {"action": "open", "path": path},
                           check=lambda r: expect(r["type"] == kind, r["type"]), label="open")
            if not o:
                continue
            D = {"document": o["name"]}
            base = os.path.join(out_dir, os.path.basename(rel))
            await call("se_document_info", D, label="document info")
            await call("se_properties", D, label="properties")
            if kind != "draft":
                await call("se_variables", D, check=lambda r: f"{r['count']} variables", label="variables")
            if kind in ("part", "sheet_metal"):
                tree = await call("se_features", D, check=lambda r: f"{len(r['features'])} features",
                                  label="feature tree")
                bad, n_dims = [], 0
                for feat in (tree or {}).get("features", []):
                    res = await client.call_tool("se_features", {**D, "action": "info", "name": feat["name"]})
                    if res.is_error:
                        bad.append((feat["name"], getattr(res.content[0], "text", "")[:80]))
                        continue
                    info = json.loads(res.content[-1].text)
                    n_dims += len(info["dimensions"]) + len(info.get("sketch_dimensions", []))
                ok = not bad
                failures += not ok
                print(f"[{'ok' if ok else 'FAIL'}] info on every feature: {n_dims} dimensions {bad[:3]}")
                await call("se_part_geometry", D, check=lambda r: expect(r["models"][0]["volume_m3"] > 0, r)
                           or r["models"][0]["volume"], label="geometry")
                await call("se_list_faces", {**D, "limit": 5}, check=lambda r: expect(r["faces"], r), label="faces")
                await call("se_edges", {**D, "limit": 5}, check=lambda r: expect(r["edges"], r), label="edges")
            if kind == "assembly":
                await call("se_features", D, expect_error=True,
                           check=lambda t: expect("se_occurrences" in t, t), label="feature tree refused")
                occ = await call("se_occurrences", {**D, "max_depth": 3, "limit": 2000},
                                 check=lambda r: expect(r["returned"] > 0, r) or f"{r['returned']} occurrences",
                                 label="occurrences")
                await call("se_relations", D, check=lambda r: f"{r['count']} relations", label="relations")
            if kind == "draft":
                await call("se_drawing_info", D, check=lambda r: f"{len(r['sheets'])} sheet(s), "
                           f"{sum(len(s['views']) for s in r['sheets'])} view(s)", label="drawing info")
                await call("se_screenshot", {**D, "overwrite": True, "save_to": base + ".png"},
                           check=lambda r: expect(r["bytes"] > 5000, r), label="screenshot")
            else:
                await call("se_screenshot", {**D, "view": "iso", "overwrite": True, "save_to": base + ".png"},
                           check=lambda r: expect(r["bytes"] > 1000, r) or r["renderer"], label="screenshot (auto)")
                hidden = kind == "assembly" and occ and all(x.get("visible") is False for x in occ["occurrences"])
                if hidden:
                    await call("se_screenshot", {**D, "renderer": "model"}, expect_error=True,
                               check=lambda t: expect("hidden" in t, t), label="model render explains hidden parts")
                else:
                    await call("se_screenshot", {**D, "view": "iso", "renderer": "model",
                                                 "overwrite": True, "save_to": base + ".model.png"},
                               check=lambda r: expect(r["triangles"] > 0, r) or
                               f"{r['triangles']} triangles in {r['seconds']} s", label="screenshot (model)")
            await call("se_document", {"action": "close", **D, "discard_changes": True}, label="close (discard)")
            await call("se_status", {}, check=lambda r: expect(names(r["documents"]) == initial, r["documents"]),
                       label="nothing left open")
            if stamp(path) != before:
                failures += 1
                print(f"  [FAIL] {rel} changed on disk")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    args = sys.argv[1:]
    root = args[args.index("--dir") + 1] if "--dir" in args else ROOT
    out = (args[args.index("--out") + 1] if "--out" in args
           else os.path.join(tempfile.gettempdir(), "se_mcp_real_files_test"))
    if not os.path.isdir(root):
        sys.exit(f"{root} not found: copy the Solid Edge training files there first (see the docstring)")
    files = (TRAINING if os.path.abspath(root) == os.path.abspath(ROOT) else
             sorted(f for f in os.listdir(root) if os.path.splitext(f)[1].lower() in KIND))
    sys.exit(asyncio.run(main("--stdio" in args, root, files, out)))
