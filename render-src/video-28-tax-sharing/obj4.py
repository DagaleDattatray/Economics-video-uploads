# New objects and edit tools for video 04 (China, the world's factory).
import math, cairo
import numpy as np
from common import *
from fx import rtext, rw

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

# ---------------------------------------------------------------- gears
def gear_path(ctx, cx, cy, r, teeth, rot, depth=None):
    depth = depth if depth is not None else max(10, r * 0.16)
    ro, ri = r, r - depth
    n = teeth * 4
    ctx.new_path()
    for k in range(n + 1):
        a = rot + 2 * math.pi * k / n
        ph = k % 4
        rr = ro if ph in (1, 2) else ri
        # flatten tooth sides a little
        da = (math.pi / n) * (0.25 if ph in (1, 2) else -0.25) * (1 if ph in (1, 3) else -1)
        x = cx + rr * math.cos(a + da); y = cy + rr * math.sin(a + da)
        if k == 0: ctx.move_to(x, y)
        else: ctx.line_to(x, y)
    ctx.close_path()

def gear(ctx, cx, cy, r, teeth, rot, col, a=1.0, label=None, sub=None, glowa=0.0, hole=True, num=None, lit=1.0, above=False):
    if a <= 0: return
    if glowa > 0: glow(ctx, cx, cy, r * 1.8, col, glowa * a)
    # shadow
    ctx.save(); ctx.translate(6, 10); gear_path(ctx, cx, cy, r, teeth, rot); ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.fill(); ctx.restore()
    gear_path(ctx, cx, cy, r, teeth, rot)
    g = cairo.LinearGradient(cx - r, cy - r, cx + r, cy + r)
    c1 = mixc(SLATE, col, lit); c2 = mixc(hexc("1E2D4C"), mixc(col, INK, 0.45), lit)
    g.add_color_stop_rgba(0, *c1[:3], a); g.add_color_stop_rgba(1, *c2[:3], a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.22 * a); ctx.set_line_width(2); ctx.stroke()
    # spokes / ring
    ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.set_line_width(r * 0.07)
    ctx.arc(cx, cy, r * 0.62, 0, 6.283); ctx.stroke()
    for k in range(5):
        an = rot + k * 2 * math.pi / 5
        ctx.set_source_rgba(1, 1, 1, 0.08 * a); ctx.set_line_width(r * 0.09)
        ctx.move_to(cx + r * 0.25 * math.cos(an), cy + r * 0.25 * math.sin(an)); ctx.line_to(cx + r * 0.58 * math.cos(an), cy + r * 0.58 * math.sin(an)); ctx.stroke()
    if hole:
        ctx.set_source_rgba(*INK[:3], a); ctx.arc(cx, cy, r * 0.2, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.set_line_width(2); ctx.arc(cx, cy, r * 0.2, 0, 6.283); ctx.stroke()
    if num is not None:
        font(ctx, r * 0.34, "Black"); text(ctx, str(num), cx, cy + r * 0.12, A_(WHITE, a), align="center")
    if label:
        font(ctx, 28, "Black"); text(ctx, label, cx, (cy - r - 30) if above else (cy + r + 52), A_(WHITE, a), align="center", spacing=2, shadow=a)
    if sub:
        font(ctx, 22, "Bold"); text(ctx, sub, cx, cy + r + 86, A_(MUTED, a), align="center", spacing=2)

# ---------------------------------------------------------------- balloons
def cloud(ctx, x, y, s, a):
    if a <= 0: return
    for dx, dy, r in ((0, 0, 1.0), (-0.9, 0.25, 0.7), (0.95, 0.2, 0.75), (0.4, -0.35, 0.7), (-0.4, -0.25, 0.6)):
        g = cairo.RadialGradient(x + dx * s, y + dy * s, 0, x + dx * s, y + dy * s, r * s)
        g.add_color_stop_rgba(0, 0.85, 0.9, 1, 0.16 * a); g.add_color_stop_rgba(1, 0.85, 0.9, 1, 0)
        ctx.set_source(g); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 6.283); ctx.fill()

def balloon(ctx, cx, cy, s, cols, a=1.0, t=0.0, flagc=None, burner=0.0):
    """envelope centred at cx,cy (radius ~ s), basket below"""
    if a <= 0: return
    sway = 0.03 * math.sin(t * 1.3 + cx)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(sway)
    # ropes + basket
    by = s * 1.55
    ctx.set_source_rgba(0.8, 0.8, 0.85, 0.7 * a); ctx.set_line_width(2.5)
    for sx in (-0.45, -0.15, 0.15, 0.45):
        ctx.move_to(sx * s * 1.2, s * 0.9); ctx.line_to(sx * s * 0.5, by); ctx.stroke()
    ctx.set_source_rgba(*hexc("8A5A2B")[:3], a); rrect(ctx, -s * 0.3, by, s * 0.6, s * 0.38, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("B47A3E")[:3], a); ctx.set_line_width(3)
    for k in range(4): ctx.move_to(-s * 0.3, by + 8 + k * s * 0.08); ctx.line_to(s * 0.3, by + 8 + k * s * 0.08); ctx.stroke()
    if burner > 0:
        glow(ctx, 0, s * 1.2, s * 0.6, AMBER, 0.5 * burner * a)
        ctx.set_source_rgba(*AMBER2[:3], burner * a); ctx.move_to(-s * 0.08, s * 1.45)
        ctx.curve_to(-s * 0.1, s * 1.25, 0, s * 1.1, 0, s * 1.05); ctx.curve_to(0, s * 1.1, s * 0.1, s * 1.25, s * 0.08, s * 1.45); ctx.fill()
    # envelope: teardrop
    def env_path():
        ctx.new_path(); ctx.move_to(0, -s * 1.05)
        ctx.curve_to(s * 0.75, -s * 1.05, s * 1.12, -s * 0.45, s * 0.98, s * 0.15)
        ctx.curve_to(s * 0.85, s * 0.6, s * 0.4, s * 0.85, s * 0.3, s * 1.0)
        ctx.line_to(-s * 0.3, s * 1.0)
        ctx.curve_to(-s * 0.4, s * 0.85, -s * 0.85, s * 0.6, -s * 0.98, s * 0.15)
        ctx.curve_to(-s * 1.12, -s * 0.45, -s * 0.75, -s * 1.05, 0, -s * 1.05); ctx.close_path()
    env_path(); ctx.save(); ctx.clip()
    n = 8
    for k in range(n):
        x0 = -s * 1.2 + k * (2.4 * s / n)
        ctx.set_source_rgba(*cols[k % len(cols)][:3], a); ctx.rectangle(x0, -s * 1.2, 2.4 * s / n + 1, s * 2.4); ctx.fill()
    g = cairo.RadialGradient(-s * 0.35, -s * 0.45, s * 0.1, 0, 0, s * 1.3)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.3 * a); g.add_color_stop_rgba(0.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45 * a)
    ctx.set_source(g); ctx.paint()
    ctx.restore()
    env_path(); ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()
    if flagc: flag_circle(ctx, flagc, cx + sway * s * 1.7, cy + by + s * 0.19, s * 0.2, a)

# ---------------------------------------------------------------- hanging tag
def tag(ctx, x, y, w, h, ang, fillc, a=1.0, txt=None, tcol=INK, string=40):
    """tag hangs from (x,y) on a string"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.set_source_rgba(0.85, 0.85, 0.9, 0.6 * a); ctx.set_line_width(1.6); ctx.move_to(0, 0); ctx.line_to(0, string); ctx.stroke()
    ctx.translate(0, string)
    ctx.new_path(); ctx.move_to(-w * 0.3, 0); ctx.line_to(w * 0.3, 0); ctx.line_to(w / 2, h * 0.18); ctx.line_to(w / 2, h); ctx.line_to(-w / 2, h); ctx.line_to(-w / 2, h * 0.18); ctx.close_path()
    ctx.set_source_rgba(*fillc[:3], a); ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.set_line_width(1); ctx.stroke()
    ctx.set_source_rgba(*INK[:3], 0.8 * a); ctx.arc(0, h * 0.12, w * 0.07, 0, 6.283); ctx.fill()
    if txt:
        font(ctx, w * 0.22, "Black"); text(ctx, txt, 0, h * 0.68, A_(tcol, a), align="center")
    ctx.restore()

# ---------------------------------------------------------------- sweet shop
def milk_can(ctx, cx, base, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("C9D3E2")[:3], a)
    ctx.move_to(cx - s * 0.5, base); ctx.line_to(cx - s * 0.5, base - s * 1.1); ctx.curve_to(cx - s * 0.5, base - s * 1.35, cx - s * 0.25, base - s * 1.4, cx - s * 0.22, base - s * 1.55)
    ctx.line_to(cx + s * 0.22, base - s * 1.55); ctx.curve_to(cx + s * 0.25, base - s * 1.4, cx + s * 0.5, base - s * 1.35, cx + s * 0.5, base - s * 1.1); ctx.line_to(cx + s * 0.5, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("8A97AD")[:3], a); rrect(ctx, cx - s * 0.3, base - s * 1.72, s * 0.6, s * 0.2, 5); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.rectangle(cx - s * 0.36, base - s * 1.05, s * 0.1, s * 0.95); ctx.fill()
    font(ctx, s * 0.26, "Black"); text(ctx, "MILK", cx, base - s * 0.5, A_(INK, a), align="center")

def sack(ctx, cx, base, s, a=1.0, label="SUGAR"):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("E6D7B5")[:3], a)
    ctx.move_to(cx - s * 0.55, base); ctx.curve_to(cx - s * 0.7, base - s * 0.6, cx - s * 0.55, base - s * 1.1, cx - s * 0.35, base - s * 1.3)
    ctx.line_to(cx + s * 0.35, base - s * 1.3); ctx.curve_to(cx + s * 0.55, base - s * 1.1, cx + s * 0.7, base - s * 0.6, cx + s * 0.55, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("B49B6B")[:3], a); ctx.set_line_width(4); ctx.move_to(cx - s * 0.38, base - s * 1.18); ctx.line_to(cx + s * 0.38, base - s * 1.18); ctx.stroke()
    font(ctx, s * 0.24, "Black"); text(ctx, label, cx, base - s * 0.5, A_(hexc("6B5328"), a), align="center")

def sweet_box(ctx, cx, base, s, a=1.0, lid=0.0, label="PEDAS"):
    if a <= 0: return
    w, h = s * 1.7, s * 0.7
    ctx.set_source_rgba(*hexc("F2C14E")[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 8); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(cx - w / 2, base - h * 0.6, w, h * 0.2); ctx.fill()
    # pedas visible when lid lifts
    if lid > 0:
        for k in range(5):
            x = cx - w * 0.38 + k * w * 0.19
            ctx.set_source_rgba(*hexc("E8D3A4")[:3], a); ctx.arc(x, base - h - 4, s * 0.12, math.pi, 0); ctx.fill()
            ctx.set_source_rgba(*hexc("B58D4F")[:3], a); ctx.arc(x, base - h - 10, s * 0.03, 0, 6.283); ctx.fill()
    ctx.save(); ctx.translate(cx - w / 2, base - h); ctx.rotate(-1.1 * lid)
    ctx.set_source_rgba(*hexc("F7D36B")[:3], a); rrect(ctx, -6, -h * 0.28, w + 12, h * 0.3, 8); ctx.fill()
    font(ctx, s * 0.2, "Black"); text(ctx, label, w / 2, -h * 0.06, A_(hexc("7A3B12"), a), align="center", spacing=3)
    ctx.restore()

# ---------------------------------------------------------------- field, factory, workers
def field(ctx, x0, y0, w, h, t, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2E5A3A")[:3], a); rrect(ctx, x0, y0, w, h, 16); ctx.fill()
    for r in range(6):
        yy = y0 + 24 + r * (h - 40) / 6
        for c in range(14):
            xx = x0 + 20 + c * (w - 40) / 13
            sw = 4 * math.sin(t * 2 + c * 0.6 + r)
            ctx.set_source_rgba(*hexc("9BCB6A")[:3], 0.9 * a); ctx.set_line_width(3)
            ctx.move_to(xx, yy + 22); ctx.curve_to(xx, yy + 10, xx + sw, yy + 4, xx + sw * 1.5, yy - 6); ctx.stroke()
            ctx.set_source_rgba(*hexc("E3C766")[:3], 0.9 * a); ctx.arc(xx + sw * 1.5, yy - 8, 4, 0, 6.283); ctx.fill()

def iso_box(ctx, x, y, w, d, h, top, left, right, a=1.0):
    """isometric box, (x,y) = front-bottom corner"""
    c, s = math.cos(math.pi / 6), math.sin(math.pi / 6)
    def P_(u, v, z): return (x + (u - v) * c, y + (u + v) * s - z)
    # left face (v axis)
    pts = [P_(0, 0, 0), P_(0, d, 0), P_(0, d, h), P_(0, 0, h)]
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(*left[:3], a); ctx.fill()
    pts = [P_(0, 0, 0), P_(w, 0, 0), P_(w, 0, h), P_(0, 0, h)]
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(*right[:3], a); ctx.fill()
    pts = [P_(0, 0, h), P_(w, 0, h), P_(w, d, h), P_(0, d, h)]
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(*top[:3], a); ctx.fill()
    return P_

def factory(ctx, x, y, s, a=1.0, t=0.0, smoke=1.0, lit=0.0, col=None):
    """isometric factory, front corner at x,y"""
    if a <= 0: return
    col = col or hexc("4A6491")
    cc, ss = math.cos(math.pi / 6), math.sin(math.pi / 6)
    x = x - (2.4 - 1.3) * s * cc / 2; y = y - (2.4 + 1.3) * s * ss
    top = mixc(col, WHITE, 0.25); left = mixc(col, INK, 0.45); right = col
    P_ = iso_box(ctx, x, y, 2.4 * s, 1.3 * s, 0.8 * s, top, left, right, a)
    # saw-tooth roof
    for k in range(4):
        u0 = k * 0.6 * s
        p1 = P_(u0, 0, 0.8 * s); p2 = P_(u0 + 0.6 * s, 0, 0.8 * s); p3 = P_(u0 + 0.6 * s, 0, 1.15 * s)
        q1 = P_(u0, 1.3 * s, 0.8 * s); q3 = P_(u0 + 0.6 * s, 1.3 * s, 1.15 * s); q2 = P_(u0 + 0.6 * s, 1.3 * s, 0.8 * s)
        ctx.move_to(*p1); ctx.line_to(*p3); ctx.line_to(*q3); ctx.line_to(*q1); ctx.close_path(); ctx.set_source_rgba(*mixc(top, WHITE, 0.15)[:3], a); ctx.fill()
        ctx.move_to(*p2); ctx.line_to(*p3); ctx.line_to(*q3); ctx.line_to(*q2); ctx.close_path(); ctx.set_source_rgba(*AMBER2[:3], (0.25 + 0.6 * lit) * a); ctx.fill()
    # windows on the right face
    for k in range(6):
        for r in range(2):
            u = 0.18 * s + k * 0.37 * s; z = 0.18 * s + r * 0.3 * s
            p = [P_(u, 0, z), P_(u + 0.22 * s, 0, z), P_(u + 0.22 * s, 0, z + 0.18 * s), P_(u, 0, z + 0.18 * s)]
            ctx.move_to(*p[0]); [ctx.line_to(*q) for q in p[1:]]; ctx.close_path()
            ctx.set_source_rgba(*mixc(hexc("1B2A47"), AMBER2, lit)[:3], a); ctx.fill()
    # chimney
    cx0 = P_(2.0 * s, 0.9 * s, 0.8 * s)
    ctx.set_source_rgba(*left[:3], a); ctx.rectangle(cx0[0] - 0.12 * s, cx0[1] - 1.1 * s, 0.24 * s, 1.1 * s); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(cx0[0] - 0.12 * s, cx0[1] - 1.0 * s, 0.24 * s, 0.1 * s); ctx.fill()
    if smoke > 0:
        for k in range(6):
            ph = (t * 0.35 + k / 6) % 1
            sx = cx0[0] + ph * 1.1 * s * 0.6 + 10 * math.sin(t + k); sy = cx0[1] - 1.1 * s - ph * 1.3 * s
            r = 0.1 * s + ph * 0.35 * s
            ctx.set_source_rgba(0.75, 0.8, 0.9, 0.22 * (1 - ph) * smoke * a); ctx.arc(sx, sy, r, 0, 6.283); ctx.fill()

def worker_dot(ctx, x, y, s, col, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.arc(x, y - s * 1.6, s * 0.55, 0, 6.283); ctx.fill()
    rrect(ctx, x - s * 0.55, y - s * 1.0, s * 1.1, s * 1.1, s * 0.4); ctx.fill()

# ---------------------------------------------------------------- padlock, key, skyline
def padlock(ctx, cx, cy, s, open_=0.0, a=1.0, col=AMBER):
    if a <= 0: return
    lift = open_ * s * 0.35; rot = open_ * 0.5
    ctx.save(); ctx.translate(cx + s * 0.32, cy - s * 0.15 - lift); ctx.rotate(-rot); ctx.translate(-s * 0.32, 0)
    ctx.set_source_rgba(*hexc("AEB8C9")[:3], a); ctx.set_line_width(s * 0.14)
    ctx.new_path(); ctx.arc(0, -s * 0.1, s * 0.32, math.pi, 0); ctx.stroke()
    ctx.move_to(-s * 0.32, -s * 0.1); ctx.line_to(-s * 0.32, s * 0.12 - (s * 0.12 if open_ > 0.5 else 0)); ctx.stroke()
    ctx.move_to(s * 0.32, -s * 0.1); ctx.line_to(s * 0.32, s * 0.15); ctx.stroke()
    ctx.restore()
    g = cairo.LinearGradient(cx - s * 0.6, cy, cx + s * 0.6, cy + s)
    g.add_color_stop_rgba(0, *AMBER2[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.3)[:3], a)
    rrect(ctx, cx - s * 0.6, cy - s * 0.15, s * 1.2, s * 0.95, s * 0.14); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.85 * a); ctx.arc(cx, cy + s * 0.2, s * 0.1, 0, 6.283); ctx.fill()
    ctx.rectangle(cx - s * 0.04, cy + s * 0.22, s * 0.08, s * 0.25); ctx.fill()

def key(ctx, x, y, s, rot, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*hexc("E8EDF5")[:3], a); ctx.set_line_width(s * 0.12)
    ctx.arc(-s * 0.9, 0, s * 0.28, 0, 6.283); ctx.stroke()
    ctx.move_to(-s * 0.62, 0); ctx.line_to(0, 0); ctx.stroke()
    ctx.move_to(-s * 0.2, 0); ctx.line_to(-s * 0.2, s * 0.18); ctx.stroke(); ctx.move_to(-s * 0.05, 0); ctx.line_to(-s * 0.05, s * 0.14); ctx.stroke()
    ctx.restore()

_bld = np.random.default_rng(44).random((22, 4))
def skyline(ctx, x0, base, w, p, a=1.0, t=0.0, small=0.0):
    """buildings grow from small huts (p=0) to towers (p=1)"""
    if a <= 0: return
    n = len(_bld); bw = w / n
    for k, (hh, ww, ph, wn) in enumerate(_bld):
        q = eo3(clamp(p * 1.6 - k / n * 0.6))
        hmax = 120 + hh * 520 * (1.3 if 8 < k < 14 else 1.0)
        h = mix(30 + 20 * hh, hmax, q)
        x = x0 + k * bw + bw * 0.08; bww = bw * (0.7 + 0.2 * ww)
        col = mixc(hexc("2A3D62"), hexc("3E5888"), ww)
        ctx.set_source_rgba(*col[:3], a); ctx.rectangle(x, base - h, bww, h); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.08 * a); ctx.rectangle(x, base - h, 3, h); ctx.fill()
        if q > 0.3:
            for wy in range(int((h - 30) / 26)):
                for wx in range(int(bww / 18)):
                    on = (math.sin(k * 7.1 + wy * 3.3 + wx * 5.7) > 0.1)
                    if on:
                        ctx.set_source_rgba(*AMBER2[:3], 0.55 * a * clamp((q - 0.3) * 3)); ctx.rectangle(x + 6 + wx * 18, base - h + 18 + wy * 26, 8, 10); ctx.fill()
        if k == 11 and q > 0.8:
            ctx.set_source_rgba(*col[:3], a); ctx.move_to(x + bww / 2, base - h - 90 * clamp((q - 0.8) * 5)); ctx.line_to(x + bww / 2 - 6, base - h); ctx.line_to(x + bww / 2 + 6, base - h); ctx.close_path(); ctx.fill()

# ---------------------------------------------------------------- stopwatch, truck, containers
def stopwatch(ctx, cx, cy, r, hand, a=1.0, col=AMBER):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("AEB8C9")[:3], a); rrect(ctx, cx - r * 0.14, cy - r * 1.28, r * 0.28, r * 0.2, 5); ctx.fill()
    ctx.set_line_width(r * 0.08); ctx.move_to(cx, cy - r * 1.08); ctx.line_to(cx, cy - r); ctx.stroke()
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.75)
    rrect(ctx, -r * 0.08, -r * 1.16, r * 0.16, r * 0.14, 4); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(*INK[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(r * 0.06); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()
    for k in range(60):
        an = k / 60 * 6.283; L_ = r * (0.12 if k % 5 == 0 else 0.06)
        ctx.set_source_rgba(1, 1, 1, (0.7 if k % 5 == 0 else 0.3) * a); ctx.set_line_width(3 if k % 5 == 0 else 1.5)
        ctx.move_to(cx + (r * 0.9) * math.sin(an), cy - (r * 0.9) * math.cos(an)); ctx.line_to(cx + (r * 0.9 - L_) * math.sin(an), cy - (r * 0.9 - L_) * math.cos(an)); ctx.stroke()
    an = hand * 6.283
    ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(5); ctx.move_to(cx - r * 0.15 * math.sin(an), cy + r * 0.15 * math.cos(an)); ctx.line_to(cx + r * 0.8 * math.sin(an), cy - r * 0.8 * math.cos(an)); ctx.stroke()
    ctx.arc(cx, cy, r * 0.05, 0, 6.283); ctx.fill()

def truck(ctx, x, y, s, a=1.0, col=None, spin=0.0):
    if a <= 0: return
    col = col or CCOLS4[1]
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - s * 1.6, y - s * 0.95, s * 2.0, s * 0.75, 4); ctx.fill()
    for k in range(6):
        ctx.set_source_rgba(0, 0, 0, 0.15 * a); ctx.rectangle(x - s * 1.5 + k * s * 0.32, y - s * 0.9, 3, s * 0.65); ctx.fill()
    ctx.set_source_rgba(*hexc("D9E1EE")[:3], a); rrect(ctx, x + s * 0.45, y - s * 0.75, s * 0.6, s * 0.55, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("5B8DEF")[:3], 0.8 * a); rrect(ctx, x + s * 0.62, y - s * 0.68, s * 0.33, s * 0.22, 3); ctx.fill()
    for wx in (-1.25, -0.85, 0.75):
        ctx.set_source_rgba(*INK[:3], a); ctx.arc(x + wx * s, y - s * 0.12, s * 0.16, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(0.6, 0.65, 0.7, a); ctx.arc(x + wx * s, y - s * 0.12, s * 0.06, 0, 6.283); ctx.fill()

CCOLS4 = [hexc("E0913A"), hexc("3E6FB8"), hexc("2FA894"), hexc("C9545A"), hexc("7C68C9"), hexc("D9B24A")]
def box(ctx, x, y, w, h, col, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 3); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18 * a)
    for k in range(1, 6): ctx.rectangle(-w / 2 + k * w / 6, -h / 2 + 3, 2, h - 6); ctx.fill()
    ctx.restore()

def motion_trail(ctx, draw, x0, y0, x1, y1, n=5, a=1.0):
    """motion blur: fading copies behind a fast object. draw(x,y,alpha)"""
    for k in range(n, 0, -1):
        f = k / (n + 1)
        draw(mix(x1, x0, f * 0.5), mix(y1, y0, f * 0.5), a * 0.18 * (1 - f))
    draw(x1, y1, a)

# ---------------------------------------------------------------- seal / stamp ring
def seal(ctx, cx, cy, r, p, top_txt, mid, bot, a=1.0, col=AMBER):
    if p <= 0: return
    s = mix(1.6, 1.0, eo5(clamp(p))); al = clamp(p * 2) * a
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.12); SCs(ctx, s)
    ctx.set_source_rgba(*col[:3], 0.14 * al); ctx.arc(0, 0, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], al); ctx.set_line_width(8); ctx.arc(0, 0, r, 0, 6.283); ctx.stroke()
    ctx.set_line_width(3); ctx.arc(0, 0, r * 0.82, 0, 6.283); ctx.stroke()
    # text around the ring
    font(ctx, r * 0.13, "Black")
    for txt, start, sign in ((top_txt, -math.pi / 2, 1),):
        tw = text_w(ctx, txt, 4); ang = tw / (r * 0.9)
        th = start - ang / 2
        for ch in txt:
            cw = text_w(ctx, ch) + 4
            th_c = th + cw / 2 / (r * 0.9)
            ctx.save(); ctx.rotate(th_c); ctx.translate(r * 0.9, 0); ctx.rotate(math.pi / 2)
            text(ctx, ch, 0, r * 0.045, A_(col, al), align="center"); ctx.restore()
            th += cw / (r * 0.9)
    font(ctx, r * 0.34, "Black"); text(ctx, mid, 0, r * 0.1, A_(WHITE, al), align="center")
    font(ctx, r * 0.13, "Black"); text(ctx, bot, 0, r * 0.4, A_(AMBER2, al), align="center", spacing=3)
    ctx.restore()

# ---------------------------------------------------------------- split-flap board
FLAPCH = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.%"
def flap_cell(ctx, x, y, w, h, ch, prev, p, a=1.0, col=WHITE, bg=hexc("101A2E")):
    """one split-flap cell flipping from prev to ch, p 0..1"""
    rrect(ctx, x, y, w, h, 6); ctx.set_source_rgba(*bg[:3], a); ctx.fill()
    font(ctx, h * 0.72, "Black")
    def glyph(c, clip_top, alpha):
        ctx.save(); ctx.rectangle(x, y if clip_top else y + h / 2, w, h / 2); ctx.clip()
        text(ctx, c, x + w / 2, y + h * 0.76, A_(col, alpha), align="center"); ctx.restore()
    if p >= 1:
        glyph(ch, True, a); glyph(ch, False, a)
    else:
        glyph(ch, True, a); glyph(prev, False, a)
        if p < 0.5:   # top flap of prev falling
            k = 1 - p * 2
            ctx.save(); ctx.translate(0, y + h / 2); SCs(ctx, 1, k); ctx.translate(0, -(y + h / 2))
            ctx.rectangle(x, y, w, h / 2); ctx.set_source_rgba(*bg[:3], a); ctx.fill(); glyph(prev, True, a)
            ctx.set_source_rgba(0, 0, 0, 0.4 * (1 - k) * a); ctx.rectangle(x, y, w, h / 2); ctx.fill(); ctx.restore()
        else:          # bottom flap of new coming down
            k = (p - 0.5) * 2
            ctx.save(); ctx.translate(0, y + h / 2); SCs(ctx, 1, k); ctx.translate(0, -(y + h / 2))
            ctx.rectangle(x, y + h / 2, w, h / 2); ctx.set_source_rgba(*bg[:3], a); ctx.fill(); glyph(ch, False, a)
            ctx.set_source_rgba(1, 1, 1, 0.12 * (1 - k) * a); ctx.rectangle(x, y + h / 2, w, h / 2); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.6 * a); ctx.rectangle(x, y + h / 2 - 1.5, w, 3); ctx.fill()

def flap_text(ctx, s, x, y, w, h, gap, t, t0, a=1.0, col=WHITE, per=0.05, cycles=6, seed=0):
    """board text that flips through letters and settles left to right. returns settle time"""
    for i, ch in enumerate(s):
        ts = t0 + i * per; te = ts + cycles * 0.06
        u = (t - ts) / 0.06
        if t < ts: cur, prev, p = " ", " ", 1.0
        elif t >= te: cur, prev, p = ch, ch, 1.0
        else:
            k = int(u); p = u - k
            cur = FLAPCH[(seed * 7 + i * 13 + k * 5) % len(FLAPCH)] if k < cycles - 1 else ch
            prev = FLAPCH[(seed * 7 + i * 13 + (k - 1) * 5) % len(FLAPCH)] if k > 0 else " "
        flap_cell(ctx, x + i * (w + gap), y, w, h, cur, prev, p, a, col)
    return t0 + len(s) * per + cycles * 0.06

# ---------------------------------------------------------------- treadmill
def treadmill(ctx, cx, base, w, t, speed, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2A3550")[:3], a); rrect(ctx, cx - w / 2, base - 10, w, 44, 22); ctx.fill()
    ctx.save(); rrect(ctx, cx - w / 2 + 6, base - 6, w - 12, 18, 9); ctx.clip()
    ctx.set_source_rgba(*hexc("0E1526")[:3], a); ctx.paint()
    off = (t * speed) % 60
    for k in range(int(w / 60) + 2):
        ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.rectangle(cx + w / 2 - k * 60 + off - 60, base - 6, 6, 18); ctx.fill()
    ctx.restore()
    for ex in (cx - w / 2 + 22, cx + w / 2 - 22):
        ctx.set_source_rgba(*hexc("8A97AD")[:3], a); ctx.arc(ex, base + 12, 16, 0, 6.283); ctx.fill()
    # handrail and console
    ctx.set_source_rgba(*hexc("8A97AD")[:3], a); ctx.set_line_width(10)
    ctx.move_to(cx + w / 2 - 40, base - 6); ctx.line_to(cx + w / 2 + 10, base - 300); ctx.stroke()
    rrect(ctx, cx + w / 2 - 30, base - 330, 110, 50, 10); ctx.fill()

# ---------------------------------------------------------------- abacus
def abacus(ctx, x, y, w, h, splits, a=1.0, cols=(GREEN, AMBER, SLATE)):
    """10 rods x 10 beads. splits: list of (count, progress) groups taken from the left in order.
    bead i (0..99, row-major) slides to the left wall if in an active group."""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("8A5A2B")[:3], a); ctx.set_line_width(16); rrect(ctx, x, y, w, h, 14); ctx.stroke()
    rh = (h - 40) / 10; bead = rh * 0.42
    lane0 = x + 30; lane1 = x + w - 30
    for r in range(10):
        yy = y + 20 + rh * (r + 0.5)
        ctx.set_source_rgba(0.75, 0.75, 0.8, 0.6 * a); ctx.set_line_width(3); ctx.move_to(x + 10, yy); ctx.line_to(x + w - 10, yy); ctx.stroke()
    idx = 0; groups = []
    for gi, (cnt, prog) in enumerate(splits):
        groups += [(gi, prog)] * cnt
    for i in range(100):
        r, c = divmod(i, 10)
        yy = y + 20 + rh * (r + 0.5)
        right_x = lane1 - (9 - c) * bead * 2.05 - bead
        if i < len(groups):
            gi, prog = groups[i]
            # position among moved beads in this row
            left_x = lane0 + c * bead * 2.05 + bead
            px = mix(right_x, left_x, eio(clamp(prog))); col = mixc(SLATE, cols[gi], clamp(prog * 2))
        else:
            px = right_x; col = SLATE
        g = cairo.RadialGradient(px - bead * 0.3, yy - bead * 0.3, 1, px, yy, bead)
        g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.35)[:3], a); g.add_color_stop_rgba(1, *col[:3], a)
        ctx.set_source(g); ctx.arc(px, yy, bead, 0, 6.283); ctx.fill()

# ---------------------------------------------------------------- phone layers (isometric exploded view)
def iso_slab(ctx, cx, cy, w, d, th, col, a=1.0, label=None, lab_col=WHITE, side=1):
    c, s = math.cos(math.pi / 6), math.sin(math.pi / 6)
    def P_(u, v, z): return (cx + (u - v) * c, cy + (u + v) * s - z)
    u0, v0 = -w / 2, -d / 2
    corners = [P_(u0, v0, th), P_(u0 + w, v0, th), P_(u0 + w, v0 + d, th), P_(u0, v0 + d, th)]
    # sides
    for (p, q) in (((u0 + w, v0), (u0 + w, v0 + d)), ((u0, v0 + d), (u0 + w, v0 + d))):
        a1 = P_(p[0], p[1], 0); a2 = P_(q[0], q[1], 0); a3 = P_(q[0], q[1], th); a4 = P_(p[0], p[1], th)
        ctx.move_to(*a1); ctx.line_to(*a2); ctx.line_to(*a3); ctx.line_to(*a4); ctx.close_path(); ctx.set_source_rgba(*mixc(col, INK, 0.4)[:3], a); ctx.fill()
    ctx.move_to(*corners[0]); [ctx.line_to(*q) for q in corners[1:]]; ctx.close_path()
    ctx.set_source_rgba(*col[:3], a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.2 * a); ctx.set_line_width(1.5); ctx.stroke()
    return P_

def gear_mask_path(ctx, cx, cy, r, rot=0.0):
    gear_path(ctx, cx, cy, r, 14, rot, depth=r * 0.12)
