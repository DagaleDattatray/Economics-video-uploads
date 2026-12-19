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
from obj7 import light_leak, figure, figure_row, paint_blur
from obj18 import SCy
from obj6 import hourglass
from obj9 import stall, office, coin
from obj5 import jar
from obj41 import magnifier
from fx3 import rain
from obj4 import factory, truck, stopwatch
from obj7 import bus
from obj29 import pill
from obj47 import route, lock_dial
from obj48 import *
from obj48 import _r, SCx
SRC_W = "Source: PIB factsheet on UDAN (20 Oct 2026)"
SRC_J = "Source: Civil Aviation Ministry via PIB (17 Jul 2026)"
SRC_R = "Source: Civil Aviation Ministry via PIB (21 Jan 2026)"
SRC_C = "Source: CAG audit report No. 22 of 2023 (10 Aug 2023)"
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
RED = hexc("E8625D")


def stage(ctx, a=1.0, floor=0, grid=0.0, warm=0.05):
    """dark stage with a soft blue and amber glow from above"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("101C38")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 3000, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *AMBER[:3], warm * a); sp.add_color_stop_rgba(1, *AMBER[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if grid > 0:
        ctx.set_source_rgba(*BLUE[:3], 0.05 * grid * a); ctx.set_line_width(1)
        for x in range(-400, W + 400, 60): ctx.new_path(); ctx.move_to(x, -400); ctx.line_to(x, H + 400); ctx.stroke()
        for y in range(-400, H + 400, 60): ctx.new_path(); ctx.move_to(-400, y); ctx.line_to(W + 400, y); ctx.stroke()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def sky_stage(ctx, a=1.0, dusk=0.0):
    """a night sky with a faint horizon glow"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1430")[:3], a); g.add_color_stop_rgba(1, *mixc(hexc("1C2E58"), hexc("3A2E4A"), dusk)[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 3000, H + 800); ctx.fill()
    for k in range(40):
        x = _r(k, 11) * W; y = _r(k, 12) * 500
        ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.25 * a * (0.5 + 0.5 * _r(k, 13))); ctx.arc(x, y, 1.6, 0, 6.283); ctx.fill()


def bar(ctx, x, base, w, h, col, a=1.0):
    if a <= 0 or h <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, base - h, w, h, min(14, h / 2)); ctx.fill()


def fuel_drum(ctx, x, base, s, a=1.0, col=hexc("3E6FB8")):
    """a jet fuel drum"""
    if a <= 0: return
    w = s * 0.7; h = s
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, base - h, w, h, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a)
    for f in (0.25, 0.75): ctx.new_path(); ctx.rectangle(x - w / 2, base - h * f - 4, w, 8); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*SOLE[:3], 0.9 * a); rrect(ctx, x - w * 0.32, base - h * 0.62, w * 0.64, h * 0.24, 6); ctx.fill()
    font(ctx, s * 0.09, "Black"); rtext(ctx, "JET FUEL", x, base - h * 0.46, A_(INK, a), align="center")


def arc_path(ctx, x0, y0, x1, y1, p, col, a=1.0, lw=3, lift=0.25):
    """a curved flight path drawn progressively"""
    if p <= 0 or a <= 0: return None
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - math.hypot(x1 - x0, y1 - y0) * lift
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(lw)
    n = 30; pts = []
    for k in range(int(n * clamp(p)) + 1):
        u = k / n
        x = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1
        y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1
        pts.append((x, y))
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.stroke()
    return pts[-1]


def podium(ctx, cx, base, a=1.0, lit=0.0):
    """three steps; India on the third"""
    if a <= 0: return
    for rank, dx, h in ((2, -230, 190), (1, 0, 270), (3, 230, 130)):
        col = mixc(SLATE, AMBER, lit) if rank == 3 else hexc("2C3F66")
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx + dx - 105, base - h, 210, h, 10); ctx.fill()
        font(ctx, 64, "Black"); rtext(ctx, str(rank), cx + dx, base - h / 2 + 22, A_(WHITE if rank != 3 else INK, a * (0.5 if rank != 3 else 1.0)), align="center")
    flag_circle(ctx, "in", cx + 230, base - 130 - 56, 40, a * lit)


def broken_road(ctx, x0, x1, y, gap0, gap1, a=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*TAR[:3], a)
    ctx.rectangle(x0, y - 26, gap0 - x0, 52); ctx.rectangle(gap1, y - 26, x1 - gap1, 52); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a)
    for xs, xe in ((x0, gap0), (gap1, x1)):
        x = xs + 20
        while x < xe - 50: ctx.new_path(); ctx.rectangle(x, y - 3, 34, 6); ctx.fill(); x += 70
    # jagged ends
    ctx.set_source_rgba(*hexc("0A1224")[:3], a)
    for xe, sgn in ((gap0, -1), (gap1, 1)):
        ctx.new_path(); ctx.move_to(xe, y - 30)
        for k in range(7): ctx.line_to(xe + sgn * (8 + 10 * (k % 2)), y - 30 + k * 10)
        ctx.line_to(xe, y + 32); ctx.close_path(); ctx.fill()


def support_meter(ctx, x, y, w, v, a=1.0, lab="SUPPORT"):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*SLATE[:3], 0.6 * a); rrect(ctx, x - w / 2, y - 14, w, 28, 14); ctx.fill()
    if v > 0: ctx.new_path(); ctx.set_source_rgba(*mixc(CORAL, AMBER, clamp(v * 2))[:3], a); rrect(ctx, x - w / 2, y - 14, w * clamp(v), 28, 14); ctx.fill()
    label(ctx, lab, x, y - 30, a, size=20, col=MUTED)


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.06, 900, 560), (W_(0, "seventy") + 0.3, 1.0, 960, 540), (t1, 1.04, 900, 560),
                             (t2, 1.0, 960, 540), (LE(2) + 0.6, 1.03, 960, 550)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.6)
    mp = P(t, 0.2, 0.9)
    group(ctx)
    india(ctx, 700, 580, 780, mp)
    n_old = int(74 * P(t, W_(0, "seventy") - 0.3, W_(0, "airports") + 0.2))
    p_new = P(t, W_(0, "counted") - 0.2, W_(0, "sixty") + 0.6)
    pulse = P(t, t1, t1 + 0.4) * (1 - P(t, t2 - 0.3, t2))
    airport_dots(ctx, 700, 580, 780, n_old, 92, p_new, mp, t)
    if pulse > 0:
        f = india_proj(700, 580, 780)
        for k in range(74, 166):
            x, y = f(*DOTS[k]); r = 10 + 10 * ((t * 1.5 + _r(k, 2)) % 1)
            ctx.new_path(); ctx.set_source_rgba(*SKY[:3], 0.35 * pulse * (1 - ((t * 1.5 + _r(k, 2)) % 1))); ctx.set_line_width(2); ctx.arc(x, y, r, 0, 6.283); ctx.stroke()
    ungroup(ctx, 1 - 0.7 * P(t, t2 - 0.4, t2))
    font(ctx, 18, "Bold"); text(ctx, "DOTS ARE ILLUSTRATIVE, NOT EXACT PLACES", 1460, 960, A_(MUTED, 0.8 * mp * (1 - P(t, t2 - 0.3, t2))), align="center", spacing=2)
    a_n = 1 - P(t, t2 - 0.4, t2)
    if a_n > 0:
        group(ctx)
        odo(ctx, "74", 1460, 440, 150, AMBER2, P(t, W_(0, "seventy") - 0.2, W_(0, "airports") + 0.2))
        label(ctx, "WORKING AIRPORTS, 2014", 1460, 500, P(t, W_(0, "airports") - 0.3, W_(0, "airports")), size=26, col=WHITE)
        odo(ctx, "166", 1460, 720, 170, SKY, P(t, W_(0, "hundred") - 0.2, W_(0, "sixty") + 0.4))
        label(ctx, "OCTOBER 2026", 1460, 780, P(t, W_(0, "october") - 0.3, W_(0, "october")), size=26, col=WHITE)
        chip(ctx, "MANY IN SMALL TOWNS", 1460, 880, P(t, W_(1, "small") - 0.3, W_(1, "small")), col=SKY, size=26, fill=0.2, tcol=WHITE)
        ungroup(ctx, a_n)
    # a small plane crosses during the questions
    fp = P(t, t2 - 0.2, LE(2) + 0.4)
    if fp > 0:
        x, y = mix(300, 1800, eio(fp)), 640 - 140 * math.sin(math.pi * fp)
        turboprop(ctx, x, y, 120, P(t, t2 - 0.2, t2 + 0.2), -0.05 + 0.1 * fp, t)
    ctx.restore()
    if t > t2 - 0.4:
        qchips(ctx, t, [("WHO PAYS?", W_(2, "who")), ("HAS IT WORKED?", W_(2, "worked")), ("WHY DO ROUTES STOP?", W_(2, "stop") - 0.3)], 300, a=P(t, t2 - 0.3, t2))
    src_tag(ctx, SRC_W, P(t, t0 + 0.4, t0 + 0.9) * (1 - P(t, t2 - 0.3, t2)))
ev(0.25, "whoosh", 0.3)
for _k in range(8): ev(W_(0, "seventy") - 0.2 + _k * 0.12, "blip", 0.12)
ev(W_(0, "seventy") - 0.2, "counter", 0.4); ev(W_(0, "hundred") - 0.2, "counter", 0.4)
for _k in range(10): ev(W_(0, "counted") + _k * 0.15, "pop", 0.12)
ev(L(1) - 0.1, "ping", 0.3); ev(L(2) - 0.2, "plane", 0.4)
for _s in (W_(2, "who"), W_(2, "worked"), W_(2, "stop") - 0.3): ev(_s - 0.1, "pop", 0.3)


# =========================================================== B  story: the hawai chappal (3-7)
def scene_story(ctx, t):
    T = [L(i) for i in range(3, 9)]
    ctx.save(); cam(ctx, t, [(T[0] - 0.6, 1.14, 960, 600), (W_(3, "rubber"), 1.04, 960, 560), (T[1], 1.0, 960, 540),
                             (W_(4, "fly") + 0.3, 1.06, 960, 500), (T[2], 1.0, 960, 540), (T[3], 1.03, 960, 540),
                             (T[4], 1.0, 960, 540), (LE(7), 1.05, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.2, warm=0.12)
    # --- the chappal and its wings (3-5)
    a1 = 1 - P(t, T[3] - 0.4, T[3] + 0.1)
    if a1 > 0:
        group(ctx)
        cin = P(t, T[0] - 0.3, T[0] + 0.3, eback)
        wing = P(t, W_(4, "fly") - 0.5, W_(4, "fly") + 0.3, eback)
        up = P(t, W_(4, "fly") - 0.2, W_(4, "fly") + 1.2, eio)
        mv = P(t, T[2] - 0.3, T[2] + 0.6, eio)
        cx = mix(960, 560, mv); cy = mix(620, 600, mv) - 90 * up + 14 * math.sin(t * 2.2) * wing
        s = mix(330, 260, mv)
        if cin > 0:
            ctx.save(); ctx.translate(cx, cy); SC(ctx, clamp(cin, 0.01, 1.1)); ctx.translate(-cx, -cy)
            chappal(ctx, cx - s * 0.24, cy, s, 1.0, -0.12, wing, t, flip=True)
            chappal(ctx, cx + s * 0.24, cy + 20, s, 1.0, 0.12, wing, t)
            ctx.restore()
        label(ctx, "HAWAI CHAPPALS", 960, 880, P(t, W_(3, "hawai") - 0.3, W_(3, "hawai")) * (1 - mv), size=34, col=AMBER2)
        font(ctx, 22, "Bold"); text(ctx, "SIMPLE RUBBER SLIPPERS", 960, 920, A_(MUTED, P(t, W_(3, "rubber") - 0.3, W_(3, "rubber")) * (1 - mv)), align="center", spacing=2)
        chip(ctx, "2016: A NEW SCHEME", 960, 300, P(t, W_(4, "sixteen") - 0.3, W_(4, "sixteen")) * (1 - P(t, W_(4, "someone") - 0.3, W_(4, "someone"))), col=AMBER, size=30, fill=0.2)
        chip(ctx, "IF YOU WEAR THESE, YOU SHOULD BE ABLE TO FLY", 960, 300, P(t, W_(4, "someone") - 0.2, W_(4, "someone") + 0.2) * (1 - mv), col=AMBER, size=30, fill=0.95, tcol=INK)
        # UDAN name card (5)
        na = P(t, T[2] - 0.2, T[2] + 0.3)
        if na > 0:
            font(ctx, 150, "Black"); rtext(ctx, "UDAN", 1320, 470, A_(AMBER2, na), align="center")
            words = (("U", "de", "ude"), ("D", "esh", "desh"), ("", "ka", "ka"), ("A", "am", "aam"), ("N", "agrik", "nagrik"))
            x = 1040
            font(ctx, 46, "Black")
            for k, (cap, rest, key) in enumerate(words):
                wa = P(t, W_(5, key) - 0.3, W_(5, key))
                if wa <= 0: x += 112; continue
                if cap:
                    rtext(ctx, cap, x, 580, A_(AMBER2, wa)); xx = x + rw(ctx, cap)
                    font(ctx, 46, "Bold"); rtext(ctx, rest, xx, 580, A_(WHITE, wa)); font(ctx, 46, "Black")
                else:
                    font(ctx, 46, "Bold"); rtext(ctx, rest, x, 580, A_(MUTED, wa)); font(ctx, 46, "Black")
                x += (130 if k != 2 else 70)
            chip(ctx, "LET THE COMMON CITIZEN OF THE COUNTRY FLY", 1320, 680, P(t, W_(5, "means") - 0.3, W_(5, "means")), col=GOOD, size=26, fill=0.9, tcol=INK)
        ungroup(ctx, a1)
    # --- first flight, Shimla to Delhi (6)
    a2 = P(t, T[3] - 0.3, T[3] + 0.2) * (1 - P(t, T[4] - 0.4, T[4] + 0.1))
    if a2 > 0:
        group(ctx)
        hills(ctx, 640, 1.0, t)
        sx, sy, dx, dy = 520, 560, 1440, 780
        ctx.new_path(); ctx.set_source_rgba(*AMBER2[:3], 1.0); ctx.arc(sx, sy, 12, 0, 6.283); ctx.fill()
        ctx.new_path(); ctx.set_source_rgba(*SKY[:3], 1.0); ctx.arc(dx, dy, 12, 0, 6.283); ctx.fill()
        label(ctx, "SHIMLA", sx, sy + 56, P(t, W_(6, "shimla") - 0.3, W_(6, "shimla")), size=34, col=WHITE)
        label(ctx, "DELHI", dx, dy + 56, P(t, W_(6, "delhi") - 0.3, W_(6, "delhi")), size=34, col=WHITE)
        fp = P(t, W_(6, "took") - 0.3, LE(6) + 0.2)
        pt = arc_path(ctx, sx, sy, dx, dy, fp, AMBER, 0.9, lw=4, lift=0.4)
        if pt and fp < 1: turboprop(ctx, pt[0], pt[1] - 20, 110, 1.0, 0.18 * (fp - 0.4), t)
        if fp >= 1: turboprop(ctx, dx - 40, dy - 30, 110, 1.0, 0.0, t, gear=1.0)
        chip(ctx, "THE FIRST UDAN FLIGHT: APRIL 2017", 960, 320, P(t, W_(6, "april") - 0.3, W_(6, "april")), col=AMBER, size=32, fill=0.95, tcol=INK)
        ungroup(ctx, a2)
    # --- road against flight (7)
    a3 = P(t, T[4] - 0.3, T[4] + 0.2)
    if a3 > 0:
        group(ctx)
        hills(ctx, 700, 1.0, t)
        rp = clamp((t - W_(7, "journey")) / max(1.0, LE(7) - W_(7, "journey") + 2.0)) * 0.35
        bx, by = hill_road(ctx, 240, 900, 1680, 520, rp, 1.0)
        bus(ctx, bx, by + 8, 28, P(t, W_(7, "road") - 0.6, W_(7, "road") - 0.3))
        chip(ctx, "BY ROAD: A DAY OR MORE", 560, 980 - 120, P(t, W_(7, "road") - 0.3, W_(7, "road")), col=CORAL, size=26, fill=0.9, tcol=INK)
        fp = P(t, W_(7, "trip") - 0.2, W_(7, "hour") + 0.6, eio)
        if fp > 0:
            x = mix(240, 1680, fp); y = 400 - 60 * math.sin(math.pi * fp)
            ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], 0.7); ctx.set_line_width(3); ctx.set_dash([12, 10]); ctx.move_to(240, 400); ctx.line_to(x, y); ctx.stroke(); ctx.set_dash([])
            turboprop(ctx, x, y, 110, 1.0, 0.0, t)
        chip(ctx, "BY AIR: AN HOUR OR TWO", 1380, 300, P(t, W_(7, "hour") - 0.3, W_(7, "hour")), col=GOOD, size=30, fill=0.95, tcol=INK)
        label(ctx, "A HILL TOWN", 1680, 470, P(t, W_(7, "hill") - 0.3, W_(7, "hill")), size=24, col=MUTED)
        ungroup(ctx, a3)
    ctx.restore()
    example_tag(ctx, P(t, T[4], T[4] + 0.4))
ev(L(3) - 0.2, "rush", 0.25); ev(L(3) + 0.05, "squish", 0.35); ev(W_(4, "sixteen") - 0.2, "panelclick", 0.3)
ev(W_(4, "fly") - 0.4, "flap", 0.45); ev(W_(4, "fly") - 0.2, "whooshup", 0.35)
for _k, _w in enumerate(("ude", "desh", "aam", "nagrik")): ev(W_(5, _w) - 0.2, "pop", 0.2)
ev(L(5) - 0.1, "chime", 0.3); ev(W_(5, "means") - 0.2, "ding", 0.3)
ev(L(6) - 0.3, "whoosh", 0.3); ev(W_(6, "took") - 0.3, "takeoff", 0.5); ev(W_(6, "april") - 0.2, "stamp", 0.3)
ev(L(7) - 0.3, "whoosh", 0.3); ev(W_(7, "road") - 0.5, "bus", 0.35); ev(W_(7, "trip") - 0.2, "plane", 0.4)


# =========================================================== C  three questions (8-9)
def scene_q(ctx, t):
    t0 = L(8)
    stage(ctx, 1.0, 0, grid=0.4)
    headline(ctx, "So, three questions", 300, t, t0, 64, WHITE, hi={2})
    items = (("Who pays for a plane to a small town?", "pay", W_(9, "who")), ("Has it worked?", "map", W_(9, "worked")),
             ("Why do so many routes stop?", "stop", W_(9, "why") - 0.3))
    for k, (s, kind, tk) in enumerate(items):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 520
        ctx.save(); ctx.translate(x, 600); SC(ctx, clamp(p, 0, 1.2)); ctx.translate(-x, -600)
        panel(ctx, x - 230, 420, 460, 360, 1.0)
        font(ctx, 22, "Bold"); text(ctx, f"QUESTION {k + 1}", x, 470, A_(AMBER2, 1.0), align="center", spacing=6)
        if kind == "pay":
            turboprop(ctx, x - 20, 580, 110, 1.0, 0.0, t); coin(ctx, x + 120, 630, 26, 1.0)
        elif kind == "map":
            india(ctx, x, 590, 170, 1.0); airport_dots(ctx, x, 590, 170, 20, 30, 1.0, 1.0, t)
        else:
            arc_path(ctx, x - 140, 640, x + 60, 600, 1.0, AMBER, 0.9, lw=4, lift=0.3); cross_mark(ctx, x + 110, 600, 44, 1.0)
        font(ctx, 26, "Bold"); lines_in(ctx, s, x, 720, 380, 34, WHITE)
        ctx.restore()
ev(L(8) - 0.1, "whoosh", 0.3)
for _s in (W_(9, "who"), W_(9, "worked"), W_(9, "why") - 0.3): ev(_s - 0.3, "panelclick", 0.4)


# =========================================================== D  who pays (10-19)
def scene_pay(ctx, t):
    T = [L(i) for i in range(10, 21)]
    keys = [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[2], 1.03, 960, 560), (T[3], 1.0, 960, 540), (T[4], 1.04, 960, 560),
            (T[6], 1.0, 960, 540), (W_(16, "viability"), 1.05, 960, 560), (T[7], 1.0, 960, 540), (T[8], 1.03, 960, 540),
            (T[9], 1.0, 960, 540), (LE(19), 1.04, 960, 560)]
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    ctx.restore()
    q_heading(ctx, t, T[0], T[1] - 0.2, 1, "Who pays")
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    # --- 1: the far village bus (11)
    a1 = P(t, T[1] - 0.2, T[1] + 0.3) * (1 - P(t, T[2] - 0.3, T[2] + 0.1))
    if a1 > 0:
        group(ctx)
        ground(ctx, 800, 1.0, hexc("17294A"))
        bx = mix(-200, 640, P(t, T[1] - 0.2, W_(11, "village") + 0.3, eo3))
        bus(ctx, bx, 800, 120, 1.0)
        for k in range(2): figure(ctx, bx - 60 + k * 90, 760, 22, SKY, P(t, W_(11, "few") - 0.2, W_(11, "few") + 0.1))
        chip(ctx, "FEW PEOPLE TRAVEL EACH DAY", 640, 420, P(t, W_(11, "few") - 0.3, W_(11, "few")), col=SKY, size=26, fill=0.2, tcol=WHITE)
        gp = P(t, W_(11, "ticket") - 0.4, W_(11, "ticket") + 0.2)
        if gp > 0: gap_bars(ctx, 1380, 780, 360, 130, 0.0, gp)
        chip(ctx, "TICKETS DO NOT COVER THE COST", 1380, 340, P(t, W_(11, "cover") - 0.3, W_(11, "cover")), col=CORAL, size=26, fill=0.9, tcol=INK)
        ungroup(ctx, a1)
    # --- 2: full or half empty, the plane costs the same (12)
    a2 = P(t, T[2] - 0.2, T[2] + 0.3) * (1 - P(t, T[3] - 0.3, T[3] + 0.1))
    if a2 > 0:
        group(ctx)
        full = [True] * 24
        half = [(k % 4 in (0, 3)) and k < 20 or k in (1, 6) for k in range(24)]
        cabin(ctx, 640, 640, 6, 54, P(t, T[2], T[2] + 0.6), 1.0, filled=full)
        cabin(ctx, 1280, 640, 6, 54, P(t, W_(12, "plane") - 0.2, W_(12, "plane") + 0.4), 1.0, filled=half)
        label(ctx, "FULL", 640, 905, P(t, W_(12, "full") - 0.3, W_(12, "full")), size=30, col=WHITE)
        label(ctx, "HALF EMPTY", 1280, 905, P(t, W_(12, "half") - 0.3, W_(12, "half")), size=30, col=WHITE)
        sa = P(t, W_(12, "costs") - 0.3, W_(12, "costs"))
        chip(ctx, "ALMOST THE SAME COST TO FLY", 960, 360, sa, col=AMBER, size=30, fill=0.95, tcol=INK)
        if sa > 0:
            font(ctx, 90, "Black"); text(ctx, "=", 960, 680, A_(WHITE, sa), align="center")
        ungroup(ctx, a2)
    # --- 3: airlines bid for the route (13)
    a3 = P(t, T[3] - 0.2, T[3] + 0.3) * (1 - P(t, T[4] - 0.3, T[4] + 0.1))
    if a3 > 0:
        group(ctx)
        asks = (230, 160, 90)
        win_ = P(t, W_(13, "least") - 0.2, W_(13, "least") + 0.3)
        for k, h in enumerate(asks):
            p = P(t, W_(13, "bid") - 0.3 + k * 0.15, W_(13, "bid") + k * 0.15, eback)
            if p <= 0: continue
            x = 960 + (k - 1) * 380
            ctx.save(); ctx.translate(x, 640); SC(ctx, clamp(p, 0.01, 1.1)); ctx.translate(-x, -640)
            hl = win_ if k == 2 else 0.0
            panel(ctx, x - 150, 430, 300, 420, 1.0, accent=GOOD if hl > 0.5 else None)
            font(ctx, 24, "Black"); text(ctx, f"AIRLINE {'ABC'[k]}", x, 480, A_(WHITE, 1.0), align="center", spacing=3)
            hh = h * P(t, W_(13, "asks") - 0.3, W_(13, "asks") + 0.3)
            bar(ctx, x, 780, 90, hh, mixc(AMBER, GOOD, hl), 1.0)
            font(ctx, 20, "Bold"); text(ctx, "SUPPORT ASKED", x, 820, A_(MUTED, 1.0), align="center", spacing=2)
            ctx.restore()
        if win_ > 0: stamp(ctx, "WINS THE ROUTE", 1340, 355, t, W_(13, "wins") - 0.2, 40, GOOD, -0.06)
        chip(ctx, "AIRLINES BID FOR A ROUTE", 960, 320, P(t, W_(13, "bid") - 0.3, W_(13, "bid")) * (1 - win_), col=AMBER, size=30, fill=0.2)
        font(ctx, 18, "Bold"); text(ctx, "ILLUSTRATIVE", 960, 900, A_(MUTED, 0.8), align="center", spacing=3)
        ungroup(ctx, a3)
    # --- 4: capped and normal seats (14-15)
    a4 = P(t, T[4] - 0.2, T[4] + 0.3) * (1 - P(t, T[6] - 0.3, T[6] + 0.1))
    if a4 > 0:
        group(ctx)
        lit = P(t, W_(14, "capped") - 0.3, W_(14, "capped") + 0.2)
        cabin(ctx, 960, 650, 6, 56, P(t, T[4], T[4] + 0.7), 1.0, n_cap=12, lit=lit)
        chip(ctx, "PART OF THE SEATS: A CAPPED, LOW FARE", 520, 470, P(t, W_(14, "capped") - 0.3, W_(14, "capped")), col=AMBER, size=24, fill=0.95, tcol=INK)
        chip(ctx, "THE REST: NORMAL PRICES", 1400, 830, P(t, W_(15, "normal") - 0.3, W_(15, "normal")), col=SLATE, size=24, fill=0.8, tcol=WHITE)
        ep = P(t, W_(15, "earn") - 0.3, W_(15, "earn") + 0.3)
        if ep > 0:
            for k in range(3): coin(ctx, 1400 + (k - 1) * 56, 760 - 20 * math.sin(k + t * 3) * (1 - ep), 22, clamp(ep * 3 - k))
        ungroup(ctx, a4)
    # --- 5: the government fills the gap (16)
    a5 = P(t, T[6] - 0.2, T[6] + 0.3) * (1 - P(t, T[7] - 0.3, T[7] + 0.1))
    if a5 > 0:
        group(ctx)
        gp = P(t, T[6] - 0.2, T[6] + 0.4)
        fill_ = P(t, W_(16, "gap") - 0.3, W_(16, "gap") + 0.6, eo3)
        gap_bars(ctx, 960, 820, 420, 220, fill_, gp, w=200)
        chip(ctx, "THE GOVERNMENT PAYS THE GAP", 1480, 420, P(t, W_(16, "gap") - 0.3, W_(16, "gap")), col=AMBER, size=24, fill=0.95, tcol=INK)
        arrow(ctx, 1380, 465, 1200, 510, P(t, W_(16, "gap") - 0.1, W_(16, "gap") + 0.4), AMBER, 5, 16)
        chip(ctx, "VIABILITY GAP FUNDING", 960, 320, P(t, W_(16, "viability") - 0.3, W_(16, "viability")), col=AMBER, size=34, fill=0.2)
        ungroup(ctx, a5)
    # --- 6: fuel tax and airport charges (17)
    a6 = P(t, T[7] - 0.2, T[7] + 0.3) * (1 - P(t, T[8] - 0.3, T[8] + 0.1))
    if a6 > 0:
        group(ctx)
        fp = P(t, T[7] - 0.1, T[7] + 0.4, eback)
        if fp > 0:
            ctx.save(); ctx.translate(620, 780); SC(ctx, clamp(fp, 0.01, 1.1)); ctx.translate(-620, -780)
            fuel_drum(ctx, 620, 780, 260, 1.0); ctx.restore()
        chip(ctx, "STATES CUT THE TAX ON JET FUEL", 620, 380, P(t, W_(17, "tax") - 0.3, W_(17, "tax")), col=AMBER, size=24, fill=0.2)
        arrow(ctx, 780, 470, 780, 640, P(t, W_(17, "cut") - 0.2, W_(17, "cut") + 0.3), GOOD, 7, 22)
        ap = P(t, W_(17, "airports") - 0.4, W_(17, "airports"), eback)
        if ap > 0:
            ctx.save(); ctx.translate(1340, 780); SC(ctx, clamp(ap, 0.01, 1.1)); ctx.translate(-1340, -780)
            small_airport(ctx, 1340, 780, 220, 1.0, 1.0, t, "AIRPORT"); ctx.restore()
        chip(ctx, "AIRPORTS LOWER SOME CHARGES", 1340, 380, P(t, W_(17, "lower") - 0.3, W_(17, "lower")), col=AMBER, size=24, fill=0.2)
        arrow(ctx, 1580, 470, 1580, 640, P(t, W_(17, "lower") - 0.2, W_(17, "lower") + 0.3), GOOD, 7, 22)
        ungroup(ctx, a6)
    # --- 7: money paid so far (18)
    a7 = P(t, T[8] - 0.2, T[8] + 0.3) * (1 - P(t, T[9] - 0.3, T[9] + 0.1))
    if a7 > 0:
        group(ctx)
        odo(ctx, "₹5,091 CRORE", 960, 520, 120, AMBER2, P(t, W_(18, "five") - 0.2, W_(18, "crore") + 0.3))
        label(ctx, "SUPPORT PAID, UP TO 15 OCTOBER 2026", 960, 600, P(t, W_(18, "paid") - 0.3, W_(18, "paid")), size=28, col=WHITE)
        cp = P(t, W_(18, "five") - 0.2, W_(18, "rupees") + 0.4)
        for k in range(14):
            q = clamp(cp * 1.6 - k * 0.05)
            if q <= 0: continue
            x = 960 + (k - 6.5) * 58
            coin(ctx, x, mix(300, 790 - (k % 3) * 18, eo3(q)), 24, clamp(q * 3))
        ground(ctx, 820, 1.0, hexc("17294A"))
        ungroup(ctx, a7)
    # --- 8: three years, then stand alone (19)
    a8 = P(t, T[9] - 0.2, T[9] + 0.3)
    if a8 > 0:
        group(ctx)
        yp = clamp((t - W_(19, "three")) / max(0.6, W_(19, "after") - W_(19, "three")))
        for k in range(3):
            x = 500 + k * 300
            q = clamp(yp * 3 - k)
            ctx.new_path(); ctx.set_source_rgba(*SLATE[:3], 0.5); rrect(ctx, x, 700, 280, 50, 14); ctx.fill()
            if q > 0: ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], 1.0); rrect(ctx, x, 700, 280 * q, 50, 14); ctx.fill()
            label(ctx, f"YEAR {k + 1}", x + 140, 800, P(t, W_(19, "three") - 0.3, W_(19, "three")), size=24, col=WHITE)
        chip(ctx, "HELP FOR THREE YEARS", 800, 600, P(t, W_(19, "help") - 0.3, W_(19, "help")), col=AMBER, size=26, fill=0.2)
        alone = P(t, W_(19, "stand") - 0.4, W_(19, "stand") + 0.8, eio)
        px = mix(1000, 1560, alone); py = mix(640, 520, alone)
        turboprop(ctx, px, py, 130, P(t, W_(19, "help") - 0.3, W_(19, "help")), -0.12 * alone, t)
        chip(ctx, "THEN IT SHOULD STAND ON ITS OWN", 1400, 360, P(t, W_(19, "stand") - 0.3, W_(19, "stand")), col=GOOD, size=28, fill=0.9, tcol=INK)
        chip(ctx, "NOT MEANT TO LAST FOREVER", 960, 300, P(t, T[9] - 0.2, T[9] + 0.2) * (1 - P(t, W_(19, "stand") - 0.5, W_(19, "stand") - 0.2)), col=SLATE, size=26, fill=0.7, tcol=WHITE)
        ungroup(ctx, a8)
    ctx.restore()
    src_tag(ctx, SRC_W, P(t, T[3], T[3] + 0.4) * (1 - P(t, LE(19) - 0.2, LE(19) + 0.2)))
ev(L(10) - 0.1, "whoosh", 0.3); ev(L(11), "bus", 0.4); ev(W_(11, "few") - 0.2, "pop", 0.2); ev(W_(11, "cover") - 0.2, "error", 0.3)
ev(L(12) - 0.2, "whoosh", 0.3); ev(W_(12, "plane") - 0.2, "plane", 0.3); ev(W_(12, "costs") - 0.2, "ding", 0.3)
for _k in range(3): ev(W_(13, "bid") - 0.3 + _k * 0.15, "panelclick", 0.25)
ev(W_(13, "asks") - 0.2, "rise", 0.25); ev(W_(13, "wins") - 0.2, "stamp", 0.45)
ev(L(14) - 0.2, "whoosh", 0.3); ev(W_(14, "capped") - 0.2, "chime", 0.3); ev(W_(15, "earn") - 0.2, "coins", 0.3)
ev(L(16) - 0.2, "whoosh", 0.3); ev(W_(16, "gap") - 0.2, "fill", 0.4); ev(W_(16, "viability") - 0.2, "ding", 0.35)
ev(L(17) - 0.2, "whoosh", 0.3); ev(L(17) + 0.1, "clank", 0.3); ev(W_(17, "cut") - 0.1, "slide", 0.3); ev(W_(17, "lower") - 0.1, "slide", 0.3)
ev(L(18) - 0.2, "whoosh", 0.3); ev(W_(18, "five") - 0.2, "counter", 0.4); ev(W_(18, "five") - 0.1, "coins", 0.4)
ev(L(19) - 0.2, "whoosh", 0.3)
for _k in range(3): ev(W_(19, "three") + _k * 0.35, "tick", 0.25)
ev(W_(19, "stand") - 0.3, "takeoff", 0.4)


# =========================================================== E  has it worked (20-25)
PAIRS = [(0, 3), (1, 7), (2, 9), (4, 12), (5, 14), (6, 11), (8, 15), (10, 13), (0, 40), (3, 52), (7, 61), (2, 80), (9, 95), (12, 101),
         (1, 110), (5, 120), (6, 130), (11, 140), (13, 150), (4, 160), (15, 77), (14, 88), (8, 99), (10, 133)]


def scene_work(ctx, t):
    T = [L(i) for i in range(20, 27)]
    keys = [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[2], 1.03, 1000, 560), (T[3], 1.0, 960, 540), (T[4], 1.04, 960, 560),
            (T[5], 1.0, 960, 540), (LE(25), 1.04, 960, 560)]
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    ctx.restore()
    q_heading(ctx, t, T[0], T[1] - 0.2, 2, "Has it worked")
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    # --- 1: routes, airports, flights, passengers (21-22)
    a1 = P(t, T[1] - 0.2, T[1] + 0.3) * (1 - P(t, T[3] - 0.3, T[3] + 0.1))
    if a1 > 0:
        group(ctx)
        india(ctx, 520, 600, 600, 1.0)
        f = india_proj(520, 600, 600)
        rp = P(t, W_(21, "seventy") - 0.3, W_(22, "flights") + 0.5)
        for k, (i, j) in enumerate(PAIRS):
            q = clamp(rp * len(PAIRS) * 0.5 - k * 0.5)
            if q <= 0: continue
            (x0, y0), (x1, y1) = f(*DOTS[i]), f(*DOTS[j])
            arc_path(ctx, x0, y0, x1, y1, q, AMBER, 0.55, lw=2, lift=0.2)
        airport_dots(ctx, 520, 600, 600, 74, 92, P(t, W_(21, "ninety") - 0.3, W_(21, "airports") + 0.3), 1.0, t)
        tiles = (("679", "ROUTES STARTED", W_(21, "seventy") - 0.2, W_(21, "routes") + 0.2),
                 ("95", "AIRPORTS, HELIPORTS AND WATER AERODROMES", W_(21, "ninety") - 0.2, W_(21, "airports") + 0.2),
                 ("3.58 LAKH", "FLIGHTS", W_(22, "three") - 0.2, W_(22, "flights") + 0.2),
                 ("1.68 CRORE", "PASSENGERS", W_(22, "crore") - 0.4, W_(22, "passengers") + 0.2))
        for k, (s, lab, ta, tb) in enumerate(tiles):
            x = 1150 + (k % 2) * 420; y = 420 + (k // 2) * 290
            pa = P(t, ta - 0.3, ta)
            if pa <= 0: continue
            panel(ctx, x - 190, y - 100, 380, 230, pa)
            odo(ctx, s, x, y + 20, 64 if len(s) > 4 else 84, AMBER2 if k < 2 else SKY, P(t, ta, tb), pa)
            font(ctx, 18, "Bold"); lines_in(ctx, lab, x, y + 70, 340, 24, A_(WHITE, pa))
        chip(ctx, "BY JULY 2026", 1360, 860, P(t, W_(21, "july") - 0.3, W_(21, "july")), col=SLATE, size=22, fill=0.7, tcol=WHITE)
        ungroup(ctx, a1)
    # --- 2: third largest domestic market (23)
    a2 = P(t, T[3] - 0.2, T[3] + 0.3) * (1 - P(t, T[4] - 0.3, T[4] + 0.1))
    if a2 > 0:
        group(ctx)
        gr = P(t, W_(23, "grown") - 0.3, W_(23, "fast") + 0.4)
        arrow(ctx, 260, 820, 720, 420, gr, GOOD, 10, 30)
        chip(ctx, "FLYING IN INDIA HAS GROWN FAST", 520, 340, P(t, W_(23, "grown") - 0.3, W_(23, "grown")), col=GOOD, size=26, fill=0.2)
        pp = P(t, W_(23, "third") - 0.4, W_(23, "third"), eback)
        if pp > 0:
            ctx.save(); ctx.translate(1300, 820); SC(ctx, clamp(pp, 0.01, 1.1)); ctx.translate(-1300, -820)
            podium(ctx, 1300, 820, 1.0, P(t, W_(23, "third") - 0.1, W_(23, "third") + 0.3)); ctx.restore()
        chip(ctx, "3RD LARGEST MARKET FOR FLIGHTS INSIDE A COUNTRY", 1300, 360, P(t, W_(23, "market") - 0.3, W_(23, "market")), col=AMBER, size=24, fill=0.95, tcol=INK)
        ungroup(ctx, a2)
    # --- 3: the record day (24)
    a3 = P(t, T[4] - 0.2, T[4] + 0.3) * (1 - P(t, T[5] - 0.3, T[5] + 0.1))
    if a3 > 0:
        group(ctx)
        odo(ctx, "5,38,429", 960, 560, 150, AMBER2, P(t, W_(24, "record") - 0.1, W_(24, "people") + 0.2))
        label(ctx, "PEOPLE FLEW WITHIN INDIA IN ONE DAY", 960, 640, P(t, W_(24, "people") - 0.3, W_(24, "people")), size=30, col=WHITE)
        chip(ctx, "A RECORD: 23 NOVEMBER 2025", 960, 380, P(t, W_(24, "november") - 0.3, W_(24, "november")), col=AMBER, size=30, fill=0.95, tcol=INK)
        for k in range(5):
            fp = clamp((t - W_(24, "record") - k * 0.5) / 3.2)
            if fp <= 0 or fp >= 1: continue
            turboprop(ctx, mix(-150, 2070, fp), 800 - k * 22, 60, 0.7, 0.0, t)
        ungroup(ctx, a3)
    # --- 4: more flying, more airports (25)
    a4 = P(t, T[5] - 0.2, T[5] + 0.3)
    if a4 > 0:
        group(ctx)
        ia = P(t, W_(25, "indians") - 0.3, W_(25, "indians"))
        for k in range(8):
            figure(ctx, 340 + k * 64, 760, 26, SKY if k % 2 else AMBER, ia * clamp(P(t, W_(25, "indians") - 0.2, W_(25, "flying") + 0.3) * 8 - k))
        arrow(ctx, 560, 520, 560, 380, ia, GOOD, 8, 24)
        label(ctx, "MORE PEOPLE FLYING", 560, 860, ia, size=30, col=WHITE)
        ta = P(t, W_(25, "towns") - 0.3, W_(25, "towns"))
        for k in range(3):
            small_airport(ctx, 1200 + k * 200, 760, 70, ta * clamp(P(t, W_(25, "towns") - 0.2, W_(25, "airport") + 0.2) * 3 - k), 1.0, t)
        arrow(ctx, 1400, 520, 1400, 380, ta, GOOD, 8, 24)
        label(ctx, "MORE TOWNS WITH AN AIRPORT", 1400, 860, ta, size=30, col=WHITE)
        ungroup(ctx, a4)
    ctx.restore()
    src_tag(ctx, SRC_J, P(t, T[1], T[1] + 0.4) * (1 - P(t, T[3] - 0.3, T[3])))
    src_tag(ctx, SRC_W, P(t, T[3], T[3] + 0.4) * (1 - P(t, T[4] - 0.3, T[4])))
    src_tag(ctx, SRC_R, P(t, T[4], T[4] + 0.4) * (1 - P(t, T[5] - 0.3, T[5])))
ev(L(20) - 0.1, "whoosh", 0.3); ev(L(21) - 0.2, "whoosh", 0.25)
ev(W_(21, "seventy") - 0.2, "counter", 0.35); ev(W_(21, "ninety") - 0.2, "counter", 0.35)
for _k in range(10): ev(W_(21, "ninety") + _k * 0.1, "pop", 0.1)
ev(W_(22, "three") - 0.2, "counter", 0.35); ev(W_(22, "crore") - 0.4, "counter", 0.35); ev(W_(22, "flights") - 0.3, "jet", 0.25)
ev(L(23) - 0.2, "whoosh", 0.3); ev(W_(23, "grown") - 0.2, "riser", 0.3); ev(W_(23, "third") - 0.3, "stamp", 0.35)
ev(L(24) - 0.2, "whoosh", 0.3); ev(W_(24, "record") - 0.2, "counter", 0.45); ev(W_(24, "record"), "jet", 0.3)
ev(L(25) - 0.2, "whoosh", 0.3); ev(W_(25, "indians") - 0.2, "pop", 0.25); ev(W_(25, "towns") - 0.2, "pop", 0.25)


# =========================================================== F  why so many routes stop (26-35)
def scene_stop(ctx, t):
    T = [L(i) for i in range(26, 37)]
    keys = [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[2], 1.03, 1040, 560), (T[4], 1.04, 1080, 560), (T[5], 1.0, 960, 540),
            (T[6], 1.02, 960, 540), (T[7], 1.0, 960, 540), (T[8], 1.04, 960, 560), (T[9], 1.0, 960, 540), (LE(35), 1.04, 960, 560)]
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    ctx.restore()
    q_heading(ctx, t, T[0], T[1] - 0.2, 3, "Why so many routes stop")
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    # --- 1: the audit and the falling bars (27-30)
    a1 = P(t, T[1] - 0.2, T[1] + 0.3) * (1 - P(t, T[5] - 0.3, T[5] + 0.1))
    if a1 > 0:
        group(ctx)
        dp = P(t, T[1] - 0.1, T[1] + 0.5)
        shrink = P(t, T[2] - 0.4, T[2] + 0.3, eio)
        ctx.save(); ctx.translate(mix(700, 180, shrink), mix(330, 360, shrink)); SC(ctx, mix(1.0, 0.62, shrink))
        doc_card(ctx, 0, 0, dp, ["CAG AUDIT", "UDAN, ROUNDS 1-3"], "Report No. 22 of 2023", 8, 1.0)
        ctx.restore()
        chip(ctx, "THE GOVERNMENT'S OWN AUDITOR", 960, 300, P(t, W_(27, "own") - 0.3, W_(27, "own")) * (1 - shrink), col=AMBER, size=28, fill=0.95, tcol=INK)
        k_ = 440 / 774
        base = 840
        bars = ((774, "AWARDED", W_(28, "seven") - 0.2, AMBER),
                (371, "STARTED", W_(29, "start") - 0.3, SKY),
                (112, "FINISHED 3 YEARS", W_(29, "hundred") - 0.2, hexc("9DB9F5")),
                (54, "STILL FLYING AFTER", W_(30, "fifty") - 0.2, GOOD))
        for k, (v, lab, tk, col) in enumerate(bars):
            gp = P(t, tk - 0.1, tk + 0.6, eo3)
            if gp <= 0: continue
            x = 820 + k * 270
            h = v * k_ * gp
            bar(ctx, x, base, 170, h, col, 1.0)
            if k == 0:
                ns = P(t, W_(28, "four", 1) - 0.3, W_(28, "four", 1) + 0.5, eo3)
                if ns > 0:
                    hh = 403 * k_ * ns
                    ctx.new_path(); ctx.set_source_rgba(*CORAL[:3], 1.0); rrect(ctx, x - 85, base - 774 * k_, 170, hh, 14); ctx.fill()
                    font(ctx, 30, "Black"); text(ctx, "403", x, base - 774 * k_ + 50, A_(INK, ns), align="center")
                    font(ctx, 18, "Black"); text(ctx, "NEVER STARTED", x, base - 774 * k_ + 80, A_(INK, ns), align="center", spacing=1)
            odo(ctx, str(v), x, base - h - 24, 44, WHITE, P(t, tk, tk + 0.5))
            font(ctx, 20, "Black"); lines_in(ctx, lab, x, base + 40, 220, 24, A_(WHITE, P(t, tk, tk + 0.3)))
        chip(ctx, "ABOUT 52% NEVER STARTED", 1100, 300, P(t, W_(28, "fifty") - 0.3, W_(28, "fifty")) * (1 - P(t, T[3] - 0.3, T[3])), col=CORAL, size=28, fill=0.9, tcol=INK)
        chip(ctx, "ONLY ABOUT 7% OF ROUTES AWARDED", 1240, 300, P(t, W_(30, "seven") - 0.3, W_(30, "seven")), col=GOOD, size=28, fill=0.9, tcol=INK)
        font(ctx, 18, "Bold"); text(ctx, "ROUTES IN THE FIRST THREE ROUNDS", 1225, 935, A_(MUTED, P(t, W_(28, "seven") - 0.2, W_(28, "seven") + 0.3)), align="center", spacing=2)
        ungroup(ctx, a1)
    # --- 2: the reasons (31-32)
    a2 = P(t, T[5] - 0.2, T[5] + 0.3) * (1 - P(t, T[7] - 0.3, T[7] + 0.1))
    if a2 > 0:
        group(ctx)
        r1 = P(t, W_(31, "small") - 0.3, W_(31, "small") + 0.2, eback)
        if r1 > 0:
            ctx.save(); ctx.translate(420, 720); SC(ctx, clamp(r1, 0.01, 1.1)); ctx.translate(-420, -720)
            small_airport(ctx, 420, 720, 180, 1.0, 0.0, t); ctx.restore()
        label(ctx, "AIRPORT NOT READY", 420, 800, P(t, W_(31, "ready") - 0.3, W_(31, "ready")), size=26, col=WHITE)
        r2 = P(t, W_(31, "airlines") - 0.3, W_(31, "airlines") + 0.2, eback)
        if r2 > 0:
            turboprop(ctx, 960, 620, 150, r2, 0.0, t, gear=1.0)
            cross_mark(ctx, 960, 560, 60, P(t, W_(31, "shut") - 0.3, W_(31, "shut") + 0.2))
        label(ctx, "TOO FEW PLANES,", 960, 780, P(t, W_(31, "planes") - 0.3, W_(31, "planes")), size=26, col=WHITE)
        label(ctx, "OR THE AIRLINE SHUT", 960, 816, P(t, W_(31, "shut") - 0.3, W_(31, "shut")), size=26, col=WHITE)
        r3 = P(t, W_(32, "passengers") - 0.4, W_(32, "passengers"))
        if r3 > 0:
            few = [k in (1, 6, 13, 18) for k in range(24)]
            cabin(ctx, 1500, 600, 6, 34, r3, 1.0, filled=few)
        label(ctx, "TOO FEW PASSENGERS", 1500, 800, P(t, W_(32, "passengers") - 0.3, W_(32, "passengers")), size=26, col=WHITE)
        chip(ctx, "THE SUPPORT STOPS, FARES RISE", 1500, 880, P(t, W_(32, "fares") - 0.3, W_(32, "fares")), col=CORAL, size=22, fill=0.9, tcol=INK)
        chip(ctx, "WHY?", 960, 320, P(t, T[5] - 0.2, T[5] + 0.2), col=AMBER, size=40, fill=0.95, tcol=INK)
        ungroup(ctx, a2)
    # --- 3: the chappal again (33)
    a3 = P(t, T[7] - 0.2, T[7] + 0.3) * (1 - P(t, T[8] - 0.3, T[8] + 0.1))
    if a3 > 0:
        group(ctx)
        broken_road(ctx, 160, 1100, 800, 560, 720, P(t, W_(33, "road") - 0.4, W_(33, "road")))
        chappal(ctx, 380, 760, 150, 1.0, -0.2 + 0.08 * math.sin(t * 2), 0.0, t, flip=True)
        chappal(ctx, 460, 772, 150, 1.0, 0.25, 0.0, t)
        chip(ctx, "CHEAP TO BUY", 420, 560, P(t, W_(33, "cheap") - 0.3, W_(33, "cheap")), col=GOOD, size=26, fill=0.9, tcol=INK)
        chip(ctx, "THE ROAD IS NOT BUILT", 800, 920, P(t, W_(33, "road") - 0.3, W_(33, "road")), col=CORAL, size=24, fill=0.9, tcol=INK)
        sp = P(t, W_(33, "shop") - 0.4, W_(33, "shop"), eback)
        if sp > 0:
            stall(ctx, 1460, 800, 160 * clamp(sp, 0.01, 1.1), 1.0, t)
            sh = P(t, W_(33, "closes") - 0.3, W_(33, "closes") + 0.4)
            if sh > 0:
                ctx.new_path(); ctx.set_source_rgba(*hexc("6A778E")[:3], 1.0); ctx.rectangle(1460 - 200, 800 - 300, 400, 300 * sh); ctx.fill()
                ctx.set_source_rgba(*hexc("4F5A6E")[:3], 1.0)
                for k in range(int(12 * sh)): ctx.new_path(); ctx.rectangle(1260, 500 + k * 25, 400, 3); ctx.fill()
            stamp(ctx, "CLOSED", 1460, 650, t, W_(33, "closes") + 0.2, 48, CORAL, -0.08)
        chip(ctx, "IT DOES NOT TAKE YOU FAR", 960, 320, P(t, W_(33, "far") - 0.4, W_(33, "far")), col=AMBER, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a3)
    # --- 4: ladder or crutch (34-35)
    a4 = P(t, T[8] - 0.2, T[8] + 0.3)
    if a4 > 0:
        group(ctx)
        label(ctx, "A SUBSIDY:", 960, 320, P(t, T[8] - 0.1, T[8] + 0.3) * (1 - P(t, T[9] - 0.3, T[9])), size=34, col=AMBER2)
        lp = P(t, W_(34, "ladder") - 0.4, W_(34, "ladder"), eback)
        if lp > 0:
            ladder(ctx, 600, 800, 420 * clamp(lp, 0.01, 1.05), 1.0, w=130)
            cl = P(t, W_(34, "climb") - 0.2, W_(34, "stand") + 0.2, eio)
            off = P(t, W_(34, "stand") - 0.1, W_(34, "stand") + 0.9, eio)
            px = mix(600, 880, off); py = mix(760 - 360 * cl, 450, off)
            turboprop(ctx, px, py, 90, 1.0, -0.6 * cl * (1 - off) - 0.1 * off, t)
        label(ctx, "A LADDER", 600, 855, P(t, W_(34, "ladder") - 0.3, W_(34, "ladder")), size=34, col=GOOD)
        font(ctx, 22, "Bold"); text(ctx, "HELPS UNTIL IT STANDS ALONE", 600, 895, A_(WHITE, P(t, W_(34, "stand") - 0.3, W_(34, "stand"))), align="center", spacing=2)
        cp = P(t, W_(34, "crutch") - 0.4, W_(34, "crutch"), eback)
        if cp > 0:
            crutch(ctx, 1340, 800, 400 * clamp(cp, 0.01, 1.05), 1.0, rot=0.06)
            turboprop(ctx, 1460, 760, 90, 1.0, 0.05, t, gear=1.0)
        label(ctx, "A CRUTCH", 1340, 855, P(t, W_(34, "crutch") - 0.3, W_(34, "crutch")), size=34, col=CORAL)
        font(ctx, 22, "Bold"); text(ctx, "IT CAN NEVER PUT IT DOWN", 1340, 895, A_(WHITE, P(t, W_(34, "never") - 0.3, W_(34, "never"))), align="center", spacing=2)
        tk = P(t, W_(35, "ladder") - 0.3, W_(35, "ladder") + 0.2)
        tick_mark(ctx, 820, 460, 50, tk)
        chip(ctx, "SOME ROUTES", 600, 320, tk, col=GOOD, size=30, fill=0.9, tcol=INK)
        st = P(t, W_(35, "stopped") - 0.3, W_(35, "stopped") + 0.2)
        cross_mark(ctx, 1560, 460, 50, st)
        chip(ctx, "MANY OTHERS: FLIGHTS STOPPED", 1340, 320, P(t, W_(35, "many") - 0.3, W_(35, "many")), col=CORAL, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, a4)
    ctx.restore()
    src_tag(ctx, SRC_C, P(t, T[1], T[1] + 0.4) * (1 - P(t, T[7] - 0.3, T[7])))
ev(L(26) - 0.1, "whoosh", 0.3); ev(L(27) - 0.1, "paper", 0.4); ev(W_(27, "own") - 0.2, "stamp", 0.3)
ev(W_(28, "seven") - 0.2, "rise", 0.35); ev(W_(28, "four", 1) - 0.2, "error", 0.4); SHAKE.append((W_(28, "four", 1) + 0.1, 0.35))
ev(W_(29, "start") - 0.3, "slide", 0.3); ev(W_(29, "hundred") - 0.2, "slide", 0.3); ev(W_(30, "fifty") - 0.2, "slide", 0.35)
ev(W_(30, "seven") - 0.2, "ding", 0.35)
ev(L(31) - 0.2, "whoosh", 0.3); ev(W_(31, "ready") - 0.2, "clank", 0.3); ev(W_(31, "airlines") - 0.2, "engine", 0.25)
ev(W_(31, "shut") - 0.2, "powerdown", 0.35); ev(W_(32, "passengers") - 0.3, "pop", 0.2); ev(W_(32, "fares") - 0.2, "rise", 0.3)
ev(L(33) - 0.2, "whoosh", 0.3); ev(W_(33, "cheap") - 0.2, "squish", 0.3); ev(W_(33, "road") - 0.3, "crack", 0.35)
ev(W_(33, "closes") - 0.1, "shutter", 0.45); ev(W_(33, "closes") + 0.2, "stamp", 0.4)
ev(L(34) - 0.2, "whoosh", 0.3); ev(W_(34, "ladder") - 0.3, "clank", 0.35)
for _k in range(4): ev(W_(34, "climb") + _k * 0.3, "step", 0.2)
ev(W_(34, "stand") - 0.1, "takeoff", 0.35); ev(W_(34, "crutch") - 0.3, "thud", 0.35)
ev(W_(35, "ladder") - 0.2, "chime", 0.3); ev(W_(35, "stopped") - 0.2, "powerdown", 0.35)


# =========================================================== G  recap (36-39)
def scene_recap(ctx, t):
    t0 = L(36)
    stage(ctx, 1.0, 0, grid=0.3)
    headline(ctx, "Let us put it together", 300, t, t0, 60, WHITE, hi={4})
    cards = ((L(37), "THE GOVERNMENT PAYS THE GAP", "Part of the seats sold at a capped fare", "gap"),
             (L(38), "74 TO 166 AIRPORTS", "Hundreds of UDAN routes opened", "map"),
             (L(39), "ONLY 54 OF 774 LASTED", "Most early routes never started or stopped", "stop"))
    for k, (tk, ttl, sub, kind) in enumerate(cards):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 540
        ctx.save(); ctx.translate(x, 620); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-x, -620)
        panel(ctx, x - 240, 420, 480, 420, 1.0)
        if kind == "gap":
            ctx.save(); ctx.translate(x, 650); SC(ctx, 0.42); ctx.translate(-x, -650)
            gap_bars(ctx, x, 650, 420, 220, 1.0, 1.0, w=200, labels=False); ctx.restore()
        elif kind == "map":
            india(ctx, x, 560, 200, 1.0); airport_dots(ctx, x, 560, 200, 30, 40, 1.0, 1.0, t)
        else:
            crutch(ctx, x - 60, 650, 200, 1.0, rot=0.06); turboprop(ctx, x + 70, 620, 70, 1.0, 0.0, t, gear=1.0)
        font(ctx, 26, "Black"); text(ctx, ttl, x, 700, A_(AMBER2, 1.0), align="center", spacing=2)
        font(ctx, 24, "Bold"); lines_in(ctx, sub, x, 750, 420, 32, WHITE)
        ctx.restore()
ev(L(36) - 0.1, "whoosh", 0.3)
for _i in (37, 38, 39): ev(L(_i) - 0.3, "panelclick", 0.4)


# =========================================================== H  take-away (40-41)
def scene_take(ctx, t):
    t0, t1 = L(40), L(41)
    ctx.save(); cam(ctx, t, [(t0, 1.04, 960, 540), (t1, 1.0, 960, 540), (LE(41), 1.06, 960, 560)], wob=0.3)
    sky_stage(ctx, 1.0, P(t, t1, LE(41)))
    qa = P(t, W_(41, "will") - 0.4, W_(41, "will"))
    headline(ctx, "One thing to take with you", 300, t, t0, 64, WHITE, hi={1}, a=1 - P(t, W_(41, "opened") - 0.3, W_(41, "opened")))
    a = P(t, t1 - 0.4, t1)
    if a > 0:
        group(ctx)
        ground(ctx, 820, 1.0, hexc("17294A"))
        runway(ctx, 120, 1000, 860, 1.0, t)
        small_airport(ctx, 300, 820, 160, 1.0, 1.0, t)
        chip(ctx, "A NEW ROUTE OPENS", 340, 520, P(t, W_(41, "opened") - 0.3, W_(41, "opened")) * (1 - qa), col=GOOD, size=26, fill=0.9, tcol=INK)
        to = P(t, W_(41, "opened") - 0.2, LE(41) + 0.6)
        px = mix(560, 1560, eio(to)); py = mix(830, 520, eo3(clamp(to * 1.4)))
        turboprop(ctx, px, py, 120, 1.0, -0.18 * clamp(to * 3) * (1 - clamp(to * 1.4 - 0.4)), t, gear=1 - clamp(to * 3))
        hv = 1 - P(t, W_(41, "will") + 0.2, W_(41, "runs") + 0.4)
        support_meter(ctx, px, py - 110, 200, hv, a * P(t, W_(41, "help") - 1.2, W_(41, "help") - 0.8), "HELP")
        ungroup(ctx, a)
    ctx.restore()
    chip(ctx, "WILL IT STILL BE FLYING AFTER THE HELP RUNS OUT?", 960, 300, qa, col=AMBER, size=34, fill=0.95, tcol=INK)
ev(L(40) - 0.1, "whoosh", 0.3); ev(W_(41, "opened") - 0.2, "takeoff", 0.5); ev(W_(41, "will") - 0.3, "ding", 0.35)
ev(W_(41, "runs") - 0.2, "drain", 0.3)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = EXIT_T
    stage(ctx, 1.0, 0)
    a = P(t, t0, t0 + 0.6)
    p = P(t, t0, t0 + 0.6, eback)
    ctx.save(); ctx.translate(960, 470); SC(ctx, clamp(p, 0.01, 1.1)); ctx.translate(-960, -470)
    for k, hh in enumerate((40, 64, 92)):
        ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, 905 + k * 40, 500 - hh, 30, hh, 6); ctx.fill()
    ctx.restore()
    font(ctx, 54, "Black"); text(ctx, "Economics in plain words", 960, 600, A_(WHITE, a), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", 960, 645, A_(MUTED, a), align="center")
    font(ctx, 20, "Medium")
    text(ctx, "Data: PIB releases on UDAN and air travel, and a CAG audit report. Sources in the description.", 960, 960, A_(MUTED, 0.8 * a), align="center")
    text(ctx, "For learning only. Not investment advice.", 960, 990, A_(MUTED, 0.8 * a), align="center")


# =========================================================== edit plan
EXIT_T = LE(41) + 0.7
OUT_T = EXIT_T
ev(EXIT_T + 0.1, "chime", 0.3)
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_story, "window", 1.0), (L(8) - 0.3, scene_q, "cut", 0.18), (L(10) - 0.6, scene_pay, "zoom", 0.6),
    (L(20) - 0.6, scene_work, "window", 1.0), (L(26) - 0.6, scene_stop, "zoom", 0.6),
    (L(36) - 0.4, scene_recap, "zoom", 0.6), (L(40) - 0.6, scene_take, "window", 1.0),
    (EXIT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "A chappal that can fly"), (L(8), "Three questions"), (L(10), "Who pays"),
            (L(20), "Has it worked"), (L(26), "Why so many routes stop"), (L(36), "Recap"), (L(40), "One thing to take"), (EXIT_T, "")]
HIDE = [(LE(41) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(20)), (L(20), L(26)), (L(26), L(36))]
QLAB = ("WHO PAYS", "HAS IT WORKED", "WHY ROUTES STOP")
TRACK_END = L(36)
TRACK_HIDE = [(L(10) - 0.6, L(11) + 0.3), (L(20) - 0.6, L(21) + 0.3), (L(26) - 0.6, L(27) + 0.3)]
LEAKS = [L(8) - 0.3, L(18) - 0.3, L(24) - 0.3, L(36) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(36), L(36) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "seventy"), W_(0, "hundred"), W_(18, "five"), W_(21, "seventy"), W_(21, "ninety"), W_(22, "three"), W_(22, "crore"),
       W_(24, "record"), W_(28, "seven")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(4, "fly") - 0.6, W_(16, "viability") - 0.5, W_(24, "record") - 0.5,
                  W_(28, "four", 1) - 0.5, W_(30, "fifty") - 0.5, W_(34, "ladder") - 0.5, W_(41, "will") - 0.5],
           progB=[(L(20), L(26))], progC=L(31), intro=L(3),
           beat=[(L(11) + 0.4, L(20) - 0.4), (L(21), L(26) - 0.4), (L(27), L(36) - 0.4), (L(37), L(40) - 0.4)],
           bass0=L(3) + 0.4, take=L(40),
           arp=[(L(4), L(8) - 0.4), (L(21), L(25) - 0.4), (LE(41) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(37) + 0.2], outro=LE(41) + 0.9)
