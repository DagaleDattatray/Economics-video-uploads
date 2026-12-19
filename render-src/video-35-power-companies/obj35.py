# video 35 (power companies): a string of 100 festival lights, the discom chain, and the power-cut transition
import math, random, cairo
from common import *
from fx import rtext, rw, tick_mark, cross_mark

WARM = hexc("FFC24D"); WARM2 = hexc("FFE6A6"); GLOWC = hexc("FFB13B")
GREYB = hexc("9AA6BA"); DARKB = hexc("1B2436"); GLASS = hexc("2A3550")
PAIDC = hexc("6FD08C"); UNPC = hexc("FF6B5E")
WIRE = hexc("0E1422")
STATEC = hexc("9DB9F5")

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

# ------------------------------------------------------------------ which bulbs are which
_R = random.Random(35)
ORDER = list(range(100)); _R.shuffle(ORDER)
UNB21 = ORDER[:16]            # 2020-21: about 16 of 100 units never billed (billing efficiency ~84%)
UNP21 = ORDER[16:22]          # about 6 billed but never paid (collection ~93% of 84)
UNB25 = UNB21[:12]            # 2024-25: about 12 unbilled (billing ~88%)
UNP25 = UNP21[:3]             # about 3 unpaid (collection 97% of 88)
DARK15 = UNB25 + UNP25

def bulb(ctx, x, y, s, lit=1.0, col=WARM, a=1.0, tag=None, tag_a=0.0, sway=0.0, glow_k=1.0):
    """one festival bulb hanging from (x, y) on the wire; s = bulb height.
    lit 0..1 mixes dark glass to col; tag: 'paid', 'unpaid', 'none' (a tiny meter tag under the bulb)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway)
    if lit > 0.02 and glow_k > 0:
        g = cairo.RadialGradient(0, s * 0.62, 2, 0, s * 0.62, s * 1.9)
        g.add_color_stop_rgba(0, *col[:3], 0.55 * lit * a * glow_k); g.add_color_stop_rgba(1, *col[:3], 0)
        ctx.set_source(g); ctx.new_path(); ctx.arc(0, s * 0.62, s * 1.9, 0, 6.283); ctx.fill()
    # socket
    ctx.set_source_rgba(*hexc("39465F")[:3], a); rrect(ctx, -s * 0.17, 0, s * 0.34, s * 0.3, s * 0.06); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.rectangle(-s * 0.17, s * 0.1, s * 0.34, s * 0.04); ctx.fill()
    # glass: a rounded drop with a soft point at the bottom
    gc = mixc(DARKB, col, lit)
    ctx.new_path(); ctx.move_to(-s * 0.2, s * 0.28)
    ctx.curve_to(-s * 0.46, s * 0.46, -s * 0.36, s * 0.86, 0, s * 1.02)
    ctx.curve_to(s * 0.36, s * 0.86, s * 0.46, s * 0.46, s * 0.2, s * 0.28); ctx.close_path()
    g = cairo.LinearGradient(-s * 0.4, 0, s * 0.4, 0)
    g.add_color_stop_rgba(0, *mixc(gc, WHITE, 0.25 * lit)[:3], a); g.add_color_stop_rgba(1, *mixc(gc, INK, 0.25)[:3], a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, (0.18 + 0.2 * (1 - lit)) * a); ctx.set_line_width(max(1, s * 0.04)); ctx.stroke()
    # shine
    ctx.set_source_rgba(1, 1, 1, (0.35 + 0.4 * lit) * a)
    ctx.new_path(); ctx.save(); ctx.translate(-s * 0.13, s * 0.5); ctx.scale(1, 2.2); ctx.arc(0, 0, s * 0.05, 0, 6.283); ctx.restore(); ctx.fill()
    if lit > 0.3:
        ctx.set_source_rgba(*WARM2[:3], (lit - 0.3) * a); ctx.new_path(); ctx.arc(0, s * 0.62, s * 0.11, 0, 6.283); ctx.fill()
    # the tiny meter tag
    if tag and tag_a > 0:
        ta = tag_a * a; ty = s * 1.16; tw = s * 0.62; th = s * 0.42
        ctx.set_source_rgba(1, 1, 1, 0.5 * ta); ctx.set_line_width(max(1, s * 0.03))
        ctx.new_path(); ctx.move_to(0, s * 1.0); ctx.line_to(0, ty); ctx.stroke()
        if tag == "none":
            ctx.set_dash([s * 0.07, s * 0.06]); rrect(ctx, -tw / 2, ty, tw, th, s * 0.1); ctx.stroke(); ctx.set_dash([])
            font(ctx, max(6, s * 0.3), "Black"); text(ctx, "?", 0, ty + th * 0.78, A_(GREYB, ta), align="center")
        else:
            c = PAIDC if tag == "paid" else UNPC
            ctx.set_source_rgba(*c[:3], ta); rrect(ctx, -tw / 2, ty, tw, th, s * 0.1); ctx.fill()
            ctx.set_source_rgba(*INK[:3], ta); ctx.set_line_width(max(1, s * 0.07)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            if tag == "paid":
                ctx.new_path(); ctx.move_to(-tw * 0.22, ty + th * 0.5); ctx.line_to(-tw * 0.04, ty + th * 0.72); ctx.line_to(tw * 0.26, ty + th * 0.26); ctx.stroke()
            else:
                ctx.new_path(); ctx.move_to(-tw * 0.18, ty + th * 0.25); ctx.line_to(tw * 0.18, ty + th * 0.75)
                ctx.move_to(tw * 0.18, ty + th * 0.25); ctx.line_to(-tw * 0.18, ty + th * 0.75); ctx.stroke()
    ctx.restore()

def string_pts(n=100, rows=4, x0=180, x1=1740, y0=320, dy=150, sag=44, per=None):
    """positions of n bulbs on `rows` swags of wire: returns [(x, y, slope)] and the wire rows"""
    per = per or n // rows; pts = []; wires = []
    for r in range(rows):
        yy = y0 + r * dy
        wires.append((x0, x1, yy, sag))
        for k in range(per):
            u = (k + 0.5) / per
            x = mix(x0, x1, u); y = yy + sag * 4 * u * (1 - u)
            pts.append((x, y, sag * 4 * (1 - 2 * u) / (x1 - x0)))
    return pts, wires

def draw_wire(ctx, x0, x1, y, sag, a=1.0, col=None, extra=0.0, lw=4):
    if a <= 0: return
    ctx.set_source_rgba(*(col or hexc("4B5A78"))[:3], a); ctx.set_line_width(lw)
    ctx.new_path(); ctx.move_to(x0 - 30, y - 6)
    s = sag + extra
    ctx.curve_to(mix(x0, x1, 0.33), y + s * 1.33, mix(x0, x1, 0.67), y + s * 1.33, x1 + 30, y - 6); ctx.stroke()
    for xx in (x0 - 30, x1 + 30):
        ctx.set_source_rgba(*hexc("6B7A98")[:3], a); ctx.new_path(); ctx.arc(xx, y - 6, 7, 0, 6.283); ctx.fill()

def light_string(ctx, t, states, a=1.0, n=100, rows=4, x0=180, x1=1740, y0=320, dy=150, sag=44, s=30, show=1.0, sweep_t=None, extra_sag=0.0):
    """states(k) -> (lit, col, tag, tag_a); show 0..1 reveals the bulbs left to right"""
    if a <= 0: return
    pts, wires = string_pts(n, rows, x0, x1, y0, dy, sag)
    for (wx0, wx1, wy, ws) in wires:
        draw_wire(ctx, wx0, wx1, wy, ws + extra_sag, a)
    for k, (x, y, sl) in enumerate(pts):
        u = k / n
        q = clamp((show * 1.15 - u) / 0.15)
        if q <= 0: continue
        lit, col, tag, ta = states(k)
        u2 = (k % (n // rows) + 0.5) / (n // rows)
        y += extra_sag * 4 * u2 * (1 - u2)
        sw = 0.06 * math.sin(t * 1.3 + k * 0.7) + math.atan(sl) * 0.4
        bulb(ctx, x, y + 2, s * mix(0.5, 1.0, eback(q)) if q < 1 else s, lit * q, col, a * clamp(q * 2), tag, ta, sway=sw)

def flick(t, k, amt=1.0):
    """a flicker value 0..1 for bulb k at time t"""
    v = 0.55 + 0.25 * math.sin(t * 23 + k * 1.7) + 0.2 * math.sin(t * 41.3 + k * 3.1)
    if math.sin(t * 7.1 + k * 2.3) > 0.82: v *= 0.25
    return mix(1.0, clamp(v), amt)

# ------------------------------------------------------------------ the chain
def power_plant(ctx, cx, base, s, a=1.0, t=0.0):
    """two cooling towers and a chimney, steam drifting"""
    if a <= 0: return
    for k, (dx, hs) in enumerate(((-0.55, 1.0), (0.25, 0.86))):
        x = cx + dx * s; h = s * 1.15 * hs; wb = s * 0.42 * hs; wt_ = s * 0.24 * hs
        ctx.new_path(); ctx.move_to(x - wb, base)
        ctx.curve_to(x - wb * 0.55, base - h * 0.45, x - wt_ * 0.7, base - h * 0.75, x - wt_, base - h)
        ctx.line_to(x + wt_, base - h)
        ctx.curve_to(x + wt_ * 0.7, base - h * 0.75, x + wb * 0.55, base - h * 0.45, x + wb, base); ctx.close_path()
        g = cairo.LinearGradient(x - wb, 0, x + wb, 0)
        g.add_color_stop_rgba(0, *hexc("8C9BB5")[:3], a); g.add_color_stop_rgba(1, *hexc("4E5D7B")[:3], a)
        ctx.set_source(g); ctx.fill()
        for j in range(5):
            ph = ((t * 0.35 + j / 5 + k * 0.3) % 1)
            ctx.set_source_rgba(1, 1, 1, 0.22 * a * (1 - ph)); ctx.new_path()
            ctx.arc(x + 20 * math.sin(ph * 4 + k), base - h - ph * s * 0.7, wt_ * (0.8 + ph * 1.4), 0, 6.283); ctx.fill()
    x = cx + 0.8 * s
    ctx.set_source_rgba(*hexc("6B7894")[:3], a); ctx.rectangle(x - s * 0.06, base - s * 1.5, s * 0.12, s * 1.5); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(x - s * 0.06, base - s * 1.42, s * 0.12, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*hexc("3D4A66")[:3], a); ctx.rectangle(cx - s * 1.05, base - s * 0.3, s * 2.1, s * 0.3); ctx.fill()

def pylon(ctx, x, base, h, a=1.0, col=None):
    if a <= 0: return
    c = col or hexc("7F8DA8")
    ctx.set_source_rgba(*c[:3], a); ctx.set_line_width(max(2, h * 0.025)); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    w = h * 0.32
    ctx.new_path(); ctx.move_to(x - w / 2, base); ctx.line_to(x - w * 0.08, base - h); ctx.line_to(x + w * 0.08, base - h); ctx.line_to(x + w / 2, base); ctx.stroke()
    for k in range(5):
        y0 = base - h * k / 5; y1 = base - h * (k + 1) / 5
        xa = mix(w / 2, w * 0.08, k / 5); xb = mix(w / 2, w * 0.08, (k + 1) / 5)
        ctx.new_path(); ctx.move_to(x - xa, y0); ctx.line_to(x + xb, y1); ctx.move_to(x + xa, y0); ctx.line_to(x - xb, y1); ctx.stroke()
    for f, ww in ((0.82, 0.55), (0.62, 0.45)):
        ctx.new_path(); ctx.move_to(x - h * ww / 2, base - h * f); ctx.line_to(x + h * ww / 2, base - h * f); ctx.stroke()

def pylon_tops(x, base, h):
    return [(x - h * 0.55 / 2 + 6, base - h * 0.82), (x + h * 0.55 / 2 - 6, base - h * 0.82)]

def sag_line(ctx, x0, y0, x1, y1, sag, a=1.0, col=None, lw=3, p=1.0):
    if a <= 0 or p <= 0: return
    ctx.set_source_rgba(*(col or hexc("5A6A88"))[:3], a); ctx.set_line_width(lw)
    ctx.new_path(); ctx.move_to(x0, y0)
    n = 24
    for k in range(1, int(n * p) + 1):
        u = k / n; ctx.line_to(mix(x0, x1, u), mix(y0, y1, u) + sag * 4 * u * (1 - u))
    ctx.stroke()

def sag_point(x0, y0, x1, y1, sag, u):
    return mix(x0, x1, u), mix(y0, y1, u) + sag * 4 * u * (1 - u)

def bolt(ctx, cx, cy, s, col=AMBER, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.new_path()
    pts = [(0.12, -0.5), (-0.28, 0.06), (-0.02, 0.06), (-0.14, 0.5), (0.28, -0.08), (0.02, -0.08)]
    ctx.move_to(cx + pts[0][0] * s, cy + pts[0][1] * s)
    for px, py in pts[1:]: ctx.line_to(cx + px * s, cy + py * s)
    ctx.close_path(); ctx.fill()

def discom(ctx, cx, base, s, a=1.0, lit=1.0, label="DISCOM", hi=0.0):
    """the distribution company: an office block with a bolt sign; hi adds an amber outline"""
    if a <= 0: return
    w, h = s * 1.5, s * 1.1
    if hi > 0: glow(ctx, cx, base - h / 2, s * 1.3, AMBER, 0.25 * hi * a)
    ctx.set_source_rgba(*hexc("2D4472")[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, s * 0.05); ctx.fill()
    ctx.set_source_rgba(*hexc("3B5A92")[:3], a); ctx.rectangle(cx - w / 2, base - h, w, s * 0.08); ctx.fill()
    for r in range(3):
        for c in range(5):
            wx = cx - w / 2 + s * 0.12 + c * (w - s * 0.24) / 5 + s * 0.03; wy = base - h + s * 0.24 + r * s * 0.22
            on = ((r * 5 + c) * 7 % 10) / 10 < lit
            ctx.set_source_rgba(*(WARM if on else hexc("1A2640"))[:3], a * (0.9 if on else 1)); ctx.rectangle(wx, wy, s * 0.17, s * 0.13); ctx.fill()
    # sign on the roof
    sw = s * 1.0
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, cx - sw / 2, base - h - s * 0.32, sw, s * 0.26, s * 0.06); ctx.fill()
    bolt(ctx, cx - sw / 2 + s * 0.14, base - h - s * 0.19, s * 0.2, INK, a)
    font(ctx, max(8, s * 0.15), "Black"); text(ctx, label, cx + s * 0.06, base - h - s * 0.135, A_(INK, a), align="center", spacing=1)
    ctx.set_source_rgba(*hexc("1A2640")[:3], a); rrect(ctx, cx - s * 0.12, base - s * 0.3, s * 0.24, s * 0.3, s * 0.03); ctx.fill()
    if hi > 0:
        ctx.set_source_rgba(*AMBER[:3], hi * a); ctx.set_line_width(4); rrect(ctx, cx - w / 2 - 10, base - h - s * 0.4, w + 20, h + s * 0.4 + 10, 14); ctx.stroke()

def home(ctx, cx, base, s, a=1.0, lit=1.0, col=None, kind="home"):
    """a small home / shop / farm hut; lit glows the window"""
    if a <= 0: return
    c = col or hexc("D9875A")
    w = s
    if kind == "shop":
        ctx.set_source_rgba(*hexc("5B7CC4")[:3], a); ctx.rectangle(cx - w / 2, base - s * 0.8, w, s * 0.8); ctx.fill()
        for k in range(5):
            ctx.set_source_rgba(*((AMBER if k % 2 == 0 else WHITE))[:3], a)
            ctx.new_path(); ctx.move_to(cx - w / 2 - s * 0.05 + k * w * 1.1 / 5, base - s * 0.8); ctx.line_to(cx - w / 2 - s * 0.05 + (k + 1) * w * 1.1 / 5, base - s * 0.8)
            ctx.line_to(cx - w / 2 - s * 0.05 + (k + 1) * w * 1.1 / 5, base - s * 0.62); ctx.line_to(cx - w / 2 - s * 0.05 + k * w * 1.1 / 5, base - s * 0.62); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*mixc(hexc("1A2640"), WARM, lit)[:3], a); ctx.rectangle(cx - w * 0.36, base - s * 0.5, w * 0.72, s * 0.5); ctx.fill()
        if lit > 0: glow(ctx, cx, base - s * 0.25, s * 0.7, WARM, 0.3 * lit * a)
        return
    if kind == "farm":
        # a pump room with a pipe, and green rows in front
        ctx.set_source_rgba(*hexc("8A6A4A")[:3], a); ctx.rectangle(cx - w * 0.3, base - s * 0.55, w * 0.6, s * 0.55); ctx.fill()
        ctx.set_source_rgba(*hexc("6B5038")[:3], a); ctx.new_path(); ctx.move_to(cx - w * 0.38, base - s * 0.55); ctx.line_to(cx, base - s * 0.8); ctx.line_to(cx + w * 0.38, base - s * 0.55); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*hexc("7F8DA8")[:3], a); ctx.rectangle(cx + w * 0.3, base - s * 0.25, w * 0.32, s * 0.07); ctx.fill()
        if lit > 0:
            for k in range(3):
                ph = ((lit * 3 + k / 3) % 1)
                ctx.set_source_rgba(0.55, 0.8, 1, a * 0.8 * lit); ctx.new_path(); ctx.arc(cx + w * 0.64 + ph * s * 0.12, base - s * 0.2 + ph * s * 0.18, s * 0.03, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*mixc(hexc("1A2640"), WARM, lit)[:3], a); ctx.rectangle(cx - w * 0.1, base - s * 0.42, w * 0.2, s * 0.16); ctx.fill()
        for k in range(4):
            ctx.set_source_rgba(*hexc("6FBF5E")[:3], a); rrect(ctx, cx - w * 0.75 + k * w * 0.1, base - s * 0.18, w * 0.05, s * 0.18, 3); ctx.fill()
        return
    ctx.set_source_rgba(*c[:3], a); ctx.rectangle(cx - w * 0.4, base - s * 0.6, w * 0.8, s * 0.6); ctx.fill()
    ctx.set_source_rgba(*mixc(c, INK, 0.35)[:3], a); ctx.new_path(); ctx.move_to(cx - w * 0.5, base - s * 0.58); ctx.line_to(cx, base - s * 0.98); ctx.line_to(cx + w * 0.5, base - s * 0.58); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("1A2640"), WARM, lit)[:3], a); ctx.rectangle(cx - w * 0.28, base - s * 0.45, w * 0.22, s * 0.2); ctx.fill()
    ctx.set_source_rgba(*hexc("3A2A20")[:3], a); ctx.rectangle(cx + w * 0.06, base - s * 0.4, w * 0.18, s * 0.4); ctx.fill()
    if lit > 0: glow(ctx, cx - w * 0.17, base - s * 0.35, s * 0.5, WARM, 0.35 * lit * a)

def transformer(ctx, cx, base, s, a=1.0, old=0.0, t=0.0):
    """a pole-mounted transformer; old adds rust and sparks"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B5A48")[:3], a); ctx.rectangle(cx - s * 0.05, base - s * 1.6, s * 0.1, s * 1.6); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("8C9BB5"), hexc("8A5A3A"), old)[:3], a); rrect(ctx, cx - s * 0.32, base - s * 1.15, s * 0.64, s * 0.5, s * 0.05); ctx.fill()
    for k in range(4):
        ctx.set_source_rgba(*mixc(hexc("6B7894"), hexc("6A4A32"), old)[:3], a); ctx.rectangle(cx - s * 0.28 + k * s * 0.16, base - s * 1.12, s * 0.05, s * 0.44); ctx.fill()
    for dx in (-0.18, 0, 0.18):
        ctx.set_source_rgba(*hexc("D8DEE8")[:3], a); rrect(ctx, cx + dx * s - s * 0.03, base - s * 1.3, s * 0.06, s * 0.15, 3); ctx.fill()
    ctx.set_source_rgba(*hexc("6B5A48")[:3], a); ctx.rectangle(cx - s * 0.45, base - s * 1.5, s * 0.9, s * 0.06); ctx.fill()
    if old > 0.5:
        for k in range(5):
            ph = (t * 3 + k * 0.37) % 1
            if ph < 0.4:
                ctx.set_source_rgba(*WARM2[:3], a * (1 - ph / 0.4)); ctx.new_path()
                ang = k * 1.3 + t; ctx.arc(cx + s * 0.18 + math.cos(ang) * ph * s * 0.5, base - s * 1.3 + math.sin(ang) * ph * s * 0.3 - ph * s * 0.2, s * 0.02, 0, 6.283); ctx.fill()

def smart_meter(ctx, cx, cy, s, a=1.0, reading="0042.7", t=0.0, pulse=0.0):
    """a wall smart meter with a digital display and a blinking light"""
    if a <= 0: return
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, cx - s * 0.5 + 8, cy - s * 0.7 + 10, s, s * 1.4, s * 0.1); ctx.fill()
    g = cairo.LinearGradient(cx - s / 2, 0, cx + s / 2, 0)
    g.add_color_stop_rgba(0, *hexc("E9EEF5")[:3], a); g.add_color_stop_rgba(1, *hexc("BFC8D6")[:3], a)
    ctx.set_source(g); rrect(ctx, cx - s * 0.5, cy - s * 0.7, s, s * 1.4, s * 0.1); ctx.fill()
    ctx.set_source_rgba(*hexc("12202E")[:3], a); rrect(ctx, cx - s * 0.38, cy - s * 0.5, s * 0.76, s * 0.34, s * 0.04); ctx.fill()
    font(ctx, max(8, s * 0.17), "Bold"); text(ctx, reading, cx, cy - s * 0.27, A_(hexc("7CF0B0"), a), align="center", spacing=2)
    font(ctx, max(6, s * 0.075), "Black"); text(ctx, "SMART METER", cx, cy - s * 0.02, A_(hexc("41506B"), a), align="center", spacing=2)
    on = 0.5 + 0.5 * math.sin(t * 6)
    ctx.set_source_rgba(*mixc(hexc("4A1F1F"), UNPC, max(on, pulse))[:3], a); ctx.new_path(); ctx.arc(cx - s * 0.25, cy + s * 0.18, s * 0.05, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("8A96AA")[:3], a)
    for k in range(3): rrect(ctx, cx - s * 0.08 + k * s * 0.13, cy + s * 0.14, s * 0.09, s * 0.09, 3); ctx.fill()
    ctx.set_source_rgba(*hexc("5A6680")[:3], a); ctx.set_line_width(s * 0.04)
    for k in range(3):
        ctx.new_path(); ctx.move_to(cx - s * 0.2 + k * s * 0.2, cy + s * 0.7); ctx.line_to(cx - s * 0.2 + k * s * 0.2, cy + s * 0.9); ctx.stroke()
    # wifi arcs
    for k in range(3):
        ctx.set_source_rgba(*hexc("5AA9FF")[:3], a * (0.4 + 0.6 * pulse) * (0.5 + 0.5 * math.sin(t * 4 - k))); ctx.set_line_width(s * 0.035)
        ctx.new_path(); ctx.arc(cx + s * 0.3, cy - s * 0.62, s * (0.08 + k * 0.08), -2.4, -0.7); ctx.stroke()

def mobile(ctx, cx, cy, s, a=1.0, balance="₹350", fill=0.6, press=0.0):
    """a phone showing a prepaid electricity balance and a RECHARGE button"""
    if a <= 0: return
    w, h = s * 0.56, s
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, cx - w / 2 + 8, cy - h / 2 + 10, w, h, s * 0.07); ctx.fill()
    ctx.set_source_rgba(*hexc("1E2B45")[:3], a); rrect(ctx, cx - w / 2, cy - h / 2, w, h, s * 0.07); ctx.fill()
    ctx.set_source_rgba(*hexc("0E1830")[:3], a); rrect(ctx, cx - w / 2 + s * 0.03, cy - h / 2 + s * 0.06, w - s * 0.06, h - s * 0.12, s * 0.03); ctx.fill()
    font(ctx, max(6, s * 0.045), "Bold"); text(ctx, "ELECTRICITY BALANCE", cx, cy - h * 0.3, A_(MUTED, a), align="center", spacing=1)
    font(ctx, max(8, s * 0.11), "Black"); rtext(ctx, balance, cx, cy - h * 0.14, A_(WHITE, a), align="center")
    ctx.set_source_rgba(*hexc("2A3D63")[:3], a); rrect(ctx, cx - w * 0.36, cy - h * 0.02, w * 0.72, s * 0.05, s * 0.025); ctx.fill()
    ctx.set_source_rgba(*mixc(UNPC, PAIDC, fill)[:3], a); rrect(ctx, cx - w * 0.36, cy - h * 0.02, max(s * 0.05, w * 0.72 * fill), s * 0.05, s * 0.025); ctx.fill()
    bs = 1 - 0.08 * math.sin(math.pi * clamp(press))
    ctx.save(); ctx.translate(cx, cy + h * 0.22); ctx.scale(bs, bs)
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, -w * 0.36, -s * 0.06, w * 0.72, s * 0.12, s * 0.06); ctx.fill()
    font(ctx, max(6, s * 0.05), "Black"); text(ctx, "RECHARGE", 0, s * 0.018, A_(INK, a), align="center", spacing=1)
    ctx.restore()

def backpack(ctx, cx, cy, w, h, a=1.0, col=None, label=None, sub=None):
    """a heavy canvas backpack, centred at (cx, cy)"""
    if a <= 0: return
    c = col or hexc("B5563F")
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, cx - w / 2 + 10, cy - h / 2 + 14, w, h, w * 0.22); ctx.fill()
    ctx.set_source_rgba(*mixc(c, INK, 0.3)[:3], a); ctx.set_line_width(w * 0.06)
    ctx.new_path(); ctx.arc(cx, cy - h / 2, w * 0.2, math.pi, 0); ctx.stroke()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *mixc(c, WHITE, 0.12)[:3], a); g.add_color_stop_rgba(1, *mixc(c, INK, 0.25)[:3], a)
    ctx.set_source(g); rrect(ctx, cx - w / 2, cy - h / 2, w, h, w * 0.22); ctx.fill()
    ctx.set_source_rgba(*mixc(c, INK, 0.2)[:3], a); rrect(ctx, cx - w * 0.38, cy + h * 0.08, w * 0.76, h * 0.34, w * 0.1); ctx.fill()
    ctx.set_source_rgba(*mixc(c, INK, 0.4)[:3], a); ctx.set_line_width(3); rrect(ctx, cx - w * 0.38, cy + h * 0.08, w * 0.76, h * 0.34, w * 0.1); ctx.stroke()
    ctx.set_source_rgba(*mixc(c, INK, 0.45)[:3], a); rrect(ctx, cx - w * 0.5, cy - h * 0.18, w, h * 0.07, 4); ctx.fill()
    ctx.set_source_rgba(*hexc("D9C27A")[:3], a); rrect(ctx, cx - w * 0.06, cy - h * 0.2, w * 0.12, h * 0.11, 3); ctx.fill()
    if label:
        font(ctx, max(10, w * 0.1), "Black"); rtext(ctx, label, cx, cy - h * 0.29, A_(WHITE, a), align="center", shadow=a)
    if sub:
        font(ctx, max(8, w * 0.065), "Black"); text(ctx, sub, cx, cy + h * 0.29, A_(WARM2, a), align="center", spacing=1)

def walker(ctx, x, base, s, a=1.0, bend=0.0, col=None, ph=0.0):
    """a person seen from the side, leaning forward by bend (0..1) as if under a load"""
    if a <= 0: return
    c = col or hexc("E0874A")
    ang = 0.15 + 0.45 * bend
    hip = (x, base - s * 0.95)
    sh = (hip[0] + math.sin(ang) * s * 0.75, hip[1] - math.cos(ang) * s * 0.75)
    ctx.set_source_rgba(*c[:3], a); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(s * 0.2)
    ctx.new_path(); ctx.move_to(*hip); ctx.line_to(*sh); ctx.stroke()
    ctx.new_path(); ctx.arc(sh[0] + math.sin(ang) * s * 0.24, sh[1] - math.cos(ang) * s * 0.24, s * 0.16, 0, 6.283); ctx.fill()
    ctx.set_line_width(s * 0.13)
    for k in (0, 1):
        sw = math.sin(ph + k * math.pi) * 0.35
        ctx.new_path(); ctx.move_to(*hip); ctx.line_to(hip[0] + math.sin(sw) * s * 0.5, hip[1] + s * 0.48); ctx.line_to(hip[0] + math.sin(sw) * s * 0.5 + s * 0.06, base); ctx.stroke()
    ctx.set_line_width(s * 0.11)
    ctx.new_path(); ctx.move_to(sh[0], sh[1] + s * 0.05); ctx.line_to(sh[0] + s * 0.2, sh[1] + s * 0.38); ctx.line_to(sh[0] + s * 0.3, sh[1] + s * 0.2); ctx.stroke()
    return sh, ang

def tear_calendar(ctx, cx, cy, s, a=1.0, num="178", sub="DAYS", col=CORAL, flip=0.0, nxt=None):
    """a desk tear-off calendar; flip 0..1 tears the top page away showing nxt"""
    if a <= 0: return
    w, h = s, s * 1.1
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, cx - w / 2 + 10, cy - h / 2 + 12, w, h, 14); ctx.fill()
    def page(n, c, alpha):
        ctx.set_source_rgba(1, 1, 1, 0.96 * alpha); rrect(ctx, cx - w / 2, cy - h / 2, w, h, 14); ctx.fill()
        ctx.set_source_rgba(*c[:3], alpha); rrect(ctx, cx - w / 2, cy - h / 2, w, h * 0.24, 14); ctx.fill()
        ctx.rectangle(cx - w / 2, cy - h / 2 + h * 0.12, w, h * 0.12); ctx.fill()
        for k in range(6):
            ctx.set_source_rgba(*hexc("39465F")[:3], alpha); ctx.new_path(); ctx.arc(cx - w * 0.36 + k * w * 0.144, cy - h / 2 + h * 0.05, w * 0.025, 0, 6.283); ctx.fill()
        font(ctx, s * 0.36, "Black"); text(ctx, n, cx, cy + h * 0.2, A_(INK, alpha), align="center")
        font(ctx, s * 0.085, "Black"); text(ctx, sub, cx, cy + h * 0.37, A_(hexc("5C6B86"), alpha), align="center", spacing=3)
    if nxt: page(nxt[0], nxt[1], a)
    if flip < 1:
        ctx.save(); ctx.translate(cx + flip * w * 0.6, cy - h / 2 + flip * flip * h * 0.9); ctx.rotate(flip * 0.9); ctx.translate(-cx, -(cy - h / 2))
        page(num, col, a * (1 - flip ** 3)); ctx.restore()

def slab_stack(ctx, cx, base, w, n, slab_h, a=1.0, col=None, gone=0, t=0.0, drip=0.0):
    """a stack of gold slabs (old dues): n slabs, the top `gone` slide off / melt"""
    if a <= 0: return
    c = col or hexc("E0B04A")
    keep = max(0, n - gone)
    k_int = int(keep); frac = keep - k_int
    for k in range(k_int + (1 if frac > 0 else 0)):
        hh = slab_h * (frac if k == k_int else 1.0)
        y = base - (k + 1) * slab_h
        if k == k_int: y = base - k * slab_h - hh
        g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
        g.add_color_stop_rgba(0, *mixc(c, WHITE, 0.2)[:3], a); g.add_color_stop_rgba(1, *mixc(c, INK, 0.3)[:3], a)
        ctx.set_source(g); ctx.rectangle(cx - w / 2, y + 1, w, hh - 2); ctx.fill()
    if drip > 0 and keep > 0:
        top = base - keep * slab_h
        for k in range(6):
            ph = (t * 0.8 + k / 6) % 1
            x = cx - w * 0.4 + k * w * 0.16
            ctx.set_source_rgba(*c[:3], a * drip * (1 - ph)); ctx.new_path()
            ctx.move_to(x - 5, top); ctx.curve_to(x - 5, top + 10 + ph * 30, x + 5, top + 10 + ph * 30, x + 5, top); ctx.fill()
            ctx.new_path(); ctx.arc(x, base - keep * slab_h * (1 - ph) + 18, 5, 0, 6.283); ctx.fill()

def year_tile(ctx, cx, cy, s, col, a=1.0, lab="", sub=""):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - s / 2, cy - s / 2, s, s, s * 0.14); ctx.fill()

def flip_card(ctx, cx, cy, w, h, p, front, back, a=1.0):
    """a card that flips over vertically: front(ctx) / back(ctx) draw inside a (0,0,w,h) box"""
    if a <= 0: return
    ang = p * math.pi; sy = abs(math.cos(ang))
    ctx.save(); ctx.translate(cx, cy); SCs(ctx, 1, max(0.01, sy)); ctx.translate(-w / 2, -h / 2)
    group = (front if p < 0.5 else back)
    ctx.push_group(); group(ctx); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()
    if 0.05 < p < 0.95:
        ctx.set_source_rgba(1, 1, 1, 0.25 * a * math.sin(math.pi * p)); ctx.set_line_width(4)
        ctx.new_path(); ctx.move_to(cx - w / 2, cy); ctx.line_to(cx + w / 2, cy); ctx.stroke()

def hook_wire(ctx, x, y, s, a=1.0):
    """an illegal hook (kunda) thrown over the wire: a bent line from the wire down to the ground"""
    if a <= 0: return
    ctx.set_source_rgba(*UNPC[:3], a); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(x, y - s * 0.06, s * 0.08, math.pi * 0.95, math.pi * 2.1); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - s * 0.08, y - s * 0.04); ctx.curve_to(x - s * 0.3, y + s * 0.4, x - s * 0.1, y + s * 0.7, x - s * 0.5, y + s); ctx.stroke()

def heat_waves(ctx, x0, x1, y, t, a=1.0):
    if a <= 0: return
    ctx.set_line_width(3); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(5):
        x = mix(x0, x1, (k + 0.5) / 5); ph = (t * 0.9 + k * 0.23) % 1
        ctx.set_source_rgba(*hexc("FF8A4A")[:3], a * math.sin(math.pi * ph)); ctx.new_path(); ctx.move_to(x, y - 10 - ph * 40)
        for j in range(1, 8): ctx.line_to(x + 6 * math.sin(j * 1.3 + t * 6 + k), y - 10 - ph * 40 - j * 7)
        ctx.stroke()

def empty_meter(ctx, cx, cy, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*GREYB[:3], a); ctx.set_line_width(4); ctx.set_dash([10, 8])
    rrect(ctx, cx - s / 2, cy - s * 0.7, s, s * 1.4, s * 0.1); ctx.stroke(); ctx.set_dash([])
    font(ctx, s * 0.6, "Black"); text(ctx, "?", cx, cy + s * 0.22, A_(GREYB, a), align="center")

def clock_face(ctx, cx, cy, r, a=1.0, t=0.0, col=WHITE, speed=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(r * 0.12); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()
    for ang, ln, lw in ((t * 2.0 * speed, 0.75, 0.1), (t * 0.25 * speed, 0.5, 0.12)):
        ctx.set_line_width(r * lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + math.sin(ang) * r * ln, cy - math.cos(ang) * r * ln); ctx.stroke()

# ------------------------------------------------------------------ transitions
def powercut_cover(ctx, old, new, p):
    """power cut: the old scene flickers, browns out and goes dark; a lone filament glows in the dark,
    then the power comes back and the new scene flickers on"""
    def flk(u, seed):
        return (0.5 + 0.5 * math.sin(u * 91 + seed)) * (0.6 + 0.4 * math.sin(u * 37 + seed * 2))
    if p < 0.4:
        u = p / 0.4
        ctx.set_source(old); ctx.paint()
        # brown-out: a warm tint, then the flicker gets worse, then black
        ctx.set_source_rgba(0.35, 0.18, 0.02, 0.25 * u); ctx.paint()
        d = clamp(u * 1.1) * (0.35 + 0.65 * flk(u, 1.3)) if u < 0.8 else 1.0
        if u > 0.62 and u < 0.7: d = 0.15
        ctx.set_source_rgba(0.01, 0.015, 0.03, clamp(d)); ctx.paint()
    elif p < 0.62:
        ctx.set_source_rgba(0.01, 0.015, 0.03, 1); ctx.paint()
        u = (p - 0.4) / 0.22
        # a single bulb's filament warms up in the dark
        fl = eio(u) * (0.75 + 0.25 * flk(u, 4.0))
        bulb(ctx, W / 2, H / 2 - 120, 190, 0.15 + 0.85 * fl, WARM, 1.0)
        glow(ctx, W / 2, H / 2, 420 * fl, WARM, 0.25 * fl)
    else:
        u = (p - 0.62) / 0.38
        on = eio(clamp(u * 1.3))
        k = 1.0
        if u < 0.45: k = (0.35 + 0.65 * (flk(u, 7.0) > 0.35)) * on
        ctx.set_source(new); ctx.paint_with_alpha(clamp(k))
        ctx.set_source_rgba(*WARM2[:3], 0.45 * (1 - clamp(u * 2.5))); ctx.paint()
        if u < 0.5:
            bulb(ctx, W / 2, H / 2 - 120, 190 * (1 + u * 2), 1.0, WARM, 1 - u * 2)

_SW = [(k, random.Random(k * 13 + 5).random()) for k in range(26)]
def bulbsweep_cover(ctx, old, new, p):
    """a string of lit bulbs swings across the frame like a curtain rod; the new scene is behind it"""
    q = eio(p)
    x = mix(-260, W + 260, q)
    lean = 260
    ctx.set_source(old); ctx.paint()
    ctx.save(); ctx.new_path(); ctx.move_to(-400, -50); ctx.line_to(x + lean, -50); ctx.line_to(x - lean, H + 50); ctx.line_to(-400, H + 50); ctx.close_path(); ctx.clip()
    background(ctx, 0); ctx.set_source(new); ctx.paint()
    ctx.set_source_rgba(*WARM[:3], 0.18 * (1 - q)); ctx.paint(); ctx.restore()
    # glow band along the string
    for off, al in ((0, 0.35), (60, 0.15)):
        ctx.set_source_rgba(*WARM[:3], al * math.sin(math.pi * p)); ctx.set_line_width(80 - off)
        ctx.new_path(); ctx.move_to(x + lean, -50); ctx.line_to(x - lean, H + 50); ctx.stroke()
    ctx.set_source_rgba(*hexc("6B7A98")[:3], 1); ctx.set_line_width(4)
    ctx.new_path(); ctx.move_to(x + lean + 20, -60)
    ctx.curve_to(x + lean * 0.3 + 60, H * 0.3, x - lean * 0.3 + 60, H * 0.7, x - lean + 20, H + 60); ctx.stroke()
    for k, rr in _SW:
        u = (k + 0.5) / 26
        bx = mix(x + lean, x - lean, u) + 60 * math.sin(math.pi * u) + 20; by = mix(-50, H + 50, u)
        bulb(ctx, bx, by, 46, 1.0, mixc(WARM, (hexc("FF8A65"), hexc("FFD54F"), hexc("9BE7A0"), WARM2)[k % 4], 0.5), 1.0, sway=0.5 + 0.2 * math.sin(p * 9 + k))
