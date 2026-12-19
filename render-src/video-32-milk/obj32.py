"""objects for video 32 (milk): a village lane at dawn, a farmer with two buffaloes and a steel milk can, a collection
centre whose big chilling tank is filled by many small cans, a milk tanker driving to a city, glasses of milk measured in
grams, a world milk jug with India's quarter, a three-step ladder of cooperative buildings joined by milk pipes, India with
spreading cooperative dots, a fat test tube, buckets for milk per animal, cows of two kinds, and the milk transition
(milk pours in and floods the frame, then drains away in a whirlpool to show the next scene)"""
import math, random, cairo
import numpy as np
from common import *
from fx import rtext, rw

MILK = hexc("F8F5EC"); MILK2 = hexc("E6DDC8"); CREAM = hexc("F3E3B3")
STEEL = hexc("D6DDE7"); STEEL2 = hexc("9AA7BB"); STEELD = hexc("5F6C83")
BUFF = hexc("3B3F4C"); BUFF2 = hexc("5A6072"); HORN = hexc("C9B79A")
DESI = hexc("C98F5A"); DESI2 = hexc("E3B48A"); CROSSW = hexc("EEF0F4"); PATCH = hexc("2C3140")
MUD = hexc("B07A52"); MUD2 = hexc("8C5A3C"); THATCH = hexc("C9A15A"); LEAFC = hexc("3E8E5A")
COLD = hexc("8FD3FF"); SAFF = hexc("F7B267")


def _sc(ctx, s):
    s = s if abs(s) > 1e-3 else 1e-3
    ctx.scale(s, s)


def steel_grad(x0, x1, a=1.0, lo=STEELD, hi=STEEL):
    g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgba(0.0, *lo[:3], a); g.add_color_stop_rgba(0.22, *hi[:3], a)
    g.add_color_stop_rgba(0.32, *WHITE[:3], a); g.add_color_stop_rgba(0.55, *mixc(hi, lo, 0.35)[:3], a)
    g.add_color_stop_rgba(1.0, *lo[:3], a)
    return g


# ------------------------------------------------------------------ the steel milk can
def milk_can(ctx, cx, base, h, a=1.0, label=None, tip=0.0, lid=1.0, lsize=None, warm=0.0):
    """classic Indian steel milk can, anchored bottom-centre; h = height. tip rotates it about its base;
    warm tints it (the milk going sour on a long hot road)"""
    if a <= 0 or h <= 1: return
    bw = 0.31 * h; sh = -0.6 * h; nw = 0.12 * h; ny = -0.84 * h
    ctx.save(); ctx.translate(cx, base); ctx.rotate(tip)
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.save(); ctx.scale(1, 0.18); ctx.new_path(); ctx.arc(0, 0, bw * 1.15, 0, 6.283); ctx.restore(); ctx.fill()
    g = steel_grad(-bw, bw, a)
    ctx.new_path(); rrect(ctx, -bw, sh, 2 * bw, -sh, 0.06 * h); ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.move_to(-bw, sh + 2); ctx.curve_to(-bw, sh - 0.12 * h, -nw, ny + 0.08 * h, -nw, ny)
    ctx.line_to(nw, ny); ctx.curve_to(nw, ny + 0.08 * h, bw, sh - 0.12 * h, bw, sh + 2); ctx.close_path()
    ctx.set_source(steel_grad(-bw, bw, a)); ctx.fill()
    ctx.set_source_rgba(*STEELD[:3], 0.8 * a); ctx.set_line_width(max(1, 0.018 * h))
    for yy in (-0.08 * h, sh + 0.04 * h):
        ctx.new_path(); ctx.move_to(-bw, yy); ctx.line_to(bw, yy); ctx.stroke()
    # neck rim
    ctx.new_path(); rrect(ctx, -nw - 0.03 * h, ny - 0.035 * h, 2 * (nw + 0.03 * h), 0.06 * h, 0.02 * h)
    ctx.set_source(steel_grad(-nw - 0.03 * h, nw + 0.03 * h, a)); ctx.fill()
    # handles on the shoulders
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(max(1.5, 0.035 * h))
    for s in (-1, 1):
        ctx.new_path(); ctx.arc(s * 0.27 * h, sh - 0.02 * h, 0.07 * h, math.pi if s < 0 else -0.6, -math.pi + 0.6 if s < 0 else 0); ctx.stroke()
    if lid > 0:
        ly = ny - 0.035 * h - (1 - lid) * 0.35 * h
        ctx.save(); ctx.translate(0, ly); ctx.rotate(-0.5 * (1 - lid))
        ctx.new_path(); ctx.save(); ctx.scale(1, 0.55); ctx.arc(0, 0, nw + 0.05 * h, math.pi, 0); ctx.restore(); ctx.close_path()
        ctx.set_source(steel_grad(-nw - 0.05 * h, nw + 0.05 * h, a)); ctx.fill()
        ctx.set_source_rgba(*STEEL2[:3], a); ctx.new_path(); ctx.arc(0, -0.08 * h, 0.03 * h, 0, 6.283); ctx.fill()
        ctx.restore()
    else:
        ctx.set_source_rgba(*MILK[:3], a); ctx.new_path(); ctx.save(); ctx.translate(0, ny - 0.035 * h); ctx.scale(1, 0.3); ctx.arc(0, 0, nw * 0.9, 0, 6.283); ctx.restore(); ctx.fill()
    if warm > 0:
        ctx.new_path(); rrect(ctx, -bw, ny, 2 * bw, -ny, 0.06 * h); ctx.set_source_rgba(*CORAL[:3], 0.35 * warm * a); ctx.fill()
    if label:
        font(ctx, lsize or max(10, int(0.16 * h)), "Black")
        rtext(ctx, label, 0, -0.27 * h, A_(INK, a), align="center")
    ctx.restore()


def milk_stream(ctx, x0, y0, x1, y1, w, a=1.0, t=0.0, p=1.0, bend=0.35):
    """a falling band of milk from (x0,y0) to (x1,y1); p = how far it has fallen"""
    if a <= 0 or p <= 0: return
    n = 30; pts = []
    cxp, cyp = x0 + (x1 - x0) * (1 - bend), y0
    for k in range(n + 1):
        u = k / n * p
        x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * cxp + u * u * x1
        y = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * cyp + u * u * y1
        pts.append((x, y))
    left, right = [], []
    for k, (x, y) in enumerate(pts):
        xa, ya = pts[max(0, k - 1)]; xb, yb = pts[min(n, k + 1)]
        dx, dy = xb - xa, yb - ya; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        ww = w * (0.55 + 0.45 * (1 - k / n)) * (1 + 0.08 * math.sin(k * 0.9 - t * 22)) / 2
        left.append((x + nx * ww, y + ny * ww)); right.append((x - nx * ww, y - ny * ww))
    ctx.new_path(); ctx.move_to(*left[0])
    for q in left[1:]: ctx.line_to(*q)
    for q in reversed(right): ctx.line_to(*q)
    ctx.close_path(); ctx.set_source_rgba(*MILK[:3], 0.97 * a); ctx.fill()
    ctx.new_path(); ctx.move_to(*pts[0])
    for k, q in enumerate(pts[1:]): ctx.line_to(q[0] - w * 0.15, q[1])
    ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.set_line_width(max(1, w * 0.12)); ctx.stroke()


def droplets(ctx, x, y, t, a=1.0, n=7, r=60, seed=3):
    if a <= 0: return
    rr = random.Random(seed)
    for k in range(n):
        ph = (t * 1.6 + rr.random()) % 1
        ang = -math.pi * (0.15 + 0.7 * rr.random())
        d = r * ph * (0.5 + rr.random())
        ctx.set_source_rgba(*MILK[:3], a * (1 - ph)); ctx.new_path()
        ctx.arc(x + math.cos(ang) * d, y + math.sin(ang) * d + 120 * ph * ph, 3 + 4 * rr.random(), 0, 6.283); ctx.fill()


def milk_body(ctx, x0, x1, ytop, ybot, t, a=1.0, amp=6.0, k1=0.02):
    """a pool of milk with a wavy creamy top"""
    if a <= 0 or ybot <= ytop: return
    g = cairo.LinearGradient(0, ytop, 0, ybot)
    g.add_color_stop_rgba(0, *MILK[:3], a); g.add_color_stop_rgba(1, *MILK2[:3], a)
    ctx.new_path(); ctx.move_to(x0, ybot)
    xs = np.linspace(x0, x1, 40)
    for x in xs: ctx.line_to(x, ytop + amp * math.sin(x * k1 + t * 3.1) + amp * 0.4 * math.sin(x * k1 * 2.7 - t * 4.3))
    ctx.line_to(x1, ybot); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.new_path()
    for j, x in enumerate(xs):
        y = ytop + amp * math.sin(x * k1 + t * 3.1) + amp * 0.4 * math.sin(x * k1 * 2.7 - t * 4.3) + 3
        (ctx.move_to if j == 0 else ctx.line_to)(x, y)
    ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.set_line_width(2.5); ctx.stroke()


# ------------------------------------------------------------------ glasses, jug, buckets, tube
def milk_glass(ctx, cx, base, h, level, a=1.0, t=0.0, glow_a=0.0):
    """a tumbler, level 0..1 of its height"""
    if a <= 0: return
    wt, wb = 0.36 * h, 0.29 * h
    def shape():
        ctx.new_path(); ctx.move_to(cx - wt, base - h); ctx.line_to(cx - wb, base - 6); ctx.curve_to(cx - wb, base, cx - wb + 6, base, cx - wb + 10, base)
        ctx.line_to(cx + wb - 10, base); ctx.curve_to(cx + wb - 6, base, cx + wb, base, cx + wb, base - 6); ctx.line_to(cx + wt, base - h); ctx.close_path()
    if glow_a > 0: glow(ctx, cx, base - h * 0.5, h * 0.9, MILK, 0.2 * glow_a * a)
    shape(); ctx.set_source_rgba(0.75, 0.85, 1.0, 0.08 * a); ctx.fill()
    if level > 0:
        ctx.save(); shape(); ctx.clip()
        milk_body(ctx, cx - wt - 5, cx + wt + 5, base - h * clamp(level, 0, 1) * 0.97, base + 2, t, a, amp=2.5, k1=0.05)
        ctx.restore()
    shape(); ctx.set_source_rgba(0.85, 0.92, 1.0, 0.7 * a); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(6); ctx.new_path(); ctx.move_to(cx - wt * 0.7, base - h * 0.9); ctx.line_to(cx - wb * 0.7, base - h * 0.15); ctx.stroke()


def world_jug(ctx, cx, base, h, fill, share, a=1.0, t=0.0, lit=1.0):
    """a big glass jug of the world's milk; the bottom `share` of the full jug is India's part (saffron cream)"""
    if a <= 0: return
    w = 0.42 * h
    def shape():
        ctx.new_path(); ctx.move_to(cx - w * 0.82, base - h); ctx.line_to(cx + w * 0.62, base - h); ctx.line_to(cx + w * 0.9, base - h * 1.07)
        ctx.line_to(cx + w * 0.92, base - h * 0.95); ctx.curve_to(cx + w, base - h * 0.7, cx + w, base - h * 0.2, cx + w * 0.92, base - 10)
        ctx.curve_to(cx + w * 0.9, base, cx + w * 0.8, base, cx + w * 0.7, base); ctx.line_to(cx - w * 0.9, base)
        ctx.curve_to(cx - w, base, cx - w, base - 6, cx - w, base - 16); ctx.curve_to(cx - w * 1.05, base - h * 0.4, cx - w * 0.95, base - h * 0.8, cx - w * 0.82, base - h)
        ctx.close_path()
    shape(); ctx.set_source_rgba(0.75, 0.85, 1.0, 0.07 * a); ctx.fill()
    inner_h = h * 0.97
    if fill > 0:
        ctx.save(); shape(); ctx.clip()
        ytop = base - inner_h * clamp(fill)
        milk_body(ctx, cx - w * 1.2, cx + w * 1.2, ytop, base + 2, t, a, amp=4, k1=0.02)
        ys = base - inner_h * min(share, fill)
        if share > 0 and lit > 0:
            ctx.set_source_rgba(*SAFF[:3], 0.85 * a * lit); ctx.rectangle(cx - w * 1.2, ys, w * 2.4, base - ys + 2); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, 0.6 * a * lit); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(cx - w * 1.2, ys); ctx.line_to(cx + w * 1.2, ys); ctx.stroke()
        ctx.set_source_rgba(*STEELD[:3], 0.45 * a); ctx.set_line_width(2); ctx.set_dash([10, 8])
        for q in (0.5, 0.75):
            if q < fill:
                ctx.new_path(); ctx.move_to(cx - w * 1.2, base - inner_h * q); ctx.line_to(cx + w * 1.2, base - inner_h * q); ctx.stroke()
        ctx.set_dash([]); ctx.restore()
    shape(); ctx.set_source_rgba(0.85, 0.92, 1.0, 0.75 * a); ctx.set_line_width(5); ctx.stroke()
    # handle
    ctx.new_path(); ctx.move_to(cx - w * 0.95, base - h * 0.85); ctx.curve_to(cx - w * 1.6, base - h * 0.85, cx - w * 1.6, base - h * 0.3, cx - w * 0.98, base - h * 0.28)
    ctx.set_source_rgba(0.85, 0.92, 1.0, 0.75 * a); ctx.set_line_width(14); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.set_line_width(8); ctx.new_path(); ctx.move_to(cx + w * 0.6, base - h * 0.88); ctx.line_to(cx + w * 0.7, base - h * 0.2); ctx.stroke()


def bucket(ctx, cx, base, s, fill, a=1.0, t=0.0, ghost=False, col=None):
    """a steel milking pail; s = height; fill 0..1 of its height"""
    if a <= 0: return
    wt, wb = 0.5 * s, 0.38 * s
    def shape():
        ctx.new_path(); ctx.move_to(cx - wt, base - s); ctx.line_to(cx - wb, base); ctx.line_to(cx + wb, base); ctx.line_to(cx + wt, base - s); ctx.close_path()
    if ghost:
        shape(); ctx.set_source_rgba(*(col or WHITE)[:3], 0.07 * a); ctx.fill_preserve(); ctx.set_source_rgba(*(col or WHITE)[:3], 0.8 * a)
        ctx.set_line_width(4); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([]); return
    shape(); ctx.set_source(steel_grad(cx - wt, cx + wt, a)); ctx.fill()
    if fill > 0:
        ctx.save(); shape(); ctx.clip()
        ytop = base - s * clamp(fill, 0, 1.0) * 0.96
        milk_body(ctx, cx - wt, cx + wt, ytop, base, t, a, amp=3, k1=0.04)
        ctx.restore()
    # front lip hides the inside: draw the steel front as a translucent band so the level reads
    ctx.set_source_rgba(*STEELD[:3], a); ctx.set_line_width(5); shape(); ctx.stroke()
    ctx.new_path(); ctx.save(); ctx.translate(cx, base - s); ctx.scale(1, 0.18); ctx.arc(0, 0, wt, 0, 6.283); ctx.restore()
    ctx.set_source_rgba(*STEEL[:3], a); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(cx, base - s, wt * 0.95, math.pi * 1.05, math.pi * 1.95); ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(5); ctx.stroke()


def fat_tube(ctx, cx, cy, s, a=1.0, cream=1.0, t=0.0):
    """a glass test tube of milk; the cream (fat) collects as a band at the top; s = length"""
    if a <= 0: return
    w = 0.16 * s
    def shape():
        ctx.new_path(); ctx.move_to(cx - w / 2, cy - s / 2); ctx.line_to(cx - w / 2, cy + s / 2 - w / 2)
        ctx.arc_negative(cx, cy + s / 2 - w / 2, w / 2, math.pi, 0); ctx.line_to(cx + w / 2, cy - s / 2); ctx.close_path()
    ctx.save(); shape(); ctx.clip()
    milk_body(ctx, cx - w, cx + w, cy - s * 0.38, cy + s / 2 + 2, t, a, amp=1.5, k1=0.2)
    if cream > 0:
        ctx.set_source_rgba(*CREAM[:3], a); ctx.rectangle(cx - w, cy - s * 0.38, 2 * w, s * 0.16 * cream); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], 0.55 * a * cream); ctx.rectangle(cx - w, cy - s * 0.38, 2 * w, s * 0.16 * cream); ctx.fill()
    ctx.restore()
    shape(); ctx.set_source_rgba(0.85, 0.92, 1.0, 0.85 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.set_source_rgba(*STEELD[:3], 0.9 * a); ctx.set_line_width(2)
    for k in range(8):
        yy = cy - s * 0.4 + k * s * 0.07
        ctx.new_path(); ctx.move_to(cx + w / 2 - (12 if k % 2 == 0 else 7), yy); ctx.line_to(cx + w / 2, yy); ctx.stroke()
    ctx.set_source_rgba(*STEEL2[:3], a); rrect(ctx, cx - w * 0.7, cy - s / 2 - 10, w * 1.4, 14, 5); ctx.fill()


# ------------------------------------------------------------------ animals and people
def bovine(ctx, x, base, s, a=1.0, t=0.0, kind="buffalo", face=1, walk=0.0, col=None):
    """side view; x = body centre, s = body length. kind buffalo / desi (humped Indian cow) / cross (spotted crossbred)"""
    if a <= 0: return
    body = col or {"buffalo": BUFF, "desi": DESI, "cross": CROSSW}[kind]
    dark = {"buffalo": hexc("272A33"), "desi": hexc("9C6A40"), "cross": hexc("B9BFCA")}[kind]
    ctx.save(); ctx.translate(x, base); ctx.scale(face * s / 200, s / 200)
    bob = 2 * math.sin(t * 6) * walk
    # legs (far pair darker), walking swing
    for k, (lx, ph, far) in enumerate(((-70, 0.0, 1), (-55, math.pi, 0), (60, math.pi, 1), (75, 0.0, 0))):
        sw = 12 * math.sin(t * 6 + ph) * walk
        ctx.set_source_rgba(*(dark if far else body)[:3], a); ctx.set_line_width(15); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(lx, -70 + bob); ctx.line_to(lx + sw, -6); ctx.stroke()
        ctx.set_source_rgba(*hexc("1C1E26")[:3], a); ctx.new_path(); ctx.arc(lx + sw, -4, 7, 0, 6.283); ctx.fill()
    ctx.translate(0, bob)
    # body
    ctx.new_path(); ctx.move_to(-95, -110); ctx.curve_to(-60, -138, 60, -132, 92, -118)
    if kind == "desi":
        ctx.curve_to(70, -150, 50, -150, 44, -132)
    ctx.curve_to(118, -100, 112, -62, 90, -58); ctx.curve_to(40, -50, -50, -52, -92, -60); ctx.curve_to(-112, -70, -112, -100, -95, -110); ctx.close_path()
    ctx.set_source_rgba(*body[:3], a); ctx.fill()
    if kind == "desi":
        ctx.new_path(); ctx.move_to(60, -130); ctx.curve_to(62, -160, 82, -160, 84, -126); ctx.close_path(); ctx.fill()
    if kind == "cross":
        ctx.set_source_rgba(*PATCH[:3], a)
        for (px, py, r) in ((-50, -100, 22), (10, -110, 16), (-5, -78, 12), (55, -90, 18)):
            ctx.new_path(); ctx.save(); ctx.translate(px, py); ctx.scale(1.4, 1); ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); ctx.fill()
        ctx.set_source_rgba(*hexc("F2B8B8")[:3], a); ctx.new_path(); ctx.arc(20, -54, 13, 0, math.pi); ctx.fill()
    # rim light
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(-90, -114); ctx.curve_to(-60, -136, 60, -130, 88, -118); ctx.stroke()
    # tail
    ctx.set_source_rgba(*dark[:3], a); ctx.set_line_width(5); ctx.new_path(); ctx.move_to(-100, -100)
    sw = 6 * math.sin(t * 2.3)
    ctx.curve_to(-118, -80, -112 + sw, -50, -114 + sw, -36); ctx.stroke(); ctx.new_path(); ctx.arc(-114 + sw, -32, 6, 0, 6.283); ctx.fill()
    # head and neck
    hx, hy = 128, -86 + (6 if kind == "buffalo" else -6)
    ctx.set_source_rgba(*body[:3], a); ctx.new_path(); ctx.move_to(86, -120); ctx.curve_to(110, -120, hx, hy - 24, hx + 6, hy - 10)
    ctx.line_to(hx + 26, hy + 18); ctx.curve_to(hx + 28, hy + 30, hx + 14, hy + 34, hx + 6, hy + 26); ctx.curve_to(100, -60, 92, -62, 86, -70); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(body, INK, 0.35)[:3], a); ctx.new_path(); ctx.arc(hx + 18, hy + 22, 9, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.arc(hx + 2, hy - 6, 3.5, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*dark[:3], a); ctx.new_path(); ctx.save(); ctx.translate(hx - 12, hy - 12); ctx.rotate(-0.5); ctx.scale(1.8, 0.8); ctx.arc(0, 0, 8, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*HORN[:3], a); ctx.set_line_width(7)
    ctx.new_path()
    if kind == "buffalo":
        ctx.move_to(hx - 4, hy - 18); ctx.curve_to(hx - 30, hy - 34, hx - 40, hy - 12, hx - 22, hy - 2)
    else:
        ctx.move_to(hx - 2, hy - 18); ctx.curve_to(hx - 6, hy - 34, hx + 4, hy - 44, hx + 10, hy - 40)
    ctx.stroke()
    ctx.restore()


def farmer(ctx, x, base, s, a=1.0, t=0.0, walk=0.0, can=True, col=WHITE, face=1, cap=None, female=False):
    """a villager (pictogram) with a white turban; holding a small steel can if can; s ~ figure scale (height ~2.1 s)"""
    if a <= 0: return
    from obj7 import figure
    bob = abs(math.sin(t * 6)) * 4 * walk
    figure(ctx, x, base, s, col, a, female=female, bob=bob)
    hy = base - bob - 1.82 * s
    if cap == "trader":
        ctx.set_source_rgba(*hexc("2E3A55")[:3], a); ctx.new_path(); rrect(ctx, x - 0.24 * s, hy - 0.34 * s, 0.48 * s, 0.18 * s, 0.05 * s); ctx.fill()
    elif not female:
        ctx.set_source_rgba(*hexc("FFFFFF")[:3], a); ctx.new_path(); ctx.save(); ctx.translate(x, hy - 0.16 * s); ctx.scale(1.25, 0.7); ctx.arc(0, 0, 0.24 * s, 0, 6.283); ctx.restore(); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(0.05 * s); ctx.new_path(); ctx.move_to(x - 0.28 * s, hy - 0.12 * s); ctx.line_to(x + 0.28 * s, hy - 0.2 * s); ctx.stroke()
    if can:
        milk_can(ctx, x + face * 0.62 * s, base - bob - 0.18 * s, 0.75 * s, a, tip=0.05 * math.sin(t * 6) * walk)


def hut(ctx, cx, base, s, a=1.0, lit=0.0, wall=MUD, roof=THATCH):
    if a <= 0: return
    w, h = 1.6 * s, 0.9 * s
    ctx.set_source_rgba(*wall[:3], a); ctx.new_path(); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*roof[:3], a); ctx.new_path(); ctx.move_to(cx - w * 0.66, base - h + 0.05 * s); ctx.line_to(cx, base - h - 0.62 * s); ctx.line_to(cx + w * 0.66, base - h + 0.05 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.set_line_width(2)
    for k in range(-3, 4):
        ctx.new_path(); ctx.move_to(cx + k * 0.12 * s, base - h - 0.52 * s + abs(k) * 0.08 * s); ctx.line_to(cx + k * 0.24 * s, base - h + 0.04 * s); ctx.stroke()
    ctx.set_source_rgba(*MUD2[:3], a); ctx.new_path(); rrect(ctx, cx - 0.17 * s, base - 0.58 * s, 0.34 * s, 0.58 * s, 4); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("3A4A66"), AMBER2, lit)[:3], a); ctx.new_path(); ctx.rectangle(cx + 0.36 * s, base - 0.62 * s, 0.24 * s, 0.22 * s); ctx.fill()
    if lit > 0: glow(ctx, cx + 0.48 * s, base - 0.5 * s, 0.6 * s, AMBER, 0.3 * lit * a)


def tree(ctx, x, base, s, a=1.0, t=0.0, col=LEAFC):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("5B4030")[:3], a); ctx.new_path(); ctx.rectangle(x - 0.07 * s, base - 0.7 * s, 0.14 * s, 0.7 * s); ctx.fill()
    sw = 0.02 * s * math.sin(t * 1.2 + x)
    for (dx, dy, r, k) in ((0, -1.0, 0.42, 0.0), (-0.3, -0.8, 0.3, 0.15), (0.3, -0.82, 0.32, 0.1), (0, -1.3, 0.3, 0.05)):
        ctx.set_source_rgba(*mixc(col, hexc("2D6B44"), k * 3)[:3], a); ctx.new_path(); ctx.arc(x + dx * s + sw, base + dy * s, r * s, 0, 6.283); ctx.fill()


def dawn_sky(ctx, a=1.0, sun=1.0, hz=700):
    """screen-space dawn: navy above, warm amber haze at the horizon, a rising sun"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, hz)
    g.add_color_stop_rgba(0, *NAVY0[:3], a); g.add_color_stop_rgba(0.55, *hexc("23305A")[:3], a)
    g.add_color_stop_rgba(0.85, *mixc(hexc("5A4A6A"), hexc("C9785A"), sun)[:3], a); g.add_color_stop_rgba(1, *mixc(hexc("6A5A70"), hexc("F2B06A"), sun)[:3], a)
    ctx.set_source(g); ctx.rectangle(-50, -50, W + 100, hz + 50); ctx.fill()
    sy = hz - 60 * sun
    glow(ctx, 1450, sy, 380, AMBER, 0.35 * sun * a)
    ctx.set_source_rgba(*AMBER2[:3], a * sun); ctx.new_path(); ctx.arc(1450, sy, 70, 0, 6.283); ctx.fill()


def hills(ctx, x0, x1, hz, a=1.0, col=hexc("2C3554"), amp=60, seed=1):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.move_to(x0, hz + 40)
    for x in np.linspace(x0, x1, 60):
        ctx.line_to(x, hz - amp * (0.5 + 0.5 * math.sin(x * 0.004 + seed)) * (0.6 + 0.4 * math.sin(x * 0.011 + seed * 2)))
    ctx.line_to(x1, hz + 40); ctx.close_path(); ctx.fill()


def mist(ctx, x0, x1, y, a=1.0, t=0.0):
    if a <= 0: return
    for k in range(5):
        xx = x0 + ((k * 571 + t * 18) % (x1 - x0))
        g = cairo.RadialGradient(xx, y, 0, xx, y, 420)
        g.add_color_stop_rgba(0, 1, 0.95, 0.9, 0.08 * a); g.add_color_stop_rgba(1, 1, 0.95, 0.9, 0)
        ctx.set_source(g); ctx.save(); ctx.translate(xx, y); ctx.scale(1, 0.25); ctx.translate(-xx, -y); ctx.new_path(); ctx.arc(xx, y, 420, 0, 6.283); ctx.fill(); ctx.restore()


def city(ctx, x0, x1, base, a=1.0, t=0.0, lit=0.6):
    if a <= 0: return
    from obj5 import tower
    rr = random.Random(int(x0))
    x = x0
    while x < x1:
        w = rr.uniform(60, 120); h = rr.uniform(160, 420)
        tower(ctx, x, base, w, h, a, col=mixc(hexc("2A3D63"), hexc("34496F"), rr.random()), lit=lit, t=t, spire=rr.random() < 0.15)
        x += w + rr.uniform(6, 24)


# ------------------------------------------------------------------ the collection centre, the big tank, the tanker
def chill_tank(ctx, cx, base, w, h, fill, a=1.0, t=0.0, cold=1.0, label="CHILLING TANK", lsize=26):
    """a big steel tank on legs with a window that shows the milk level; frost on top when cold"""
    if a <= 0: return
    top = base - h; body_b = base - 0.12 * h
    ctx.set_source_rgba(*STEELD[:3], a); ctx.set_line_width(10)
    for lx in (cx - w * 0.36, cx + w * 0.36):
        ctx.new_path(); ctx.move_to(lx, body_b - 10); ctx.line_to(lx, base); ctx.stroke()
    ctx.new_path(); rrect(ctx, cx - w / 2, top, w, body_b - top, w * 0.12); ctx.set_source(steel_grad(cx - w / 2, cx + w / 2, a)); ctx.fill()
    # window with the level
    wx0, wx1 = cx - w * 0.16, cx + w * 0.16; wy0, wy1 = top + 0.14 * h, body_b - 0.06 * h
    ctx.new_path(); rrect(ctx, wx0, wy0, wx1 - wx0, wy1 - wy0, 12); ctx.set_source_rgba(*hexc("0B1426")[:3], 0.85 * a); ctx.fill()
    if fill > 0:
        ctx.save(); ctx.new_path(); rrect(ctx, wx0, wy0, wx1 - wx0, wy1 - wy0, 12); ctx.clip()
        milk_body(ctx, wx0, wx1, wy1 - (wy1 - wy0) * clamp(fill), wy1, t, a, amp=3, k1=0.06)
        ctx.restore()
    ctx.new_path(); rrect(ctx, wx0, wy0, wx1 - wx0, wy1 - wy0, 12); ctx.set_source_rgba(*STEELD[:3], a); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source_rgba(*STEELD[:3], 0.8 * a); ctx.set_line_width(2)
    for k in range(1, 4):
        yy = wy1 - (wy1 - wy0) * k / 4; ctx.new_path(); ctx.move_to(wx1, yy); ctx.line_to(wx1 + 14, yy); ctx.stroke()
    # hatch on top
    ctx.new_path(); rrect(ctx, cx - w * 0.14, top - 18, w * 0.28, 24, 8); ctx.set_source(steel_grad(cx - w * 0.14, cx + w * 0.14, a)); ctx.fill()
    if cold > 0:
        g = cairo.LinearGradient(0, top, 0, top + h * 0.3)
        g.add_color_stop_rgba(0, *COLD[:3], 0.35 * cold * a); g.add_color_stop_rgba(1, *COLD[:3], 0)
        ctx.new_path(); rrect(ctx, cx - w / 2, top, w, body_b - top, w * 0.12); ctx.set_source(g); ctx.fill()
        snowflake(ctx, cx + w * 0.33, top + 0.24 * h, w * 0.07, cold * a, t)
    if label:
        font(ctx, lsize, "Black"); rtext(ctx, label, cx, body_b + 0.06 * h + lsize, A_(WHITE, a), align="center")


def snowflake(ctx, cx, cy, r, a=1.0, t=0.0, col=COLD):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * 0.3)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, r * 0.14)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(6):
        ctx.save(); ctx.rotate(k * math.pi / 3)
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -r); ctx.move_to(0, -r * 0.55); ctx.line_to(-r * 0.25, -r * 0.8); ctx.move_to(0, -r * 0.55); ctx.line_to(r * 0.25, -r * 0.8); ctx.stroke()
        ctx.restore()
    ctx.restore()


def centre(ctx, cx, base, s, a=1.0, label="COLLECTION CENTRE", lit=0.6):
    """a small village milk collection centre: a white-washed room with a blue band and a sign"""
    if a <= 0: return
    w, h = 2.2 * s, 1.1 * s
    ctx.set_source_rgba(*hexc("E9E4D8")[:3], a); ctx.new_path(); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*hexc("3D6FB5")[:3], a); ctx.new_path(); ctx.rectangle(cx - w / 2, base - 0.22 * s, w, 0.22 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("8E3B2E")[:3], a); ctx.new_path(); ctx.move_to(cx - w * 0.56, base - h); ctx.line_to(cx + w * 0.56, base - h); ctx.line_to(cx + w * 0.5, base - h - 0.18 * s); ctx.line_to(cx - w * 0.5, base - h - 0.18 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("3A4A66")[:3], a); ctx.new_path(); rrect(ctx, cx - 0.5 * s, base - 0.86 * s, 1.0 * s, 0.5 * s, 6); ctx.fill()
    glow(ctx, cx, base - 0.6 * s, 0.7 * s, AMBER, 0.25 * lit * a)
    ctx.set_source_rgba(*AMBER2[:3], 0.7 * lit * a); ctx.new_path(); rrect(ctx, cx - 0.46 * s, base - 0.82 * s, 0.92 * s, 0.42 * s, 4); ctx.fill()
    if label:
        font(ctx, max(12, int(0.17 * s)), "Black"); tw = rw(ctx, label) + 0.3 * s
        ctx.set_source_rgba(*AMBER[:3], a); ctx.new_path(); rrect(ctx, cx - tw / 2, base - h - 0.62 * s, tw, 0.36 * s, 6); ctx.fill()
        rtext(ctx, label, cx, base - h - 0.37 * s, A_(INK, a), align="center")


def milk_tanker(ctx, x, base, s, a=1.0, t=0.0, label="MILK", spin=0.0, face=1, fill=None):
    """a road milk tanker: steel tank on a chassis, cab in front; x = centre, s = length"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.scale(face * s / 600, s / 600)
    bump = 1.5 * math.sin(t * 9) * min(1, abs(spin) * 0.2)
    ctx.translate(0, bump)
    ctx.set_source_rgba(*hexc("1C2233")[:3], a); ctx.new_path(); ctx.rectangle(-290, -70, 560, 22); ctx.fill()
    # tank
    ctx.new_path(); rrect(ctx, -290, -230, 420, 160, 78); ctx.set_source(steel_grad(-290, 130, a)); ctx.fill()
    g = cairo.LinearGradient(0, -230, 0, -70); g.add_color_stop_rgba(0, 1, 1, 1, 0.0); g.add_color_stop_rgba(0.25, 1, 1, 1, 0.45 * a); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.0)
    ctx.new_path(); rrect(ctx, -290, -230, 420, 160, 78); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*STEELD[:3], 0.7 * a); ctx.set_line_width(3)
    for xx in (-170, -40):
        ctx.new_path(); ctx.move_to(xx, -228); ctx.line_to(xx, -72); ctx.stroke()
    ctx.set_source_rgba(*hexc("3D6FB5")[:3], a); ctx.new_path(); ctx.rectangle(-250, -146, 340, 34); ctx.fill()
    if label:
        font(ctx, 40, "Black"); rtext(ctx, label, -80, -115, A_(WHITE, a), align="center")
    ctx.new_path(); rrect(ctx, -130, -246, 60, 18, 6); ctx.set_source_rgba(*STEEL2[:3], a); ctx.fill()
    # cab
    ctx.set_source_rgba(*hexc("E9E4D8")[:3], a); ctx.new_path(); ctx.move_to(150, -70); ctx.line_to(150, -210); ctx.line_to(240, -210); ctx.line_to(285, -140); ctx.line_to(290, -70); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("6FA8DC")[:3], a); ctx.new_path(); ctx.move_to(200, -198); ctx.line_to(236, -198); ctx.line_to(268, -146); ctx.line_to(200, -146); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.new_path(); ctx.rectangle(278, -110, 14, 16); ctx.fill()
    for wx in (-220, -120, 220):
        ctx.set_source_rgba(*hexc("111520")[:3], a); ctx.new_path(); ctx.arc(wx, -34, 36, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*STEEL2[:3], a); ctx.new_path(); ctx.arc(wx, -34, 15, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("111520")[:3], a); ctx.set_line_width(4)
        for k in range(3):
            an = spin + k * 2.09; ctx.new_path(); ctx.move_to(wx, -34); ctx.line_to(wx + 14 * math.cos(an), -34 + 14 * math.sin(an)); ctx.stroke()
    ctx.restore()


def pipe_flow(ctx, pts, a=1.0, t=0.0, flow=1.0, d=22):
    """a steel pipe along pts with milk drops flowing inside"""
    if a <= 0: return
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*STEELD[:3], a); ctx.set_line_width(d + 6); ctx.stroke_preserve()
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(d); ctx.stroke()
    if flow <= 0: return
    segs = []; tot = 0
    for p0, p1 in zip(pts, pts[1:]):
        L_ = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); segs.append((p0, p1, L_)); tot += L_
    n = int(tot / 40)
    for k in range(n):
        u = ((k / n) + t * 0.35) % 1 * tot
        for p0, p1, L_ in segs:
            if u <= L_:
                x = p0[0] + (p1[0] - p0[0]) * u / L_; y = p0[1] + (p1[1] - p0[1]) * u / L_; break
            u -= L_
        ctx.set_source_rgba(*MILK[:3], flow * a); ctx.new_path(); ctx.arc(x, y, d * 0.28, 0, 6.283); ctx.fill()


def dairy_plant(ctx, cx, base, s, a=1.0, t=0.0, lit=0.6):
    """a district dairy: a long shed with three silo tanks"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("D9DEE6")[:3], a); ctx.new_path(); ctx.rectangle(cx - 1.4 * s, base - 0.8 * s, 2.0 * s, 0.8 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("3D6FB5")[:3], a); ctx.new_path(); ctx.rectangle(cx - 1.4 * s, base - 0.86 * s, 2.0 * s, 0.1 * s); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("3A4A66"), AMBER2, lit)[:3], a)
    for k in range(5):
        ctx.new_path(); ctx.rectangle(cx - 1.3 * s + k * 0.38 * s, base - 0.6 * s, 0.24 * s, 0.2 * s); ctx.fill()
    for k in range(3):
        x = cx + 0.75 * s + k * 0.3 * s
        ctx.new_path(); rrect(ctx, x - 0.13 * s, base - 1.5 * s, 0.26 * s, 1.5 * s, 0.13 * s); ctx.set_source(steel_grad(x - 0.13 * s, x + 0.13 * s, a)); ctx.fill()


def federation(ctx, cx, base, s, a=1.0, t=0.0, lit=0.7):
    """the state federation: a taller office with a flag pole"""
    if a <= 0: return
    from obj5 import tower
    tower(ctx, cx - 0.6 * s, base, 1.2 * s, 1.8 * s, a, col=hexc("34496F"), lit=lit, t=t)
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(cx + 0.4 * s, base - 1.8 * s); ctx.line_to(cx + 0.4 * s, base - 2.3 * s); ctx.stroke()
    wv = 0.04 * s * math.sin(t * 4)
    for k, c in enumerate((hexc("FF9933"), WHITE, hexc("138808"))):
        ctx.set_source_rgba(*c[:3], a); ctx.new_path(); ctx.move_to(cx + 0.4 * s, base - 2.3 * s + k * 0.08 * s); ctx.line_to(cx + 0.75 * s, base - 2.3 * s + k * 0.08 * s + wv)
        ctx.line_to(cx + 0.75 * s, base - 2.22 * s + k * 0.08 * s + wv); ctx.line_to(cx + 0.4 * s, base - 2.22 * s + k * 0.08 * s); ctx.close_path(); ctx.fill()


def pouch(ctx, cx, cy, s, a=1.0, rot=0.0, col=hexc("3D6FB5")):
    """a milk pouch"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(-0.4 * s, -0.5 * s); ctx.line_to(0.4 * s, -0.5 * s); ctx.curve_to(0.5 * s, 0, 0.45 * s, 0.4 * s, 0.35 * s, 0.5 * s)
    ctx.line_to(-0.35 * s, 0.5 * s); ctx.curve_to(-0.45 * s, 0.4 * s, -0.5 * s, 0, -0.4 * s, -0.5 * s); ctx.close_path()
    ctx.set_source_rgba(*MILK[:3], a); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.rectangle(-0.42 * s, -0.12 * s, 0.84 * s, 0.3 * s); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.new_path(); ctx.rectangle(-0.42 * s, -0.52 * s, 0.84 * s, 0.06 * s); ctx.fill()
    ctx.restore()


def step_block(ctx, x0, x1, top, bot, a=1.0, col=hexc("22324F")):
    if a <= 0: return
    g = cairo.LinearGradient(0, top, 0, bot); g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.12)[:3], a); g.add_color_stop_rgba(1, *col[:3], a * 0.6)
    ctx.new_path(); rrect(ctx, x0, top, x1 - x0, bot - top, 14); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 0.7 * a); ctx.new_path(); ctx.rectangle(x0 + 10, top, x1 - x0 - 20, 4); ctx.fill()


# ------------------------------------------------------------------ India with cooperative dots
_DOTS = None
def india_dots(n=730, seed=5):
    """random points inside India's outline (lon, lat), sorted by distance from Anand, Gujarat"""
    global _DOTS
    if _DOTS is not None: return _DOTS
    from fx3 import FLAT
    rings = []
    for fid, rr in FLAT:
        if fid == "356": rings = rr
    big = max(rings, key=len)
    poly = np.asarray(big)
    def inside(x, y):
        xs, ys = poly[:, 0], poly[:, 1]; xj, yj = np.roll(xs, 1), np.roll(ys, 1)
        c = ((ys > y) != (yj > y)) & (x < (xj - xs) * (y - ys) / (yj - ys + 1e-12) + xs)
        return np.count_nonzero(c) % 2 == 1
    r = random.Random(seed); out = []
    lon0, lon1, lat0, lat1 = poly[:, 0].min(), poly[:, 0].max(), poly[:, 1].min(), poly[:, 1].max()
    while len(out) < n:
        x, y = r.uniform(lon0, lon1), r.uniform(lat0, lat1)
        if y > 33.0: continue
        if inside(x, y): out.append((x, y, r.random()))
    ax, ay = 72.95, 22.55
    out.sort(key=lambda q: math.hypot(q[0] - ax, q[1] - ay) + 4 * q[2])
    _DOTS = out
    return out


# ------------------------------------------------------------------ transition: milk floods in, then drains away in a whirlpool
def milk_cover(ctx, old, new, p):
    """p 0..0.46: a thick stream of milk pours from a can at the top and the frame fills with milk from the bottom.
    p 0.46..1: a whirlpool opens in the middle of the milk and drains it, showing the new scene from the centre out."""
    cx, cy = W / 2, H / 2
    if p < 0.46:
        ctx.set_source(old); ctx.paint()
        q = clamp(p / 0.46)
        lvl = H + 30 - (H + 140) * eio(q)
        tilt = -1.2 * clamp(q * 4)
        canx = 1180; cany = mix(-260, 30, eo3(clamp(q * 3)))
        st = clamp((q - 0.12) / 0.2)
        if st > 0 and lvl > 0:
            milk_stream(ctx, canx - 150, cany + 60, 960, max(lvl, 0) + 10, 120, 1.0, p * 10, st, bend=0.45)
        milk_body(ctx, -20, W + 20, lvl, H + 40, p * 10, 1.0, amp=14, k1=0.009)
        if 0 < lvl < H:
            droplets(ctx, 960, lvl, p * 6, 1.0, n=12, r=140, seed=9)
        ctx.save(); ctx.translate(canx, cany); ctx.rotate(tilt); milk_can(ctx, 0, 140, 260, 1.0, lid=0); ctx.restore()
        if q > 0.9:
            ctx.set_source_rgba(*MILK[:3], (q - 0.9) / 0.1); ctx.paint()
        return
    ctx.set_source(new); ctx.paint()
    x_ = clamp((p - 0.46) / 0.54)
    q = 1 - (1 - x_) ** 2.2
    r = mix(30, 1250, q); rot = (p - 0.46) * 11
    # the milk that is left: everything outside a swirling hole
    ctx.save(); ctx.new_path(); ctx.rectangle(-20, -20, W + 40, H + 40)
    n = 90
    for k in range(n + 1):
        an = k / n * 6.283
        rr = r * (1 + 0.08 * math.sin(an * 5 + rot * 2)) + (0 if r > 1 else 0)
        x, y = cx + rr * math.cos(an), cy + rr * math.sin(an) * 0.8
        (ctx.move_to if k == 0 else ctx.line_to)(x, y)
    ctx.close_path(); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.clip()
    ctx.set_source_rgba(*MILK[:3], 1); ctx.paint()
    # the milk dips toward the hole: a soft shade around it
    g = cairo.RadialGradient(cx, cy, r * 0.9, cx, cy, r + 320)
    g.add_color_stop_rgba(0, 0.55, 0.50, 0.42, 0.55); g.add_color_stop_rgba(1, 0.55, 0.50, 0.42, 0.0)
    ctx.set_source(g); ctx.paint()
    # swirl streaks in the milk, spiralling in
    for k in range(18):
        rad = r + 30 + k * 60
        a0 = rot * (1.9 - k * 0.06) + k * 0.9
        ctx.set_line_width(6 + 3 * (k % 3 == 0))
        ctx.set_source_rgba(0.72, 0.67, 0.58, 0.7 * (1 - q * 0.5)); ctx.new_path()
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.8)
        for j in range(25):
            u = j / 24.0; an = a0 + 1.8 * u; rr = rad - 40 * u
            (ctx.move_to if j == 0 else ctx.line_to)(rr * math.cos(an), rr * math.sin(an))
        ctx.restore(); ctx.stroke()
    ctx.restore()
    # creamy rim of the hole
    if r > 2:
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.8)
        ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - q)); ctx.set_line_width(10); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.stroke()
        ctx.set_source_rgba(*MILK2[:3], 0.6 * (1 - q)); ctx.set_line_width(26); ctx.new_path(); ctx.arc(0, 0, r + 20, 0, 6.283); ctx.stroke()
        ctx.restore()
