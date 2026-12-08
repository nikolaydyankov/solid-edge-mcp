"""Document lifecycle (new/open/activate/save/export/close), viewport screenshots and the Python escape hatch.
All functions run on the COM worker thread and take the Application as first argument."""
from __future__ import annotations

import contextlib
import io
import math
import os
import shutil
import tempfile
import time
import traceback
from pathlib import Path

from solid_edge_mcp import api_docs
from solid_edge_mcp.inspect_ops import (ASSEMBLY_LIKE, DOC_TYPES, PART_LIKE, doc_brief, items, jsonable,
                                        resolve_document, safe)
from solid_edge_mcp.model_ops import quiet

PROGIDS = {"part": "SolidEdge.PartDocument", "sheet_metal": "SolidEdge.SheetMetalDocument",
           "assembly": "SolidEdge.AssemblyDocument", "draft": "SolidEdge.DraftDocument"}
NATIVE_EXT = {1: ".par", 2: ".dft", 3: ".asm", 4: ".psm", 6: ".pwd"}
EXPORT_EXT = {".stp", ".step", ".igs", ".iges", ".x_t", ".x_b", ".jt", ".stl", ".sat", ".pdf", ".dxf", ".dwg",
              ".png", ".jpg", ".bmp", ".tif", ".3mf", ".obj", ".plmxml"}
IMAGE_EXT = {".png", ".jpg", ".bmp", ".tif"}
NAMED_VIEWS = {"iso": "Iso", "isometric": "Iso", "top": "Top", "front": "Front", "right": "Right",
               "left": "Left", "back": "Back", "bottom": "Bottom", "dimetric": "Dimetric", "trimetric": "Trimetric"}


def _abs(path: str) -> str:
    p = Path(os.path.expandvars(os.path.expanduser(path)))
    if not p.is_absolute():
        raise ValueError("path must be absolute, e.g. C:\\work\\bracket.par")
    return str(p)


# ---------------------------------------------------------------- lifecycle
def new_document(app, kind: str = "part", template: str | None = None, mode: str | None = None) -> dict:
    if kind not in PROGIDS:
        raise ValueError(f"kind must be one of {sorted(PROGIDS)}")
    if mode is not None and mode not in ("synchronous", "ordered"):
        raise ValueError("mode must be synchronous or ordered")
    if mode is not None and kind != "part":
        raise ValueError("mode applies to part documents only")
    with quiet(app):
        d = app.Documents.Add(PROGIDS[kind], _abs(template)) if template else app.Documents.Add(PROGIDS[kind])
        if mode is not None:
            d.ModelingMode = 1 if mode == "synchronous" else 2
    out = doc_brief(app, d)
    mm = safe(d, "ModelingMode")
    if mm is not None:
        out["modeling_mode"] = {1: "synchronous", 2: "ordered"}.get(mm) or api_docs.enum_name("ModelingModeConstants",
                                                                                              mm)
    return out


def open_document(app, path: str) -> dict:
    p = _abs(path)
    if not os.path.exists(p):
        raise ValueError(f"File not found: {p}")
    with quiet(app):
        d = app.Documents.Open(p)
    return doc_brief(app, d)


def activate_document(app, document) -> dict:
    d = resolve_document(app, document)
    d.Activate()
    return doc_brief(app, d)


def save_document(app, document=None, path: str | None = None, overwrite: bool = False) -> dict:
    d = resolve_document(app, document)
    with quiet(app):
        if path:
            p = _abs(path)
            want = NATIVE_EXT.get(safe(d, "Type"))
            if want and Path(p).suffix.lower() != want:
                raise ValueError(f"A {DOC_TYPES.get(safe(d, 'Type'))} document must be saved as {want}; "
                                 "use se_document action 'export' for other formats")
            if os.path.exists(p) and not overwrite:
                raise ValueError(f"{p} exists; pass overwrite=true to replace it")
            os.makedirs(os.path.dirname(p), exist_ok=True)
            d.SaveAs(p)
        else:
            if not safe(d, "Path"):
                raise ValueError(f"{safe(d, 'Name')} has never been saved; give a path")
            d.Save()
    return doc_brief(app, d)


PDF_SHEET_OPTIONS, PDF_ALL_SHEETS = 172, 1   # seApplicationGlobalDraftSaveAsPDFSheetOptions, ...AllSheets


@contextlib.contextmanager
def pdf_all_sheets(app):
    """Save As PDF follows the user's "sheets to save" option (active sheet, all sheets or a range). Ask for all
    sheets for one export and put the user's choice back afterwards."""
    try:
        prev = app.GetGlobalParameter(PDF_SHEET_OPTIONS)
        if isinstance(prev, (tuple, list)):
            prev = prev[-1]
    except Exception:  # noqa: BLE001
        prev = None
    changed = False
    if prev is not None and prev != PDF_ALL_SHEETS:
        try:
            app.SetGlobalParameter(PDF_SHEET_OPTIONS, PDF_ALL_SHEETS)
            changed = True
        except Exception:  # noqa: BLE001
            pass
    try:
        yield
    finally:
        if changed:
            try:
                app.SetGlobalParameter(PDF_SHEET_OPTIONS, prev)
            except Exception:  # noqa: BLE001
                pass


def export_document(app, document=None, path: str = "", overwrite: bool = False) -> dict:
    d = resolve_document(app, document)
    p = _abs(path)
    ext = Path(p).suffix.lower()
    if ext not in EXPORT_EXT:
        raise ValueError(f"Unsupported export extension {ext!r}; supported: {sorted(EXPORT_EXT)}")
    if os.path.exists(p) and not overwrite:
        raise ValueError(f"{p} exists; pass overwrite=true to replace it")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    t = time.time()
    extra = {}
    if ext in IMAGE_EXT:
        extra = _export_image(app, d, p, ext)
    elif ext == ".pdf" and safe(d, "Type") == 2:
        extra = _export_draft_pdf(app, d, p)
    else:
        with quiet(app):
            d.SaveCopyAs(p)
    if not os.path.exists(p):
        raise RuntimeError(f"Solid Edge reported success but {p} was not written")
    return {"document": safe(d, "Name"), "path": p, "bytes": os.path.getsize(p),
            "seconds": round(time.time() - t, 2), **extra}


IMAGE_FORMATS = {".png": "PNG", ".jpg": "JPEG", ".bmp": "BMP", ".tif": "TIFF"}
# Save As PDF marks the active draft changed every time (a draft in the background stays clean, but then only its
# active sheet is written); DXF export, SheetWindow.SaveAsImage (sheet without its background) and reads do not.
PDF_DIRTY_NOTE = ("Solid Edge marks a draft as changed when it writes a PDF of it (nothing in the drawing "
                  "changed); the draft now has unsaved changes")


def _export_image(app, d, p: str, ext: str) -> dict:
    """A picture of the document as se_screenshot takes it (a model's current view fitted to the window, or the
    offscreen render while Solid Edge is minimized; a draft's active sheet), written in the format of ext.
    Document.SaveCopyAs is no use here: for an image extension it writes a Solid Edge file under that name and
    marks the document changed."""
    from PIL import Image

    png, meta = screenshot(app, safe(d, "Name"), max_size=2048)
    im = Image.open(io.BytesIO(png)).convert("RGB")
    if os.path.exists(p):
        os.remove(p)
    im.save(p, IMAGE_FORMATS[ext])
    out = {"image": {"width": im.width, "height": im.height,
                     **{k: meta[k] for k in ("view", "renderer", "sheet") if k in meta}}}
    if meta.get("note"):
        out["note"] = meta["note"]
    return out


def _export_draft_pdf(app, d, p: str) -> dict:
    """A PDF with a page per working sheet. Solid Edge exports every sheet only from the active document, so a
    draft in the background is brought to the front for the export and the active document is put back."""
    import pypdfium2 as pdfium

    from solid_edge_mcp.draft_ops import _working_sheets

    def clear():
        if os.path.exists(p):   # exporting onto an existing file can raise a modal "overwrite?" dialog
            os.remove(p)

    was_dirty = bool(safe(d, "Dirty"))
    clear()
    try:
        with quiet(app), pdf_all_sheets(app):
            d.SaveCopyAs(p)
    except Exception:  # noqa: BLE001
        prev = safe(app, "ActiveDocument")
        clear()
        with quiet(app):
            try:
                try:
                    d.Activate()
                    with pdf_all_sheets(app):
                        d.SaveCopyAs(p)
                finally:
                    if prev is not None:
                        prev.Activate()
            except Exception:  # noqa: BLE001
                clear()
                d.SaveCopyAs(p)   # the active sheet only; said below
    if not os.path.exists(p):
        return {}
    pdf = pdfium.PdfDocument(p)
    try:
        pages = len(pdf)
    finally:
        pdf.close()
    sheets = len(_working_sheets(d))
    out = {"pages": pages}
    if pages < sheets:
        out["warning"] = (f"the PDF holds {pages} of the {sheets} sheets (the active sheet "
                          f"{safe(d.ActiveSheet, 'Name')!r}): Solid Edge did not export the others. Make the draft "
                          "the active document (se_document action 'activate') and export again")
    if not was_dirty and safe(d, "Dirty"):
        out["note"] = PDF_DIRTY_NOTE
    return out


def close_document(app, document=None, save: bool = False, discard_changes: bool = False) -> dict:
    d = resolve_document(app, document)
    name, dirty = safe(d, "Name"), bool(safe(d, "Dirty"))
    if save and not safe(d, "Path"):
        raise ValueError(f"{name} has never been saved; use se_document action 'save' with a path first")
    if dirty and not save and not discard_changes:
        raise ValueError(f"{name} has unsaved changes. Pass save=true to save them or discard_changes=true to lose "
                         "them (ask the user first if this is their document).")
    with quiet(app):
        d.Close(bool(save))
    return {"closed": name, "saved": bool(save and dirty), "discarded_changes": bool(dirty and not save),
            "open_documents": [safe(app.Documents.Item(i), "Name") for i in range(1, app.Documents.Count + 1)]}


# ---------------------------------------------------------------- file properties
# searched in this order for a property name; anything not found is a custom property
STANDARD_SETS = ("SummaryInformation", "ProjectInformation", "DocumentSummaryInformation",
                 "ExtendedSummaryInformation", "MechanicalModeling")


def set_properties(app, document=None, properties: dict | None = None) -> dict:
    """Set file properties by name (Title, Author, Document Number, Revision, Project Name, ... or any custom
    one); `None` deletes a custom property. "Set/Name" picks the set explicitly. Properties.Save() only commits
    them to the open document (it becomes dirty; the file changes when the document is saved)."""
    if not properties:
        raise ValueError("properties is empty: give {name: value}")
    d = resolve_document(app, document)
    P = d.Properties
    sets = {safe(ps, "Name"): ps for _, ps in items(P)}
    lower = {k.lower(): k for k in sets}
    changed, touched = [], set()

    def find(set_name, prop):   # fresh collection each time: a Delete leaves the old one with a stale Count
        for _, p in items(P.Item(set_name)):
            if (safe(p, "Name") or "").lower() == prop.lower():
                return p
        return None

    with quiet(app):
        for key, value in properties.items():
            set_name, prop = None, key
            head, sep, tail = key.partition("/")
            if sep and head.lower() in lower:
                set_name, prop = lower[head.lower()], tail
            target = None
            if set_name is None:
                for sn in STANDARD_SETS:
                    if sn in sets:
                        target = find(sn, prop)
                        if target is not None:
                            set_name = sn
                            break
                if set_name is None:
                    set_name = "Custom"
                    target = find("Custom", prop) if "Custom" in sets else None
            else:
                target = find(set_name, prop)
            if set_name not in sets:
                raise ValueError(f"{safe(d, 'Name')} has no {set_name} property set")
            if value is None:
                if set_name != "Custom":
                    raise ValueError(f"{key}: only custom properties can be deleted (set it to \"\" instead)")
                if target is not None:
                    target.Delete()
                    changed.append({"set": set_name, "name": prop, "deleted": True})
                    touched.add(set_name)
                continue
            if isinstance(value, bool):
                value = bool(value)
            elif isinstance(value, (int, float)):
                value = value if set_name == "Custom" else str(value)
            else:
                value = str(value)
            if target is None:
                if set_name != "Custom":
                    raise ValueError(f"{set_name} has no property {prop!r}; standard names: "
                                     f"{[safe(p, 'Name') for _, p in items(sets[set_name])]}")
                P.Item("Custom").Add(prop, value)
            else:
                try:
                    target.Value = value
                except Exception as e:  # noqa: BLE001
                    raise ValueError(f"{set_name}/{prop} cannot be set ({e.__class__.__name__}); it is probably "
                                     "maintained by Solid Edge") from None
                got = safe(target, "Value")
                if str(got) != str(value):
                    raise ValueError(f"{set_name}/{prop} is read-only (still {got!r})")
            changed.append({"set": set_name, "name": prop, "value": jsonable(value)})
            touched.add(set_name)
        P.Save()
        if safe(d, "Type") == 2:   # drafts cache property text (title block); refresh it
            try:
                d.UpdatePropertyTextCacheAndDisplay()
            except Exception:  # noqa: BLE001
                pass
    fresh = {safe(ps, "Name"): ps for _, ps in items(d.Properties)}   # a deleted property leaves `sets` stale
    out = {"document": safe(d, "Name"), "changed": changed, "dirty": safe(d, "Dirty"),
           "property_sets": {sn: {safe(p, "Name"): jsonable(safe(p, "Value")) for _, p in items(fresh[sn])
                                  if safe(p, "Value") not in (None, "")} for sn in sorted(touched) if sn in fresh},
           "note": "the properties are in the open document; save it (se_document action 'save') to keep them"}
    if safe(d, "Type") == 2:
        out["note"] += "; the title block shows them through property text such as %{Title}"
    return out


# ---------------------------------------------------------------- screenshot
def _crop_and_scale(png: bytes, max_size: int, margin: float = 0.04) -> bytes:
    from PIL import Image, ImageChops

    im = Image.open(io.BytesIO(png)).convert("RGB")
    bg = Image.new("RGB", im.size, im.getpixel((2, 2)))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 12 else 0)
    box = diff.getbbox()
    if box:
        w, h = box[2] - box[0], box[3] - box[1]
        m = int(max(w, h) * margin) + 4
        im = im.crop((max(0, box[0] - m), max(0, box[1] - m), min(im.width, box[2] + m), min(im.height, box[3] + m)))
    im.thumbnail((max_size, max_size))
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def _png_target(save_to: str | None, overwrite: bool) -> str | None:
    """The absolute .png path a screenshot is written to, checked before anything is rendered. Only .png files
    are written, and an existing file is replaced only on request."""
    if not save_to:
        return None
    p = _abs(save_to)
    if os.path.splitext(p)[1].lower() != ".png":
        raise ValueError(f"save_to must be a .png file path (got {os.path.basename(p)!r})")
    if os.path.exists(p) and not overwrite:
        raise ValueError(f"{p} exists; pass overwrite=true to replace it")
    return p


def _save_png(png: bytes, meta: dict, target: str | None) -> None:
    if target:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        Path(target).write_bytes(png)
        meta["saved_to"] = target


def _draft_screenshot(d, max_size: int, target: str | None, sheet=None) -> tuple[bytes, dict]:
    """A draft sheet, rendered from a temporary PDF export with pypdfium2. Unlike SheetWindow.SaveAsImage this
    works while Solid Edge is minimized and doesn't touch the window or the active document. The PDF holds one
    page per working sheet when Solid Edge's "sheets to save" option can be set to all sheets; otherwise only the
    active sheet, and then the wanted sheet is made active for the export and the active sheet is put back."""
    import pypdfium2 as pdfium

    from solid_edge_mcp.draft_ops import _sheet, _working_sheets

    app = d.Application
    was_dirty = bool(safe(d, "Dirty"))
    sh = _sheet(d, sheet)
    want = safe(sh, "Name")
    names = [safe(x, "Name") for x in _working_sheets(d)]
    size = max(128, min(int(max_size), 2048))
    # a fresh folder: exporting onto an existing file can raise a modal "overwrite?" dialog
    tmpdir = tempfile.mkdtemp(prefix="se_mcp_")

    def render(path, page_no):
        pdf = pdfium.PdfDocument(path)
        try:
            page = pdf[page_no]
            w, h = page.get_size()
            scale = max(1.0, min(8.0, 2.0 * size / max(w, h)))
            buf = io.BytesIO()
            page.render(scale=scale).to_pil().save(buf, "PNG")
            return buf.getvalue()
        finally:
            pdf.close()

    def pages(path):
        pdf = pdfium.PdfDocument(path)
        try:
            return len(pdf)
        finally:
            pdf.close()

    try:
        tmp = os.path.join(tmpdir, "sheets.pdf")
        try:
            with quiet(app), pdf_all_sheets(app):
                d.SaveCopyAs(tmp)
        except Exception:  # noqa: BLE001
            # exporting every sheet fails while the draft is not the active document: the active sheet alone works
            tmp = os.path.join(tmpdir, "active.pdf")
            with quiet(app):
                d.SaveCopyAs(tmp)
        n = pages(tmp)
        active = safe(d.ActiveSheet, "Name")
        if n == len(names) and want in names:
            raw = render(tmp, names.index(want))
        elif n == 1 and want == active:
            raw = render(tmp, 0)
        else:
            # only the active sheet was exported: show the wanted one for a second export, then go back
            prev = d.ActiveSheet
            one = os.path.join(tmpdir, "sheet.pdf")
            with quiet(app):
                try:
                    sh.Activate()
                    d.SaveCopyAs(one)
                finally:
                    prev.Activate()
            if pages(one) != 1:
                raise RuntimeError(f"could not find the page of sheet {want!r} in the PDF export ({pages(one)} "
                                   f"pages for {len(names)} sheets); make it the active sheet (se_sheet action "
                                   "'edit', activate=true) and take the screenshot without sheet")
            raw = render(one, 0)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    png = _crop_and_scale(raw, size, margin=0.01)
    meta = {"document": safe(d, "Name"), "sheet": want, "bytes": len(png)}
    if not was_dirty and safe(d, "Dirty"):
        meta["note"] = "the picture is made from a PDF export: " + PDF_DIRTY_NOTE
    _save_png(png, meta, target)
    return png, meta


# ---------------------------------------------------------------- offscreen model screenshots
MAX_RENDER_PARTS = 300
BREP_EDGE_BUDGET = 1500  # per screenshot; ~3 s of COM calls
TINY = (320, 240)  # a window capture smaller than this means Solid Edge is minimized


def _part_geometry(pd, cache: dict):
    """(triangles, edge polylines) of a part document in its own coordinates (meters), cached per document. The
    triangles come from an STL copy (Body.GetFacetData rejects every argument layout from pywin32); its units are
    whatever the STL export options say, so it is scaled onto the body's range."""
    key = safe(pd, "FullName") or safe(pd, "Name")
    if key in cache:
        return cache[key]
    from solid_edge_mcp import render

    tris, edges = [], []
    # a model without a usable solid (surfaces/construction only) raises on .Body: skip it, keep the others
    bodies = [b for b in (safe(m, "Body") for _, m in items(pd.Models)) if b is not None]         if safe(pd, "Models") is not None else []
    if bodies:
        # a path that doesn't exist yet (an existing file makes Solid Edge ask "overwrite?" in a modal dialog), and
        # alerts off as a second guard
        tmpdir = tempfile.mkdtemp(prefix="se_mcp_")
        tmp = os.path.join(tmpdir, "model.stl")
        try:
            with quiet(pd.Application):
                pd.SaveCopyAs(tmp)
            raw = render.read_stl(Path(tmp).read_bytes())
        finally:  # the export also writes model.log next to the STL
            shutil.rmtree(tmpdir, ignore_errors=True)
        lo, hi = [1e30] * 3, [-1e30] * 3
        for b in bodies:
            with contextlib.suppress(Exception):
                mn, mx = b.GetRange()
                lo = [min(x, y) for x, y in zip(lo, mn)]
                hi = [max(x, y) for x, y in zip(hi, mx)]
        if raw and hi[0] > lo[0]:
            (sl, sh) = render.bounds([p for t in raw for p in t])
            ext = [h - l for h, l in zip(hi, lo)]
            sext = [h - l for h, l in zip(sh, sl)]
            k = max(range(3), key=lambda i: ext[i])
            sc = ext[k] / sext[k] if sext[k] else 1.0
            off = [lo[i] - sl[i] * sc for i in range(3)]
            tris = [tuple(tuple(p[i] * sc + off[i] for i in range(3)) for p in t) for t in raw]
            tol = max(1e-6, math.dist(lo, hi) / 1500)
            # exact B-rep edges cost two COM calls each (~2 ms); past the budget, take crease edges from the mesh
            n_edges = 0
            for b in bodies:
                with contextlib.suppress(Exception):
                    n_edges += b.Edges(1).Count
            left = cache.setdefault("_brep_edge_budget", BREP_EDGE_BUDGET)
            if n_edges > left:
                cache["_mesh_edge_parts"] = cache.get("_mesh_edge_parts", 0) + 1
                edges = render.feature_edges(tris)
                bodies = []
            else:
                cache["_brep_edge_budget"] = left - n_edges
            for b in bodies:
                try:
                    body_edges = list(items(b.Edges(1)))
                except Exception:  # noqa: BLE001
                    continue
                for _, e in body_edges:
                    with contextlib.suppress(Exception):
                        n, pts, _ = e.GetStrokeData(tol, 0, [0.0], [0.0])
                        edges.append([tuple(pts[3 * i:3 * i + 3]) for i in range(n)])
    cache[key] = (tris, edges)
    return cache[key]


def _xf(chain, p):
    for m in reversed(chain):  # innermost occurrence first
        p = (p[0] * m[0] + p[1] * m[4] + p[2] * m[8] + m[12], p[0] * m[1] + p[1] * m[5] + p[2] * m[9] + m[13],
             p[0] * m[2] + p[1] * m[6] + p[2] * m[10] + m[14])
    return p


def _hidden_note(d) -> str | None:
    """Why an assembly image may be empty or incomplete: hidden (Visible = False) top-level components."""
    if safe(d, "Type") not in ASSEMBLY_LIKE:
        return None
    total = hidden = 0
    for _, o in items(d.Occurrences):
        total += 1
        hidden += safe(o, "Visible") is False
    if total == 0:
        return "the assembly has no components"
    if hidden == total:
        return (f"all {total} components are hidden (Visible = False), so there is nothing to show; they have to be "
                "shown in Solid Edge first")
    if hidden:
        return f"{hidden} of {total} top-level components are hidden and not shown"
    return None


def _model_scene(d):
    """meshes [(triangles, rgb)] and edges for a part or a (nested) assembly, in model coordinates."""
    from solid_edge_mcp import render

    cache, colors, meshes, edges, note = {}, {}, [], [], {"parts": 0}

    def color(key):
        return colors.setdefault(key, render.PALETTE[len(colors) % len(render.PALETTE)])

    def walk(asm, chain):
        for _, o in items(asm.Occurrences):
            if note["parts"] >= MAX_RENDER_PARTS:
                note["truncated"] = True
                return
            if safe(o, "Visible") is False:
                continue
            od = safe(o, "OccurrenceDocument")
            if od is None:
                continue
            m = list(o.GetMatrix())
            if safe(od, "Type") in ASSEMBLY_LIKE:
                walk(od, chain + [m])
            elif safe(od, "Type") in PART_LIKE:
                tris, eds = _part_geometry(od, cache)
                c = chain + [m]
                meshes.append(([tuple(_xf(c, p) for p in t) for t in tris], color(safe(od, "FullName"))))
                edges.extend([_xf(c, p) for p in pl] for pl in eds)
                note["parts"] += 1

    t = safe(d, "Type")
    if t in PART_LIKE:
        tris, eds = _part_geometry(d, cache)
        meshes.append((tris, render.PALETTE[0]))
        edges.extend(eds)
    elif t in ASSEMBLY_LIKE:
        walk(d, [])
    else:
        raise ValueError(f"{safe(d, 'Name')}: model screenshots need a part or an assembly")
    note["mesh_edge_parts"] = cache.get("_mesh_edge_parts", 0)
    if not any(m[0] for m in meshes):
        raise ValueError(f"{safe(d, 'Name')}: {_hidden_note(d) or 'there is no geometry to show yet'}")
    return meshes, edges, note


def _model_screenshot(d, view: str, max_size: int, reason: str) -> tuple[bytes, dict]:
    from solid_edge_mcp import render

    v = (view or "iso").lower()
    meta_view = v
    if v == "current":
        v, meta_view = "iso", "iso (the current camera can't be read while Solid Edge is minimized)"
    if v not in render.VIEWS:
        raise ValueError(f"view must be current or one of {sorted(render.VIEWS)}")
    t = time.time()
    meshes, edges, note = _model_scene(d)
    png = render.render(meshes, edges, v, max(256, min(int(max_size), 2048)))
    png = _crop_and_scale(png, max(128, min(int(max_size), 2048)))
    meta = {"document": safe(d, "Name"), "view": meta_view, "renderer": "model", "reason": reason,
            "triangles": sum(len(m[0]) for m in meshes), "seconds": round(time.time() - t, 2), "bytes": len(png)}
    if note["mesh_edge_parts"]:
        meta["edges"] = (f"approximated from the mesh for {note['mesh_edge_parts']} part(s) (too many exact edges to "
                         "read quickly)")
    if safe(d, "Type") in ASSEMBLY_LIKE:
        meta["parts_drawn"] = note["parts"]
        notes = [f"only the first {MAX_RENDER_PARTS} part occurrences were drawn"] if note.get("truncated") else []
        hidden = _hidden_note(d)
        if hidden:
            notes.append(hidden)
        if notes:
            meta["note"] = "; ".join(notes)
    return png, meta


def _same_document(a, b) -> bool:
    return safe(a, "FullName") == safe(b, "FullName") and safe(a, "Name") == safe(b, "Name")


def _minimized(app) -> bool:
    try:
        import win32gui
        return bool(win32gui.IsIconic(int(app.hWnd)))
    except Exception:  # noqa: BLE001
        return False


def screenshot(app, document=None, view: str = "current", fit: bool = True, max_size: int = 1024,
               restore_view: bool = True, save_to: str | None = None, sheet=None,
               renderer: str = "auto", overwrite: bool = False) -> tuple[bytes, dict]:
    """renderer: "window" = Solid Edge's own viewport image (needs the window on screen); "model" = offscreen
    render of the exported geometry (works while minimized; flat shading + edges); "auto" = window, falling back to
    model when Solid Edge is minimized. A document in the background is captured from its own window, which is
    enlarged for the capture; it is not brought to the front (activating documents back and forth marks an open
    draft as changed)."""
    if renderer not in ("auto", "window", "model"):
        raise ValueError("renderer must be auto, window or model")
    target = _png_target(save_to, overwrite)
    d = resolve_document(app, document)
    if safe(d, "Type") == 2:
        return _draft_screenshot(d, max_size, target, sheet)
    if renderer == "model" or (renderer == "auto" and _minimized(app)):
        png, meta = _model_screenshot(d, view, max_size,
                                      "requested" if renderer == "model" else "Solid Edge is minimized")
    else:
        active = safe(app, "ActiveDocument")
        if active is not None and _same_document(active, d):
            png, meta = _window_screenshot(d, app.ActiveWindow, view, fit, max_size, restore_view, renderer)
        else:
            png, meta = _background_screenshot(app, d, active, view, fit, max_size, restore_view, renderer)
    _save_png(png, meta, target)
    return png, meta


BACKGROUND_SIZE = (1280, 960)   # a background window is made at least this big for the capture


def _background_screenshot(app, d, active, view, fit, max_size, restore_view, renderer) -> tuple[bytes, dict]:
    """Capture a document that is not the active one from its own window."""
    win = None
    with contextlib.suppress(Exception):
        win = d.Windows.Item(1)
    if win is None or safe(win, "View") is None:
        # no window of its own to draw in: bring it to the front and put the active document back
        d.Activate()
        try:
            return _window_screenshot(d, app.ActiveWindow, view, fit, max_size, restore_view, renderer)
        finally:
            if active is not None:
                with contextlib.suppress(Exception):
                    active.Activate()
    size = (safe(win, "Width"), safe(win, "Height"))
    grown = False
    if all(isinstance(c, (int, float)) for c in size) and (size[0] < BACKGROUND_SIZE[0] or size[1] < BACKGROUND_SIZE[1]):
        with contextlib.suppress(Exception):
            win.Width, win.Height = max(size[0], BACKGROUND_SIZE[0]), max(size[1], BACKGROUND_SIZE[1])
            grown = True
    try:
        return _window_screenshot(d, win, view, fit, max_size, restore_view, renderer)
    finally:
        if grown:
            with contextlib.suppress(Exception):
                win.Width, win.Height = size


def _model_box(d):
    """((x0, y0, z0), (x1, y1, z1)) of the bodies of a part or the occurrences of an assembly, or None."""
    boxes = []
    try:
        if safe(d, "Type") in ASSEMBLY_LIKE:
            for i, o in items(d.Occurrences):
                if i > 2000:
                    break
                with contextlib.suppress(Exception):
                    boxes.append(o.GetRangeBox())
        else:
            for _, m in items(d.Models):
                with contextlib.suppress(Exception):
                    boxes.append(m.Body.GetRange())
    except Exception:  # noqa: BLE001
        return None
    boxes = [b for b in boxes if b and len(b) == 2]
    if not boxes:
        return None
    lo = tuple(min(b[0][k] for b in boxes) for k in range(3))
    hi = tuple(max(b[1][k] for b in boxes) for k in range(3))
    return (lo, hi) if any(hi[k] - lo[k] > 1e-9 for k in range(3)) else None


def _viewport_content(v):
    """((width, height), box of what is drawn or None) of the viewport as it is now."""
    from PIL import Image, ImageChops

    fd, tmp = tempfile.mkstemp(suffix=".png", prefix="se_mcp_")
    os.close(fd)
    try:
        v.SaveAsImage(tmp)
        with Image.open(tmp) as f:
            im = f.convert("RGB")
    finally:
        with contextlib.suppress(OSError):
            os.remove(tmp)
    bg = Image.new("RGB", im.size, im.getpixel((2, 2)))
    return im.size, ImageChops.difference(im, bg).convert("L").point(lambda q: 255 if q > 12 else 0).getbbox()


def _fit_by_camera(d, v) -> bool:
    """Fit the model in the viewport by setting the camera. View.Fit() marks the document changed; SetCamera
    does not. The camera's scale is in pixels per meter up to a factor that is not known beforehand, so the scale
    is corrected from what a capture shows. False when it can't be done (perspective view, nothing to fit)."""
    cam = list(v.GetCamera())
    box = _model_box(d)
    if box is None or len(cam) < 11 or cam[9] or not any(abs(c) > 0 for c in cam[:9]):
        return False
    lo, hi = box
    centre = [(lo[k] + hi[k]) / 2 for k in range(3)]
    diag = math.dist(lo, hi)
    look = [cam[k] - cam[3 + k] for k in range(3)]
    dist = math.sqrt(sum(c * c for c in look))
    if dist < 1e-12:
        return False
    back = max(dist, 2 * diag)
    cam[0:3] = [centre[k] + look[k] / dist * back for k in range(3)]
    cam[3:6] = centre
    size, _ = _viewport_content(v)
    scale = 0.5 * min(size) / diag
    for _ in range(8):
        cam[10] = scale
        v.SetCamera(*cam)
        (w, h), bb = _viewport_content(v)
        if bb is None or bb[0] <= 1 or bb[1] <= 1 or bb[2] >= w - 1 or bb[3] >= h - 1:
            scale *= 0.5   # cut off by the window (or filling it): zoom out
            continue
        f = 0.9 * min(w / (bb[2] - bb[0]), h / (bb[3] - bb[1]))
        if 0.85 < f < 1.2:
            return True
        scale *= f
    return False


def _window_screenshot(d, win, view: str, fit: bool, max_size: int, restore_view: bool,
                       renderer: str) -> tuple[bytes, dict]:
    """Capture the viewport of win, a window of d."""
    v = safe(win, "View")
    if v is None:
        raise ValueError(f"{safe(d, 'Name')} has no model view to capture")
    cam = None
    with contextlib.suppress(Exception):
        cam = tuple(v.GetCamera())
    live = cam is not None and any(abs(c) > 0 for c in cam[:9])
    if not live and renderer == "auto":
        # no live viewport (minimized): don't touch the user's view at all
        return _model_screenshot(d, view, max_size, "Solid Edge is minimized")
    was_dirty = bool(safe(d, "Dirty"))
    try:
        if view and view.lower() != "current":
            name = NAMED_VIEWS.get(view.lower())
            if not name:
                raise ValueError(f"view must be current or one of {sorted(set(NAMED_VIEWS))}")
            v.ApplyNamedView(name)
        if fit and (was_dirty or not _fit_by_camera(d, v)):
            v.Fit()   # marks the document changed, so a saved document is fitted by camera where possible
        fd, tmp = tempfile.mkstemp(suffix=".png", prefix="se_mcp_")
        os.close(fd)
        try:
            v.SaveAsImage(tmp)
            raw = Path(tmp).read_bytes()
        finally:
            with contextlib.suppress(OSError):
                os.remove(tmp)
    finally:
        if restore_view and live:  # never "restore" an all-zero camera: SetCamera accepts it and wrecks the view
            with contextlib.suppress(Exception):
                v.SetCamera(*cam)
    from PIL import Image

    w, h = Image.open(io.BytesIO(raw)).size
    if renderer == "auto" and (w < TINY[0] or h < TINY[1]):
        return _model_screenshot(d, view, max_size, f"the Solid Edge window is too small ({w}x{h})")
    png = _crop_and_scale(raw, max(128, min(int(max_size), 2048)))
    meta = {"document": safe(d, "Name"), "view": view, "renderer": "window", "bytes": len(png)}
    notes = [_hidden_note(d)]
    if not was_dirty and safe(d, "Dirty"):
        notes.append("fitting the view marked the document as changed (nothing in the model changed); pass "
                     "fit=false or renderer=\"model\" to avoid that")
    notes = [n for n in notes if n]
    if notes:
        meta["note"] = "; ".join(notes)
    return png, meta


# ---------------------------------------------------------------- python escape hatch
class PythonScriptError(Exception):
    """The se_run_python code raised: reported as a tool error with the script's traceback."""


def run_python(app, code: str) -> dict:
    """Execute Python on the COM thread with `app`, `doc` (active document or None), `enum(name)` -> value,
    `enum_name(type, value)`, `math`. Assign `result` to return a value; print() output is captured."""
    from solid_edge_mcp import inspect_ops, model_ops

    g = {"app": app, "doc": safe(app, "ActiveDocument") if safe(app.Documents, "Count") else None,
         "enum": api_docs.enum_value, "enum_name": api_docs.enum_name, "math": math,
         "inspect_ops": inspect_ops, "model_ops": model_ops, "result": None, "__name__": "__se_mcp__"}
    buf = io.StringIO()
    with quiet(app), contextlib.redirect_stdout(buf):
        try:
            exec(compile(code, "<se_run_python>", "exec"), g)  # noqa: S102 - explicit, user-approved escape hatch
        except Exception as e:  # noqa: BLE001
            from solid_edge_mcp.com_worker import error_text

            # the script's own frames only: the first frame is this function (a path inside the server)
            tb = e.__traceback__.tb_next if e.__traceback__ is not None else None
            where = "".join(traceback.format_tb(tb, limit=6))[-4000:].rstrip()
            said = buf.getvalue()[-2000:].rstrip()
            raise PythonScriptError(error_text(e) + (f"\n{where}" if where else "")
                                    + (f"\nprinted before the error:\n{said}" if said else "")) from e
    out = buf.getvalue()
    return {"result": jsonable(g.get("result")), "stdout": out[-20000:] if out else ""}
