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
from obj23 import jute_sack, godown, ration_shop, ration_card
from obj24 import tanker, waves, mustard
from obj22 import water_drop
from obj17 import gavel
from obj26 import paddle, wheat_ear, paddy_stalk, crop_tile, cost_tower
from obj27 import *

SRC_E = "Source: PIB factsheet on ethanol blending, Jul 2026"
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

from obj11 import car
from obj13 import coin_stack
from obj4 import factory
from obj8 import dollar_drop

def forecourt(ctx, a=1.0):
    """petrol station forecourt at night: canopy lights and a concrete floor"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0C1428")[:3], a); g.add_color_stop_rgba(1, *hexc("17223A")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    ctx.set_source_rgba(*hexc("E8ECF2")[:3], 0.9 * a); ctx.rectangle(-400, 40, W + 800, 46); ctx.fill()
    ctx.set_source_rgba(*PUMP[:3], a); ctx.rectangle(-400, 86, W + 800, 12); ctx.fill()
    for k in range(6):
        x = 160 + k * 320
        sp = cairo.RadialGradient(x, 100, 10, x, 600, 700)
        sp.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.12 * a); sp.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
        ctx.set_source(sp); ctx.move_to(x - 40, 98); ctx.line_to(x + 40, 98); ctx.line_to(x + 320, 1100); ctx.line_to(x - 320, 1100); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(1, 1, 0.9, 0.9 * a); rrect(ctx, x - 40, 98, 80, 8, 4); ctx.fill()
    ctx.set_source_rgba(*hexc("222C40")[:3], a); ctx.rectangle(-400, 900, W + 800, 600); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.08 * a)
    for k in range(-3, 24): ctx.rectangle(-400 + k * 120, 900, 3, 300); ctx.fill()

def money_bar(ctx, x, base, w, hh, col, a=1.0):
    if a <= 0 or hh <= 0: return
    g = cairo.LinearGradient(0, base - hh, 0, base)
    g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.45)[:3], a)
    ctx.set_source(g); rrect(ctx, x - w / 2, base - hh, w, hh, 12); ctx.fill()

CUPX = [540, 780, 1020, 1260, 1500]

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t1, t2 = L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.15, 820, 560), (W_(0, "fifth") + 0.3, 1.0, 960, 540), (t1, 1.0, 960, 540), (LE(1), 1.06, 1100, 520), (t2, 1.0, 960, 540)], wob=0.4)
    forecourt(ctx)
    pour = P(t, 0.2, W_(0, "fifth") - 0.2)
    fuel_pump(ctx, 420, 900, 560, 1.0, digits=f"{min(1.0, pour * 1.0):.3f} L", t=t, nozzle_to=(820, 380) if pour < 1 else None)
    if 0 < pour < 1: pour_stream(ctx, 826, 392, 900, 430, 1.0, PETROL, t)
    # one litre cup: petrol to 4/5, then ethanol layer appears
    fill_p = 0.8 * pour
    cx, base, sz = 960, 840, 440
    measuring_cup(ctx, cx, base, sz, fill=0.0, a=1.0, marks=True)
    lt_ = lambda f: base - 12 - (sz - 26) * f
    ctx.save(); rrect(ctx, cx - sz * 0.36 + 6, base - sz, sz * 0.72 - 12, sz - 6, 16); ctx.clip()
    ctx.set_source_rgba(*PETROL[:3], 0.95); ctx.rectangle(cx - 200, lt_(fill_p), 400, base - lt_(fill_p)); ctx.fill()
    ea = P(t, W_(0, "fifth") - 0.4, W_(0, "fifth") + 0.4, eo3)
    if ea > 0:
        ctx.set_source_rgba(*ETH[:3], 0.95); ctx.rectangle(cx - 200, lt_(0.8 + 0.2 * ea), 400, lt_(0.8) - lt_(0.8 + 0.2 * ea) + 1); ctx.fill()
    ctx.restore()
    measuring_cup(ctx, cx, base, sz, fill=0.0, a=1.0, marks=True)
    label(ctx, "1 LITRE OF PETROL", cx, base + 44, P(t, 0.3, 0.8), 30, WHITE, 3)
    if ea > 0:
        y0, y1 = lt_(1.0), lt_(0.8)
        ctx.set_source_rgba(*ETH[:3], ea); ctx.set_line_width(4)
        ctx.move_to(cx + 220, y0); ctx.line_to(cx + 240, y0); ctx.line_to(cx + 240, y1); ctx.line_to(cx + 220, y1); ctx.stroke()
        label(ctx, "ABOUT ONE FIFTH", cx + 260, (y0 + y1) / 2 + 10, ea, 34, ETH, 2, align="left")
        label(ctx, "NOT FROM CRUDE OIL", cx + 260, (y0 + y1) / 2 + 50, P(t, W_(0, "crude") - 0.3, W_(0, "crude")), 24, WHITE, 3, align="left")
    # line 1: sugarcane and grain fly in to the ethanol layer
    for k, (w_, kind) in enumerate((("sugarcane", 0), ("grain", 1))):
        q = P(t, W_(1, w_) - 0.3, W_(1, w_) + 0.6, eio)
        if q <= 0: continue
        x0, y0 = (1560, 820) if k == 0 else (1720, 820)
        tx, ty = cx + 40, lt_(0.9)
        x = mix(x0, tx, q * 0.0 if q < 1 else 0); x = x0; y = y0
        sa = 1 - P(t, t2 - 0.4, t2)
        if kind == 0: sugarcane(ctx, x, y + 60, 280, clamp(q * 3) * sa, sway=math.sin(t * 2))
        else: maize(ctx, x, y - 60, 150, clamp(q * 3) * sa, rot=0.3)
        arrow(ctx, x - 40, y - 200, cx + 230, lt_(0.95), clamp(q) * sa, ETH2, lw=4, head=14, curve=0.3, dash=True)
    label(ctx, "GROWN ON INDIAN FARMS", 1640, 560, P(t, W_(1, "farms") - 0.3, W_(1, "farms")) * (1 - P(t, t2 - 0.4, t2)), 26, ETH, 3)
    ctx.restore()
    if t > t2 - 0.3:
        b = P(t, t2 - 0.3, t2)
        dim(ctx, b)
        if t > W_(2, "ethanol") - 0.3:
            stamp(ctx, "ETHANOL", 960, 330, t, W_(2, "ethanol") - 0.1, 90, ETH, rot=-0.05)
        qb = P(t, W_(2, "why") - 0.3, W_(2, "why"))
        bubble(ctx, 260, 480, 1400, 150, qb)
        headline(ctx, "Why is it in our fuel, and what does it cost?", 565, t, W_(2, "why") - 0.1, 54, WHITE, hi={0, 9}, a=qb)
    src_tag(ctx, SRC_E, P(t, 0.4, 1.0) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "fuelpour", 0.45); ev(0.3, "riser", 0.3); ev(W_(0, "fifth") - 0.4, "glug", 0.5); ev(W_(0, "fifth"), "chime", 0.4)
ev(W_(1, "sugarcane") - 0.3, "leaf", 0.4); ev(W_(1, "grain") - 0.3, "pop", 0.4)
ev(W_(2, "ethanol") - 0.15, "stamp", 0.55); ev(W_(2, "why") - 0.3, "swish", 0.4)

# =========================================================== B  five cups (3-6)
def scene_cups(ctx, t):
    t3, t4, t5, t6 = L(3), L(4), L(5), L(6)
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.15, 960, 620), (t3 + 1.5, 1.0, 960, 540), (t5, 1.0, 960, 540), (W_(5, "fifth") + 0.2, 1.12, 1300, 560),
                             (t6, 1.0, 960, 540), (LE(6) + 0.5, 1.05, 960, 560)], wob=0.4)
    forecourt(ctx)
    fuel_pump(ctx, 220, 900, 520, 1.0, digits="5 CUPS", t=t)
    ago = P(t, t4 - 0.3, t4 + 0.2) * (1 - P(t, t5 - 0.3, t5))
    now = P(t, t5 - 0.3, t5 + 0.2)
    chip(ctx, "TEN YEARS AGO", 1020, 250, ago, size=30, col=MUTED, tcol=WHITE)
    chip(ctx, "TODAY", 1020, 250, now * (1 - P(t, t6 - 0.3, t6)), size=30)
    pour = P(t, W_(6, "pour") - 0.3, W_(6, "pour") + 0.9, eio)
    for k, x in enumerate(CUPX):
        q = P(t, t3 + 0.2 + k * 0.15, t3 + 0.6 + k * 0.15, eback)
        if q <= 0: continue
        fl = P(t, t4 - 0.2 + k * 0.12, t4 + 0.4 + k * 0.12)
        col = PETROL
        if k == 4:
            sw = P(t, W_(5, "fifth") - 0.4, W_(5, "fifth") + 0.3)
            col = mixc(PETROL, ETH, sw)
        ca = 1 - pour
        if ca <= 0: continue
        xx = mix(x, 1020, pour); yy = 860 - 160 * pour
        ctx.save(); ctx.translate(xx, yy); SCy(ctx, clamp(q, 0, 1.1) * (1 - 0.5 * pour)); ctx.translate(-xx, -yy)
        measuring_cup(ctx, xx, yy, 250, fill=fl, col=col, a=ca, wob=math.sin(t * 3 + k) * 0.3)
        ctx.restore()
        ia = fl * ca
        if k < 4 or t < W_(5, "fifth") - 0.4:
            oil_barrel(ctx, xx, 560, 110, ia)
            if k < 4: mini_ship(ctx, xx, 400, 44, ia * now)
        else:
            sg = P(t, W_(5, "sugar") - 0.4, W_(5, "sugar"))
            sugar_mill(ctx, xx - 30, 560, 150, ia * sg, t)
            mini_field(ctx, xx + 70, 420, 40, ia * P(t, W_(5, "grain") - 0.4, W_(5, "grain")))
        lab = "CRUDE OIL" if (k < 4 or t < W_(5, "fifth") - 0.2) else "ETHANOL"
        label(ctx, lab, xx, 905, ia, 24, ETH if lab == "ETHANOL" else WHITE, 2)
    if pour > 0:
        car(ctx, 1020, 900, 480, hexc("5B8DEF"), pour)
        fuel_gauge(ctx, 1020, 470, 110, 0.95 * P(t, W_(6, "pour") + 0.5, W_(6, "tank") + 0.6), pour)
        label(ctx, "4 CUPS PETROL + 1 CUP ETHANOL", 1020, 320, pour, 28, WHITE, 3)
        label(ctx, "THE FUEL IN YOUR TANK", 1020, 265, P(t, W_(6, "tank") - 0.3, W_(6, "tank")), 34, ETH, 3)
    ctx.restore()
for _k in range(5): ev(L(3) + 0.2 + _k * 0.15, "glass", 0.25)
ev(L(4) - 0.2, "fuelpour", 0.4); ev(L(5) - 0.3, "whoosh", 0.3); ev(W_(5, "fifth") - 0.4, "glug", 0.5); ev(W_(5, "sugar") - 0.3, "pop", 0.35)
ev(W_(6, "pour") - 0.2, "fuelpour", 0.5); ev(W_(6, "tank") - 0.2, "chime", 0.4)

# =========================================================== C  three questions (7-8)
def scene_q(ctx, t):
    t7 = L(7)
    ctx.save(); cam(ctx, t, [(t7 - 0.3, 1.04, 960, 540), (L(9), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 250, t, t7 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHAT IS ETHANOL?", "ethanol"), ("WHY MIX IT INTO PETROL?", "mix"), ("WHAT DOES THE MIXING COST?", "cost"))):
        q = P(t, W_(8, w_) - 0.3, W_(8, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            flask(ctx, x, y + 100, 230, 1.0, t)
        elif k == 1:
            measuring_cup(ctx, x - 70, y + 100, 200, 0.9, PETROL)
            measuring_cup(ctx, x + 80, y + 100, 200, 0.9, ETH)
        else:
            fuel_gauge(ctx, x, y - 10, 110, 0.6 + 0.1 * math.sin(t), 1.0)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("ethanol", "mix", "cost"): ev(W_(8, _w) - 0.3, "pop", 0.5)

# =========================================================== D  what is ethanol (9-14)
def scene_what(ctx, t):
    t9, t10, t11, t12, t13, t14 = L(9), L(10), L(11), L(12), L(13), L(14)
    ctx.save(); cam(ctx, t, [(t9 - 0.4, 1.0, 960, 540), (t10, 1.0, 960, 540), (W_(10, "dough") + 0.2, 1.05, 960, 560), (t11, 1.0, 960, 540), (t13, 1.0, 960, 540), (LE(14), 1.04, 960, 540)], wob=0.4)
    q_heading(ctx, t, t9, t10 + 0.1, 1, "What ethanol is")
    fa = P(t, t10 - 0.2, t10 + 0.3) * (1 - P(t, t11 - 0.4, t11))
    if fa > 0:
        group(ctx)
        chip(ctx, "A KIND OF ALCOHOL", 960, 230, P(t, W_(10, "alcohol") - 0.3, W_(10, "alcohol")), size=32)
        flask(ctx, 960, 820, 420, 1.0, t, bub=P(t, W_(10, "yeast") - 0.3, W_(10, "yeast") + 0.5))
        label(ctx, "YEAST", 860, 900, P(t, W_(10, "yeast") - 0.3, W_(10, "yeast")), 28, WHITE, 3)
        label(ctx, "+ SUGAR", 1060, 900, P(t, W_(10, "sugar") - 0.3, W_(10, "sugar")), 28, AMBER2, 3)
        for k in range(8):
            u = (t * 0.8 + k * 0.17) % 1
            ctx.set_source_rgba(1, 1, 1, 0.8 * P(t, W_(10, "sugar") - 0.3, W_(10, "sugar")) * (1 - u)); rrect(ctx, 920 + k * 12, 360 + u * 200, 9, 9, 2); ctx.fill()
        da = P(t, W_(10, "dough") - 0.3, W_(10, "dough") + 0.2)
        dough_bowl(ctx, 440, 760, 280, P(t, W_(10, "dough"), W_(10, "dough") + 1.6), da)
        label(ctx, "DOUGH RISES", 440, 820, da, 24, WHITE, 3)
        ca = P(t, W_(10, "curd") - 0.3, W_(10, "curd") + 0.2)
        ctx.new_path(); ctx.set_source_rgba(*hexc("8E6E52")[:3], ca); ctx.arc(1480, 700, 110, 0, math.pi); ctx.fill()
        ctx.set_source_rgba(*hexc("F7F4EA")[:3], ca); ctx.save(); ctx.translate(1480, 700); ctx.scale(1, 0.3); ctx.arc(0, 0, 105, 0, 6.283); ctx.restore(); ctx.fill()
        label(ctx, "CURD SETS", 1480, 820, ca, 24, WHITE, 3)
        ungroup(ctx, fa)
    sa = P(t, t11 - 0.3, t11 + 0.3) * (1 - P(t, t13 - 0.4, t13))
    if sa > 0:
        group(ctx)
        ba = P(t, t12 - 0.3, t12 + 0.3)
        group(ctx)
        label(ctx, "MADE IN INDIA MOSTLY FROM", 960, 250, 1.0, 26, MUTED, 4)
        items = (("SUGARCANE JUICE", "sugarcane"), ("MOLASSES", "molasses"), ("MAIZE", "maize"), ("RICE", "rice"))
        for k, (lab, w_) in enumerate(items):
            q = P(t, W_(11, w_) - 0.3, W_(11, w_) + 0.2, eback)
            if q <= 0: continue
            x = 330 + k * 420; y = 640
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 170, y - 260, 340, 400, 1.0, r=22)
            if k == 0:
                for j in range(3): sugarcane(ctx, x - 60 + j * 60, y + 80, 280, 1.0, sway=math.sin(t + j))
            elif k == 1:
                measuring_cup(ctx, x, y + 80, 230, 0.7, hexc("5A3418"))
            elif k == 2:
                maize(ctx, x, y - 50, 220, 1.0, rot=0.25)
            else:
                ctx.new_path(); ctx.set_source_rgba(*hexc("8E6E52")[:3], 1); ctx.arc(x, y - 20, 120, 0, math.pi); ctx.fill()
                for j in range(60):
                    ctx.set_source_rgba(*hexc("F4EFE2")[:3], 1); ctx.save(); ctx.translate(x - 95 + (j * 37) % 190, y - 30 - (j % 5) * 12 + (j % 3) * 4); ctx.rotate(j); ctx.scale(1, 0.45); ctx.arc(0, 0, 9, 0, 6.283); ctx.restore(); ctx.fill()
            font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 125, 300, 32, A_(WHITE, 1))
            ctx.restore()
        ungroup(ctx, 1 - 0.92 * ba)
        if ba > 0:
            ang = t * 1.2
            for k in range(3):
                b0 = ang + k * 2.094
                arrow(ctx, 960 + math.cos(b0) * 230, 600 + math.sin(b0) * 230, 960 + math.cos(b0 + 1.7) * 230, 600 + math.sin(b0 + 1.7) * 230, ba, ETH, lw=8, head=24, curve=-0.35)
            sugarcane(ctx, 960, 700, 260, ba, sway=math.sin(t * 2))
            stamp(ctx, "BIOFUEL", 960, 300, t, W_(12, "biofuel") - 0.1, 80, ETH, rot=-0.04)
            label(ctx, "GROWS AGAIN EVERY SEASON", 960, 900, P(t, W_(12, "season") - 0.3, W_(12, "season")), 28, WHITE, 3)
        ungroup(ctx, sa)
    ea = P(t, t13 - 0.3, t13 + 0.3)
    if ea > 0:
        group(ctx)
        # pure ethanol: water drops leave the cup, then cup goes into an engine
        measuring_cup(ctx, 520, 780, 360, 0.85, ETH)
        for k in range(5):
            u = P(t, W_(13, "water") - 0.5 + k * 0.12, W_(13, "water") + 0.6 + k * 0.12, eio)
            water_drop(ctx, 520 + (k - 2) * 40 + u * 120 * (k - 2), 640 - u * 300, 28, (1 - u) * P(t, t13, t13 + 0.3))
        label(ctx, "VERY PURE, ALMOST NO WATER", 520, 830, P(t, W_(13, "pure") - 0.3, W_(13, "pure")), 24, WHITE, 3)
        eg = P(t, W_(13, "engine") - 0.4, W_(13, "engine") + 0.2, eback)
        if eg > 0:
            ctx.save(); ctx.translate(1080, 620); SCy(ctx, clamp(eg, 0, 1.1)); ctx.translate(-1080, -620)
            panel(ctx, 900, 430, 360, 360, 1.0, r=26)
            ctx.set_source_rgba(*hexc("8E99AD")[:3], 1); rrect(ctx, 990, 520, 180, 200, 12); ctx.fill()
            ctx.set_source_rgba(*hexc("5B667A")[:3], 1); ctx.rectangle(1040, 470, 80, 60); ctx.fill()
            fl = 0.7 + 0.3 * math.sin(t * 20)
            ctx.set_source_rgba(*AMBER[:3], fl); ctx.move_to(1080, 690); ctx.curve_to(1040, 640, 1080, 600, 1080, 580); ctx.curve_to(1100, 620, 1120, 650, 1080, 690); ctx.fill()
            label(ctx, "BURNS WITH PETROL", 1080, 770, 1.0, 22, WHITE, 3)
            ctx.restore()
        ba = P(t, t14 - 0.3, t14 + 0.3)
        if ba > 0:
            label(ctx, "BLENDING", 1600, 300, ba, 36, AMBER2, 4)
            unit_grid(ctx, 1410, 360, 32, 20, P(t, W_(14, "twenty") - 0.4, W_(14, "twenty") + 1.0), PETROL, ETH, ba, gap=6)
            label(ctx, "20 PARTS ETHANOL IN 100", 1600, 790, P(t, W_(14, "twenty") - 0.2, W_(14, "twenty") + 0.2), 24, WHITE, 3)
            chip(ctx, "E20", 1600, 870, P(t, W_(14, "twenty", 1) - 0.3, W_(14, "twenty", 1)), size=48, fill=0.95, tcol=INK, col=ETH)
        ungroup(ctx, ea)
    ctx.restore()
ev(L(9) - 0.3, "riser", 0.35); ev(L(10) - 0.1, "bubbles", 0.45); ev(W_(10, "alcohol") - 0.2, "pop", 0.35)
ev(W_(10, "dough") - 0.3, "pop", 0.35); ev(W_(10, "curd") - 0.3, "pop", 0.35)
for _w in ("sugarcane", "molasses", "maize", "rice"): ev(W_(11, _w) - 0.3, "pop", 0.35)
ev(L(12) - 0.2, "whoosh", 0.3); ev(W_(12, "biofuel") - 0.15, "stamp", 0.5)
ev(L(13) - 0.2, "whoosh", 0.3); ev(W_(13, "water") - 0.4, "drip", 0.4); ev(W_(13, "engine") - 0.3, "ignite", 0.45)
ev(W_(14, "twenty") - 0.3, "tick", 0.4); ev(W_(14, "twenty", 1) - 0.2, "chime", 0.45)

# =========================================================== E  why (15-28)
def scene_why(ctx, t):
    t15, t16, t17 = L(15), L(16), L(17)
    ctx.save(); cam(ctx, t, [(t15 - 0.4, 1.0, 960, 540), (t16, 1.0, 960, 560), (W_(16, "dollars") + 0.2, 1.06, 960, 560), (t17, 1.0, 960, 540), (LE(17) + 0.4, 1.06, 1100, 540)], wob=0.4)
    q_heading(ctx, t, t15, t16 + 0.1, 2, "Why India mixes it in")
    ia = P(t, t16 - 0.2, t16 + 0.3)
    if ia > 0:
        group(ctx)
        ra = P(t, t17 - 0.3, t17 + 0.3)
        group(ctx)
        waves(ctx, 760, t, 1.0)
        x = mix(1900, 300, P(t, t16 - 0.2, LE(16) + 1.0, eio))
        tanker(ctx, x, 760, 0.9, 1.0, label="CRUDE OIL", t=t)
        label(ctx, "BOUGHT FROM OTHER COUNTRIES", 960, 300, P(t, W_(16, "countries") - 0.3, W_(16, "countries")), 30, WHITE, 3)
        dp = P(t, W_(16, "dollars") - 0.3, W_(16, "dollars") + 0.8)
        for k in range(7):
            q = clamp(dp * 1.6 - k * 0.1)
            if q > 0: dollar_drop(ctx, 300 + k * 220, mix(360, 520, q), 34, q * (1 - P(t, t17 - 0.3, t17)))
        ungroup(ctx, 1 - 0.85 * ra)
        if ra > 0:
            measuring_cup(ctx, 760, 760, 300, 0.85, ETH, ra)
            mini_field(ctx, 760, 380, 60, ra)
            measuring_cup(ctx, 1160, 760, 300, 0.85 * (1 - P(t, W_(17, "import") - 0.3, W_(17, "import") + 0.5)), PETROL, ra * 0.8)
            cx_ = P(t, W_(17, "import") - 0.2, W_(17, "import") + 0.3)
            if cx_ > 0: cross_mark(ctx, 1160, 560, 90, cx_, CORAL)
            label(ctx, "ONE CUP OF ETHANOL", 700, 820, ra, 24, ETH, 3)
            label(ctx, "ONE CUP OF CRUDE NOT IMPORTED", 1220, 860, P(t, W_(17, "import") - 0.3, W_(17, "import")), 24, WHITE, 3)
        ungroup(ctx, ia)
    ctx.restore()
ev(L(15) - 0.3, "riser", 0.35); ev(L(16) - 0.1, "shiphorn", 0.4); ev(L(16) + 0.2, "waves", 0.3); ev(W_(16, "dollars") - 0.3, "coins", 0.45)
ev(L(17) - 0.2, "whoosh", 0.3); ev(W_(17, "import") - 0.2, "error", 0.3)

def scene_growth(ctx, t):
    t18, t19, t20, t21, t22 = L(18), L(19), L(20), L(21), L(22)
    ctx.save(); cam(ctx, t, [(t18 - 0.4, 1.0, 960, 540), (t19, 1.0, 960, 540), (W_(20, "earlier") + 0.2, 1.06, 900, 560), (t21, 1.0, 960, 540), (LE(22) + 0.4, 1.03, 960, 540)], wob=0.4)
    headline(ctx, "How fast it grew", 250, t, t18 - 0.1, 58, WHITE, hi={1, 2}, a=1 - P(t, t21 - 0.4, t21))
    ba = P(t, t19 - 0.3, t19 + 0.3) * (1 - P(t, t21 - 0.4, t21))
    if ba > 0:
        group(ctx)
        sz = 420
        for k, (yr, frac, w_ln, w_w) in enumerate((("2013-14", 0.015, 19, "less"), ("2025-26", 0.20, 20, "reached"))):
            x = 640 + k * 640; bb = 820
            q = P(t, W_(w_ln, w_w) - 0.3, W_(w_ln, w_w) + 0.8, eio)
            measuring_cup(ctx, x, bb, sz, fill=0.0, a=1.0)
            ctx.save(); rrect(ctx, x - sz * 0.36 + 6, bb - sz, sz * 0.72 - 12, sz - 6, 16); ctx.clip()
            lt_ = lambda f: bb - 12 - (sz - 26) * f
            ctx.set_source_rgba(*PETROL[:3], 0.95); ctx.rectangle(x - 200, lt_(1.0), 400, bb - lt_(1.0)); ctx.fill()
            ctx.set_source_rgba(*ETH[:3], 0.98); ctx.rectangle(x - 200, lt_(1.0), 400, lt_(1.0 - frac * q) - lt_(1.0) + 2); ctx.fill()
            ctx.restore()
            measuring_cup(ctx, x, bb, sz, fill=0.0, a=1.0)
            chip(ctx, yr, x, 360, P(t, W_(w_ln, w_w) - 0.5, W_(w_ln, w_w) - 0.2), size=28)
            big = "LESS THAN 1.5 IN 100" if k == 0 else "20 IN 100"
            label(ctx, big, x, 880, q, 34 if k == 0 else 44, ETH, 2)
        arrow(ctx, 870, 600, 1070, 600, P(t, t20 - 0.3, t20 + 0.4), AMBER2, lw=8, head=24)
        if t > W_(20, "five", 1) - 0.3:
            stamp(ctx, "5 YEARS EARLY", 1620, 380, t, W_(20, "five", 1) - 0.1, 44, GREEN, rot=-0.08)
        ungroup(ctx, ba)
    va = P(t, t21 - 0.3, t21 + 0.3)
    if va > 0:
        group(ctx)
        chip(ctx, "ETHANOL BOUGHT BY OIL COMPANIES, CRORE LITRES", 520, 230, 1.0, size=22)
        base = 860; sc = 480 / 1250
        h1 = 38 * sc; h2 = 1200 * sc * P(t, W_(21, "thousand") - 0.4, W_(21, "thousand") + 0.6, eio)
        money_bar(ctx, 360, base, 180, h1 * P(t, t21, t21 + 0.4), ETH2, 1.0)
        odo(ctx, "38", 360, base - h1 - 30, 56, WHITE, P(t, W_(21, "thirty") - 0.3, W_(21, "thirty") + 0.3))
        label(ctx, "2013-14", 360, base + 46, 1.0, 24, MUTED, 2)
        money_bar(ctx, 660, base, 180, h2, ETH, 1.0)
        odo(ctx, "1,200+", 660, base - h2 - 30, 56, ETH, P(t, W_(21, "thousand") - 0.3, W_(21, "thousand") + 0.5))
        label(ctx, "2025-26", 660, base + 46, 1.0, 24, MUTED, 2)
        label(ctx, "(EXPECTED)", 660, base + 80, P(t, W_(21, "expected") - 0.3, W_(21, "expected")), 20, MUTED, 2)
        ca = P(t, t22 - 0.3, t22 + 0.3)
        if ca > 0:
            chip(ctx, "FACTORIES: CRORE LITRES A YEAR", 1400, 230, ca, size=22)
            for k in range(2): sugar_mill(ctx, 1170 + k * 100, 560, 80, P(t, W_(22, "hundred") - 0.4 + k * 0.1, W_(22, "hundred") + k * 0.1), t)
            odo(ctx, "421", 1520, 540, 56, WHITE, P(t, W_(22, "hundred") - 0.3, W_(22, "hundred") + 0.4), ca)
            label(ctx, "2014", 1520, 585, ca, 24, MUTED, 2)
            for k in range(10):
                r_, c_ = divmod(k, 5)
                sugar_mill(ctx, 1170 + c_ * 100, 760 + r_ * 110, 80, P(t, W_(22, "two") - 0.4 + k * 0.07, W_(22, "two") + k * 0.07), t)
            odo(ctx, "~2,000", 1720, 790, 56, ETH, P(t, W_(22, "two") - 0.3, W_(22, "two") + 0.5), ca)
            label(ctx, "2026", 1720, 835, ca, 24, MUTED, 2)
            label(ctx, "ONE MILL = ABOUT 200", 1350, 935, ca * P(t, W_(22, "two"), W_(22, "two") + 0.5), 20, MUTED, 3)
        ungroup(ctx, va)
    ctx.restore()
    src_tag(ctx, SRC_E, P(t, t19 - 0.3, t19))
ev(L(18) - 0.3, "whoosh", 0.35); ev(W_(19, "less") - 0.3, "glug", 0.35); ev(W_(20, "reached") - 0.3, "glug", 0.5); ev(W_(20, "reached"), "rise", 0.35)
ev(W_(20, "five", 1) - 0.15, "stamp", 0.5); ev(L(21) - 0.2, "whoosh", 0.3); ev(W_(21, "thousand") - 0.4, "rise", 0.45); ev(W_(21, "thousand") - 0.3, "tick", 0.4)
ev(L(22) - 0.1, "pop", 0.3); ev(W_(22, "two") - 0.4, "clank", 0.35); ev(W_(22, "two") - 0.3, "tick", 0.4)

def scene_gains(ctx, t):
    t23, t24, t25, t26, t27, t28 = L(23), L(24), L(25), L(26), L(27), L(28)
    ctx.save(); cam(ctx, t, [(t23 - 0.4, 1.0, 960, 540), (t26 - 0.2, 1.0, 960, 540), (t26 + 0.6, 1.06, 960, 580), (t27, 1.0, 960, 540), (LE(28) + 0.4, 1.05, 1000, 560)], wob=0.4)
    ga = P(t, t23 - 0.3, t23 + 0.3) * (1 - P(t, t26 - 0.4, t26))
    if ga > 0:
        group(ctx)
        label(ctx, "THE GOVERNMENT SAYS, 2014-15 TO MAY 2026", 960, 220, 1.0, 26, MUTED, 3)
        cards = (("FOREIGN EXCHANGE SAVED", "₹1.90 lakh crore+", 23, "ninety", AMBER2), ("CRUDE OIL REPLACED", "310 lakh tonnes+", 24, "three", WHITE), ("CARBON DIOXIDE CUT", "~930 lakh tonnes", 25, "nine", ETH))
        for k, (ttl, val, ln, w_, col) in enumerate(cards):
            q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
            if q <= 0: continue
            x = 380 + k * 580; y = 600
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 260, y - 280, 520, 520, 1.0, r=26, accent=col)
            if k == 0:
                coin_stack(ctx, x - 70, y + 40, 90, 160, 1.0); coin_stack(ctx, x + 50, y + 40, 90, 220, 1.0)
            elif k == 1:
                for j in range(3): oil_barrel(ctx, x - 100 + j * 100, y + 40, 150, 1.0)
            else:
                cs = 1 - 0.35 * P(t, W_(25, "carbon") - 0.3, W_(25, "carbon") + 1.0)
                cloud(ctx, x, y - 60, 130 * cs, 0.8)
                font(ctx, 44 * cs, "Black"); text(ctx, "CO2", x, y - 40, A_(INK, 1), align="center")
                sugarcane(ctx, x + 140, y + 60, 180, 1.0, sway=math.sin(t))
            font(ctx, 24, "Black"); text(ctx, ttl, x, y + 120, A_(WHITE, 1), align="center", spacing=2)
            ctx.restore()
            odo(ctx, val, x, y + 200, 50, col, P(t, W_(ln, w_) - 0.4, W_(ln, w_) + 0.5))
        ungroup(ctx, ga)
    fa = P(t, t26 - 0.3, t26 + 0.3)
    if fa > 0:
        group(ctx)
        ground(ctx, 860, 1.0, hexc("1A2A22"))
        for k in range(22): sugarcane(ctx, -20 + k * 90, 880, 230 + 30 * math.sin(k * 1.7), 0.5, sway=math.sin(t * 1.3 + k))
        headline(ctx, "The farm side", 230, t, t26 - 0.1, 58, WHITE, hi={1})
        figure(ctx, 960, 860, 70, AMBER2, 1.0)
        # two buyers: sugar bowl and the fifth cup
        sb = P(t, W_(28, "sugar") - 0.4, W_(28, "sugar"), eback)
        ctx.set_source_rgba(*hexc("E8ECF2")[:3], clamp(sb)); ctx.arc(560, 760, 110, 0, math.pi); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, clamp(sb)); ctx.save(); ctx.translate(560, 760); ctx.scale(1, 0.3); ctx.arc(0, 0, 108, 0, 6.283); ctx.restore(); ctx.fill()
        label(ctx, "BUYER 1: SUGAR", 560, 930, clamp(sb), 26, WHITE, 3)
        fc = P(t, W_(28, "second") - 0.4, W_(28, "second"), eback)
        measuring_cup(ctx, 1360, 860, 240, 0.85, ETH, clamp(fc))
        label(ctx, "BUYER 2: THE FIFTH CUP", 1360, 930, clamp(fc), 26, ETH, 3)
        arrow(ctx, 900, 700, 660, 700, clamp(sb), WHITE, lw=5, head=16, curve=-0.2)
        arrow(ctx, 1020, 700, 1240, 700, clamp(fc), ETH, lw=5, head=16, curve=0.2)
        ma = P(t, t27 - 0.3, t27 + 0.3)
        if ma > 0:
            panel(ctx, 1260, 300, 520, 220, ma * (1 - P(t, t28 - 0.3, t28)), r=20, accent=ETH)
            label(ctx, "EXTRA EARNED BY FARMERS", 1520, 360, ma * (1 - P(t, t28 - 0.3, t28)), 22, WHITE, 3)
            odo(ctx, "₹1.60 lakh crore+", 1520, 450, 52, ETH, P(t, W_(27, "sixty") - 0.4, W_(27, "sixty") + 0.4), ma * (1 - P(t, t28 - 0.3, t28)))
        ungroup(ctx, fa)
    ctx.restore()
    src_tag(ctx, SRC_E, P(t, t23 - 0.3, t23))
ev(L(23) - 0.3, "whoosh", 0.3); ev(L(23) - 0.1, "pop", 0.4); ev(W_(23, "ninety") - 0.3, "coins", 0.45)
ev(L(24) - 0.2, "pop", 0.4); ev(W_(24, "three") - 0.3, "tick", 0.4); ev(L(25) - 0.2, "pop", 0.4); ev(W_(25, "carbon") - 0.2, "air", 0.35)
ev(L(26) - 0.2, "whoosh", 0.35); ev(L(26) + 0.2, "leaf", 0.35); ev(W_(27, "sixty") - 0.3, "coins", 0.4)
ev(W_(28, "sugar") - 0.3, "pop", 0.4); ev(W_(28, "second") - 0.3, "glug", 0.45)

# =========================================================== F  what it costs (29-41)
def scene_mileage(ctx, t):
    t29, t30, t31, t32, t33, t34 = L(29), L(30), L(31), L(32), L(33), L(34)
    ctx.save(); cam(ctx, t, [(t29 - 0.4, 1.0, 960, 540), (t30, 1.0, 960, 540), (t31, 1.0, 960, 560), (W_(32, "zero") + 0.3, 1.08, 960, 600), (t33, 1.0, 960, 540), (LE(34) + 0.4, 1.03, 960, 540)], wob=0.4)
    q_heading(ctx, t, t29, t30 + 0.1, 3, "What the mixing costs")
    ea = P(t, t30 - 0.3, t30 + 0.3) * (1 - P(t, t31 - 0.4, t31))
    if ea > 0:
        group(ctx)
        label(ctx, "ENERGY IN ONE LITRE", 960, 300, 1.0, 28, MUTED, 4)
        measuring_cup(ctx, 420, 600, 200, 0.9, PETROL)
        energy_bar(ctx, 700, 520, 900, 54, P(t, t30, t30 + 0.8), PETROL, 1.0, None)
        label(ctx, "PETROL", 700, 500, 1.0, 26, WHITE, 3, align="left")
        measuring_cup(ctx, 420, 860, 200, 0.9, ETH)
        energy_bar(ctx, 700, 680, 900, 54, 0.67 * P(t, W_(30, "less") - 0.3, W_(30, "less") + 0.6), ETH, 1.0, None)
        label(ctx, "ETHANOL: A LITTLE LESS", 700, 660, P(t, W_(30, "less") - 0.3, W_(30, "less")), 26, ETH, 3, align="left")
        ungroup(ctx, ea)
    ra = P(t, t31 - 0.3, t31 + 0.3) * (1 - P(t, t34 - 0.4, t34))
    if ra > 0:
        group(ctx)
        ctx.set_source_rgba(*hexc("2A3346")[:3], 1); ctx.rectangle(-300, 680, W + 600, 240); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5); off = (t * 300) % 120
        for k in range(20): ctx.rectangle(-300 + k * 120 - off, 798, 60, 5); ctx.fill()
        go = P(t, t31, LE(31))
        car(ctx, mix(200, 1300, go), 785, 200, AMBER2, 1.0)
        car(ctx, mix(200, 1240, go), 900, 200, ETH2, 1.0)
        label(ctx, "PETROL", 1530, 760, go, 22, AMBER2, 2, align="left")
        label(ctx, "E20", 1470, 875, go, 22, ETH, 2, align="left")
        ma = P(t, t32 - 0.3, t32 + 0.3)
        if ma > 0:
            panel(ctx, 520, 240, 880, 380, ma, r=22, accent=ETH)
            label(ctx, "ONE CAR MAKER'S ESTIMATE", 960, 300, ma, 24, MUTED, 3)
            odo(ctx, "20 km per litre", 960, 400, 56, WHITE, P(t, W_(32, "twenty") - 0.3, W_(32, "twenty") + 0.4), ma)
            label(ctx, "ON PETROL", 960, 450, P(t, W_(32, "twenty") - 0.3, W_(32, "twenty")), 22, MUTED, 3)
            odo(ctx, "about 0.6 km less", 960, 550, 56, ETH, P(t, W_(32, "zero") - 0.3, W_(32, "zero") + 0.5), ma)
        na = P(t, W_(33, "notice") - 0.4, W_(33, "notice"))
        if na > 0: chip(ctx, "SMALL, BUT NOTICED OVER A YEAR", 960, 650, na, size=28)
        ungroup(ctx, ra)
    oa = P(t, t34 - 0.3, t34 + 0.3)
    if oa > 0:
        group(ctx)
        ground(ctx, 820, 1.0)
        car(ctx, 620, 820, 300, hexc("8E99AD"), 1.0)
        price_tag(ctx, 620, 420, 380, 110, "NOT CERTIFIED FOR E20", P(t, W_(34, "certified") - 0.3, W_(34, "certified")), CORAL, tcol=WHITE, rot=-0.05, size=26, money=False)
        label(ctx, "OLDER CAR", 620, 900, 1.0, 26, WHITE, 3)
        ws = P(t, W_(34, "worry") - 0.3, W_(34, "worry"))
        if ws > 0:
            font(ctx, 80, "Black"); text(ctx, "?", 760, 640, A_(AMBER2, ws), align="center")
        car(ctx, 1300, 820, 300, ETH2, P(t, W_(34, "damage") - 0.5, W_(34, "damage") - 0.1))
        da = P(t, W_(34, "damage") - 0.3, W_(34, "damage") + 0.3)
        if da > 0:
            panel(ctx, 1040, 340, 520, 140, da, r=18, accent=GREEN)
            label(ctx, "ONE CAR MAKER:", 1300, 395, da, 22, MUTED, 3)
            label(ctx, "NO DAMAGE FOUND SO FAR", 1300, 445, da, 28, GREEN, 2)
        ungroup(ctx, oa)
    ctx.restore()
ev(L(29) - 0.3, "riser", 0.35); ev(L(30) - 0.1, "rise", 0.35); ev(W_(30, "less") - 0.2, "fall", 0.3)
ev(L(31) - 0.1, "engine", 0.45); ev(W_(32, "twenty") - 0.3, "tick", 0.4); ev(W_(32, "zero") - 0.3, "tick", 0.4); ev(W_(33, "notice") - 0.3, "pop", 0.35)
ev(L(34) - 0.2, "whoosh", 0.3); ev(W_(34, "certified") - 0.2, "error", 0.3); ev(W_(34, "damage") - 0.2, "chime", 0.35)

def scene_price(ctx, t):
    t35, t36, t37, t38, t39, t40, t41 = L(35), L(36), L(37), L(38), L(39), L(40), L(41)
    ctx.save(); cam(ctx, t, [(t35 - 0.4, 1.0, 960, 540), (t36, 1.0, 960, 540), (t37, 1.0, 960, 540), (t38, 1.0, 960, 540), (W_(39, "food") + 0.3, 1.05, 960, 560), (t40, 1.0, 960, 540), (LE(41) + 0.4, 1.03, 960, 540)], wob=0.4)
    headline(ctx, "The price of ethanol itself", 240, t, t35 - 0.1, 56, WHITE, hi={1, 3}, a=1 - P(t, t37 - 0.4, t37))
    pa = P(t, t35, t35 + 0.4) * (1 - P(t, t37 - 0.4, t37))
    if pa > 0:
        group(ctx)
        base = 860
        for k, (lab, w_, hp, he) in enumerate((("A FEW YEARS AGO", "cheaper", 300, 240), ("NOW", "higher", 300, 360))):
            x = 560 + k * 800
            q = P(t, W_(36, w_) - 0.5, W_(36, w_) + 0.3)
            chip(ctx, lab, x, 380, q, size=26, col=MUTED if k == 0 else AMBER, tcol=WHITE if k == 0 else None)
            money_bar(ctx, x - 110, base, 160, hp * q, PETROL, q); label(ctx, "PETROL", x - 110, base + 44, q, 22, WHITE, 2)
            money_bar(ctx, x + 110, base, 160, he * q, ETH, q); label(ctx, "ETHANOL", x + 110, base + 44, q, 22, ETH, 2)
            label(ctx, "ETHANOL CHEAPER" if k == 0 else "ETHANOL COSTLIER", x, 470, q, 26, GREEN if k == 0 else CORAL, 3)
        label(ctx, "COST TO OIL COMPANIES, BEFORE TAXES (NO SCALE)", 960, 960, P(t, t36 - 0.3, t36), 20, MUTED, 3)
        ungroup(ctx, pa)
    ra = P(t, t37 - 0.3, t37 + 0.3) * (1 - P(t, t38 - 0.4, t38))
    if ra > 0:
        group(ctx)
        label(ctx, "THE GOVERNMENT'S REASONS TO CONTINUE", 960, 300, 1.0, 28, MUTED, 4)
        for k, (lab, w_) in enumerate((("LESS CRUDE TO IMPORT", "crude"), ("LOWER EMISSIONS", "emissions"), ("STEADY FARM INCOME", "income"))):
            q = P(t, W_(37, w_) - 0.3, W_(37, w_) + 0.2, eback)
            if q <= 0: continue
            x = 400 + k * 560
            panel(ctx, x - 230, 420, 460, 300, clamp(q), r=22, accent=ETH)
            if k == 0: oil_barrel(ctx, x, 630, 160, clamp(q))
            elif k == 1: cloud(ctx, x, 540, 120, clamp(q)); font(ctx, 30, "Black"); text(ctx, "CO2", x, 555, A_(INK, clamp(q)), align="center")
            else: sugarcane(ctx, x, 640, 190, clamp(q), sway=math.sin(t))
            label(ctx, lab, x, 680, clamp(q), 24, WHITE, 2)
        ungroup(ctx, ra)
    fa = P(t, t38 - 0.3, t38 + 0.3) * (1 - P(t, t41 - 0.4, t41))
    if fa > 0:
        group(ctx)
        headline(ctx, "Food and water", 240, t, t38 - 0.1, 58, WHITE, hi={0, 2})
        ground(ctx, 820, 1.0, hexc("1A2A22"))
        for k in range(6): sugarcane(ctx, 260 + k * 70, 820, 260, 1.0, sway=math.sin(t + k))
        wa = P(t, W_(39, "water") - 0.4, W_(39, "water") + 0.2)
        for k in range(6):
            u = (t * 0.8 + k / 6) % 1
            water_drop(ctx, 280 + k * 65, 420 + u * 360, 26, wa * (1 - u))
        label(ctx, "SUGARCANE NEEDS A LOT OF WATER", 440, 900, wa, 22, WHITE, 2)
        ga = P(t, W_(39, "grain") - 0.4, W_(39, "grain") + 0.2)
        if ga > 0:
            jute_sack(ctx, 1180, 820, 180, ga, label="GRAIN", lsize=30)
            arrow(ctx, 1260, 680, 1440, 560, ga, ETH, lw=5, head=16, curve=-0.2)
            measuring_cup(ctx, 1520, 640, 160, 0.85, ETH, ga)
            label(ctx, "FUEL", 1520, 680, ga, 22, ETH, 2)
            fd = P(t, W_(39, "food") - 0.3, W_(39, "food"))
            arrow(ctx, 1260, 760, 1440, 820, fd, WHITE, lw=5, head=16, curve=0.2, dash=True)
            ctx.set_source_rgba(*hexc("B4693E")[:3], fd); ctx.arc(1530, 800, 70, 0, math.pi); ctx.fill()
            label(ctx, "FOOD OR FEED", 1530, 910, fd, 22, WHITE, 2)
        sa = P(t, t40 - 0.3, t40 + 0.3)
        if sa > 0:
            panel(ctx, 1000, 300, 760, 150, sa, r=18, accent=AMBER)
            label(ctx, "ONLY SURPLUS RICE, BEYOND", 1380, 360, sa, 26, AMBER2, 2)
            label(ctx, "WHAT THE RATION SYSTEM NEEDS", 1380, 405, P(t, W_(40, "ration") - 0.3, W_(40, "ration")), 26, WHITE, 2)
        ungroup(ctx, fa)
    da = P(t, t41 - 0.3, t41 + 0.3)
    if da > 0:
        group(ctx)
        label(ctx, "STILL DEBATED: HOW FAR TO GO", 960, 300, 1.0, 30, AMBER2, 4)
        measuring_cup(ctx, 960, 760, 280, 0.6 + 0.1 * math.sin(t * 1.5), ETH, 1.0)
        pts = ((520, 520, "FUEL SAVINGS", "fuel"), (1400, 520, "FARM INCOME", "farm"), (520, 820, "WATER", "water"), (1400, 820, "FOOD", "food"))
        for x, y, lab, w_ in pts:
            q = P(t, W_(41, w_) - 0.3, W_(41, w_) + 0.2, eback)
            if q <= 0: continue
            arrow(ctx, x + (200 if x < 960 else -200), y, 960 + (-130 if x < 960 else 130), y - (60 if y < 700 else -20) + 80, clamp(q), MUTED, lw=3, head=12, dash=True)
            chip(ctx, lab, x, y, clamp(q), size=30, fill=0.9, tcol=INK)
        ungroup(ctx, da)
    ctx.restore()
    src_tag(ctx, SRC_E, pa)
ev(L(35) - 0.3, "whoosh", 0.35); ev(W_(36, "cheaper") - 0.4, "rise", 0.35); ev(W_(36, "higher") - 0.4, "rise", 0.45); ev(W_(36, "higher"), "error", 0.25)
ev(L(37) - 0.2, "whoosh", 0.3)
for _w in ("crude", "emissions", "income"): ev(W_(37, _w) - 0.25, "pop", 0.35)
ev(L(38) - 0.2, "whoosh", 0.35); ev(W_(39, "water") - 0.3, "drip", 0.45); ev(W_(39, "grain") - 0.3, "sackdrop", 0.4); ev(W_(39, "food") - 0.2, "pop", 0.3)
ev(L(40) - 0.2, "pop", 0.4); ev(L(41) - 0.2, "riser", 0.3)
for _w in ("fuel", "farm", "water", "food"): ev(W_(41, _w) - 0.25, "pop", 0.35)

# =========================================================== G  recap (42-45)
def scene_recap(ctx, t):
    t42, t43 = L(42), L(43)
    ctx.save(); cam(ctx, t, [(t42 - 0.4, 1.04, 960, 560), (t43, 1.0, 960, 540), (LE(45) + 0.6, 1.02, 960, 540)], wob=0.3)
    headline(ctx, "Let us put it together", 200, t, t42 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t43 - 0.3, t43))
    cards = (("AN ALCOHOL FROM PLANTS", "Made from sugarcane and grain, mixed into petrol", 43),
             ("UNDER 2 TO 20 IN 100", "In about twelve years", 44),
             ("GAINS AND COSTS", "Saves foreign exchange, pays farmers; costs some mileage, water and crops", 45))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=AMBER)
        if k == 0:
            flask(ctx, x - 60, y + 40, 200, 1.0, t); sugarcane(ctx, x + 90, y + 40, 220, 1.0, sway=math.sin(t))
        elif k == 1:
            measuring_cup(ctx, x - 80, y + 40, 200, 0.02, ETH); measuring_cup(ctx, x + 80, y + 40, 200, 0.2, ETH)
        else:
            coin_stack(ctx, x - 90, y + 30, 80, 140, 1.0); water_drop(ctx, x + 90, y - 60, 50, 1.0)
        font(ctx, 28, "Black"); text(ctx, big, x, y + 150, A_(AMBER2, 1), align="center", spacing=1)
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 195, 420, 32, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(42) - 0.3, "riser", 0.35)
for _l in (43, 44, 45): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== H  take-away (46-47)
def scene_take(ctx, t):
    t46, t47 = L(46), L(47)
    ha = P(t, t46 - 0.1, t46 + 0.3) * (1 - P(t, t47 - 0.4, t47))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t46 - 0.5, 1.0, 960, 540), (t47, 1.02, 960, 540)], wob=0.4)
        headline(ctx, "One thing to take with you", 540, t, t46, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t47 - 0.2, t47 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t47 - 0.2, 1.2, 960, 640), (W_(47, "five") + 0.3, 1.0, 960, 560), (LE(47) + 1, 1.04, 960, 560)], wob=0.3)
        group(ctx)
        forecourt(ctx)
        fuel_pump(ctx, 220, 900, 520, 1.0, digits="FULL", t=t)
        for k, x in enumerate(CUPX):
            q = P(t, W_(47, "five") - 0.3 + k * 0.12, W_(47, "five") + 0.1 + k * 0.12, eback)
            if q <= 0: continue
            measuring_cup(ctx, x, 860, 250, 0.85, ETH if k == 4 else PETROL, clamp(q), wob=math.sin(t * 3 + k) * 0.3)
            if k < 4: mini_ship(ctx, x, 500, 56, P(t, W_(47, "four") - 0.3 + k * 0.1, W_(47, "four") + k * 0.1))
            else: mini_field(ctx, x, 480, 60, P(t, W_(47, "one") - 0.3, W_(47, "one")))
        label(ctx, "ACROSS THE SEA", 900, 410, P(t, W_(47, "four") - 0.3, W_(47, "four")), 26, WHITE, 3)
        label(ctx, "FROM A FIELD", 1500, 410, P(t, W_(47, "one") - 0.3, W_(47, "one")), 26, ETH, 3)
        ca = P(t, W_(47, "cost") - 0.5, W_(47, "cost"))
        if ca > 0: chip(ctx, "EACH CUP HAS ITS OWN COST", 1020, 260, ca, size=36, fill=0.9, tcol=INK)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(46) - 0.3, "riser", 0.4); ev(L(47) - 0.1, "whoosh", 0.3)
for _k in range(5): ev(W_(47, "five") - 0.3 + _k * 0.12, "glass", 0.25)
ev(W_(47, "four") - 0.2, "shiphorn", 0.25); ev(W_(47, "one") - 0.2, "leaf", 0.3); ev(W_(47, "cost") - 0.3, "chime", 0.45)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: Press Information Bureau factsheet on ethanol blending (July 2026). Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(47) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(47) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_cups, "gauge", 1.0), (L(7) - 0.3, scene_q, "cut", 0.18), (L(9) - 0.6, scene_what, "gauge", 1.0),
    (L(15) - 0.6, scene_why, "gauge", 1.0), (L(18) - 0.4, scene_growth, "wipe", 0.55), (L(23) - 0.4, scene_gains, "whip", 0.4),
    (L(29) - 0.6, scene_mileage, "gauge", 1.0), (L(35) - 0.4, scene_price, "zoom", 0.6),
    (L(42) - 0.4, scene_recap, "gauge", 1.0), (L(46) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "Five measuring cups"), (L(7), "Three questions"), (L(9), "What ethanol is"),
            (L(15), "Why India mixes it in"), (L(29), "What the mixing costs"), (L(42), "Recap"), (L(46), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(47) + 0.5, DUR + 1)]
QSPAN = [(L(9), L(15)), (L(15), L(29)), (L(29), L(42))]
QLAB = ("WHAT", "WHY", "COST")
TRACK_END = L(42)
TRACK_HIDE = [(L(9) - 0.6, L(10) + 0.2), (L(15) - 0.6, L(16) + 0.1), (L(18) - 0.4, L(19) - 0.2), (L(26) - 0.4, L(27) - 0.4), (L(29) - 0.6, L(30) + 0.1), (L(35) - 0.4, L(36) - 0.3), (L(38) - 0.4, L(39) - 0.3)]
LEAKS = [L(3) - 0.6, L(15) - 0.6, L(29) - 0.6, L(42) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(42), L(42) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(14, "twenty"), W_(21, "thousand"), W_(22, "two"), W_(24, "three"), W_(32, "twenty"), W_(32, "zero")]
AUD = dict(drops=[L(2) - 0.4, W_(5, "fifth") - 0.5, W_(20, "reached") - 0.5, W_(36, "higher") - 0.5, W_(39, "food") - 0.5],
           progB=[(L(15), L(29))], progC=L(42), intro=L(3),
           beat=[(L(11) + 0.4, L(15) - 0.4), (L(21), L(26) - 0.4), (L(30) + 0.4, L(35) - 0.4), (L(43), L(46) - 0.4)],
           bass0=L(3) + 0.4, take=L(46),
           arp=[(L(3) + 0.4, L(7) - 0.4), (L(18), L(21) - 0.4), (LE(47) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(43) + 0.2], outro=LE(47) + 0.9)
