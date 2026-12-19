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
from obj35 import *

SRC_J = "Source: PIB, Ministry of Power, 18 Jan 2026"
SRC_M = "Source: PIB, Ministry of Power, 30 Mar 2026"
SRC_G = "Source: PIB, Ministry of Power, 12 Mar 2026"
SRC_RS = "Source: Rajya Sabha answer, 9 Feb 2026"
SRC_LS = "Source: Lok Sabha answer, 2 Apr 2026"
SRC_SM = "Source: Rajya Sabha answer, 27 Jul 2026"
SRC_PRS = "Source: PRS Legislative Research (citing PFC), 2026"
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
from obj4 import factory
from obj29 import wallet, GOVB, GOVB2
LIN = lambda x: x
GOOD = PAIDC

def night(ctx, a=1.0, t=0.0, horizon=True):
    """a festival night: deep sky, stars, a soft warm haze low down and roof silhouettes"""
    if a <= 0: return
    g = cairo.LinearGradient(0, -300, 0, H)
    g.add_color_stop_rgba(0, *hexc("060B18")[:3], a); g.add_color_stop_rgba(1, *hexc("16223F")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    rnd = random.Random(7)
    for k in range(90):
        x = rnd.random() * (W + 400) - 200; y = rnd.random() * 620 - 200; tw = 0.5 + 0.5 * math.sin(t * (1 + rnd.random() * 2) + k)
        ctx.set_source_rgba(1, 1, 1, (0.15 + 0.35 * tw) * rnd.random() * a); ctx.new_path(); ctx.arc(x, y, 1 + rnd.random() * 1.6, 0, 6.283); ctx.fill()
    sp = cairo.RadialGradient(W / 2, H + 80, 40, W / 2, H + 80, 1100)
    sp.add_color_stop_rgba(0, *GLOWC[:3], 0.16 * a); sp.add_color_stop_rgba(1, *GLOWC[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if horizon:
        ctx.set_source_rgba(*hexc("0A1122")[:3], a)
        rnd = random.Random(3); x = -300
        ctx.new_path(); ctx.move_to(-300, H + 300)
        while x < W + 300:
            hh = 60 + rnd.random() * 120; ww = 80 + rnd.random() * 140
            ctx.line_to(x, H - hh + 40); ctx.line_to(x + ww, H - hh + 40); x += ww
        ctx.line_to(W + 300, H + 300); ctx.close_path(); ctx.fill()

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
    sp.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.07 * a); sp.add_color_stop_rgba(1, 1, 0.8, 0.45, 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, 860, a, hexc("1A2C4A"))

def fmt_cr(v):
    return "₹" + inr(v) + " CRORE"

def st_all(lit=1.0, tag=None, ta=0.0):
    return lambda k: (lit, WARM, tag, ta)

def st_year(t, unb, unp, dark=0.0, ta=1.0, flick_amt=1.0, glow_unb=0.7):
    """bulb states: unb = unbilled (grey flicker, ? tag), unp = billed but unpaid (red tag); dark 0..1 puts both out"""
    unb = set(unb); unp = set(unp)
    def f(k):
        if k in unb: return (mix(glow_unb * flick(t, k, flick_amt), 0.0, dark), GREYB, "none", ta)
        if k in unp: return (mix(1.0, 0.0, dark), WARM, "unpaid", ta)
        return (1.0, WARM, "paid", ta)
    return f

def legend(ctx, items, y, a=1.0):
    """a row of legend chips: items = [(tag, label, alpha)]"""
    if a <= 0: return
    font(ctx, 24, "Bold"); ws = [text_w(ctx, l, 2) + 110 for _, l, _ in items]; gap = 26
    x = W / 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
    for (tg, lab, al), w in zip(items, ws):
        q = al * a
        if q > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.78 * q); rrect(ctx, x, y - 30, w, 60, 30); ctx.fill()
            lit = 0.0 if tg == "dark" else (0.35 if tg == "none" else 1.0)
            bulb(ctx, x + 38, y - 30, 34, lit, GREYB if tg == "none" else WARM, q, None if tg == "dark" else tg, 1.0, glow_k=0.5)
            font(ctx, 24, "Bold"); text(ctx, lab, x + 74, y + 9, A_(WHITE, q), spacing=2)
        x += w + gap

def count_badge(ctx, n, of, x, y, a, col=CORAL, lab="DARK BULBS"):
    if a <= 0: return
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * a); rrect(ctx, x - 170, y - 62, 340, 124, 24); ctx.fill()
    font(ctx, 64, "Black"); text(ctx, f"{n}", x - 10, y + 18, A_(col, a), align="right")
    font(ctx, 30, "Bold"); text(ctx, f"of {of}", x + 4, y + 16, A_(WHITE, a))
    font(ctx, 18, "Bold"); text(ctx, lab, x, y + 46, A_(MUTED, a), align="center", spacing=2)

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t0, t1, t2, t3 = L(0), L(1), L(2), L(3)
    fl = P(t, W_(2, "earlier") - 0.1, W_(2, "earlier") + 0.6, eio)
    ctx.save(); cam(ctx, t, [(0, 1.12, 960, 560), (W_(0, "two"), 1.04, 960, 540), (t1, 1.0, 960, 540), (W_(2, "earlier"), 1.08, 960, 560),
                             (t3 - 0.2, 1.0, 960, 560), (LE(3) + 0.5, 0.96, 960, 600)], wob=0.4)
    night(ctx, 1.0, t)
    # a short string of lights across the top, gently swaying
    def st(k): return (0.75 + 0.25 * math.sin(t * 2 + k), WARM, None, 0)
    light_string(ctx, t, st, n=26, rows=1, x0=-40, x1=W + 40, y0=150, sag=70, s=34, show=P(t, 0.2, 1.6, LIN), a=P(t, 0.1, 0.5))
    up = P(t, t3 - 0.3, t3 + 0.5, eio)
    cy = mix(560, 610, up); sc = mix(1.0, 0.78, up)
    def front(c):
        panel(c, 0, 0, 900, 420, 1.0, r=30, accent=GOOD)
        font(c, 24, "Bold"); text(c, "POWER DISTRIBUTION COMPANIES, ALL INDIA", 450, 70, A_(MUTED, 1), align="center", spacing=3)
        odo(c, "₹2,701 CRORE", 450, 220, 104, GOOD, P(t, W_(0, "two") - 0.2, W_(0, "two") + 0.9))
        chip(c, "COMBINED PROFIT, 2024-25", 450, 320, P(t, W_(0, "profit") - 0.3, W_(0, "profit")), col=GOOD, size=30, fill=0.9, tcol=INK)
    def back(c):
        panel(c, 0, 0, 900, 420, 1.0, r=30, accent=CORAL)
        font(c, 24, "Bold"); text(c, "ONE YEAR EARLIER", 450, 70, A_(MUTED, 1), align="center", spacing=3)
        odo(c, "–₹25,553 CRORE", 450, 220, 96, CORAL, P(t, W_(2, "twenty") - 0.2, W_(2, "twenty") + 0.9))
        chip(c, "LOSS, 2023-24", 450, 320, 1.0, col=CORAL, size=30, fill=0.9, tcol=INK)
    ca = P(t, 0.2, 0.7, eback)
    if ca > 0:
        ctx.save(); ctx.translate(960, cy); SC(ctx, sc * clamp(ca, 0.01, 1.1)); ctx.translate(-960, -cy)
        flip_card(ctx, 960, cy, 900, 420, fl, front, back)
        ctx.restore()
    # the government's word for it
    ga = P(t, t1 - 0.2, t1 + 0.3) * (1 - P(t, t2 - 0.3, t2))
    if ga > 0:
        stamp(ctx, "AFTER YEARS OF LOSSES", 1390, 830, t, t1 + 0.2, 44, GOOD, -0.06)
    qa = P(t, W_(3, "lose") - 0.5, W_(3, "lose") - 0.2) * (1 - P(t, LE(3) + 0.3, LE(3) + 0.6))
    ctx.restore()
    src_tag(ctx, SRC_J, P(t, 1.0, 1.6) * (1 - P(t, t3 - 0.3, t3)))
    if qa > 0:
        bubble(ctx, 210, 250, 1500, 110, qa)
        qchips(ctx, t, [("WHY DO THEY LOSE MONEY?", W_(3, "lose")), ("WHAT CHANGED?", W_(3, "changed")), ("ARE THE TROUBLES OVER?", W_(3, "troubles"))], 305, qa)
ev(0.4, "bulb35", 0.35); ev(W_(0, "two") - 0.2, "tick", 0.4); ev(W_(0, "profit") - 0.3, "pop", 0.45)
ev(L(1) + 0.2, "stamp", 0.5); ev(W_(2, "earlier") - 0.1, "flap", 0.6); ev(W_(2, "earlier") + 0.45, "impact", 0.4)
for _w in ("lose", "changed", "troubles"): ev(W_(3, _w) - 0.1, "pop", 0.4)
SHAKE.append((W_(2, "earlier") + 0.5, 0.45))

# =========================================================== B  the string of lights (4-9)
FOCUS_K = 37
def scene_string(ctx, t):
    t4, t5, t6, t7, t8, t9 = (L(i) for i in range(4, 10))
    pts, _ = string_pts()
    bx, by = pts[FOCUS_K][0], pts[FOCUS_K][1]
    ctx.save(); cam(ctx, t, [(t4 - 0.6, 1.08, 960, 560), (W_(4, "Diwali"), 1.0, 960, 560), (t5, 1.0, 960, 560), (W_(5, "unit"), 1.7, bx, by + 60),
                             (LE(5) + 0.1, 1.7, bx, by + 60), (t6 + 0.4, 1.0, 960, 560), (t8, 1.0, 960, 560), (W_(9, "deeper"), 1.05, 960, 600), (LE(9) + 0.3, 1.0, 960, 560)], wob=0.4)
    night(ctx, 1.0, t)
    show = P(t, W_(4, "string") - 0.2, W_(4, "Diwali") + 0.4, LIN)
    tag_a = P(t, W_(6, "sent") - 0.2, W_(6, "paid") + 0.2)
    unb_a = P(t, W_(7, "glow") - 0.3, W_(7, "glow") + 0.3)
    unp_a = P(t, W_(7, "bills") - 0.2, W_(7, "never") + 0.2)
    dark = P(t, W_(8, "dark") - 0.3, W_(8, "dark") + 0.5, LIN)
    more = P(t, W_(9, "more") - 0.2, W_(9, "deeper") + 0.2, LIN)
    extra_dark = set(ORDER[22:22 + int(18 * more)])
    def st(k):
        base_tag = "paid" if tag_a > 0 else None
        if k in UNB21 and unb_a > 0:
            return (mix(mix(1.0, 0.7 * flick(t, k), unb_a), 0.0, dark), GREYB if unb_a > 0.5 else WARM, "none", unb_a)
        if k in UNP21 and unp_a > 0:
            return (mix(1.0, 0.0, dark), WARM, "unpaid", unp_a)
        if k in extra_dark:
            return (0.0, WARM, "unpaid", 1.0)
        return (1.0, WARM, base_tag, tag_a)
    light_string(ctx, t, st, show=show, extra_sag=60 * eio(more) * (1 - P(t, LE(9) + 0.1, LE(9) + 0.4)))
    # one bulb = one unit
    fa = P(t, W_(5, "bulb") - 0.2, W_(5, "bulb") + 0.3) * (1 - P(t, LE(5) - 0.2, LE(5) + 0.3))
    if fa > 0:
        glow(ctx, bx, by + 20, 90, WARM2, 0.4 * fa)
        ctx.set_source_rgba(*AMBER2[:3], fa); ctx.set_line_width(3); ctx.new_path(); ctx.arc(bx, by + 22, 36, 0, 6.283); ctx.stroke()
        font(ctx, 22, "Black"); text(ctx, "1 BULB", bx, by - 52, A_(AMBER2, fa), align="center", spacing=2)
        font(ctx, 15, "Bold"); text(ctx, "= 1 UNIT OF POWER", bx, by + 100, A_(WHITE, fa * P(t, W_(5, "unit") - 0.3, W_(5, "unit"))), align="center", spacing=1)
        text(ctx, "THE COMPANY BUYS", bx, by + 120, A_(WHITE, fa * P(t, W_(5, "buys") - 0.3, W_(5, "buys"))), align="center", spacing=1)
    ctx.restore()
    example_tag(ctx, P(t, t4 + 0.5, t4 + 1.0))
    # legends and captions in screen space
    la = P(t, W_(6, "light") - 0.3, W_(6, "light")) * (1 - P(t, W_(8, "dark") - 0.4, W_(8, "dark") - 0.1))
    if la > 0:
        legend(ctx, [("paid", "BILLED AND PAID", P(t, W_(6, "paid") - 0.3, W_(6, "paid"))),
                     ("none", "NO BILL SENT", P(t, W_(7, "without") - 0.3, W_(7, "without"))),
                     ("unpaid", "BILL NOT PAID", P(t, W_(7, "never") - 0.3, W_(7, "never")))], 200, la)
    da = P(t, W_(8, "dark") - 0.1, W_(8, "dark") + 0.3) * (1 - P(t, t9 - 0.3, t9))
    if da > 0:
        chip(ctx, "DARK BULBS: MONEY SPENT, NEVER GOT BACK", 960, 200, da, col=CORAL, size=32, fill=0.9, tcol=INK)
    ma = P(t, W_(9, "more") - 0.2, W_(9, "more") + 0.2) * (1 - P(t, LE(9) + 0.1, LE(9) + 0.4))
    if ma > 0:
        chip(ctx, "MORE DARK BULBS", 700, 200, ma, col=CORAL, size=32, fill=0.9, tcol=INK)
        chip(ctx, "DEEPER INTO DEBT", 1220, 200, ma * P(t, W_(9, "deeper") - 0.3, W_(9, "deeper")), col=WHITE, size=32, fill=0.9, tcol=INK)
ev(L(4) - 0.1, "bulb35", 0.4)
for _k in range(10): ev(W_(4, "string") + _k * 0.16, "bulb35", 0.18)
ev(W_(5, "unit") - 0.4, "whooshup", 0.35); ev(W_(5, "bulb") - 0.2, "ping", 0.3)
ev(W_(6, "sent") - 0.2, "tick35", 0.4); ev(W_(6, "paid") - 0.2, "coins", 0.3)
ev(W_(7, "glow") - 0.3, "flicker35", 0.5); ev(W_(7, "never") - 0.3, "error", 0.3)
ev(W_(8, "dark") - 0.3, "powerdown35", 0.45); ev(W_(9, "more") - 0.2, "powerdown35", 0.3); ev(W_(9, "deeper") - 0.2, "creak", 0.4)

# =========================================================== C  three questions (10-11)
def scene_q(ctx, t):
    t10 = L(10)
    ctx.save(); cam(ctx, t, [(t10 - 0.3, 1.04, 960, 540), (L(12), 1.0, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Three questions", 280, t, t10 - 0.3, 60, WHITE, hi={0})
    items = (("WHERE DOES THE MONEY LEAK?", W_(11, "where")), ("HOW MUCH DID THE LEAK SHRINK?", W_(11, "shrink")), ("WHY STILL IN TROUBLE?", W_(11, "trouble")))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 260, 480, 500, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 210, A_(AMBER2, 1))
        if k == 0:
            bulb(ctx, x, y - 200, 150, 0.0, WARM, 1.0, "unpaid", 1.0)
            for j in range(4):
                ph = ((t * 0.7 + j / 4) % 1)
                coin_stack(ctx, x + 70, y - 10 + ph * 110, 1, 16, 1 - ph)
        elif k == 1:
            nd = 4 if t < ts + 0.8 else 3
            for j in range(20):
                r_, c_ = divmod(j, 5)
                lit = 0.0 if j in (1, 8, 14, 17)[:nd] else 1.0
                bulb(ctx, x - 160 + c_ * 80, y - 210 + r_ * 70, 40, lit, WARM, 1.0, glow_k=0.5)
        else:
            backpack(ctx, x, y - 50, 190, 230, 1.0, label="DEBTS")
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 150, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("where", "shrink", "trouble"): ev(W_(11, _w) - 0.3, "pop", 0.45)
ev(L(10) - 0.2, "riser", 0.3)

# =========================================================== D  where the money leaks (12-21)
GY = 800
PLANT_X, PY1, PY2, DIS_X = 220, 520, 780, 1060
HOMES = ((1360, "home"), (1550, "shop"), (1740, "farm"))
def chain(ctx, t, a=1.0, lab_a=0.0, flow=1.0, hi=0.0, steps=None, homes_lit=1.0):
    if a <= 0: return
    ground(ctx, GY, a, hexc("1A2C4A"))
    power_plant(ctx, PLANT_X, GY, 150, a, t)
    for x in (PY1, PY2): pylon(ctx, x, GY, 330, a)
    tops = [(PLANT_X + 120, GY - 215)] + [pylon_tops(PY1, GY, 330)[0]] + [pylon_tops(PY2, GY, 330)[0]] + [(DIS_X - 100, GY - 200)]
    segs = list(zip(tops[:-1], tops[1:]))
    hx = [(x, GY - 70) for x, _ in HOMES]
    hx = [(x, GY - 90) for x, _ in HOMES]
    lseg = [((DIS_X + 120, GY - 190), hx[0]), (hx[0], hx[1]), (hx[1], hx[2])]
    for (x0, y0), (x1, y1) in segs + lseg:
        sag_line(ctx, x0, y0, x1, y1, 30, a)
    # power pulses travelling down the wires
    if flow > 0:
        allseg = segs + lseg
        for j, ((x0, y0), (x1, y1)) in enumerate(allseg):
            for k in range(2):
                u = (t * 0.9 + k / 2 + j * 0.13) % 1
                px, py = sag_point(x0, y0, x1, y1, 30, u)
                glow(ctx, px, py, 22, WARM, 0.6 * a * flow)
                ctx.set_source_rgba(*WARM2[:3], a * flow); ctx.new_path(); ctx.arc(px, py, 5, 0, 6.283); ctx.fill()
    discom(ctx, DIS_X, GY, 190, a, 1.0, hi=hi)
    for (x, kind), lab in zip(HOMES, ("HOMES", "SHOPS", "FARMS")):
        home(ctx, x, GY, 140 if kind != "farm" else 150, a, homes_lit, kind=kind)
    if lab_a > 0:
        label(ctx, "POWER PLANT", PLANT_X, GY + 50, a * lab_a, 24, MUTED, 2)
        label(ctx, "WIRES", (PY1 + PY2) / 2, GY + 50, a * lab_a, 24, MUTED, 2)
        for (x, kind), lab in zip(HOMES, ("HOMES", "SHOPS", "FARMS")):
            label(ctx, lab, x, GY + 50, a * lab_a, 24, MUTED, 2)

def scene_leak(ctx, t):
    t12, t13, t14, t15, t16, t17, t18, t19, t20, t21 = (L(i) for i in range(12, 22))
    ctx.save(); cam(ctx, t, [(t12 - 0.4, 1.0, 960, 540), (t13, 1.0, 960, 540), (W_(13, "discoms"), 1.12, 1000, 520), (t14 + 0.6, 1.1, 1000, 500),
                             (t15, 1.0, 960, 540), (W_(15, "switch"), 1.06, 1150, 560), (t16, 1.0, 960, 540), (t17, 1.0, 960, 540), (t19, 1.0, 960, 540),
                             (t20, 1.04, 960, 520), (t21, 1.0, 960, 560), (LE(21) + 0.3, 1.02, 960, 560)], wob=0.4)
    room(ctx, floor=False)
    q_heading(ctx, t, t12, t13 + 0.1, 1, "Where the money leaks")
    # A (13-16): the chain from the plant to the home
    aa = P(t, t13 - 0.3, t13 + 0.3) * (1 - P(t, t17 - 0.4, t17))
    if aa > 0:
        group(ctx)
        hi = P(t, W_(13, "distribution") - 0.3, W_(13, "distribution") + 0.2) * (1 - P(t, t16 - 0.3, t16))
        chain(ctx, t, 1.0, P(t, t13, t13 + 0.6), 1.0, hi)
        for (x, kind), w_ in zip(HOMES, ("homes", "shops", "farms")):
            q = P(t, W_(13, w_) - 0.3, W_(13, w_) + 0.2, eback)
            if q > 0 and t < t14: glow(ctx, x, GY - 60, 120, WARM, 0.3 * (1 - abs(q - 1)))
        chip(ctx, "DISTRIBUTION COMPANIES = DISCOMS", DIS_X, 340, P(t, W_(13, "discoms") - 0.3, W_(13, "discoms")) * (1 - P(t, t15 - 0.3, t15)), size=32, fill=0.9, tcol=INK)
        sa = P(t, W_(14, "state") - 0.3, W_(14, "state") + 0.2) * (1 - P(t, t15 - 0.3, t15))
        if sa > 0:
            ctx.save(); ctx.translate(DIS_X, 500); SC(ctx, clamp(P(t, W_(14, "state") - 0.3, W_(14, "state") + 0.2, eback), 0.01, 1.1)); ctx.translate(-DIS_X, -500)
            govt(ctx, DIS_X, 500, 0.5, sa, col=STATEC); ctx.restore()
            chip(ctx, "MOST ARE OWNED BY STATE GOVERNMENTS", DIS_X, 262, sa, col=STATEC, size=28, fill=0.9, tcol=INK)
        la = P(t, W_(15, "last") - 0.3, W_(15, "last")) * (1 - P(t, t16 - 0.3, t16))
        if la > 0:
            chip(ctx, "THE LAST LINK", 1400, 540, la, col=AMBER, size=32, fill=0.9, tcol=INK)
            arrow(ctx, 1260, 580, 1330, 640, la, AMBER2, 5, 14)
            chip(ctx, "IT TOUCHES ALMOST EVERY FAMILY", 1400, 460, P(t, W_(15, "family") - 0.3, W_(15, "family")) * la, size=26, fill=0.2)
        # D (16): the four jobs
        jobs = (("1  BUYS POWER", "buys", 600), ("2  CARRIES IT", "carries", 870), ("3  SENDS BILLS", "sends", 1240), ("4  COLLECTS MONEY", "collects", 1560))
        for k, (lab, w_, x) in enumerate(jobs):
            q = P(t, W_(16, w_) - 0.3, W_(16, w_) + 0.1, eback)
            if q > 0:
                ctx.save(); ctx.translate(x, 380); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -380)
                chip(ctx, lab, x, 380, 1.0, col=(AMBER if k < 2 else GOOD), size=28, fill=0.9, tcol=INK); ctx.restore()
        if t > W_(16, "sends") - 0.3:
            q = P(t, W_(16, "sends") - 0.3, W_(16, "sends") + 0.3)
            for x, _ in HOMES:
                ctx.set_source_rgba(*GOOD[:3], q); rrect(ctx, x + 44, GY - 175, 40, 30, 7); ctx.fill()
                tick_mark(ctx, x + 64, GY - 160, 18, q, INK)
        if t > W_(16, "collects") - 0.3:
            for k in range(6):
                ph = ((t - W_(16, "collects")) * 0.6 + k / 6) % 1
                cx_ = mix(1700, DIS_X + 60, ph); cy_ = GY + 10 - 50 * math.sin(math.pi * ph)
                coin_stack(ctx, cx_, cy_, 1, 16, P(t, W_(16, "collects") - 0.3, W_(16, "collects")) * (1 - abs(ph - 0.5) * 2) ** 0.4)
        ungroup(ctx, aa)
    # B (17-18): the name of the leak
    ba = P(t, t17 - 0.3, t17 + 0.3) * (1 - P(t, t19 - 0.4, t19))
    if ba > 0:
        group(ctx)
        glow(ctx, 960, 420, 420, AMBER, 0.12)
        font(ctx, 120, "Black")
        pa = P(t, t17 - 0.2, t17 + 0.3, eback)
        ctx.save(); ctx.translate(960, 420); SC(ctx, clamp(pa, 0.01, 1.1)); ctx.translate(-960, -420)
        text(ctx, "AT&C LOSSES", 960, 450, A_(AMBER2, 1), align="center", shadow=1); ctx.restore()
        words = (("AGGREGATE", "aggregate"), ("TECHNICAL &", "technical"), ("COMMERCIAL", "commercial"), ("LOSSES", "losses"))
        font(ctx, 34, "Black"); ws = [text_w(ctx, s, 3) for s, _ in words]; x = 960 - (sum(ws) + 30 * 3) / 2
        for (s, w_), ww in zip(words, ws):
            q = P(t, W_(17, w_) - 0.25, W_(17, w_) + 0.1)
            text(ctx, s, x, 540, A_(WHITE, q), spacing=3); x += ww + 30
        # in plain words: bought vs paid for
        pa2 = P(t, t18 - 0.3, t18 + 0.3)
        if pa2 > 0:
            for r_, (lab, nd) in enumerate((("POWER THE DISCOM PAID FOR", 0), ("POWER IT GOT PAID FOR", 2))):
                y = 650 + r_ * 130
                label(ctx, lab, 640, y + 56, pa2, 22, MUTED, 2, align="right")
                for k in range(10):
                    lit = 1.0 if k < 10 - nd else 1.0 - P(t, W_(18, "never") - 0.3, W_(18, "never") + 0.3)
                    bulb(ctx, 700 + k * 80, y, 50, lit, WARM, pa2, glow_k=0.6)
            ga = P(t, W_(18, "never") - 0.2, W_(18, "never") + 0.4)
            ctx.set_source_rgba(*CORAL[:3], ga); ctx.set_line_width(4); rrect(ctx, 1320, 760, 170, 110, 16); ctx.stroke()
            chip(ctx, "THE LEAK", 1610, 815, ga, col=CORAL, size=32, fill=0.9, tcol=INK)
        ungroup(ctx, ba)
    # C (19): three ways it leaks
    ca = P(t, t19 - 0.3, t19 + 0.3) * (1 - P(t, t20 - 0.4, t20))
    if ca > 0:
        group(ctx)
        for k in range(3):
            x = 400 + k * 560; y = 600
            ts = (W_(19, "heat"), W_(19, "theft"), W_(19, "bills"))[k]
            q = P(t, min(ts, t19 + 0.2 * k) - 0.4, min(ts, t19 + 0.2 * k) + 0.2, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 240, y - 260, 480, 500, 1.0, r=26, accent=CORAL if k else hexc("FF8A4A"))
            if k == 0:
                pylon(ctx, x - 150, y + 60, 200, 1.0); pylon(ctx, x + 150, y + 60, 200, 1.0)
                sag_line(ctx, x - 140, y - 105, x + 140, y - 105, 40, 1.0, hexc("C0603A"), 5)
                heat_waves(ctx, x - 110, x + 110, y - 70, t, P(t, ts - 0.4, ts))
                lab = "LOST AS HEAT IN OLD WIRES"; sub = "TECHNICAL"
            elif k == 1:
                sag_line(ctx, x - 200, y - 150, x + 200, y - 150, 30, 1.0, hexc("5A6A88"), 5)
                hook_wire(ctx, x - 60, y - 128, 220, P(t, ts - 0.4, ts))
                home(ctx, x - 140, y + 90, 100, 1.0, 0.8)
                empty_meter(ctx, x + 120, y - 10, 90, P(t, W_(19, "missing") - 0.3, W_(19, "missing")))
                lab = "THEFT AND MISSING METERS"; sub = "COMMERCIAL"
            else:
                bulb(ctx, x, y - 200, 140, 1.0 - P(t, ts + 0.3, ts + 0.9), WARM, 1.0, "unpaid", P(t, ts - 0.4, ts))
                lab = "BILLS NEVER PAID"; sub = "COMMERCIAL"
            font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 150, 420, 32, A_(WHITE, 1))
            font(ctx, 18, "Bold"); text(ctx, sub, x, y + 215, A_(MUTED, 1), align="center", spacing=3)
            ctx.restore()
        ungroup(ctx, ca)
    # D (20-21): 22 of 100
    da = P(t, t20 - 0.3, t20 + 0.3)
    if da > 0:
        group(ctx)
        sa = 1 - P(t, t21 - 0.3, t21 + 0.3, eio)
        if sa > 0:
            glow(ctx, 960, 520, 420, CORAL, 0.14 * sa)
            label(ctx, "2020-21: AT&C LOSSES", 960, 330, sa, 32, MUTED, 3)
            odo(ctx, "22%", 960, 600, 240, CORAL, P(t, W_(20, "twenty", 3) - 0.3, W_(20, "twenty", 3) + 0.8), a=sa)
            label(ctx, "OF ALL ELECTRICITY (21.91%)", 960, 690, sa * P(t, W_(20, "electricity") - 0.4, W_(20, "electricity")), 28, WHITE, 2)
        ba2 = P(t, t21 - 0.2, t21 + 0.4)
        if ba2 > 0:
            nd = int(round(22 * P(t, t21, W_(21, "dark") + 0.3, LIN)))
            dk = set(UNB21[:16] + UNP21)
            order = UNB21 + UNP21
            on = set(order[:nd])
            def st(k):
                if k in on: return (0.0, WARM, ("none" if k in UNB21 else "unpaid"), 1.0)
                return (1.0, WARM, None, 0)
            light_string(ctx, t, st, a=ba2, y0=330, dy=140, show=1.0)
            count_badge(ctx, nd, 100, 1600, 230, ba2)
            chip(ctx, "2020-21", 300, 230, ba2, col=AMBER, size=30, fill=0.2)
        ungroup(ctx, da)
    ctx.restore()
    src_tag(ctx, SRC_M, P(t, t20 - 0.3, t20) * (1 - P(t, LE(21) + 0.1, LE(21) + 0.4)))
ev(L(13) - 0.1, "hum35", 0.35); ev(W_(13, "discoms") - 0.3, "pop", 0.45); ev(W_(14, "state") - 0.3, "pop", 0.4)
for _w in ("homes", "shops", "farms"): ev(W_(13, _w) - 0.2, "bulb35", 0.3)
ev(W_(15, "last") - 0.3, "pop", 0.4)
for _w in ("buys", "carries", "sends", "collects"): ev(W_(16, _w) - 0.3, "pop", 0.4)
ev(W_(16, "collects") - 0.1, "coins", 0.35); ev(W_(16, "sends") - 0.2, "tick35", 0.35)
ev(L(17) - 0.2, "impact", 0.35)
for _w in ("technical", "commercial"): ev(W_(17, _w) - 0.2, "tick", 0.25)
ev(W_(18, "never") - 0.3, "powerdown35", 0.35)
ev(W_(19, "heat") - 0.4, "zap", 0.3); ev(W_(19, "theft") - 0.4, "pop", 0.4); ev(W_(19, "missing") - 0.3, "error", 0.25); ev(W_(19, "bills") - 0.4, "pop", 0.4)
ev(W_(20, "twenty", 3) - 0.3, "tick", 0.45); ev(L(21) - 0.2, "flicker35", 0.4)

# =========================================================== E  how much it shrank, part 1 (22-27)
def scene_shrink(ctx, t):
    t22, t23, t24, t25, t26, t27 = (L(i) for i in range(22, 28))
    ctx.save(); cam(ctx, t, [(t22 - 0.4, 1.0, 960, 540), (t23, 1.0, 960, 560), (W_(23, "fifteen"), 1.04, 960, 560), (t24, 1.0, 960, 540),
                             (t25, 1.03, 860, 560), (t26, 1.03, 1060, 560), (t27, 1.0, 960, 540), (W_(27, "six", 1), 1.05, 960, 560), (LE(27) + 0.3, 1.0, 960, 540)], wob=0.4)
    room(ctx, floor=False)
    q_heading(ctx, t, t22, t23 + 0.1, 2, "How much the leak shrank")
    # A (23-24): 22 dark bulbs, seven light up again
    aa = P(t, t23 - 0.3, t23 + 0.3) * (1 - P(t, t25 - 0.4, t25))
    if aa > 0:
        group(ctx)
        rel = P(t, W_(23, "fallen") - 0.4, W_(23, "fifteen") + 0.4, LIN)
        relit = (UNB21[12:] + UNP21[3:])[: int(round(7 * rel))]
        def st(k):
            if k in UNB21 or k in UNP21:
                if k in relit: return (1.0, WARM, "paid", 1.0)
                return (0.0, WARM, ("none" if k in UNB21 else "unpaid"), 1.0)
            return (1.0, WARM, None, 0)
        light_string(ctx, t, st, y0=380, dy=130, s=28)
        n = 22 - len(relit)
        count_badge(ctx, n, 100, 1600, 250, 1.0, col=(CORAL if n > 15 else AMBER2))
        yr = "2020-21" if rel < 0.5 else "2024-25"
        chip(ctx, yr, 300, 250, 1.0, col=AMBER, size=30, fill=0.2)
        chip(ctx, "BOTH ABOUT GETTING PAID", 960, 250, P(t, t24 - 0.3, t24), col=GOOD, size=34, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    # B (25-26): two gauges
    ba = P(t, t25 - 0.3, t25 + 0.3) * (1 - P(t, t27 - 0.4, t27))
    if ba > 0:
        group(ctx)
        for k, (lab, v0, v1, w_, ln) in enumerate((("SHARE OF POWER BILLED", 84.08, 87.59, "eighty", 25), ("SHARE OF BILLS COLLECTED", 92.9, 97.0, "ninety", 26))):
            x = 600 + k * 720; y = 700
            qa = P(t, L(ln) - 0.4, L(ln) + 0.2)
            if qa <= 0: continue
            mv = P(t, W_(ln, w_) - 0.3, W_(ln, w_) + 0.6, eio)
            gauge(ctx, x, y, 230, mix(v0, v1, mv), qa, lo=70, hi=100, target=v0, tp=P(t, W_(ln, w_, 1) - 0.3, W_(ln, w_, 1)), ticks=(70, 80, 90, 100))
            label(ctx, lab, x, 345, qa, 30, WHITE, 2)
            odo(ctx, f"{round(v1)}%", x, 820, 96, GOOD, P(t, W_(ln, w_) - 0.2, W_(ln, w_) + 0.6), a=qa)
            chip(ctx, f"UP FROM {round(v0)}%", x, 900, P(t, W_(ln, w_, 1) - 0.3, W_(ln, w_, 1)), col=AMBER, size=28, fill=0.2)
        ungroup(ctx, ba)
    # C (27): the gap per unit as coin stacks (one coin = 3 paise)
    ca = P(t, t27 - 0.3, t27 + 0.3)
    if ca > 0:
        group(ctx)
        label(ctx, "COST OF ONE UNIT MINUS WHAT IT EARNS", 960, 320, 1.0, 30, WHITE, 2)
        font(ctx, 20, "Bold"); text(ctx, "one coin = 3 paise", 960, 356, A_(MUTED, 1), align="center")
        base = 860
        for k, (yr, v, w_, nth) in enumerate((("2020-21", 69, "sixty", 0), ("2024-25", 6, "six", 1))):
            x = 720 + k * 480
            q = P(t, W_(27, w_, nth) - 0.4, W_(27, w_, nth) + 0.6, LIN)
            n = v / 3 * q
            coin_stack(ctx, x, base, int(n), 36, 1.0, col=(CORAL if k == 0 else AMBER))
            label(ctx, yr, x, base + 50, P(t, W_(27, w_, nth) - 0.4, W_(27, w_, nth)), 28, MUTED, 2)
            if q > 0:
                font(ctx, 52, "Black"); text(ctx, f"{v} paise", x, base - int(n) * 36 * 0.42 - 44, A_(WHITE, P(t, W_(27, w_, nth), W_(27, w_, nth) + 0.4)), align="center")
        ungroup(ctx, ca)
    ctx.restore()
    src_tag(ctx, SRC_M, P(t, t23 - 0.3, t23) * (1 - P(t, t27 - 0.3, t27)))
    src_tag(ctx, SRC_G, P(t, t27 - 0.1, t27 + 0.3))
ev(W_(23, "fallen") - 0.4, "bulb35", 0.35)
for _k in range(7): ev(W_(23, "fallen") - 0.4 + (_k + 0.5) * (W_(23, "fifteen") - W_(23, "fallen") + 0.8) / 7, "bulb35", 0.3)
ev(L(24) - 0.3, "chime", 0.35)
for _l, _w in ((25, "eighty"), (26, "ninety")):
    ev(L(_l) - 0.4, "whoosh", 0.25); ev(W_(_l, _w) - 0.3, "needle", 0.4); ev(W_(_l, _w, 1) - 0.3, "pop", 0.35)
ev(W_(27, "sixty") - 0.4, "coins", 0.45); ev(W_(27, "six", 1) - 0.4, "coins", 0.3)

# =========================================================== F  how much it shrank, part 2 (28-31)
def scene_dues(ctx, t):
    t28, t29, t30, t31 = (L(i) for i in range(28, 32))
    ctx.save(); cam(ctx, t, [(t28 - 0.4, 1.04, 960, 540), (t29, 1.0, 960, 540), (W_(29, "lakh"), 1.0, 960, 520), (W_(29, "three", 0), 1.12, 1000, 700),
                             (t30, 1.0, 960, 540), (W_(30, "recharge"), 1.06, 1100, 540), (t31, 1.0, 960, 540), (LE(31) + 0.3, 1.02, 960, 540)], wob=0.4)
    room(ctx)
    # A (28): days to pay power plants
    aa = P(t, t28 - 0.3, t28 + 0.3) * (1 - P(t, t29 - 0.4, t29))
    if aa > 0:
        group(ctx)
        label(ctx, "DAYS DISCOMS TAKE TO PAY POWER PLANTS", 960, 300, 1.0, 30, WHITE, 2)
        power_plant(ctx, 420, 800, 130, 1.0, t)
        clock_face(ctx, 420, 430, 60, 1.0, t, MUTED, 3.0 * (1 - P(t, W_(28, "thirteen"), W_(28, "thirteen") + 0.4)))
        cd = P(t, W_(28, "faster") - 0.2, W_(28, "thirteen") + 0.2, eio)
        v = 178 - 65 * cd
        cur = int(math.ceil(v)); fr = cur - v
        done = cd >= 1
        col = mixc(CORAL, GOOD, cd)
        tear_calendar(ctx, 1150, 600, 340, 1.0, num=str(cur), sub="DAYS", col=col, flip=(0 if done else fr), nxt=(str(max(113, cur - 1)), col))
        chip(ctx, "2020-21: 178", 1560, 500, P(t, W_(28, "seventy") - 0.3, W_(28, "seventy")), col=CORAL, size=30, fill=0.2)
        strike(ctx, 1460, 1660, 500, P(t, W_(28, "seventy") + 0.1, W_(28, "seventy") + 0.5))
        chip(ctx, "2024-25: 113", 1560, 600, P(t, W_(28, "thirteen") - 0.2, W_(28, "thirteen") + 0.1), col=GOOD, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    # B (29): old dues melt away in monthly instalments
    ba = P(t, t29 - 0.3, t29 + 0.3) * (1 - P(t, t30 - 0.4, t30))
    if ba > 0:
        group(ctx)
        base = 860; NS = 42; sh = 13.0
        label(ctx, "OLD UNPAID BILLS TO POWER PLANTS", 960, 300, 1.0, 30, WHITE, 2)
        q = P(t, t29 - 0.2, W_(29, "lakh") + 0.3, eio)
        melt = P(t, W_(29, "monthly") - 0.2, W_(29, "three", 0) + 0.3, LIN)
        val = mix(139947, 3330, melt)
        gone = (NS - NS * 3330 / 139947) * melt
        slab_stack(ctx, 760, base, 320, NS * q, sh, 1.0, gone=gone, t=t, drip=P(t, W_(29, "monthly") - 0.2, W_(29, "monthly")) * (1 - P(t, W_(29, "three", 0), W_(29, "three", 0) + 0.5)))
        # slabs sliding off the top, one a month
        if 0 < melt < 1:
            top = base - (NS - gone) * sh
            for k in range(3):
                ph = (gone + k / 3) % 1
                ctx.set_source_rgba(*hexc("E0B04A")[:3], 1 - ph); ctx.rectangle(760 - 160 + ph * 380, top - 14 + ph * ph * 160, 320 * (1 - ph * 0.5), sh - 2); ctx.fill()
        ty = base - max(1.2, (NS - gone)) * sh * q - 60
        font(ctx, 64, "Black"); rtext(ctx, fmt_cr(val), 1180, max(380, ty) + 20, A_(AMBER2 if melt < 1 else GOOD, q), align="left")
        lab = "JUNE 2022" if melt < 0.05 else ("27 MARCH 2026" if melt >= 1 else "")
        label(ctx, lab, 1180, max(380, ty) + 70, q * (1 if lab else 0), 26, MUTED, 2, align="left")
        chip(ctx, "MONTHLY INSTALMENTS", 330, 640, P(t, W_(29, "monthly") - 0.3, W_(29, "monthly")), col=AMBER, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, ba)
    # C (30-31): smart meters, prepaid like a phone
    ca = P(t, t30 - 0.3, t30 + 0.3)
    if ca > 0:
        group(ctx)
        ma = 1 - P(t, t31 - 0.3, t31 + 0.3, eio)
        if ma > 0:
            def st(k): return (1.0, WARM, None, 0)
            light_string(ctx, t, st, a=ma, n=14, rows=1, x0=180, x1=1740, y0=250, sag=50, s=34)
            press = P(t, W_(30, "recharge") - 0.2, W_(30, "recharge") + 0.3)
            used = P(t, t30, W_(30, "recharge") - 0.2, LIN)
            bal = 350 - 300 * used + 300 * P(t, W_(30, "recharge"), W_(30, "recharge") + 0.4)
            smart_meter(ctx, 620, 600, 280, ma, reading=f"{1042 + int((t - t30) * 3):05d}", t=t, pulse=P(t, W_(30, "record") - 0.3, W_(30, "record")))
            mobile(ctx, 1260, 590, 480, ma, balance=f"₹{int(bal)}", fill=bal / 350, press=press)
            label(ctx, "RECORDS USE", 620, 900, ma * P(t, W_(30, "record") - 0.3, W_(30, "record")), 26, WHITE, 2)
            chip(ctx, "PREPAID, LIKE A PHONE RECHARGE", 1260, 890, ma * P(t, W_(30, "prepaid") - 0.3, W_(30, "prepaid")), col=AMBER, size=28, fill=0.9, tcol=INK)
            for k in range(4):
                ph = ((t * 0.8 + k / 4) % 1)
                ctx.set_source_rgba(*hexc("5AA9FF")[:3], ma * math.sin(math.pi * ph)); ctx.new_path(); ctx.arc(mix(800, 1100, ph), 520 - 40 * math.sin(math.pi * ph), 6, 0, 6.283); ctx.fill()
        # the count of meters: one icon = 1 crore
        qa = P(t, t31 - 0.2, t31 + 0.4)
        if qa > 0:
            label(ctx, "SMART METERS, ONE ICON = 1 CRORE", 960, 300, qa, 28, MUTED, 2)
            fill_n = 7.24 * P(t, W_(31, "seven") - 0.2, W_(31, "installed") + 0.4, LIN)
            for k in range(21):
                r_, c_ = divmod(k, 11)
                x = 430 + c_ * 106; y = 470 + r_ * 200
                frac = clamp(20.33 - k)
                if frac <= 0: continue
                pq = P(t, W_(31, "approved") - 0.4 + k * 0.05, W_(31, "approved") + k * 0.05, eback)
                if pq <= 0: continue
                ctx.save(); ctx.translate(x, y); SC(ctx, clamp(pq, 0, 1.1)); ctx.translate(-x, -y)
                ctx.save(); ctx.rectangle(x - 40, y - 60, 80 * frac, 130); ctx.clip()
                fv = clamp(fill_n - k)
                ctx.set_source_rgba(*SLATE[:3], 1); ctx.set_line_width(3); rrect(ctx, x - 34, y - 50, 68, 100, 10); ctx.stroke()
                if fv > 0:
                    ctx.save(); ctx.rectangle(x - 40, y - 60, 80 * fv, 130); ctx.clip()
                    smart_meter(ctx, x, y, 72, 1.0, reading="", t=t); ctx.restore()
                ctx.restore(); ctx.restore()
            chip(ctx, "APPROVED UNDER THE CENTRAL SCHEME: 20.33 CRORE", 960, 790, P(t, W_(31, "approved") - 0.3, W_(31, "approved")), col=SLATE, size=28, fill=0.9, tcol=WHITE)
            chip(ctx, "INSTALLED, ALL SCHEMES, JUNE 2026: 7.24 CRORE", 960, 870, P(t, W_(31, "installed") - 0.3, W_(31, "installed")), col=AMBER, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    ctx.restore()
    src_tag(ctx, SRC_J, P(t, t28 - 0.3, t28) * (1 - P(t, t29 - 0.3, t29)))
    src_tag(ctx, SRC_LS, P(t, t29 - 0.1, t29 + 0.3) * (1 - P(t, t30 - 0.3, t30)))
    src_tag(ctx, SRC_SM, P(t, t31 - 0.1, t31 + 0.3))
ev(W_(28, "faster") - 0.2, "page35", 0.45); ev(W_(28, "thirteen") - 0.1, "pop", 0.4); ev(W_(28, "seventy") + 0.1, "scratch", 0.3)
ev(W_(29, "lakh") - 0.5, "stack", 0.45); ev(W_(29, "monthly") - 0.2, "melt35", 0.45); ev(W_(29, "three", 0) - 0.2, "chime", 0.35)
ev(L(30) - 0.2, "meter35", 0.4); ev(W_(30, "recharge") - 0.2, "recharge35", 0.5)
ev(W_(31, "approved") - 0.4, "pop", 0.4); ev(W_(31, "seven") - 0.2, "tick", 0.35); ev(W_(31, "installed") - 0.3, "pop", 0.35)

# =========================================================== G  still in trouble, part 1 (32-36)
TOWER_H = 560.0
def scene_trouble(ctx, t):
    t32, t33, t34, t35, t36 = (L(i) for i in range(32, 37))
    gy = 860
    ctx.save(); cam(ctx, t, [(t32 - 0.4, 2.6, 1090, gy - TOWER_H - 6), (W_(33, "erase"), 2.6, 1090, gy - TOWER_H - 6), (W_(33, "bad") + 0.2, 1.0, 960, 540),
                             (t34, 1.0, 960, 540), (t35, 1.0, 960, 540), (W_(35, "seven"), 1.06, 900, 560), (t36, 1.0, 960, 540), (LE(36) + 0.3, 1.02, 960, 540)], wob=0.4)
    room(ctx)
    # A (33-34): honest scale, one good year on top of the past losses
    aa = P(t, t33 - 0.4, t33 + 0.2) * (1 - P(t, t35 - 0.4, t35))
    if aa > 0:
        group(ctx)
        bh = TOWER_H
        n = 28
        for k in range(n):
            y = gy - (k + 1) * TOWER_H / n
            if gy - y > bh + 1: break
            ctx.set_source_rgba(*mixc(CORAL, hexc("8A3A33"), (k % 2) * 0.4)[:3], 1); ctx.rectangle(840, y + 1, 300, TOWER_H / n - 2); ctx.fill()
        gh = max(3.0, TOWER_H * 2701 / 647210)
        ctx.set_source_rgba(*GOOD[:3], 1); ctx.rectangle(840, gy - TOWER_H - gh, 300, gh); ctx.fill()
        glow(ctx, 990, gy - TOWER_H, 60, GOOD, 0.3)
        font(ctx, 12, "Black"); text(ctx, "ONE GOOD YEAR, 2024-25: ₹2,701 CR", 1150, gy - TOWER_H - 2, A_(GOOD, 1 - P(t, W_(33, "erase"), W_(33, "bad"))), align="left")
        label(ctx, "ONE GOOD YEAR", 1180, gy - TOWER_H - 20, P(t, W_(33, "bad"), W_(33, "bad") + 0.4), 28, GOOD, 2, align="left")
        label(ctx, "MANY BAD YEARS", 1180, gy - TOWER_H / 2, P(t, W_(33, "bad"), W_(33, "bad") + 0.4), 28, CORAL, 2, align="left")
        va = P(t, W_(34, "six") - 0.4, W_(34, "six") + 0.2)
        if va > 0:
            label(ctx, "PAST LOSSES ADDED UP, MARCH 2025", 500, 420, va, 24, MUTED, 2)
            odo(ctx, "₹6.47 LAKH CR", 500, 520, 78, CORAL, P(t, W_(34, "six") - 0.3, W_(34, "six") + 0.8), a=va)
        ungroup(ctx, aa)
    # B (35): the backpack
    ba = P(t, t35 - 0.3, t35 + 0.3) * (1 - P(t, t36 - 0.4, t36))
    if ba > 0:
        group(ctx)
        b2 = P(t, W_(35, "seven") - 0.4, W_(35, "seven") + 0.2, eback)
        bend = mix(0.45, 0.9, clamp(b2))
        ph = t * 3.2 * (1 - 0.5 * clamp(b2))
        for k in range(12):
            x = ((k * 200 - t * 120 * (1 - 0.6 * clamp(b2))) % 2400) - 240
            ctx.set_source_rgba(1, 1, 1, 0.08); ctx.rectangle(x, gy + 10, 90, 6); ctx.fill()
        sh, ang = walker(ctx, 720, gy, 260, 1.0, bend, hexc("E0874A"), ph)
        bx = sh[0] - math.cos(ang) * 150 + 20; by = sh[1] + math.sin(ang) * 30 + 60
        backpack(ctx, bx, by, 260, 300, 1.0, label="₹6.47 LAKH CR", sub="PAST LOSSES")
        if b2 > 0:
            yy = by - 300 + (1 - clamp(b2)) * -300
            backpack(ctx, bx + 10, yy, 240, 260, clamp(b2 * 2), col=hexc("4E6FA8"), label="₹7.26 LAKH CR", sub="BORROWINGS")
        discom(ctx, 1450, gy, 130, 1.0, 0.6)
        label(ctx, "ALL DISCOMS, MARCH 2025", 1450, 560, 1.0, 24, MUTED, 2)
        ungroup(ctx, ba)
    # C (36): profit counts subsidy still to come
    ca = P(t, t36 - 0.3, t36 + 0.3)
    if ca > 0:
        group(ctx)
        govt(ctx, 420, 700, 1.25, 1.0, col=STATEC)
        label(ctx, "STATE GOVERNMENTS", 420, 760, 1.0, 28, STATEC, 2)
        discom(ctx, 1480, 760, 220, 1.0, 0.8)
        # promised subsidy coins: some arrive, some wait
        for k in range(7):
            ph = ((t - t36) * 0.45 + k / 7) % 1
            late = k % 3 == 1
            u = ph if not late else min(ph, 0.55)
            x = mix(620, 1300, u); y = 560 - 110 * math.sin(math.pi * u)
            al = (1 - clamp((ph - 0.85) / 0.15)) if not late else (0.5 + 0.5 * math.sin(t * 6))
            if t > t36: coin_stack(ctx, x, y, 1, 30, al, col=(AMBER if not late else hexc("8A9BB8")))
        clock_face(ctx, mix(620, 1300, 0.55), 360, 50, P(t, W_(36, "time") - 0.4, W_(36, "time")), t, CORAL, 4)
        chip(ctx, "PROFIT COUNTS SUBSIDY STATES PROMISED", 960, 300, P(t, W_(36, "subsidies") - 0.3, W_(36, "subsidies")), col=AMBER, size=30, fill=0.9, tcol=INK)
        chip(ctx, "NOT ALL ARRIVES ON TIME", 960, 820, P(t, W_(36, "time") - 0.3, W_(36, "time")), col=CORAL, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    ctx.restore()
    qh = P(t, t32 - 0.5, t32) * (1 - P(t, t33 - 0.3, t33 + 0.1))
    if qh > 0:
        room(ctx, qh, floor=False)
        q_heading(ctx, t, t32, t33 + 0.1, 3, "Why still in trouble")
    src_tag(ctx, SRC_J, P(t, t33 + 0.2, t33 + 0.6) * (1 - P(t, t34 - 0.3, t34)))
    src_tag(ctx, SRC_RS, P(t, t34 - 0.1, t34 + 0.3) * (1 - P(t, t36 - 0.3, t36)))
    src_tag(ctx, SRC_PRS, P(t, t36 - 0.1, t36 + 0.3))
ev(L(33) + 0.4, "stack", 0.4); ev(W_(33, "erase") + 0.3, "whoosh", 0.3); ev(W_(34, "six") - 0.3, "tick", 0.4)
ev(L(35) - 0.2, "step", 0.35); ev(W_(35, "seven") - 0.4, "pack35", 0.55); ev(W_(35, "seven") + 0.1, "creak", 0.3)
ev(L(36) - 0.1, "coins", 0.3); ev(W_(36, "time") - 0.4, "clocktick", 0.4)
SHAKE.append((W_(35, "seven") + 0.1, 0.4))

# =========================================================== H  still in trouble, part 2 (37-42)
def scene_politics(ctx, t):
    t37, t38, t39, t40, t41, t42 = (L(i) for i in range(37, 43))
    ctx.save(); cam(ctx, t, [(t37 - 0.4, 1.0, 960, 540), (t38, 1.0, 960, 540), (W_(39, "late"), 1.05, 960, 540), (t40, 1.0, 960, 560),
                             (t41, 1.0, 960, 540), (W_(41, "cuts"), 1.06, 1100, 580), (t42, 1.0, 960, 540), (LE(42) + 0.3, 1.02, 960, 540)], wob=0.4)
    night(ctx, 1.0, t)
    headline(ctx, "A large part of the problem is political", 300, t, t37 - 0.1, 58, WHITE, hi={7}, a=1 - P(t, t38 - 0.3, t38))
    # A (38-39): farms, the state and the discom
    aa = P(t, t38 - 0.3, t38 + 0.3) * (1 - P(t, t40 - 0.4, t40))
    if aa > 0:
        group(ctx)
        gy = 820
        ground(ctx, gy, 1.0, hexc("1A2C4A"))
        for k in range(3):
            home(ctx, 230 + k * 210, gy, 170, 1.0, 1.0, kind="farm")
        home(ctx, 800, gy, 140, 1.0, 1.0)
        label(ctx, "FARMS AND SOME HOMES", 500, gy + 50, 1.0, 24, MUTED, 2)
        chip(ctx, "CHEAP OR FREE POWER", 500, 520, P(t, W_(38, "free") - 0.3, W_(38, "free")), col=AMBER, size=30, fill=0.9, tcol=INK)
        dlit = 1.0 - 0.5 * P(t, W_(39, "late") - 0.2, W_(39, "late") + 0.3)
        discom(ctx, 1180, gy, 200, 1.0, dlit)
        govt(ctx, 1640, gy - 60, 1.0, 1.0, col=STATEC)
        label(ctx, "STATE GOVERNMENT", 1640, gy + 50, 1.0, 24, STATEC, 2)
        sag_line(ctx, 1080, gy - 200, 850, gy - 110, 30, 1.0)
        late = P(t, W_(39, "late") - 0.3, W_(39, "late"))
        for k in range(5):
            ph = ((t - t39) * 0.6 + k / 5) % 1
            u = ph if late < 0.5 else min(ph, 0.35)
            if t > t39 - 0.2:
                coin_stack(ctx, mix(1540, 1290, u), gy - 330 - 60 * math.sin(math.pi * u), 1, 26, 1.0 if late < 0.5 else 0.6)
        ok = P(t, W_(39, "healthy") - 0.3, W_(39, "healthy")) * (1 - late)
        if ok > 0:
            tick_mark(ctx, 1180, gy - 360, 60, ok, GOOD)
            label(ctx, "PAID ON TIME: HEALTHY", 1180, gy - 430, ok, 26, GOOD, 2)
        if late > 0:
            clock_face(ctx, 1440, gy - 420, 44, late, t, CORAL, 4)
            label(ctx, "PAID LATE", 1440, gy - 490, late, 26, CORAL, 2)
            bq = P(t, W_(39, "borrows") - 0.3, W_(39, "borrows") + 0.2, eback)
            if bq > 0:
                gq = P(t, W_(39, "debt") - 0.3, W_(39, "debt") + 1.0, eio)
                backpack(ctx, 920, gy - 230, 120 * mix(1, 1.4, gq) * clamp(bq, 0.01, 1.1), 140 * mix(1, 1.4, gq) * clamp(bq, 0.01, 1.1), 1.0, label="DEBT")
                label(ctx, "THE DISCOM BORROWS", 920, gy - 470, bq, 26, CORAL, 2)
        ungroup(ctx, aa)
    # B (40): fifteen dark bulbs
    ba = P(t, t40 - 0.3, t40 + 0.3) * (1 - P(t, t41 - 0.4, t41))
    if ba > 0:
        group(ctx)
        def st(k):
            if k in DARK15: return (0.0, WARM, ("none" if k in UNB25 else "unpaid"), 1.0)
            return (1.0, WARM, None, 0)
        light_string(ctx, t, st, y0=380, dy=130, s=28)
        count_badge(ctx, 15, 100, 1600, 250, 1.0, col=AMBER2)
        chip(ctx, "STILL A LOT", 960, 250, P(t, W_(40, "lot") - 0.3, W_(40, "lot")), col=CORAL, size=34, fill=0.9, tcol=INK)
        chip(ctx, "2024-25", 300, 250, 1.0, col=AMBER, size=30, fill=0.2)
        ungroup(ctx, ba)
    # C (41): less money, old kit, power cuts
    ca = P(t, t41 - 0.3, t41 + 0.3) * (1 - P(t, t42 - 0.4, t42))
    if ca > 0:
        group(ctx)
        gy = 820
        ground(ctx, gy, 1.0, hexc("1A2C4A"))
        wallet(ctx, 330, 620, 160, 1.0, fill=0.15, open_=0.6)
        label(ctx, "LESS TO SPEND", 330, 760, 1.0, 26, CORAL, 2)
        transformer(ctx, 700, gy, 300, 1.0, old=P(t, W_(41, "transformers") - 0.4, W_(41, "transformers")), t=t)
        sag_line(ctx, 700 + 135, gy - 450, 1700, gy - 420, 40, 1.0)
        label(ctx, "OLD WIRES AND TRANSFORMERS", 700, gy + 50, P(t, W_(41, "wires") - 0.3, W_(41, "wires")), 24, MUTED, 2)
        cut = P(t, W_(41, "cuts") - 0.4, W_(41, "cuts") + 0.2)
        for k in range(5):
            x = 1040 + k * 180
            lit = 1.0 if cut <= 0 else (0.0 if cut >= 1 else (0.3 + 0.7 * (math.sin(t * 40 + k * 3) > 0.2)) * (1 - cut))
            home(ctx, x, gy, 150, 1.0, lit)
        chip(ctx, "MORE POWER CUTS", 1400, 520, cut, col=CORAL, size=32, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    # D (42): the target
    da = P(t, t42 - 0.3, t42 + 0.3)
    if da > 0:
        group(ctx)
        label(ctx, "AT&C LOSSES, SHARE OF ALL ELECTRICITY", 960, 330, 1.0, 28, MUTED, 2)
        x0, x1, y = 260, 1660, 620
        def X(v): return mix(x0, x1, v / 25)
        ctx.set_source_rgba(*SLATE[:3], 1); rrect(ctx, x0, y - 10, x1 - x0, 20, 10); ctx.fill()
        for v in range(0, 26, 5):
            font(ctx, 24, "Bold"); text(ctx, f"{v}%", X(v), y + 60, A_(MUTED, 1), align="center")
        ba2 = P(t, W_(42, "twelve") - 0.3, W_(42, "fifteen") + 0.2, eio)
        ctx.set_source_rgba(*GOOD[:3], 0.35 * ba2); rrect(ctx, X(12), y - 60, (X(15) - X(12)) * ba2, 120, 14); ctx.fill()
        ctx.set_source_rgba(*GOOD[:3], ba2); ctx.set_line_width(3); rrect(ctx, X(12), y - 60, (X(15) - X(12)) * ba2, 120, 14); ctx.stroke()
        label(ctx, "TARGET: 12 TO 15%", X(13.5), y - 90, P(t, W_(42, "fifteen") - 0.2, W_(42, "fifteen") + 0.2), 30, GOOD, 2)
        for v, lab, col, ts in ((21.91, "2020-21: 22%", CORAL, t42), (15.04, "2024-25: 15%", AMBER2, t42 + 0.5)):
            q = P(t, ts - 0.2, ts + 0.3, eback)
            if q <= 0: continue
            ctx.set_source_rgba(*col[:3], 1); ctx.new_path(); ctx.arc(X(v), y, 22 * clamp(q, 0, 1.2), 0, 6.283); ctx.fill()
            label(ctx, lab, X(v), y + 130, q, 28, col, 2)
        arrow(ctx, X(21.5), y + 170, X(15.6), y + 170, P(t, t42 + 0.5, t42 + 1.2), WHITE, 4, 14)
        ungroup(ctx, da)
    ctx.restore()
    src_tag(ctx, SRC_M, (P(t, t40 - 0.3, t40) * (1 - P(t, t41 - 0.3, t41))) + P(t, t42 - 0.3, t42))
ev(L(37) - 0.2, "riser", 0.3); ev(W_(38, "free") - 0.3, "pop", 0.4); ev(L(39) - 0.1, "coins", 0.35); ev(W_(39, "healthy") - 0.3, "chime", 0.3)
ev(W_(39, "late") - 0.3, "clocktick", 0.45); ev(W_(39, "borrows") - 0.3, "pack35", 0.45)
ev(L(40) - 0.2, "flicker35", 0.4); ev(W_(40, "lot") - 0.3, "impact", 0.35)
ev(W_(41, "transformers") - 0.4, "zap", 0.35); ev(W_(41, "cuts") - 0.4, "powerdown35", 0.55)
ev(L(42) - 0.1, "slide", 0.35); ev(W_(42, "twelve") - 0.3, "draw", 0.35); ev(W_(42, "fifteen") - 0.2, "pop", 0.35)

# =========================================================== I  recap (43-47)
def scene_recap(ctx, t):
    t43, t44 = L(43), L(44)
    ctx.save(); cam(ctx, t, [(t43 - 0.4, 1.04, 960, 560), (t44, 1.0, 960, 540), (LE(47) + 0.6, 1.02, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Let us put it together", 300, t, t43 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t44 - 0.3, t44))
    cards = (("BUY, SEND, COLLECT", "Discoms must be paid for every unit they buy", 44),
             ("LEAK: 22% TO 15%", "Unbilled power, theft and unpaid bills, 2020-21 to 2024-25", 45),
             ("₹2,701 CRORE PROFIT", "Combined, in 2024-25, after years of losses", 46),
             ("₹6.47 LAKH CRORE", "Past losses still carried, March 2025", 47))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 285 + k * 450; y = 600
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 205, y - 300, 410, 590, 1.0, r=26, accent=(CORAL if k == 3 else (GOOD if k == 2 else AMBER)))
        if k == 0:
            power_plant(ctx, x - 100, y - 20, 55, 1.0, t); discom(ctx, x + 10, y - 20, 70, 1.0); home(ctx, x + 120, y - 20, 60, 1.0)
        elif k == 1:
            for j in range(10):
                r_, c_ = divmod(j, 5)
                bulb(ctx, x - 140 + c_ * 70, y - 200 + r_ * 90, 40, 0.0 if j in (2, 7) else 1.0, WARM, 1.0, glow_k=0.5)
        elif k == 2:
            bulb(ctx, x, y - 230, 150, 1.0, WARM, 1.0, "paid", 1.0)
        else:
            backpack(ctx, x, y - 110, 170, 200, 1.0, label="DEBTS")
        font(ctx, 28, "Black"); rtext(ctx, big, x, y + 90, A_(AMBER2 if k < 2 else (GOOD if k == 2 else CORAL), 1), align="center")
        font(ctx, 22, "Bold"); lines_in(ctx, small, x, y + 145, 360, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
    src_tag(ctx, "Sources: PIB 2026, Rajya Sabha 9 Feb 2026", P(t, L(45) - 0.3, L(45)))
ev(L(43) - 0.3, "riser", 0.35)
for _l in (44, 45, 46, 47): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== J  take-away (48-49)
def scene_take(ctx, t):
    t48, t49 = L(48), L(49)
    ha = P(t, t48 - 0.1, t48 + 0.3) * (1 - P(t, t49 - 0.4, t49))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t48 - 0.5, 1.0, 960, 540), (t49, 1.02, 960, 540)], wob=0.4)
        room(ctx, floor=False)
        headline(ctx, "One thing to take with you", 540, t, t48, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t49 - 0.2, t49 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t49 - 0.2, 1.1, 960, 560), (W_(49, "business"), 1.0, 960, 540), (LE(49) + 1, 0.96, 960, 540)], wob=0.3)
        group(ctx)
        night(ctx, 1.0, t)
        half = P(t, W_(49, "producing") - 0.3, W_(49, "half") + 0.3, LIN)
        paid = P(t, W_(49, "paid") - 0.4, W_(49, "delivers") + 0.3, LIN)
        def st(k):
            u = k / 100
            if u < half * 0.5 or u < paid: return (1.0, WARM, ("paid" if u < paid else None), 1.0 if u < paid else 0.0)
            return (0.0, WARM, None, 0)
        light_string(ctx, t, st, y0=380, dy=130, s=28)
        chip(ctx, "PRODUCING IS ONLY HALF THE JOB", 960, 250, P(t, W_(49, "half") - 0.3, W_(49, "half")) * (1 - P(t, W_(49, "paid") - 0.3, W_(49, "paid"))), col=WHITE, size=38, fill=0.9, tcol=INK)
        chip(ctx, "GETTING PAID FOR WHAT YOU DELIVER", 960, 250, P(t, W_(49, "paid") - 0.3, W_(49, "paid")), col=GOOD, size=38, fill=0.9, tcol=INK)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(48) - 0.3, "riser", 0.4); ev(W_(49, "half") - 0.3, "bulb35", 0.4); ev(W_(49, "paid") - 0.3, "chime", 0.45)
for _k in range(8): ev(W_(49, "paid") - 0.2 + _k * 0.2, "bulb35", 0.2)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB (Ministry of Power), Parliament answers 2026, PRS. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(49) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(49) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.6, scene_string, "powercut", 1.3), (L(10) - 0.3, scene_q, "cut", 0.18), (L(12) - 0.6, scene_leak, "powercut", 1.3),
    (L(22) - 0.6, scene_shrink, "powercut", 1.3), (L(28) - 0.4, scene_dues, "iris", 0.7), (L(32) - 0.6, scene_trouble, "powercut", 1.3),
    (L(37) - 0.4, scene_politics, "whip", 0.4), (L(43) - 0.5, scene_recap, "bulbsweep", 0.9), (L(48) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The festival lights"), (L(10), "Three questions"), (L(12), "Where the money leaks"),
            (L(22), "How much the leak shrank"), (L(32), "Why still in trouble"), (L(43), "Recap"), (L(48), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(49) + 0.5, DUR + 1)]
QSPAN = [(L(12), L(22)), (L(22), L(32)), (L(32), L(43))]
QLAB = ("THE LEAK", "SHRINKING", "STILL IN TROUBLE")
TRACK_END = L(43)
TRACK_HIDE = [(L(12) - 0.6, L(13) + 0.2), (L(22) - 0.6, L(23) + 0.1), (L(32) - 0.6, L(33) + 0.1)]
LEAKS = [L(4) - 0.6, L(22) - 0.6, L(37) - 0.4, L(43) - 0.5]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(43), L(43) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "two"), W_(2, "twenty"), W_(20, "twenty", 3), W_(34, "six")]
AUD = dict(drops=[W_(2, "earlier") - 0.1, W_(20, "twenty", 3) - 0.4, W_(23, "fifteen") - 0.4, W_(29, "three", 0) - 0.4, W_(34, "six") - 0.4],
           progB=[(L(32), L(43))], progC=L(43), intro=L(4),
           beat=[(L(13) + 0.4, L(22) - 0.4), (L(23), L(32) - 0.4), (L(38), L(43) - 0.4), (L(44), L(48) - 0.4)],
           bass0=L(4) + 0.4, take=L(48),
           arp=[(L(4) + 0.4, L(10) - 0.4), (L(28), L(32) - 0.4), (LE(49) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(44) + 0.2], outro=LE(49) + 0.9)
