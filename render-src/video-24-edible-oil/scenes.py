import math, cairo
from common import *
from fx import *
from fx3 import *
from objects import *
from icons import icon
from timeline import L, LE, wt, LINES, DUR

def SC(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

EV = []          # (time, kind, gain) sound events
SHAKE = []       # (time, strength)
def ev(t, kind, g=1.0): EV.append((t, kind, g))
def boom_at(t, s=1.0, g=1.0): ev(t, "impact", g); SHAKE.append((t, s))
def src_tag(ctx, s, a):
    if a <= 0: return
    font(ctx, 21, "Medium"); text(ctx, s, W - 80, 66, A_(MUTED, 0.9 * a), align="right")

def example_tag(ctx, a, x=W - 80, y=66):
    if a <= 0: return
    font(ctx, 20, "Bold"); w = text_w(ctx, "EXAMPLE", 3) + 36
    ctx.set_source_rgba(*AMBER[:3], 0.16 * a); rrect(ctx, x - w, y - 30, w, 42, 21); ctx.fill()
    text(ctx, "EXAMPLE", x - w + 18, y - 1, A_(AMBER2, a), spacing=3)

def chip(ctx, s, x, y, a, col=AMBER, size=26, fill=0.16, align="center", tcol=None):
    if a <= 0: return 0
    font(ctx, size, "Bold"); w = rw(ctx, s) + size * 1.4; h = size * 1.75
    if align == "center": x -= w / 2
    ctx.set_source_rgba(*col[:3], fill * a); rrect(ctx, x, y - h / 2, w, h, h / 2); ctx.fill()
    ctx.set_source_rgba(*col[:3], 0.5 * a); ctx.set_line_width(1.5); rrect(ctx, x, y - h / 2, w, h, h / 2); ctx.stroke()
    rtext(ctx, s, x + size * 0.7, y + size * 0.36, A_(tcol or AMBER2, a))
    return w

def doc_card(ctx, x, y, p, title, sub, lines=6, a=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y + (1 - p) * 120); ctx.rotate(0.03 * (1 - p))
    panel(ctx, 0, 0, 520, 640, p * a, r=16)
    ctx.set_source_rgba(1, 1, 1, 0.92 * p * a); rrect(ctx, 24, 24, 472, 592, 10); ctx.fill()
    font(ctx, 20, "Bold"); text(ctx, "REPORT", 56, 76, A_(hexc("5C6B86"), p * a), spacing=4)
    font(ctx, 30, "ExtraBold")
    yy = 120
    for ln in title: text(ctx, ln, 56, yy, A_(INK, p * a)); yy += 38
    font(ctx, 20, "Medium"); text(ctx, sub, 56, yy + 6, A_(hexc("5C6B86"), p * a))
    ctx.set_source_rgba(*hexc("C9D1DE")[:3], p * a)
    for k in range(lines):
        rrect(ctx, 56, yy + 50 + k * 34, 400 - (k % 3) * 70, 12, 6); ctx.fill()
    ctx.restore()

def bignum(ctx, s, x, y, size, col, p, align="center"):
    if p <= 0: return
    font(ctx, size, "Black")
    ctx.save(); sc = mix(1.25, 1.0, eo5(clamp(p)))
    ctx.translate(x, y); SC(ctx, sc, sc); ctx.translate(-x, -y)
    rtext(ctx, s, x, y, A_(col, clamp(p * 2)), align=align, shadow=1); ctx.restore()


def title_card(ctx, t, t0, num, line1, line2, a=1.0):
    """big numbered warning-sign title"""
    p = P(t, t0 - 0.1, t0 + 0.5, eback)
    if p <= 0: return
    warn_tri(ctx, W / 2, 330, 190 * clamp(p, 0, 1.1), AMBER, a, fillc=AMBER)
    font(ctx, 30, "Bold"); text(ctx, f"WARNING SIGN {num}", W / 2, 520, A_(AMBER2, a * clamp(p)), align="center", spacing=8)
    kwords(ctx, line1, W / 2, 640, t, t0 + 0.25, 92, WHITE, weight="Black", alpha=a)
    if line2: kwords(ctx, line2, W / 2, 750, t, t0 + 0.45, 92, AMBER2, weight="Black", alpha=a)

def label_pair(ctx, big, small, x, y, a, col=WHITE, size=64):
    if a <= 0: return
    font(ctx, size, "Black"); rtext(ctx, big, x, y, A_(col, a), align="center", shadow=a)
    font(ctx, 24, "Bold"); text(ctx, small, x, y + 40, A_(MUTED, a), align="center", spacing=2)

from obj4 import *
from obj5 import *
from obj5 import person as person5

from obj6 import *
def qchips(ctx, t, items, y, a=1.0):
    """chips that pop in at given times: items = [(text, t0)]"""
    font(ctx, 30, "Bold"); ws = [rw(ctx, s) + 30 * 1.4 for s, _ in items]; gap = 30
    x = W / 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
    for (s, t0), w in zip(items, ws):
        p = P(t, t0 - 0.1, t0 + 0.35, eback)
        if p > 0:
            ctx.save(); ctx.translate(x + w / 2, y); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-(x + w / 2), -y)
            chip(ctx, s, x, y, a, size=30, fill=0.2, align="left"); ctx.restore()
        x += w + gap
from obj7 import light_leak, figure, day_ring
from obj18 import SCy
from obj24 import *
from obj20 import price_tag
from obj5 import palm
from fx3 import country_shape

SRC_PIB = "Source: PIB, National Mission on Edible Oils, Dec 2025"
SEA = hexc("0F2A4A"); SOIL = hexc("4A3826"); FIELDG = hexc("3E8E5A")

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0, x=W / 2):
    kwords(ctx, s, x, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)
def bubble(ctx, x, y, w, h, a):
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82 * a); rrect(ctx, x, y, w, h, h / 2); ctx.fill()
def dim(ctx, a):
    if a > 0: ctx.set_source_rgba(0.03, 0.05, 0.1, 0.6 * a); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
def W_(i, pre, nth=0, f=0.5):
    try: return wt(i, pre, nth)
    except KeyError: return L(i) + f * (LE(i) - L(i))
def q_heading(ctx, t, t0, t1, num, s):
    a = P(t, t0 - 0.2, t0 + 0.3) * (1 - P(t, t1 - 0.4, t1))
    if a <= 0: return
    font(ctx, 26, "Bold"); text(ctx, f"QUESTION {num}", W / 2, 160, A_(AMBER2, a), align="center", spacing=8)
    headline(ctx, s, 245, t, t0 - 0.1, 76, WHITE, a=a)
def win(t, a, b, fi=0.3, fo=0.3):
    return P(t, a - fi, a) * (1 - P(t, b - fo, b))
def lines_in(ctx, s, x, y, maxw, lh, col, align="center"):
    words = s.split(" "); lines = []; cur = ""
    for wd in words:
        if rw(ctx, (cur + " " + wd).strip()) > maxw: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines.append(cur)
    for j, ln in enumerate(lines): rtext(ctx, ln, x, y + j * lh, col, align=align)
def label(ctx, s, x, y, a, size=28, col=WHITE, sp=3, align="center"):
    if a <= 0: return
    font(ctx, size, "Black"); text(ctx, s, x, y, A_(col, a), align=align, spacing=sp)
def ground(ctx, y, a=1.0, col=hexc("1A2640")):
    if a <= 0: return
    g = cairo.LinearGradient(0, y, 0, H)
    g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *col[:3], 0)
    ctx.set_source(g); ctx.rectangle(-300, y, W + 600, H - y + 300); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.rectangle(-300, y, W + 600, 2); ctx.fill()
def group(ctx):
    ctx.push_group()
def ungroup(ctx, a):
    ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(a))
def odo(ctx, s, x, y, size, col, p, a=1.0, align="center"):
    if a <= 0 or p <= 0: return
    if a >= 0.999: odometer(ctx, s, x, y, size, col, p, align=align); return
    group(ctx); odometer(ctx, s, x, y, size, col, p, align=align); ungroup(ctx, a)
def unit_grid(ctx, x, y, cell, n_hi, p, col_lo, col_hi, a=1.0, gap=6, lit=1.0):
    """10 x 10 squares (litres, not people); the first n_hi take col_hi once lit"""
    if a <= 0: return
    for k in range(100):
        r, c = divmod(k, 10)
        q = clamp((p * 120 - k) / 20)
        if q <= 0: continue
        col = mixc(col_lo, col_hi, clamp(lit * 1.4 - k / 140)) if k < n_hi else col_lo
        sz = cell * mix(0.4, 1.0, eo3(q))
        cx_ = x + c * (cell + gap) + cell / 2; cy_ = y + r * (cell + gap) + cell / 2
        ctx.set_source_rgba(*col[:3], a * q); rrect(ctx, cx_ - sz / 2, cy_ - sz / 2, sz, sz, cell * 0.18); ctx.fill()
def rupee_big(ctx, s, x, y, size, col, a=1.0, align="center"):
    font(ctx, size, "Black"); rtext(ctx, s, x, y, A_(col, a), align=align)
def kitchen(ctx, a=1.0):
    """a dark kitchen wall with tiles and a counter top"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 100, 0, 900)
    g.add_color_stop_rgba(0, *hexc("16223A")[:3], a); g.add_color_stop_rgba(1, *hexc("1F2E4C")[:3], a)
    ctx.set_source(g); ctx.rectangle(-300, -300, W + 600, 1210); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.045 * a); ctx.set_line_width(2)
    for x in range(-300, W + 300, 90): ctx.move_to(x, -300); ctx.line_to(x, 905); ctx.stroke()
    for y in range(-300, 905, 90): ctx.move_to(-300, y); ctx.line_to(W + 300, y); ctx.stroke()
    ctx.set_source_rgba(*hexc("2C2A30")[:3], a); ctx.rectangle(-300, 900, W + 600, 400); ctx.fill()
    ctx.set_source_rgba(*hexc("4B4752")[:3], a); ctx.rectangle(-300, 900, W + 600, 14); ctx.fill()

def kadhai_set(ctx, t, home_fill, abroad_fill, pour_h, pour_a, k_fill, a=1.0, home_scale=1.0, hot=1.0, hi_abroad=0.0, hi_home=0.0, show_labels=1.0):
    """stove + kadhai in the centre, home can on the left, import can on the right"""
    stove(ctx, 960, 905, 520, a, 1.0, t)
    kadhai(ctx, 960, 650, 470, a, k_fill, t, hot=hot)
    # home can (left), pours over its right corner
    hw, hh = 200 * home_scale, 260 * home_scale
    lift_h = 150 * eio(pour_h); lift_a = 150 * eio(pour_a)
    if hi_home > 0: glow(ctx, 560, 760, 220, HOME, 0.35 * hi_home * a)
    sp = oil_can(ctx, 560 + 70 * eio(pour_h), 905 - lift_h, hw, hh, a, home_fill, label="HOME" if show_labels > 0.5 else None, col=HOME, tip=1.0 * eio(pour_h), sub="INDIAN FIELDS" if show_labels > 0.5 else None)
    if pour_h > 0.6:
        oil_stream(ctx, sp[0], sp[1], 850, 660, 16, a * P(pour_h, 0.6, 0.8), t, p=P(pour_h, 0.6, 1.0))
    # import can (right), bigger, pours over its left corner
    if hi_abroad > 0: glow(ctx, 1380, 720, 300, ABROAD, 0.4 * hi_abroad * a)
    sp2 = oil_can(ctx, 1380 - 80 * eio(pour_a), 905 - lift_a, 270, 350, a, abroad_fill, label="ABROAD", col=ABROAD, tip=1.0 * eio(pour_a), sub="BY SHIP", mirror=True)
    if pour_a > 0.6:
        oil_stream(ctx, sp2[0], sp2[1], 1075, 660, 22, a * P(pour_a, 0.6, 0.8), t + 0.4, p=P(pour_a, 0.6, 1.0))

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t1, t2 = L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 560), (t1, 1.0, 960, 540), (t2, 1.02, 960, 540)], wob=0.4)
    a = 1 - P(t, t1 - 0.4, t1)
    if a > 0:
        group(ctx)
        unit_grid(ctx, 330, 300, 52, 56, P(t, 0.2, 2.0), HOME, ABROAD, lit=P(t, W_(0, "abroad") - 0.6, W_(0, "abroad") + 0.4))
        odo(ctx, "56", 1360, 560, 220, hexc("8DB4F5"), P(t, W_(0, "fifty") - 0.4, W_(0, "fifty") + 0.5))
        label(ctx, "OUT OF EVERY 100 LITRES", 1360, 640, P(t, W_(0, "fifty") - 0.2, W_(0, "fifty") + 0.2), 32, WHITE, 3)
        label(ctx, "COME FROM ABROAD", 1360, 690, P(t, W_(0, "abroad") - 0.3, W_(0, "abroad")), 32, hexc("8DB4F5"), 3)
        chip(ctx, "COOKING OIL INDIA USES", 610, 220, P(t, 0.2, 0.8), size=28)
        label(ctx, "ONE SQUARE = ONE LITRE", 610, 900, P(t, 1.0, 1.6), 22, MUTED, 4)
        ungroup(ctx, a)
    ba = P(t, t1 - 0.3, t1 + 0.3)
    if ba > 0:
        group(ctx)
        g = cairo.LinearGradient(0, 300, 0, 1080)
        g.add_color_stop_rgba(0, *hexc("0B1A33")[:3], 1); g.add_color_stop_rgba(1, *SEA[:3], 1)
        ctx.set_source(g); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
        tx = mix(1900, 420, P(t, t1 - 0.3, LE(1) + 0.6, eo3))
        tanker(ctx, tx, 760, 1.6, 1.0, label="EDIBLE OIL", t=t)
        waves(ctx, 790, t, 1.0)
        chip(ctx, "IMPORTED IN 2023-24", 960, 220, P(t, t1, t1 + 0.4), size=28)
        odo(ctx, "1.5", 820, 400, 170, AMBER2, P(t, W_(1, "one") - 0.4, W_(1, "half") + 0.3))
        label(ctx, "CRORE TONNES", 1210, 365, P(t, W_(1, "crore") - 0.3, W_(1, "crore")), 48, WHITE, 2, align="left")
        label(ctx, "MORE THAN", 820, 270, P(t, W_(1, "more") - 0.3, W_(1, "more")), 26, MUTED, 4)
        ungroup(ctx, ba)
    ctx.restore()
    if t > t2 - 0.3:
        b = P(t, t2 - 0.3, t2)
        dim(ctx, b); bubble(ctx, 110, 470, 1700, 150, b)
        headline(ctx, "Why does a country that grows so much food buy its cooking oil?", 555, t, t2 - 0.1, 46, WHITE, hi={4, 11}, a=b)
    src_tag(ctx, SRC_PIB, P(t, 0.4, 1.0))
ev(0.1, "riser", 0.3); ev(0.3, "fill", 0.35); ev(W_(0, "fifty") - 0.4, "tick", 0.4); ev(W_(0, "abroad") - 0.4, "whoosh", 0.3)
ev(L(1) - 0.2, "shiphorn", 0.5); ev(L(1) + 0.1, "water", 0.35); ev(W_(1, "one") - 0.4, "tick", 0.4); ev(W_(1, "crore") - 0.2, "impact", 0.5)
SHAKE.append((W_(1, "crore") - 0.15, 0.4)); ev(L(2) - 0.3, "swish", 0.4)

# =========================================================== B  the kadhai and two cans (3-7)
def scene_kadhai(ctx, t):
    t3, t4, t5, t6, t7 = L(3), L(4), L(5), L(6), L(7)
    ctx.save(); cam(ctx, t, [(t3 - 0.5, 1.25, 960, 700), (t4, 1.05, 960, 640), (t5, 1.0, 960, 560), (t6, 1.0, 960, 560),
                             (t7, 1.0, 960, 560), (t7 + 0.8, 1.14, 1240, 620), (LE(7) + 0.6, 1.14, 1240, 620)], wob=0.4)
    kitchen(ctx)
    pa = P(t, W_(6, "mix") - 1.0, W_(6, "mix") - 0.2)
    pr = 1 - P(t, LE(6) + 0.2, LE(6) + 1.0)
    pour = pa * pr
    kf = mix(0.15, 0.75, P(t, W_(6, "mix") - 0.3, LE(6) + 0.4))
    ca = P(t, W_(4, "two") - 0.3, W_(4, "two") + 0.3, eback)
    if ca > 0:
        group(ctx)
        kadhai_set(ctx, t, 0.85 - 0.2 * P(t, t6, LE(6)), 0.9 - 0.2 * P(t, t6, LE(6)), pour, pour, kf, 1.0,
                   hot=P(t, t3, t3 + 1.0), hi_abroad=win(t, t7, LE(7) + 1.0, 0.3, 0.3), hi_home=win(t, W_(5, "home"), W_(5, "other"), 0.3, 0.3))
        ungroup(ctx, ca)
    else:
        stove(ctx, 960, 905, 520, 1.0, P(t, t3, t3 + 0.5), t); kadhai(ctx, 960, 650, 470, 1.0, 0.15, t, hot=P(t, t3, t3 + 1.0))
    label(ctx, "A KADHAI ON THE STOVE", 960, 330, win(t, W_(3, "kadhai"), W_(4, "two"), 0.3, 0.3), 40, AMBER2, 4)
    # ship behind the import can
    sa = win(t, W_(5, "ship") - 0.2, L(6), 0.3, 0.4)
    if sa > 0:
        label(ctx, "FILLED AT HOME", 560, 420, win(t, W_(5, "home") - 0.1, L(6)), 28, hexc("7FD6A6"), 3)
        chip(ctx, "ARRIVES BY SHIP", 1380, 330, sa, size=28)
        tanker(ctx, mix(1600, 1180, P(t, W_(5, "ship") - 0.3, LE(5) + 0.6, eo3)), 440, 0.55, sa, t=t)
    label(ctx, "EVERY MEAL: A MIX OF BOTH", 960, 250, win(t, W_(6, "mix") - 0.2, LE(6) + 0.3), 36, WHITE, 3)
    ba = P(t, W_(7, "bigger") - 0.3, W_(7, "bigger") + 0.2, eback)
    if ba > 0:
        ctx.save(); ctx.translate(1380, 470); SC(ctx, clamp(ba, 0, 1.1)); ctx.translate(-1380, -470)
        chip(ctx, "THE BIGGER CAN", 1380, 470, 1.0, size=30); ctx.restore()
    ctx.restore()
    example_tag(ctx, P(t, t4, t4 + 0.4) * (1 - P(t, LE(7) + 0.3, LE(7) + 0.7)))
ev(L(3) - 0.2, "burner", 0.45); ev(L(3) + 0.6, "sizzle", 0.35); ev(W_(4, "two") - 0.3, "tin", 0.5); ev(W_(4, "two") - 0.1, "tin", 0.45)
ev(W_(5, "ship") - 0.3, "shiphorn", 0.35); ev(W_(6, "mix") - 0.6, "oilpour", 0.45); ev(W_(6, "mix") - 0.4, "glug", 0.4); ev(W_(6, "mix"), "sizzle", 0.4)
ev(W_(7, "bigger") - 0.3, "pop", 0.5)

# =========================================================== C  three questions (8-9)
def scene_q(ctx, t):
    t8, t9 = L(8), L(9)
    ctx.save(); cam(ctx, t, [(t8 - 0.3, 1.04, 960, 540), (L(10), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 250, t, t8 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW MUCH OIL DO WE USE?", "much"), ("WHY DO WE IMPORT SO MUCH?", "import"), ("WHAT DOES IT MEAN FOR PRICES?", "prices"))):
        q = P(t, W_(9, w_) - 0.3, W_(9, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            for j in range(3): bottle(ctx, x - 90 + j * 90, y + 90, 170, 1.0, 0.9)
        elif k == 1:
            waves(ctx, y + 70, t, 0.0)
            tanker(ctx, x - 190, y + 50, 0.55, 1.0, t=t)
            ctx.set_source_rgba(*SEA[:3], 1); rrect(ctx, x - 220, y + 60, 440, 40, 10); ctx.fill()
        else:
            price_tag(ctx, x + 10, y - 10, 260, 100, "₹", 1.0, AMBER, INK, -0.15, 60)
            arrow(ctx, x - 120, y + 110, x + 120, y + 10, 1.0, CORAL, lw=10, head=26)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("much", "import", "prices"): ev(W_(9, _w) - 0.3, "pop", 0.5)

# =========================================================== D  how much oil we use (10-14)
def bottle_row(ctx, x0, base, n, h, gap, a, col=OIL):
    full = int(n); part = n - full
    for k in range(full + (1 if part > 0.05 else 0)):
        f = 1.0 if k < full else part
        bottle(ctx, x0 + k * gap, base, h, a, 0.92 * f if k >= full else 0.92, col)
def scene_use(ctx, t):
    t10, t11, t12, t13, t14 = L(10), L(11), L(12), L(13), L(14)
    ctx.save(); cam(ctx, t, [(t10 - 0.4, 1.0, 960, 540), (t12, 1.0, 960, 540), (t14 - 0.2, 1.02, 960, 560), (t14 + 0.6, 1.0, 960, 540)], wob=0.4)
    q_heading(ctx, t, t10, t11 + 0.2, 1, "How much oil we use")
    ra = P(t, t11 - 0.2, t11 + 0.4) * (1 - P(t, t14 - 0.4, t14))
    if ra > 0:
        group(ctx)
        chip(ctx, "OIL PER PERSON, A YEAR (KG)", 960, 210, 1.0, size=26)
        for r_, (nm, a0, a1, w0, w1, ln) in enumerate((("VILLAGES", 6, 10.5, "six", "ten", 12), ("CITIES", 8, 12, "eight", "twelve", 13))):
            y = 520 + r_ * 300
            ap = P(t, W_(ln, w0) - 0.4, W_(ln, w0) + 0.2)
            if ap <= 0: continue
            n = a0 * P(t, W_(ln, w0) - 0.4, W_(ln, w0) + 0.6, eo3) + (a1 - a0) * P(t, W_(ln, w1) - 0.3, W_(ln, w1) + 0.9, eo3)
            label(ctx, nm, 170, y - 70, ap, 30, WHITE, 3, align="left")
            bottle_row(ctx, 400, y, n, 150, 92, ap)
            yr = "2022-23" if t > W_(ln, w1) - 0.3 else "2004-05"
            label(ctx, yr, 170, y - 25, ap, 24, MUTED, 3, align="left")
            v = a1 if t > W_(ln, w1) - 0.3 else a0
            s = f"{v:g}"
            odo(ctx, s, 1660, y - 30, 96, AMBER2, P(t, W_(ln, w1 if v == a1 else w0) - 0.3, W_(ln, w1 if v == a1 else w0) + 0.4), ap)
            label(ctx, "KG", 1660, y + 20, ap, 26, MUTED, 4)
        ungroup(ctx, ra)
    fa = P(t, t14 - 0.3, t14 + 0.3)
    if fa > 0:
        group(ctx)
        ground(ctx, 860, 1.0)
        for k in range(4):
            q = P(t, t14 + k * 0.12, t14 + 0.4 + k * 0.12, eback)
            figure(ctx, 300 + k * 160, 860, 88 * clamp(q, 0, 1.1) + 1, AMBER if k < 2 else AMBER2, clamp(q * 2), female=(k % 2 == 1))
        label(ctx, "A VILLAGE FAMILY OF FOUR", 540, 920, 1.0, 26, WHITE, 3)
        oil_can(ctx, 1180, 860, 300, 400, P(t, W_(14, "forty") - 0.6, W_(14, "forty") - 0.2), 1.0, label="40+ KG", lsize=58, col=OILD, sub="A YEAR")
        q3 = P(t, W_(14, "three") - 0.3, W_(14, "three") + 0.3, eback)
        if q3 > 0:
            for k in range(4):
                bottle(ctx, 1480 + k * 70, 860, 120, clamp(q3 * 2), 0.9 if k < 3 else 0.45)
            label(ctx, "ABOUT 3.5 KG", 1585, 610, clamp(q3), 34, AMBER2, 2)
            label(ctx, "EVERY MONTH", 1585, 655, clamp(q3), 24, WHITE, 4)
        ungroup(ctx, fa)
    ctx.restore()
    src_tag(ctx, SRC_PIB, P(t, t12 - 0.3, t12 + 0.3) * (1 - P(t, t14 - 0.4, t14)))
    example_tag(ctx, P(t, t14, t14 + 0.4) * (1 - P(t, LE(14) + 0.2, LE(14) + 0.6)))
ev(L(10) - 0.3, "riser", 0.35); ev(L(11) - 0.1, "whoosh", 0.3)
for _ln, _a, _b in ((12, "six", "ten"), (13, "eight", "twelve")):
    ev(W_(_ln, _a) - 0.4, "glug", 0.4); ev(W_(_ln, _a) - 0.3, "tick", 0.35); ev(W_(_ln, _b) - 0.3, "glug", 0.4); ev(W_(_ln, _b) - 0.2, "tick", 0.35)
ev(L(14) - 0.2, "whoosh", 0.35); ev(W_(14, "forty") - 0.5, "tin", 0.5); ev(W_(14, "three") - 0.3, "pop", 0.45)

# =========================================================== E  why more, and which oil (15-16)
IN_C = (960, 560, 620)   # India shape centre and size
def in_xy(lon, lat):
    cx, cy, size = IN_C; sc = size / 29.0; k = math.cos(math.radians(22.5))
    return cx + (lon - 82.5) * k * sc, cy - (lat - 22.5) * sc
def scene_taste(ctx, t):
    t15, t16 = L(15), L(16)
    ctx.save(); cam(ctx, t, [(t15 - 0.4, 1.12, 960, 640), (t16 - 0.4, 1.04, 960, 600), (t16 + 0.6, 1.0, 960, 560), (LE(16) + 0.5, 1.03, 960, 570)], wob=0.4)
    ka = 1 - P(t, t16 - 0.5, t16)
    if ka > 0:
        group(ctx)
        kitchen(ctx)
        stove(ctx, 960, 905, 520, 1.0, 1.0, t)
        kadhai(ctx, 960, 650, 470, 1.0, 0.75, t, hot=1.0)
        for k in range(7):
            q = P(t, W_(15, "fried") - 0.4 + k * 0.1, W_(15, "fried") + k * 0.1, eback)
            if q <= 0: continue
            x = 820 + (k % 4) * 90 + (k // 4) * 45; y = 662 + (k // 4) * 10 - 4 * math.sin(t * 6 + k)
            if k % 2 == 0: samosa(ctx, x, y - 22 * (1 - clamp(q)), 66 * clamp(q, 0, 1.1), 1.0, 0.2 * (k - 3))
            else: jalebi(ctx, x, y - 22 * (1 - clamp(q)), 30 * clamp(q, 0, 1.1), 1.0)
        ia = P(t, W_(15, "incomes") - 0.3, W_(15, "incomes") + 0.2)
        if ia > 0:
            chip(ctx, "INCOMES ROSE", 960, 360, ia, size=32)
            arrow(ctx, 1150, 450, 1260, 330, P(t, W_(15, "incomes"), W_(15, "rose") + 0.4), GREEN, lw=10, head=26)
        label(ctx, "MORE SNACKS, SWEETS AND EATING OUT", 960, 460, P(t, W_(15, "snacks") - 0.3, W_(15, "snacks")), 30, WHITE, 3)
        ungroup(ctx, ka)
    ma = P(t, t16 - 0.4, t16 + 0.3)
    if ma > 0:
        group(ctx)
        country_shape(ctx, "356", IN_C[0], IN_C[1], IN_C[2], hexc("22324F"), 1.0)
        label(ctx, "DIFFERENT REGIONS, DIFFERENT OILS", 960, 215, 1.0, 30, AMBER2, 4)
        pins = (("MUSTARD", "mustard", 77.0, 29.0, 420, 390, mustard), ("MUSTARD", "east", 88.0, 24.0, 1450, 440, mustard),
                ("GROUNDNUT", "groundnut", 71.5, 22.5, 420, 730, groundnut), ("COCONUT", "coconut", 76.3, 10.2, 1420, 820, palm))
        for nm, w_, lon, lat, lx, ly, fn in pins:
            q = P(t, W_(16, w_) - 0.4, W_(16, w_) + 0.3, eback)
            if q <= 0: continue
            px, py = in_xy(lon, lat)
            ctx.set_source_rgba(*AMBER[:3], clamp(q)); ctx.arc(px, py, 12 * clamp(q, 0, 1.2), 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], 0.8 * clamp(q)); ctx.set_line_width(3)
            ctx.move_to(px, py); ctx.line_to(lx + (90 if lx < 960 else -90), ly - 30); ctx.stroke()
            panel(ctx, lx - 150, ly - 150, 300, 200, clamp(q), r=20, accent=AMBER)
            ctx.save(); ctx.rectangle(lx - 150, ly - 150, 300, 200); ctx.clip()
            if fn is palm: palm(ctx, lx - 20, ly + 10, 140, clamp(q), t)
            else: fn(ctx, lx, ly + 10, 130, clamp(q), t)
            ctx.restore()
            label(ctx, nm, lx, ly + 90, clamp(q), 28, WHITE, 3)
        ungroup(ctx, ma)
    ctx.restore()
ev(L(15) + 0.2, "sizzle", 0.4)
for _k in range(4): ev(W_(15, "fried") - 0.4 + _k * 0.2, "pop", 0.35)
ev(W_(15, "incomes") - 0.3, "whooshup", 0.4); ev(L(16) - 0.3, "whoosh", 0.35)
for _w in ("mustard", "east", "groundnut", "coconut"): ev(W_(16, _w) - 0.4, "pop", 0.45)

# =========================================================== F  made at home (17-19)
def scene_home(ctx, t):
    t17, t18, t19 = L(17), L(18), L(19)
    ctx.save(); cam(ctx, t, [(t17 - 0.4, 1.06, 900, 560), (t18, 1.0, 960, 540), (t19 - 0.3, 1.0, 960, 540), (t19 + 0.6, 1.02, 960, 560)], wob=0.4)
    ga = 1 - P(t, t19 - 0.5, t19)
    if ga > 0:
        group(ctx)
        odo(ctx, "1.22", 500, 400, 150, hexc("7FD6A6"), P(t, W_(17, "one") - 0.4, W_(17, "two") + 0.4))
        label(ctx, "CRORE TONNES", 500, 470, P(t, W_(17, "crore") - 0.3, W_(17, "crore")), 40, WHITE, 3)
        label(ctx, "MADE AT HOME, 2023-24", 500, 520, P(t, W_(17, "home") - 0.4, W_(17, "home")), 26, MUTED, 4)
        oil_can(ctx, 500, 900, 220, 290, P(t, t17 - 0.2, t17 + 0.3), 0.9, label="HOME", col=HOME, sub="INDIAN FIELDS")
        unit_grid(ctx, 1000, 300, 52, 44, P(t, t18 - 0.6, t18 + 1.2), ABROAD, HOME, lit=P(t, W_(18, "forty") - 0.5, W_(18, "forty") + 0.6))
        odo(ctx, "44", 1730, 620, 120, hexc("7FD6A6"), P(t, W_(18, "forty") - 0.4, W_(18, "forty") + 0.4))
        label(ctx, "OUT OF 100 LITRES NEEDED", 1290, 920, P(t, W_(18, "hundred") - 0.4, W_(18, "hundred")), 26, WHITE, 3)
        ungroup(ctx, ga)
    ba = P(t, t19 - 0.4, t19 + 0.3)
    if ba > 0:
        group(ctx)
        label(ctx, "SHARE OF COOKING OIL FROM ABROAD", 960, 250, 1.0, 30, AMBER2, 4)
        label(ctx, "SLOWLY IMPROVING", 960, 300, P(t, W_(19, "slowly") - 0.3, W_(19, "slowly")), 26, WHITE, 4)
        for k, (yr, v, w_) in enumerate((("2015-16", 63, "fifteen"), ("2023-24", 56, "fifty"))):
            y = 470 + k * 230
            q = P(t, W_(19, w_) - 0.4, W_(19, w_) + 0.8, eo3)
            if q <= 0: continue
            label(ctx, yr, 250, y + 18, clamp(q * 3), 34, WHITE, 2, align="left")
            x0, x1 = 480, 1640; wbar = (x1 - x0)
            ctx.set_source_rgba(*HOME[:3], clamp(q * 3)); rrect(ctx, x0, y - 40, wbar * q, 80, 14); ctx.fill()
            ctx.set_source_rgba(*ABROAD[:3], clamp(q * 3)); rrect(ctx, x0, y - 40, wbar * v / 100 * q, 80, 14); ctx.fill()
            font(ctx, 40, "Black"); text(ctx, f"{v}", x0 + wbar * v / 100 * q - 24, y + 15, A_(WHITE, clamp(q * 2 - 1)), align="right")
            font(ctx, 22, "Bold"); text(ctx, "FROM ABROAD", x0 + 20, y + 80, A_(hexc("8DB4F5"), clamp(q * 2 - 1)), align="left", spacing=3)
            text(ctx, "FROM HOME", x1 - 20, y + 80, A_(hexc("7FD6A6"), clamp(q * 2 - 1)), align="right", spacing=3)
        dp = P(t, W_(19, "fifty") + 0.4, W_(19, "fifty") + 1.2)
        if dp > 0:
            x63 = 480 + 1160 * 0.63; x56 = 480 + 1160 * 0.56
            arrow(ctx, x63, 560, x56 + 10, 640, dp, AMBER2, lw=6, head=18, dash=True)
            label(ctx, "OUT OF EVERY 100 LITRES", 960, 960, dp, 24, MUTED, 4)
        ungroup(ctx, ba)
    ctx.restore()
    src_tag(ctx, SRC_PIB, P(t, t17, t17 + 0.4))
ev(W_(17, "one") - 0.4, "tick", 0.4); ev(L(17) - 0.1, "tin", 0.45); ev(L(18) - 0.5, "fill", 0.35); ev(W_(18, "forty") - 0.4, "chime", 0.35)
ev(L(19) - 0.3, "whoosh", 0.35); ev(W_(19, "fifteen") - 0.4, "slide", 0.4); ev(W_(19, "fifty") - 0.4, "slide", 0.4); ev(W_(19, "fifty") + 0.5, "pop", 0.4)

# =========================================================== G  seeds and fruit (20-21)
PLANTS = (("MUSTARD", "mustard", mustard), ("GROUNDNUT", "groundnut", groundnut), ("SOYBEAN", "soybean", soybean),
          ("SUNFLOWER", "sunflower", sunflower), ("SESAME", "sesame", sesame), ("OIL PALM", "palm", oil_palm))
def scene_seeds(ctx, t):
    t20, t21 = L(20), L(21)
    ctx.save(); cam(ctx, t, [(t20 - 0.4, 1.0, 960, 540), (t21, 1.0, 960, 560), (LE(21) + 0.6, 1.04, 960, 580)], wob=0.4)
    q_heading(ctx, t, t20, t21 + 0.1, 2, "Why we import so much")
    ga = P(t, t21 - 0.3, t21 + 0.3)
    if ga > 0:
        ground(ctx, 830, ga, SOIL)
        label(ctx, "OIL COMES FROM SEEDS...", 760, 330, ga * P(t, W_(21, "seeds") - 0.3, W_(21, "seeds")), 32, AMBER2, 4)
        label(ctx, "...AND FROM A FRUIT", 1540, 300, ga * P(t, W_(21, "fruit") - 0.3, W_(21, "fruit")), 32, hexc("F28C28"), 4)
        for k, (nm, w_, fn) in enumerate(PLANTS):
            x = 230 + k * 280 + (90 if k == 5 else 0)
            q = P(t, W_(21, w_) - 0.5, W_(21, w_) + 0.4, eback)
            if q <= 0: continue
            s = (420 if k == 5 else 300) * clamp(q, 0, 1.1)
            if k == 5: fn(ctx, x - 50, 830, s, ga * clamp(q * 2), t)
            else: fn(ctx, x, 830, s, ga * clamp(q * 2), t)
            label(ctx, nm, x, 935, ga * clamp(q * 2), 26, WHITE, 3)
        if P(t, W_(21, "fruit") - 0.3, W_(21, "fruit")) > 0:
            ctx.set_source_rgba(1, 1, 1, 0.25 * ga); ctx.set_line_width(3); ctx.set_dash([10, 10])
            ctx.move_to(1530, 300); ctx.line_to(1530, 940); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
ev(L(20) - 0.3, "riser", 0.35)
for _n, _w, _f in PLANTS: ev(W_(21, _w) - 0.5, "pop", 0.4)

# =========================================================== H  yield (22-24)
def scene_yield(ctx, t):
    t22, t23, t24 = L(22), L(23), L(24)
    ctx.save(); cam(ctx, t, [(t22 - 0.4, 1.06, 760, 600), (W_(22, "yield", 1), 1.0, 960, 560), (t23, 1.0, 960, 540), (t24 + 0.3, 1.03, 1040, 560), (LE(24) + 0.6, 1.03, 1040, 560)], wob=0.4)
    fa = P(t, t22 - 0.3, t22 + 0.4)
    field(ctx, 220, 560, 600, 300, fa, FIELDG, 7, label="1 HECTARE = 100 M x 100 M")
    for k in range(8):
        mustard(ctx, 290 + k * 66, 560 + 300 * 0.85, 120, fa * P(t, t22 + k * 0.05, t22 + 0.4 + k * 0.05), t)
    ya = P(t, W_(22, "yield", 1) - 0.3, W_(22, "yield", 1) + 0.2)
    if ya > 0:
        panel(ctx, 140, 260, 760, 150, ya, r=22, accent=AMBER)
        font(ctx, 34, "Black"); text(ctx, "YIELD", 520, 320, A_(AMBER2, ya), align="center", spacing=6)
        font(ctx, 28, "Bold"); text(ctx, "how much grows on each hectare", 520, 372, A_(WHITE, ya), align="center")
    # bars: now vs plan
    x_now, x_plan, base, sc = 1150, 1500, 880, 0.22
    na = P(t, W_(23, "one") - 0.4, W_(23, "one") + 1.2, eo3)
    if na > 0:
        h = 1353 * sc * na
        ctx.set_source_rgba(*HOME[:3], 1); rrect(ctx, x_now - 110, base - h, 220, h, 14); ctx.fill()
        odo(ctx, "1,350", x_now, base - h - 70, 70, hexc("7FD6A6"), na)
        label(ctx, "KG PER HECTARE", x_now, base - h - 30, clamp(na * 2), 20, MUTED, 3)
        label(ctx, "INDIA, 2022-23", x_now, base + 45, clamp(na * 2), 26, WHITE, 2)
    pa = P(t, W_(24, "more") - 0.4, W_(24, "two") + 0.6, eo3)
    if pa > 0:
        h = 2112 * sc * pa
        ctx.set_source_rgba(*AMBER[:3], 0.15); rrect(ctx, x_plan - 110, base - h, 220, h, 14); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], 1); ctx.set_line_width(5); ctx.set_dash([16, 10]); rrect(ctx, x_plan - 110, base - h, 220, h, 14); ctx.stroke(); ctx.set_dash([])
        odo(ctx, "2,100+", x_plan, base - h - 70, 70, AMBER2, pa)
        label(ctx, "PLAN FOR 2030-31", x_plan, base + 45, clamp(pa * 2), 26, AMBER2, 2)
    ctx.restore()
    src_tag(ctx, SRC_PIB, P(t, t23 - 0.3, t23 + 0.2))
ev(L(22) - 0.2, "whoosh", 0.35); ev(W_(22, "yield", 1) - 0.3, "pop", 0.45); ev(W_(23, "one") - 0.4, "rise", 0.4); ev(W_(23, "one") - 0.3, "tick", 0.4)
ev(W_(24, "more") - 0.4, "riser", 0.35); ev(W_(24, "two") - 0.2, "tick", 0.35)

# =========================================================== I  palm oil, cheaper to buy, dollars (25-27)
def scene_palm(ctx, t):
    t25, t26, t27 = L(25), L(26), L(27)
    ctx.save(); cam(ctx, t, [(t25 - 0.4, 1.0, 960, 540), (W_(25, "oil", 1), 1.0, 960, 560), (t26, 1.0, 960, 540), (t27, 1.0, 960, 540), (LE(27) + 0.6, 1.03, 960, 540)], wob=0.4)
    pa = 1 - P(t, t26 - 0.5, t26)
    if pa > 0:
        group(ctx)
        country_shape(ctx, "360", 700, 330, 420, hexc("22324F"), P(t, W_(25, "indonesia") - 0.4, W_(25, "indonesia")))
        country_shape(ctx, "458", 1260, 300, 300, hexc("22324F"), P(t, W_(25, "malaysia") - 0.4, W_(25, "malaysia")))
        label(ctx, "INDONESIA", 700, 450, P(t, W_(25, "indonesia") - 0.3, W_(25, "indonesia")), 28, WHITE, 3)
        label(ctx, "MALAYSIA", 1260, 420, P(t, W_(25, "malaysia") - 0.3, W_(25, "malaysia")), 28, WHITE, 3)
        chip(ctx, "PALM OIL IS CHEAP", 960, 200, P(t, W_(25, "cheap") - 0.3, W_(25, "cheap")), size=30)
        ca = P(t, W_(25, "because") - 0.4, W_(25, "because"))
        if ca > 0:
            ground(ctx, 870, ca, SOIL)
            field(ctx, 160, 860, 420, 40, ca, FIELDG, 3)
            field(ctx, 1060, 860, 380, 40, ca, hexc("2F8F5B"), 3)
            for k in range(4): mustard(ctx, 210 + k * 105, 870, 160, ca, t)
            for k in range(2): oil_palm(ctx, 1110 + k * 170, 870, 260, ca, t)
            label(ctx, "ONE HECTARE OF AN OILSEED CROP", 470, 940, ca, 22, WHITE, 2)
            label(ctx, "ONE HECTARE OF OIL PALM", 1450, 940, ca, 22, WHITE, 2)
            q = P(t, W_(25, "more") - 0.3, W_(25, "more") + 0.8, eo3)
            bottle(ctx, 680, 870, 150, ca, 0.9)
            for k in range(5):
                qq = clamp(q * 5 - k)
                if qq > 0: bottle(ctx, 1500 + k * 70, 870, 150, ca * qq, 0.9)
            label(ctx, "MUCH MORE OIL", 1640, 660, ca * q, 30, AMBER2, 3)
        ungroup(ctx, pa)
    ba = P(t, t26 - 0.4, t26 + 0.3) * (1 - P(t, t27 - 0.5, t27))
    if ba > 0:
        group(ctx)
        label(ctx, "OFTEN CHEAPER TO", 960, 230, 1.0, 30, MUTED, 4)
        for k, (nm, col, h_, w_) in enumerate((("BUY FROM ABROAD", ABROAD, 1.0, "buy"), ("GROW MORE AT HOME", HOME, 1.5, "grow"))):
            q = P(t, W_(26, w_) - 0.3, W_(26, w_) + 0.4, eback)
            if q <= 0: continue
            x = 620 + k * 680
            ctx.save(); ctx.translate(x, 560); SC(ctx, clamp(q, 0, 1.1) * h_); ctx.translate(-x, -560)
            price_tag(ctx, x, 560, 300, 120, "₹", 1.0, col, WHITE, -0.12, 64)
            ctx.restore()
            label(ctx, nm, x, 800, clamp(q), 32, WHITE, 3)
        tick_mark(ctx, 620, 380, 70, P(t, W_(26, "cheaper") - 0.2, W_(26, "cheaper") + 0.3), GREEN)
        ungroup(ctx, ba)
    da = P(t, t27 - 0.4, t27 + 0.3)
    if da > 0:
        group(ctx)
        label(ctx, "IMPORTED OIL IS PAID FOR IN DOLLARS", 960, 220, 1.0, 32, AMBER2, 3)
        tanker(ctx, 160, 520, 0.7, 1.0, label="OIL", t=t)
        ctx.set_source_rgba(*SEA[:3], 1); rrect(ctx, 120, 530, 560, 40, 10); ctx.fill()
        font(ctx, 130, "Black"); text(ctx, "$", 960, 520, A_(hexc("7FD6A6"), P(t, W_(27, "dollars") - 0.3, W_(27, "dollars"))), align="center")
        wk = P(t, W_(27, "weaker") - 0.4, W_(27, "weaker") + 0.6)
        rupee_big(ctx, "₹", 960, 790, int(130 * mix(1.0, 0.7, wk)), mixc(AMBER2, CORAL, wk), P(t, W_(27, "rupee") - 0.3, W_(27, "rupee")))
        label(ctx, "WEAKER RUPEE", 960, 860, wk, 26, CORAL, 4)
        cq = P(t, W_(27, "costs") - 0.4, W_(27, "costs") + 0.4, eback)
        bottle(ctx, 1450, 860, 300, 1.0, 0.9)
        ctx.save(); ctx.translate(1520, 560); SC(ctx, mix(1.0, 1.35, clamp(cq, 0, 1.2))); ctx.translate(-1520, -560)
        price_tag(ctx, 1520, 560, 240, 96, "₹ MORE" if cq > 0.3 else "₹", 1.0, mixc(AMBER, CORAL, clamp(cq)), WHITE, -0.12, 40)
        ctx.restore()
        label(ctx, "SAME OIL", 1450, 940, 1.0, 26, WHITE, 3)
        ungroup(ctx, da)
    ctx.restore()
    example_tag(ctx, P(t, W_(25, "because") - 0.4, W_(25, "because")) * (1 - P(t, LE(27) + 0.2, LE(27) + 0.6)))
ev(L(25) - 0.2, "whoosh", 0.35); ev(W_(25, "indonesia") - 0.4, "pop", 0.4); ev(W_(25, "malaysia") - 0.4, "pop", 0.4)
ev(W_(25, "because") - 0.3, "whoosh", 0.3); ev(W_(25, "more") - 0.3, "glug", 0.45)
ev(L(26) - 0.3, "whoosh", 0.35); ev(W_(26, "buy") - 0.3, "pop", 0.45); ev(W_(26, "grow") - 0.3, "pop", 0.45); ev(W_(26, "cheaper") - 0.2, "ding", 0.4)
ev(L(27) - 0.3, "swish", 0.35); ev(W_(27, "dollars") - 0.3, "coins", 0.4); ev(W_(27, "weaker") - 0.3, "slowfall", 0.35); ev(W_(27, "costs") - 0.3, "error", 0.35)

# =========================================================== J  prices: the world reaches your kitchen (28-30)
ROUTES = (("id", 112.0, -2.0, "PALM", "indonesia"), ("my", 102.0, 3.5, "PALM", "malaysia"), ("ar", -64.0, -34.0, "SOYBEAN", "south"),
          ("ua", 31.0, 49.0, "SUNFLOWER", "ukraine"), ("ru", 45.0, 52.0, "SUNFLOWER", "russia"))
def scene_world(ctx, t):
    t28, t29, t30 = L(28), L(29), L(30)
    ctx.save(); cam(ctx, t, [(t28 - 0.4, 1.0, 960, 540), (t29, 1.0, 960, 560), (t30, 1.0, 960, 560), (W_(30, "ukraine"), 1.35, 1060, 400), (W_(30, "cooking") - 0.3, 1.35, 1060, 400), (W_(30, "cooking") + 0.4, 1.0, 960, 560)], wob=0.3)
    q_heading(ctx, t, t28, t29 + 0.1, 3, "What it means for prices")
    ma = P(t, t29 - 0.3, t29 + 0.4)
    if ma > 0:
        world_map(ctx, {"356": (P(t, t29, t29 + 0.5), AMBER)}, ma, 60, 220, 1800)
        ix, iy = proj(78, 21, 60, 220, 1800)
        for k, (code, lon, lat, nm, w_) in enumerate(ROUTES):
            sx, sy = proj(lon, lat, 60, 220, 1800)
            p = P(t, W_(29, "far") - 0.4 + k * 0.15, W_(29, "far") + 0.6 + k * 0.15)
            broken = (nm == "SUNFLOWER") and t > W_(30, "disrupted") - 0.3
            col = CORAL if broken else AMBER
            if p > 0:
                arrow(ctx, sx, sy, ix, iy, p, col, lw=5, head=16, curve=0.18 if k % 2 == 0 else -0.18, dash=broken)
                ctx.set_source_rgba(*col[:3], ma); ctx.arc(sx, sy, 9, 0, 6.283); ctx.fill()
        ua = P(t, W_(30, "ukraine") - 0.3, W_(30, "ukraine") + 0.2)
        if ua > 0:
            ux, uy = proj(31, 49, 60, 220, 1800)
            cross_mark(ctx, ux + 60, uy + 40, 40, P(t, W_(30, "disrupted") - 0.2, W_(30, "disrupted") + 0.3), CORAL)
            sunflower(ctx, ux - 70, uy + 60, 90, ua, t)
            chip(ctx, "2022: WAR IN UKRAINE", ux, uy - 60, ua, size=20, col=CORAL)
        ka = P(t, W_(29, "kitchen") - 0.3, W_(29, "kitchen") + 0.3)
        if ka > 0:
            kadhai(ctx, ix + 10, iy + 120, 150, ka, 0.6, t, hot=1.0)
            label(ctx, "YOUR KITCHEN", ix + 10, iy + 230, ka, 22, WHITE, 3)
        ra = P(t, W_(30, "cooking") - 0.3, W_(30, "cooking") + 0.3)
        if ra > 0:
            panel(ctx, 1200, 640, 560, 300, ra, r=22, accent=CORAL)
            label(ctx, "COOKING OIL PRICES IN INDIA", 1480, 690, ra, 20, MUTED, 3)
            pr = P(t, W_(30, "rose") - 0.6, W_(30, "rose") + 0.6)
            ctx.set_source_rgba(*CORAL[:3], ra); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            pts = [(1250, 880), (1330, 875), (1400, 870), (1460, 840), (1520, 770), (1580, 740), (1700, 730)]
            n = max(2, int(2 + pr * (len(pts) - 2)))
            ctx.move_to(*pts[0])
            for q_ in pts[1:n]: ctx.line_to(*q_)
            ctx.stroke()
            label(ctx, "ROSE", 1660, 800, P(t, W_(30, "rose") - 0.2, W_(30, "rose") + 0.2), 34, CORAL, 4)
    ctx.restore()
ev(L(28) - 0.3, "riser", 0.35); ev(L(29) - 0.2, "whoosh", 0.35)
for _k in range(5): ev(W_(29, "far") - 0.4 + _k * 0.15, "swish", 0.25)
ev(W_(29, "kitchen") - 0.3, "sizzle", 0.35); ev(W_(30, "ukraine") - 0.3, "whoosh", 0.35); ev(W_(30, "disrupted") - 0.2, "crack", 0.45)
ev(W_(30, "cooking") - 0.3, "error", 0.3); ev(W_(30, "rose") - 0.4, "riser", 0.35)

# =========================================================== K  the duty valve (31-35)
def duty_rig(ctx, t, opn, a, flow=1.0):
    """tanker on the left feeds a pipe; a DUTY valve in the middle; a kadhai on the right"""
    tanker(ctx, 20, 640, 0.6, a, t=t)
    ctx.save(); ctx.rectangle(-300, 0, 800, 1400); ctx.clip(); waves(ctx, 650, t, a); ctx.restore()
    pipe(ctx, 380, 1620, 600, 46, a, flow * mix(0.25, 1.0, opn), t)
    valve(ctx, 960, 600, 170, a, opn)
    kadhai(ctx, 1640, 560, 180, a, 0.6, t, hot=1.0)
    stove(ctx, 1640, 680, 200, a, 1.0, t)
def scene_duty(ctx, t):
    t31, t32, t33, t34, t35 = L(31), L(32), L(33), L(34), L(35)
    ctx.save(); cam(ctx, t, [(t31 - 0.4, 1.1, 960, 560), (t32, 1.0, 960, 540), (t33, 1.0, 960, 540), (t35, 1.0, 960, 540), (LE(35) + 0.6, 1.04, 960, 540)], wob=0.4)
    ra = 1 - P(t, t33 - 0.5, t33)
    if ra > 0:
        group(ctx)
        lo = P(t, W_(32, "lower") - 0.3, W_(32, "lower") + 0.5)
        hi_ = P(t, W_(32, "higher") - 0.3, W_(32, "higher") + 0.5)
        opn = 0.55 + 0.45 * lo - 0.75 * hi_
        duty_rig(ctx, t, opn, 1.0)
        da = P(t, W_(31, "taxes") - 0.4, W_(31, "taxes"))
        if da > 0:
            panel(ctx, 460, 180, 1000, 140, da, r=22, accent=AMBER)
            font(ctx, 30, "Black"); text(ctx, "IMPORT DUTY", 960, 235, A_(AMBER2, da), align="center", spacing=6)
            font(ctx, 28, "Bold"); text(ctx, "a tax on goods coming into the country", 960, 285, A_(WHITE, da), align="center")
        la = win(t, W_(32, "lower"), W_(32, "higher"), 0.3, 0.3)
        if la > 0:
            price_tag(ctx, 1640, 790, 220, 84, "₹", la, GREEN, WHITE, -0.1, 40)
            label(ctx, "LOWER DUTY: CHEAPER FOR FAMILIES", 960, 880, la, 30, hexc("7FD6A6"), 2)
        ha = P(t, W_(32, "higher") - 0.3, W_(32, "higher"))
        if ha > 0:
            field(ctx, 100, 730, 320, 80, ha, FIELDG, 4)
            figure(ctx, 470, 810, 50, AMBER, ha)
            shield(ctx, 470, 470, 90, ha * P(t, W_(32, "protect") - 0.2, W_(32, "protect") + 0.3))
            label(ctx, "HIGHER DUTY: PROTECTS INDIAN FARMERS", 960, 880, ha, 30, AMBER2, 2)
        ungroup(ctx, ra)
    ba = P(t, t33 - 0.4, t33 + 0.3)
    if ba > 0:
        group(ctx)
        label(ctx, "EFFECTIVE IMPORT DUTY, OUT OF EVERY ₹100 OF VALUE", 960, 210, 1.0, 26, AMBER2, 3)
        rows = (("CRUDE PALM, SOYBEAN, SUNFLOWER", 5.5, 16.5, "5.5", "16.5", 33, "five", "sixteen"),
                ("REFINED OILS", 13.75, 35.75, "ABOUT 14", "ABOUT 36", 34, "fourteen", "thirty"))
        for k, (nm, v0, v1, s0, s1, ln, w0, w1) in enumerate(rows):
            y = 420 + k * 280
            q0 = P(t, W_(ln, w0) - 0.4, W_(ln, w0) + 0.5, eo3); q1 = P(t, W_(ln, w1) - 0.4, W_(ln, w1) + 0.9, eo3)
            ra_ = P(t, L(ln) - 0.2, L(ln) + 0.3)
            if ra_ <= 0: continue
            label(ctx, nm, 180, y - 60, ra_, 28, WHITE, 3, align="left")
            sc = 1300 / 40.0
            ctx.set_source_rgba(1, 1, 1, 0.07 * ra_); rrect(ctx, 180, y - 30, 1300, 70, 12); ctx.fill()
            if q0 <= 0: continue
            w_ = (v0 + (v1 - v0) * q1) * sc * q0
            ctx.set_source_rgba(*mixc(SLATE, AMBER, q1)[:3], 1); rrect(ctx, 180, y - 30, max(w_, 1), 70, 12); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(3); ctx.set_dash([8, 8])
            ctx.move_to(180 + v0 * sc, y - 46); ctx.line_to(180 + v0 * sc, y + 56); ctx.stroke(); ctx.set_dash([])
            font(ctx, 44, "Black")
            text(ctx, s1 if q1 > 0.5 else s0, 180 + w_ + 24, y + 18, A_(AMBER2 if q1 > 0.5 else WHITE, 1), align="left")
        ca = P(t, W_(35, "both") - 0.4, W_(35, "both"))
        if ca > 0:
            for k in range(2):
                x = 1800; y = 420 + k * 280
                ctx.save(); ctx.translate(x, y); ctx.rotate((t - t35) * 4.0 * (1 if k == 0 else -1))
                ctx.set_source_rgba(*AMBER[:3], ca); ctx.set_line_width(8)
                ctx.arc(0, 0, 38, 0, 4.8); ctx.stroke(); ctx.restore()
            label(ctx, "CHANGED MANY TIMES, BOTH WAYS", 960, 880, ca, 28, WHITE, 3)
        ungroup(ctx, ba)
    ctx.restore()
    src_tag(ctx, SRC_PIB, P(t, t33, t33 + 0.4) * (1 - P(t, t35 - 0.3, t35)))
def shield(ctx, cx, cy, s, a, col=GREEN):
    if a <= 0: return
    ctx.move_to(cx, cy - s * 0.6); ctx.curve_to(cx + s * 0.35, cy - s * 0.45, cx + s * 0.5, cy - s * 0.5, cx + s * 0.5, cy - s * 0.5)
    ctx.curve_to(cx + s * 0.5, cy + s * 0.1, cx + s * 0.3, cy + s * 0.45, cx, cy + s * 0.62)
    ctx.curve_to(cx - s * 0.3, cy + s * 0.45, cx - s * 0.5, cy + s * 0.1, cx - s * 0.5, cy - s * 0.5)
    ctx.curve_to(cx - s * 0.5, cy - s * 0.5, cx - s * 0.35, cy - s * 0.45, cx, cy - s * 0.6); ctx.close_path()
    ctx.set_source_rgba(*col[:3], 0.18 * a); ctx.fill_preserve(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(8); ctx.stroke()
ev(L(31) - 0.2, "whoosh", 0.35); ev(L(31) + 0.2, "oilpour", 0.3); ev(W_(31, "taxes") - 0.3, "pop", 0.45)
ev(W_(32, "lower") - 0.3, "valve", 0.5); ev(W_(32, "higher") - 0.3, "valve", 0.5); ev(W_(32, "protect") - 0.2, "chime", 0.3)
ev(L(33) - 0.3, "swish", 0.35); ev(W_(33, "five") - 0.4, "slide", 0.35); ev(W_(33, "sixteen") - 0.4, "tick", 0.4)
ev(W_(34, "fourteen") - 0.4, "slide", 0.35); ev(W_(34, "thirty") - 0.4, "tick", 0.4); ev(W_(35, "both") - 0.4, "valve", 0.45)

# =========================================================== L  a hard balance (36-37)
def scene_balance(ctx, t):
    t36, t37 = L(36), L(37)
    ctx.save(); cam(ctx, t, [(t36 - 0.4, 1.06, 960, 560), (t37, 1.0, 960, 540), (W_(37, "if", 1), 1.0, 960, 540), (LE(37) + 0.6, 1.03, 960, 540)], wob=0.4)
    lo = P(t, W_(37, "low") - 0.4, W_(37, "low") + 0.3) * (1 - P(t, W_(37, "if", 1) - 0.4, W_(37, "if", 1)))
    hi_ = P(t, W_(37, "high") - 0.4, W_(37, "high") + 0.3)
    opn = 0.55 + 0.45 * lo - 0.8 * hi_
    ga = P(t, t36 - 0.3, t36 + 0.3)
    ground(ctx, 860, ga, SOIL)
    # farmer on the left with an oilseed field
    wilt = lo
    field(ctx, 120, 760, 460, 80, ga, mixc(FIELDG, hexc("6B5A3A"), wilt), 4)
    for k in range(5):
        if wilt < 0.9: mustard(ctx, 170 + k * 90, 790, 150 * (1 - 0.6 * wilt), ga * (1 - wilt * 0.8), t)
    figure(ctx, 660, 860, 82, AMBER, ga)
    label(ctx, "FARMERS", 380, 925, ga, 30, WHITE, 3)
    # family on the right with a price tag
    for k in range(3): figure(ctx, 1370 + k * 130, 860, 78 - 14 * (k == 2), AMBER2 if k else AMBER, ga, female=(k == 1))
    label(ctx, "FAMILIES", 1500, 925, ga, 30, WHITE, 3)
    pq = 1.0 + 0.5 * hi_
    ctx.save(); ctx.translate(1490, 520); SC(ctx, pq); ctx.translate(-1490, -520)
    price_tag(ctx, 1490, 520, 220, 86, "₹", ga, mixc(AMBER, CORAL, hi_), WHITE, -0.1, 44)
    ctx.restore()
    # the valve in the middle
    pipe(ctx, 760, 1160, 640, 40, ga, mix(0.3, 1.0, opn), t)
    valve(ctx, 960, 640, 160, ga, opn)
    label(ctx, "CHEAP OIL FOR FAMILIES  vs  FAIR PRICES FOR FARMERS", 960, 240, win(t, W_(36, "cheap"), t37 + 0.2, 0.3, 0.3), 32, AMBER2, 2)
    la = win(t, W_(37, "low"), W_(37, "if", 1), 0.3, 0.3)
    if la > 0:
        chip(ctx, "DUTY TOO LOW", 960, 300, la, size=30, col=CORAL)
        label(ctx, "FARMERS MAY STOP GROWING OILSEEDS", 960, 380, la * P(t, W_(37, "stop") - 0.3, W_(37, "stop")), 30, WHITE, 2)
    ha = P(t, W_(37, "high") - 0.3, W_(37, "high"))
    if ha > 0:
        chip(ctx, "DUTY TOO HIGH", 960, 300, ha, size=30, col=CORAL)
        label(ctx, "FAMILIES PAY MORE AT THE SHOP", 960, 380, ha * P(t, W_(37, "pay") - 0.3, W_(37, "pay")), 30, WHITE, 2)
    ctx.restore()
ev(L(36) - 0.2, "whoosh", 0.35); ev(W_(37, "low") - 0.4, "valve", 0.45); ev(W_(37, "stop") - 0.2, "fall", 0.35)
ev(W_(37, "high") - 0.4, "valve", 0.45); ev(W_(37, "pay") - 0.2, "error", 0.3)

# =========================================================== M  the mission (38-41)
def scene_mission(ctx, t):
    t38, t39, t40, t41 = L(38), L(39), L(40), L(41)
    ctx.save(); cam(ctx, t, [(t38 - 0.4, 1.0, 960, 540), (t39, 1.0, 960, 540), (t40, 1.0, 960, 560), (t41, 1.0, 960, 540), (LE(41) + 0.6, 1.04, 960, 560)], wob=0.4)
    ma = 1 - P(t, t40 - 0.5, t40)
    if ma > 0:
        group(ctx)
        chip(ctx, "NATIONAL MISSION ON EDIBLE OILS", 960, 210, P(t, W_(38, "national") - 0.3, W_(38, "national")), size=30)
        label(ctx, "GROW MORE AT HOME", 960, 290, P(t, W_(38, "grow") - 0.3, W_(38, "grow")), 30, hexc("7FD6A6"), 4)
        g = P(t, W_(38, "grow") - 0.3, LE(39), eio)
        oil_can(ctx, 480, 900, 200 * mix(1.0, 1.25, g), 260 * mix(1.0, 1.25, g), P(t, t38, t38 + 0.4), 0.9, label="HOME", col=HOME, sub="INDIAN FIELDS")
        oq = P(t, W_(39, "seven") - 0.5, W_(39, "seven") + 0.5)
        if oq > 0:
            label(ctx, "OILSEEDS GROWN, TARGET FOR 2030-31", 700, 380, clamp(oq * 2), 24, MUTED, 3)
            label(ctx, "ALMOST", 600, 470, clamp(oq * 2), 26, MUTED, 4, align="right")
            odo(ctx, "7", 660, 520, 130, AMBER2, oq)
            label(ctx, "CRORE TONNES", 730, 500, clamp(oq * 2), 40, WHITE, 2, align="left")
        unit_grid(ctx, 1100, 400, 34, 72, P(t, W_(39, "seventy") - 0.8, W_(39, "seventy") + 0.6), ABROAD, HOME, lit=P(t, W_(39, "seventy") - 0.3, W_(39, "seventy") + 0.8))
        odo(ctx, "72", 1650, 600, 110, hexc("7FD6A6"), P(t, W_(39, "seventy") - 0.3, W_(39, "seventy") + 0.4))
        label(ctx, "OF EVERY 100 LITRES", 1650, 660, P(t, W_(39, "litres") - 0.3, W_(39, "litres")), 20, WHITE, 2)
        ungroup(ctx, ma)
    fa = P(t, t40 - 0.4, t40 + 0.3) * (1 - P(t, t41 - 0.5, t41))
    if fa > 0:
        group(ctx)
        label(ctx, "EMPTY FIELDS AFTER THE RICE AND POTATO HARVEST", 960, 220, 1.0, 30, AMBER2, 3)
        gr = P(t, W_(40, "empty") + 0.2, LE(40) + 0.3)
        for r_ in range(2):
            for c_ in range(4):
                k = r_ * 4 + c_
                x = 260 + c_ * 370 + r_ * 60; y = 380 + r_ * 280
                q = clamp(gr * 10 - k * 0.8)
                field(ctx, x, y, 320, 160, 1.0, mixc(hexc("6B5A3A"), FIELDG, q), 5)
                if q > 0.3:
                    for j in range(4): mustard(ctx, x + 40 + j * 80, y + 150, 110 * q, q, t + k)
        label(ctx, "ABOUT 40 LAKH HECTARES", 960, 960, P(t, W_(40, "forty") - 0.3, W_(40, "forty")), 40, WHITE, 2)
        ungroup(ctx, fa)
    ka = P(t, t41 - 0.4, t41 + 0.3)
    if ka > 0:
        group(ctx)
        kitchen(ctx)
        gs = P(t, W_(41, "bigger") - 0.6, LE(41) + 0.4, eio)
        kadhai_set(ctx, t, 0.9, 0.85, 0.0, 0.0, 0.6, 1.0, home_scale=mix(1.0, 1.32, gs), hot=1.0, hi_home=gs)
        for k, (s, w_) in enumerate((("MORE LAND", "land"), ("BETTER SEEDS", "seeds"), ("HIGHER YIELDS", "yields"))):
            q = P(t, W_(41, w_) - 0.3, W_(41, w_) + 0.3, eback)
            if q <= 0: continue
            x = 560 + k * 400
            ctx.save(); ctx.translate(x, 260); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -260)
            chip(ctx, s, x, 260, 1.0, size=30, col=GREEN); ctx.restore()
        ungroup(ctx, ka)
    ctx.restore()
    src_tag(ctx, SRC_PIB, P(t, t38, t38 + 0.4) * (1 - P(t, t41 - 0.3, t41)))
ev(L(38) - 0.3, "riser", 0.35); ev(W_(38, "national") - 0.3, "pop", 0.45); ev(W_(38, "grow") - 0.2, "rise", 0.35)
ev(W_(39, "seven") - 0.5, "tick", 0.4); ev(W_(39, "seventy") - 0.6, "fill", 0.35); ev(W_(39, "seventy") - 0.2, "chime", 0.35)
ev(L(40) - 0.3, "whoosh", 0.35); ev(W_(40, "empty") + 0.2, "wind", 0.3); ev(W_(40, "forty") - 0.3, "pop", 0.4)
ev(L(41) - 0.3, "swish", 0.35)
for _w in ("land", "seeds", "yields"): ev(W_(41, _w) - 0.3, "pop", 0.45)
ev(W_(41, "bigger") - 0.4, "tin", 0.4)

# =========================================================== N  recap (42-45)
def scene_recap(ctx, t):
    t42, t43, t44, t45 = L(42), L(43), L(44), L(45)
    ctx.save(); cam(ctx, t, [(t42 - 0.4, 1.04, 960, 560), (t43, 1.0, 960, 540), (LE(45) + 0.6, 1.02, 960, 540)], wob=0.3)
    headline(ctx, "Let us put it together", 200, t, t42 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t43 - 0.3, t43))
    cards = (("TWO CANS, ONE KADHAI", "One from home, a bigger one from abroad", 43),
             ("DEMAND GREW FASTER", "Incomes rose; home production grew more slowly", 44),
             ("CHEAPER, BUT TIED", "Imports keep oil affordable, but tie our kitchens to the world", 45))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=AMBER)
        if k == 0:
            stove(ctx, x, y + 40, 200, 1.0, 1.0, t); kadhai(ctx, x, y - 50, 170, 1.0, 0.6, t)
            oil_can(ctx, x - 160, y + 40, 70, 90, 1.0, 0.9, col=HOME); oil_can(ctx, x + 150, y + 40, 100, 130, 1.0, 0.9, col=ABROAD, mirror=True)
        elif k == 1:
            for j, (h_, col) in enumerate(((210, AMBER), (120, HOME))):
                gx = x - 70 + j * 140
                ctx.set_source_rgba(*col[:3], 1); rrect(ctx, gx - 45, y + 40 - h_, 90, h_, 10); ctx.fill()
            label(ctx, "NEED", x - 70, y + 80, 1.0, 20, WHITE, 2); label(ctx, "HOME", x + 70, y + 80, 1.0, 20, WHITE, 2)
        else:
            tanker(ctx, x - 190, y - 40, 0.55, 1.0, t=t)
            ctx.set_source_rgba(*SEA[:3], 1); rrect(ctx, x - 220, y - 30, 440, 40, 10); ctx.fill()
            price_tag(ctx, x, y + 50, 200, 76, "₹", 1.0, AMBER, INK, -0.1, 40)
        font(ctx, 30, "Black"); text(ctx, big, x, y + 150, A_(AMBER2, 1), align="center", spacing=1)
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 195, 420, 32, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(42) - 0.3, "riser", 0.35)
for _l in (43, 44, 45): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== O  take-away (46-47)
def scene_take(ctx, t):
    t46, t47 = L(46), L(47)
    ha = P(t, t46 - 0.1, t46 + 0.3) * (1 - P(t, t47 - 0.4, t47))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t46 - 0.5, 1.0, 960, 540), (t47, 1.02, 960, 540)], wob=0.4)
        headline(ctx, "One thing to take with you", 540, t, t46, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t47 - 0.2, t47 + 0.4)
    if pa > 0:
        sx, sy = proj(108, 0, 60, 240, 1800); ix, iy = proj(78, 19, 60, 240, 1800)
        mx, my = (sx + ix) / 2, (sy + iy) / 2
        ctx.save(); cam(ctx, t, [(t47 - 0.2, 2.2, mx, my), (W_(47, "trip") + 1.2, 1.9, mx, my), (LE(47) + 1, 1.5, mx - 40, my - 30)], wob=0.3)
        world_map(ctx, {"356": (pa, AMBER), "360": (0.6 * pa, BLUE), "458": (0.6 * pa, BLUE)}, 0.8 * pa, 60, 240, 1800)
        tr = P(t, W_(47, "trip") - 0.6, W_(47, "trip") + 1.2, eio)
        arrow(ctx, sx, sy, ix, iy, tr, AMBER, lw=4, head=12, curve=0.3, dash=True)
        if 0 < tr < 1:
            bx = mix(sx, ix, tr); by = mix(sy, iy, tr)
            tanker(ctx, bx - 30, by + 6, 0.09, pa, t=t)
        ka = P(t, W_(47, "half") - 0.4, W_(47, "half"))
        if ka > 0:
            stove(ctx, ix, iy + 62, 70, ka, 1.0, t); kadhai(ctx, ix, iy + 22, 60, ka, 0.6, t, hot=1.0)
        ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "NEXT TIME YOU BUY COOKING OIL", W / 2, 180, A_(AMBER2, pa), align="center", spacing=6)
        la = pa * P(t, W_(47, "half") - 0.4, W_(47, "half"))
        if la > 0:
            bubble(ctx, 360, 790, 1200, 150, la)
            label(ctx, "MORE THAN HALF OF INDIA'S", 960, 845, la, 34, WHITE, 2)
            label(ctx, "COOKING OIL CROSSED AN OCEAN", 960, 905, pa * P(t, W_(47, "ocean") - 0.4, W_(47, "ocean")), 44, AMBER2, 2)
ev(L(46) - 0.3, "riser", 0.4); ev(L(47) - 0.1, "whoosh", 0.3); ev(W_(47, "trip") - 0.5, "water", 0.3); ev(W_(47, "trip") - 0.3, "shiphorn", 0.3)
ev(W_(47, "ocean") - 0.3, "chime", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(47) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Press Information Bureau, National Mission on Edible Oils (Dec 2025). Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(47) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(47) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_kadhai, "oil", 1.2), (L(8) - 0.3, scene_q, "cut", 0.18), (L(10) - 0.6, scene_use, "oil", 1.2),
    (L(15) - 0.4, scene_taste, "wipe", 0.55), (L(17) - 0.4, scene_home, "whip", 0.4), (L(20) - 0.6, scene_seeds, "oil", 1.2),
    (L(22) - 0.4, scene_yield, "wipe", 0.55), (L(25) - 0.4, scene_palm, "whip", 0.4), (L(28) - 0.6, scene_world, "oil", 1.2),
    (L(31) - 0.4, scene_duty, "zoom", 0.6), (L(36) - 0.4, scene_balance, "wipe", 0.55), (L(38) - 0.4, scene_mission, "whip", 0.4),
    (L(42) - 0.4, scene_recap, "wipe", 0.55), (L(46) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "A kadhai and two cans"), (L(8), "Three questions"), (L(10), "How much oil we use"),
            (L(20), "Why India imports so much"), (L(28), "What it means for prices"), (L(38), "The plan to grow more"),
            (L(42), "Recap"), (L(46), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(47) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(20)), (L(20), L(28)), (L(28), L(42))]
QLAB = ("HOW MUCH", "WHY IMPORT", "PRICES")
TRACK_END = L(42)
TRACK_HIDE = [(L(16) - 0.4, L(17) - 0.3), (L(10) - 0.6, L(11) + 0.2), (L(20) - 0.6, L(21) - 0.2), (L(28) - 0.6, L(29) + 0.1), (L(31) - 0.4, L(33) - 0.2), (L(36) - 0.4, L(38) - 0.3)]
LEAKS = [L(3) - 0.6, L(15) - 0.4, L(28) - 0.6, L(42) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(42), L(42) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "fifty"), W_(1, "one"), W_(17, "one"), W_(23, "one"), W_(33, "sixteen"), W_(39, "seven")]
AUD = dict(drops=[L(1) - 0.4, L(2) - 0.4, W_(17, "one") - 0.5, W_(30, "ukraine") - 0.5, W_(39, "seventy") - 0.5],
           progB=[(L(28), L(38))], progC=L(42), intro=L(3),
           beat=[(L(10) + 0.4, L(15) - 0.4), (L(20) + 0.4, L(25) - 0.4), (L(31) + 0.4, L(35) - 0.4), (L(43), L(46) - 0.4)],
           bass0=L(3) + 0.4, take=L(46),
           arp=[(L(3) + 0.4, L(7) - 0.4), (L(38), L(41) - 0.4), (LE(47) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(43) + 0.2], outro=LE(47) + 0.9)
