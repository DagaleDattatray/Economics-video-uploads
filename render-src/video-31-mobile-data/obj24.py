"""video 24 objects: a kadhai on a stove filled from two oil cans, a tanker, oilseed plants, a duty valve"""
import cairo, math
from common import *
from fx import *

OIL = hexc("F2B632"); OIL2 = hexc("FFD978"); OILD = hexc("C98612")
STEEL = hexc("3B4456"); STEEL2 = hexc("596379"); IRON = hexc("2A2F3A")
TIN = hexc("C9D2DE"); TIN2 = hexc("9AA6B7")
HOME = hexc("2E9E6A"); ABROAD = hexc("4A7BD1")
FLAME = hexc("5AA9FF")

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(max(sx, 1e-4), max(sy, 1e-4))

def stove(ctx, cx, base, w, a=1.0, flame=1.0, t=0.0):
    """a two-burner gas stove top; flame on the left burner (under cx)"""
    if a <= 0: return
    h = w * 0.16
    ctx.set_source_rgba(*STEEL[:3], a); rrect(ctx, cx - w * 0.55, base - h, w * 1.1, h, 12); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); rrect(ctx, cx - w * 0.55, base - h, w * 1.1, h * 0.22, 8); ctx.fill()
    for k in range(4):
        x = cx - w * 0.35 + k * w * 0.23
        ctx.set_source_rgba(*IRON[:3], a); ctx.arc(x, base - h * 0.45, h * 0.16, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*TIN2[:3], a); ctx.arc(x, base - h * 0.45, h * 0.06, 0, 6.283); ctx.fill()
    if flame > 0:
        for k in range(14):
            u = (k + 0.5) / 14
            x = cx - w * 0.22 + u * w * 0.44
            fl = h * (0.55 + 0.25 * math.sin(t * 13 + k * 1.7)) * flame
            ctx.set_source_rgba(*FLAME[:3], 0.85 * a)
            ctx.move_to(x - 7, base - h); ctx.curve_to(x - 6, base - h - fl * 0.5, x - 1, base - h - fl * 0.8, x, base - h - fl)
            ctx.curve_to(x + 1, base - h - fl * 0.8, x + 6, base - h - fl * 0.5, x + 7, base - h); ctx.close_path(); ctx.fill()
        glow(ctx, cx, base - h - 10, w * 0.35, FLAME, 0.22 * a * flame)

def kadhai(ctx, cx, rim, w, a=1.0, fill=0.6, t=0.0, col=OIL, hot=0.0):
    """a deep iron wok; rim = y of the rim line; fill 0..1 oil level"""
    if a <= 0: return
    d = w * 0.42
    # handles
    ctx.set_source_rgba(*IRON[:3], a); ctx.set_line_width(w * 0.035)
    for sx in (-1, 1):
        ctx.arc(cx + sx * w * 0.53, rim + d * 0.1, w * 0.06, 0, 6.283); ctx.stroke()
    # body
    ctx.move_to(cx - w / 2, rim); ctx.curve_to(cx - w / 2, rim + d * 0.9, cx - w * 0.25, rim + d, cx, rim + d)
    ctx.curve_to(cx + w * 0.25, rim + d, cx + w / 2, rim + d * 0.9, cx + w / 2, rim); ctx.close_path()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *IRON[:3], a); g.add_color_stop_rgba(0.35, *hexc("4A5162")[:3], a); g.add_color_stop_rgba(1, *hexc("1C2029")[:3], a)
    ctx.set_source(g); ctx.fill()
    # oil surface (ellipse inside the rim)
    if fill > 0:
        f = clamp(fill)
        sy = rim + d * (1 - f) * 0.85
        k = math.sqrt(max(0.0, 1 - (1 - f) * 0.85)) if f < 1 else 1.0
        sw = w * 0.48 * mix(0.35, 1.0, k)
        ctx.save(); ctx.translate(cx, sy); ctx.scale(1, 0.16)
        gg = cairo.RadialGradient(-sw * 0.3, -sw * 0.3, 0, 0, 0, sw)
        gg.add_color_stop_rgba(0, *OIL2[:3], a); gg.add_color_stop_rgba(1, *col[:3], a)
        ctx.set_source(gg); ctx.arc(0, 0, sw, 0, 6.283); ctx.fill()
        ctx.restore()
        # shimmer and bubbles when hot
        ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(3)
        ctx.save(); ctx.translate(cx - sw * 0.25, sy - 2); ctx.scale(1, 0.16); ctx.arc(0, 0, sw * 0.4, 3.6, 4.6); ctx.restore(); ctx.stroke()
        if hot > 0:
            for b in range(12):
                ph = (t * 1.7 + b * 0.37) % 1.0
                bx = cx + sw * 0.8 * math.sin(b * 2.3 + 0.4)
                by = sy + sw * 0.08 * math.cos(b * 1.7)
                ctx.set_source_rgba(1, 0.95, 0.7, 0.6 * a * hot * (1 - ph)); ctx.set_line_width(2)
                ctx.arc(bx, by, 3 + 6 * ph, 0, 6.283); ctx.stroke()
    # rim
    ctx.save(); ctx.translate(cx, rim); ctx.scale(1, 0.16)
    ctx.set_source_rgba(*hexc("6B7385")[:3], a); ctx.set_line_width(w * 0.03 / 0.16 * 0.25); ctx.arc(0, 0, w / 2, 0, 6.283); ctx.restore(); ctx.stroke()

def oil_can(ctx, cx, base, w, h, a=1.0, fill=1.0, label=None, col=HOME, tip=0.0, sub=None, lsize=None, flag_code=None, mirror=False):
    """a square tin oil can with a handle and a spout at the top corner (top right, or top left if mirror).
    tip tilts it over that corner (0..~1.1 rad) to pour. Returns the spout tip (x, y) in scene space."""
    sg = -1 if mirror else 1
    px, py = cx + sg * w / 2, base - h
    if a <= 0: return (px, py)
    ctx.save(); ctx.translate(px, py); ctx.rotate(sg * tip); ctx.translate(-px, -py)
    def T(s_, x, y, size, col_, wt="Black"):
        font(ctx, size, wt); text(ctx, s_, x, y, col_, align="center", spacing=1)
    x0, y0 = cx - w / 2, base - h
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); rrect(ctx, x0 + 10, y0 + 12, w, h, 12); ctx.fill()
    g = cairo.LinearGradient(x0, 0, x0 + w, 0)
    g.add_color_stop_rgba(0, *TIN2[:3], a); g.add_color_stop_rgba(0.4, *TIN[:3], a); g.add_color_stop_rgba(1, *TIN2[:3], a)
    ctx.set_source(g); rrect(ctx, x0, y0, w, h, 12); ctx.fill()
    for yy in (y0 + h * 0.12, y0 + h * 0.88):
        ctx.set_source_rgba(*TIN2[:3], a); ctx.rectangle(x0, yy - 3, w, 6); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(x0, y0 + h * 0.3, w, h * 0.42); ctx.fill()
    # level window on the side away from the spout
    ww = w * 0.12; wx = (x0 + w * 0.08) if not mirror else (x0 + w - w * 0.08 - ww)
    ctx.set_source_rgba(0.05, 0.08, 0.14, a); rrect(ctx, wx, y0 + h * 0.18, ww, h * 0.64, 4); ctx.fill()
    fh = h * 0.64 * clamp(fill)
    if fh > 1:
        ctx.set_source_rgba(*OIL[:3], a); rrect(ctx, wx, y0 + h * 0.18 + h * 0.64 - fh, ww, fh, 4); ctx.fill()
    lx = cx + sg * w * 0.06
    if label: T(label, lx, y0 + h * 0.52 + (lsize or w * 0.14) * 0.35, lsize or max(16, int(w * 0.14)), A_(WHITE, a))
    if sub: T(sub, lx, y0 + h * 0.66, max(12, int(w * 0.075)), A_(WHITE, 0.85 * a), "Bold")
    if flag_code: flag_circle(ctx, flag_code, lx, y0 + h * 0.2, w * 0.07, a)
    # handle (centre) and spout at the corner
    ctx.set_source_rgba(*TIN2[:3], a); ctx.set_line_width(w * 0.04); ctx.new_path()
    hx0, hx1 = cx - w * 0.3, cx + w * 0.05
    if mirror: hx0, hx1 = cx - w * 0.05, cx + w * 0.3
    ctx.move_to(hx0, y0); ctx.curve_to(hx0, y0 - h * 0.2, hx1, y0 - h * 0.2, hx1, y0); ctx.stroke()
    spx = px - sg * w * 0.13
    ctx.set_source_rgba(*TIN[:3], a); rrect(ctx, spx - w * 0.07, py - h * 0.09, w * 0.14, h * 0.1, 4); ctx.fill()
    ctx.set_source_rgba(*hexc("E04E3C")[:3], a); rrect(ctx, spx - w * 0.08, py - h * 0.12, w * 0.16, h * 0.04, 3); ctx.fill()
    ctx.restore()
    dx, dy = -sg * w * 0.13, -h * 0.1
    an = sg * tip; c_, s_ = math.cos(an), math.sin(an)
    return (px + dx * c_ - dy * s_, py + dx * s_ + dy * c_)

def oil_stream(ctx, x0, y0, x1, y1, w, a=1.0, t=0.0, col=OIL, p=1.0):
    """a curved pour of oil from (x0,y0) down to (x1,y1); p grows it"""
    if a <= 0 or p <= 0: return
    pts = []
    for k in range(25):
        u = k / 24 * p
        x = mix(x0, x1, u) + (x1 - x0) * 0.25 * math.sin(u * math.pi) * 0.0
        y = y0 + (y1 - y0) * (u ** 1.6) / (p ** 0.6 if p > 0 else 1)
        y = mix(y0, y1, u * u * 0.4 + u * 0.6)
        x = x0 + (x1 - x0) * math.sqrt(u)
        pts.append((x, y))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, cc, al in ((w, col, 0.95), (w * 0.4, OIL2, 0.7)):
        ctx.set_source_rgba(*cc[:3], al * a); ctx.set_line_width(lw)
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        ctx.stroke()
    # glints sliding down
    for k in range(3):
        u = ((t * 1.3 + k / 3) % 1.0) * p
        i = min(24, int(u / max(p, 1e-3) * 24))
        ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.arc(pts[i][0], pts[i][1], w * 0.22, 0, 6.283); ctx.fill()

def drop(ctx, cx, cy, r, a=1.0, col=OIL):
    if a <= 0: return
    ctx.move_to(cx, cy - r * 1.7)
    ctx.curve_to(cx + r * 0.3, cy - r * 1.0, cx + r, cy - r * 0.4, cx + r, cy + r * 0.1)
    ctx.arc(cx, cy + r * 0.1, r, 0, math.pi)
    ctx.curve_to(cx - r, cy - r * 0.4, cx - r * 0.3, cy - r * 1.0, cx, cy - r * 1.7); ctx.close_path()
    g = cairo.RadialGradient(cx - r * 0.3, cy - r * 0.3, 0, cx, cy, r * 1.4)
    g.add_color_stop_rgba(0, *OIL2[:3], a); g.add_color_stop_rgba(1, *col[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.arc(cx - r * 0.35, cy - r * 0.1, r * 0.18, 0, 6.283); ctx.fill()

def tanker(ctx, x, wl, s, a=1.0, col=ABROAD, label=None, t=0.0):
    """an oil tanker; x = bow-left waterline point, s: 1 => 700 px long"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, wl + 3 * math.sin(t * 1.6)); ctx.rotate(0.01 * math.sin(t * 1.1)); SCs(ctx, s)
    ctx.set_source_rgba(*hexc("1E2E4F")[:3], a)
    ctx.move_to(0, -60); ctx.line_to(700, -60); ctx.line_to(670, 30); ctx.line_to(30, 30); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], 0.85 * a); ctx.move_to(12, -6); ctx.line_to(688, -6); ctx.line_to(675, 22); ctx.line_to(26, 22); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(40, -70, 470, 12); ctx.fill()
    for k in range(5):
        cx = 80 + k * 95
        ctx.set_source_rgba(*TIN[:3], a); ctx.save(); ctx.translate(cx, -70); ctx.scale(1, 0.55); ctx.arc(0, 0, 40, math.pi, 0); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*hexc("D8DEE9")[:3], a); rrect(ctx, 560, -160, 100, 100, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("0D1830")[:3], a)
    for k in range(3): ctx.rectangle(574 + k * 28, -144, 16, 12); ctx.fill()
    ctx.set_source_rgba(*hexc("D8DEE9")[:3], a); ctx.rectangle(610, -200, 16, 42); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(610, -200, 16, 10); ctx.fill()
    if label:
        font(ctx, 34, "Black"); text(ctx, label, 280, 10, A_(WHITE, a), align="center", spacing=3)
    ctx.restore()

def waves(ctx, y, t, a=1.0, col=hexc("123A66")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-300, H + 300); ctx.line_to(-300, y)
    for x in range(-300, W + 320, 20):
        ctx.line_to(x, y + 8 * math.sin(x * 0.012 + t * 1.5) + 4 * math.sin(x * 0.031 - t * 2.1))
    ctx.line_to(W + 300, H + 300); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.set_line_width(2)
    for k in range(3):
        yy = y + 40 + k * 50
        ctx.move_to(-300, yy)
        for x in range(-300, W + 320, 30): ctx.line_to(x, yy + 5 * math.sin(x * 0.02 + t * 2 + k))
        ctx.stroke()

# ---------- oilseed plants (s ~ height)
def _stem(ctx, x, base, s, a, col=hexc("3E8E5A"), lw=None, bend=0.0):
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(lw or max(3, s * 0.035)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, base); ctx.curve_to(x + bend, base - s * 0.4, x - bend, base - s * 0.7, x + bend * 0.5, base - s); ctx.stroke()
def _leaf(ctx, x, y, l, ang, a, col=hexc("3E8E5A")):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(0, 0); ctx.curve_to(l * 0.3, -l * 0.25, l * 0.7, -l * 0.2, l, 0); ctx.curve_to(l * 0.7, l * 0.2, l * 0.3, l * 0.25, 0, 0)
    ctx.set_source_rgba(*col[:3], a); ctx.fill(); ctx.restore()

def mustard(ctx, x, base, s, a=1.0, t=0.0):
    if a <= 0: return
    sw = 6 * math.sin(t * 1.3 + x)
    _stem(ctx, x, base, s, a, bend=sw)
    for k in range(3): _leaf(ctx, x, base - s * (0.2 + k * 0.2), s * 0.22, (-0.5 if k % 2 else -2.6), a)
    for k in range(14):
        an = k * 2.4; rr = s * 0.09 * math.sqrt(k / 14 + 0.1)
        ctx.set_source_rgba(*hexc("F6D743")[:3], a); ctx.arc(x + sw * 0.5 + math.cos(an) * rr, base - s - s * 0.05 + math.sin(an) * rr * 0.8, s * 0.03, 0, 6.283); ctx.fill()

def sunflower(ctx, x, base, s, a=1.0, t=0.0):
    if a <= 0: return
    sw = 5 * math.sin(t * 1.1 + x)
    _stem(ctx, x, base, s, a, lw=max(4, s * 0.05), bend=sw)
    for k in range(2): _leaf(ctx, x, base - s * (0.35 + k * 0.25), s * 0.3, (-0.4 if k % 2 else -2.7), a)
    cx, cy = x + sw * 0.5, base - s; R = s * 0.17
    for k in range(16):
        an = k * math.pi / 8 + t * 0.05
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(an)
        ctx.move_to(R * 0.6, 0); ctx.curve_to(R * 0.9, -R * 0.25, R * 1.5, -R * 0.12, R * 1.7, 0); ctx.curve_to(R * 1.5, R * 0.12, R * 0.9, R * 0.25, R * 0.6, 0)
        ctx.set_source_rgba(*hexc("F7C230")[:3], a); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(*hexc("5A3A1E")[:3], a); ctx.arc(cx, cy, R * 0.75, 0, 6.283); ctx.fill()

def groundnut(ctx, x, base, s, a=1.0, t=0.0):
    if a <= 0: return
    for k in range(5):
        an = -math.pi / 2 + (k - 2) * 0.35
        ctx.set_source_rgba(*hexc("3E8E5A")[:3], a); ctx.set_line_width(max(2, s * 0.025))
        ex, ey = x + math.cos(an) * s * 0.55, base + math.sin(an) * s * 0.55
        ctx.move_to(x, base); ctx.line_to(ex, ey); ctx.stroke()
        _leaf(ctx, ex, ey, s * 0.16, an - 0.6, a); _leaf(ctx, ex, ey, s * 0.16, an + 0.6, a)
    # pods under soil
    for k in range(3):
        px, py = x - s * 0.15 + k * s * 0.15, base + s * 0.12 + (k % 2) * s * 0.05
        ctx.save(); ctx.translate(px, py); ctx.rotate(0.4 * (k - 1)); ctx.scale(1, 0.55)
        ctx.set_source_rgba(*hexc("D9B27C")[:3], a); ctx.arc(-s * 0.035, 0, s * 0.045, 0, 6.283); ctx.fill(); ctx.arc(s * 0.035, 0, s * 0.045, 0, 6.283); ctx.fill(); ctx.restore()

def soybean(ctx, x, base, s, a=1.0, t=0.0):
    if a <= 0: return
    _stem(ctx, x, base, s, a, bend=4 * math.sin(t + x))
    for k in range(4):
        y = base - s * (0.25 + k * 0.2)
        _leaf(ctx, x, y, s * 0.2, -0.4 if k % 2 else -2.7, a)
        ctx.save(); ctx.translate(x + (12 if k % 2 == 0 else -12), y + 6); ctx.rotate(0.9 if k % 2 == 0 else -0.9)
        ctx.set_source_rgba(*hexc("A7C46A")[:3], a); rrect(ctx, -s * 0.02, 0, s * 0.04, s * 0.13, s * 0.02); ctx.fill(); ctx.restore()

def sesame(ctx, x, base, s, a=1.0, t=0.0):
    if a <= 0: return
    _stem(ctx, x, base, s, a, bend=3 * math.sin(t * 1.2 + x))
    for k in range(5):
        y = base - s * (0.3 + k * 0.14)
        side = 1 if k % 2 else -1
        ctx.set_source_rgba(*hexc("F2EEF7")[:3], a)
        ctx.save(); ctx.translate(x + side * 10, y); ctx.rotate(side * 0.5); ctx.scale(0.6, 1); ctx.arc(0, 0, s * 0.045, 0, 6.283); ctx.restore(); ctx.fill()
        ctx.set_source_rgba(*hexc("D9A7E8")[:3], a); ctx.arc(x + side * 10, y - s * 0.03, s * 0.015, 0, 6.283); ctx.fill()

def oil_palm(ctx, x, base, s, a=1.0, t=0.0, fruit=1.0):
    """a palm tree with red-orange fruit bunches under the crown"""
    if a <= 0: return
    from obj5 import palm
    palm(ctx, x, base, s, a, t, col=hexc("2F8F5B"))
    tx, ty = x + s * 0.18, base - s
    if fruit > 0:
        for k in range(2):
            bx, by = tx + (k * 2 - 1) * s * 0.09, ty + s * 0.12
            for j in range(9):
                an = j * 2.4; rr = s * 0.045 * math.sqrt(j / 9 + 0.15)
                ctx.set_source_rgba(*mixc(hexc("D9442B"), hexc("F28C28"), (j % 3) / 2)[:3], a * fruit)
                ctx.arc(bx + math.cos(an) * rr, by + math.sin(an) * rr, s * 0.022, 0, 6.283); ctx.fill()

def bottle(ctx, cx, base, h, a=1.0, fill=1.0, col=OIL, lit=1.0):
    """a 1 litre oil bottle"""
    if a <= 0: return
    w = h * 0.38
    ctx.move_to(cx - w / 2, base); ctx.line_to(cx - w / 2, base - h * 0.62)
    ctx.curve_to(cx - w / 2, base - h * 0.78, cx - w * 0.18, base - h * 0.8, cx - w * 0.18, base - h * 0.9)
    ctx.line_to(cx + w * 0.18, base - h * 0.9); ctx.curve_to(cx + w * 0.18, base - h * 0.8, cx + w / 2, base - h * 0.78, cx + w / 2, base - h * 0.62)
    ctx.line_to(cx + w / 2, base); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.16 * a); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.set_source_rgba(*mixc(SLATE, col, lit)[:3], 0.9 * a); ctx.rectangle(cx - w, base - h * 0.8 * clamp(fill), w * 2, h); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*mixc(SLATE, hexc("E04E3C"), lit)[:3], a); rrect(ctx, cx - w * 0.22, base - h, w * 0.44, h * 0.11, 3); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.rectangle(cx - w * 0.32, base - h * 0.55, w * 0.1, h * 0.4); ctx.fill()

def pipe(ctx, x0, x1, y, d, a=1.0, flow=0.0, t=0.0, col=STEEL2):
    if a <= 0: return
    g = cairo.LinearGradient(0, y - d / 2, 0, y + d / 2)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.25)[:3], a); g.add_color_stop_rgba(1, *mixc(col, NAVY0, 0.4)[:3], a)
    ctx.set_source(g); ctx.rectangle(x0, y - d / 2, x1 - x0, d); ctx.fill()
    if flow > 0:
        n = int((x1 - x0) / 60)
        for k in range(n + 1):
            x = x0 + ((k * 60 + t * 220) % (x1 - x0))
            ctx.set_source_rgba(*OIL[:3], 0.9 * a * flow); ctx.arc(x, y, d * 0.22, 0, 6.283); ctx.fill()

def valve(ctx, cx, cy, s, a=1.0, open_=1.0, label="DUTY", col=AMBER):
    """a wheel valve on a pipe; open_ 0 shut .. 1 open turns the wheel"""
    if a <= 0: return
    ctx.set_source_rgba(*STEEL[:3], a); rrect(ctx, cx - s * 0.3, cy - s * 0.35, s * 0.6, s * 0.7, 8); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.rectangle(cx - s * 0.05, cy - s * 0.75, s * 0.1, s * 0.4); ctx.fill()
    wy = cy - s * 0.8
    ctx.save(); ctx.translate(cx, wy); ctx.scale(1, 0.35); ctx.rotate(open_ * 6.283 * 0.75)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.06 / 0.35 * 0.5)
    ctx.arc(0, 0, s * 0.42, 0, 6.283); ctx.stroke()
    for k in range(4):
        an = k * math.pi / 2
        ctx.move_to(0, 0); ctx.line_to(math.cos(an) * s * 0.42, math.sin(an) * s * 0.42); ctx.stroke()
    ctx.restore()
    if label:
        font(ctx, max(16, int(s * 0.16)), "Black"); text(ctx, label, cx, cy + s * 0.08, A_(WHITE, a), align="center", spacing=2)

def samosa(ctx, cx, cy, s, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.move_to(0, -s * 0.5); ctx.line_to(s * 0.5, s * 0.35); ctx.line_to(-s * 0.5, s * 0.35); ctx.close_path()
    ctx.set_source_rgba(*hexc("D99A3E")[:3], a); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("A86A22")[:3], a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def jalebi(ctx, cx, cy, r, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("F29A1F")[:3], a); ctx.set_line_width(r * 0.18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(60):
        u = k / 60; an = u * 6.283 * 2.2; rr = r * (0.2 + 0.8 * u)
        p = (cx + math.cos(an) * rr, cy + math.sin(an) * rr)
        if k == 0: ctx.move_to(*p)
        else: ctx.line_to(*p)
    ctx.stroke()

def field(ctx, x, y, w, h, a=1.0, col=hexc("3E8E5A"), rows=6, label=None):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("5B4630")[:3], a); rrect(ctx, x, y, w, h, 8); ctx.fill()
    ctx.set_source_rgba(*col[:3], 0.8 * a); ctx.set_line_width(h / rows * 0.45)
    for k in range(rows):
        yy = y + (k + 0.5) * h / rows
        ctx.move_to(x + 10, yy); ctx.line_to(x + w - 10, yy); ctx.stroke()
    if label:
        font(ctx, 24, "Black"); text(ctx, label, x + w / 2, y + h + 36, A_(WHITE, a), align="center", spacing=2)

# ---------- transition: a drop of oil falls and spreads like a ring on water, showing the new scene inside
def oil_cover(ctx, old, new, p):
    ctx.set_source(old); ctx.paint()
    cx, cy = W / 2, H / 2
    if p < 0.35:
        q = p / 0.35
        y = mix(-120, cy, eio(q))
        ctx.set_source_rgba(0.02, 0.03, 0.06, 0.4 * q); ctx.paint()
        drop(ctx, cx, y, 46 + 20 * q, 1.0)
        return
    q = eio((p - 0.35) / 0.65)
    R = mix(10, 1300, q)
    ctx.set_source_rgba(0.02, 0.03, 0.06, 0.4 * (1 - q)); ctx.paint()
    ctx.save(); ctx.arc(cx, cy, R, 0, 6.283); ctx.clip(); ctx.set_source(new); ctx.paint(); ctx.restore()
    for k in range(3):
        rr = R + 30 + k * 46 * (1 - q * 0.5)
        ctx.set_source_rgba(*OIL[:3], (0.9 - k * 0.25) * (1 - q * 0.6)); ctx.set_line_width(18 - k * 5)
        ctx.arc(cx, cy, rr, 0, 6.283); ctx.stroke()
    ctx.set_source_rgba(*OIL2[:3], 0.5 * (1 - q)); ctx.set_line_width(4); ctx.arc(cx, cy, R, 0, 6.283); ctx.stroke()
