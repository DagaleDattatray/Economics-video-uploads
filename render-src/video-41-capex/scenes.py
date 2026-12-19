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
from obj7 import light_leak, figure, paint_blur
from obj18 import SCy, train
from obj11 import truck, car
from obj22 import pylon
from objects import ship, crane
from obj41 import *
SRC_F = "Source: PIB factsheet (12 Aug 2026) and Union Budget 2026-27"
SRC_B = "Source: Union Budget 2026-27 (1 Feb 2026)"
SRC_S = "Finance Ministry statement, 20 Jul 2026, as reported (secondary)"
SRC_R = "Source: Ministry of Road Transport, via PIB (14 Jun 2026)"
SRC_RB = "Source: Reserve Bank Bulletin, 21 Apr 2023 (authors' views)"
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
BH = 34          # one brick row = 1 lakh crore rupees


def stage(ctx, a=1.0, floor=0, grid=0.0):
    """dark stage with a cool glow from above; grid adds faint blueprint lines"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("0F1D36")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *BLUE[:3], 0.07 * a); sp.add_color_stop_rgba(1, *BLUE[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if grid > 0:
        ctx.set_source_rgba(*BLUE[:3], 0.06 * grid * a); ctx.set_line_width(1)
        for x in range(-400, W + 400, 60): ctx.new_path(); ctx.move_to(x, -400); ctx.line_to(x, H + 400); ctx.stroke()
        for y in range(-400, H + 400, 60): ctx.new_path(); ctx.move_to(-400, y); ctx.line_to(W + 400, y); ctx.stroke()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def coin(ctx, x, y, r, a=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*mixc(AMBER, hexc("6B4A10"), 0.35)[:3], a); ctx.arc(x, y + r * 0.12, r, 0, 6.283); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    font(ctx, int(r * 1.1), "Black"); rtext(ctx, "₹", x, y + r * 0.38, A_(INK, 0.75 * a), align="center")


def lakh(v):
    return f"₹{v:g} LAKH CR"


# =========================================================== A  hook (0-2)
HX = (640, 1280)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.12, 640, 640), (W_(0, "two") + 0.4, 1.08, 680, 640), (t1 + 0.3, 1.0, 960, 560),
                             (W_(1, "six", 1) + 0.3, 1.04, 960, 560), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 0, grid=1.0)
    ground(ctx, 820, 1.0)
    da = P(t, t2 - 0.3, t2 + 0.3)
    group(ctx)
    p1 = P(t, W_(0, "two") - 0.3, W_(0, "two") + 0.5)
    brick_column(ctx, HX[0], 820, 2.0, 1.0, p=p1)
    p2 = P(t, W_(1, "twelve") - 0.4, W_(1, "twelve") + 1.4, LIN)
    brick_column(ctx, HX[1], 820, 12.2, 1.0, p=p2)
    odo(ctx, "₹2 LAKH CR", HX[0], 820 - 2 * BH - 40, 54, WHITE, P(t, W_(0, "two") - 0.1, W_(0, "lakh") + 0.4))
    odo(ctx, "₹12.2 LAKH CR", HX[1], 820 - 12.2 * BH - 40, 62, AMBER2, P(t, W_(1, "twelve") + 0.8, W_(1, "thousand") + 0.4))
    label(ctx, "2014-15", HX[0], 870, P(t, t0 - 0.2, t0 + 0.3), 30, MUTED, 3)
    label(ctx, "2026-27, BUDGETED", HX[1], 870, P(t, t1 - 0.2, t1 + 0.3), 30, MUTED, 3)
    sa = P(t, W_(1, "six", 1) - 0.3, W_(1, "six", 1) + 0.1, eback)
    if sa > 0:
        arrow(ctx, HX[0] + 110, 820 - 2 * BH - 110, HX[1] - 130, 820 - 11.5 * BH, clamp(sa), AMBER, 7, curve=-0.25)
        chip(ctx, "6 TIMES", 960, 400, clamp(sa), size=44, fill=0.95, tcol=INK)
    label(ctx, "CENTRAL GOVERNMENT CAPITAL SPENDING", 960, 300, P(t, W_(0, "building") - 0.3, W_(0, "building")) * (1 - P(t, W_(1, "six", 1) - 0.4, W_(1, "six", 1) - 0.1)), 30, AMBER2, 3)
    ungroup(ctx, 1 - 0.9 * da)
    if da > 0:
        for k, (kind, w) in enumerate((("road", "roads"), ("rail", "railway"), ("bridge", "bridges"), ("port", "ports"))):
            q = P(t, W_(2, w) - 0.3, W_(2, w) + 0.1, eback)
            if q <= 0: continue
            x = 420 + k * 360; y = 520
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
            panel(ctx, x - 140, y - 140, 280, 280, 1.0, r=24, accent=AMBER)
            infra_icon(ctx, kind, x, y - 20, 110, 1.0, WHITE)
            label(ctx, ("ROADS", "RAILWAYS", "BRIDGES", "PORTS")[k], x, y + 100, 1.0, 26, AMBER2, 3)
            ctx.restore()
    ctx.restore()
    qchips(ctx, t, [("WHAT IS IT?", W_(2, "what")), ("WHY DO IT?", W_(2, "why")), ("WHAT DOES IT COST?", W_(2, "cost") - 0.2)], 790)
    src_tag(ctx, SRC_F, P(t, W_(0, "two"), W_(0, "two") + 0.5) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "riser", 0.25)
for _k in range(2): ev(W_(0, "two") - 0.3 + _k * 0.25, "stack", 0.4)
for _k in range(12): ev(W_(1, "twelve") - 0.4 + _k * 0.115, "stack", 0.28)
ev(W_(0, "two") - 0.1, "tick", 0.3); ev(W_(1, "twelve") + 0.8, "tick", 0.3)
ev(W_(1, "six", 1) - 0.3, "impact", 0.5); SHAKE.append((W_(1, "six", 1) - 0.2, 0.6))
for _w in ("roads", "railway", "bridges", "ports"): ev(W_(2, _w) - 0.3, "pop", 0.4)
for _w, _n in (("what", 0), ("why", 0)): ev(W_(2, _w, _n) - 0.1, "pop", 0.35)
ev(W_(2, "cost") - 0.3, "pop", 0.35)


# =========================================================== B  the village well (3-8)
WX, WB, WS = 1180, 760, 120
def scene_well(ctx, t):
    t3, t4, t5, t6, t7, t8 = L(3), L(4), L(5), L(6), L(7), L(8)
    cut = P(t, t6 - 0.2, t6 + 0.8, eio) * (1 - P(t, t7 - 0.1, t7 + 0.5, eio))
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.18, 700, 640), (t3 + 1.2, 1.06, 820, 600), (t4 + 0.4, 1.1, 640, 560), (LE(4) - 0.3, 1.1, 640, 560),
                             (t5 + 0.5, 1.12, 1050, 620), (LE(5), 1.12, 1100, 640), (t6 + 0.7, 1.0, 1080, 700), (t7 + 0.4, 1.0, 1080, 700),
                             (t7 + 1.4, 1.0, 960, 560), (t8, 1.0, 960, 560), (LE(8) + 0.5, 1.03, 960, 560)], wob=0.35)
    grow = P(t, W_(7, "crops") - 0.5, W_(7, "crops") + 1.4)
    village_land(ctx, t, 1.0, 560, green=0.55 * grow)
    tree(ctx, 220, 600, 110, 1.0, 0.3 + 0.7 * grow, t)
    hut(ctx, 460, 640, 80, 1.0)
    crops(ctx, 1380, 1880, 700, 70, max(0.15, grow), 1.0, t)
    # the family
    fam = P(t, W_(3, "family") - 0.4, W_(3, "family") + 0.2)
    for k, (dx, s, c) in enumerate(((0, 46, hexc("E8C35A")), (70, 40, hexc("F0656A")), (125, 28, hexc("7BD389")))):
        figure(ctx, 600 + dx, 760, s, c, fam, female=(k == 1))
    # monthly bills that burn away
    bt = W_(4, "gone") - 0.2
    for k, (lab, w) in enumerate((("FOOD", "food"), ("RENT", "rent"), ("SCHOOL", "school"))):
        q = P(t, W_(4, w) - 0.3, W_(4, w) + 0.1, eback)
        burn = P(t, bt + k * 0.12, bt + 1.0 + k * 0.12, LIN)
        if q > 0 and burn < 1:
            x = 520 + k * 150; y = 440 + (k % 2) * 30
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
            bill(ctx, x, y, 90, lab, 1.0, burn, rot=(-0.08, 0.05, -0.03)[k], seed=k)
            ctx.restore()
    calendar_page(ctx, 340, 330, 110, 1, P(t, W_(4, "every") - 0.3, W_(4, "every")) * (1 - P(t, t5 - 0.3, t5)), flip=P(t, bt + 0.4, bt + 1.0))
    # saving, then digging the well
    sv = P(t, W_(5, "saves") - 0.3, W_(5, "saves") + 0.6)
    pay = P(t, W_(5, "pays") - 0.2, W_(5, "pays") + 0.8, eio)
    if sv > 0 and pay < 1:
        for k in range(6):
            q = clamp(sv * 6 - k)
            if q <= 0: continue
            x0, y0 = 730, 720 - k * 14
            x = mix(x0, WX - 60, pay); y = mix(y0, WB - 40 - 120 * math.sin(math.pi * pay), pay)
            coin(ctx, x, y, 22, q * (1 - P(pay, 0.85, 1.0)))
    built = P(t, W_(5, "dig") - 0.2, LE(5) + 0.8, LIN)
    dg = P(t, W_(5, "dig") - 0.4, W_(5, "dig")) * (1 - P(t, LE(5) + 0.6, LE(5) + 1.0))
    if dg > 0:
        digger(ctx, WX - 200, WB + 4, 46, t, dg, 0.0)
        digger(ctx, WX + 210, WB + 4, 46, t, dg, 1.7, col=hexc("F0A45A"))
        for k in range(5):
            u = (t * 1.4 + k / 5) % 1.0
            ctx.set_source_rgba(*SOIL_L[:3], 0.6 * dg * (1 - u)); ctx.new_path(); ctx.arc(WX + (k - 2) * 50 + u * (k - 2) * 30, WB - 20 - math.sin(math.pi * u) * 120, 7, 0, 6.283); ctx.fill()
    water = P(t, W_(6, "water") - 0.4, W_(6, "water") + 1.2)
    bk = 0.5 - 0.5 * math.cos((t - t7) * 2.2) if t > t7 - 0.2 else 0.0
    if t > LE(5) - 1.0 or built > 0:
        well(ctx, WX, WB, WS, 1.0, built, water, t, bucket=bk * P(t, t7 - 0.4, t7), cut=cut, depth=260)
    ca = P(t, W_(6, "costs") - 0.3, W_(6, "costs")) * (1 - P(t, W_(6, "water") - 0.3, W_(6, "water")))
    chip(ctx, "COSTS A LOT AT THE START", WX, 300, ca, col=RED, size=30, fill=0.95, tcol=INK)
    ya = P(t, W_(6, "many") - 0.3, W_(6, "many")) * (1 - P(t, t7 + 0.4, t7 + 0.8))
    if ya > 0:
        yr = 1 + int(9 * P(t, W_(6, "many") - 0.2, LE(6) + 0.6, LIN))
        chip(ctx, f"WATER, YEAR {yr}", WX, 300, ya, col=BLUE, size=34, fill=0.95, tcol=INK)
    # line 7: what the well gives
    for k, (s, w, col) in enumerate((("SAVES TIME", "saves", BLUE), ("HELPS THE CROPS", "crops", GOOD), ("NEIGHBOURS BUY WATER", "neighbours", AMBER))):
        q = P(t, W_(7, w) - 0.3, W_(7, w), eback) * (1 - P(t, t8 - 0.4, t8))
        if q > 0: chip(ctx, s, 520 + k * 460, 420, clamp(q), col=col, size=28, fill=0.95, tcol=INK)
    na = P(t, W_(7, "neighbours") - 0.4, W_(7, "neighbours")) * (1 - P(t, t8 - 0.3, t8))
    if na > 0:
        nx = mix(1700, WX + 230, P(t, W_(7, "neighbours") - 0.4, W_(7, "buy")))
        figure(ctx, nx, 760, 40, hexc("B39DDB"), na)
        bucket_icon(ctx, nx - 40, 700, 30, na, P(t, W_(7, "buy"), W_(7, "water")))
        if t > W_(7, "buy"): coin(ctx, mix(nx - 20, WX + 60, P(t, W_(7, "buy"), W_(7, "water"))), 650, 18, na)
    # line 8: the choice
    va = P(t, t8 - 0.3, t8 + 0.2)
    if va > 0:
        dim(ctx, 0.6 * va)
        for k, (s, x, col) in enumerate((("THIS MONTH'S BILLS", 620, RED), ("WELLS THAT LAST", 1300, GOOD))):
            q = P(t, W_(8, ("bills", "wells")[k]) - 0.4, W_(8, ("bills", "wells")[k]), eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 560); SC(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -560)
            panel(ctx, x - 250, 360, 500, 420, 1.0, r=26, accent=col)
            if k == 0:
                for j in range(3): bill(ctx, x - 100 + j * 100, 520 + (j % 2) * 24, 70, ("FOOD", "RENT", "FEES")[j], 1.0, rot=(j - 1) * 0.1)
            else:
                well(ctx, x, 640, 90, 1.0, 1.0, 1.0, t)
            label(ctx, s, x, 730, 1.0, 30, col, 2)
            ctx.restore()
        font(ctx, 44, "Black"); text(ctx, "or", 960, 575, A_(MUTED, va), align="center")
        label(ctx, "THE GOVERNMENT'S CHOICE TOO", 960, 300, P(t, W_(8, "governments") - 0.2, W_(8, "governments") + 0.3), 34, AMBER2, 3)
    ctx.restore()
    example_tag(ctx, P(t, t3, t3 + 0.4) * (1 - P(t, t8 - 0.4, t8)))
ev(L(3) - 0.1, "wind", 0.25); ev(W_(3, "family") - 0.4, "pop", 0.3)
for _w in ("food", "rent", "school"): ev(W_(4, _w) - 0.3, "paper", 0.4)
ev(W_(4, "gone") - 0.2, "ignite", 0.4); ev(W_(4, "gone") + 0.2, "fade", 0.3)
ev(W_(5, "saves") - 0.3, "coins", 0.4); ev(W_(5, "pays") - 0.1, "coinflip", 0.35)
for _k in range(6): ev(W_(5, "dig") - 0.2 + _k * 0.62, "shovel", 0.35)
ev(W_(5, "dig") + 0.1, "hammer", 0.25); ev(LE(5) + 0.4, "stone", 0.4)
ev(W_(6, "costs") - 0.3, "blip", 0.3); ev(W_(6, "water") - 0.4, "fill", 0.45); ev(W_(6, "water") + 0.2, "stream", 0.3)
ev(W_(6, "many") - 0.3, "tick", 0.3)
ev(L(7) - 0.2, "creak", 0.3); ev(L(7) + 1.2, "splash", 0.35)
for _w in ("saves", "crops", "neighbours"): ev(W_(7, _w) - 0.3, "pop", 0.35)
ev(W_(7, "crops") - 0.4, "sprout", 0.35); ev(W_(7, "buy"), "coinflip", 0.3)
ev(L(8) - 0.3, "whoosh", 0.3); ev(W_(8, "bills") - 0.4, "pop", 0.4); ev(W_(8, "wells") - 0.4, "pop", 0.4)


# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9, t10 = L(9), L(10)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (LE(10) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.6)
    headline(ctx, "So, three questions", 300, t, t9, 64, WHITE, hi={2})
    items = (("What is capital spending?", "well", W_(10, "what")), ("How much has it grown?", "grow", W_(10, "how")), ("Why does it matter?", "why", W_(10, "why")))
    for k, (s, kind, tt) in enumerate(items):
        q = P(t, tt - 0.3, tt + 0.2, eback)
        if q <= 0: continue
        x = 440 + k * 520; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        panel(ctx, x - 230, y - 200, 460, 400, 1.0, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"QUESTION {k + 1}", x, y - 150, A_(AMBER2, 1), align="center", spacing=5)
        if kind == "well":
            well(ctx, x, y + 30, 70, 1.0, 1.0, 1.0, t)
        elif kind == "grow":
            brick_column(ctx, x - 60, y + 40, 2, 1.0, bw=70, bh=22)
            brick_column(ctx, x + 60, y + 40, 6, 1.0, bw=70, bh=22)
            arrow(ctx, x - 40, y - 40, x + 30, y - 110, 1.0, AMBER, 5, head=14)
        else:
            infra_icon(ctx, "road", x - 40, y - 20, 90, 1.0, WHITE)
            for j in range(3):
                ctx.new_path(); ctx.set_source_rgba(*AMBER2[:3], 0.8 - j * 0.22); ctx.set_line_width(4); ctx.arc(x - 40, y - 20, 70 + j * 30 + 8 * math.sin(t * 3 + j), -0.9, 0.9); ctx.stroke()
        font(ctx, 28, "Black"); lines_in(ctx, s, x, y + 120, 400, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(9) - 0.1, "whoosh", 0.3)
for _w in ("what", "how", "why"): ev(W_(10, _w) - 0.3, "pop", 0.45)


# =========================================================== D  what capital spending is (11-17)
LPX, RPX, PNY = 560, 1360, 640
def scene_what(ctx, t):
    T = {i: L(i) for i in range(11, 19)}
    ctx.save(); cam(ctx, t, [(T[11] - 0.6, 1.04, 960, 560), (T[12], 1.0, 960, 560), (T[13] + 0.4, 1.1, 720, 600), (LE(13) - 0.2, 1.1, 720, 600),
                             (T[14] + 0.4, 1.1, 1200, 600), (LE(14) - 0.2, 1.1, 1200, 600), (T[15] + 0.3, 1.0, 960, 560), (LE(17) + 0.4, 1.03, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[11], T[12] + 0.6, 1, "What capital spending is")
    # line 12: one coin splits two ways
    sp = P(t, W_(12, "two") - 0.4, W_(12, "ways") + 0.2, eio)
    ca = P(t, T[12] - 0.2, T[12] + 0.3) * (1 - P(t, T[13] + 0.4, T[13] + 0.8))
    if ca > 0:
        coin(ctx, 960, mix(420, 360, sp), 60, ca)
        if sp > 0:
            arrow(ctx, 900, 420, LPX + 120, 520, sp * ca, RED, 7, curve=0.2)
            arrow(ctx, 1020, 420, RPX - 120, 520, sp * ca, GOOD, 7, curve=-0.2)
    pa = P(t, W_(12, "two") - 0.2, W_(12, "ways") + 0.2)
    for k, (x, col, title, sub) in enumerate(((LPX, RED, "DAY TO DAY", "USED UP"), (RPX, GOOD, "CAPITAL", "LASTS"))):
        if pa <= 0: continue
        panel(ctx, x - 330, PNY - 170, 660, 470, pa, r=26, accent=col)
        label(ctx, title, x, PNY - 115, pa, 40, col, 4)
        sa = P(t, (W_(13, "used") if k == 0 else W_(14, "last")) - 0.3, (W_(13, "used") if k == 0 else W_(14, "last")) + 0.1)
        if sa > 0: stamp(ctx, sub, x + 210, PNY - 200, t, (W_(13, "used") if k == 0 else W_(14, "last")) - 0.25, 30, col, rot=0.08)
    # line 13: day-to-day items appear, then fade away to ash
    used = P(t, W_(13, "subsidies") + 0.3, LE(13) + 0.6)
    for k, (kind, w, lab) in enumerate((("salary", "salaries", "SALARIES"), ("pension", "pensions", "PENSIONS"), ("interest", "interest", "INTEREST"), ("subsidy", "subsidies", "SUBSIDIES"))):
        q = P(t, W_(13, w) - 0.3, W_(13, w) + 0.1, eback)
        if q <= 0: continue
        x = LPX - 225 + k * 150; y = PNY + 40
        fa = 1 - 0.75 * P(t, W_(13, "subsidies") + 0.3 + k * 0.1, W_(13, "subsidies") + 1.0 + k * 0.1)
        ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
        spend_icon(ctx, kind, x, y, 70, fa, WHITE)
        font(ctx, 18, "Black"); text(ctx, lab, x, y + 80, A_(MUTED, fa), align="center", spacing=1)
        ctx.restore()
        for j in range(6):
            u = (used * 1.5 - j * 0.1)
            if 0 < u < 1:
                ctx.set_source_rgba(0.5, 0.5, 0.55, 0.6 * (1 - u)); ctx.new_path(); ctx.arc(x + (j - 2.5) * 12, y - u * 160, 4, 0, 6.283); ctx.fill()
    # line 14: things that last
    for k, (kind, w, lab) in enumerate((("road", "highway", "HIGHWAY"), ("rail", "railway", "RAILWAY"), ("power", "power", "POWER LINE"), ("port", "port", "PORT"))):
        q = P(t, W_(14, w) - 0.3, W_(14, w) + 0.1, eback)
        if q <= 0: continue
        x = RPX - 225 + k * 150; y = PNY + 40
        ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
        infra_icon(ctx, kind, x, y, 70, 1.0, WHITE)
        font(ctx, 18, "Black"); text(ctx, lab, x, y + 80, A_(GOOD, 1.0), align="center", spacing=1)
        ctx.restore()
    # line 15: the teacher's salary and the school
    ta = P(t, W_(15, "teachers") - 0.3, W_(15, "teachers") + 0.1)
    if ta > 0:
        figure(ctx, LPX - 60, PNY + 250, 32, hexc("E8C35A"), ta, female=True)
        spend_icon(ctx, "salary", LPX + 40, PNY + 200, 44, ta * P(t, W_(15, "salary") - 0.3, W_(15, "salary")), AMBER2)
    sa = P(t, W_(15, "school") - 0.3, W_(15, "school") + 0.1, eback)
    if sa > 0:
        ctx.save(); ctx.translate(RPX, PNY + 220); SC(ctx, clamp(sa, 0, 1.15)); ctx.translate(-RPX, -(PNY + 220))
        infra_icon(ctx, "school", RPX, PNY + 220, 80, 1.0, hexc("E8C35A")); ctx.restore()
    # line 16: the word capex
    xa = P(t, T[16] - 0.3, T[16] + 0.1) * (1 - P(t, T[17] - 0.3, T[17]))
    if xa > 0:
        bubble(ctx, 460, 196, 1000, 100, xa)
        cx_ = P(t, W_(16, "capex") - 0.3, W_(16, "capex"))
        font(ctx, 44, "Black")
        text(ctx, "CAPITAL EXPENDITURE", 960, 262, A_(WHITE, xa * (1 - cx_)), align="center", spacing=2)
        text(ctx, "CAPEX", 960, 262, A_(AMBER2, xa * cx_), align="center", spacing=8)
    # line 17: the well, not the bills
    wa = P(t, W_(17, "well") - 0.3, W_(17, "well") + 0.1, eback)
    if wa > 0:
        chip(ctx, "THE WELL", RPX, 270, clamp(wa), col=GOOD, size=36, fill=0.95, tcol=INK)
        ba = P(t, W_(17, "monthly") - 0.3, W_(17, "monthly"))
        chip(ctx, "NOT THE MONTHLY BILLS", LPX, 270, ba, col=RED, size=30, fill=0.95, tcol=INK)
    ctx.restore()
ev(L(12) - 0.1, "coinflip", 0.35); ev(W_(12, "two") - 0.3, "whoosh", 0.3)
for _w in ("salaries", "pensions", "interest", "subsidies"): ev(W_(13, _w) - 0.3, "pop", 0.35)
ev(W_(13, "used") - 0.25, "stamp", 0.4); ev(W_(13, "subsidies") + 0.3, "fade", 0.3)
for _w in ("highway", "railway", "power", "port"): ev(W_(14, _w) - 0.3, "stack", 0.4)
ev(W_(14, "last") - 0.25, "stamp", 0.4)
ev(W_(15, "teachers") - 0.3, "pop", 0.3); ev(W_(15, "school") - 0.3, "build", 0.4)
ev(L(16) - 0.3, "whoosh", 0.25); ev(W_(16, "capex") - 0.3, "ding", 0.4)
ev(W_(17, "well") - 0.3, "pop", 0.4); ev(W_(17, "monthly") - 0.3, "pop", 0.35)


# =========================================================== E  how much it has grown (18-22)
GX = (520, 960, 1400); GB = 820
GVALS = ((2.0, "2014-15", "₹2 LAKH CR", 19), (11.2, "2025-26 BUDGET", "₹11.2 LAKH CR", 20), (12.2, "2026-27 BUDGET", "₹12.2 LAKH CR", 21))
def scene_grow(ctx, t):
    T = {i: L(i) for i in range(18, 24)}
    sh = P(t, T[22] - 0.4, T[22] + 0.2)
    ctx.save(); cam(ctx, t, [(T[18] - 0.6, 1.04, 960, 560), (T[19], 1.0, 960, 560), (T[19] + 0.6, 1.1, 640, 640), (LE(19), 1.1, 640, 640),
                             (T[20] + 0.6, 1.0, 960, 580), (LE(21), 1.0, 960, 580), (T[22] + 0.4, 1.02, 960, 560), (LE(22) + 0.3, 1.0, 960, 540)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.6)
    q_heading(ctx, t, T[18], T[19] + 0.5, 2, "How much it has grown")
    if sh < 1:
        group(ctx)
        ctx.set_source_rgba(1, 1, 1, 0.18); ctx.rectangle(300, GB, 1320, 2); ctx.fill()
        for k, (v, yr, lab, ln) in enumerate(GVALS):
            g0 = W_(ln, ("two", "eleven", "twelve")[k]) - 0.4
            p = P(t, g0, g0 + (0.8 if k == 0 else 1.6), LIN)
            brick_column(ctx, GX[k], GB, v, 1.0, p=p)
            label(ctx, lab, GX[k], GB - v * BH - 30, P(t, g0 + 1.0, g0 + 1.5), 32, AMBER2 if k == 2 else WHITE, 2)
            ya0 = T[19] + 0.3 if k == 0 else g0 - 0.3
            label(ctx, yr, GX[k], GB + 46, P(t, ya0, ya0 + 0.4), 26, MUTED, 3)
        label(ctx, "CENTRAL GOVERNMENT CAPITAL SPENDING", 640, 420, P(t, T[19] + 0.4, T[19] + 0.9) * (1 - P(t, T[20] - 0.3, T[20])), 30, AMBER2, 3)
        chip(ctx, "ONE ROW OF BRICKS = ₹1 LAKH CRORE", 360, 330, P(t, W_(19, "two") + 0.6, W_(19, "two") + 1.0) * (1 - P(t, T[21] - 0.4, T[21])),
             col=AMBER, size=24, fill=0.9, tcol=INK, align="left")
        ungroup(ctx, 1 - sh)
    if sh > 0:
        group(ctx)
        label(ctx, "CAPITAL SPENDING AS A SHARE OF THE ECONOMY", 960, 300, 1.0, 30, AMBER2, 3)
        x0, x1 = 420, 1620   # 0 to 4 percent
        for v in range(5):
            x = mix(x0, x1, v / 4)
            ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(x, 400, 2, 380); ctx.fill()
            font(ctx, 22, "Bold"); text(ctx, f"{v}%", x, 820, A_(MUTED, 1), align="center")
        for k, (v, yr, w) in enumerate(((1.6, "2014-15", "one"), (3.1, "2025-26", "three"))):
            p = P(t, W_(22, w) - 0.3, W_(22, w) + 0.9, eo3)
            if p <= 0: continue
            y = 470 + k * 170
            ctx.set_source_rgba(*(WHITE if k == 0 else AMBER)[:3], 0.9); rrect(ctx, x0, y - 45, (x1 - x0) * v / 4 * p, 90, 14); ctx.fill()
            font(ctx, 26, "Black"); text(ctx, yr, x0 - 30, y + 9, A_(MUTED, 1), align="right")
            label(ctx, f"{v}%", x0 + (x1 - x0) * v / 4 * p + 70, y + 14, clamp(p * 2 - 1), 40, AMBER2 if k else WHITE, 1)
        da = P(t, W_(22, "three") + 0.8, W_(22, "three") + 1.2, eback)
        chip(ctx, "ABOUT DOUBLE", 1450, 720, clamp(da), col=GOOD, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, sh)
    ctx.restore()
    src_tag(ctx, SRC_F, P(t, T[19], T[19] + 0.5) * (1 - P(t, T[22] - 0.3, T[22])))
    src_tag(ctx, SRC_S, P(t, T[22], T[22] + 0.5) * (1 - P(t, LE(22), LE(22) + 0.3)))
ev(L(19) - 0.2, "whoosh", 0.25)
for _k in range(2): ev(W_(19, "two") - 0.4 + _k * 0.4, "stack", 0.4)
for _ln, _w, _n in ((20, "eleven", 11), (21, "twelve", 12)):
    for _k in range(_n): ev(W_(_ln, _w) - 0.4 + _k * 1.6 / _n, "stack", 0.25)
ev(L(22) - 0.4, "whoosh", 0.3); ev(W_(22, "one") - 0.3, "slide", 0.3); ev(W_(22, "three") - 0.3, "slide", 0.35); ev(W_(22, "three") + 0.8, "pop", 0.4)


# =========================================================== F  roads (23-27)
RX0, RX1, RY = 160, 1760, 520
def scene_roads(ctx, t):
    T = {i: L(i) for i in range(23, 29)}
    ctx.save(); cam(ctx, t, [(T[23] - 0.4, 1.06, 960, 560), (T[24], 1.0, 960, 560), (LE(25), 1.0, 960, 560), (T[26] + 0.3, 1.0, 960, 600), (LE(27) + 0.3, 1.0, 960, 610)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.4)
    label(ctx, "NATIONAL HIGHWAYS, LENGTH", 960, 300, P(t, T[23] - 0.2, T[23] + 0.3), 32, AMBER2, 3)
    p1 = P(t, T[24] + 0.2, W_(24, "kilometres") + 0.2, eio)
    p2 = P(t, W_(25, "one") - 0.3, W_(25, "kilometres") + 0.2, eio)
    built = 91.287 / 146.572 * p1 + (1 - 91.287 / 146.572) * p2
    build_road(ctx, RX0, RX1, RY, 90, built, 1.0, t, traffic=0)
    x91 = mix(RX0, RX1, 91.287 / 146.572)
    if p1 > 0.9:
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_dash([10, 8]); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(x91, RY - 40); ctx.line_to(x91, RY + 130); ctx.stroke(); ctx.set_dash([])
    odo(ctx, "91,000 KM", mix(RX0, x91, 0.5), RY + 170, 48, WHITE, P(t, W_(24, "ninety") - 0.1, W_(24, "kilometres") + 0.3))
    label(ctx, "2014", mix(RX0, x91, 0.5), RY - 40, P(t, T[24] + 0.4, T[24] + 0.9), 28, MUTED, 3)
    odo(ctx, "1,46,000 KM", 1500, RY - 70, 48, AMBER2, P(t, W_(25, "one") + 0.4, W_(25, "kilometres") + 0.3))
    label(ctx, "MARCH 2026", 1500, RY - 140, P(t, W_(25, "march") - 0.3, W_(25, "march")), 28, MUTED, 3)
    ga = P(t, W_(25, "sixty") - 0.3, W_(25, "sixty") + 0.1, eback)
    chip(ctx, "+61%", mix(x91, RX1, 0.5), RY + 170, clamp(ga), col=GOOD, size=40, fill=0.95, tcol=INK)
    # lines 26-27: building speed, km per day
    sa = P(t, T[26] - 0.3, T[26] + 0.2)
    if sa > 0:
        label(ctx, "BUILT EACH DAY", 960, 790, sa, 28, AMBER2, 3)
        for k, (v, yr, w, ln) in enumerate(((11.6, "2013-14", "twelve", 26), (34, "2025", "thirty", 27))):
            p = P(t, W_(ln, w) - 0.4, W_(ln, w) + 0.8, LIN)
            y = 840 + k * 64
            font(ctx, 24, "Black"); text(ctx, yr, 380, y + 30, A_(MUTED, sa), align="right")
            if p > 0:
                build_road(ctx, 420, 420 + v * 34, y, 40, p, sa, t)
                label(ctx, f"{'12' if k == 0 else '34'} KM A DAY", 420 + v * 34 * p + (130 if p < 0.999 else 110), y + 30, clamp(p * 3 - 2), 28, WHITE if k == 0 else AMBER2, 1)
        xa = P(t, W_(27, "day") - 0.2, W_(27, "day") + 0.2, eback)
        chip(ctx, "ALMOST 3 TIMES AS FAST", 1560, 790, clamp(xa), col=GOOD, size=26, fill=0.95, tcol=INK)
    ctx.restore()
    src_tag(ctx, SRC_R, P(t, T[24], T[24] + 0.5) * (1 - P(t, LE(27), LE(27) + 0.3)))
ev(L(23) - 0.2, "whoosh", 0.25); ev(L(24) + 0.1, "engine", 0.4); ev(W_(24, "ninety") - 0.1, "tick", 0.25)
ev(W_(25, "one") - 0.3, "engine", 0.45); ev(W_(25, "sixty") - 0.3, "pop", 0.45)
ev(W_(26, "twelve") - 0.4, "engine", 0.3); ev(W_(27, "thirty") - 0.4, "engine", 0.35); ev(W_(27, "day") - 0.2, "ding", 0.35)


# =========================================================== G  railways (28)
def scene_rail(ctx, t):
    t28 = L(28)
    ctx.save(); cam(ctx, t, [(t28 - 0.4, 1.06, 960, 560), (t28 + 0.8, 1.0, 960, 560), (LE(28) + 0.4, 1.02, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.4)
    label(ctx, "RAILWAY BUDGET", 960, 300, P(t, t28 - 0.2, t28 + 0.3), 32, AMBER2, 3)
    p1 = P(t, W_(28, "thirty") - 0.4, W_(28, "thirty") + 0.6)
    p2 = P(t, W_(28, "two", 1) - 0.4, W_(28, "two", 1) + 1.6, LIN)
    brick_column(ctx, 640, 760, 0.32 * 4, 1.0, p=p1, bw=160, bh=BH)
    brick_column(ctx, 1240, 760, 2.78 * 4, 1.0, p=p2, bw=160, bh=BH)
    label(ctx, "₹32,000 CR", 640, 760 - 1.28 * BH - 30, P(t, W_(28, "thirty") + 0.3, W_(28, "thirty") + 0.7), 32, WHITE, 2)
    label(ctx, "₹2.78 LAKH CR", 1240, 760 - 11.12 * BH - 30, P(t, W_(28, "two", 1) + 1.2, W_(28, "two", 1) + 1.6), 34, AMBER2, 2)
    label(ctx, "2014-15", 640, 800, P(t, W_(28, "thirty") - 0.2, W_(28, "thirty") + 0.2), 26, MUTED, 3)
    label(ctx, "2026-27 BUDGET", 1240, 800, P(t, W_(28, "two", 1) - 0.2, W_(28, "two", 1) + 0.2), 26, MUTED, 3)
    rail_track(ctx, -100, W + 100, 880, 1.0, 1.0)
    u = P(t, t28 + 0.2, LE(28) + 0.4, LIN)
    train(ctx, mix(-200, 2600, u), 880, 60, 1.0, cars=4, t=t)
    chip(ctx, "ABOUT 9 TIMES", 1580, 520, P(t, W_(28, "two", 1) + 1.5, W_(28, "two", 1) + 1.9, eback), col=GOOD, size=30, fill=0.95, tcol=INK)
    ctx.restore()
    src_tag(ctx, SRC_F, P(t, t28, t28 + 0.5) * (1 - P(t, LE(28), LE(28) + 0.3)))
ev(L(28) + 0.2, "trainpass", 0.35); ev(W_(28, "thirty") - 0.4, "stack", 0.4)
for _k in range(11): ev(W_(28, "two", 1) - 0.4 + _k * 0.15, "stack", 0.25)
ev(W_(28, "two", 1) + 1.5, "pop", 0.4)


# =========================================================== H  why it matters: the well again (29-31)
def scene_why(ctx, t):
    T = {i: L(i) for i in range(29, 33)}
    ctx.save(); cam(ctx, t, [(T[29] - 0.6, 1.04, 960, 560), (T[30], 1.04, 960, 560), (T[30] + 0.8, 1.15, WX - 60, 640), (LE(30), 1.15, WX - 60, 640),
                             (T[31] + 0.6, 1.0, 1100, 580), (LE(31) + 0.4, 1.02, 1100, 580)], wob=0.35)
    ha = 1 - P(t, T[30] - 0.3, T[30])
    vg = P(t, T[30] - 0.4, T[30])
    grow = P(t, W_(31, "farm") - 0.5, LE(31) + 0.3)
    if vg > 0:
        group(ctx)
        village_land(ctx, t, 1.0, 560, green=0.6 * grow, heat=1 - grow, sun=(1720, 330))
        tree(ctx, 220, 600, 110, 1.0, 0.3 + 0.7 * grow, t)
        hut(ctx, 460, 640, 80, 1.0)
        crops(ctx, 1380, 1880, 700, 90, max(0.15, grow), 1.0, t)
        crops(ctx, 200, 760, 800, 80, grow, 1.0, t, rows=2)
        dg = P(t, W_(30, "digging") - 0.3, W_(30, "digging")) * (1 - P(t, T[31] - 0.3, T[31]))
        built = P(t, W_(30, "digging") - 0.2, LE(30), LIN) if t < T[31] else 1.0
        well(ctx, WX, WB, WS, 1.0, built, P(t, T[31] - 0.2, T[31] + 0.8), t, bucket=0.0)
        for k in range(3): digger(ctx, WX - 220 + k * 220 + (60 if k == 1 else 0), WB + 4 + (30 if k == 1 else 0), 44, t, dg, k * 1.3, col=(hexc("E8C35A"), hexc("F0A45A"), hexc("7BD389"))[k])
        wa = P(t, W_(30, "work") - 0.3, W_(30, "work"), eback) * (1 - P(t, T[31] - 0.3, T[31]))
        chip(ctx, "WORK NOW", WX, 410, clamp(wa), col=AMBER, size=36, fill=0.95, tcol=INK)
        if t > T[31] - 0.4:
            yr = 1 + int(9 * P(t, W_(31, "years") - 0.2, LE(31) + 0.3, LIN))
            chip(ctx, f"MORE CROPS, YEAR {yr}", WX, 340, P(t, W_(31, "years") - 0.3, W_(31, "years")), col=GOOD, size=34, fill=0.95, tcol=INK)
            for k in range(4):
                u = ((t - T[31]) * 0.6 + k / 4) % 1.0
                ctx.set_source_rgba(*WATER[:3], 0.7 * (1 - u) * P(t, T[31], T[31] + 0.5)); ctx.new_path(); ctx.arc(mix(WX + 120, 1500, u), WB - 20 + 30 * math.sin(u * 3), 7, 0, 6.283); ctx.fill()
        ungroup(ctx, vg)
    if ha > 0:
        group(ctx); stage(ctx, 1.0, 0, grid=0.5)
        q_heading(ctx, t, T[29], T[30], 3, "Why it matters for the economy")
        ungroup(ctx, ha)
    ctx.restore()
    example_tag(ctx, P(t, T[30], T[30] + 0.4) * (1 - P(t, LE(31) - 0.2, LE(31) + 0.2)))
for _k in range(5): ev(W_(30, "digging") - 0.2 + _k * 0.55, "shovel", 0.3)
ev(W_(30, "work") - 0.3, "pop", 0.4); ev(L(31) - 0.2, "fill", 0.35); ev(W_(31, "farm") - 0.4, "sprout", 0.4); ev(W_(31, "years") - 0.3, "tick", 0.3)


# =========================================================== I  building a highway: the multiplier (32-35)
SY = 640
def scene_site(ctx, t):
    T = {i: L(i) for i in range(32, 37)}
    opened = P(t, T[34] - 0.3, T[34] + 0.6)
    ctx.save(); cam(ctx, t, [(T[32] - 0.4, 1.06, 960, 580), (T[32] + 0.8, 1.0, 960, 560), (T[33] + 0.3, 1.0, 960, 540), (LE(33), 1.0, 960, 540),
                             (T[34] + 0.4, 1.08, 1000, 620), (LE(34), 1.08, 1100, 620), (T[35] + 0.3, 1.0, 960, 560), (LE(35) + 0.4, 1.02, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.3)
    ground(ctx, SY + 100, 1.0)
    rb = P(t, W_(32, "building") - 0.3, LE(33), LIN)
    build_road(ctx, 160, 1760, SY, 90, max(rb * 0.85, opened), 1.0, t)
    # builders, cement, steel
    ba = P(t, W_(32, "builders") - 0.3, W_(32, "builders") + 0.1) * (1 - opened)
    for k in range(4): hardhat(ctx, 300 + k * 120, SY + 230, 44, ba, t=t, ph=k)
    ca = P(t, W_(32, "cement") - 0.3, W_(32, "cement") + 0.1, eback) * (1 - opened)
    if ca > 0:
        for k in range(3): cement_bag(ctx, 900 + k * 70, SY + 240 - (40 if k == 1 else 0), 60, clamp(ca))
    sa = P(t, W_(32, "steel") - 0.3, W_(32, "steel") + 0.1, eback) * (1 - opened)
    if sa > 0: steel_bundle(ctx, 1180, SY + 240, 120, clamp(sa))
    for k, (s, w, x, col) in enumerate((("WORK FOR BUILDERS", "builders", 480, AMBER), ("ORDERS FOR CEMENT", "cement", 960, BLUE), ("AND STEEL", "steel", 1300, BLUE))):
        q = P(t, W_(32, w) - 0.3, W_(32, w)) * (1 - P(t, T[33] - 0.3, T[33]))
        chip(ctx, s, x, 440, q, col=col, size=26, fill=0.95, tcol=INK)
    # line 33: the firms then hire their own workers
    fa = P(t, T[33] - 0.2, T[33] + 0.3) * (1 - opened)
    if fa > 0:
        for k, (x, lab, w) in enumerate(((620, "CEMENT FIRM", "cement"), (960, "STEEL FIRM", "steel"), (1300, "MACHINE MAKER", "machines"))):
            q = P(t, W_(33, w) - 0.3, W_(33, w) + 0.1, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 400); SC(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -400)
            panel(ctx, x - 150, 300, 300, 190, fa, r=20, accent=AMBER)
            # small factory
            ctx.set_source_rgba(*WHITE[:3], fa); ctx.new_path(); ctx.move_to(x - 70, 400); ctx.line_to(x - 70, 350); ctx.line_to(x - 30, 370); ctx.line_to(x - 30, 350)
            ctx.line_to(x + 10, 370); ctx.line_to(x + 10, 340); ctx.line_to(x + 30, 340); ctx.line_to(x + 30, 330); ctx.line_to(x + 50, 330); ctx.line_to(x + 50, 400); ctx.close_path(); ctx.fill()
            font(ctx, 22, "Black"); text(ctx, lab, x, 450, A_(AMBER2, fa), align="center", spacing=1)
            ctx.restore()
            hw = P(t, W_(33, "hire") - 0.3 + k * 0.15, W_(33, "hire") + 0.3 + k * 0.15)
            for j in range(3):
                figure(ctx, x - 60 + j * 60, 560, 22, GOOD, fa * clamp(hw * 3 - j))
        ha = P(t, W_(33, "hire") - 0.3, W_(33, "hire"))
        chip(ctx, "AND HIRE WORKERS OF THEIR OWN", 960, 250, ha * fa, col=GOOD, size=28, fill=0.95, tcol=INK)
    # line 34: the road opens
    if opened > 0:
        for k in range(4):
            u = ((t - T[34]) * (0.45 + 0.08 * k) + k * 0.27) % 1.15
            truck(ctx, mix(100, 1900, u), SY + 52, 46, opened, col=[hexc("E0A33A"), hexc("C94F4F"), hexc("5CA0D9"), hexc("7BD389")][k])
        # market at the far end
        ma = P(t, W_(34, "markets") - 0.4, W_(34, "markets"))
        if ma > 0:
            panel(ctx, 1580, 360, 240, 160, ma, r=18, accent=GOOD)
            font(ctx, 28, "Black"); text(ctx, "MARKET", 1700, 455, A_(GOOD, ma), align="center", spacing=3)
        for k, (s, w, col) in enumerate((("FASTER TRUCKS", "faster", BLUE), ("GOODS ARRIVE SOONER", "sooner", GOOD), ("COSTS CAN FALL", "costs", AMBER))):
            q = P(t, W_(34, w) - 0.3, W_(34, w), eback) * (1 - P(t, T[35] - 0.4, T[35]))
            chip(ctx, s, 420 + k * 460, 860, clamp(q), col=col, size=28, fill=0.95, tcol=INK)
    # line 35: the multiplier
    ma = P(t, W_(35, "multiplier") - 0.4, W_(35, "multiplier") + 0.1)
    if ma > 0:
        for j in range(4):
            r = ((t - W_(35, "multiplier")) * 300 + j * 180) % 720
            ctx.new_path(); ctx.set_source_rgba(*AMBER2[:3], 0.5 * ma * (1 - r / 720)); ctx.set_line_width(5); ctx.arc(960, SY + 45, 60 + r, 0, 6.283); ctx.stroke()
        bubble(ctx, 560, 230, 800, 110, ma)
        font(ctx, 56, "Black"); text(ctx, "THE MULTIPLIER", 960, 305, A_(AMBER2, ma), align="center", spacing=4)
    ctx.restore()
ev(L(32) - 0.1, "engine", 0.3); ev(W_(32, "builders") - 0.3, "hammer", 0.35)
ev(W_(32, "cement") - 0.3, "sackdrop", 0.4); ev(W_(32, "steel") - 0.3, "clank", 0.4)
for _w in ("cement", "steel", "machines"): ev(W_(33, _w) - 0.3, "pop", 0.35)
ev(W_(33, "hire") - 0.3, "steps", 0.35)
ev(L(34) - 0.3, "truck", 0.45); ev(W_(34, "faster") - 0.3, "whoosh", 0.3); ev(W_(34, "sooner") - 0.3, "pop", 0.3); ev(W_(34, "costs") - 0.3, "pop", 0.3)
ev(W_(35, "multiplier") - 0.4, "riser", 0.3); ev(W_(35, "multiplier") - 0.05, "impact", 0.4)


# =========================================================== J  what studies find (36)
def scene_study(ctx, t):
    t36 = L(36)
    ctx.save(); cam(ctx, t, [(t36 - 0.3, 1.04, 960, 560), (LE(36) + 0.3, 1.0, 960, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.6)
    label(ctx, "WHAT STUDIES IN THE RESERVE BANK BULLETIN FIND", 960, 290, P(t, t36 - 0.2, t36 + 0.3), 30, AMBER2, 3)
    x0, x1, y0 = 360, 1600, 800
    ax = P(t, t36, t36 + 0.6)
    ctx.set_source_rgba(1, 1, 1, 0.3 * ax); ctx.rectangle(x0, y0, (x1 - x0) * ax, 3); ctx.fill(); ctx.rectangle(x0, y0 - 420 * ax, 3, 420 * ax); ctx.fill()
    font(ctx, 22, "Bold"); text(ctx, "YEARS AFTER THE SPENDING", x1, y0 + 44, A_(MUTED, ax), align="right", spacing=2)
    text(ctx, "LIFT TO THE ECONOMY", x0, y0 - 440, A_(MUTED, ax), spacing=2)
    def curve(peak, decay, p, col, lw):
        ctx.new_path(); n = 60
        for k in range(int(n * p) + 1):
            u = k / n; x = mix(x0, x1, u)
            y = y0 - peak * (u * 6) * math.exp(-u * 6 / decay) / (decay * math.exp(-1)) * 1.0
            (ctx.move_to if k == 0 else ctx.line_to)(x, y)
        ctx.set_source_rgba(*col[:3], 1); ctx.set_line_width(lw); ctx.stroke()
    pd = P(t, W_(36, "day") - 0.4, W_(36, "day") + 1.0, LIN)
    pc = P(t, W_(36, "capital") - 0.3, W_(36, "longer") + 0.4, LIN)
    if pd > 0: curve(120, 1.0, pd, RED, 7)
    if pc > 0: curve(330, 2.4, pc, GOOD, 9)
    label(ctx, "CAPITAL SPENDING", 1060, 430, P(t, W_(36, "capital") + 0.2, W_(36, "capital") + 0.6), 28, GOOD, 2)
    label(ctx, "DAY TO DAY SPENDING", 640, 720, P(t, W_(36, "day") - 0.1, W_(36, "day") + 0.3), 26, RED, 2)
    ma = P(t, W_(36, "more") - 0.3, W_(36, "more"), eback)
    chip(ctx, "MORE", 1460, 480, clamp(ma), col=GOOD, size=30, fill=0.95, tcol=INK)
    la = P(t, W_(36, "longer") - 0.3, W_(36, "longer"), eback)
    chip(ctx, "FOR LONGER", 1460, 560, clamp(la), col=GOOD, size=30, fill=0.95, tcol=INK)
    font(ctx, 20, "Bold"); text(ctx, "SHAPE ONLY, TO SHOW THE FINDING", x1, y0 + 80, A_(MUTED, 0.9 * ax), align="right", spacing=2)
    ctx.restore()
    src_tag(ctx, SRC_RB, P(t, t36, t36 + 0.5) * (1 - P(t, LE(36), LE(36) + 0.3)))
ev(L(36) - 0.1, "paper", 0.3); ev(W_(36, "capital") - 0.3, "draw", 0.4); ev(W_(36, "more") - 0.3, "pop", 0.4)
ev(W_(36, "longer") - 0.3, "pop", 0.4); ev(W_(36, "day") - 0.4, "draw", 0.3)


# =========================================================== K  what can go wrong (37-38)
def scene_risk(ctx, t):
    t37, t38 = L(37), L(38)
    ctx.save(); cam(ctx, t, [(t37 - 0.4, 1.06, 700, 600), (t37 + 0.8, 1.06, 700, 600), (LE(37), 1.04, 760, 600), (t38 + 0.6, 1.06, 1220, 600), (LE(38) + 0.4, 1.0, 960, 560)], wob=0.35)
    village_land(ctx, t, 1.0, 560, green=0.0, heat=1.0, sun=(1720, 330))
    # left: a well dug in the wrong place, dry and broken
    well(ctx, 560, 760, 110, 1.0, 1.0, 0.0, t, cut=P(t, t37 + 0.2, t37 + 1.0), depth=200, dry=True)
    qa = P(t, W_(37, "right") - 0.3, W_(37, "right"), eback)
    chip(ctx, "WRONG PLACE: NO WATER", 560, 300, clamp(qa), col=RED, size=28, fill=0.95, tcol=INK)
    ma = P(t, W_(37, "maintains") - 0.3, W_(37, "maintains"), eback)
    chip(ctx, "AND NEEDS UPKEEP", 560, 370, clamp(ma), col=AMBER, size=26, fill=0.95, tcol=INK)
    # right: an empty road with cracks and weeds
    ra = P(t, t38 - 0.3, t38 + 0.2)
    if ra > 0:
        build_road(ctx, 1000, 1820, 720, 80, 1.0, ra, t, cracks=P(t, W_(38, "looked") - 0.3, W_(38, "looked") + 0.6), weeds=P(t, W_(38, "few") - 0.2, W_(38, "few") + 1.0))
        chip(ctx, "FEW PEOPLE USE IT", 1410, 300, P(t, W_(38, "few") - 0.3, W_(38, "few")), col=RED, size=28, fill=0.95, tcol=INK)
        chip(ctx, "GIVES MUCH LESS BACK", 1410, 370, P(t, W_(38, "less") - 0.3, W_(38, "less")), col=AMBER, size=26, fill=0.95, tcol=INK)
    ctx.restore()
ev(L(37) - 0.1, "wind", 0.3); ev(W_(37, "right") - 0.3, "error", 0.35); ev(W_(37, "maintains") - 0.3, "pop", 0.3)
ev(W_(38, "few") - 0.3, "wind", 0.3); ev(W_(38, "looked") - 0.3, "crack", 0.35); ev(W_(38, "less") - 0.3, "pop", 0.3)


# =========================================================== L  how it is paid for (39-42)
JX = (620, 1000)
def scene_money(ctx, t):
    T = {i: L(i) for i in range(39, 44)}
    ctx.save(); cam(ctx, t, [(T[39] - 0.4, 1.04, 960, 560), (T[40], 1.0, 960, 560), (T[41] + 0.4, 1.04, 1180, 560), (LE(41), 1.04, 1180, 560),
                             (T[42] + 0.4, 1.0, 960, 560), (LE(42) + 0.4, 1.03, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    fa = 1 - P(t, T[42] - 0.4, T[42])
    if fa > 0:
        group(ctx)
        headline(ctx, "The money has to come from somewhere", 300, t, T[39] - 0.1, 54, WHITE, hi={5, 6})
        ground(ctx, 800, 1.0)
        ea = P(t, W_(40, "spends") - 0.3, W_(40, "spends") + 0.4)
        ra = P(t, W_(40, "earns") - 0.3, W_(40, "earns") + 0.4)
        brick_column(ctx, JX[0], 800, 9.0, 1.0, bw=200, bh=32, p=ra, col=hexc("4E8C5A"))
        brick_column(ctx, JX[1], 800, 12.0, 1.0, bw=200, bh=32, p=ea, col=BRICK)
        label(ctx, "WHAT IT EARNS", JX[0], 850, ra, 26, GOOD, 3)
        label(ctx, "WHAT IT SPENDS", JX[1], 850, ea, 26, RED, 3)
        ga = P(t, W_(40, "borrows") - 0.3, W_(40, "borrows") + 0.6)
        if ga > 0:
            y1 = 800 - 9 * 32; y2 = 800 - 12 * 32
            ctx.set_source_rgba(*AMBER[:3], 0.25 * ga); ctx.rectangle(JX[0] - 100, y2, 200, (y1 - y2) * ga); ctx.fill()
            ctx.set_source_rgba(*AMBER2[:3], ga); ctx.set_line_width(4); ctx.set_dash([12, 8]); rrect(ctx, JX[0] - 100, y2, 200, y1 - y2, 6); ctx.stroke(); ctx.set_dash([])
            font(ctx, 28, "Black"); text(ctx, "BORROWED", JX[0], (y1 + y2) / 2 + 10, A_(AMBER2, ga), align="center", spacing=2)
        font(ctx, 20, "Bold"); text(ctx, "HEIGHTS ONLY TO SHOW THE IDEA", 810, 900, A_(MUTED, 0.9 * ra), align="center", spacing=2)
        da = P(t, T[41] - 0.3, T[41] + 0.3)
        if da > 0:
            gauge(ctx, 1460, 700, 220, 4.3 * P(t, W_(41, "four") - 0.4, W_(41, "four") + 0.6), da, lo=0, hi=10, ticks=(0, 5, 10))
            label(ctx, "FISCAL DEFICIT", 1460, 388, da, 30, AMBER2, 3)
            label(ctx, "4.3% OF THE ECONOMY", 1460, 790, P(t, W_(41, "four") + 0.3, W_(41, "four") + 0.7), 34, WHITE, 1)
            label(ctx, "2026-27 BUDGET", 1460, 840, da, 24, MUTED, 3)
        ungroup(ctx, fa)
    qa = P(t, T[42] - 0.3, T[42] + 0.2)
    if qa > 0:
        group(ctx)
        village_land(ctx, t, 1.0, 560, green=0.6, heat=0.3, sun=(1720, 330))
        well(ctx, 960, 780, 120, 1.0, 1.0, 1.0, t)
        mg = P(t, W_(42, "chosen") - 0.4, W_(42, "chosen") + 0.3, eio)
        magnifier(ctx, mix(1500, 1010, mg), mix(400, 640, mg), 120, P(t, W_(42, "chosen") - 0.5, W_(42, "chosen") - 0.2))
        for k, (s, w) in enumerate((("CHOSEN WELL?", "chosen"), ("BUILT WELL?", "built"))):
            q = P(t, W_(42, w) - 0.3, W_(42, w), eback)
            if q <= 0: continue
            chip(ctx, s, 560 + k * 800, 320, clamp(q), col=AMBER, size=34, fill=0.95, tcol=INK)
            tick_mark(ctx, 560 + k * 800, 410, 46, P(t, W_(42, w), W_(42, w) + 0.4), GOOD)
        sa = P(t, W_(42, "not") - 0.3, W_(42, "not")) * (1 - P(t, W_(42, "chosen") - 0.6, W_(42, "chosen") - 0.3))
        chip(ctx, "NOT ONLY HOW MUCH IS SPENT", 960, 320, sa, col=WHITE, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, qa)
    ctx.restore()
    src_tag(ctx, SRC_B, P(t, T[41], T[41] + 0.5) * (1 - P(t, T[42] - 0.3, T[42])))
ev(L(39) - 0.2, "whoosh", 0.25)
for _k in range(9): ev(W_(40, "earns") - 0.3 + _k * 0.08, "stack", 0.2)
for _k in range(12): ev(W_(40, "spends") - 0.3 + _k * 0.06, "stack", 0.2)
ev(W_(40, "borrows") - 0.3, "paper", 0.4); ev(L(41) - 0.2, "whoosh", 0.25); ev(W_(41, "four") - 0.4, "needle", 0.4)
ev(L(42) - 0.3, "wind", 0.25); ev(W_(42, "chosen") - 0.4, "whoosh", 0.3)
for _w in ("chosen", "built"): ev(W_(42, _w) - 0.3, "pop", 0.4); ev(W_(42, _w), "ding", 0.3)


# =========================================================== M  recap (43-48)
def scene_recap(ctx, t):
    t43, t44 = L(43), L(44)
    ctx.save(); cam(ctx, t, [(t43 - 0.4, 1.04, 960, 560), (t44, 1.0, 960, 540), (LE(48) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    headline(ctx, "Let us put it together", 300, t, t43 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t44 - 0.3, t44))
    cards = (("THINGS THAT LAST", "Roads, railway lines and ports", 44),
             ("₹2 TO ₹12 LAKH CR", "A year, in a little over ten years", 45),
             ("+61% HIGHWAYS", "Built almost 3 times as fast", 46),
             ("THE RIGHT PROJECTS", "The benefit depends on the choice", 47),
             ("4.3% DEFICIT", "Part of it is paid for by borrowing", 48))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 250 + k * 355; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 165, y - 270, 330, 520, 1.0, r=26, accent=AMBER)
        if k == 0: well(ctx, x, y - 50, 70, 1.0, 1.0, 1.0, t)
        elif k == 1:
            brick_column(ctx, x - 55, y - 40, 2, 1.0, bw=70, bh=16)
            brick_column(ctx, x + 55, y - 40, 12, 1.0, bw=70, bh=16)
        elif k == 2: infra_icon(ctx, "road", x, y - 110, 120, 1.0, WHITE)
        elif k == 3:
            magnifier(ctx, x - 10, y - 130, 60, 1.0); infra_icon(ctx, "bridge", x - 10, y - 130, 60, 1.0, AMBER2)
        else: gauge(ctx, x, y - 70, 80, 4.3, 1.0, lo=0, hi=10, ticks=())
        font(ctx, 26, "Black"); lines_in(ctx, big, x, y + 90, 300, 32, A_(AMBER2, 1))
        font(ctx, 22, "Bold"); lines_in(ctx, small, x, y + 170, 290, 28, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(43) - 0.3, "riser", 0.35)
for _l in (44, 45, 46, 47, 48): ev(L(_l) - 0.3, "stack", 0.5)


# =========================================================== N  take-away (49-50)
def scene_take(ctx, t):
    t49, t50 = L(49), L(50)
    ha = P(t, t49 - 0.1, t49 + 0.3) * (1 - P(t, t50 - 0.4, t50))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t49 - 0.5, 1.0, 960, 540), (t50, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0, grid=0.5)
        headline(ctx, "One thing to take with you", 540, t, t49, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t50 - 0.2, t50 + 0.4)
    if pa > 0:
        hi = P(t, W_(50, "wells") - 0.3, W_(50, "wells") + 0.9, LIN)
        fin = P(t, W_(50, "spending", 1) - 0.4, W_(50, "spending", 1) + 0.2)
        ctx.save(); cam(ctx, t, [(t50 - 0.2, 1.06, 960, 600), (W_(50, "read") + 0.3, 1.0, 960, 600), (W_(50, "wells") - 0.4, 1.0, 960, 600),
                                 (W_(50, "wells") + 0.6, 1.12, 1180, 600), (W_(50, "spending", 1) - 0.4, 1.12, 1180, 600), (W_(50, "spending", 1) + 0.6, 1.0, 960, 580), (LE(50) + 1.2, 1.02, 960, 580)], wob=0.3)
        group(ctx)
        stage(ctx, 1.0, 0, grid=0.5)
        ledger(ctx, 960, 620, 1200, 460, 1.0 - 0.92 * fin, hi, t)
        mg = P(t, W_(50, "wells") - 0.6, W_(50, "wells") + 0.2, eio)
        magnifier(ctx, mix(700, 1240, mg), mix(560, 600, mg), 110, P(t, W_(50, "look") - 0.4, W_(50, "look")) * (1 - fin))
        if fin > 0:
            dim(ctx, 0.88 * fin)
            well(ctx, 960, 740, 130, fin, 1.0, 1.0, t)
            for k in range(4):
                u = ((t - W_(50, "keeps")) * 0.5 + k / 4) % 1.0
                if t > W_(50, "keeps") - 0.3: coin(ctx, 960 + 180 * math.sin(k * 1.6), 580 - u * 200, 22, fin * (1 - u))
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "LOOK FOR THE WELLS", 1180, 250, P(t, W_(50, "wells") - 0.3, W_(50, "wells")) * (1 - fin), col=GOOD, size=36, fill=0.95, tcol=INK)
        chip(ctx, "NOT ONLY THE MONTHLY BILLS", 700, 920, P(t, W_(50, "monthly") - 0.3, W_(50, "monthly")) * (1 - fin), col=RED, size=30, fill=0.95, tcol=INK)
        chip(ctx, "THE SPENDING THAT LASTS KEEPS PAYING BACK", 960, 250, fin, col=GOOD, size=34, fill=0.95, tcol=INK)
ev(L(49) - 0.3, "riser", 0.4); ev(W_(50, "look") - 0.4, "paper", 0.35); ev(W_(50, "wells") - 0.3, "draw", 0.4)
ev(W_(50, "monthly") - 0.3, "pop", 0.3); ev(W_(50, "spending", 1) - 0.4, "fill", 0.35); ev(W_(50, "keeps") - 0.3, "coins", 0.35)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(50) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB, Union Budget 2026-27, Ministry of Road Transport, Reserve Bank Bulletin. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(50) + 0.8, "chime", 0.5)


# =========================================================== edit plan
OUT_T = LE(50) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_well, "well", 1.0), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.6, scene_what, "bricks", 1.0),
    (L(18) - 0.6, scene_grow, "bricks", 1.0), (L(23) - 0.4, scene_roads, "whip", 0.5), (L(28) - 0.4, scene_rail, "zoom", 0.6),
    (L(29) - 0.6, scene_why, "well", 1.0), (L(32) - 0.4, scene_site, "whip", 0.5), (L(36) - 0.3, scene_study, "cut", 0.18),
    (L(37) - 0.5, scene_risk, "dip", 0.7), (L(39) - 0.4, scene_money, "bricks", 1.0),
    (L(43) - 0.4, scene_recap, "zoom", 0.6), (L(49) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "A well in a dry village"), (L(9), "Three questions"), (L(11), "What capital spending is"),
            (L(18), "How much it has grown"), (L(29), "Why it matters"), (L(43), "Recap"), (L(49), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(50) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(18)), (L(18), L(29)), (L(29), L(43))]
QLAB = ("WHAT IT IS", "HOW MUCH", "WHY IT MATTERS")
TRACK_END = L(43)
TRACK_HIDE = [(L(11) - 0.6, L(12) + 0.6), (L(18) - 0.6, L(19) + 0.5), (L(29) - 0.6, L(30) + 0.2)]
LEAKS = [L(9) - 0.3, L(23) - 0.3, L(35) - 0.3, L(43) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(43), L(43) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "two"), W_(1, "twelve") + 0.8, W_(20, "eleven") + 1.0, W_(21, "twelve") + 1.0, W_(24, "ninety"), W_(25, "one") + 0.4, W_(28, "two", 1) + 1.0, W_(41, "four")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(1, "six", 1) - 0.5, W_(25, "sixty") - 0.5, W_(35, "multiplier") - 0.5, W_(41, "four") - 0.5],
           progB=[(L(18), L(29))], progC=L(29), intro=L(3),
           beat=[(L(12) + 0.4, L(18) - 0.4), (L(19), L(29) - 0.4), (L(30), L(43) - 0.4), (L(44), L(49) - 0.4)],
           bass0=L(3) + 0.4, take=L(49),
           arp=[(L(4), L(9) - 0.4), (L(31), L(32) - 0.4), (LE(50) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(44) + 0.2], outro=LE(50) + 0.9)
