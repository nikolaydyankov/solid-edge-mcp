"""Draft (drawing) operations: create a drawing of a part/assembly with auto-scaled standard views, add/edit/delete
drawing views, list view geometry, add dimensions, sheets. All functions run on the COM worker thread and take the
Application as first argument.

Verified live on Solid Edge 2026 (see docs/guides/03-recipes-python.md):
* Sheet coordinates are meters on the paper, origin at the sheet's lower-left corner.
* DrawingView.GetOrigin/SetOrigin is the center of the view box; Range() is the box in sheet coordinates (it
  includes ~6.35 mm of padding on every side). Folded views stay aligned with their parent: moving one moves
  the other along the fold axis, and ScaleFactor set on the parent propagates to folded children.
* DVLine2d/DVCircle2d/DVArc2d coordinates are *model* units in the view's own 2D space (1:1, centered on the
  view); DrawingView.ViewToSheet(x, y) applies scale and position.
* Dimensions must be attached to the element's `.Reference`, not to the DV element itself; otherwise Solid Edge
  places them at the view-space coordinates on the sheet (i.e. near the sheet origin). Keypoint coordinates
  passed to AddDistanceBetweenObjects are sheet coordinates.
* AddByFold follows the draft's projection standard (the default ISO template is first-angle: folding "up" from
  a front view yields the *bottom* view). We therefore check the folded view's orientation and refold the other
  way if needed.
* Draft exports (PDF, DXF, DWG) work with Document.SaveCopyAs; SheetWindow.SaveAsImage(path, w, h) renders.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from solid_edge_mcp import api_docs
from solid_edge_mcp.doc_ops import _abs as _abs_path, new_document
from solid_edge_mcp.inspect_ops import ASSEMBLY_LIKE, doc_brief, items, resolve_document, safe
from solid_edge_mcp.model_ops import _scale, quiet

# ViewOrientationConstants
ORIENT = {"top": 1, "right": 2, "left": 3, "front": 4, "bottom": 5, "back": 6,
          "iso": 9, "isometric": 9, "iso_top_front_left": 8, "iso_top_back_right": 10, "iso_top_back_left": 7,
          "dimetric": 17, "trimetric": 25}
PRINCIPAL_VEC = {"front": (0, -1, 0), "back": (0, 1, 0), "top": (0, 0, 1), "bottom": (0, 0, -1),
                 "right": (1, 0, 0), "left": (-1, 0, 0)}
# FoldTypeConstants
FOLD = {"up": 1, "down": 2, "right": 3, "left": 4}
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}
# PaperSizeConstants (wide = landscape)
SHEET_SIZES = {"A4": 29, "A4_tall": 28, "A3": 31, "A3_tall": 30, "A2": 33, "A2_tall": 32, "A1": 35, "A1_tall": 34,
               "A0": 37, "A0_tall": 36, "ANSI_A": 13, "ANSI_A_tall": 12, "ANSI_B": 15, "ANSI_C": 17, "ANSI_D": 19}
ISO_SCALES = [50, 20, 10, 5, 2, 1, 1 / 2, 1 / 5, 1 / 10, 1 / 20, 1 / 50, 1 / 100, 1 / 200, 1 / 500, 1 / 1000]
PAD = 0.00635        # padding Solid Edge adds around a view's range (paper meters)
GAP = 0.025          # paper gap between views, room for dimensions
MARGIN = 0.015       # sheet border margin
TITLE_BAND = 0.06    # height reserved at the bottom of the sheet for the title block
DRAFT = 2


def _r(v, nd=3):
    return round(v, nd) + 0.0


def _mm(v):
    return _r(v * 1000.0)


# ---------------------------------------------------------------- resolving
def _draft(app, document):
    d = resolve_document(app, document)
    if safe(d, "Type") != DRAFT:
        raise ValueError(f"{safe(d, 'Name')} is not a draft document")
    return d


def _working_sheets(d):
    try:
        return [s for _, s in items(d.Sections.WorkingSection.Sheets)]
    except Exception:  # noqa: BLE001
        return [s for _, s in items(d.Sheets) if safe(s, "SectionType", 0) == 0]


def _sheet(d, sheet=None):
    if sheet is None or sheet == "":
        return d.ActiveSheet
    sheets = _working_sheets(d)
    if isinstance(sheet, int) or (isinstance(sheet, str) and sheet.isdigit()):
        i = int(sheet)
        if not 1 <= i <= len(sheets):
            raise ValueError(f"sheet index {i} out of range 1..{len(sheets)}")
        return sheets[i - 1]
    for s in sheets:
        if (safe(s, "Name") or "").lower() == str(sheet).lower():
            return s
    raise ValueError(f"No sheet {sheet!r}; sheets: {[safe(s, 'Name') for s in sheets]}")


def _views(sh):
    return [v for _, v in items(sh.DrawingViews)]


def _view(d, view, sheet=None):
    """A view by name ("DrawingView 555", searched on every working sheet) or by 1-based index on `sheet`."""
    if view is None or view == "":
        raise ValueError("view is required (a name from se_drawing_info, or an index on the sheet)")
    if isinstance(view, int) or (isinstance(view, str) and view.isdigit()):
        sh = _sheet(d, sheet)
        vs = _views(sh)
        i = int(view)
        if not 1 <= i <= len(vs):
            raise ValueError(f"view index {i} out of range 1..{len(vs)} on {safe(sh, 'Name')}")
        return sh, vs[i - 1]
    for sh in ([_sheet(d, sheet)] if sheet else _working_sheets(d)):
        for v in _views(sh):
            if (safe(v, "Name") or "").lower() == str(view).lower():
                return sh, v
    raise ValueError(f"No drawing view {view!r}; see se_drawing_info")


def _orientation(v):
    try:
        o = v.ViewOrientation()
        return [float(x) for x in o[:3]], [float(x) for x in o[3:6]], int(o[6])
    except Exception:  # noqa: BLE001
        return None, None, None


def _orient_name(code):
    if code is None:
        return None
    for k, c in ORIENT.items():
        if c == code and k != "isometric":
            return k
    return api_docs.enum_name("ViewOrientationConstants", code) or code


def _size(v):
    x0, y0, x1, y1 = v.Range()
    return x1 - x0, y1 - y0


def _model_size(v):
    """Model-space width/height of what the view shows (range without padding, divided by scale)."""
    w, h = _size(v)
    s = float(safe(v, "ScaleFactor", 1.0) or 1.0)
    return max(w - 2 * PAD, 1e-6) / s, max(h - 2 * PAD, 1e-6) / s


def view_brief(v, index=None, units="mm") -> dict:
    s = _scale(units)
    vv, lx, code = _orientation(v)
    x0, y0, x1, y1 = v.Range()
    ox, oy = v.GetOrigin()
    t = safe(v, "DrawingViewType")
    mw, mh = _model_size(v)
    out = {"name": safe(v, "Name"), "type": api_docs.enum_name("DrawingViewTypeConstants", t) or t,
           "orientation": _orient_name(code), "scale": _r(float(safe(v, "ScaleFactor", 1.0)), 6),
           "origin_mm": [_mm(ox), _mm(oy)], "range_mm": [_mm(x0), _mm(y0), _mm(x1), _mm(y1)],
           f"model_size_{units}": [_r(mw / s), _r(mh / s)],
           "model": safe(safe(v, "ModelLink"), "FileName"),
           "up_to_date": safe(v, "IsUpToDate"),
           "caption": safe(v, "CaptionDisplayedTextPrimary") if safe(v, "DisplayCaption") else None,
           "geometry": {k: safe(safe(v, c), "Count") for k, c in
                        (("lines", "DVLines2d"), ("circles", "DVCircles2d"), ("arcs", "DVArcs2d"))}}
    if index is not None:
        out = {"index": index, **out}
    if vv is not None:
        out["view_vector"] = [_r(x, 6) for x in vv]
    return out


def _sheet_brief(sh) -> dict:
    ss = sh.SheetSetup
    code = safe(ss, "SheetSizeOption")
    name = next((k for k, c in SHEET_SIZES.items() if c == code), None) or \
        api_docs.enum_name("PaperSizeConstants", code) or code
    return {"name": safe(sh, "Name"), "size": name, "width_mm": _mm(ss.SheetWidth), "height_mm": _mm(ss.SheetHeight),
            "background": safe(safe(sh, "Background"), "Name"), "views": safe(sh.DrawingViews, "Count"),
            "dimensions": safe(sh.Dimensions, "Count")}


def _set_sheet_size(d, sh, size: str):
    key = next((k for k in SHEET_SIZES if k.lower() == size.lower()), None)
    if key is None:
        raise ValueError(f"sheet size must be one of {list(SHEET_SIZES)}")
    sh.SheetSetup.SheetSizeOption = SHEET_SIZES[key]
    # use the template's matching background sheet (title block + border) if there is one, e.g. "A3-Sheet"
    prefix = key.split("_")[0].lower()
    try:
        for _, b in items(d.Sections.BackgroundSection.Sheets):
            if (safe(b, "Name") or "").lower().startswith(prefix + "-") or (safe(b, "Name") or "").lower() == prefix:
                sh.Background = b
                break
    except Exception:  # noqa: BLE001
        pass


# ---------------------------------------------------------------- model links & view creation
def _model_path(app, model: str) -> str:
    if any(sep in model for sep in ("\\", "/")):
        p = _abs_path(model)
    else:
        md = resolve_document(app, model)
        p = safe(md, "FullName") or ""
        if not safe(md, "Path"):
            raise ValueError(f"{model} has never been saved; save it first (drawings link to files)")
        if safe(md, "Dirty"):
            pass  # the drawing shows the saved file; caller gets a warning
    if not os.path.exists(p):
        raise ValueError(f"Model file not found: {p}")
    if Path(p).suffix.lower() not in (".par", ".psm", ".asm", ".pwd"):
        raise ValueError("model must be a .par, .psm, .asm or .pwd file")
    return p


def _link(d, path: str):
    for _, m in items(d.ModelLinks):
        if (safe(m, "FileName") or "").lower() == path.lower():
            return m
    return d.ModelLinks.Add(path)


def _add_base_view(sh, link, orientation: str, scale: float, x: float, y: float):
    code = ORIENT.get(orientation.lower())
    if code is None:
        raise ValueError(f"orientation must be one of {sorted(ORIENT)}")
    ext = Path(safe(link, "FileName") or "").suffix.lower()
    dvs = sh.DrawingViews
    if ext == ".asm":
        return dvs.AddAssemblyView(link, code, scale, x, y, 0)
    if ext == ".psm":
        return dvs.AddSheetMetalView(link, code, scale, x, y, 0)
    return dvs.AddPartView(link, code, scale, x, y, 0)


def _fold_for(parent, target: str, convention: dict) -> str:
    """Fold direction that should produce the principal view `target` from `parent`, given the projection
    convention learnt so far (third-angle guess first)."""
    vv, lx, _ = _orientation(parent)
    if vv is None:
        raise ValueError("cannot read the parent view orientation")
    up = (vv[1] * lx[2] - vv[2] * lx[1], vv[2] * lx[0] - vv[0] * lx[2], vv[0] * lx[1] - vv[1] * lx[0])
    t = PRINCIPAL_VEC[target]
    dot = lambda a, b: sum(p * q for p, q in zip(a, b))  # noqa: E731
    for direction, axis in (("up", up), ("down", tuple(-c for c in up)), ("right", lx),
                            ("left", tuple(-c for c in lx))):
        if dot(t, axis) > 0.99:
            return direction if convention.get("third_angle", True) else OPPOSITE[direction]
    raise ValueError(f"a {target} view cannot be folded from this view (it is not adjacent); add it as a separate "
                     "base view with se_add_drawing_view(model=..., orientation=...)")


def _fold(sh, parent, target: str, convention: dict, x=None, y=None):
    """Fold a principal view from parent, verifying the orientation (refolds the other way if the projection
    standard differs from the guess). Returns (view, direction)."""
    direction = _fold_for(parent, target, convention)
    for attempt in range(2):
        px, py = parent.GetOrigin()
        w, h = _size(parent)
        off = {"up": (0, h + GAP), "down": (0, -h - GAP), "right": (w + GAP, 0), "left": (-w - GAP, 0)}[direction]
        v = sh.DrawingViews.AddByFold(parent, FOLD[direction], px + off[0] if x is None else x,
                                      py + off[1] if y is None else y)
        vv, _, _ = _orientation(v)
        if vv is not None and sum(p * q for p, q in zip(vv, PRINCIPAL_VEC[target])) > 0.99:
            convention.setdefault("third_angle", True)
            return v, direction
        v.Delete()
        convention["third_angle"] = not convention.get("third_angle", True)
        direction = OPPOSITE[direction]
    raise RuntimeError(f"could not fold a {target} view from {safe(parent, 'Name')}")


def _place_beside(parent, v, direction):
    """Move a folded view next to its parent with a GAP (after scale changes)."""
    px, py = parent.GetOrigin()
    pw, ph = _size(parent)
    w, h = _size(v)
    dx = {"right": (pw + w) / 2 + GAP, "left": -(pw + w) / 2 - GAP}.get(direction, 0)
    dy = {"up": (ph + h) / 2 + GAP, "down": -(ph + h) / 2 - GAP}.get(direction, 0)
    v.SetOrigin(px + dx, py + dy)


# ---------------------------------------------------------------- layout
def _center_range_at(v, xy):
    """Move a view so that its range (not its origin, which differs for detail views) is centered at xy."""
    x0, y0, x1, y1 = v.Range()
    ox, oy = v.GetOrigin()
    v.SetOrigin(ox + xy[0] - (x0 + x1) / 2, oy + xy[1] - (y0 + y1) / 2)


def _free_spot(sh, v, near):
    """Center for view v as close as possible to `near`, on the sheet and clear of the other views and the title
    block (scanned on a 5 mm grid); falls back to the right of `near`."""
    w, h = _size(v)
    ss = sh.SheetSetup
    W, H = ss.SheetWidth, ss.SheetHeight
    nx0, ny0, nx1, ny1 = near.Range()
    ncx, ncy = (nx0 + nx1) / 2, (ny0 + ny1) / 2
    vname = safe(v, "Name")
    boxes = [x.Range() for x in _views(sh) if safe(x, "Name") != vname]
    if H > 0.15:  # typical title block in the lower right corner
        boxes.append((W - MARGIN - 0.19, 0.0, W, MARGIN + TITLE_BAND))
    g = GAP / 2
    best, step = None, 0.005
    y = MARGIN + h / 2
    while y <= H - MARGIN - h / 2 + 1e-9:
        x = MARGIN + w / 2
        while x <= W - MARGIN - w / 2 + 1e-9:
            b = (x - w / 2 - g, y - h / 2 - g, x + w / 2 + g, y + h / 2 + g)
            if all(b[2] <= o[0] or b[0] >= o[2] or b[3] <= o[1] or b[1] >= o[3] for o in boxes):
                dist = (x - ncx) ** 2 + (y - ncy) ** 2
                if best is None or dist < best[0]:
                    best = (dist, x, y)
            x += step
        y += step
    return (best[1], best[2]) if best else (nx1 + GAP + w / 2, ncy)


def _avail(sh):
    ss = sh.SheetSetup
    W, H = ss.SheetWidth, ss.SheetHeight
    band = TITLE_BAND if H > 0.15 else 0.0
    return MARGIN, MARGIN + band, W - MARGIN, H - MARGIN


def _layout(sh, base, folded: dict, extra: list, scale: float | None) -> tuple[float, list[str]]:
    """Arrange base + folded views (direction -> view) in a cross and `extra` (pictorial) views in free corner
    cells; pick a standard scale that fits the sheet unless `scale` is given. Returns (scale, warnings)."""
    warnings = []
    cell = {(0, 0): base}
    for direction, v in folded.items():
        cell[{"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}[direction]] = v
    rows_used = {r for r, _ in cell}
    cols_used = {c for _, c in cell}
    corners = [(-1, 1), (1, 1), (-1, -1), (1, -1)]
    corners.sort(key=lambda rc: (rc[0] not in rows_used) + (rc[1] not in cols_used))
    free = [rc for rc in corners if rc not in cell] + [(0, 1), (0, -1), (-1, 0), (1, 0)]
    for v in extra:
        rc = next((rc for rc in free if rc not in cell), None)
        if rc is None:
            warnings.append(f"no room in the layout grid for {safe(v, 'Name')}")
            continue
        cell[rc] = v
    rows = sorted({r for r, _ in cell})
    cols = sorted({c for _, c in cell})
    msize = {rc: _model_size(v) for rc, v in cell.items()}
    colw = {c: max(msize[rc][0] for rc in cell if rc[1] == c) for c in cols}
    rowh = {r: max(msize[rc][1] for rc in cell if rc[0] == r) for r in rows}
    x0, y0, x1, y1 = _avail(sh)
    pads_w = 2 * PAD * len(cols) + GAP * (len(cols) - 1)
    pads_h = 2 * PAD * len(rows) + GAP * (len(rows) - 1)
    fit = min((x1 - x0 - pads_w) / sum(colw.values()), (y1 - y0 - pads_h) / sum(rowh.values()))
    if scale is None:
        scale = next((s for s in ISO_SCALES if s <= fit * 1.0001), ISO_SCALES[-1])
    elif scale > fit * 1.0001:
        warnings.append(f"at scale {scale:g} the views do not fit the sheet (max {fit:.3g}); use a larger sheet "
                        "or a smaller scale")
    base.ScaleFactor = scale          # folded views follow their parent
    for v in extra:
        v.ScaleFactor = scale
    # cell sizes on paper
    cw = {c: colw[c] * scale + 2 * PAD for c in cols}
    rh = {r: rowh[r] * scale + 2 * PAD for r in rows}
    tw = sum(cw.values()) + GAP * (len(cols) - 1)
    th = sum(rh.values()) + GAP * (len(rows) - 1)
    left = x0 + max(0.0, (x1 - x0 - tw) / 2)
    top = y1 - max(0.0, (y1 - y0 - th) / 2)
    cx, acc = {}, left
    for c in cols:
        cx[c] = acc + cw[c] / 2
        acc += cw[c] + GAP
    cy, acc = {}, top
    for r in rows:
        cy[r] = acc - rh[r] / 2
        acc -= rh[r] + GAP
    base.SetOrigin(cx[0], cy[0])
    for rc, v in cell.items():
        if v is not base:
            v.SetOrigin(cx[rc[1]], cy[rc[0]])
    return scale, warnings


# ---------------------------------------------------------------- tools
def create_drawing(app, model: str, views: list[str] | None = None, sheet_size: str | None = None,
                   scale: float | None = None, template: str | None = None,
                   retrieve_dimensions: bool = False, units: str = "mm") -> dict:
    views = [v.lower() for v in (views or ["front", "top", "right", "iso"])]
    unknown = [v for v in views if v not in ORIENT]
    if unknown:
        raise ValueError(f"unknown view(s) {unknown}; use {sorted(ORIENT)}")
    principal = [v for v in views if v in PRINCIPAL_VEC]
    pictorial = [v for v in views if v not in PRINCIPAL_VEC]
    if not principal and not pictorial:
        raise ValueError("views is empty")
    path = _model_path(app, model)
    warnings = []
    md = next((d for _, d in items(app.Documents) if (safe(d, "FullName") or "").lower() == path.lower()), None)
    if md is not None and safe(md, "Dirty"):
        warnings.append(f"{safe(md, 'Name')} has unsaved changes; the drawing shows the saved file")
    info = new_document(app, "draft", template)
    d = resolve_document(app, info["name"])
    try:
        with quiet(app):
            sh = d.ActiveSheet
            if sheet_size:
                _set_sheet_size(d, sh, sheet_size)
            link = _link(d, path)
            x0, y0, x1, y1 = _avail(sh)
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            base = _add_base_view(sh, link, (principal or pictorial)[0], 1.0, cx, cy)
            folded, convention, extra = {}, {}, []
            for name in principal[1:]:
                v, direction = _fold(sh, base, name, convention)
                if direction in folded:
                    raise ValueError(f"two views fold to the {direction} of the base view")
                folded[direction] = v
            for name in (pictorial if principal else pictorial[1:]):
                extra.append(_add_base_view(sh, link, name, 1.0, cx, cy))
            used_scale, w2 = _layout(sh, base, folded, extra, scale)
            warnings += w2
            if retrieve_dimensions:
                for v in [base, *folded.values()]:
                    try:
                        v.RetrieveDimensions()
                    except Exception as e:  # noqa: BLE001
                        warnings.append(f"RetrieveDimensions failed on {safe(v, 'Name')}: {e}")
    except Exception:
        with quiet(app):
            d.Close(False)
        raise
    out = {"document": doc_brief(app, d), "model": path, "sheet": _sheet_brief(sh), "scale": used_scale,
           "projection": ("third_angle" if convention.get("third_angle", True) else "first_angle")
           if folded else None,
           "views": [view_brief(v, i, units) for i, v in enumerate(_views(sh), 1)]}
    if warnings:
        out["warnings"] = warnings
    return out


def drawing_info(app, document=None, sheet=None, units: str = "mm") -> dict:
    d = _draft(app, document)
    sheets = _working_sheets(d) if sheet is None else [_sheet(d, sheet)]
    out = {"document": safe(d, "Name"), "active_sheet": safe(d.ActiveSheet, "Name"),
           "model_links": [safe(m, "FileName") for _, m in items(d.ModelLinks)], "sheets": []}
    for sh in sheets:
        b = _sheet_brief(sh)
        b["views"] = [view_brief(v, i, units) for i, v in enumerate(_views(sh), 1)]
        b["dimensions"] = _dims(sh, units)
        out["sheets"].append(b)
    return out


def add_view(app, document=None, sheet=None, model: str | None = None, orientation: str | None = None,
             parent: str | None = None, fold: str | None = None, position=None, scale: float | None = None,
             detail_center=None, detail_radius: float | None = None, units: str = "mm") -> dict:
    """Base view (model + orientation), folded/projected view (parent + fold direction or principal orientation),
    or detail view (parent + detail_center + detail_radius, paper mm)."""
    d = _draft(app, document)
    pos = [p / 1000.0 for p in position] if position else None
    with quiet(app):
        if parent is not None:
            sh, pv = _view(d, parent, sheet)
            if detail_center is not None:
                if not detail_radius:
                    raise ValueError("detail_radius (paper mm) is required for a detail view")
                ps = float(safe(pv, "ScaleFactor", 1.0))
                s = scale or 2.0 * ps
                want = pos
                px, py = pv.GetOrigin()
                v = sh.DrawingViews.AddDetailView(pv, detail_center[0] / 1000.0, detail_center[1] / 1000.0,
                                                  detail_radius / 1000.0, s, px, py, False)
                if want is None:
                    want = _free_spot(sh, v, pv)
                _center_range_at(v, want)
            else:
                if orientation and orientation.lower() in PRINCIPAL_VEC:
                    v, direction = _fold(sh, pv, orientation.lower(), {}, *(pos or (None, None)))
                elif fold and fold.lower() in FOLD:
                    direction = fold.lower()
                    px, py = pv.GetOrigin()
                    v = sh.DrawingViews.AddByFold(pv, FOLD[direction], *(pos or (px, py)))
                else:
                    raise ValueError("with parent, give fold (up/down/left/right), a principal orientation, or "
                                     "detail_center + detail_radius")
                if pos is None:
                    _place_beside(pv, v, direction)
        else:
            sh = _sheet(d, sheet)
            if model:
                link = _link(d, _model_path(app, model))
            elif d.ModelLinks.Count:
                link = d.ModelLinks.Item(1)
            else:
                raise ValueError("model is required: this drawing has no model link yet")
            if not orientation:
                raise ValueError("orientation is required for a base view")
            if scale is None:
                vs = _views(sh)
                scale = float(safe(vs[0], "ScaleFactor", 1.0)) if vs else 1.0
            if pos is None:
                x0, y0, x1, y1 = _avail(sh)
                pos = [(x0 + x1) / 2, (y0 + y1) / 2]
            v = _add_base_view(sh, link, orientation, scale, pos[0], pos[1])
    vs = _views(sh)
    name = safe(v, "Name")
    idx = next((i for i, x in enumerate(vs, 1) if safe(x, "Name") == name), None)
    return {"sheet": safe(sh, "Name"), "view": view_brief(v, idx, units), "views_on_sheet": len(vs)}


def edit_view(app, document=None, view=None, sheet=None, position=None, scale: float | None = None,
              caption: str | None = None, show_caption: bool | None = None, units: str = "mm") -> dict:
    d = _draft(app, document)
    sh, v = _view(d, view, sheet)
    with quiet(app):
        if scale is not None:
            v.ScaleFactor = float(scale)
        if position is not None:
            v.SetOrigin(position[0] / 1000.0, position[1] / 1000.0)
        if caption is not None:
            v.CaptionDefinitionTextPrimary = caption
            if show_caption is None:
                show_caption = True
        if show_caption is not None:
            v.DisplayCaption = bool(show_caption)
    return {"sheet": safe(sh, "Name"),
            "views": [view_brief(x, i, units) for i, x in enumerate(_views(sh), 1)]}


def delete_view(app, document=None, view=None, sheet=None) -> dict:
    d = _draft(app, document)
    sh, v = _view(d, view, sheet)
    name = safe(v, "Name")
    with quiet(app):
        v.Delete()
    return {"deleted": name, "sheet": safe(sh, "Name"), "views_on_sheet": sh.DrawingViews.Count}


def update_views(app, document=None, force: bool = False) -> dict:
    d = _draft(app, document)
    updated = []
    with quiet(app):
        for sh in _working_sheets(d):
            for v in _views(sh):
                if force or not safe(v, "IsUpToDate", True):
                    (v.ForceUpdate if force else v.Update)()
                    updated.append(safe(v, "Name"))
    return {"updated": updated}


# ---------------------------------------------------------------- view geometry
KINDS = {"line": "DVLines2d", "circle": "DVCircles2d", "arc": "DVArcs2d"}


def _element(v, spec):
    if isinstance(spec, dict):
        (kind, idx), = spec.items()
    else:
        kind, _, idx = str(spec).partition(":")
    kind = kind.strip().lower()
    if kind not in KINDS:
        raise ValueError(f"element must look like 'line:3', 'circle:1' or 'arc:2' (got {spec!r})")
    coll = getattr(v, KINDS[kind])
    i = int(idx)
    if not 1 <= i <= coll.Count:
        raise ValueError(f"{kind}:{i} out of range 1..{coll.Count} in {safe(v, 'Name')}")
    return kind, coll.Item(i)


def _sheet_pt(v, x, y):
    return v.ViewToSheet(x, y)


def _geom(v, kind, e, i, s):
    out: dict[str, Any] = {"id": f"{kind}:{i}"}
    if kind == "line":
        a, b = e.GetStartPoint(), e.GetEndPoint()
        sa, sb = _sheet_pt(v, *a), _sheet_pt(v, *b)
        dx, dy = b[0] - a[0], b[1] - a[1]
        out.update(start_mm=[_mm(sa[0]), _mm(sa[1])], end_mm=[_mm(sb[0]), _mm(sb[1])],
                   length=_r(float(e.Length) / s),
                   direction="horizontal" if abs(dy) < 1e-9 else "vertical" if abs(dx) < 1e-9 else "angled")
    else:
        c = e.GetCenterPoint()
        sc = _sheet_pt(v, *c)
        out.update(center_mm=[_mm(sc[0]), _mm(sc[1])], radius=_r(float(e.Radius) / s))
        if kind == "circle":
            out["diameter"] = _r(2 * float(e.Radius) / s)
        else:
            a, b = e.GetStartPoint(), e.GetEndPoint()
            out.update(start_mm=[_mm(c) for c in _sheet_pt(v, *a)], end_mm=[_mm(c) for c in _sheet_pt(v, *b)])
    et = safe(e, "EdgeType")
    if et is not None:
        out["edge_type"] = (api_docs.enum_name("GraphicMemberEdgeTypeConstants", et) or str(et)).replace(
            "EdgeType", "").removeprefix("se").lower()
    return out


def view_geometry(app, document=None, view=None, sheet=None, kind: str | None = None, units: str = "mm",
                  limit: int = 300) -> dict:
    d = _draft(app, document)
    sh, v = _view(d, view, sheet)
    s = _scale(units)
    out: dict[str, Any] = {"view": safe(v, "Name"), "sheet": safe(sh, "Name"),
                           "note": f"positions are sheet (paper) mm; lengths/radii are model {units}"}
    n = 0
    for k, coll in KINDS.items():
        if kind and k != kind:
            continue
        rows = []
        for i, e in items(getattr(v, coll)):
            if n >= limit:
                out["truncated"] = True
                break
            try:
                rows.append(_geom(v, k, e, i, s))
            except Exception as ex:  # noqa: BLE001
                rows.append({"id": f"{k}:{i}", "error": str(ex)})
            n += 1
        out[k + "s"] = rows
    return out


# ---------------------------------------------------------------- dimensions
def _dim_brief(dm, i, s) -> dict:
    t = safe(dm, "DimensionType")
    out = {"index": i, "type": (api_docs.enum_name("DimTypeConstants", t) or t), "value": None}
    val = safe(dm, "Value")
    if val is not None:
        # angles are radians; everything else lengths
        out["value"] = _r(float(val) / s) if "Angle" not in str(out["type"]) else _r(float(val) * 57.29577951308232)
    try:
        x0, y0, x1, y1 = dm.Range()
        out["range_mm"] = [_mm(x0), _mm(y0), _mm(x1), _mm(y1)]
    except Exception:  # noqa: BLE001
        pass
    return out


def _dims(sh, units="mm"):
    s = _scale(units)
    return [_dim_brief(dm, i, s) for i, dm in items(sh.Dimensions)]


def _ref_point(kind, e):
    """A representative view-space point: line midpoint or circle/arc center."""
    if kind == "line":
        a, b = e.GetStartPoint(), e.GetEndPoint()
        return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    return tuple(e.GetCenterPoint())


def _keypoint(v, kind, e, toward=None):
    """(sheet x, sheet y, keypoint flag) used to pick an element in AddDistanceBetweenObjects. For a line the
    point is the projection of `toward` (view space) onto the segment, so Solid Edge measures perpendicular to
    the line instead of to one of its end points."""
    if kind == "line":
        a, b = e.GetStartPoint(), e.GetEndPoint()
        px, py = toward if toward is not None else ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        dx, dy = b[0] - a[0], b[1] - a[1]
        L2 = dx * dx + dy * dy or 1e-18
        t = min(1.0, max(0.0, ((px - a[0]) * dx + (py - a[1]) * dy) / L2))
        x, y = _sheet_pt(v, a[0] + t * dx, a[1] + t * dy)
        return x, y, False
    x, y = _sheet_pt(v, *e.GetCenterPoint())
    return x, y, True


def _parallel_picks(v, e1, e2, prefer_max=None):
    """Pick points on two (roughly parallel) lines at the same position along them, so the dimension measures
    straight across: the middle of their common span, or its max/min end (prefer_max True/False). Falls back to
    projecting each midpoint onto the other line when they don't overlap."""
    a1, b1 = e1.GetStartPoint(), e1.GetEndPoint()
    dx, dy = b1[0] - a1[0], b1[1] - a1[1]
    L = (dx * dx + dy * dy) ** 0.5 or 1e-12
    ux, uy = dx / L, dy / L
    along = lambda p: (p[0] - a1[0]) * ux + (p[1] - a1[1]) * uy  # noqa: E731
    a2, b2 = e2.GetStartPoint(), e2.GetEndPoint()
    lo, hi = max(0.0, min(along(a2), along(b2))), min(L, max(along(a2), along(b2)))
    if hi < lo:
        return (_keypoint(v, "line", e1, _ref_point("line", e2)), _keypoint(v, "line", e2, _ref_point("line", e1)))
    if prefer_max is None:
        t = (lo + hi) / 2
    else:   # "max" = the end with the larger x (horizontal lines) or larger y (vertical lines)
        ends = sorted([lo, hi], key=lambda q: (a1[0] + q * ux, a1[1] + q * uy)[1 if abs(ux) < 0.5 else 0])
        t = ends[1] if prefer_max else ends[0]
    p = (a1[0] + t * ux, a1[1] + t * uy)
    return _keypoint(v, "line", e1, p), _keypoint(v, "line", e2, p)


def _extreme_lines(v):
    lines = [e for _, e in items(v.DVLines2d)]
    vert = [e for e in lines if abs(e.GetStartPoint()[0] - e.GetEndPoint()[0]) < 1e-9]
    hor = [e for e in lines if abs(e.GetStartPoint()[1] - e.GetEndPoint()[1]) < 1e-9]
    if len(vert) < 2 or len(hor) < 2:
        raise ValueError(f"{safe(v, 'Name')} has no horizontal/vertical outline (use explicit elements)")
    x = lambda e: e.GetStartPoint()[0]  # noqa: E731
    y = lambda e: e.GetStartPoint()[1]  # noqa: E731
    return (min(vert, key=x), max(vert, key=x)), (min(hor, key=y), max(hor, key=y))


ORIENTATION = {"horizontal": 0, "vertical": 1}   # DimensionOrientationConstants
DEFAULT_SIDE = {"horizontal": "above", "vertical": "left"}


def _ref_sheet(v, kind, e):
    """Point Solid Edge measures TrackDistance from: the first element's start point (center for circles/arcs)."""
    return _sheet_pt(v, *(e.GetStartPoint() if kind == "line" else e.GetCenterPoint()))


def _place(v, dm, kind1, e1, orientation, side, offset):
    """Put a horizontal/vertical dimension line `offset` (paper m) outside the view's geometry on `side`."""
    x0, y0, x1, y1 = v.Range()
    x0, y0, x1, y1 = x0 + PAD, y0 + PAD, x1 - PAD, y1 - PAD
    rx, ry = _ref_sheet(v, kind1, e1)
    side = side or DEFAULT_SIDE[orientation]
    if orientation == "horizontal":   # dimension line runs horizontally, offset along y
        target = y1 + offset if side != "below" else y0 - offset
        dm.TrackDistance = target - ry
    else:
        target = x0 - offset if side != "right" else x1 + offset
        dm.TrackDistance = target - rx


def add_dimension(app, document=None, view=None, kind: str = "distance", element1=None, element2=None,
                  offset: float | None = None, sheet=None, units: str = "mm", orientation: str | None = None,
                  side: str | None = None) -> dict:
    d = _draft(app, document)
    sh, v = _view(d, view, sheet)
    D = sh.Dimensions
    s = _scale(units)
    created = []   # (dimension, kind of element1, element1, orientation)
    if orientation not in (None, "horizontal", "vertical", "aligned"):
        raise ValueError("orientation must be horizontal, vertical or aligned")
    if side not in (None, "above", "below", "left", "right"):
        raise ValueError("side must be above, below, left or right")

    def direction(e):
        a, b = e.GetStartPoint(), e.GetEndPoint()
        return "horizontal" if abs(b[1] - a[1]) < 1e-9 else "vertical" if abs(b[0] - a[0]) < 1e-9 else None

    def distance(k1, e1, k2, e2, orient=None, p1=None, p2=None):
        if p1 is None and k1 == "line" and k2 == "line":
            p1, p2 = _parallel_picks(v, e1, e2)
        x1, y1, kp1 = p1 or _keypoint(v, k1, e1, _ref_point(k2, e2))
        x2, y2, kp2 = p2 or _keypoint(v, k2, e2, _ref_point(k1, e1))
        if orient is None and k1 == "line" and k2 == "line":
            # parallel axis-aligned lines: measure across them (vertical lines -> horizontal distance)
            d1, d2 = direction(e1), direction(e2)
            if d1 and d1 == d2:
                orient = "horizontal" if d1 == "vertical" else "vertical"
        add = lambda: D.AddDistanceBetweenObjects(e1.Reference, x1, y1, 0.0, kp1,  # noqa: E731
                                                  e2.Reference, x2, y2, 0.0, kp2)
        if orient not in ORIENTATION:
            created.append((add(), k1, e1, None))
            return
        # Solid Edge picks the measuring axis from the geometry; SetOrientation fixes it when that is wrong, but
        # breaks dimensions that were already right. Check the value and try the alternatives on fresh copies.
        vs = float(safe(v, "ScaleFactor", 1.0) or 1.0)
        want = abs((x2 - x1) if orient == "horizontal" else (y2 - y1)) / vs
        for fix in (None, 1, 0):
            dm = add()
            if fix is not None:
                dm.SetOrientation(fix)
            ok = abs(float(dm.Value) - want) < 1e-7 and any(abs(c) > 0 for c in dm.Range())
            if ok:
                created.append((dm, k1, e1, orient))
                return
            dm.Delete()
        raise ValueError(f"Solid Edge would not measure a {orient} distance between these elements "
                         f"(expected {want / s:g} {units}); try orientation='aligned'")

    try:
        with quiet(app):
            if kind == "overall":
                # width above the view, height left of it, picked at the same position along both lines
                (l, r), (b, t) = _extreme_lines(v)
                distance("line", l, "line", r, "horizontal", *_parallel_picks(v, l, r, prefer_max=True))
                distance("line", b, "line", t, "vertical", *_parallel_picks(v, b, t, prefer_max=False))
            else:
                if element1 is None:
                    raise ValueError("element1 is required (e.g. 'line:3' from se_list_view_geometry)")
                k1, e1 = _element(v, element1)
                if kind == "length":
                    if k1 == "circle":
                        raise ValueError("length needs a line or arc")
                    created.append((D.AddLength(e1.Reference), k1, e1, None))
                elif kind == "diameter":
                    if k1 == "line":
                        raise ValueError("diameter needs a circle or arc")
                    created.append((D.AddCircularDiameter(e1.Reference), k1, e1, None))
                elif kind == "radius":
                    if k1 == "line":
                        raise ValueError("radius needs a circle or arc")
                    created.append((D.AddRadius(e1.Reference), k1, e1, None))
                elif kind == "distance":
                    if element2 is None:
                        raise ValueError("distance needs element2")
                    k2, e2 = _element(v, element2)
                    distance(k1, e1, k2, e2, None if orientation == "aligned" else orientation)
                else:
                    raise ValueError("kind must be length, diameter, radius, distance or overall")
            off = (10.0 if offset is None else offset) / 1000.0
            for dm, k, e, orient in created:
                if orient in ORIENTATION:
                    _place(v, dm, k, e, orient, side, off)
                elif offset is not None:
                    dm.TrackDistance = off
    except Exception:
        for dm, *_ in created:
            try:
                dm.Delete()
            except Exception:  # noqa: BLE001
                pass
        raise
    n = D.Count   # new dimensions are appended to the sheet's collection
    return {"view": safe(v, "Name"), "sheet": safe(sh, "Name"),
            "added": [_dim_brief(dm, n - len(created) + j + 1, s) for j, (dm, *_) in enumerate(created)],
            "dimensions_on_sheet": n}


def delete_dimension(app, document=None, index: int = 0, sheet=None) -> dict:
    d = _draft(app, document)
    sh = _sheet(d, sheet)
    D = sh.Dimensions
    if not 1 <= index <= D.Count:
        raise ValueError(f"dimension index {index} out of range 1..{D.Count}")
    dm = D.Item(index)
    gone = _dim_brief(dm, index, 1e-3)
    with quiet(app):
        dm.Delete()
    return {"deleted": gone, "dimensions_on_sheet": D.Count}


# ---------------------------------------------------------------- sheets
def add_sheet(app, document=None, name: str | None = None, size: str | None = None,
              activate: bool = True) -> dict:
    d = _draft(app, document)
    with quiet(app):
        sh = d.Sheets.AddSheet(name, 0) if name else d.Sheets.AddSheet()
        if size:
            _set_sheet_size(d, sh, size)
        if activate:
            sh.Activate()
    return {"sheet": _sheet_brief(sh), "sheets": [safe(s, "Name") for s in _working_sheets(d)]}


def set_sheet(app, document=None, sheet=None, size: str | None = None, name: str | None = None,
              activate: bool = False) -> dict:
    d = _draft(app, document)
    sh = _sheet(d, sheet)
    with quiet(app):
        if size:
            _set_sheet_size(d, sh, size)
        if name:
            sh.Name = name
        if activate:
            sh.Activate()
    return {"sheet": _sheet_brief(sh), "active_sheet": safe(d.ActiveSheet, "Name")}
