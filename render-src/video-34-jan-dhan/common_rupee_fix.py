import json, math
import numpy as np
import cairo

W, H, FPS = 1920, 1080, 30
A = "/mnt/project-files/yt-test/assets/"

def hexc(h, a=1.0):
    h = h.lstrip("#")
    return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

NAVY0 = hexc("070D1A"); NAVY1 = hexc("13213D")
AMBER = hexc("F5A524"); AMBER2 = hexc("FFCF6B")
WHITE = hexc("F4F6FA"); MUTED = hexc("8A9BB8"); SLATE = hexc("3D5A88")
LAND = hexc("22324F"); LANDS = hexc("34496F"); OCEAN = hexc("0D1830")
TEAL = hexc("3CC8B4"); CORAL = hexc("F0656A"); BLUE = hexc("5B8DEF"); GREEN = hexc("7BD389")
INK = hexc("0B1426")

def A_(c, a): return (c[0], c[1], c[2], a)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lin(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= b)
def eo3(x): return 1 - (1 - x) ** 3
def eo5(x): return 1 - (1 - x) ** 5
def eio(x): return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2
def eback(x, s=1.6):
    x -= 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2
def P(t, a, b, e=eo3): return e(lin(t, a, b))
def mix(a, b, p): return a + (b - a) * p
def mixc(c1, c2, p): return tuple(mix(x, y, p) for x, y in zip(c1, c2))

def font(ctx, size, weight="Bold"):
    ctx.select_font_face(f"InterV {weight}", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text_w(ctx, s, spacing=0.0):
    return ctx.text_extents(s).x_advance + spacing * max(0, len(s) - 1)

def _draw_text(ctx, s, x, y, spacing):
    if spacing == 0:
        ctx.move_to(x, y); ctx.show_text(s); return
    for ch in s:
        ctx.move_to(x, y); ctx.show_text(ch)
        x += ctx.text_extents(ch).x_advance + spacing

def text(ctx, s, x, y, col, align="left", spacing=0.0, shadow=0.0):
    if "\u20b9" in s:   # Inter has no rupee glyph: draw it as a shape between text parts
        from fx import rupee
        size = ctx.get_font_matrix().xx; parts = s.split("\u20b9")
        w = sum(text_w(ctx, p, spacing) for p in parts) + (len(parts) - 1) * (size * 0.62 + spacing) + spacing * sum(1 for p in parts[1:] if p)
        if align == "center": x -= w / 2
        elif align == "right": x -= w
        for k, p in enumerate(parts):
            if p: x += text(ctx, p, x, y, col, spacing=spacing, shadow=shadow) + (spacing if k < len(parts) - 1 else 0)
            if k < len(parts) - 1:
                if shadow > 0: rupee(ctx, x, y + 3, size, (0, 0, 0, 0.35 * shadow * col[3]))
                x += rupee(ctx, x, y, size, col) + (spacing if parts[k + 1] else 0)
        return w
    w = text_w(ctx, s, spacing)
    if align == "center": x -= w / 2
    elif align == "right": x -= w
    if shadow > 0:
        for dx, dy, a in [(0, 4, 0.35), (0, 2, 0.35), (2, 3, 0.2), (-2, 3, 0.2)]:
            ctx.set_source_rgba(0, 0, 0, a * shadow * col[3])
            _draw_text(ctx, s, x + dx, y + dy, spacing)
    ctx.set_source_rgba(*col)
    _draw_text(ctx, s, x, y, spacing)
    return w

def rrect(ctx, x, y, w, h, r):
    r = max(0, min(r, h / 2, w / 2))
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()

def glow(ctx, x, y, r, col, a):
    if a <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a)
    g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

def panel(ctx, x, y, w, h, a, r=22, accent=None):
    ctx.set_source_rgba(0.06, 0.1, 0.2, 0.8 * a); rrect(ctx, x, y, w, h, r); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.1 * a); ctx.set_line_width(1.5); rrect(ctx, x, y, w, h, r); ctx.stroke()
    if accent is not None:
        ctx.set_source_rgba(*accent[:3], a); rrect(ctx, x, y + 26, 5, h - 52, 2.5); ctx.fill()

FLAGS = {}
def flag(ctx, code, x, y, w, alpha=1.0):
    if code not in FLAGS:
        FLAGS[code] = cairo.ImageSurface.create_from_png(A + f"flags/{code}.png")
    s = FLAGS[code]; h = w * 0.75
    ctx.save(); rrect(ctx, x, y, w, h, w * 0.1); ctx.clip()
    ctx.translate(x, y); ctx.scale(w / s.get_width(), h / s.get_height())
    ctx.set_source_surface(s, 0, 0); ctx.paint_with_alpha(alpha); ctx.restore()
    ctx.set_line_width(1.5); ctx.set_source_rgba(1, 1, 1, 0.2 * alpha)
    rrect(ctx, x, y, w, h, w * 0.1); ctx.stroke()

def flag_circle(ctx, code, cx, cy, r, alpha=1.0, ring=AMBER):
    if code not in FLAGS:
        FLAGS[code] = cairo.ImageSurface.create_from_png(A + f"flags/{code}.png")
    s = FLAGS[code]
    ctx.save(); ctx.arc(cx, cy, r, 0, 6.283); ctx.clip()
    sc = 2 * r / s.get_height()
    ctx.translate(cx - s.get_width() * sc / 2, cy - r); ctx.scale(sc, sc)
    ctx.set_source_surface(s, 0, 0); ctx.paint_with_alpha(alpha); ctx.restore()
    ctx.set_line_width(3); ctx.set_source_rgba(*ring[:3], alpha); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

def money(v):
    return "$" + f"{int(round(v)):,}"

def camera(ctx, cx, cy, s):
    ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy)

rng = np.random.default_rng(7)
DUST = rng.random((70, 4))
GRAIN = []
for i in range(4):
    n = (rng.random((H // 2, W // 2)) * 255).astype(np.uint8)
    arr = np.zeros((H // 2, W // 2, 4), np.uint8)
    arr[..., 0] = arr[..., 1] = arr[..., 2] = n; arr[..., 3] = 255
    GRAIN.append(cairo.ImageSurface.create_for_data(bytearray(arr.tobytes()), cairo.FORMAT_ARGB32, W // 2, H // 2))

def background(ctx, t, accent=0.0):
    g = cairo.RadialGradient(W * 0.5, H * 0.42, 50, W * 0.5, H * 0.5, W * 0.75)
    g.add_color_stop_rgba(0, *NAVY1); g.add_color_stop_rgba(1, *NAVY0)
    ctx.set_source(g); ctx.paint()
    lx = W * (0.25 + 0.1 * math.sin(t * 0.21)); ly = H * (0.3 + 0.08 * math.cos(t * 0.17))
    glow(ctx, lx, ly, 900, AMBER, 0.05 + 0.05 * accent)
    glow(ctx, W * 0.85, H * 0.9, 800, hexc("2B6CB0"), 0.07)
    off = (t * 6) % 48
    ctx.set_source_rgba(1, 1, 1, 0.04)
    for gx in range(-48, W + 48, 48):
        for gy in range(-48, H + 48, 48):
            ctx.rectangle(gx + off - 1.2, gy + off * 0.5 - 1.2, 2.4, 2.4)
    ctx.fill()
    for x, y, s, ph in DUST:
        px = (x * W + t * 8 * (0.5 + s)) % W
        py = (y * H - t * 5 * (0.3 + s)) % H
        a = 0.06 + 0.1 * (0.5 + 0.5 * math.sin(t * 1.3 + ph * 6.28))
        ctx.set_source_rgba(1, 0.9, 0.7, a)
        ctx.arc(px, py, 1 + 2.2 * s, 0, 6.283); ctx.fill()

def finish(ctx, fi, grain=0.035):
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, W * 0.72)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.5)
    ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.scale(2, 2)
    ctx.set_source_surface(GRAIN[(fi // 2) % len(GRAIN)], 0, 0)
    ctx.set_operator(cairo.OPERATOR_OVERLAY); ctx.paint_with_alpha(grain)
    ctx.restore()

# ---------- globe ----------
GEO = json.load(open(A + "countries-110m.geo.json"))
def _rings(geom):
    if geom["type"] == "Polygon":
        return [np.radians(np.array(r)) for r in geom["coordinates"]]
    return [np.radians(np.array(r)) for poly in geom["coordinates"] for r in poly]
COUNTRIES = [(str(f.get("id", "")), _rings(f["geometry"])) for f in GEO["features"] if f.get("geometry")]

def ortho(lon, lat, lon0, lat0):
    cl = np.cos(lat)
    x = cl * np.sin(lon - lon0)
    y = np.cos(lat0) * np.sin(lat) - np.sin(lat0) * cl * np.cos(lon - lon0)
    c = np.sin(lat0) * np.sin(lat) + np.cos(lat0) * cl * np.cos(lon - lon0)
    return x, y, c

def _poly(ctx, cx, cy, R, x, y, c, close):
    px = cx + R * x; py = cy - R * y
    if close:
        ctx.move_to(px[0], py[0])
        for a, b in zip(px[1:], py[1:]): ctx.line_to(a, b)
        ctx.close_path()
    else:
        pen = False
        for a, b, cc in zip(px, py, c):
            if cc < 0: pen = False; continue
            if pen: ctx.line_to(a, b)
            else: ctx.move_to(a, b); pen = True

def globe(ctx, cx, cy, R, lon0d, lat0d, highlights, alpha=1.0, line_only=False, hcol=AMBER):
    lon0, lat0 = math.radians(lon0d), math.radians(lat0d)
    if not line_only:
        g = cairo.RadialGradient(cx, cy, R * 0.9, cx, cy, R * 1.25)
        g.add_color_stop_rgba(0, 0.35, 0.6, 1.0, 0.22 * alpha); g.add_color_stop_rgba(1, 0.35, 0.6, 1.0, 0)
        ctx.set_source(g); ctx.arc(cx, cy, R * 1.25, 0, 6.283); ctx.fill()
        g = cairo.RadialGradient(cx - R * 0.35, cy - R * 0.4, R * 0.1, cx, cy, R)
        g.add_color_stop_rgba(0, *hexc("1B2D52")[:3], alpha); g.add_color_stop_rgba(1, *OCEAN[:3], alpha)
        ctx.set_source(g); ctx.arc(cx, cy, R, 0, 6.283); ctx.fill()
    ctx.save(); ctx.arc(cx, cy, R, 0, 6.283); ctx.clip()
    ctx.set_line_width(1); ctx.set_source_rgba(1, 1, 1, 0.06 * alpha)
    for lo in range(-180, 180, 20):
        lats = np.radians(np.linspace(-90, 90, 60)); lons = np.full_like(lats, math.radians(lo))
        x, y, c = ortho(lons, lats, lon0, lat0); _poly(ctx, cx, cy, R, x, y, c, close=False)
    for la in range(-60, 90, 30):
        lons = np.radians(np.linspace(-180, 180, 120)); lats = np.full_like(lons, math.radians(la))
        x, y, c = ortho(lons, lats, lon0, lat0); _poly(ctx, cx, cy, R, x, y, c, close=False)
    ctx.stroke()
    for cid, rings in COUNTRIES:
        h = highlights.get(cid, 0.0)
        hc = hcol
        if isinstance(h, tuple): h, hc = h
        for r in rings:
            x, y, c = ortho(r[:, 0], r[:, 1], lon0, lat0)
            if np.all(c < 0): continue
            back = c < 0
            if back.any():
                n = np.hypot(x, y); n[n == 0] = 1
                x = np.where(back, x / n, x); y = np.where(back, y / n, y)
            ctx.new_path(); _poly(ctx, cx, cy, R, x, y, c, close=True)
            if line_only:
                ctx.set_source_rgba(*AMBER[:3], (0.16 + 0.5 * h) * alpha); ctx.set_line_width(1.2); ctx.stroke(); continue
            ctx.set_source_rgba(*mixc(LAND, hc, h)[:3], alpha); ctx.fill_preserve()
            ctx.set_source_rgba(*mixc(LANDS, AMBER2, h)[:3], 0.8 * alpha); ctx.set_line_width(1.0); ctx.stroke()
    ctx.restore()
    if not line_only:
        ctx.set_line_width(2); ctx.set_source_rgba(0.55, 0.75, 1, 0.35 * alpha)
        ctx.arc(cx, cy, R, 0, 6.283); ctx.stroke()
        g = cairo.LinearGradient(cx - R, cy - R, cx + R, cy + R)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.08 * alpha); g.add_color_stop_rgba(0.5, 1, 1, 1, 0)
        g.add_color_stop_rgba(1, 0, 0, 0, 0.35 * alpha)
        ctx.set_source(g); ctx.arc(cx, cy, R, 0, 6.283); ctx.fill()

def globe_point(cx, cy, R, lon, lat, lon0d, lat0d):
    x, y, c = ortho(np.radians(lon), np.radians(lat), math.radians(lon0d), math.radians(lat0d))
    return cx + R * float(x), cy - R * float(y), float(c)

def pin(ctx, x, y, a, col=AMBER):
    if a <= 0.02: return
    glow(ctx, x, y, 40, col, 0.5 * a)
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.arc(x, y, 7, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, 3, 0, 6.283); ctx.fill()
