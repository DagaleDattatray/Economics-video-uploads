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
from obj4 import cloud
from obj5 import *
from obj5 import person as person5
from obj6 import *
from obj7 import light_leak, figure, day_ring, paint_blur
from obj18 import SCy
from obj14 import tractor
from obj9 import stall
from obj20 import price_tag
from obj23 import jute_sack, godown, ration_shop, ration_card, india_frame
from obj24 import tanker, waves, mustard
from obj22 import water_drop
from obj17 import gavel
from obj26 import paddle, wheat_ear, paddy_stalk, crop_tile, cost_tower
from obj28 import svc
from obj29 import pill
from obj31 import *

SRC_ES = "Source: Economic Survey 2025-26, ch IX, Jan 2026"; SRC_D = "Source: DoT Year End Review, 19 Dec 2025"
SRC_T = "Source: TRAI, Jul-Sep 2026 report, 1 Dec 2026"
SRC_P = "Source: PIB, 12 Aug 2026"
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

from obj20 import coin_stack
LIN = lambda x: x
ROADY = 800        # the road line in the bus scenes

def room(ctx, a=1.0, floor=True):
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0B1830")[:3], a); g.add_color_stop_rgba(1, *hexc("13233F")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    rnd = random.Random(5)
    for k in range(60):
        x = rnd.random() * W; y = rnd.random() * H
        ctx.set_source_rgba(1, 1, 1, 0.025 * a); ctx.new_path(); ctx.arc(x, y, 2 + rnd.random() * 3, 0, 6.283); ctx.fill()
    sp = cairo.RadialGradient(W / 2, 260, 40, W / 2, 500, 1100)
    sp.add_color_stop_rgba(0, 0.6, 0.85, 1, 0.08 * a); sp.add_color_stop_rgba(1, 0.6, 0.85, 1, 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, 860, a, hexc("1A2C4A"))

def morning(ctx, a=1.0, t=0.0, gy=ROADY, sun=1.0, speed=0.0):
    """early morning: deep blue sky warming at the horizon, a low sun glow and one clean road line"""
    if a <= 0: return
    g = cairo.LinearGradient(0, -300, 0, gy)
    g.add_color_stop_rgba(0, *hexc("0A1428")[:3], a); g.add_color_stop_rgba(0.75, *hexc("1D3557")[:3], a); g.add_color_stop_rgba(1, *hexc("3A4A6B")[:3], a)
    ctx.set_source(g); ctx.rectangle(-600, -400, W + 1200, gy + 400); ctx.fill()
    if sun > 0:
        sp = cairo.RadialGradient(W * 0.78, gy - 10, 20, W * 0.78, gy - 10, 900)
        sp.add_color_stop_rgba(0, *AMBER2[:3], 0.32 * a * sun); sp.add_color_stop_rgba(0.35, *AMBER[:3], 0.12 * a * sun); sp.add_color_stop_rgba(1, *AMBER[:3], 0)
        ctx.set_source(sp); ctx.rectangle(-600, -400, W + 1200, H + 800); ctx.fill()
        ctx.set_source_rgba(*AMBER2[:3], 0.55 * a * sun); ctx.new_path(); ctx.arc(W * 0.78, gy + 6, 70, math.pi, 2 * math.pi); ctx.fill()
    g = cairo.LinearGradient(0, gy, 0, H)
    g.add_color_stop_rgba(0, *hexc("18233A")[:3], a); g.add_color_stop_rgba(1, *hexc("0C1322")[:3], a)
    ctx.set_source(g); ctx.rectangle(-600, gy, W + 1200, H - gy + 400); ctx.fill()
    road(ctx, gy, a, t, speed)

def tag_odo(ctx, x, y, w, h, s, p, a=1.0, rot=0.0, size=60, col=AMBER, sub=None):
    """a price tag whose number rolls in like an odometer"""
    a = a * clamp(p * 3)          # no empty tag: it fades in as its number starts to roll
    if a <= 0: return
    price_tag(ctx, x, y, w, h, "", a, col=col, rot=rot)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    odo(ctx, s, h * 0.25, size * 0.36 - (h * 0.12 if sub else 0), size, INK, p, a)
    if sub: font(ctx, size * 0.32, "Bold"); text(ctx, sub, h * 0.25, size * 0.36 + h * 0.2, A_(INK, 0.75 * a), align="center", spacing=2)
    ctx.restore()

def year_chip(ctx, s, x, y, a, col=MUTED):
    chip(ctx, s, x, y, a, col=col, size=26, fill=0.2, tcol=WHITE)

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t0, t1, t2, t3 = L(0), L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.12, 620, 580), (W_(0, "two") - 0.3, 1.04, 820, 560), (t1, 1.0, 960, 540), (t2, 1.03, 1080, 520), (LE(3) + 0.4, 1.06, 1000, 560)], wob=0.4)
    room(ctx, floor=False)
    # the 1 GB cup fills
    ca = P(t, 0.1, 0.5)
    data_cup(ctx, 470, 800, 340, P(t, 0.3, 1.4, eio), ca, label="1 GB", t=t, lsize=64)
    label(ctx, "ONE GIGABYTE OF MOBILE DATA", 470, 870, P(t, W_(0, "gigabyte") - 0.3, W_(0, "gigabyte")), 28, DATA2, 2)
    # a rail from 2014 to 2026, the price tag slides along it and shrinks
    ra = P(t, W_(0, "cost") - 0.6, W_(0, "cost"))
    if ra > 0:
        x0, x1, ry = 920, 1640, 760
        ctx.set_source_rgba(1, 1, 1, 0.3 * ra); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(x0 - 40, ry); ctx.line_to(x0 - 40 + (x1 - x0 + 80) * ra, ry); ctx.stroke()
        year_chip(ctx, "2014", x0 + 40, ry + 50, ra)
        year_chip(ctx, "2026", x1 - 40, ry + 50, P(t, W_(1, "six") - 0.3, W_(1, "six")), col=AMBER)
        mv = P(t, W_(1, "less") - 0.6, W_(1, "seven") + 0.2, eio)
        tx = mix(x0 + 120, x1 - 120, mv)
        sc = mix(1.0, 0.62, mv)
        ty = mix(560, 640, mv)
        ctx.set_source_rgba(1, 1, 1, 0.5 * ra); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(tx, ry); ctx.line_to(tx, ty + 80 * sc); ctx.stroke()
        ctx.set_source_rgba(*AMBER[:3], ra); ctx.new_path(); ctx.arc(tx, ry, 9, 0, 6.283); ctx.fill()
        if mv < 0.5:
            tag_odo(ctx, tx, ty, 440 * sc, 160 * sc, "₹269", P(t, W_(0, "two") - 0.2, W_(0, "two") + 0.9), ra, rot=-0.05 + 0.02 * math.sin(t * 1.5), size=int(86 * sc), sub="PER GB")
        else:
            tag_odo(ctx, tx, ty, 440 * sc, 160 * sc, "₹6.95", P(t, W_(1, "seven") - 0.3, W_(1, "seven") + 0.7), ra, rot=-0.05 + 0.02 * math.sin(t * 1.5), size=int(86 * sc), sub="PER GB")
        if mv > 0:   # a ghost of the old tag stays behind
            price_tag(ctx, x0 + 120, 560, 440, 160, "₹269", 0.22 * mv * ra, col=MUTED, rot=-0.05, size=86)
    # 97 percent
    fa = P(t, W_(2, "ninety") - 0.2, W_(2, "ninety") + 0.3) * (1 - P(t, t3 - 0.4, t3))
    if fa > 0:
        slam(ctx, "A 97% FALL", 1280, 380, t, W_(2, "ninety") - 0.1, 104, A_(CORAL, fa))
        chip(ctx, "IN JUST 12 YEARS", 1280, 450, fa * P(t, W_(2, "twelve") - 0.3, W_(2, "twelve")), col=CORAL, size=30, fill=0.9, tcol=INK)
        arrow(ctx, 1120, 520, 1500, 600, fa * P(t, W_(2, "ninety"), W_(2, "ninety") + 0.6), CORAL, 6, 18, curve=0.25)
    qa = P(t, W_(3, "cheap") - 0.5, W_(3, "cheap") - 0.2) * (1 - P(t, LE(3) + 0.3, LE(3) + 0.6))
    if qa > 0:
        bubble(ctx, 330, 175, 1260, 110, qa)
        qchips(ctx, t, [("HOW CHEAP?", W_(3, "cheap")), ("WHY?", W_(3, "why")), ("WHAT CHANGED?", W_(3, "change"))], 230, qa)
    ctx.restore()
    src_tag(ctx, SRC_ES, P(t, W_(0, "two") - 0.3, W_(0, "two")) * (1 - P(t, t1 - 0.3, t1)))
    src_tag(ctx, SRC_T, P(t, t1 - 0.2, t1 + 0.2) * (1 - P(t, t3 - 0.5, t3 - 0.2)))
ev(0.3, "fill", 0.35); ev(W_(0, "gigabyte") - 0.3, "pop", 0.3); ev(W_(0, "cost") - 0.6, "draw", 0.3); ev(W_(0, "two") - 0.2, "pop", 0.45)
ev(W_(1, "less") - 0.6, "slide", 0.45); ev(W_(1, "seven") - 0.3, "pop", 0.4)
boom_at(W_(2, "ninety") - 0.1, 0.6, 0.55); ev(W_(2, "twelve") - 0.3, "pop", 0.35)
for _w in ("cheap", "why", "change"): ev(W_(3, _w) - 0.1, "pop", 0.4)

# =========================================================== B  the bus (4-8)
BUS_L = 900
def bus_x(t):
    t4 = L(4)
    return mix(-700, 760, P(t, t4 - 0.4, t4 + 2.2, eo3)) + mix(0, -260, P(t, L(7) - 0.5, L(7) + 0.5, eio))
def scene_bus(ctx, t):
    t4, t5, t6, t7, t8 = (L(i) for i in range(4, 9))
    bx = bus_x(t)
    ctx.save(); cam(ctx, t, [(t4 - 0.5, 1.0, 960, 560), (t5, 1.0, 900, 540), (W_(6, "driver") - 0.3, 1.08, 760, 470), (LE(6), 1.05, 780, 480),
                             (t7, 1.0, 960, 540), (t8, 1.0, 960, 540), (LE(8) + 0.3, 1.05, 900, 520)], wob=0.4)
    moving = P(t, t4 - 0.4, t4 + 2.2, LIN) < 1
    morning(ctx, 1.0, t, ROADY, sun=1.0, speed=220 * (1 - P(t, t4 + 1.4, t4 + 2.2)))
    # riders: 5 at "five", all at "fifty"; in line 7 again 5 then 50
    r5 = 5 / 28
    rid = mix(0, r5, P(t, W_(5, "five") - 0.3, W_(5, "five") + 0.3)) + (1 - r5) * P(t, W_(5, "fifty") - 0.3, W_(5, "fifty") + 0.8, LIN)
    rid = mix(rid, r5, P(t, t7 - 0.5, t7)) + (1 - r5) * P(t, W_(7, "fifty") - 0.3, W_(7, "fifty") + 0.8, LIN)
    dr = P(t, t4 + 2.0, t4 + 2.4) * (1 - P(t, LE(7), LE(7) + 0.5))
    door = dr * (0.6 + 0.4 * P(t, W_(5, "five") - 0.6, W_(5, "five") - 0.2))
    board = "ROUTE: DATA" if t > t8 - 0.2 else "MORNING ROUTE"
    wheel = bx / (BUS_L * 0.065)
    # fixed cost weights on the roof
    roof = ROADY - 39 * BUS_L / 100
    wts = (("DRIVER", AMBER, W_(6, "driver")), ("DIESEL", hexc("7FA8F0"), W_(6, "diesel")), ("THE BUS", hexc("C9D2DE"), W_(6, "bus")))
    bus(ctx, bx, ROADY, BUS_L, 1.0, riders=rid, door=door, wheel=wheel, board=board, lights=1.0 if moving else 0.6, t=t, glow_win=P(t, t8, t8 + 0.6))
    for k, (lab, col, ts) in enumerate(wts):
        q = P(t, ts - 0.35, ts + 0.05, eback)
        if q <= 0: continue
        yy = roof - 4 + mix(-500, 0, clamp(q, 0, 1.15))
        weight(ctx, bx - 250 + k * 210, yy, 190, 100, lab, col, 1.0)
    ca = P(t, W_(6, "either") - 0.3, W_(6, "either")) * (1 - P(t, t7 - 0.4, t7))
    chip(ctx, "FIXED COSTS: PAID EITHER WAY", bx - 40, roof - 160, ca, size=30, fill=0.9, tcol=INK)
    # riders count chip
    na = P(t, W_(5, "five") - 0.3, W_(5, "five")) * (1 - P(t, t6 - 0.3, t6))
    if na > 0:
        nn = "5 RIDERS" if t < W_(5, "fifty") - 0.1 else "50 RIDERS"
        chip(ctx, nn, bx + 80, ROADY - 420, na, col=DATA, size=34, fill=0.9, tcol=INK)
        label(ctx, "ABOUT THE SAME COST TO RUN", bx + 80, ROADY - 490, P(t, W_(5, "fifty"), W_(5, "fifty") + 0.4) * na, 28, WHITE, 2)
    # line 7: the trip's cost sliced between riders
    sa = P(t, t7 - 0.3, t7 + 0.3) * (1 - P(t, t8 - 0.3, t8))
    if sa > 0:
        n = 5 if t < W_(7, "fifty") - 0.2 else 50
        sh = P(t, W_(7, "fifty") - 0.2, W_(7, "fifty") + 0.6, eio)
        cx0, top, bot, bw = 1250, 300, 720, 130
        group(ctx)
        font(ctx, 30, "Black"); rtext(ctx, "ONE TRIP: ₹2,000", cx0, top - 34, A_(WHITE, 1), align="center")
        ctx.set_source_rgba(*SLATE[:3], 1); rrect(ctx, cx0 - bw / 2, top, bw, bot - top, 12); ctx.fill()
        nn = mix(5, 50, sh)
        ctx.set_source_rgba(*INK[:3], 0.9); ctx.set_line_width(2)
        for k in range(1, int(nn) + 1):
            yy = top + (bot - top) * k / nn
            ctx.new_path(); ctx.move_to(cx0 - bw / 2, yy); ctx.line_to(cx0 + bw / 2, yy); ctx.stroke()
        sh1 = (bot - top) / nn
        ctx.set_source_rgba(*AMBER[:3], 1); rrect(ctx, cx0 - bw / 2, bot - sh1, bw, sh1, min(10, sh1 / 2)); ctx.fill()
        arrow(ctx, cx0 + bw / 2 + 10, bot - sh1 / 2, 1560, 700, 1.0, AMBER2, 5, 16, curve=-0.2)
        seat(ctx, 1640, 790, 150, 1.0, filled=1.0, k=2)
        price = "₹400" if n == 5 else "₹40"
        pq = P(t, W_(7, "expensive") - 0.3, W_(7, "expensive")) if n == 5 else P(t, W_(7, "fifty") + 0.2, W_(7, "cheap"))
        tag_odo(ctx, 1640, 500, 300 * mix(1, 0.75, sh), 110 * mix(1, 0.75, sh), price, pq, (1.0 if n == 50 else clamp(pq * 2.5)), rot=0.06, size=int(64 * mix(1, 0.8, sh)), col=(CORAL if n == 5 else GREEN), sub="A SEAT")
        label(ctx, f"SHARED BY {n} RIDERS", cx0, bot + 50, 1.0, 26, MUTED, 2)
        ungroup(ctx, sa)
        example_tag(ctx, sa)
    # line 8: the network is that bus
    ma = P(t, t8 - 0.3, t8 + 0.3)
    if ma > 0:
        headline(ctx, "Mobile data works like that bus", 300, t, t8 - 0.1, 62, WHITE, hi={0, 1}, a=ma)
        tower(ctx, 1640, ROADY, 380 * P(t, t8, t8 + 0.6, eback), ma, t, waves=P(t, t8 + 0.4, t8 + 1.0))
    ctx.restore()
ev(L(4) - 0.4, "bus", 0.5); ev(L(4) + 1.8, "idle", 0.35); ev(L(4) + 2.0, "doorfold", 0.4)
ev(W_(5, "five") - 0.3, "boarding", 0.4); ev(W_(5, "fifty") - 0.3, "boarding", 0.45); ev(W_(5, "fifty"), "busbell", 0.35)
for _w in ("driver", "diesel", "bus"): ev(W_(6, _w) - 0.05, "thud", 0.55)
SHAKE.append((W_(6, "bus") + 0.05, 0.4))
ev(W_(6, "either") - 0.3, "pop", 0.35)
ev(L(7) - 0.5, "slide", 0.35); ev(W_(7, "expensive") - 0.3, "pop", 0.4); ev(W_(7, "fifty") - 0.2, "split", 0.4); ev(W_(7, "cheap") - 0.3, "pop", 0.4)
ev(L(8) - 0.1, "whoosh", 0.3); ev(L(8) + 0.2, "build", 0.3); ev(L(8) + 0.5, "signal", 0.35)

# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9 = L(9)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (L(11), 1.0, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Three questions", 290, t, t9 - 0.35, 60, WHITE, hi={0})
    items = (("HOW CHEAP DID DATA GET?", W_(10, "how")), ("WHY DID THE PRICE FALL?", W_(10, "why")), ("WHAT DID CHEAP DATA CHANGE?", W_(10, "what")))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 260, 480, 500, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 210, A_(AMBER2, 1))
        if k == 0:
            price_tag(ctx, x - 40, y - 110, 260, 96, "₹269", 0.35, col=MUTED, rot=-0.06, size=50)
            price_tag(ctx, x + 70, y - 10, 180, 70, "₹6.95", 1.0, col=AMBER, rot=0.05, size=38)
            arrow(ctx, x - 120, y - 40, x - 10, y + 20, 1.0, CORAL, 5, 14, curve=0.3)
        elif k == 1:
            bus(ctx, x, y + 70, 330, 1.0, riders=0.7, board="", t=t, roof=True)
            for j, col in enumerate((AMBER, hexc("7FA8F0"), hexc("C9D2DE"))):
                weight(ctx, x - 90 + j * 75, y + 70 - 39 * 3.3 - 2, 66, 40, "", col)
        else:
            handset(ctx, x, y - 40, 230, 1.0, content=lambda c, sx, sy, sw, sh: use_icon(c, "call", sx + sw / 2, sy + sh * 0.45, sw * 0.8, 1.0, t))
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 150, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("how", "why", "what"): ev(W_(10, _w) - 0.3, "pop", 0.45)

# =========================================================== D  how cheap (11-19)
RAILY = 760
def scene_cheap(ctx, t):
    t11, t12, t13, t14, t15, t16, t17, t18, t19 = (L(i) for i in range(11, 20))
    ctx.save(); cam(ctx, t, [(t11 - 0.4, 1.0, 960, 540), (t12, 1.04, 760, 540), (t13, 1.0, 960, 540), (W_(13, "six", 1), 1.04, 1100, 560), (t14, 1.0, 960, 540),
                             (t15, 1.0, 960, 540), (t16, 1.05, 860, 560), (t17, 1.0, 960, 540), (t18, 1.03, 1080, 540), (t19, 1.0, 960, 540), (LE(19) + 0.3, 1.03, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t11, t12 + 0.1, 1, "How cheap did data get")
    # A (12-13): the price as a column, the tag slides down it to 2026
    aa = P(t, t12 - 0.3, t12 + 0.3) * (1 - P(t, t14 - 0.4, t14))
    if aa > 0:
        group(ctx)
        x0, x1 = 460, 1460
        h0 = 330; h1 = h0 * 6.95 / 268.97
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(260, RAILY); ctx.line_to(1700, RAILY); ctx.stroke()
        g0 = P(t, t12, t12 + 0.9, eo3)
        ctx.set_source_rgba(*SLATE[:3], 1); rrect(ctx, x0 - 70, RAILY - h0 * g0, 140, h0 * g0, 14); ctx.fill()
        year_chip(ctx, "2014", x0, RAILY + 46, 1.0)
        mv = P(t, W_(13, "July") - 0.4, W_(13, "six", 1) + 0.3, eio)
        if mv > 0:
            ctx.set_source_rgba(*AMBER[:3], 1); rrect(ctx, x1 - 70, RAILY - max(10, h1), 140, max(10, h1), 5); ctx.fill()
            year_chip(ctx, "JUL-SEP 2026", x1, RAILY + 46, mv, col=AMBER)
            # the fall, drawn as a dashed slope
            ctx.set_source_rgba(*CORAL[:3], 0.8 * mv); ctx.set_line_width(4); ctx.set_dash([14, 10])
            ctx.new_path(); ctx.move_to(x0 + 70, RAILY - h0); ctx.curve_to(x0 + 400, RAILY - h0, x1 - 450, RAILY - h1 - 10, mix(x0 + 70, x1 - 80, mv), mix(RAILY - h0, RAILY - h1 - 10, mv)); ctx.stroke(); ctx.set_dash([])
        tx = mix(x0, x1, mv); ty = mix(RAILY - h0 * g0 - 80, RAILY - h1 - 80, mv)
        sc = mix(1.0, 0.75, mv)
        if mv < 0.5:
            tag_odo(ctx, tx, ty, 400 * sc, 140 * sc, "₹269", P(t, W_(12, "two") - 0.2, W_(12, "two") + 0.9), 1.0, rot=-0.04, size=int(78 * sc), sub="PER GB")
        else:
            tag_odo(ctx, tx, ty, 400 * sc, 140 * sc, "₹6.95", P(t, W_(13, "six", 1) - 0.3, W_(13, "six", 1) + 0.8), 1.0, rot=-0.04, size=int(78 * sc), sub="PER GB")
        label(ctx, "AVERAGE REVENUE FOR ONE GB OF WIRELESS DATA", 1100, 290, P(t, t12, t12 + 0.5), 28, MUTED, 2)
        fa = P(t, W_(13, "six", 1) + 0.4, W_(13, "six", 1) + 0.9)
        chip(ctx, "ABOUT 97% LOWER", 980, 470, fa, col=CORAL, size=36, fill=0.9, tcol=INK)
        src_tag(ctx, SRC_ES if t < t13 - 0.1 else SRC_T, 1.0)
        ungroup(ctx, aa)
    # B (14): same money, almost 40 GB
    ba = P(t, t14 - 0.3, t14 + 0.3) * (1 - P(t, t15 - 0.4, t15))
    if ba > 0:
        group(ctx)
        data_cup(ctx, 380, 760, 300, 1.0, 1.0, label="1 GB", t=t, lsize=56)
        tag_odo(ctx, 380, 340, 280, 100, "₹269", 1.0, 1.0, rot=-0.05, size=54)
        year_chip(ctx, "2014", 380, 830, 1.0)
        ctx.set_source_rgba(1, 1, 1, 0.2); ctx.rectangle(640, 330, 3, 480); ctx.fill()
        cs = 78; n_full = 38
        for k in range(40):
            r, c = divmod(k, 10)
            q = P(t, W_(14, "forty") - 0.9 + k * 0.022, W_(14, "forty") - 0.6 + k * 0.022, eback)
            if q <= 0 or k > 38: continue
            fill = 1.0 if k < n_full else 0.7
            ctx.save(); x = 760 + c * 100; y = 470 + r * 112
            ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
            data_cup(ctx, x, y, cs, fill, 1.0, label="", t=t + k)
            ctx.restore()
        tag_odo(ctx, 1220, 300, 280, 100, "₹269", P(t, W_(14, "one") - 0.3, W_(14, "one") + 0.5), 1.0, rot=0.04, size=54)
        chip(ctx, "ALMOST 40 GB TODAY", 1220, 960 - 70, P(t, W_(14, "forty") - 0.2, W_(14, "forty") + 0.2), col=DATA, size=34, fill=0.9, tcol=INK)
        font(ctx, 20, "Bold"); text(ctx, "each cup = 1 GB; worked out from the two official figures", 1220, 845, A_(MUTED, P(t, W_(14, "forty"), W_(14, "forty") + 0.5)), align="center")
        ungroup(ctx, ba)
    # C (15-18): use per person: the phone's data meter and 500 squares
    ua = P(t, t15 - 0.3, t15 + 0.3) * (1 - P(t, t19 - 0.4, t19))
    if ua > 0:
        group(ctx)
        g26 = P(t, W_(17, "twenty", 2) - 0.2, W_(17, "nine") + 0.8, eio)
        def screen(c, sx, sy, sw, sh):
            font(c, 20, "Bold"); text(c, "DATA USED", sx + sw / 2, sy + 110, A_(MUTED, 1), align="center", spacing=2)
            text(c, "THIS MONTH", sx + sw / 2, sy + 138, A_(MUTED, 1), align="center", spacing=2)
            if g26 < 0.5:
                odo(c, "62 MB", sx + sw / 2, sy + 240, 64, WHITE, P(t, W_(16, "sixty") - 0.2, W_(16, "sixty") + 0.8))
                yr = "MARCH 2014"
            else:
                odo(c, "29 GB", sx + sw / 2, sy + 240, 72, DATA2, P(t, W_(17, "twenty", 2) - 0.2, W_(17, "nine") + 0.6))
                yr = "JUL-SEP 2026"
            font(c, 20, "Bold"); text(c, yr, sx + sw / 2, sy + 290, A_(AMBER2, P(t, t16, t16 + 0.4)), align="center", spacing=2)
            c.set_source_rgba(*SLATE[:3], 1); rrect(c, sx + 30, sy + 330, sw - 60, 22, 11); c.fill()
            fr = mix(0.04 * P(t, t16, t16 + 0.6), 1.0, g26)
            c.set_source_rgba(*mixc(DATA, AMBER, 0.2)[:3], 1); rrect(c, sx + 30, sy + 330, max(22, (sw - 60) * fr), 22, 11); c.fill()
            sig_bars(c, sx + sw / 2 - 45, sy + 470, 100, mix(1.5, 4, g26) * P(t, t15, t15 + 0.6))
        q = P(t, t15 - 0.3, t15 + 0.4, eback)
        handset(ctx, 520, 590, 560 * clamp(q, 0.01, 1.1), 1.0, rot=-0.04, content=screen)
        label(ctx, "WHAT ONE USER USES IN A MONTH", 520, 300, P(t, t15, t15 + 0.4), 26, WHITE, 2)
        # 500 squares: one square = 62 MB
        gx, gy, cell, gp = 1000, 330, 22, 4
        n_on = 1 * P(t, W_(16, "sixty") - 0.2, W_(16, "sixty") + 0.3) + 475 * g26
        ga = P(t, t16 - 0.2, t16 + 0.3)
        for k in range(500):
            r, c = divmod(k, 25)
            q = clamp(n_on - k)
            x = gx + c * (cell + gp); y = gy + r * (cell + gp)
            if q > 0:
                col = AMBER if k == 0 else DATA
                ctx.set_source_rgba(*col[:3], ga); rrect(ctx, x, y, cell, cell, 4); ctx.fill()
            else:
                ctx.set_source_rgba(1, 1, 1, 0.07 * ga); rrect(ctx, x, y, cell, cell, 4); ctx.fill()
        label(ctx, "ONE SQUARE = 62 MB, A MONTH'S USE IN 2014", 1312, gy - 30, ga, 22, AMBER2, 2)
        fa = P(t, W_(18, "five") - 0.2, W_(18, "five") + 0.3)
        if fa > 0:
            bubble(ctx, 1312 - 360, 520, 720, 210, 0.85 * fa)
            slam(ctx, "CLOSE TO 500x", 1312, 600, t, W_(18, "five") - 0.1, 96, A_(WHITE, fa))
            chip(ctx, "FOR EACH PERSON, EVERY MONTH", 1312, 680, P(t, W_(18, "times") - 0.2, W_(18, "times") + 0.2), size=28, fill=0.9, tcol=INK)
        src_tag(ctx, SRC_D if t < t17 - 0.1 else SRC_T, P(t, t16 - 0.3, t16))
        ungroup(ctx, ua)
    # D (19): riders on the network
    da = P(t, t19 - 0.3, t19 + 0.3)
    if da > 0:
        group(ctx)
        label(ctx, "SUBSCRIPTIONS IN INDIA, 30 SEPTEMBER 2026", 960, 300, 1.0, 28, MUTED, 2)
        rows = (("113 CRORE", "INTERNET", 11.3, W_(19, "thirteen"), DATA), ("137 CRORE", "TELEPHONE", 13.7, W_(19, "thirty"), AMBER))
        for j, (big, lab, n, ts, col) in enumerate(rows):
            y = 520 + j * 250
            odo(ctx, big, 420, y, 92, col, P(t, ts - 0.4, ts + 0.6))
            label(ctx, lab + " SUBSCRIPTIONS", 420, y + 50, P(t, ts - 0.2, ts + 0.3), 24, WHITE, 2)
            for k in range(14):
                q = P(t, ts - 0.2 + k * 0.06, ts + 0.15 + k * 0.06, eback)
                fr = clamp(n - k)
                if q <= 0 or fr <= 0: continue
                x = 800 + k * 72
                ctx.save(); ctx.rectangle(x - 30, y - 120, 62 * fr, 160); ctx.clip()
                ctx.translate(x, y + 10); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -(y + 10))
                pawn(ctx, x, y + 10, 92, mixc(col, WHITE, 0.2))
                mini_phone(ctx, x + 18, y - 22, 30, 1.0, col=INK)
                ctx.restore()
        font(ctx, 20, "Bold"); text(ctx, "one figure = 10 crore", 1290, 860, A_(MUTED, P(t, W_(19, "thirty"), W_(19, "thirty") + 0.5)), align="center")
        src_tag(ctx, SRC_T, 1.0)
        ungroup(ctx, da)
    ctx.restore()
ev(L(12) - 0.1, "build", 0.3); ev(W_(12, "two") - 0.2, "pop", 0.45); ev(W_(13, "July") - 0.4, "slide", 0.4); ev(W_(13, "six", 1) - 0.3, "pop", 0.4); ev(W_(13, "six", 1) + 0.4, "impact", 0.35)
ev(L(14) - 0.2, "whoosh", 0.3); ev(W_(14, "one") - 0.3, "pop", 0.35); ev(W_(14, "forty") - 0.9, "cascade", 0.4); ev(W_(14, "forty") - 0.2, "chime", 0.35)
ev(L(15) - 0.3, "whooshup", 0.35); ev(W_(16, "sixty") - 0.2, "blip", 0.5); ev(W_(17, "twenty", 2) - 0.2, "riser", 0.35); ev(W_(17, "twenty", 2), "sitespop", 0.35)
boom_at(W_(18, "five") - 0.1, 0.5, 0.5)
ev(L(19) - 0.2, "whoosh", 0.3); ev(W_(19, "thirteen") - 0.2, "boarding", 0.35); ev(W_(19, "thirty") - 0.2, "boarding", 0.35)

# =========================================================== E  why the price fell (20-30)
NET_L = 1000
def scene_why(ctx, t):
    t20, t21, t22, t23, t24, t25, t26, t27, t28, t29, t30 = (L(i) for i in range(20, 31))
    ctx.save(); cam(ctx, t, [(t20 - 0.4, 1.0, 960, 540), (t21, 1.0, 960, 540), (W_(22, "Towers") - 0.3, 1.06, 900, 500), (t23, 1.0, 960, 540), (t24, 1.03, 880, 520),
                             (t25, 1.0, 960, 540), (t26, 1.0, 960, 540), (t30, 1.0, 960, 540), (LE(30) + 0.3, 1.03, 960, 560)], wob=0.4)
    room(ctx, floor=False)
    q_heading(ctx, t, t20, t21 + 0.1, 2, "Why the price fell")
    # A (21-24): the network as the bus
    aa = P(t, t21 - 0.3, t21 + 0.3) * (1 - P(t, t25 - 0.4, t25))
    if aa > 0:
        group(ctx)
        morning(ctx, 1.0, t, ROADY, sun=0.6)
        bx = mix(-700, 900, P(t, t21 - 0.3, t21 + 1.4, eo3))
        rid = 0.25
        busy = P(t, W_(24, "busy") - 0.3, W_(24, "busy") + 0.4); empty = P(t, W_(24, "empty") - 0.3, W_(24, "empty") + 0.4)
        rid = mix(mix(rid, 1.0, busy), 0.0, empty)
        bus(ctx, bx, ROADY, NET_L, 1.0, riders=rid, door=0.3, wheel=bx / (NET_L * 0.065), board="ROUTE: MOBILE NETWORK", lights=0.6, t=t)
        roof = ROADY - 39 * NET_L / 100
        wts = (("TOWERS", hexc("C9D2DE"), W_(22, "Towers")), ("CABLES", hexc("7FA8F0"), W_(22, "cables")), ("SPECTRUM", AMBER, W_(22, "spectrum")), ("ENGINEERS", hexc("8EDB7C"), W_(22, "engineers")))
        for k, (lab, col, ts) in enumerate(wts):
            q = P(t, ts - 0.35, ts + 0.05, eback)
            if q <= 0: continue
            yy = roof - 4 + mix(-520, 0, clamp(q, 0, 1.15))
            weight(ctx, bx - 330 + k * 205, yy, 190, 100, lab, col, 1.0)
        chip(ctx, "HUGE FIXED COSTS", bx, roof - 170, P(t, W_(22, "huge") - 0.3, W_(22, "huge")) * (1 - P(t, t23 - 0.3, t23)), col=AMBER, size=34, fill=0.9, tcol=INK)
        # one more gigabyte
        ga = P(t, t23 - 0.2, t23 + 0.4) * (1 - P(t, t24 - 0.3, t24))
        if ga > 0:
            q = P(t, W_(23, "one") - 0.3, W_(23, "one") + 0.2, eback)
            ctx.save(); ctx.translate(1650, ROADY); SC(ctx, clamp(q, 0.01, 1.15)); ctx.translate(-1650, -ROADY)
            data_cup(ctx, 1650, ROADY - 10, 150, 0.9, ga, label="+1 GB", t=t, lsize=25)
            ctx.restore()
            la = ga * P(t, W_(23, "little") - 0.3, W_(23, "little"))
            chip(ctx, "EXTRA COST", 1650, ROADY - 250, la, col=GREEN, size=26, fill=0.9, tcol=INK)
            label(ctx, "VERY LITTLE", 1650, ROADY - 192, la, 30, GREEN, 2)
        # busy or empty: the weights stay the same
        sa = P(t, W_(24, "same") - 0.3, W_(24, "same")) * (1 - P(t, t25 - 0.4, t25))
        if sa > 0:
            x0, x1 = bx - 430, bx + 410; yb = roof - 125
            ctx.set_source_rgba(*AMBER2[:3], sa); ctx.set_line_width(4); ctx.new_path()
            ctx.move_to(x0, yb + 16); ctx.line_to(x0, yb); ctx.line_to(x1, yb); ctx.line_to(x1, yb + 16); ctx.stroke()
            chip(ctx, "SAME COST, BUSY OR EMPTY", bx, yb - 40, sa, col=AMBER, size=30, fill=0.9, tcol=INK)
            nb = "BUSY" if t < W_(24, "empty") - 0.2 else "EMPTY"
            chip(ctx, nb, bx + 560, ROADY - 420, sa * P(t, W_(24, "busy") - 0.3, W_(24, "busy")), col=DATA, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    # B (25): more riders, lower price per seat
    ca = P(t, t25 - 0.3, t25 + 0.3) * (1 - P(t, t26 - 0.4, t26))
    if ca > 0:
        group(ctx)
        ox, oy, cw, ch_ = 420, 830, 1100, 470
        ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(ox, oy - ch_ - 20); ctx.line_to(ox, oy); ctx.line_to(ox + cw + 20, oy); ctx.stroke()
        font(ctx, 24, "Bold"); text(ctx, "RIDERS", ox + cw, oy + 44, A_(MUTED, 1), align="right", spacing=2)
        ctx.save(); ctx.translate(ox - 40, oy - ch_ / 2); ctx.rotate(-math.pi / 2); text(ctx, "PRICE OF EACH SEAT", 0, 0, A_(MUTED, 1), align="center", spacing=2); ctx.restore()
        pr = P(t, t25 + 0.2, W_(25, "seat") + 0.3, LIN)
        def curve_xy(u):   # u 0..1 along riders 3..60
            n = mix(3, 60, u); v = 3.0 / n
            return ox + u * cw, oy - v * ch_
        ctx.set_source_rgba(*AMBER[:3], 1); ctx.set_line_width(6); ctx.new_path()
        for k in range(61):
            u = k / 60 * pr
            x, y = curve_xy(u); (ctx.move_to if k == 0 else ctx.line_to)(x, y)
        ctx.stroke()
        x, y = curve_xy(pr)
        glow(ctx, x, y, 40, AMBER, 0.5)
        ctx.set_source_rgba(*AMBER2[:3], 1); ctx.new_path(); ctx.arc(x, y, 12, 0, 6.283); ctx.fill()
        bus(ctx, x + 30, y - 30, 220, 1.0, riders=pr, board="", t=t, roof=False)
        chip(ctx, "MORE RIDERS SHARE THE SAME BUS", 1180, 330, P(t, W_(25, "riders") - 0.3, W_(25, "riders")), col=DATA, size=30, fill=0.9, tcol=INK)
        chip(ctx, "LOWER PRICE FOR EACH SEAT", 1180, 400, P(t, W_(25, "lower") - 0.3, W_(25, "lower")), col=GREEN, size=30, fill=0.9, tcol=INK)
        example_tag(ctx, 1.0)
        ungroup(ctx, ca)
    # C (26-30): three things that filled the bus
    da = P(t, t26 - 0.3, t26 + 0.3)
    if da > 0:
        group(ctx)
        headline(ctx, "Three things helped fill the bus", 290, t, t26 - 0.1, 56, WHITE, hi={4, 5})
        items = ((t27, "4G: MUCH MORE DATA ON THE SAME TOWERS"), (t28, "CHEAP SMARTPHONES, MILLIONS OF NEW POCKETS"), (t29, "STRONG COMPETITION AFTER A NEW OPERATOR IN 2016"))
        for k, (ts, lab) in enumerate(items):
            q = P(t, ts - 0.4, ts + 0.2, eback)
            if q <= 0: continue
            x = 400 + k * 560; y = 610
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 250, y - 240, 500, 480, 1.0, r=26, accent=AMBER)
            font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 210, y - 195, A_(AMBER2, 1))
            if k == 0:
                bm = P(t, W_(27, "much") - 0.3, W_(27, "much") + 0.6)
                tower(ctx, x - 80, y + 110, 280, 1.0, t, waves=1.0, beam=mix(0.6, 1.6, bm))
                for j in range(5):
                    data_cup(ctx, x + 70 + (j % 2) * 70, y + 110 - (j // 2) * 92, 70, mix(0.2, 1.0, bm), 1.0, label="", t=t + j)
                chip(ctx, "4G", x + 150, y - 190, 1.0, col=DATA, size=30, fill=0.9, tcol=INK)
            elif k == 1:
                for j in range(15):
                    pq = P(t, W_(28, "millions") - 0.6 + j * 0.05, W_(28, "millions") - 0.3 + j * 0.05, eback)
                    if pq <= 0: continue
                    r_, c_ = divmod(j, 5)
                    px = x - 170 + c_ * 85; py = y - 120 + r_ * 110
                    pawn(ctx, px, py + 60, 70, mixc(SLATE, WHITE, 0.3), clamp(pq))
                    ctx.save(); ctx.translate(px + 16, py + 22); SC(ctx, clamp(pq, 0, 1.2)); mini_phone(ctx, 0, 0, 34, 1.0, col=DATA); ctx.restore()
                q2 = P(t, W_(28, "smartphones") - 0.3, W_(28, "smartphones") + 0.2, eback)
            else:
                cp = P(t, W_(29, "cut") - 0.6, W_(29, "cut") + 0.4, eio)
                for j in range(3):
                    hh = mix(220, 70, cp) * (1 - 0.12 * j)
                    bxx = x - 150 + j * 110
                    ctx.set_source_rgba(*mixc(SLATE, MUTED, 0.3 * j)[:3], 1); rrect(ctx, bxx - 36, y + 130 - hh, 72, hh, 10); ctx.fill()
                    font(ctx, 20, "Black"); text(ctx, "ABC"[j], bxx, y + 165, A_(MUTED, 1), align="center")
                nq = P(t, W_(29, "new") - 0.3, W_(29, "new") + 0.2, eback)
                if nq > 0:
                    bxx = x + 180; hh = 70 * clamp(nq, 0, 1.1)
                    ctx.set_source_rgba(*AMBER[:3], 1); rrect(ctx, bxx - 36, y + 130 - hh, 72, hh, 10); ctx.fill()
                    font(ctx, 20, "Black"); text(ctx, "NEW", bxx, y + 165, A_(AMBER2, 1), align="center")
                    chip(ctx, "2016", bxx - 10, y - 120, P(t, W_(29, "sixteen") - 0.3, W_(29, "sixteen")), col=AMBER, size=26, fill=0.9, tcol=INK)
                arrow(ctx, x - 200, y - 130, x - 200, y + 80, cp, CORAL, 5, 16)
                font(ctx, 18, "Bold"); text(ctx, "prices", x - 200, y - 150, A_(MUTED, 1), align="center")
            font(ctx, 24, "Black"); lines_in(ctx, lab, x, y + 205, 440, 30, A_(WHITE, 1))
            ctx.restore()
        ea = P(t, W_(30, "explanations") - 0.3, W_(30, "explanations"))
        if ea > 0:
            dim(ctx, 0.6 * ea)
            stamp(ctx, "EXPLANATIONS", 960, 560, t, W_(30, "explanations") - 0.1, 76, AMBER2, -0.05, sub="FROM EXPERTS AND INDUSTRY")
            chip(ctx, "OFFICIAL REPORTS: THE FALL IN PRICE AND THE RISE IN USE", 960, 760, P(t, W_(30, "official") - 0.3, W_(30, "official")), size=28, fill=0.9, tcol=INK)
        ungroup(ctx, da)
    ctx.restore()
ev(L(21) - 0.3, "bus", 0.45)
for _w in ("Towers", "cables", "spectrum", "engineers"): ev(W_(22, _w) - 0.05, "thud", 0.5)
SHAKE.append((W_(22, "engineers") + 0.05, 0.4)); ev(W_(22, "huge") - 0.3, "pop", 0.35)
ev(W_(23, "one") - 0.3, "blip", 0.5); ev(W_(23, "little") - 0.3, "pop", 0.35)
ev(W_(24, "same") - 0.3, "draw", 0.35); ev(W_(24, "busy") - 0.3, "boarding", 0.4); ev(W_(24, "empty") - 0.3, "whoosh", 0.3)
ev(L(25) - 0.2, "whoosh", 0.3); ev(L(25) + 0.2, "draw", 0.4); ev(W_(25, "riders") - 0.3, "pop", 0.35); ev(W_(25, "lower") - 0.3, "pop", 0.35); ev(W_(25, "seat"), "busbell", 0.3)
ev(L(26) - 0.2, "riser", 0.3)
ev(L(27) - 0.4, "pop", 0.45); ev(W_(27, "much") - 0.3, "signal", 0.35)
ev(L(28) - 0.4, "pop", 0.45); ev(W_(28, "millions") - 0.6, "sitespop", 0.35)
ev(L(29) - 0.4, "pop", 0.45); ev(W_(29, "new") - 0.3, "pop", 0.4); ev(W_(29, "cut") - 0.6, "fall", 0.4)
ev(W_(30, "explanations") - 0.1, "stamp", 0.5); ev(W_(30, "official") - 0.3, "pop", 0.3)

# =========================================================== F  5G (31-33)
MAPC = (560, 600, 640)
_PTS = india_points(700, *MAPC, seed=31)
def scene_5g(ctx, t):
    t31, t32, t33 = L(31), L(32), L(33)
    ctx.save(); cam(ctx, t, [(t31 - 0.4, 1.0, 960, 540), (t32 - 0.3, 1.0, 960, 540), (W_(32, "five"), 1.04, 820, 560), (t33, 1.0, 960, 540), (LE(33) + 0.3, 1.03, 1000, 540)], wob=0.4)
    room(ctx, floor=False)
    ba = P(t, t31 - 0.5, t31) * (1 - P(t, t32 - 0.5, t32))
    if ba > 0:
        group(ctx)
        morning(ctx, 1.0, t, ROADY, sun=1.0, speed=200)
        bx = mix(-600, 960, P(t, t31 - 0.4, t31 + 1.6, eo3))
        bus(ctx, bx, ROADY, 1000, 1.0, riders=0.5, wheel=bx / 65, board="NEW ON THE ROUTE: 5G", lights=1.0, t=t)
        chip(ctx, "5G", bx + 380, ROADY - 580, P(t, W_(31, "5g") - 0.3, W_(31, "5g")), col=DATA, size=56, fill=0.95, tcol=INK)
        label(ctx, "FIFTH GENERATION", bx + 380, ROADY - 490, P(t, W_(31, "5g") - 0.2, W_(31, "5g") + 0.2), 26, DATA2, 3)
        ungroup(ctx, ba)
    ma = P(t, t32 - 0.5, t32)
    if ma > 0:
        group(ctx)
        country_shape(ctx, "356", MAPC[0], MAPC[1], MAPC[2], LAND, 1.0, stroke=LANDS)
        sp = P(t, t32 + 0.2, W_(32, "covering") + 0.6, LIN)
        for k, (x, y, r) in enumerate(_PTS):
            q = clamp((sp * 1.15 - r) * 6)
            mast_dot(ctx, x, y, 4.2, q, 1.0)
        odo(ctx, "5.63 LAKH", 1380, 420, 104, DATA2, P(t, W_(32, "five") - 0.3, W_(32, "five") + 0.9))
        label(ctx, "5G BASE STATIONS, JUNE 2026", 1380, 480, P(t, W_(32, "five"), W_(32, "five") + 0.4), 26, WHITE, 2)
        chip(ctx, "IN 99.9% OF DISTRICTS", 1380, 550, P(t, W_(32, "covering") - 0.3, W_(32, "covering")), col=DATA, size=30, fill=0.9, tcol=INK)
        da = P(t, t33 - 0.3, t33 + 0.3)
        if da > 0:
            donut(ctx, 1170, 760, 100, 0.45, P(t, W_(33, "forty") - 0.5, W_(33, "forty") + 0.5), da, col=DATA, base=SLATE, lw=44)
            font(ctx, 50, "Black"); text(ctx, "45%", 1170, 778, A_(WHITE, da * P(t, W_(33, "forty"), W_(33, "forty") + 0.3)), align="center")
            font(ctx, 30, "Bold")
            text(ctx, "of all wireless data", 1310, 742, A_(WHITE, da), align="left")
            text(ctx, "went over 5G, Jul-Sep 2026", 1310, 786, A_(WHITE, da), align="left")
        src_tag(ctx, SRC_P if t < t33 - 0.1 else SRC_T, 1.0)
        ungroup(ctx, ma)
    ctx.restore()
ev(L(31) - 0.4, "bus", 0.45); ev(W_(31, "5g") - 0.3, "pop", 0.45)
ev(L(32) - 0.4, "whoosh", 0.3); ev(L(32) + 0.2, "sitespop", 0.5); ev(L(32) + 1.4, "sitespop", 0.4); ev(W_(32, "covering") - 0.3, "pop", 0.35)
ev(W_(33, "forty") - 0.5, "draw", 0.4); ev(W_(33, "forty"), "pop", 0.35)

# =========================================================== G  what cheap data changed (34-37)
USES = (("pay", "PAY A SHOP", 560, 430, "Paying"), ("farm", "FARM VIDEOS", 560, 720, "farming"), ("class", "ONLINE CLASSES", 1360, 430, "class"), ("call", "FAMILY VIDEO CALLS", 1360, 720, "family"))
def scene_changed(ctx, t):
    t34, t35, t36, t37 = L(34), L(35), L(36), L(37)
    ctx.save(); cam(ctx, t, [(t34 - 0.4, 1.0, 960, 540), (t35, 1.0, 960, 540), (t36, 1.04, 960, 560), (t37 - 0.2, 1.0, 960, 540), (LE(37) + 0.3, 1.04, 960, 560)], wob=0.4)
    room(ctx, floor=False)
    q_heading(ctx, t, t34, t35 + 0.1, 3, "What cheap data changed")
    fly = P(t, t37 - 0.2, W_(37, "riders") + 0.3, eio)
    pa = P(t, t35 - 0.3, t35 + 0.3) * (1 - P(t, t37 - 0.4, t37 + 0.3))
    if pa > 0:
        group(ctx)
        def screen(c, sx, sy, sw, sh):
            sig_bars(c, sx + sw / 2 - 45, sy + 110, 100, 4)
            font(c, 22, "Bold"); text(c, "NEW USES", sx + sw / 2, sy + 180, A_(MUTED, 1), align="center", spacing=2)
            nu = sum(P(t, W_(36, u[4]) - 0.3, W_(36, u[4]) + 0.3) for u in USES)
            c.set_source_rgba(*SLATE[:3], 1); rrect(c, sx + 30, sy + 300, sw - 60, 22, 11); c.fill()
            c.set_source_rgba(*DATA[:3], 1); rrect(c, sx + 30, sy + 300, max(22, (sw - 60) * (0.15 + 0.2 * nu)), 22, 11); c.fill()
            font(c, 20, "Bold"); text(c, "DATA USED", sx + sw / 2, sy + 350, A_(MUTED, 1), align="center", spacing=2)
        handset(ctx, 960, 590, 520, 1.0, content=screen)
        label(ctx, "WHEN DATA IS CHEAP, PEOPLE FIND NEW USES", 960, 290, P(t, t35, t35 + 0.4), 28, WHITE, 2)
        ungroup(ctx, pa)
    for kind, lab, x, y, w in USES:
        q = P(t, W_(36, w) - 0.3, W_(36, w) + 0.2, eback)
        if q <= 0: continue
        # in line 37 every use flies into the bus door
        tx, ty = mix(x, 1250, fly), mix(y, 700, fly)
        s = mix(170, 40, fly) * clamp(q, 0, 1.15)
        a = 1 - P(t, W_(37, "riders") - 0.1, W_(37, "riders") + 0.3)
        use_icon(ctx, kind, tx, ty, s, a, t)
        label(ctx, lab, x, y + 125, (1 - fly) * clamp(q), 24, WHITE, 2)
    ba = P(t, t37 - 0.3, t37 + 0.3)
    if ba > 0:
        group(ctx)
        bxx = mix(-500, 900, P(t, t37 - 0.4, t37 + 0.8, eo3))
        road(ctx, ROADY, 1.0, t, 0)
        bus(ctx, bxx, ROADY, 900, 1.0, riders=mix(0.25, 1.0, P(t, W_(37, "riders") - 0.2, W_(37, "riders") + 1.2, LIN)), door=0.7, wheel=bxx / 58, board="ROUTE: DATA", t=t)
        chip(ctx, "MORE RIDERS", 900, 300, P(t, W_(37, "riders") - 0.2, W_(37, "riders") + 0.2), col=DATA, size=32, fill=0.9, tcol=INK)
        tag_odo(ctx, 1560, 360, 260, 92, "LOW", 1.0, P(t, W_(37, "low") - 0.3, W_(37, "low")), rot=0.05, size=50, col=GREEN, sub="EACH SEAT")
        ungroup(ctx, ba)
    ctx.restore()
ev(L(35) - 0.2, "whooshup", 0.3)
for _k in USES: ev(W_(36, _k[4]) - 0.3, "pop", 0.45)
ev(L(37) - 0.4, "bus", 0.4); ev(W_(37, "riders") - 0.2, "boarding", 0.45); ev(W_(37, "low") - 0.3, "busbell", 0.35)

# =========================================================== H  two things to keep in mind (38-44)
def scene_mind(ctx, t):
    t38, t39, t40, t41, t42, t43, t44 = (L(i) for i in range(38, 45))
    ctx.save(); cam(ctx, t, [(t38 - 0.4, 1.0, 960, 540), (t39, 1.0, 960, 540), (t40, 1.0, 960, 540), (W_(40, "sixty"), 1.04, 1000, 560), (t41, 1.0, 960, 540),
                             (t42, 1.0, 960, 540), (t43, 1.04, 960, 520), (t44, 1.0, 960, 540), (LE(44) + 0.3, 1.03, 960, 540)], wob=0.4)
    room(ctx, floor=False)
    ha = P(t, t38 - 0.3, t38 + 0.2) * (1 - P(t, t39 - 0.3, t39))
    if ha > 0:
        headline(ctx, "Two things to keep in mind", 470, t, t38 - 0.1, 80, WHITE, hi={1}, a=ha)
        for k, s in enumerate(("1  WHO IT REACHES", "2  WHO PAYS FOR NEW TOWERS")):
            chip(ctx, s, 960, 600 + k * 80, ha * P(t, t38 + 0.5 + k * 0.3, t38 + 0.8 + k * 0.3), col=AMBER, size=32, fill=0.2)
    # one: the route reaches the cities more than the villages
    ra = P(t, t39 - 0.3, t39 + 0.3) * (1 - P(t, t40 - 0.3, t40 + 0.2))
    if ra > 0:
        group(ctx)
        chip(ctx, "1", 220, 300, 1.0, col=AMBER, size=30, fill=0.9, tcol=INK)
        label(ctx, "A CHEAP TICKET DOES NOT MEAN THE BUS REACHES EVERYONE", 1000, 310, 1.0, 28, WHITE, 2)
        y = 600
        ctx.set_source_rgba(*AMBER[:3], 1); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.move_to(220, y); ctx.line_to(960, y); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(6); ctx.set_dash([16, 14]); ctx.new_path(); ctx.move_to(990, y); ctx.line_to(1720, y); ctx.stroke(); ctx.set_dash([])
        for k in range(10):
            x = 240 + k * 78
            ctx.set_source_rgba(*WHITE[:3], 1); ctx.new_path(); ctx.arc(x, y, 12, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], 1); ctx.new_path(); ctx.arc(x, y, 6, 0, 6.283); ctx.fill()
        for k in range(4):
            x = 1100 + k * 190
            ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(3); ctx.new_path(); ctx.arc(x, y, 12, 0, 6.283); ctx.stroke()
            pawn(ctx, x, y - 40, 60, MUTED, 0.7)
        bxx = mix(240, 880, P(t, t39, W_(39, "reaches"), eio))
        bus(ctx, bxx, y - 18, 320, 1.0, riders=0.8, board="", t=t, roof=False, wheel=bxx / 20)
        label(ctx, "CITIES", 590, 680, 1.0, 30, AMBER2, 3)
        label(ctx, "VILLAGES", 1385, 680, 1.0, 30, MUTED, 3)
        ungroup(ctx, ra)
    # tele-density: phones per 100 people
    da = P(t, t40 - 0.3, t40 + 0.3) * (1 - P(t, t41 - 0.4, t41))
    if da > 0:
        group(ctx)
        label(ctx, "TELEPHONE CONNECTIONS FOR EVERY 100 PEOPLE, SEPTEMBER 2026", 960, 300, 1.0, 26, MUTED, 2)
        cols = (("CITIES", 15.585, 156, 720, AMBER, W_(40, "fifty")), ("VILLAGES", 6.13, 61, 1200, DATA, W_(40, "sixty")))
        base = 860; RH = 52
        for lab, n, big, x, col, ts in cols:
            gp = P(t, ts - 0.5, ts + 1.0, LIN)
            for k in range(16):
                fr = clamp(n * gp - k)
                if fr <= 0: continue
                r_, c_ = divmod(k, 2)
                px = x - 40 + c_ * 80; py = base - 30 - r_ * RH
                ctx.save(); ctx.rectangle(px - 40, py - 30, 80 * fr if k == int(n) else 80, 60); ctx.clip()
                mini_phone(ctx, px, py, 44, 1.0, col=col); ctx.restore()
            top = base - 30 - (math.ceil(n / 2) - 1) * RH - 60
            odo(ctx, str(big), x, top - 20, 80, col, P(t, ts - 0.3, ts + 0.7))
            label(ctx, lab, x, base + 34, P(t, ts - 0.3, ts), 30, WHITE, 3)
        # the line at 100: one each
        yl = base - 30 - 4 * RH - RH / 2
        oa = P(t, W_(40, "villages") - 0.3, W_(40, "villages") + 0.3)
        ctx.set_source_rgba(1, 1, 1, 0.5 * oa); ctx.set_line_width(3); ctx.set_dash([12, 10]); ctx.new_path(); ctx.move_to(560, yl); ctx.line_to(1500, yl); ctx.stroke(); ctx.set_dash([])
        font(ctx, 22, "Bold"); text(ctx, "100: one for each person", 1520, yl + 8, A_(WHITE, 0.8 * oa), align="left")
        font(ctx, 20, "Bold"); text(ctx, "one phone = 10 connections", 1520, yl + 40, A_(MUTED, P(t, t40 + 0.5, t40 + 1.0)), align="center")
        src_tag(ctx, SRC_T, 1.0)
        ungroup(ctx, da)
    # two: the companies still need money
    ma = P(t, t41 - 0.3, t41 + 0.3) * (1 - P(t, t43 - 0.4, t43))
    if ma > 0:
        group(ctx)
        chip(ctx, "2", 220, 300, 1.0, col=AMBER, size=30, fill=0.9, tcol=INK)
        label(ctx, "COMPANIES STILL NEED MONEY TO GROW THE NETWORK", 1000, 310, 1.0, 28, WHITE, 2)
        sp = P(t, W_(41, "spectrum") - 0.35, W_(41, "spectrum") + 0.05, eback)
        if sp > 0: weight(ctx, 470, 760 + mix(-500, 0, clamp(sp, 0, 1.15)), 280, 150, "SPECTRUM", AMBER, 1.0)
        tw = P(t, W_(41, "towers") - 0.3, W_(41, "towers") + 0.6, eo3)
        if tw > 0:
            for k in range(3):
                tower(ctx, 760 + k * 140, 760, 300 * clamp(tw * 1.4 - k * 0.2), 1.0, t + k, waves=0.6 * tw)
            label(ctx, "NEW TOWERS", 900, 820, tw, 26, WHITE, 3)
        # packs: single cups become one big monthly pack
        pk = P(t, W_(42, "bigger") - 0.4, W_(42, "bigger") + 0.5, eio)
        sa = P(t, t42 - 0.3, t42)
        if sa > 0:
            for k in range(4):
                data_cup(ctx, 1250 + k * 90, 760, 80, 0.9, sa * (1 - pk), label="1 GB", t=t + k, lsize=17)
            q = P(t, W_(42, "bigger") - 0.2, W_(42, "bigger") + 0.4, eback)
            if q > 0:
                data_cup(ctx, 1500, 760, 330 * clamp(q, 0.01, 1.1), 0.95, 1.0, label="", t=t)
                label(ctx, "MONTHLY", 1500, 610, clamp(q), 30, INK, 2); label(ctx, "PACK", 1500, 650, clamp(q), 30, INK, 2)
            label(ctx, "SINGLE GIGABYTES" if pk < 0.5 else "BIGGER MONTHLY PACKS", 1430 if pk >= 0.5 else 1385, 840, sa, 26, MUTED, 2)
        ungroup(ctx, ma)
    # ARPU, and why the monthly bill did not fall the same way
    aa = P(t, t43 - 0.3, t43 + 0.3)
    if aa > 0:
        group(ctx)
        eq = P(t, t44 - 0.3, t44 + 0.3)
        y0 = mix(520, 330, eq)
        sz = mix(150, 90, eq)
        odo(ctx, "₹190", 960, y0, int(sz), AMBER2, P(t, W_(43, "one") - 0.3, W_(43, "one") + 0.9))
        label(ctx, "AVERAGE MONTHLY REVENUE FROM EACH WIRELESS USER, JUL-SEP 2026", 960, y0 + mix(80, 50, eq), 1.0, mix(26, 22, eq), WHITE, 2)
        if eq > 0:
            y = 640
            tag_odo(ctx, 430, y, 280, 100, "₹6.95", 1.0, eq * P(t, W_(44, "fell") - 0.3, W_(44, "fell")), rot=-0.05, size=50, sub="PER GB")
            arrow(ctx, 430, y + 80, 430, y + 180, P(t, W_(44, "fell"), W_(44, "fell") + 0.4), CORAL, 6, 18)
            label(ctx, "PRICE FELL", 430, y + 230, P(t, W_(44, "fell"), W_(44, "fell") + 0.3), 26, CORAL, 2)
            font(ctx, 90, "Black"); text(ctx, "x", 720, y + 30, A_(MUTED, eq), align="center")
            dq = P(t, W_(44, "because") - 0.3, W_(44, "because") + 0.6)
            data_cup(ctx, 960, y + 160, mix(130, 260, dq), mix(0.3, 1.0, dq), eq, label="", t=t)
            label(ctx, "USE ROSE", 960, y + 230, dq, 26, DATA2, 2)
            font(ctx, 90, "Black"); text(ctx, "=", 1210, y + 30, A_(MUTED, eq), align="center")
            ma2 = P(t, W_(44, "monthly") - 0.3, W_(44, "monthly"))
            tag_odo(ctx, 1500, y, 340, 120, "₹190", 1.0, ma2, rot=0.04, size=58, sub="A MONTH")
            label(ctx, "BILL DID NOT FALL THE SAME WAY", 1500, y + 120, ma2, 24, AMBER2, 2)
        src_tag(ctx, SRC_T, 1.0)
        ungroup(ctx, aa)
    ctx.restore()
ev(L(38) - 0.2, "riser", 0.3); ev(L(38) + 0.5, "pop", 0.35); ev(L(38) + 0.8, "pop", 0.35)
ev(L(39) - 0.2, "draw", 0.35); ev(L(39) + 0.1, "bus", 0.35)
ev(L(40) - 0.2, "whoosh", 0.3); ev(W_(40, "fifty") - 0.5, "sitespop", 0.35); ev(W_(40, "sixty") - 0.5, "blip", 0.4); ev(W_(40, "villages") - 0.3, "draw", 0.3)
ev(L(41) - 0.2, "whoosh", 0.3); ev(W_(41, "spectrum") - 0.05, "thud", 0.55); SHAKE.append((W_(41, "spectrum"), 0.4)); ev(W_(41, "towers") - 0.3, "build", 0.4)
ev(L(42) - 0.3, "pop", 0.3); ev(W_(42, "bigger") - 0.2, "fill", 0.45)
ev(L(43) - 0.3, "whoosh", 0.3); ev(W_(43, "one") - 0.3, "pop", 0.4)
ev(W_(44, "fell") - 0.3, "fall", 0.4); ev(W_(44, "monthly") - 0.3, "pop", 0.4); ev(W_(44, "because") - 0.3, "fill", 0.4)

# =========================================================== I  recap (45-49)
def scene_recap(ctx, t):
    t45, t46 = L(45), L(46)
    ctx.save(); cam(ctx, t, [(t45 - 0.4, 1.04, 960, 560), (t46, 1.0, 960, 540), (LE(49) + 0.6, 1.02, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Let us put it together", 300, t, t45 - 0.2, 64, WHITE, hi={4}, a=1 - P(t, t46 - 0.3, t46))
    cards = (("₹269 TO ₹6.95", "The price of one gigabyte, 2014 to 2026", 46),
             ("A BUS WITH BIG FIXED COSTS", "More riders mean a lower price for each seat", 47),
             ("4G, CHEAP PHONES, COMPETITION", "Brought hundreds of millions of riders on board", 48),
             ("61 AGAINST 156", "Connections per 100 people: villages and cities", 49))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 300 + k * 440; y = 590
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 290, 400, 580, 1.0, r=26, accent=AMBER)
        if k == 0:
            price_tag(ctx, x - 20, y - 160, 250, 90, "₹269", 0.35, col=MUTED, rot=-0.06, size=46)
            price_tag(ctx, x + 30, y - 40, 190, 72, "₹6.95", 1.0, col=AMBER, rot=0.05, size=38)
        elif k == 1:
            bus(ctx, x, y + 10, 320, 1.0, riders=0.9, board="", t=t)
            for j, col in enumerate((hexc("C9D2DE"), hexc("7FA8F0"), AMBER)):
                weight(ctx, x - 85 + j * 80, y + 10 - 39 * 3.2 - 2, 70, 44, "", col)
        elif k == 2:
            tower(ctx, x - 110, y + 20, 200, 1.0, t, waves=1.0)
            mini_phone(ctx, x, y - 40, 80, 1.0)
            for j in range(3):
                hh = 110 - j * 30
                ctx.set_source_rgba(*SLATE[:3], 1); rrect(ctx, x + 70 + j * 40, y + 20 - hh, 30, hh, 6); ctx.fill()
            arrow(ctx, x + 60, y - 120, x + 160, y - 50, 1.0, CORAL, 4, 12, curve=0.2)
        else:
            for j, (n, col) in enumerate(((6.13, DATA), (15.585, AMBER))):
                hh = n * 14
                ctx.set_source_rgba(*col[:3], 1); rrect(ctx, x - 70 + j * 100, y + 20 - hh, 60, hh, 8); ctx.fill()
                font(ctx, 20, "Black"); text(ctx, ("VILLAGES", "CITIES")[j], x - 40 + j * 100, y + 50, A_(MUTED, 1), align="center")
        font(ctx, 30, "Black"); lines_in(ctx, big, x, y + 130, 360, 36, A_(AMBER2, 1))
        font(ctx, 23, "Bold"); lines_in(ctx, small, x, y + 200, 350, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
    src_tag(ctx, SRC_T, P(t, L(46) - 0.3, L(46)) * (1 - P(t, L(47) - 0.3, L(47))))
ev(L(45) - 0.3, "riser", 0.35)
for _l in (46, 47, 48, 49): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== J  take-away (50-51)
def scene_take(ctx, t):
    t50, t51 = L(50), L(51)
    ha = P(t, t50 - 0.1, t50 + 0.3) * (1 - P(t, t51 - 0.4, t51))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t50 - 0.5, 1.0, 960, 540), (t51, 1.02, 960, 540)], wob=0.4)
        room(ctx, floor=False)
        headline(ctx, "One thing to take with you", 540, t, t50, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t51 - 0.2, t51 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t51 - 0.2, 1.1, 700, 480), (W_(51, "share"), 1.0, 900, 520), (W_(51, "fastest"), 0.94, 960, 540), (LE(51) + 1, 0.92, 960, 540)], wob=0.3)
        group(ctx)
        morning(ctx, 1.0, t, ROADY, sun=1.0 + 0.4 * P(t, W_(51, "fastest"), LE(51)), speed=160)
        rid = P(t, W_(51, "share") - 0.2, LE(51), LIN)
        bus(ctx, 700, ROADY, 1000, 1.0, riders=mix(0.1, 1.0, rid), wheel=t * 4, board="ROUTE: DATA", lights=1.0, t=t)
        roof = ROADY - 390
        for k, (lab, col) in enumerate((("TOWERS", hexc("C9D2DE")), ("CABLES", hexc("7FA8F0")), ("SPECTRUM", AMBER), ("ENGINEERS", hexc("8EDB7C")))):
            weight(ctx, 700 - 330 + k * 205, roof - 4, 190, 100, lab, col, 1.0)
        chip(ctx, "COSTS A LOT TO BUILD", 700, roof - 170, P(t, W_(51, "build") - 0.3, W_(51, "build")), col=AMBER, size=36, fill=0.9, tcol=INK)
        chip(ctx, "VERY LITTLE TO SHARE", 1540, 330, P(t, W_(51, "share") - 0.3, W_(51, "share")), col=DATA, size=36, fill=0.9, tcol=INK)
        label(ctx, "THE PRICE FALLS FASTEST", 1540, 430, P(t, W_(51, "fastest") - 0.3, W_(51, "fastest")), 34, WHITE, 3)
        label(ctx, "WHEN THE MOST PEOPLE USE IT", 1540, 480, P(t, W_(51, "most") - 0.3, W_(51, "most")), 34, AMBER2, 3)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(50) - 0.3, "riser", 0.4); ev(L(51) - 0.1, "bus", 0.4); ev(W_(51, "build") - 0.3, "thud", 0.45); ev(W_(51, "share") - 0.3, "boarding", 0.4)
ev(W_(51, "fastest") - 0.3, "chime", 0.45); ev(W_(51, "most") - 0.3, "busbell", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(51) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Economic Survey 2025-26, TRAI (Jul-Sep 2026), DoT and PIB. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(51) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(51) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.5, scene_bus, "busdoor", 1.0), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.6, scene_cheap, "signal", 1.0),
    (L(20) - 0.6, scene_why, "signal", 1.0), (L(31) - 0.4, scene_5g, "whip", 0.4), (L(34) - 0.6, scene_changed, "signal", 1.0),
    (L(38) - 0.4, scene_mind, "iris", 0.7), (L(45) - 0.4, scene_recap, "zoom", 0.6), (L(50) - 0.5, scene_take, "focus", 0.8),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The bus"), (L(9), "Three questions"), (L(11), "How cheap"),
            (L(20), "Why the price fell"), (L(34), "What cheap data changed"),
            (L(45), "Recap"), (L(50), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(51) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(20)), (L(20), L(34)), (L(34), L(45))]
QLAB = ("HOW CHEAP", "WHY", "WHAT CHANGED")
TRACK_END = L(45)
TRACK_HIDE = [(L(11) - 0.6, L(12) + 0.2), (L(20) - 0.6, L(21) + 0.1), (L(34) - 0.6, L(35) + 0.1)]
LEAKS = [L(4) - 0.5, L(20) - 0.6, L(31) - 0.4, L(45) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(45), L(45) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "two"), W_(13, "six", 1), W_(16, "sixty"), W_(17, "twenty", 2), W_(19, "thirteen"), W_(19, "thirty"), W_(32, "five"), W_(43, "one")]
AUD = dict(drops=[L(2) - 0.4, W_(14, "forty") - 0.5, W_(18, "five") - 0.5, W_(32, "five") - 0.5, W_(40, "sixty") - 0.5],
           progB=[(L(20), L(34))], progC=L(34), intro=L(4),
           beat=[(L(5), L(9) - 0.4), (L(12) + 0.4, L(20) - 0.4), (L(21), L(31) - 0.4), (L(35), L(45) - 0.4), (L(46), L(50) - 0.4)],
           bass0=L(4) + 0.4, take=L(50),
           arp=[(L(4) + 0.4, L(9) - 0.4), (L(26), L(31) - 0.4), (LE(51) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(46) + 0.2], outro=LE(51) + 0.9)
