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
from obj28 import *

SRC_B = "Source: Budget at a Glance 2026-27"
SRC_F = "Source: PIB, Union Budget 2026-27, Feb 2026"
SRC_M = "Source: 16th Finance Commission, Explanatory Memorandum, Feb 2026"
SRC_I = "Source: PIB, tax devolution instalment, 31 Oct 2026"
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
from obj21 import magnifier
from obj7 import pot
from fx3 import country_shape

BLUEC = hexc("5B8DEF")

def kitchen(ctx, a=1.0, board=True):
    """warm kitchen backdrop: tiled wall and a wooden counter"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0D1830")[:3], a); g.add_color_stop_rgba(1, *hexc("172440")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.035 * a)
    for k in range(-4, 30):
        ctx.rectangle(-400 + k * 120, -400, 2, 1300); ctx.fill()
    for k in range(-4, 12):
        ctx.rectangle(-400, k * 120, W + 800, 2); ctx.fill()
    sp = cairo.RadialGradient(W / 2, 200, 50, W / 2, 500, 1100)
    sp.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.10 * a); sp.add_color_stop_rgba(1, 1, 0.85, 0.6, 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if board:
        g = cairo.LinearGradient(0, 830, 0, H)
        g.add_color_stop_rgba(0, *hexc("6E4A2C")[:3], a); g.add_color_stop_rgba(1, *hexc("3E2817")[:3], a)
        ctx.set_source(g); ctx.rectangle(-400, 830, W + 800, 600); ctx.fill()
        ctx.set_source_rgba(1, 0.9, 0.7, 0.18 * a); ctx.rectangle(-400, 830, W + 800, 4); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.12 * a)
        for k in range(6): ctx.rectangle(-400, 860 + k * 34 + (k % 2) * 6, W + 800, 2); ctx.fill()

STATES = [("UP", 80.9, 26.8), ("BR", 85.1, 25.6), ("MP", 77.4, 23.3), ("MH", 72.9, 19.1), ("SK", 88.6, 27.3), ("RJ", 75.8, 26.9),
          ("GJ", 72.6, 23.2), ("KA", 77.6, 13.0), ("TN", 80.3, 13.1), ("KL", 76.9, 8.5), ("AP", 80.5, 16.5), ("TG", 78.5, 17.4),
          ("OD", 85.8, 20.3), ("WB", 88.4, 22.6), ("JH", 85.3, 23.3), ("CG", 81.6, 21.3), ("PB", 75.8, 30.9), ("HR", 76.5, 29.2),
          ("HP", 77.2, 31.6), ("UK", 78.8, 30.2), ("AS", 91.8, 26.1), ("AR", 93.6, 27.6), ("NL", 94.1, 25.9), ("MN", 93.9, 24.7),
          ("MZ", 92.7, 23.4), ("TR", 91.5, 23.8), ("ML", 91.4, 25.5), ("GA", 74.0, 15.4)]

def india_flow(ctx, t, cx, cy, size, p, a=1.0, t0=0.0):
    """India outline, the centre (New Delhi) and 28 state dots fed by flowing amber dots"""
    if a <= 0: return
    country_shape(ctx, "356", cx, cy, size, hexc("22324F"), a, stroke=hexc("3D5A88"))
    fr = india_frame(cx, cy, size)
    dx_, dy_ = fr(77.2, 28.6)
    for k, (nm, lon, lat) in enumerate(STATES):
        x, y = fr(lon, lat)
        q = clamp(p * 1.6 - k * 0.02)
        if q <= 0: continue
        for j in range(2):
            u = ((t - t0) * 0.7 + j * 0.5 + k * 0.137) % 1
            if q < 1: u = min(u, q)
            ctx.set_source_rgba(*AMBER2[:3], 0.8 * a * q * (1 - u * 0.4)); ctx.arc(mix(dx_, x, u), mix(dy_, y, u), 4, 0, 6.283); ctx.fill()
        glow(ctx, x, y, 22, AMBER, 0.3 * a * q)
        ctx.set_source_rgba(*AMBER[:3], a * q); ctx.arc(x, y, 7, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*BLUEC[:3], a); ctx.arc(dx_, dy_, 12, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.arc(dx_, dy_, 5, 0, 6.283); ctx.fill()

def paise_bar(ctx, x0, y, w, lit, a=1.0, n_hi=22):
    """a bar of 100 paise (the rupee the centre spends); the first n_hi light up amber"""
    if a <= 0: return
    cw = w / 100
    for k in range(100):
        q = clamp(lit * 1.5 - k / 100 * 0.8) if k < n_hi else 0
        col = mixc(SLATE, AMBER, q)
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, x0 + k * cw + 1, y - 40 - (12 * q if k < n_hi else 0), cw - 2, 80 + (12 * q if k < n_hi else 0), 3); ctx.fill()
    font(ctx, 22, "Bold")
    for v in (0, 50, 100):
        text(ctx, f"{v}", x0 + v * cw, y + 76, A_(MUTED, a), align="center")
    text(ctx, "PAISE", x0 + w + 30, y + 76, A_(MUTED, a), align="left", spacing=2)

def seal(ctx, cx, cy, r, a=1.0, label="PRESIDENT"):
    if a <= 0: return
    glow(ctx, cx, cy, r * 1.6, AMBER, 0.25 * a)
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.set_line_width(4); ctx.arc(cx, cy, r * 0.84, 0, 6.283); ctx.stroke()
    for k in range(24):
        ang = k * 6.283 / 24
        ctx.set_source_rgba(*INK[:3], 0.6 * a); ctx.arc(cx + math.cos(ang) * r * 0.92, cy + math.sin(ang) * r * 0.92, 3, 0, 6.283); ctx.fill()
    font(ctx, int(r * 0.22), "Black"); text(ctx, label, cx, cy + r * 0.08, A_(INK, a), align="center", spacing=1)

def ledger(ctx, cx, cy, w, h, title, a=1.0, col=BLUEC):
    if a <= 0: return
    panel(ctx, cx - w / 2, cy - h / 2, w, h, a, r=16, accent=col)
    font(ctx, 26, "Black"); text(ctx, title, cx, cy - h / 2 + 50, A_(col, a), align="center", spacing=3)
    for k in range(5):
        ctx.set_source_rgba(1, 1, 1, 0.25 * a); rrect(ctx, cx - w / 2 + 30, cy - h / 2 + 90 + k * 34, w * (0.55 - (k % 3) * 0.1), 10, 5); ctx.fill()
        ctx.set_source_rgba(*col[:3], 0.6 * a); rrect(ctx, cx + w / 2 - 110, cy - h / 2 + 90 + k * 34, 80, 10, 5); ctx.fill()

def slider(ctx, x0, x1, y, pos, a=1.0, l0="", l1=""):
    if a <= 0: return
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); rrect(ctx, x0, y - 8, x1 - x0, 16, 8); ctx.fill()
    g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgba(0, *BLUEC[:3], a); g.add_color_stop_rgba(1, *AMBER[:3], a)
    ctx.set_source(g); rrect(ctx, x0, y - 8, x1 - x0, 16, 8); ctx.fill()
    kx = mix(x0, x1, pos)
    glow(ctx, kx, y, 60, WHITE, 0.3 * a)
    ctx.set_source_rgba(1, 1, 1, a); ctx.arc(kx, y, 26, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.arc(kx, y, 10, 0, 6.283); ctx.fill()
    font(ctx, 26, "Black")
    lines_in(ctx, l0, x0, y + 70, 420, 32, A_(BLUEC, a), align="center")
    lines_in(ctx, l1, x1, y + 70, 420, 32, A_(AMBER2, a), align="center")

WEDGE_C = 0.59     # centre keeps 59 of 100 slices, states get 41

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t1, t2 = L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.12, 860, 560), (W_(0, "states") + 0.3, 1.0, 960, 540), (t1, 1.0, 960, 540), (LE(1), 1.05, 1080, 560), (t2, 1.0, 960, 540)], wob=0.4)
    ma = 1 - P(t, t1 - 0.3, t1 + 0.4) * 0.65
    mx_ = mix(620, 360, P(t, t1 - 0.3, t1 + 0.6, eio)); ms = mix(720, 460, P(t, t1 - 0.3, t1 + 0.6, eio))
    group(ctx)
    india_flow(ctx, t, mx_, 560, ms, P(t, W_(0, "send") - 0.3, W_(0, "states") + 0.4), 1.0, t0=W_(0, "send"))
    ungroup(ctx, ma)
    fr = india_frame(mx_, 560, ms); dx_, dy_ = fr(77.2, 28.6)
    label(ctx, "CENTRE", dx_ - 30, dy_ - 30, P(t, 0.4, 1.0) * (1 - P(t, t1 - 0.3, t1)), 24, BLUEC, 3, align="right")
    # odometer for the total
    oa = 1 - P(t, t1 - 0.3, t1)
    po = P(t, W_(0, "twenty") - 0.2, W_(0, "crore") + 0.3)
    if oa > 0 and po > 0:
        label(ctx, "SENT TO THE STATES THIS YEAR", 1400, 380, oa * po, 26, MUTED, 3)
        group(ctx); odometer(ctx, "₹25 LAKH CRORE", 1400, 500, 92, AMBER2, po); ungroup(ctx, oa)
        label(ctx, "28 STATES", 1400, 600, oa * P(t, W_(0, "states") - 0.3, W_(0, "states")), 34, WHITE, 4)
    # line 1: the rupee the centre spends, 22 paise to states
    ba = P(t, t1 - 0.2, t1 + 0.4) * (1 - P(t, t2 - 0.4, t2))
    if ba > 0:
        label(ctx, "OUT OF EVERY ₹1 THE CENTRE SPENDS", 1230, 400, ba, 30, WHITE, 3)
        paise_bar(ctx, 760, 560, 940, P(t, W_(1, "twenty") - 0.2, W_(1, "paise") + 0.6), ba)
        pa = P(t, W_(1, "paise") - 0.2, W_(1, "paise") + 0.3)
        if pa > 0:
            ctx.set_source_rgba(*AMBER2[:3], ba * pa); ctx.set_line_width(4)
            ctx.move_to(760, 480); ctx.line_to(760, 462); ctx.line_to(760 + 9.4 * 22, 462); ctx.line_to(760 + 9.4 * 22, 480); ctx.stroke()
            label(ctx, "22 PAISE", 760 + 4.7 * 22, 445, ba * pa, 40, AMBER2, 2)
            label(ctx, "TO THE STATES AS THEIR SHARE OF TAXES", 1230, 720, ba * P(t, W_(1, "share") - 0.3, W_(1, "share")), 26, AMBER2, 3)
    ctx.restore()
    if t > t2 - 0.3:
        b = P(t, t2 - 0.3, t2)
        dim(ctx, b)
        ca = P(t, t2 - 0.1, t2 + 0.5, eback)
        cake(ctx, 960, 330, 200 * clamp(ca, 0, 1.1), 90, [(0, WEDGE_C, ICING, 0), (WEDGE_C, 1, ICING, 30 * P(t, W_(2, "shared") - 0.3, W_(2, "shared") + 0.3))], b)
        knife(ctx, 1220 - 40 * P(t, W_(2, "shared") - 0.3, W_(2, "shared")), 260, 300, -0.6, b * ca, glint=(t * 0.7) % 1)
        qb = P(t, W_(2, "decides") - 0.3, W_(2, "decides"))
        bubble(ctx, 210, 560, 1500, 150, qb)
        headline(ctx, "Who decides the share, and why do some get more?", 645, t, W_(2, "decides") - 0.1, 52, WHITE, hi={1, 7}, a=qb)
    src_tag(ctx, SRC_B, P(t, 0.4, 1.0) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "riser", 0.3); ev(W_(0, "send") - 0.2, "whoosh", 0.35); ev(W_(0, "twenty") - 0.2, "tick", 0.3); ev(W_(0, "states") - 0.1, "chime", 0.4)
ev(L(1) - 0.2, "slide", 0.35); ev(W_(1, "paise") - 0.2, "pop", 0.45); ev(W_(1, "share") - 0.3, "ding", 0.3)
ev(L(2) - 0.1, "pop", 0.4); ev(W_(2, "shared") - 0.3, "squish", 0.4); ev(W_(2, "decides") - 0.3, "swish", 0.4)

# =========================================================== B  the tax cake (3-6)
JARS = (("INCOME\nTAX", hexc("5B8DEF"), "Income"), ("COMPANY\nTAX", hexc("8B6FD6"), "company"), ("CENTRE'S\nGST", hexc("2E9E6A"), "GST"), ("CUSTOMS\nDUTY", hexc("D98A3F"), "customs"))
def scene_cake(ctx, t):
    t3, t4, t5, t6 = L(3), L(4), L(5), L(6)
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.15, 960, 600), (t3 + 1.6, 1.0, 960, 540), (t4, 1.0, 960, 540), (W_(4, "batter") + 0.3, 1.03, 900, 540),
                             (t5, 1.0, 960, 540), (W_(5, "cut") + 0.1, 1.08, 960, 520), (W_(5, "rest") + 0.3, 1.0, 960, 540), (t6, 1.0, 960, 540), (LE(6) + 0.4, 1.03, 960, 540)], wob=0.4)
    kitchen(ctx)
    # cake position: centre, moves right while the batter is mixed, back for the cut, left for the recipe card
    side = P(t, t4 - 0.3, t4 + 0.5, eio) * (1 - P(t, t5 - 0.5, t5 + 0.2, eio))
    left = P(t, t6 - 0.2, t6 + 0.6, eio)
    ccx = mix(mix(960, 1480, side), 590, left); ccy = mix(470, 560, side); cr = mix(mix(360, 230, side), 330, left)
    rise = P(t, t3 - 0.2, W_(3, "cake") + 0.4, eo3)
    cutp = P(t, W_(5, "cut") - 0.2, W_(5, "cut") + 0.1)
    pull_c = 70 * P(t, W_(5, "centre") - 0.5, W_(5, "centre") + 0.1, eio)
    pull_s = 90 * P(t, W_(5, "rest") - 0.3, W_(5, "shared") + 0.2, eio)
    cc = mixc(ICING, BLUEC, 0.75 * P(t, W_(5, "centre") - 0.5, W_(5, "centre")))
    sc_ = mixc(ICING, AMBER2, 0.8 * P(t, W_(5, "rest") - 0.3, W_(5, "rest")))
    wedges = [(0, 1, ICING, 0)] if cutp <= 0 else [(WEDGE_C, 1, cc, pull_c), (0, WEDGE_C, sc_, pull_s)]
    # mirror: centre slices on the left, states on the right
    wedges = [(0, 1, ICING, 0)] if cutp <= 0 else [(1 - WEDGE_C, 1, cc, pull_c), (0, 1 - WEDGE_C, sc_, pull_s)]
    cake(ctx, ccx, ccy, cr, cr * 0.46, wedges, 1.0, rise=rise)
    label(ctx, "MADE FROM THE CENTRE'S TAXES", ccx, ccy + cr * 0.46 + cr * 0.42 + 70, P(t, W_(3, "taxes") - 0.3, W_(3, "taxes")) * (1 - P(t, t4 - 0.3, t4)), 28, WHITE, 3)
    if cutp > 0 and cutp < 1:
        knife(ctx, mix(ccx + 60, ccx - 40, cutp), mix(ccy - cr * 0.5, ccy + cr * 0.4, cutp), 520, -1.2, 1.0, glint=cutp)
    elif cutp >= 1:
        ka = 1 - P(t, W_(5, "cut") + 0.2, W_(5, "cut") + 0.7)
        knife(ctx, ccx - 40, ccy + cr * 0.4 - 60 * (1 - ka), 520, -1.2, ka)
    if t > W_(5, "centre") - 0.5:
        a_ = P(t, W_(5, "centre") - 0.5, W_(5, "centre")) * (1 - left)
        chip(ctx, "CENTRE KEEPS SOME", ccx - cr * 0.6, ccy - cr * 0.42 - 70, a_, size=30, col=BLUEC, tcol=WHITE)
        b_ = P(t, W_(5, "rest") - 0.3, W_(5, "rest")) * (1 - left)
        chip(ctx, "SHARED BY 28 STATES", ccx + cr * 0.75, ccy - cr * 0.42 - 70, b_, size=30)
    # batter: jars pour into a bowl
    ba = P(t, t4 - 0.3, t4 + 0.2) * (1 - P(t, t5 - 0.5, t5))
    if ba > 0:
        group(ctx)
        mixing_bowl(ctx, 640, 790, 460, 1.0, P(t, t4, W_(4, "batter")), t, swirl=P(t, W_(4, "all") - 0.2, W_(4, "batter")))
        for k, (lab, col, w_) in enumerate(JARS):
            q = P(t, W_(4, w_) - 0.35, W_(4, w_) + 0.1, eback)
            if q <= 0: continue
            jx = 210 + k * 285; jb = 430 - (1 - clamp(q)) * 60
            tilt = 0.55 * P(t, W_(4, w_) + 0.1, W_(4, w_) + 0.5, eio) * (1 - P(t, W_(4, "batter") + 0.2, W_(4, "batter") + 0.6)) * (1 if jx < 640 else -1)
            tax_jar(ctx, jx, jb, 170, 230, lab, col, clamp(q), tilt=tilt, fill=0.8 - 0.4 * abs(tilt), lsize=21)
            if abs(tilt) > 0.25:
                sx = jx + (70 if jx < 640 else -70); sy = jb - 220
                pour_line(ctx, sx, sy, mix(sx, 640, 0.75), 600, clamp(abs(tilt) * 2 - 0.5), col, t)
        arrow(ctx, 900, 660, 1220, 600, P(t, W_(4, "batter") - 0.2, W_(4, "batter") + 0.4), AMBER2, lw=5, head=18, curve=-0.2, dash=True)
        label(ctx, "THE BATTER", 640, 880, P(t, W_(4, "batter") - 0.3, W_(4, "batter")), 28, AMBER2, 4)
        ungroup(ctx, ba)
    # recipe card
    ra = P(t, t6 - 0.2, t6 + 0.5, eback)
    if ra > 0:
        rx = mix(2300, 1460, clamp(ra))
        recipe_card(ctx, rx, 470, 600, 420, 1.0, 0.04, "RECIPE CARD", None,
                    ["HOW BIG IS EACH SLICE?", "WHO GETS WHICH SLICE?"], P(t, t6, W_(6, "slice") + 0.4) * 2, hi=-1)
        if t > W_(6, "Finance") - 0.2:
            stamp(ctx, "FINANCE COMMISSION", rx + 10, 640, t, W_(6, "Finance") - 0.1, 44, CORAL, rot=-0.08)
    ctx.restore()
ev(L(3) - 0.3, "riser", 0.35); ev(W_(3, "cake") - 0.2, "pop", 0.45)
for _l, _c, _w in JARS: ev(W_(4, _w) - 0.3, "glass", 0.35); ev(W_(4, _w) + 0.15, "pour", 0.3)
ev(W_(4, "batter") - 0.2, "swish", 0.35)
ev(W_(5, "cut") - 0.2, "knife", 0.6); ev(W_(5, "centre") - 0.4, "squish", 0.4); ev(W_(5, "rest") - 0.3, "squish", 0.4)
ev(L(6) - 0.2, "paper", 0.45); ev(W_(6, "Finance") - 0.15, "stamp", 0.55)

# =========================================================== C  three questions (7-8)
def scene_q(ctx, t):
    t7 = L(7)
    ctx.save(); cam(ctx, t, [(t7 - 0.3, 1.04, 960, 540), (L(9), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 250, t, t7 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHY DO STATES NEED A SHARE?", "Why"), ("HOW IS THE SHARE DECIDED?", "how"), ("WHO GETS HOW MUCH?", "who"))):
        q = P(t, W_(8, w_) - 0.3, W_(8, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            cottage(ctx, x, y + 90, 110, 1.0, lit=0.8)
        elif k == 1:
            recipe_card(ctx, x, y - 10, 300, 200, 1.0, 0.04, "RECIPE", None, ["...", "..."], 2)
        else:
            for j, f in enumerate((0.18, 0.1, 0.03)):
                slice_plate(ctx, x - 140 + j * 140, y + 20, 60, f, 1.0, AMBER2)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("Why", "how", "who"): ev(W_(8, _w) - 0.3, "pop", 0.5)

# =========================================================== D  why states need a share (9-15)
SVC = (("school", "SCHOOLS", "schools"), ("hospital", "HOSPITALS", "hospitals"), ("police", "POLICE", "police"), ("road", "ROADS", "roads"), ("tap", "WATER", "water"))
def scene_why(ctx, t):
    t9, t10, t11, t12, t13, t14, t15 = L(9), L(10), L(11), L(12), L(13), L(14), L(15)
    ctx.save(); cam(ctx, t, [(t9 - 0.4, 1.0, 960, 540), (t10, 1.0, 960, 540), (t11 + 1, 1.04, 960, 560), (t12, 1.0, 960, 540), (t13, 1.0, 960, 540),
                             (LE(13), 1.02, 900, 550), (t14, 1.0, 960, 540), (LE(15) + 0.4, 1.04, 960, 560)], wob=0.4)
    q_heading(ctx, t, t9, t10 + 0.1, 1, "Why states need a share")
    sa = P(t, t10 - 0.2, t10 + 0.3) * (1 - P(t, t14 - 0.4, t14))
    if sa > 0:
        group(ctx)
        split = P(t, t12 - 0.3, t12 + 0.5, eio)
        stx = mix(960, 1400, split)
        ground(ctx, 820)
        govt(ctx, stx, 820, 1.05, 1.0, col=AMBER)
        label(ctx, "STATE GOVERNMENT", stx, 870, 1.0, 28, AMBER2, 4)
        chip(ctx, "EVERYDAY WORK OF GOVERNMENT", 960, 175, P(t, W_(10, "everyday") - 0.3, W_(10, "everyday")) * (1 - split), size=30)
        for k, (kind, lab, w_) in enumerate(SVC):
            q = P(t, W_(11, w_) - 0.3, W_(11, w_) + 0.2, eback)
            if q <= 0: continue
            ang = math.pi * (1.1 + k * 0.2)
            rr = mix(380, 300, split)
            x = stx + math.cos(ang) * rr * 1.25; y = 650 + math.sin(ang) * rr * 0.9
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            ctx.set_source_rgba(*INK[:3], 0.85); ctx.arc(x, y, 62, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], 0.7); ctx.set_line_width(3); ctx.arc(x, y, 62, 0, 6.283); ctx.stroke()
            svc(ctx, kind, x, y - 4, 66, 1.0)
            ctx.restore()
            label(ctx, lab, x, y + 96, clamp(q), 22, WHITE, 2)
        # centre side
        cfade = 1 - P(t, t13 - 0.3, t13)
        if split > 0 and cfade > 0:
            cxn = mix(200, 520, split)
            group(ctx)
            govt(ctx, cxn, 820, 1.05, split, col=BLUEC)
            label(ctx, "CENTRAL GOVERNMENT", cxn, 870, split, 28, BLUEC, 4)
            for k, (lab, col, w_) in enumerate(JARS[:2]):
                q = P(t, W_(12, w_ if w_ != "Income" else "income") - 0.3, W_(12, w_ if w_ != "Income" else "income") + 0.3, eback)
                tax_jar(ctx, cxn - 110 + k * 220, 520 + (1 - clamp(q)) * 40, 150, 200, lab, col, clamp(q) * (1 - P(t, t13 - 0.3, t13)), lsize=19)
            label(ctx, "BIGGEST, EASIEST TAXES", cxn, 250, P(t, W_(12, "biggest") - 0.3, W_(12, "biggest")) * (1 - P(t, t13 - 0.3, t13)), 28, BLUEC, 3)
            ungroup(ctx, cfade)
        # spends more than raises (line 13)
        ga = P(t, t13 - 0.3, t13 + 0.3)
        if ga > 0:
            coin_stack(ctx, 420, 780, 120, 380 * P(t, W_(13, "spend") - 0.3, W_(13, "lot") + 0.3, eo3), ga, AMBER2)
            coin_stack(ctx, 620, 780, 120, 220 * P(t, W_(13, "raise") - 0.3, W_(13, "less") + 0.3, eo3), ga, hexc("7BD389"))
            label(ctx, "SPENDS", 420, 830, ga, 24, AMBER2, 3); label(ctx, "RAISES", 620, 830, ga, 24, hexc("7BD389"), 3)
            gp = P(t, W_(13, "less") - 0.2, W_(13, "less") + 0.3)
            if gp > 0:
                ctx.new_path(); ctx.set_source_rgba(*CORAL[:3], ga * gp); ctx.set_line_width(4)
                ctx.move_to(700, 400); ctx.line_to(720, 400); ctx.line_to(720, 560); ctx.line_to(700, 560); ctx.stroke()
                label(ctx, "GAP", 745, 490, ga * gp, 30, CORAL, 3, align="left")
            example_tag(ctx, ga * (1 - P(t, t14 - 0.4, t14)), x=420, y=260)
        ungroup(ctx, sa)
    # family (14-15)
    fa = P(t, t14 - 0.3, t14 + 0.3)
    if fa > 0:
        group(ctx)
        ground(ctx, 820)
        shared = P(t, W_(15, "shared") - 0.3, W_(15, "shared") + 0.5)
        run = P(t, W_(15, "run") - 0.4, W_(15, "run") + 0.2)
        lit = 0.9 * (1 - 0.8 * P(t, W_(15, "not") - 0.3, W_(15, "not")) * (1 - run)) if t < W_(15, "not") + 0.3 else 0.9 * mix(0.2, 1, run)
        cottage(ctx, 960, 820, 230, 1.0, lit=lit)
        figure(ctx, 470, 820, 210, BLUEC, P(t, W_(14, "member") - 0.4, W_(14, "member")))
        label(ctx, "EARNS MOST", 470, 870, P(t, W_(14, "earns") - 0.3, W_(14, "earns")), 24, BLUEC, 3)
        coin_stack(ctx, 330, 820, 70, 120 * P(t, W_(14, "salary") - 0.4, W_(14, "salary")), 1.0, AMBER2)
        jobs = (("KITCHEN", "kitchen", 1350), ("SCHOOL RUNS", "school", 1560), ("HOSPITAL VISITS", "hospital", 1760))
        for k, (lab, w_, x) in enumerate(jobs):
            q = P(t, W_(14, w_) - 0.3, W_(14, w_) + 0.2, eback)
            if q <= 0: continue
            figure(ctx, x, 820, 170, AMBER, clamp(q), female=(k % 2 == 0))
            if k == 0: pot(ctx, x + 60, 790, 50, clamp(q), t)
            elif k == 1: svc(ctx, "school", x + 66, 640, 56, clamp(q))
            else: svc(ctx, "hospital", x - 10, 590, 56, clamp(q))
            label(ctx, lab, x, 870, clamp(q), 20, WHITE, 2)
            if shared > 0:
                u = clamp(shared * 1.3 - k * 0.15)
                arrow(ctx, 520, 600, x - 30, 600 - 40, u, AMBER2, lw=4, head=14, curve=-0.25, dash=True)
                for j in range(3):
                    v = (t * 0.6 + j / 3 + k * 0.2) % 1
                    if u >= 1:
                        px = mix(520, x - 30, v); py = 600 - math.sin(v * math.pi) * (x - 520) * 0.14
                        ctx.set_source_rgba(*AMBER2[:3], 0.9); ctx.arc(px, py, 7, 0, 6.283); ctx.fill()
        if t > W_(15, "not") - 0.3:
            ra = P(t, W_(15, "not") - 0.3, W_(15, "not")) * (1 - run)
            label(ctx, "THE HOUSE DOES NOT RUN", 960, 300, ra, 38, CORAL, 3)
        label(ctx, "SHARING KEEPS THE HOUSE RUNNING", 960, 300, P(t, W_(15, "run"), W_(15, "run") + 0.4), 38, AMBER2, 3)
        ungroup(ctx, fa)
    ctx.restore()
ev(L(10) - 0.2, "whoosh", 0.3); ev(W_(10, "everyday") - 0.3, "pop", 0.4)
for _k, _l, _w in SVC: ev(W_(11, _w) - 0.3, "pop", 0.4)
ev(L(12) - 0.3, "slide", 0.4); ev(W_(12, "income") - 0.3, "glass", 0.35); ev(W_(12, "company") - 0.3, "glass", 0.35)
ev(W_(13, "spend") - 0.3, "coins", 0.4); ev(W_(13, "raise") - 0.3, "coins", 0.3); ev(W_(13, "less") - 0.2, "error", 0.3)
ev(L(14) - 0.2, "whoosh", 0.3); ev(W_(14, "salary") - 0.3, "coins", 0.35)
for _w in ("kitchen", "school", "hospital"): ev(W_(14, _w) - 0.3, "pop", 0.35)
ev(W_(15, "shared") - 0.2, "coins", 0.45); ev(W_(15, "not") - 0.2, "error", 0.3); ev(W_(15, "run") - 0.3, "lightson", 0.45)

# =========================================================== E  who decides, and the 41 slices (16-22)
YEARS = ("2026-27", "2027-28", "2028-29", "2029-30", "2030-31")
def scene_how(ctx, t):
    t16, t17, t18, t19, t20, t21, t22 = L(16), L(17), L(18), L(19), L(20), L(21), L(22)
    ctx.save(); cam(ctx, t, [(t16 - 0.4, 1.0, 960, 540), (t17, 1.0, 960, 540), (t18, 1.03, 960, 540), (t19, 1.0, 960, 540), (t20, 1.0, 960, 540),
                             (W_(20, "forty") + 0.2, 1.06, 960, 520), (t21, 1.0, 960, 540), (t22, 1.0, 960, 540), (LE(22) + 0.3, 1.03, 860, 540)], wob=0.4)
    q_heading(ctx, t, t16, t17 + 0.1, 2, "How the share is decided")
    ca_ = P(t, t17 - 0.2, t17 + 0.3) * (1 - P(t, t19 - 0.3, t19))
    if ca_ > 0:
        group(ctx)
        st = P(t, t18 - 0.3, t18 + 0.3)
        group(ctx)
        sa = P(t, W_(17, "President") - 0.3, W_(17, "President") + 0.3, eback)
        seal(ctx, 330, 470, 120 * clamp(sa, 0, 1.1), clamp(sa))
        arrow(ctx, 470, 470, 760, 470, P(t, W_(17, "appoints") - 0.2, W_(17, "appoints") + 0.3), AMBER2, lw=5, head=18)
        pa = P(t, t17 - 0.2, t17 + 0.4)
        panel(ctx, 800, 250, 760, 470, pa, r=26, accent=AMBER)
        label(ctx, "FINANCE COMMISSION", 1180, 320, pa, 34, AMBER2, 4)
        for k in range(5):
            q = P(t, W_(17, "experts") - 0.5 + k * 0.08, W_(17, "experts") - 0.1 + k * 0.08, eback)
            figure(ctx, 930 + k * 125, 680, 140, WHITE if k != 2 else AMBER2, clamp(q) * pa, female=(k % 2 == 1))
        chip(ctx, "EVERY FIVE YEARS OR SO", 1180, 790, P(t, W_(17, "Every") - 0.2, W_(17, "years")), size=30)
        ungroup(ctx, 1 - 0.92 * st)
        # line 18: it studies the books and writes the recipe
        if st > 0:
            ledger(ctx, 400, 520, 400, 300, "CENTRE", st * P(t, W_(18, "centre") - 0.4, W_(18, "centre")), BLUEC)
            ledger(ctx, 840, 520, 400, 300, "EVERY STATE", st * P(t, W_(18, "state") - 0.4, W_(18, "state")), AMBER)
            mxp = P(t, W_(18, "studies") - 0.2, W_(18, "recommends"))
            magnifier(ctx, mix(330, 920, mxp), 500 + math.sin(mxp * 9) * 30, 90, st * (1 - P(t, W_(18, "recommends") - 0.2, W_(18, "recommends"))))
            rp = P(t, W_(18, "recommends") - 0.2, W_(18, "recommends") + 0.4, eback)
            recipe_card(ctx, mix(2200, 1500, clamp(rp)), 520, 480, 360, st, 0.05, "RECIPE CARD", "5 YEARS", ["HOW TO CUT THE CAKE"], P(t, W_(18, "cut") - 0.3, W_(18, "cut") + 0.3))
        ungroup(ctx, ca_)
    # line 19: the 16th commission and its five years
    ya = P(t, t19 - 0.3, t19 + 0.2) * (1 - P(t, t20 - 0.3, t20))
    if ya > 0:
        headline(ctx, "The 16th Finance Commission", 330, t, t19 - 0.1, 66, WHITE, hi={1}, a=ya)
        for k, y_ in enumerate(YEARS):
            q = P(t, W_(19, "covers") - 0.1 + k * 0.35, W_(19, "covers") + 0.25 + k * 0.35, eback)
            if q <= 0: continue
            x = 960 + (k - 2) * 300
            ctx.save(); ctx.translate(x, 560); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -560)
            panel(ctx, x - 130, 470, 260, 180, ya, r=18, accent=AMBER)
            font(ctx, 22, "Bold"); text(ctx, f"YEAR {k + 1}", x, 520, A_(MUTED, ya), align="center", spacing=3)
            font(ctx, 46, "Black"); text(ctx, y_, x, 600, A_(AMBER2, ya), align="center")
            ctx.restore()
        src_tag(ctx, SRC_M, ya)
    # lines 20-22: the cake cut into 100 slices, 41 for the states, cesses kept aside
    ka = P(t, t20 - 0.3, t20 + 0.3)
    if ka > 0:
        group(ctx)
        kitchen(ctx, 1.0)
        mv = P(t, t22 - 0.3, t22 + 0.5, eio)
        ccx = mix(780, 1240, mv)
        f41 = 0.41
        lines_ = P(t, W_(21, "hundred") - 0.6, W_(21, "slices"))
        pull = 80 * P(t, W_(21, "forty") - 0.3, W_(21, "aside") + 0.2, eio)
        hi = P(t, W_(20, "forty") - 0.3, W_(20, "forty") + 0.2)
        wedges = [(f41, 1, mixc(ICING, BLUEC, 0.75 * hi), 0), (0, f41, mixc(ICING, AMBER2, 0.85 * hi), pull)]
        cake(ctx, ccx, 470, 310, 140, wedges, 1.0, lines=100, line_a=lines_)
        if hi > 0:
            na_ = hi * (1 - mv)
            odo(ctx, "41", 1500, 470, 150, AMBER2, hi, na_)
            label(ctx, "OF EVERY ₹100", 1500, 530, na_, 30, WHITE, 3)
            label(ctx, "IN THE SHAREABLE POOL", 1500, 575, na_ * P(t, W_(20, "pool") - 0.3, W_(20, "pool")), 24, MUTED, 3)
            chip(ctx, "41 TO THE STATES", ccx + 220, 215, P(t, W_(21, "states") - 0.3, W_(21, "states")), size=28)
            chip(ctx, "59 STAY WITH THE CENTRE", ccx - 200, 215, P(t, W_(21, "states") - 0.1, W_(21, "states") + 0.3), size=26, col=BLUEC, tcol=WHITE)
        # cupcakes kept aside
        cpa = P(t, W_(22, "extra") - 0.3, W_(22, "extra") + 0.3)
        if cpa > 0:
            ctx.set_source_rgba(*PLATEC[:3], cpa); ctx.save(); ctx.translate(320, 800); ctx.scale(1, 0.3); ctx.arc(0, 0, 220, 0, 6.283); ctx.restore(); ctx.fill()
            for k in range(3):
                q = P(t, W_(22, "extra") - 0.3 + k * 0.12, W_(22, "extra") + 0.1 + k * 0.12, eback)
                cupcake(ctx, 210 + k * 110, 800, 120 * clamp(q, 0, 1.1), cpa)
            label(ctx, "CESSES AND SURCHARGES", 320, 520, P(t, W_(22, "cesses") - 0.3, W_(22, "cesses")), 26, WHITE, 3)
            chip(ctx, "KEPT BY THE CENTRE", 320, 580, P(t, W_(22, "kept") - 0.3, W_(22, "kept")), size=26, col=BLUEC, tcol=WHITE)
            cross_mark(ctx, 620, 700, 46, P(t, W_(22, "outside") - 0.2, W_(22, "outside") + 0.3))
            label(ctx, "NOT IN THE CAKE", 620, 790, P(t, W_(22, "outside") - 0.2, W_(22, "outside") + 0.2), 22, CORAL, 3)
        src_tag(ctx, SRC_F, 1.0)
        ungroup(ctx, ka)
    ctx.restore()
ev(W_(17, "President") - 0.3, "seal", 0.5); ev(W_(17, "appoints") - 0.2, "whoosh", 0.3); ev(W_(17, "experts") - 0.4, "pop", 0.4)
ev(L(18) - 0.2, "paper", 0.4); ev(W_(18, "studies") - 0.1, "scan", 0.35); ev(W_(18, "recommends") - 0.2, "paper", 0.45)
ev(L(19) - 0.2, "riser", 0.3)
for _k in range(5): ev(W_(19, "covers") - 0.1 + _k * 0.35, "flip", 0.35)
ev(L(20) - 0.3, "whoosh", 0.35); ev(W_(20, "forty") - 0.3, "tick", 0.4); ev(W_(21, "hundred") - 0.5, "knife", 0.45); ev(W_(21, "forty") - 0.3, "squish", 0.45)
ev(W_(22, "extra") - 0.3, "pop", 0.4); ev(W_(22, "kept") - 0.3, "ding", 0.3); ev(W_(22, "outside") - 0.2, "error", 0.3)

# =========================================================== F  the recipe (23-27)
ROWS = ["1  POPULATION", "2  AREA AND FOREST", "3  INCOME PER PERSON", "4  SHARE OF GDP"]
def scene_recipe(ctx, t):
    t23, t24, t25, t26, t27 = L(23), L(24), L(25), L(26), L(27)
    ctx.save(); cam(ctx, t, [(t23 - 0.4, 1.08, 760, 540), (t24, 1.0, 960, 540), (t27, 1.0, 960, 540), (LE(27) + 0.4, 1.04, 1000, 540)], wob=0.4)
    kitchen(ctx)
    rowp = P(t, t24 - 0.3, t24 + 0.3) + P(t, t25 - 0.3, t25 + 0.3) + P(t, t26 - 0.3, t26 + 0.3) + P(t, t27 - 0.3, t27 + 0.3)
    hi = -1 if t < t24 - 0.2 else (0 if t < t25 - 0.2 else (1 if t < t26 - 0.2 else (2 if t < t27 - 0.2 else 3)))
    ticks = [P(t, L(25 + k) - 0.6, L(25 + k) - 0.2) if k < 3 else P(t, LE(27) - 0.5, LE(27)) for k in range(4)]
    recipe_card(ctx, 600, 520, 780, 560, P(t, t23 - 0.4, t23), -0.02, "THE RECIPE", "FOR 41 SLICES", ROWS, rowp, hi=hi, tick=ticks, rsize=36)
    # small cake top-left of the card showing 41 slices to split
    headline(ctx, "How the 41 slices are split", 190, t, t23 - 0.1, 52, WHITE, hi={4}, a=1 - P(t, t24 - 0.3, t24))
    X = 1420; Y = 520
    def demo_a(k):
        return P(t, L(24 + k) - 0.2, L(24 + k) + 0.4) * (1 - P(t, L(25 + k) - 0.4, L(25 + k)) if k < 3 else 1)
    # population
    a = demo_a(0)
    if a > 0:
        panel(ctx, X - 380, Y - 300, 760, 620, a, r=24, accent=AMBER)
        for s_, (nm, n, x) in enumerate((("STATE A", 9, X - 190), ("STATE B", 4, X + 190))):
            for j in range(n):
                q = P(t, W_(24, "people") - 0.4 + j * 0.05, W_(24, "people") + j * 0.05, eback)
                svc(ctx, "people", x - 90 + (j % 3) * 90, Y - 170 + (j // 3) * 80, 70, a * clamp(q), WHITE)
            label(ctx, nm, x, Y + 110, a, 24, MUTED, 3)
            slice_plate(ctx, x, Y + 160, 70, 0.16 if s_ == 0 else 0.08, a * P(t, W_(24, "state") - 0.3, W_(24, "state")), AMBER2)
        cr = P(t, W_(24, "credit") - 0.3, W_(24, "credit") + 0.3, eback)
        if cr > 0:
            chip(ctx, "+ CREDIT FOR SLOWER POPULATION GROWTH", X, Y + 285, a * clamp(cr), size=22, col=hexc("7BD389"), tcol=WHITE)
    # area and forest
    a = demo_a(1)
    if a > 0:
        panel(ctx, X - 380, Y - 300, 760, 620, a, r=24, accent=AMBER)
        svc(ctx, "area", X - 170, Y - 110, 190 * P(t, W_(25, "land") - 0.3, W_(25, "land") + 0.2, eback), a, AMBER2)
        label(ctx, "LAND AREA", X - 170, Y + 30, a * P(t, W_(25, "land") - 0.3, W_(25, "land")), 26, WHITE, 3)
        for j in range(5):
            q = P(t, W_(25, "forest") - 0.3 + j * 0.06, W_(25, "forest") + 0.1 + j * 0.06, eback)
            svc(ctx, "tree", X + 90 + (j % 3) * 75, Y - 150 + (j // 3) * 80, 90 * clamp(q, 0, 1.1), a, hexc("2FA36B"))
        label(ctx, "FOREST COVER", X + 170, Y + 30, a * P(t, W_(25, "forest") - 0.3, W_(25, "forest")), 26, hexc("7BD389"), 3)
        lines_in(ctx, "COSTS MORE TO RUN, PROTECTS SOMETHING FOR ALL", X, Y + 150, 640, 38, A_(AMBER2, a * P(t, W_(25, "costs") - 0.3, W_(25, "costs"))))
    # income per person
    a = demo_a(2)
    if a > 0:
        panel(ctx, X - 380, Y - 300, 760, 620, a, r=24, accent=AMBER)
        incs = (("LOWER INCOME", 90, 0.17), ("MIDDLE", 160, 0.10), ("HIGHER INCOME", 230, 0.05))
        for k, (nm, hgt, f) in enumerate(incs):
            x = X - 240 + k * 240
            q = P(t, W_(26, "lower") - 0.4 + k * 0.12, W_(26, "lower") + k * 0.12, eo3)
            coin_stack(ctx, x, Y + 20, 90, hgt * q, a, hexc("7BD389"))
            label(ctx, nm, x, Y + 60, a * q, 20, WHITE, 2)
            slice_plate(ctx, x, Y + 160, 62, f, a * P(t, W_(26, "help") - 0.4, W_(26, "help")), AMBER2)
        label(ctx, "INCOME PER PERSON", X, Y - 240, a, 24, MUTED, 3)
        label(ctx, "LOWER INCOME, BIGGER SLICE", X, Y + 285, a * P(t, W_(26, "catch") - 0.4, W_(26, "catch")), 26, AMBER2, 3)
        example_tag(ctx, a, x=X - 190, y=Y - 250)
    # GDP contribution, new
    a = demo_a(3)
    if a > 0:
        panel(ctx, X - 380, Y - 300, 760, 620, a, r=24, accent=AMBER)
        q = P(t, W_(27, "much") - 0.4, W_(27, "much") + 0.2, eback)
        svc(ctx, "gdp", X - 80, Y - 40, 220 * clamp(q, 0, 1.1), a, BLUEC)
        label(ctx, "WHAT EACH STATE ADDS", X, Y + 120, a * q, 28, WHITE, 3)
        label(ctx, "TO THE COUNTRY'S GDP", X, Y + 160, a * q, 28, WHITE, 3)
        if t > W_(27, "first") - 0.2:
            stamp(ctx, "NEW", X + 200, Y - 170, t, W_(27, "first") - 0.1, 70, CORAL, rot=0.1)
    src_tag(ctx, SRC_M, P(t, t23, t23 + 0.6))
    ctx.restore()
ev(L(23) - 0.2, "paper", 0.45)
for _l in (24, 25, 26): ev(L(_l + 1) - 0.6, "draw", 0.4)
ev(W_(24, "people") - 0.4, "pop", 0.4); ev(W_(24, "credit") - 0.3, "ding", 0.35)
ev(W_(25, "land") - 0.3, "pop", 0.4); ev(W_(25, "forest") - 0.3, "leaf", 0.4)
ev(W_(26, "lower") - 0.4, "coins", 0.35); ev(W_(26, "help") - 0.3, "squish", 0.35)
ev(W_(27, "first") - 0.15, "stamp", 0.55); ev(LE(27) - 0.5, "draw", 0.4)

# =========================================================== G  who gets how much (28-35)
PLATES = (("UTTAR PRADESH", "₹19,208 CR", 19208, "Uttar"), ("BIHAR", "₹10,845 CR", 10845, "Bihar"), ("MADHYA PRADESH", "₹8,010 CR", 8010, "Madhya"),
          ("MAHARASHTRA", "₹7,022 CR", 7022, "Maharashtra"), ("SIKKIM", "₹365 CR", 365, "Sikkim"))
PL_LINE = (31, 32, 32, 33, 34)
def scene_who(ctx, t):
    t28, t29, t30, t31, t35 = L(28), L(29), L(30), L(31), L(35)
    ctx.save(); cam(ctx, t, [(t28 - 0.4, 1.0, 960, 540), (t29, 1.0, 960, 540), (t30, 1.04, 960, 520), (t31, 1.0, 960, 540), (W_(31, "eighteen") + 0.2, 1.08, 640, 560),
                             (L(32), 1.0, 960, 540), (L(34), 1.04, 1000, 560), (t35, 1.0, 960, 540), (LE(35) + 0.4, 1.03, 960, 540)], wob=0.4)
    q_heading(ctx, t, t28, t29 + 0.1, 3, "Who gets how much")
    ia = P(t, t29 - 0.2, t29 + 0.3) * (1 - P(t, t31 - 0.4, t31))
    if ia > 0:
        group(ctx)
        mons = ("APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC", "JAN", "FEB", "MAR")
        for k, m in enumerate(mons):
            x = 200 + k * 138; y = 560 if t < t30 else mix(560, 760, P(t, t30 - 0.2, t30 + 0.5, eio))
            q = P(t, t29 + k * 0.1, t29 + 0.3 + k * 0.1, eback)
            on = k == 6 and t > t30 - 0.3
            panel(ctx, x - 60, y - 70, 120, 140, clamp(q), r=14, accent=AMBER if on else None)
            font(ctx, 24, "Black"); text(ctx, m, x, y - 30, A_(AMBER2 if on else WHITE, clamp(q)), align="center", spacing=2)
            d = P(t, t29 + 0.6 + k * 0.18, t29 + 0.9 + k * 0.18, eo3)
            cake(ctx, x, y + 20, 34, 16, [(0.45, 0.55, AMBER2, 0)], clamp(q) * d, plate=False, sprinkles=False)
        label(ctx, "PAID IN INSTALMENTS THROUGH THE YEAR", 960, 330, P(t, W_(29, "instalments") - 0.3, W_(29, "instalments")) * (1 - P(t, t30 - 0.3, t30)), 30, WHITE, 3)
        label(ctx, "SO STATES CAN PAY SALARIES AND BILLS ON TIME", 960, 760, P(t, W_(29, "salaries") - 0.3, W_(29, "salaries")) * (1 - P(t, t30 - 0.3, t30)), 26, AMBER2, 3)
        oa = P(t, W_(30, "October") - 0.3, W_(30, "crore") + 0.3)
        if oa > 0:
            label(ctx, "ONE INSTALMENT, END OF OCTOBER 2026", 960, 290, oa, 28, MUTED, 3)
            odometer(ctx, "₹1,09,019 CRORE", 960, 440, 110, AMBER2, oa)
            src_tag(ctx, SRC_I, oa)
        ungroup(ctx, ia)
    pa = P(t, t31 - 0.3, t31 + 0.3)
    if pa > 0:
        group(ctx)
        kitchen(ctx)
        for k, (nm, val, v, w_) in enumerate(PLATES):
            ln = PL_LINE[k]
            q = P(t, W_(ln, w_) - 0.3, W_(ln, w_) + 0.3, eback)
            if q <= 0: continue
            x = 250 + k * 355; y = 580
            fill = P(t, W_(ln, w_), W_(ln, w_) + 0.8, eo3)
            slice_plate(ctx, x, y, 140 * clamp(q, 0, 1.1), v / 109019 * fill, clamp(q), AMBER2, None)
            label(ctx, nm, x, y + 200, clamp(q), 26, WHITE, 2)
            label(ctx, val, x, y + 245, clamp(q) * fill, 34, AMBER2, 1)
        off = 1 - P(t, t35 - 0.4, t35)
        ua = P(t, W_(31, "eighteen") - 0.3, W_(31, "eighteen") + 0.2) * off
        chip(ctx, "CLOSE TO 18 OF EVERY ₹100", 250, 330, ua, size=26)
        chip(ctx, "ONE OF THE RICHEST", 250 + 3 * 355, 330, P(t, W_(33, "richest") - 0.3, W_(33, "richest")) * off, size=24, col=BLUEC, tcol=WHITE)
        sk = P(t, W_(34, "smallest") - 0.3, W_(34, "smallest") + 0.2) * off
        if sk > 0:
            arrow(ctx, 250 + 4 * 355 + 120, 380, 250 + 4 * 355 + 12, 540, sk, AMBER2, lw=4, head=14, curve=-0.2)
            label(ctx, "A THIN SLIVER", 250 + 4 * 355 + 70, 350, sk, 24, AMBER2, 3)
        # line 35: not equal
        na = P(t, t35 - 0.3, t35 + 0.3)
        if na > 0:
            strike_p = P(t, W_(35, "equal") - 0.3, W_(35, "equal") + 0.2)
            label(ctx, "EQUAL SLICES", 960, 220, na, 44, WHITE, 3)
            font(ctx, 44, "Black"); w_ = rw(ctx, "EQUAL SLICES") + 40
            strike(ctx, 960 - w_ / 2, 960 + w_ / 2, 205, strike_p)
            qchips(ctx, t, [("MORE PEOPLE", W_(35, "people") - 0.2), ("LOWER INCOMES", W_(35, "incomes") - 0.2), ("BIGGER SLICES", W_(35, "bigger") - 0.2)], 300)
        src_tag(ctx, SRC_I, 1.0)
        ungroup(ctx, pa)
    ctx.restore()
for _k in range(12): ev(L(29) + _k * 0.1, "flip", 0.18)
ev(W_(30, "October") - 0.3, "tick", 0.4); ev(W_(30, "crore") + 0.1, "chime", 0.35)
for _k, (_n, _v, _x, _w) in enumerate(PLATES): ev(W_(PL_LINE[_k], _w) - 0.3, "plate", 0.45)
ev(W_(31, "eighteen") - 0.3, "ding", 0.35); ev(W_(34, "smallest") - 0.2, "pop", 0.3)
ev(W_(35, "equal") - 0.3, "scratch", 0.4)
for _w in ("people", "incomes", "bigger"): ev(W_(35, _w) - 0.2, "pop", 0.4)

# =========================================================== H  the debate (36-39)
def scene_debate(ctx, t):
    t36, t37, t38, t39 = L(36), L(37), L(38), L(39)
    ctx.save(); cam(ctx, t, [(t36 - 0.4, 1.05, 960, 540), (t37, 1.0, 960, 540), (W_(37, "back") + 0.2, 1.05, 700, 540), (t38, 1.0, 960, 540),
                             (LE(38), 1.05, 1220, 540), (t39, 1.0, 960, 540), (LE(39) + 0.4, 1.03, 960, 560)], wob=0.4)
    headline(ctx, "Where the debate comes in", 200, t, t36 - 0.1, 62, WHITE, hi={3}, a=1 - P(t, t39 - 0.3, t39) * 0.0)
    bfade = 1 - 0.8 * P(t, t39 - 0.3, t39 + 0.3)
    ra = P(t, t37 - 0.3, t37 + 0.3) * bfade
    if ra > 0:
        panel(ctx, 140, 290, 760, 560, ra, r=24, accent=BLUEC)
        govt(ctx, 330, 780, 0.8, ra, col=BLUEC); label(ctx, "CENTRE", 330, 830, ra, 22, BLUEC, 3)
        label(ctx, "RICHER STATES", 720, 830, ra, 22, WHITE, 3)
        coin_stack(ctx, 720, 780, 110, 230, ra, AMBER2)
        u = P(t, W_(37, "send") - 0.3, W_(37, "send") + 0.5)
        arrow(ctx, 680, 520, 380, 520, u * ra, AMBER2, lw=14, head=30, curve=-0.25)
        label(ctx, "TAXES SENT", 530, 450, ra * u, 22, AMBER2, 3)
        v = P(t, W_(37, "back") - 0.3, W_(37, "back") + 0.4)
        arrow(ctx, 380, 640, 680, 640, v * ra, hexc("7BD389"), lw=5, head=16, curve=-0.25)
        label(ctx, "SHARE BACK", 530, 720, ra * v, 22, hexc("7BD389"), 3)
        bubble(ctx, 200, 340, 640, 64, ra * P(t, W_(37, "more") - 0.3, W_(37, "more")))
        label(ctx, "WE SEND MORE THAN WE GET BACK", 520, 383, ra * P(t, W_(37, "more") - 0.3, W_(37, "more")), 24, WHITE, 2)
    pa = P(t, t38 - 0.3, t38 + 0.3) * bfade
    if pa > 0:
        panel(ctx, 1020, 290, 760, 560, pa, r=24, accent=AMBER)
        label(ctx, "POORER STATES", 1400, 830, pa, 22, WHITE, 3)
        for k, (kind, w_) in enumerate((("school", "schools"), ("road", "roads"), ("hospital", "hospitals"))):
            q = P(t, W_(38, w_) - 0.3, W_(38, w_) + 0.2, eback)
            x = 1180 + k * 220; y = 620
            ctx.set_source_rgba(1, 1, 1, 0.5 * pa * clamp(q)); ctx.set_line_width(3); ctx.set_dash([10, 8]); rrect(ctx, x - 80, y - 80, 160, 160, 16); ctx.stroke(); ctx.set_dash([])
            svc(ctx, kind, x, y, 100 * clamp(q, 0, 1.1), pa * 0.6, WHITE)
            label(ctx, "TO BUILD", x, y + 130, pa * clamp(q), 20, MUTED, 3)
        bubble(ctx, 1080, 340, 640, 64, pa * P(t, W_(38, "help") - 0.3, W_(38, "help")))
        label(ctx, "WE NEED MORE HELP TO CATCH UP", 1400, 383, pa * P(t, W_(38, "help") - 0.3, W_(38, "help")), 24, WHITE, 2)
    ba = P(t, t39 - 0.3, t39 + 0.3)
    if ba > 0:
        dim(ctx, ba * 0.5)
        recipe_card(ctx, 960, 440, 600, 330, ba, -0.02, "FINANCE COMMISSION", None, ["BALANCE BOTH"], 1)
        pos = 0.5 + 0.28 * math.sin((t - t39) * 1.6) * (1 - P(t, LE(39) - 1.0, LE(39)))
        slider(ctx, 560, 1360, 730, pos, ba, "FAIRNESS TO THOSE WHO PAY", "HELP FOR THOSE WHO NEED IT")
    ctx.restore()
ev(L(36) - 0.2, "riser", 0.35); ev(L(37) - 0.2, "slide", 0.35); ev(W_(37, "send") - 0.2, "coins", 0.45); ev(W_(37, "back") - 0.2, "coins", 0.25)
ev(L(38) - 0.2, "slide", 0.35)
for _w in ("schools", "roads", "hospitals"): ev(W_(38, _w) - 0.3, "pop", 0.35)
ev(L(39) - 0.2, "paper", 0.4); ev(L(39) + 0.4, "slide", 0.3)

# =========================================================== I  other transfers (40-44)
TRAYS = ((330, "TAX SHARE", "THE CAKE", None), (750, "GRANTS FOR VILLAGES AND TOWNS", "₹7.91 LAKH CRORE", "villages"),
         (1170, "DISASTER FUNDS", "₹2.04 LAKH CRORE", "disasters"), (1590, "CENTRAL SCHEMES", "COST SHARED", "schemes"))
TRAY_LINE = (40, 41, 42, 43)
def scene_other(ctx, t):
    t40, t41, t42, t43, t44 = L(40), L(41), L(42), L(43), L(44)
    ctx.save(); cam(ctx, t, [(t40 - 0.4, 1.0, 960, 540), (t41 - 0.3, 1.04, 760, 580), (t41 + 0.6, 1.0, 960, 540), (W_(41, "villages") + 0.3, 1.06, 760, 560), (t42, 1.0, 960, 540), (t43, 1.0, 960, 540),
                             (t44, 1.03, 1100, 540), (W_(44, "while") - 0.2, 1.03, 820, 540), (LE(44) + 0.4, 1.0, 960, 540)], wob=0.4)
    kitchen(ctx)
    headline(ctx, "Not the only transfer", 200, t, t40 - 0.1, 62, WHITE, hi={2}, a=1 - P(t, t41 - 0.3, t41))
    for k, (x, title, sub, w_) in enumerate(TRAYS):
        ln = TRAY_LINE[k]
        t0 = (L(40) - 0.1) if w_ is None else W_(ln, w_) - 0.3
        q = P(t, t0, t0 + 0.5, eback)
        if q <= 0: continue
        base = 760
        ctx.save(); ctx.translate(x, base); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -base)
        if k == 0: slice_plate(ctx, x, base - 90, 170, 0.41, 1.0, AMBER2)
        elif k == 1: tiffin(ctx, x, base, 260)
        elif k == 2: aid_kit(ctx, x, base, 260)
        else: gift_box(ctx, x, base, 260, 1.0, strings=P(t, W_(44, "rules") - 0.4, W_(44, "rules") + 0.8), t=t)
        ctx.restore()
        font(ctx, 24, "Black"); lines_in(ctx, title, x, base + 70, 360, 30, A_(WHITE, clamp(q)))
        label(ctx, sub, x, base + 140 if len(title) > 18 else base + 110, clamp(q) * P(t, t0 + 0.3, t0 + 0.8), 28, AMBER2, 1)
        if k in (1, 2):
            label(ctx, "OVER FIVE YEARS", x, base + 180, clamp(q) * P(t, W_(ln, "years") - 0.3, W_(ln, "years")), 20, MUTED, 3)
    # line 44: rules vs free choice
    ra = P(t, W_(44, "rules") - 0.3, W_(44, "rules") + 0.2)
    if ra > 0:
        chip(ctx, "COMES WITH RULES", 1590, 215, ra, size=28, col=hexc("8B6FD6"), tcol=WHITE)
    fa = P(t, W_(44, "chooses") - 0.4, W_(44, "chooses"))
    if fa > 0:
        chip(ctx, "SPENT AS THE STATE CHOOSES", 330, 380, fa, size=26)
        tick_mark(ctx, 330, 460, 40, fa)
    src_tag(ctx, SRC_M, P(t, W_(41, "villages") - 0.3, W_(41, "villages")))
    ctx.restore()
ev(L(40) - 0.2, "plate", 0.4); ev(W_(41, "villages") - 0.3, "clank", 0.35); ev(W_(42, "disasters") - 0.3, "thud", 0.4); ev(W_(43, "schemes") - 0.3, "box", 0.4)
ev(W_(44, "rules") - 0.3, "twang", 0.35); ev(W_(44, "chooses") - 0.3, "chime", 0.4)

# =========================================================== J  recap (45-48)
def scene_recap(ctx, t):
    t45, t46 = L(45), L(46)
    ctx.save(); cam(ctx, t, [(t45 - 0.4, 1.04, 960, 560), (t46, 1.0, 960, 540), (LE(48) + 0.6, 1.02, 960, 540)], wob=0.3)
    headline(ctx, "Let us put it together", 200, t, t45 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t46 - 0.3, t46))
    cards = (("CENTRE COLLECTS, STATES SPEND", "The biggest taxes are collected by the centre", 46),
             ("41 OF EVERY ₹100", "Set aside for the states by the Finance Commission", 47),
             ("CUT BY A RECIPE", "Population, area, forest, income and contribution to GDP", 48))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=AMBER)
        if k == 0:
            govt(ctx, x - 100, y + 60, 0.55, 1.0, col=BLUEC); govt(ctx, x + 100, y + 60, 0.55, 1.0, col=AMBER)
            arrow(ctx, x - 40, y - 60, x + 40, y - 60, 1.0, AMBER2, lw=4, head=14)
        elif k == 1:
            cake(ctx, x, y - 60, 170, 80, [(0.41, 1, BLUEC, 0), (0, 0.41, AMBER2, 30)], 1.0)
        else:
            recipe_card(ctx, x, y - 40, 340, 230, 1.0, 0.04, "RECIPE", None, ["PEOPLE", "AREA, FOREST", "INCOME, GDP"], 3)
        font(ctx, 28, "Black"); lines_in(ctx, big, x, y + 150, 440, 34, A_(AMBER2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 200 if len(big) < 26 else y + 234, 420, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(45) - 0.3, "riser", 0.35)
for _l in (46, 47, 48): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== K  take-away (49-50)
def scene_take(ctx, t):
    t49, t50 = L(49), L(50)
    ha = P(t, t49 - 0.1, t49 + 0.3) * (1 - P(t, t50 - 0.4, t50))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t49 - 0.5, 1.0, 960, 540), (t50, 1.02, 960, 540)], wob=0.4)
        headline(ctx, "One thing to take with you", 540, t, t49, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t50 - 0.2, t50 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t50 - 0.2, 1.15, 960, 620), (W_(50, "which") + 0.3, 1.0, 960, 560), (LE(50) + 1, 1.04, 960, 560)], wob=0.3)
        group(ctx)
        kitchen(ctx)
        bubble(ctx, 380, 220, 1160, 90, P(t, t50, t50 + 0.4))
        label(ctx, "\"A STATE GOT MORE MONEY FROM THE CENTRE\"", 960, 278, P(t, t50, t50 + 0.4), 32, WHITE, 2)
        items = ((520, "TAX SHARE", "decided"), (960, "GRANT", "grant"), (1400, "SCHEME", "scheme"))
        for k, (x, lab, w_) in enumerate(items):
            q = P(t, W_(50, w_) - 0.3, W_(50, w_) + 0.2, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 760); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -760)
            if k == 0: slice_plate(ctx, x, 660, 140, 0.41, 1.0, AMBER2)
            elif k == 1: tiffin(ctx, x, 770, 250)
            else: gift_box(ctx, x, 770, 250, 1.0, strings=1.0, t=t)
            ctx.restore()
            label(ctx, lab, x, 850, clamp(q), 32, AMBER2 if k == 0 else WHITE, 3)
        ca = P(t, W_(50, "which") - 0.4, W_(50, "which"))
        if ca > 0: chip(ctx, "WHICH SLICE?", 960, 370, ca, size=44, fill=0.9, tcol=INK)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(49) - 0.3, "riser", 0.4); ev(L(50) - 0.1, "whoosh", 0.3); ev(W_(50, "which") - 0.3, "chime", 0.45)
for _w in ("decided", "grant", "scheme"): ev(W_(50, _w) - 0.3, "pop", 0.4)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: Budget at a Glance 2026-27, PIB, 16th Finance Commission. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(50) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(50) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_cake, "knife", 1.0), (L(7) - 0.3, scene_q, "cut", 0.18), (L(9) - 0.6, scene_why, "knife", 1.0),
    (L(16) - 0.6, scene_how, "knife", 1.0), (L(23) - 0.4, scene_recipe, "wipe", 0.55), (L(28) - 0.6, scene_who, "knife", 1.0),
    (L(36) - 0.4, scene_debate, "whip", 0.4), (L(40) - 0.5, scene_other, "knife", 1.0),
    (L(45) - 0.4, scene_recap, "zoom", 0.6), (L(49) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The tax cake"), (L(7), "Three questions"), (L(9), "Why states need a share"),
            (L(16), "How the share is decided"), (L(28), "Who gets how much"), (L(36), "The debate"), (L(40), "Other transfers"),
            (L(45), "Recap"), (L(49), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(50) + 0.5, DUR + 1)]
QSPAN = [(L(9), L(16)), (L(16), L(28)), (L(28), L(36))]
QLAB = ("WHY", "HOW", "WHO")
TRACK_END = L(36)
TRACK_HIDE = [(L(9) - 0.6, L(10) + 0.2), (L(16) - 0.6, L(17) + 0.1), (L(19) - 0.4, L(20) - 0.3), (L(23) - 0.4, L(24) - 0.3), (L(28) - 0.6, L(29) + 0.1), (L(30) - 0.3, L(31) - 0.3)]
LEAKS = [L(3) - 0.6, L(16) - 0.6, L(28) - 0.6, L(45) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(45), L(45) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "twenty"), W_(20, "forty"), W_(30, "one")]
AUD = dict(drops=[L(2) - 0.4, W_(5, "cut") - 0.5, W_(20, "forty") - 0.5, W_(31, "eighteen") - 0.5, W_(44, "rules") - 0.5],
           progB=[(L(16), L(28))], progC=L(36), intro=L(3),
           beat=[(L(11) + 0.4, L(16) - 0.4), (L(24), L(28) - 0.4), (L(31), L(36) - 0.4), (L(46), L(49) - 0.4)],
           bass0=L(3) + 0.4, take=L(49),
           arp=[(L(3) + 0.4, L(7) - 0.4), (L(19), L(23) - 0.4), (LE(50) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(46) + 0.2], outro=LE(50) + 0.9)
