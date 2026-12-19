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
from obj7 import light_leak, figure, paint_blur
from obj18 import SCy, dep_board
from obj8 import plane
from obj5 import suitcase, palm, tower
from obj40 import *
from fx3 import country_shape
from objects import world_map
SRC_T = "Source: Ministry of Tourism, Annual Tourism Snapshot 2025"
SRC_P = "Source: Ministry of Tourism, via PIB (11 Aug 2025)"
SRC_W = "Worked out from Ministry of Tourism figures"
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
BLUE = hexc("5AA9E6")
GRN = INK_IN
RED = hexc("E8625D")


def stage(ctx, a=1.0, floor=0):
    """dark stage with a cool glow from above, for the data scenes"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("0F1D36")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *BLUE[:3], 0.07 * a); sp.add_color_stop_rgba(1, *BLUE[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def cnt(t, times, d=0.22):
    """how many stamps have landed by t (the newest one partly)"""
    return sum(clamp((t - tk) / d) for tk in times)


def spread(a, b, n):
    return [a + (b - a) * k / max(1, n - 1) for k in range(n)] if n > 1 else [a]


def stamp_times(times, kind="inkstamp", g=0.22, every=1):
    for k, tk in enumerate(times):
        if k % every == 0: ev(tk, kind, g)


def coin_stack(ctx, cx, base, n, a=1.0, col=AMBER, r=48, sym="$"):
    if a <= 0: return
    for k in range(int(n)):
        y = base - k * r * 0.22
        ctx.save(); ctx.translate(cx, y); SC(ctx, 1, 0.32)
        ctx.new_path(); ctx.set_source_rgba(*mixc(col, hexc("6B4A10"), 0.35)[:3], a); ctx.arc(0, 0, r, 0, 6.283); ctx.fill()
        ctx.restore()
        ctx.save(); ctx.translate(cx, y - 5); SC(ctx, 1, 0.32)
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.arc(0, 0, r, 0, 6.283); ctx.fill()
        ctx.restore()
    font(ctx, int(r * 0.7), "Black"); rtext(ctx, sym, cx, base - n * r * 0.22 + r * 0.05, A_(INK, 0.7 * a), align="center")


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 560), (W_(0, "three") + 0.3, 1.04, 1080, 540), (t1, 1.02, 960, 540),
                             (W_(1, "ninety") + 0.4, 1.04, 840, 540), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.4)
    runway_scene(ctx, t, 1.0, 640)
    # a plane takes off to the right
    u = P(t, 0.3, W_(0, "abroad") + 0.6, eio)
    if 0 < u < 1:
        x = mix(980, 1900, u); y = mix(720, 140, u ** 1.3); s = mix(70, 150, u)
        glow(ctx, x - s, y + s * 0.2, s * 0.8, RED, 0.25 * (1 - u))
        plane(ctx, x, y, s, 1.0 - P(u, 0.85, 1.0), -0.55, hexc("DCE4F0"))
    # a plane lands from the left
    v = P(t, W_(1, "in") - 0.6, W_(1, "india") + 0.5, eio)
    if 0 < v < 1:
        x = mix(-120, 900, v); y = mix(150, 660, v ** 0.9); s = mix(150, 60, v)
        plane(ctx, x, y, s, 1.0 - P(v, 0.9, 1.0), 0.42, hexc("DCE4F0"))
    da = P(t, t2 - 0.3, t2 + 0.2)
    dim(ctx, 0.25 + 0.6 * da)
    oa = 1 - P(t, t2 - 0.3, t2)
    odo(ctx, "3.28 CRORE", 1440, 400, 96, RED, P(t, W_(0, "three") - 0.2, W_(0, "lakh") + 0.3), oa)
    label(ctx, "TRIPS ABROAD BY INDIANS, 2025", 1440, 460, P(t, W_(0, "trips") - 0.2, W_(0, "trips") + 0.2) * oa, 26, WHITE, 3)
    odo(ctx, "91 LAKH", 480, 400, 96, GOOD, P(t, W_(1, "ninety") - 0.2, W_(1, "lakh") + 0.3), oa)
    label(ctx, "FOREIGN TOURISTS IN, 2025", 480, 460, P(t, W_(1, "tourists") - 0.2, W_(1, "tourists") + 0.2) * oa, 26, WHITE, 3)
    if da > 0:
        stamp_mark(ctx, 360, 560, 150, da, -0.08, "in", 0, pop=P(t, W_(2, "foreign") - 0.2, W_(2, "foreign") + 0.1))
        label(ctx, "1 IN", 360, 700, da * P(t, W_(2, "came") - 0.2, W_(2, "came")), 34, GOOD, 4)
        font(ctx, 40, "Black"); text(ctx, "vs", 620, 575, A_(MUTED, da), align="center")
        for k in range(3):
            tk = W_(2, "three") - 0.3 + k * 0.16
            stamp_mark(ctx, 870 + k * 260, 560, 150, da, (-0.1, 0.06, -0.03)[k], "out", k % 3, pop=P(t, tk, tk + 0.3))
        stamp_mark(ctx, 1640, 560, 150, da * 0.6, 0.12, "out", 1, pop=P(t, W_(2, "out") - 0.2, W_(2, "out") + 0.1) * 0.6)
        label(ctx, "MORE THAN 3 OUT", 1130, 700, da * P(t, W_(2, "out") - 0.2, W_(2, "out")), 34, RED, 4)
    qa = P(t, W_(2, "gap") - 0.4, W_(2, "gap"))
    if qa > 0:
        bubble(ctx, 360, 790, 1200, 96, qa)
        font(ctx, 40, "Black"); text(ctx, "WHAT DOES THIS GAP MEAN FOR INDIA?", 960, 852, A_(AMBER2, qa), align="center", spacing=1)
    ctx.restore()
    src_tag(ctx, SRC_T, P(t, W_(0, "three"), W_(0, "three") + 0.5) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "pachime", 0.35); ev(0.4, "takeoff", 0.45)
ev(W_(0, "three") - 0.2, "tick", 0.3)
ev(W_(1, "in") - 0.6, "jet", 0.3); ev(W_(1, "ninety") - 0.2, "tick", 0.3)
ev(W_(2, "foreign") - 0.2, "inkstamp", 0.5)
for _k in range(3): ev(W_(2, "three") - 0.3 + _k * 0.16, "inkstamp", 0.45)
ev(W_(2, "gap") - 0.4, "riser", 0.3)


# =========================================================== B  the passport (3-8)
PX, PY, PW, PH = 960, 610, 520, 600
IN_T = spread(W_(4, "entry") - 0.1, LE(4) - 0.3, 3) + [W_(6, "left") - 0.2]
EXIT_T = spread(W_(5, "exit") - 0.1, LE(5) - 0.3, 3) + spread(W_(6, "right") + 0.1, LE(6) - 0.1, 9)

def scene_pass(ctx, t):
    t3, t4, t5, t6, t7, t8 = L(3), L(4), L(5), L(6), L(7), L(8)
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.2, 960, 600), (t3 + 1.2, 1.0, 960, 600), (t4 + 0.2, 1.0, 960, 600), (t4 + 0.9, 1.3, 720, 640), (LE(4) - 0.1, 1.3, 720, 640),
                             (t5 + 0.6, 1.3, 1200, 640), (LE(5) - 0.1, 1.3, 1200, 640), (t6 + 0.6, 1.0, 960, 580), (t8, 1.0, 960, 560), (LE(8) + 0.5, 1.03, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0)
    op = P(t, t3 + 0.3, t3 + 1.1, eio)
    if op < 1:
        closed_passport(ctx, PX, PY, 420, 580, 1 - op, -0.04 * (1 - op))
    if op > 0:
        ctx.save(); ctx.translate(PX, PY); SC(ctx, mix(0.45, 1.0, op), 1.0); ctx.translate(-PX, -PY)
        group(ctx)
        passport(ctx, PX, PY, PW, PH, 1.0, cnt(t, IN_T), cnt(t, EXIT_T), labels=P(t, W_(4, "left") - 0.3, W_(4, "left")),
                 hi_in=win(t, W_(4, "left"), LE(4)), hi_out=win(t, W_(5, "right"), LE(5)), cap_in=4, cap_out=12, sin=150, sout=125)
        ungroup(ctx, op)
        ctx.restore()
    # line 7: money in and out
    ma = P(t, t7 - 0.2, t7 + 0.2) * (1 - P(t, t8 + 0.4, t8 + 0.8))
    if ma > 0:
        for k in range(5):
            u = ((t - t7) * 0.5 + k / 5) % 1.0
            money_coin(ctx, mix(60, PX - PW + 60, u), PY - 120 + k * 50, 30, ("$", "£", "€", "$", "€")[k], ma * min(1, u * 5) * (1 - P(u, 0.85, 1.0)))
        arrow(ctx, 90, PY + 230, PX - PW - 30, PY + 230, ma * P(t, W_(7, "into") - 0.3, W_(7, "into")), GOOD, 8)
        label(ctx, "MONEY IN", 250, PY + 290, ma * P(t, W_(7, "into") - 0.3, W_(7, "into")), 30, GOOD, 3)
        oa = P(t, W_(7, "out") - 0.4, W_(7, "out"))
        for k in range(5):
            u = ((t - W_(7, "out")) * 0.5 + k / 5) % 1.0
            if t > W_(7, "out") - 0.4:
                money_coin(ctx, mix(PX + PW - 60, 1880, u), PY - 120 + k * 50, 30, "₹", ma * oa * min(1, u * 5) * (1 - P(u, 0.85, 1.0)))
        arrow(ctx, PX + PW + 30, PY + 230, 1830, PY + 230, ma * oa, RED, 8)
        label(ctx, "MONEY OUT", 1670, PY + 290, ma * oa, 30, RED, 3)
    ba = P(t, W_(8, "trade") - 0.4, W_(8, "trade"))
    if ba > 0:
        bubble(ctx, 560, 196, 800, 90, ba)
        font(ctx, 38, "Black"); text(ctx, "A TRIP ACROSS A BORDER IS TRADE", 960, 255, A_(WHITE, ba), align="center", spacing=1)
    sa = P(t, W_(8, "score") - 0.4, W_(8, "score") + 0.1, eback)
    if sa > 0:
        chip(ctx, "IN  4", PX - PW - 110, PY, clamp(sa), col=GOOD, size=34, fill=0.95, tcol=INK)
        chip(ctx, "OUT  12", PX + PW + 110, PY, clamp(sa), col=RED, size=34, fill=0.95, tcol=INK)
    ctx.restore()
    example_tag(ctx, P(t, t6, t6 + 0.4) * (1 - P(t, LE(8) - 0.2, LE(8) + 0.3)))
ev(L(3) + 0.3, "pageturn", 0.35)
stamp_times(IN_T, g=0.4); stamp_times(EXIT_T, g=0.35)
ev(L(7) - 0.1, "coins", 0.3); ev(W_(7, "out") - 0.4, "coins", 0.3)
ev(W_(8, "trade") - 0.4, "whoosh", 0.25); ev(W_(8, "score") - 0.4, "stamp", 0.4)


# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9, t10 = L(9), L(10)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (LE(10) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "So, three questions", 300, t, t9, 64, WHITE, hi={2})
    items = (("Who comes to India?", "in", W_(10, "who")), ("Who goes out?", "out", W_(10, "who", 1)), ("What does tourism earn?", "earn", W_(10, "what")))
    for k, (s, kind, tt) in enumerate(items):
        q = P(t, tt - 0.3, tt + 0.2, eback)
        if q <= 0: continue
        x = 440 + k * 520; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        panel(ctx, x - 230, y - 200, 460, 400, 1.0, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"QUESTION {k + 1}", x, y - 150, A_(AMBER2, 1), align="center", spacing=5)
        if kind == "in":
            stamp_mark(ctx, x, y - 30, 120, 1.0, -0.06, "in", 0)
        elif kind == "out":
            stamp_mark(ctx, x, y - 30, 120, 1.0, 0.06, "out", 1)
        else:
            for j, sym in enumerate(("$", "£", "€")): money_coin(ctx, x - 110 + j * 60, y - 30, 30, sym, 1.0)
            arrow(ctx, x + 40, y - 30, x + 80, y - 30, 1.0, WHITE, 5, head=12)
            money_coin(ctx, x + 125, y - 30, 40, "₹", 1.0)
        font(ctx, 28, "Black"); lines_in(ctx, s, x, y + 120, 400, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(9) - 0.1, "whoosh", 0.3)
for _n, _w in ((0, "who"), (1, "who"), (0, "what")): ev(W_(10, _w, _n) - 0.3, "pop", 0.45)


# =========================================================== D  who comes in (11-18)
YRS = (("2019", 10.93, "1.09 CRORE", 14), ("2022", 6.44, "64 LAKH", 15), ("2024", 9.95, "99.5 LAKH", 13), ("2025", 9.15, "91.5 LAKH", 12))
CX_IN = (560, 840, 1120, 1400)
BASE_IN = 840
SHARE_IN = (("us", "UNITED STATES", 20.1), ("gb", "UNITED KINGDOM", 11.9), ("au", "AUSTRALIA", 6.0), ("ca", "CANADA", 5.9), ("bd", "BANGLADESH", 5.1))

def stamp_column(ctx, x, base, val, p, a, kind="in", s=84, step=50):
    """a column of stamps, one stamp = 10 lakh; val in stamps, grown to p"""
    if a <= 0 or p <= 0: return
    shown = val * p
    n = int(math.ceil(shown - 1e-6))
    ctx.save(); ctx.new_path(); ctx.rectangle(x - 120, base - shown * step - 4, 240, shown * step + 60); ctx.clip()
    for k in range(n):
        stamp_mark(ctx, x + math.sin(k * 2.3) * 6, base - k * step - step / 2, s, a, math.sin(k * 1.7) * 0.12, kind, k % 3)
    ctx.restore()


def scene_in(ctx, t):
    T = {i: L(i) for i in range(11, 20)}
    part2 = P(t, T[16] - 0.4, T[16])
    ctx.save(); cam(ctx, t, [(T[11] - 0.6, 1.04, 960, 560), (T[12], 1.0, 960, 560), (T[12] + 0.8, 1.12, 1180, 600), (LE(13) - 0.2, 1.12, 1180, 600),
                             (T[14] + 0.5, 1.0, 960, 560), (LE(15), 1.0, 960, 560), (T[16] + 0.3, 1.02, 960, 560), (LE(18) + 0.4, 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0)
    q_heading(ctx, t, T[11], T[12] + 0.6, 1, "Who comes to India")
    if part2 < 1:
        group(ctx)
        ca = P(t, T[12] - 0.2, T[12] + 0.3)
        if ca > 0:
            ctx.set_source_rgba(1, 1, 1, 0.18 * ca); ctx.rectangle(420, BASE_IN, 1120, 2); ctx.fill()
        for k, (yr, val, lab, ln) in enumerate(YRS):
            g0 = W_(ln, "twenty") - 0.3 if ln != 12 else W_(12, "ninety") - 0.3
            if ln == 13: g0 = W_(13, "ninety") - 0.4
            if ln == 14: g0 = W_(14, "one") - 0.4
            if ln == 15: g0 = W_(15, "sixty") - 0.4
            p = P(t, g0, g0 + 1.0, eo3)
            x = CX_IN[k]
            stamp_column(ctx, x, BASE_IN, val, p, 1.0)
            la = P(t, g0 + 0.5, g0 + 0.9)
            label(ctx, lab, x, BASE_IN - val * 50 - 26, la, 34 if ln == 12 else 28, WHITE if ln != 12 else GOOD, 2)
            label(ctx, yr, x, BASE_IN + 46, P(t, g0 - 0.2, g0 + 0.2), 28, MUTED, 3)
        da = P(t, W_(13, "eight") - 0.3, W_(13, "eight") + 0.1, eback)
        if da > 0:
            arrow(ctx, CX_IN[2] + 70, BASE_IN - 9.95 * 50 - 70, CX_IN[3] - 70, BASE_IN - 9.15 * 50 - 70, clamp(da), RED, 6, curve=-0.25)
            chip(ctx, "8% FEWER", 1260, BASE_IN - 12.3 * 50, clamp(da), col=RED, size=26, fill=0.95, tcol=INK)
        pa = P(t, W_(14, "before") - 0.3, W_(14, "before"))
        if pa > 0:
            yy = BASE_IN - 10.93 * 50
            ctx.set_source_rgba(*AMBER2[:3], 0.8 * pa); ctx.set_line_width(3); ctx.set_dash([14, 10])
            ctx.move_to(460, yy); ctx.line_to(460 + 1080 * P(t, W_(14, "before") - 0.3, W_(14, "before") + 0.6), yy); ctx.stroke(); ctx.set_dash([])
            chip(ctx, "BEFORE THE PANDEMIC", 1500, yy - 2, pa, size=24, fill=0.2, align="left")
        ra = P(t, W_(15, "recovering") - 0.4, W_(15, "recovering"))
        chip(ctx, "TRAVEL STILL RECOVERING", CX_IN[1], BASE_IN - 6.44 * 50 - 96, ra, col=BLUE, size=22, fill=0.9, tcol=INK)
        chip(ctx, "ONE STAMP = 10 LAKH TOURISTS", 420, 330, P(t, W_(12, "tourists") - 0.2, W_(12, "tourists") + 0.2) * (1 - P(t, T[14] - 0.4, T[14])),
             col=GOOD, size=24, fill=0.9, tcol=INK, align="left")
        ungroup(ctx, 1 - part2)
    if part2 > 0:
        group(ctx)
        label(ctx, "WHERE FOREIGN TOURISTS CAME FROM, 2025", 960, 300, 1.0, 30, AMBER2, 3)
        for k, (code, name, sh) in enumerate(SHARE_IN):
            g0 = W_(16, "united") - 0.2 if k == 0 else W_(17, ("united", "australia", "canada", "bangladesh")[k - 1]) - 0.3
            p = P(t, g0, g0 + 0.7, eo3)
            if p <= 0: continue
            y = 400 + k * 104
            flag40(ctx, code, 420, y, 34, clamp(p * 2))
            ln = sh * 40 * p
            ctx.set_source_rgba(*GOOD[:3], 0.9); rrect(ctx, 480, y - 30, max(8, ln), 60, 12); ctx.fill()
            font(ctx, 24, "Black"); text(ctx, name, 500, y + 9, A_(INK, clamp(p * 2 - 0.6)))
            label(ctx, f"{sh:.0f}%" if sh >= 10 else f"{sh:.0f}%", 480 + ln + 60, y + 12, clamp(p * 2 - 1), 34, WHITE, 1)
        fa = P(t, W_(16, "one") - 0.3, W_(16, "one") + 0.2) * (1 - P(t, T[17] + 0.4, T[17] + 0.8))
        if fa > 0:
            for k in range(5):
                figure(ctx, 1450 + k * 70, 450, 30, GOOD if k == 0 else SLATE, fa)
            label(ctx, "ABOUT 1 IN 5", 1590, 500, fa, 28, GOOD, 3)
        ra = P(t, W_(18, "roots") - 0.4, W_(18, "roots"))
        if ra > 0:
            bubble(ctx, 360, 900 - 100, 1200, 84, ra)
            font(ctx, 32, "Black"); text(ctx, "MANY HAVE INDIAN ROOTS AND COME TO SEE FAMILY", 960, 856, A_(WHITE, ra), align="center", spacing=1)
        ungroup(ctx, part2)
    ctx.restore()
    src_tag(ctx, SRC_T, P(t, T[12], T[12] + 0.5) * (1 - P(t, T[19] - 0.3, T[19])))
for _ln, _g in ((12, W_(12, "ninety") - 0.3), (13, W_(13, "ninety") - 0.4), (14, W_(14, "one") - 0.4), (15, W_(15, "sixty") - 0.4)):
    for _k in range(0, 10, 3): ev(_g + _k * 0.09, "inkstamp", 0.25)
ev(W_(13, "eight") - 0.3, "blip", 0.35); ev(W_(14, "before") - 0.3, "whoosh", 0.2)
ev(L(16) - 0.4, "whoosh", 0.3); ev(W_(16, "united") - 0.2, "pop", 0.4)
for _w in ("united", "australia", "canada", "bangladesh"): ev(W_(17, _w) - 0.3, "pop", 0.3)
ev(W_(18, "roots") - 0.4, "chime", 0.3)


# =========================================================== E  who goes out (19-27)
DEST = (("ae", "UNITED ARAB EMIRATES", 26.3), ("sa", "SAUDI ARABIA", 10.3), ("th", "THAILAND", 6.8), ("us", "UNITED STATES", 6.1), ("sg", "SINGAPORE", 4.7))
GO19 = spread(W_(21, "two") - 0.2, W_(21, "two") + 1.4, 27)

def grid_page(ctx, x0, y0, w, h, n, a, kind="out", cols=5, rows=7, title=None, sub=None, col=RED):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, x0 + 10, y0 + 14, w, h, 14); ctx.fill()
    ctx.save(); ctx.new_path(); rrect(ctx, x0, y0, w, h, 14); ctx.clip()
    page_texture(ctx, x0, y0, w, h, a, 4)
    cw, chh = w / cols, (h - 40) / rows
    nn = int(math.ceil(n - 1e-6))
    for k in range(nn):
        r, c = divmod(k, cols)
        pop = clamp(n - k) if k == nn - 1 else 1.0
        stamp_mark(ctx, x0 + (c + 0.5) * cw, y0 + 40 + (r + 0.5) * chh, cw * 0.62, a, math.sin(k * 1.3) * 0.12, kind, k % 3, pop=pop)
    ctx.restore()
    if title: label(ctx, title, x0 + w / 2, y0 - 70, a, 44, col, 1)
    if sub: label(ctx, sub, x0 + w / 2, y0 - 24, a, 24, MUTED, 3)


def scene_out(ctx, t):
    T = {i: L(i) for i in range(19, 29)}
    pB = P(t, T[22] - 0.4, T[22]); pC = P(t, T[24] - 0.4, T[24]); pD = P(t, T[26] - 0.4, T[26])
    ctx.save(); cam(ctx, t, [(T[19] - 0.6, 1.04, 960, 560), (T[20], 1.0, 960, 560), (T[20] + 0.6, 1.08, 1120, 580), (LE(20), 1.08, 1120, 580),
                             (T[21] + 0.6, 1.0, 960, 560), (T[26], 1.0, 960, 560), (T[26] + 1.2, 1.04, 960, 580), (T[27] + 0.4, 1.0, 960, 560), (LE(27) + 0.4, 1.03, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0)
    q_heading(ctx, t, T[19], T[20] + 0.6, 2, "Who goes out")
    a1 = 1 - pB
    if a1 > 0:
        group(ctx)
        n25 = 32.8 * P(t, W_(20, "three") - 0.3, W_(20, "lakh") + 1.0, LIN)
        n19 = 26.9 * P(t, W_(21, "two") - 0.2, W_(21, "two") + 1.4, LIN)
        grid_page(ctx, 1040, 370, 460, 560, n25, P(t, T[20] - 0.2, T[20] + 0.3), title="3.28 CRORE" if n25 > 0.5 else None, sub="TRIPS ABROAD, 2025")
        grid_page(ctx, 420, 370, 460, 560, n19, P(t, W_(21, "far") - 0.3, W_(21, "far")), title="2.69 CRORE" if n19 > 0.5 else None, sub="TRIPS ABROAD, 2019", col=WHITE)
        pa = P(t, W_(21, "six") - 0.3, W_(21, "six") + 0.1, eback)
        chip(ctx, "+6% ON 2024", 1640, 650, clamp(pa), col=RED, size=28, fill=0.95, tcol=INK)
        chip(ctx, "ONE STAMP = 10 LAKH TRIPS", 760, 640, P(t, W_(20, "trips") - 0.2, W_(20, "trips") + 0.2) * (1 - P(t, W_(21, "far") - 0.6, W_(21, "far") - 0.3)), col=RED, size=24, fill=0.9, tcol=INK)
        ungroup(ctx, a1)
    if pB > 0 and pC < 1:
        group(ctx)
        label(ctx, "DEPARTURES, NOT ONLY HOLIDAYS", 960, 320, 1.0, 34, AMBER2, 3)
        kinds = (("holiday", "HOLIDAY", W_(22, "holidays")), ("work", "WORK", W_(22, "work")), ("study", "STUDY", W_(22, "study")),
                 ("business", "BUSINESS", W_(22, "business")), ("pilgrim", "PILGRIMAGE", W_(22, "pilgrimage")))
        for k, (kd, lab, tt) in enumerate(kinds):
            q = P(t, tt - 0.3, tt + 0.1, eback)
            if q <= 0: continue
            x = 480 + k * 240
            ctx.save(); ctx.translate(x, 470); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -470)
            panel(ctx, x - 100, 380, 200, 190, 1.0, r=20)
            trip_icon(ctx, kd, x, 455, 60, 1.0, AMBER2 if k else WHITE)
            label(ctx, lab, x, 545, 1.0, 22, WHITE, 2)
            ctx.restore()
        ca = P(t, T[23] - 0.2, T[23] + 0.3)
        if ca > 0:
            figure(ctx, 700, 900, 64, WHITE, ca)
            suitcase(ctx, 790, 900, 70, 90, RED, ca)
            for k in range(2):
                pp = P(t, W_(23, "twice") - 0.5 + k * 0.25, W_(23, "twice") - 0.25 + k * 0.25)
                stamp_mark(ctx, 1000 + k * 210, 790, 110, ca, (-0.08, 0.08)[k], "out", k, pop=pp)
            label(ctx, "ONE PERSON, TWO TRIPS = COUNTED TWICE", 1105, 680, ca * P(t, W_(23, "twice") - 0.3, W_(23, "twice")), 28, AMBER2, 2)
        ungroup(ctx, pB * (1 - pC))
    if pC > 0 and pD < 1:
        group(ctx)
        bx, by, bw = 380, 300, 1160
        ctx.set_source_rgba(0.03, 0.04, 0.07, 0.95); rrect(ctx, bx, by, bw, 90 + 5 * 104, 16); ctx.fill()
        font(ctx, 24, "Bold"); text(ctx, "TOP DESTINATIONS, 2025", bx + 34, by + 54, A_(AMBER2, 1), spacing=4)
        text(ctx, "SHARE OF TRIPS", bx + bw - 34, by + 54, A_(MUTED, 1), align="right", spacing=3)
        for k, (code, name, sh) in enumerate(DEST):
            tt = W_(24, "united") if k == 0 else W_(25, ("saudi", "thailand", "united", "singapore")[k - 1])
            f = P(t, tt - 0.3, tt)
            if f <= 0: continue
            y = by + 90 + k * 104
            sq = abs(math.cos(f * math.pi)) if f < 1 else 1
            ctx.save(); ctx.translate(0, y + 50); SC(ctx, 1, max(0.05, sq)); ctx.translate(0, -(y + 50))
            ctx.set_source_rgba(1, 1, 1, 0.05); ctx.rectangle(bx + 18, y + 6, bw - 36, 92); ctx.fill()
            flag40(ctx, code, bx + 70, y + 52, 30, 1.0)
            font(ctx, 30, "Black"); text(ctx, name, bx + 124, y + 63, A_(WHITE, 1))
            ln = sh * 12
            ctx.set_source_rgba(*RED[:3], 0.9); rrect(ctx, bx + 640, y + 32, ln, 40, 8); ctx.fill()
            text(ctx, f"{sh:.0f}%", bx + bw - 34, y + 63, A_(AMBER2 if k == 0 else WHITE, 1), align="right")
            ctx.restore()
        ua = P(t, W_(24, "four") - 0.3, W_(24, "four") + 0.1, eback)
        chip(ctx, "ABOUT 1 IN 4", bx + bw + 20, by + 90 + 52, clamp(ua), col=AMBER, size=24, fill=0.95, tcol=INK, align="left")
        ungroup(ctx, pC * (1 - pD))
    if pD > 0:
        group(ctx)
        passport(ctx, PX, 640, 460, 560, 1.0, 9.15, 32.8 * P(t, T[26] - 0.2, W_(26, "keeps") + 0.6, LIN), labels=1.0,
                 cap_in=11, sin=128, sout=128, ghost_in=11, ghost_a=P(t, W_(26, "climbed") - 0.4, W_(26, "climbed")),
                 hi_out=win(t, W_(26, "right"), W_(26, "while")), hi_in=win(t, W_(26, "left"), LE(26)))
        label(ctx, "91 LAKH IN", PX - 230, 320, P(t, T[26] + 0.2, T[26] + 0.6), 34, GOOD, 2)
        label(ctx, "3.28 CRORE OUT", PX + 230, 320, P(t, T[26] + 0.2, T[26] + 0.6), 34, RED, 2)
        ga = P(t, W_(26, "climbed") - 0.2, W_(26, "climbed") + 0.2) * (1 - P(t, T[27] - 0.3, T[27]))
        chip(ctx, "NOT YET BACK TO 2019", 290, 640, ga, col=GOOD, size=24, fill=0.9, tcol=INK)
        oa = P(t, W_(27, "two") - 0.3, W_(27, "more"))
        if oa > 0:
            dim(ctx, 0.95 * oa)
            odo(ctx, "2.36 CRORE", 960, 560, 120, RED, P(t, W_(27, "two") - 0.3, W_(27, "lakh") + 0.3), oa)
            label(ctx, "MORE EXIT STAMPS THAN ENTRY STAMPS", 960, 640, P(t, W_(27, "more") - 0.3, W_(27, "more")), 32, WHITE, 3)
        ungroup(ctx, pD)
    ctx.restore()
    src_tag(ctx, SRC_T, P(t, T[20], T[20] + 0.5) * (1 - P(t, T[22] - 0.3, T[22])))
    src_tag(ctx, SRC_T, P(t, T[24], T[24] + 0.5) * (1 - P(t, T[26] - 0.3, T[26])))
    src_tag(ctx, SRC_W, P(t, T[27], T[27] + 0.5) * (1 - P(t, LE(27), LE(27) + 0.3)))
ev(W_(20, "three") - 0.3, "counter", 0.35); ev(W_(21, "two") - 0.2, "counter", 0.3)
for _k in range(0, 33, 4): ev(W_(20, "three") - 0.3 + _k * 0.05, "inkstamp", 0.18)
ev(W_(21, "six") - 0.3, "blip", 0.35)
ev(L(22) - 0.4, "whoosh", 0.3)
for _w in ("holidays", "work", "study", "business", "pilgrimage"): ev(W_(22, _w) - 0.3, "pop", 0.35)
ev(L(23), "wheels", 0.35); ev(W_(23, "twice") - 0.5, "inkstamp", 0.4); ev(W_(23, "twice") - 0.25, "inkstamp", 0.4)
ev(L(24) - 0.4, "pachime", 0.35)
ev(W_(24, "united") - 0.3, "flip", 0.35)
for _w in ("saudi", "thailand", "united", "singapore"): ev(W_(25, _w) - 0.3, "flip", 0.3)
ev(L(26) - 0.4, "pageturn", 0.3); ev(W_(26, "keeps"), "counter", 0.3)
ev(W_(27, "two") - 0.3, "riser", 0.3); boom_at(W_(27, "more") - 0.1, 0.4, 0.45)


# =========================================================== F  what tourism earns, part 1 (28-36)
IND_X, IND_Y, IND_S = 760, 620, 620

def scene_earn(ctx, t):
    T = {i: L(i) for i in range(28, 38)}
    pB = P(t, T[30] - 0.4, T[30]); pC = P(t, T[31] - 0.4, T[31]); pD = P(t, T[32] - 0.4, T[32]); pE = P(t, T[35] - 0.4, T[35])
    ctx.save(); cam(ctx, t, [(T[28] - 0.6, 1.04, 960, 560), (T[29], 1.0, 960, 560), (T[29] + 0.8, 1.06, 760, 580), (W_(29, "kerala") - 0.2, 1.06, 760, 580),
                             (W_(29, "kerala") + 0.6, 1.06, 1160, 580), (T[30], 1.0, 960, 560), (T[32], 1.0, 960, 560), (LE(36) + 0.3, 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0)
    q_heading(ctx, t, T[28], T[29] + 0.4, 3, "What tourism earns")
    a1 = P(t, T[29] - 0.3, T[29] + 0.3) * (1 - pB)
    if a1 > 0:
        group(ctx)
        ground(ctx, 760, 1.0)
        wk = P(t, T[29] - 0.3, W_(29, "hotel") + 0.4, eio)
        figure(ctx, mix(180, 420, wk), 760, 60, BLUE, 1.0 - P(t, W_(29, "earns") - 0.4, W_(29, "earns")))
        suitcase(ctx, mix(180, 420, wk) + 50, 760, 50, 66, BLUE, 1.0 - P(t, W_(29, "earns") - 0.4, W_(29, "earns")))
        pink_hotel(ctx, 560, 760, 90, P(t, W_(29, "hotel") - 0.4, W_(29, "hotel")))
        label(ctx, "A HOTEL IN JAIPUR", 560, 820, P(t, W_(29, "jaipur") - 0.3, W_(29, "jaipur")), 26, WHITE, 3)
        ba = P(t, W_(29, "boat") - 0.4, W_(29, "boat"))
        if ba > 0:
            ctx.set_source_rgba(*hexc("0D2A3A")[:3], ba); ctx.rectangle(1060, 740, 600, 120); ctx.fill()
            for k in range(3): palm(ctx, 1110 + k * 220, 745, 70 + k * 6, ba, t)
            houseboat(ctx, 1360, 760, 80, ba, t)
        label(ctx, "A BOAT IN KERALA", 1360, 900, P(t, W_(29, "kerala") - 0.3, W_(29, "kerala")), 26, WHITE, 3)
        ea = P(t, W_(29, "earns") - 0.4, W_(29, "earns"))
        for k in range(8):
            u = ((t - W_(29, "earns")) * 0.6 + k / 8) % 1.0
            if ea <= 0: break
            sx = 560 if k % 2 == 0 else 1360
            money_coin(ctx, mix(sx, 960, u), mix(520, 300, u) - 80 * math.sin(math.pi * u), 26, ("$", "£", "€", "$")[k % 4], ea * min(1, u * 6) * (1 - P(u, 0.8, 1.0)))
        chip(ctx, "INDIA EARNS FOREIGN MONEY", 960, 300, ea, col=GOOD, size=32, fill=0.95, tcol=INK)
        ungroup(ctx, a1)
    if pB > 0 and pC < 1:
        group(ctx)
        country_shape(ctx, "356", IND_X, IND_Y, IND_S, hexc("22324F"), 1.0, stroke=AMBER)
        for k, (lab, tt) in enumerate((("SOFTWARE", W_(30, "software")), ("RICE", W_(30, "rice")))):
            u = P(t, tt, tt + 1.0, eio)
            x = mix(860, 1560, u); y = 520 + k * 180
            export_crate(ctx, x, y, 52, P(t, tt - 0.3, tt), lab)
            arrow(ctx, 900, y - 70, 900 + 560 * u, y - 70, P(t, tt - 0.2, tt + 0.2) * (1 - u * 0.5), RED, 5)
        label(ctx, "SOLD ABROAD: GOODS LEAVE", 1400, 850, P(t, W_(30, "rice") - 0.2, W_(30, "rice") + 0.3), 26, RED, 3)
        ta = P(t, W_(30, "even") - 0.4, W_(30, "even") + 0.1, eback)
        if ta > 0:
            export_crate(ctx, 740, 760, 70, clamp(ta), "TOURISM")
            stamp(ctx, "EXPORT", 740, 560, t, W_(30, "even") - 0.2, 52, GOOD, rot=-0.08)
        chip(ctx, "NOTHING LEAVES THE COUNTRY", 760, 280, P(t, W_(30, "nothing") - 0.3, W_(30, "nothing")), col=GOOD, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, pB * (1 - pC))
    if pC > 0 and pD < 1:
        group(ctx)
        exchange_board(ctx, 960, 560, 110, 1.0, t)
        chip(ctx, "DOLLARS, POUNDS, EUROS CHANGED INTO RUPEES", 960, 330, P(t, W_(31, "changed") - 0.3, W_(31, "changed")), size=28, fill=0.2)
        chip(ctx, "ADDS TO WHAT INDIA EARNS FROM THE WORLD", 960, 820, P(t, W_(31, "adds") - 0.3, W_(31, "adds")), col=GOOD, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, pC * (1 - pD))
    if pD > 0 and pE < 1:
        group(ctx)
        na = 1 - P(t, T[34] - 0.3, T[34] + 0.1)
        odo(ctx, "₹2.77 LAKH CRORE", 960, 400, 100, AMBER2, P(t, W_(32, "two") - 0.3, W_(32, "crore") + 0.3), na)
        label(ctx, "FOREIGN EXCHANGE EARNINGS FROM TOURISM, 2025", 960, 470, P(t, W_(32, "earnings") - 0.3, W_(32, "earnings")) * na, 28, WHITE, 3)
        da = P(t, W_(33, "thirty") - 0.3, W_(33, "dollars"))
        odo(ctx, "ABOUT $32 BILLION", 960, 620, 70, GOOD, da, na)
        ra = P(t, W_(33, "six") - 0.3, W_(33, "six") + 0.1, eback)
        chip(ctx, "6% LESS THAN 2024, IN RUPEES", 960, 720, clamp(ra) * na, col=RED, size=28, fill=0.95, tcol=INK)
        oa = P(t, T[34] - 0.3, T[34] + 0.2)
        if oa > 0:
            dim(ctx, 0.85 * oa)
            coin_stack(ctx, 700, 860, 31 * P(t, T[34], T[34] + 1.0, LIN), oa, AMBER, 64)
            coin_stack(ctx, 1220, 860, 32 * P(t, T[34] + 0.3, T[34] + 1.3, LIN), oa, AMBER, 64)
            label(ctx, "$31 BN", 700, 300, oa, 56, WHITE, 1); label(ctx, "2019", 700, 920, oa, 28, MUTED, 3)
            label(ctx, "$32 BN", 1220, 300, oa, 56, GOOD, 1); label(ctx, "2025", 1220, 920, oa, 28, MUTED, 3)
        ungroup(ctx, pD * (1 - pE))
    if pE > 0:
        group(ctx)
        label(ctx, "ABOUT THE SAME IN DOLLARS, WITH FEWER TOURISTS", 960, 300, 1.0, 32, AMBER2, 2)
        for k, (yr, nt, val, col) in enumerate((("2019", "1.09 CRORE TOURISTS", 2811, WHITE), ("2025", "91 LAKH TOURISTS", 3464, GOOD))):
            x = 640 + k * 640
            p = P(t, T[36] - 0.3 + k * 0.4, T[36] + 0.7 + k * 0.4, eo3)
            hgt = val / 3464 * 360 * p
            label(ctx, yr, x, 400, 1.0, 34, MUTED, 3)
            label(ctx, nt, x, 450, 1.0, 26, WHITE, 2)
            ctx.set_source_rgba(*col[:3], 0.9); rrect(ctx, x - 110, 930 - hgt, 220, hgt, 14); ctx.fill()
            if p > 0.6: label(ctx, f"${val:,}", x, 930 - hgt - 24, P(p, 0.6, 1.0), 48, col, 1)
        label(ctx, "SPENT PER VISITOR", 960, 640, P(t, W_(36, "spent") - 0.3, W_(36, "spent")), 30, AMBER2, 3)
        ungroup(ctx, pE)
    ctx.restore()
    example_tag(ctx, P(t, T[29], T[29] + 0.4) * (1 - P(t, T[30] - 0.3, T[30])))
    src_tag(ctx, SRC_T, P(t, T[32], T[32] + 0.5) * (1 - P(t, T[35] - 0.3, T[35])))
    src_tag(ctx, SRC_W, P(t, T[36], T[36] + 0.5) * (1 - P(t, LE(36), LE(36) + 0.3)))
ev(W_(29, "hotel") - 0.4, "pop", 0.35); ev(W_(29, "boat") - 0.4, "splash", 0.3); ev(W_(29, "earns") - 0.3, "coins", 0.35)
ev(L(30) - 0.3, "whoosh", 0.3); ev(W_(30, "software"), "crate", 0.3); ev(W_(30, "rice"), "crate", 0.3); ev(W_(30, "even") - 0.2, "inkstamp", 0.5)
ev(L(31) - 0.2, "register", 0.35); ev(W_(31, "adds") - 0.3, "chime", 0.3)
ev(W_(32, "two") - 0.3, "counter", 0.4); ev(W_(33, "thirty") - 0.3, "tick", 0.3); ev(W_(33, "six") - 0.3, "blip", 0.35)
ev(L(34) - 0.1, "coins", 0.4); ev(L(34) + 0.4, "coins", 0.35)
ev(L(35) - 0.3, "whoosh", 0.25); ev(L(36) - 0.2, "riser", 0.3)


# =========================================================== G  what tourism earns, part 2 (37-45)
def scene_earn2(ctx, t):
    T = {i: L(i) for i in range(37, 47)}
    pB = P(t, T[39] - 0.4, T[39]); pC = P(t, T[40] - 0.4, T[40]); pD = P(t, T[42] - 0.4, T[42]); pE = P(t, T[43] - 0.4, T[43])
    ctx.save(); cam(ctx, t, [(T[37] - 0.6, 1.06, 960, 580), (T[38], 1.0, 960, 560), (T[40], 1.0, 960, 560), (T[41], 1.04, 960, 560), (T[43], 1.0, 960, 560),
                             (T[43] + 0.8, 1.06, 1100, 580), (T[44], 1.06, 1100, 580), (T[44] + 0.8, 1.06, 820, 580), (T[45] + 0.2, 1.0, 960, 560), (LE(45) + 0.4, 1.03, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0)
    a1 = 1 - pB
    if a1 > 0:
        group(ctx)
        ground(ctx, 800, 1.0)
        fa = P(t, T[37] - 0.3, T[37] + 0.2)
        for k, (dx, s, fem) in enumerate(((0, 70, False), (70, 64, True), (130, 40, False))):
            figure(ctx, 360 + dx, 800, s, WHITE, fa, female=fem)
        suitcase(ctx, 560, 800, 70, 90, RED, fa)
        for k in range(3): tower(ctx, 1380 + k * 150, 800, 110, (420, 560, 360)[k], fa, lit=0.7, t=t, spire=(k == 1))
        label(ctx, "DUBAI", 1530, 860, fa, 28, MUTED, 4)
        xa = P(t, T[38] - 0.2, T[38] + 0.3)
        ma = P(t, W_(37, "flows") - 0.4, W_(37, "flows")) * (1 - xa)
        for k in range(8):
            u = ((t - W_(37, "flows")) * 0.55 + k / 8) % 1.0
            if ma <= 0: break
            money_coin(ctx, mix(640, 1380, u), 560 - 140 * math.sin(math.pi * u), 28, "₹", ma * min(1, u * 6) * (1 - P(u, 0.85, 1.0)))
        arrow(ctx, 660, 640, 1320, 640, ma, RED, 8)
        chip(ctx, "THEIR BILLS EARN MONEY FOR OTHER COUNTRIES", 960, 300, P(t, W_(37, "earn") - 0.3, W_(37, "earn")) * (1 - xa), col=RED, size=28, fill=0.95, tcol=INK)
        xa = P(t, T[38] - 0.2, T[38] + 0.3)
        if xa > 0:
            dim(ctx, 0.75 * xa)
            exchange_board(ctx, 960, 560, 100, xa, t, rev=True)
            chip(ctx, "RUPEES CHANGED INTO DIRHAMS", 960, 360, xa * P(t, W_(38, "changed") - 0.3, W_(38, "changed")), size=28, fill=0.2)
            chip(ctx, "SPENT IN ANOTHER ECONOMY", 960, 790, xa * P(t, W_(38, "spent") - 0.3, W_(38, "spent")), col=RED, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a1)
    if pB > 0 and pC < 1:
        group(ctx)
        passport(ctx, PX, 600, 420, 500, 1.0, 4, 12, labels=1.0, cap_in=4, cap_out=12, sin=118, sout=118)
        arrow(ctx, 120, 600, PX - 420 - 40, 600, 1.0, GOOD, 8); label(ctx, "MONEY IN", 260, 560, 1.0, 28, GOOD, 3)
        arrow(ctx, PX + 420 + 40, 600, 1800, 600, 1.0, RED, 8); label(ctx, "MONEY OUT", 1660, 560, 1.0, 28, RED, 3)
        chip(ctx, "NEITHER IS GOOD OR BAD ON ITS OWN", 960, 270, P(t, T[39] - 0.1, T[39] + 0.3), size=28, fill=0.2)
        chip(ctx, "TWO SIDES OF THE SAME TRADE", 960, 930, P(t, W_(39, "two") - 0.3, W_(39, "two")), col=AMBER, size=32, fill=0.95, tcol=INK)
        ungroup(ctx, pB * (1 - pC))
    if pC > 0 and pD < 1:
        group(ctx)
        unit_grid(ctx, 360, 300, 52, 5, P(t, T[40] - 0.2, T[40] + 0.9), hexc("2A3346"), AMBER, 1.0, gap=6)
        ga = P(t, W_(40, "five") - 0.3, W_(40, "five") + 0.1, eback)
        if ga > 0:
            bignum(ctx, "ABOUT 5%", 1300, 470, 110, AMBER2, ga)
            label(ctx, "OF INDIA'S ECONOMY, 2023-24", 1300, 540, clamp(ga), 28, WHITE, 3)
            label(ctx, "TOURISM AS A WHOLE", 1300, 360, clamp(ga), 26, MUTED, 4)
        ia = P(t, T[41] - 0.2, T[41] + 0.3)
        if ia > 0:
            for k in range(4): figure(ctx, 1110 + k * 60, 860, 50, AMBER2, ia, female=(k % 2 == 1))
            label(ctx, "INDIANS TRAVELLING IN INDIA", 1200, 920, ia, 22, AMBER2, 2)
            figure(ctx, 1620, 860, 50, BLUE, ia * P(t, W_(41, "foreign") - 0.3, W_(41, "foreign")))
            label(ctx, "FOREIGN VISITORS", 1620, 920, ia * P(t, W_(41, "foreign") - 0.3, W_(41, "foreign")), 22, BLUE, 2)
            label(ctx, "MOST OF IT", 1200, 700, ia * P(t, W_(41, "most") - 0.3, W_(41, "most")), 32, AMBER2, 3)
        ungroup(ctx, pC * (1 - pD))
    if pD > 0 and pE < 1:
        group(ctx)
        label(ctx, "WORK, OFTEN CLOSE TO HOME", 960, 320, 1.0, 34, AMBER2, 3)
        jobs = (("driver", "DRIVERS", W_(42, "drivers")), ("cook", "COOKS", W_(42, "cooks")), ("guide", "GUIDES", W_(42, "guides")), ("key", "HOTEL STAFF", W_(42, "hotel")))
        for k, (kd, lab, tt) in enumerate(jobs):
            q = P(t, tt - 0.3, tt + 0.1, eback)
            if q <= 0: continue
            x = 480 + k * 320
            ctx.save(); ctx.translate(x, 600); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -600)
            panel(ctx, x - 130, 430, 260, 330, 1.0, r=22)
            figure(ctx, x, 700, 56, WHITE, 1.0, female=(k == 2))
            job_icon(ctx, kd, x, 510, 60, 1.0, AMBER2)
            label(ctx, lab, x, 740, 1.0, 24, WHITE, 2)
            ctx.restore()
        ungroup(ctx, pD * (1 - pE))
    if pE > 0:
        group(ctx)
        passport(ctx, PX, 620, 440, 520, 1.0, 9, 24, labels=1.0, cap_in=11, cap_out=24, sin=120, sout=120, ghost_in=11,
                 ghost_a=P(t, T[44] - 0.2, T[44] + 0.3), hi_out=win(t, T[43], LE(43)), hi_in=win(t, T[44], LE(44)))
        ua = P(t, W_(43, "afford") - 0.4, W_(43, "afford"))
        if ua > 0:
            arrow(ctx, PX + 530, 800, PX + 530, 440, ua, GOOD, 8)
            chip(ctx, "MORE INDIANS CAN AFFORD TO TRAVEL", PX + 220, 280, ua * (1 - P(t, T[44] - 0.3, T[44])), col=GOOD, size=28, fill=0.95, tcol=INK)
        ca = P(t, W_(44, "chance") - 0.4, W_(44, "chance"))
        chip(ctx, "A CHANCE NOT FULLY USED YET", PX - 220, 280, ca * (1 - P(t, T[45] - 0.3, T[45])), col=AMBER, size=28, fill=0.95, tcol=INK)
        ba = P(t, T[45] - 0.2, T[45] + 0.3)
        if ba > 0:
            bubble(ctx, 460, 196, 1000, 90, ba)
            font(ctx, 36, "Black"); text(ctx, "BOTH PAGES TELL YOU SOMETHING", 960, 255, A_(WHITE, ba), align="center", spacing=2)
        ungroup(ctx, pE)
    ctx.restore()
    example_tag(ctx, P(t, T[37], T[37] + 0.4) * (1 - P(t, T[39] - 0.3, T[39])))
    src_tag(ctx, SRC_P, P(t, T[40], T[40] + 0.5) * (1 - P(t, T[42] - 0.3, T[42])))
ev(L(37) - 0.2, "wheels", 0.35); ev(W_(37, "flows") - 0.3, "coins", 0.35)
ev(L(38) - 0.2, "register", 0.35)
ev(L(39) - 0.4, "pageturn", 0.3); ev(W_(39, "two") - 0.3, "chime", 0.3)
ev(L(40) - 0.2, "tick", 0.3); boom_at(W_(40, "five") - 0.25, 0.3, 0.35)
ev(L(41), "pop", 0.3)
for _w in ("drivers", "cooks", "guides", "hotel"): ev(W_(42, _w) - 0.3, "pop", 0.35)
ev(L(43) - 0.4, "pageturn", 0.3); ev(W_(43, "afford") - 0.4, "riser", 0.25); ev(W_(44, "chance") - 0.4, "blip", 0.3)
ev(L(45) - 0.2, "stamp", 0.4)


# =========================================================== H  recap (46-50)
def scene_recap(ctx, t):
    t46, t47 = L(46), L(47)
    ctx.save(); cam(ctx, t, [(t46 - 0.4, 1.04, 960, 560), (t47, 1.0, 960, 540), (LE(50) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Let us put it together", 300, t, t46 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t47 - 0.3, t47))
    cards = (("91 LAKH IN", "Foreign tourists in 2025, fewer than in 2019", 47),
             ("3.28 CRORE OUT", "Trips abroad by Indians, more than ever", 48),
             ("MORE THAN 3 TO 1", "Trips out for every tourist in", 49),
             ("$32 BN EARNED", "Foreign tourists' spending counts as an export", 50))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 330 + k * 420; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 195, y - 270, 390, 520, 1.0, r=26, accent=AMBER)
        if k == 0: stamp_mark(ctx, x, y - 100, 130, 1.0, -0.06, "in", 0)
        elif k == 1: stamp_mark(ctx, x, y - 100, 130, 1.0, 0.06, "out", 1)
        elif k == 2:
            stamp_mark(ctx, x - 110, y - 100, 64, 1.0, -0.06, "in", 0)
            for j in range(3): stamp_mark(ctx, x - 10 + j * 64, y - 120 + (j % 2) * 40, 64, 1.0, 0.05 * (j - 1), "out", j)
        else: export_crate(ctx, x, y - 40, 60, 1.0, "EXPORT")
        font(ctx, 26, "Black"); lines_in(ctx, big, x, y + 110, 360, 32, A_(AMBER2, 1))
        font(ctx, 22, "Bold"); lines_in(ctx, small, x, y + 180, 350, 28, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(46) - 0.3, "riser", 0.35)
for _l in (47, 48, 49, 50): ev(L(_l) - 0.3, "inkstamp", 0.45)


# =========================================================== I  take-away (51-52)
def scene_take(ctx, t):
    t51, t52 = L(51), L(52)
    ha = P(t, t51 - 0.1, t51 + 0.3) * (1 - P(t, t52 - 0.4, t52))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t51 - 0.5, 1.0, 960, 540), (t52, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0)
        headline(ctx, "One thing to take with you", 540, t, t51, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t52 - 0.2, t52 + 0.4)
    if pa > 0:
        sw = P(t, W_(52, "watch") - 0.5, W_(52, "watch"))
        ctx.save(); cam(ctx, t, [(t52 - 0.2, 1.06, 960, 600), (W_(52, "export"), 1.0, 960, 580), (W_(52, "watch") - 0.3, 1.0, 960, 580),
                                 (W_(52, "left") + 0.4, 1.12, 780, 640), (LE(52) + 1.5, 1.08, 800, 630)], wob=0.3)
        group(ctx)
        stage(ctx, 1.0, 0)
        if sw < 1:
            group(ctx)
            ground(ctx, 800, 1.0)
            pink_hotel(ctx, 960, 800, 110, 1.0)
            figure(ctx, 1290, 800, 62, BLUE, 1.0); suitcase(ctx, 1360, 800, 60, 78, BLUE, 1.0)
            ea = P(t, W_(52, "export") - 0.3, W_(52, "export") + 0.1)
            if ea > 0: stamp(ctx, "EXPORT", 960, 380, t, W_(52, "export") - 0.25, 72, GOOD, rot=-0.07)
            ungroup(ctx, 1 - sw)
        if sw > 0:
            passport(ctx, PX, 640, 400, 460, sw, 9, 24, labels=1.0, cap_in=11, cap_out=24, sin=108, sout=108,
                     hi_in=P(t, W_(52, "left") - 0.2, W_(52, "left") + 0.3), ghost_in=11, ghost_a=0.8)
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "A FOREIGN GUEST IN AN INDIAN HOTEL", 960, 250, P(t, W_(52, "guest") - 0.3, W_(52, "guest")) * (1 - sw), col=BLUE, size=34, fill=0.95, tcol=INK)
        chip(ctx, "= AN EXPORT THAT NEVER LEAVES", 960, 940, P(t, W_(52, "never") - 0.4, W_(52, "never")) * (1 - sw), col=GOOD, size=34, fill=0.95, tcol=INK)
        chip(ctx, "WATCH THE LEFT PAGE TOO", 520, 200, P(t, W_(52, "left") - 0.3, W_(52, "left")), col=GOOD, size=36, fill=0.95, tcol=INK)
ev(L(51) - 0.3, "riser", 0.4); ev(W_(52, "guest") - 0.3, "pachime", 0.3); ev(W_(52, "export") - 0.25, "inkstamp", 0.55)
ev(W_(52, "watch") - 0.5, "pageturn", 0.35); ev(W_(52, "left") - 0.3, "chime", 0.4)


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
    font(ctx, 24, "Medium"); text(ctx, "Data: Ministry of Tourism, Annual Tourism Snapshot 2025, and PIB. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(52) + 0.8, "chime", 0.5)


# =========================================================== edit plan
OUT_T = LE(52) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_pass, "pageturn", 1.0), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.6, scene_in, "pageturn", 1.0),
    (L(19) - 0.6, scene_out, "pageturn", 1.0), (L(28) - 0.6, scene_earn, "pageturn", 1.0), (L(37) - 0.4, scene_earn2, "whip", 0.5),
    (L(46) - 0.4, scene_recap, "zoom", 0.6), (L(51) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The passport"), (L(9), "Three questions"), (L(11), "Who comes to India"),
            (L(19), "Who goes out"), (L(28), "What tourism earns"), (L(46), "Recap"), (L(51), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(52) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(19)), (L(19), L(28)), (L(28), L(46))]
QLAB = ("COMING IN", "GOING OUT", "EARNINGS")
TRACK_END = L(46)
TRACK_HIDE = [(L(11) - 0.6, L(12) + 0.6), (L(19) - 0.6, L(20) + 0.6), (L(28) - 0.6, L(29) + 0.4)]
LEAKS = [L(9) - 0.3, L(26) - 0.3, L(39) - 0.3, L(46) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(46), L(46) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "three"), W_(1, "ninety"), W_(12, "ninety"), W_(20, "three"), W_(27, "two"), W_(32, "two"), W_(33, "thirty"), W_(40, "five")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(13, "eight") - 0.5, W_(27, "two") - 0.5, W_(35, "same") - 0.5],
           progB=[(L(19), L(28))], progC=L(28), intro=L(3),
           beat=[(L(12) + 0.4, L(19) - 0.4), (L(20), L(28) - 0.4), (L(29), L(46) - 0.4), (L(47), L(51) - 0.4)],
           bass0=L(3) + 0.4, take=L(51),
           arp=[(L(4), L(9) - 0.4), (L(24), L(26) - 0.4), (LE(52) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(47) + 0.2], outro=LE(52) + 0.9)
