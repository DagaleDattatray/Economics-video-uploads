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
from obj7 import light_leak, figure, paint_blur, bus
from obj6 import hourglass
from obj18 import SCy, train
from obj41 import village_land, hut
from obj42 import *
SRC_P = "Source: PIB backgrounder on older persons (28 Oct 2025)"
SRC_O = "Source: PIB (28 Oct 2025), old age pension scheme"
SRC_E = "Source: Ministry of Labour, via PIB (2 Mar 2026)"
SRC_A = "Source: PFRDA (25 Jul 2025) and APY chart via PIB"
SRC_N = "All India Radio News (22 Apr and 8 May 2026), as reported"
GOOD = hexc("7BD389")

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
    if a <= 0: return
    for k in range(100):
        r, c = divmod(k, 10)
        q = clamp((p * 120 - k) / 20)
        if q <= 0: continue
        col = mixc(col_lo, col_hi, clamp(lit * 1.4 - k / 140)) if k < n_hi else col_lo
        sz = cell * mix(0.4, 1.0, eo3(q))
        cx_ = x + c * (cell + gap) + cell / 2; cy_ = y + r * (cell + gap) + cell / 2
        ctx.set_source_rgba(*col[:3], a * q); rrect(ctx, cx_ - sz / 2, cy_ - sz / 2, sz, sz, cell * 0.18); ctx.fill()

LIN = lambda x: x
BLUE = hexc("5AA9E6")
RED = hexc("E8625D")


def stage(ctx, a=1.0, floor=0, grid=0.0):
    """dark stage with a warm glow from above; grid adds faint lines"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("0F1D36")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *LEAF_L[:3], 0.06 * a); sp.add_color_stop_rgba(1, *LEAF_L[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if grid > 0:
        ctx.set_source_rgba(*BLUE[:3], 0.05 * grid * a); ctx.set_line_width(1)
        for x in range(-400, W + 400, 60): ctx.new_path(); ctx.move_to(x, -400); ctx.line_to(x, H + 400); ctx.stroke()
        for y in range(-400, H + 400, 60): ctx.new_path(); ctx.move_to(-400, y); ctx.line_to(W + 400, y); ctx.stroke()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def coin(ctx, x, y, r, a=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*mixc(AMBER, hexc("6B4A10"), 0.35)[:3], a); ctx.arc(x, y + r * 0.12, r, 0, 6.283); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    font(ctx, int(r * 1.1), "Black"); rtext(ctx, "₹", x, y + r * 0.38, A_(INK, 0.75 * a), align="center")


def orchard(ctx, t, a=1.0, horizon=600, green=1.0, sun=(1500, 200)):
    """an open green field at golden hour for the mango tree"""
    if a <= 0: return
    village_land(ctx, t, a, horizon, green=green, heat=0.0, sun=sun)


def crowd(ctx, cx, base, n, per_row, gap, s, p, a, col, cane=True):
    """n small figures in rows of per_row, the front row at base; p 0..1 pops them in"""
    rows = (n + per_row - 1) // per_row
    for r in range(rows - 1, -1, -1):
        cnt = min(per_row, n - r * per_row)
        x0 = cx - (cnt - 1) * gap / 2 + (gap * 0.25 if r % 2 else 0)
        for k in range(cnt):
            idx = r * per_row + k
            q = clamp(p * n * 1.2 - idx)
            if q <= 0: continue
            ctx.save(); ctx.translate(x0 + k * gap, base - r * s * 1.1); SC(ctx, eback(q)); ctx.translate(-(x0 + k * gap), -(base - r * s * 1.1))
            figure(ctx, x0 + k * gap, base - r * s * 1.1, s, mixc(col, hexc("0A1224"), 0.25 * r), a, female=(idx % 2 == 1), prop=("cane" if cane and idx % 3 == 0 else None))
            ctx.restore()


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    seven = W_(1, "one") - 0.2
    ctx.save(); cam(ctx, t, [(0, 1.12, 560, 640), (W_(0, "ten") + 0.6, 1.08, 600, 640), (t1 + 0.3, 1.0, 960, 560),
                             (seven - 0.4, 1.0, 960, 560), (seven + 0.6, 1.06, 960, 560), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 0, grid=0.8)
    ground(ctx, 820, 1.0)
    sa = P(t, seven - 0.3, seven + 0.3)
    da = P(t, t2 - 0.3, t2 + 0.3)
    group(ctx)
    crowd(ctx, 520, 800, 10, 5, 62, 26, P(t, t0 + 0.05, W_(0, "ten") + 0.6), 1.0, OLDC)
    crowd(ctx, 1340, 800, 23, 8, 62, 26, P(t, W_(1, "twenty", 1) - 0.3, W_(1, "crore") + 0.4, LIN), 1.0, AMBER2)
    odo(ctx, "10 CRORE", 520, 560, 60, WHITE, P(t, W_(0, "ten") - 0.1, W_(0, "crore") + 0.4))
    odo(ctx, "23 CRORE", 1340, 480, 66, AMBER2, P(t, W_(1, "twenty", 1) + 0.1, W_(1, "crore") + 0.4))
    label(ctx, "AGED 60 OR ABOVE, 2011", 520, 875, P(t, t0 + 0.1, t0 + 0.6), 28, MUTED, 3)
    label(ctx, "2036, EXPECTED", 1340, 875, P(t, t1 - 0.2, t1 + 0.3), 28, MUTED, 3)
    ga = P(t, W_(1, "twenty", 1) + 0.6, W_(1, "crore") + 0.2, eback)
    if ga > 0:
        arrow(ctx, 680, 520, 1130, 450, clamp(ga), AMBER, 7, curve=-0.25)
    ungroup(ctx, 1 - 0.95 * max(sa, da))
    ia = sa * (1 - da)
    if ia > 0:
        group(ctx)
        for k in range(7):
            x = 960 + (k - 3) * 140
            q = P(t, seven - 0.2 + k * 0.05, seven + 0.2 + k * 0.05, eback)
            ctx.save(); ctx.translate(x, 760); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -760)
            figure(ctx, x, 760, 60, AMBER if k == 3 else hexc("3D5A88"), 1.0, female=(k % 2 == 0), prop=("cane" if k == 3 else None))
            ctx.restore()
        if t > seven:
            glow(ctx, 960, 640, 160, AMBER, 0.25 * P(t, seven + 0.3, seven + 0.8))
        chip(ctx, "ABOUT 1 IN EVERY 7 INDIANS, BY 2036", 960, 420, P(t, W_(1, "seven") - 0.3, W_(1, "seven")), col=AMBER, size=40, fill=0.95, tcol=INK)
        ungroup(ctx, ia)
    if da > 0:
        group(ctx)
        elder(ctx, 820, 700, 90, 1.0, OLDC, sit=0.0, bob=0)
        coin(ctx, 1060, 520, 46, P(t, W_(2, "pay") - 0.3, W_(2, "pay"), eback))
        font(ctx, 120, "Black"); text(ctx, "?", 1160, 560, A_(AMBER2, P(t, W_(2, "who") - 0.2, W_(2, "who") + 0.2)), align="center")
        mango_tree(ctx, 1280, 700, 90, P(t, W_(2, "pension") - 0.4, LE(2) + 0.2), 1.0, t, 0.6 * P(t, W_(2, "work", 1) - 0.2, LE(2)))
        ungroup(ctx, da)
    ctx.restore()
    qchips(ctx, t, [("WHO WILL PAY?", W_(2, "who")), ("HOW DOES A PENSION WORK?", W_(2, "how") - 0.1)], 840, a=da)
    src_tag(ctx, SRC_P, P(t, W_(0, "ten"), W_(0, "ten") + 0.5) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "riser", 0.25)
for _k in range(4): ev(W_(0, "ten") - 0.3 + _k * 0.18, "pop", 0.3)
for _k in range(8): ev(W_(1, "twenty", 1) - 0.3 + _k * 0.14, "pop", 0.25)
ev(W_(0, "ten") - 0.1, "tick", 0.3); ev(W_(1, "twenty", 1) + 0.1, "tick", 0.3)
ev(W_(1, "one") - 0.4, "impact", 0.5); SHAKE.append((W_(1, "one") - 0.3, 0.5))
ev(W_(2, "who") - 0.2, "pop", 0.35); ev(W_(2, "how") - 0.2, "pop", 0.35); ev(W_(2, "pension") - 0.4, "sprout", 0.35)


# =========================================================== B  the mango tree (3-8)
TX, TB, TS = 960, 820, 250
YX = 700      # the young planter
def scene_tree(ctx, t):
    T = {i: L(i) for i in range(3, 9)}
    rw0, rw1 = T[4] - 0.2, T[4] + 1.0
    ctx.save(); cam(ctx, t, [(T[3] - 0.6, 1.12, 960, 520), (LE(3) + 0.3, 1.0, 960, 540), (T[4] + 1.2, 1.0, 960, 540),
                             (W_(4, "young") + 0.4, 1.12, 820, 640), (LE(5), 1.12, 840, 640), (W_(6, "grows") + 0.2, 1.02, 960, 560),
                             (LE(6), 1.0, 960, 540), (T[7] + 0.6, 1.0, 960, 540), (T[8], 1.0, 960, 540), (LE(8) + 0.4, 1.0, 960, 560)], wob=0.35)
    orchard(ctx, t, 1.0, 600, 1.0, sun=(1250, 250))
    # growth: grown at first, rewound to a sapling, then years of slow care, then decades
    if t < rw0: g = 1.0
    elif t < rw1: g = mix(1.0, 0.0, P(t, rw0, rw1, eio))
    elif t < T[5]: g = 0.04 * P(t, W_(4, "small") - 0.3, W_(4, "sapling") + 0.2)
    elif t < T[6]: g = mix(0.04, 0.2, P(t, W_(5, "years") - 0.3, LE(5), LIN))
    else: g = mix(0.2, 1.0, P(t, W_(6, "slowly") - 0.2, W_(6, "later") + 0.3, eio))
    fr = 1.0 if t < rw0 else P(t, W_(6, "fruit") - 0.4, W_(6, "fruit") + 0.8, LIN)
    sh = 1.0 if t < rw0 else P(t, W_(6, "shade") - 0.4, W_(6, "shade") + 0.4)
    two = P(t, T[8] - 0.2, T[8] + 0.6, eio)
    tx = mix(TX, 700, two)
    mango_tree(ctx, tx, TB, TS, g, 1.0, t, fr, sh)
    # the young planter, with a watering can in the first years
    ya = P(t, T[4] + 0.6, W_(4, "someone")) * (1 - P(t, W_(6, "decades") - 0.2, W_(6, "decades") + 0.4))
    if ya > 0:
        wk = P(t, T[4] + 0.6, W_(4, "someone") + 0.2)
        x = mix(YX - 300, YX, eo3(wk))
        figure(ctx, x, TB, 70, YOUNGC, ya, bob=3 * math.sin(t * 9) * (1 - wk) if wk < 1 else 0)
        pr = P(t, T[5] - 0.2, T[5] + 0.3) * (1 - P(t, LE(5) - 0.1, LE(5) + 0.3))
        watering_can(ctx, x + 85, TB - 120, 52, ya * pr, tilt=0.45 * pr, pour=pr, t=t)
    # an older person resting in the shade later on
    ea = P(t, W_(6, "shade") - 0.3, W_(6, "shade") + 0.4) * (1 - two)
    elder(ctx, TX + 150, TB, 62, ea, OLDC, sit=1.0, bob=1.5 * math.sin(t * 1.4))
    # second tree for "planted later"
    if two > 0:
        mango_tree(ctx, 1320, TB, TS * 0.8, 0.32 * P(t, W_(8, "longer") - 0.4, W_(8, "grow") + 0.3), two, t)
        label(ctx, "PLANTED EARLY", 700, TB + 55, P(t, W_(8, "earlier") - 0.2, W_(8, "earlier") + 0.3), 30, AMBER2, 3)
        label(ctx, "PLANTED LATE", 1320, TB + 55, P(t, W_(8, "longer") - 0.3, W_(8, "longer") + 0.2), 30, MUTED, 3)
    ctx.restore()
    if rw0 - 0.1 < t < rw1 + 0.1:
        rewind_fx(ctx, P(t, rw0, rw1, LIN), win(t, rw0 + 0.15, rw1, 0.15, 0.2))
    if T[5] - 0.2 < t < T[6] + 2.5:
        yr = 1 + int(4 * P(t, W_(5, "years") - 0.2, LE(5), LIN)) if t < T[6] else 5 + int(35 * P(t, W_(6, "slowly"), W_(6, "later") + 0.2, LIN))
        chip(ctx, f"YEAR {yr}", 1500, 300, win(t, T[5] + 0.1, T[6] + 2.5), col=WHITE, size=34, fill=0.9, tcol=INK)
    chip(ctx, "ALMOST NOTHING BACK", 1500, 380, win(t, W_(5, "nothing"), T[6] + 0.2), col=RED, size=32, fill=0.95, tcol=INK)
    chip(ctx, "DECADES LATER", 1500, 380, win(t, W_(6, "decades"), T[7] + 0.1), col=GOOD, size=34, fill=0.95, tcol=INK)
    chip(ctx, "SHADE AND FRUIT", 1500, 450, win(t, W_(6, "fruit"), T[7] + 0.1), col=AMBER, size=32, fill=0.95, tcol=INK)
    chip(ctx, "PLANTED IN THE WORKING YEARS", 420, 300, win(t, W_(7, "planted"), T[8] - 0.1), col=AMBER2, size=30, fill=0.95, tcol=INK)
    chip(ctx, "FEEDS YOU IN OLD AGE", 1500, 300, win(t, W_(7, "feed"), T[8] - 0.1), col=GOOD, size=30, fill=0.95, tcol=INK)
    chip(ctx, "A PENSION = A MANGO TREE", 960, 190, win(t, W_(7, "pension"), T[8] - 0.1), col=AMBER, size=36, fill=0.95, tcol=INK)
    chip(ctx, "MORE YEARS TO GROW", 700, 200, win(t, W_(8, "longer"), LE(8) + 0.6), col=GOOD, size=32, fill=0.95, tcol=INK)
    example_tag(ctx, P(t, T[3], T[3] + 0.4))
ev(L(3) - 0.2, "leaf", 0.35); ev(L(4) - 0.2, "rewind", 0.5)
ev(L(4) + 0.6, "walk", 0.3); ev(W_(4, "sapling") - 0.3, "soil", 0.4); ev(W_(4, "sapling"), "sprout", 0.35)
ev(L(5) - 0.1, "pour", 0.35); ev(W_(5, "nothing") - 0.2, "blip", 0.3)
ev(W_(6, "slowly") - 0.2, "rise", 0.35); ev(W_(6, "decades") - 0.2, "tick", 0.3); ev(W_(6, "shade") - 0.3, "leaf", 0.35)
for _k in range(4): ev(W_(6, "fruit") - 0.3 + _k * 0.2, "plip", 0.3)
ev(W_(7, "pension") - 0.3, "pop", 0.4); ev(W_(7, "planted") - 0.3, "pop", 0.3); ev(W_(7, "feed") - 0.3, "pop", 0.3)
ev(L(8) - 0.2, "whoosh", 0.3); ev(W_(8, "longer") - 0.3, "sprout", 0.3)


# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9, t10 = L(9), L(10)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (LE(10) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.6)
    headline(ctx, "So, three questions", 300, t, t9, 64, WHITE, hi={2})
    items = (("Why does India need more pensions?", "why", W_(10, "why")), ("What kinds of pension exist?", "kinds", W_(10, "what")),
             ("Why does starting early matter?", "early", W_(10, "why", 1)))
    for k, (s, kind, tt) in enumerate(items):
        q = P(t, tt - 0.3, tt + 0.2, eback)
        if q <= 0: continue
        x = 440 + k * 520; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        panel(ctx, x - 230, y - 200, 460, 400, 1.0, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"QUESTION {k + 1}", x, y - 150, A_(AMBER2, 1), align="center", spacing=5)
        if kind == "why":
            figure(ctx, x - 40, y + 70, 40, OLDC, 1.0, prop="cane"); figure(ctx, x + 40, y + 70, 40, OLDC, 1.0, female=True, prop="cane")
        elif kind == "kinds":
            for j in range(3): mango_tree(ctx, x - 120 + j * 120, y + 70, 48, 0.85, 1.0, t)
        else:
            hourglass(ctx, x, y - 10, 60, 0.5 + 0.5 * math.sin(t * 0.8), 1.0, t)
        font(ctx, 28, "Black"); lines_in(ctx, s, x, y + 120, 400, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(9) - 0.1, "whoosh", 0.3)
for _w, _n in (("why", 0), ("what", 0), ("why", 1)): ev(W_(10, _w, _n) - 0.3, "pop", 0.45)


# =========================================================== D  why India needs more pensions (11-18)
def scene_why(ctx, t):
    T = {i: L(i) for i in range(11, 19)}
    ctx.save(); cam(ctx, t, [(T[11] - 0.6, 1.04, 960, 560), (T[12], 1.0, 960, 560), (LE(12), 1.03, 960, 560),
                             (T[13], 1.0, 960, 560), (LE(13), 1.02, 960, 560), (T[14], 1.0, 960, 560), (LE(14), 1.03, 960, 580),
                             (T[15], 1.0, 960, 560), (W_(16, "move") + 0.4, 1.0, 1060, 560), (T[17], 1.0, 960, 560),
                             (LE(17), 1.02, 960, 560), (T[18], 1.0, 960, 560), (LE(18) + 0.4, 1.03, 960, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[11], T[12], 1, "Why India needs more pensions")
    # 12: a row of people who slowly age
    a = win(t, T[12], T[13])
    if a > 0:
        group(ctx); ground(ctx, 800, 1.0)
        n_old = int(11 * P(t, W_(12, "ageing") - 0.6, LE(12) + 0.2, LIN))
        for k in range(10):
            x = 330 + k * 140
            old = k < n_old
            figure(ctx, x, 800, 62, OLDC if old else YOUNGC, 1.0, female=(k % 2 == 1), prop=("cane" if old else None))
        label(ctx, "STILL YOUNG", 960, 380, P(t, W_(12, "young") - 0.3, W_(12, "young")) * (1 - P(t, W_(12, "ageing") - 0.4, W_(12, "ageing"))), 40, YOUNGC, 4)
        label(ctx, "BUT AGEING", 960, 380, P(t, W_(12, "ageing") - 0.3, W_(12, "ageing")), 40, OLDC, 4)
        ungroup(ctx, a)
    # 13: twelve out of every hundred
    a = win(t, T[13], T[14])
    if a > 0:
        group(ctx)
        unit_grid(ctx, 300, 330, 44, 12, P(t, T[13] - 0.1, W_(13, "twelve") + 0.2, LIN), hexc("22324F"), OLDC, lit=P(t, W_(13, "twelve") - 0.3, W_(13, "hundred")))
        odo(ctx, "12 IN 100", 1250, 520, 90, AMBER2, P(t, W_(13, "twelve") - 0.2, W_(13, "hundred") + 0.2))
        label(ctx, "INDIANS AGED 60 OR ABOVE", 1250, 600, P(t, W_(13, "sixty") - 0.3, W_(13, "sixty")), 30, WHITE, 3)
        label(ctx, "A GOVERNMENT STUDY (LASI)", 1250, 660, P(t, W_(13, "study") - 0.3, W_(13, "study")), 26, MUTED, 3)
        ungroup(ctx, a)
    # 14: older people, 2011, 2036, 2050
    a = win(t, T[14], T[15])
    if a > 0:
        group(ctx); ground(ctx, 820, 1.0)
        bars = ((640, 10, "2011", W_(14, "about") - 0.6, False), (960, 23, "2036", W_(14, "twenty"), True), (1280, 32, "2050", W_(14, "thirty", 1), True))
        for x, v, yr, tt, proj in bars:
            p = P(t, tt - 0.3, tt + 0.6)
            if p <= 0: continue
            h = v * 12 * eo3(p)
            col = OLDC if not proj else AMBER
            ctx.new_path(); ctx.set_source_rgba(*col[:3], 0.95 if not proj else 0.35); rrect(ctx, x - 90, 820 - h, 180, h, 14); ctx.fill()
            if proj:
                ctx.set_source_rgba(*col[:3], 1.0); ctx.set_line_width(4); ctx.set_dash([14, 9]); ctx.new_path(); rrect(ctx, x - 90, 820 - h, 180, h, 14); ctx.stroke(); ctx.set_dash([])
            odo(ctx, f"{v} CRORE", x, 820 - h - 30, 46, WHITE if not proj else AMBER2, P(t, tt - 0.1, tt + 0.6))
            label(ctx, yr, x, 870, p, 30, MUTED, 3)
        label(ctx, "PEOPLE AGED 60 OR ABOVE", 960, 300, P(t, T[14] - 0.2, T[14] + 0.3), 32, AMBER2, 3)
        chip(ctx, "PROJECTED", 1500, 620, P(t, W_(14, "twenty") + 0.2, W_(14, "twenty") + 0.5), col=AMBER, size=26, fill=0.2)
        ungroup(ctx, a)
    # 15-16: the joint family, then the children leave for work
    a = win(t, T[15], T[17])
    if a > 0:
        group(ctx); ground(ctx, 800, 1.0)
        hut(ctx, 640, 800, 170, 1.0, lit=0.6)
        leave = P(t, W_(16, "move") - 0.4, W_(16, "work") + 0.6, eio)
        small = P(t, W_(16, "smaller") - 0.4, W_(16, "smaller") + 0.2)
        elder(ctx, 470, 800, 58, 1.0, OLDC); elder(ctx, 560, 800, 54, 1.0, OLDC)
        fam = ((820, 62, False, 1.0), (900, 58, True, 1.0), (980, 40, False, 1 - small), (1040, 38, True, 1.0), (1100, 36, False, 1 - small))
        for k, (x0, s, fem, al) in enumerate(fam):
            if k in (0, 3):
                x = mix(x0, 1700, leave)
            else:
                x = x0
            figure(ctx, x, 800, s, YOUNGC if s > 50 else AMBER2, al * (1 - (P(t, W_(16, "work") - 0.2, W_(16, "work") + 0.4) if k in (0, 3) else 0)), female=fem, bob=4 * math.sin(t * 9 + k) * (leave if k in (0, 3) and leave < 1 else 0))
        bx = mix(1900, 1560, P(t, W_(16, "move") - 0.8, W_(16, "move") - 0.1, eo3)) + 600 * P(t, W_(16, "work") + 0.2, W_(16, "work") + 1.4, LIN)
        bus(ctx, bx, 800, 1.0, P(t, W_(16, "move") - 0.8, W_(16, "move") - 0.4), spin=t * 3)
        chip(ctx, "LIVING WITH THEIR CHILDREN", 640, 380, win(t, W_(15, "children"), T[16] + 0.4), col=GOOD, size=30, fill=0.95, tcol=INK)
        chip(ctx, "SMALLER FAMILIES", 760, 380, P(t, W_(16, "smaller") - 0.3, W_(16, "smaller")), col=AMBER, size=30, fill=0.95, tcol=INK)
        chip(ctx, "MOVE AWAY FOR WORK", 1330, 460, P(t, W_(16, "move") - 0.3, W_(16, "move")), col=RED, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    # 17: living longer
    a = win(t, T[17], T[18])
    if a > 0:
        group(ctx)
        label(ctx, "ONE LIFE", 360, 470, 1.0, 28, MUTED, 3, align="left")
        life_bar(ctx, 360, 500, 21, 40, 14, 1.0, ext=9 * P(t, W_(17, "longer") - 0.3, W_(17, "longer") + 0.8, eio))
        chip(ctx, "MORE YEARS OF OLD AGE", 1500, 420, P(t, W_(17, "longer"), W_(17, "longer") + 0.4), col=BLUE, size=30, fill=0.95, tcol=INK)
        ca = P(t, W_(17, "money") - 0.3, W_(17, "money") + 0.3)
        for k in range(6):
            coin(ctx, 1130 + k * 70, 700, 26, ca * (1 - 0.8 * P(t, W_(17, "last") + k * 0.12, W_(17, "last") + 0.3 + k * 0.12)))
        label(ctx, "THE MONEY HAS TO LAST LONGER", 1300, 790, ca, 28, AMBER2, 3)
        ungroup(ctx, a)
    # 18: no employer pension
    a = P(t, T[18] - 0.3, T[18])
    if a > 0:
        group(ctx)
        for k, (kind, w, lab) in enumerate((("farm", "farms", "FARMS"), ("shop", "shops", "SHOPS"), ("work", "small", "SMALL BUSINESSES"))):
            q = P(t, W_(18, w) - 0.3, W_(18, w) + 0.1, eback)
            if q <= 0: continue
            x = 560 + k * 400
            ctx.save(); ctx.translate(x, 560); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -560)
            panel(ctx, x - 160, 420, 320, 300, 1.0, r=24, accent=AMBER)
            shop_icon(ctx, kind, x, 540, 150, 1.0, WHITE)
            label(ctx, lab, x, 680, 1.0, 26, AMBER2, 3)
            ctx.restore()
        if t > W_(18, "no") - 0.2:
            stamp(ctx, "NO EMPLOYER PENSION", 960, 800, t, W_(18, "no") - 0.1, 56, RED)
        label(ctx, "WHERE MOST INDIANS WORK", 960, 360, P(t, T[18], T[18] + 0.4), 30, MUTED, 3)
        ungroup(ctx, a)
    ctx.restore()
    src_tag(ctx, SRC_P, win(t, T[13] + 0.3, T[15]))
for _k in range(5): ev(W_(12, "ageing") - 0.5 + _k * 0.3, "tick", 0.2)
ev(W_(13, "twelve") - 0.3, "tick", 0.35); ev(W_(13, "hundred") - 0.2, "pop", 0.3)
for _w in ("about", "twenty", "thirty"): ev(W_(14, _w) - 0.3, "rise", 0.3)
ev(W_(15, "children") - 0.3, "pop", 0.3); ev(W_(16, "smaller") - 0.3, "pop", 0.3)
ev(W_(16, "move") - 0.8, "bus", 0.45); ev(W_(16, "work") + 0.2, "horn", 0.25)
ev(W_(17, "longer") - 0.3, "slide", 0.35); ev(W_(17, "last"), "coins", 0.3)
for _w in ("farms", "shops", "small"): ev(W_(18, _w) - 0.3, "pop", 0.4)
ev(W_(18, "no") - 0.1, "inkstamp", 0.55); SHAKE.append((W_(18, "no"), 0.4))


# =========================================================== E  three kinds of pension tree (19-31)
KX = (480, 960, 1440)
KB = 880
KLAB = ("BY THE GOVERNMENT", "AT THE WORKPLACE", "BY THE PERSON")
def kpanel(ctx, k, a):
    x = clamp(KX[k], 560, 1360)
    panel(ctx, x - 380, 270, 760, 330, a, r=26, accent=(OLDC, AMBER, GOOD)[k])
    return x


def scene_kinds(ctx, t):
    T = {i: L(i) for i in range(19, 32)}
    ctx.save(); cam(ctx, t, [(T[19] - 0.6, 1.04, 960, 560), (T[20], 1.0, 960, 560), (LE(20), 1.0, 960, 560),
                             (T[21] + 0.5, 1.02, 900, 560), (LE(23), 1.02, 900, 560), (T[24] + 0.5, 1.02, 960, 560), (LE(26), 1.02, 960, 560),
                             (T[27] + 0.5, 1.02, 1020, 560), (LE(31), 1.03, 1020, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.4)
    ha = P(t, T[19] - 0.2, T[19] + 0.3) * (1 - P(t, T[20] - 0.3, T[20]))
    q_heading(ctx, t, T[19], T[20], 2, "What kinds of pension exist")
    ta = P(t, T[20] - 0.4, T[20])
    focus = -1
    if t > T[21] - 0.3: focus = 0
    if t > T[24] - 0.3: focus = 1
    if t > T[27] - 0.3: focus = 2
    if ta > 0:
        group(ctx)
        ground(ctx, KB, 1.0)
        for k in range(3):
            tt = (W_(20, "three"), W_(20, "kinds"), W_(20, "trees"))[k]
            g = P(t, tt - 0.4, tt + 0.8, eio)
            fa = 1.0 if focus < 0 or focus == k else 0.35
            group(ctx)
            mango_tree(ctx, KX[k], KB, 120, 0.15 + 0.7 * g, 1.0, t, 0.4 * g)
            ungroup(ctx, fa)
            lt = (T[21], T[24], T[27])[k]
            label(ctx, KLAB[k], KX[k], KB + 48, P(t, lt - 0.2, lt + 0.4) * (0.5 + 0.5 * fa), 26, (OLDC, AMBER2, GOOD)[k], 3)
        # the government waters the first tree from a big can; worker and employer water the second; the person waters the third
        wa = win(t, T[21] + 0.5, T[24])
        watering_can(ctx, KX[0] - 170, KB - 260, 60, wa, tilt=0.5, pour=wa, t=t, col=OLDC)
        w2 = win(t, W_(24, "both") - 0.2, T[27])
        figure(ctx, KX[1] - 190, KB, 52, YOUNGC, w2); figure(ctx, KX[1] + 200, KB, 56, BLUE, w2, prop="case")
        watering_can(ctx, KX[1] - 120, KB - 115, 40, w2, tilt=0.45, pour=w2 * P(t, W_(24, "money") - 0.2, W_(24, "money")), t=t)
        watering_can(ctx, KX[1] + 130, KB - 125, 40, w2, tilt=-0.45 + 3.1416, pour=0, t=t)
        w3 = win(t, W_(27, "person") - 0.2, LE(31) + 1.0)
        figure(ctx, KX[2] - 180, KB, 54, GOOD, w3)
        watering_can(ctx, KX[2] - 110, KB - 120, 40, w3, tilt=0.45, pour=w3, t=t)
        ungroup(ctx, ta)
    # info panel above the tree in focus
    # government tree: old age pension scheme (21-23)
    a = win(t, T[21] + 0.2, T[24] - 0.2)
    if a > 0:
        group(ctx); x = kpanel(ctx, 0, 1.0)
        label(ctx, "OLD AGE PENSION SCHEME", x, 320, 1.0, 32, WHITE, 3)
        label(ctx, "FOR OLDER PEOPLE LIVING IN POVERTY", x, 365, P(t, W_(21, "poverty") - 0.3, W_(21, "poverty")), 24, MUTED, 3)
        ea = P(t, W_(21, "older") - 0.3, W_(21, "older") + 0.2) * (1 - P(t, T[22] - 0.4, T[22] - 0.1))
        if ea > 0:
            elder(ctx, x - 150, 575, 62, ea, OLDC)
            cp = P(t, W_(21, "small") - 0.2, W_(21, "amount") + 0.3, eio)
            coin(ctx, mix(x + 200, x - 70, cp), mix(430, 470, cp) - 50 * math.sin(math.pi * cp), 30, ea * clamp(cp * 4))
            label(ctx, "A SMALL AMOUNT EACH MONTH", x + 150, 545, ea * P(t, W_(21, "monthly") - 0.2, W_(21, "monthly") + 0.2), 22, WHITE, 2)
            label(ctx, "FROM THE CENTRE", x + 200, 405, ea * P(t, W_(21, "centre") - 0.3, W_(21, "centre")), 22, AMBER2, 2)
        pa = P(t, T[22] - 0.3, T[22])
        if pa > 0:
            p1 = P(t, W_(22, "two") - 0.3, W_(22, "two") + 0.3); p2 = P(t, W_(22, "five") - 0.3, W_(22, "five") + 0.5)
            coin_stack(ctx, x - 270, 540, 2, 42, pa, p1); coin_stack(ctx, x - 110, 540, 5, 42, pa, p2)
            font(ctx, 34, "Black"); rtext(ctx, "₹200", x - 270, 450, A_(AMBER2, pa * p1), align="center"); rtext(ctx, "₹500", x - 110, 450, A_(AMBER2, pa * p2), align="center")
            label(ctx, "60 TO 79", x - 270, 585, pa * p1, 22, WHITE, 2); label(ctx, "80 AND ABOVE", x - 110, 585, pa * p2, 22, WHITE, 2)
            label(ctx, "CENTRAL SHARE, A MONTH", x - 190, 410, pa * p1, 20, MUTED, 2)
            chip(ctx, "MANY STATES ADD MORE", x + 190, 470, P(t, W_(22, "states") - 0.3, W_(22, "states")) * (1 - P(t, T[23] - 0.4, T[23] - 0.1)), col=GOOD, size=26, fill=0.95, tcol=INK)
        ca = P(t, T[23] - 0.2, T[23] + 0.3)
        if ca > 0:
            odo(ctx, "2.2 CRORE+", x + 190, 450, 56, AMBER2, P(t, W_(23, "two") - 0.2, W_(23, "lakh") + 0.3), a=ca)
            label(ctx, "PEOPLE RECEIVE IT", x + 190, 545, ca, 24, WHITE, 3)
        ungroup(ctx, a)
    # workplace tree: provident fund (24-26)
    a = win(t, T[24] + 0.2, T[27] - 0.2)
    if a > 0:
        group(ctx); x = kpanel(ctx, 1, 1.0)
        label(ctx, "PROVIDENT FUND", x, 320, 1.0, 32, WHITE, 3)
        label(ctx, "WORKER + EMPLOYER, EVERY MONTH", x, 365, P(t, W_(24, "both") - 0.3, W_(24, "both")), 24, MUTED, 3)
        wa = P(t, W_(24, "salaried") - 0.3, W_(24, "salaried") + 0.2) * (1 - P(t, T[25] - 0.5, T[25] - 0.2))
        if wa > 0:
            figure(ctx, x - 230, 575, 58, YOUNGC, wa)
            figure(ctx, x + 230, 575, 58, BLUE, wa, prop="case")
            label(ctx, "WORKER", x - 230, 595, wa, 20, WHITE, 2); label(ctx, "EMPLOYER", x + 230, 595, wa, 20, WHITE, 2)
            fp = P(t, W_(24, "both"), LE(24) + 0.3, LIN)
            money_pot(ctx, x, 575, 70, 0.15 + 0.7 * fp, wa)
            if t > W_(24, "both"):
                for side in (-1, 1):
                    for k in range(2):
                        c = ((t - W_(24, "both")) * 0.8 + k * 0.5 + (0.25 if side > 0 else 0)) % 1
                        coin(ctx, mix(x + side * 190, x, c), 470 - 60 * math.sin(math.pi * c) + 20 * c, 20, wa * clamp((1 - c) * 5) * min(1, fp * 6))
        b = P(t, T[25] - 0.2, T[25] + 0.3)
        if b > 0:
            odo(ctx, "₹28 LAKH CR+", x - 180, 470, 52, AMBER2, P(t, W_(25, "twenty") - 0.2, W_(25, "crore") + 0.3), a=b)
            label(ctx, "LOOKED AFTER, MARCH 2025", x - 180, 545, b, 22, WHITE, 2)
        c = P(t, T[26] - 0.2, T[26] + 0.3)
        if c > 0:
            odo(ctx, "8.25%", x + 210, 470, 60, GOOD, P(t, W_(26, "eight") - 0.2, W_(26, "quarter") + 0.3), a=c)
            label(ctx, "INTEREST, 2025-26", x + 210, 545, c, 22, WHITE, 2)
        ungroup(ctx, a)
    # the person's own tree: Atal Pension Yojana and NPS (27-31)
    a = P(t, T[27] + 0.2, T[27] + 0.6)
    if a > 0:
        group(ctx); x = kpanel(ctx, 2, 1.0)
        pa = 1 - P(t, T[28] - 0.3, T[28])
        label(ctx, "FOR PEOPLE WITHOUT AN EMPLOYER PENSION", x, 430, pa, 26, WHITE, 3)
        b = win(t, T[28], T[30])
        if b > 0:
            label(ctx, "ATAL PENSION YOJANA", x, 320, b, 32, WHITE, 3)
            age_line(ctx, x - 320, x + 320, 440, 15, 65, b, marks=(18, 40, 60), band=(18, 40), bp=P(t, W_(28, "eighteen") - 0.2, W_(28, "forty") + 0.3),
                     col=GOOD, label="CAN JOIN")
            chip(ctx, "DO NOT PAY INCOME TAX", x, 545, b * P(t, W_(28, "income") - 0.3, W_(28, "income")) * (1 - P(t, T[29] - 0.3, T[29])), col=AMBER, size=24, fill=0.95, tcol=INK)
            pp = P(t, W_(29, "fixed") - 0.3, W_(29, "fixed") + 0.2)
            if pp > 0:
                xx = x - 320 + 640 * (60 - 15) / 50
                ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], b * pp); ctx.arc(xx, 453, 20 * eback(pp), 0, 6.283); ctx.fill()
                chip(ctx, "₹1,000 TO ₹5,000 A MONTH FROM 60", x, 560, b * P(t, W_(29, "one") - 0.3, W_(29, "five") + 0.2), col=AMBER2, size=26, fill=0.95, tcol=INK)
        c = win(t, T[30], T[31])
        if c > 0:
            label(ctx, "ATAL PENSION YOJANA", x, 320, c, 32, WHITE, 3)
            odo(ctx, "9 CRORE", x - 170, 460, 58, AMBER2, P(t, W_(30, "nine") - 0.2, W_(30, "enrolments") + 0.3), a=c)
            label(ctx, "ENROLMENTS, APRIL 2026", x - 170, 535, c, 22, WHITE, 2)
            odo(ctx, "+1.35 CRORE", x + 200, 460, 50, GOOD, P(t, W_(30, "one") - 0.2, W_(30, "lakh") + 0.3), a=c)
            label(ctx, "JOINED IN ONE YEAR", x + 200, 535, c * P(t, W_(30, "single") - 0.4, W_(30, "single")), 22, WHITE, 2)
        d = P(t, T[31] - 0.2, T[31] + 0.3)
        if d > 0:
            label(ctx, "NATIONAL PENSION SYSTEM", x, 320, d, 32, WHITE, 3)
            label(ctx, "OPEN TO MOST ADULTS", x, 365, d * P(t, W_(31, "open") - 0.3, W_(31, "open")), 24, MUTED, 3)
            odo(ctx, "2.17 CRORE", x, 470, 64, AMBER2, P(t, W_(31, "two") - 0.2, W_(31, "lakh") + 0.3), a=d)
            label(ctx, "SUBSCRIBERS, MARCH 2026", x, 550, d, 22, WHITE, 2)
        ungroup(ctx, a)
    ctx.restore()
    src_tag(ctx, SRC_O, win(t, T[22], T[24]))
    src_tag(ctx, SRC_E, win(t, T[25], T[27]))
    src_tag(ctx, SRC_A, win(t, T[28], T[30]))
    src_tag(ctx, SRC_N, P(t, T[30], T[30] + 0.4))
for _w in ("three", "kinds", "trees"): ev(W_(20, _w) - 0.4, "sprout", 0.35)
for _l in (21, 24, 27): ev(L(_l) - 0.2, "whoosh", 0.3)
ev(L(21) + 0.5, "pour", 0.3); ev(W_(22, "two") - 0.3, "coins", 0.35); ev(W_(22, "five") - 0.3, "coins", 0.35); ev(W_(22, "states") - 0.3, "pop", 0.3)
ev(W_(23, "two") - 0.2, "tick", 0.3)
ev(W_(24, "money") - 0.2, "pour", 0.3); ev(W_(25, "twenty") - 0.2, "tick", 0.3); ev(W_(26, "eight") - 0.2, "tick", 0.3)
ev(W_(27, "person") - 0.2, "pour", 0.3); ev(W_(28, "eighteen") - 0.2, "slide", 0.3); ev(W_(28, "income") - 0.3, "pop", 0.3)
ev(W_(29, "fixed") - 0.3, "pop", 0.35); ev(W_(30, "nine") - 0.2, "tick", 0.3); ev(W_(30, "one") - 0.2, "tick", 0.25); ev(W_(31, "two") - 0.2, "tick", 0.3)


# =========================================================== F  why starting early matters (32-36)
def scene_early(ctx, t):
    T = {i: L(i) for i in range(32, 37)}
    ctx.save(); cam(ctx, t, [(T[32] - 0.6, 1.04, 960, 560), (T[33], 1.0, 960, 560), (LE(33), 1.02, 960, 560),
                             (T[34], 1.0, 960, 580), (LE(34), 1.04, 960, 600), (T[35], 1.0, 960, 560), (LE(35), 1.02, 960, 560),
                             (T[36], 1.0, 960, 560), (LE(36) + 0.4, 1.02, 960, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[32], T[33], 3, "Why starting early matters")
    # 33: returns, then returns on returns
    a = win(t, T[33], T[34])
    if a > 0:
        group(ctx)
        steps = ((560, "MONEY PUT IN", T[33] + 0.2, 60), (960, "RETURNS", W_(33, "returns") - 0.2, 48), (1360, "RETURNS ON RETURNS", W_(33, "returns", 1) - 0.2, 40))
        for k, (x, lab, tt, r) in enumerate(steps):
            q = P(t, tt - 0.2, tt + 0.3, eback)
            if q <= 0: continue
            for j in range(k + 1):
                coin(ctx, x + (j - k / 2) * 46, 560 - j * 8, r * clamp(q, 0, 1.1) * (1 - 0.12 * j), 1.0)
            label(ctx, lab, x, 680, clamp(q), 28, (WHITE, AMBER2, GOOD)[k], 3)
            if k > 0: arrow(ctx, x - 300, 560, x - 110, 560, clamp(q), AMBER, 6)
        ungroup(ctx, a)
    # 34: compounding is a tree that branches again and again
    a = win(t, T[34] - 0.1, T[35])
    if a > 0:
        group(ctx); ground(ctx, 880, 1.0)
        prog = 6.8 * P(t, T[34] - 0.1, W_(34, "own") + 0.4, LIN)
        branch_tree(ctx, 960, 880, 165, 6, prog, 1.0, t)
        chip(ctx, "COMPOUNDING", 960, 300, P(t, W_(34, "compounding") - 0.3, W_(34, "compounding")), col=AMBER, size=40, fill=0.95, tcol=INK)
        chip(ctx, "NEW BRANCHES", 520, 520, P(t, W_(34, "branches") - 0.3, W_(34, "branches")), col=WHITE, size=28, fill=0.95, tcol=INK)
        chip(ctx, "LEAVES OF THEIR OWN", 1420, 520, P(t, W_(34, "leaves") - 0.3, W_(34, "leaves")), col=GOOD, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    # 35: share of the final amount from growth, for 10, 20 and 40 years
    a = win(t, T[35], T[36])
    if a > 0:
        group(ctx); ground(ctx, 820, 1.0)
        bars = ((600, 10, 64), (960, 20, 40), (1320, 40, 14))
        for k, (x, yrs, paid) in enumerate(bars):
            p = P(t, W_(35, "longer") - 0.3 + k * 0.5, W_(35, "longer") + 0.4 + k * 0.5)
            if p <= 0: continue
            hp = 420 * paid / 100; hg = 420 - hp
            g = P(t, W_(35, "growth") - 0.4, W_(35, "growth") + 0.4)
            ctx.new_path(); ctx.set_source_rgba(*BLUE[:3], 0.95); rrect(ctx, x - 90, 820 - hp * eo3(p), 180, hp * eo3(p), 10); ctx.fill()
            hh = hg * eo3(p)
            ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], 0.95); rrect(ctx, x - 90, 820 - hp * eo3(p) - hh - 6, 180, hh, 10); ctx.fill()
            font(ctx, 30, "Black"); text(ctx, f"{100 - paid}%", x, 820 - hp - hg / 2 + 10, A_(INK, p * g), align="center")
            label(ctx, f"{yrs} YEARS", x, 870, p, 28, WHITE, 3)
        chip(ctx, "GROWTH", 820, 330, P(t, W_(35, "growth") - 0.3, W_(35, "growth")), col=AMBER, size=28, fill=0.95, tcol=INK)
        chip(ctx, "PAID IN", 1100, 330, P(t, W_(35, "paid") - 0.3, W_(35, "paid")), col=BLUE, size=28, fill=0.95, tcol=INK)
        label(ctx, "ILLUSTRATION ONLY: SAME AMOUNT EVERY YEAR, 8% A YEAR ASSUMED", 960, 925, P(t, T[35] + 0.3, T[35] + 0.8), 20, MUTED, 2)
        ungroup(ctx, a)
    # 36: small amounts when young, large amounts when older, for the same pension
    a = P(t, T[36] - 0.3, T[36])
    if a > 0:
        group(ctx); ground(ctx, 800, 1.0)
        figure(ctx, 560, 800, 66, YOUNGC, 1.0, prop=None)
        figure(ctx, 1000, 800, 70, OLDC, 1.0, female=True)
        coin_stack(ctx, 660, 800, 2, 34, 1.0, P(t, W_(36, "small") - 0.3, W_(36, "small") + 0.3))
        coin_stack(ctx, 1110, 800, 14, 34, 1.0, P(t, W_(36, "larger") - 0.4, W_(36, "larger") + 0.6))
        label(ctx, "YOUNG: SMALL AMOUNTS", 600, 870, P(t, W_(36, "young") - 0.3, W_(36, "young")), 26, YOUNGC, 3)
        label(ctx, "OLDER: MUCH LARGER", 1050, 870, P(t, W_(36, "older") - 0.3, W_(36, "older")), 26, OLDC, 3)
        sp = P(t, W_(36, "same") - 0.4, W_(36, "same"), eback)
        if sp > 0:
            arrow(ctx, 700, 560, 1360, 470, clamp(sp), GOOD, 5, curve=-0.2, dash=True)
            arrow(ctx, 1160, 620, 1360, 520, clamp(sp), GOOD, 5, curve=-0.2, dash=True)
            coin(ctx, 1450, 500, 70 * clamp(sp, 0, 1.1), 1.0)
            label(ctx, "THE SAME PENSION", 1450, 620, clamp(sp), 28, GOOD, 3)
        ungroup(ctx, a)
    ctx.restore()
    example_tag(ctx, win(t, T[35], T[36]))
ev(W_(33, "returns") - 0.3, "coins", 0.35); ev(W_(33, "returns", 1) - 0.3, "coins", 0.35)
for _k in range(6): ev(L(34) + _k * (LE(34) - L(34)) / 6, "sprout", 0.25)
ev(W_(34, "compounding") - 0.3, "pop", 0.4); ev(W_(34, "leaves") - 0.3, "leaf", 0.4)
for _k in range(3): ev(W_(35, "longer") - 0.3 + _k * 0.5, "rise", 0.3)
ev(W_(36, "small") - 0.3, "coins", 0.3); ev(W_(36, "larger") - 0.4, "coins", 0.4); ev(W_(36, "same") - 0.4, "chime", 0.3)


# =========================================================== G  the Atal Pension Yojana chart (37-42)
CB = 820
def scene_chart(ctx, t):
    T = {i: L(i) for i in range(37, 43)}
    ctx.save(); cam(ctx, t, [(T[37] - 0.4, 1.0, 960, 560), (LE(37), 1.02, 960, 560), (T[38] + 0.4, 1.1, 680, 600), (LE(39), 1.1, 680, 600),
                             (T[40] + 0.6, 1.0, 960, 560), (LE(40), 1.02, 960, 560), (T[41], 1.0, 960, 560), (LE(41), 1.02, 960, 560),
                             (T[42], 1.0, 960, 540), (LE(42) + 0.4, 1.03, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    ca = 1 - P(t, T[41] - 0.4, T[41])
    if ca > 0:
        group(ctx); ground(ctx, CB, 1.0)
        label(ctx, "ATAL PENSION YOJANA: WHAT YOU PAY EACH MONTH", 960, 300, P(t, T[37] - 0.2, T[37] + 0.4), 32, AMBER2, 3)
        sc = mix(420 / 291, 420 / 1454, P(t, T[40] - 0.2, T[40] + 0.8, eio))
        bars = ((520, 42, "AGE 18", W_(38, "forty") - 0.2, OLDC), (720, 291, "AGE 40", W_(39, "two") - 0.2, AMBER),
                (1220, 210, "AGE 18", W_(40, "two") - 0.2, OLDC), (1420, 1454, "AGE 40", W_(40, "one") - 0.2, AMBER))
        for k, (x, v, lab, tt, col) in enumerate(bars):
            p = P(t, tt - 0.3, tt + 0.6)
            if p <= 0: continue
            h = v * sc * eo3(p)
            ctx.new_path(); ctx.set_source_rgba(*col[:3], 0.95); rrect(ctx, x - 70, CB - h, 140, h, 10); ctx.fill()
            font(ctx, 40, "Black"); rtext(ctx, f"₹{v:,}", x, CB - h - 22, A_(WHITE, P(t, tt, tt + 0.4)), align="center")
            label(ctx, lab, x, CB + 45, p, 24, WHITE, 2)
        label(ctx, "FOR A ₹1,000 PENSION", 620, CB + 95, P(t, T[38] - 0.2, T[38] + 0.3), 26, MUTED, 3)
        label(ctx, "FOR A ₹5,000 PENSION", 1320, CB + 95, P(t, T[40] - 0.2, T[40] + 0.3), 26, MUTED, 3)
        sv = P(t, W_(39, "seven") - 0.3, W_(39, "seven") + 0.1, eback) * (1 - P(t, T[40] - 0.3, T[40]))
        if sv > 0:
            arrow(ctx, 560, CB - 120, 660, CB - 400, clamp(sv), AMBER, 6, curve=-0.3)
            chip(ctx, "ABOUT 7 TIMES", 860, 480, clamp(sv), col=AMBER, size=36, fill=0.95, tcol=INK)
        sv2 = P(t, W_(40, "forty") - 0.2, W_(40, "forty") + 0.3)
        chip(ctx, "ABOUT 7 TIMES AGAIN", 1100, 420, sv2, col=AMBER, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, ca)
    # 41: two trees, planted at 20 and at 40
    a = win(t, T[41], T[42])
    if a > 0:
        group(ctx); orchard(ctx, t, 1.0, 600, 1.0, sun=(1400, 340))
        g1 = P(t, W_(41, "twenty") - 0.3, W_(41, "forty") + 0.6, eio)
        g2 = P(t, W_(41, "forty", 1) - 0.3, W_(41, "twenty", 1) + 0.6, eio)
        mango_tree(ctx, 640, 800, 170, 0.05 + 0.95 * g1, 1.0, t, 0.8 * g1, g1)
        mango_tree(ctx, 1300, 800, 170, 0.05 + 0.4 * g2, 1.0, t, 0.0, 0.3 * g2)
        chip(ctx, "PLANTED AT 20: 40 YEARS TO GROW", 640, 300, P(t, W_(41, "forty") - 0.3, W_(41, "forty")), col=GOOD, size=28, fill=0.95, tcol=INK)
        chip(ctx, "PLANTED AT 40: ONLY 20", 1300, 300, P(t, W_(41, "twenty", 1) - 0.3, W_(41, "twenty", 1)), col=AMBER2, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    # 42: not advice
    a = P(t, T[42] - 0.3, T[42] + 0.2)
    if a > 0:
        group(ctx); stage(ctx, 1.0, 0, grid=0.5)
        hourglass(ctx, 960, 580, 130, P(t, T[42], LE(42) + 0.6, LIN), 1.0, t)
        chip(ctx, "NOT ADVICE ON WHICH SCHEME TO CHOOSE", 960, 330, P(t, W_(42, "advice") - 0.3, W_(42, "advice")), col=RED, size=32, fill=0.95, tcol=INK)
        chip(ctx, "JUST HOW TIME WORKS WITH MONEY", 960, 840, P(t, W_(42, "time") - 0.3, W_(42, "time")), col=GOOD, size=32, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    ctx.restore()
    src_tag(ctx, SRC_A, win(t, T[37], T[41]))
    example_tag(ctx, win(t, T[41], T[42]))
ev(L(37) - 0.2, "paper", 0.3)
for _t in (W_(38, "forty"), W_(39, "two"), W_(40, "two"), W_(40, "one")): ev(_t - 0.4, "rise", 0.35)
ev(W_(39, "seven") - 0.3, "impact", 0.45); SHAKE.append((W_(39, "seven") - 0.2, 0.4)); ev(W_(40, "forty") - 0.2, "pop", 0.3)
ev(W_(41, "twenty") - 0.3, "sprout", 0.35); ev(W_(41, "forty", 1) - 0.3, "sprout", 0.3)
ev(L(42) - 0.2, "clocktick", 0.35); ev(W_(42, "advice") - 0.3, "pop", 0.3); ev(W_(42, "time") - 0.3, "chime", 0.3)


# =========================================================== H  recap (43-46)
def scene_recap(ctx, t):
    t43, t44 = L(43), L(44)
    ctx.save(); cam(ctx, t, [(t43 - 0.4, 1.04, 960, 560), (t44, 1.0, 960, 540), (LE(46) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    headline(ctx, "Let us put it together", 300, t, t43 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t44 - 0.3, t44))
    cards = (("INDIA IS AGEING", "About 23 crore people aged 60+ expected by 2036", 44),
             ("THREE KINDS OF TREE", "By the government, the workplace and the person", 45),
             ("MORE ARE JOINING", "But most workers still have no employer pension", 46))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 480 + k * 480; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 210, y - 270, 420, 520, 1.0, r=26, accent=AMBER)
        if k == 0:
            for j in range(3): figure(ctx, x - 90 + j * 90, y - 20, 44, OLDC, 1.0, female=(j == 1), prop="cane")
        elif k == 1:
            for j in range(3): mango_tree(ctx, x - 120 + j * 120, y - 20, 50, 0.85, 1.0, t)
        else:
            coin_stack(ctx, x - 60, y - 30, 8, 36, 1.0, 1.0); figure(ctx, x + 70, y - 20, 44, GOOD, 1.0)
        font(ctx, 28, "Black"); lines_in(ctx, big, x, y + 90, 360, 34, A_(AMBER2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 160, 360, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(43) - 0.3, "riser", 0.35)
for _l in (44, 45, 46): ev(L(_l) - 0.3, "stack", 0.5)


# =========================================================== I  take-away (47-48)
def scene_take(ctx, t):
    t47, t48 = L(47), L(48)
    ha = P(t, t47 - 0.1, t47 + 0.3) * (1 - P(t, t48 - 0.4, t48))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t47 - 0.5, 1.0, 960, 540), (t48, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0, grid=0.5)
        headline(ctx, "One thing to take with you", 540, t, t47, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t48 - 0.2, t48 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t48 - 0.2, 1.06, 960, 580), (W_(48, "shade") + 0.6, 1.1, 1160, 600), (W_(48, "planting") - 0.2, 1.1, 1160, 600),
                                 (W_(48, "planting") + 0.8, 1.06, 760, 620), (W_(48, "young") + 0.2, 1.06, 760, 620), (LE(48) + 1.0, 1.0, 960, 560)], wob=0.3)
        group(ctx)
        orchard(ctx, t, 1.0, 600, 1.0)
        mango_tree(ctx, 1220, 820, 220, 1.0, 1.0, t, 1.0, P(t, W_(48, "shade") - 0.4, W_(48, "shade") + 0.4))
        elder(ctx, 1330, 820, 58, P(t, W_(48, "old") - 0.4, W_(48, "old")), OLDC, sit=1.0, bob=1.5 * math.sin(t * 1.4))
        sa = P(t, W_(48, "planting") - 0.4, W_(48, "planting") + 0.2)
        mango_tree(ctx, 620, 820, 220, 0.06 * P(t, W_(48, "planting") - 0.2, W_(48, "young")), sa, t)
        figure(ctx, 520, 820, 66, YOUNGC, sa)
        watering_can(ctx, 600, 700, 48, sa * P(t, W_(48, "young") - 0.3, W_(48, "young")), tilt=0.45, pour=P(t, W_(48, "young") - 0.2, W_(48, "young") + 0.2), t=t)
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "THE SHADE ARRIVES IN OLD AGE", 1240, 250, P(t, W_(48, "shade") - 0.3, W_(48, "shade")), col=GOOD, size=32, fill=0.95, tcol=INK)
        chip(ctx, "THE PLANTING HAPPENS WHILE YOU ARE YOUNG", 760, 320, P(t, W_(48, "planting") - 0.3, W_(48, "planting")), col=AMBER, size=32, fill=0.95, tcol=INK)
ev(L(47) - 0.3, "riser", 0.4); ev(W_(48, "shade") - 0.3, "leaf", 0.4); ev(W_(48, "planting") - 0.3, "soil", 0.35)
ev(W_(48, "young") - 0.2, "pour", 0.3); ev(W_(48, "young") + 0.2, "sprout", 0.3)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(48) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB, Ministry of Labour, PFRDA and All India Radio News. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(48) + 0.8, "chime", 0.5)


# =========================================================== edit plan
EXIT_T = LE(48) + 0.7
OUT_T = EXIT_T
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_tree, "leaves", 1.0), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.6, scene_why, "zoom", 0.6),
    (L(19) - 0.6, scene_kinds, "leaves", 1.0), (L(32) - 0.5, scene_early, "dip", 0.7), (L(37) - 0.4, scene_chart, "whip", 0.5),
    (L(43) - 0.4, scene_recap, "zoom", 0.6), (L(47) - 0.5, scene_take, "leaves", 1.0),
    (EXIT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "A pension is a mango tree"), (L(9), "Three questions"), (L(11), "Why India needs more pensions"),
            (L(19), "Three kinds of pension"), (L(32), "Why starting early matters"), (L(43), "Recap"), (L(47), "One thing to take"), (EXIT_T, "")]
HIDE = [(LE(48) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(19)), (L(19), L(32)), (L(32), L(43))]
QLAB = ("WHY MORE", "WHAT KINDS", "START EARLY")
TRACK_END = L(43)
TRACK_HIDE = [(L(11) - 0.6, L(12) + 0.6), (L(19) - 0.6, L(20) + 0.5), (L(32) - 0.6, L(33) + 0.2)]
LEAKS = [L(9) - 0.3, L(24) - 0.3, L(37) - 0.3, L(43) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(43), L(43) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "ten"), W_(1, "twenty", 1) + 0.1, W_(13, "twelve"), W_(23, "two"), W_(25, "twenty"), W_(26, "eight"), W_(30, "nine"), W_(31, "two")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(1, "one") - 0.5, W_(18, "no") - 0.5, W_(34, "compounding") - 0.5, W_(39, "seven") - 0.5],
           progB=[(L(19), L(32))], progC=L(32), intro=L(3),
           beat=[(L(12) + 0.4, L(19) - 0.4), (L(20), L(32) - 0.4), (L(33), L(43) - 0.4), (L(44), L(47) - 0.4)],
           bass0=L(3) + 0.4, take=L(47),
           arp=[(L(4), L(9) - 0.4), (L(34), L(35) - 0.4), (LE(48) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(44) + 0.2], outro=LE(48) + 0.9)
