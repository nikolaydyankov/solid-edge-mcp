"""Document lifecycle (new/open/activate/save/export/close), viewport screenshots and the Python escape hatch.
All functions run on the COM worker thread and take the Application as first argument."""
from __future__ import annotations

import contextlib
import io
import math
import os
import tempfile
import time
import traceback
from pathlib import Path

from solid_edge_mcp import api_docs
from solid_edge_mcp.inspect_ops import DOC_TYPES, doc_brief, jsonable, resolve_document, safe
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
def new_document(app, kind: str = "part", template: str | None = None) -> dict:
    if kind not in PROGIDS:
        raise ValueError(f"kind must be one of {sorted(PROGIDS)}")
    with quiet(app):
        d = app.Documents.Add(PROGIDS[kind], _abs(template)) if template else app.Documents.Add(PROGIDS[kind])
    out = doc_brief(app, d)
    mm = safe(d, "ModelingMode")
    if mm is not None:
        out["modeling_mode"] = api_docs.enum_name("ModelingModeConstants", mm)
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
                                 "use se_export for other formats")
            if os.path.exists(p) and not overwrite:
                raise ValueError(f"{p} exists; pass overwrite=true to replace it")
            os.makedirs(os.path.dirname(p), exist_ok=True)
            d.SaveAs(p)
        else:
            if not safe(d, "Path"):
                raise ValueError(f"{safe(d, 'Name')} has never been saved; give a path")
            d.Save()
    return doc_brief(app, d)


def export_document(app, document=None, path: str = "", overwrite: bool = False) -> dict:
    d = resolve_document(app, document)
    p = _abs(path)
    ext = Path(p).suffix.lower()
    if ext not in EXPORT_EXT:
        raise ValueError(f"Unsupported export extension {ext!r}; supported: {sorted(EXPORT_EXT)}")
    if safe(d, "Type") == 2 and ext in IMAGE_EXT:
        raise ValueError("Drafts can't be exported as images (Solid Edge writes a .dft under that name); use "
                         "se_screenshot with save_to, or export .pdf/.dxf/.dwg")
    if os.path.exists(p) and not overwrite:
        raise ValueError(f"{p} exists; pass overwrite=true to replace it")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    t = time.time()
    with quiet(app):
        d.SaveCopyAs(p)
    if not os.path.exists(p):
        raise RuntimeError(f"Solid Edge reported success but {p} was not written")
    return {"document": safe(d, "Name"), "path": p, "bytes": os.path.getsize(p), "seconds": round(time.time() - t, 2)}


def close_document(app, document=None, save: bool = False, discard_changes: bool = False) -> dict:
    d = resolve_document(app, document)
    name, dirty = safe(d, "Name"), bool(safe(d, "Dirty"))
    if save and not safe(d, "Path"):
        raise ValueError(f"{name} has never been saved; use se_save_document with a path first")
    if dirty and not save and not discard_changes:
        raise ValueError(f"{name} has unsaved changes. Pass save=true to save them or discard_changes=true to lose "
                         "them (ask the user first if this is their document).")
    with quiet(app):
        d.Close(bool(save))
    return {"closed": name, "saved": bool(save and dirty), "discarded_changes": bool(dirty and not save),
            "open_documents": [safe(app.Documents.Item(i), "Name") for i in range(1, app.Documents.Count + 1)]}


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


def _save_png(png: bytes, meta: dict, save_to: str | None) -> None:
    if save_to:
        p = _abs(save_to)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        Path(p).write_bytes(png)
        meta["saved_to"] = p


def _draft_screenshot(d, win, fit: bool, max_size: int, save_to: str | None, sheet=None) -> tuple[bytes, dict]:
    """A draft sheet, rendered from a temporary PDF export (one page per working sheet) with pypdfium2. Unlike
    SheetWindow.SaveAsImage this works while Solid Edge is minimized and doesn't touch the window or the active
    sheet."""
    import pypdfium2 as pdfium

    from solid_edge_mcp.draft_ops import _sheet, _working_sheets

    target = _sheet(d, sheet)
    names = [safe(s, "Name") for s in _working_sheets(d)]
    page_no = names.index(safe(target, "Name")) if safe(target, "Name") in names else 0
    fd, tmp = tempfile.mkstemp(suffix=".pdf", prefix="se_mcp_")
    os.close(fd)
    try:
        with quiet(d.Application):
            d.SaveCopyAs(tmp)
        pdf = pdfium.PdfDocument(tmp)
        try:
            if page_no >= len(pdf):
                page_no = 0
            page = pdf[page_no]
            w, h = page.get_size()
            scale = max(1.0, min(8.0, 2.0 * max(128, min(int(max_size), 2048)) / max(w, h)))
            im = page.render(scale=scale).to_pil()
            buf = io.BytesIO()
            im.save(buf, "PNG")
            raw = buf.getvalue()
        finally:
            pdf.close()
    finally:
        with contextlib.suppress(OSError):
            os.remove(tmp)
    png = _crop_and_scale(raw, max(128, min(int(max_size), 2048)), margin=0.01)
    meta = {"document": safe(d, "Name"), "sheet": safe(target, "Name"), "bytes": len(png)}
    _save_png(png, meta, save_to)
    return png, meta


def screenshot(app, document=None, view: str = "current", fit: bool = True, max_size: int = 1024,
               restore_view: bool = True, save_to: str | None = None, sheet=None) -> tuple[bytes, dict]:
    d = resolve_document(app, document)
    active = safe(app, "ActiveDocument")
    if active is None or safe(active, "FullName") != safe(d, "FullName") or safe(active, "Name") != safe(d, "Name"):
        d.Activate()
    win = app.ActiveWindow
    if safe(d, "Type") == 2:
        return _draft_screenshot(d, win, fit, max_size, save_to, sheet)
    v = safe(win, "View")
    if v is None:
        raise ValueError(f"{safe(d, 'Name')} has no model view to capture")
    cam = None
    if restore_view:
        try:
            cam = v.GetCamera()
        except Exception:  # noqa: BLE001
            cam = None
    try:
        if view and view.lower() != "current":
            name = NAMED_VIEWS.get(view.lower())
            if not name:
                raise ValueError(f"view must be current or one of {sorted(set(NAMED_VIEWS))}")
            v.ApplyNamedView(name)
        if fit:
            v.Fit()
        fd, tmp = tempfile.mkstemp(suffix=".png", prefix="se_mcp_")
        os.close(fd)
        try:
            v.SaveAsImage(tmp)
            raw = Path(tmp).read_bytes()
        finally:
            with contextlib.suppress(OSError):
                os.remove(tmp)
    finally:
        if cam is not None:
            with contextlib.suppress(Exception):
                v.SetCamera(*cam)
    png = _crop_and_scale(raw, max(128, min(int(max_size), 2048)))
    meta = {"document": safe(d, "Name"), "view": view, "bytes": len(png)}
    _save_png(png, meta, save_to)
    return png, meta


# ---------------------------------------------------------------- python escape hatch
def run_python(app, code: str) -> dict:
    """Execute Python on the COM thread with `app`, `doc` (active document or None), `enum(name)` -> value,
    `enum_name(type, value)`, `math`. Assign `result` to return a value; print() output is captured."""
    from solid_edge_mcp import inspect_ops, model_ops

    g = {"app": app, "doc": safe(app, "ActiveDocument") if safe(app.Documents, "Count") else None,
         "enum": api_docs.enum_value, "enum_name": api_docs.enum_name, "math": math,
         "inspect_ops": inspect_ops, "model_ops": model_ops, "result": None, "__name__": "__se_mcp__"}
    buf = io.StringIO()
    err = None
    with quiet(app), contextlib.redirect_stdout(buf):
        try:
            exec(compile(code, "<se_run_python>", "exec"), g)  # noqa: S102 - explicit, user-approved escape hatch
        except Exception:  # noqa: BLE001
            err = traceback.format_exc(limit=6)
    out = buf.getvalue()
    res = {"result": jsonable(g.get("result")), "stdout": out[-20000:] if out else ""}
    if err:
        res["error"] = err[-6000:]
    return res
