"""Live test: reading a saved document leaves it unchanged. Needs Solid Edge running. Builds a part, an assembly
and a draft in a scratch folder, saves each, then runs the read-only tools, screenshots and exports on it and
expects `dirty: false` after every call, and a close that needs no discard. Image exports must be real pictures.
Closes everything it opened; the user's own documents are not touched.

    .venv\\Scripts\\python tests\\test_clean_reads.py [--stdio] [--keep] [--out DIR]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile

from mcp import Client, StdioServerParameters

MAGIC = {".png": b"\x89PNG", ".jpg": b"\xff\xd8\xff", ".bmp": b"BM"}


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
            if ok and check and not res.is_error:
                try:
                    note = check(data) or ""
                except (AssertionError, KeyError, IndexError, TypeError) as e:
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

        P = {n: os.path.join(out_dir, n) for n in ("clean.par", "clean.asm", "clean.dft")}
        opened = []

        async def stays_clean(doc, calls):
            """Run each (label, tool, arguments) on doc and expect it to be unchanged afterwards."""
            for label, tool, args in calls:
                await call(tool, {"document": doc, **args}, label=f"{doc}: {label}")
                info = await call("se_document_info", {"document": doc}, quiet=True)
                report(bool(info) and info["dirty"] is False, f"{doc} unchanged after {label}")

        def export(ext):
            path = os.path.join(out_dir, "clean_export" + ext)
            return (f"export {ext}", "se_document", {"action": "export", "path": path, "overwrite": True})

        def picture(ext, name="clean_export"):
            path = os.path.join(out_dir, name + ext)
            try:
                with open(path, "rb") as f:
                    head = f.read(4)
            except OSError as e:
                head = repr(e).encode()
            report(head.startswith(MAGIC[ext]), f"{name}{ext} is a real {ext} picture", f"(starts with {head!r})")

        try:
            # ---- part
            doc = (await call("se_document", {"action": "new", "kind": "part"}))["name"]
            opened.append(doc)
            await call("se_extrude", {"document": doc, "distance": 10, "shapes": [
                {"type": "rectangle", "name": "plate", "corner": [0, 0], "width": 80, "height": 40}]}, label="plate")
            await call("se_hole", {"document": doc, "positions": [[20, 20]], "diameter": 6, "plane": "face:+z"},
                       label="hole")
            await call("se_physical_properties", {"document": doc, "density": 7850}, label="density")
            await call("se_document", {"action": "save", "document": doc, "path": P["clean.par"], "overwrite": True},
                       label="save the part")
            opened[-1] = "clean.par"
            await stays_clean("clean.par", [
                ("document info", "se_document_info", {}),
                ("feature list", "se_features", {}),
                ("feature info", "se_features", {"action": "info", "name": "ExtrudedProtrusion_1"}),
                ("variables", "se_variables", {}),
                ("faces", "se_list_faces", {}),
                ("edges", "se_edges", {}),
                ("part geometry", "se_part_geometry", {}),
                ("physical properties", "se_physical_properties", {}),
                ("file properties", "se_properties", {}),
                ("screenshot (iso, fitted)", "se_screenshot", {"view": "iso"}),
                ("screenshot (current view, fitted)", "se_screenshot", {}),
                ("screenshot (model renderer)", "se_screenshot", {"view": "top", "renderer": "model"}),
                export(".stp"), export(".png"), export(".jpg"),
            ])
            picture(".png")
            picture(".jpg")
            await call("se_document", {"action": "close", "document": "clean.par"},
                       label="close the part: nothing to discard")
            opened.remove("clean.par")

            # ---- assembly
            asm = (await call("se_document", {"action": "new", "kind": "assembly"}))["name"]
            opened.append(asm)
            await call("se_occurrences", {"action": "place", "document": asm, "path": P["clean.par"]}, label="place")
            await call("se_occurrences", {"action": "place", "document": asm, "path": P["clean.par"],
                                          "position": [0, 0, 30]}, label="place a second one 20 mm above")
            await call("se_physical_properties", {"document": asm}, label="mass properties (stored in the assembly)")
            await call("se_document", {"action": "save", "document": asm, "path": P["clean.asm"], "overwrite": True},
                       label="save the assembly")
            opened[-1] = "clean.asm"
            await stays_clean("clean.asm", [
                ("document info", "se_document_info", {}),
                ("occurrences", "se_occurrences", {}),
                ("relations", "se_relations", {}),
                ("faces of an occurrence", "se_list_faces", {"occurrence": "clean.par:1"}),
                ("measure", "se_measure", {"occurrence1": "clean.par:1", "occurrence2": "clean.par:2"}),
                ("interference check", "se_check_interference", {}),
                ("physical properties", "se_physical_properties", {}),
                ("screenshot (iso, fitted)", "se_screenshot", {"view": "iso"}),
                ("screenshot (model renderer)", "se_screenshot", {"view": "front", "renderer": "model"}),
                export(".png"),
            ])
            picture(".png")
            await call("se_document", {"action": "close", "document": "clean.asm"},
                       label="close the assembly: nothing to discard")
            opened.remove("clean.asm")

            # ---- draft
            r = await call("se_create_drawing", {"model": P["clean.par"], "views": ["front", "top"],
                                                 "sheet_size": "A3"}, label="drawing")
            dft = r["document"]["name"]
            opened.append(dft)
            view = r["views"][0]["name"]
            await call("se_sheet", {"document": dft, "action": "add", "name": "Two", "size": "A4", "activate": False},
                       label="a second sheet (not activated)")
            await call("se_document", {"action": "save", "document": dft, "path": P["clean.dft"], "overwrite": True},
                       label="save the draft")
            opened[-1] = "clean.dft"
            await stays_clean("clean.dft", [
                ("document info", "se_document_info", {}),
                ("drawing info", "se_drawing_info", {}),
                ("view geometry", "se_list_view_geometry", {"view": view, "sheet": "Sheet1"}),
                export(".dxf"),
            ])
            # Solid Edge itself marks the active draft changed when it writes a PDF, and draft pictures are made
            # from one: that can't be avoided, so the result has to say it
            for label, tool, args in (("screenshot of the active sheet", "se_screenshot", {}),
                                      ("screenshot of the other sheet", "se_screenshot", {"sheet": "Two"}),
                                      export(".pdf"), export(".png")):
                r = await call(tool, {"document": "clean.dft", **args}, label=f"clean.dft: {label}")
                info = await call("se_document_info", {"document": "clean.dft"}, quiet=True)
                said = "unsaved changes" in ((r or {}).get("note") or "")
                report(bool(info) and info["dirty"] == said, f"clean.dft after {label}: "
                       f"{'marked changed by Solid Edge, and the result says so' if said else 'unchanged'}",
                       "" if bool(info) and info["dirty"] == said else f"(dirty {info and info['dirty']}, note {said})")
                if info and info["dirty"]:
                    await call("se_document", {"action": "save", "document": "clean.dft"}, quiet=True)
            await call("se_drawing_info", {"document": "clean.dft"},
                       check=lambda r: expect(r["active_sheet"] == "Sheet1", r["active_sheet"]),
                       label="the active sheet is still Sheet1")
            picture(".png")

            # a model in the background is pictured without bringing it to the front
            await call("se_document", {"action": "open", "path": P["clean.par"]}, label="open the part")
            opened.append("clean.par")
            await call("se_document", {"action": "activate", "document": "clean.dft"}, label="draft to the front")
            await call("se_document", {"action": "save", "document": "clean.dft"},
                       label="save the draft (Solid Edge marks a draft changed when it comes to the front)")
            shot = os.path.join(out_dir, "background_part.png")
            await call("se_screenshot", {"document": "clean.par", "view": "iso", "save_to": shot, "overwrite": True},
                       check=lambda r: expect(r["document"] == "clean.par", r),
                       label="screenshot of the part while the draft is in front")
            picture(".png", "background_part")
            await call("se_status", {},
                       check=lambda r: expect(r["active_document"] == "clean.dft" and
                                              not any(d["dirty"] for d in r["documents"]
                                                      if d["name"] in ("clean.dft", "clean.par")), r["documents"]),
                       label="the draft is still in front, and neither document changed")
        finally:
            if not keep:
                for name in reversed(opened):
                    await call("se_document", {"action": "close", "document": name, "discard_changes": True},
                               label=f"close {name}")
    print("FAILURES:", failures)
    return failures


if __name__ == "__main__":
    out = os.path.join(tempfile.gettempdir(), "se_mcp_clean_reads_test")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    sys.exit(asyncio.run(main("--stdio" in sys.argv, "--keep" in sys.argv, out)))
