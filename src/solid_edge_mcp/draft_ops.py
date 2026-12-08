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

import math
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


DV_EDGES = ("DVLines2d", "DVArcs2d", "DVCircles2d", "DVEllipses2d", "DVEllipticalArcs2d", "DVBSplineCurves2d",
            "DVLineStrings2d")


def _geometry_size(v, limit: int = 4000):
    """Model-space width/height of the view's own edges; None for a view without edges or with more than
    `limit` of them (one call each)."""
    colls = [c for c in (safe(v, n) for n in DV_EDGES) if c is not None]
    if not 0 < sum(safe(c, "Count", 0) or 0 for c in colls) <= limit:
        return None
    xs, ys = [], []
    for c in colls:
        for _, e in items(c):
            try:
                x0, y0, x1, y1 = e.Range()
            except Exception:  # noqa: BLE001
                continue
            xs += [x0, x1]
            ys += [y0, y1]
    return (max(xs) - min(xs), max(ys) - min(ys)) if xs else None


def _model_size(v):
    """Model-space width/height of what the view shows: its range without the padding, divided by the scale.
    The range of a view with a caption (a section, a detail) includes the caption, so there the view's edges
    are measured instead."""
    if safe(v, "DisplayCaption") and (safe(v, "CaptionDisplayedTextPrimary") or "").strip():
        g = _geometry_size(v)
        if g:
            return max(g[0], 1e-6), max(g[1], 1e-6)
    w, h = _size(v)
    s = float(safe(v, "ScaleFactor", 1.0) or 1.0)
    return max(w - 2 * PAD, 1e-6) / s, max(h - 2 * PAD, 1e-6) / s


SECTION_VIEW_TYPES = (4, 8)   # DrawingViewTypeConstants igXSectionView, igRevolvedSectionView


def _section_vector(v):
    """View vector (model, towards the viewer) of a section view, from the arrows of its cutting plane on the
    source view. Solid Edge's own ViewOrientation of a section view turns round at an update although the
    picture stays as it is. None when the cutting plane can't be read."""
    try:
        src = v.SourceDrawingView
        name = v.Name
        for _, cp in items(src.CuttingPlanes):
            if safe(safe(cp, "SectionView"), "Name") != name:
                continue
            vv, lx, _ = _orientation(src)
            ly = (vv[1] * lx[2] - vv[2] * lx[1], vv[2] * lx[0] - vv[0] * lx[2], vv[0] * lx[1] - vv[1] * lx[0])
            sx, sy = _sight(cp)
            return [round(-(sx * a + sy * b), 9) + 0.0 for a, b in zip(lx, ly)]   # + 0.0: no "-0.0"
    except Exception:  # noqa: BLE001
        pass
    return None


def view_brief(v, index=None, units="mm") -> dict:
    s = _scale(units)
    vv, lx, code = _orientation(v)
    x0, y0, x1, y1 = v.Range()
    ox, oy = v.GetOrigin()
    t = safe(v, "DrawingViewType")
    mw, mh = _model_size(v)
    orient = _orient_name(code)
    if t in SECTION_VIEW_TYPES:
        # a section looks along the arrows of its cutting plane: a principal name when that is a principal
        # direction, else "section"
        vv = _section_vector(v) or vv
        orient = next((k for k, p in PRINCIPAL_VEC.items()
                       if vv is not None and all(abs(a - b) < 1e-6 for a, b in zip(vv, p))), "section")
    out = {"name": safe(v, "Name"), "type": api_docs.enum_name("DrawingViewTypeConstants", t) or t,
           "orientation": orient, "scale": _r(float(safe(v, "ScaleFactor", 1.0)), 6),
           "origin_mm": [_mm(ox), _mm(oy)], "range_mm": [_mm(x0), _mm(y0), _mm(x1), _mm(y1)],
           f"model_size_{units}": [_r(mw / s), _r(mh / s)],
           "model": safe(safe(v, "ModelLink"), "FileName"),
           "up_to_date": safe(v, "IsUpToDate"),
           "caption": safe(v, "CaptionDisplayedTextPrimary") if safe(v, "DisplayCaption") else None,
           "geometry": {k: safe(safe(v, c), "Count") for k, c in
                        (("lines", "DVLines2d"), ("circles", "DVCircles2d"), ("arcs", "DVArcs2d"))}}
    # detail and section views report the view they were derived from (principal views report themselves);
    # independent detail views (own geometry) report DrawingViewType igPrincipleView, so name them here
    src = safe(safe(v, "SourceDrawingView"), "Name")
    if src and src != out["name"]:
        out["source_view"] = src
        if out["type"] == "igPrincipleView":
            out["type"], out["independent_detail"] = "igDetailView", True
    cps = safe(v, "CuttingPlanes")
    if safe(cps, "Count", 0):
        out["cutting_planes"] = [{"label": safe(cp, "Caption"), "section_view": safe(safe(cp, "SectionView"), "Name")}
                                 for _, cp in items(cps)]
    if safe(v, "RevolvedSection"):
        out["aligned_section"] = True
    if safe(v, "SectionOnly"):
        out["section_only"] = True
    bos = safe(v, "BrokenOutSectionProfiles")
    if safe(v, "IsBrokenOutSectionTarget") or safe(bos, "Count", 0):
        out["broken_out_sections"] = safe(bos, "Count", 0)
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
    out = {"name": safe(sh, "Name"), "size": name, "width_mm": _mm(ss.SheetWidth), "height_mm": _mm(ss.SheetHeight),
           "background": safe(safe(sh, "Background"), "Name"), "views": safe(sh.DrawingViews, "Count"),
           "dimensions": safe(sh.Dimensions, "Count"), "center_marks": safe(safe(sh, "CenterMarks"), "Count"),
           "center_lines": safe(safe(sh, "CenterLines"), "Count")}
    out.update(_balloon_counts(sh))
    return out


def _balloon_counts(sh) -> dict:
    """Solid Edge keeps three things in a sheet's Balloons: item balloons, callouts (hole callouts are callouts
    with the text %HC) and the tags a hole table puts on its holes (no outline, no leader). Counted apart.
    Only Callout, BalloonType and Leader are read: other balloon members have crashed Solid Edge on callouts."""
    n = {"balloons": 0, "callouts": 0, "hole_table_tags": 0}
    for _, b in items(safe(sh, "Balloons")):
        if safe(b, "Callout"):
            n["callouts"] += 1
        elif safe(b, "BalloonType") == 0 and not safe(b, "Leader"):
            n["hole_table_tags"] += 1
        else:
            n["balloons"] += 1
    return n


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
                     "base view with se_drawing_view(action='add', model=..., orientation=...)")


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


def _dim_boxes(sh):
    out = []
    for _, dm in items(sh.Dimensions):
        try:
            out.append(tuple(dm.Range()))
        except Exception:  # noqa: BLE001
            pass
    return out


def _free_spot(sh, v, near):
    """Center for view v as close as possible to `near`, on the sheet and clear of the other views and the title
    block (scanned on a 5 mm grid); falls back to the right of `near`."""
    w, h = _size(v)
    ss = sh.SheetSetup
    W, H = ss.SheetWidth, ss.SheetHeight
    nx0, ny0, nx1, ny1 = near.Range()
    ncx, ncy = (nx0 + nx1) / 2, (ny0 + ny1) / 2
    vname = safe(v, "Name")
    boxes = [x.Range() for x in _views(sh) if safe(x, "Name") != vname] + _dim_boxes(sh)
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
def _title_block(sh):
    """(right border x, title block top y) from the background sheet's lines (sheet meters): the border is the
    rightmost long vertical line, the title block top the highest horizontal line in the lower third that runs to
    it. Falls back to the margins used for layout."""
    ss = sh.SheetSetup
    W, H = ss.SheetWidth, ss.SheetHeight
    right, top = W - MARGIN, MARGIN + (TITLE_BAND if H > 0.15 else 0.0)
    try:
        lines = [(ln.GetStartPoint(), ln.GetEndPoint()) for _, ln in items(sh.Background.Lines2d)]
    except Exception:  # noqa: BLE001
        return right, top
    vert = [max(a[0], b[0]) for a, b in lines if abs(a[0] - b[0]) < 1e-6 and abs(a[1] - b[1]) > H / 2]
    if vert:
        right = max(vert)
    hor = [a[1] for a, b in lines if abs(a[1] - b[1]) < 1e-6 and a[1] < H / 3 and abs(max(a[0], b[0]) - right) < 1e-4
           and abs(a[0] - b[0]) > 0.02]
    if hor:
        top = max(hor)
    return right, top


def _sheet_blocks(sh):
    """Boxes (sheet m) of the title block (lower right) and the revision block (upper right) of the sheet's
    background, read from its lines: the horizontal lines that end at the right border. Without such lines, a
    150 mm wide title block on sheets taller than 150 mm."""
    ss = sh.SheetSetup
    W, H = ss.SheetWidth, ss.SheetHeight
    right, top = _title_block(sh)
    try:
        lines = [(ln.GetStartPoint(), ln.GetEndPoint()) for _, ln in items(sh.Background.Lines2d)]
    except Exception:  # noqa: BLE001
        lines = []
    hor = [(min(a[0], b[0]), a[1]) for a, b in lines if abs(a[1] - b[1]) < 1e-6 and abs(a[0] - b[0]) > 0.02
           and abs(max(a[0], b[0]) - right) < 1e-4]
    out = []
    low = [x for x, y in hor if abs(y - top) < 1e-6]
    if low or H > 0.15:
        out.append((min(low) if low else right - 0.15, 0.0, max(W, right), top))
    border = max((y for _, y in hor), default=H)
    high = [(x, y) for x, y in hor if y > 2 * H / 3 and y < border - 1e-4]
    if high:
        out.append((min(x for x, _ in high), min(y for _, y in high), max(W, right), max(H, border)))
    return out


def _boxes_overlap(a, b, gap=0.0):
    return not (a[2] + gap <= b[0] or a[0] >= b[2] + gap or a[3] + gap <= b[1] or a[1] >= b[3] + gap)


def _box_gap(a, b):
    """Distance between two boxes (0 when they touch or overlap)."""
    return math.hypot(max(b[0] - a[2], a[0] - b[2], 0.0), max(b[1] - a[3], a[1] - b[3], 0.0))


def _on_sheet(sh, b):
    ss = sh.SheetSetup
    return b[0] >= MARGIN / 2 and b[1] >= MARGIN / 2 and b[2] <= ss.SheetWidth - MARGIN / 2 and \
        b[3] <= ss.SheetHeight - MARGIN / 2


def _obstacles(d, sh, exclude=()):
    """Boxes (sheet m) a new view/table/balloon must stay clear of: other views, the title block, parts lists."""
    boxes = [tuple(x.Range()) for x in _views(sh) if safe(x, "Name") not in exclude] + _dim_boxes(sh)
    boxes += _sheet_blocks(sh)
    if safe(d.ActiveSheet, "Name") == safe(sh, "Name"):   # tables don't report their sheet: the active one
        for coll in (safe(d, "PartsLists"), safe(d, "HoleTables2")):
            for _, pl in (items(coll) if safe(coll, "Count", 0) else []):
                if safe(pl, "Name") not in exclude:
                    b = _parts_list_box(pl)
                    if b:
                        boxes.append(b)
    return boxes


def _free_view_spot(d, sh, w, h, exclude=()):
    """Centre for a w x h (sheet m) view box in the sheet's free space: inside the border margin and at least
    GAP / 2 from the other views, the dimensions, the tables and the title block. Of those spots the one nearest
    to the sheet centre that is GAP clear of everything and of the sheet edge, or else the clearest one. None
    when the box fits nowhere."""
    ss = sh.SheetSetup
    W, H = ss.SheetWidth, ss.SheetHeight
    boxes = _obstacles(d, sh, exclude)
    step = max(0.005, W / 150)
    best = None
    y = MARGIN + h / 2
    while y <= H - MARGIN - h / 2 + 1e-9:
        x = MARGIN + w / 2
        while x <= W - MARGIN - w / 2 + 1e-9:
            b = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
            clear = min((_box_gap(b, o) for o in boxes), default=1.0)
            if clear >= GAP / 2 - 1e-9:
                edge = min(b[0], b[1], W - b[2], H - b[3])
                key = (-round(min(clear, edge, GAP), 4), (x - W / 2) ** 2 + (y - H / 2) ** 2)
                if best is None or key < best[0]:
                    best = (key, x, y)
            x += step
        y += step
    return (best[1], best[2]) if best else None


def _scale_text(s):
    return f"{s:g}:1" if s >= 1 else f"1:{1 / s:g}"


def _border(sh):
    """Box (sheet m) of the sheet's border: the outermost long lines of its background, else 10 mm inside."""
    ss = sh.SheetSetup
    W, H = ss.SheetWidth, ss.SheetHeight
    try:
        lines = [(ln.GetStartPoint(), ln.GetEndPoint()) for _, ln in items(sh.Background.Lines2d)]
    except Exception:  # noqa: BLE001
        lines = []
    xs = [a[0] for a, b in lines if abs(a[0] - b[0]) < 1e-6 and abs(a[1] - b[1]) > H / 2 and 0 <= a[0] <= W]
    ys = [a[1] for a, b in lines if abs(a[1] - b[1]) < 1e-6 and abs(a[0] - b[0]) > W / 2 and 0 <= a[1] <= H]
    x0, x1 = (min(xs), max(xs)) if len(xs) > 1 else (0.010, W - 0.010)
    y0, y1 = (min(ys), max(ys)) if len(ys) > 1 else (0.010, H - 0.010)
    return x0, y0, x1, y1


def _off_sheet(sh, v):
    """True when the view's geometry (its range without the padding) crosses the sheet's border."""
    x0, y0, x1, y1 = v.Range()
    bx0, by0, bx1, by1 = _border(sh)
    m = PAD + 1e-6
    return x0 + m < bx0 or y0 + m < by0 or x1 - m > bx1 or y1 - m > by1


def _place_base_view(d, sh, v, pos, scale_given: bool) -> list[str]:
    """Scale and place a new base view: the first view of a sheet gets a standard scale that fits it (unless a
    scale was given), a view without a position goes into the sheet's free space. Returns warnings/notes."""
    notes = []
    name = safe(v, "Name")
    first = len(_views(sh)) == 1
    x0, y0, x1, y1 = _avail(sh)
    mw, mh = _model_size(v)
    if first and not scale_given:
        fit = min((x1 - x0 - 2 * PAD) / mw, (y1 - y0 - 2 * PAD) / mh)
        if fit < 1.0:
            best = next((q for q in ISO_SCALES if q <= fit * 1.0001), ISO_SCALES[-1])
            v.ScaleFactor = best
            notes.append(f"scale {_scale_text(best)} chosen: at 1:1 the view does not fit the sheet")
    if pos is None:
        w, h = _size(v)
        spot = _free_view_spot(d, sh, w, h, exclude=(name,))
        if spot is not None:
            _center_range_at(v, spot)
        else:
            sc = float(safe(v, "ScaleFactor", 1.0) or 1.0)
            fits = next((q for q in ISO_SCALES if q < sc and _free_view_spot(
                d, sh, mw * q + 2 * PAD, mh * q + 2 * PAD, exclude=(name,)) is not None), None)
            notes.append(f"no free space on the sheet for the view at scale {_scale_text(sc)}: it is at the "
                         "centre, over what is there; " +
                         (f"scale {fits:g} ({_scale_text(fits)}) would fit" if fits else "use another sheet") +
                         ", or give position")
    else:
        box = tuple(v.Range())
        hits = [safe(x, "Name") for x in _views(sh) if safe(x, "Name") != name and
                _boxes_overlap(box, tuple(x.Range()))]
        if hits:
            notes.append(f"the view overlaps {hits}")
    if _off_sheet(sh, v):
        notes.append(f"the view runs off the sheet (range {[_mm(c) for c in v.Range()]} mm on a "
                     f"{_mm(sh.SheetSetup.SheetWidth):g} x {_mm(sh.SheetSetup.SheetHeight):g} sheet); use a "
                     "smaller scale or a larger sheet")
    return notes


# ---------------------------------------------------------------- section views
SIGHT = {"up": (0.0, 1.0), "down": (0.0, -1.0), "left": (-1.0, 0.0), "right": (1.0, 0.0)}
LEFT_SIDE, RIGHT_SIDE = 1, 2   # SectionViewProfileSide


def _clip_to_box(a, b, box):
    """The infinite line through a, b clipped to box: (p0, p1), or None if it misses the box."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t0, t1 = -1e9, 1e9
    for p, q0, lo, hi in ((dx, a[0], box[0], box[2]), (dy, a[1], box[1], box[3])):
        if abs(p) < 1e-12:
            if not lo <= q0 <= hi:
                return None
            continue
        ta, tb = (lo - q0) / p, (hi - q0) / p
        t0, t1 = max(t0, min(ta, tb)), min(t1, max(ta, tb))
    if t1 <= t0:
        return None
    return (a[0] + t0 * dx, a[1] + t0 * dy), (a[0] + t1 * dx, a[1] + t1 * dy)


def _sight(cp):
    """Direction of sight (unit, sheet) of a cutting plane: the arrows' direction, opposite to the eye vector."""
    r = cp.GetFoldLineWithViewDirection()
    ex, ey = r[4], r[5]
    n = (ex * ex + ey * ey) ** 0.5 or 1.0
    return -ex / n, -ey / n


def _aligned_spot(d, sh, pv, sv, u):
    """Shift k (sheet m) along unit u that puts section view sv clear of everything, moving it only along u so it
    stays aligned with its parent pv. Returns (k, fits)."""
    P, S = pv.Range(), sv.Range()
    ext = lambda b: abs(u[0]) * (b[2] - b[0]) / 2 + abs(u[1]) * (b[3] - b[1]) / 2  # noqa: E731
    pc = ((P[0] + P[2]) / 2, (P[1] + P[3]) / 2)
    sc = ((S[0] + S[2]) / 2, (S[1] + S[3]) / 2)
    a = (sc[0] - pc[0]) * u[0] + (sc[1] - pc[1]) * u[1]
    k0 = ext(P) + ext(S) + GAP - a
    others = _obstacles(d, sh, exclude=(safe(pv, "Name"), safe(sv, "Name"))) + [tuple(P)]
    k = k0
    while k < k0 + 1.5:
        b = (S[0] + u[0] * k, S[1] + u[1] * k, S[2] + u[0] * k, S[3] + u[1] * k)
        if not _on_sheet(sh, b):
            break
        if not any(_boxes_overlap(b, o, GAP / 2) for o in others):
            return k, True
        k += 0.005
    return k0, False


SECTION_TYPES = {"standard": 0, "aligned": 1, "revolved": 1}   # DraftSectionViewType (1 = Solid Edge's "revolved")


def _add_section(d, sh, pv, line, direction: str | None, position,
                 scale: float | None = None, section_type: str = "standard",
                 section_only: bool = False) -> tuple[Any, list[str]]:
    """Cutting plane on parent view pv along `line` (paper mm points) and its section view, placed aligned with
    the parent on the side the drawing standard puts it (first angle: the side the arrows point to).
    section_type "aligned" (Solid Edge's "revolved" section) rotates angled segments of the cutting line into the
    plane of the fold segment, so the section is unrolled along the line; section_only shows just the cut faces."""
    if section_type not in SECTION_TYPES:
        raise ValueError(f"section_type must be one of {list(SECTION_TYPES)}")
    if not line or len(line) < 2:
        raise ValueError("section_line needs at least 2 points [x, y] (paper mm)")
    if direction is not None and direction not in SIGHT:
        raise ValueError(f"section_direction must be one of {list(SIGHT)}")
    pts = [(p[0] / 1000.0, p[1] / 1000.0) for p in line]
    box = pv.Range()
    if len(pts) == 2:   # a straight cut runs right across the view
        pts = _clip_to_box(pts[0], pts[1], (box[0] - 0.004, box[1] - 0.004, box[2] + 0.004, box[3] + 0.004))
        if pts is None:
            raise ValueError(f"section_line does not cross {safe(pv, 'Name')} (its box is "
                             f"{[_mm(c) for c in box]} paper mm)")
    segs = list(zip(pts, pts[1:]))
    lens = [((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 for a, b in segs]
    if min(lens) < 1e-4:
        raise ValueError("section_line has a zero-length segment")
    fold = max(range(len(segs)), key=lambda i: lens[i])   # the view direction is perpendicular to this segment
    warnings = []
    cp = pv.CuttingPlanes.Add()
    try:
        pr = cp.Profile
        pr.BeginEdit()
        for a, b in segs:
            pr.Lines2d.AddBy2Points(a[0], a[1], b[0], b[1])
        pr.EndEdit()
        cp.FoldSegment = fold + 1
        cp.ViewSide = LEFT_SIDE
        if direction is not None:
            want = SIGHT[direction]
            s = _sight(cp)
            dot = s[0] * want[0] + s[1] * want[1]
            if abs(dot) < 0.3:
                raise ValueError(f"section_direction {direction!r} runs along the cutting line; look across it")
            if dot < 0:
                cp.ViewSide = RIGHT_SIDE
        sv = cp.CreateView(SECTION_TYPES[section_type])
        if scale is not None:
            sv.ScaleFactor = float(scale)
        if section_only:
            sv.SectionOnly = True
        sv.Update()
    except Exception:
        _delete_cutting_plane(d, cp)
        raise
    if position is not None:
        _center_range_at(sv, position)
        return sv, warnings
    first_angle = safe(d.FilePreferences, "DVProjectionAngle", 0) == 0
    sides = [cp.ViewSide] if direction is not None else [LEFT_SIDE, RIGHT_SIDE]
    turned = False
    best = None
    for side in sides:
        if cp.ViewSide != side:
            cp.ViewSide = side
            turned = True
        s = _sight(cp)
        u = s if first_angle else (-s[0], -s[1])
        k, fits = _aligned_spot(d, sh, pv, sv, u)
        # prefer a spot that fits, then the nearer one, then below / right of the parent
        score = (not fits, k, -(u[0] - u[1]))
        if best is None or score < best[0]:
            best = (score, side, u, k, fits)
    _, side, u, k, fits = best
    if cp.ViewSide != side:
        cp.ViewSide = side
        turned = True
    if turned and cp.ViewSide != LEFT_SIDE:
        # the view was made looking the other way; Update() leaves that picture (and its ViewOrientation) as
        # it is, so the view would show the wrong side of the cut until the next forced update
        sv.ForceUpdate()
    ox, oy = sv.GetOrigin()
    sv.SetOrigin(ox + u[0] * k, oy + u[1] * k)
    if not fits:
        warnings.append("no free spot in line with the parent view: the section view overlaps something or runs "
                        "off the sheet; use a smaller scale, a bigger sheet, or move views (a section view moves "
                        "freely only along its viewing direction - sideways moves drag its parent along)")
    return sv, warnings


def _delete_cutting_plane(d, cp):
    """CuttingPlane has no Delete; deleting it through the select set also deletes its section view."""
    ss = d.SelectSet
    ss.RemoveAll()
    ss.Add(cp)
    ss.Delete()


def _section_plane(sh, v):
    """The cutting plane whose section view is v (None for other views)."""
    name = safe(v, "Name")
    for pv in _views(sh):
        cps = safe(pv, "CuttingPlanes")
        for _, cp in (items(cps) if safe(cps, "Count", 0) else []):
            if safe(safe(cp, "SectionView"), "Name") == name:
                return cp
    return None


def _centerlines(v):
    """Centre marks on circles/arcs and centre lines on cylinders seen from the side. The default range check
    (min/max radius 0) filters out every circle, so it is switched off."""
    v.RetrieveCenterLinesCenterMarks(True, "", True, True, False, False, True, True, True, True, True, True,
                                     False, False)


def create_drawing(app, model: str, views: list[str] | None = None, sheet_size: str | None = None,
                   scale: float | None = None, template: str | None = None,
                   retrieve_dimensions: bool = False, centerlines: bool = False, units: str = "mm") -> dict:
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
            if centerlines:
                for v in [base, *folded.values()]:
                    try:
                        _centerlines(v)
                    except Exception as e:  # noqa: BLE001
                        warnings.append(f"centre marks/lines failed on {safe(v, 'Name')}: {e}")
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
    pls = [_parts_list_brief(pl, i, max_rows=50) for i, pl in items(d.PartsLists)]
    if pls:
        out["parts_lists"] = pls
    hts = [_hole_table_brief(t, i, max_rows=50) for i, t in items(d.HoleTables2)] if         safe(safe(d, "HoleTables2"), "Count", 0) else []
    if hts:
        out["hole_tables"] = hts
    return out


def add_view(app, document=None, sheet=None, model: str | None = None, orientation: str | None = None,
             parent: str | None = None, fold: str | None = None, position=None, scale: float | None = None,
             detail_center=None, detail_radius: float | None = None, section_line=None,
             section_direction: str | None = None, units: str = "mm", section_type: str = "standard",
             section_only: bool = False) -> dict:
    """Base view (model + orientation), folded/projected view (parent + fold direction or principal orientation),
    detail view (parent + detail_center + detail_radius, paper mm) or section view (parent + section_line)."""
    d = _draft(app, document)
    pos = [p / 1000.0 for p in position] if position else None
    warnings: list[str] = []
    notes: list[str] = []
    if section_line is not None and parent is None:
        raise ValueError("a section view needs parent: the view the cutting line is drawn on")
    with quiet(app):
        if parent is not None:
            sh, pv = _view(d, parent, sheet)
            if section_line is not None:
                if detail_center is not None:
                    raise ValueError("give either section_line or detail_center, not both")
                v, warnings = _add_section(d, sh, pv, section_line, section_direction, pos, scale, section_type,
                                           section_only)
            elif detail_center is not None:
                if not detail_radius:
                    raise ValueError("detail_radius (paper mm) is required for a detail view")
                ps = float(safe(pv, "ScaleFactor", 1.0))
                s = scale or 2.0 * ps
                want = pos
                px, py = pv.GetOrigin()
                # independent: the detail view gets its own geometry (a dependent one has none to dimension)
                v = sh.DrawingViews.AddDetailView(pv, detail_center[0] / 1000.0, detail_center[1] / 1000.0,
                                                  detail_radius / 1000.0, s, px, py, True)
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
                if fold:   # which side of the model that is depends on the drawing's projection angle
                    first = safe(d.FilePreferences, "DVProjectionAngle", 0) == 0
                    notes.append(f"{'first' if first else 'third'}-angle projection: the view folded to the "
                                 f"{direction} of its parent shows the model from the "
                                 f"{_orient_name(_orientation(v)[2])}")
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
            scale_given = scale is not None
            if scale is None:
                vs = _views(sh)
                scale = float(safe(vs[0], "ScaleFactor", 1.0)) if vs else 1.0
            x0, y0, x1, y1 = _avail(sh)
            v = _add_base_view(sh, link, orientation, scale, *(pos or ((x0 + x1) / 2, (y0 + y1) / 2)))
            warnings = _place_base_view(d, sh, v, pos, scale_given)
    vs = _views(sh)
    name = safe(v, "Name")
    idx = next((i for i, x in enumerate(vs, 1) if safe(x, "Name") == name), None)
    out = {"sheet": safe(sh, "Name"), "view": view_brief(v, idx, units), "views_on_sheet": len(vs)}
    if warnings:
        out["warnings"] = warnings
    if notes:
        out["note"] = "; ".join(notes)
    return out


def _delete_broken_out(d, bo):
    """BrokenOutSectionProfile has no Delete; deleting its profile through the select set removes it."""
    ss = d.SelectSet
    ss.RemoveAll()
    ss.Add(bo.Profile)
    ss.Delete()


def _add_broken_out(d, v, points, depth: float):
    """Broken-out section on view v: a closed profile (2 points = rectangle corners, more = polygon; sheet m) cut
    `depth` (model m) into the view from its front."""
    if depth is None or depth <= 0:
        raise ValueError("broken_out_depth (> 0, model units from the front of the view) is required")
    if len(points) == 2:
        (ax, ay), (bx, by) = points
        if abs(ax - bx) < 1e-4 or abs(ay - by) < 1e-4:
            raise ValueError("broken_out rectangle corners must differ in x and y")
        points = [(ax, ay), (bx, ay), (bx, by), (ax, by)]
    elif len(points) < 3:
        raise ValueError("broken_out needs 2 corner points (rectangle) or 3+ polygon points, paper mm")
    x0, y0, x1, y1 = v.Range()
    if not any(x0 <= x <= x1 and y0 <= y <= y1 for x, y in points):
        raise ValueError(f"the broken_out profile lies outside {safe(v, 'Name')} (box {[_mm(c) for c in (x0, y0, x1, y1)]}"
                         " paper mm)")
    bo = v.BrokenOutSectionProfiles.Add(v)
    try:
        p = bo.Profile
        p.BeginEdit()
        L = p.Lines2d
        n = len(points)
        for i in range(n):
            a, b = points[i], points[(i + 1) % n]
            L.AddBy2Points(a[0], a[1], b[0], b[1])
        for i in range(1, n + 1):
            p.Relations2d.AddKeypoint(L.Item(i), 1, L.Item(i % n + 1), 0)
        p.EndEdit()
        bo.Depth = float(depth)
        v.Update()
    except Exception:
        try:
            _delete_broken_out(d, bo)
        except Exception:  # noqa: BLE001
            pass
        raise
    return bo


def edit_view(app, document=None, view=None, sheet=None, position=None, scale: float | None = None,
              caption: str | None = None, show_caption: bool | None = None, units: str = "mm",
              broken_out=None, broken_out_depth: float | None = None, remove_broken_out: bool = False) -> dict:
    d = _draft(app, document)
    sh, v = _view(d, view, sheet)
    s = _scale(units)
    notes = []

    def placed(x):
        try:
            ox, oy = x.GetOrigin()
            return _mm(ox), _mm(oy), _r(float(safe(x, "ScaleFactor", 1.0)), 6)
        except Exception:  # noqa: BLE001
            return None
    name = safe(v, "Name")
    before = {safe(x, "Name"): placed(x) for x in _views(sh)}
    with quiet(app):
        if remove_broken_out:
            bos = [bo for _, bo in items(v.BrokenOutSectionProfiles)]
            for bo in bos:
                _delete_broken_out(d, bo)
            v.Update()
            notes.append(f"removed {len(bos)} broken-out section(s)")
        if broken_out is not None:
            if not safe(v, "ModelLink"):
                raise ValueError(f"{safe(v, 'Name')} shows no model")
            _add_broken_out(d, v, [(p[0] / 1000.0, p[1] / 1000.0) for p in broken_out],
                            None if broken_out_depth is None else broken_out_depth * s)
            notes.append(f"broken-out section cut {broken_out_depth:g} {units} deep")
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
    views = _views(sh)
    out = {"sheet": safe(sh, "Name"),
           "view": next((view_brief(x, i, units) for i, x in enumerate(views, 1) if safe(x, "Name") == name), None)}
    # aligned views follow a move, projected children a rescale: name them, with where they are now
    followed = []
    for x in views:
        n, now = safe(x, "Name"), placed(x)
        if n != name and now is not None and before.get(n) is not None and now != before[n]:
            was = before[n]
            what = [w for w, changed in (("moved", now[:2] != was[:2]), ("rescaled", now[2] != was[2])) if changed]
            x0, y0, x1, y1 = x.Range()
            followed.append({"name": n, "change": " and ".join(what), "origin_mm": list(now[:2]), "scale": now[2],
                             "range_mm": [_mm(x0), _mm(y0), _mm(x1), _mm(y1)]})
    if followed:
        out["also_changed"] = followed
    if notes:
        out["done"] = notes
    if position is not None or scale is not None:
        off = [safe(x, "Name") for x in _views(sh) if _off_sheet(sh, x)]
        if off:
            ss = sh.SheetSetup
            out["warnings"] = [f"{off} now run(s) off the {_mm(ss.SheetWidth):g} x {_mm(ss.SheetHeight):g} mm sheet"]
    return out


def delete_view(app, document=None, view=None, sheet=None) -> dict:
    d = _draft(app, document)
    sh, v = _view(d, view, sheet)
    name = safe(v, "Name")
    with quiet(app):
        cp = _section_plane(sh, v)
        if cp is not None:   # a section view: remove its cutting line too (that deletes the view as well)
            _delete_cutting_plane(d, cp)
        else:
            v.Delete()
    return {"deleted": name, "sheet": safe(sh, "Name"), "views_on_sheet": sh.DrawingViews.Count}


def _view_print(v):
    """Outline box and geometry counts of a view: enough to tell that an update changed it."""
    try:
        box = tuple(round(c, 7) for c in v.Range())
    except Exception:  # noqa: BLE001
        box = None
    return box, tuple(safe(safe(v, c), "Count") for c in ("DVLines2d", "DVCircles2d", "DVArcs2d"))


def update_views(app, document=None, force: bool = False) -> dict:
    """Every view is refreshed: DrawingView.IsUpToDate (and ModelLink.ModelOutOfDate) stay "up to date" when the
    model was changed and saved in the same session, while Update() does bring such a view up to date."""
    d = _draft(app, document)
    updated, changed = [], []
    with quiet(app):
        for sh in _working_sheets(d):
            for v in _views(sh):
                stale, before = not safe(v, "IsUpToDate", True), _view_print(v)
                (v.ForceUpdate if force else v.Update)()
                name = safe(v, "Name")
                updated.append(name)
                if stale or _view_print(v) != before:
                    changed.append(name)
    return {"updated": updated, "changed": changed,
            "note": "every view was refreshed from its model; 'changed' lists the views that were marked out of "
                    "date or whose outline or number of lines, circles and arcs changed (a change inside the same "
                    "outline does not show there: read the geometry with se_list_view_geometry)"}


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
SIDES = {"horizontal": ("above", "below"), "vertical": ("left", "right")}   # the first is the default


def _ref_sheet(v, kind, e):
    """Point Solid Edge measures TrackDistance from: the first element's start point (center for circles/arcs)."""
    return _sheet_pt(v, *(e.GetStartPoint() if kind == "line" else e.GetCenterPoint()))


def _nearest_side(v, orientation, ref):
    """Side of the view the sheet coordinate `ref` (y for a horizontal dimension, x for a vertical one) is
    nearest to; the default side when it is in the middle."""
    x0, y0, x1, y1 = v.Range()
    if orientation == "horizontal":
        return "below" if ref - y0 < y1 - ref - 1e-9 else "above"
    return "right" if x1 - ref < ref - x0 - 1e-9 else "left"


def _dim_line(dm, axis):
    """Sheet coordinate (axis 0 = x, 1 = y) of a linear dimension's line, from its terminator key points
    (handle type 1); None when it has none."""
    try:
        for k in range(int(dm.KeyPointCount)):
            p = dm.GetKeyPoint(k)
            if p[4] == 1:
                return float(p[axis])
    except Exception:  # noqa: BLE001
        pass
    return None


def _place(v, dm, orientation, side, offset, ref):
    """Put a horizontal/vertical dimension line `offset` (paper m) outside the view's geometry on `side` (one of
    SIDES[orientation], else the default). TrackDistance is measured from a point of the dimensioned elements
    (`ref`, sheet y for a horizontal dimension, x for a vertical one, is a first guess) and its positive direction
    depends on the directions of the lines, so the dimension line is read back and the distance corrected.
    Returns the side used."""
    x0, y0, x1, y1 = v.Range()
    x0, y0, x1, y1 = x0 + PAD, y0 + PAD, x1 - PAD, y1 - PAD
    if side not in SIDES[orientation]:
        side = SIDES[orientation][0]
    target = {"above": y1 + offset, "below": y0 - offset, "left": x0 - offset, "right": x1 + offset}[side]
    axis = 1 if orientation == "horizontal" else 0
    t = target - ref
    if abs(t) < 1e-4:
        t = 0.01
    dm.TrackDistance = t
    c1 = _dim_line(dm, axis)
    if c1 is None:   # no key points to read: go by the dimension's box
        def reached():
            r = dm.Range()
            if side in ("above", "right"):
                return (r[3] if side == "above" else r[2]) >= target - 1e-5
            return (r[1] if side == "below" else r[0]) <= target + 1e-5
        if not reached():
            dm.TrackDistance = -t
            if not reached():
                dm.TrackDistance = t
    elif abs(c1 - target) > 1e-6:
        dm.TrackDistance = -t
        c2 = _dim_line(dm, axis)
        # line position = origin + sign * TrackDistance: two readings give both
        sign, origin = (c1 - c2) / (2 * t), (c1 + c2) / 2
        dm.TrackDistance = (target - origin) / sign if abs(sign) > 1e-6 else t
    return side


CALLOUT_CODES = (("%DI", "⌀"), ("%RT", "\n"), ("%DG", "°"))   # property-text symbols -> plain text


def _callout_brief(b, element=None) -> dict:
    raw = safe(b, "BalloonDisplayedText") or ""
    text = raw
    for code, ch in CALLOUT_CODES:
        text = text.replace(code, ch)
    out = {"text": " ".join(text.split(" ")).strip()}
    if element:
        out["element"] = element
    try:
        out["range_mm"] = [_mm(c) for c in b.Range()]
    except Exception:  # noqa: BLE001
        pass
    return out


def _circles(v, spec):
    """[(id, element)] of the circles/arcs named by spec (one id or a list), or every circle of the view."""
    if spec is None:
        return [(f"circle:{i}", c) for i, c in items(v.DVCircles2d)]
    out = []
    for one in (spec if isinstance(spec, (list, tuple)) else [spec]):
        k, e = _element(v, one)
        if k == "line":
            raise ValueError(f"{one}: hole callouts and centre marks need a circle or arc")
        out.append((str(one), e))
    return out


def _hole_callouts(d, sh, v, spec) -> dict:
    """One callout per hole: at each centre the smallest circle gets a balloon whose text is %HC (Solid Edge fills
    in the hole callout format of the dimension style for that hole type). Circles that are not holes give an
    empty callout and are skipped (or rejected when named explicitly)."""
    by_centre = {}
    for cid, c in _circles(v, spec):
        cx, cy = c.GetCenterPoint()
        key = (round(cx, 6), round(cy, 6))
        if key not in by_centre or c.Radius < by_centre[key][1].Radius:
            by_centre[key] = (cid, c)
    made, skipped = [], []
    try:
        for cid, c in by_centre.values():
            cx, cy = v.ViewToSheet(*c.GetCenterPoint())
            r = float(c.Radius) * float(safe(v, "ScaleFactor", 1.0) or 1.0)
            b = sh.Balloons.AddByTerminator(c.Reference, cx + r * 0.7071, cy + r * 0.7071, 0, False)
            b.Callout = 1
            b.BalloonText = "%HC"
            if not (safe(b, "BalloonDisplayedText") or "").strip():
                b.Delete()
                if spec is not None:
                    raise ValueError(f"{cid} is not a hole made by a hole feature (empty hole callout); use "
                                     "kind diameter for plain circles")
                skipped.append(cid)
                continue
            made.append((b, cid))
    except Exception:
        for b, _ in made:
            try:
                b.Delete()
            except Exception:  # noqa: BLE001
                pass
        raise
    boxes = _arrange_balloons(d, sh, v, [b for b, _ in made], callout=True)
    out = {"view": safe(v, "Name"), "sheet": safe(sh, "Name"), "callouts": []}
    for b, cid in made:
        cb = _callout_brief(b, cid)
        cb.pop("range_mm", None)
        if id(b) in boxes:
            cb["text_box_mm"] = [_mm(c) for c in boxes[id(b)]]
        else:
            cb["note"] = "no free spot around the view: left on the hole"
        out["callouts"].append(cb)
    if skipped:
        out["skipped_not_holes"] = skipped
    if not made:
        out["note"] = "no hole-feature circles in this view (holes show as circles in the view along their axis)"
    return out


def _center_marks(sh, v, spec) -> dict:
    if spec is None:
        raise ValueError("element1 is required for center_mark: a circle/arc id or a list of them (or use kind "
                         "centerlines for the whole view)")
    m0 = safe(sh.CenterMarks, "Count", 0)
    done = []
    for cid, c in _circles(v, spec):
        cx, cy = v.ViewToSheet(*c.GetCenterPoint())
        sh.CenterMarks.AddByCenter(c.Reference, cx, cy, 0, True)
        done.append(cid)
    return {"view": safe(v, "Name"), "sheet": safe(sh, "Name"), "center_marks_on": done,
            "center_marks_added": safe(sh.CenterMarks, "Count", 0) - m0}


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
    if kind == "hole_callout":
        with quiet(app):
            return _hole_callouts(d, sh, v, element1)
    if kind == "center_mark":
        with quiet(app):
            return _center_marks(sh, v, element1)
    if isinstance(element1, (list, tuple)):
        raise ValueError("a list of elements is only accepted for hole_callout and center_mark")
    if kind in ("centerlines", "model"):
        n0, m0, l0 = D.Count, safe(sh.CenterMarks, "Count", 0), safe(sh.CenterLines, "Count", 0)
        with quiet(app):
            if kind == "centerlines":
                _centerlines(v)
            else:
                v.RetrieveDimensions()
        n = D.Count
        return {"view": safe(v, "Name"), "sheet": safe(sh, "Name"),
                "added": [_dim_brief(D.Item(i), i, s) for i in range(n0 + 1, n + 1)],
                "center_marks_added": safe(sh.CenterMarks, "Count", 0) - m0,
                "center_lines_added": safe(sh.CenterLines, "Count", 0) - l0, "dimensions_on_sheet": n}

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
                    created.append((D.AddLength(e1.Reference), k1, e1, direction(e1) if k1 == "line" else None))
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
                    raise ValueError("kind must be length, diameter, radius, distance, overall, centerlines, center_mark, "
                                     "hole_callout or model")
            off = (10.0 if offset is None else offset) / 1000.0
            for dm, k, e, orient in created:
                if orient in ORIENTATION:
                    rx, ry = _ref_sheet(v, k, e)
                    ref = ry if orient == "horizontal" else rx
                    # a line's own length goes on the side of the view the line is nearest to
                    near = _nearest_side(v, orient, ref) if kind == "length" else None
                    _place(v, dm, orient, side if side in SIDES[orient] else near, off, ref)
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


# ---------------------------------------------------------------- parts lists and balloons
ANCHOR = {0: "upper_left", 1: "upper_right", 2: "lower_left", 3: "lower_right"}   # TableAnchorPoint


def _parts_list_box(pl):
    """Box (sheet m) of a parts list: shown column widths x header + data row heights, placed by its anchor."""
    try:
        ox, oy = pl.GetOrigin()
        cols = [c for _, c in items(pl.Columns)]
        shown = [c for c in cols if safe(c, "Show", True)]
        w = sum(float(safe(c, "Width", 0.0) or 0.0) for c in shown)
        h = float(safe(shown[0] if shown else cols[0], "HeaderRowHeight", 0.0) or 0.0) * \
            max(1, int(safe(pl, "NumberOfHeaderRows", 1) or 1))
        h += sum(float(safe(r, "RowHeight", 0.0) or 0.0) for _, r in items(pl.Rows))
        h += float(safe(pl, "TitleFixedRowHeight", 0.0) or 0.0) * (safe(safe(pl, "Titles"), "Count", 0) or 0)
    except Exception:  # noqa: BLE001
        return None
    a = safe(pl, "AnchorPoint", 0)
    x0 = ox - w if a in (1, 3) else ox
    y0 = oy if a in (2, 3) else oy - h
    return x0, y0, x0 + w, y0 + h


def _col_header(c, i=None):
    return safe(c, "Header") or safe(c, "HeaderRowValue") or (f"column {i}" if i else None)


def _parts_list_brief(pl, index, max_rows=200) -> dict:
    cols = [(i, c) for i, c in items(pl.Columns) if safe(c, "Show", True)]
    rows = []
    for ri, _ in items(pl.Rows):
        if ri > max_rows:
            break
        row = {}
        for ci, c in cols:
            try:
                row[_col_header(c, ci)] = safe(pl.Cell(ri, ci), "value")
            except Exception:  # noqa: BLE001
                pass
        rows.append(row)
    out = {"index": index, "name": safe(pl, "Name"), "row_count": safe(pl.Rows, "Count"),
           "columns": [_col_header(c, i) for i, c in cols], "rows": rows,
           "anchor": ANCHOR.get(safe(pl, "AnchorPoint"), safe(pl, "AnchorPoint")),
           "up_to_date": safe(pl, "IsUpToDate")}
    try:
        ox, oy = pl.GetOrigin()
        out["anchor_mm"] = [_mm(ox), _mm(oy)]
    except Exception:  # noqa: BLE001
        pass
    b = _parts_list_box(pl)
    if b:
        out["range_mm"] = [_mm(c) for c in b]
    if len(rows) < (out["row_count"] or 0):
        out["rows_truncated"] = True
    return out


def _balloon_circle(b):
    """(centre x, centre y, radius) of a balloon in sheet m. Its Range also covers the leader, so the centre is
    the key point farthest from the terminator and the radius the smallest distance from there to a side of the
    range (the leader leaves the range on at most two sides). None when the key points can't be read."""
    try:
        t = b.GetTerminator()
        tx, ty = float(t[1]), float(t[2])
        pts = [b.GetKeyPoint(k) for k in range(int(b.KeyPointCount))]
        x, y = max(((float(q[0]), float(q[1])) for q in pts), key=lambda q: (q[0] - tx) ** 2 + (q[1] - ty) ** 2)
        x0, y0, x1, y1 = b.Range()
    except Exception:  # noqa: BLE001
        return None
    r = min(x - x0, x1 - x, y - y0, y1 - y)
    return (x, y, r) if r > 1e-5 else None


def _balloon_brief(b) -> dict:
    out = {"text": safe(b, "BalloonDisplayedText")}
    low = safe(b, "BalloonDisplayedTextLower")
    if low:
        out["lower_text"] = low
    try:
        c = _balloon_circle(b)
        if c:   # the balloon itself; its leader runs from there to points_at_mm
            out["range_mm"] = [_mm(c[0] - c[2]), _mm(c[1] - c[2]), _mm(c[0] + c[2]), _mm(c[1] + c[2])]
            t = b.GetTerminator()
            out["points_at_mm"] = [_mm(t[1]), _mm(t[2])]
        else:
            out["range_mm"] = [_mm(c) for c in b.Range()]
    except Exception:  # noqa: BLE001
        pass
    return out


def _arrange_balloons(d, sh, v, balloons, callout: bool = False) -> dict:
    """Put balloons on a ring just outside view v, each near the direction of the part it points at, inside the
    sheet border and clear of the other views, the title block, parts lists and each other (Solid Edge puts
    auto-balloons on an outline around the view, wherever that runs). When the ring has no free place the
    next, wider ring is tried.
    callout=True: the balloons are callouts sitting on their terminator; Move does not move them, so a leader is
    switched on and its end vertex (where the text starts, vertically centred) is put on the ring.
    Returns {id(balloon): text box (sheet m)} for the ones placed; the others stay where Solid Edge put them."""
    boxes: dict = {}
    spots = []
    if not balloons:
        return boxes
    x0, y0, x1, y1 = v.Range()
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    obstacles = _obstacles(d, sh, exclude=(safe(v, "Name"),))
    brd = _border(sh)
    placed = []
    todo = []
    for b in balloons:
        try:
            t = b.GetTerminator()
            tx, ty = float(t[1]), float(t[2])
            c = None if callout else _balloon_circle(b)
            if c:
                box0 = (c[0] - c[2], c[1] - c[2], c[0] + c[2], c[1] + c[2])
            else:
                box0 = tuple(b.Range())
        except Exception:  # noqa: BLE001
            continue
        todo.append((math.atan2(ty - cy, tx - cx), b, box0, (tx, ty)))
    todo.sort(key=lambda r: r[0])
    for ang, b, (bx0, by0, bx1, by1), (tx, ty) in todo:
        bw, bh = bx1 - bx0, by1 - by0
        choice = None
        for ring in range(3):
            m = 0.008 + max(bw, bh) / 2 + ring * (max(bw, bh) + 0.004)
            E = (x0 - m, y0 - m, x1 + m, y1 + m)
            W, H = E[2] - E[0], E[3] - E[1]
            P = 2 * (W + H)

            def at(q):   # point at perimeter parameter q, counter-clockwise from the lower-left corner
                q %= P
                if q < W:
                    return E[0] + q, E[1]
                if q < W + H:
                    return E[2], E[1] + q - W
                if q < 2 * W + H:
                    return E[2] - (q - W - H), E[3]
                return E[0], E[3] - (q - 2 * W - H)

            # start where the ray from the view centre through the terminator leaves the ring
            dx, dy = tx - cx, ty - cy
            if abs(dx) < 1e-9 and abs(dy) < 1e-9:
                dx = 1.0
            f = min((W / 2) / abs(dx) if abs(dx) > 1e-12 else 1e9, (H / 2) / abs(dy) if abs(dy) > 1e-12 else 1e9)
            sx, sy = cx + dx * f, cy + dy * f
            q0 = min((abs(at(q)[0] - sx) + abs(at(q)[1] - sy), q)
                     for q in [i * 0.002 for i in range(int(P / 0.002))])[1]
            for j in range(int(P / 0.004)):
                for q in ((q0 + j * 0.004, q0 - j * 0.004) if j else (q0,)):
                    px, py = at(q)
                    box = (px - bw / 2, py - bh / 2, px + bw / 2, py + bh / 2)
                    if box[0] >= brd[0] + 0.002 and box[1] >= brd[1] + 0.002 and box[2] <= brd[2] - 0.002 and \
                            box[3] <= brd[3] - 0.002 and \
                            not any(_boxes_overlap(box, o, 0.002) for o in obstacles + placed):
                        choice = (px, py, box)
                        break
                if choice:
                    break
            if choice:
                break
        if choice is None:
            continue
        px, py, box = choice
        if callout:
            b.Leader = True
            b.AddVertex(px - bw / 2, py, 0.0)
            boxes[id(b)] = box
        else:
            spots.append((b, px, py, box))
        placed.append(box)
    if spots:
        m = 0.008 + PAD
        corners = [(min(max(px, brd[0]), brd[2]), min(max(py, brd[1]), brd[3]))
                   for px, py in ((x0 - m, y0 - m), (x1 + m, y0 - m), (x1 + m, y1 + m), (x0 - m, y1 + m))]
        for i in _to_alignment_shape(sh, v, [(b, px, py) for b, px, py, _ in spots], corners):
            boxes[id(spots[i][0])] = spots[i][3]
    return boxes


def _to_alignment_shape(sh, v, spots, corners) -> list[int]:
    """Move parts-list balloons to their spots [(balloon, x, y)]. Such balloons sit on an alignment shape of the
    view (Balloon.Move does nothing on them, SetKeyPoint slides them along the shape to somewhere near): they
    are tied to a new shape, an open outline around the view through the spots and `corners`, where a balloon
    takes the vertex nearest to the point given. The shape follows the view. The outline Solid Edge made stays
    behind without balloons (deleting an alignment shape has crashed Solid Edge).
    Returns the indices of the spots whose balloon arrived."""
    x0, y0, x1, y1 = v.Range()
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    pts = [(px, py) for _, px, py in spots]
    pts += [c for c in corners if all(math.hypot(c[0] - px, c[1] - py) > 0.001 for px, py in pts)]
    pts.sort(key=lambda q: math.atan2(q[1] - cy, q[0] - cx))
    pts.append(pts[-1])   # the last point given is left out of the shape
    shape = sh.AnnotAlignmentShapes.AddAnnotAlignmentShape([q[0] for q in pts], [q[1] for q in pts])
    shape.UniformSpacing = False
    shape.MinimumSpacing = False   # else Solid Edge pushes neighbours apart along the shape
    shape.DrawingView = v

    def arrived(b, px, py):
        c = _balloon_circle(b)
        return bool(c) and math.hypot(c[0] - px, c[1] - py) < 0.0005

    def tie(todo):
        for i in todo:
            b, px, py = spots[i]
            try:
                b.SetAlignmentShape(shape, px, py)
            except Exception:  # noqa: BLE001 - not a balloon that takes a shape: it stays where it is
                pass
        shape.MinimumSpacing = False   # a balloon is only redrawn at its new place when the shape changes
        return [i for i in todo if not arrived(*spots[i])]

    late = tie(range(len(spots)))
    if late:
        late = tie(late)
    return [i for i in range(len(spots)) if i not in late]


def _free_table_spot(d, sh, pl):
    """Lower-right corner for parts list pl as close as possible to its current one (on the title block, against
    the right border), clear of views, the title block and other parts lists; None if it fits nowhere."""
    box = _parts_list_box(pl)
    if box is None:
        return None
    w, h = box[2] - box[0], box[3] - box[1]
    x0, y0 = box[2], box[1]
    others = _obstacles(d, sh, exclude=(safe(pl, "Name"),))
    ss = sh.SheetSetup
    best, step = None, 0.005
    y = y0
    while y + h <= ss.SheetHeight - MARGIN + 1e-9:
        x = x0
        while x - w >= MARGIN - 1e-9:
            b = (x - w, y, x, y + h)
            if not any(_boxes_overlap(b, o, 0.003) for o in others):
                dist = (x - x0) ** 2 + (y - y0) ** 2
                if best is None or dist < best[0]:
                    best = (dist, x, y)
                break   # further left on this row is only farther away
            x -= step
        y += step
    return (best[1], best[2]) if best else None


def _saved_settings(table, name):
    """Exact saved-settings name (case-insensitive match) or an error listing them."""
    try:
        n, names = table.GetListOfSavedSettings(0, [])
        names = [str(x) for x in (names or ())]
    except Exception:  # noqa: BLE001
        names = []
    for x in names:
        if x.lower() == str(name).lower():
            return x
    raise ValueError(f"no saved settings {name!r}; available: {names}")


NO_BALLOON_ROOM = ("{n} balloon(s) found no free place around the view (clear of the other views, the tables, the "
                   "title block and the border) and stay where Solid Edge put them; move the view or the table")


def _settle_order(pl):
    """A new parts list comes sorted by file name, and the first change of its numbering makes Solid Edge sort
    it into assembly order (the order the parts were placed in) and renumber it. Do that once here, so that
    the rows and item numbers of a list stay as they are when it is edited later."""
    start = safe(pl, "ItemNumberStart")
    if start is None:
        return
    pl.ItemNumberStart = int(start) + 1
    pl.Update()
    pl.ItemNumberStart = int(start)
    pl.Update()


def _parts_list_options(pl, columns=None, item_start=None, item_increment=None) -> list[str]:
    done = []
    if columns is not None:
        cols = [(i, c) for i, c in items(pl.Columns)]
        heads = {(_col_header(c, i) or "").lower(): c for i, c in cols}
        want = [str(x).lower() for x in columns]
        missing = [x for x, w in zip(columns, want) if w not in heads]
        if missing:
            raise ValueError(f"no column(s) {missing}; columns: {[_col_header(c, i) for i, c in cols]}")
        for h, c in heads.items():
            c.Show = h in want
        done.append(f"columns shown: {columns}")
    if item_start is not None:
        pl.ItemNumberStart = int(item_start)
        done.append(f"item numbers start at {item_start}")
    if item_increment is not None:
        pl.ItemNumberIncrement = int(item_increment)
        done.append(f"item numbers step {item_increment}")
    if done:
        pl.Update()
    return done


def parts_list(app, document=None, action: str = "add", view=None, sheet=None, balloons: bool = True,
               position=None, index: int | None = None, saved_settings: str | None = None,
               columns: list[str] | None = None, item_start: int | None = None,
               item_increment: int | None = None) -> dict:
    d = _draft(app, document)
    if action in ("edit", "balloons"):
        n = d.PartsLists.Count
        if n == 0:
            raise ValueError("the drawing has no parts list yet (action add)")
        if index is None and n == 1:
            index = 1
        if index is None or not 1 <= index <= n:
            raise ValueError(f"index (1..{n}) of the parts list is required (see se_drawing_info)")
        pl = d.PartsLists.Item(index)
        out: dict[str, Any] = {}
        with quiet(app):
            if action == "balloons":
                sh, v = _view(d, view, sheet)
                if not safe(v, "ModelLink"):
                    raise ValueError(f"{safe(v, 'Name')} shows no model")
                if safe(d.ActiveSheet, "Name") != safe(sh, "Name"):
                    sh.Activate()
                pl.Active = True
                nb = sh.Balloons.Count
                start, step = safe(pl, "ItemNumberStart"), safe(pl, "ItemNumberIncrement")
                d.PartsLists.Add(v, "", 1, 0)   # balloons only, linked to the active parts list
                # adding balloons resets the list's item numbering to 1, 2, ...: put it back
                if start is not None and (safe(pl, "ItemNumberStart"), safe(pl, "ItemNumberIncrement")) != \
                        (start, step):
                    pl.ItemNumberStart = start
                    pl.ItemNumberIncrement = step
                pl.Update()
                new = [sh.Balloons.Item(i) for i in range(nb + 1, sh.Balloons.Count + 1)]
                lost = len(new) - len(_arrange_balloons(d, sh, v, new))
                out.update(view=safe(v, "Name"), balloons=[_balloon_brief(b) for b in new])
                if lost:
                    out["warnings"] = [NO_BALLOON_ROOM.format(n=lost)]
            done = _parts_list_options(pl, columns, item_start, item_increment)
            if position is not None:
                pl.SetOrigin(position[0] / 1000.0, position[1] / 1000.0)
                done.append("moved")
        if done:
            out["done"] = done
        out["parts_list"] = _parts_list_brief(pl, index)
        return out
    if action == "delete":
        n = d.PartsLists.Count
        if index is None or not 1 <= index <= n:
            raise ValueError(f"index (1..{n}) of the parts list to delete is required (see se_drawing_info)")
        pl = d.PartsLists.Item(index)
        name = safe(pl, "Name")
        with quiet(app):
            pl.Delete()
        return {"deleted": name, "parts_lists": [_parts_list_brief(p, i, 0) for i, p in items(d.PartsLists)],
                "note": "balloons stay on the sheet; delete them in Solid Edge if they are no longer wanted"}
    if action != "add":
        raise ValueError("action must be add, edit, balloons or delete")
    sh, v = _view(d, view, sheet)
    if not safe(v, "ModelLink"):
        raise ValueError(f"{safe(v, 'Name')} shows no model: a parts list needs a part or assembly view")
    warnings = []
    with quiet(app):
        if safe(d.ActiveSheet, "Name") != safe(sh, "Name"):
            sh.Activate()   # parts lists go on the active sheet
        nb = sh.Balloons.Count
        settings = ""
        if saved_settings:
            if d.PartsLists.Count:
                settings = _saved_settings(d.PartsLists.Item(1), saved_settings)
            else:   # the list of saved settings comes from a parts list: probe with a temporary one
                tmp = d.PartsLists.Add(v, "", 0, 1)
                try:
                    settings = _saved_settings(tmp, saved_settings)
                finally:
                    tmp.Delete()
        pl = d.PartsLists.Add(v, settings, 1 if balloons else 0, 1)
        try:
            _settle_order(pl)
            done = _parts_list_options(pl, columns, item_start, item_increment)
        except Exception:   # e.g. an unknown column: leave nothing behind
            for i in range(sh.Balloons.Count, nb, -1):
                sh.Balloons.Item(i).Delete()
            pl.Delete()
            raise
        pl.AnchorPoint = 3   # lower right: sits on the title block, grows upwards
        if position is not None:
            pl.SetOrigin(position[0] / 1000.0, position[1] / 1000.0)
        else:
            pl.SetOrigin(*_title_block(sh))
            spot = _free_table_spot(d, sh, pl)
            if spot is not None:
                pl.SetOrigin(*spot)
        new = [sh.Balloons.Item(i) for i in range(nb + 1, sh.Balloons.Count + 1)]
        lost = len(new) - len(_arrange_balloons(d, sh, v, new))
        if lost:
            warnings.append(NO_BALLOON_ROOM.format(n=lost))
    box = _parts_list_box(pl)
    if box:
        hits = [safe(x, "Name") for x in _views(sh) if _boxes_overlap(box, tuple(x.Range()))]
        if hits:
            warnings.append(f"the parts list overlaps {hits}; move it (position) or the views")
        if not _on_sheet(sh, box):
            warnings.append("the parts list runs off the sheet; give position or use a bigger sheet")
    i = d.PartsLists.Count
    out = {"sheet": safe(sh, "Name"), "view": safe(v, "Name"), "parts_list": _parts_list_brief(pl, i),
           "balloons": [_balloon_brief(b) for b in new]}
    if balloons and not new and nb:
        have = _balloon_counts(sh)["balloons"]
        if have:   # Solid Edge makes no second set of balloons on a view; the ones there show the item numbers
            # of the parts list that was added or renumbered last (verified: 1, 2 -> 10, 20 -> list 1 again)
            out["note"] = (f"no new balloons: the {have} item balloon(s) already on the sheet now show this "
                           "parts list's item numbers (balloons follow the parts list added or renumbered last)")
    if settings:
        out["saved_settings"] = settings
    if done:
        out["done"] = done
    if warnings:
        out["warnings"] = warnings
    return out


# ---------------------------------------------------------------- hole tables
HOLE_TABLE_TYPES = {"view": 0, "selection": 1}   # HoleTableType igByDrawingView / igByUserSelection


def _hole_table_brief(t, index, max_rows=200) -> dict:
    out = _parts_list_brief(t, index, max_rows)
    out["type"] = next((k for k, c in HOLE_TABLE_TYPES.items() if c == safe(t, "HoleTableType")),
                       safe(t, "HoleTableType"))
    return out


DV_CURVES = ("DVLines2d", "DVArcs2d", "DVCircles2d", "DVEllipses2d", "DVEllipticalArcs2d", "DVBSplineCurves2d",
             "DVLineStrings2d")


def _geometry_box(v):
    """(x0, y0, x1, y1) of the view's model edges in view coordinates (model size, meters), or None. The view's own
    Range() is no use for this: it is in paper size and wider than the edges."""
    box = None
    for name in DV_CURVES:
        coll = safe(v, name)
        if coll is None:
            continue
        for _, e in items(coll):
            try:
                b = e.Range()
            except Exception:  # noqa: BLE001
                continue
            box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    return box


def _origin_point(v, spec):
    """(reference element, keypoint index, sheet point, offset) for a hole table origin: a circle/arc centre, the
    end of a line nearest the view's lower-left corner, or (default) the lower-left corner of the view's edges.
    Solid Edge takes only a keypoint of a view edge as origin, so when the corner itself has no point (rounded or
    cut corner) the default is the nearest line end and offset is its (dx, dy) from the corner in model meters;
    otherwise offset is None."""
    if spec is not None:
        k, e = _element(v, spec)
        if k != "line":
            return e.Reference, 0, v.ViewToSheet(*e.GetCenterPoint()), None
        lines, corner = [e], None
    else:
        lines = [ln for _, ln in items(v.DVLines2d)]
        if not lines:
            raise ValueError(f"{safe(v, 'Name')} has no lines for a default origin; give origin (a circle id)")
        box = _geometry_box(v)
        corner = (box[0], box[1])
    # KeypointIndexConstants: igLineStart 0, igLineEnd 1
    cands = [(ln, k, p) for ln in lines for k, p in ((0, ln.GetStartPoint()), (1, ln.GetEndPoint()))]
    if corner is None:
        ln, k, p = min(cands, key=lambda c: sum(v.ViewToSheet(*c[2])))
        return ln.Reference, k, v.ViewToSheet(*p), None
    # nearest the corner; of equally near ends the one on the left edge, so that only Y is off
    ln, k, p = min(cands, key=lambda c: (round(math.hypot(c[2][0] - corner[0], c[2][1] - corner[1]), 9), c[2][0]))
    off = (p[0] - corner[0], p[1] - corner[1])
    return ln.Reference, k, v.ViewToSheet(*p), (off if max(abs(off[0]), abs(off[1])) > 1e-7 else None)


def hole_table(app, document=None, action: str = "add", view=None, sheet=None, holes=None, origin=None,
               position=None, saved_settings: str | None = None, index: int | None = None) -> dict:
    d = _draft(app, document)
    T = d.HoleTables2
    if action == "delete":
        n = T.Count
        if index is None or not 1 <= index <= n:
            raise ValueError(f"index (1..{n}) of the hole table to delete is required (see se_drawing_info)")
        t = T.Item(index)
        name = safe(t, "Name")
        with quiet(app):
            t.Delete()
        return {"deleted": name, "hole_tables": [_hole_table_brief(x, i, 0) for i, x in items(T)]}
    if action != "add":
        raise ValueError("action must be add or delete")
    sh, v = _view(d, view, sheet)
    if not safe(v, "ModelLink"):
        raise ValueError(f"{safe(v, 'Name')} shows no model")
    chosen = _circles(v, holes) if holes is not None else None
    warnings = []
    with quiet(app):
        if safe(d.ActiveSheet, "Name") != safe(sh, "Name"):
            sh.Activate()   # tables go on the active sheet
        ref, key, opt, off = _origin_point(v, origin)
        settings = "ISO"
        t = T.Add(settings, HOLE_TABLE_TYPES["selection" if chosen else "view"])
        try:
            if saved_settings:
                settings = _saved_settings(t, saved_settings)
                if settings != "ISO":
                    t.Delete()
                    t = T.Add(settings, HOLE_TABLE_TYPES["selection" if chosen else "view"])
            t.AddNewXYoriginEx(ref, key)
            if chosen:
                for _, c in chosen:
                    t.AddHole(c.Reference, 1)
            else:
                t.AttachDrawingView(v)
            t.Update()
            if not safe(t.Rows, "Count", 0):
                raise ValueError(f"no holes found in {safe(v, 'Name')} (holes show as circles in the view along "
                                 "their axis; plain circles that are not hole features need holes=[...])")
            t.AnchorPoint = 3   # lower right, like the parts list: sits on the title block and grows upwards
            if position is not None:
                t.SetOrigin(position[0] / 1000.0, position[1] / 1000.0)
            else:
                t.SetOrigin(*_title_block(sh))
                spot = _free_table_spot(d, sh, t)
                if spot is not None:
                    t.SetOrigin(*spot)
                else:
                    warnings.append("no free spot for the table; give position or use a bigger sheet")
        except Exception:
            try:
                t.Delete()
            except Exception:  # noqa: BLE001
                pass
            raise
    box = _parts_list_box(t)
    if box:
        hits = [safe(x, "Name") for x in _views(sh) if _boxes_overlap(box, tuple(x.Range()))]
        if hits:
            warnings.append(f"the hole table overlaps {hits}; move it (position) or the views")
    out = {"sheet": safe(sh, "Name"), "view": safe(v, "Name"), "saved_settings": settings,
           "origin_mm": [_mm(opt[0]), _mm(opt[1])], "hole_table": _hole_table_brief(t, T.Count),
           "note": "X/Y are measured from the origin (marked on the view); the holes are tagged on the view"}
    if off:
        out["origin_offset_mm"] = [_mm(off[0]), _mm(off[1])]
        warnings.insert(0, f"{safe(v, 'Name')} has no point at its lower-left corner (rounded or cut corner), and "
                           "Solid Edge takes only a point of the view's edges as origin: X/Y are measured from the "
                           f"nearest line end, {out['origin_offset_mm']} mm (model size) from the corner. Add "
                           "origin_offset_mm to X/Y for distances from the corner, or give origin (a hole "
                           "\"circle:N\" or a line id)")
    if warnings:
        out["warnings"] = warnings
    return out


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
