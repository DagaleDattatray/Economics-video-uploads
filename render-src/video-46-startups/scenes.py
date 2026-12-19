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
from obj22 import bulb
from obj5 import jar
from obj41 import magnifier
from fx3 import rain
from obj46 import *
from obj46 import _r, SCx
SRC_P = "Source: Commerce and Industry Ministry, via PIB (17 Apr 2026)"
SRC_O = "Source: Commerce and Industry Ministry, via PIB (5 Apr 2023)"
SRC_G = "Source: Startup definition, government notification (19 Feb 2019)"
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


def bar(ctx, x, base, w, h, col, a=1.0):
    if a <= 0 or h <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, base - h, w, h, min(14, h / 2)); ctx.fill()


def hbar(ctx, x, y, w, h, col, a=1.0):
    if a <= 0 or w <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y - h / 2, w, h, min(14, h / 2)); ctx.fill()


def bushes(ctx, x, y, s, a=1.0):
    """dark bushes at the bend of the stream"""
    if a <= 0: return
    for k in range(7):
        cx = x + (k - 3) * s * 0.45; cy = y - s * (0.3 + 0.25 * _r(k, 20))
        ctx.set_source_rgba(*mixc(hexc("1F4A2E"), hexc("2F6B3F"), _r(k, 21))[:3], a)
        ctx.new_path(); ctx.arc(cx, cy, s * (0.38 + 0.18 * _r(k, 22)), 0, 6.283); ctx.fill()


def qmark(ctx, x, y, a=1.0, size=40, col=AMBER2):
    if a <= 0: return
    font(ctx, size, "Black"); text(ctx, "?", x, y, A_(col, a), align="center")


def coin_pile(ctx, x, base, n, a=1.0):
    for k in range(n):
        coin(ctx, x + (k % 3 - 1) * 44, base - 20 - (k // 3) * 26, 26, a)


# ---------------------------------------------------------------- the story boats
def _boats():
    bl = []
    t0 = W_(4, "drop") - 0.4
    far = {2, 8, 12}; stuck = {4, 9}
    sink_i = 0
    for k in range(14):
        tl = t0 + k * 0.38
        if k in far: fate = "far"
        elif k in stuck: fate = "stuck"
        else: fate = "sink"
        ts = None
        if fate == "sink":
            ts = max(tl + 1.0 + 0.6 * _r(k, 30), W_(5, "sink") - 0.6 + sink_i * 0.22); sink_i += 1
        bl.append((tl, fate, ts, k))
    return bl
BOATS = _boats()
STONE_X = 1180


def story_boats(ctx, t, y, a=1.0, hide_far=None):
    for tl, fate, ts, k in BOATS:
        if t < tl: continue
        u = t - tl
        drop = clamp(u / 0.35)
        if fate == "far":
            x = 560 + 175 * u
            al = 1 - clamp((x - 2380) / 120)
        elif fate == "stuck":
            x = min(560 + 120 * u, STONE_X - 70 - 26 * (k % 2))
            al = 1.0
        else:
            x = 560 + 120 * min(u, ts - tl + 0.6)
            al = 1.0
        if al <= 0: continue
        sk = clamp((t - ts) / 0.9) if ts else 0.0
        soak = clamp((t - (ts - 0.8)) / 0.8) if ts else 0.0
        tilt = 0.08 * math.sin(t * 3 + k) + (0.25 if fate == "stuck" else 0)
        yy = wave_y(x, t, y) - (1 - eo3(drop)) * 60
        paper_boat(ctx, x, yy, 30, a * al * (1 - 0.6 * clamp(sk * 1.5 - 0.5)), sink=sk, tilt=tilt, soak=soak)


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.06, 960, 560), (W_(0, "startups") + 0.3, 1.0, 960, 540), (t1, 1.02, 960, 540),
                             (t2, 1.0, 960, 540), (LE(2) + 0.6, 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.8)
    a0 = 1 - P(t, t1 - 0.3, t1)
    if a0 > 0:
        group(ctx)
        ca = P(t, W_(0, "sixteen") - 0.3, W_(0, "sixteen"))
        odo(ctx, "2016", 960, 400, 150, AMBER2, P(t, W_(0, "twenty") - 0.2, W_(0, "sixteen") + 0.2), ca)
        chip(ctx, "INDIA BEGINS RECOGNISING STARTUPS", 960, 480, P(t, W_(0, "recognising") - 0.3, W_(0, "recognising")), col=AMBER, size=30, fill=0.2)
        stream(ctx, t, 300, 1620, 700, 140, P(t, t0, t0 + 0.6))
        pb = P(t, W_(0, "startups") - 0.6, W_(0, "startups"), eback)
        paper_boat(ctx, 960, wave_y(960, t, 700) - (1 - clamp(pb)) * 60, 70, clamp(pb), glow_=0.6)
        ungroup(ctx, a0)
    a1 = P(t, t1 - 0.2, t1 + 0.2) * (1 - P(t, t2 - 0.3, t2 + 0.2))
    if a1 > 0:
        group(ctx)
        odo(ctx, "2.23 LAKH+", 960, 340, 110, WHITE, P(t, W_(1, "two") - 0.2, W_(1, "thousand") + 0.2), 1.0)
        label(ctx, "STARTUPS RECOGNISED BY MARCH 2026", 960, 395, P(t, W_(1, "recognised") - 0.3, W_(1, "recognised")), 28, MUTED, 3)
        hi = 34 if t > W_(1, "fifty") - 0.2 else 10 ** 9
        boat_strip(ctx, 400, 520, 45, 15, 80, 26, P(t, t1 + 0.2, W_(1, "recognised") + 0.4, LIN), 1.0, hi_from=hi, t=t)
        chip(ctx, "55,000+ IN THE LAST YEAR ALONE", 960, 780, P(t, W_(1, "fifty") - 0.2, W_(1, "fifty") + 0.2), col=AMBER, size=32, fill=0.95, tcol=INK)
        label(ctx, "ONE BOAT = 5,000 STARTUPS", 960, 850, P(t, t1 + 0.6, t1 + 1.0), 22, MUTED, 3)
        ungroup(ctx, a1)
    a2 = P(t, t2 - 0.2, t2 + 0.3)
    if a2 > 0:
        group(ctx)
        stream(ctx, t, -200, 2200, 680, 220, 1.0, rain_=0.6)
        for k in range(7):
            x = 300 + k * 220 + 30 * math.sin(t * 0.6 + k)
            sk = clamp((t - (W_(2, "fail") - 0.4 + 0.12 * k)) / 0.8) if k in (1, 2, 4, 5) else 0
            paper_boat(ctx, x, wave_y(x, t, 680), 34, 1.0, sink=sk, soak=sk, tilt=0.08 * math.sin(t * 2 + k))
        ungroup(ctx, a2)
    ctx.restore()
    qchips(ctx, t, [("WHAT MAKES A STARTUP?", W_(2, "what")), ("WHY DO SO MANY FAIL?", W_(2, "why")), ("WHY WANT THEM ANYWAY?", W_(2, "why", 1))], 300, a=a2)
    src_tag(ctx, SRC_P, P(t, t1, t1 + 0.4) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "riser", 0.25)
ev(W_(0, "sixteen") - 0.2, "rise", 0.3); ev(W_(0, "startups") - 0.5, "splash", 0.3)
for _k in range(12): ev(L(1) + 0.2 + _k * 0.12, "pop", 0.08)
ev(W_(1, "fifty") - 0.2, "chime", 0.3)
ev(L(2) - 0.1, "stream", 0.3)
for _k in range(4): ev(W_(2, "fail") - 0.3 + 0.12 * _k, "plop", 0.25)


# =========================================================== B  the paper boats (3-8)
def scene_story(ctx, t):
    T = [L(i) for i in range(3, 10)]
    ctx.save(); cam(ctx, t, [(T[0], 1.36, 900, 650), (T[1], 1.3, 900, 660), (W_(5, "first") + 0.6, 1.4, 1060, 690),
                             (T[3], 1.3, 1250, 660), (LE(6) - 0.2, 1.3, 2000, 660), (T[4], 1.3, 2000, 660), (T[4] + 0.9, 1.25, 960, 620),
                             (T[5], 1.25, 960, 620), (LE(8) + 0.5, 1.3, 960, 640)], wob=0.4)
    stage(ctx, 1.0, 0, grid=0.2, warm=0.02)
    rain(ctx, t, 0.6, -300, 3000, -200, 720)
    kerb(ctx, -400, 3000, 720, 1.0)
    stream(ctx, t, -400, 3000, 720, 240, 1.0, rain_=1.0)
    bushes(ctx, 2480, 760, 160, 1.0)
    # children on the road
    kids = P(t, T[1] - 0.4, T[1])
    for k, (x, s) in enumerate(((330, 46), (420, 40), (500, 50))):
        figure(ctx, x, 690, s, mixc(hexc("D9B24A"), hexc("7FA7D9"), k / 2), kids, female=(k == 1), bob=4 * abs(math.sin(t * 3 + k)))
    story_boats(ctx, t, 720)
    stone(ctx, STONE_X, 735, 46, 1.0)
    # 7: boats waiting on the road, nobody knows which will go far
    wa = P(t, T[4] - 0.2, T[4] + 0.3) * (1 - P(t, LE(8) + 0.3, LE(8) + 0.6))
    if wa > 0:
        n = 6 if t < W_(7, "so") - 0.2 else 6 + int(8 * P(t, W_(7, "so") - 0.2, W_(7, "boats") + 0.3, LIN))
        for k in range(n):
            x = 620 + (k % 7) * 110; y = 640 - (k // 7) * 70
            q = clamp((t - (T[4] + 0.05 * k if k < 6 else W_(7, "so") - 0.2 + 0.08 * (k - 6))) / 0.3)
            paper_boat(ctx, x, y, 26, wa * q, glow_=P(t, T[5], T[5] + 0.5) * 0.7)
            if k < 6: qmark(ctx, x, y - 50, wa * q * (1 - P(t, T[5] - 0.3, T[5])), 34)
            if t > T[5] - 0.2: bulb(ctx, x, y - 70, 36, wa * P(t, T[5] - 0.2 + 0.06 * k, T[5] + 0.2 + 0.06 * k), 1.0)
    ctx.restore()
    # screen-space notes
    c1 = P(t, W_(5, "sink") - 0.3, W_(5, "sink")) * (1 - P(t, W_(5, "some") - 0.3, W_(5, "some")))
    chip(ctx, "MANY SINK WITHIN SECONDS", 960, 300, c1, col=RED, size=32, fill=0.95, tcol=INK)
    c2 = P(t, W_(5, "stuck") - 0.3, W_(5, "stuck")) * (1 - P(t, T[3] - 0.3, T[3]))
    chip(ctx, "SOME GET STUCK AT THE FIRST STONE", 960, 300, c2, col=SLATE, size=32, fill=0.6, tcol=WHITE)
    c3 = P(t, W_(6, "few") - 0.3, W_(6, "few")) * (1 - P(t, LE(6) - 0.3, LE(6)))
    chip(ctx, "A FEW FLOAT FAR", 960, 300, c3, col=GOOD, size=32, fill=0.95, tcol=INK)
    c4 = P(t, W_(7, "nobody") - 0.3, W_(7, "nobody")) * (1 - P(t, W_(7, "so") - 0.3, W_(7, "so")))
    chip(ctx, "NOBODY KNOWS WHICH BOAT WILL GO FAR", 960, 300, c4, col=AMBER, size=32, fill=0.2)
    c5 = P(t, W_(7, "so") - 0.3, W_(7, "so")) * (1 - P(t, T[5] - 0.3, T[5]))
    chip(ctx, "SO THEY MAKE A LOT OF BOATS", 960, 300, c5, col=AMBER, size=32, fill=0.95, tcol=INK)
    c6 = P(t, T[5] - 0.2, T[5] + 0.2)
    chip(ctx, "AN ECONOMY DOES THE SAME WITH NEW IDEAS", 960, 300, c6, col=AMBER, size=32, fill=0.95, tcol=INK)
    example_tag(ctx, P(t, T[0], T[0] + 0.4))
ev(L(3) - 0.3, "rainloop", 0.35); ev(L(3) + 0.2, "stream", 0.3)
for _tl, _f, _ts, _k in BOATS:
    ev(_tl, "splash", 0.12)
    if _ts: ev(_ts, "plop", 0.2)
ev(W_(5, "stuck") - 0.2, "thud", 0.2); ev(W_(6, "few") - 0.2, "whooshup", 0.25)
ev(L(7) - 0.1, "whoosh", 0.25); ev(W_(7, "so") - 0.1, "paper", 0.3)
for _k in range(6): ev(L(8) - 0.2 + 0.06 * _k, "pop", 0.12)
ev(L(8) - 0.1, "chime", 0.3)


# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t0 = L(9)
    stage(ctx, 1.0, 0, grid=0.4)
    headline(ctx, "So, three questions", 300, t, t0, 64, WHITE, hi={2})
    items = (("What is a startup?", "boat", W_(10, "what")), ("How many has India seen?", "strip", W_(10, "how")),
             ("Why are so many allowed to sink?", "sink", W_(10, "why")))
    for k, (s, kind, tk) in enumerate(items):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 520
        ctx.save(); ctx.translate(x, 600); SC(ctx, clamp(p, 0, 1.2)); ctx.translate(-x, -600)
        panel(ctx, x - 230, 420, 460, 360, 1.0)
        font(ctx, 22, "Bold"); text(ctx, f"QUESTION {k + 1}", x, 470, A_(AMBER2, 1.0), align="center", spacing=6)
        if kind == "boat": paper_boat(ctx, x, 650, 60, 1.0, glow_=0.6)
        elif kind == "strip": boat_strip(ctx, x - 150, 590, 10, 5, 75, 20, 1.0, 1.0, hi_from=8, t=t)
        else:
            stream(ctx, t, x - 200, x + 200, 650, 40, 1.0)
            paper_boat(ctx, x, 650, 50, 1.0, sink=0.45 + 0.1 * math.sin(t * 2), soak=0.6)
        font(ctx, 26, "Bold"); lines_in(ctx, s, x, 720, 380, 34, WHITE)
        ctx.restore()
ev(L(9) - 0.1, "whoosh", 0.3)
for _s in (W_(10, "what"), W_(10, "how"), W_(10, "why")): ev(_s - 0.3, "panelclick", 0.4)


# =========================================================== D  what a startup is (11-17)
def scene_what(ctx, t):
    T = [L(i) for i in range(11, 19)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[2], 1.03, 1000, 540), (T[3], 1.0, 960, 540),
                             (W_(15, "crore") + 0.3, 1.05, 960, 560), (T[6], 1.0, 960, 540), (LE(17), 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[0], T[1] - 0.2, 1, "What a startup is")
    # 12-13: a young firm trying something new, hoping to grow very fast; a corner shop does not plan to
    a1 = P(t, T[1] - 0.3, T[1]) * (1 - P(t, T[3] - 0.4, T[3]))
    if a1 > 0:
        group(ctx)
        ba = 1 - P(t, T[2] - 0.3, T[2])
        stream(ctx, t, 220, 900, 700, 130, ba)
        paper_boat(ctx, 560, wave_y(560, t, 700), 110, ba * P(t, T[1], T[1] + 0.4), glow_=0.6)
        label(ctx, "A YOUNG FIRM", 560, 360, ba * P(t, W_(12, "young") - 0.3, W_(12, "young")), 34, WHITE, 4)
        for k, (s, w) in enumerate((("A NEW PRODUCT", "product"), ("A NEW SERVICE", "service"), ("A NEW WAY OF DOING SOMETHING", "way"))):
            chip(ctx, s, 1340, 400 + k * 80, P(t, W_(12, w) - 0.3, W_(12, w)) * (1 - P(t, W_(12, "hopes") - 0.3, W_(12, "hopes"))), col=AMBER, size=30, fill=0.2)
        ga = P(t, W_(12, "hopes") - 0.3, W_(12, "hopes"))
        if ga > 0:
            growth_lines(ctx, 1040, 820, 680, 440, P(t, W_(12, "grow") - 0.4, LE(12), eio), P(t, W_(13, "usually") - 0.3, W_(13, "bigger"), eio), ga)
            label(ctx, "HOPES TO GROW VERY FAST", 1500, 330, P(t, W_(12, "fast") - 0.4, W_(12, "fast")), 26, AMBER2, 3)
            label(ctx, "TIME", 1700, 860, ga, 20, MUTED, 3, align="right")
            label(ctx, "SLATE LINE: A CORNER SHOP, NEW BUT STEADY", 1300, 866, P(t, W_(13, "usually") - 0.3, W_(13, "usually")), 24, MUTED, 2)
        sa = P(t, T[2] - 0.3, T[2] + 0.2)
        if sa > 0:
            ground(ctx, 840, sa)
            stall(ctx, 560, 840, 150, sa, t)
            label(ctx, "A NEW GROCERY SHOP", 560, 500, sa, 30, WHITE, 3)
            chip(ctx, "100 TIMES BIGGER? USUALLY NOT THE PLAN", 560, 420, P(t, W_(13, "hundred") - 0.3, W_(13, "hundred")), col=SLATE, size=26, fill=0.6, tcol=WHITE)
        ungroup(ctx, a1)
    # 14-17: the government's test
    a2 = P(t, T[3] - 0.3, T[3])
    if a2 > 0:
        group(ctx)
        mv = P(t, T[6] - 0.4, T[6] + 0.3, eio)
        cx = mix(960, 640, mv); sc = mix(1.0, 0.82, mv)
        ctx.save(); ctx.translate(cx, 610); SC(ctx, sc * clamp(P(t, T[3], T[3] + 0.4, eback), 0, 1.1)); ctx.translate(-cx, -610)
        rows = (("UNDER 10 YEARS OLD", P(t, W_(15, "ten") - 0.2, W_(15, "years"))),
                ("SALES BELOW ₹100 CRORE, EVERY YEAR", P(t, W_(15, "crore") - 0.2, W_(15, "every"))),
                ("NEW OR BETTER, OR CAN GROW AND CREATE JOBS", P(t, W_(16, "new") - 0.2, W_(16, "jobs"))))
        cert(ctx, cx, 620, 860, 530, 1.0, rows=rows, stamp_p=P(t, W_(16, "jobs") + 0.1, W_(16, "jobs") + 0.4))
        ctx.restore()
        for k, (s, w) in enumerate((("TAX BENEFITS", "tax"), ("SIMPLER RULES", "simpler"), ("A FASTER WAY TO CLOSE DOWN", "faster"))):
            p = P(t, W_(17, w) - 0.3, W_(17, w) + 0.1, eback)
            if p <= 0: continue
            y = 440 + k * 110
            ctx.save(); ctx.translate(1420, y); SC(ctx, clamp(p, 0, 1.1)); ctx.translate(-1420, -y)
            chip(ctx, s, 1420, y, 1.0, col=GOOD if k < 2 else AMBER, size=32, fill=0.95, tcol=INK)
            ctx.restore()
        label(ctx, "WHAT RECOGNITION BRINGS", 1420, 360, P(t, T[6], T[6] + 0.4), 26, MUTED, 3)
        ungroup(ctx, a2)
    ctx.restore()
    src_tag(ctx, SRC_G, P(t, T[4] - 0.2, T[4] + 0.2) * (1 - P(t, T[6] - 0.3, T[6])))
    src_tag(ctx, SRC_O, P(t, T[6], T[6] + 0.4))
ev(W_(12, "product") - 0.2, "pop", 0.25); ev(W_(12, "service") - 0.2, "pop", 0.25); ev(W_(12, "way") - 0.2, "pop", 0.25)
ev(W_(12, "grow") - 0.4, "rise", 0.35)
ev(L(13) - 0.2, "whoosh", 0.25); ev(W_(13, "usually") - 0.2, "draw", 0.25)
ev(L(14) - 0.3, "paper", 0.35)
for _w in ((15, "ten"), (15, "crore"), (16, "new")): ev(W_(*_w) - 0.1, "tick", 0.35)
ev(W_(16, "jobs") + 0.1, "stamp", 0.45)
for _w in ("tax", "simpler", "faster"): ev(W_(17, _w) - 0.2, "panelclick", 0.35)


# =========================================================== E  how many (18-28)
BARS = [("2018", 8635, (19, "eight")), ("2019", 11279, None), ("2020", 14498, None), ("2021", 20046, None),
        ("2022", 26542, (20, "twenty", 2)), ("2025-26", 55200, (21, "fifty"))]


def scene_many(ctx, t):
    T = [L(i) for i in range(18, 30)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[3], 1.03, 1100, 560), (T[4], 1.0, 960, 540),
                             (T[5], 1.03, 960, 540), (T[6], 1.0, 960, 540), (T[7], 1.02, 960, 540), (T[8], 1.0, 960, 540),
                             (T[10], 1.03, 1000, 540), (LE(28), 1.0, 960, 540)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[0], T[1] - 0.2, 2, "How many India has seen")
    # 19-21: bars by year
    a1 = P(t, T[1] - 0.3, T[1]) * (1 - P(t, T[4] - 0.4, T[4]))
    if a1 > 0:
        group(ctx)
        base = 800; k_ = 400 / 60000
        xs = [360, 540, 720, 900, 1080, 1460]
        ctx.set_source_rgba(*MUTED[:3], 0.5); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(260, base); ctx.line_to(1600, base); ctx.stroke()
        for i, (yr, v, key) in enumerate(BARS):
            if key: tk = W_(*key)
            else: tk = mix(W_(19, "eighteen"), W_(20, "twenty", 2), i / 4)
            p = P(t, tk - 0.5, tk + 0.3, eo3)
            if p <= 0: continue
            col = AMBER if yr == "2025-26" else (BLUE if key else SLATE)
            bar(ctx, xs[i], base, 120, v * k_ * p, col, 1.0)
            label(ctx, yr, xs[i], base + 46, 1.0, 26, WHITE if key else MUTED, 2)
            font(ctx, 30 if key else 24, "Black"); text(ctx, "{:,}".format(int(v * p / 1) if p < 1 else v), xs[i], base - v * k_ * p - 18, A_(WHITE if key else MUTED, P(t, tk, tk + 0.3)), align="center")
        dots = P(t, W_(21, "five") - 0.6, W_(21, "five"))
        font(ctx, 48, "Black"); text(ctx, "· · ·", 1270, base - 20, A_(MUTED, dots), align="center")
        label(ctx, "STARTUPS RECOGNISED IN EACH YEAR", 760, 300, P(t, T[1], T[1] + 0.4), 26, MUTED, 3)
        label(ctx, "2018 TO 2022: CALENDAR YEARS   ·   2025-26: FINANCIAL YEAR", 760, 340, P(t, W_(21, "fifty"), W_(21, "fifty") + 0.4), 20, MUTED, 2)
        chip(ctx, "THE MOST IN ANY YEAR SO FAR", 1460, 318, P(t, W_(21, "most") - 0.3, W_(21, "most")), col=AMBER, size=26, fill=0.95, tcol=INK)
        ungroup(ctx, a1)
    # 22: the total, as boats
    a2 = P(t, T[4] - 0.3, T[4]) * (1 - P(t, T[5] - 0.4, T[5]))
    if a2 > 0:
        group(ctx)
        odo(ctx, "2.23 LAKH+", 960, 380, 110, WHITE, P(t, W_(22, "two") - 0.2, W_(22, "thousand") + 0.2), 1.0)
        label(ctx, "RECOGNISED IN TOTAL, BY 31 MARCH 2026", 960, 435, 1.0, 26, MUTED, 3)
        boat_strip(ctx, 400, 560, 45, 15, 80, 26, P(t, T[4], T[4] + 1.6, LIN), 1.0, t=t)
        label(ctx, "ONE BOAT = 5,000 STARTUPS", 960, 850, 1.0, 22, MUTED, 3)
        ungroup(ctx, a2)
    # 23: jobs
    a3 = P(t, T[5] - 0.3, T[5]) * (1 - P(t, T[6] - 0.4, T[6]))
    if a3 > 0:
        group(ctx); ground(ctx, 840, 1.0)
        odo(ctx, "23.36 LAKH", 960, 400, 110, GOOD, P(t, W_(23, "twenty") - 0.2, W_(23, "thousand") + 0.2), 1.0)
        label(ctx, "DIRECT JOBS, AS REPORTED BY THE STARTUPS", 960, 455, 1.0, 26, MUTED, 3)
        figure_row(ctx, 330, 830, 20, 66, 46, t, T[5] + 0.2, 20, GOOD, SLATE, 1.0)
        ungroup(ctx, a3)
    # 24: women directors
    a4 = P(t, T[6] - 0.3, T[6]) * (1 - P(t, T[7] - 0.4, T[7]))
    if a4 > 0:
        group(ctx)
        unit_grid(ctx, 300, 300, 46, 48, P(t, T[6], T[6] + 1.0, LIN), SLATE, AMBER, 1.0, gap=6, lit=P(t, W_(24, "forty") - 0.2, W_(24, "percent") + 0.4, LIN))
        odo(ctx, "48%", 1280, 520, 150, AMBER2, P(t, W_(24, "forty") - 0.2, W_(24, "percent") + 0.2), 1.0)
        font(ctx, 30, "Bold"); lines_in(ctx, "have at least one woman as a director or partner", 1280, 600, 640, 40, WHITE)
        label(ctx, "EACH SQUARE = 1% OF RECOGNISED STARTUPS", 1280, 760, 1.0, 20, MUTED, 2)
        ungroup(ctx, a4)
    # 25-28: funds that spread their bets
    a5 = P(t, T[7] - 0.3, T[7])
    if a5 > 0:
        group(ctx)
        stream(ctx, t, 600, 1720, 880, 60, 1.0)
        jx = [760 + k * 200 for k in range(5)]
        jp = P(t, W_(25, "investment") - 0.4, W_(25, "investment") + 0.2)
        for k, x in enumerate(jx):
            q = clamp(jp * 1.6 - k * 0.15)
            jar(ctx, x, 760, 110, 150, 0.35 + 0.3 * P(t, W_(27, "invested") - 0.3, W_(27, "invested") + 1.0) * 0 + 0.3 * P(t, T[9] - 0.3, T[9] + 0.6), q)
            for j in range(3):
                bx = x - 60 + j * 60
                sp = P(t, W_(25, "spread") - 0.3 + 0.1 * j, W_(25, "spread") + 0.2 + 0.1 * j)
                if sp > 0:
                    ctx.set_source_rgba(*AMBER[:3], 0.4 * sp); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(x, 764); ctx.line_to(mix(x, bx, sp), mix(764, 862, sp)); ctx.stroke()
                paper_boat(ctx, bx, wave_y(bx, t, 880), 18, sp, glow_=P(t, W_(27, "invested") - 0.3, W_(27, "invested")) * 0.8)
        label(ctx, "INVESTMENT FUNDS SPREAD THEIR BETS", 360, 800, jp, 22, MUTED, 2)
        chip(ctx, "STARTUPS NEED MONEY BEFORE THEY EARN MUCH", 960, 300, P(t, T[7], T[7] + 0.4) * (1 - P(t, T[8] - 0.4, T[8])), col=AMBER, size=28, fill=0.2)
        fa = P(t, T[8] - 0.3, T[8] + 0.2)
        if fa > 0:
            jar(ctx, 1060, 500, 190, 170, 0.7 - 0.25 * P(t, W_(26, "into") - 0.3, W_(26, "into") + 1.2), fa, hi=0.5)
            label(ctx, "GOVERNMENT FUND OF FUNDS", 1060, 300, fa, 22, AMBER2, 2)
            for k, x in enumerate(jx):
                pp = P(t, W_(26, "into") - 0.3 + 0.1 * k, W_(26, "into") + 0.3 + 0.1 * k)
                if pp > 0: arrow(ctx, 1060, 505, x, 598, pp, AMBER, lw=4, head=12, curve=0.1)
            odo(ctx, "₹7,000+ CRORE", 360, 430, 54, AMBER2, P(t, W_(26, "seven") - 0.2, W_(26, "rupees") + 0.2), fa)
            label(ctx, "PUT INTO INVESTMENT FUNDS", 360, 475, fa, 22, MUTED, 2)
        ia = P(t, W_(27, "invested") - 0.3, W_(27, "invested"))
        odo(ctx, "₹26,900+ CRORE", 360, 620, 54, GOOD, P(t, W_(27, "twenty") - 0.2, W_(27, "rupees") + 0.2), ia)
        label(ctx, "INVESTED BY THOSE FUNDS IN", 360, 665, ia, 22, MUTED, 2)
        odo(ctx, "1,420+ STARTUPS", 360, 730, 44, WHITE, P(t, W_(27, "one") - 0.2, W_(27, "startups") + 0.2), ia)
        sa = P(t, T[10] - 0.3, T[10] + 0.2, eback)
        if sa > 0:
            ctx.save(); ctx.translate(1500, 420); SC(ctx, clamp(sa, 0, 1.1)); ctx.translate(-1500, -420)
            jar(ctx, 1500, 500, 160, 150, 0.75, 1.0, hi=0.4)
            ctx.restore()
            chip(ctx, "SECOND FUND OF FUNDS: ₹10,000 CRORE", 1440, 250, sa, col=AMBER, size=26, fill=0.95, tcol=INK)
        ungroup(ctx, a5)
    ctx.restore()
    src_tag(ctx, SRC_O, P(t, T[1], T[1] + 0.4) * (1 - P(t, W_(21, "fifty") - 0.4, W_(21, "fifty"))))
    src_tag(ctx, SRC_P, P(t, W_(21, "fifty"), W_(21, "fifty") + 0.4))
for _i, (_y, _v, _k) in enumerate(BARS):
    _tk = W_(*_k) if _k else mix(W_(19, "eighteen"), W_(20, "twenty", 2), _i / 4)
    ev(_tk - 0.4, "rise", 0.25 if _k else 0.12)
ev(W_(21, "most") - 0.2, "chime", 0.3)
for _k in range(12): ev(L(22) + 0.1 * _k, "pop", 0.08)
ev(W_(23, "twenty") - 0.2, "steps", 0.25); ev(W_(24, "forty") - 0.2, "tick", 0.3)
ev(W_(25, "investment") - 0.3, "fill", 0.25); ev(W_(25, "spread") - 0.2, "swish", 0.25)
ev(L(26) - 0.2, "pop", 0.3); ev(W_(26, "into") - 0.2, "coins", 0.35); ev(W_(27, "invested") - 0.2, "coins", 0.3)
ev(L(28) - 0.2, "panelclick", 0.35)


# =========================================================== F  why so many are allowed to sink (29-40)
def scene_sink(ctx, t):
    T = [L(i) for i in range(29, 42)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[3], 1.03, 960, 560), (T[4], 1.0, 960, 540),
                             (W_(32, "few") + 0.4, 1.05, 1100, 560), (T[4], 1.0, 960, 540), (T[5], 1.0, 960, 540), (T[7], 1.03, 960, 540),
                             (T[8], 1.0, 960, 540), (T[9], 1.03, 960, 560), (T[10], 1.0, 960, 540), (LE(40), 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[0], T[1] - 0.2, 3, "Why so many are allowed to sink")
    # 30-32: back to the boats; a promise; an investor's ten bets
    a1 = P(t, T[1] - 0.3, T[1]) * (1 - P(t, T[4] - 0.4, T[4]))
    if a1 > 0:
        group(ctx)
        rain(ctx, t, 0.4, -100, W + 100, 0, 700)
        kerb(ctx, -200, 2200, 700, 1.0)
        stream(ctx, t, -200, 2200, 700, 230, 1.0, rain_=0.6)
        pa = P(t, T[2] - 0.3, T[2]) * (1 - P(t, T[3] - 0.3, T[3]))
        figure(ctx, 300, 672, 84, hexc("D9B24A"), max(pa, P(t, T[1], T[1] + 0.4) * (1 - P(t, T[3] - 0.3, T[3]))))
        chip(ctx, "PROMISE: MY BOAT WILL REACH THE END", 640, 430, pa, col=WHITE, size=28, fill=0.95, tcol=INK)
        fewa = P(t, W_(31, "very") - 0.3, W_(31, "very")) * (1 - P(t, T[3] - 0.3, T[3]))
        for k in range(2):
            x = 760 + k * 380; paper_boat(ctx, x, wave_y(x, t, 700), 56, fewa)
        chip(ctx, "VERY FEW BOATS WOULD EVER BE MADE", 960, 300, fewa, col=RED, size=30, fill=0.95, tcol=INK)
        ia = P(t, T[3] - 0.3, T[3] + 0.2)
        if ia > 0:
            for k in range(10):
                fate = "far" if k == 6 else ("drift" if k in (2, 8) else "sink")
                x0 = 330 + k * 140
                ts = W_(32, "fail") - 0.5 + 0.15 * k
                x = x0 + (190 * max(0, t - W_(32, "few")) if fate == "far" else 30 * max(0, t - T[3]) * (fate == "drift"))
                sk = clamp((t - ts) / 0.9) if fate == "sink" else 0
                paper_boat(ctx, x, wave_y(x, t, 700), 50, ia * (1 - 0.6 * clamp(sk * 1.5 - 0.5)), sink=sk, soak=sk, glow_=P(t, W_(32, "few") - 0.3, W_(32, "few")) if fate == "far" else 0)
            label(ctx, "AN INVESTOR'S TEN BETS", 960, 540, ia * (1 - P(t, W_(32, "few") - 0.3, W_(32, "few"))), 26, MUTED, 3)
            chip(ctx, "MOST BETS ARE EXPECTED TO FAIL", 960, 300, P(t, W_(32, "expect") - 0.3, W_(32, "expect")) * (1 - P(t, W_(32, "hope") - 0.3, W_(32, "hope"))), col=RED, size=30, fill=0.95, tcol=INK)
            ha = P(t, W_(32, "hope") - 0.3, W_(32, "hope"))
            chip(ctx, "A FEW BIG SUCCESSES PAY FOR ALL THE LOSSES", 960, 300, ha, col=GOOD, size=30, fill=0.95, tcol=INK)
            coin_pile(ctx, 1600, 545, int(9 * P(t, W_(32, "pay") - 0.3, W_(32, "losses") + 0.3)), ha)
        ungroup(ctx, a1)
    # 33: no central count
    a2 = P(t, T[4] - 0.3, T[4]) * (1 - P(t, T[5] - 0.4, T[5]))
    if a2 > 0:
        group(ctx)
        panel(ctx, 560, 360, 800, 420, 1.0)
        font(ctx, 26, "Bold"); text(ctx, "A CENTRAL COUNT OF STARTUPS", 960, 420, A_(MUTED, 1.0), align="center", spacing=4)
        for k, s in enumerate(("THAT SUCCEEDED", "THAT FAILED")):
            y = 520 + k * 120
            font(ctx, 36, "Black"); text(ctx, s, 640, y, A_(WHITE, 1.0))
            ctx.set_source_rgba(*SLATE[:3], 0.6); ctx.set_line_width(3); ctx.set_dash([10, 10]); ctx.new_path(); ctx.move_to(1040, y + 6); ctx.line_to(1300, y + 6); ctx.stroke(); ctx.set_dash([])
            qmark(ctx, 1170, y, P(t, W_(33, "succeed") - 0.3 + 0.3 * k, W_(33, "succeed") + 0.3 * k), 50)
        magnifier(ctx, 1200, 620, 70, P(t, T[4] + 0.3, T[4] + 0.8))
        chip(ctx, "NOT KEPT CENTRALLY, THE GOVERNMENT SAYS", 960, 300, P(t, W_(33, "central") - 0.3, W_(33, "central")), col=AMBER, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a2)
    # 34-35: failing made faster
    a3 = P(t, T[5] - 0.3, T[5]) * (1 - P(t, T[7] - 0.4, T[7]))
    if a3 > 0:
        group(ctx)
        chip(ctx, "FAILING MADE FASTER", 960, 300, P(t, T[5], T[5] + 0.4), col=AMBER, size=32, fill=0.95, tcol=INK)
        x0 = 380; k_ = 1080 / 180
        p1 = P(t, W_(34, "ninety") - 0.4, W_(34, "days") + 0.3, eio)
        p2 = P(t, W_(34, "hundred") - 0.4, W_(34, "days", 1) + 0.3, eio)
        label(ctx, "RECOGNISED STARTUP", x0, 440, P(t, W_(34, "recognised") - 0.3, W_(34, "recognised")), 26, AMBER2, 3, align="left")
        hbar(ctx, x0, 500, 90 * k_ * p1, 56, AMBER, 1.0)
        font(ctx, 34, "Black"); text(ctx, "ABOUT 90 DAYS", x0 + 90 * k_ * p1 + 24, 512, A_(WHITE, P(t, W_(34, "days") - 0.2, W_(34, "days") + 0.2)))
        label(ctx, "MOST OTHER COMPANIES", x0, 620, p2 * 2, 26, MUTED, 3, align="left")
        hbar(ctx, x0, 680, 180 * k_ * p2, 56, SLATE, 1.0)
        font(ctx, 34, "Black"); text(ctx, "180 DAYS", x0 + 180 * k_ * p2 - 20, 692, A_(WHITE, P(t, W_(34, "days", 1) - 0.2, W_(34, "days", 1) + 0.2)), align="right")
        label(ctx, "TO WIND UP A FIRM", 960, 850, P(t, W_(34, "wound") - 0.3, W_(34, "wound")), 24, MUTED, 3)
        ma = P(t, T[6] - 0.3, T[6])
        if ma > 0:
            ctx.set_source_rgba(*GOOD[:3], 0.9 * ma); ctx.set_line_width(4); ctx.set_dash([12, 10]); ctx.new_path()
            ctx.move_to(x0 + 90 * k_, 470); ctx.line_to(x0 + 90 * k_, 735); ctx.stroke(); ctx.set_dash([])
            chip(ctx, "HALF THE TIME", x0 + 90 * k_, 760, ma, col=GOOD, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a3)
    # 36: the paper is used again
    a4 = P(t, T[7] - 0.3, T[7]) * (1 - P(t, T[8] - 0.4, T[8]))
    if a4 > 0:
        group(ctx)
        stream(ctx, t, 100, 1820, 720, 170, 1.0)
        sk = P(t, W_(36, "sinks") - 0.4, W_(36, "quickly") + 0.2)
        paper_boat(ctx, 560, wave_y(560, t, 720), 60, 1.0, sink=sk, soak=sk)
        lift = P(t, W_(36, "paper") - 0.4, W_(36, "paper") + 0.4, eio)
        fold = P(t, W_(36, "used") - 0.3, W_(36, "next") + 0.2, eio)
        land = P(t, W_(36, "next") - 0.2, W_(36, "one") + 0.4, eio)
        if lift > 0:
            x = mix(mix(560, 960, lift), 1340, land); y = mix(mix(720, 480, eo3(lift)), wave_y(1340, t, 720), land)
            if fold < 1: flat_paper(ctx, x, y, 70, 1.0 - (fold >= 1), fold, rot=0.2 * math.sin(t * 2) * (1 - fold))
            else: paper_boat(ctx, x, y, 60, 1.0, glow_=0.6)
        for k, (s, w) in enumerate((("THE PAPER", "paper"), ("THE TIME", "time"), ("THE PEOPLE", "people"))):
            chip(ctx, s, 640 + k * 320, 330, P(t, W_(36, w) - 0.3, W_(36, w)), col=AMBER, size=28, fill=0.2)
        chip(ctx, "USED AGAIN FOR THE NEXT ONE", 960, 410, P(t, W_(36, "used") - 0.3, W_(36, "used")), col=GOOD, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a4)
    # 37: people, lessons and money move on
    a5 = P(t, T[8] - 0.3, T[8]) * (1 - P(t, T[9] - 0.4, T[9]))
    if a5 > 0:
        group(ctx)
        cols = ((T[8], "WORKERS", "TO OTHER FIRMS", "w"), (W_(37, "founders"), "FOUNDERS", "TO THE NEXT IDEA", "f"), (W_(37, "money"), "MONEY", "TO IDEAS THAT WORK", "m"))
        for k, (tk, s1, s2, kind) in enumerate(cols):
            p = P(t, tk - 0.3, tk + 0.2, eback)
            if p <= 0: continue
            x = 960 + (k - 1) * 520
            ctx.save(); ctx.translate(x, 580); SC(ctx, clamp(p, 0, 1.1)); ctx.translate(-x, -580)
            panel(ctx, x - 230, 340, 460, 480, 1.0)
            font(ctx, 34, "Black"); text(ctx, s1, x, 400, A_(AMBER2, 1.0), align="center", spacing=3)
            mvp = P(t, tk + 0.2, tk + 1.6, eio)
            if kind == "w":
                office(ctx, x + 120, 720, 90, 1.0)
                figure(ctx, mix(x - 150, x + 20, mvp), 720, 44, GOOD, 1.0, bob=4 * abs(math.sin(t * 6)) * (mvp < 1))
            elif kind == "f":
                bulb(ctx, x + 120, 560, 90, 1.0, mvp)
                figure(ctx, mix(x - 150, x, mvp), 720, 44, hexc("D9B24A"), 1.0, bob=4 * abs(math.sin(t * 6)) * (mvp < 1))
            else:
                stream(ctx, t, x - 210, x + 210, 700, 60, 1.0)
                paper_boat(ctx, x + 100, wave_y(x + 100, t, 700), 46, 1.0, glow_=mvp)
                for j in range(5):
                    q = clamp(mvp * 1.4 - j * 0.1)
                    coin(ctx, mix(x - 160, x + 100, q), mix(560, 620, q) - 60 * math.sin(math.pi * q), 14, 1.0 * (q < 1) + 0.0)
            font(ctx, 26, "Bold"); text(ctx, s2, x, 790, A_(WHITE, 1.0), align="center", spacing=2)
            ctx.restore()
        ungroup(ctx, a5)
    # 38: creative destruction
    a6 = P(t, T[9] - 0.3, T[9]) * (1 - P(t, T[10] - 0.4, T[10]))
    if a6 > 0:
        group(ctx)
        headline(ctx, "Creative destruction", 330, t, W_(38, "creative") - 0.2, 72, WHITE, hi={0, 1})
        stream(ctx, t, 100, 1820, 720, 170, 1.0)
        rp = P(t, W_(38, "new") - 0.3, W_(38, "things") + 0.3, LIN)
        for k in range(6):
            x = 360 + k * 240
            ok = clamp(rp * 7 - k)
            paper_boat(ctx, x, wave_y(x, t, 720), 44, 1.0, sink=clamp(ok * 1.2), soak=1.0, col=hexc("8E97A6"))
            nb = clamp(ok * 1.2 - 0.4)
            if nb > 0: paper_boat(ctx, mix(x - 220, x, eo3(nb)), wave_y(x, t, 720), 44, nb, glow_=0.4)
        label(ctx, "NEW FIRMS REPLACE OLD WAYS OF DOING THINGS", 960, 440, P(t, W_(38, "new") - 0.3, W_(38, "new")), 26, MUTED, 3)
        fa = P(t, W_(38, "forward") - 0.6, W_(38, "forward"))
        if fa > 0: arrow(ctx, 560, 560, 1360, 560, fa, GOOD, lw=8, head=24)
        chip(ctx, "THE ECONOMY MOVES FORWARD", 960, 520, fa, col=GOOD, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a6)
    # 39-40: the real costs, and not advice
    a7 = P(t, T[10] - 0.3, T[10])
    if a7 > 0:
        group(ctx); ground(ctx, 840, 1.0)
        ca = 1 - P(t, T[11] - 0.4, T[11])
        chip(ctx, "BUT THERE ARE REAL COSTS", 960, 300, ca * P(t, T[10], T[10] + 0.4), col=RED, size=32, fill=0.95, tcol=INK)
        ja = P(t, W_(39, "jobs") - 0.3, W_(39, "jobs"))
        for k in range(6):
            lost = k in (1, 3, 4)
            col = mixc(GOOD, RED, ja if lost else 0)
            figure(ctx, 300 + k * 110, 830, 80, col, ca * P(t, W_(39, "people") - 0.4 + 0.05 * k, W_(39, "people") + 0.05 * k))
        label(ctx, "PEOPLE LOSE THEIR JOBS", 575, 560, ja * ca, 28, RED, 3)
        ma = P(t, W_(39, "investors") - 0.5, W_(39, "investors"))
        for j in range(8):
            q = clamp((t - W_(39, "money") + 0.3 - 0.18 * (j - 2)) / 0.9) if j >= 2 else 0.0
            cx_ = 1340 + (j % 2) * 60 - 30; cy_ = 820 - (j // 2) * 34
            coin(ctx, cx_ + 40 * q, mix(cy_, cy_ + 260, q * q), 28, ca * ma * (1 - q))

        label(ctx, "SOME INVESTORS LOSE MONEY", 1340, 560, ma * ca, 28, RED, 3)
        na = P(t, T[11] - 0.3, T[11])
        if na > 0:
            stream(ctx, t, 300, 1620, 760, 120, na)
            paper_boat(ctx, 960, wave_y(960, t, 760), 70, na, sink=0.5 + 0.1 * math.sin(t), soak=0.6)
            chip(ctx, "NOT ADVICE TO INVEST IN ANY STARTUP", 960, 360, na, col=AMBER, size=34, fill=0.95, tcol=INK)
            label(ctx, "MOST YOUNG FIRMS DO NOT SURVIVE. THE RISK IS REAL.", 960, 450, P(t, W_(40, "most") - 0.3, W_(40, "most")), 28, WHITE, 2)
        ungroup(ctx, a7)
    ctx.restore()
    src_tag(ctx, SRC_O, P(t, T[4] - 0.2, T[4] + 0.2) * (1 - P(t, T[7] - 0.3, T[7])))
ev(L(30) - 0.2, "rainloop", 0.25); ev(L(30), "stream", 0.25)
ev(W_(31, "promise") - 0.2, "paper", 0.3); ev(W_(31, "very") - 0.2, "error", 0.2)
ev(L(32) - 0.1, "swish", 0.25)
for _k in range(7): ev(W_(32, "fail") - 0.5 + 0.15 * _k, "plop", 0.15)
ev(W_(32, "few") - 0.2, "whooshup", 0.3); ev(W_(32, "pay") - 0.2, "coins", 0.35)
ev(L(33) - 0.2, "slide", 0.3); ev(W_(33, "central") - 0.2, "pop", 0.3)
ev(L(34) - 0.2, "whoosh", 0.25); ev(W_(34, "ninety") - 0.4, "rise", 0.3); ev(W_(34, "hundred") - 0.4, "rise", 0.25); ev(L(35) - 0.1, "ding", 0.3)
ev(W_(36, "sinks") - 0.3, "plop", 0.35); ev(W_(36, "paper") - 0.3, "paper", 0.3); ev(W_(36, "used") - 0.2, "fold", 0.45); ev(W_(36, "next") - 0.1, "splash", 0.25)
for _w in ("workers", "founders", "money"): ev(W_(37, _w) - 0.3, "panelclick", 0.35)
ev(W_(37, "founders") + 0.6, "ding", 0.2); ev(W_(37, "money") + 0.4, "coins", 0.25)
ev(W_(38, "creative") - 0.2, "impact", 0.3)
for _k in range(6): ev(W_(38, "new") - 0.2 + _k * 0.25, "plop", 0.1)
ev(W_(38, "forward") - 0.5, "whooshup", 0.3)
ev(L(39) - 0.1, "thud", 0.3); ev(W_(39, "jobs") - 0.2, "error", 0.25); ev(W_(39, "investors") - 0.1, "coins", 0.25)
ev(L(40) - 0.2, "pop", 0.3)


# =========================================================== G  recap (41-44)
def scene_recap(ctx, t):
    t0 = L(41)
    stage(ctx, 1.0, 0, grid=0.3)
    headline(ctx, "Let us put it together", 300, t, t0, 60, WHITE, hi={4})
    cards = ((L(42), "YOUNG, NEW, AIMING HIGH", "Under 10 years old, sales below ₹100 crore a year", "boat"),
             (L(43), "55,000+ IN 2025-26", "More than 2.23 lakh recognised in total", "strip"),
             (L(44), "MANY WILL SINK", "A faster exit lets people and money move on", "fold"))
    for k, (tk, ttl, sub, kind) in enumerate(cards):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 540
        ctx.save(); ctx.translate(x, 620); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-x, -620)
        panel(ctx, x - 240, 420, 480, 420, 1.0)
        if kind == "boat": paper_boat(ctx, x, 620, 70, 1.0, glow_=0.5)
        elif kind == "strip": boat_strip(ctx, x - 150, 560, 10, 5, 75, 20, 1.0, 1.0, hi_from=8, t=t)
        else:
            paper_boat(ctx, x - 90, 620, 44, 1.0, sink=0.55, soak=0.8)
            arrow(ctx, x - 40, 560, x + 50, 560, 1.0, GOOD, lw=4, head=12)
            paper_boat(ctx, x + 100, 620, 44, 1.0, glow_=0.6)
        font(ctx, 28, "Black"); text(ctx, ttl, x, 690, A_(AMBER2, 1.0), align="center", spacing=2)
        font(ctx, 24, "Bold"); lines_in(ctx, sub, x, 740, 420, 32, WHITE)
        ctx.restore()
ev(L(41) - 0.1, "whoosh", 0.3)
for _i in (42, 43, 44): ev(L(_i) - 0.3, "panelclick", 0.4)


# =========================================================== H  take-away (45-46)
def scene_take(ctx, t):
    t0, t1 = L(45), L(46)
    ctx.save(); cam(ctx, t, [(t0, 1.04, 960, 540), (t1, 1.0, 960, 540), (LE(46), 1.06, 960, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.2, warm=0.14)
    sa = P(t, W_(46, "sunk") - 0.4, W_(46, "sunk"))
    headline(ctx, "One thing to take with you", 300, t, t0, 64, WHITE, hi={1}, a=1 - sa)
    a = P(t, t1 - 0.4, t1)
    if a > 0:
        group(ctx)
        kerb(ctx, -200, 2200, 720, 1.0)
        stream(ctx, t, -200, 2200, 720, 240, 1.0)
        sk = 1 - P(t, W_(46, "waste") - 0.2, W_(46, "waste") + 0.3)
        paper_boat(ctx, 600, wave_y(600, t, 720), 56, 1.0, sink=0.85 * sk + 0.0, soak=sk)
        fold = P(t, W_(46, "economy") - 0.4, W_(46, "try") + 0.3, eio)
        lift = P(t, W_(46, "waste") - 0.2, W_(46, "waste") + 0.4, eio)
        if lift > 0 and fold < 1:
            flat_paper(ctx, 600, mix(720, 560, lift), 62, 1.0, fold)
        if fold >= 1:
            go = max(0.0, t - (W_(46, "try") + 0.3))
            for k in range(5):
                x = 600 + 150 * max(0.0, go - k * 0.6)
                if go > k * 0.6: paper_boat(ctx, x, wave_y(x, t, 720), 56 if k == 0 else 40, 1.0, glow_=0.7)
        ungroup(ctx, a)
    ctx.restore()
    chip(ctx, "A SUNK PAPER BOAT IS NOT ALWAYS A WASTE", 960, 380, sa * (1 - P(t, W_(46, "economy") - 0.3, W_(46, "economy"))), col=SLATE, size=32, fill=0.6, tcol=WHITE)
    chip(ctx, "TRY, FAIL, TRY AGAIN", 960, 380, P(t, W_(46, "try") - 0.3, W_(46, "try")), col=AMBER, size=36, fill=0.95, tcol=INK)
    chip(ctx, "MORE GOOD IDEAS FLOAT OVER TIME", 960, 460, P(t, W_(46, "floats") - 0.3, W_(46, "floats")), col=GOOD, size=30, fill=0.95, tcol=INK)
ev(L(45) - 0.1, "whoosh", 0.3); ev(L(46) - 0.2, "stream", 0.3); ev(W_(46, "waste") - 0.2, "paper", 0.35)
ev(W_(46, "economy") - 0.2, "fold", 0.45); ev(W_(46, "try") + 0.3, "splash", 0.3); ev(W_(46, "floats") - 0.3, "chime", 0.35)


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
    text(ctx, "Data: Commerce and Industry Ministry via PIB, and the 2019 startup notification. Sources in the description.", 960, 960, A_(MUTED, 0.8 * a), align="center")
    text(ctx, "For learning only, not investment advice.", 960, 990, A_(MUTED, 0.8 * a), align="center")


# =========================================================== edit plan
EXIT_T = LE(46) + 0.7
OUT_T = EXIT_T
ev(EXIT_T + 0.1, "chime", 0.3)
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_story, "paperfold", 1.0), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.6, scene_what, "zoom", 0.6),
    (L(18) - 0.6, scene_many, "paperfold", 1.0), (L(29) - 0.6, scene_sink, "zoom", 0.6),
    (L(41) - 0.4, scene_recap, "zoom", 0.6), (L(45) - 0.6, scene_take, "paperfold", 1.0),
    (EXIT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "Paper boats in a rain stream"), (L(9), "Three questions"), (L(11), "What a startup is"),
            (L(18), "How many India has seen"), (L(29), "Why so many are allowed to sink"), (L(41), "Recap"), (L(45), "One thing to take"), (EXIT_T, "")]
HIDE = [(LE(46) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(18)), (L(18), L(29)), (L(29), L(41))]
QLAB = ("WHAT IT IS", "HOW MANY", "WHY LET THEM SINK")
TRACK_END = L(41)
TRACK_HIDE = [(L(11) - 0.6, L(12) + 0.3), (L(18) - 0.6, L(19) + 0.3), (L(29) - 0.6, L(30) + 0.3)]
LEAKS = [L(9) - 0.3, L(25) - 0.3, L(36) - 0.3, L(41) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(41), L(41) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "twenty"), W_(1, "two"), W_(22, "two"), W_(23, "twenty"), W_(24, "forty"), W_(26, "seven"), W_(27, "twenty"), W_(34, "ninety")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(6, "few") - 0.8, W_(21, "fifty") - 0.5, W_(32, "few") - 0.6, W_(38, "creative") - 0.5, W_(46, "try") - 0.5],
           progB=[(L(18), L(29))], progC=L(36), intro=L(3),
           beat=[(L(12) + 0.4, L(18) - 0.4), (L(19), L(29) - 0.4), (L(30), L(41) - 0.4), (L(42), L(45) - 0.4)],
           bass0=L(3) + 0.4, take=L(45),
           arp=[(L(4), L(9) - 0.4), (L(36), L(40) - 0.4), (LE(46) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(42) + 0.2], outro=LE(46) + 0.9)
