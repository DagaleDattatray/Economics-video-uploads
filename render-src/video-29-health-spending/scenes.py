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
from obj7 import light_leak, figure, day_ring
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
from obj29 import *

SRC_N = "Source: PIB, National Health Accounts 2023-24, Nov 2026"
SRC_A = "Source: PIB, Ayushman Bharat PM-JAY, Dec 2026"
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


from obj13 import coin_stack
from obj7 import pot
from fx3 import country_shape
from obj10 import bed_icon
LIN = lambda x: x

PILLW = hexc("E6EBF3")
C_H64 = [ORANGE] * 64 + [PILLW] * 36
C_H43 = [ORANGE] * 43 + [PILLW] * 57
C_W = [PILLW] * 100
C13 = strip_colors([("pocket", 64), ("govt", 29), ("ins", 3), ("other", 4)])
C23 = strip_colors([("pocket", 43), ("govt", 44), ("ins", 10), ("other", 3)])
CELL = 64; SX = (W - 20 * CELL) / 2

def room(ctx, a=1.0, floor=True):
    """calm clinic backdrop: deep blue wall with a faint pattern of plus signs and a floor"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0B1830")[:3], a); g.add_color_stop_rgba(1, *hexc("12233F")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.03 * a)
    for r in range(-3, 12):
        for c in range(-3, 22):
            x = c * 110 + (55 if r % 2 else 0); y = r * 110
            ctx.rectangle(x - 9, y - 2.5, 18, 5); ctx.fill(); ctx.rectangle(x - 2.5, y - 9, 5, 18); ctx.fill()
    sp = cairo.RadialGradient(W / 2, 260, 40, W / 2, 500, 1100)
    sp.add_color_stop_rgba(0, 0.6, 0.85, 1, 0.08 * a); sp.add_color_stop_rgba(1, 0.6, 0.85, 1, 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, 860, a, hexc("1A2C4A"))

def year_chip(ctx, s, x, y, a, col=AMBER):
    chip(ctx, s, x, y, a, col=col, size=30, fill=0.85, tcol=INK)

def legend(ctx, x, y, a, items, t=None):
    """items: [(colour, label, t0)]"""
    xx = x
    for col, lab, t0 in items:
        q = 1.0 if t is None else P(t, t0 - 0.2, t0 + 0.3, eback)
        if q <= 0: continue
        font(ctx, 26, "Black"); w = rw(ctx, lab) + 70
        ctx.save(); ctx.translate(xx + 20, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-(xx + 20), -y)
        pill(ctx, xx + 22, y - 2, 44, 24, col, a)
        rtext(ctx, lab, xx + 56, y + 9, A_(WHITE, a))
        ctx.restore()
        xx += w + 30

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 560), (W_(0, "hundred") , 1.04, 960, 540), (t1, 1.0, 960, 540), (t2, 1.06, 960, 600), (LE(2) + 0.5, 1.1, 960, 620)], wob=0.4)
    room(ctx)
    o64 = P(t, W_(0, "sixty") - 0.3, W_(0, "pockets") + 0.3)
    o43 = P(t, W_(1, "fallen") - 0.2, W_(1, "forty") + 0.4)
    cols = mix_lists(C_W, C_H64, o64, spread=0.6) if o43 <= 0 else mix_lists(C_H64, C_H43, o43, spread=0.6)
    da = 1 - 0.55 * P(t, t2, t2 + 0.5)
    group(ctx)
    pill_strip(ctx, SX, 470, CELL, cols, 1.0, show=P(t, 0.1, 1.6, LIN), sheen=lin(t, 0.6, 2.2), glow_k=set(range(43)) if o43 > 0.9 else None, glow_a=0.5 + 0.3 * math.sin(t * 4))
    ungroup(ctx, da)
    # top numbers
    na = 1 - P(t, t2 - 0.2, t2 + 0.3)
    if na > 0:
        if o43 < 0.5:
            odo(ctx, "₹64", 700, 330, 140, ORANGE2, P(t, W_(0, "sixty") - 0.2, W_(0, "sixty") + 0.6), na)
        else:
            odo(ctx, "₹43", 700, 330, 140, ORANGE2, P(t, W_(1, "forty") - 0.2, W_(1, "forty") + 0.6), na)
        label(ctx, "OF EVERY ₹100 SPENT ON HEALTH", 1210, 280, P(t, W_(0, "hundred") - 0.2, W_(0, "hundred") + 0.3) * na, 30, WHITE, 2)
        label(ctx, "CAME FROM FAMILIES' OWN POCKETS", 1210, 330, P(t, W_(0, "pockets") - 0.3, W_(0, "pockets") + 0.2) * na, 30, ORANGE2, 2)
        year_chip(ctx, "2013-14" if o43 < 0.5 else "2023-24", 960, 160, P(t, 0.4, 0.9) * na)
        if o43 >= 0.5:
            font(ctx, 54, "Black"); text(ctx, "₹64", 380, 330, A_(MUTED, 0.8 * na), align="center")
            strike(ctx, 310, 450, 312, P(t, W_(1, "forty") + 0.2, W_(1, "forty") + 0.6))
    # question
    qa = P(t, t2 - 0.1, t2 + 0.4)
    if qa > 0:
        bubble(ctx, 360, 190, 1200, 120, qa)
        kwords(ctx, "Who pays, and why does it matter?", 960, 272, t, t2, 56, WHITE, weight="Black", hi={1, 5}, alpha=qa)
        for k, (lab, w_) in enumerate((("FAMILIES", "who"), ("GOVERNMENT", "pays"), ("INSURANCE", "matter"))):
            q = P(t, W_(2, w_) - 0.2, W_(2, w_) + 0.3, eback)
            if q > 0: chip(ctx, lab, 560 + k * 400, 860, q, col=(ORANGE, GOVB, INSG)[k], size=30, fill=0.9, tcol=INK)
    ctx.restore()
ev(0.2, "foil", 0.4); ev(W_(0, "sixty") - 0.2, "pillpop", 0.5); ev(W_(0, "pockets") - 0.2, "tick", 0.4)
ev(W_(1, "fallen") - 0.2, "whoosh", 0.3); ev(W_(1, "forty") + 0.2, "pillpop", 0.5); ev(L(2) - 0.1, "riser", 0.35)
for _w in ("who", "pays", "matter"): ev(W_(2, _w) - 0.2, "pop", 0.45)

# =========================================================== B  the strip (3-8)
def scene_strip(ctx, t):
    t3, t4, t5, t6, t7, t8 = L(3), L(4), L(5), L(6), L(7), L(8)
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.08, 960, 560), (W_(3, "pills"), 1.0, 960, 540), (t4, 1.0, 960, 540), (W_(4, "rupee"), 1.12, 700, 560),
                             (W_(4, "doctors") - 0.2, 1.0, 960, 560), (t6, 1.0, 960, 540), (t7, 1.04, 960, 520), (LE(7) + 0.3, 1.0, 960, 540)], wob=0.4)
    room(ctx)
    headline(ctx, "A strip of 100 pills", 200, t, t3, 64, WHITE, hi={4}, a=1 - P(t, t4 - 0.3, t4))
    c_paint = P(t, W_(7, "Ten") - 0.2, W_(7, "orange") + 0.2)
    c_now = P(t, W_(7, "Today") - 0.2, W_(7, "bigger") + 0.2)
    cols = C_W if c_paint <= 0 else (mix_lists(C_W, C13, c_paint, spread=0.7) if c_now <= 0 else mix_lists(C13, C23, c_now, spread=0.7))
    # legend colours also tint the strip briefly while named
    sy = 420
    hi = {37} if (W_(4, "rupee") - 0.4 < t < W_(4, "doctors") + 0.5) else None
    pill_strip(ctx, SX, sy, CELL, cols, 1.0, show=P(t, t3 - 0.3, W_(3, "pills") + 0.4, LIN), sheen=lin(t, t3, t3 + 2.0), hi=hi, hi_a=1.0)
    # one pill = one rupee
    ra = P(t, W_(4, "rupee") - 0.3, W_(4, "rupee") + 0.2) * (1 - P(t, W_(4, "doctors") + 0.3, W_(4, "doctors") + 0.8))
    if ra > 0:
        c_, r_ = strip_index(37); px = SX + c_ * CELL + CELL / 2; py = sy + r_ * CELL + CELL / 2
        arrow(ctx, px + 20, py - 30, px + 140, py - 170, ra, AMBER2, lw=4, head=14, curve=0.2)
        chip(ctx, "ONE PILL = ₹1", px + 260, py - 190, ra, size=36, fill=0.9, tcol=INK)
    # what the rupees buy
    for k, (w_, lab) in enumerate((("doctors", "DOCTORS"), ("hospitals", "HOSPITALS"), ("tests", "TESTS"), ("medicines", "MEDICINES"))):
        q = P(t, W_(4, w_) - 0.3, W_(4, w_) + 0.2, eback) * (1 - P(t, t5 - 0.3, t5 + 0.1))
        if q <= 0: continue
        x = 480 + k * 320; y = 870
        ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
        if k == 0: stethoscope(ctx, x, y - 10, 90, 1.0)
        elif k == 1: hospital(ctx, x, y + 40, 90, 1.0)
        elif k == 2: test_tube(ctx, x, y, 90, 1.0)
        else: med_bottle(ctx, x, y + 45, 90, 1.0)
        label(ctx, lab, x, y + 90, 1.0, 26, WHITE, 2)
        ctx.restore()
    label(ctx, "EVERYTHING THE COUNTRY SPENDS ON HEALTH IN A YEAR", 960, 230, P(t, W_(4, "everything") - 0.2, W_(4, "everything") + 0.3) * (1 - P(t, t5 - 0.3, t5)), 34, AMBER2, 2)
    # colour by who paid
    ha = P(t, t5 - 0.2, t5 + 0.3) * (1 - P(t, t7 - 0.3, t7))
    if ha > 0: headline(ctx, "Colour each pill by who paid", 220, t, t5, 60, WHITE, hi={5}, a=ha)
    la = P(t, t6 - 0.3, t6)
    if la > 0:
        legend(ctx, 300, 860, la, [(ORANGE, "FAMILIES' OWN POCKETS", W_(6, "Orange")), (GOVB, "GOVERNMENT", W_(6, "blue")), (INSG, "INSURANCE", W_(6, "green")),
                                   (OTHG, "OTHER", W_(6, "green") + 0.5)], t)
    # then and now
    if t > t7 - 0.3:
        year_chip(ctx, "2013-14" if c_now < 0.5 else "2023-24", 960, 220, P(t, t7 - 0.3, t7 + 0.2))
        for k, (n, col, ts) in enumerate(((64, ORANGE2, W_(7, "orange")), (43, ORANGE2, W_(7, "smaller")))):
            a_ = P(t, ts - 0.2, ts + 0.3) * (1 - (P(t, W_(7, "Today") - 0.2, W_(7, "Today") + 0.2) if k == 0 else 0))
            if a_ > 0:
                font(ctx, 40, "Black"); text(ctx, f"{n} ORANGE", SX - 10, 370, A_(col, a_), spacing=2)
        ma = P(t, W_(7, "bigger") - 0.3, W_(7, "bigger") + 0.2)
        if ma > 0:
            font(ctx, 34, "Black"); text(ctx, "MORE BLUE AND GREEN", SX + 20 * CELL + 10, 370, A_(GOVB2, ma), align="right", spacing=2)
    ctx.restore()
ev(L(3) - 0.2, "foil", 0.5); ev(L(3) + 0.1, "pillpop", 0.35); ev(W_(4, "rupee") - 0.2, "pop", 0.5)
for _w in ("doctors", "hospitals", "tests", "medicines"): ev(W_(4, _w) - 0.25, "pop", 0.35)
for _w in ("Orange", "blue", "green"): ev(W_(6, _w) - 0.2, "pillpop", 0.4)
ev(W_(7, "Ten") - 0.1, "whoosh", 0.3); ev(W_(7, "Today") - 0.1, "whoosh", 0.3); ev(W_(7, "smaller") - 0.1, "tick", 0.4)

# =========================================================== C  three questions (8-9)
def scene_q(ctx, t):
    t8 = L(8)
    ctx.save(); cam(ctx, t, [(t8 - 0.3, 1.04, 960, 540), (L(10), 1.0, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Three questions", 250, t, t8 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHO PAYS FOR HEALTH CARE?", "Who"), ("WHY DOES THE POCKET SHARE MATTER?", "why"), ("WHAT HAS CHANGED?", "what"))):
        q = P(t, W_(9, w_) - 0.3, W_(9, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            for j, col in enumerate((ORANGE, GOVB, INSG)): pill(ctx, x - 110 + j * 110, y - 60, 90, 46, col)
        elif k == 1:
            wallet(ctx, x, y - 50, 170, 1.0, fill=0.5)
        else:
            pill_strip(ctx, x - 160, y - 150, 16, C13, 1.0, card=True)
            pill_strip(ctx, x - 160, y - 50, 16, C23, 1.0, card=True)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 150, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("Who", "why", "what"): ev(W_(9, _w) - 0.3, "pop", 0.5)

# =========================================================== D  who pays (10-16)
def scene_who(ctx, t):
    t10, t11, t12, t13, t14, t15, t16 = L(10), L(11), L(12), L(13), L(14), L(15), L(16)
    ctx.save(); cam(ctx, t, [(t10 - 0.4, 1.0, 960, 540), (t11, 1.0, 960, 540), (t12, 1.05, 900, 520), (t13, 1.0, 960, 540),
                             (t14, 1.04, 820, 560), (t15, 1.04, 960, 560), (t16, 1.04, 1100, 560), (LE(16) + 0.4, 1.0, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t10, t11 + 0.1, 1, "Who pays")
    # the report
    ra = P(t, t11 - 0.2, t11 + 0.4) * (1 - P(t, t13 - 0.4, t13))
    if ra > 0:
        doc_card(ctx, 420, 200, P(t, t11 - 0.2, t11 + 0.6, eback), ["NATIONAL", "HEALTH", "ACCOUNTS"], "Government of India", 7, ra)
        # rupees flowing into the report
        for k in range(10):
            ph = ((t - t11) * 0.8 + k / 10) % 1
            if t < t11 + 0.5: continue
            x = mix(1700, 760, ph); y = 520 + 120 * math.sin(k * 1.7) * (1 - ph)
            pill(ctx, x, y, 54, 26, (ORANGE, GOVB, INSG)[k % 3], ra * (1 - abs(ph - 0.5) * 2) ** 0.5)
        label(ctx, "ADDS UP ALL HEALTH SPENDING", 1300, 330, P(t, W_(11, "adds") - 0.2, W_(11, "adds") + 0.3) * ra, 34, AMBER2, 2)
        chip(ctx, "RELEASED NOVEMBER 2026", 1300, 760, P(t, W_(12, "November") - 0.3, W_(12, "November")) * ra, size=32)
        chip(ctx, "COVERS 2023-24", 1300, 840, P(t, W_(12, "covers") - 0.2, W_(12, "covers") + 0.2) * ra, size=32, fill=0.85, tcol=INK)
    # three payers
    ca = P(t, t13 - 0.2, t13 + 0.3)
    if ca > 0:
        headline(ctx, "The money comes from a few places", 270, t, t13, 54, WHITE, hi={5}, a=ca * (1 - P(t, t14 - 0.3, t14)))
        cols3 = ((420, GOVB, "GOVERNMENTS", "Central and state", W_(14, "central")),
                 (960, INSG, "INSURANCE", "Family, employer or government", W_(15, "Insurance")),
                 (1500, ORANGE, "FAMILIES", "Straight from the pocket", W_(16, "families")))
        for k, (x, col, lab, sub, ts) in enumerate(cols3):
            q = P(t, ts - 0.3, ts + 0.3, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 700); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -700)
            glow(ctx, x, 560, 240, col, 0.12)
            if k == 0:
                hospital(ctx, x - 50, 720, 190, 1.0)
                for j in range(3): med_bottle(ctx, x + 110 + (j - 1) * 40, 720, 50, 1.0, col=GOVB2)
                govt(ctx, x, 470, 0.5, 1.0, col=GOVB2)
            elif k == 1:
                health_card(ctx, x, 560, 300, 1.0, -0.06, "INSURANCE", None)
                for j, s_ in enumerate(("FAMILY", "EMPLOYER", "GOVERNMENT")):
                    chip(ctx, s_, x - 160 + j * 160, 720, clamp(P(t, W_(15, ("family", "employer", "government")[j]) - 0.2, W_(15, ("family", "employer", "government")[j]) + 0.2)), col=INSG, size=20, fill=0.25, tcol=INSG2)
            else:
                chemist(ctx, x, 720, 240, 1.0, t)
                figure(ctx, x - 160, 720, 52, ORANGE2, 1.0)
            label(ctx, lab, x, 800, 1.0, 34, col if k else GOVB2, 3)
            font(ctx, 24, "Bold"); text(ctx, sub, x, 845, A_(MUTED, 1), align="center")
            ctx.restore()
        # coins from the wallet at the counter
        if t > W_(16, "counter") - 0.3:
            for k in range(5):
                ph = ((t - W_(16, "counter")) * 1.2 + k / 5) % 1
                pill(ctx, mix(1350, 1470, ph), mix(610, 640, ph) - 60 * math.sin(ph * math.pi), 30, 16, ORANGE, P(t, W_(16, "counter") - 0.3, W_(16, "counter")) * (1 - ph))
        stamp(ctx, "OUT OF POCKET", 1500, 395, t, W_(16, "called") , 46, ORANGE, -0.08)
    ctx.restore()
    src_tag(ctx, SRC_N, P(t, t12 - 0.3, t12) * (1 - P(t, t13 - 0.4, t13)))
ev(L(11) - 0.2, "paper", 0.4); ev(W_(11, "adds") - 0.2, "coins", 0.3); ev(W_(12, "November") - 0.3, "pop", 0.4); ev(W_(12, "covers") - 0.2, "pop", 0.4)
ev(W_(14, "central") - 0.3, "build", 0.35); ev(W_(15, "Insurance") - 0.3, "scan", 0.4); ev(W_(16, "families") - 0.3, "pop", 0.45)
ev(W_(16, "counter") - 0.2, "coins", 0.35); ev(W_(16, "called"), "stamp", 0.5)

# =========================================================== E  why the pocket share matters (17-25)
def scene_why(ctx, t):
    t17, t18, t19, t20, t21, t22, t23, t24, t25 = (L(i) for i in range(17, 26))
    ctx.save(); cam(ctx, t, [(t17 - 0.4, 1.0, 960, 540), (t18, 1.0, 960, 540), (t19, 1.05, 960, 560), (t20, 1.0, 960, 540), (t21, 1.0, 960, 540),
                             (W_(21, "hard") + 0.2, 1.08, 960, 640), (t22, 1.0, 960, 540), (t23, 1.0, 960, 540), (W_(23, "many", 1), 1.04, 960, 580),
                             (t24, 1.0, 960, 540), (t25, 1.0, 960, 540), (LE(25) + 0.4, 1.04, 960, 520)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t17, t18 + 0.1, 2, "Why the pocket share matters")
    # 18-21: a family on a bad day
    fa = P(t, t18 - 0.2, t18 + 0.3) * (1 - P(t, t22 - 0.4, t22))
    if fa > 0:
        group(ctx)
        drop = P(t, W_(21, "push") - 0.1, W_(21, "hard") + 0.2, eio)
        # two ledges
        ctx.set_source_rgba(*hexc("22324F")[:3], 1); rrect(ctx, 220, 700, 760, 260, 10); ctx.fill()
        la_ = P(t, W_(21, "getting") - 0.3, W_(21, "getting"))
        if la_ > 0:
            ctx.set_source_rgba(*hexc("1A2640")[:3], la_); rrect(ctx, 1000, 900, 760, 120, 10); ctx.fill()
            label(ctx, "GETTING BY", 600, 760, la_, 30, GREEN, 3)
            label(ctx, "HARD TIMES", 1380, 960, P(t, W_(21, "hard") - 0.3, W_(21, "hard")), 30, CORAL, 3)
        fx_ = mix(520, 1300, drop); fy_ = mix(700, 900, eo3(drop))
        cottage(ctx, 340, 700, 130, 1.0, lit=0.6)
        for j, (dx, s_, fe) in enumerate(((0, 60, False), (70, 52, True), (130, 36, False))):
            figure(ctx, fx_ + dx, fy_, s_, WHITE if j else ORANGE2, 1.0, female=fe, bob=2 * math.sin(t * 3 + j))
        thermometer(ctx, fx_ - 60, 560, 110, P(t, W_(18, "sick") - 0.3, W_(18, "sick")), level=0.4 + 0.5 * P(t, W_(18, "sick"), W_(18, "sick") + 1.0))
        # the cost drops in
        cq = P(t, W_(19, "large") - 0.4, W_(19, "large"), eo3)
        if cq > 0:
            heavy_load(ctx, fx_ + 90, mix(-200, fy_ - 300, cq) if drop <= 0 else fy_ - 300, 380, 120, 1.0, "TREATMENT COST", 0.05 * math.sin(t * 2))
        chip(ctx, "NO TIME TO PLAN", 1380, 300, P(t, W_(19, "plan") - 0.3, W_(19, "plan")) * (1 - P(t, t21 - 0.3, t21)), col=CORAL, size=32, tcol=WHITE)
        # savings, borrowing, selling
        for k, (w_, lab) in enumerate((("savings", "USE SAVINGS"), ("borrow", "BORROW"), ("sell", "SELL SOMETHING"))):
            q = P(t, W_(20, w_) - 0.3, W_(20, w_) + 0.2, eback)
            q = q * (1 - P(t, t21 - 0.3, t21))
            if q <= 0: continue
            x = 1180 + k * 230; y = 520
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
            if k == 0: pot(ctx, x, y + 10, 70, 1.0, t)
            elif k == 1: coin_stack(ctx, x, y + 50, 90, 80, 1.0)
            else: bicycle(ctx, x, y + 20, 0.5, 1.0, 1.0)
            label(ctx, lab, x, y + 110, 1.0, 22, ORANGE2, 2)
            ctx.restore()
        ungroup(ctx, fa)
    # 22-24: many hands
    ma = P(t, t22 - 0.2, t22 + 0.3) * (1 - P(t, t25 - 0.4, t25))
    if ma > 0:
        group(ctx)
        headline(ctx, "Insurance and government work differently", 270, t, t22, 52, WHITE, hi={0, 2}, a=1 - P(t, t23 - 0.3, t23))
        one = 1 - P(t, W_(23, "many") - 0.2, W_(23, "many") + 0.5)
        many = P(t, W_(23, "hands") - 0.4, W_(23, "hands") + 0.4)
        # alone
        if one > 0:
            strain = 0.6 + 0.2 * math.sin(t * 9)
            top = lifter(ctx, 960, 820, 110, ORANGE2, one, strain=strain)
            heavy_load(ctx, 960 + 6 * math.sin(t * 9), top - 70, 520, 140, one, "TREATMENT COST", 0.08 * math.sin(t * 7))
            label(ctx, "ONE FAMILY ALONE", 960, 900, one * P(t, t22, t22 + 0.4), 30, ORANGE2, 3)
        if many > 0:
            n = 9; lift = P(t, W_(23, "lifting") - 0.3, W_(23, "lifting") + 0.6, eo3)
            tops = []
            for k in range(n):
                x = 560 + k * 100
                q = P(t, W_(23, "hands") - 0.4 + k * 0.05, W_(23, "hands") + k * 0.05, eback)
                tops.append(lifter(ctx, x, 820, 70 * clamp(q, 0, 1.1), (GOVB2, INSG2, WHITE)[k % 3], many, strain=0.0) or 0)
            heavy_load(ctx, 960, mix(640, 600, lift) - 70 * many * 0, 900, 110, many, "TREATMENT COST")
            label(ctx, "SHARED BY MANY", 960, 900, many, 30, INSG2, 3)
        # pay a little, before anyone falls sick
        pa = P(t, t24 - 0.2, t24 + 0.3)
        if pa > 0:
            for k in range(9):
                x = 560 + k * 100
                ph = ((t - t24) * 0.9 + k * 0.11) % 1
                if t > t24: pill(ctx, x, mix(700, 960, ph), 30, 16, (GOVB, INSG)[k % 2], pa * (1 - ph))
            chip(ctx, "TAXES", 760, 300, P(t, W_(24, "taxes") - 0.3, W_(24, "taxes")), col=GOVB, size=34, fill=0.85, tcol=INK)
            chip(ctx, "SMALL PREMIUM", 1160, 300, P(t, W_(24, "premium") - 0.3, W_(24, "premium")), col=INSG, size=34, fill=0.85, tcol=INK)
            label(ctx, "A LITTLE, BEFORE ANYONE FALLS SICK", 960, 390, P(t, W_(24, "before") - 0.3, W_(24, "before")), 30, WHITE, 2)
        ungroup(ctx, ma)
    # 25: back to the strip
    sa = P(t, t25 - 0.3, t25 + 0.2)
    if sa > 0:
        group(ctx)
        cols = mix_lists(C13, C23, P(t, W_(25, "smaller") - 0.2, W_(25, "smaller") + 0.8), spread=0.6)
        pill_strip(ctx, SX, 400, CELL, cols, 1.0, glow_k=set(range(43)), glow_a=0.4 + 0.3 * math.sin(t * 4))
        headline(ctx, "Smaller orange, fewer families alone", 250, t, t25, 56, WHITE, hi={1}, a=1.0)
        ungroup(ctx, sa)
    ctx.restore()
ev(W_(18, "sick") - 0.3, "beep", 0.45); ev(W_(19, "large") - 0.1, "impact", 0.5); SHAKE.append((W_(19, "large"), 0.6))
for _w in ("savings", "borrow", "sell"): ev(W_(20, _w) - 0.3, "pop", 0.4)
ev(W_(21, "push") - 0.1, "fall", 0.4); ev(W_(21, "hard") + 0.1, "thud", 0.5)
ev(L(22) - 0.2, "whoosh", 0.3); ev(W_(23, "hands") - 0.3, "heave", 0.5); ev(W_(24, "taxes") - 0.3, "coins", 0.3); ev(W_(24, "premium") - 0.3, "pop", 0.4)
ev(L(25) - 0.2, "foil", 0.35); ev(W_(25, "smaller") - 0.1, "tick", 0.4)

# =========================================================== F  what has changed (26-32)
def scene_change(ctx, t):
    t26, t27, t28, t29, t30, t31, t32 = (L(i) for i in range(26, 33))
    ctx.save(); cam(ctx, t, [(t26 - 0.4, 1.0, 960, 540), (t27, 1.0, 960, 540), (W_(28, "point") , 1.04, 1100, 540), (t29, 1.0, 960, 540),
                             (t30, 1.04, 960, 560), (t31, 1.0, 960, 540), (LE(32) + 0.3, 1.03, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t26, t27 + 0.1, 3, "What has changed")
    # 27-28: two strips
    sa = P(t, t27 - 0.2, t27 + 0.3) * (1 - P(t, t29 - 0.4, t29))
    if sa > 0:
        group(ctx)
        c2 = 46
        pill_strip(ctx, 360, 330, c2, C13, 1.0, show=P(t, t27 - 0.2, t27 + 0.8, LIN))
        year_chip(ctx, "2013-14", 230, 390, P(t, t27 - 0.2, t27 + 0.2))
        odo(ctx, "64", 1560, 430, 120, ORANGE2, P(t, W_(27, "sixty") - 0.3, W_(27, "sixty") + 0.5))
        q2 = P(t, t28 - 0.2, t28 + 0.3)
        if q2 > 0:
            pill_strip(ctx, 360, 640, c2, C23, 1.0, show=P(t, t28 - 0.2, t28 + 0.8, LIN))
            year_chip(ctx, "2023-24", 230, 700, q2)
            odo(ctx, "43", 1560, 740, 120, ORANGE2, P(t, W_(28, "forty") - 0.3, W_(28, "forty") + 0.5))
            chip(ctx, "2023-24: 42.7", 1560, 830, P(t, W_(28, "point") - 0.3, W_(28, "point") + 0.2), col=ORANGE, size=28, fill=0.85, tcol=INK)
            chip(ctx, "2022-23: 43", 1560, 560, P(t, W_(28, "twenty", 1) - 0.3, W_(28, "twenty", 1) + 0.2) * (1 - P(t, W_(28, "point") - 0.3, W_(28, "point"))), col=ORANGE, size=28)
        label(ctx, "OF EVERY ₹100 FROM THE POCKET", 1560, 250, P(t, t27, t27 + 0.4), 24, MUTED, 2)
        ungroup(ctx, sa)
    # 29-30: government spending
    ga = P(t, t29 - 0.2, t29 + 0.3) * (1 - P(t, t31 - 0.4, t31))
    if ga > 0:
        group(ctx)
        label(ctx, "GOVERNMENT HEALTH SPENDING", 560, 220, 1.0, 32, GOVB2, 3)
        base = 800; mxh = 440
        for k, (v, yr, lab, ts) in enumerate(((1.30, "2013-14", "₹1.3 LAKH CR", W_(29, "lakh")), (4.14, "2023-24", "₹4.14 LAKH CR", W_(29, "four", 1)))):
            q = P(t, ts - 0.3, ts + 0.6, eo3)
            if q <= 0: continue
            hh = mxh * v / 4.14 * q; x = 380 + k * 340
            g = cairo.LinearGradient(0, base - hh, 0, base); g.add_color_stop_rgba(0, *GOVB2[:3], 1); g.add_color_stop_rgba(1, *GOVB[:3], 1)
            ctx.set_source(g); rrect(ctx, x - 90, base - hh, 180, hh, 12); ctx.fill()
            label(ctx, lab, x, base - hh - 24, clamp(q * 2), 30, WHITE, 1)
            label(ctx, yr, x, base + 50, 1.0, 26, MUTED, 2)
        chip(ctx, "ABOUT 3 TIMES", 560, 900, P(t, W_(29, "four", 1) + 0.4, W_(29, "four", 1) + 0.8), size=30, fill=0.85, tcol=INK)
        # per person
        pq = P(t, t30 - 0.2, t30 + 0.3)
        if pq > 0:
            panel(ctx, 1080, 260, 640, 600, pq, r=24, accent=GOVB)
            label(ctx, "PER PERSON, A YEAR", 1400, 330, pq, 30, GOVB2, 3)
            figure(ctx, 1400, 640, 90, WHITE, pq)
            font(ctx, 54, "Black"); text(ctx, "₹1,042", 1400, 730, A_(MUTED, pq), align="center")
            strike(ctx, 1300, 1500, 712, P(t, W_(30, "two", 1) - 0.1, W_(30, "two", 1) + 0.4))
            odo(ctx, "₹2,959", 1400, 820, 76, WHITE, P(t, W_(30, "two", 1) - 0.2, W_(30, "two", 1) + 0.7))
        ungroup(ctx, ga)
    # 31-32: insurance shares
    ia = P(t, t31 - 0.2, t31 + 0.3)
    if ia > 0:
        group(ctx)
        grids = (("SOCIAL SECURITY", "Government insurance, employee schemes", 6, 11, 520, W_(31, "six"), W_(31, "eleven"), GOVB),
                 ("PRIVATE INSURANCE", "Bought by families or employers", 3, 10, 1400, W_(32, "three"), W_(32, "ten"), INSG))
        for lab, sub, n0, n1, cx, ta, tb, col in grids:
            on = P(t, ta - 0.6, ta) if col is GOVB else P(t, t32 - 0.3, t32)
            if on <= 0: continue
            label(ctx, lab, cx, 250, on, 34, col if col is INSG else GOVB2, 3)
            font(ctx, 24, "Bold"); text(ctx, sub, cx, 295, A_(MUTED, on), align="center")
            for j, (n, yr, ts) in enumerate(((n0, "2013-14", ta), (n1, "2023-24", tb))):
                gx = cx - 330 + j * 360
                unit_grid(ctx, gx, 360, 26, n, P(t, ts - 0.6, ts + 0.2), hexc("22324F"), col, on, gap=4)
                label(ctx, yr, gx + 148, 690, on, 24, MUTED, 2)
                odo(ctx, f"{n} IN 100", gx + 148, 760, 44, WHITE, P(t, ts - 0.2, ts + 0.4))
            arrow(ctx, cx - 30, 500, cx + 20, 500, P(t, tb - 0.3, tb), AMBER2, lw=4, head=12)
        ungroup(ctx, ia)
    ctx.restore()
    src_tag(ctx, SRC_N, max(sa, ga, ia) * P(t, t27, t27 + 0.4))
ev(W_(27, "sixty") - 0.2, "tick", 0.4); ev(L(28) - 0.1, "foil", 0.3); ev(W_(28, "forty") - 0.2, "tick", 0.4); ev(W_(28, "point") - 0.2, "pop", 0.35)
ev(W_(29, "lakh") - 0.3, "rise", 0.4); ev(W_(29, "four", 1) - 0.3, "rise", 0.5); ev(L(30) - 0.2, "whoosh", 0.3); ev(W_(30, "two", 1) - 0.1, "tick", 0.4)
ev(L(31) - 0.2, "whoosh", 0.3); ev(W_(31, "eleven") - 0.4, "tiles", 0.35); ev(W_(32, "ten") - 0.4, "tiles", 0.35)

# =========================================================== G  PM-JAY (33-37)
def scene_pmjay(ctx, t):
    t33, t34, t35, t36, t37 = (L(i) for i in range(33, 38))
    ctx.save(); cam(ctx, t, [(t33 - 0.4, 1.05, 960, 560), (W_(33, "scheme"), 1.0, 960, 540), (t35, 1.0, 960, 540), (t36, 1.04, 960, 520),
                             (t37, 1.0, 960, 540), (LE(37) + 0.3, 1.03, 960, 540)], wob=0.4)
    room(ctx)
    ca = P(t, t33 - 0.3, t33 + 0.4, eback) * (1 - P(t, t37 - 0.4, t37))
    if ca > 0:
        group(ctx)
        cx_ = mix(960, 560, P(t, t34 - 0.3, t34 + 0.3, eio))
        health_card(ctx, cx_, 520, 560, 1.0, -0.05 + 0.02 * math.sin(t), "AYUSHMAN BHARAT", "PM-JAY")
        chip(ctx, "A GOVERNMENT SCHEME", cx_, 230, P(t, W_(33, "government") - 0.3, W_(33, "government")) * (1 - P(t, t34 - 0.3, t34)), col=GOVB, size=32, fill=0.85, tcol=INK)
        # cover facts
        r3 = P(t, t35 - 0.3, t35 + 0.3)
        r4 = P(t, t36 - 0.3, t36 + 0.3)
        group(ctx)
        r1 = P(t, W_(34, "five") - 0.3, W_(34, "five") + 0.3, eback)
        if r1 > 0:
            odo(ctx, "₹5 LAKH", 1330, 360, 96, AMBER2, P(t, W_(34, "five") - 0.2, W_(34, "five") + 0.5))
            label(ctx, "PER FAMILY, EVERY YEAR, IN HOSPITAL", 1330, 420, r1, 26, WHITE, 2)
        r2 = P(t, W_(34, "twelve") - 0.3, W_(34, "twelve") + 0.3)
        if r2 > 0:
            for k in range(12):
                q = P(t, W_(34, "twelve") - 0.3 + k * 0.05, W_(34, "twelve") + k * 0.05, eback)
                cottage(ctx, 1080 + (k % 6) * 100, 560 + (k // 6) * 110, 46 * clamp(q, 0.01, 1.1), r2, lit=0.7)
            label(ctx, "ABOUT 12 CRORE POORER FAMILIES", 1330, 830, r2, 28, AMBER2, 2)
        ungroup(ctx, 1 - r3)
        # 70 and above
        if r3 > 0:
            dim(ctx, r3 * 0.6)
            group(ctx)
            figure(ctx, 960, 820, 120, WHITE, 1.0, prop="cane")
            odo(ctx, "70+", 1350, 520, 150, AMBER2, P(t, W_(35, "seventy") - 0.2, W_(35, "seventy") + 0.5))
            chip(ctx, "SINCE OCTOBER 2024", 1350, 640, P(t, W_(35, "October") - 0.3, W_(35, "October")), size=32)
            chip(ctx, "WHATEVER THEIR INCOME", 1350, 730, P(t, W_(35, "whatever") - 0.3, W_(35, "whatever")), size=32, fill=0.85, tcol=INK)
            ungroup(ctx, r3 * (1 - r4))
        # 50 crore cards
        if r4 > 0:
            dim(ctx, r4 * 0.85)
            for k in range(9):
                q = P(t, t36 + k * 0.08, t36 + 0.4 + k * 0.08, eback)
                health_card(ctx, 640 + (k - 4) * 26, 560 - abs(k - 4) * 6, 360 * clamp(q, 0.01, 1.1), r4, -0.35 + k * 0.09, "AYUSHMAN CARD", None)
            odo(ctx, "50 CRORE", 1360, 540, 110, AMBER2, P(t, W_(36, "fifty") - 0.2, W_(36, "fifty") + 0.6))
            label(ctx, "AYUSHMAN CARDS MADE", 1360, 610, r4, 30, WHITE, 2)
        ungroup(ctx, ca)
    # 37: three numbers
    sa = P(t, t37 - 0.3, t37 + 0.3)
    if sa > 0:
        group(ctx)
        stats = (("14 CRORE+", "HOSPITAL ADMISSIONS PAID FOR", W_(37, "fourteen")), ("₹2.18 LAKH CR+", "WORTH OF TREATMENT", W_(37, "worth")),
                 ("39,700", "HOSPITALS", W_(37, "thirty")))
        for k, (big, small, ts) in enumerate(stats):
            q = P(t, ts - 0.3, ts + 0.3, eback)
            if q <= 0: continue
            x = 400 + k * 560; y = 560
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 250, y - 250, 500, 500, 1.0, r=26, accent=INSG)
            if k == 0: bed_icon(ctx, x, y - 90, 120, 1.0, INSG2)
            elif k == 1: coin_stack(ctx, x, y - 20, 110, 120, 1.0)
            else: hospital(ctx, x, y - 20, 140, 1.0)
            odo(ctx, big, x, y + 90, 52 if len(big) > 10 else 64, WHITE, P(t, ts - 0.1, ts + 0.6))
            font(ctx, 24, "Black"); lines_in(ctx, small, x, y + 150, 420, 30, A_(INSG2, 1))
            ctx.restore()
        label(ctx, "THE GOVERNMENT SAYS, BY DECEMBER 2026", 960, 230, 1.0, 28, MUTED, 2)
        ungroup(ctx, sa)
    ctx.restore()
    src_tag(ctx, SRC_A, P(t, t34 - 0.3, t34))
ev(L(33) - 0.2, "scan", 0.45); ev(W_(34, "five") - 0.2, "tick", 0.4); ev(W_(34, "twelve") - 0.3, "pop", 0.4)
ev(L(35) - 0.2, "whoosh", 0.3); ev(W_(35, "seventy") - 0.2, "chime", 0.4); ev(L(36) - 0.1, "paper", 0.4); ev(W_(36, "fifty") - 0.1, "tick", 0.45)
for _w in ("fourteen", "worth", "thirty"): ev(W_(37, _w) - 0.3, "pop", 0.45)

# =========================================================== H  the strip is not finished (38-43)
def scene_gap(ctx, t):
    t38, t39, t40, t41, t42, t43 = (L(i) for i in range(38, 44))
    ctx.save(); cam(ctx, t, [(t38 - 0.4, 1.0, 960, 540), (t39, 1.0, 960, 540), (LE(39), 1.06, 880, 530), (t40, 1.0, 960, 540), (t41, 1.0, 960, 540),
                             (LE(41), 1.02, 1000, 540), (t42, 1.0, 960, 540), (LE(42) + 0.4, 1.03, 960, 540)], wob=0.4)
    room(ctx)
    sa = P(t, t38 - 0.3, t38 + 0.2) * (1 - P(t, t40 - 0.4, t40))
    if sa > 0:
        group(ctx)
        headline(ctx, "The strip is not finished", 220, t, t38, 64, WHITE, hi={4})
        pill_strip(ctx, SX, 420, CELL, C23, 1.0, glow_k=set(range(43)), glow_a=P(t, t39 - 0.3, t39) * (0.5 + 0.3 * math.sin(t * 5)), sheen=lin(t, t38, t38 + 1.6))
        oa = P(t, W_(39, "forty") - 0.3, W_(39, "forty") + 0.3)
        if oa > 0:
            ctx.set_source_rgba(*ORANGE[:3], 0.9 * oa); ctx.set_line_width(5); rrect(ctx, SX - 14, 406, 9 * CELL + 28, 5 * CELL + 28, 16); ctx.stroke()
            chip(ctx, "STILL MORE THAN 40 IN 100 FROM POCKETS", SX + 4.5 * CELL, 830, oa, col=ORANGE, size=32, fill=0.9, tcol=INK)
        ungroup(ctx, sa)
    # 40-42: inside and outside the hospital
    ba = P(t, t40 - 0.3, t40 + 0.2) * (1 - P(t, t42 - 0.4, t42))
    if ba > 0:
        group(ctx)
        hospital(ctx, 480, 760, 320, 1.0, lit=0.8)
        ia = P(t, W_(40, "hospital", 1) - 0.4, W_(40, "hospital", 1))
        health_card(ctx, 480, 330, 260, ia, -0.06, "INSURANCE", None)
        tick_mark(ctx, 640, 300, 70, ia)
        label(ctx, "HOSPITAL STAYS: OFTEN COVERED", 480, 840, ia, 26, INSG2, 2)
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.rectangle(860, 260, 3, 620); ctx.fill()
        oa = P(t, W_(40, "outside") - 0.3, W_(40, "outside"))
        clinic(ctx, 1130, 760, 230, P(t, W_(40, "clinic") - 0.3, W_(40, "clinic")))
        chemist(ctx, 1520, 760, 250, P(t, W_(40, "chemist") - 0.3, W_(40, "chemist")), t)
        label(ctx, "OUTSIDE THE HOSPITAL", 1320, 840, oa, 26, ORANGE2, 2)
        # everyday costs
        for k, (w_, lab) in enumerate((("fever", "A FEVER"), ("blood", "A BLOOD TEST"), ("month", "A MONTH OF MEDICINE"))):
            q = P(t, W_(41, w_) - 0.3, W_(41, w_) + 0.2, eback)
            if q <= 0: continue
            x = 1080 + k * 260; y = 330
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
            panel(ctx, x - 115, y - 120, 230, 260, 1.0, r=20, accent=ORANGE)
            if k == 0: thermometer(ctx, x, y - 20, 140, 1.0, 0.85)
            elif k == 1: test_tube(ctx, x, y - 20, 130, 1.0)
            else:
                calendar_month(ctx, x - 30, y - 30, 110, 1.0, done=P(t, W_(41, "month"), W_(41, "month") + 1.2, LIN)); med_bottle(ctx, x + 60, y + 30, 70, 1.0)
            font(ctx, 20, "Black"); lines_in(ctx, lab, x, y + 105, 210, 24, A_(WHITE, 1))
            ctx.restore()
        pa = P(t, W_(41, "pocket") - 0.3, W_(41, "pocket"))
        if pa > 0: chip(ctx, "USUALLY PAID FROM THE POCKET", 1320, 905, pa, col=ORANGE, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ba)
    # 42 (second half) - 43: card in hand, still paying; debate
    ca = P(t, t42 - 0.3, t42 + 0.2)
    if ca > 0:
        group(ctx)
        chemist(ctx, 1240, 800, 380, 1.0, t)
        figure(ctx, 700, 800, 110, ORANGE2, 1.0, bob=2 * math.sin(t * 2))
        health_card(ctx, 600, 520, 200, 1.0, -0.3, "HEALTH CARD", None)
        wallet(ctx, 840, 560, 120, 1.0, fill=1 - P(t, t42, LE(42), LIN), open_=0.4)
        for k in range(5):
            ph = ((t - t42) * 1.1 + k / 5) % 1
            pill(ctx, mix(860, 1080, ph), 560 - 80 * math.sin(ph * math.pi), 36, 18, ORANGE, (1 - ph) * ca)
        label(ctx, "A CARD, AND STILL PAYING FOR MEDICINES", 960, 200, ca, 32, ORANGE2, 2)
        ungroup(ctx, ca)
    ctx.restore()
ev(L(38) - 0.2, "foil", 0.35); ev(W_(39, "forty") - 0.2, "pillpop", 0.45); ev(L(40) - 0.2, "whoosh", 0.3)
ev(W_(40, "clinic") - 0.3, "pop", 0.4); ev(W_(40, "chemist") - 0.3, "pop", 0.4); ev(W_(40, "hospital", 1) - 0.3, "scan", 0.35)
for _w in ("fever", "blood", "month"): ev(W_(41, _w) - 0.3, "pop", 0.4)
ev(W_(41, "pocket") - 0.3, "coins", 0.35); ev(L(42) - 0.2, "whoosh", 0.3)

# =========================================================== I  debate (44)
def scene_debate(ctx, t):
    t44 = L(43)
    ctx.save(); cam(ctx, t, [(t44 - 0.4, 1.04, 960, 560), (LE(43) + 0.3, 1.0, 960, 540)], wob=0.4)
    room(ctx, floor=False)
    headline(ctx, "Experts still debate", 260, t, t44, 64, WHITE, hi={2})
    for k, (lab, w_) in enumerate((("HOW TO COVER EVERYDAY COSTS?", "cover"), ("HOW MUCH MORE SHOULD THE GOVERNMENT SPEND?", "much"))):
        q = P(t, W_(43, w_) - 0.3, W_(43, w_) + 0.3, eback)
        if q <= 0: continue
        x = 560 + k * 800; y = 600
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 330, y - 200, 660, 400, 1.0, r=26, accent=(ORANGE, GOVB)[k])
        if k == 0:
            med_bottle(ctx, x - 70, y + 20, 110, 1.0); test_tube(ctx, x + 60, y - 30, 110, 1.0)
        else:
            hospital(ctx, x, y + 30, 150, 1.0)
        font(ctx, 28, "Black"); lines_in(ctx, lab, x, y + 110, 560, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("cover", "much"): ev(W_(43, _w) - 0.3, "pop", 0.45)

# =========================================================== J  recap (45-48)
def scene_recap(ctx, t):
    t45, t46 = L(44), L(45)
    ctx.save(); cam(ctx, t, [(t45 - 0.4, 1.04, 960, 560), (t46, 1.0, 960, 540), (LE(47) + 0.6, 1.02, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Let us put it together", 200, t, t45 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t46 - 0.3, t46))
    cards = (("THREE PAYERS", "Families, governments and insurance", 45),
             ("64 TO 43 IN 100", "Paid straight from the pocket, in ten years", 46),
             ("EVERYDAY COSTS", "Medicines and tests are still mostly paid by families", 47))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=AMBER)
        if k == 0:
            for j, col in enumerate((ORANGE, GOVB, INSG)): pill(ctx, x - 130 + j * 130, y - 60, 110, 54, col)
        elif k == 1:
            pill_strip(ctx, x - 168, y - 190, 16.8, C13, 1.0); pill_strip(ctx, x - 168, y - 70, 16.8, C23, 1.0)
        else:
            med_bottle(ctx, x - 70, y + 10, 130, 1.0); wallet(ctx, x + 90, y - 50, 130, 1.0, fill=0.3)
        font(ctx, 30, "Black"); lines_in(ctx, big, x, y + 150, 440, 34, A_(AMBER2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 200, 420, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(44) - 0.3, "riser", 0.35)
for _l in (45, 46, 47): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== K  take-away (49-50)
def scene_take(ctx, t):
    t49, t50 = L(48), L(49)
    ha = P(t, t49 - 0.1, t49 + 0.3) * (1 - P(t, t50 - 0.4, t50))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t49 - 0.5, 1.0, 960, 540), (t50, 1.02, 960, 540)], wob=0.4)
        headline(ctx, "One thing to take with you", 540, t, t49, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t50 - 0.2, t50 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t50 - 0.2, 1.12, 800, 620), (W_(49, "hospitals") + 0.3, 1.0, 960, 560), (LE(49) + 1, 1.04, 960, 560)], wob=0.3)
        group(ctx)
        room(ctx)
        cottage(ctx, 420, 820, 250, 1.0, lit=0.8)
        for j, (dx, s_, fe) in enumerate(((-80, 70, False), (10, 62, True), (90, 42, False))):
            figure(ctx, 420 + dx + 420, 840, s_, WHITE, 1.0, female=fe)
        items = (("WHICH COVER DOES MY FAMILY HAVE?", "cover"), ("WHICH NEARBY HOSPITALS ACCEPT IT?", "hospitals"))
        for k, (lab, w_) in enumerate(items):
            q = P(t, W_(49, w_) - 0.4, W_(49, w_) + 0.1, eback)
            if q <= 0: continue
            y = 360 + k * 170
            ctx.save(); ctx.translate(1320, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-1320, -y)
            panel(ctx, 960, y - 65, 720, 130, 1.0, r=22, accent=AMBER)
            if k == 0: health_card(ctx, 1040, y, 110, 1.0, -0.1, "CARD", None)
            else: hospital(ctx, 1035, y + 38, 66, 1.0)
            font(ctx, 26, "Black"); lines_in(ctx, lab, 1340, y + 10, 520, 32, A_(WHITE, 1))
            ctx.restore()
            tick_mark(ctx, 1640, y, 44, P(t, W_(49, w_) + 0.3, W_(49, w_) + 0.7))
        ca = P(t, W_(49, "early") - 0.4, W_(49, "early"))
        if ca > 0: chip(ctx, "KNOW IT BEFORE THE BAD DAY", 1320, 760, ca, size=40, fill=0.9, tcol=INK)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(48) - 0.3, "riser", 0.4); ev(L(49) - 0.1, "whoosh", 0.3); ev(W_(49, "early") - 0.3, "chime", 0.45)
for _w in ("cover", "hospitals"): ev(W_(49, _w) - 0.4, "pop", 0.4); ev(W_(49, _w) + 0.3, "tick", 0.35)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(49) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB, National Health Accounts 2023-24 and Ayushman Bharat PM-JAY. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial or medical advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(49) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(49) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_strip, "blister", 1.0), (L(8) - 0.3, scene_q, "cut", 0.18), (L(10) - 0.6, scene_who, "blister", 1.0),
    (L(17) - 0.6, scene_why, "blister", 1.0), (L(26) - 0.6, scene_change, "blister", 1.0), (L(33) - 0.4, scene_pmjay, "wipe", 0.55),
    (L(38) - 0.6, scene_gap, "blister", 1.0), (L(43) - 0.4, scene_debate, "whip", 0.4),
    (L(44) - 0.4, scene_recap, "zoom", 0.6), (L(48) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "A strip of 100 pills"), (L(8), "Three questions"), (L(10), "Who pays"),
            (L(17), "Why the pocket share matters"), (L(26), "What has changed"), (L(33), "Ayushman Bharat"), (L(38), "What is still unpaid"),
            (L(44), "Recap"), (L(48), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(49) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(17)), (L(17), L(26)), (L(26), L(38))]
QLAB = ("WHO", "WHY", "WHAT")
TRACK_END = L(38)
TRACK_HIDE = [(L(10) - 0.6, L(11) + 0.2), (L(17) - 0.6, L(18) + 0.1), (L(26) - 0.6, L(27) + 0.1), (L(35) - 0.3, L(38))]
LEAKS = [L(3) - 0.6, L(17) - 0.6, L(33) - 0.4, L(44) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(44), L(44) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "sixty"), W_(28, "forty"), W_(36, "fifty")]
AUD = dict(drops=[L(2) - 0.4, W_(7, "Today") - 0.5, W_(19, "large") - 0.5, W_(29, "four", 1) - 0.5, W_(39, "forty") - 0.5],
           progB=[(L(17), L(26))], progC=L(38), intro=L(3),
           beat=[(L(11) + 0.4, L(17) - 0.4), (L(27), L(33) - 0.4), (L(34), L(38) - 0.4), (L(45), L(48) - 0.4)],
           bass0=L(3) + 0.4, take=L(48),
           arp=[(L(3) + 0.4, L(8) - 0.4), (L(22), L(25) - 0.4), (LE(49) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(45) + 0.2], outro=LE(49) + 0.9)
