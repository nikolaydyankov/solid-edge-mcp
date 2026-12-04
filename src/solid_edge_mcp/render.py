"""Offscreen model renderer for screenshots while Solid Edge is minimized.

Solid Edge only draws into its window: View.SaveAsImage returns a window-sized (tiny) image when the application is
minimized, even with an explicit width/height. So the model is exported as STL (exact for planar faces, tessellated
for curved ones) plus the true B-rep edges (Edge.GetStrokeData), and drawn here with Pillow: orthographic camera,
back-face culling, flat shading and a depth buffer, so parts that touch or cross each other (pins in holes, faces in
contact) are drawn correctly. Each triangle's depth plane is evaluated over its bounding box with ImageMath (C speed,
no numpy needed). Edge pieces are drawn unless they lie behind the depth buffer. Rendered at 2x and downsampled.
"""
from __future__ import annotations

import io
import math
import struct
from array import array

# eye direction (from the model towards the viewer) and screen-up for the named views. Iso matches Solid Edge's
# (X to the lower right, Y to the upper right, Z up).
VIEWS = {
    "iso": ((1, -1, 1), (0, 0, 1)),
    "dimetric": ((1, -2.2, 1.3), (0, 0, 1)),
    "trimetric": ((1.6, -2.4, 1.6), (0, 0, 1)),
    "top": ((0, 0, 1), (0, 1, 0)),
    "bottom": ((0, 0, -1), (0, -1, 0)),
    "front": ((0, -1, 0), (0, 0, 1)),
    "back": ((0, 1, 0), (0, 0, 1)),
    "right": ((1, 0, 0), (0, 0, 1)),
    "left": ((-1, 0, 0), (0, 0, 1)),
}
VIEWS["isometric"] = VIEWS["iso"]

PALETTE = [(176, 190, 210), (214, 184, 150), (160, 200, 170), (208, 168, 180), (200, 200, 150), (170, 170, 214),
           (150, 200, 205), (215, 175, 140)]
BACKGROUND = (250, 251, 253)
EDGE = (35, 38, 45)


# ---------------------------------------------------------------- vectors
def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _unit(v):
    n = math.sqrt(_dot(v, v)) or 1.0
    return (v[0] / n, v[1] / n, v[2] / n)


# ---------------------------------------------------------------- STL
def read_stl(data: bytes) -> list[tuple]:
    """Triangles [(p1, p2, p3), ...] from binary or ASCII STL, in the file's units."""
    if len(data) >= 84:
        n = struct.unpack_from("<I", data, 80)[0]
        if 84 + 50 * n == len(data):
            tris = []
            for i in range(n):
                v = struct.unpack_from("<9f", data, 84 + 50 * i + 12)
                tris.append((v[0:3], v[3:6], v[6:9]))
            return tris
    pts = []
    for line in data.decode("ascii", "replace").splitlines():
        s = line.split()
        if len(s) == 4 and s[0] == "vertex":
            pts.append(tuple(float(c) for c in s[1:]))
    return [tuple(pts[i:i + 3]) for i in range(0, len(pts) - 2, 3)]


def bounds(points) -> tuple:
    xs, ys, zs = zip(*points)
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


def feature_edges(tris, angle_deg: float = 35.0) -> list:
    """Edges of a triangle mesh where the surface creases (neighbouring triangles meet at more than angle_deg) or
    that border a single triangle, as 2-point polylines. A stand-in for the B-rep edges when reading those over COM
    would take too long (two calls per edge)."""
    cos_t = math.cos(math.radians(angle_deg))
    adj = {}
    for t in tris:
        n = _cross(_sub(t[1], t[0]), _sub(t[2], t[0]))
        ln = math.sqrt(_dot(n, n))
        if ln == 0:
            continue
        n = (n[0] / ln, n[1] / ln, n[2] / ln)
        ks = [(round(p[0], 9), round(p[1], 9), round(p[2], 9)) for p in t]
        for i in range(3):
            a, b = ks[i], ks[(i + 1) % 3]
            adj.setdefault((a, b) if a < b else (b, a), []).append(n)
    return [[a, b] for (a, b), ns in adj.items() if len(ns) != 2 or _dot(ns[0], ns[1]) < cos_t]


# ---------------------------------------------------------------- render
def render(meshes, edges, view: str = "iso", size: int = 1024, eye=None, up=None) -> bytes:
    """meshes: [(triangles, rgb)], edges: [polyline points] (model coordinates, any consistent unit).
    Returns PNG bytes, cropped to the model with a small margin and fitted into size x size."""
    from PIL import Image, ImageChops, ImageDraw, ImageMath

    if eye is None:
        eye, up = VIEWS[view]
    e = _unit(eye)
    up = up or (0, 0, 1)
    if abs(_dot(_unit(up), e)) > 0.999:
        up = (0, 1, 0)
    r = _unit(_cross(up, e))
    u = _cross(e, r)
    light = _unit((e[0] + 0.35 * u[0] - 0.25 * r[0], e[1] + 0.35 * u[1] - 0.25 * r[1],
                   e[2] + 0.35 * u[2] - 0.25 * r[2]))

    allpts = [p for tris, _ in meshes for t in tris for p in t] + [p for pl in edges for p in pl]
    if not allpts:
        raise ValueError("nothing to render (no geometry)")
    proj = [(_dot(p, r), _dot(p, u)) for p in allpts]
    x0, x1 = min(p[0] for p in proj), max(p[0] for p in proj)
    y0, y1 = min(p[1] for p in proj), max(p[1] for p in proj)
    (bx0, by0, bz0), (bx1, by1, bz1) = bounds(allpts)
    diag = math.dist((bx0, by0, bz0), (bx1, by1, bz1)) or 1.0
    ss = 2
    W = H = size * ss
    span = max(x1 - x0, y1 - y0) or 1.0
    k = (W * 0.92) / span
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    def P(p):
        return (W / 2 + (_dot(p, r) - cx) * k, H / 2 - (_dot(p, u) - cy) * k)

    tris = []  # (screen points, vertex depths, colour); depth = distance towards the viewer
    for mesh, rgb in meshes:
        for a, b, c in mesh:
            n = _cross(_sub(b, a), _sub(c, a))
            ln = math.sqrt(_dot(n, n))
            if ln == 0:
                continue
            n = (n[0] / ln, n[1] / ln, n[2] / ln)
            if _dot(n, e) <= 1e-9:  # back face (solids are closed, outward normals)
                continue
            lum = 0.42 + 0.58 * max(0.0, _dot(n, light))
            col = tuple(min(255, int(ch * lum + 18)) for ch in rgb)
            tris.append(((P(a), P(b), P(c)), (_dot(a, e), _dot(b, e), _dot(c, e)), col))

    # Depth buffer: per triangle, its depth plane z = A*x + B*y + C is evaluated over its bounding box with ImageMath
    # (C speed) on ramp images holding each pixel's x / y, and the triangle is painted where it is nearer.
    im = Image.new("RGB", (W, H), BACKGROUND)
    zbuf = Image.new("F", (W, H), -1e30)
    row = array("f", [x + 0.5 for x in range(W)]).tobytes()
    xr = Image.frombytes("F", (W, H), row * H)
    yr = xr.transpose(Image.Transpose.TRANSPOSE)
    for pts, ds, col in tris:
        (x0_, y0_), (x1_, y1_), (x2_, y2_) = pts
        den = (y1_ - y2_) * (x0_ - x2_) + (x2_ - x1_) * (y0_ - y2_)
        if abs(den) < 1e-9:
            continue  # edge-on
        # barycentric weights are linear in x, y, so depth is too: solve for its coefficients
        A = ((y1_ - y2_) * (ds[0] - ds[2]) + (y2_ - y0_) * (ds[1] - ds[2])) / den
        B = ((x2_ - x1_) * (ds[0] - ds[2]) + (x0_ - x2_) * (ds[1] - ds[2])) / den
        C = ds[0] - A * x0_ - B * y0_
        bx0 = max(0, int(min(x0_, x1_, x2_)) - ss)
        by0 = max(0, int(min(y0_, y1_, y2_)) - ss)
        bx1 = min(W, int(max(x0_, x1_, x2_)) + ss + 2)
        by1 = min(H, int(max(y0_, y1_, y2_)) + ss + 2)
        if bx1 <= bx0 or by1 <= by0:
            continue
        box = (bx0, by0, bx1, by1)
        m = Image.new("L", (bx1 - bx0, by1 - by0), 0)
        local = [(x - bx0, y - by0) for x, y in pts]
        dm = ImageDraw.Draw(m)
        dm.polygon(local, fill=255)
        dm.line(local + [local[0]], fill=255, width=ss)  # overlap neighbours slightly: no hairline cracks
        zt = ImageMath.lambda_eval(lambda a: a["X"] * A + a["Y"] * B + C, X=xr.crop(box), Y=yr.crop(box))
        near = ImageMath.lambda_eval(lambda a: a["convert"]((a["z"] > a["o"]) * 255, "L"), z=zt,
                                     o=zbuf.crop(box))
        win = ImageChops.multiply(near, m)
        im.paste(col, box, win)
        zbuf.paste(zt, box, win)

    dr = ImageDraw.Draw(im)
    zb = zbuf.load()
    eps = diag * 0.003
    step = 3.0 / k  # ~3 px (at 2x) per edge piece
    lw = max(2, round(size / 512) * ss)
    for pl in edges:
        for a, b in zip(pl, pl[1:]):
            m_ = max(1, int(math.dist(a, b) / step))
            for i in range(m_):
                p = tuple(a[j] + (b[j] - a[j]) * i / m_ for j in range(3))
                q = tuple(a[j] + (b[j] - a[j]) * (i + 1) / m_ for j in range(3))
                sp, sq = P(p), P(q)
                xi, yi = int((sp[0] + sq[0]) / 2), int((sp[1] + sq[1]) / 2)
                if 0 <= xi < W and 0 <= yi < H and (_dot(p, e) + _dot(q, e)) / 2 < zb[xi, yi] - eps:
                    continue  # behind the front-most surface here
                dr.line((sp, sq), fill=EDGE, width=lw)
    im = im.resize((size, size), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return buf.getvalue()
