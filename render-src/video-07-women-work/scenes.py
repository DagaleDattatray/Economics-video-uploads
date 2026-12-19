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

from obj7 import *

DIM = hexc("2A3B5C")
def src_plfs(ctx, a): src_tag(ctx, "Source: PLFS 2025, Ministry of Statistics (ages 15+)", a)

def stroke_events(t0, t1, period=1.35, g=0.35):
    x = t0
    while x < t1: ev(x, "row", g); x += period

# =========================================================== A  hook: ten women, ten men (lines 0-2)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    to = wt(2, "outside")
    ctx.save(); cam(ctx, t, [(0, 1.04, 960, 560), (t2, 1.0, 960, 540), (to + 0.7, 1.13, 1130, 470), (t3, 1.1, 1100, 490)], wob=0.6)
    a0 = 1 - P(t, t1 - 0.4, t1 - 0.1)
    if a0 > 0: kwords(ctx, "Why do fewer women do paid work?", W / 2, 230, t, 0.2, 60, WHITE, weight="Black", alpha=a0, hi={3, 4})
    tw = wt(0, "four") - 0.1; tm = wt(1, "eight") - 0.1
    font(ctx, 28, "Bold"); text(ctx, "WOMEN", 400, 450, A_(WOMC, P(t, 0.4, 0.9)), align="right", spacing=4)
    figure_row(ctx, 520, 500, 10, 96, 52, t, 0.4, 4, WOMC, DIM, 1.0, female=True, lit_t=tw)
    odometer(ctx, "4", 1560, 470, 120, A_(WOMC, 1), P(t, tw, tw + 0.9)); font(ctx, 34, "Black"); text(ctx, "IN 10", 1610, 470, A_(WHITE, P(t, tw + 0.3, tw + 0.7)))
    if t > t1 - 0.4:
        text(ctx, "MEN", 400, 760, A_(MANC, P(t, t1 - 0.3, t1 + 0.2)), align="right", spacing=4)
        figure_row(ctx, 520, 810, 10, 96, 52, t, t1 - 0.3, 8, MANC, DIM, 1.0, female=False, lit_t=tm)
        odometer(ctx, "8", 1560, 780, 120, A_(MANC, 1), P(t, tm, tm + 0.9)); font(ctx, 34, "Black"); text(ctx, "IN 10", 1610, 780, A_(WHITE, P(t, tm + 0.3, tm + 0.7)))
    # the six women outside the count
    q = P(t, to - 0.1, to + 0.6, eo5)
    if q > 0:
        x0, x1 = 520 + 4 * 96 - 50, 520 + 9 * 96 + 50
        ctx.set_source_rgba(*CORAL[:3], 0.9 * q); ctx.set_line_width(4); ctx.set_dash([18, 12], (t * 40) % 30)
        rrect(ctx, x0, 360, (x1 - x0) * q, 170, 24); ctx.stroke(); ctx.set_dash([])
        chip(ctx, "OUTSIDE THE JOBS COUNT", (x0 + x1) / 2, 330, P(t, to + 0.2, to + 0.6), col=CORAL, size=26, tcol=WHITE)
    tc = wt(2, "changes")
    chip(ctx, "HOW BIG CAN THE ECONOMY GET?", 1000, 640, P(t, tc, tc + 0.4), size=26)
    ctx.restore()
    src_plfs(ctx, P(t, 1.0, 1.6) * (1 - P(t, t3 - 0.4, t3)))
for _k in range(10): ev(0.4 + _k * 0.08, "tick", 0.18)
ev(wt(0, "four") - 0.1, "chime", 0.5); ev(L(1) - 0.3, "whoosh", 0.4); ev(wt(1, "eight") - 0.1, "chime", 0.5)
ev(wt(2, "outside") - 0.1, "draw", 0.6); boom_at(wt(2, "outside") + 0.4, 0.4, 0.5); ev(wt(2, "changes"), "pop", 0.5)

# =========================================================== B  the name (lines 3-5)
def scene_name(ctx, t):
    t3, t4, t5, t6 = L(3), L(4), L(5), L(6)
    ts = wt(5, "simple")
    ctx.save(); cam(ctx, t, [(t3 - 0.3, 0.94, 960, 540), (t5, 1.04, 960, 520), (t6, 1.08, 960, 520)], wob=0.5)
    p = P(t, t3 - 0.2, t3 + 0.6, eo5); fade = 1 - P(t, ts - 0.3, ts + 0.1)
    if p > 0 and fade > 0:
        ctx.save(); ctx.translate(0, (1 - p) * 140)
        panel(ctx, 360, 280, 1200, 480, p * fade, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, "THE NAME ECONOMISTS USE", 420, 340, A_(AMBER2, p * fade), spacing=5)
        tl = wt(4, "labour") - 0.1
        kwords(ctx, "Labour force", 960, 470, t, tl, 92, WHITE, weight="Black", alpha=fade)
        kwords(ctx, "participation rate", 960, 580, t, tl + 0.35, 92, AMBER2, weight="Black", alpha=fade)
        font(ctx, 26, "Medium"); text(ctx, "noun  ·  how many people of working age are in the jobs count", 960, 680, A_(MUTED, P(t, tl + 0.8, tl + 1.3) * fade), align="center")
        ctx.restore()
        st = wt(5, "technical")
        stamp(ctx, "SOUNDS TECHNICAL", 1400, 300, t, st, size=34, col=CORAL, rot=0.07) if t < ts - 0.3 else None
    if t > ts - 0.3:
        a = P(t, ts - 0.2, ts + 0.3)
        kwords(ctx, "Who is in the", W / 2, 470, t, ts - 0.1, 104, WHITE, weight="Black")
        kwords(ctx, "jobs count?", W / 2, 600, t, ts + 0.15, 104, AMBER2, weight="Black")
        qchips(ctx, t, [("HOW MANY", ts + 0.6), ("HOW INDIA COMPARES", ts + 0.8), ("WHY", ts + 1.0)], 760)
    ctx.restore()
ev(L(3) - 0.2, "paper", 0.6); ev(wt(4, "labour") - 0.1, "swish", 0.5); ev(wt(5, "technical"), "stamp", 0.5)
ev(wt(5, "simple") - 0.2, "whoosh", 0.5)
for _k in range(3): ev(wt(5, "simple") + 0.6 + 0.2 * _k, "pop", 0.45)

# =========================================================== C  definition with ten people (lines 6-9)
OUTS = [(6, "book", False, "STUDENT"), (7, "cane", False, "RETIRED"), (8, "home", True, "HOME FULL TIME"), (9, "book", True, "STUDENT")]
def scene_define(ctx, t):
    t6, t7, t8, t9, t10 = L(6), L(7), L(8), L(9), L(10)
    tk, tl = wt(7, "working"), wt(7, "looking")
    ctx.save(); cam(ctx, t, [(t6 - 0.3, 1.0, 960, 540), (t8 - 0.2, 1.0, 960, 540), (t8 + 0.6, 1.06, 760, 520), (t9, 1.06, 760, 520), (t9 + 0.8, 1.0, 960, 540)], wob=0.5)
    base = 760; xs = [300 + k * 146 for k in range(10)]
    gen = [True, False, True, False, False, True, False, False, True, True]
    out_p = P(t, wt(9, "student") - 0.2, wt(9, "home") + 0.6, eio)
    for k, x in enumerate(xs):
        p = P(t, t6 + k * 0.06, t6 + k * 0.06 + 0.4, eback)
        if p <= 0: continue
        prop = None; col = WHITE
        if k < 4 and t > tk: prop = "case"; col = mixc(WHITE, GREEN, P(t, tk + k * 0.1, tk + k * 0.1 + 0.3))
        if k in (4, 5) and t > tl: prop = "glass"; col = mixc(WHITE, TEAL, P(t, tl + (k - 4) * 0.1, tl + (k - 4) * 0.1 + 0.3))
        dx = 0
        for (j, pr, fem, lab) in OUTS:
            if j == k:
                prop = pr if t > wt(9, "student") - 0.4 else None
                col = mixc(WHITE, MUTED, out_p); dx = 120 * out_p
        ctx.save(); ctx.translate(x + dx, base); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-(x + dx), -base)
        figure(ctx, x + dx, base, 62, col, 1.0, female=gen[k], prop=prop); ctx.restore()
    # bracket: everyone aged 15 and above
    bp_ = P(t, t6 + 0.5, t6 + 1.2)
    if bp_ > 0:
        ctx.set_source_rgba(*MUTED[:3], bp_); ctx.set_line_width(3)
        ctx.move_to(240, 820); ctx.line_to(240, 840); ctx.line_to(240 + 1460 * bp_, 840); ctx.stroke()
        font(ctx, 24, "Bold"); text(ctx, "EVERYONE AGED 15 AND ABOVE", 960, 880, A_(MUTED, bp_), align="center", spacing=3)
    chip(ctx, "WORKING", 300 + 1.5 * 146, 560, P(t, tk, tk + 0.4), col=GREEN, size=24, tcol=WHITE)
    chip(ctx, "LOOKING FOR WORK", 300 + 4.5 * 146, 560, P(t, tl, tl + 0.4), col=TEAL, size=24, tcol=WHITE)
    # ring around the labour force
    rp = P(t, wt(8, "share") - 0.5, wt(8, "share") + 0.3, eo5)
    if rp > 0:
        ctx.set_source_rgba(*AMBER[:3], 0.12 * rp); rrect(ctx, 220, 500, 900 * rp, 300, 40); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], rp); ctx.set_line_width(5); rrect(ctx, 220, 500, 900 * rp, 300, 40); ctx.stroke()
        font(ctx, 30, "Black"); text(ctx, "LABOUR FORCE", 670, 470, A_(AMBER2, rp), align="center", spacing=4)
        q = P(t, wt(8, "share") + 0.2, wt(8, "share") + 0.8, eback)
        if q > 0:
            font(ctx, 64, "Black"); text(ctx, "6 of 10 = 60%", 670, 330, A_(WHITE, clamp(q)), align="center", shadow=1)
            example_tag(ctx, clamp(q), x=920, y=250)
    # those outside the count
    if out_p > 0:
        x0 = xs[6] - 70 + 120
        ctx.set_source_rgba(*SLATE[:3], 0.2 * out_p); rrect(ctx, x0, 500, 640, 300, 40); ctx.fill()
        ctx.set_source_rgba(*MUTED[:3], 0.8 * out_p); ctx.set_line_width(3); ctx.set_dash([14, 10]); rrect(ctx, x0, 500, 640, 300, 40); ctx.stroke(); ctx.set_dash([])
        font(ctx, 28, "Black"); text(ctx, "OUTSIDE THE COUNT", x0 + 320, 470, A_(MUTED, out_p), align="center", spacing=4)
        for (j, pr, fem, lab), w0 in zip(OUTS[:3], ("student", "retired", "home")):
            lp = P(t, wt(9, w0), wt(9, w0) + 0.3)
            font(ctx, 18, "Bold"); text(ctx, lab, xs[j] + 120, 530 if j % 2 == 0 else 552, A_(WHITE, lp), align="center", spacing=1)
    ctx.restore()
for _k in range(10): ev(L(6) + _k * 0.06, "pop", 0.22)
ev(wt(7, "working"), "ding", 0.4); ev(wt(7, "looking"), "ding", 0.4); ev(wt(8, "share") - 0.5, "draw", 0.6)
ev(wt(8, "share") + 0.2, "pop", 0.6); ev(wt(9, "student") - 0.2, "slide", 0.5)

# =========================================================== D  the rowing boat (lines 10-15)
def boat_state(t):
    t13, t14, t15 = L(13), L(14), L(15)
    top = mix(0, 3, P(t, wt(13, "oar") - 0.6, wt(13, "oar") + 0.6)) + mix(0, 5, P(t, wt(14, "almost"), LE(14), eio))
    bot = mix(0, 3, P(t, wt(13, "oar") - 0.4, wt(13, "oar") + 0.8)) + mix(0, 1, P(t, wt(15, "women"), wt(15, "women") + 0.6))
    return top, bot

def scene_boat(ctx, t):
    t10, t11, t12, t13, t14, t15, t16 = [L(i) for i in range(10, 17)]
    top, bot = boat_state(t)
    speed = (top + bot) / 20
    ctx.save(); cam(ctx, t, [(t10 - 0.3, 0.86, 960, 560), (t12, 1.0, 960, 560), (t14 - 0.2, 1.0, 960, 560), (t14 + 0.6, 1.1, 960, 480), (t15 - 0.1, 1.1, 960, 480),
                             (t15 + 0.6, 1.1, 960, 640), (t16 - 0.8, 1.1, 960, 640), (t16, 1.04, 960, 560)], wob=0.8)
    water_plane(ctx, -200, 120, W + 400, 900, t, speed, 1.0)
    bx = mix(-1100, 960, P(t, t11 - 0.3, t11 + 1.6, eo5))
    rowboat_top(ctx, bx, 570, 1300, 10, t, top, bot, 1.0, speed=speed, seat_p=P(t, wt(12, "seat") - 0.5, wt(12, "seat") + 0.6))
    ctx.restore()
    if t > t14 - 0.2:
        a = P(t, wt(14, "almost"), wt(14, "almost") + 0.5)
        font(ctx, 30, "Black"); text(ctx, "MEN'S SIDE", 90, 262, A_(MANC, a), spacing=4)
        odometer(ctx, "8", 1620, 270, 92, A_(MANC, 1), P(t, wt(14, "almost"), wt(14, "almost") + 0.8)); font(ctx, 30, "Black"); text(ctx, "OARS IN 10", 1670, 270, A_(WHITE, a))
    if t > t15 - 0.2:
        a = P(t, wt(15, "women") - 0.2, wt(15, "women") + 0.3)
        font(ctx, 30, "Black"); text(ctx, "WOMEN'S SIDE", 90, 872, A_(WOMC, a), spacing=4)
        odometer(ctx, "4", 1620, 880, 92, A_(WOMC, 1), P(t, wt(15, "women"), wt(15, "women") + 0.8)); font(ctx, 30, "Black"); text(ctx, "OARS IN 10", 1670, 880, A_(WHITE, a))
        tr = wt(15, "resting")
        callout(ctx, t, tr, 1250, 600, 1330, 720, "RESTING", col=CORAL, size=26)
    if t < t13:
        a = P(t, t11, t11 + 0.5) * (1 - P(t, t13 - 0.4, t13))
        kwords(ctx, "The economy as a rowing boat", W / 2, 210, t, t11 + 0.1, 58, WHITE, weight="Black", alpha=a, hi={4, 5})
        chip(ctx, "ONE SEAT FOR EVERY PERSON OF WORKING AGE", W / 2, 940, P(t, wt(12, "seat"), wt(12, "seat") + 0.4) * a, size=26)
    if t13 <= t < t14:
        a = P(t, wt(13, "faster") - 0.2, wt(13, "faster") + 0.3) * (1 - P(t, t14 - 0.3, t14))
        chip(ctx, "MORE OARS IN THE WATER = A FASTER BOAT", W / 2, 940, a, size=26)
    example_tag(ctx, P(t, t11, t11 + 0.5) * (1 - P(t, t16 - 0.5, t16)))
    meter(ctx, 80, 1010 - 70, 300, speed, P(t, t13, t13 + 0.5) * (1 - P(t, t16 - 0.5, t16)), col=AMBER, label="BOAT SPEED")
ev(L(10) - 0.2, "waves", 0.5); ev(L(11) - 0.3, "whoosh", 0.4); ev(wt(12, "seat") - 0.3, "steps", 0.4)
ev(wt(13, "oar") - 0.5, "splash", 0.6); stroke_events(wt(13, "oar"), L(16), 1.25, 0.3)
ev(wt(14, "almost"), "splash", 0.7); ev(wt(15, "women"), "splash", 0.5); ev(wt(15, "resting"), "error", 0.3)

# =========================================================== E  the trend (lines 16-21)
TREND = [("2017-18", 23.3), ("2018-19", 24.5), ("2019-20", 30.0), ("2020-21", 32.5), ("2021-22", 32.8), ("2022-23", 37.0), ("2023-24", 41.7), ("2025", 40.0)]
def scene_trend(ctx, t):
    t16, t17, t18, t19, t20, t21, t22 = [L(i) for i in range(16, 23)]
    t3a = wt(17, "three") - 0.2; tn = wt(18, "nearly")
    ctx.save(); cam(ctx, t, [(t16 - 0.3, 1.0, 960, 540), (t17, 1.1, 640, 600), (t18, 1.1, 640, 600), (tn + 0.4, 1.0, 960, 540), (t20, 1.0, 960, 540), (t20 + 0.6, 1.1, 1300, 560), (t22, 1.08, 1280, 560)], wob=0.5)
    base = 860; x0 = 230; bw = 150; gap = 46; k_ = 10.0
    ax = P(t, t16 - 0.2, t16 + 0.8)
    ctx.set_source_rgba(*SLATE[:3], ax); ctx.rectangle(x0 - 40, base, (8 * (bw + gap) + 40) * ax, 4); ctx.fill()
    for g in (10, 20, 30, 40):
        ctx.set_source_rgba(1, 1, 1, 0.06 * ax); ctx.rectangle(x0 - 40, base - g * k_, 8 * (bw + gap) + 40, 2); ctx.fill()
        font(ctx, 20, "Bold"); text(ctx, str(g), x0 - 60, base - g * k_ + 7, A_(MUTED, ax), align="right")
    starts = [t3a] + [mix(L(18) - 0.2, tn + 0.2, k / 5) for k in range(6)] + [wt(20, "forty") - 0.3]
    for k, ((yr, v), ts) in enumerate(zip(TREND, starts)):
        x = x0 + k * (bw + gap)
        p = P(t, ts, ts + 0.8, eo5)
        font(ctx, 22, "Bold"); text(ctx, yr, x + bw / 2, base + 40, A_(MUTED if k < 7 else AMBER2, P(t, ts - 0.3, ts)), align="center")
        if p <= 0: continue
        h = v * k_ * p; new = k == 7
        col = mixc(SLATE, WOMC, P(t, ts, ts + 0.5)) if not new else hexc("C98B2E")
        ctx.set_source_rgba(*col[:3], 1); rrect(ctx, x, base - h, bw, h, 10); ctx.fill()
        if new:   # hatched: new survey design
            ctx.save(); rrect(ctx, x, base - h, bw, h, 10); ctx.clip(); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(6)
            for j in range(-10, 20): ctx.move_to(x + j * 26, base); ctx.line_to(x + j * 26 + 200, base - 200 * 3); ctx.stroke()
            ctx.restore()
        lab = f"{v:.0f}" if k not in (0, 6) else ("23" if k == 0 else "42")
        if k in (0, 6, 7): odometer(ctx, lab, x + bw / 2, base - h - 24, 56, A_(WHITE, 1), P(t, ts + 0.2, ts + 1.0))
        else:
            font(ctx, 30, "Black"); text(ctx, lab, x + bw / 2, base - h - 20, A_(WHITE, P(t, ts + 0.4, ts + 0.8)), align="center")
    # doubled
    td = wt(19, "doubled") - 0.4
    q = P(t, td, td + 0.6)
    if q > 0:
        xa = x0 + bw / 2; ya = base - 23.3 * k_ - 80; xb = x0 + 6 * (bw + gap) + bw / 2; yb = base - 41.7 * k_ - 90
        arrow(ctx, xa, ya, xb, yb, q, AMBER2, lw=6, head=22, curve=-0.25)
        ctx.save(); ctx.translate(700, 360); SC(ctx, clamp(P(t, td + 0.4, td + 0.8, eback), 0, 1.2))
        ctx.set_source_rgba(*AMBER[:3], 1); ctx.arc(0, 0, 70, 0, 6.283); ctx.fill()
        font(ctx, 64, "Black"); text(ctx, "x2", 0, 24, INK, align="center"); ctx.restore()
        font(ctx, 24, "Bold"); text(ctx, "IN SIX YEARS", 700, 462, A_(AMBER2, P(t, td + 0.6, td + 1.0)), align="center", spacing=3)
    # the 2025 survey changed its design
    tdz = wt(21, "design") - 0.3
    dq = P(t, wt(20, "forty") - 0.5, wt(20, "forty") + 0.2)
    if dq > 0:
        xd = x0 + 7 * (bw + gap) - gap / 2
        ctx.set_source_rgba(*AMBER2[:3], 0.8 * dq); ctx.set_line_width(3); ctx.set_dash([12, 10]); ctx.move_to(xd, base + 10); ctx.line_to(xd, base - (base - 300) * dq); ctx.stroke(); ctx.set_dash([])
        chip(ctx, "NEW SURVEY DESIGN", xd + 100, 330, P(t, tdz, tdz + 0.4), size=24)
        stamp(ctx, "COMPARE WITH CARE", 1450, 250, t, wt(21, "compared") - 0.2, size=36, col=CORAL, rot=-0.06)
    ctx.restore()
    kwords(ctx, "Women in the labour force, per 100", 960, 240, t, t16, 48, WHITE, weight="Black", alpha=1 - P(t, t20, t20 + 0.4), hi={4, 5})
    src_tag(ctx, "Source: PLFS annual reports, Ministry of Statistics (July to June years; 2025 is a calendar year)", P(t, t16, t16 + 0.6))
ev(L(16) - 0.2, "draw", 0.5); ev(wt(17, "three") - 0.2, "rise", 0.6)
for _k in range(6): ev(mix(L(18) - 0.2, wt(18, "nearly") + 0.2, _k / 5), "pop", 0.4)
ev(wt(19, "doubled") - 0.4, "riser", 0.4); boom_at(wt(19, "doubled"), 0.5, 0.6); ev(wt(20, "forty") - 0.3, "rise", 0.5)
ev(wt(21, "design") - 0.3, "pop", 0.5); ev(wt(21, "compared") - 0.2, "stamp", 0.6)

# =========================================================== F  villages and cities (lines 22-25)
def scene_place(ctx, t):
    t22, t23, t24, t25, t26 = [L(i) for i in range(22, 27)]
    ctx.save(); cam(ctx, t, [(t22 - 0.3, 1.0, 960, 540), (t23, 1.12, 560, 560), (t24 - 0.2, 1.12, 560, 560), (t24 + 0.5, 1.12, 1360, 560), (t25 - 0.2, 1.12, 1360, 560), (t25 + 0.6, 1.0, 960, 540)], wob=0.6)
    a = P(t, t22 - 0.2, t22 + 0.5)
    base = 720
    # village
    field(ctx, 140, 740, 760, 150, t, a * 0.9)
    for k, cx in enumerate((300, 520, 740)): cottage(ctx, cx, base, 70, a, lit=0.6)
    for k, cx in enumerate((250, 430, 610, 790)): figure(ctx, cx, 900, 30, WOMC if k < 2 or t < t23 else mixc(WOMC, WOMC, 1), a, female=True)
    font(ctx, 30, "Black"); text(ctx, "VILLAGES", 520, 240, A_(WHITE, a), align="center", spacing=6)
    # city
    for k, (x, w_, h_) in enumerate(((1060, 120, 240), (1200, 150, 280), (1370, 110, 220), (1500, 160, 260), (1680, 120, 230))):
        tower(ctx, x, base + 40, w_, h_, a, lit=0.7, t=t)
    font(ctx, 30, "Black"); text(ctx, "CITIES", 1400, 240, A_(WHITE, a), align="center", spacing=6)
    ctx.set_source_rgba(*SLATE[:3], 0.7 * a); ctx.rectangle(W / 2 - 2, 260, 4, 640); ctx.fill()
    # tubes that fill to the share
    for cx, v, ts, col in ((520, 46, wt(23, "forty") - 0.2, WOMC), (1400, 28, wt(24, "twenty") - 0.2, MANC)):
        q = P(t, ts, ts + 1.0, eo5)
        if q <= 0: continue
        panel(ctx, cx - 190, 270, 380, 190, clamp(q * 2), r=20)
        odometer(ctx, str(v), cx - 40, 400, 110, A_(col, 1), q)
        font(ctx, 26, "Bold"); text(ctx, "IN 100", cx + 80, 372, A_(WHITE, q), align="left"); text(ctx, "WOMEN", cx + 80, 404, A_(MUTED, q), align="left")
        meter(ctx, cx - 150, 432, 300, v / 100 * q, clamp(q * 2), col=col)
    tr = wt(25, "surprises") - 0.2
    if t > tr:
        p = P(t, tr, tr + 0.4, eback)
        ctx.save(); ctx.translate(960, 600); SC(ctx, clamp(p, 0, 1.2)); ctx.set_source_rgba(*AMBER[:3], 1); ctx.arc(0, 0, 70, 0, 6.283); ctx.fill()
        font(ctx, 96, "Black"); text(ctx, "?", 0, 34, INK, align="center"); ctx.restore()
        chip(ctx, "WE EXPECT CITIES TO BE HIGHER", 960, 940, P(t, tr + 0.4, tr + 0.8), size=26)
    ctx.restore()
    src_plfs(ctx, P(t, t22, t22 + 0.6))
ev(L(22) - 0.2, "wind", 0.4); ev(wt(23, "forty") - 0.2, "fill", 0.5); ev(wt(24, "twenty") - 0.2, "fill", 0.5); ev(wt(25, "surprises") - 0.2, "pop", 0.7)

# =========================================================== G  what kind of work (lines 26-29)
def people_grid(ctx, x, y, cell, groups, p, a=1.0, cols=10, gap=8, hi=None):
    """100 women pictograms in a grid, coloured by groups [(n, col)] in order. hi: group index to glow"""
    k = 0
    for gi, (n, col) in enumerate(groups):
        for _ in range(n):
            q = clamp((p[gi] * 130 - (k - sum(g[0] for g in groups[:gi]))) / 30) if isinstance(p, list) else 1
            i, j = k % cols, k // cols
            cx = x + i * (cell + gap) + cell / 2; cy = y + j * (cell + gap) + cell
            c = mixc(DIM, col, q)
            if hi is not None and gi == hi: glow(ctx, cx, cy - cell * 0.5, cell, col, 0.18 * a)
            figure(ctx, cx, cy, cell * 0.44, c, a, female=True)
            k += 1

def scene_kind(ctx, t):
    t26, t27, t28, t29, t30 = [L(i) for i in range(26, 31)]
    tt = wt(27, "two") - 0.3; te = wt(29, "eighteen") - 0.3
    ctx.save(); cam(ctx, t, [(t26 - 0.3, 1.0, 960, 540), (t28, 1.0, 960, 540), (t28 + 0.6, 1.06, 1100, 520), (t29, 1.06, 1100, 520), (te + 0.5, 1.06, 1000, 560), (t30, 1.06, 1000, 560)], wob=0.5)
    p_self = P(t, tt, tt + 1.4); p_reg = P(t, te, te + 0.9); p_cas = P(t, te + 0.7, te + 1.4)
    people_grid(ctx, 260, 300, 52, [(64, WOMC), (18, TEAL), (18, hexc("8C7BD6"))], [p_self, p_reg, p_cas], 1.0, hi=1 if t > te else None)
    font(ctx, 22, "Bold"); text(ctx, "100 WORKING WOMEN", 260 + 5 * 60 - 4, 920, A_(MUTED, P(t, t26, t26 + 0.5)), align="center", spacing=3)
    xl = 1000
    if p_self > 0:
        odometer(ctx, "64", xl + 90, 400, 110, A_(WOMC, 1), p_self); font(ctx, 28, "Black"); text(ctx, "SELF-EMPLOYED", xl + 190, 380, A_(WHITE, p_self)); font(ctx, 24, "Bold"); text(ctx, "nearly two thirds", xl + 190, 414, A_(MUTED, p_self))
    tf = wt(28, "farms") - 0.3; tb = wt(28, "businesses") - 0.3
    if t > tf:
        q = P(t, tf, tf + 0.5, eback); field(ctx, xl + 190, 450, 280, 120, t, clamp(q)); font(ctx, 22, "Bold"); text(ctx, "FAMILY FARM", xl + 330, 600, A_(WHITE, clamp(q)), align="center", spacing=2)
    if t > tb:
        q = clamp(P(t, tb, tb + 0.5, eback))
        panel(ctx, xl + 510, 450, 260, 120, q, r=14)
        ctx.set_source_rgba(*CORAL[:3], q)
        for s_ in range(0, 6, 2): ctx.rectangle(xl + 520 + s_ * 40, 450, 40, 24)
        ctx.fill()
        ctx.set_source_rgba(*AMBER2[:3], q); rrect(ctx, xl + 560, 500, 70, 60, 6); ctx.fill(); ctx.set_source_rgba(*TEAL[:3], q); rrect(ctx, xl + 660, 500, 70, 60, 6); ctx.fill()
        font(ctx, 22, "Bold"); text(ctx, "FAMILY BUSINESS", xl + 640, 600, A_(WHITE, q), align="center", spacing=2)
    if p_reg > 0:
        odometer(ctx, "18", xl + 90, 720, 110, A_(TEAL, 1), p_reg); font(ctx, 28, "Black"); text(ctx, "REGULAR SALARY", xl + 190, 700, A_(WHITE, p_reg)); font(ctx, 24, "Bold"); text(ctx, "a monthly pay cheque", xl + 190, 734, A_(MUTED, p_reg))
    if p_cas > 0:
        font(ctx, 54, "Black"); text(ctx, "18", xl + 90, 850, A_(hexc("8C7BD6"), p_cas), align="center"); font(ctx, 26, "Black"); text(ctx, "CASUAL WORK", xl + 190, 840, A_(WHITE, p_cas * 0.85)); font(ctx, 22, "Bold"); text(ctx, "paid by the day", xl + 190, 872, A_(MUTED, p_cas))
    ctx.restore()
    kwords(ctx, "What kind of work is it?", 960, 230, t, t26 - 0.1, 56, WHITE, weight="Black", hi={1, 2}, alpha=1 - P(t, t28, t28 + 0.4))
    src_tag(ctx, "Source: PLFS 2025, Ministry of Statistics (women 15+ who work, usual status)", P(t, t26, t26 + 0.6))
ev(wt(27, "two") - 0.3, "cascade", 0.5); ev(wt(28, "farms") - 0.3, "pop", 0.5); ev(wt(28, "businesses") - 0.3, "pop", 0.5)
ev(wt(29, "eighteen") - 0.3, "cascade", 0.5); boom_at(wt(29, "eighteen") + 0.3, 0.3, 0.4)

# =========================================================== H  other countries (lines 30-36)
BOARD = [("VIETNAM", "vn", 69, (33, "vietnam")), ("CHINA", "cn", 59, (33, "china")), ("UNITED STATES", "us", 56, (33, "united")),
         ("BANGLADESH", "bd", 39, (34, "bangladesh")), ("INDIA", "in", 32, (32, "india"))]
def scene_compare(ctx, t):
    t30, t31, t35, t36, t37 = L(30), L(31), L(35), L(36), L(37)
    ctx.save(); cam(ctx, t, [(t30 - 0.3, 1.0, 960, 540), (t31, 1.0, 960, 560), (t35 - 0.3, 1.0, 960, 560), (t35 + 0.6, 1.0, 960, 540), (t37, 1.02, 960, 540)], wob=0.5)
    if t < t31 + 0.4: kwords(ctx, "How does India compare?", W / 2, 520, t, t30, 84, WHITE, weight="Black", hi={3}, alpha=1 - P(t, t31 - 0.1, t31 + 0.3))
    bp_ = P(t, t31 - 0.1, t31 + 0.6, eo5)
    if bp_ > 0:
        bm = P(t, t35 - 0.3, t35 + 0.5, eio); bx = 160; by = 250
        ctx.save(); ctx.translate(mix(160, 50, bm), mix(250, 300, bm)); SC(ctx, 1 - 0.2 * bm); ctx.translate(-160, -250)
        ctx.set_source_rgba(*hexc("0A1222")[:3], 0.95 * bp_); rrect(ctx, bx, by, 1180, 620, 24); ctx.fill()
        ctx.set_source_rgba(*SLATE[:3], bp_); ctx.set_line_width(3); rrect(ctx, bx, by, 1180, 620, 24); ctx.stroke()
        font(ctx, 24, "Bold"); text(ctx, "WOMEN IN THE LABOUR FORCE, PER 100 (2025)", bx + 40, by + 54, A_(AMBER2, bp_), spacing=3)
        chip(ctx, "ILO: ONE METHOD FOR EVERY COUNTRY", bx + 960, by - 30, P(t, wt(31, "one") - 0.2, wt(31, "one") + 0.3), size=20)
        for k, (nm, code, v, (li, w0)) in enumerate(BOARD):
            ts = wt(li, w0) - 0.1; y = by + 120 + k * 96; q = P(t, ts, ts + 0.5)
            ind = code == "in"
            if ind and q > 0: ctx.set_source_rgba(*AMBER[:3], 0.14 * q); rrect(ctx, bx + 20, y - 10, 1140, 86, 14); ctx.fill()
            flag_circle(ctx, code, bx + 70, y + 33, 26, q)
            flap_text(ctx, nm.ljust(13), bx + 120, y, 30, 66, 4, t, ts, a=bp_, col=AMBER2 if ind else WHITE, seed=k)
            mq = P(t, ts + 0.4, ts + 1.2, eo5)
            ctx.set_source_rgba(1, 1, 1, 0.07 * bp_); rrect(ctx, bx + 600, y + 22, 420, 24, 12); ctx.fill()
            ctx.set_source_rgba(*(WOMC if ind else MANC)[:3], bp_); rrect(ctx, bx + 600, y + 22, max(24, 420 * v / 75 * mq), 24, 12); ctx.fill()
            if mq > 0: odometer(ctx, str(v), bx + 1100, y + 52, 54, A_(WHITE, 1), mq)
        ctx.restore()
    # two methods, same order
    sq = P(t, t35 - 0.1, t35 + 0.6, eo5)
    if sq > 0:
        x = 1070 + (1 - sq) * 300
        panel(ctx, x, 250, 640, 620, sq, r=24, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, "INDIA, TWO WAYS OF COUNTING", x + 310, 310, A_(AMBER2, sq), align="center", spacing=2)
        for k, (lab, sub, v, col) in enumerate((("40", "INDIA'S OWN SURVEY", 40, WOMC), ("32", "ILO ESTIMATE", 32, MANC))):
            yy = 420 + k * 170
            font(ctx, 96, "Black"); text(ctx, lab, x + 140, yy + 30, A_(col, sq), align="center", shadow=sq)
            font(ctx, 26, "Bold"); text(ctx, sub, x + 230, yy, A_(WHITE, sq)); font(ctx, 20, "Medium"); text(ctx, ("PLFS, Jan to Dec 2025" if k == 0 else "modelled, same method for all"), x + 230, yy + 34, A_(MUTED, sq))
        chip(ctx, "DIFFERENT METHODS", x + 310, 790, P(t, wt(35, "different") - 0.2, wt(35, "different") + 0.3), col=CORAL, size=24, tcol=WHITE)
        ts_ = wt(36, "same") - 0.2
        if t > ts_:
            tick_mark(ctx, x + 520, 790, 40, P(t, ts_ + 0.2, ts_ + 0.6), GREEN)
            chip(ctx, "SAME ORDER", x + 310, 850, P(t, ts_, ts_ + 0.4), col=GREEN, size=24, tcol=WHITE)
    ctx.restore()
    src_tag(ctx, "Source: ILO modelled estimates via World Bank (updated 2026); PLFS 2025", P(t, t31, t31 + 0.6))
ev(L(30) - 0.2, "whoosh", 0.4); ev(L(31) - 0.1, "clunk", 0.5)
for _nm, _c, _v, (_li, _w) in BOARD: ev(wt(_li, _w) - 0.1, "flap", 0.5)
ev(L(35) - 0.1, "slide", 0.5); ev(wt(36, "same") - 0.2, "ding", 0.5)

# =========================================================== I  why are oars resting (lines 37-38) + time (39-43)
REASONS = [("1", "TIME", (38, "time")), ("2", "DISTANCE", (46, "distance")), ("3", "A PATTERN", (48, "pattern"))]
def reason_bar(ctx, t, upto, a=1.0, y=930):
    """three reason chips along the bottom: the current one glows"""
    if a <= 0: return
    xs = [W / 2 - 330, W / 2, W / 2 + 330]
    for k, ((n, lab, (li, w0)), x) in enumerate(zip(REASONS, xs)):
        ts = wt(li, w0) - 0.2; on = t >= ts
        cur = on and (k == len(REASONS) - 1 or t < wt(*REASONS[k + 1][2]) - 0.2)
        if k > upto: continue
        col = AMBER if cur else (SLATE if not on else hexc("5A6E92"))
        chip(ctx, f"{n}  {lab}", x, y, a, col=col, size=24, fill=0.3 if cur else 0.12, tcol=WHITE if cur else MUTED)

def scene_why(ctx, t):
    t37, t38, t39 = L(37), L(38), L(39)
    ctx.save(); cam(ctx, t, [(t37 - 0.3, 0.9, 960, 560), (t38, 1.0, 960, 560), (t39, 1.04, 960, 520)], wob=0.6)
    water_plane(ctx, 160, 300, 1600, 520, t, 0.2, 1.0)
    rowboat_top(ctx, 960, 560, 1100, 10, t, 8, 4, 1.0, speed=0.6)
    ctx.restore()
    kwords(ctx, "Why are so many oars resting?", W / 2, 220, t, t37, 62, WHITE, weight="Black", hi={4, 5})
    reason_bar(ctx, t, 2, P(t, t38 - 0.3, t38 + 0.2))
ev(L(37) - 0.2, "waves", 0.4); ev(wt(38, "time") - 0.2, "pop", 0.6)

def scene_time(ctx, t):
    t39, t40, t41, t42, t43, t44 = [L(i) for i in range(39, 45)]
    ta, tb = wt(41, "two") - 0.2, wt(42, "eighty") - 0.2
    split = P(t, ta - 0.6, ta + 0.2, eio)
    ctx.save(); cam(ctx, t, [(t39 - 0.3, 1.0, 960, 540), (t40, 1.0, 960, 540), (ta, 1.0, 960, 540), (ta + 0.5, 1.05, 760, 560), (tb - 0.2, 1.05, 760, 560), (tb + 0.5, 1.05, 1160, 560), (t43 - 0.2, 1.05, 1160, 560), (t43 + 0.5, 1.0, 960, 540)], wob=0.5)
    # one 24-hour ring sweeps round once
    if split < 1:
        sw = P(t, t39 - 0.1, t39 + 1.8, eio)
        day_ring(ctx, 960, 560, 260, sw, AMBER, 1 - split, lw=40)
        font(ctx, 64, "Black"); text(ctx, "24", 960, 560, A_(WHITE, 1 - split), align="center"); font(ctx, 24, "Bold"); text(ctx, "HOURS", 960, 600, A_(MUTED, 1 - split), align="center", spacing=4)
    dq = P(t, wt(40, "time") - 0.3, wt(40, "time") + 0.5, eo5) * (1 - P(t, ta - 0.6, ta - 0.2))
    if dq > 0: doc_card(ctx, 1320, 300, dq, ["Time Use", "Survey 2024"], "Ministry of Statistics", 6, 1.0)
    if split > 0:
        fw = 289 / 1440 * P(t, ta, ta + 1.6, eio); fm = 88 / 1440 * P(t, tb, tb + 1.0, eio)
        for cx, f, col, lab, n, ts, h in ((640, fw, WOMC, "WOMEN", "289", ta, "ALMOST 5 HOURS"), (1280, fm, MANC, "MEN", "88", tb, "ABOUT 1.5 HOURS")):
            a = split if cx == 640 else P(t, tb - 0.4, tb)
            day_ring(ctx, cx, 560, 230, f, col, a, lw=40)
            figure(ctx, cx, 520, 34, col, a, female=(cx == 640))
            odometer(ctx, n, cx, 620, 70, A_(col, 1), P(t, ts, ts + 1.0) * a)
            font(ctx, 22, "Bold"); text(ctx, "MINUTES A DAY", cx, 655, A_(MUTED, a * P(t, ts + 0.4, ts + 0.8)), align="center", spacing=2)
            font(ctx, 30, "Black"); text(ctx, lab, cx, 292, A_(col, a), align="center", spacing=5)
            th = wt(43, "five") - 0.3 if cx == 640 else wt(43, "one") - 0.3
            chip(ctx, h, cx, 880, P(t, th, th + 0.4), col=col, size=28, tcol=WHITE)
    ctx.restore()
    if split > 0: font(ctx, 22, "Bold"); text(ctx, "UNPAID HOUSEWORK, PEOPLE WHO DO IT", 960, 196, A_(MUTED, split), align="center", spacing=3)
    src_tag(ctx, "Source: Time Use Survey 2024, Ministry of Statistics (age 6+, those who did unpaid domestic work)", P(t, t40, t40 + 0.6))
ev(L(39) - 0.1, "gear", 0.4); ev(wt(40, "time") - 0.3, "paper", 0.6); ev(wt(41, "two") - 0.2, "fill", 0.6); ev(wt(42, "eighty") - 0.2, "fill", 0.5)
ev(wt(43, "five") - 0.3, "pop", 0.6); ev(wt(43, "one") - 0.3, "pop", 0.5)
for _w in (wt(41, "two"), wt(42, "eighty")):
    for _k in range(10): ev(_w + _k * 0.16, "clocktick", 0.25)

# =========================================================== J  real work, not counted (lines 44-45)
TILES = [("COOKING", "pot"), ("CLEANING", "broom"), ("CHILD CARE", "child"), ("CARE OF ELDERS", "elder")]
def scene_unpaid(ctx, t):
    t44, t45, t46 = L(44), L(45), L(46)
    tj = wt(45, "jobs") - 0.2; tg = wt(45, "gross") - 0.2
    ctx.save(); cam(ctx, t, [(t44 - 0.3, 1.02, 960, 540), (t45, 1.0, 960, 540), (tj, 1.0, 960, 540), (tj + 0.6, 1.08, 1100, 540), (t46, 1.08, 1100, 540)], wob=0.5)
    for k, (lab, kind) in enumerate(TILES):
        ts = t44 + 0.1 + k * 0.45; q = P(t, ts, ts + 0.45, eback)
        if q <= 0: continue
        x = 180 + (k % 2) * 330; y = 260 + (k // 2) * 330
        ctx.save(); ctx.translate(x + 150, y + 150); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-(x + 150), -(y + 150))
        panel(ctx, x, y, 300, 300, 1.0, r=22)
        if kind == "pot": pot(ctx, x + 150, y + 150, 80, 1.0, t)
        elif kind == "broom": broom(ctx, x + 150, y + 140, 90, 1.0, t)
        else: child_elder(ctx, x + 150, y + 120, 90, 1.0, "child" if kind == "child" else "elder")
        font(ctx, 22, "Bold"); text(ctx, lab, x + 150, y + 270, A_(WHITE, 1.0), align="center", spacing=2); ctx.restore()
    stamp(ctx, "REAL WORK", 510, 590, t, wt(44, "real") - 0.1, size=52, col=GREEN, rot=-0.07)
    # the two counts it misses
    for k, (lab, ts) in enumerate((("JOBS COUNT", tj), ("GDP", tg))):
        q = P(t, ts, ts + 0.5, eo5)
        if q <= 0: continue
        x = 1100 + k * 380; y = 330
        panel(ctx, x, y, 340, 420, q, r=22, accent=SLATE)
        font(ctx, 34, "Black"); text(ctx, lab, x + 170, y + 70, A_(WHITE, q), align="center", spacing=3)
        ctx.set_source_rgba(1, 1, 1, 0.08 * q)
        for r in range(5): rrect(ctx, x + 50, y + 120 + r * 50, 240 - (r % 2) * 60, 18, 9); ctx.fill()
        cross_mark(ctx, x + 170, y + 340, 60, P(t, ts + 0.4, ts + 0.8), CORAL)
        arrow(ctx, 860, 450 + k * 120, x - 20, y + 210, P(t, ts + 0.1, ts + 0.5), mixc(WOMC, CORAL, 0.4), lw=5, head=18, curve=0.2 - 0.4 * k, dash=True)
    chip(ctx, "NO ONE IS PAID FOR IT", 1460, 860, P(t, tg + 0.6, tg + 1.0), col=CORAL, size=26, tcol=WHITE)
    ctx.restore()
for _k in range(4): ev(L(44) + 0.1 + _k * 0.45, "pop", 0.45)
ev(wt(44, "real") - 0.1, "stamp", 0.6); ev(wt(45, "jobs") - 0.2, "slide", 0.4); ev(wt(45, "jobs") + 0.2, "error", 0.4); ev(wt(45, "gross") + 0.2, "error", 0.4)

# =========================================================== K  distance (lines 46-47)
def scene_distance(ctx, t):
    t46, t47, t48 = L(46), L(47), L(48)
    tf = wt(47, "far") - 0.3
    u = P(t, tf, t48 - 0.4, eio)
    ctx.save(); cam(ctx, t, [(t46 - 0.3, 1.25, 420, 600), (tf, 1.25, 420, 600), (tf + 1.2, 1.25, 1500, 600), (t48 - 1.0, 1.25, 1500, 600), (t48 - 0.2, 0.95, 960, 560)], wob=0.6)
    base = 740
    ctx.set_source_rgba(*hexc("2B3A55")[:3], 1); rrect(ctx, 150, base, 1620, 70, 14); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], 0.6); ctx.set_line_width(5); ctx.set_dash([40, 34], -t * 80); ctx.move_to(170, base + 35); ctx.line_to(1750, base + 35); ctx.stroke(); ctx.set_dash([])
    cottage(ctx, 330, base, 90, 1.0, lit=0.5)
    figure(ctx, 470, base, 44, WOMC, 1.0, female=True)
    factory(ctx, 1560, base, 110, 1.0, t, smoke=1.0, lit=0.5)
    font(ctx, 26, "Bold"); text(ctx, "HOME", 330, base + 110, A_(WHITE, 1), align="center", spacing=4); text(ctx, "NEAREST JOBS", 1560, base + 110, A_(WHITE, 1), align="center", spacing=4)
    bx = mix(560, 1360, u)
    bus(ctx, bx, base + 30, 70, 1.0, spin=t * 9)
    stopwatch(ctx, bx, base - 190, 46, (t - tf) * 0.6 if t > tf else 0, P(t, tf, tf + 0.3))
    tv = wt(47, "travel") - 0.2
    if t > tv:
        q = P(t, tv, tv + 0.5)
        ctx.set_source_rgba(*CORAL[:3], q); ctx.set_line_width(3)
        ctx.move_to(330, base - 280); ctx.line_to(1560, base - 280); ctx.stroke()
        for x in (330, 1560): ctx.move_to(x, base - 300); ctx.line_to(x, base - 260); ctx.stroke()
        chip(ctx, "LONG TRAVEL, EVERY DAY", 1250, base - 280, q, col=CORAL, size=26, tcol=WHITE)
    ctx.restore()
    reason_bar(ctx, t, 2, 1.0)
ev(wt(46, "distance") - 0.2, "pop", 0.6); ev(wt(47, "far") - 0.3, "bus", 0.6); ev(wt(47, "travel") - 0.2, "draw", 0.4)

# =========================================================== L  a pattern (lines 48-50)
def u_curve(u):
    x = mix(300, 1620, u); y = 360 + 360 * (1 - (2 * u - 1) ** 2) * (1.0 if u < 0.5 else 0.9) + (0 if u < 0.5 else -40 * (u - 0.5))
    return x, y

def scene_pattern(ctx, t):
    t48, t49, t50, t51 = L(48), L(49), L(50), L(51)
    ts = wt(49, "step") - 0.4; te = wt(50, "education") - 0.3
    u = mix(0, 0.5, P(t, t49, ts + 0.8, eio)) + mix(0, 0.5, P(t, te, LE(50), eio))
    ctx.save(); cam(ctx, t, [(t48 - 0.3, 1.0, 960, 540), (t49, 1.0, 960, 540), (ts + 0.5, 1.1, 900, 640), (te - 0.2, 1.1, 900, 640), (te + 0.6, 1.0, 1100, 540), (t51, 1.0, 1000, 540)], wob=0.5)
    ax = P(t, t48, t48 + 0.6)
    ctx.set_source_rgba(*SLATE[:3], ax); ctx.set_line_width(4); ctx.move_to(240, 280); ctx.line_to(240, 820); ctx.line_to(240 + 1460 * ax, 820); ctx.stroke()
    font(ctx, 22, "Bold"); text(ctx, "FAMILY INCOME RISES", 960, 870, A_(MUTED, ax), align="center", spacing=3)
    arrow(ctx, 1180, 862, 1360, 862, ax, MUTED, lw=3, head=12)
    ctx.save(); ctx.translate(200, 560); ctx.rotate(-math.pi / 2); text(ctx, "WOMEN IN PAID WORK", 0, 0, A_(MUTED, ax), align="center", spacing=3); ctx.restore()
    # curve drawn behind the moving dot
    pts = [u_curve(k / 100) for k in range(101)]
    dp = P(t, t48 + 0.2, t48 + 1.4)
    ctx.set_source_rgba(*SLATE[:3], 0.6 * dp); ctx.set_line_width(4); ctx.set_dash([10, 12])
    ctx.move_to(*pts[0])
    for p_ in pts[1:int(100 * dp) + 1]: ctx.line_to(*p_)
    ctx.stroke(); ctx.set_dash([])
    if u > 0:
        ctx.set_source_rgba(*AMBER[:3], 1); ctx.set_line_width(8); ctx.move_to(*pts[0])
        for p_ in pts[1:int(100 * u) + 1]: ctx.line_to(*p_)
        ctx.stroke()
    x, y = u_curve(u); y = y if dp > 0 else 0
    glow(ctx, x, y, 60, AMBER, 0.5 * dp); ctx.set_source_rgba(*AMBER2[:3], dp); ctx.arc(x, y, 14, 0, 6.283); ctx.fill()
    for (uu, lab, sub, tt_) in ((0.0, "HARD FARM WORK", "poorer families", t49 - 0.2), (0.5, "SOME STEP BACK", "a little richer", ts), (1.0, "OFFICE AND SERVICE JOBS", "more education", te)):
        px, py = u_curve(uu)
        q = P(t, tt_, tt_ + 0.5, eback)
        if q <= 0: continue
        ly = py - 90 if uu != 0.5 else py + 80
        chip(ctx, lab, px + (120 if uu == 0 else (-150 if uu == 1 else 0)), ly, clamp(q), size=24)
        font(ctx, 20, "Medium"); text(ctx, sub, px + (120 if uu == 0 else (-150 if uu == 1 else 0)), ly + 40, A_(MUTED, clamp(q)), align="center")
    chip(ctx, "SHAPE ONLY, NOT DATA", 1620, 230, P(t, t48 + 0.6, t48 + 1.0), col=SLATE, size=20, tcol=MUTED)
    ctx.restore()
    reason_bar(ctx, t, 2, 1.0 - P(t, t51 - 0.4, t51))
    src_tag(ctx, "The U-shaped pattern: research by Claudia Goldin and others", P(t, t48 + 0.4, t48 + 1.0))
ev(wt(48, "pattern") - 0.2, "pop", 0.6); ev(L(48) + 0.2, "draw", 0.5); ev(L(49), "slide", 0.4); ev(wt(50, "education") - 0.3, "whooshup", 0.5); ev(LE(50) - 0.2, "ding", 0.4)

# =========================================================== M  why it matters: the faster boat (lines 51-54)
def scene_faster(ctx, t):
    t51, t52, t53, t54, t55 = [L(i) for i in range(51, 56)]
    tf = wt(53, "faster") - 1.2
    lift = [mix(0, 1, P(t, tf + 0.35 * (k - 4), tf + 0.35 * (k - 4) + 0.5)) for k in range(10)]
    bot = 4; speed = (8 + 4 + sum(lift[4:])) / 20
    ctx.save(); cam(ctx, t, [(t51 - 0.3, 0.8, 960, 560), (t52, 0.9, 960, 560), (tf, 1.0, 960, 600), (t54, 0.9, 960, 560), (t55, 0.86, 960, 560)], wob=0.8)
    water_plane(ctx, -300, 100, W + 600, 940, t, speed, 1.0)
    rowboat_top(ctx, 960, 580, 1440, 10, t, 8, bot, P(t, t52 - 0.4, t52 + 0.3), speed=speed, lift={1: lift})
    ctx.restore()
    if t < t52 + 0.2: kwords(ctx, "Why does it matter?", W / 2, 230, t, t51, 70, WHITE, weight="Black", alpha=1 - P(t, t52 - 0.2, t52 + 0.2))
    th = wt(53, "harder") - 0.3
    chip(ctx, "NO ONE ROWS HARDER", W / 2, 220, P(t, th, th + 0.4) * (1 - P(t, t54 - 0.3, t54)), size=30)
    meter(ctx, 80, 940, 360, speed, P(t, t52, t52 + 0.5), col=AMBER, label="BOAT SPEED")
    if t > t54 - 0.3:
        qchips(ctx, t, [("PRODUCE MORE", wt(54, "produce") - 0.1), ("EARN MORE", wt(54, "earn") - 0.1), ("COLLECT MORE TAX", wt(54, "collect") - 0.1)], 220)
    example_tag(ctx, P(t, t52, t52 + 0.5))
ev(L(51) - 0.2, "whoosh", 0.4); ev(L(52) - 0.3, "waves", 0.5)
for _k in range(4, 10): ev(wt(53, "faster") - 1.2 + 0.35 * (_k - 4), "splash", 0.45)
stroke_events(L(52), L(55), 1.05, 0.33); ev(wt(53, "harder") - 0.3, "pop", 0.5)
for _w in ("produce", "earn", "collect"): ev(wt(54, _w) - 0.1, "coins" if _w == "collect" else "pop", 0.45)

# =========================================================== N  a safety net: two pillars (lines 55-56)
def scene_house(ctx, t):
    t55, t56, t57 = L(55), L(56), L(57)
    ts, tl = wt(56, "sick") - 0.1, wt(56, "loses") - 0.1
    ctx.save(); cam(ctx, t, [(t55 - 0.3, 1.06, 960, 560), (t56, 1.0, 960, 560), (ts, 1.0, 960, 560), (ts + 0.3, 1.1, 760, 620), (tl + 0.4, 1.1, 760, 620), (t57, 1.0, 960, 560)], wob=0.6)
    a = P(t, t55 - 0.2, t55 + 0.5)
    two_pillar_house(ctx, 960, 860, 140, a, out=P(t, tl, tl + 0.9, eio), crack=P(t, ts, ts + 0.3), labels=("INCOME 1", "INCOME 2"), wob=P(t, ts, ts + 0.2) * (1 - P(t, tl, tl + 0.2)), t=t)
    chip(ctx, "SICK", 640, 520, P(t, ts, ts + 0.3) * (1 - P(t, tl - 0.2, tl)), col=CORAL, size=26, tcol=WHITE)
    chip(ctx, "JOB LOST", 640, 520, P(t, tl, tl + 0.3), col=CORAL, size=26, tcol=WHITE)
    te = wt(56, "everything") - 0.2
    chip(ctx, "THE HOME STILL STANDS", W / 2, 300, P(t, te, te + 0.4), col=GREEN, size=30, tcol=WHITE)
    ctx.restore()
    kwords(ctx, "A second income is a safety net", W / 2, 250, t, t55, 52, WHITE, weight="Black", hi={1, 2}, alpha=1 - P(t, t56 - 0.2, t56 + 0.2))
ev(L(55) - 0.2, "build", 0.4); ev(wt(56, "sick") - 0.1, "crack", 0.7); boom_at(wt(56, "loses") + 0.5, 0.7, 0.7); ev(wt(56, "loses"), "fall", 0.5)
ev(wt(56, "everything") - 0.2, "ding", 0.5)

# =========================================================== O  a real choice (lines 57-58)
def scene_choice(ctx, t):
    t57, t58, t59 = L(57), L(58), L(59)
    tr = wt(58, "real") - 0.2
    op = P(t, tr + 0.5, tr + 1.4, eio)
    ctx.save(); cam(ctx, t, [(t57 - 0.3, 1.0, 960, 540), (t58, 1.0, 960, 540), (tr, 1.08, 1180, 520), (t59, 1.12, 1180, 520)], wob=0.5)
    a = P(t, t57 - 0.2, t57 + 0.4)
    cottage(ctx, 580, 640, 120, a, lit=1.0)
    # heart above the home
    hp = P(t, wt(57, "less") - 0.4, wt(57, "less") + 0.2, eback)
    if hp > 0:
        ctx.save(); ctx.translate(580, 360); SC(ctx, clamp(hp, 0, 1.2) * (1 + 0.04 * math.sin(t * 6)))
        ctx.set_source_rgba(*CORAL[:3], 1); ctx.move_to(0, 40); ctx.curve_to(-90, -20, -50, -90, 0, -45); ctx.curve_to(50, -90, 90, -20, 0, 40); ctx.fill(); ctx.restore()
    font(ctx, 26, "Bold"); text(ctx, "WORK AT HOME MATTERS", 580, 740, A_(WHITE, a), align="center", spacing=3)
    if t > t58 - 0.3:
        b = P(t, t58 - 0.3, t58 + 0.3)
        glow(ctx, 1260, 520, 400 * op + 1, AMBER, 0.5 * op)
        door(ctx, 1160, 740, 1.3, open_=op, a=b)
        for k, (lab, w0) in enumerate((("TIME", "time"), ("DISTANCE", "distance"))):
            ty = 420 + k * 170; tu = wt(58, w0) - 0.2
            padlock(ctx, 1500, ty, 70, open_=P(t, tr + 0.1 * k, tr + 0.1 * k + 0.4), a=b * (1 - P(t, tr + 0.9, tr + 1.4)), col=AMBER)
            chip(ctx, lab, 1660, ty + 30, P(t, tu, tu + 0.3) * (1 - P(t, tr + 0.9, tr + 1.4)), col=CORAL, size=22, tcol=WHITE)
        kwords(ctx, "A real choice", 1300, 860, t, tr + 0.5, 64, AMBER2, weight="Black")
    ctx.restore()
ev(wt(57, "less") - 0.4, "pop", 0.5); ev(L(58) - 0.2, "clunk", 0.4); ev(wt(58, "real") - 0.1, "unlock", 0.6); ev(wt(58, "real") + 0.1, "keyturn", 0.5)
ev(wt(58, "real") + 0.5, "creak", 0.5); ev(wt(58, "real") + 0.7, "chime", 0.4)

# =========================================================== P  recap (lines 59-63)
def scene_recap(ctx, t):
    t59, t60, t61, t62, t63, t64 = [L(i) for i in range(59, 65)]
    ctx.save(); cam(ctx, t, [(t59 - 0.3, 1.0, 960, 540), (t63 + 1.0, 1.04, 960, 540)], wob=0.5)
    if t < t60: kwords(ctx, "Let us put it together", W / 2, 540, t, t59, 84, WHITE, weight="Black", alpha=1 - P(t, t60 - 0.3, t60))
    cards = [(t60, "WORKING OR", "LOOKING FOR WORK"), (t61, "WOMEN ABOUT 4 IN 10,", "MEN ABOUT 8 IN 10"), (t62, "UP SINCE 2017,", "MOSTLY IN VILLAGES"), (t63, "UNPAID WORK AT HOME", "TAKES THE MOST TIME")]
    for k, (tc, l1, l2) in enumerate(cards):
        q = P(t, tc - 0.2, tc + 0.4, eback)
        if q <= 0: continue
        x = 120 + k * 430; y = 330
        ctx.save(); ctx.translate(x + 195, y + 230); SC(ctx, clamp(q, 0, 1.08)); ctx.translate(-(x + 195), -(y + 230))
        hot = tc <= t < (cards[k + 1][0] if k < 3 else t64)
        panel(ctx, x, y, 390, 460, 1.0, accent=AMBER if hot else SLATE)
        cx = x + 195
        if k == 0:
            for j in range(3): figure(ctx, cx - 90 + j * 90, y + 300, 46, [GREEN, TEAL, MUTED][j], 1.0, female=j != 1, prop=["case", "glass", None][j])
        elif k == 1:
            figure_row(ctx, cx - 150, y + 190, 10, 33, 15, 99, 0, 4, WOMC, DIM, 1.0, female=True, lit_t=0)
            figure_row(ctx, cx - 150, y + 300, 10, 33, 15, 99, 0, 8, MANC, DIM, 1.0, lit_t=0)
        elif k == 2:
            for j, v in enumerate((23, 25, 30, 33, 33, 37, 42)):
                ctx.set_source_rgba(*WOMC[:3], 1); rrect(ctx, x + 60 + j * 40, y + 300 - v * 5, 30, v * 5, 5); ctx.fill()
        else:
            day_ring(ctx, cx, y + 190, 95, 289 / 1440, WOMC, 1.0, lw=22)
        font(ctx, 26, "Black"); text(ctx, l1, cx, y + 380, A_(WHITE, 1.0), align="center"); text(ctx, l2, cx, y + 416, A_(AMBER2, 1.0), align="center")
        ctx.restore()
    ctx.restore()
ev(L(59) - 0.2, "whoosh", 0.4)
for _i in (60, 61, 62, 63): ev(L(_i) - 0.2, "pop", 0.6)

# =========================================================== Q  take-away (lines 64-66)
def scene_take(ctx, t):
    t64, t65, t66 = L(64), L(65), L(66)
    th = wt(65, "how") - 0.2
    ctx.save(); cam(ctx, t, [(t64 - 0.5, 1.0, 960, 540), (t66, 1.03, 960, 540), (LE(66) + 1, 1.06, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t64 - 0.3, t64 + 0.3)), align="center", spacing=6)
    a = P(t, t65 - 0.2, t65 + 0.4)
    font(ctx, 26, "Bold"); text(ctx, "WHEN YOU HEAR", 520, 340, A_(MUTED, a), align="center", spacing=4)
    kwords(ctx, "\"India has a huge workforce\"", 520, 420, t, t65, 44, WHITE, weight="ExtraBold")
    b = P(t, th, th + 0.4)
    font(ctx, 26, "Bold"); text(ctx, "ASK", 1400, 340, A_(MUTED, b), align="center", spacing=4)
    kwords(ctx, "How many oars are in the water?", 1400, 420, t, th, 44, AMBER2, weight="ExtraBold")
    arrow(ctx, 860, 400, 1020, 400, b, AMBER, lw=6, head=20)
    q = P(t, th + 0.5, th + 1.3, eo5)
    if q > 0:
        water_plane(ctx, 260, 500, 1400, 340, t, 0.8, q)
        lift = [P(t, t66 + 0.3 * (k - 4), t66 + 0.3 * (k - 4) + 0.5) for k in range(10)]
        rowboat_top(ctx, 960, 670, 900, 10, t, 8, 4, q, speed=0.6 + 0.3 * lift[-1], lift={1: lift})
    tc = wt(66, "chance") - 0.2
    chip(ctx, "MORE PEOPLE WITH THE CHANCE TO ROW", W / 2, 900, P(t, tc, tc + 0.4), size=28)
    ctx.restore()
ev(L(64) - 0.3, "riser", 0.4); ev(L(65), "pop", 0.4); ev(wt(65, "how") - 0.2, "pop", 0.5); stroke_events(wt(65, "how") + 0.6, LE(66) + 0.5, 1.1, 0.25)
ev(wt(66, "chance") - 0.2, "chime", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(66) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Ministry of Statistics (PLFS 2025, Time Use Survey 2024), ILO via World Bank. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(66) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(66) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.3, scene_name, "focus", 0.7), (L(6) - 0.3, scene_define, "wipe", 0.55),
    (L(10) - 0.3, scene_boat, "zoom", 0.45), (L(16) - 0.3, scene_trend, "whip", 0.34),
    (L(22) - 0.3, scene_place, "iris", 0.6), (L(26) - 0.3, scene_kind, "focus", 0.7),
    (L(30) - 0.3, scene_compare, "shutter", 0.8), (L(37) - 0.3, scene_why, "dip", 0.7),
    (L(39) - 0.3, scene_time, "zoom", 0.45), (L(44) - 0.3, scene_unpaid, "cut", 0.18),
    (L(46) - 0.3, scene_distance, "whip", 0.34), (L(48) - 0.3, scene_pattern, "wipe", 0.55),
    (L(51) - 0.3, scene_faster, "iris", 0.6), (L(55) - 0.3, scene_house, "focus", 0.7),
    (L(57) - 0.3, scene_choice, "doors", 0.7), (L(59) - 0.3, scene_recap, "fade", 0.6),
    (L(64) - 0.5, scene_take, "shutter", 0.8),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The jobs count"), (L(10), "The rowing boat"), (L(16), "The trend"), (L(22), "Villages and cities"),
            (L(26), "Kind of work"), (L(30), "Other countries"), (L(37), "Reason 1: time"), (L(46), "Reason 2: distance"),
            (L(48), "Reason 3: a pattern"), (L(51), "Why it matters"), (L(57), "A real choice"), (L(59), "Recap"), (L(64), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(66) + 0.5, DUR + 1)]
QSPAN = [(L(6), L(30)), (L(30), L(37)), (L(37), L(51))]
QLAB = ("HOW MANY", "HOW INDIA COMPARES", "WHY")
TRACK_END = L(59)
TRACK_HIDE = [(L(30) - 0.3, L(31) + 0.3)]
LEAKS = [L(10) - 0.2, L(30) - 0.3, L(51) - 0.3, L(64) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(59), L(59) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = []
for _li, _w in ((0, "four"), (1, "eight"), (14, "almost"), (15, "women"), (17, "three"), (18, "nearly"), (20, "forty"), (23, "forty"), (24, "twenty"), (27, "two"), (29, "eighteen"), (32, "thirty"), (41, "two"), (42, "eighty")):
    _tk.append(wt(_li, _w))
AUD = dict(drops=[wt(18, "nearly"), wt(32, "thirty"), wt(41, "two"), wt(58, "real")],
           progB=[(L(37), L(51))], progC=L(59), intro=L(2),
           beat=[(L(10) + 0.4, L(13) - 0.5), (L(16) + 0.3, L(18) - 0.6), (L(31), L(32) - 0.6), (L(46), L(48) - 0.4), (L(52), L(55) - 0.4)],
           bass0=L(3) + 0.4, take=L(64),
           arp=[(L(3) + 0.4, L(10) - 0.6), (L(10) + 0.6, L(30) - 0.6), (L(31), L(51) - 0.8), (L(52), L(64) - 1.2), (LE(66) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(60) + 0.2], outro=LE(66) + 0.9)
