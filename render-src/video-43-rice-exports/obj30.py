"""objects for video 30 (urea): an iceberg with a urea sack on its tip, the sea, a soil bed under the sea,
urea sacks (neem and sulphur coated), a growing plant, N P K bags, an LNG gas sphere, coated granules,
a mason's heaps with a shovel, a soil cross-section, a three-way balance triangle, and the ice transition
(frost spreads over the old scene, it cracks, and the shards fall away to show the next scene)"""
import math, random, cairo
from common import *
from fx import rtext

ICE = hexc("DDEFFB"); ICE2 = hexc("A9CFEA"); ICE3 = hexc("6E9CC4"); ICED = hexc("3F6E99")
SEA = hexc("0E3358"); SEA2 = hexc("072241"); SEAL = hexc("1C5486")
SOIL = hexc("6B4A2E"); SOIL2 = hexc("8A6440"); SOILG = hexc("5E5A55")
LEAF = hexc("4FB062"); LEAF2 = hexc("8EDB7C"); LEAFY = hexc("C8C25A")
NEEM = hexc("3E9B4F"); SULPH = hexc("E8C547")
UREA = hexc("F2F5F9"); UREA2 = hexc("C9D2DE")
NCOL = hexc("7FB8F0"); PCOL = hexc("F5A524"); KCOL = hexc("E8766A")


def _sc(ctx, s):
    s = s if abs(s) > 1e-3 else 1e-3
    ctx.scale(s, s)


# ------------------------------------------------------------------ sea
def sea(ctx, wl, t, a=1.0, rays=1.0):
    """water from the line wl down, with a moving surface, light rays and floating specks"""
    if a <= 0: return
    g = cairo.LinearGradient(0, wl, 0, wl + 900)
    g.add_color_stop_rgba(0, *SEAL[:3], 0.95 * a); g.add_color_stop_rgba(0.35, *SEA[:3], 0.97 * a); g.add_color_stop_rgba(1, *SEA2[:3], a)
    ctx.set_source(g)
    ctx.move_to(-400, H + 400); ctx.line_to(-400, wl)
    for x in range(-400, W + 420, 20):
        ctx.line_to(x, wl + 6 * math.sin(x * 0.013 + t * 1.4) + 3 * math.sin(x * 0.037 - t * 2.0))
    ctx.line_to(W + 400, H + 400); ctx.close_path(); ctx.fill()
    # surface line
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(3); ctx.new_path()
    for i, x in enumerate(range(-400, W + 420, 20)):
        y = wl + 6 * math.sin(x * 0.013 + t * 1.4) + 3 * math.sin(x * 0.037 - t * 2.0)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.stroke()
    if rays > 0:
        for k in range(6):
            x0 = 200 + k * 300 + 40 * math.sin(t * 0.4 + k)
            gr = cairo.LinearGradient(0, wl, 0, wl + 600)
            gr.add_color_stop_rgba(0, 0.7, 0.9, 1, 0.07 * a * rays); gr.add_color_stop_rgba(1, 0.7, 0.9, 1, 0)
            ctx.set_source(gr); ctx.move_to(x0, wl); ctx.line_to(x0 + 70, wl); ctx.line_to(x0 + 220, wl + 600); ctx.line_to(x0 + 60, wl + 600); ctx.close_path(); ctx.fill()
    rnd = random.Random(30)
    for k in range(40):
        x = (rnd.random() * (W + 200) + t * 8 * (0.5 + rnd.random())) % (W + 200) - 100
        y = wl + 60 + rnd.random() * 700 + 10 * math.sin(t + k)
        ctx.set_source_rgba(1, 1, 1, 0.12 * a * rnd.random()); ctx.new_path(); ctx.arc(x, y, 1.5 + rnd.random() * 2, 0, 6.283); ctx.fill()


def sky(ctx, wl, a=1.0):
    if a <= 0: return
    g = cairo.LinearGradient(0, -300, 0, wl)
    g.add_color_stop_rgba(0, *hexc("0A1428")[:3], a); g.add_color_stop_rgba(1, *hexc("1D3557")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, wl + 410); ctx.fill()


# ------------------------------------------------------------------ iceberg
_TIP = [(-0.30, 0), (-0.22, -0.32), (-0.08, -0.46), (0.02, -0.40), (0.12, -0.55), (0.24, -0.30), (0.33, 0)]
_BODY = [(-0.33, 0), (-0.62, 0.35), (-0.78, 0.80), (-0.66, 1.25), (-0.40, 1.55), (-0.05, 1.70), (0.32, 1.58),
         (0.62, 1.28), (0.80, 0.82), (0.64, 0.38), (0.33, 0)]


def _poly(ctx, cx, wl, s, pts):
    ctx.new_path()
    for i, (x, y) in enumerate(pts):
        (ctx.move_to if i == 0 else ctx.line_to)(cx + x * s, wl + y * s)
    ctx.close_path()


def iceberg_tip(ctx, cx, wl, s, a=1.0):
    """the part above the water; s = scale (s 400 => tip about 180 px tall)"""
    if a <= 0: return
    _poly(ctx, cx, wl, s, _TIP)
    g = cairo.LinearGradient(cx - 0.3 * s, wl - 0.5 * s, cx + 0.3 * s, wl)
    g.add_color_stop_rgba(0, *ICE[:3], a); g.add_color_stop_rgba(1, *ICE2[:3], a)
    ctx.set_source(g); ctx.fill()
    # facets
    ctx.set_source_rgba(*ICE3[:3], 0.45 * a)
    ctx.move_to(cx + 0.02 * s, wl - 0.40 * s); ctx.line_to(cx + 0.12 * s, wl - 0.55 * s); ctx.line_to(cx + 0.24 * s, wl - 0.30 * s); ctx.line_to(cx + 0.33 * s, wl); ctx.line_to(cx + 0.06 * s, wl); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.55 * a)
    ctx.move_to(cx - 0.22 * s, wl - 0.32 * s); ctx.line_to(cx - 0.08 * s, wl - 0.46 * s); ctx.line_to(cx - 0.12 * s, wl - 0.2 * s); ctx.close_path(); ctx.fill()


def iceberg_body(ctx, cx, wl, s, a=1.0, t=0.0):
    """the huge part under the water"""
    if a <= 0: return
    _poly(ctx, cx, wl, s, _BODY)
    g = cairo.LinearGradient(0, wl, 0, wl + 1.7 * s)
    g.add_color_stop_rgba(0, *ICE2[:3], 0.92 * a); g.add_color_stop_rgba(0.6, *ICE3[:3], 0.9 * a); g.add_color_stop_rgba(1, *ICED[:3], 0.9 * a)
    ctx.set_source(g); ctx.fill()
    # facets and caustic lines
    ctx.set_source_rgba(*ICED[:3], 0.35 * a)
    ctx.move_to(cx + 0.05 * s, wl); ctx.line_to(cx + 0.33 * s, wl); ctx.line_to(cx + 0.64 * s, wl + 0.38 * s); ctx.line_to(cx + 0.80 * s, wl + 0.82 * s)
    ctx.line_to(cx + 0.62 * s, wl + 1.28 * s); ctx.line_to(cx + 0.32 * s, wl + 1.58 * s); ctx.line_to(cx + 0.15 * s, wl + 0.9 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.set_line_width(2)
    for k in range(5):
        y0 = wl + (0.2 + 0.28 * k) * s
        ctx.new_path(); ctx.move_to(cx - 0.55 * s, y0)
        for j in range(1, 12):
            ctx.line_to(cx - 0.55 * s + j * 0.1 * s, y0 + 6 * math.sin(j * 1.3 + t * 1.5 + k))
        ctx.stroke()


def iceberg(ctx, cx, wl, s, a=1.0, under=1.0, t=0.0):
    iceberg_body(ctx, cx, wl, s, a * under, t)
    iceberg_tip(ctx, cx, wl, s, a)


# ------------------------------------------------------------------ soil
def soil_bed(ctx, y, a=1.0, health=1.0, t=0.0, x0=-400, x1=None):
    """a band of soil from y down; health 1 = rich brown with sprouts, 0 = grey and cracked"""
    if a <= 0: return
    x1 = W + 400 if x1 is None else x1
    col = mixc(SOILG, SOIL, health)
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(x0, H + 400); ctx.line_to(x0, y)
    for x in range(int(x0), int(x1) + 20, 40): ctx.line_to(x, y + 10 * math.sin(x * 0.01))
    ctx.line_to(x1, H + 400); ctx.close_path(); ctx.fill()
    rnd = random.Random(7)
    ctx.set_source_rgba(*mixc(col, WHITE, 0.15)[:3], 0.5 * a)
    for k in range(70):
        x = x0 + rnd.random() * (x1 - x0); yy = y + 25 + rnd.random() * 260
        ctx.new_path(); ctx.arc(x, yy, 2 + rnd.random() * 4, 0, 6.283); ctx.fill()
    if health < 0.7:
        ca = (0.7 - health) / 0.7
        ctx.set_source_rgba(0.1, 0.08, 0.07, 0.7 * a * ca); ctx.set_line_width(3)
        rnd = random.Random(11)
        for k in range(14):
            x = x0 + 100 + rnd.random() * (x1 - x0 - 200); yy = y + 10
            ctx.new_path(); ctx.move_to(x, yy)
            for j in range(4):
                x += rnd.uniform(-30, 30); yy += 30 * ca; ctx.line_to(x, yy)
            ctx.stroke()
    if health > 0.3:
        for k in range(10):
            x = x0 + 120 + k * (x1 - x0 - 240) / 9
            h = 22 * health
            ctx.set_source_rgba(*LEAF[:3], a * health); ctx.set_line_width(3); ctx.new_path()
            ctx.move_to(x, y + 4); ctx.line_to(x, y - h); ctx.stroke()
            ctx.save(); ctx.translate(x, y - h); ctx.rotate(-0.6 + 0.1 * math.sin(t + k)); ctx.scale(1, 0.5)
            ctx.new_path(); ctx.arc(-8, 0, 8, 0, 6.283); ctx.restore(); ctx.fill()


def soil_section(ctx, x, y, w, h, a=1.0, health=1.0, t=0.0, worms=True):
    """a cross-section of a field: soil with roots and worms; unhealthy soil is grey with cracks"""
    if a <= 0: return
    ctx.save(); rrect(ctx, x, y, w, h, 18); ctx.clip()
    soil_bed(ctx, y + 30, a, health, t, x - 20, x + w + 20)
    if worms and health > 0.4:
        for k in range(3):
            wx = x + 80 + k * (w - 160) / 2 + 20 * math.sin(t * 0.8 + k); wy = y + 140 + 50 * (k % 2)
            ctx.set_source_rgba(*hexc("D98C8C")[:3], a * (health - 0.4) / 0.6); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_path(); ctx.move_to(wx - 30, wy)
            for j in range(1, 7): ctx.line_to(wx - 30 + j * 10, wy + 7 * math.sin(j * 1.2 + t * 3))
            ctx.stroke()
    ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.set_line_width(2); rrect(ctx, x, y, w, h, 18); ctx.stroke()


# ------------------------------------------------------------------ sacks and plant food
def urea_sack(ctx, cx, base, s, a=1.0, kg="45 KG", coat="neem", tilt=0.0, squash=0.0):
    """a woven white urea sack; s = height. coat: neem (green band) or sulphur (yellow band)"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base); ctx.rotate(tilt); ctx.scale(1 + 0.12 * squash, 1 - 0.12 * squash)
    w = s * 0.7
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.save(); ctx.scale(1, 0.18); ctx.new_path(); ctx.arc(0, 0, w * 0.6, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.new_path()
    ctx.move_to(-w * 0.5, 0); ctx.curve_to(-w * 0.6, -s * 0.5, -w * 0.52, -s * 0.85, -w * 0.42, -s)
    ctx.line_to(w * 0.42, -s); ctx.curve_to(w * 0.52, -s * 0.85, w * 0.6, -s * 0.5, w * 0.5, 0); ctx.close_path()
    g = cairo.LinearGradient(-w / 2, 0, w / 2, 0)
    g.add_color_stop_rgba(0, *UREA2[:3], a); g.add_color_stop_rgba(0.4, *UREA[:3], a); g.add_color_stop_rgba(1, *UREA2[:3], a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.set_source_rgba(0.5, 0.55, 0.62, 0.18 * a); ctx.set_line_width(1.5)
    for k in range(-12, 13):
        ctx.move_to(k * s * 0.05, 0); ctx.line_to(k * s * 0.05 + s * 0.02, -s); ctx.stroke()
    bc = NEEM if coat == "neem" else SULPH
    ctx.set_source_rgba(*bc[:3], a); ctx.rectangle(-w, -s * 0.78, 2 * w, s * 0.12); ctx.fill()
    ctx.rectangle(-w, -s * 0.2, 2 * w, s * 0.06); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*mixc(UREA2, INK, 0.2)[:3], a); ctx.new_path(); rrect(ctx, -w * 0.44, -s - 8, w * 0.88, 14, 4); ctx.fill()
    font(ctx, s * 0.2, "Black"); text(ctx, "UREA", 0, -s * 0.36, A_(hexc("24324A"), a), align="center")
    font(ctx, s * 0.1, "Black"); text(ctx, kg, 0, -s * 0.66 + s * 0.03, A_(WHITE, a), align="center")
    # small leaf or drop mark
    if coat == "neem":
        neem_leaf(ctx, w * 0.3, -s * 0.5, s * 0.13, -0.6, a)
    else:
        ctx.set_source_rgba(*SULPH[:3], a); ctx.new_path(); ctx.arc(w * 0.3, -s * 0.5, s * 0.045, 0, 6.283); ctx.fill()
    ctx.restore()


def neem_leaf(ctx, x, y, s, ang=0.0, a=1.0, col=NEEM):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.set_source_rgba(*col[:3], a); ctx.new_path()
    ctx.move_to(-s / 2, 0); ctx.curve_to(-s / 4, -s * 0.28, s / 4, -s * 0.28, s / 2, 0); ctx.curve_to(s / 4, s * 0.28, -s / 4, s * 0.28, -s / 2, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(max(1, s * 0.04)); ctx.move_to(-s / 2, 0); ctx.line_to(s / 2, 0); ctx.stroke()
    ctx.restore()


def nutrient_bag(ctx, cx, base, s, letter, col, a=1.0, name=None):
    """a small sack printed with one big letter (N, P or K)"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base)
    w = s * 0.72
    ctx.new_path(); ctx.move_to(-w * 0.5, 0); ctx.curve_to(-w * 0.62, -s * 0.5, -w * 0.5, -s * 0.85, -w * 0.38, -s)
    ctx.line_to(w * 0.38, -s); ctx.curve_to(w * 0.5, -s * 0.85, w * 0.62, -s * 0.5, w * 0.5, 0); ctx.close_path()
    ctx.set_source_rgba(*col[:3], a); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); ctx.rectangle(-w * 0.4, -s - 8, w * 0.8, 12); ctx.fill()
    font(ctx, s * 0.45, "Black"); text(ctx, letter, 0, -s * 0.3, A_(INK, a), align="center")
    if name:
        font(ctx, 24, "Black"); text(ctx, name, 0, 44, A_(col, a), align="center", spacing=2)
    ctx.restore()


def plant(ctx, x, base, s, a=1.0, green=1.0, t=0.0, leaves=6):
    """a young crop plant; green 0 = pale yellow, 1 = deep green; s = height"""
    if a <= 0 or s <= 2: return
    col = mixc(LEAFY, LEAF, green); col2 = mixc(LEAFY, LEAF2, green)
    sw = 0.04 * math.sin(t * 1.3 + x * 0.01)
    ctx.save(); ctx.translate(x, base); ctx.rotate(sw)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, s * 0.035)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(s * 0.04, -s * 0.4, -s * 0.04, -s * 0.7, 0, -s); ctx.stroke()
    for k in range(leaves):
        f = (k + 1) / (leaves + 1); side = -1 if k % 2 else 1
        ln = s * (0.42 - 0.22 * f)
        ctx.save(); ctx.translate(0, -s * f); ctx.rotate(side * (0.9 - 0.3 * f))
        ctx.set_source_rgba(*(col if k % 2 else col2)[:3], a); ctx.new_path()
        ctx.move_to(0, 0); ctx.curve_to(side * ln * 0.3, -ln * 0.25, side * ln * 0.75, -ln * 0.2, side * ln, 0)
        ctx.curve_to(side * ln * 0.75, ln * 0.12, side * ln * 0.3, ln * 0.1, 0, 0); ctx.close_path(); ctx.fill()
        ctx.restore()
    ctx.restore()


def roots(ctx, x, base, s, a=1.0, col=hexc("D9C4A0")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], 0.7 * a); ctx.set_line_width(2)
    for k in range(7):
        ang = -1.2 + k * 0.4
        ctx.new_path(); ctx.move_to(x, base)
        ctx.curve_to(x + math.sin(ang) * s * 0.2, base + s * 0.2, x + math.sin(ang) * s * 0.4, base + s * 0.35, x + math.sin(ang) * s * 0.5, base + s * (0.4 + 0.1 * (k % 2)))
        ctx.stroke()


def granule(ctx, x, y, r, a=1.0, coat=None, coat_a=1.0):
    """a urea prill: a white bead, with a green (neem) or yellow (sulphur) shell"""
    if a <= 0: return
    if coat is not None and coat_a > 0:
        ctx.set_source_rgba(*coat[:3], a * coat_a); ctx.new_path(); ctx.arc(x, y, r * 1.35, 0, 6.283); ctx.fill()
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, *UREA2[:3], a)
    ctx.set_source(g); ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); ctx.fill()


def gas_sphere(ctx, cx, base, s, a=1.0, label="NATURAL GAS"):
    """a spherical gas tank on legs; s = height"""
    if a <= 0: return
    r = s * 0.38; cy = base - s * 0.55
    ctx.set_source_rgba(*hexc("596379")[:3], a); ctx.set_line_width(s * 0.04)
    for k in (-1, -0.35, 0.35, 1):
        ctx.new_path(); ctx.move_to(cx + k * r * 0.8, cy + r * 0.4); ctx.line_to(cx + k * r * 0.95, base); ctx.stroke()
    g = cairo.RadialGradient(cx - r * 0.35, cy - r * 0.35, r * 0.1, cx, cy, r)
    g.add_color_stop_rgba(0, *hexc("E8EEF6")[:3], a); g.add_color_stop_rgba(1, *hexc("9AA6B7")[:3], a)
    ctx.set_source(g); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("5AA9FF")[:3], a); ctx.rectangle(cx - r, cy - r * 0.08, 2 * r, r * 0.16); ctx.fill()
    if label:
        font(ctx, 22, "Black"); text(ctx, label, cx, base + 34, A_(hexc("9DC8FF"), a), align="center", spacing=2)


# ------------------------------------------------------------------ mason's heaps
def heap(ctx, cx, base, w, h, col, a=1.0, seed=1):
    """a conical pile of material with speckles"""
    if a <= 0 or h <= 1: return
    ctx.new_path(); ctx.move_to(cx - w / 2, base)
    ctx.curve_to(cx - w * 0.3, base - h * 0.55, cx - w * 0.12, base - h, cx, base - h)
    ctx.curve_to(cx + w * 0.12, base - h, cx + w * 0.3, base - h * 0.55, cx + w / 2, base); ctx.close_path()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.15)[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.35)[:3], a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    rnd = random.Random(seed)
    for k in range(int(w * h / 900)):
        x = cx - w / 2 + rnd.random() * w; y = base - rnd.random() * h
        ctx.set_source_rgba(*mixc(col, WHITE if rnd.random() > 0.5 else INK, 0.4)[:3], 0.6 * a)
        ctx.new_path(); ctx.arc(x, y, 1.5 + rnd.random() * 3, 0, 6.283); ctx.fill()
    ctx.restore()


def shovel(ctx, x, y, ang, s, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.set_source_rgba(*hexc("B98A55")[:3], a); ctx.rectangle(-4, -s, 8, s); ctx.fill()
    ctx.set_source_rgba(*hexc("9AA6B7")[:3], a); ctx.new_path()
    ctx.move_to(-s * 0.16, 0); ctx.line_to(s * 0.16, 0); ctx.line_to(s * 0.12, s * 0.3); ctx.line_to(0, s * 0.38); ctx.line_to(-s * 0.12, s * 0.3); ctx.close_path(); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ three-way balance
def tri_balance(ctx, cx, cy, r, labels, cols, dot, a=1.0, t=0.0):
    """a triangle whose corners are three goals; a dot shows where a policy sits (dot = barycentric weights)"""
    if a <= 0: return
    pts = [(cx + r * math.cos(-math.pi / 2 + k * 2 * math.pi / 3), cy + r * math.sin(-math.pi / 2 + k * 2 * math.pi / 3)) for k in range(3)]
    ctx.new_path(); ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2]); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.05 * a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.set_line_width(3); ctx.stroke()
    for (px, py), lab, col in zip(pts, labels, cols):
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(px, py, 16, 0, 6.283); ctx.fill()
        font(ctx, 26, "Black")
        ly = py - 34 if py < cy else py + 52
        text(ctx, lab, px, ly, A_(col, a), align="center", spacing=2)
    s_ = sum(dot) or 1
    dx = sum(p[0] * w for p, w in zip(pts, dot)) / s_; dy = sum(p[1] * w for p, w in zip(pts, dot)) / s_
    glow(ctx, dx, dy, 60, AMBER, 0.35 * a)
    ctx.set_source_rgba(*AMBER[:3], a); ctx.new_path(); ctx.arc(dx, dy, 18 + 2 * math.sin(t * 4), 0, 6.283); ctx.fill()


# ------------------------------------------------------------------ ice transition
_rng = random.Random(3030)
_SECT = 13
_ANG = [(-math.pi + k * 2 * math.pi / _SECT + _rng.uniform(-0.12, 0.12)) for k in range(_SECT)]
_RAD = [0, 240, 560, 1500]
_SHARDS = []
for j in range(3):
    for k in range(_SECT):
        a0 = _ANG[k]; a1 = _ANG[(k + 1) % _SECT] + (2 * math.pi if k == _SECT - 1 else 0)
        r0, r1 = _RAD[j], _RAD[j + 1]
        jit = [_rng.uniform(-30, 30) for _ in range(4)]
        _SHARDS.append((j, a0, a1, r0, r1, jit, _rng.random(), _rng.uniform(-1, 1)))


def _shard_path(ctx, cx, cy, sh):
    j, a0, a1, r0, r1, jit, _, _ = sh
    am = (a0 + a1) / 2
    ctx.new_path()
    if r0 == 0:
        ctx.move_to(cx, cy)
    else:
        ctx.move_to(cx + (r0 + jit[0]) * math.cos(a0), cy + (r0 + jit[0]) * math.sin(a0))
        ctx.line_to(cx + (r0 + jit[1]) * math.cos(am), cy + (r0 + jit[1]) * math.sin(am))
    if r0 != 0:
        ctx.line_to(cx + (r0 + jit[2]) * math.cos(a1), cy + (r0 + jit[2]) * math.sin(a1))
    ctx.line_to(cx + (r1 + jit[3]) * math.cos(a1), cy + (r1 + jit[3]) * math.sin(a1))
    ctx.line_to(cx + (r1 + jit[2]) * math.cos(am), cy + (r1 + jit[2]) * math.sin(am))
    ctx.line_to(cx + (r1 + jit[0]) * math.cos(a0), cy + (r1 + jit[0]) * math.sin(a0))
    ctx.close_path()


def _frost(ctx, f):
    if f <= 0: return
    g = cairo.RadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 1100)
    g.add_color_stop_rgba(0, *ICE[:3], 0.18 * f); g.add_color_stop_rgba(1, *ICE[:3], 0.7 * f)
    ctx.set_source(g); ctx.paint()


def ice_cover(ctx, old, new, p):
    """frost spreads over the old scene, cracks run out from the centre, and the shards fall away to show the new one"""
    cx, cy = W / 2, H / 2
    if p < 0.38:
        ctx.set_source(old); ctx.paint()
        f = clamp(p / 0.3)
        _frost(ctx, f)
        cr = clamp((p - 0.12) / 0.26)
        if cr > 0:
            ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(3)
            for sh in _SHARDS:
                j, a0, a1, r0, r1, jit, rnd, _ = sh
                if j == 0:
                    rr = min(1500, cr * 1500)
                    ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + rr * math.cos(a0), cy + rr * math.sin(a0)); ctx.stroke()
                elif cr * 1500 > r0:
                    am = (a0 + a1) / 2
                    ctx.new_path(); ctx.move_to(cx + (r0 + jit[0]) * math.cos(a0), cy + (r0 + jit[0]) * math.sin(a0))
                    ctx.line_to(cx + (r0 + jit[1]) * math.cos(am), cy + (r0 + jit[1]) * math.sin(am))
                    ctx.line_to(cx + (r0 + jit[2]) * math.cos(a1), cy + (r0 + jit[2]) * math.sin(a1)); ctx.stroke()
            glow(ctx, cx, cy, 160, ICE, 0.5 * cr)
        return
    ctx.set_source(new); ctx.paint()
    for sh in sorted(_SHARDS, key=lambda s: -s[0]):
        j, a0, a1, r0, r1, jit, rnd, spin = sh
        q = clamp((p - 0.38 - 0.06 * (2 - j) - 0.1 * rnd) / 0.42)
        if q >= 1: continue
        am = (a0 + a1) / 2; rm = (r0 + min(r1, 1100)) / 2
        mx, my = cx + rm * math.cos(am), cy + rm * math.sin(am)
        ctx.save()
        ctx.translate(mx + math.cos(am) * 120 * q, my + q * q * 1300 + math.sin(am) * 60 * q)
        ctx.rotate(spin * 0.9 * q)
        ctx.translate(-mx, -my)
        _shard_path(ctx, cx, cy, sh)
        ctx.save(); ctx.clip_preserve(); ctx.set_source(old); ctx.paint_with_alpha(1 - 0.3 * q); _frost(ctx, 1.0 * (1 - 0.3 * q)); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - q)); ctx.set_line_width(2.5); ctx.stroke()
        ctx.restore()
