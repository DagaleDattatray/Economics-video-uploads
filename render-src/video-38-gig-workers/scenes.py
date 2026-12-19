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
from obj38 import *
from fx3 import country_shape
from obj23 import india_frame

SRC_N = "Source: NITI Aayog, June 2022 (via PIB, 29 Jan 2026)"
SRC_C = "Source: Code on Social Security, 2020 (in force 21 Nov 2025), PIB"
SRC_E = "Source: PIB (Ministry of Labour), Jan and Aug 2026"
SRC_B = "Source: Union Budget 2025-26"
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
import random as _rnd


def stage(ctx, a=1.0, floor=870):
    """dark stage with a warm street-lamp glow from above and faint tyre tracks, for the data scenes"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("111D37")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *AMBER2[:3], 0.07 * a); sp.add_color_stop_rgba(1, *AMBER2[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    ctx.set_source_rgba(*SLATE[:3], 0.05 * a)
    for row in range(2):
        for k in range(-6, 60):
            ctx.save(); ctx.translate(k * 42, 980 + row * 40); ctx.rotate(0.6 if row else -0.6); ctx.rectangle(-14, -5, 28, 10); ctx.fill(); ctx.restore()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def worker_icon(ctx, x, base, s, col, a=1.0, part=1.0, dashed=False):
    """a worker pictogram with a cap; part < 1 draws only the left share (for 0.7 of an icon)"""
    if a <= 0: return
    ctx.save()
    if part < 1:
        ctx.rectangle(x - s, base - 2.4 * s, 2 * s * part, 2.6 * s); ctx.clip()
    if dashed:
        ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(3); ctx.set_dash([7, 5])
        ctx.arc(x, base - 1.82 * s, 0.26 * s, 0, 6.283); ctx.stroke()
        rrect(ctx, x - 0.3 * s, base - 1.5 * s, 0.6 * s, 1.5 * s, 0.12 * s); ctx.stroke(); ctx.set_dash([])
    else:
        figure(ctx, x, base, s, col, a)
        ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(x, base - 1.9 * s, 0.28 * s, math.pi, 0); ctx.fill()
        ctx.rectangle(x - 0.05 * s, base - 1.95 * s, 0.45 * s, 0.08 * s); ctx.fill()
    ctx.restore()


def worker_rows(ctx, x0, base, n, per, s, t, t0, col, a=1.0, gap=None, rgap=None, dashed_from=None, stagger=0.03):
    """n (can be fractional) worker icons in rows of `per`"""
    gap = gap or s * 1.25; rgap = rgap or s * 2.6
    full = int(math.ceil(n))
    for k in range(full):
        p = P(t, t0 + k * stagger, t0 + k * stagger + 0.3, eback)
        if p <= 0: continue
        r, c = divmod(k, per)
        x = x0 + c * gap; b = base + r * rgap
        part = min(1.0, n - k)
        ctx.save(); ctx.translate(x, b); SCy(ctx, clamp(p, 0, 1.15)); ctx.translate(-x, -b)
        worker_icon(ctx, x, b, s, col, a, part=part, dashed=(dashed_from is not None and k >= dashed_from))
        ctx.restore()


def coin(ctx, x, y, r, a=1.0, col=None):
    if a <= 0: return
    col = col or AMBER
    ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); ctx.arc(x + 2, y + 3, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(max(1, r * 0.12)); ctx.arc(x, y, r * 0.72, 0, 6.283); ctx.stroke()
    font(ctx, r * 1.0, "Black"); rtext(ctx, "₹", x, y + r * 0.36, A_(mixc(col, INK, 0.5), a), align="center")


def street(ctx, t, speed=0.0, a=1.0):
    """night street: sky, skyline, kerb, road"""
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0B1430")[:3], a); g.add_color_stop_rgba(0.7, *hexc("1A2648")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    ctx.set_source_rgba(1, 0.97, 0.85, 0.85 * a); ctx.arc(1120, 150, 40, 0, 6.283); ctx.fill()
    glow(ctx, 1120, 150, 160, AMBER2, 0.12 * a)
    ctx.save(); ctx.translate(-(t * speed * 0.15) % 600, 0)
    city_night(ctx, a, t, base=760, x0=-600, x1=W + 1300); ctx.restore()
    road(ctx, 760, t, speed, a)


def lamp(ctx, x, a=1.0):
    ctx.set_source_rgba(*hexc("39445E")[:3], a); ctx.rectangle(x - 5, 420, 10, 345); ctx.fill()
    ctx.rectangle(x - 5, 420, 70, 8); ctx.fill()
    ctx.set_source_rgba(1, 0.92, 0.7, a); ctx.arc(x + 62, 432, 10, 0, 6.283); ctx.fill()
    gg = cairo.RadialGradient(x + 62, 440, 5, x + 62, 700, 300)
    gg.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.18 * a); gg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(gg); ctx.move_to(x + 62, 440); ctx.line_to(x + 230, 770); ctx.line_to(x - 110, 770); ctx.close_path(); ctx.fill()


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 560), (W_(0, "seventy") + 0.3, 1.04, 760, 560), (t1 + 0.2, 1.0, 960, 560),
                             (W_(1, "three") - 0.2, 1.0, 960, 560), (W_(1, "three") + 0.4, 1.05, 1000, 540), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 0)
    fa = 1 - P(t, t2 - 0.3, t2 + 0.1)
    if fa > 0:
        group(ctx)
        ph = P(t, 0, 0.5) * (1 - P(t, W_(0, "seventy") - 0.6, W_(0, "seventy") - 0.2))
        if ph > 0: app_phone(ctx, 960, 560, 420, ph, t, ping=P(t, 0.3, 0.9))
        chip(ctx, "2020-21", 520, 300, P(t, W_(0, "twenty") - 0.1, W_(0, "twenty") + 0.3) * (1 - P(t, t1, t1 + 0.3)), size=30, fill=0.2)
        chip(ctx, "2029-30 (EXPECTED)", 960, 300, P(t, W_(1, "twenty") - 0.1, W_(1, "twenty") + 0.3), col=GOOD, tcol=GOOD, size=30, fill=0.2)
        # one icon = 10 lakh workers: 7.7 icons, then 23.5
        worker_rows(ctx, 380, 520, 7.7, 8, 46, t, W_(0, "seventy") - 0.3, WHITE, 1.0, gap=60, rgap=140, stagger=0.05)
        g2 = P(t, W_(1, "crore") - 0.4, W_(1, "crore") + 0.8)
        if g2 > 0:
            n2 = 7.7 + (23.5 - 7.7) * g2
            worker_rows(ctx, 380, 520, n2, 8, 46, t, W_(0, "seventy") - 0.3, GOOD, 1.0, gap=60, rgap=140, stagger=0.0, dashed_from=8)
            for k in range(8, int(math.ceil(n2))):
                pass
        font(ctx, 20, "Bold"); text(ctx, "one figure = 10 lakh gig workers", 600, 900, A_(MUTED, P(t, W_(0, "seventy"), W_(0, "seventy") + 0.4)), align="center")
        odo(ctx, "77 LAKH", 1400, 470, 110, WHITE, P(t, W_(0, "seventy") - 0.2, W_(0, "lakh") + 0.4), a=1 - P(t, W_(1, "crore") - 0.3, W_(1, "crore")))
        odo(ctx, "2.35 CRORE", 1400, 470, 110, GOOD, P(t, W_(1, "crore") - 0.2, W_(1, "lakh") + 0.4))
        sa = P(t, W_(1, "three") - 0.2, W_(1, "three") + 0.1)
        if sa > 0:
            slam(ctx, "3×", 1400, 680, t, W_(1, "three") - 0.15, 170, AMBER)
            label(ctx, "IN UNDER TEN YEARS", 1400, 760, sa, 30, WHITE, 4)
        ungroup(ctx, fa)
    # the four kinds of gig work
    ka = P(t, t2 - 0.3, t2 + 0.1)
    if ka > 0:
        kinds = (("riders", "DELIVERY RIDER", "parcel"), ("drivers", "CAB DRIVER", "car"), ("cleaners", "HOME CLEANER", "broom"), ("freelancers", "FREELANCER", "laptop"))
        for k, (w, lab, ic) in enumerate(kinds):
            p = P(t, W_(2, w) - 0.35, W_(2, w) + 0.15, eback)
            if p <= 0: continue
            x = 420 + k * 360; y = 520
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(p, 0, 1.12)); ctx.translate(-x, -y)
            panel(ctx, x - 150, y - 170, 300, 300, 1.0, r=24, accent=AMBER)
            task_icon(ctx, ic, x, y - 50, 120, 1.0, AMBER2)
            label(ctx, lab, x, y + 90, 1.0, 22, WHITE, 2)
            ctx.restore()
        qa = P(t, W_(2, "how") - 0.3, W_(2, "how"))
        if qa > 0:
            bubble(ctx, 360, 810, 1200, 100, qa)
            qchips(ctx, t, [("HOW IS IT DIFFERENT?", W_(2, "how")), ("WHAT PROTECTION?", W_(2, "protection"))], 860, qa)
    ctx.restore()
    src_tag(ctx, SRC_N, P(t, W_(0, "seventy"), W_(0, "seventy") + 0.5) * (1 - P(t, t2 - 0.3, t2)))
for _k in range(8): ev(W_(0, "seventy") - 0.3 + _k * 0.05, "pop", 0.18)
ev(W_(0, "seventy") - 0.2, "tick", 0.3)
ev(W_(1, "crore") - 0.4, "riser", 0.35); ev(W_(1, "crore") - 0.2, "tick", 0.3)
boom_at(W_(1, "three") - 0.15, 0.6, 0.55)
for _w in ("riders", "drivers", "cleaners", "freelancers"): ev(W_(2, _w) - 0.35, "pop", 0.4)
ev(W_(2, "riders") - 0.4, "scooter", 0.25); ev(W_(2, "drivers") - 0.3, "horn", 0.2)
for _w in ("how", "protection"): ev(W_(2, _w) - 0.1, "blip", 0.35)


# =========================================================== B  the taxi and its meter (3-9)
TX, TB, TS = 860, 880, 46
def fare_at(t):
    """meter reading: runs only while the passenger is inside (line 4)"""
    t_in, t_out = W_(4, "passenger") + 0.2, L(5) + 0.2
    if t < t_in: return 0.0
    return 240.0 * clamp((t - t_in) / max(0.5, t_out - t_in))
def scene_taxi(ctx, t):
    t3, t4, t5, t6, t7, t8, t9 = (L(i) for i in range(3, 10))
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.2, 760, 640), (LE(3), 1.0, 960, 560), (t4 + 0.2, 1.0, 960, 560), (t5, 1.05, 900, 580),
                             (W_(5, "back"), 1.0, 960, 560), (t6 + 0.3, 1.0, 960, 540), (t7 + 0.2, 1.7, 690, 790), (LE(7), 1.8, 680, 790),
                             (t8, 1.0, 960, 540), (t9 + 0.3, 1.7, 690, 790), (LE(9) + 0.5, 1.6, 700, 780)], wob=0.4)
    back = P(t, W_(5, "back") - 0.3, W_(5, "back") + 0.4)
    drive_in = P(t, t3 - 0.6, LE(3) - 0.2, eo3)
    away = P(t, W_(5, "empty") - 0.6, W_(5, "empty") + 0.6, eio) * (1 - P(t, t6 - 0.2, t6 + 0.6, eio))
    spd = 0.0
    if 0 < drive_in < 1: spd = 600
    if 0 < away < 1: spd = 500
    street(ctx, t, speed=spd * 0.6 + 900 * back * (1 - P(t, t6 - 0.3, t6)), a=1.0)
    lamp(ctx, 300); lamp(ctx, 1540)
    # taxi stand sign
    sa = P(t, W_(5, "stand") - 0.3, W_(5, "stand") + 0.2) * (1 - P(t, t6 - 0.2, t6 + 0.2))
    if sa > 0:
        ctx.set_source_rgba(*hexc("39445E")[:3], sa); ctx.rectangle(1300, 560, 10, 205); ctx.fill()
        ctx.set_source_rgba(*TAXI_Y[:3], sa); rrect(ctx, 1220, 500, 170, 76, 10); ctx.fill()
        label(ctx, "TAXI STAND", 1305, 548, sa, 24, INK, 2)
    x = mix(-600, TX, drive_in)
    spin = -t * 7 * (1 if (0 < drive_in < 1 or back > 0) else 0)
    pas = P(t, W_(4, "passenger") - 0.2, W_(4, "passenger") + 0.3) * (1 - P(t, t5 - 0.1, t5 + 0.3))
    boot = P(t, W_(7, "boot") - 0.3, W_(7, "boot") + 0.4) * (1 - P(t, t8 - 0.3, t8 + 0.1)) + P(t, t9 - 0.2, t9 + 0.3)
    spare = 1 - P(t, W_(9, "without") - 0.2, W_(9, "without") + 0.4)
    meter_on = P(t, W_(4, "runs") - 0.3, W_(4, "runs"))
    taxi_big(ctx, x, TB, TS, 1.0, spin=t * 6 if (0 < drive_in < 1 or back > 0.01) else 0, boot=boot, spare=spare, passenger=pas, lights=1.0,
             hire=1 - pas, t=t)
    if t > t9 and spare < 1:     # dashed outline where the spare tyre should be
        oa = P(t, W_(9, "without"), W_(9, "without") + 0.4)
        x0 = x - TS * 4.5; yc = TB - TS * 0.55 - TS * 1.7
        ctx.set_source_rgba(*CORAL[:3], oa); ctx.set_line_width(4); ctx.set_dash([10, 8]); ctx.arc(x0 + TS * 9 * 0.11, yc - TS * 0.25, TS * 0.62, 0, 6.283); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
    # meter close-up (screen space, top right)
    ma = P(t, W_(3, "meter") - 0.3, W_(3, "meter") + 0.2) * (1 - P(t, t7 - 0.3, t7)) + P(t, t8 - 0.2, t8 + 0.2) * (1 - P(t, t9 - 0.3, t9))
    if ma > 0:
        f = fare_at(t)
        running = 1.0 if (W_(4, "passenger") < t < t5 + 0.2) else 0.0
        shows_nothing = t > t5 + 0.2
        val = "----" if shows_nothing else f"{int(f):d}"
        meter_box(ctx, 1500, 330, 70, ma, value=val, on=0.35 if shows_nothing else 1.0, flag=running, unit="" if shows_nothing else "₹")
        if t8 - 0.2 < t < t9:
            label(ctx, "GIG WORK", 1500, 470, P(t, W_(8, "gig") - 0.2, W_(8, "gig") + 0.2), 34, AMBER2, 4)
            font(ctx, 24, "Bold"); text(ctx, "paid task by task", 1500, 510, A_(WHITE, P(t, W_(8, "meter") - 0.2, W_(8, "meter") + 0.2)), align="center")
    # labels
    if t4 < t < t5 + 0.2:
        chip(ctx, "METER RUNS: PASSENGER INSIDE", 960, 230, P(t, W_(4, "inside") - 0.3, W_(4, "inside")) * (1 - P(t, t5, t5 + 0.2)), col=GOOD, size=30, fill=0.9, tcol=INK)
    if t5 < t < t6 + 0.2:
        chip(ctx, "WAITING OR DRIVING BACK EMPTY: ₹0", 960, 230, P(t, W_(5, "nothing") - 0.4, W_(5, "nothing")) * (1 - P(t, t6, t6 + 0.2)), col=CORAL, size=30, fill=0.9, tcol=INK)
    # the week: rides on some days, nothing on others
    da = P(t, W_(6, "days") - 0.4, W_(6, "days")) * (1 - P(t, t7 - 0.3, t7))
    if da > 0:
        tick = P(t, W_(6, "fair") - 0.2, W_(6, "fair") + 0.3)
        chip(ctx, "FAIR FOR EACH RIDE", 700, 230, tick * (1 - P(t, t7 - 0.3, t7)), col=GOOD, size=28, fill=0.9, tcol=INK)
        rides = (3, 0, 2, 0, 0, 4, 1)
        bubble(ctx, 520, 270, 880, 190, da)
        for k, n in enumerate(rides):
            p = P(t, W_(6, "days") - 0.3 + k * 0.08, W_(6, "days") + k * 0.08, eback)
            xx = 600 + k * 120
            font(ctx, 20, "Bold"); text(ctx, "MTWTFSS"[k], xx, 312, A_(MUTED, da * p), align="center")
            if n:
                for m in range(n): coin(ctx, xx, 425 - m * 26, 16, da * p)
            else:
                font(ctx, 34, "Black"); rtext(ctx, "₹0", xx, 420, A_(CORAL, da * p), align="center")
        label(ctx, "NO RIDE, NO FARE", 960, 495, P(t, W_(6, "no", 1) - 0.3, W_(6, "no", 1) + 0.2) * da, 26, CORAL, 4)
    ba = P(t, W_(7, "spare") - 0.2, W_(7, "spare") + 0.3) * (1 - P(t, t8 - 0.4, t8))
    if ba > 0:
        chip(ctx, "SPARE TYRE: FOR THE DAY SOMETHING GOES WRONG", 960, 230, ba, col=AMBER, size=30, fill=0.9, tcol=INK)
    if t > t9:
        stamp(ctx, "NO SPARE TYRE", 960, 270, t, W_(9, "without") + 0.1, 72, CORAL, rot=-0.06)
ev(L(3) - 0.6, "tyreroll", 0.5); ev(L(3) - 0.2, "taxi", 0.4); ev(LE(3) - 0.3, "brake", 0.3)
ev(W_(3, "meter") - 0.3, "pop", 0.35)
ev(W_(4, "passenger") - 0.1, "door", 0.4); ev(W_(4, "passenger") + 0.15, "meterflag", 0.5)
for _k in range(8): ev(W_(4, "passenger") + 0.4 + _k * (max(0.5, L(5) - W_(4, "passenger")) / 8.5), "meter", 0.22)
ev(L(5) + 0.1, "door", 0.3); ev(L(5) + 0.25, "meterflag", 0.4)
ev(W_(5, "back") - 0.3, "taxi", 0.35)
for _k in range(7): ev(W_(6, "days") - 0.3 + _k * 0.08, "coinflip" if (3, 0, 2, 0, 0, 4, 1)[_k] else "blip", 0.25)
ev(W_(7, "boot") - 0.3, "boot", 0.5); ev(W_(7, "spare") - 0.2, "shimmer", 0.35)
ev(W_(8, "gig") - 0.2, "chime", 0.3)
ev(L(9) - 0.2, "boot", 0.4); ev(W_(9, "without") - 0.2, "drop", 0.3); ev(W_(9, "without") + 0.1, "stamp", 0.5)


# =========================================================== C  three questions (10-11)
def scene_q(ctx, t):
    t10, t11 = L(10), L(11)
    ctx.save(); cam(ctx, t, [(t10 - 0.3, 1.04, 960, 540), (L(12), 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Three questions", 300, t, t10 - 0.3, 60, WHITE, hi={0})
    items = (("WHO IS A GIG WORKER?", W_(11, "who")), ("HOW IS THE PAY DIFFERENT?", W_(11, "how")), ("WHAT PROTECTION IS COMING?", W_(11, "what")))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            app_phone(ctx, x, y - 50, 230, 1.0, t, ping=1.0)
        elif k == 1:
            meter_box(ctx, x, y - 40, 42, 1.0, value="120", on=1.0, flag=1.0)
        else:
            tyre(ctx, x, y - 50, 95, 1.0, rot=t * 0.5, lit=0.5)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 140, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("who", "how", "what"): ev(W_(11, _w) - 0.3, "pop", 0.45)


# =========================================================== D  who is a gig worker (12-20)
def scene_who(ctx, t):
    t12, t13, t14, t15, t16, t17, t18, t19, t20 = (L(i) for i in range(12, 21))
    ctx.save(); cam(ctx, t, [(t12 - 0.6, 1.0, 960, 540), (t13 + 0.2, 1.0, 960, 560), (t14, 1.0, 960, 560), (t15 + 0.3, 1.04, 960, 560),
                             (t16, 1.0, 960, 560), (W_(16, "writer"), 1.06, 1100, 560), (t17, 1.0, 960, 540), (t18, 1.0, 960, 540),
                             (t19 + 0.3, 1.0, 960, 560), (W_(20, "crore"), 1.05, 1100, 540), (LE(20) + 0.5, 1.02, 1060, 540)], wob=0.35)
    stage(ctx, 1.0, 0)
    # -- one task, paid on its own
    ta = win(t, t13, t14 - 0.1)
    if ta > 0:
        group(ctx)
        label(ctx, "ONE GIG = ONE TASK, PAID ON ITS OWN", 960, 300, P(t, t13, t13 + 0.4), 32, WHITE, 3)
        tasks = (("delivery", "ONE DELIVERY", "parcel"), ("ride", "ONE RIDE", "car"), ("cleaning", "ONE CLEANING JOB", "broom"), ("design", "ONE DESIGN", "pen"))
        for k, (w, lab, ic) in enumerate(tasks):
            p = P(t, W_(13, w) - 0.3, W_(13, w) + 0.2, eback)
            if p <= 0: continue
            x = 420 + k * 360; y = 600
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(p, 0, 1.12)); ctx.translate(-x, -y)
            panel(ctx, x - 150, y - 190, 300, 340, 1.0, r=24, accent=AMBER)
            task_icon(ctx, ic, x, y - 70, 110, 1.0, WHITE)
            label(ctx, lab, x, y + 40, 1.0, 22, WHITE, 2)
            cp = P(t, W_(13, w) + 0.1, W_(13, w) + 0.4, eback)
            coin(ctx, x, y + 100 - 20 * (1 - clamp(cp)), 26, clamp(cp))
            ctx.restore()
        ungroup(ctx, ta)
    # -- platform worker and aggregator
    pa = win(t, t14, t16 - 0.1)
    if pa > 0:
        group(ctx)
        ap = P(t, t14 - 0.1, t14 + 0.4, eback)
        ping = P(t, W_(14, "app") - 0.2, W_(14, "app") + 0.4)
        ctx.save(); ctx.translate(960, 560); SCy(ctx, clamp(ap, 0, 1.1)); ctx.translate(-960, -560)
        app_phone(ctx, 960, 560, 380, 1.0, t, ping=ping); ctx.restore()
        scooter(ctx, 1460, 800, 30, P(t, W_(14, "platform") - 0.4, W_(14, "platform")), spin=0)
        chip(ctx, "PLATFORM WORKER", 1460, 870, P(t, W_(14, "platform") - 0.2, W_(14, "platform") + 0.2), col=GOOD, size=28, fill=0.9, tcol=INK)
        # customer on the left, lines through the app
        ca = P(t, W_(15, "customer") - 0.3, W_(15, "customer"))
        figure(ctx, 470, 800, 60, WHITE, ca)
        chip(ctx, "CUSTOMER", 470, 870, ca, size=28, fill=0.2)
        arrow(ctx, 540, 640, 760, 560, P(t, W_(15, "connects") - 0.3, W_(15, "connects") + 0.3), AMBER, 6, 18, curve=-0.2)
        arrow(ctx, 1160, 560, 1380, 640, P(t, W_(15, "worker") - 0.3, W_(15, "worker") + 0.3), AMBER, 6, 18, curve=-0.2)
        ag = P(t, W_(15, "aggregator") - 0.3, W_(15, "aggregator") + 0.1)
        if ag > 0:
            chip(ctx, "AGGREGATOR = THE APP COMPANY", 960, 300, ag, col=AMBER, size=34, fill=0.95, tcol=INK)
        ungroup(ctx, pa)
    # -- gig workers > platform workers: two circles
    va = win(t, t16, t17 - 0.1)
    if va > 0:
        group(ctx)
        p1 = P(t, t16 - 0.1, t16 + 0.5, eback)
        ctx.set_source_rgba(*AMBER[:3], 0.12); ctx.arc(960, 590, 330 * clamp(p1, 0, 1.1), 0, 6.283); ctx.fill_preserve()
        ctx.set_source_rgba(*AMBER[:3], 0.8); ctx.set_line_width(4); ctx.stroke()
        label(ctx, "GIG WORKERS", 960, 330, p1, 30, AMBER2, 4); ctx.new_path()
        ctx.set_source_rgba(*GOOD[:3], 0.15); ctx.arc(860, 640, 170 * clamp(p1, 0, 1.1), 0, 6.283); ctx.fill_preserve()
        ctx.set_source_rgba(*GOOD[:3], 0.8); ctx.stroke()
        label(ctx, "PLATFORM", 860, 630, p1, 26, GOOD, 3); label(ctx, "WORKERS", 860, 664, p1, 26, GOOD, 3)
        scooter(ctx, 860, 760, 14, p1)
        wp = P(t, W_(16, "writer") - 0.3, W_(16, "writer") + 0.2, eback)
        ctx.save(); ctx.translate(1140, 560); SCy(ctx, clamp(wp, 0, 1.1)); ctx.translate(-1140, -560)
        task_icon(ctx, "laptop", 1140, 540, 110, 1.0, WHITE)
        font(ctx, 22, "Black"); text(ctx, "FREELANCE WRITER", 1140, 620, A_(WHITE, 1), align="center", spacing=2)
        font(ctx, 20, "Bold"); text(ctx, "a few regular clients", 1140, 652, A_(MUTED, 1), align="center")
        ctx.restore()
        chip(ctx, "GIG WORK, BUT NOT THROUGH AN APP", 960, 970 - 40, P(t, W_(16, "not") - 0.3, W_(16, "not")), col=AMBER, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, va)
    # -- full time or on the side
    fa = win(t, t17, t18 - 0.1)
    if fa > 0:
        group(ctx)
        for k, (lab, t0, bars) in enumerate((("FULL TIME", t17, ((0.0, 1.0, AMBER),)), ("ON THE SIDE", W_(17, "others"), ((0.0, 0.6, SLATE), (0.68, 0.9, AMBER))))):
            p = P(t, t0 - 0.2, t0 + 0.4)
            if p <= 0: continue
            y = 450 + k * 260
            figure(ctx, 380, y + 70, 48, WHITE, p)
            label(ctx, lab, 640, y - 30, p, 28, WHITE, 3, align="left")
            ctx.set_source_rgba(*hexc("2A3D63")[:3], p); rrect(ctx, 640, y, 900, 50, 12); ctx.fill()
            for (u0, u1, c) in bars:
                q = P(t, t0 + 0.1, t0 + 0.9)
                ctx.set_source_rgba(*c[:3], p); rrect(ctx, 640 + 900 * u0, y, max(1, 900 * (u1 - u0) * q), 50, 12); ctx.fill()
            if k == 1:
                font(ctx, 20, "Bold")
                text(ctx, "another job or classes", 640 + 900 * 0.3, y + 84, A_(MUTED, P(t, W_(17, "after") - 0.2, W_(17, "after") + 0.2)), align="center")
                text(ctx, "gig work", 640 + 900 * 0.79, y + 84, A_(AMBER2, P(t, W_(17, "side") - 0.2, W_(17, "side") + 0.2)), align="center")
        font(ctx, 20, "Bold"); text(ctx, "one working day", 1090, 920 - 40, A_(MUTED, P(t, t17, t17 + 0.4)), align="center")
        ungroup(ctx, fa)
    # -- NITI Aayog and the count
    na = win(t, t18, LE(20) + 0.6)
    if na > 0:
        group(ctx)
        ga = 1 - P(t, t19 - 0.2, t19 + 0.3)
        govt(ctx, 960, 720, 1.2, P(t, t18 - 0.1, t18 + 0.4) * ga)
        label(ctx, "GOVERNMENT'S POLICY THINK TANK", 960, 800, P(t, W_(18, "policy") - 0.3, W_(18, "policy")) * ga, 30, AMBER2, 3)
        ba = P(t, t19 - 0.2, t19 + 0.3)
        if ba > 0:
            base = 860; x1, x2 = 700, 1220; hmax = 520
            for (x, val, lab, col, t0, dash) in ((x1, 77, "2020-21", WHITE, W_(19, "seventy"), False), (x2, 235, "2029-30", GOOD, W_(20, "crore"), True)):
                q = P(t, t0 - 0.4, t0 + 0.6)
                if q <= 0: continue
                h = hmax * val / 235 * eo5(q)
                if dash:
                    ctx.set_source_rgba(*col[:3], 0.2 * ba); rrect(ctx, x - 90, base - h, 180, h, 10); ctx.fill()
                    ctx.set_source_rgba(*col[:3], ba); ctx.set_line_width(4); ctx.set_dash([12, 8]); rrect(ctx, x - 90, base - h, 180, h, 10); ctx.stroke(); ctx.set_dash([])
                else:
                    ctx.set_source_rgba(*col[:3], ba); rrect(ctx, x - 90, base - h, 180, h, 10); ctx.fill()
                label(ctx, lab, x, base + 44, ba * clamp(q * 3), 26, MUTED, 3)
            odo(ctx, "77 LAKH", x1, base - hmax * 77 / 235 - 30, 50, WHITE, P(t, W_(19, "seventy") - 0.2, W_(19, "lakh") + 0.4), a=ba)
            odo(ctx, "2.35 CRORE", x2, base - hmax - 30, 50, GOOD, P(t, W_(20, "crore") - 0.3, W_(20, "lakh") + 0.4), a=ba)
            chip(ctx, "EXPECTED, NOT COUNTED", x2, base - hmax - 110, P(t, W_(20, "expects") - 0.2, W_(20, "expects") + 0.2), col=GOOD, size=24, fill=0.2, tcol=GOOD)
            ctx.set_source_rgba(*SLATE[:3], ba); ctx.rectangle(520, base, 880, 4); ctx.fill()
        ungroup(ctx, na)
    ctx.restore()
    q_heading(ctx, t, t12, t13, 1, "Who is a gig worker")
    src_tag(ctx, SRC_N, win(t, t19, LE(20) + 0.3))
ev(L(12) - 0.6, "tyreroll", 0.5)
for _w in ("delivery", "ride", "cleaning", "design"): ev(W_(13, _w) - 0.3, "pop", 0.4); ev(W_(13, _w) + 0.1, "coinflip", 0.3)
ev(L(14) - 0.1, "pop", 0.4); ev(W_(14, "app") - 0.2, "ping", 0.4); ev(W_(14, "platform") - 0.4, "scooter", 0.3)
ev(W_(15, "connects") - 0.3, "whoosh", 0.3); ev(W_(15, "aggregator") - 0.3, "stamp", 0.35)
ev(L(16) - 0.1, "pop", 0.4); ev(W_(16, "writer") - 0.3, "type", 0.35)
ev(L(17) - 0.2, "slide", 0.3); ev(W_(17, "others") - 0.2, "slide", 0.3)
ev(L(18) - 0.1, "thud", 0.35); ev(W_(19, "seventy") - 0.4, "riser", 0.3); ev(W_(19, "seventy") - 0.2, "tick", 0.3)
ev(W_(20, "crore") - 0.4, "riser", 0.35); ev(W_(20, "crore") - 0.2, "tick", 0.3)


# =========================================================== E  how the pay is different (21-30)
def scene_pay(ctx, t):
    t21, t22, t23, t24, t25, t26, t27, t28, t29, t30 = (L(i) for i in range(21, 31))
    ctx.save(); cam(ctx, t, [(t21 - 0.6, 1.0, 960, 540), (t22 + 0.2, 1.0, 960, 560), (t24, 1.04, 1060, 600), (t25, 1.0, 960, 560),
                             (t26 + 0.3, 1.04, 960, 560), (t27, 1.0, 960, 540), (t28 + 0.2, 1.0, 960, 560), (t29, 1.0, 960, 540),
                             (t30, 1.0, 960, 560), (LE(30) + 0.5, 1.08, 960, 600)], wob=0.35)
    stage(ctx, 1.0, 0)
    # -- salary every month vs money task by task
    ca = win(t, t22, t25 - 0.1)
    if ca > 0:
        group(ctx)
        sa = P(t, t22 - 0.1, t22 + 0.4)
        label(ctx, "REGULAR JOB: A SALARY EVERY MONTH", 340, 300, sa, 26, WHITE, 3, align="left")
        for k in range(6):
            p = P(t, W_(22, "month") - 0.3 + k * 0.08, W_(22, "month") + k * 0.08, eback)
            x = 400 + k * 150
            ctx.set_source_rgba(*hexc("2A3D63")[:3], sa); rrect(ctx, x - 55, 330, 110, 120, 12); ctx.fill()
            font(ctx, 18, "Bold"); text(ctx, ("JAN", "FEB", "MAR", "APR", "MAY", "JUN")[k], x, 358, A_(MUTED, sa), align="center")
            coin(ctx, x, 405, 28, clamp(p))
        font(ctx, 22, "Bold"); text(ctx, "busy or slow, the same", 1320, 410, A_(AMBER2, P(t, W_(22, "busy") - 0.2, W_(22, "busy") + 0.2)), align="left")
        # gig: a meter line that steps up only on tasks, flat while waiting
        ga = P(t, t23 - 0.2, t23 + 0.3)
        if ga > 0:
            label(ctx, "GIG WORK: MONEY TASK BY TASK", 340, 560, ga, 26, WHITE, 3, align="left")
            x0, y0, wd = 360, 900, 1200
            ctx.set_source_rgba(*SLATE[:3], ga); ctx.rectangle(x0, y0, wd, 4); ctx.fill()
            segs = [(0.0, 0.08, 0), (0.08, 0.16, 1), (0.16, 0.34, 0), (0.34, 0.42, 1), (0.42, 0.5, 1), (0.5, 0.74, 0), (0.74, 0.82, 1), (0.82, 1.0, 0)]
            pr = P(t, t23 + 0.1, LE(24) - 0.2, LIN)
            ctx.set_source_rgba(*AMBER[:3], ga); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            v = 0.0; ctx.move_to(x0, y0)
            for (u0, u1, task) in segs:
                if u0 > pr: break
                u = min(u1, pr)
                v2 = v + (u - u0) / (u1 - u0) * (1 if task else 0)
                ctx.line_to(x0 + wd * u, y0 - 70 * v2)
                v = v + (1 if task and u >= u1 else 0) if u >= u1 else v
            ctx.stroke()
            wa = P(t, W_(24, "waiting") - 0.3, W_(24, "waiting") + 0.2)
            if wa > 0:
                for (u0, u1, task) in segs:
                    if task or u1 - u0 < 0.15: continue
                    font(ctx, 22, "Bold"); text(ctx, "waiting: ₹0" if u0 < 0.3 else "riding back: ₹0", x0 + wd * (u0 + u1) / 2, y0 + 40, A_(CORAL, wa), align="center")
            meter_box(ctx, 1640, 760, 36, ga, value="", on=1.0, flag=1.0)
        ungroup(ctx, ca)
    # -- a busy evening and a slow one (example)
    ea = win(t, t25, t27 - 0.1)
    if ea > 0:
        group(ctx)
        for k, (lab, n, t0) in enumerate((("BUSY EVENING", 14, W_(25, "fourteen")), ("SLOW EVENING", 4, W_(25, "four", 1)))):
            x = 620 + k * 680
            p = P(t, t0 - 0.3, t0 + 0.2)
            label(ctx, lab, x, 300, P(t, t25 + k * 0.3, t25 + 0.4 + k * 0.3), 30, WHITE if k == 0 else MUTED, 3)
            scooter(ctx, x - 150, 860, 22, p)
            for m in range(n):
                q = P(t, t0 - 0.2 + m * 0.05, t0 + 0.1 + m * 0.05, eback)
                if q <= 0: continue
                r, c = divmod(m, 4)
                ctx.save(); ctx.translate(x + 60 + c * 56, 820 - r * 54); SCy(ctx, clamp(q, 0, 1.1))
                ctx.set_source_rgba(*mixc(AMBER, hexc("8A6440"), 0.4)[:3], 1); rrect(ctx, -24, -24, 48, 46, 5); ctx.fill()
                ctx.set_source_rgba(1, 1, 1, 0.4); ctx.rectangle(-24, -6, 48, 6); ctx.fill(); ctx.restore()
            odo(ctx, f"{n} DELIVERIES", x, 400, 52, AMBER2 if k == 0 else CORAL, P(t, t0 - 0.2, t0 + 0.5))
            task_icon(ctx, "clock", x - 190, 290, 44, P(t, W_(26, "hours") - 0.3, W_(26, "hours")), WHITE)
        sh = P(t, W_(26, "same") - 0.3, W_(26, "same"))
        chip(ctx, "SAME HOURS ON THE ROAD", 960, 960 - 40, sh * (1 - P(t, W_(26, "money") - 0.3, W_(26, "money"))), col=WHITE, size=30, fill=0.9, tcol=INK)
        chip(ctx, "NOT THE SAME MONEY", 960, 960 - 40, P(t, W_(26, "money") - 0.3, W_(26, "money")), col=CORAL, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ea)
    # -- freedom
    fa = win(t, t27, t28 - 0.1)
    if fa > 0:
        group(ctx)
        label(ctx, "REAL FREEDOM", 960, 300, P(t, W_(27, "freedom") - 0.3, W_(27, "freedom")), 40, GOOD, 5)
        sp = P(t, W_(27, "student") - 0.3, W_(27, "student") + 0.2)
        figure(ctx, 600, 800, 70, WHITE, sp, prop="book")
        font(ctx, 24, "Black"); text(ctx, "A STUDENT", 600, 860, A_(WHITE, sp), align="center", spacing=2)
        font(ctx, 22, "Bold"); text(ctx, "two hours in the evening", 600, 896, A_(MUTED, sp), align="center")
        task_icon(ctx, "clock", 760, 560, 90, sp, AMBER2)
        ap = P(t, W_(27, "two", 1) - 0.3, W_(27, "two", 1) + 0.2)
        app_phone(ctx, 1260, 600, 300, ap, t, ping=ap, label="ORDER, APP 1", sub="ride  ·  1.8 km")
        app_phone(ctx, 1460, 640, 300, ap, t, ping=P(t, W_(27, "once") - 0.2, W_(27, "once") + 0.3), label="ORDER, APP 2", sub="delivery  ·  3 km")
        font(ctx, 24, "Black"); text(ctx, "TWO APPS AT ONCE", 1360, 860, A_(WHITE, ap), align="center", spacing=2)
        ungroup(ctx, fa)
    # -- income swings from week to week (example)
    wa = win(t, t28, t29 - 0.1)
    if wa > 0:
        group(ctx)
        label(ctx, "INCOME, WEEK BY WEEK", 960, 300, P(t, t28 - 0.1, t28 + 0.3), 30, WHITE, 3)
        vals = (0.8, 0.45, 0.95, 0.3, 0.65, 0.2, 0.85, 0.5)
        for k, v in enumerate(vals):
            q = P(t, t28 + k * 0.08, t28 + 0.4 + k * 0.08, eback)
            x = 520 + k * 120; h = 420 * v * clamp(q, 0, 1.1)
            col = mixc(CORAL, AMBER, v)
            ctx.set_source_rgba(*col[:3], 1); rrect(ctx, x - 40, 860 - h, 80, h, 8); ctx.fill()
            font(ctx, 18, "Bold"); text(ctx, f"W{k + 1}", x, 896, A_(MUTED, clamp(q)), align="center")
        ctx.set_source_rgba(*SLATE[:3], 1); ctx.rectangle(460, 860, 960, 4); ctx.fill()
        ungroup(ctx, wa)
    # -- what is missing
    ma = win(t, t29, LE(30) + 0.6)
    if ma > 0:
        group(ctx)
        items = (("PAID LEAVE", W_(29, "leave")), ("PROVIDENT FUND", W_(29, "fund")), ("PENSION", W_(29, "pension")))
        la = 1 - P(t, t30 - 0.3, t30 + 0.2)
        label(ctx, "WHAT A REGULAR JOB OFTEN COMES WITH", 960, 290, P(t, t29 - 0.1, t29 + 0.4) * la, 28, MUTED, 3)
        for k, (lab, t0) in enumerate(items):
            p = P(t, t0 - 0.3, t0 + 0.2, eback)
            if p <= 0: continue
            y = 380 + k * 150
            panel(ctx, 560, y - 55, 800, 110, la * clamp(p), r=20)
            label(ctx, lab, 640, y + 14, la * clamp(p), 36, WHITE, 3, align="left")
            cross_mark(ctx, 1280, y, 34, P(t, t0, t0 + 0.3)) if la > 0.5 else None
        chip(ctx, "USUALLY NOT FROM THE APP COMPANY", 960, 860, P(t, W_(29, "app") - 0.3, W_(29, "app")) * la, col=CORAL, size=28, fill=0.9, tcol=INK)
        sa = P(t, t30 - 0.2, t30 + 0.3)
        if sa > 0:
            tilt = 0.5 * P(t, W_(30, "accident") - 0.3, W_(30, "accident") + 0.3, eo3)
            scooter(ctx, 700, 860, 34, sa, tilt=tilt)
            stopped = t > W_(30, "stops") - 0.1
            meter_box(ctx, 1300, 560, 70, sa, value="0" if stopped else "180", on=0.4 if stopped else 1.0, flag=0 if stopped else 1)
            if stopped: stamp(ctx, "THE METER STOPS", 1300, 780, t, W_(30, "stops"), 60, CORAL, rot=-0.05)
        ungroup(ctx, ma)
    ctx.restore()
    q_heading(ctx, t, t21, t22, 2, "How the pay is different")
    example_tag(ctx, win(t, t25, t27 - 0.1) + win(t, t28, t29 - 0.1))
ev(L(21) - 0.6, "tyreroll", 0.5)
for _k in range(6): ev(W_(22, "month") - 0.3 + _k * 0.08, "coinflip", 0.25)
ev(L(23) - 0.1, "meterflag", 0.35)
for _k in range(4): ev(L(23) + 0.3 + _k * 0.6, "meter", 0.2)
ev(W_(24, "waiting") - 0.3, "blip", 0.3)
ev(W_(25, "fourteen") - 0.3, "boxes", 0.35); ev(W_(25, "four", 1) - 0.3, "boxes", 0.25)
ev(W_(26, "same") - 0.3, "clocktick", 0.3); ev(W_(26, "money") - 0.3, "stamp", 0.3)
ev(W_(27, "freedom") - 0.3, "chime", 0.35); ev(W_(27, "two", 1) - 0.3, "ping", 0.35); ev(W_(27, "once") - 0.2, "ping", 0.3)
for _k in range(8): ev(L(28) + _k * 0.08, "pop", 0.18)
for _w in ("leave", "fund", "pension"): ev(W_(29, _w) - 0.3, "pop", 0.35); ev(W_(29, _w), "buzz", 0.25)
ev(W_(30, "accident") - 0.3, "brake", 0.35); ev(W_(30, "stops") - 0.1, "powerdown", 0.4); ev(W_(30, "stops"), "stamp", 0.4)


# =========================================================== F  what protection is coming (31-45)
BIHAR = (85.1, 25.6); BLR = (77.6, 12.97)
def scene_protect(ctx, t):
    tt = {i: L(i) for i in range(31, 46)}
    ctx.save(); cam(ctx, t, [(tt[31] - 0.6, 1.0, 960, 540), (tt[32] + 0.2, 1.0, 960, 560), (tt[33], 1.0, 960, 560), (tt[34], 1.0, 960, 540),
                             (tt[35], 1.0, 960, 560), (tt[36] + 0.3, 1.04, 1060, 560), (tt[37], 1.0, 960, 560), (tt[38], 1.0, 960, 560),
                             (tt[39], 1.0, 960, 540), (tt[40], 1.0, 960, 560), (W_(40, "bengaluru"), 1.06, 900, 600), (tt[41], 1.0, 960, 540),
                             (W_(42, "eleven"), 1.0, 960, 540), (tt[43], 1.0, 960, 540), (tt[44], 1.0, 960, 540), (tt[45] - 0.15, 1.0, 960, 540), (tt[45] + 0.5, 1.35, 900, 720),
                             (LE(45) + 0.5, 1.45, 880, 720)], wob=0.35)
    stage(ctx, 1.0, 0)
    # -- the labour codes come into force
    ba = win(t, tt[32], tt[33] - 0.1)
    if ba > 0:
        group(ctx)
        bp = P(t, tt[32] - 0.1, tt[32] + 0.5, eback)
        ctx.save(); ctx.translate(960, 600); SCy(ctx, clamp(bp, 0, 1.1)); ctx.translate(-960, -600)
        law_book(ctx, 960, 600, 440, 1.0, "LABOUR CODES", "INDIA", col=hexc("8A2E3B")); ctx.restore()
        stamp(ctx, "IN FORCE: 21 NOV 2025", 960, 880, t, W_(32, "november") - 0.2, 54, GOOD, rot=-0.05)
        ungroup(ctx, ba)
    # -- old laws had two boxes; the gig worker fits neither
    oa = win(t, tt[33], tt[34] - 0.1)
    if oa > 0:
        group(ctx)
        for k, (lab, x) in enumerate((("FACTORY", 640), ("OFFICE", 1280))):
            p = P(t, tt[33] - 0.1 + k * 0.2, tt[33] + 0.3 + k * 0.2, eback)
            if p <= 0: continue
            ctx.set_source_rgba(*SLATE[:3], 0.35 * clamp(p)); rrect(ctx, x - 200, 420, 400, 380, 18); ctx.fill()
            ctx.set_source_rgba(*WHITE[:3], 0.6 * clamp(p)); ctx.set_line_width(3); rrect(ctx, x - 200, 420, 400, 380, 18); ctx.stroke()
            if k == 0: factory(ctx, x, 740, 60, clamp(p), t, 0.6, lit=0.5)
            else: govt(ctx, x, 740, 0.8, clamp(p))
            label(ctx, lab, x, 400, clamp(p), 30, WHITE, 4)
            label(ctx, "ONE FIXED EMPLOYER", x, 840, P(t, W_(33, "fixed") - 0.3, W_(33, "fixed")), 22, MUTED, 3)
        gp = P(t, W_(33, "gig") - 0.3, W_(33, "gig") + 0.3)
        if gp > 0:
            bob = 20 * math.sin(t * 4)
            scooter(ctx, 960, 690 + bob * 0.2, 22, gp)
            cross_mark(ctx, 960, 470, 40, P(t, W_(33, "fit") - 0.2, W_(33, "fit") + 0.2))
            chip(ctx, "GIG WORKERS DID NOT FIT", 960, 920, P(t, W_(33, "fit") - 0.2, W_(33, "fit") + 0.2), col=CORAL, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, oa)
    # -- defined in law for the first time
    da = win(t, tt[34], tt[35] - 0.1)
    if da > 0:
        group(ctx)
        law_book(ctx, 520, 620, 360, P(t, tt[34] - 0.1, tt[34] + 0.3), "LABOUR CODES", "INDIA")
        label(ctx, "FOR THE FIRST TIME, THE LAW DEFINES", 1180, 360, P(t, W_(34, "first") - 0.3, W_(34, "first")), 28, WHITE, 3)
        for k, (lab, w) in enumerate((("GIG WORK", "gig"), ("PLATFORM WORK", "platform"), ("AGGREGATORS", "aggregators"))):
            p = P(t, W_(34, w) - 0.3, W_(34, w) + 0.2, eback)
            if p <= 0: continue
            y = 470 + k * 140
            panel(ctx, 880, y - 50, 600, 100, clamp(p), r=18, accent=GOOD)
            label(ctx, lab, 940, y + 12, clamp(p), 34, WHITE, 3, align="left")
            tick_mark(ctx, 1420, y, 30, P(t, W_(34, w), W_(34, w) + 0.3))
        ungroup(ctx, da)
    # -- 1-2% of turnover, capped at 5% of payouts, into a fund
    fa = win(t, tt[35], tt[39] - 0.1)
    if fa > 0:
        group(ctx)
        cut = P(t, W_(35, "one") - 0.3, W_(35, "two") + 0.3)
        tb = P(t, tt[35] - 0.1, tt[35] + 0.5)
        la = 1 - P(t, tt[37] - 0.3, tt[37] + 0.2)
        if la > 0:
            label(ctx, "APP COMPANY'S YEARLY TURNOVER", 260, 330, tb * la, 24, MUTED, 3, align="left")
            ctx.set_source_rgba(*SLATE[:3], tb * la); rrect(ctx, 260, 360, 1100 * eo5(tb), 80, 12); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], tb * la); rrect(ctx, 260 + 1100 * 0.985 - 40 * cut, 360 - 60 * cut, 1100 * 0.015 + 4, 80, 6); ctx.fill()
            chip(ctx, "1 TO 2% TOWARDS SOCIAL SECURITY", 920, 490, cut * la, col=AMBER, size=28, fill=0.9, tcol=INK)
            cp = P(t, tt[36] - 0.2, tt[36] + 0.4)
            if cp > 0:
                label(ctx, "WHAT IT PAYS ITS GIG AND PLATFORM WORKERS", 260, 590, cp * la, 24, MUTED, 3, align="left")
                ctx.set_source_rgba(*hexc("2A3D63")[:3], cp * la); rrect(ctx, 260, 620, 800 * eo5(cp), 70, 12); ctx.fill()
                capx = 260 + 800 * 0.05
                ctx.set_source_rgba(*CORAL[:3], cp * la); ctx.set_line_width(5); ctx.set_dash([10, 6]); ctx.move_to(capx, 600); ctx.line_to(capx, 710); ctx.stroke(); ctx.set_dash([])
                chip(ctx, "CAP: 5% OF THIS", capx + 150, 750, P(t, W_(36, "five") - 0.3, W_(36, "five")) * la, col=CORAL, size=28, fill=0.9, tcol=INK)
        # board of three
        bd = win(t, tt[37], tt[38] - 0.1)
        if bd > 0:
            label(ctx, "A NATIONAL BOARD OVERSEES THE SCHEMES", 960, 340, bd, 30, WHITE, 3)
            ctx.set_source_rgba(*hexc("5B4632")[:3], bd); rrect(ctx, 560, 640, 800, 50, 14); ctx.fill()
            for k, (lab, w) in enumerate((("GOVERNMENT", "government"), ("COMPANIES", "companies"), ("WORKERS", "workers"))):
                p = P(t, W_(37, w) - 0.3, W_(37, w) + 0.2, eback)
                x = 680 + k * 280
                figure(ctx, x, 640, 54, (WHITE, AMBER2, GOOD)[k], clamp(p) * bd)
                chip(ctx, lab, x, 760, clamp(p) * bd, col=(WHITE, AMBER, GOOD)[k], size=24, fill=0.2)
        # the fund
        ja = P(t, tt[38] - 0.2, tt[38] + 0.3)
        if ja > 0:
            fr = 0.75 * P(t, tt[38], LE(38))
            fund_jar(ctx, 760, 860, 300, 420, fr, ja, label="SOCIAL SECURITY FUND", coins=P(t, tt[38], LE(38), LIN))
            for k, (ic, lab, w) in enumerate((("accident", "ACCIDENT COVER", "accident"), ("health", "HEALTH", "health"), ("oldage", "SUPPORT IN OLD AGE", "old"))):
                p = P(t, W_(38, w) - 0.3, W_(38, w) + 0.2, eback)
                if p <= 0: continue
                y = 450 + k * 150
                panel(ctx, 1040, y - 55, 520, 110, clamp(p), r=18)
                task_icon(ctx, ic, 1110, y, 60, clamp(p), AMBER2)
                label(ctx, lab, 1170, y + 12, clamp(p), 28, WHITE, 2, align="left")
        ungroup(ctx, fa)
    # -- one ID that works in every state, and follows a worker who moves
    ia = win(t, tt[39], tt[41] - 0.1)
    if ia > 0:
        group(ctx)
        mp = P(t, tt[40] - 0.3, tt[40] + 0.3)
        country_shape(ctx, "356", 1250, 600, 560, hexc("22324F"), mp)
        fr_ = india_frame(1250, 600, 560)
        bx, by = fr_(*BIHAR); lx, ly = fr_(*BLR)
        cp = P(t, tt[39] - 0.2, tt[39] + 0.4, eback)
        mv = P(t, W_(40, "bihar") - 0.2, W_(40, "bengaluru") + 0.3, eio)
        cx_ = mix(960, mix(bx, lx, mv), mp); cy_ = mix(560, mix(by, ly, mv) - 90, mp)
        sc = mix(1.0, 0.45, mp)
        if mp > 0:
            pin(ctx, bx, by, P(t, W_(40, "bihar") - 0.3, W_(40, "bihar")), AMBER)
            font(ctx, 26, "Black"); text(ctx, "BIHAR", bx + 30, by + 10, A_(WHITE, P(t, W_(40, "bihar") - 0.3, W_(40, "bihar"))))
            pin(ctx, lx, ly, P(t, W_(40, "bengaluru") - 0.3, W_(40, "bengaluru")), GOOD)
            font(ctx, 26, "Black"); text(ctx, "BENGALURU", lx + 30, ly + 10, A_(WHITE, P(t, W_(40, "bengaluru") - 0.3, W_(40, "bengaluru"))))
            arrow(ctx, bx, by, lx, ly, P(t, W_(40, "bihar"), W_(40, "bengaluru") + 0.2), AMBER, 5, 18, curve=0.3, dash=True)
        id_card(ctx, cx_, cy_, 520 * sc * clamp(cp, 0, 1.1), clamp(cp), "e-SHRAM", "ONE ID", "WORKS IN EVERY STATE", glow_=P(t, W_(39, "every") - 0.3, W_(39, "every")))
        chip(ctx, "BENEFITS FOLLOW THE WORKER", 560, 900, P(t, W_(40, "follow") - 0.3, W_(40, "follow")), col=GOOD, size=30, fill=0.9, tcol=INK)
        chip(ctx, "ACCOUNT NUMBER LINKED TO AADHAAR", 560, 300, P(t, W_(40, "link") - 0.3, W_(40, "link")) * (1 - P(t, LE(40) - 0.2, LE(40) + 0.2)), col=AMBER, size=26, fill=0.2)
        ungroup(ctx, ia)
    # -- registrations: 31 crore, of which 11.5 lakh platform workers
    ra = win(t, tt[41], tt[43] - 0.1)
    if ra > 0:
        group(ctx)
        sp = P(t, tt[41] - 0.1, tt[41] + 0.5)
        S0 = 520
        ctx.set_source_rgba(*SLATE[:3], 0.5 * sp); ctx.rectangle(400, 360, S0 * eo5(sp), S0 * eo5(sp)); ctx.fill()
        ctx.set_source_rgba(*WHITE[:3], 0.4 * sp); ctx.set_line_width(2); ctx.rectangle(400, 360, S0 * eo5(sp), S0 * eo5(sp)); ctx.stroke()
        odo(ctx, "31 CRORE+", 1320, 470, 90, WHITE, P(t, W_(41, "thirty") - 0.3, W_(41, "crore") + 0.4), a=sp)
        label(ctx, "UNORGANISED WORKERS REGISTERED, JAN 2026", 1320, 530, P(t, W_(41, "registered") - 0.3, W_(41, "registered")), 22, MUTED, 2)
        pp = P(t, W_(42, "eleven") - 0.3, W_(42, "eleven") + 0.3)
        if pp > 0:
            side = S0 * math.sqrt(11.5e5 / 31.48e7)
            glow(ctx, 400 + S0 - side / 2 - 20, 360 + S0 - side / 2 - 20, 80, AMBER, 0.5 * pp)
            ctx.set_source_rgba(*AMBER[:3], pp); ctx.rectangle(400 + S0 - side - 20, 360 + S0 - side - 20, side, side); ctx.fill()
            arrow(ctx, 1100, 720, 400 + S0 - 10, 360 + S0 - 40, pp, AMBER, 5, 18, curve=0.2)
            odo(ctx, "11.5 LAKH", 1320, 700, 76, AMBER2, P(t, W_(42, "eleven") - 0.2, W_(42, "thousand") + 0.4))
            label(ctx, "PLATFORM WORKERS, AUG 2026", 1320, 760, pp, 22, MUTED, 2)
            font(ctx, 20, "Bold"); text(ctx, "drawn to scale: the small square", 1320, 800, A_(MUTED, pp), align="center")
        ungroup(ctx, ra)
    # -- health cover in the budget
    ha = win(t, tt[43], tt[44] - 0.1)
    if ha > 0:
        group(ctx)
        hp = P(t, tt[43] - 0.1, tt[43] + 0.5, eback)
        id_card(ctx, 960, 600, 640 * clamp(hp, 0, 1.1), clamp(hp), "AYUSHMAN BHARAT", "HEALTH COVER", "FOR PLATFORM WORKERS", col=hexc("2E9E6B"), glow_=P(t, W_(43, "health") - 0.2, W_(43, "health") + 0.3))
        chip(ctx, "BUDGET 2025-26", 960, 330, P(t, W_(43, "budget") - 0.3, W_(43, "budget")), size=30, fill=0.2)
        ungroup(ctx, ha)
    # -- it depends
    qa = win(t, tt[44], tt[45] - 0.1)
    if qa > 0:
        group(ctx)
        label(ctx, "HOW MUCH THIS HELPS DEPENDS ON", 960, 330, P(t, tt[44], tt[44] + 0.4), 30, WHITE, 3)
        for k, (lab, w) in enumerate((("HOW THE RULES ARE PUT INTO PRACTICE", "rules"), ("HOW MANY WORKERS SIGN UP", "sign"))):
            p = P(t, W_(44, w) - 0.3, W_(44, w) + 0.2, eback)
            if p <= 0: continue
            y = 500 + k * 200
            panel(ctx, 360, y - 70, 1200, 140, clamp(p), r=20, accent=AMBER)
            label(ctx, lab, 420, y + 12, clamp(p), 32, WHITE, 2, align="left")
            font(ctx, 70, "Black"); text(ctx, "?", 1490, y + 26, A_(AMBER2, clamp(p)), align="center")
        ungroup(ctx, qa)
    # -- the spare tyre being fitted
    sa = P(t, tt[45] - 0.3, tt[45] + 0.2)
    if sa > 0:
        ground(ctx, 880, sa, hexc("1E2638"))
        TS2 = 60; TXc = 1100
        fit = P(t, tt[45] + 0.2, LE(45) - 0.2)
        f1 = clamp(fit * 1.4)
        taxi_big(ctx, TXc, 880, TS2, sa, boot=1.0, spare=f1 if f1 >= 1 else 0.0, t=t)
        x0 = TXc - TS2 * 4.5; yc = 880 - TS2 * 0.55 - TS2 * 1.7
        tx, ty = x0 + TS2 * 9 * 0.11, yc - TS2 * 0.25
        if f1 < 1:
            ctx.set_source_rgba(*CORAL[:3], sa * (1 - f1)); ctx.set_line_width(4); ctx.set_dash([10, 8]); ctx.arc(tx, ty, TS2 * 0.62, 0, 6.283); ctx.stroke(); ctx.set_dash([])
            tyre(ctx, mix(tx - 330, tx, eo3(f1)), mix(ty + 150, ty, eo3(f1)), TS2 * 0.62, sa, rot=-t * 3 * (1 - f1))
        for k, lab in enumerate(("CODE", "FUND", "ID", "HEALTH")):
            bp_ = P(t, tt[45] + 0.6 + k * 0.35, tt[45] + 0.9 + k * 0.35)
            if bp_ <= 0: continue
            wrench(ctx, tx + 70, ty - 30 + k * 20, 80, bp_ * (1 - P(t, tt[45] + 0.9 + k * 0.35, tt[45] + 1.1 + k * 0.35)), rot=-1.2 + bp_)
            chip(ctx, lab, 500, 600 + k * 70, bp_, col=GOOD, size=26, fill=0.9, tcol=INK)
        label(ctx, "THE SPARE TYRE, BEING FITTED", 1000, 540, P(t, W_(45, "spare") - 0.3, W_(45, "spare")), 34, AMBER2, 4)
    ctx.restore()
    q_heading(ctx, t, tt[31], tt[32], 3, "What protection is coming")
    src_tag(ctx, SRC_C, win(t, tt[32], tt[39] - 0.3))
    src_tag(ctx, SRC_E, win(t, tt[39], tt[43] - 0.3))
    src_tag(ctx, SRC_B, win(t, tt[43], tt[44] - 0.3))
ev(L(31) - 0.6, "tyreroll", 0.5)
ev(L(32) - 0.1, "thud", 0.4); ev(W_(32, "november") - 0.2, "stamp", 0.5)
ev(L(33) - 0.1, "pop", 0.3); ev(L(33) + 0.1, "pop", 0.3); ev(W_(33, "gig") - 0.3, "scooter", 0.3); ev(W_(33, "fit") - 0.2, "buzz", 0.35)
for _w in ("gig", "platform", "aggregators"): ev(W_(34, _w) - 0.3, "pop", 0.35); ev(W_(34, _w), "tick", 0.25)
ev(L(35) - 0.1, "slide", 0.3); ev(W_(35, "one") - 0.3, "snip", 0.4)
ev(L(36) - 0.2, "slide", 0.3); ev(W_(36, "five") - 0.3, "clunk", 0.35)
for _w in ("government", "companies", "workers"): ev(W_(37, _w) - 0.3, "pop", 0.3)
ev(L(38) - 0.2, "pour", 0.35)
for _w in ("accident", "health", "old"): ev(W_(38, _w) - 0.3, "pop", 0.3)
ev(L(39) - 0.2, "pop", 0.4); ev(W_(39, "every") - 0.3, "shimmer", 0.35)
ev(L(40) - 0.3, "whoosh", 0.3); ev(W_(40, "bihar") - 0.3, "pin", 0.35); ev(W_(40, "bengaluru") - 0.3, "pin", 0.35)
ev(W_(41, "thirty") - 0.4, "riser", 0.3); ev(W_(41, "thirty") - 0.2, "tick", 0.3)
ev(W_(42, "eleven") - 0.3, "blip", 0.4)
ev(L(43) - 0.1, "pop", 0.4); ev(W_(43, "health") - 0.2, "chime", 0.3)
for _w in ("rules", "sign"): ev(W_(44, _w) - 0.3, "pop", 0.3)
ev(L(45) - 0.3, "boot", 0.35)
for _k in range(4): ev(L(45) + 0.6 + _k * 0.35, "ratchet", 0.4)


# =========================================================== G  recap (46-50)
def scene_recap(ctx, t):
    t46, t47 = L(46), L(47)
    ctx.save(); cam(ctx, t, [(t46 - 0.4, 1.04, 960, 560), (t47, 1.0, 960, 540), (LE(50) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Let us put it together", 300, t, t46 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t47 - 0.3, t47))
    cards = (("PAID TASK BY TASK", "Like a taxi meter that runs only with a passenger inside", 47),
             ("77 LAKH, MAY TRIPLE", "NITI Aayog's count for 2020-21, and its projection for 2029-30", 48),
             ("FREEDOM, AND SWINGS", "Flexible hours, but income can swing and cover is thin", 49),
             ("APPS NOW PAY IN", "The new labour codes ask app companies to put money aside", 50))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 330 + k * 420; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 195, y - 270, 390, 520, 1.0, r=26, accent=AMBER)
        if k == 0: meter_box(ctx, x, y - 90, 34, 1.0, value="120", on=1.0, flag=1.0)
        elif k == 1: worker_rows(ctx, x - 120, y - 110, 6, 6, 26, t, L(48) - 0.3, WHITE, 1.0, gap=48, stagger=0.02); worker_rows(ctx, x - 120, y - 30, 6, 6, 26, t, L(48), GOOD, 1.0, gap=48, stagger=0.02, dashed_from=0)
        elif k == 2:
            for m, v in enumerate((0.8, 0.3, 0.9, 0.4, 0.6)):
                ctx.set_source_rgba(*mixc(CORAL, AMBER, v)[:3], 1); rrect(ctx, x - 120 + m * 50, y - 10 - 160 * v, 36, 160 * v, 6); ctx.fill()
        else: fund_jar(ctx, x, y - 10, 140, 200, 0.6, 1.0, label=None)
        font(ctx, 26, "Black"); lines_in(ctx, big, x, y + 110, 360, 32, A_(AMBER2, 1))
        font(ctx, 22, "Bold"); lines_in(ctx, small, x, y + 180, 350, 28, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(46) - 0.3, "riser", 0.35)
for _l in (47, 48, 49, 50): ev(L(_l) - 0.3, "pop", 0.45)


# =========================================================== H  take-away (51-52)
def scene_take(ctx, t):
    t51, t52 = L(51), L(52)
    ha = P(t, t51 - 0.1, t51 + 0.3) * (1 - P(t, t52 - 0.4, t52))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t51 - 0.5, 1.0, 960, 540), (t52, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0)
        headline(ctx, "One thing to take with you", 540, t, t51, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t52 - 0.2, t52 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t52 - 0.2, 1.06, 960, 600), (W_(52, "purpose"), 1.0, 960, 580), (LE(52) + 1.5, 0.96, 960, 560)], wob=0.3)
        group(ctx)
        street(ctx, t, 0, 1.0); lamp(ctx, 300)
        fit = P(t, W_(52, "fitted") - 0.4, W_(52, "fitted") + 0.4)
        taxi_big(ctx, 960, 880, 46, 1.0, boot=1.0, spare=fit, t=t)
        if fit < 1:
            x0 = 960 - 46 * 4.5; yc = 880 - 46 * 0.55 - 46 * 1.7
            ctx.set_source_rgba(*CORAL[:3], 1 - fit); ctx.set_line_width(4); ctx.set_dash([10, 8]); ctx.arc(x0 + 46 * 9 * 0.11, yc - 46 * 0.25, 46 * 0.62, 0, 6.283); ctx.stroke(); ctx.set_dash([])
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "THE SPARE TYRE DOES NOT COME WITH THE CAR", 960, 250, P(t, W_(52, "spare") - 0.3, W_(52, "spare")), col=WHITE, size=36, fill=0.9, tcol=INK)
        chip(ctx, "IT HAS TO BE FITTED ON PURPOSE", 960, 340, P(t, W_(52, "fitted") - 0.3, W_(52, "fitted")), col=AMBER, size=40, fill=0.95, tcol=INK)
ev(L(51) - 0.3, "riser", 0.4); ev(W_(52, "spare") - 0.3, "chime", 0.35); ev(W_(52, "fitted") - 0.3, "ratchet", 0.45); ev(W_(52, "purpose"), "boot", 0.35)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(52) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: NITI Aayog, Ministry of Labour (PIB), Union Budget. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(52) + 0.8, "chime", 0.5)


# =========================================================== edit plan
OUT_T = LE(52) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_taxi, "tyre", 1.0), (L(10) - 0.3, scene_q, "cut", 0.18), (L(12) - 0.6, scene_who, "tyre", 1.0),
    (L(21) - 0.6, scene_pay, "tyre", 1.0), (L(31) - 0.6, scene_protect, "tyre", 1.0),
    (L(46) - 0.4, scene_recap, "zoom", 0.6), (L(51) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The taxi meter"), (L(10), "Three questions"), (L(12), "Who is a gig worker"),
            (L(21), "How the pay is different"), (L(31), "What protection is coming"), (L(46), "Recap"), (L(51), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(52) + 0.5, DUR + 1)]
QSPAN = [(L(12), L(21)), (L(21), L(31)), (L(31), L(46))]
QLAB = ("WHO", "PAY", "PROTECTION")
TRACK_END = L(46)
TRACK_HIDE = [(L(12) - 0.6, L(13) + 0.2), (L(21) - 0.6, L(22) + 0.1), (L(31) - 0.6, L(32) + 0.1)]
LEAKS = [L(10) - 0.3, L(25) - 0.2, L(38) - 0.3, L(46) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(46), L(46) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "seventy"), W_(1, "crore"), W_(19, "seventy"), W_(20, "crore"), W_(41, "thirty"), W_(42, "eleven")]
AUD = dict(drops=[L(1) - 0.2, L(3) - 0.4, W_(9, "without") - 0.5, W_(30, "stops") - 0.5, W_(42, "eleven") - 0.5],
           progB=[(L(21), L(31))], progC=L(31), intro=L(3),
           beat=[(L(13) + 0.4, L(21) - 0.4), (L(22), L(31) - 0.4), (L(34), L(46) - 0.4), (L(47), L(51) - 0.4)],
           bass0=L(3) + 0.4, take=L(51),
           arp=[(L(4), L(10) - 0.4), (L(27), L(29) - 0.4), (LE(52) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(47) + 0.2], outro=LE(52) + 0.9)
