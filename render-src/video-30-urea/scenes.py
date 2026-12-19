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
from obj29 import pill
from obj30 import *

SRC_P = "Source: PIB, urea price, 20 Mar 2026"
SRC_U = "Source: PIB, urea production, 25 Nov 2026"
SRC_B = "Source: Union Budget 2026-27, Department of Fertilizers"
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
from obj22 import flame
from obj4 import factory
from obj29 import wallet, GOVB, GOVB2
LIN = lambda x: x
WL = 520          # waterline for the big iceberg
BERG_S = 380

def field_bg(ctx, a=1.0, t=0.0, gy=780):
    """dusk over a farm: deep sky, a low sun glow and a dark field with furrows"""
    if a <= 0: return
    g = cairo.LinearGradient(0, -300, 0, gy)
    g.add_color_stop_rgba(0, *hexc("0A1428")[:3], a); g.add_color_stop_rgba(1, *hexc("22304F")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, gy + 400); ctx.fill()
    sp = cairo.RadialGradient(W * 0.7, gy, 20, W * 0.7, gy, 700)
    sp.add_color_stop_rgba(0, *AMBER[:3], 0.18 * a); sp.add_color_stop_rgba(1, *AMBER[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    g = cairo.LinearGradient(0, gy, 0, H)
    g.add_color_stop_rgba(0, *hexc("2B2A2E")[:3], a); g.add_color_stop_rgba(1, *hexc("17161B")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, gy, W + 800, H - gy + 400); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.05 * a); ctx.set_line_width(2)
    for k in range(-14, 15):
        ctx.new_path(); ctx.move_to(W / 2 + k * 30, gy); ctx.line_to(W / 2 + k * 160, H + 300); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.14 * a); ctx.rectangle(-400, gy, W + 800, 2); ctx.fill()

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

def plate(ctx, cx, cy, r, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.save(); ctx.translate(cx, cy + 8); ctx.scale(1, 0.32); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*hexc("E9EDF3")[:3], a); ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.32); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*hexc("C9D2DE")[:3], a); ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.32); ctx.new_path(); ctx.arc(0, 0, r * 0.72, 0, 6.283); ctx.restore(); ctx.fill()

def steam(ctx, cx, cy, t, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        x = cx - 40 + k * 40; ctx.new_path(); ctx.move_to(x, cy)
        for j in range(1, 8): ctx.line_to(x + 10 * math.sin(j * 0.9 + t * 3 + k), cy - j * 12)
        ctx.stroke()

def sack_col(ctx, x, base, n, cell, a=1.0, col=None, t=0.0, label=None):
    """a column of stacked urea sacks, three to a row; n rows can be fractional (the top row is cut)"""
    if a <= 0 or n <= 0: return
    ctx.save(); ctx.rectangle(x - 110, base - n * cell, 220, n * cell + 4); ctx.clip()
    for k in range(int(math.ceil(n))):
        off = 14 if k % 2 else -14
        for j in (-1, 0, 1):
            urea_sack(ctx, x + j * 56 + off * 0.3, base - k * cell, cell * 1.15, a, kg="", coat="neem")
        if col is not None:
            ctx.set_source_rgba(*col[:3], 0.6 * a); ctx.rectangle(x - 95, base - (k + 1) * cell, 190, cell); ctx.fill()
    ctx.restore()

def mini_berg(ctx, cx, cy, s, a=1.0):
    ctx.save(); rrect(ctx, cx - s, cy - s * 0.75, 2 * s, 1.6 * s, 18); ctx.clip()
    sky(ctx, cy - s * 0.25, a); sea(ctx, cy - s * 0.25, 0, a, rays=0)
    iceberg(ctx, cx, cy - s * 0.25, s * 0.55, a); ctx.restore()

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 560), (W_(0, "two"), 1.03, 900, 540), (t1, 1.0, 960, 540), (t2, 1.04, 960, 580), (LE(2) + 0.5, 1.1, 960, 620)], wob=0.4)
    field_bg(ctx, 1.0, t)
    # the sack drops onto the field
    q = P(t, 0.15, 0.75, eback)
    yy = mix(-300, 0, clamp(q, 0, 1.2))
    urea_sack(ctx, 540, 810 + yy, 450, P(t, 0.1, 0.3), kg="45 KG", squash=max(0, 1 - abs(P(t, 0.7, 0.95, LIN) - 0.5) * 2) * (t > 0.6))
    ta = P(t, W_(0, "costs") - 0.3, W_(0, "costs") + 0.3, eback)
    if ta > 0:
        price_tag(ctx, 1160, 430, 380, 130, "", ta, col=AMBER, rot=-0.08 + 0.03 * math.sin(t * 1.6))
        ctx.save(); ctx.translate(1160, 430); ctx.rotate(-0.08 + 0.03 * math.sin(t * 1.6))
        odo(ctx, "₹242", 30, 28, 84, INK, P(t, W_(0, "two") - 0.2, W_(0, "two") + 0.8))
        ctx.restore()
        label(ctx, "WHAT THE FARMER PAYS FOR ONE BAG", 1160, 600, ta * (1 - P(t, t1 - 0.3, t1)), 28, AMBER2, 2)
    # a family lunch costs more
    la = P(t, t1 - 0.2, t1 + 0.4) * (1 - P(t, t2 - 0.3, t2))
    if la > 0:
        for k in range(4):
            plate(ctx, 1000 + (k % 2) * 220, 640 + (k // 2) * 90, 90, la)
            heap(ctx, 1000 + (k % 2) * 220, 640 + (k // 2) * 90, 90, 40, (hexc("F3E6C4"), hexc("E39A3B"), hexc("7FB069"), hexc("C8623C"))[k], la, seed=k)
        steam(ctx, 1110, 590, t, la)
        chip(ctx, "LESS THAN A GOOD FAMILY LUNCH IN MANY TOWNS", 1110, 820, la, size=28, fill=0.85, tcol=INK)
    qa = P(t, W_(2, "cheap") - 0.5, W_(2, "cheap") - 0.2) * (1 - P(t, LE(2) + 0.3, LE(2) + 0.6))
    if qa > 0:
        bubble(ctx, 260, 170, 1400, 110, qa)
        qchips(ctx, t, [("WHY SO CHEAP?", W_(2, "cheap")), ("WHO PAYS THE REST?", W_(2, "who")), ("WHAT ABOUT THE SOIL?", W_(2, "soil"))], 225, qa)
    ctx.restore()
ev(0.62, "sackdrop", 0.55); ev(W_(0, "costs") - 0.3, "pop", 0.45); ev(W_(0, "two") - 0.2, "tick", 0.4)
ev(L(1) - 0.2, "plate", 0.4)
for _w in ("cheap", "who", "soil"): ev(W_(2, _w) - 0.1, "pop", 0.4)

# =========================================================== B  the iceberg (3-6)
def scene_berg(ctx, t):
    t3, t4, t5, t6 = L(3), L(4), L(5), L(6)
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.08, 960, 420), (W_(3, "sack"), 1.0, 960, 480), (t4, 1.12, 1000, 380), (t5 - 0.2, 1.1, 1000, 420),
                             (W_(5, "below"), 0.82, 960, 760), (t6, 0.8, 960, 820), (LE(6) + 0.4, 0.8, 960, 840)], wob=0.4)
    sky(ctx, WL)
    rise = P(t, t3 - 0.4, t3 + 0.9, eback)
    wl_off = mix(260, 0, clamp(rise, 0, 1.2))
    # seabed soil
    hl = 1 - 0.65 * P(t, W_(6, "slowly") - 0.2, LE(6), LIN)
    sea(ctx, WL, t)
    soil_bed(ctx, WL + 760, 1.0, hl, t)
    iceberg_body(ctx, 960, WL + wl_off, BERG_S, 1.0, t)
    sea_top = 0.0
    iceberg_tip(ctx, 960, WL + wl_off, BERG_S)
    # the sack on top
    sq = P(t, W_(3, "sack") - 0.4, W_(3, "sack") + 0.2, eback)
    if sq > 0:
        urea_sack(ctx, 1000, WL + wl_off - 0.53 * BERG_S + 6 + mix(-260, 0, clamp(sq, 0, 1.2)), 120, clamp(sq * 2), kg="45 KG", tilt=0.18)
    # labels
    a4 = P(t, t4 - 0.2, t4 + 0.3)
    if a4 > 0:
        callout(ctx, t, t4, 1120, WL - 110, 1430, WL - 260, "THE PRICE AT THE SHOP", AMBER, 30)
    a5 = P(t, W_(5, "below") - 0.2, W_(5, "below") + 0.6)
    if a5 > 0:
        glow(ctx, 960, WL + 300, 500, ICE, 0.12 * a5)
        label(ctx, "THE HIDDEN COST", 960, WL + 280, a5, 52, WHITE, 4)
        chip(ctx, "PAID BY THE GOVERNMENT", 960, WL + 360, P(t, W_(5, "government") - 0.3, W_(5, "government")), col=GOVB2, size=36, fill=0.9, tcol=INK)
    a6 = P(t, t6 - 0.2, t6 + 0.4)
    if a6 > 0:
        label(ctx, "THE HEALTH OF THE SOIL", 960, WL + 680, a6, 40, mixc(CORAL, AMBER2, hl), 4)
    ctx.restore()
ev(L(3) - 0.4, "splash", 0.45); ev(L(3) - 0.2, "waves", 0.3); ev(W_(3, "sack") - 0.1, "sackdrop", 0.45)
ev(L(4) - 0.1, "pop", 0.4); ev(W_(5, "below") - 0.3, "underwater", 0.5); ev(W_(5, "government") - 0.3, "pop", 0.4)
ev(L(6), "soil", 0.4)
SHAKE.append((W_(3, "sack") + 0.05, 0.5))

# =========================================================== C  three questions (7-8)
def scene_q(ctx, t):
    t7 = L(7)
    ctx.save(); cam(ctx, t, [(t7 - 0.3, 1.04, 960, 540), (L(9), 1.0, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Three questions", 250, t, t7 - 0.35, 60, WHITE, hi={0})
    items = (("WHAT IS UREA, AND WHY SO CHEAP?", W_(8, "what")), ("WHO PAYS THE HIDDEN PART?", W_(8, "who")), ("WHAT DOES IT DO TO FARMING?", W_(8, "what", 1)))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            urea_sack(ctx, x, y + 60, 200, 1.0, kg="45 KG")
        elif k == 1:
            mini_berg(ctx, x, y - 30, 170, 1.0)
        else:
            soil_section(ctx, x - 170, y - 20, 340, 100, 1.0, 0.6, t, worms=False)
            plant(ctx, x, y - 10, 150, 1.0, 0.8, t)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 150, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w, _n in (("what", 0), ("who", 0), ("what", 1)): ev(W_(8, _w, _n) - 0.3, "pop", 0.45)

# =========================================================== D  what urea is, why cheap (9-18)
def scene_food(ctx, t):
    t9, t10, t11, t12, t13, t14, t15, t16, t17, t18 = (L(i) for i in range(9, 19))
    ctx.save(); cam(ctx, t, [(t9 - 0.4, 1.0, 960, 540), (t10, 1.0, 960, 540), (t12, 1.05, 860, 560), (t13, 1.0, 960, 540), (t14, 1.0, 960, 540),
                             (t15, 1.04, 960, 520), (t16, 1.0, 960, 540), (t18, 1.0, 960, 540), (LE(18), 1.05, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t9, t10 + 0.1, 1, "What urea is")
    # A: the plant and its three foods
    aa = P(t, t10 - 0.2, t10 + 0.3) * (1 - P(t, t13 - 0.4, t13))
    if aa > 0:
        group(ctx)
        soil_section(ctx, 240, 760, 820, 220, 1.0, 0.85, t)
        g12 = P(t, W_(12, "green") - 0.3, W_(12, "fast") + 0.4)
        plant(ctx, 650, 790, mix(260, 420, g12), 1.0, mix(0.35, 1.0, g12), t, leaves=8)
        roots(ctx, 650, 790, 160, 1.0)
        bags = (("N", NCOL, "NITROGEN", W_(10, "nitrogen")), ("P", PCOL, "PHOSPHORUS", W_(10, "phosph")), ("K", KCOL, "POTASSIUM", W_(10, "potass")))
        for k, (let, col, nm, ts) in enumerate(bags):
            q = P(t, ts - 0.3, ts + 0.2, eback)
            if q <= 0: continue
            x = 1260 + k * 200
            ctx.save(); ctx.translate(x, 790); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -790)
            nutrient_bag(ctx, x, 790, 170, let, col, 1.0, nm)
            ctx.restore()
        na = P(t, t11 - 0.2, t11 + 0.3)
        if na > 0: chip(ctx, "FARMERS CALL THEM N, P AND K", 1460, 470, na * (1 - P(t, t12 - 0.3, t12)), size=30, fill=0.85, tcol=INK)
        # urea gives N
        ua = P(t, t12 - 0.3, t12 + 0.3, eback)
        if ua > 0:
            urea_sack(ctx, 1260, 560, 210 * clamp(ua, 0.01, 1.1), 1.0, kg="")
            arrow(ctx, 1260, 590, 1260, 640, P(t, t12, t12 + 0.4), NCOL, 6, 16)
            chip(ctx, "THE CHEAPEST WAY TO GIVE NITROGEN", 1330, 270, P(t, W_(12, "cheapest") - 0.3, W_(12, "cheapest")), col=NCOL, size=30, fill=0.9, tcol=INK)
            chip(ctx, "GREEN LEAVES, FAST", 650, 300, P(t, W_(12, "green") - 0.3, W_(12, "green")), col=LEAF2, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    # B: made in factories from gas
    ba = P(t, t13 - 0.3, t13 + 0.3) * (1 - P(t, t14 - 0.4, t14))
    if ba > 0:
        group(ctx)
        waves(ctx, 760, t, 1.0, hexc("123A66"))
        tq = P(t, W_(13, "imports") - 1.2, W_(13, "imports"), eio)
        tanker(ctx, mix(-520, -20, tq), 770, 0.55, tq, label="GAS", t=t)
        chip(ctx, "PARTLY IMPORTED", 180, 560, P(t, W_(13, "imports") - 0.3, W_(13, "imports")), col=hexc("4A7BD1"), size=28, fill=0.9, tcol=WHITE)
        gas_sphere(ctx, 620, 770, 330, P(t, t13 + 0.1, t13 + 0.5))
        fq = P(t, t13 - 0.2, t13 + 0.4, eback)
        if fq > 0:
            ctx.save(); ctx.translate(1140, 760); SC(ctx, clamp(fq, 0, 1.1)); ctx.translate(-1140, -760)
            factory(ctx, 1140, 770, 160, 1.0, t, lit=0.6); ctx.restore()
        ctx.set_source_rgba(*hexc("596379")[:3], 1); ctx.rectangle(720, 700, 300, 14); ctx.fill()
        for k in range(6):
            ph = ((t - t13) * 0.9 + k / 6) % 1
            ctx.set_source_rgba(0.6, 0.85, 1, 0.8 * (1 - abs(ph - 0.5) * 2)); ctx.new_path(); ctx.arc(mix(730, 1010, ph), 707, 5, 0, 6.283); ctx.fill()
        for k in range(4):
            q = P(t, W_(13, "factories") + k * 0.25, W_(13, "factories") + 0.3 + k * 0.25, eback)
            if q > 0: urea_sack(ctx, 1500 + (k % 2) * 170, 790 - (k // 2) * 160, 150 * clamp(q, 0.01, 1.1), 1.0, kg="")
        label(ctx, "MADE IN FACTORIES, MOSTLY FROM NATURAL GAS", 960, 300, P(t, t13 - 0.1, t13 + 0.4), 30, WHITE, 2)
        ungroup(ctx, ba)
    # C: the government fixes the price
    ca = P(t, t14 - 0.3, t14 + 0.3) * (1 - P(t, t16 - 0.4, t16))
    if ca > 0:
        group(ctx)
        govt(ctx, 520, 720, 1.6, 1.0, col=GOVB2)
        label(ctx, "THE GOVERNMENT", 520, 790, 1.0, 30, GOVB2, 3)
        arrow(ctx, 680, 520, 960, 500, P(t, W_(14, "decides"), W_(14, "decides") + 0.5), GOVB2, 6, 18, curve=-0.2)
        tq = P(t, W_(14, "price") - 0.3, W_(14, "price") + 0.3, eback)
        if tq > 0:
            price_tag(ctx, 1260, 500, 420 * clamp(tq, 0.01, 1.1), 150 * clamp(tq, 0.01, 1.1), "₹242", 1.0, size=int(80 * clamp(tq, 0.3, 1)), rot=-0.05)
        chip(ctx, "KEPT LOW SO FARMERS CAN AFFORD IT", 1260, 660, P(t, W_(14, "low") - 0.3, W_(14, "low")), size=30, fill=0.85, tcol=INK)
        chip(ctx, "MARCH 2026", 1260, 300, P(t, W_(15, "March") - 0.3, W_(15, "March")), col=AMBER, size=30, fill=0.2)
        stamp(ctx, "NO PRICE RISE", 1290, 800, t, W_(15, "not") - 0.1, 58, GREEN, -0.08)
        src_tag(ctx, SRC_P, P(t, t15 - 0.3, t15))
        ungroup(ctx, ca)
    # D: two bags and the coating
    da = P(t, t16 - 0.3, t16 + 0.3)
    if da > 0:
        group(ctx)
        ga = 1 - P(t, t18 - 0.3, t18 + 0.2)
        mv = P(t, t18 - 0.3, t18 + 0.4, eio)
        q1 = P(t, t16 - 0.3, t16 + 0.3, eback)
        urea_sack(ctx, mix(720, 330, mv), mix(820, 760, mv), mix(360, 200, mv) * clamp(q1, 0.01, 1.1), 1.0, kg="45 KG", coat="neem")
        price_tag(ctx, 720, 330, 280, 100, "₹242", ga * P(t, W_(16, "two") - 0.3, W_(16, "two")), size=54, rot=-0.06)
        label(ctx, "NEEM COATED, 45 KG", 720, 890, ga * q1, 30, NEEM, 2)
        q2 = P(t, t17 - 0.3, t17 + 0.3, eback)
        if q2 > 0:
            urea_sack(ctx, 1220, 820, 330 * clamp(q2, 0.01, 1.1), ga, kg="40 KG", coat="sulphur")
            price_tag(ctx, 1220, 330, 280, 100, "₹254", ga * P(t, W_(17, "two") - 0.3, W_(17, "two")), size=54, rot=0.05)
            label(ctx, "SULPHUR COATED, 40 KG", 1220, 890, ga * q2, 30, SULPH, 2)
        chip(ctx, "MAXIMUM PRICE, BEFORE TAXES", 960, 210, ga * P(t, W_(16, "before") - 0.3, W_(16, "before")), size=28, fill=0.2)
        src_tag(ctx, SRC_P, ga)
        # the coating, close up
        if mv > 0:
            gx, gy = 900, 560
            granule(ctx, gx, gy, 120 * mv, mv, coat=NEEM, coat_a=1.0)
            for k in range(8):
                ph = ((t - t18) * 0.25 + k / 8) % 1
                ang = k * 0.785
                ctx.set_source_rgba(*NCOL[:3], mv * (1 - ph)); ctx.new_path(); ctx.arc(gx + math.cos(ang) * (175 + ph * 160), gy + math.sin(ang) * (175 + ph * 160), 9, 0, 6.283); ctx.fill()
            label(ctx, "NITROGEN COMES OUT SLOWLY", gx, 840, P(t, W_(18, "slows") - 0.3, W_(18, "slows")), 30, NCOL, 2)
            fq = P(t, W_(18, "factories") - 0.3, W_(18, "factories"))
            factory(ctx, 1440, 620, 70, fq, t, smoke=0.4)
            cross_mark(ctx, 1460, 520, 90, P(t, W_(18, "factories"), W_(18, "factories") + 0.4))
            label(ctx, "HARDER TO MISUSE IN FACTORIES", 1460, 720, fq, 26, CORAL, 2)
        ungroup(ctx, da)
    ctx.restore()
for _w in ("nitrogen", "phosph", "potass"): ev(W_(10, _w) - 0.3, "pop", 0.4)
ev(L(12) - 0.3, "sackdrop", 0.35); ev(W_(12, "green") - 0.3, "sprout", 0.45)
ev(L(13) - 0.2, "whoosh", 0.3); ev(W_(13, "gas") - 0.3, "steamhiss", 0.3); ev(W_(13, "factories") - 0.3, "build", 0.35); ev(W_(13, "imports") - 0.8, "shiphorn", 0.3)
ev(L(14) - 0.2, "whoosh", 0.3); ev(W_(14, "price") - 0.3, "pop", 0.45); ev(W_(15, "not") - 0.1, "stamp", 0.5)
ev(L(16) - 0.3, "sackdrop", 0.4); ev(L(17) - 0.3, "sackdrop", 0.35); ev(L(18) - 0.2, "whoosh", 0.3)
ev(W_(18, "factories"), "error", 0.3)

# =========================================================== E  who pays the hidden part (19-29)
def scene_pay(ctx, t):
    t19, t20, t21, t22, t23, t24, t25, t26, t27, t28, t29 = (L(i) for i in range(19, 30))
    ctx.save(); cam(ctx, t, [(t19 - 0.4, 1.0, 960, 540), (t20, 1.0, 960, 540), (t21, 1.0, 960, 540), (t22, 1.06, 960, 540), (t23, 1.0, 960, 540),
                             (t24, 1.0, 960, 540), (W_(25, "record"), 1.05, 1000, 520), (t26, 1.0, 960, 540), (t28, 1.0, 960, 540), (t29, 1.02, 960, 540),
                             (LE(29) + 0.3, 1.0, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t19, t20 + 0.1, 2, "Who pays the hidden part")
    # A (20-21): iceberg on the left, money from government to companies on the right
    aa = P(t, t20 - 0.2, t20 + 0.3) * (1 - P(t, t22 - 0.4, t22))
    if aa > 0:
        group(ctx)
        ctx.save(); rrect(ctx, 120, 200, 860, 700, 28); ctx.clip()
        sky(ctx, 430); sea(ctx, 430, t, rays=0.6)
        iceberg(ctx, 550, 430, 250, 1.0, 1.0, t)
        urea_sack(ctx, 580, 430 - 0.53 * 250 + 4, 80, 1.0, kg="", tilt=0.18)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(2); rrect(ctx, 120, 200, 860, 700, 28); ctx.stroke()
        chip(ctx, "₹242 AT THE SHOP", 780, 260, 1.0, size=28, fill=0.9, tcol=INK)
        label(ctx, "THE REAL COST", 550, 640, P(t, W_(20, "real") - 0.3, W_(20, "real")), 40, WHITE, 3)
        label(ctx, "OF MAKING OR IMPORTING A BAG", 550, 690, P(t, W_(20, "making") - 0.3, W_(20, "making")), 24, ICE, 2)
        ra = P(t, t21 - 0.3, t21 + 0.3)
        if ra > 0:
            govt(ctx, 1450, 420, 0.75, ra, col=GOVB2)
            label(ctx, "GOVERNMENT", 1450, 460, ra, 26, GOVB2, 3)
            factory(ctx, 1450, 860, 80, P(t, W_(21, "companies") - 0.3, W_(21, "companies")), t, smoke=0.4)
            label(ctx, "FERTILISER COMPANIES", 1450, 900, P(t, W_(21, "companies") - 0.3, W_(21, "companies")), 24, WHITE, 2)
            for k in range(5):
                ph = ((t - t21) * 0.8 + k / 5) % 1
                if t < t21: continue
                coin_stack(ctx, 1450, mix(500, 700, ph), 1, 22, ra * (1 - abs(ph - 0.5) * 2) ** 0.5)
            chip(ctx, "FERTILISER SUBSIDY", 1450, 590, P(t, W_(21, "subsidy") - 0.3, W_(21, "subsidy")), col=AMBER, size=32, fill=0.9, tcol=INK)
            arrow(ctx, 1260, 560, 1040, 560, P(t, W_(21, "gap") - 0.2, W_(21, "gap") + 0.4), AMBER2, 6, 18)
            label(ctx, "PAYS THE GAP", 1150, 530, P(t, W_(21, "gap") - 0.2, W_(21, "gap") + 0.3), 22, AMBER2, 2)
        ungroup(ctx, aa)
    # B (22-23): the yearly bill, and why it jumps
    ba = P(t, t22 - 0.3, t22 + 0.3) * (1 - P(t, t24 - 0.4, t24))
    if ba > 0:
        group(ctx)
        glow(ctx, 960, 430, 420, AMBER, 0.14)
        label(ctx, "DEPARTMENT OF FERTILIZERS, BUDGET 2026-27", 960, 300, 1.0, 28, MUTED, 2)
        odo(ctx, "₹1.71 LAKH CRORE", 960, 450, 120, AMBER2, P(t, W_(22, "one") - 0.2, W_(22, "one") + 0.9))
        sa = P(t, t23 - 0.3, t23 + 0.3)
        if sa > 0:
            wob = P(t, W_(23, "jump") - 0.3, W_(23, "jump") + 0.3, eback)
            flame(ctx, 470, 800, 150, sa, t)
            meter(ctx, 600, 700, 760, 0.35 + 0.4 * wob, sa, col=hexc("5AA9FF"), label="WORLD PRICE OF GAS AND UREA")
            meter(ctx, 600, 820, 760, 0.45 + 0.35 * wob, sa, col=AMBER, label="THE SUBSIDY BILL")
            arrow(ctx, 1420, 800, 1420, 690, wob * sa, CORAL, 6, 18)
        src_tag(ctx, SRC_B, 1.0)
        ungroup(ctx, ba)
    # C (24-27): production in sacks against the need
    cha = P(t, t24 - 0.3, t24 + 0.3) * (1 - P(t, t28 - 0.4, t28))
    if cha > 0:
        group(ctx)
        base = 860; cell = 32
        label(ctx, "UREA MADE IN INDIA, LAKH TONNES A YEAR", 760, 210, 1.0, 26, WHITE, 2)
        font(ctx, 20, "Bold"); text(ctx, "one sack = 25 lakh tonnes", 760, 245, A_(MUTED, 1), align="center")
        bars = (("2014-15", 225, L(24) + 0.2, W_(25, "two")), ("2023-24", 314, W_(25, "three") - 0.4, W_(25, "three")), ("2025-26", 293, W_(26, "two") - 0.4, W_(26, "two")))
        ia = P(t, t27 - 0.3, t27 + 0.5)
        n0 = 293 / 25; n1 = 400 / 25
        for k, (yr, v, ts0, ts) in enumerate(bars):
            x = 420 + k * 340
            n = v / 25 * P(t, ts0, ts + 0.6, LIN)
            sack_col(ctx, x, base, n, cell, 1.0)
            label(ctx, yr, x, base + 44, P(t, ts0, ts0 + 0.4), 26, MUTED, 2)
        # imports fill the gap on the last bar
        if ia > 0:
            x = 1100
            ctx.save(); ctx.translate(0, -n0 * cell)
            sack_col(ctx, x, base, (n1 - n0) * ia, cell, 1.0, col=hexc("4A7BD1"))
            ctx.restore()
            label(ctx, "IMPORTS", 1340, base - (n0 + 2.2) * cell, ia, 30, hexc("7FA8F0"), 2)
            arrow(ctx, 1300, base - (n0 + 2.6) * cell, 1210, base - (n0 + 2.6) * cell, ia, hexc("7FA8F0"), 5, 14)
            chip(ctx, "NEW PLANTS ARE BEING BUILT", 1560, 640, P(t, W_(27, "plants") - 0.3, W_(27, "plants")), size=26, fill=0.2)
        for k, (yr, v, ts0, ts) in enumerate(bars):
            x = 420 + k * 340
            n = v / 25 * P(t, ts0, ts + 0.6, LIN)
            if n > 0:
                font(ctx, 42, "Black")
                if k == 2 and ia > 0:
                    text(ctx, f"{v}", x + 150, base - n * cell + 12, A_(WHITE, 1), align="left")
                else:
                    text(ctx, f"{v}", x, base - n * cell - 24, A_(WHITE, P(t, ts, ts + 0.4)), align="center")
        chip(ctx, "RECORD", 760 - 175, base - 314 / 25 * cell + 30, P(t, W_(25, "record") - 0.3, W_(25, "record")), col=AMBER, size=28, fill=0.9, tcol=INK)
        # the need
        na = P(t, W_(26, "need") - 0.3, W_(26, "need") + 0.3)
        if na > 0:
            yn = base - 400 / 25 * cell
            ctx.set_source_rgba(*CORAL[:3], na); ctx.set_line_width(4); ctx.set_dash([18, 12]); ctx.new_path(); ctx.move_to(240, yn); ctx.line_to(240 + 1180 * na, yn); ctx.stroke(); ctx.set_dash([])
            label(ctx, "NEED: ABOUT 400", 1560, yn + 10, na, 30, CORAL, 2)
        src_tag(ctx, SRC_U, 1.0)
        ungroup(ctx, cha)
    # D (28-29): six new plants and the capacity
    dpa = P(t, t28 - 0.3, t28 + 0.3)
    if dpa > 0:
        group(ctx)
        label(ctx, "6 NEW PLANTS APPROVED", 960, 230, 1.0, 34, AMBER2, 3)
        for k in range(6):
            q = P(t, t28 + k * 0.12, t28 + 0.4 + k * 0.12, eback)
            if q <= 0: continue
            x = 330 + k * 252
            ctx.save(); ctx.translate(x, 470); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -470)
            factory(ctx, x - 10, 470, 55, 1.0, t + k, smoke=0.5, lit=0.5)
            ctx.restore()
            label(ctx, "12.7", x, 530, P(t, W_(28, "twelve") - 0.2, W_(28, "twelve") + 0.3), 34, WHITE, 1)
        font(ctx, 22, "Bold"); text(ctx, "lakh tonnes a year each", 960, 580, A_(MUTED, P(t, W_(28, "twelve"), W_(28, "twelve") + 0.4)), align="center")
        ca = P(t, t29 - 0.3, t29 + 0.3)
        if ca > 0:
            label(ctx, "ASSESSED CAPACITY TO MAKE UREA, LAKH TONNES A YEAR", 960, 680, ca, 24, MUTED, 2)
            for j, (yr, v, ts) in enumerate((("2014-15", 207.5, t29), ("2026-27", 269.4, W_(29, "two")))):
                y = 740 + j * 90
                w = 1000 * v / 300 * P(t, ts - 0.2, ts + 0.8)
                label(ctx, yr, 380, y + 34, ca, 26, MUTED, 1, align="right")
                ctx.set_source_rgba(*(GOVB if j == 0 else AMBER)[:3], ca); rrect(ctx, 410, y, max(20, w), 48, 12); ctx.fill()
                font(ctx, 32, "Black"); text(ctx, ("207.5" if j == 0 else "269"), 430 + w, y + 36, A_(WHITE, P(t, ts + 0.4, ts + 0.8)), align="left")
        src_tag(ctx, SRC_U, 1.0)
        ungroup(ctx, dpa)
    ctx.restore()
ev(L(20) - 0.2, "splash", 0.35); ev(W_(20, "real") - 0.3, "underwater", 0.35); ev(W_(21, "subsidy") - 0.3, "coins", 0.4); ev(W_(21, "gap") - 0.2, "swish", 0.3)
ev(L(22) - 0.2, "whoosh", 0.3); ev(W_(22, "one") - 0.2, "tick", 0.45); ev(W_(23, "jump") - 0.3, "riser", 0.35)
ev(L(24) - 0.2, "whoosh", 0.3)
for _ts in (W_(25, "two"), W_(25, "three"), W_(26, "two")): ev(_ts - 0.4, "stack", 0.4)
ev(W_(25, "record") - 0.3, "chime", 0.4); ev(W_(26, "need") - 0.3, "draw", 0.35); ev(L(27) - 0.2, "shiphorn", 0.3); ev(L(27) + 0.1, "stack", 0.35)
ev(L(28) - 0.1, "build", 0.4); ev(W_(28, "twelve") - 0.2, "pop", 0.35); ev(L(29) - 0.1, "slide", 0.35)

# =========================================================== F  what cheap urea does (30-38)
def scene_farm(ctx, t):
    t30, t31, t32, t33, t34, t35, t36, t37, t38 = (L(i) for i in range(30, 39))
    ctx.save(); cam(ctx, t, [(t30 - 0.4, 1.0, 960, 540), (t31, 1.0, 960, 540), (t33, 1.0, 960, 540), (t34, 1.0, 960, 540), (W_(35, "eleven"), 1.05, 900, 520),
                             (t36, 1.0, 960, 540), (t37, 1.0, 960, 540), (LE(38), 1.04, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t30, t31 + 0.1, 3, "What cheap urea does")
    # A (31-35): three heaps; plates, then plant foods, then the mason's mix
    aa = P(t, t31 - 0.3, t31 + 0.3) * (1 - P(t, t36 - 0.4, t36))
    if aa > 0:
        group(ctx)
        base = 800
        soilm = P(t, t32 - 0.3, t32 + 0.3)
        mixr = P(t, t33 - 0.3, t33 + 0.4, eio)
        over = P(t, t34, LE(35), eio)
        food_cols = (hexc("F3E6C4"), hexc("E39A3B"), hexc("7FB069"))
        npk_cols = (NCOL, PCOL, KCOL)
        unit = 34
        for k in range(3):
            x = 560 + k * 400
            plate(ctx, x, base + 6, 170, 1 - soilm)
            # height: plates (cheap middle grows), then 4:2:1, then 10.9:4.1:1
            h_food = (110 + 170 * P(t, W_(31, "more") - 0.4, W_(31, "more") + 0.6), 110, 110)[k]
            h_npk = (130, 130, 130)[k]
            h_rec = (4, 2, 1)[k] * unit
            h_act = (10.9, 4.1, 1)[k] * unit
            hh = mix(mix(h_food, h_npk, soilm), h_rec, mixr)
            hh = mix(hh, h_act, over)
            col = mixc(food_cols[k], npk_cols[k], soilm)
            heap(ctx, x, base, 300, hh, col, 1.0, seed=k + 3)
            if mixr > 0:
                rl = ("4 parts", "2 parts", "1 part")[k] if over < 0.5 else ("about 11", "4", "1")[k]
                font(ctx, 34, "Black"); text(ctx, rl, x, base - hh - 26, A_(GREEN if over < 0.5 else CORAL, mixr * abs(over - 0.5) * 2), align="center")
            # labels
            lab_food = ("CHEAP", "COSTLY", "COSTLY")[k]
            price_tag(ctx, x + 120, base - 200, 170, 60, lab_food, (1 - soilm) * P(t, t31 - 0.1, t31 + 0.4), col=(AMBER if k == 0 else hexc("8A9BB8")), size=26, money=False, rot=0.1)
            if soilm > 0:
                font(ctx, 64, "Black"); text(ctx, "NPK"[k], x, base + 80, A_(npk_cols[k], soilm), align="center")
                lab = ("NITROGEN", "PHOSPHORUS", "POTASSIUM")[k]
                font(ctx, 22, "Black"); text(ctx, lab, x, base + 112, A_(MUTED, soilm), align="center", spacing=2)
            if mixr > 0:
                font(ctx, 24, "Bold"); text(ctx, ("like cement", "like sand", "like stone")[k], x, base + 145, A_(WHITE, mixr * (1 - over) * P(t, W_(33, "mason") - 0.3, W_(33, "mason"))), align="center")
        if soilm > 0:
            label(ctx, "SOIL IS THE SAME", 960, 250, soilm * (1 - mixr), 40, WHITE, 3)
        if mixr > 0:
            figure(ctx, 180, base, 70, hexc("E0874A"), mixr * (1 - over))
            shovel(ctx, 250, base - 70, 0.6 + 0.25 * math.sin(t * 3), 150, mixr * (1 - over))
            chip(ctx, "RECOMMENDED: ABOUT 4 : 2 : 1", 960, 250, mixr * (1 - over), col=GREEN, size=36, fill=0.9, tcol=INK)
        if over > 0:
            chip(ctx, "MUCH MORE NITROGEN THAN THE MIX", 960, 250, over * (1 - P(t, t35 - 0.3, t35)), col=CORAL, size=34, fill=0.9, tcol=INK)
            oa = P(t, W_(35, "eleven") - 0.3, W_(35, "eleven"))
            chip(ctx, "2023-24: CLOSE TO 11 : 4 : 1", 1280, 250, oa, col=CORAL, size=36, fill=0.9, tcol=INK)
            chip(ctx, "SOME REPORTS, CITING THE ECONOMIC SURVEY", 1280, 320, P(t, W_(35, "reports") - 0.3, W_(35, "reports")), size=22, fill=0.2)
        ungroup(ctx, aa)
    # B (36): three harms
    ba = P(t, t36 - 0.3, t36 + 0.3) * (1 - P(t, t37 - 0.4, t37))
    if ba > 0:
        group(ctx)
        hp = P(t, W_(36, "harm") - 0.3, W_(36, "soil") + 1.2, LIN)
        for k in range(3):
            x = 400 + k * 560; y = 560
            ts = (L(36) + 0.4, W_(36, "pollute"), W_(36, "smaller"))[k]
            q = P(t, ts - 0.4, ts + 0.2, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 240, y - 260, 480, 520, 1.0, r=26, accent=CORAL)
            if k == 0:
                soil_section(ctx, x - 190, y - 170, 380, 260, 1.0, 1 - 0.8 * hp, t)
                lab = "HARMS THE SOIL OVER TIME"
            elif k == 1:
                pa = P(t, ts, ts + 1.0, LIN)
                water_drop(ctx, x, y - 40, 150, 1.0, col=mixc(hexc("5AA9E6"), hexc("7C8B5A"), pa))
                lab = "CAN POLLUTE WATER"
            else:
                for j, hgt in enumerate((150, 90, 50, 25, 12)):
                    bq = P(t, ts - 0.2 + j * 0.15, ts + 0.2 + j * 0.15)
                    ctx.set_source_rgba(*LEAF2[:3], bq); rrect(ctx, x - 170 + j * 72, y + 70 - hgt * bq, 50, hgt * bq, 8); ctx.fill()
                font(ctx, 20, "Bold"); text(ctx, "extra yield from each extra bag", x, y + 110, A_(MUTED, 1), align="center")
                lab = "SMALLER GAINS FOR EACH BAG"
            font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 190, 420, 32, A_(WHITE, 1))
            ctx.restore()
        ungroup(ctx, ba)
    # C (37-38): the smaller bag
    ca = P(t, t37 - 0.3, t37 + 0.3)
    if ca > 0:
        group(ctx)
        sh = P(t, W_(37, "fifty") + 0.4, W_(37, "five") + 0.3, eio)
        kg = "50 KG" if sh < 0.5 else "45 KG"
        urea_sack(ctx, 700, 820, mix(420, 378, sh), 1.0, kg=kg)
        if sh > 0:
            ctx.set_source_rgba(1, 1, 1, 0.25 * sh); ctx.set_dash([10, 8]); ctx.set_line_width(3)
            rrect(ctx, 700 - 0.36 * 420, 820 - 420, 0.72 * 420, 420, 30); ctx.stroke(); ctx.set_dash([])
        label(ctx, "50 KG", 380, 470, P(t, W_(37, "fifty") - 0.3, W_(37, "fifty")), 48, MUTED, 2)
        strike(ctx, 310, 450, 455, P(t, W_(37, "five") - 0.2, W_(37, "five") + 0.2))
        label(ctx, "45 KG", 380, 560, P(t, W_(37, "five") - 0.1, W_(37, "five") + 0.3), 56, AMBER2, 2)
        price_tag(ctx, 1150, 420, 300, 110, "₹242", P(t, W_(37, "price") - 0.3, W_(37, "price")), size=58, rot=-0.06)
        chip(ctx, "SAME PRICE", 1150, 540, P(t, W_(37, "same") - 0.3, W_(37, "same")), col=AMBER, size=32, fill=0.9, tcol=INK)
        na = P(t, t38 - 0.3, t38 + 0.3)
        if na > 0:
            for k in range(5):
                plant(ctx, 1080 + k * 120, 820, 160 + 10 * (k % 2), na, 0.8, t)
            for k in range(6):
                ph = ((t - t38) * 0.6 + k / 6) % 1
                granule(ctx, 1080 + k * 95, mix(620, 800, ph), 9, na * (1 - ph))
            chip(ctx, "A LITTLE LESS IN EACH FIELD", 1320, 300, P(t, W_(38, "less") - 0.3, W_(38, "less")), col=GREEN, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    ctx.restore()
ev(W_(31, "more") - 0.4, "scoop", 0.4); ev(L(32) - 0.2, "soil", 0.4); ev(L(33) - 0.1, "shovel", 0.45); ev(W_(33, "mason"), "shovel", 0.35)
ev(L(34) - 0.1, "sand", 0.4); ev(W_(35, "eleven") - 0.3, "impact", 0.45)
for _w in ("soil", "pollute", "smaller"): ev(W_(36, _w) - 0.4, "pop", 0.4)
ev(W_(37, "fifty") - 0.3, "pop", 0.35); ev(W_(37, "five") - 0.2, "squeak", 0.35); ev(W_(37, "same") - 0.3, "stamp", 0.35)
ev(L(38) - 0.2, "sprout", 0.4)

# =========================================================== G  the debate (39-41)
def scene_debate(ctx, t):
    t39, t40, t41 = L(39), L(40), L(41)
    ctx.save(); cam(ctx, t, [(t39 - 0.4, 1.04, 960, 560), (t40, 1.0, 960, 540), (t41, 1.0, 960, 540), (LE(41) + 0.3, 1.04, 960, 540)], wob=0.4)
    room(ctx)
    pa = P(t, t39 - 0.3, t39 + 0.3) * (1 - P(t, t41 - 0.4, t41))
    if pa > 0:
        group(ctx)
        headline(ctx, "Experts suggest different paths", 220, t, t39, 54, WHITE, hi={2})
        # left: higher price plus money per acre
        panel(ctx, 170, 320, 760, 560, 1.0, r=26, accent=AMBER)
        price_tag(ctx, 420, 470, 240, 90, "PRICE", 1.0, size=34, money=False, rot=-0.05)
        arrow(ctx, 590, 520, 590, 410, P(t, W_(39, "higher") - 0.3, W_(39, "higher") + 0.3), CORAL, 7, 20)
        figure(ctx, 760, 780, 85, hexc("E0874A"), P(t, W_(39, "farmers") - 0.3, W_(39, "farmers")))
        for k in range(4):
            ph = ((t - W_(39, "money")) * 0.8 + k / 4) % 1
            if t < W_(39, "money") - 0.2: break
            coin_stack(ctx, mix(420, 720, ph), mix(640, 640, ph) - 40 * math.sin(ph * math.pi), 1, 22, (1 - ph))
        chip(ctx, "MONEY FOR EACH ACRE", 550, 820, P(t, W_(39, "acre") - 0.3, W_(39, "acre")), col=GREEN, size=28, fill=0.9, tcol=INK)
        # right: worry for small farmers at sowing
        qa = P(t, t40 - 0.3, t40 + 0.3)
        panel(ctx, 990, 320, 760, 560, qa, r=26, accent=CORAL)
        if qa > 0:
            figure(ctx, 1220, 780, 85, hexc("E0874A"), qa)
            wallet(ctx, 1420, 640, 120, qa, fill=0.0, open_=0.6)
            for k in range(5):
                plant(ctx, 1520 + k * 40, 760, 50, qa, 0.6, t)
            chip(ctx, "LITTLE CASH AT SOWING TIME", 1370, 820, P(t, W_(40, "cash") - 0.3, W_(40, "cash")), col=CORAL, size=28, fill=0.9, tcol=INK)
            label(ctx, "A PRICE RISE COULD HURT", 1370, 420, qa, 26, CORAL, 2)
        ungroup(ctx, pa)
    ta = P(t, t41 - 0.3, t41 + 0.4)
    if ta > 0:
        group(ctx)
        headline(ctx, "Economists still debate the balance", 220, t, t41, 54, WHITE, hi={4})
        d = (0.34 + 0.12 * math.sin(t * 0.9), 0.33 + 0.12 * math.sin(t * 0.9 + 2.1), 0.33 + 0.12 * math.sin(t * 0.9 + 4.2))
        ta2 = P(t, t41 - 0.2, t41 + 0.5)
        tri_balance(ctx, 960, 660, 310, ("CHEAP FERTILISER", "SOIL HEALTH", "BUDGET COST"), (AMBER2, LEAF2, GOVB2), d, ta2, t)
        ia = P(t, t41 + 0.2, t41 + 0.8)
        urea_sack(ctx, 1200, 480, 100, ia, kg="")
        plant(ctx, 1420, 870, 120, ia, 0.9, t)
        govt(ctx, 490, 870, 0.6, ia, col=GOVB2)
        ungroup(ctx, ta)
    ctx.restore()
ev(L(39) - 0.2, "whoosh", 0.3); ev(W_(39, "higher") - 0.3, "rise", 0.35); ev(W_(39, "money") - 0.2, "coins", 0.35)
ev(L(40) - 0.2, "pop", 0.35); ev(W_(40, "cash") - 0.3, "pop", 0.35); ev(L(41) - 0.2, "chime", 0.35)

# =========================================================== H  recap (42-45)
def scene_recap(ctx, t):
    t42, t43 = L(42), L(43)
    ctx.save(); cam(ctx, t, [(t42 - 0.4, 1.04, 960, 560), (t43, 1.0, 960, 540), (LE(45) + 0.6, 1.02, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Let us put it together", 200, t, t42 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t43 - 0.3, t43))
    cards = (("THE CHEAPEST PLANT FOOD", "The government keeps the price of urea low", 43),
             ("₹1.71 LAKH CRORE", "The hidden part: the budget for all fertilisers, 2026-27", 44),
             ("OFTEN OVERUSED", "Cheap urea means more nitrogen than the soil needs", 45))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=AMBER)
        if k == 0:
            urea_sack(ctx, x, y + 50, 220, 1.0, kg="45 KG")
        elif k == 1:
            mini_berg(ctx, x, y - 40, 190, 1.0)
        else:
            for j, (hh, col) in enumerate(((190, NCOL), (70, PCOL), (20, KCOL))):
                heap(ctx, x - 140 + j * 140, y + 50, 120, hh, col, 1.0, seed=j)
        font(ctx, 30, "Black"); lines_in(ctx, big, x, y + 150, 440, 34, A_(AMBER2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 200, 420, 30, A_(WHITE, 1))
        ctx.restore()
    src_tag(ctx, SRC_B, P(t, L(44) - 0.3, L(44)) * (1 - P(t, L(45) - 0.3, L(45))))
    ctx.restore()
ev(L(42) - 0.3, "riser", 0.35)
for _l in (43, 44, 45): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== I  take-away (46-47)
def scene_take(ctx, t):
    t46, t47 = L(46), L(47)
    ha = P(t, t46 - 0.1, t46 + 0.3) * (1 - P(t, t47 - 0.4, t47))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t46 - 0.5, 1.0, 960, 540), (t47, 1.02, 960, 540)], wob=0.4)
        room(ctx, floor=False)
        headline(ctx, "One thing to take with you", 540, t, t46, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t47 - 0.2, t47 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t47 - 0.2, 1.12, 960, 420), (W_(47, "someone"), 0.9, 960, 620), (W_(47, "soil"), 0.82, 960, 760), (LE(47) + 1, 0.8, 960, 780)], wob=0.3)
        group(ctx)
        sky(ctx, WL); sea(ctx, WL, t)
        hl = 1 - 0.7 * P(t, W_(47, "soil") - 0.3, LE(47) + 0.5, LIN)
        soil_bed(ctx, WL + 760, 1.0, hl, t)
        iceberg(ctx, 960, WL, BERG_S, 1.0, 1.0, t)
        urea_sack(ctx, 1000, WL - 0.53 * BERG_S + 6, 120, 1.0, kg="45 KG", tilt=0.18)
        chip(ctx, "A LOW PRICE", 1450, WL - 170, P(t, W_(47, "low") - 0.3, W_(47, "low")), col=AMBER, size=40, fill=0.9, tcol=INK)
        chip(ctx, "IS NOT A LOW COST", 960, WL + 320, P(t, W_(47, "cost") - 0.3, W_(47, "cost")), col=WHITE, size=48, fill=0.9, tcol=INK)
        label(ctx, "SOMEONE ALWAYS PAYS THE HIDDEN PART", 960, WL + 430, P(t, W_(47, "someone") - 0.3, W_(47, "someone")), 32, ICE, 3)
        label(ctx, "SOMETIMES, THE SOIL ITSELF", 960, WL + 640, P(t, W_(47, "soil") - 0.3, W_(47, "soil")), 40, CORAL, 3)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(46) - 0.3, "riser", 0.4); ev(L(47) - 0.1, "splash", 0.35); ev(W_(47, "cost") - 0.3, "chime", 0.45); ev(W_(47, "soil") - 0.3, "underwater", 0.4)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB (March and November 2026) and the Union Budget 2026-27. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial or farming advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(47) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(47) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_berg, "ice", 1.0), (L(7) - 0.3, scene_q, "cut", 0.18), (L(9) - 0.6, scene_food, "ice", 1.0),
    (L(19) - 0.6, scene_pay, "ice", 1.0), (L(30) - 0.6, scene_farm, "ice", 1.0), (L(39) - 0.4, scene_debate, "whip", 0.4),
    (L(42) - 0.4, scene_recap, "zoom", 0.6), (L(46) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The iceberg"), (L(7), "Three questions"), (L(9), "What urea is"),
            (L(19), "Who pays the hidden part"), (L(30), "What cheap urea does"), (L(39), "The debate"),
            (L(42), "Recap"), (L(46), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(47) + 0.5, DUR + 1)]
QSPAN = [(L(9), L(19)), (L(19), L(30)), (L(30), L(39))]
QLAB = ("CHEAP", "WHO PAYS", "SOIL")
TRACK_END = L(39)
TRACK_HIDE = [(L(9) - 0.6, L(10) + 0.2), (L(19) - 0.6, L(20) + 0.1), (L(30) - 0.6, L(31) + 0.1)]
LEAKS = [L(3) - 0.6, L(19) - 0.6, L(39) - 0.4, L(42) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(42), L(42) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "two"), W_(22, "one")]
AUD = dict(drops=[L(2) - 0.4, W_(5, "below") - 0.5, W_(22, "one") - 0.5, W_(25, "record") - 0.5, W_(35, "eleven") - 0.5],
           progB=[(L(19), L(30))], progC=L(30), intro=L(3),
           beat=[(L(10) + 0.4, L(19) - 0.4), (L(20), L(30) - 0.4), (L(31), L(39) - 0.4), (L(43), L(46) - 0.4)],
           bass0=L(3) + 0.4, take=L(46),
           arp=[(L(3) + 0.4, L(7) - 0.4), (L(24), L(28) - 0.4), (LE(47) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(43) + 0.2], outro=LE(47) + 0.9)
