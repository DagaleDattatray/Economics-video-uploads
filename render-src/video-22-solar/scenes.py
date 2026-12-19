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

from obj7 import light_leak
from obj18 import SCy
from obj22 import *
from obj20 import price_tag
from obj17 import gavel

SRC_NOV = "Source: PIB, 13 Nov 2026 (Ministry of New and Renewable Energy)"
SRC_AUG = "Source: PIB, 2 Aug 2026 (Ministry of New and Renewable Energy)"
SRC_PWR = "Source: PIB, 13 Aug 2026 (Ministry of Power)"
GREY = hexc("9AA4B5")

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
def sun_moon_pair(ctx, x, y, a, ok_day, ok_night, p=1.0):
    sun(ctx, x - 70, y, 26, a, rays=0.8); moon(ctx, x + 70, y, 26, a)
    if ok_day > 0 and a > 0.02: tick_mark(ctx, x - 70, y + 62, 34, ok_day * p * a, GREEN)
    if ok_night > 0 and a > 0.02: tick_mark(ctx, x + 70, y + 62, 34, ok_night * p * a, GREEN)
def unit_grid(ctx, x, y, cell, n_hi, p, col_lo, col_hi, a=1.0, gap=6, from_end=False):
    """10 x 10 squares (units, not people); n_hi squares coloured, filling in order"""
    if a <= 0: return
    for k in range(100):
        r, c = divmod(k, 10)
        q = clamp(p * 1.25 * 100 / 100 - k / 125) if p < 1 else 1.0
        q = clamp((p * 120 - k) / 20)
        if q <= 0: continue
        hi = (k >= 100 - n_hi) if from_end else (k < n_hi)
        col = col_hi if hi else col_lo
        sz = cell * mix(0.4, 1.0, eo3(q))
        cx_ = x + c * (cell + gap) + cell / 2; cy_ = y + r * (cell + gap) + cell / 2
        ctx.set_source_rgba(*col[:3], a * q); rrect(ctx, cx_ - sz / 2, cy_ - sz / 2, sz, sz, cell * 0.18); ctx.fill()
def group(ctx):
    ctx.push_group()
def ungroup(ctx, a):
    ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(a))

# =========================================================== A  hook (0-4)
def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 600), (t1, 1.0, 960, 560), (t2, 1.0, 960, 540), (t2 + 1.4, 1.04, 960, 520), (t3, 1.0, 960, 540)], wob=0.4)
    a = 1 - P(t, t3 - 0.4, t3)
    if a > 0:
        group(ctx)
        sun(ctx, 1640, 300, 56, 1.0, t, rays=1.0)
        ground(ctx, 640, 1.0, hexc("2A2418"))
        grow = mix(3 / 175, 1.0, P(t, t1 - 0.2, LE(1) + 0.4, eio))
        panel_field(ctx, 220, 1700, 680, 930, 4, 10, grow * 40 / 40 if t > 0.2 else 0, 1.0, t)
        # numbers
        sh = P(t, t2 - 0.3, t2 + 0.4, eio)
        xn = mix(960, 1240, sh)
        if t < t1 - 0.1:
            odometer(ctx, "3", 960, 440, 190, AMBER2, P(t, W_(0, "three") - 0.4, W_(0, "three") + 0.4))
            chip(ctx, "2014", 960, 250, P(t, 0.2, 0.6), size=30)
        else:
            odometer(ctx, "175", xn, 440, mix(190, 150, sh), AMBER2, P(t, W_(1, "hundred") - 0.5, W_(1, "five") + 0.4))
            chip(ctx, "OCT 2026", xn, 250, P(t, t1 - 0.1, t1 + 0.3), size=30)
        font(ctx, 28, "Black"); text(ctx, "GIGAWATTS OF SOLAR", xn if t >= t1 - 0.1 else 960, 500, A_(WHITE, P(t, W_(0, "gigawatts") - 0.3, W_(0, "gigawatts") + 0.2)), align="center", spacing=3)
        if sh > 0:
            odometer(ctx, "3", 620, 440, 110, MUTED, sh)
            chip(ctx, "2014", 620, 250, sh, size=30, col=SLATE, tcol=WHITE)
            arrow(ctx, 720, 400, 1060, 400, P(t, t2, t2 + 0.6), AMBER, lw=8, head=24, curve=-0.25)
            slam(ctx, "NEARLY 60 TIMES", 890, 330, t, W_(2, "sixty") - 0.25, 48, AMBER2)
            font(ctx, 24, "Bold"); text(ctx, "IN ABOUT 12 YEARS", 890, 572, A_(WHITE, P(t, W_(2, "twelve") - 0.3, W_(2, "twelve"))), align="center", spacing=3)
        ungroup(ctx, a)
    # coal
    ca = P(t, t3 - 0.3, t3 + 0.3)
    if ca > 0:
        ground(ctx, 860, ca)
        coal_plant(ctx, 560, 860, 620, ca, t, smoke=1.0)
        for k in range(7):
            coal_lump(ctx, 330 + k * 46 + (k % 2) * 10, 860 - 18 - (k % 3) * 6, 46, ca * P(t, t3 + k * 0.06, t3 + 0.3 + k * 0.06), rot=k * 0.7)
        unit_grid(ctx, 1080, 300, 46, 72, P(t, t3, W_(3, "hundred") + 0.5), AMBER, GREY, ca, gap=6)
        font(ctx, 30, "Black"); text(ctx, "MORE THAN 70 OF EVERY 100 UNITS", 1340, 880, A_(WHITE, ca * P(t, W_(3, "seventy") - 0.3, W_(3, "seventy"))), align="center", spacing=2)
        font(ctx, 20, "Bold"); text(ctx, "EACH SQUARE = 1 OF EVERY 100 UNITS MADE", 1340, 285, A_(MUTED, ca * P(t, t3 + 0.3, t3 + 0.8)), align="center", spacing=2)
        font(ctx, 30, "Black"); text(ctx, "STILL COME FROM COAL", 1340, 926, A_(GREY, ca * P(t, W_(3, "coal") - 0.3, W_(3, "coal"))), align="center", spacing=3)
    ctx.restore()
    if t > t4 - 0.3:
        b = P(t, t4 - 0.3, t4)
        dim(ctx, b); bubble(ctx, 110, 470, 1700, 150, b)
        headline(ctx, "So how did solar grow so fast, and why has it not replaced coal?", 555, t, t4 - 0.1, 46, WHITE, hi={3, 6, 13}, a=b)
    src_tag(ctx, SRC_NOV, P(t, 0.4, 1.0) * (1 - P(t, t3 - 0.4, t3)))
    src_tag(ctx, SRC_PWR, P(t, t3, t3 + 0.4) * (1 - P(t, t4 - 0.4, t4)))
ev(0.1, "riser", 0.3); ev(W_(0, "three") - 0.4, "tick", 0.4); ev(L(1) - 0.2, "panelclick", 0.4); ev(L(1), "build", 0.3)
ev(W_(2, "sixty") - 0.25, "impact", 0.7); SHAKE.append((W_(2, "sixty") - 0.2, 0.6)); ev(L(3) - 0.2, "whoosh", 0.4); ev(L(3) + 0.2, "hum", 0.4)
ev(L(3) + 0.1, "fill", 0.3); ev(L(4) - 0.3, "swish", 0.4)

# =========================================================== B  two ways to cook (5-8)
def scene_cook(ctx, t):
    t5, t6, t7, t8, t9 = L(5), L(6), L(7), L(8), L(9)
    ctx.save(); cam(ctx, t, [(t5 - 0.6, 1.06, 960, 560), (t6 - 0.2, 1.0, 960, 540), (t6 + 0.6, 1.08, 700, 560), (t7 - 0.3, 1.08, 700, 560),
                             (t7 + 0.5, 1.08, 1220, 560), (t8 - 0.3, 1.05, 1220, 560), (t8 + 0.4, 1.0, 960, 540)], wob=0.4)
    ha = P(t, t5 - 0.2, t5 + 0.3) * (1 - P(t, t6 - 0.3, t6))
    if ha > 0: headline(ctx, "Picture two ways to cook", 270, t, t5, 70, WHITE, hi={3, 4}, a=ha)
    # counter
    ctx.set_source_rgba(*hexc("3A2E24")[:3], 1); ctx.rectangle(-300, 800, W + 600, 34); ctx.fill()
    ctx.set_source_rgba(*hexc("1C1612")[:3], 1); ctx.rectangle(-300, 834, W + 600, 400); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.1); ctx.rectangle(958, 330, 4, 470); ctx.fill()
    swap1 = P(t, W_(8, "coal") - 0.3, W_(8, "coal") + 0.4); swap2 = P(t, W_(8, "solar") - 0.3, W_(8, "solar") + 0.4)
    # left: gas stove
    la = P(t, t6 - 0.4, t6 + 0.2)
    if la > 0:
        fire = P(t, W_(6, "gas") - 0.1, W_(6, "gas") + 0.2)
        ctx.save(); ctx.translate(0, (1 - la) * 60)
        gas_stove(ctx, 650, 800, 420, la * (1 - swap1), fire, t)
        coal_plant(ctx, 640, 800, 380, la * swap1, t, smoke=1.0)
        for k in range(3):
            q = P(t, W_(6, "cylinders") - 0.6 + k * 0.18, W_(6, "cylinders") - 0.3 + k * 0.18, eback)
            ctx.save(); ctx.translate(250 + k * 76, 800); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-(250 + k * 76), -800)
            cylinder(ctx, 250 + k * 76, 800, 140, la * (1 - swap1))
            ctx.restore()
            coal_lump(ctx, 250 + k * 76, 800 - 24, 52, la * swap1 * clamp(q), rot=k)
        ctx.restore()
        font(ctx, 22, "Bold"); text(ctx, "KEEP BUYING", 326, 612, A_(MUTED, la * (1 - swap1) * P(t, W_(6, "cylinders") - 0.4, W_(6, "cylinders"))), align="center", spacing=2)
        chip(ctx, "COAL POWER PLANT" if swap1 > 0.5 else "GAS STOVE", 560, 260, la, size=32, col=GREY if swap1 > 0.5 else AMBER)
        pq = P(t, W_(6, "cheap") - 0.3, W_(6, "cheap") + 0.2, eback)
        if pq > 0: price_tag(ctx, 640, 380, 330, 66, "CHEAP TO BUY", la * clamp(pq), GREEN, INK, -0.04 * (1 - clamp(pq)), 28, False)
        sun_moon_pair(ctx, 650, 490, la * (1 - swap1) * P(t, W_(6, "day") - 0.3, W_(6, "day")), P(t, W_(6, "day") - 0.1, W_(6, "day") + 0.3), P(t, W_(6, "night") - 0.1, W_(6, "night") + 0.3))
        font(ctx, 22, "Bold"); text(ctx, "COOKS ANY TIME", 650, 600, A_(WHITE, la * (1 - swap1) * P(t, W_(6, "any") - 0.3, W_(6, "any"))), align="center", spacing=2)
    # right: solar cooker
    ra = P(t, t7 - 0.4, t7 + 0.2)
    if ra > 0:
        sunk = P(t, W_(7, "only") - 0.2, W_(7, "out") + 0.3, eio)
        sx, sy = 1660, mix(330, 700, sunk)
        ctx.save(); ctx.rectangle(960, 0, 1200, 800); ctx.clip()
        sun(ctx, sx, sy, 54, ra * (1 - sunk), t, rays=1 - sunk)
        moon(ctx, 1660, 330, 34, ra * P(t, W_(7, "out") - 0.2, W_(7, "out") + 0.4))
        ctx.restore()
        back = 1 - P(t, W_(7, "out") + 0.6, t8)
        ctx.save(); ctx.translate(0, (1 - ra) * 60)
        solar_cooker(ctx, 1300, 800, 330, ra * (1 - swap2), (1 - sunk * back) * P(t, W_(7, "sunlight") - 0.3, W_(7, "sunlight") + 0.2), t)
        for k in range(3):
            solar_panel(ctx, 1160 + k * 140, 800, 130, ra * swap2 * P(t, W_(8, "solar") - 0.2 + k * 0.1, W_(8, "solar") + 0.2 + k * 0.1))
        ctx.restore()
        chip(ctx, "SOLAR POWER PLANT" if swap2 > 0.5 else "SOLAR COOKER", 1360, 260, ra, size=32)
        pq = P(t, W_(7, "costs") - 0.3, W_(7, "costs") + 0.2, eback)
        if pq > 0: price_tag(ctx, 1260, 380, 420, 66, "COSTS MORE TO SET UP", ra * clamp(pq), CORAL, INK, -0.04 * (1 - clamp(pq)), 28, False)
        font(ctx, 24, "Black"); text(ctx, "FUEL: FREE", 1660, 440, A_(AMBER2, ra * P(t, W_(7, "free") - 0.3, W_(7, "free")) * (1 - sunk)), align="center", spacing=2)
        oa = ra * P(t, W_(7, "only") - 0.3, W_(7, "only"))
        if oa > 0:
            font(ctx, 24, "Black"); text(ctx, "ONLY WHEN THE SUN IS OUT", 1360, 900, A_(WHITE, oa), align="center", spacing=2)
    # mapping line
    ma = P(t, W_(8, "like") - 0.3, W_(8, "like"))
    if ma > 0:
        font(ctx, 24, "Black"); text(ctx, "WORKS DAY AND NIGHT", 560, 900, A_(WHITE, ma * 0.9), align="center", spacing=2)
    ctx.restore()
ev(L(6) - 0.2, "slide", 0.3); ev(W_(6, "gas") - 0.1, "ignite", 0.6); ev(W_(6, "cheap") - 0.3, "pop", 0.45); ev(W_(6, "cylinders") - 0.6, "clank", 0.35)
ev(W_(6, "day") - 0.1, "ding", 0.25); ev(L(7) - 0.2, "slide", 0.3); ev(W_(7, "costs") - 0.3, "pop", 0.45); ev(W_(7, "sunlight") - 0.3, "sunrise", 0.5)
ev(W_(7, "only") - 0.2, "sunset", 0.4); ev(W_(7, "out"), "crickets", 0.3); ev(W_(8, "coal") - 0.3, "swish", 0.4); ev(W_(8, "solar") - 0.3, "panelclick", 0.45)

# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9, t10, t11 = L(9), L(10), L(11)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (t11, 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 250, t, t9 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW BIG IS IT?", "big"), ("WHY SO CHEAP?", "cheap"), ("WHY DOES COAL STILL MATTER?", "coal"))):
        q = P(t, W_(10, w_) - 0.3, W_(10, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0: panel_field(ctx, x - 180, x + 180, y - 90, y + 40, 3, 4, 1.0, 1.0, t)
        elif k == 1:
            price_tag(ctx, x, y - 60, 240, 80, "₹18", 1.0, AMBER, INK, -0.1, 40)
            arrow(ctx, x + 140, y - 140, x + 140, y + 40, 1.0, CORAL, lw=8, head=22)
        else:
            coal_plant(ctx, x - 10, y + 40, 260, 1.0, t)
            for j in range(4): coal_lump(ctx, x - 130 + j * 40, y + 28, 34, 1.0, rot=j)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("big", "cheap", "coal"): ev(W_(10, _w) - 0.3, "pop", 0.5)

# =========================================================== D  how big (11-15)
def scene_big(ctx, t):
    t11, t12, t13, t14, t15, t16 = (L(i) for i in range(11, 17))
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.0, 960, 540), (t12, 1.0, 960, 540), (W_(12, "gigawatt"), 1.0, 960, 540), (t13 - 0.3, 1.05, 960, 560),
                             (t13 + 0.4, 1.0, 960, 540), (t15 - 0.3, 1.0, 960, 540), (t15 + 0.5, 1.02, 960, 560), (t16, 1.0, 960, 540)], wob=0.4)
    q_heading(ctx, t, t11, t12, 1, "How big has it become?")
    # bulbs
    ba = win(t, t12, t13 + 0.1)
    if ba > 0:
        gw = W_(12, "gigawatt")
        one = P(t, W_(12, "watts") - 0.3, W_(12, "watts") + 0.2)
        cols, rows = 20, 7
        for r in range(rows):
            for c in range(cols):
                x = 380 + c * 61; y = 360 + r * 66
                d = math.hypot(c - 9.5, (r - 3) * 1.6)
                on = P(t, gw + d * 0.06, gw + 0.3 + d * 0.06)
                first = (r == 3 and c == 10)
                if first:
                    sh_ = P(t, gw - 0.7, gw - 0.1, eio)
                    bulb(ctx, mix(960, x, sh_), mix(560, y, sh_), mix(170, 40, sh_), ba, on=max(on, one))
                    if sh_ < 1: font(ctx, 30, "Black"); text(ctx, "ONE SMALL BULB: A FEW WATTS", 960, 790, A_(WHITE, ba * one * (1 - sh_)), align="center", spacing=3)
                else:
                    bulb(ctx, x, y, 40, ba * P(t, gw - 0.6, gw), on=on)
        font(ctx, 44, "Black"); rtext(ctx, "1 GIGAWATT = 100 CRORE WATTS", 960, 870, A_(WHITE, ba * P(t, W_(12, "hundred") - 0.3, W_(12, "hundred"))), align="center")
        font(ctx, 26, "Bold"); text(ctx, "ENOUGH TO LIGHT ABOUT 11 CRORE SMALL LED BULBS AT ONCE", 960, 925, A_(AMBER2, ba * P(t, W_(12, "eleven") - 0.3, W_(12, "eleven"))), align="center", spacing=2)
    # 175 GW and 560 GW
    ca = win(t, t13, t15 + 0.1)
    if ca > 0:
        sh = P(t, t14 - 0.3, t14 + 0.4, eio)
        ground(ctx, 640, ca * (1 - sh), hexc("2A2418"))
        panel_field(ctx, 300, 1620, 680, 900, 3, 9, P(t, t13 - 0.2, t13 + 1.5), ca * (1 - sh), t)
        odometer(ctx, "175", mix(960, 620, sh), mix(470, 420, sh), mix(170, 130, sh), AMBER2, P(t, W_(13, "hundred") - 0.5, W_(13, "five") + 0.4))
        font(ctx, 26, "Black"); text(ctx, "GW OF SOLAR", mix(960, 620, sh), mix(530, 470, sh), A_(WHITE, ca), align="center", spacing=3)
        chip(ctx, "END OF OCT 2026", mix(960, 620, sh), mix(300, 270, sh), ca, size=26)
        if sh > 0:
            odometer(ctx, "560", 1300, 420, 130, WHITE, P(t, W_(14, "five") - 0.4, W_(14, "sixty") + 0.4))
            font(ctx, 26, "Black"); text(ctx, "GW, ALL POWER PLANTS", 1300, 470, A_(WHITE, ca * sh), align="center", spacing=3)
            x0, x1, y = 260, 1660, 640
            g = P(t, t14, t14 + 0.8, eio)
            ctx.set_source_rgba(*SLATE[:3], 0.8 * ca * sh); rrect(ctx, x0, y, (x1 - x0) * g, 110, 14); ctx.fill()
            sf = P(t, t14 + 0.6, t14 + 1.4, eio) * 175 / 560
            ctx.set_source_rgba(*AMBER[:3], ca * sh); rrect(ctx, x0, y, (x1 - x0) * sf, 110, 14); ctx.fill()
            font(ctx, 30, "Black"); text(ctx, "SOLAR", x0 + 24, y + 66, A_(INK, ca * P(t, t14 + 1.2, t14 + 1.5)), spacing=2)
            text(ctx, "EVERYTHING ELSE", x1 - 24, y + 66, A_(WHITE, ca * P(t, t14 + 1.2, t14 + 1.5)), align="right", spacing=2)
            font(ctx, 24, "Bold"); text(ctx, "ABOUT 31 OF EVERY 100 GW", x0 + (x1 - x0) * 175 / 560 / 2, y + 160, A_(AMBER2, ca * P(t, t14 + 1.4, t14 + 1.8)), align="center", spacing=2)
    # 55 of 100
    na = win(t, t15, t16 + 0.4)
    if na > 0:
        unit_grid(ctx, 270, 330, 50, 55, P(t, t15, W_(15, "hundred") + 0.6), hexc("33466A"), GREEN, na, gap=6)
        font(ctx, 40, "Black"); text(ctx, "55 OF EVERY 100 GW", 1290, 400, A_(WHITE, na * P(t, W_(15, "fifty") - 0.3, W_(15, "fifty"))), align="center", spacing=1)
        font(ctx, 26, "Bold"); text(ctx, "DO NOT BURN COAL, OIL OR GAS", 1290, 452, A_(GREEN, na * P(t, W_(15, "burn") - 0.3, W_(15, "burn"))), align="center", spacing=3)
        for k, (w_, lab) in enumerate((("solar", "SOLAR"), ("wind", "WIND"), ("water", "WATER"), ("nuclear", "NUCLEAR"))):
            q = P(t, W_(15, w_) - 0.3, W_(15, w_) + 0.2, eback)
            if q <= 0: continue
            x = 1020 + k * 180; y = 640
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 75, y - 100, 150, 220, na, r=18)
            if k == 0: sun(ctx, x, y - 20, 30, na, t, rays=1)
            elif k == 1: wind_turbine(ctx, x, y + 40, 120, na, t)
            elif k == 2: water_drop(ctx, x, y - 20, 70, na)
            else: atom(ctx, x, y - 20, 90, na, t)
            font(ctx, 20, "Black"); text(ctx, lab, x, y + 90, A_(WHITE, na), align="center", spacing=2)
            ctx.restore()
    ctx.restore()
    src_tag(ctx, SRC_NOV, P(t, t13, t13 + 0.4) * (1 - P(t, t16 - 0.3, t16)))
ev(W_(12, "watts") - 0.2, "ding", 0.3); ev(W_(12, "gigawatt") - 0.1, "lightson", 0.5); ev(W_(12, "gigawatt") + 0.2, "riser", 0.3)
ev(L(13) - 0.2, "panelclick", 0.4); ev(W_(13, "hundred") - 0.5, "tick", 0.4); ev(L(14) - 0.1, "slide", 0.4); ev(L(14) + 0.6, "fill", 0.3)
ev(L(15) - 0.1, "fill", 0.35)
for _w in ("solar", "wind", "water", "nuclear"): ev(W_(15, _w) - 0.3, "pop", 0.4)

# =========================================================== E  rooftops (16-19)
ROOFS = [(330, 150, "HOME"), (620, 210, "SHOP"), (1000, 290, "FACTORY"), (1380, 180, "HOME"), (1640, 140, "HOME")]
def scene_roof(ctx, t):
    t16, t17, t18, t19, t20 = (L(i) for i in range(16, 21))
    ctx.save(); cam(ctx, t, [(t16 - 0.4, 1.0, 960, 540), (t17, 1.0, 960, 540), (t18 - 0.3, 1.04, 960, 560), (t18 + 0.5, 1.0, 960, 540), (t19, 1.0, 960, 540), (t20, 1.03, 960, 540)], wob=0.4)
    ra = 1 - P(t, t18 - 0.3, t18 + 0.2)
    if ra > 0:
        dp = P(t, t16 - 0.3, t16 + 0.5) * (1 - P(t, t17 - 0.6, t17 - 0.3))
        if dp > 0:
            ground(ctx, 640, dp, hexc("2A2418"))
            panel_field(ctx, 300, 1620, 680, 900, 3, 9, 1.0, dp, t)
            font(ctx, 26, "Black"); text(ctx, "BIG SOLAR PARK IN THE DESERT", 960, 330, A_(WHITE, dp), align="center", spacing=3)
            cross_mark(ctx, 960, 450, 70, P(t, W_(16, "only") - 0.2, W_(16, "only") + 0.3) * dp)
        ca = P(t, t17 - 0.35, t17 + 0.1)
        if ca > 0:
            ground(ctx, 860, ca * ra)
            for k, (x, s, lab) in enumerate(ROOFS):
                q = P(t, W_(17, "rooftops") - 0.2 + k * 0.15, W_(17, "rooftops") + 0.5 + k * 0.15)
                ctx.save(); ctx.translate(0, (1 - ca) * 80)
                rooftop(ctx, x, 860, s, ca * ra, pp=q)
                ctx.restore()
                font(ctx, 20, "Bold"); text(ctx, lab, x, 905, A_(MUTED, ca * ra), align="center", spacing=3)
            odometer(ctx, "28", 960, 420, 150, AMBER2, P(t, W_(17, "twenty", 2) - 0.4, W_(17, "eight") + 0.3))
            font(ctx, 26, "Black"); text(ctx, "GW OF PANELS ON ROOFTOPS", 960, 476, A_(WHITE, ca * ra * P(t, W_(17, "twenty", 2), W_(17, "eight"))), align="center", spacing=3)
            chip(ctx, "BY JUNE 2026", 960, 270, ca * ra * P(t, t17, t17 + 0.4), size=26)
    # 65 lakh homes
    ha = P(t, t18 - 0.3, t18 + 0.3) * (1 - P(t, t19 - 0.3, t19 + 0.1))
    if ha > 0:
        for r in range(4):
            for c in range(12):
                k = r * 12 + c
                x = 300 + c * 120; y = 640 + r * 90
                q = P(t, t18 + k * 0.03, t18 + 0.4 + k * 0.03)
                rooftop(ctx, x, y, 56, ha * clamp(q * 2), pp=P(t, W_(18, "panels") - 0.3 + k * 0.02, W_(18, "panels") + 0.2 + k * 0.02))
        odometer(ctx, "65", 800, 440, 150, AMBER2, P(t, W_(18, "sixty") - 0.4, W_(18, "five") + 0.3))
        font(ctx, 52, "Black"); text(ctx, "LAKH HOMES", 905, 438, A_(WHITE, ha * P(t, W_(18, "lakh") - 0.3, W_(18, "lakh"))), align="left", spacing=2)
        chip(ctx, "PM SURYA GHAR SCHEME, BY EARLY NOV 2026", 960, 270, ha * P(t, W_(18, "Surya") - 0.4, W_(18, "Surya")), size=26)
    # one home, use and sell
    oa = P(t, t19 - 0.2, t19 + 0.4)
    if oa > 0:
        ground(ctx, 860, oa)
        sun(ctx, 360, 330, 50, oa, t)
        rooftop(ctx, 480, 860, 300, oa, pp=1.0, lit=P(t, W_(19, "home") - 0.3, W_(19, "home")))
        pylon(ctx, 1320, 860, 380, oa); pylon(ctx, 1640, 860, 380, oa)
        ctx.set_source_rgba(*hexc("8C9AB3")[:3], oa); ctx.set_line_width(3)
        ctx.move_to(700, 620); ctx.curve_to(900, 650, 1100, 520, 1320 - 84, 860 - 312); ctx.stroke()
        ctx.move_to(1320 + 84, 860 - 312); ctx.curve_to(1450, 580, 1520, 580, 1640 - 84, 860 - 312); ctx.stroke()
        gp = P(t, W_(19, "send") - 0.3, LE(19))
        if gp > 0:
            for k in range(6):
                u = ((t * 0.5) + k / 6) % 1
                bx = (1 - u) ** 3 * 700 + 3 * (1 - u) ** 2 * u * 900 + 3 * (1 - u) * u ** 2 * 1100 + u ** 3 * 1236
                by = (1 - u) ** 3 * 620 + 3 * (1 - u) ** 2 * u * 650 + 3 * (1 - u) * u ** 2 * 520 + u ** 3 * 548
                glow(ctx, bx, by, 16, AMBER, 0.8 * gp * oa); ctx.set_source_rgba(*AMBER2[:3], gp * oa); ctx.arc(bx, by, 6, 0, 6.283); ctx.fill()
        font(ctx, 26, "Black"); text(ctx, "USE THE POWER AT HOME", 480, 920, A_(WHITE, oa * P(t, W_(19, "home") - 0.3, W_(19, "home"))), align="center", spacing=2)
        text(ctx, "SEND WHAT IS LEFT TO THE GRID", 1400, 920, A_(AMBER2, oa * gp), align="center", spacing=2)
        font(ctx, 24, "Bold"); text(ctx, "THE SCHEME HELPS PAY FOR PANELS", 960, 290, A_(MUTED, oa * P(t, W_(19, "helps") - 0.3, W_(19, "helps"))), align="center", spacing=3)
    ctx.restore()
    src_tag(ctx, SRC_AUG, P(t, t17, t17 + 0.4) * (1 - P(t, t18 - 0.3, t18)))
    src_tag(ctx, SRC_NOV, P(t, t18, t18 + 0.4) * (1 - P(t, t19 - 0.3, t19)))
ev(W_(16, "only") - 0.2, "error", 0.3); ev(W_(16, "desert") + 0.2, "whoosh", 0.35)
for _k in range(5): ev(W_(17, "rooftops") - 0.2 + _k * 0.15, "panelclick", 0.35)
ev(W_(17, "twenty", 2) - 0.4, "tick", 0.4); ev(L(18) - 0.2, "build", 0.35); ev(W_(18, "sixty") - 0.4, "tick", 0.4)
ev(L(19) - 0.2, "slide", 0.35); ev(W_(19, "send") - 0.3, "hum", 0.45)

# =========================================================== F  why cheap: the price (20-22)
def scene_price(ctx, t):
    t20, t21, t22, t23 = (L(i) for i in range(20, 24))
    ctx.save(); cam(ctx, t, [(t20 - 0.3, 1.0, 960, 540), (t21, 1.0, 960, 540), (t22, 1.0, 960, 560), (W_(22, "record"), 1.06, 1150, 640), (t23, 1.04, 1100, 620)], wob=0.4)
    q_heading(ctx, t, t20, t21, 2, "Why did it get so cheap?")
    ca = P(t, t21 - 0.3, t21 + 0.3)
    if ca > 0:
        base, top = 880, 450
        def yv(v): return base - (base - top) * v / 18
        ctx.set_source_rgba(1, 1, 1, 0.25 * ca); ctx.set_line_width(2); ctx.move_to(300, base); ctx.line_to(1620, base); ctx.stroke()
        font(ctx, 22, "Bold"); text(ctx, "PRICE PER UNIT OF SOLAR POWER", 300, 300, A_(MUTED, ca), spacing=3)
        h1 = P(t, t21, t21 + 0.8, eio)
        ctx.set_source_rgba(*CORAL[:3], ca); rrect(ctx, 520, yv(18 * h1), 220, base - yv(18 * h1), 12); ctx.fill()
        font(ctx, 30, "Black"); text(ctx, "AROUND 2010", 630, base + 50, A_(WHITE, ca), align="center", spacing=2)
        bp_ = P(t, W_(22, "twenty") - 0.3, W_(22, "seventeen") + 0.3, eio)
        if bp_ > 0:
            ctx.set_source_rgba(*GREEN[:3], ca); rrect(ctx, 1150, yv(2.44 * bp_), 220, base - yv(2.44 * bp_), 12); ctx.fill()
            font(ctx, 30, "Black"); text(ctx, "2017", 1260, base + 50, A_(WHITE, ca), align="center", spacing=2)
        # the tag slides down
        mv = P(t, W_(22, "set") - 0.6, W_(22, "low") + 0.2, eio)
        tx = mix(630, 1260, mv); ty = mix(yv(18) - 70, yv(2.44) - 70, mv)
        if mv < 1:
            arrow(ctx, 760, yv(18) - 40, 1140, yv(2.44) - 60, mv, AMBER, lw=6, head=20, curve=0.15, dash=True)
        price_tag(ctx, tx, ty, 260, 84, "₹18" if mv < 0.5 else "₹2.44", ca * P(t, W_(21, "eighteen") - 0.3, W_(21, "eighteen")), AMBER, INK, -0.06 * math.sin(mv * 3.14), 42)
        if t > W_(22, "record") - 0.2:
            stamp(ctx, "RECORD LOW", 1490, 560, t, W_(22, "record") - 0.1, 54, GREEN, rot=-0.12)
        chip(ctx, "BHADLA SOLAR PARK, RAJASTHAN", 1300, 290, ca * P(t, W_(22, "Bhadla") - 0.3, W_(22, "Bhadla")), size=24)
    ctx.restore()
    src_tag(ctx, SRC_AUG, P(t, t21, t21 + 0.4))
ev(L(21) - 0.1, "fill", 0.35); ev(W_(21, "eighteen") - 0.3, "pop", 0.4); ev(W_(22, "twenty") - 0.3, "fill", 0.3)
ev(W_(22, "set") - 0.6, "slide", 0.45); ev(W_(22, "record") - 0.1, "stamp", 0.6)

# =========================================================== G  three things helped (23-28)
def card_box(ctx, x, y, num, lab, a, t):
    panel(ctx, x - 250, y - 270, 500, 540, a, r=26, accent=AMBER)
    font(ctx, 22, "Black"); text(ctx, f"{num}", x - 210, y - 220, A_(AMBER2, a))
    font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 170, 420, 34, A_(WHITE, a))
def scene_reasons(ctx, t):
    t23, t24, t25, t26, t27, t28, t29 = (L(i) for i in range(23, 30))
    ctx.save(); cam(ctx, t, [(t23 - 0.3, 1.0, 960, 540), (t24, 1.0, 960, 540), (t27 + 0.3, 1.0, 960, 540), (t28, 1.0, 960, 540), (t28 + 1.2, 1.04, 960, 560), (t29, 1.0, 960, 540)], wob=0.4)
    headline(ctx, "Three things helped", 250, t, t23 - 0.1, 64, WHITE, hi={0}, a=1 - P(t, t28 - 0.3, t28))
    ca = (1 - win(t, t26, t27 + 0.1)) * (1 - P(t, t28 - 0.3, t28))
    if ca > 0:
        for k, (lab, tk) in enumerate((("PANELS GOT CHEAPER TO MAKE", t24), ("AUCTIONS: LOWEST PRICE WINS", t25), ("SHARED LAND, ROADS AND POWER LINES", t27))):
            q = P(t, tk - 0.3, tk + 0.3, eback)
            if q <= 0: continue
            x = 400 + k * 560; y = 620
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            card_box(ctx, x, y, k + 1, lab, ca, t)
            if k == 0:
                factory(ctx, x - 60, y + 70, 80, ca, t, smoke=1.0, lit=0.5)
                for j in range(4):
                    jp = ((t - tk) * 0.5 + j / 4) % 1
                    solar_panel(ctx, x + 90 + jp * 60, y + 60, 70, ca * (1 - jp) * P(t, tk, tk + 0.5), legs=False)
                tg = P(t, tk + 0.4, tk + 1.6, eio)
                arrow(ctx, x + 170, y - 200, x + 170, y - 200 + 120 * tg, tg, CORAL, lw=7, head=18)
            elif k == 1:
                sw = math.sin(clamp((t - tk - 0.4) * 4, 0, 3.14)) if t > tk + 0.4 else 0
                gavel(ctx, x - 20, y - 40, 170, ca, rot=-0.6 + 0.6 * sw)
                for j in range(3):
                    font(ctx, 22, "Black"); bx = x - 160 + j * 160
                    ctx.set_source_rgba(*mixc(SLATE, AMBER, 1.0 if j == 2 else 0.0)[:3], ca); rrect(ctx, bx - 60, y + 40, 120, 50, 12); ctx.fill()
                    text(ctx, ("HIGH", "LOWER", "LOWEST")[j], bx, y + 74, A_(INK if j == 2 else WHITE, ca), align="center")
            else:
                for j in range(4):
                    panel_field(ctx, x - 200 + (j % 2) * 210, x - 20 + (j % 2) * 210, y - 150 + (j // 2) * 120, y - 80 + (j // 2) * 120, 2, 3, P(t, tk + j * 0.1, tk + 0.4 + j * 0.1), ca, t)
                ctx.set_source_rgba(*hexc("6B7489")[:3], ca); ctx.rectangle(x - 210, y - 30, 420, 14); ctx.fill()
                ctx.set_source_rgba(*AMBER[:3], ca); ctx.set_line_width(3); ctx.move_to(x - 210, y + 70); ctx.line_to(x + 210, y + 70); ctx.stroke()
                font(ctx, 18, "Bold"); text(ctx, "ONE ROAD", x + 200, y - 40, A_(MUTED, ca), align="right", spacing=2)
                text(ctx, "ONE POWER LINE", x + 200, y + 100, A_(AMBER2, ca), align="right", spacing=2)
            ctx.restore()
    # cost per MWh
    da = win(t, t26, t27 + 0.1)
    if da > 0:
        font(ctx, 26, "Bold"); text(ctx, "COST TO PRODUCE POWER FROM LARGE SOLAR PLANTS, 2025", 960, 340, A_(MUTED, da), align="center", spacing=2)
        for k, (lab, v, col, w_) in enumerate((("INDIA", 35, AMBER, "thirty"), ("WORLD AVERAGE", 44, SLATE, "forty"))):
            g = P(t, W_(26, w_) - 0.3, W_(26, w_) + 0.6, eio)
            y = 480 + k * 190; ww = 1100 * v / 44 * g
            ctx.set_source_rgba(*col[:3], da); rrect(ctx, 520, y, ww, 120, 16); ctx.fill()
            font(ctx, 30, "Black"); text(ctx, lab, 490, y + 72, A_(WHITE, da), align="right", spacing=2)
            if g > 0.6: font(ctx, 54, "Black"); text(ctx, f"${v}", 520 + ww - 24, y + 80, A_(INK if k == 0 else WHITE, da * P(g, 0.6, 1.0)), align="right")
        font(ctx, 22, "Bold"); text(ctx, "US DOLLARS PER MEGAWATT HOUR", 960, 900, A_(MUTED, da), align="center", spacing=3)
    # parks
    pa = P(t, t28 - 0.3, t28 + 0.3)
    if pa > 0:
        ground(ctx, 700, pa, hexc("2A2418"))
        for j in range(6):
            panel_field(ctx, 220 + (j % 3) * 500, 680 + (j % 3) * 500, 740 + (j // 3) * 140, 820 + (j // 3) * 140, 2, 4, P(t, t28 + j * 0.1, t28 + 0.6 + j * 0.1), pa, t)
        odometer(ctx, "54", 760, 460, 170, AMBER2, P(t, W_(28, "fifty") - 0.4, W_(28, "four") + 0.3))
        font(ctx, 28, "Black"); text(ctx, "SOLAR PARKS APPROVED", 760, 520, A_(WHITE, pa), align="center", spacing=3)
        chip(ctx, "BY FEB 2026", 760, 290, pa, size=26)
        ba_ = P(t, W_(28, "Bhadla") - 0.3, W_(28, "Bhadla") + 0.2)
        panel(ctx, 1150, 330, 520, 230, ba_ * pa, r=22, accent=AMBER)
        font(ctx, 26, "Black"); text(ctx, "BHADLA ALONE", 1410, 400, A_(MUTED, ba_ * pa), align="center", spacing=3)
        font(ctx, 54, "Black"); text(ctx, "MORE THAN 2 GW", 1410, 490, A_(AMBER2, ba_ * pa), align="center")
    ctx.restore()
    src_tag(ctx, SRC_AUG, P(t, t26, t26 + 0.4))
ev(L(24) - 0.3, "pop", 0.5); ev(L(24) + 0.4, "build", 0.3); ev(L(25) - 0.3, "pop", 0.5); ev(L(25) + 0.5, "knock", 0.6); ev(L(26) - 0.3, "swish", 0.4)
ev(W_(26, "thirty") - 0.3, "fill", 0.35); ev(W_(26, "forty") - 0.3, "fill", 0.35); ev(L(27) - 0.3, "pop", 0.5); ev(L(28) - 0.3, "whoosh", 0.4)
ev(W_(28, "fifty") - 0.4, "tick", 0.4); ev(W_(28, "Bhadla") - 0.3, "pop", 0.45)

# =========================================================== H  making panels, number two (29-30)
def scene_make(ctx, t):
    t29, t30, t31 = L(29), L(30), L(31)
    ctx.save(); cam(ctx, t, [(t29 - 0.4, 1.06, 960, 560), (t29 + 0.5, 1.0, 960, 540), (t30 - 0.3, 1.0, 960, 540), (t30 + 0.4, 1.0, 960, 540), (t31, 1.04, 960, 560)], wob=0.4)
    ma = 1 - P(t, t30 - 0.3, t30 + 0.2)
    if ma > 0:
        font(ctx, 28, "Black"); text(ctx, "FACTORY CAPACITY TO MAKE SOLAR MODULES IN INDIA", 960, 280, A_(WHITE, ma), align="center", spacing=2)
        base = 860
        for k, (yr, v, w_) in enumerate((("2014", 2, "fourteen"), ("MARCH 2026", 172, "seventy"))):
            g = P(t, W_(29, w_) - 0.4, W_(29, w_) + 1.4, eio)
            x = 620 + k * 680
            n = max(1, int(round(v / 172 * 18 * g))) if g > 0 else 0
            for j in range(n):
                solar_panel(ctx, x, base - j * 26, 210, ma, legs=False, tilt=0.3)
            font(ctx, 30, "Black"); text(ctx, yr, x, base + 50, A_(WHITE, ma), align="center", spacing=2)
            odometer(ctx, f"{v} GW", x + (170 if k == 0 else -260), base - (80 if k == 0 else 360), 70, AMBER2 if k else MUTED, P(t, W_(29, w_) - 0.3, W_(29, w_) + 0.6))
        font(ctx, 20, "Bold"); text(ctx, "ONE PANEL = ABOUT 10 GW", 1700, 930, A_(MUTED, ma * P(t, W_(29, "seventy"), W_(29, "seventy") + 0.5)), align="right", spacing=2)
    na = P(t, t30 - 0.2, t30 + 0.4)
    if na > 0:
        odometer(ctx, "+37 GW", 960, 400, 130, AMBER2, P(t, W_(30, "thirty") - 0.4, W_(30, "seven") + 0.3))
        font(ctx, 26, "Black"); text(ctx, "OF SOLAR ADDED IN 2025 ALONE", 960, 455, A_(WHITE, na), align="center", spacing=3)
        pp = P(t, W_(30, "second") - 0.5, W_(30, "second") + 0.2, eback)
        for k, (hh, num, x) in enumerate(((260, "1", 960), (190, "2", 700), (130, "3", 1220))):
            q = clamp(pp * 1.2 - k * 0.1)
            if q <= 0: continue
            col = AMBER if num == "2" else SLATE
            ctx.set_source_rgba(*col[:3], na); rrect(ctx, x - 130, 900 - hh * q, 260, hh * q, 10); ctx.fill()
            font(ctx, 60, "Black"); text(ctx, num, x, 900 - hh * q + 80, A_(INK if num == "2" else WHITE, na * q), align="center")
        if pp > 0.6:
            flag(ctx, "in", 640, 900 - 190 - 110, 120, na * P(pp, 0.6, 1.0))
            font(ctx, 24, "Black"); text(ctx, "INDIA", 700, 900 - 190 - 124, A_(WHITE, na * P(pp, 0.6, 1.0)), align="center", spacing=3)
        font(ctx, 24, "Bold"); text(ctx, "SECOND BIGGEST MARKET IN THE WORLD FOR NEW SOLAR", 960, 960, A_(MUTED, na * pp), align="center", spacing=2)
    ctx.restore()
    src_tag(ctx, SRC_AUG, P(t, t29, t29 + 0.4) * (1 - P(t, t30 - 0.3, t30)))
    src_tag(ctx, SRC_NOV, P(t, t30, t30 + 0.4))
ev(W_(29, "fourteen") - 0.4, "stack", 0.35); ev(W_(29, "seventy") - 0.4, "stack", 0.5); ev(W_(29, "seventy") - 0.3, "tick", 0.4)
ev(W_(30, "thirty") - 0.4, "tick", 0.4); ev(W_(30, "second") - 0.5, "drumroll", 0.3); ev(W_(30, "second") + 0.2, "cymbal", 0.35)

# =========================================================== I  why coal still matters (31-35)
def scene_night(ctx, t):
    t31, t32, t33, t34, t35, t36 = (L(i) for i in range(31, 37))
    ctx.save(); cam(ctx, t, [(t31 - 0.5, 1.0, 960, 540), (t32, 1.0, 960, 540), (t33, 1.05, 960, 580), (t34 - 0.3, 1.0, 960, 540), (t35, 1.0, 960, 540), (t36, 1.02, 960, 540)], wob=0.4)
    q_heading(ctx, t, t31, t32, 3, "Why does coal still matter?")
    ka = P(t, t32 - 0.3, t32 + 0.3) * (1 - P(t, t34 - 0.3, t34))
    if ka > 0:
        night = P(t, W_(33, "night") - 0.6, W_(33, "night") + 0.6, eio)
        ctx.set_source_rgba(*hexc("040814")[:3], 0.55 * night * ka); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
        sx = mix(1500, 1800, night); sy = mix(330, 760, night)
        ctx.save(); ctx.rectangle(-300, -300, W + 600, 860 + 300); ctx.clip()
        sun(ctx, sx, sy, 60, ka * (1 - night), t, rays=1 - night)
        ctx.restore()
        moon(ctx, 420, 330, 46, ka * night)
        for k in range(30):
            sx_ = (k * 397) % 1800 + 60; sy_ = (k * 211) % 380 + 120
            ctx.set_source_rgba(1, 1, 1, 0.6 * night * ka * (0.6 + 0.4 * math.sin(t * 3 + k))); ctx.arc(sx_, sy_, 2, 0, 6.283); ctx.fill()
        ground(ctx, 860, ka)
        solar_cooker(ctx, 760, 860, 380, ka, 1 - night, t)
        solar_panel(ctx, 1240, 860, 240, ka, glint=0)
        # output meter
        out = 1 - night
        panel(ctx, 1420, 520, 240, 300, ka, r=20)
        font(ctx, 20, "Bold"); text(ctx, "POWER OUT", 1540, 560, A_(MUTED, ka), align="center", spacing=3)
        ctx.set_source_rgba(*SLATE[:3], ka); rrect(ctx, 1500, 590, 80, 200, 10); ctx.fill()
        ctx.set_source_rgba(*mixc(CORAL, AMBER, out)[:3], ka); rrect(ctx, 1500, 790 - 200 * max(0.02, out), 80, 200 * max(0.02, out), 10); ctx.fill()
        font(ctx, 26, "Black"); text(ctx, "ONLY WHEN THE SUN SHINES", 960, 300, A_(WHITE, ka * P(t, W_(32, "only") - 0.3, W_(32, "only")) * (1 - night)), align="center", spacing=3)
        text(ctx, "NO SUN, NO POWER", 960, 300, A_(CORAL, ka * night), align="center", spacing=3)
        font(ctx, 22, "Bold"); text(ctx, "MUCH LESS IN EARLY MORNING, EVENING AND ON CLOUDY DAYS", 960, 930, A_(MUTED, ka * P(t, W_(33, "less") - 0.3, W_(33, "less"))), align="center", spacing=2)
    # a day of power
    da = P(t, t34 - 0.3, t34 + 0.3) * (1 - P(t, t35 - 0.3, t35))
    if da > 0:
        font(ctx, 26, "Bold"); text(ctx, "ONE DAY OF POWER FROM ONE GIGAWATT", 960, 300, A_(MUTED, da), align="center", spacing=3)
        p = P(t, t34, t34 + 2.6, lambda x: x)
        x0, x1, base, hm = 300, 1620, 820, 420
        ctx.set_source_rgba(*GREY[:3], 0.18 * da); ctx.rectangle(x0, base - hm * 0.62, (x1 - x0) * p, hm * 0.62); ctx.fill()
        day_curve(ctx, x0, x1, base, hm, p, da, coal=1.0, sol=1.0)
        font(ctx, 26, "Black"); text(ctx, "COAL: DAY AND NIGHT", x1 - 10, base - hm * 0.62 - 20, A_(GREY, da * P(t, W_(34, "coal") - 0.3, W_(34, "coal"))), align="right", spacing=2)
        text(ctx, "SOLAR", 960, base - hm - 20, A_(AMBER2, da * P(p, 0.4, 0.5)), align="center", spacing=3)
        slam(ctx, "FEWER UNITS IN A YEAR", 960, 960, t, W_(34, "fewer") - 0.2, 40, AMBER2)
    # capacity vs units
    ua = P(t, t35 - 0.3, t35 + 0.3) * (1 - P(t, t36 - 0.3, t36))
    if ua > 0:
        donut(ctx, 560, 600, 190, 0.31, P(t, W_(35, "third") - 0.6, W_(35, "third") + 0.3), ua, AMBER, SLATE, 70)
        donut(ctx, 1360, 600, 190, 0.72, P(t, W_(35, "seventy") - 0.6, W_(35, "seventy") + 0.3), ua, GREY, SLATE, 70)
        font(ctx, 26, "Black"); text(ctx, "SHARE OF CAPACITY", 560, 330, A_(MUTED, ua), align="center", spacing=3)
        text(ctx, "SHARE OF UNITS MADE", 1360, 330, A_(MUTED, ua * P(t, W_(35, "coal") - 0.3, W_(35, "coal"))), align="center", spacing=3)
        font(ctx, 34, "Black"); text(ctx, "SOLAR", 560, 590, A_(AMBER2, ua), align="center", spacing=2)
        font(ctx, 22, "Bold"); text(ctx, "CLOSE TO A THIRD", 560, 630, A_(WHITE, ua * P(t, W_(35, "third") - 0.3, W_(35, "third"))), align="center", spacing=2)
        font(ctx, 34, "Black"); text(ctx, "COAL", 1360, 590, A_(WHITE, ua * P(t, W_(35, "coal") - 0.3, W_(35, "coal"))), align="center", spacing=2)
        font(ctx, 22, "Bold"); text(ctx, "MORE THAN 70 OF 100", 1360, 630, A_(WHITE, ua * P(t, W_(35, "seventy") - 0.3, W_(35, "seventy"))), align="center", spacing=2)
    ctx.restore()
    src_tag(ctx, SRC_PWR, P(t, t35, t35 + 0.4))
ev(W_(32, "only") - 0.3, "pop", 0.35); ev(W_(33, "night") - 0.6, "sunset", 0.5); ev(W_(33, "night"), "crickets", 0.45); ev(L(34) - 0.2, "slide", 0.4)
ev(L(34) + 0.1, "draw", 0.4); ev(W_(34, "fewer") - 0.2, "impact", 0.5); ev(W_(35, "third") - 0.6, "fill", 0.35); ev(W_(35, "seventy") - 0.6, "fill", 0.35)

# =========================================================== J  sunny day, evening, storage (36-40)
def scene_store(ctx, t):
    t36, t37, t38, t39, t40, t41 = (L(i) for i in range(36, 42))
    ctx.save(); cam(ctx, t, [(t36 - 0.4, 1.0, 960, 540), (t37, 1.0, 960, 540), (t38, 1.0, 960, 540), (t38 + 1.0, 1.05, 960, 560), (t39, 1.0, 960, 540),
                             (t40, 1.0, 960, 540), (t40 + 1.0, 1.06, 960, 560), (t41, 1.0, 960, 540)], wob=0.4)
    sa = 1 - P(t, t37 - 0.3, t37)
    if sa > 0:
        sun(ctx, 520, 520, 120, sa, t, rays=1)
        chip(ctx, "29 JULY 2025", 520, 270, sa * P(t, t36, t36 + 0.4), size=28)
        unit_grid(ctx, 1000, 300, 50, 51, P(t, W_(36, "fifty") - 0.6, W_(36, "fifty") + 0.8), hexc("33466A"), GREEN, sa, gap=6)
        font(ctx, 32, "Black"); text(ctx, "ABOUT 51 OF EVERY 100 UNITS", 1280, 900, A_(WHITE, sa * P(t, W_(36, "fifty") - 0.3, W_(36, "fifty"))), align="center", spacing=1)
        font(ctx, 22, "Bold"); text(ctx, "OF DEMAND MET BY RENEWABLE SOURCES", 1280, 942, A_(GREEN, sa * P(t, W_(36, "renewable") - 0.3, W_(36, "renewable"))), align="center", spacing=2)
        font(ctx, 26, "Black"); text(ctx, "ON A SUNNY DAY", 520, 760, A_(AMBER2, sa * P(t, W_(36, "sunny") - 0.3, W_(36, "sunny"))), align="center", spacing=3)
    ea = P(t, t37 - 0.3, t37 + 0.2) * (1 - P(t, t38 - 0.3, t38))
    if ea > 0:
        p = P(t, t37, t37 + 2.4, lambda x: x)
        day_curve(ctx, 300, 1620, 640, 330, 1.0, ea, coal=0, sol=1.0, demand=p)
        font(ctx, 22, "Bold"); text(ctx, "SOLAR", 960, 280, A_(AMBER2, ea), align="center", spacing=3)
        text(ctx, "DEMAND", 1620, 400, A_(CORAL, ea * P(p, 0.85, 1.0)), align="right", spacing=3)
        for k in range(10):
            hx = 330 + k * 140
            lit = P(t, t37 + 1.4 + k * 0.08, t37 + 1.6 + k * 0.08)
            rooftop(ctx, hx, 900, 70, ea, pp=0, lit=lit)
        font(ctx, 26, "Black"); text(ctx, "LIGHTS, FANS AND COOLERS COME ON AFTER SUNSET", 960, 960, A_(WHITE, ea * P(t, W_(37, "lights") - 0.3, W_(37, "lights"))), align="center", spacing=2)
    # storage
    oa = P(t, t38 - 0.3, t38 + 0.3) * (1 - P(t, t40 - 0.3, t40))
    if oa > 0:
        nightp = P(t, W_(39, "night") - 0.8, W_(39, "night") + 0.2, eio) if t > t39 else 0
        ctx.set_source_rgba(*hexc("040814")[:3], 0.5 * nightp * oa); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
        sun(ctx, 960, 290, 40, oa * (1 - nightp), t); moon(ctx, 960, 290, 32, oa * nightp)
        font(ctx, 24, "Black"); text(ctx, "STORE IT BY DAY, USE IT AT NIGHT", 960, 390, A_(WHITE, oa * P(t, W_(38, "stored") - 0.3, W_(38, "stored"))), align="center", spacing=3)
        ground(ctx, 880, oa)
        lv = clamp(P(t, t38, t39 + 1.0) - nightp * 0.8)
        bq = P(t, W_(39, "batteries") - 0.4, W_(39, "batteries") + 0.2, eback) if t > t39 - 1 else 0
        battery(ctx, 520, 690, 200, 300, oa * clamp(bq if t > t39 - 1 else P(t, t38, t38 + 0.4)), lv, GREEN)
        rooftop(ctx, 230, 880, 150, oa * P(t, t38, t38 + 0.4), pp=0, lit=nightp)
        arrow(ctx, 900, 330, 640, 560, oa * (1 - nightp) * P(t, t38, t38 + 0.8), AMBER, lw=6, head=18, curve=0.2, dash=True)
        arrow(ctx, 410, 700, 320, 760, oa * nightp, AMBER, lw=6, head=18, curve=-0.3)
        chip(ctx, "BATTERIES", 520, 500, oa * P(t, W_(39, "batteries") - 0.3, W_(39, "batteries")), size=26)
        tq = P(t, W_(39, "pumped") - 0.3, W_(39, "pumped") + 0.3)
        if tq > 0:
            top = clamp(0.2 + 0.7 * P(t, W_(39, "uphill") - 0.4, W_(39, "day") + 0.4) - 0.7 * nightp)
            flow = -1 if nightp > 0.5 else (1 if t > W_(39, "uphill") - 0.4 else 0)
            tanks_hill(ctx, 960, 1700, 880, oa * tq, top, t, flow)
            chip(ctx, "PUMPED STORAGE", 1360, 460, oa * tq, size=26)
            font(ctx, 20, "Bold"); text(ctx, "WATER UP BY DAY, DOWN THROUGH TURBINES AT NIGHT", 1340, 950, A_(MUTED, oa * tq), align="center", spacing=1)
    # puzzle
    za = P(t, t40 - 0.3, t40 + 0.3)
    if za > 0:
        cx, cy, s = 960, 620, 230
        pos = [(-0.5, -0.5, "SOLAR", AMBER), (0.5, -0.5, "WIND", TEAL), (-0.5, 0.5, "GRID", BLUE)]
        for (dx, dy, lab, col) in pos:
            puzzle_piece(ctx, cx + dx * s * 1.02, cy + dy * s * 1.02, s, za, col, lab)
        fp = P(t, W_(40, "piece") - 0.9, W_(40, "piece") + 0.1, eo5)
        fx_ = mix(1750, cx + 0.5 * s * 1.02, fp); fy_ = mix(980, cy + 0.5 * s * 1.02, fp)
        puzzle_piece(ctx, fx_, fy_, s, za * P(t, t40, t40 + 0.3), CORAL, "STORAGE", rot=(1 - fp) * 0.9)
        if fp >= 1: glow(ctx, cx + 0.5 * s, cy + 0.5 * s, 220, CORAL, 0.3 * za * (1 - P(t, W_(40, "piece") + 0.1, W_(40, "piece") + 1.2)))
        font(ctx, 30, "Black"); text(ctx, "THE NEXT BIG PIECE", cx, 300, A_(WHITE, za), align="center", spacing=4)
    ctx.restore()
    src_tag(ctx, SRC_AUG, P(t, t36, t36 + 0.4) * (1 - P(t, t37 - 0.3, t37)))
ev(W_(36, "fifty") - 0.6, "fill", 0.4); ev(W_(36, "sunny") - 0.3, "sunrise", 0.35); ev(L(37) - 0.2, "sunset", 0.35); ev(L(37) + 1.4, "lightson", 0.55)
ev(W_(38, "stored") - 0.3, "charge", 0.45); ev(W_(39, "batteries") - 0.4, "pop", 0.4); ev(W_(39, "pumped") - 0.3, "pump", 0.5)
ev(W_(39, "night") - 0.6, "water", 0.4); ev(L(40) - 0.1, "whoosh", 0.3); ev(W_(40, "piece") + 0.05, "clunk", 0.6); SHAKE.append((W_(40, "piece") + 0.08, 0.5))

# =========================================================== K  recap (41-44)
def scene_recap(ctx, t):
    t41 = L(41)
    RC = [("COSTS TO SET UP, FUEL IS FREE", L(42)), ("3 GW TO 175 GW", W_(43, "three")), ("₹18 A UNIT TO UNDER ₹3", W_(43, "eighteen")), ("THE SUN SETS: COAL STILL MAKES MOST", L(44))]
    ctx.save(); cam(ctx, t, [(t41 - 0.3, 1.0, 960, 540), (L(44), 1.0, 960, 540), (L(45), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t41 - 0.2, t41 + 0.3)), align="center", spacing=6)
    for i, (big, tk) in enumerate(RC):
        q = P(t, tk - 0.2, tk + 0.4, eback)
        if q <= 0: continue
        x = 960 + (i - 1.5) * 420; y = 600
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 190, y - 230, 380, 460, 1.0, r=24, accent=AMBER)
        if i == 0: solar_cooker(ctx, x, y + 20, 200, 1.0, 1.0, t)
        elif i == 1: panel_field(ctx, x - 150, x + 150, y - 140, y, 3, 4, 1.0, 1.0, t)
        elif i == 2:
            price_tag(ctx, x, y - 90, 220, 76, "₹2.44", 1.0, GREEN, INK, -0.08, 36)
            arrow(ctx, x - 140, y - 190, x - 140, y - 20, 1.0, CORAL, lw=7, head=18)
        else:
            moon(ctx, x - 80, y - 150, 32, 1.0); coal_plant(ctx, x + 10, y + 10, 220, 1.0, t)
        font(ctx, 26, "Black"); lines_in(ctx, big, x, y + 90, 320, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _t in (L(42), W_(43, "three"), W_(43, "eighteen"), L(44)): ev(_t - 0.2, "pop", 0.55)

# =========================================================== L  take-away (45-46)
def scene_take(ctx, t):
    t45, t46 = L(45), L(46)
    ctx.save(); cam(ctx, t, [(t45 - 0.5, 1.0, 960, 540), (t46, 1.0, 960, 560), (LE(46) + 1, 1.05, 960, 560)], wob=0.4)
    ha = P(t, t45 - 0.1, t45 + 0.3) * (1 - P(t, t46 - 0.4, t46))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t45, 84, WHITE, hi={1}, a=ha)
    pa = P(t, t46 - 0.2, t46 + 0.4)
    if pa > 0:
        font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, pa), align="center", spacing=6)
        font(ctx, 50, "Black"); text(ctx, "HEARD ABOUT GIGAWATTS?", 960, 320, A_(WHITE, pa), align="center", spacing=2)
        font(ctx, 30, "Black"); text(ctx, "ASK TWO QUESTIONS", 960, 380, A_(AMBER2, pa * P(t, W_(46, "two") - 0.3, W_(46, "two"))), align="center", spacing=4)
        for k, (s, w_) in enumerate((("HOW MUCH IS BUILT?", "built"), ("FOR HOW MANY HOURS DOES IT RUN?", "hours"))):
            q = P(t, W_(46, w_) - 0.4, W_(46, w_) + 0.2, eback)
            x = 560 + k * 800; y = 660
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 340, y - 200, 680, 400, pa, r=26, accent=AMBER)
            if k == 0: panel_field(ctx, x - 220, x + 220, y - 110, y + 20, 3, 5, 1.0, pa, t)
            else:
                day_curve(ctx, x - 250, x + 250, y + 20, 150, 1.0, pa, coal=0, sol=1)
            font(ctx, 28, "Black"); text(ctx, s, x, y + 150, A_(WHITE, pa), align="center", spacing=1)
            ctx.restore()
    ctx.restore()
ev(L(45) - 0.3, "riser", 0.4); ev(L(46) - 0.1, "whoosh", 0.3); ev(W_(46, "built") - 0.4, "pop", 0.45); ev(W_(46, "hours") - 0.4, "pop", 0.45)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(46) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB, Ministry of New and Renewable Energy and Ministry of Power. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(46) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(46) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(5) - 0.6, scene_cook, "dusk", 1.3), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.4, scene_big, "whip", 0.4),
    (L(16) - 0.4, scene_roof, "wipe", 0.55), (L(20) - 0.4, scene_price, "whip", 0.4), (L(23) - 0.4, scene_reasons, "wipe", 0.55),
    (L(29) - 0.4, scene_make, "zoom", 0.6), (L(31) - 0.6, scene_night, "dusk", 1.3), (L(36) - 0.4, scene_store, "whip", 0.4),
    (L(41) - 0.4, scene_recap, "wipe", 0.55), (L(45) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(5), "Two ways to cook"), (L(9), "Three questions"), (L(11), "How big is India's solar power"),
            (L(20), "Why solar got so cheap"), (L(31), "Why coal still matters"), (L(41), "Recap"), (L(45), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(46) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(20)), (L(20), L(31)), (L(31), L(41))]
QLAB = ("HOW BIG", "WHY CHEAP", "WHY COAL")
TRACK_END = L(41)
TRACK_HIDE = [(L(11) - 0.4, L(12) + 0.2), (L(20) - 0.4, L(21) + 0.2), (L(31) - 0.6, L(32) + 0.2)]
LEAKS = [L(5) - 0.6, L(16) - 0.4, L(31) - 0.6, L(41) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(5) - 0.4, L(5))) + 0.5 * P(t, L(41), L(41) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "three"), W_(1, "hundred"), W_(13, "hundred"), W_(14, "five"), W_(17, "twenty", 2), W_(18, "sixty"), W_(28, "fifty"), W_(29, "seventy"), W_(30, "thirty")]
AUD = dict(drops=[L(2) - 0.4, L(3) - 0.4, W_(22, "record") - 0.5, L(35) - 0.4, W_(40, "piece") - 0.6],
           progB=[(L(20), L(31))], progC=L(41), intro=L(5),
           beat=[(L(11) + 0.4, L(16) - 0.4), (L(23), L(29) - 0.4), (L(36) + 0.4, L(40) - 0.4), (L(42), L(45) - 0.4)],
           bass0=L(5) + 0.4, take=L(45),
           arp=[(L(5) + 0.4, L(7) - 0.4), (L(24), L(26) - 0.4), (LE(46) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(42) + 0.2], outro=LE(46) + 0.9)
