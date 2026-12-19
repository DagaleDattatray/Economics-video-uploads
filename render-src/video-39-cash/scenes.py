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
from obj4 import factory
from obj7 import light_leak, figure, paint_blur
from obj18 import SCy
from obj38 import app_phone, task_icon
from obj39 import *
from obj21 import magnifier
from obj16 import almirah
from fx3 import country_shape
from obj23 import india_frame

SRC_R = "Source: Reserve Bank of India, Annual Report 2025-26 (29 May 2026)"
SRC_M = "Source: MoSPI, via PIB (5 Jun 2026)"
SRC_W = "Worked out from RBI and MoSPI figures"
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


def stage(ctx, a=1.0, floor=0):
    """dark stage with a cool glow from above, for the data scenes"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("0F1D36")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *BLUE[:3], 0.07 * a); sp.add_color_stop_rgba(1, *BLUE[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def note_pile(ctx, cx, base, t, p, a=1.0, cols=5, rows=4, s=60):
    """a heap of note bundles growing with p"""
    n = cols * rows
    for k in range(n):
        q = P(p, k / n * 0.8, k / n * 0.8 + 0.2, eback)
        if q <= 0: continue
        r, c = divmod(k, cols)
        x = cx + (c - (cols - 1) / 2) * s * 2.05 + (r % 2) * s * 0.5
        y = base - r * s * 0.55 - (1 - q) * 140
        d = ("500", "500", "200", "500", "100")[k % 5]
        banknote(ctx, x, y, s, a * clamp(q), math.sin(k * 1.9) * 0.12, d)


def payment_burst(ctx, x, y, t, t0, a=1.0, n=14, spread=900):
    """payment slips flying out of a phone to the right"""
    for k in range(n):
        u = ((t - t0) * 0.35 + k / n) % 1.0
        if t < t0: continue
        px = x + 60 + u * spread; py = y - 40 + math.sin(k * 2.1) * 140 * u - 80 * u * u * math.cos(k)
        pay_chip(ctx, px, py, 1.3, a * min(1, u * 6) * (1 - u), math.sin(k) * 0.3)


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.12, 960, 600), (W_(0, "forty") + 0.3, 1.04, 900, 560), (t1 + 0.2, 1.0, 960, 560),
                             (W_(1, "u") - 0.2, 1.0, 960, 560), (W_(1, "twenty") + 0.4, 1.04, 1040, 560), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 860)
    note_pile(ctx, 560, 820, t, P(t, 0.1, W_(0, "lakh") + 0.4), 1.0, cols=4, rows=5, s=62)
    odo(ctx, "₹41 LAKH CRORE", 560, 380, 92, WHITE, P(t, W_(0, "forty") - 0.2, W_(0, "crore") + 0.3))
    chip(ctx, "BANKNOTES HELD, END OF MARCH 2026", 560, 470, P(t, W_(0, "banknotes") - 0.2, W_(0, "banknotes") + 0.2), size=26, fill=0.2)
    sa = P(t, W_(1, "twelve") - 0.2, W_(1, "twelve") + 0.1)
    if sa > 0:
        slam(ctx, "+12%", 560, 590, t, W_(1, "twelve") - 0.15, 90, AMBER)
    pa = P(t, W_(1, "u") - 0.4, W_(1, "u"))
    if pa > 0:
        app_phone(ctx, 1380, 560, 430, pa, t, ping=P(t, W_(1, "u"), W_(1, "u") + 0.5), label="PAID ₹40", sub="UPI  ·  tea stall", pins=False)
        payment_burst(ctx, 1380, 560, t, W_(1, "u"), pa, n=16, spread=520)
        odo(ctx, "24,000 CRORE", 1380, 860, 64, BLUE, P(t, W_(1, "twenty") - 0.2, W_(1, "payments") + 0.2), 1 - P(t, t2 - 0.4, t2))
        label(ctx, "UPI PAYMENTS IN THE SAME YEAR", 1380, 920, P(t, W_(1, "payments") - 0.2, W_(1, "payments") + 0.2) * (1 - P(t, t2 - 0.4, t2)), 22, MUTED, 3)
    qa = P(t, t2 - 0.2, t2 + 0.2)
    if qa > 0:
        bubble(ctx, 360, 860, 1200, 90, qa)
        font(ctx, 40, "Black"); text(ctx, "WHY DOES THE PILE OF CASH KEEP GROWING?", 960, 919, A_(AMBER2, qa), align="center", spacing=1)
    ctx.restore()
    src_tag(ctx, SRC_R, P(t, W_(0, "forty"), W_(0, "forty") + 0.5) * (1 - P(t, t2 - 0.3, t2)))
for _k in range(10): ev(0.2 + _k * 0.12, "riffle", 0.12)
ev(W_(0, "forty") - 0.2, "tick", 0.3)
boom_at(W_(1, "twelve") - 0.15, 0.5, 0.5)
ev(W_(1, "u") - 0.2, "blip", 0.4); ev(W_(1, "u") + 0.2, "stream", 0.3); ev(W_(1, "twenty") - 0.2, "tick", 0.3)
ev(L(2) - 0.1, "riser", 0.3)


# =========================================================== B  the pond and the river (3-7)
PCX, PCY, PRX, PRY = 600, 740, 330, 140

def scene_pr(ctx, t):
    t3, t4, t5, t6, t7 = L(3), L(4), L(5), L(6), L(7)
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.1, 960, 620), (t4 - 0.2, 1.0, 960, 600), (t4 + 0.4, 1.25, 640, 680), (LE(4) - 0.2, 1.25, 640, 680),
                             (t5 + 0.2, 1.22, 1320, 700), (LE(5), 1.2, 1320, 700), (t6 + 0.3, 1.0, 960, 580), (t7, 0.98, 960, 570), (LE(7) + 0.6, 1.02, 960, 570)], wob=0.35)
    land(ctx, t, 1.0, 430)
    grow = 1.0 + 0.25 * P(t, W_(6, "both") - 0.2, W_(6, "both") + 0.8)
    river(ctx, t, 1.0, 120 * grow, 1.0, items=int(14 + 8 * P(t, t5, t5 + 1.0)), grow=1.0, speed=0.06)
    pond(ctx, PCX, PCY, PRX * (1 + 0.08 * (grow - 1) * 4), PRY * (1 + 0.08 * (grow - 1) * 4), t, 1.0, 1.0, glow_=P(t, t4, t4 + 0.4) * (1 - P(t, t5 - 0.3, t5)))
    # around the pond: wallet, home tin, shop drawer
    for k, (w, fn) in enumerate((("wallets", 0), ("cupboards", 1), ("shop", 2))):
        q = P(t, W_(4, w) - 0.3, W_(4, w) + 0.15, eback)
        if q <= 0: continue
        x = (330, 600, 880)[k]; y = 560
        ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        if fn == 0: wallet(ctx, x, y - 20, 70, 1.0, open_=1.0)
        elif fn == 1: steel_tin(ctx, x, y + 30, 90, 1.0, lid=0.6)
        else: cash_drawer(ctx, x, y + 40, 70, 1.0, open_=1.0)
        ctx.restore()
    la = P(t, W_(4, "still") - 0.2, W_(4, "still") + 0.2) * (1 - P(t, t6 - 0.3, t6))
    chip(ctx, "STILL WATER: MONEY SITTING STILL", PCX, 950, la * (1 - P(t, t5 - 0.4, t5 - 0.1)), col=WHITE, size=26, fill=0.85, tcol=INK)
    chip(ctx, "AT ANY ONE MOMENT", PCX, 1010, P(t, W_(4, "moment") - 0.3, W_(4, "moment")) * (1 - P(t, t5 - 0.3, t5)), size=22, fill=0.2)
    ra = P(t, W_(5, "moving") - 0.2, W_(5, "moving") + 0.2) * (1 - P(t, t6 - 0.3, t6))
    chip(ctx, "MOVING WATER: PAYMENTS FLOWING PAST", 1000, 560, ra, col=BLUE, size=26, fill=0.9, tcol=INK)
    chip(ctx, "OVER A WHOLE YEAR", 1000, 625, P(t, W_(5, "year") - 0.3, W_(5, "year")) * (1 - P(t, t6 - 0.3, t6)), col=BLUE, tcol=BLUE, size=22, fill=0.2)
    ba = P(t, W_(6, "far") - 0.3, W_(6, "far")) * (1 - P(t, t7 - 0.3, t7))
    if ba > 0:
        bubble(ctx, 460, 200, 1000, 84, ba)
        font(ctx, 32, "Black"); text(ctx, "A RIVER CAN CARRY FAR MORE THAN A POND HOLDS", 960, 254, A_(WHITE, ba), align="center", spacing=1)
    ga = P(t, W_(6, "both") - 0.2, W_(6, "both") + 0.2) * (1 - P(t, t7 - 0.3, t7))
    if ga > 0:
        for x, y0, y1 in ((200, 760, 640), (1560, 700, 580)):
            arrow(ctx, x, y0, x, y1, ga, GOOD, 8)
        label(ctx, "BOTH CAN GROW", 960, 370, ga, 34, GOOD, 4)
    ca = P(t, W_(7, "cash") - 0.3, W_(7, "cash") + 0.1, eback)
    ua = P(t, W_(7, "u") - 0.3, W_(7, "u") + 0.1, eback)
    chip(ctx, "CASH = THE POND", PCX, 960, clamp(ca), col=AMBER, size=40, fill=0.95, tcol=INK)
    chip(ctx, "UPI = THE RIVER", 1420, 300, clamp(ua), col=BLUE, size=40, fill=0.95, tcol=INK)
    ctx.restore()
ev(L(3) - 0.3, "stream", 0.35); ev(L(3) + 0.6, "birds", 0.2)
for _w in ("wallets", "cupboards", "shop"): ev(W_(4, _w) - 0.3, "pop", 0.35)
ev(W_(4, "still") - 0.2, "plop", 0.35)
ev(W_(5, "moving") - 0.3, "stream", 0.45); ev(W_(5, "year") - 0.2, "whoosh", 0.25)
ev(W_(6, "both") - 0.2, "riser", 0.3)
ev(W_(7, "cash") - 0.3, "stamp", 0.45); ev(W_(7, "u") - 0.3, "stamp", 0.45)


# =========================================================== C  three questions (8-9)
def scene_q(ctx, t):
    t8, t9 = L(8), L(9)
    ctx.save(); cam(ctx, t, [(t8 - 0.3, 1.04, 960, 540), (LE(9) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "So, three questions", 300, t, t8, 64, WHITE, hi={2})
    items = (("How big is the cash pond?", "pond", W_(9, "how")), ("How big is the digital river?", "river", W_(9, "digital")), ("Why do both keep growing?", "grow", W_(9, "why")))
    for k, (s, kind, tt) in enumerate(items):
        q = P(t, tt - 0.3, tt + 0.2, eback)
        if q <= 0: continue
        x = 440 + k * 520; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        panel(ctx, x - 230, y - 200, 460, 400, 1.0, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"QUESTION {k + 1}", x, y - 150, A_(AMBER2, 1), align="center", spacing=5)
        if kind == "pond": pond(ctx, x, y - 30, 150, 60, t, 1.0)
        elif kind == "river": river(ctx, t, 1.0, 46, 1.0, pts=[(x - 170, y - 90), (x - 60, y - 70), (x - 60, y + 10), (x + 30, y), (x + 120, y - 10), (x + 150, y + 40), (x + 180, y + 60)], items=5, grow=0.6)
        else:
            pond(ctx, x - 80, y - 10, 70, 30, t, 1.0); arrow(ctx, x - 80, y - 40, x - 80, y - 110, 1.0, GOOD, 6)
            river(ctx, t, 1.0, 30, 1.0, pts=[(x + 20, y - 90), (x + 60, y - 50), (x + 20, y), (x + 80, y + 20), (x + 130, y + 40), (x + 150, y + 30), (x + 180, y + 50)], items=3, grow=0.5)
            arrow(ctx, x + 110, y - 40, x + 110, y - 110, 1.0, GOOD, 6)
        font(ctx, 28, "Black"); lines_in(ctx, s, x, y + 120, 400, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(8) - 0.1, "whoosh", 0.3)
for _w in ("how", "digital", "why"): ev(W_(9, _w) - 0.3, "pop", 0.45)


# =========================================================== D  the cash pond (10-19)
def data_panel(ctx, x, y, w, h, a):
    panel(ctx, x, y, w, h, a, r=24)


def scene_pond(ctx, t):
    t10, t11, t12, t13, t14, t15, t16, t17, t18, t19 = [L(i) for i in range(10, 20)]
    ctx.save(); cam(ctx, t, [(t10 - 0.5, 1.08, 960, 560), (t11, 1.0, 960, 540), (t12 + 0.3, 1.02, 960, 540), (t14, 1.0, 960, 540),
                             (t17, 1.04, 980, 540), (t19, 1.0, 960, 540), (LE(19) + 0.5, 1.02, 960, 540)], wob=0.35)
    land(ctx, t, 1.0, 430)
    q_heading(ctx, t, t10, t11 + 0.6, 1, "The cash pond")
    lv = 0.72 + 0.28 * P(t, W_(12, "twelve") - 0.6, W_(12, "twelve") + 0.4)
    pond(ctx, 560, 760, 380, 170, t, 1.0, lv)
    # level gauge in the pond
    ga = P(t, t11 - 0.2, t11 + 0.3) * (1 - P(t, t14 - 0.3, t14))
    if ga > 0:
        ctx.set_source_rgba(*hexc("C9B48A")[:3], ga); ctx.rectangle(820, 520, 14, 240); ctx.fill()
        for k in range(6):
            ctx.rectangle(806, 540 + k * 40, 24, 4); ctx.fill()
        ly = 760 - 200 * lv
        ctx.set_source_rgba(*AMBER[:3], ga); ctx.rectangle(790, ly - 3, 60, 6); ctx.fill()
        font(ctx, 20, "Bold"); text(ctx, "2026", 870, ly + 7, A_(AMBER2, ga))
        if W_(12, "year") - 0.3 < t:
            oy = 760 - 200 * 0.72
            ctx.set_source_rgba(*MUTED[:3], ga); ctx.rectangle(790, oy - 2, 60, 4); ctx.fill()
            text(ctx, "2025", 870, oy + 7, A_(MUTED, ga * P(t, W_(12, "year") - 0.3, W_(12, "year"))))
    # right side: the figures, one block at a time
    X = 1340
    a11 = P(t, W_(11, "banknotes") - 0.3, W_(11, "banknotes")) * (1 - P(t, t13 - 0.3, t13))
    if a11 > 0:
        group(ctx)
        data_panel(ctx, X - 380, 300, 760, 460, 1.0)
        label(ctx, "BANKNOTES IN CIRCULATION", X, 370, 1.0, 26, MUTED, 4)
        odo(ctx, "₹41.24 LAKH CRORE", X, 470, 64, WHITE, P(t, W_(11, "forty") - 0.2, W_(11, "crore") + 0.3))
        chip(ctx, "END OF MARCH 2026", X, 540, P(t, W_(11, "march") - 0.2, W_(11, "march") + 0.2), size=24, fill=0.2)
        b2 = P(t, W_(12, "year") - 0.3, W_(12, "year"))
        if b2 > 0:
            font(ctx, 30, "Bold"); rtext(ctx, "A year earlier: ₹36.87 lakh crore", X, 630, A_(MUTED, b2), align="center")
        sa = P(t, W_(12, "twelve") - 0.2, W_(12, "twelve") + 0.1)
        if sa > 0:
            slam(ctx, "+12%", X - 110, 715, t, W_(12, "twelve") - 0.15, 80, AMBER)
            label(ctx, "IN VALUE", X + 110, 712, sa, 30, WHITE, 3, align="left")
        ungroup(ctx, a11)
    a13 = P(t, t13 - 0.2, t13 + 0.2) * (1 - P(t, t14 - 0.3, t14))
    if a13 > 0:
        group(ctx)
        data_panel(ctx, X - 380, 300, 760, 460, 1.0)
        for k in range(10):
            q = P(t, t13 + k * 0.06, t13 + k * 0.06 + 0.25, eback)
            banknote(ctx, X - 300 + (k % 5) * 150, 420 + (k // 5) * 100, 58, clamp(q), 0.0, ("500", "200", "100", "500", "50")[k % 5])
        ex = P(t, W_(13, "ten") - 0.3, W_(13, "ten"))
        banknote(ctx, X + 300, 620, 58, ex, 0.0, "500")
        font(ctx, 54, "Black"); text(ctx, "+10.5%", X - 60, 700, A_(AMBER2, ex), align="center")
        label(ctx, "MORE NOTES BY NUMBER", X - 60, 745, ex, 24, WHITE, 3)
        ungroup(ctx, a13)
    a14 = P(t, t14 - 0.2, t14 + 0.2) * (1 - P(t, t15 - 0.3, t15))
    if a14 > 0:
        group(ctx)
        data_panel(ctx, X - 380, 300, 760, 460, 1.0)
        banknote(ctx, X, 430, 150, 1.0, -0.04, "500")
        bp = P(t, W_(14, "eighty") - 0.4, W_(14, "eighty") + 0.4)
        bx, by, bw = X - 320, 600, 640
        ctx.set_source_rgba(*SLATE[:3], 1); rrect(ctx, bx, by, bw, 46, 10); ctx.fill()
        ctx.set_source_rgba(*N500[:3], 1); rrect(ctx, bx, by, bw * 0.855 * bp, 46, 10); ctx.fill()
        font(ctx, 26, "Black"); text(ctx, "₹500 NOTES", bx + 16, by + 32, A_(INK, bp))
        odo(ctx, "85.5%", X, 715, 56, AMBER2, bp)
        label(ctx, "OF THE VALUE OF ALL NOTES", X, 745 + 10, bp, 20, MUTED, 3)
        ungroup(ctx, a14)
    a15 = P(t, t15 - 0.2, t15 + 0.2) * (1 - P(t, t16 - 0.3, t16))
    if a15 > 0:
        group(ctx)
        data_panel(ctx, X - 380, 300, 760, 460, 1.0)
        gh = P(t, W_(15, "disappeared") - 0.4, W_(15, "disappeared") + 0.6)
        banknote(ctx, X, 460, 150, 1.0, 0.05, "2000", ghost=0.75 * gh)
        sp = P(t, W_(15, "ninety") - 0.2, W_(15, "ninety") + 0.2)
        if sp > 0: stamp(ctx, "98% CAME BACK", X, 650, t, W_(15, "ninety") - 0.2, 56, AMBER)
        ungroup(ctx, a15)
    a16 = P(t, t16 - 0.2, t16 + 0.2) * (1 - P(t, t17 - 0.3, t17))
    if a16 > 0:
        group(ctx)
        data_panel(ctx, X - 380, 300, 760, 460, 1.0)
        for k in range(9):
            q = P(t, t16 + k * 0.07, t16 + k * 0.07 + 0.3, eback)
            r_ = 28 + (k % 3) * 4
            cx_ = X - 320 + (k % 3) * 80 + (k // 3) * 20; cy_ = 520 - (k // 3) * 40
            if q > 0:
                ctx.set_source_rgba(*hexc("B8BEC9")[:3], clamp(q)); ctx.arc(cx_, cy_, r_, 0, 6.283); ctx.fill()
                ctx.set_source_rgba(*hexc("8A93A3")[:3], clamp(q)); ctx.set_line_width(3); ctx.arc(cx_, cy_, r_ * 0.75, 0, 6.283); ctx.stroke()
        odo(ctx, "₹41,000 CRORE", X + 170, 470, 48, WHITE, P(t, W_(16, "forty") - 0.2, W_(16, "crore") + 0.3))
        label(ctx, "IN COINS", X + 170, 520, P(t, W_(16, "coins") - 0.2, W_(16, "coins") + 0.2), 24, MUTED, 3)
        # tiny share of the pond: 1 of 100
        sp = P(t, W_(16, "small") - 0.3, W_(16, "small") + 0.4)
        if sp > 0:
            for k in range(100):
                r, c = divmod(k, 25)
                ctx.set_source_rgba(*(AMBER if k == 0 else SLATE)[:3], sp); rrect(ctx, X - 330 + c * 26.5, 610 + r * 26, 20, 20, 4); ctx.fill()
            font(ctx, 20, "Bold"); text(ctx, "about 1 rupee in every 100 of cash is in coins (worked out)", X, 740, A_(MUTED, sp), align="center")
        ungroup(ctx, a16)
    a17 = P(t, t17 - 0.2, t17 + 0.2) * (1 - P(t, t19 - 0.3, t19))
    if a17 > 0:
        group(ctx)
        data_panel(ctx, X - 380, 300, 760, 460, 1.0)
        for k in range(4):
            banknote(ctx, X - 200 + k * 130, 440 + (k % 2) * 30, 56, 1.0, -0.1 + k * 0.07, "500", fake=(k == 2))
        mx = X - 260 + 390 * P(t, t17, W_(17, "fake") + 0.2, eio)
        magnifier(ctx, mx, 450, 70, 1.0)
        odo(ctx, "2,30,000", X, 620, 70, CORAL, P(t, W_(17, "two") - 0.2, W_(17, "thousand") + 0.3))
        label(ctx, "FAKE NOTES FOUND, 2025-26", X, 670, P(t, W_(17, "fake") - 0.2, W_(17, "fake") + 0.2), 24, WHITE, 3)
        fa = P(t, t18 - 0.2, t18 + 0.2)
        if fa > 0:
            chip(ctx, "FAKE ₹500 NOTES: +20% ON THE YEAR BEFORE", X, 730, fa, col=CORAL, tcol=CORAL, size=24, fill=0.2)
        ungroup(ctx, a17)
    a19 = P(t, t19 - 0.2, t19 + 0.2)
    if a19 > 0:
        group(ctx)
        data_panel(ctx, X - 380, 300, 760, 460, 1.0)
        printer(ctx, X, 480, 0.9, 1.0, t, run=1.0, label="NOTE PRESS", note_col=N500, note_txt="500")
        odo(ctx, "₹4,875 CRORE", X, 660, 60, WHITE, P(t, W_(19, "four") - 0.2, W_(19, "crore") + 0.3))
        label(ctx, "SPENT ON PRINTING NOTES, 2025-26", X, 712, P(t, W_(19, "printing") - 0.2, W_(19, "printing") + 0.2), 22, MUTED, 3)
        ungroup(ctx, a19)
    ctx.restore()
    src_tag(ctx, SRC_R, P(t, t11, t11 + 0.5) * (1 - P(t, LE(19), LE(19) + 0.3)))
ev(W_(11, "forty") - 0.2, "tick", 0.3); ev(W_(11, "banknotes") - 0.3, "riffle", 0.3)
ev(W_(12, "twelve") - 0.6, "fill", 0.35); boom_at(W_(12, "twelve") - 0.15, 0.4, 0.45)
for _k in range(10): ev(L(13) + _k * 0.06, "riffle", 0.1)
ev(W_(14, "eighty") - 0.4, "riser", 0.25); ev(W_(14, "eighty") - 0.2, "tick", 0.3)
ev(W_(15, "disappeared") - 0.4, "fade", 0.3); ev(W_(15, "ninety") - 0.2, "stamp", 0.5)
for _k in range(9): ev(L(16) + _k * 0.07, "clink", 0.18)
ev(W_(16, "small") - 0.3, "blip", 0.3)
ev(L(17), "whoosh", 0.2); ev(W_(17, "two") - 0.2, "tick", 0.3); ev(W_(17, "fake") - 0.1, "alarm", 0.25)
ev(L(18) - 0.2, "blip", 0.35)
ev(L(19) - 0.2, "press", 0.4); ev(W_(19, "four") - 0.2, "tick", 0.3)


# =========================================================== E  the digital river (20-28)
WIDE = [(-200, 560), (300, 470), (600, 700), (960, 640), (1320, 580), (1600, 760), (2120, 660)]

def scene_river(ctx, t):
    t20, t21, t22, t23, t24, t25, t26, t27, t28 = [L(i) for i in range(20, 29)]
    ctx.save(); cam(ctx, t, [(t20 - 0.5, 1.1, 960, 600), (t21, 1.0, 960, 560), (t23, 1.0, 960, 560), (t25 - 0.2, 1.0, 960, 560),
                             (t25 + 0.6, 0.94, 960, 560), (t26, 1.0, 960, 560), (LE(28) + 0.5, 1.03, 960, 560)], wob=0.35)
    land(ctx, t, 1.0, 380)
    wide = P(t, W_(25, "add") - 0.2, W_(25, "lakh") + 0.6)
    tiny_a = P(t, t23 - 0.3, t23) * (1 - P(t, t24 - 0.3, t24))
    ra = 1 - tiny_a * 0.85
    river(ctx, t, ra, 150 + 170 * wide + 60 * P(t, t28 - 0.2, t28 + 1.0), 1.0, pts=WIDE, items=int(18 + 22 * wide), speed=0.05)
    q_heading(ctx, t, t20, t21 + 0.6, 2, "The digital river")
    # figures
    a21 = P(t, W_(21, "u") - 0.5, W_(21, "u") - 0.1) * (1 - P(t, t23 - 0.3, t23))
    if a21 > 0:
        bubble(ctx, 420, 250, 1080, 270, a21)
        odo(ctx, "24,000 CRORE PAYMENTS", 960, 360, 74, WHITE, P(t, W_(21, "twenty", 3) - 0.2, W_(21, "payments") + 0.3), a21)
        chip(ctx, "UPI, 2025-26", 960, 430, a21 * P(t, W_(21, "u") - 0.2, W_(21, "u") + 0.2), col=BLUE, tcol=BLUE, size=24, fill=0.2)
        va = P(t, t22 - 0.2, t22 + 0.2)
        if va > 0:
            font(ctx, 44, "Black"); rtext(ctx, "worth ₹314 lakh crore", 960, 495, A_(AMBER2, va * a21), align="center")
    if tiny_a > 0:
        group(ctx)
        stage(ctx, 0.9, 0)
        label(ctx, "SAME SCALE", 960, 290, 1.0, 26, MUTED, 6)
        tank(ctx, 360, 860, 150, 360, P(t, t23, t23 + 0.6), 1.0, t, label="CASH POND", col=AMBER)
        font(ctx, 22, "Bold"); rtext(ctx, "₹41 lakh crore", 360, 930, A_(WHITE, 1), align="center")
        n = 7.6 * P(t, W_(23, "seven") - 0.5, W_(23, "seven") + 0.9)
        for k in range(8):
            fr = clamp(n - k)
            if fr <= 0: break
            tank(ctx, 620 + k * 150, 860, 120, 360, fr, 1.0, t + k, col=BLUE)
        label(ctx, "ONE YEAR OF UPI PAYMENTS", 1140, 930, P(t, W_(23, "year") - 0.3, W_(23, "year")), 24, BLUE, 3)
        sa = P(t, W_(23, "seven") - 0.1, W_(23, "seven") + 0.2)
        if sa > 0: slam(ctx, "7.6×", 1140, 420, t, W_(23, "seven"), 110, AMBER)
        font(ctx, 20, "Bold"); text(ctx, "314.2 ÷ 41.2 = 7.6 (worked out)", 1140, 480, A_(MUTED, sa), align="center")
        ungroup(ctx, tiny_a)
    a24 = P(t, W_(24, "thirty") - 0.6, W_(24, "thirty") - 0.2) * (1 - P(t, t25 - 0.3, t25))
    if a24 > 0:
        bubble(ctx, 460, 250, 1000, 230, a24)
        for k, (w, val, lab) in enumerate((("thirty", "+30%", "IN NUMBER"), ("twenty", "+21%", "IN VALUE"))):
            q = P(t, W_(24, w) - 0.3, W_(24, w) + 0.2, eback)
            if q <= 0: continue
            x = 740 + k * 440
            arrow(ctx, x - 150, 420, x - 150, 300, a24 * clamp(q), GOOD, 8)
            font(ctx, 72, "Black"); text(ctx, val, x + 20, 395, A_(GOOD, a24 * clamp(q)), align="center")
            label(ctx, lab, x + 20, 445, a24 * clamp(q), 24, WHITE, 3)
    a25 = P(t, W_(25, "three") - 0.6, W_(25, "three") - 0.2) * (1 - P(t, t26 - 0.3, t26))
    if a25 > 0:
        bubble(ctx, 360, 240, 1200, 260, a25)
        label(ctx, "ALL DIGITAL PAYMENTS, 2025-26", 960, 300, a25, 26, MUTED, 4)
        odo(ctx, "₹3,251 LAKH CRORE", 960, 400, 80, WHITE, P(t, W_(25, "three") - 0.2, W_(25, "crore") + 0.3), a25)
        chip(ctx, "INCLUDES LARGE TRANSFERS BETWEEN BANKS AND COMPANIES", 960, 465, a25 * P(t, W_(25, "large") - 0.3, W_(25, "large")), size=22, fill=0.2)
    a26 = P(t, t26 - 0.2, t26 + 0.2) * (1 - P(t, t27 - 0.3, t27))
    if a26 > 0:
        group(ctx)
        panel(ctx, 520, 200, 880, 520, 1.0, r=26)
        unit_grid(ctx, 600, 240, 34, 86, P(t, t26, W_(26, "eighty") + 0.4), hexc("2A3346"), BLUE, 1.0, gap=6)
        odo(ctx, "86 / 100", 1210, 400, 62, BLUE, P(t, W_(26, "eighty") - 0.2, W_(26, "eighty") + 0.3))
        font(ctx, 24, "Bold"); lines_in(ctx, "digital payments are UPI, by number", 1210, 460, 300, 30, A_(WHITE, 1))
        font(ctx, 18, "Bold"); text(ctx, "worked out from RBI counts", 1210, 560, A_(MUTED, 1), align="center")
        ungroup(ctx, a26)
    a27 = P(t, t27 - 0.2, t27 + 0.2) * (1 - P(t, t28 - 0.3, t28))
    if a27 > 0:
        bubble(ctx, 500, 260, 920, 240, a27)
        dy = P(t, t27, t27 + 0.7)
        drop_fall(ctx, 700, 300 + 80 * eo3(dy), 22, a27)
        label(ctx, "THE RESERVE BANK'S DIGITAL RUPEE", 1060, 330, a27, 24, MUTED, 3)
        odo(ctx, "₹772 CRORE", 1060, 420, 64, WHITE, P(t, W_(27, "seven") - 0.2, W_(27, "crore") + 0.3), a27)
        font(ctx, 22, "Bold"); text(ctx, "MARCH 2026: STILL VERY SMALL", 1060, 470, A_(AMBER2, a27 * P(t, W_(27, "small") - 0.3, W_(27, "small"))), align="center", spacing=2)
    a28 = P(t, t28 - 0.2, t28 + 0.3)
    if a28 > 0:
        bubble(ctx, 560, 260, 800, 110, a28)
        font(ctx, 40, "Black"); text(ctx, "LARGER EVERY YEAR", 960, 330, A_(GOOD, a28), align="center", spacing=3)
    ctx.restore()
    src_tag(ctx, SRC_R, P(t, t21, t21 + 0.5) * (1 - P(t, t23 - 0.3, t23)) + P(t, t24, t24 + 0.4) * (1 - P(t, LE(28), LE(28) + 0.3)))
    src_tag(ctx, SRC_W, tiny_a)
ev(L(20) - 0.2, "stream", 0.45)
ev(W_(21, "twenty", 3) - 0.2, "tick", 0.3); ev(L(22) - 0.1, "coins", 0.35)
ev(L(23) - 0.3, "whoosh", 0.3); ev(L(23), "fill", 0.3)
for _k in range(8): ev(W_(23, "seven") - 0.5 + _k * 0.17, "fill", 0.15)
boom_at(W_(23, "seven"), 0.5, 0.5)
for _w in ("thirty", "twenty"): ev(W_(24, _w) - 0.3, "pop", 0.4)
ev(W_(25, "add") - 0.2, "riser", 0.35); ev(W_(25, "three") - 0.2, "tick", 0.3); ev(W_(25, "add"), "stream", 0.45)
ev(L(26), "blip", 0.3); ev(W_(26, "eighty") - 0.2, "tick", 0.3)
ev(L(27) + 0.4, "plop", 0.4); ev(W_(27, "seven") - 0.2, "tick", 0.25)
ev(L(28) - 0.1, "chime", 0.3)


# =========================================================== F  why both keep growing (29-43)
def scene_why(ctx, t):
    T = {i: L(i) for i in range(29, 45)}
    ctx.save(); cam(ctx, t, [(T[29] - 0.5, 1.08, 960, 560), (T[30], 1.0, 960, 540), (T[33], 1.0, 960, 540), (T[36], 1.02, 960, 540),
                             (T[38], 1.0, 960, 540), (T[40], 1.02, 960, 560), (T[41], 1.0, 960, 560), (T[43], 0.98, 960, 560), (LE(43) + 0.5, 1.0, 960, 560)], wob=0.35)
    part1 = 1 - P(t, T[36] - 0.3, T[36] + 0.1)
    if part1 > 0:
        group(ctx)
        stage(ctx, 1.0, 860)
        q_heading(ctx, t, T[29], T[30] + 0.6, 3, "Why both keep growing")
        # the economy as a growing field that feeds both
        ea = P(t, T[30] - 0.2, T[30] + 0.3) * (1 - P(t, T[33] - 0.3, T[33]))
        if ea > 0:
            factory(ctx, 560, 860, 1.0, ea) if False else None
            bp = P(t, T[30], T[30] + 1.0)
            for k in range(6):
                hgt = (60 + k * 38) * 1.8 * clamp(bp * 1.4 - k * 0.12)
                ctx.set_source_rgba(*mixc(SLATE, AMBER, k / 5)[:3], ea); rrect(ctx, 300 + k * 110, 860 - hgt, 90, hgt, 8); ctx.fill()
            label(ctx, "THE WHOLE ECONOMY", 640, 900, ea, 24, MUTED, 4)
            odo(ctx, "₹346 LAKH CRORE", 1390, 520, 76, WHITE, P(t, W_(31, "three") - 0.2, W_(31, "crore") + 0.3), ea)
            font(ctx, 21, "Bold"); text(ctx, "GOODS AND SERVICES, 2025-26, AT THAT YEAR'S PRICES", 1390, 580, A_(MUTED, ea * P(t, T[31], T[31] + 0.4)), align="center", spacing=1)
            sa = P(t, W_(32, "nine") - 0.2, W_(32, "nine") + 0.1)
            if sa > 0:
                slam(ctx, "+9%", 1390, 700, t, W_(32, "nine") - 0.15, 100, GOOD)
                font(ctx, 18, "Bold"); text(ctx, "346.36 vs 318.07 lakh crore (worked out)", 1390, 750, A_(MUTED, sa * ea), align="center")
        ma = P(t, T[33] - 0.2, T[33] + 0.2) * (1 - P(t, T[34] - 0.3, T[34]))
        if ma > 0:
            for k, (w, s) in enumerate((("income", "MORE INCOME"), ("trade", "MORE TRADE"), ("prices", "HIGHER PRICES"))):
                q = P(t, W_(33, w) - 0.3, W_(33, w) + 0.1, eback)
                chip(ctx, s, 520 + k * 440, 480, ma * clamp(q), size=36, fill=0.2)
            note_pile(ctx, 960, 860, t, P(t, W_(33, "cash") - 0.4, W_(33, "cash") + 0.4), ma, cols=4, rows=3, s=70)
            label(ctx, "A LITTLE MORE CASH IN HAND", 960, 620, ma * P(t, W_(33, "cash") - 0.3, W_(33, "cash")), 28, WHITE, 3)
        ca = P(t, T[34] - 0.2, T[34] + 0.2) * (1 - P(t, T[35] - 0.3, T[35]))
        if ca > 0:
            for k, (lab, v, col) in enumerate((("ECONOMY", 0.09, GOOD), ("CASH", 0.12, AMBER))):
                bp = P(t, T[34] + k * 0.3, T[34] + k * 0.3 + 0.6)
                x = 760 + k * 400; hh = 3000 * v * bp
                ctx.set_source_rgba(*col[:3], ca); rrect(ctx, x - 80, 820 - hh, 160, hh, 12); ctx.fill()
                font(ctx, 54, "Black"); text(ctx, f"+{round(v * 100)}%", x, 800 - hh, A_(col, ca * bp), align="center")
                label(ctx, lab, x, 870, ca, 28, WHITE, 4)
            label(ctx, "CASH GREW A LITTLE FASTER", 960, 300, ca, 34, AMBER2, 3)
        ga = P(t, T[35] - 0.2, T[35] + 0.2)
        if ga > 0:
            panel(ctx, 520, 300, 880, 520, ga, r=26)
            unit_grid(ctx, 600, 340, 34, 12, P(t, T[35], W_(35, "twelve") + 0.4), hexc("2A3346"), AMBER, ga, gap=6)
            odo(ctx, "₹12 / ₹100", 1210, 500, 52, AMBER2, P(t, W_(35, "twelve") - 0.2, W_(35, "twelve") + 0.3), ga)
            font(ctx, 24, "Bold"); lines_in(ctx, "of what India produced was held as cash", 1210, 560, 300, 30, A_(WHITE, ga))
            font(ctx, 18, "Bold"); text(ctx, "41.2 ÷ 346.4 = 11.9% (worked out)", 1210, 680, A_(MUTED, ga), align="center")
        ungroup(ctx, part1)
    part2 = P(t, T[36] - 0.3, T[36] + 0.1)
    if part2 > 0:
        group(ctx)
        land(ctx, t, 1.0, 430)
        pa = 1.0
        river(ctx, t, 1.0, 130, 1.0, items=18, speed=0.06)
        pond(ctx, PCX, PCY, PRX, PRY, t, 1.0, 1.0)
        ha = P(t, T[36] - 0.1, T[36] + 0.3) * (1 - P(t, T[38] - 0.3, T[38]))
        if ha > 0:
            bubble(ctx, 360, 200, 1200, 90, ha)
            font(ctx, 36, "Black"); text(ctx, "CASH DOES JOBS A PHONE CANNOT ALWAYS DO", 960, 258, A_(WHITE, ha), align="center", spacing=1)
        ra = P(t, T[37] - 0.2, T[37] + 0.2) * (1 - P(t, T[41] - 0.3, T[41]))
        chip(ctx, "THE REASONS ECONOMISTS USUALLY GIVE", 960, 330 if t < T[38] else 230, ra, col=WHITE, tcol=WHITE, size=22, fill=0.15)
        ia = P(t, T[38] - 0.2, T[38] + 0.2) * (1 - P(t, T[40] - 0.3, T[40]))
        if ia > 0:
            bubble(ctx, 260, 300, 1400, 250, ia)
            for k, (w, kind, lab) in enumerate((("phone", "phone", "NO PHONE"), ("network", "signal", "NO NETWORK"), ("bank", "bank", "NO BANK APP"), ("password", "lock", "NO PASSWORD"))):
                ln = 38 if k < 3 else 39
                q = P(t, W_(ln, w) - 0.3, W_(ln, w) + 0.1, eback)
                if q <= 0: continue
                x = 470 + k * 330
                no_icon(ctx, kind, x, 400, 90, ia * clamp(q), cross=P(t, W_(ln, w), W_(ln, w) + 0.3))
                label(ctx, lab, x, 510, ia * clamp(q), 22, WHITE, 3)
            fa = P(t, W_(39, "final") - 0.3, W_(39, "final"))
            if fa > 0:
                chip(ctx, "A NOTE HANDED OVER IS FINAL AT ONCE", 960, 590, ia * fa, col=GOOD, size=28, fill=0.9, tcol=INK)
        sa = P(t, T[40] - 0.2, T[40] + 0.3) * (1 - P(t, T[41] - 0.3, T[41]))
        if sa > 0:
            steel_tin(ctx, PCX, 600, 150, sa, lid=P(t, T[40] + 0.3, T[40] + 0.9))
            for k, (w, s) in enumerate((("emergencies", "EMERGENCIES"), ("festivals", "FESTIVALS"), ("weddings", "WEDDINGS"))):
                q = P(t, W_(40, w) - 0.3, W_(40, w) + 0.1, eback)
                chip(ctx, s, 1150 + (k - 1) * 0 , 330 + k * 80, sa * clamp(q), size=30, fill=0.9, col=AMBER, tcol=INK)
            label(ctx, "SAVINGS KEPT AT HOME", PCX, 330, sa * P(t, W_(40, "savings") - 0.3, W_(40, "savings")), 30, WHITE, 3)
        fa = P(t, T[41] - 0.2, T[41] + 0.2) * (1 - P(t, T[43] - 0.3, T[43]))
        if fa > 0:
            items = (("tea", tea_glass), ("bus", bus_ticket), ("groceries", grocery_bag))
            for k, (w, fn) in enumerate(items):
                q = P(t, W_(41, w) - 0.3, W_(41, w) + 1.2)
                if q <= 0: continue
                sx, sy = 560 + k * 140, 520
                ex, ey = bez(RIVER_PTS, 0.25 + k * 0.15)
                x = mix(sx, ex, eio(q)); y = mix(sy, ey, eio(q)) - 160 * math.sin(math.pi * q)
                aa = fa * (1 - P(q, 0.85, 1.0))
                if fn is bus_ticket: fn(ctx, x, y, 60, aa)
                else: fn(ctx, x, y + 30, 60, aa)
            chip(ctx, "SMALL, QUICK PAYMENTS MOVED TO THE RIVER", 1100, 260, fa, col=BLUE, size=26, fill=0.9, tcol=INK)
        pa2 = P(t, T[42] - 0.2, T[42] + 0.2) * (1 - P(t, T[43] - 0.3, T[43]))
        if pa2 > 0:
            steel_tin(ctx, PCX, 600, 110, pa2, lid=0.0)
            chip(ctx, "THE POND STAYED: MONEY KEPT CLOSE AT HAND", PCX + 60, 980, pa2, col=AMBER, size=26, fill=0.9, tcol=INK)
        na = P(t, T[43] - 0.2, T[43] + 0.3)
        if na > 0:
            chip(ctx, "STOCK", PCX, 560, na, col=AMBER, size=36, fill=0.95, tcol=INK)
            chip(ctx, "FLOW", 1430, 330, na, col=BLUE, size=36, fill=0.95, tcol=INK)
            bubble(ctx, 560, 160, 800, 100, na)
            font(ctx, 40, "Black"); text(ctx, "NOT RIVALS, DIFFERENT JOBS", 960, 225, A_(WHITE, na), align="center", spacing=2)
        ungroup(ctx, part2)
    ctx.restore()
    src_tag(ctx, SRC_M, P(t, T[31], T[31] + 0.5) * (1 - P(t, T[33] - 0.3, T[33])))
    src_tag(ctx, SRC_W, P(t, T[34], T[34] + 0.5) * (1 - P(t, T[36] - 0.3, T[36])))
ev(L(29) - 0.1, "whoosh", 0.3)
ev(L(30), "riser", 0.3); ev(W_(31, "three") - 0.2, "tick", 0.3); boom_at(W_(32, "nine") - 0.15, 0.35, 0.4)
for _w in ("income", "trade", "prices"): ev(W_(33, _w) - 0.3, "pop", 0.35)
ev(W_(33, "cash") - 0.4, "riffle", 0.3)
ev(L(34), "fill", 0.3); ev(L(34) + 0.3, "fill", 0.3)
ev(L(35), "blip", 0.3); ev(W_(35, "twelve") - 0.2, "tick", 0.3)
ev(L(36) - 0.3, "stream", 0.4)
ev(L(37) - 0.1, "blip", 0.25)
for _w in ("phone", "network", "bank"): ev(W_(38, _w), "cross", 0.35)
ev(W_(39, "password"), "cross", 0.35); ev(W_(39, "final") - 0.3, "chime", 0.35)
ev(L(40) + 0.3, "tinlid", 0.45)
for _w in ("emergencies", "festivals", "weddings"): ev(W_(40, _w) - 0.3, "pop", 0.35)
for _w in ("tea", "bus", "groceries"): ev(W_(41, _w) + 0.7, "plop", 0.3)
ev(L(42), "tinlid", 0.3)
ev(L(43) - 0.2, "stamp", 0.4)


# =========================================================== G  recap (44-48)
def scene_recap(ctx, t):
    t44, t45 = L(44), L(45)
    ctx.save(); cam(ctx, t, [(t44 - 0.4, 1.04, 960, 560), (t45, 1.0, 960, 540), (LE(48) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Let us put it together", 300, t, t44 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t45 - 0.3, t45))
    cards = (("CASH +12%", "About ₹41 lakh crore in notes, end of March 2026", 45),
             ("UPI 7.6× THAT", "Moved in one year, 2025-26", 46),
             ("STOCK AND FLOW", "Cash sits still, digital payments move past", 47),
             ("BOTH GROW", "The economy grows, and they do different jobs", 48))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 330 + k * 420; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 195, y - 270, 390, 520, 1.0, r=26, accent=AMBER)
        if k == 0: note_stack(ctx, x, y - 40, 12, 70, 1.0)
        elif k == 1: river(ctx, t, 1.0, 40, 1.0, pts=[(x - 170, y - 160), (x - 80, y - 140), (x - 60, y - 70), (x, y - 70), (x + 60, y - 70), (x + 100, y - 30), (x + 170, y - 20)], items=5, grow=0.6)
        elif k == 2:
            pond(ctx, x - 80, y - 90, 80, 34, t, 1.0)
            river(ctx, t, 1.0, 30, 1.0, pts=[(x + 20, y - 200), (x + 70, y - 150), (x + 30, y - 100), (x + 90, y - 60), (x + 150, y - 30), (x + 160, y - 20), (x + 180, y)], items=3, grow=0.5)
        else:
            arrow(ctx, x - 60, y - 20, x - 60, y - 170, 1.0, GOOD, 8); arrow(ctx, x + 60, y - 20, x + 60, y - 170, 1.0, BLUE, 8)
        font(ctx, 26, "Black"); lines_in(ctx, big, x, y + 110, 360, 32, A_(AMBER2, 1))
        font(ctx, 22, "Bold"); lines_in(ctx, small, x, y + 180, 350, 28, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(44) - 0.3, "riser", 0.35)
for _l in (45, 46, 47, 48): ev(L(_l) - 0.3, "pop", 0.45)


# =========================================================== H  take-away (49-50)
def scene_take(ctx, t):
    t49, t50 = L(49), L(50)
    ha = P(t, t49 - 0.1, t49 + 0.3) * (1 - P(t, t50 - 0.4, t50))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t49 - 0.5, 1.0, 960, 540), (t50, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0)
        headline(ctx, "One thing to take with you", 540, t, t49, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t50 - 0.2, t50 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t50 - 0.2, 1.08, 960, 640), (W_(50, "remember"), 1.0, 960, 600), (LE(50) + 1.5, 0.96, 960, 580)], wob=0.3)
        group(ctx)
        land(ctx, t, 1.0, 430, dusk=P(t, t50, LE(50) + 1.5) * 0.6)
        river(ctx, t, 1.0, 130, 1.0, items=18, speed=0.06)
        pond(ctx, PCX, PCY, PRX, PRY, t, 1.0, 1.0)
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "HOW MUCH MONEY MOVES", 1400, 280, P(t, W_(50, "moves") - 0.3, W_(50, "moves")), col=BLUE, size=36, fill=0.95, tcol=INK)
        chip(ctx, "IS NOT HOW MUCH PEOPLE KEEP", 640, 520, P(t, W_(50, "keep") - 0.4, W_(50, "keep") - 0.1), col=AMBER, size=36, fill=0.95, tcol=INK)
ev(L(49) - 0.3, "riser", 0.4); ev(W_(50, "pond") - 0.2, "plop", 0.35); ev(W_(50, "moves") - 0.3, "stream", 0.4); ev(W_(50, "keep") - 0.4, "chime", 0.4)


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
    font(ctx, 24, "Medium"); text(ctx, "Data: Reserve Bank of India Annual Report 2025-26, MoSPI. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(50) + 0.8, "chime", 0.5)


# =========================================================== edit plan
OUT_T = LE(50) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_pr, "ripple", 1.1), (L(8) - 0.3, scene_q, "cut", 0.18), (L(10) - 0.6, scene_pond, "ripple", 1.1),
    (L(20) - 0.6, scene_river, "ripple", 1.1), (L(29) - 0.6, scene_why, "ripple", 1.1),
    (L(44) - 0.4, scene_recap, "zoom", 0.6), (L(49) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The pond and the river"), (L(8), "Three questions"), (L(10), "The cash pond"),
            (L(20), "The digital river"), (L(29), "Why both keep growing"), (L(44), "Recap"), (L(49), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(50) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(20)), (L(20), L(29)), (L(29), L(44))]
QLAB = ("CASH", "UPI", "WHY BOTH")
TRACK_END = L(44)
TRACK_HIDE = [(L(10) - 0.6, L(11) + 0.2), (L(20) - 0.6, L(21) + 0.1), (L(29) - 0.6, L(30) + 0.1)]
LEAKS = [L(8) - 0.3, L(23) - 0.2, L(36) - 0.3, L(44) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(44), L(44) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "forty"), W_(11, "forty"), W_(14, "eighty"), W_(17, "two"), W_(19, "four"), W_(21, "twenty", 3), W_(25, "three"), W_(31, "three"), W_(35, "twelve")]
AUD = dict(drops=[L(1) - 0.2, L(3) - 0.4, W_(12, "twelve") - 0.5, W_(23, "seven") - 0.5, W_(32, "nine") - 0.5],
           progB=[(L(20), L(29))], progC=L(29), intro=L(3),
           beat=[(L(11) + 0.4, L(20) - 0.4), (L(21), L(29) - 0.4), (L(30), L(44) - 0.4), (L(45), L(49) - 0.4)],
           bass0=L(3) + 0.4, take=L(49),
           arp=[(L(4), L(8) - 0.4), (L(26), L(28) - 0.4), (LE(50) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(45) + 0.2], outro=LE(50) + 0.9)
