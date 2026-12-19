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
from obj26 import *

SRC_RABI = "Source: PIB, MSP for rabi crops, Sep 2026"
SRC_KHA = "Source: PIB, MSP for kharif crops, May 2026"
SRC_P25 = "Source: PIB, Oct 2025"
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

from obj11 import truck as truck11

def hall_bg(ctx, a=1.0):
    """auction hall: dark stage, spotlight cone and a long felt table edge"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0F1830")[:3], a); g.add_color_stop_rgba(1, *hexc("1B1630")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    for k in range(-3, 22):
        ctx.set_source_rgba(1, 1, 1, 0.025 * a); ctx.rectangle(-400 + k * 120, -400, 6, H + 800); ctx.fill()
    sp = cairo.RadialGradient(960, 120, 30, 960, 520, 900)
    sp.add_color_stop_rgba(0, *AMBER2[:3], 0.16 * a); sp.add_color_stop_rgba(1, *AMBER2[:3], 0)
    ctx.set_source(sp); ctx.move_to(860, -100); ctx.line_to(1060, -100); ctx.line_to(1500, 1100); ctx.line_to(420, 1100); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("2A2140")[:3], a); ctx.rectangle(-400, 900, W + 800, 600); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 0.5 * a); ctx.rectangle(-400, 900, W + 800, 4); ctx.fill()

def farm_bg(ctx, a=1.0, t=0.0):
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("13213D")[:3], a); g.add_color_stop_rgba(0.7, *hexc("1E2E48")[:3], a); g.add_color_stop_rgba(1, *hexc("1E3A2C")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()

def money_bar(ctx, x, base, w, hh, col, a=1.0):
    if a <= 0 or hh <= 0: return
    g = cairo.LinearGradient(0, base - hh, 0, base)
    g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.45)[:3], a)
    ctx.set_source(g); rrect(ctx, x - w / 2, base - hh, w, hh, 12); ctx.fill()

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t1, t2 = L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.12, 760, 600), (W_(0, "two"), 1.0, 960, 540), (t1, 1.0, 960, 540), (W_(1, "sacks"), 1.05, 900, 580), (t2, 1.0, 960, 540), (LE(2), 1.03, 960, 540)], wob=0.4)
    farm_bg(ctx)
    ground(ctx, 900, 1.0, hexc("1A2A22"))
    for k in range(28):
        wheat_ear(ctx, -40 + k * 75, 980, 150 + 30 * math.sin(k * 1.7), 0.55, sway=math.sin(t * 1.3 + k))
    kg = 50 * P(t, 0.2, 0.9, eo3) + 50 * P(t, W_(1, "two") - 0.3, W_(1, "two") + 0.5, eback)
    platform_scale(ctx, 560, 880, 420, kg, 1.0)
    drop1 = P(t, 0.1, 0.7, eo5); drop2 = P(t, W_(1, "two") - 0.4, W_(1, "two") + 0.2, eo5)
    jute_sack(ctx, 480, 840 - (1 - drop1) * 500, 230, clamp(drop1 * 3), label="50 kg", lsize=36)
    if drop2 > 0: jute_sack(ctx, 650, 840 - (1 - drop2) * 500, 230, clamp(drop2 * 3), label="50 kg", lsize=36)
    qa = P(t, W_(1, "quintal") - 0.3, W_(1, "quintal") + 0.2) * (1 - P(t, t2 - 0.3, t2))
    if qa > 0:
        chip(ctx, "1 QUINTAL = 100 KG", 640, 330, qa, size=34)
    a1 = 1 - P(t, t2 - 0.3, t2)
    if a1 > 0:
        group(ctx)
        chip(ctx, "WHEAT · 2027-28 SEASON", 1420, 250, P(t, 0.3, 0.8), size=28)
        label(ctx, "MINIMUM PRICE", 1420, 360, P(t, W_(0, "minimum") - 0.3, W_(0, "minimum")), 28, MUTED, 4)
        rtext_a = P(t, W_(0, "two") - 0.4, W_(0, "ten") + 0.3)
        odo(ctx, "₹2,610", 1420, 540, 180, AMBER2, rtext_a)
        label(ctx, "FOR EVERY QUINTAL", 1420, 630, P(t, W_(0, "quintal") - 0.3, W_(0, "quintal")), 34, WHITE, 3)
        ungroup(ctx, a1)
    ctx.restore()
    if t > t2 - 0.3:
        b = P(t, t2 - 0.3, t2)
        dim(ctx, b)
        if t > W_(2, "called") - 0.3:
            stamp(ctx, "MINIMUM SUPPORT PRICE", 960, 330, t, W_(2, "minimum") - 0.1, 64, AMBER, rot=-0.04)
        qb = P(t, W_(2, "who") - 0.3, W_(2, "who"))
        bubble(ctx, 160, 480, 1600, 150, qb)
        headline(ctx, "Who actually gets it, and who pays for it?", 565, t, W_(2, "who") - 0.1, 54, WHITE, hi={2, 7}, a=qb)
    src_tag(ctx, SRC_RABI, P(t, 0.4, 1.0) * (1 - P(t, t2 - 0.3, t2)))
ev(0.12, "sackdrop", 0.5); ev(0.2, "riser", 0.3); ev(0.5, "weigh", 0.35)
ev(W_(0, "two") - 0.4, "tick", 0.45); ev(W_(0, "ten") - 0.1, "impact", 0.4); SHAKE.append((W_(0, "ten") - 0.05, 0.25))
ev(W_(1, "two") - 0.35, "sackdrop", 0.5); ev(W_(1, "two") - 0.1, "weigh", 0.4); ev(W_(1, "quintal") - 0.2, "pop", 0.4)
ev(W_(2, "minimum") - 0.15, "stamp", 0.55); ev(W_(2, "who") - 0.3, "swish", 0.4)

# =========================================================== B  the auction (3-6)
def scene_auction(ctx, t):
    t3, t4, t5, t6 = L(3), L(4), L(5), L(6)
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.2, 960, 600), (t3 + 1.2, 1.0, 960, 540), (t4, 1.0, 960, 540), (W_(4, "base") + 0.2, 1.15, 960, 500),
                             (t5 - 0.1, 1.0, 960, 540), (W_(5, "one") + 0.2, 1.12, 1250, 560), (t6, 1.0, 960, 540), (LE(6), 1.05, 960, 520)], wob=0.4)
    hall_bg(ctx)
    auction_desk(ctx, 960, 900, 420, 1.0, "AUCTION")
    fl = P(t, W_(6, "minimum") - 0.5, W_(6, "minimum") + 0.1, eio)     # card flips from player to wheat
    flip = math.cos(fl * math.pi)
    up = P(t, t3 - 0.3, t3 + 0.5, eback)
    cy = mix(-300, 430, clamp(up))
    if flip >= 0:
        lot_card(ctx, 960, cy, 300, 1.0, "player", "PLAYER", "BASE PRICE", flip=flip, glow_a=P(t, W_(4, "base") - 0.3, W_(4, "base") + 0.3) * (1 - P(t, t5 - 0.3, t5)))
    else:
        lot_card(ctx, 960, cy, 300, 1.0, "wheat", "WHEAT", "₹2,610 / QUINTAL", sub="MINIMUM SUPPORT PRICE", flip=-flip, glow_a=0.6)
    fa = P(t, W_(4, "cannot") - 0.3, W_(4, "cannot") + 0.2) * (1 - P(t, t5 - 0.3, t5))
    if fa > 0:
        ctx.set_source_rgba(*CORAL[:3], 0.7 * fa); ctx.set_line_width(4); ctx.set_dash([16, 10]); ctx.move_to(420, 760); ctx.line_to(1500, 760); ctx.stroke(); ctx.set_dash([])
        label(ctx, "BIDS START HERE, NEVER BELOW", 960, 800, fa, 26, CORAL, 3)
    # four team tables, paddles go up during line 4 then stay down in line 5
    for k in range(4):
        x = 300 + k * 440 if k < 2 else 300 + (k + 1) * 330
        x = (240, 560, 1360, 1680)[k]
        team_table(ctx, x, 1060, 240, TEAMS[k], P(t, t3 + 0.2 + k * 0.1, t3 + 0.6 + k * 0.1), label=f"TEAM {'ABCD'[k]}", t=t, bob=1)
        bid = win(t, W_(4, "every") + k * 0.25, t5 - 0.2, 0.25, 0.3)
        if bid > 0: paddle(ctx, x + 60, 960 - 140 * eback(clamp(bid)), 200, bid, rot=0.1 * (k - 1.5), label=str(k + 3), lsize=50)
    na = P(t, W_(5, "no") - 0.3, W_(5, "no") + 0.2) * (1 - P(t, W_(5, "one") - 0.3, W_(5, "one")))
    if na > 0: chip(ctx, "NO TEAM BIDS", 960, 660, na, size=30, col=CORAL, tcol=WHITE)
    ga = P(t, W_(5, "buyer") - 0.5, W_(5, "buyer") + 0.2, eback)
    if ga > 0:
        team_table(ctx, 1480, 820, 260, GOVT, clamp(ga), label="BUYER")
        paddle(ctx, 1560, mix(800, 640, clamp(ga)), 300, clamp(ga), rot=0.12, label="GOVT", col=GOVT, tcol=WHITE, lsize=44)
        label(ctx, "ALWAYS READY TO PAY THE BASE PRICE", 1440, 300, P(t, W_(5, "ready") - 0.3, W_(5, "ready")), 24, AMBER2, 3)
    ctx.restore()
    example_tag(ctx, P(t, t3, t3 + 0.4) * (1 - P(t, LE(6) + 0.2, LE(6) + 0.6)))
ev(L(3) - 0.2, "murmur", 0.35); ev(L(3) + 0.1, "flip", 0.4); ev(W_(4, "base") - 0.2, "chime", 0.4); ev(W_(4, "cannot") - 0.2, "knock", 0.4)
for _k in range(4): ev(W_(4, "every") + _k * 0.25, "paddle", 0.3)
ev(W_(5, "no") - 0.2, "gasp", 0.25); ev(W_(5, "buyer") - 0.3, "paddle", 0.5); ev(W_(5, "ready") - 0.1, "gavel", 0.55)
ev(W_(6, "minimum") - 0.5, "flip", 0.5); ev(W_(6, "paddle") - 0.2, "paddle", 0.45); ev(W_(6, "paddle") + 0.1, "gavel", 0.4)

# =========================================================== C  three questions (7-8)
def scene_q(ctx, t):
    t7 = L(7)
    ctx.save(); cam(ctx, t, [(t7 - 0.3, 1.04, 960, 540), (L(9), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 250, t, t7 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW IS THE PRICE SET?", "set"), ("WHO ACTUALLY GETS IT?", "gets"), ("WHAT DOES IT COST THE COUNTRY?", "cost"))):
        q = P(t, W_(8, w_) - 0.3, W_(8, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            cost_tower(ctx, x - 40, y + 100, 110, [("", 50, hexc("7BB662")), ("", 50, BLUE), ("", 50, AMBER), ("", 60, CORAL)], 1.0)
            paddle(ctx, x + 90, y + 110, 190, 1.0, rot=0.15, label="₹", lsize=50)
        elif k == 1:
            figure(ctx, x - 60, y + 100, 60, AMBER2, 1.0)
            jute_sack(ctx, x + 60, y + 100, 110, 1.0)
        else:
            ration_shop(ctx, x, y + 100, 240, 1.0)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("set", "gets", "cost"): ev(W_(8, _w) - 0.3, "pop", 0.5)

# =========================================================== D  how the price is set (9-18)
def scene_set(ctx, t):
    t9, t10, t11, t12, t13, t14 = L(9), L(10), L(11), L(12), L(13), L(14)
    ctx.save(); cam(ctx, t, [(t9 - 0.4, 1.0, 960, 540), (t10, 1.0, 960, 540), (t11, 1.0, 960, 560), (W_(11, "cotton") + 0.6, 1.04, 960, 560), (t12, 1.0, 960, 540), (LE(14), 1.03, 960, 540)], wob=0.4)
    q_heading(ctx, t, t9, t10 + 0.1, 1, "How the price is set")
    ga = P(t, t10 - 0.2, t10 + 0.3) * (1 - P(t, t12 - 0.4, t12))
    if ga > 0:
        group(ctx)
        label(ctx, "ANNOUNCED BEFORE SOWING", 960, 200, P(t, W_(10, "before") - 0.3, W_(10, "before")), 26, AMBER2, 4)
        lit_names = {"PADDY": "paddy", "WHEAT": "wheat", "TUR": "tur", "MOONG": "moong", "MUSTARD": "mustard", "GROUNDNUT": "groundnut", "COTTON": "cotton"}
        for k, (nm, kind) in enumerate(CROPS22):
            r_, c_ = divmod(k, 8) if k < 16 else (2, k - 16 + 1)
            x = 960 - 3.5 * 170 + c_ * 170; y = 340 + r_ * 180
            pop = P(t, W_(10, "twenty") - 0.3 + k * 0.05, W_(10, "twenty") + 0.1 + k * 0.05, eback)
            lit = P(t, W_(11, lit_names[nm]) - 0.3, W_(11, lit_names[nm])) if nm in lit_names else 0.0
            if pop <= 0: continue
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(pop, 0, 1.1) * (1 + 0.08 * lit)); ctx.translate(-x, -y)
            crop_tile(ctx, x, y, 150, nm, kind, 1.0, lit=lit); ctx.restore()
        odo(ctx, "22", 1660, 900, 90, AMBER2, P(t, W_(10, "twenty") - 0.4, W_(10, "twenty") + 0.4))
        label(ctx, "CROPS", 1660, 960, P(t, W_(10, "crops") - 0.3, W_(10, "crops")), 26, WHITE, 3)
        ungroup(ctx, ga)
    ca = P(t, t12 - 0.3, t12 + 0.3)
    if ca > 0:
        group(ctx)
        doc_card(ctx, 140, 230, P(t, t12 - 0.3, t12 + 0.4, eo3), ["COMMISSION FOR", "AGRICULTURAL", "COSTS AND PRICES"], "Expert body that studies farm costs", 6, 1.0)
        parts = [("SEED", 80, hexc("7BB662")), ("FERTILISER", 80, BLUE), ("WATER", 70, TEAL), ("HIRED HANDS", 90, AMBER), ("FAMILY'S OWN WORK", 120, CORAL)]
        sw = ("seed", "fertiliser", "water", "hired", "family")
        n_on = sum(1 for w_ in sw if t > W_(13, w_) - 0.3)
        p = 0 if t < t13 - 0.3 else (n_on - 1 + P(t, W_(13, sw[max(0, n_on - 1)]) - 0.3, W_(13, sw[max(0, n_on - 1)]) + 0.3)) / 5 if n_on else 0
        top = cost_tower(ctx, 1080, 840, 240, parts, p, 1.0)
        label(ctx, "COST OF GROWING", 1080, 895, P(t, t13 - 0.3, t13), 28, WHITE, 3)
        tied = P(t, t14 - 0.3, t14 + 0.3)
        if tied > 0:
            arrow(ctx, 1425, 358, 1225, top + 20, tied, AMBER2, lw=5, head=16, curve=0.3, dash=True)
            chip(ctx, "PRICE IS TIED TO COST", 1620, 360, tied, size=30)
            paddle(ctx, 1560, 790, 300, tied, rot=0.08, label="MSP", lsize=56)
        ungroup(ctx, ca)
    ctx.restore()
    src_tag(ctx, SRC_P25, P(t, t10, t10 + 0.4) * (1 - P(t, t12 - 0.4, t12)))
ev(L(9) - 0.3, "riser", 0.35); ev(L(10) - 0.1, "whoosh", 0.3)
for _k in range(0, 22, 3): ev(W_(10, "twenty") - 0.3 + _k * 0.05, "pop", 0.25)
ev(W_(10, "twenty") - 0.3, "tick", 0.4)
for _w in ("paddy", "wheat", "tur", "moong", "mustard", "groundnut", "cotton"): ev(W_(11, _w) - 0.25, "ping", 0.25)
ev(L(12) - 0.2, "paper", 0.45)
for _w in ("seed", "fertiliser", "water", "hired", "family"): ev(W_(13, _w) - 0.2, "box", 0.35)
ev(L(14) - 0.1, "draw", 0.3); ev(L(14) + 0.3, "paddle", 0.4)

def scene_rule(ctx, t):
    t15, t16, t17, t18 = L(15), L(16), L(17), L(18)
    ctx.save(); cam(ctx, t, [(t15 - 0.4, 1.0, 960, 540), (t16, 1.0, 960, 540), (W_(17, "double") + 0.3, 1.06, 900, 560), (t18 - 0.2, 1.0, 960, 540), (LE(18) + 0.4, 1.03, 960, 540)], wob=0.4)
    headline(ctx, "The rule: at least one and a half times the cost", 262, t, t15 - 0.1, 52, WHITE, hi={4, 5, 6}, x=900)
    chip(ctx, "SINCE 2018-19", 420, 330, P(t, W_(15, "eighteen") - 0.3, W_(15, "eighteen")), size=28)
    base = 880; top = 400
    sc = (base - top) / 2700.0
    ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(280, base, 1300, 3); ctx.fill()
    # wheat: cost bar, 1.5x line, msp bar
    wa = P(t, t16 - 0.3, t16 + 0.3) * (1 - P(t, t18 - 0.3, t18))
    pa = P(t, t18 - 0.3, t18 + 0.3)
    cost = mix(1264, 1240, pa); msp = mix(2610, 2441, pa); crop = "WHEAT 2027-28" if pa < 0.5 else "COMMON PADDY 2026-27"
    c_h = cost * sc * P(t, W_(16, "one") - 0.4, W_(16, "one") + 0.5, eio) if pa < 0.01 else cost * sc
    money_bar(ctx, 560, base, 240, c_h, SLATE, max(wa, pa))
    label(ctx, "COST", 560, base + 50, max(wa, pa), 28, WHITE, 3)
    if pa < 0.5:
        odo(ctx, "₹1,264", 560, base - c_h - 30, 60, WHITE, P(t, W_(16, "one") - 0.4, W_(16, "one") + 0.4), wa)
    rl = P(t, W_(15, "half") - 0.3, W_(15, "half") + 0.5)
    if rl > 0:
        y15 = base - 1.5 * cost * sc
        ctx.set_source_rgba(*AMBER2[:3], 0.8 * rl); ctx.set_line_width(4); ctx.set_dash([18, 10]); ctx.move_to(380, y15); ctx.line_to(380 + 1100 * rl, y15); ctx.stroke(); ctx.set_dash([])
        label(ctx, "1.5 × COST", 1520, y15 + 10, rl, 26, AMBER2, 3, align="left")
    m_h = msp * sc * (P(t, W_(17, "minimum") - 0.4, W_(17, "minimum") + 0.6, eio) if pa < 0.01 else 1.0)
    money_bar(ctx, 1000, base, 240, m_h, AMBER, max(P(t, W_(17, "minimum") - 0.4, W_(17, "minimum")) * (1 - pa), pa))
    label(ctx, "MSP", 1000, base + 50, max(P(t, W_(17, "minimum") - 0.4, W_(17, "minimum")), pa), 28, AMBER2, 3)
    if pa < 0.5:
        odo(ctx, "₹2,610", 1000, base - m_h - 30, 60, AMBER2, P(t, W_(17, "two") - 0.4, W_(17, "two") + 0.4), wa)
        da = P(t, W_(17, "double") - 0.3, W_(17, "double") + 0.3) * wa
        if da > 0:
            ctx.set_source_rgba(*AMBER2[:3], 0.25 * da); rrect(ctx, 880, base - 2 * c_h, 240, c_h, 12); ctx.fill()
            ctx.set_source_rgba(*AMBER2[:3], 0.9 * da); ctx.set_line_width(3); ctx.move_to(870, base - c_h); ctx.line_to(1130, base - c_h); ctx.stroke()
            label(ctx, "MORE THAN DOUBLE", 1140, base - c_h - 15, da, 26, WHITE, 3, align="left")
        ma = P(t, W_(17, "margin") - 0.3, W_(17, "margin") + 0.3) * wa
        if ma > 0:
            panel(ctx, 1470, 640, 380, 230, ma, r=18, accent=GOOD)
            odo(ctx, "106", 1660, 770, 110, GOOD, P(t, W_(17, "hundred", 1) - 0.4, W_(17, "hundred", 1) + 0.4), ma)
            label(ctx, "MARGIN ON EVERY ₹100 OF COST", 1660, 830, ma, 18, WHITE, 2)
    else:
        odo(ctx, "₹2,441", 1000, base - m_h - 30, 60, AMBER2, P(t, W_(18, "two") - 0.4, W_(18, "two") + 0.4), pa)
        label(ctx, "ABOUT 1.5 × COST", 1360, base - m_h + 40, P(t, W_(18, "half") - 0.3, W_(18, "half")), 28, GOOD, 3, align="left")
    chip(ctx, crop, 1650, 400, max(wa, pa), size=26, col=GOOD if pa > 0.5 else AMBER, tcol=GOOD if pa > 0.5 else None)
    ctx.restore()
    src_tag(ctx, SRC_RABI if t < t18 - 0.3 else SRC_KHA, P(t, t16 - 0.3, t16))
ev(L(15) - 0.3, "whoosh", 0.35); ev(W_(15, "half") - 0.2, "draw", 0.35)
ev(W_(16, "one") - 0.4, "rise", 0.35); ev(W_(16, "one") - 0.3, "tick", 0.4)
ev(W_(17, "minimum") - 0.4, "rise", 0.4); ev(W_(17, "two") - 0.3, "tick", 0.4); ev(W_(17, "double") - 0.2, "chime", 0.4); ev(W_(17, "hundred", 1) - 0.3, "tick", 0.35)
ev(L(18) - 0.3, "whoosh", 0.35); ev(W_(18, "two") - 0.3, "tick", 0.4)

# =========================================================== E  who gets it (19-28)
def scene_buy(ctx, t):
    t19, t20, t21, t22, t23, t24 = L(19), L(20), L(21), L(22), L(23), L(24)
    ctx.save(); cam(ctx, t, [(t19 - 0.4, 1.0, 960, 540), (t20, 1.0, 960, 540), (t21, 1.0, 960, 560), (t22 - 0.2, 1.04, 900, 560), (t23 - 0.2, 1.0, 960, 540), (LE(24), 1.04, 960, 540)], wob=0.4)
    q_heading(ctx, t, t19, t20 + 0.1, 2, "Who actually gets it")
    pa_ = P(t, t20 - 0.2, t20 + 0.3) * (1 - P(t, t21 - 0.4, t21))
    if pa_ > 0:
        group(ctx)
        price_tag(ctx, 760, 520, 440, 170, "₹2,610", 1.0, AMBER, size=70)
        label(ctx, "A PRICE ON PAPER", 760, 700, 1.0, 30, WHITE, 3)
        hb = P(t, W_(20, "buys") - 0.4, W_(20, "buys") + 0.2, eback)
        paddle(ctx, 1240, mix(900, 760, clamp(hb)), 320, clamp(hb), rot=0.1, label="BUYER", lsize=44)
        label(ctx, "HELPS ONLY IF SOMEONE BUYS", 1240, 860, hb, 26, AMBER2, 3)
        ungroup(ctx, pa_)
    fa = P(t, t21 - 0.3, t21 + 0.3) * (1 - P(t, t23 - 0.4, t23))
    if fa > 0:
        group(ctx)
        ground(ctx, 820, 1.0)
        godown(ctx, 640, 820, 560, 1.0, label="FCI", fill=P(t, t21, LE(21)), door=1.0)
        label(ctx, "FOOD CORPORATION OF INDIA", 640, 880, P(t, W_(21, "food") - 0.3, W_(21, "food")), 26, WHITE, 3)
        for k in range(3):
            u = ((t - t21) * 0.35 + k / 3) % 1
            if t > t21: truck11(ctx, mix(1500, 960, u), 815, 90, clamp((1 - u) * 5) * clamp(u * 8), col=(hexc("E0A33A"), hexc("C94F4F"), hexc("5CA0D9"))[k], flip=True)
        chip(ctx, "WHEAT", 1180, 330, P(t, W_(21, "wheat") - 0.3, W_(21, "wheat")), size=28)
        chip(ctx, "PADDY", 1360, 330, P(t, W_(21, "paddy") - 0.3, W_(21, "paddy")), size=28)
        oa = P(t, t22 - 0.3, t22 + 0.3)
        if oa > 0:
            for k, (nm, kind) in enumerate((("TUR", "pulse"), ("MUSTARD", "seed"), ("COTTON", "cotton"))):
                crop_tile(ctx, 1240 + k * 170, 560, 140, nm, kind, oa)
            label(ctx, "OTHER AGENCIES", 1410, 680, oa, 24, WHITE, 3)
            label(ctx, "WHEN MARKET PRICES FALL BELOW MSP", 1410, 720, P(t, W_(22, "fall") - 0.3, W_(22, "fall")), 20, CORAL, 2)
        ungroup(ctx, fa)
    na = P(t, t23 - 0.3, t23 + 0.3)
    if na > 0:
        group(ctx)
        chip(ctx, "2024-25", 520, 220, 1.0, size=26)
        for k in range(40):
            r_, c_ = divmod(k, 10)
            q = P(t, t23 + k * 0.03, t23 + 0.3 + k * 0.03, eback)
            figure(ctx, 290 + c_ * 52, 400 + r_ * 110, 24, AMBER2 if k % 7 else WHITE, clamp(q), female=k % 3 == 1)
        odo(ctx, "1.84 crore", 520, 840, 80, AMBER2, P(t, W_(23, "one") - 0.4, W_(23, "one") + 0.5))
        label(ctx, "FARMERS SOLD AT MSP", 520, 895, P(t, W_(23, "farmers") - 0.3, W_(23, "farmers")), 26, WHITE, 3)
        wa = P(t, t24 - 0.3, t24 + 0.3)
        if wa > 0:
            chip(ctx, "WHEAT, 2024-25 SEASON", 1380, 220, wa, size=26)
            for r_ in range(4):
                for k in range(5 - r_):
                    q = P(t, t24 + (r_ * 5 + k) * 0.06, t24 + 0.3 + (r_ * 5 + k) * 0.06, eo3)
                    jute_sack(ctx, 1200 + k * 90 + r_ * 45, 780 - r_ * 110 - (1 - q) * 200, 110, clamp(q * 2))
            odo(ctx, "266 lakh tonnes", 1380, 830, 64, AMBER2, P(t, W_(24, "two") - 0.4, W_(24, "two") + 0.5))
            label(ctx, "FROM MORE THAN 22 LAKH FARMERS", 1380, 890, P(t, W_(24, "farmers") - 0.3, W_(24, "farmers")), 24, WHITE, 3)
        ungroup(ctx, na)
    ctx.restore()
    src_tag(ctx, SRC_P25, P(t, t23 - 0.3, t23))
ev(L(19) - 0.3, "riser", 0.35); ev(L(20) - 0.1, "paper", 0.4); ev(W_(20, "buys") - 0.3, "paddle", 0.45)
ev(L(21) - 0.2, "truck", 0.4); ev(W_(21, "wheat") - 0.2, "pop", 0.3); ev(W_(21, "paddy") - 0.2, "pop", 0.3)
ev(L(22) - 0.1, "pop", 0.3); ev(W_(22, "fall") - 0.2, "fall", 0.3)
ev(L(23) - 0.1, "whoosh", 0.3); ev(W_(23, "one") - 0.3, "tick", 0.4); ev(L(23) + 0.3, "steps", 0.3)
ev(L(24) - 0.1, "sackdrop", 0.4); ev(L(24) + 0.6, "sackdrop", 0.35); ev(W_(24, "two") - 0.3, "tick", 0.4)

def scene_near(ctx, t):
    t25, t26, t27, t28 = L(25), L(26), L(27), L(28)
    ctx.save(); cam(ctx, t, [(t25 - 0.4, 1.0, 960, 540), (t26, 1.0, 960, 540), (W_(26, "few") + 0.2, 1.06, 1060, 560), (t27, 1.06, 1060, 560), (t28 - 0.2, 1.0, 960, 540), (LE(28) + 0.4, 1.03, 960, 540)], wob=0.4)
    farm_bg(ctx)
    headline(ctx, "But the paddle is not raised everywhere", 190, t, t25 - 0.1, 54, WHITE, hi={3}, a=1 - P(t, t26 + 0.4, t26 + 0.8))
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.rectangle(958, 260, 4, 760); ctx.fill()
    ground(ctx, 820, 1.0, hexc("1A2A22"))
    for side, (cx, lab) in enumerate(((480, "VILLAGE A"), (1440, "VILLAGE B"))):
        label(ctx, lab, cx, 320, P(t, t26 - 0.3, t26), 28, MUTED, 4)
    # village A: centre close by
    ca = P(t, W_(26, "many") - 0.4, W_(26, "many") + 0.2, eback)
    buying_centre(ctx, 640, 820, 300, clamp(ca), label="CENTRE", t=t)
    paddle(ctx, 780, mix(840, 600, clamp(ca)), 220, clamp(ca), rot=0.1, label="MSP", lsize=40)
    fa_x = mix(240, 470, P(t, W_(26, "many"), W_(26, "many") + 1.2, eio))
    figure(ctx, fa_x, 820, 56, AMBER2, P(t, t26 - 0.3, t26)); jute_sack(ctx, fa_x + 66, 820, 96, P(t, t26 - 0.3, t26))
    label(ctx, "1 KM", 400, 880, P(t, W_(26, "many") - 0.2, W_(26, "many") + 0.2), 24, GOOD, 3)
    # village B: centre far away, trader instead
    fb = P(t, W_(26, "far") - 0.4, W_(26, "far") + 0.2, eback)
    if fb > 0:
        buying_centre(ctx, 1740, 640, 150, clamp(fb), label=None, t=t)
        ctx.set_source_rgba(*MUTED[:3], 0.6 * fb); ctx.set_line_width(3); ctx.set_dash([10, 10]); ctx.move_to(1180, 800); ctx.curve_to(1400, 720, 1560, 700, 1700, 650); ctx.stroke(); ctx.set_dash([])
        label(ctx, "40 KM", 1560, 690, fb, 24, CORAL, 3)
    figure(ctx, 1140, 820, 56, AMBER2, P(t, t26 - 0.3, t26)); jute_sack(ctx, 1206, 820, 96, P(t, t26 - 0.3, t26))
    tr = P(t, W_(27, "private") - 0.6, W_(27, "private") + 0.3, eo3)
    if tr > 0:
        hand_cart(ctx, mix(1900, 1430, tr), 820, 240, 1.0, flip=True)
        figure(ctx, mix(2060, 1590, tr), 820, 56, hexc("C9A86A"), 1.0)
        label(ctx, "PRIVATE TRADER", 1500, 560, P(t, W_(27, "private") - 0.2, W_(27, "private") + 0.2), 24, WHITE, 3)
        bt = P(t, W_(27, "below") - 0.3, W_(27, "below") + 0.2, eback)
        if bt > 0: price_tag(ctx, 1500, 470, 300, 100, "BELOW MSP", clamp(bt), CORAL, tcol=WHITE, rot=-0.06, size=32, money=False)
    pr = P(t, t28 - 0.3, t28 + 0.3)
    if pr > 0:
        dim(ctx, 0.5 * pr); bubble(ctx, 260, 140, 1400, 120, pr)
        headline(ctx, "A promise that depends on a buyer close by", 215, t, t28 - 0.1, 48, WHITE, hi={6, 7}, a=pr)
    ctx.restore()
    example_tag(ctx, P(t, t26, t26 + 0.4) * (1 - P(t, LE(28) + 0.1, LE(28) + 0.5)))
ev(L(25) - 0.3, "whoosh", 0.35); ev(W_(26, "many") - 0.3, "paddle", 0.45); ev(W_(26, "many") + 0.1, "steps", 0.3); ev(W_(26, "far") - 0.3, "draw", 0.35)
ev(W_(27, "private") - 0.6, "cartcreak", 0.4); ev(W_(27, "below") - 0.2, "error", 0.3); ev(L(28) - 0.2, "swish", 0.35)

# =========================================================== F  what it costs (29-40)
def scene_cost(ctx, t):
    t29, t30, t31, t32, t33, t34 = L(29), L(30), L(31), L(32), L(33), L(34)
    ctx.save(); cam(ctx, t, [(t29 - 0.4, 1.0, 960, 540), (t30, 1.0, 960, 540), (t31 - 0.2, 1.0, 960, 540), (LE(32), 1.04, 960, 560), (t33, 1.0, 960, 540), (LE(34) + 0.4, 1.03, 960, 540)], wob=0.4)
    q_heading(ctx, t, t29, t30 + 0.1, 3, "What it costs the country")
    ra = P(t, t30 - 0.2, t30 + 0.3) * (1 - P(t, t31 - 0.4, t31))
    if ra > 0:
        group(ctx)
        ground(ctx, 840, 1.0)
        godown(ctx, 480, 840, 440, 1.0, label="GOVERNMENT GRAIN", fill=0.9)
        ration_shop(ctx, 1380, 840, 460, 1.0, t=t)
        arrow(ctx, 760, 700, 1120, 700, P(t, t30, t30 + 0.8), AMBER2, lw=8, head=22, curve=-0.15)
        for k in range(6): figure(ctx, 1190 + k * 70, 940, 26, WHITE, P(t, W_(30, "millions") - 0.3 + k * 0.05, W_(30, "millions") + k * 0.05), female=k % 2 == 0)
        label(ctx, "RATION SHOPS", 1380, 300, P(t, W_(30, "ration") - 0.3, W_(30, "ration")), 28, AMBER2, 4)
        ungroup(ctx, ra)
    pa = P(t, t31 - 0.3, t31 + 0.3) * (1 - P(t, t33 - 0.4, t33))
    if pa > 0:
        group(ctx)
        chip(ctx, "PAID TO FARMERS AT MSP, 2014-15 TO 2025-26", 960, 230, 1.0, size=26)
        base = 860; sc = 520 / 16.5
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(480, base, 960, 3); ctx.fill()
        h1 = 16.08 * sc * P(t, W_(31, "paddy") - 0.3, W_(31, "sixteen") + 0.4, eio)
        money_bar(ctx, 760, base, 260, h1, AMBER, 1.0)
        paddy_stalk(ctx, 590, base, 170, 1.0, sway=math.sin(t))
        label(ctx, "PADDY", 760, base + 50, 1.0, 28, WHITE, 3)
        odo(ctx, "₹16 lakh crore", 760, base - h1 - 30, 50, AMBER2, P(t, W_(31, "sixteen") - 0.4, W_(31, "sixteen") + 0.4))
        h2 = 7.31 * sc * P(t, W_(32, "wheat") - 0.3, W_(32, "seven") + 0.4, eio)
        money_bar(ctx, 1160, base, 260, h2, hexc("E3B45A"), P(t, t32 - 0.3, t32))
        label(ctx, "WHEAT", 1160, base + 50, P(t, t32 - 0.3, t32), 28, WHITE, 3)
        wheat_ear(ctx, 1330, base, 170, P(t, t32 - 0.3, t32), sway=math.sin(t))
        odo(ctx, "₹7 lakh crore", 1160, base - h2 - 30, 50, AMBER2, P(t, W_(32, "seven") - 0.4, W_(32, "seven") + 0.4))
        ungroup(ctx, pa)
    sa = P(t, t33 - 0.3, t33 + 0.3)
    if sa > 0:
        group(ctx)
        ground(ctx, 820, 1.0)
        ka = P(t, t34 - 0.3, t34 + 0.3)
        group(ctx)
        steps = (("BUY", 360, "buying"), ("STORE", 760, "storing"), ("MOVE", 1160, "moving"))
        for k, (lab, x, w_) in enumerate(steps):
            q = P(t, W_(33, w_) - 0.3, W_(33, w_) + 0.2, eback)
            if q <= 0: continue
            if k == 0: paddle(ctx, x, 820, 260, clamp(q), rot=0.05, label="MSP", lsize=40)
            elif k == 1: godown(ctx, x, 820, 300, clamp(q), label=None, fill=0.9)
            else: truck11(ctx, x, 815, 80, clamp(q), col=hexc("E0A33A"))
            label(ctx, lab, x, 880, clamp(q), 28, WHITE, 3)
        bq = P(t, W_(33, "subsidy") - 0.4, W_(33, "subsidy") + 0.2, eback)
        if bq > 0:
            panel(ctx, 1380, 420, 420, 340, clamp(bq), r=20, accent=AMBER)
            label(ctx, "UNION BUDGET", 1590, 490, clamp(bq), 24, MUTED, 4)
            label(ctx, "FOOD SUBSIDY", 1590, 560, clamp(bq), 36, AMBER2, 2)
            for k in range(3):
                ctx.set_source_rgba(*AMBER[:3], clamp(bq) * 0.9); ctx.arc(1520 + k * 70, 660, 26, 0, 6.283); ctx.fill()
                font(ctx, 26, "Black"); rtext(ctx, "₹", 1520 + k * 70, 670, A_(INK, clamp(bq)), align="center")
        ungroup(ctx, 1 - 0.85 * ka)
        if ka > 0:
            godown(ctx, 960, 760, 500, ka, label="A STORE OF GRAIN", fill=1.0)
            label(ctx, "FOR RATION SHOPS", 760, 860, P(t, W_(34, "ration") - 0.3, W_(34, "ration")), 26, WHITE, 3)
            label(ctx, "FOR POOR HARVEST YEARS", 1160, 860, P(t, W_(34, "poor") - 0.3, W_(34, "poor")), 26, WHITE, 3)
        ungroup(ctx, sa)
    ctx.restore()
    src_tag(ctx, SRC_KHA, pa)
ev(L(29) - 0.3, "riser", 0.35); ev(L(30) - 0.1, "whoosh", 0.3); ev(L(30) + 0.3, "pour", 0.35); ev(W_(30, "millions") - 0.3, "steps", 0.3)
ev(L(31) - 0.2, "whoosh", 0.3); ev(W_(31, "paddy") - 0.3, "rise", 0.4); ev(W_(31, "sixteen") - 0.3, "tick", 0.45)
ev(W_(32, "wheat") - 0.3, "rise", 0.35); ev(W_(32, "seven") - 0.3, "tick", 0.4)
ev(L(33) - 0.2, "whoosh", 0.3)
for _w in ("buying", "storing", "moving"): ev(W_(33, _w) - 0.25, "pop", 0.35)
ev(W_(33, "moving") - 0.1, "truck", 0.3); ev(W_(33, "subsidy") - 0.3, "coins", 0.4); ev(L(34) - 0.2, "sackdrop", 0.4)

def scene_side(ctx, t):
    t35, t36, t37, t38, t39, t40 = L(35), L(36), L(37), L(38), L(39), L(40)
    ctx.save(); cam(ctx, t, [(t35 - 0.4, 1.0, 960, 540), (t36, 1.0, 960, 540), (W_(36, "water") + 0.3, 1.08, 960, 600), (t37 - 0.2, 1.0, 960, 540), (t38, 1.0, 960, 540), (LE(40) + 0.4, 1.03, 960, 540)], wob=0.4)
    headline(ctx, "A side effect", 200, t, t35 - 0.1, 60, WHITE, hi={1, 2}, a=1 - P(t, t38 - 0.4, t38))
    fa = P(t, t35, t35 + 0.4) * (1 - P(t, t38 - 0.4, t38))
    if fa > 0:
        group(ctx)
        ground(ctx, 860, 1.0, hexc("1A2A22"))
        grow = P(t, W_(36, "grow") - 0.4, W_(36, "grow") + 1.0)
        n = int(6 + 14 * grow)
        for k in range(n):
            x = 200 + k * 46
            if k % 2: wheat_ear(ctx, x, 860, 120, 1.0, sway=math.sin(t * 1.5 + k))
            else: paddy_stalk(ctx, x, 860, 110, 1.0, sway=math.sin(t * 1.5 + k))
        label(ctx, "WHEAT AND RICE: A SURE BUYER", 640, 940, P(t, t36 - 0.3, t36), 26, AMBER2, 3)
        wa = P(t, W_(36, "water") - 0.4, W_(36, "water") + 0.3)
        if wa > 0:
            lvl = mix(1.0, 0.25, P(t, W_(36, "water") - 0.2, LE(36) + 0.6))
            panel(ctx, 1320, 330, 340, 470, wa, r=20)
            ctx.set_source_rgba(*hexc("5AA9E6")[:3], 0.85 * wa); rrect(ctx, 1360, 380 + 380 * (1 - lvl), 260, 380 * lvl, 12); ctx.fill()
            water_drop(ctx, 1490, 300, 60, wa)
            label(ctx, "GROUND WATER", 1490, 850, wa, 24, WHITE, 3)
        ia = P(t, t37 - 0.3, t37 + 0.3)
        if ia > 0:
            dim(ctx, 0.6 * ia)
            waves(ctx, 760, t, ia)
            tanker(ctx, mix(1800, 700, P(t, t37 - 0.3, LE(37) + 0.5, eio)), 760, 0.8, ia, label="IMPORTS", t=t)
            chip(ctx, "PULSES", 760, 420, P(t, W_(37, "pulses") - 0.3, W_(37, "pulses")), size=32, col=CORAL, tcol=WHITE)
            chip(ctx, "COOKING OIL", 1160, 420, P(t, W_(37, "oil") - 0.3, W_(37, "oil")), size=32, col=CORAL, tcol=WHITE)
            label(ctx, "INDIA STILL IMPORTS", 960, 320, ia, 30, WHITE, 4)
        ungroup(ctx, fa)
    ra = P(t, t38 - 0.3, t38 + 0.3)
    if ra > 0:
        group(ctx)
        da = P(t, t40 - 0.3, t40 + 0.3)
        group(ctx)
        chip(ctx, "INCREASE IN MSP FOR 2027-28, ₹ PER QUINTAL", 960, 230, 1.0, size=26)
        base = 850; sc = 480 / 450
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(460, base, 1000, 3); ctx.fill()
        h1 = 413 * sc * P(t, W_(39, "mustard") - 0.3, W_(39, "four") + 0.5, eio)
        money_bar(ctx, 760, base, 260, h1, hexc("C9A227"), 1.0)
        mustard(ctx, 560, base, 170, P(t, W_(39, "mustard") - 0.3, W_(39, "mustard")), t)
        label(ctx, "MUSTARD", 760, base + 50, 1.0, 28, WHITE, 3)
        odo(ctx, "+₹413", 760, base - h1 - 30, 64, AMBER2, P(t, W_(39, "four") - 0.4, W_(39, "four") + 0.4))
        h2 = 25 * sc * P(t, W_(39, "wheat") - 0.3, W_(39, "wheat") + 0.5, eio)
        money_bar(ctx, 1160, base, 260, max(h2, 2), WHEAT, P(t, W_(39, "wheat") - 0.3, W_(39, "wheat")))
        label(ctx, "WHEAT", 1160, base + 50, P(t, W_(39, "wheat") - 0.3, W_(39, "wheat")), 28, WHITE, 3)
        wheat_ear(ctx, 1360, base, 170, P(t, W_(39, "wheat") - 0.3, W_(39, "wheat")), sway=math.sin(t))
        odo(ctx, "+₹25", 1160, base - h2 - 30, 64, AMBER2, P(t, W_(39, "twenty", 3) - 0.4, W_(39, "twenty", 3) + 0.4))
        label(ctx, "SOME PULSES AND OILSEEDS ROSE FASTER", 960, 330, P(t, W_(38, "faster") - 0.3, W_(38, "faster")) * (1 - P(t, t39 - 0.3, t39)), 28, GOOD, 3)
        ungroup(ctx, 1 - 0.85 * da)
        if da > 0:
            label(ctx, "STILL DEBATED: THE RIGHT BALANCE", 960, 300, da, 30, AMBER2, 4)
            pts = ((960, 430, "SURE INCOME FOR FARMERS", "sure"), (620, 760, "COST TO THE BUDGET", "cost"), (1300, 760, "CROPS THE COUNTRY NEEDS", "crops"))
            for k in range(3):
                x0, y0 = pts[k][:2]; x1, y1 = pts[(k + 1) % 3][:2]
                arrow(ctx, x0, y0, x1, y1, P(t, W_(40, pts[k][3]) - 0.2, W_(40, pts[k][3]) + 0.5) * da, MUTED, lw=3, head=0.01, curve=0.0, dash=True)
            for x, y, lab, w_ in pts:
                q = P(t, W_(40, w_) - 0.3, W_(40, w_) + 0.2, eback) * da
                if q > 0: chip(ctx, lab, x, y, clamp(q), size=28, fill=0.9, tcol=INK)
        ungroup(ctx, ra)
    ctx.restore()
    src_tag(ctx, SRC_RABI, ra * (1 - P(t, t40 - 0.3, t40)))
ev(L(35) - 0.3, "whoosh", 0.35); ev(W_(36, "grow") - 0.3, "leaf", 0.35); ev(W_(36, "water") - 0.3, "drain", 0.4)
ev(L(37) - 0.2, "shiphorn", 0.35); ev(L(37) + 0.2, "waves", 0.3)
ev(L(38) - 0.2, "whoosh", 0.3); ev(W_(39, "mustard") - 0.3, "rise", 0.4); ev(W_(39, "four") - 0.3, "tick", 0.45); ev(W_(39, "twenty", 3) - 0.3, "tick", 0.35)
ev(L(40) - 0.2, "riser", 0.3)
for _w in ("sure", "cost", "crops"): ev(W_(40, _w) - 0.25, "pop", 0.35)

# =========================================================== G  recap (41-44)
def scene_recap(ctx, t):
    t41, t42 = L(41), L(42)
    ctx.save(); cam(ctx, t, [(t41 - 0.4, 1.04, 960, 560), (t42, 1.0, 960, 540), (LE(44) + 0.6, 1.02, 960, 540)], wob=0.3)
    headline(ctx, "Let us put it together", 200, t, t41 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t42 - 0.3, t42))
    cards = (("A BASE PRICE", "Worked out from what farming costs", 42),
             ("22 CROPS, MOSTLY TWO", "Most of the buying is wheat and paddy", 43),
             ("A BUYER NEARBY", "Near a centre it is a floor; far away, a number on paper", 44))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=AMBER)
        if k == 0:
            lot_card(ctx, x, y - 70, 150, 1.0, "wheat", "WHEAT", "BASE PRICE")
        elif k == 1:
            for j, (nm, kind) in enumerate((("WHEAT", "wheat"), ("PADDY", "paddy"))):
                crop_tile(ctx, x - 80 + j * 160, y - 70, 140, nm, kind, 1.0, lit=1.0)
        else:
            buying_centre(ctx, x - 40, y + 30, 220, 1.0, label=None, t=t)
            paddle(ctx, x + 120, y + 40, 200, 1.0, rot=0.1, label="MSP", lsize=36)
        font(ctx, 30, "Black"); text(ctx, big, x, y + 150, A_(AMBER2, 1), align="center", spacing=1)
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 195, 420, 32, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(41) - 0.3, "riser", 0.35)
for _l in (42, 43, 44): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== H  take-away (45-46)
def scene_take(ctx, t):
    t45, t46 = L(45), L(46)
    ha = P(t, t45 - 0.1, t45 + 0.3) * (1 - P(t, t46 - 0.4, t46))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t45 - 0.5, 1.0, 960, 540), (t46, 1.02, 960, 540)], wob=0.4)
        headline(ctx, "One thing to take with you", 540, t, t45, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t46 - 0.2, t46 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t46 - 0.2, 1.2, 960, 620), (W_(46, "ask"), 1.0, 960, 560), (LE(46) + 1, 1.04, 960, 560)], wob=0.3)
        group(ctx)
        farm_bg(ctx)
        ground(ctx, 820, 1.0, hexc("1A2A22"))
        for k in range(24): wheat_ear(ctx, -20 + k * 85, 900, 130, 0.5, sway=math.sin(t * 1.3 + k))
        pt = P(t, W_(46, "minimum") - 0.4, W_(46, "minimum") + 0.3, eback)
        price_tag(ctx, 1380, 330, 380, 130, "MSP UP", clamp(pt), AMBER, rot=0.06, size=46, money=False)
        if pt > 0: arrow(ctx, 1590, 380, 1590, 260, clamp(pt), GOOD, lw=8, head=22)
        figure(ctx, 630, 820, 80, AMBER2, 1.0)
        jute_sack(ctx, 750, 820, 150, 1.0)
        qa = P(t, W_(46, "buyer") - 0.5, W_(46, "buyer") + 0.2, eback)
        if qa > 0:
            ctx.set_source_rgba(*AMBER2[:3], 0.6 * clamp(qa)); ctx.set_line_width(3); ctx.set_dash([10, 10]); ctx.arc(820, 760, 330 * clamp(qa), 0, 6.283); ctx.stroke(); ctx.set_dash([])
            paddle(ctx, 1050, 830, 260, clamp(qa), rot=0.1, label="?", lsize=80)
            chip(ctx, "IS THERE A BUYER NEARBY?", 820, 380, clamp(qa), size=36, fill=0.9, tcol=INK)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(45) - 0.3, "riser", 0.4); ev(L(46) - 0.1, "whoosh", 0.3); ev(W_(46, "minimum") - 0.3, "pop", 0.4); ev(W_(46, "buyer") - 0.4, "paddle", 0.5); ev(W_(46, "buyer") - 0.1, "chime", 0.4)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: Press Information Bureau (Oct 2025, May 2026, Sep 2026). Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(46) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(46) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_auction, "paddle", 1.0), (L(7) - 0.3, scene_q, "cut", 0.18), (L(9) - 0.6, scene_set, "paddle", 1.0),
    (L(15) - 0.4, scene_rule, "wipe", 0.55), (L(19) - 0.6, scene_buy, "paddle", 1.0), (L(25) - 0.4, scene_near, "whip", 0.4),
    (L(29) - 0.6, scene_cost, "paddle", 1.0), (L(35) - 0.4, scene_side, "zoom", 0.6),
    (L(41) - 0.4, scene_recap, "paddle", 1.0), (L(45) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "Like a cricket auction"), (L(7), "Three questions"), (L(9), "How the price is set"),
            (L(19), "Who actually gets it"), (L(29), "What it costs the country"), (L(41), "Recap"), (L(45), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(46) + 0.5, DUR + 1)]
QSPAN = [(L(9), L(19)), (L(19), L(29)), (L(29), L(41))]
QLAB = ("HOW SET", "WHO GETS", "COST")
TRACK_END = L(41)
TRACK_HIDE = [(L(9) - 0.6, L(10) + 0.2), (L(15) - 0.4, L(16) + 0.2), (L(19) - 0.6, L(20) + 0.1), (L(25) - 0.4, L(26) + 0.6), (L(28) - 0.4, LE(28)), (L(29) - 0.6, L(30) + 0.1), (L(35) - 0.4, L(36) - 0.2)]
LEAKS = [L(3) - 0.6, L(19) - 0.6, L(29) - 0.6, L(41) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(41), L(41) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "two"), W_(16, "one"), W_(17, "two"), W_(18, "two"), W_(23, "one"), W_(24, "two"), W_(31, "sixteen"), W_(32, "seven"), W_(39, "four")]
AUD = dict(drops=[L(2) - 0.4, W_(5, "buyer") - 0.5, W_(17, "double") - 0.5, W_(27, "below") - 0.5, W_(39, "four") - 0.5],
           progB=[(L(19), L(29))], progC=L(41), intro=L(3),
           beat=[(L(10) + 0.4, L(15) - 0.4), (L(21) + 0.4, L(25) - 0.4), (L(30) + 0.4, L(35) - 0.4), (L(42), L(45) - 0.4)],
           bass0=L(3) + 0.4, take=L(45),
           arp=[(L(3) + 0.4, L(7) - 0.4), (L(15), L(19) - 0.4), (LE(46) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(42) + 0.2], outro=LE(46) + 0.9)
