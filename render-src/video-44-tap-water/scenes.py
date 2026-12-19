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
from obj41 import village_land, well, calendar_page
from obj6 import hourglass
from obj38 import wrench
from obj39 import ripple_cover, tank, drop_fall
from obj44 import *
SRC_J = "Source: Ministry of Jal Shakti, via PIB (30 Mar 2026)"
SRC_C = "Source: Union Cabinet decision, via PIB (10 Mar 2026)"
SRC_W = "WHO estimate, cited by the government (PIB, 1 Feb 2025)"
SRC_K = "Michael Kremer's research, cited by the government (PIB, 1 Feb 2025)"
SRC_F = "Functionality check 2024, via PIB (30 Mar 2026)"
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
RED = hexc("E8625D")
DAWN = hexc("E9A46A")
HOME_X, WELL_X, PATH_Y = 1330, 560, 842


def stage(ctx, a=1.0, floor=0, grid=0.0, warm=0.05):
    """dark stage with a cool water-blue glow from above"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("0E1C36")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *BLUE[:3], warm * a); sp.add_color_stop_rgba(1, *BLUE[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if grid > 0:
        ctx.set_source_rgba(*BLUE[:3], 0.05 * grid * a); ctx.set_line_width(1)
        for x in range(-400, W + 400, 60): ctx.new_path(); ctx.move_to(x, -400); ctx.line_to(x, H + 400); ctx.stroke()
        for y in range(-400, H + 400, 60): ctx.new_path(); ctx.move_to(-400, y); ctx.line_to(W + 400, y); ctx.stroke()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def bar(ctx, x, base, w, h, col, a=1.0):
    if a <= 0 or h <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, base - h, w, h, min(14, h / 2)); ctx.fill()


def walk_x(t, keys):
    """keys = [(time, x)]: eased moves between key positions; returns (x, walking 0..1, facing)"""
    if t <= keys[0][0]: return keys[0][1], 0.0, (1 if len(keys) < 2 or keys[1][1] >= keys[0][1] else -1)
    for (t0, x0), (t1, x1) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            u = lin(t, t0, t1); x = mix(x0, x1, eio(u))
            mv = 1.0 if abs(x1 - x0) > 1 and 0.02 < u < 0.98 else 0.0
            return x, mv, (1 if x1 >= x0 else -1) if abs(x1 - x0) > 1 else 1
    return keys[-1][1], 0.0, 1


def home_grid(ctx, x0, y0, cols, rows, gap, s, n_lit, a=1.0, t=0.0, pop_p=1.0):
    """rows x cols home icons; the first n_lit (counted row by row from the top) get a tap"""
    n = cols * rows
    for k in range(n):
        q = clamp(pop_p * (n + 20) / 20 - k / 20) if pop_p < 1 else 1.0
        if q <= 0: continue
        r, c = divmod(k, cols)
        lit = clamp(n_lit - k)
        home_icon(ctx, x0 + c * gap, y0 + r * gap * 0.86, s, a * q, lit, pop=clamp(eback(clamp(q)), 0, 1.15))


def pct_arc(ctx, cx, cy, r, val, p, a=1.0, col=TEAL, gap=0.0, lw=40):
    """a half ring from left to right filled to val percent; gap 0..1 lights the missing share in coral"""
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.set_line_width(lw)
    ctx.new_path(); ctx.set_source_rgba(*SLATE[:3], 0.45 * a); ctx.arc(cx, cy, r, math.pi, 2 * math.pi); ctx.stroke()
    v = val / 100 * eo3(clamp(p))
    if v > 0:
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.arc(cx, cy, r, math.pi, math.pi + math.pi * v); ctx.stroke()
    if gap > 0:
        ctx.new_path(); ctx.set_source_rgba(*RED[:3], gap * a); ctx.arc(cx, cy, r, math.pi + math.pi * val / 100, 2 * math.pi); ctx.stroke()


def village_bg(ctx, t, a=1.0, hour=6.0):
    """village under a sky whose light follows the hour of the day (5 dawn, 13 noon, 19 dusk)"""
    u = clamp((hour - 5) / 14)
    sx = mix(260, 1680, u); sy = 470 - 330 * math.sin(u * math.pi)
    heat = 0.35 + 0.65 * math.sin(u * math.pi)
    village_land(ctx, t, a, horizon=600, green=0.35, heat=heat, sun=(sx, sy))
    dusk = clamp(1 - abs(u - 0.5) * 2.0)
    tint = clamp(0.5 - math.sin(u * math.pi) * 0.5) * 0.55
    if tint > 0:
        ctx.set_source_rgba(*mixc(DAWN, hexc("2A1F4A"), clamp(u * 2 - 1))[:3], tint * a); ctx.rectangle(-400, -400, W + 800, 1004); ctx.fill()
    ground(ctx, 820, 0.55 * a, hexc("2A2216"))


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 600), (W_(0, "six") + 0.5, 1.02, 960, 570), (t1, 1.0, 960, 560),
                             (W_(1, "eight") + 0.5, 1.04, 960, 570), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.8)
    a1 = 1 - P(t, W_(2, "twelve") - 0.4, W_(2, "twelve") + 0.1)
    if a1 > 0:
        group(ctx)
        lit = 10 * P(t, W_(0, "one") - 0.2, W_(0, "six") + 0.3, LIN) + 38 * P(t, W_(1, "eight") - 0.6, W_(1, "ten") + 0.2, LIN)
        home_grid(ctx, 515, 470, 10, 6, 98, 52, lit, 1.0, t, pop_p=P(t, t0 - 0.2, t0 + 1.2, LIN))
        o1 = 1 - P(t, t1 - 0.3, t1)
        odo(ctx, "1 IN 6", 960, 300, 92, AMBER2, P(t, W_(0, "one") - 0.1, W_(0, "six") + 0.3), o1)
        label(ctx, "VILLAGE HOMES WITH A TAP, AUGUST 2019", 960, 370, P(t, t0 + 0.2, t0 + 0.7) * o1, 28, MUTED, 3)
        o2 = P(t, t1 - 0.1, t1 + 0.3)
        odo(ctx, "8 IN 10", 960, 300, 92, BLUE, P(t, W_(1, "eight") - 0.1, W_(1, "ten") + 0.3), o2)
        label(ctx, "BY MARCH 2026, SAYS THE GOVERNMENT", 960, 370, o2 * P(t, W_(1, "government") - 0.3, W_(1, "government") + 0.2), 28, MUTED, 3)
        ungroup(ctx, a1)
    a2 = P(t, W_(2, "twelve") - 0.3, W_(2, "twelve")) * (1 - P(t, W_(2, "so") - 0.4, W_(2, "so")))
    if a2 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        odo(ctx, "12 CRORE+", 960, 470, 150, BLUE, P(t, W_(2, "twelve") - 0.2, W_(2, "crore") + 0.4))
        label(ctx, "HOMES CONNECTED", 960, 550, P(t, W_(2, "homes") - 0.3, W_(2, "homes")), 40, WHITE, 6)
        chip(ctx, "IN UNDER 7 YEARS", 960, 650, P(t, W_(2, "seven") - 0.3, W_(2, "seven")), col=AMBER, size=36, fill=0.95, tcol=INK)
        for k in range(9):
            q = P(t, W_(2, "connected") - 0.4 + k * 0.05, W_(2, "connected") + k * 0.05, eback)
            tap(ctx, 520 + k * 110, 790, 40, clamp(q), flow=clamp(q), t=t + k, base=860, stream_to=850)
        ungroup(ctx, a2)
    a3 = P(t, W_(2, "so") - 0.3, W_(2, "so") + 0.2)
    if a3 > 0:
        group(ctx)
        village_bg(ctx, t, 1.0, 5.6)
        wx = mix(1500, 700, P(t, W_(2, "so") - 0.2, LE(2) + 1.0, LIN))
        woman(ctx, wx, 860, 120, 1.0, t, walk=1.0, pots=2, face=-1)
        path_dots(ctx, 300, 1650, 872, 1.0, 0.7)
        ungroup(ctx, a3)
    ctx.restore()
    qchips(ctx, t, [("WHY DOES A TAP MATTER?", W_(2, "why")), ("WHO CARRIED THE WATER BEFORE?", W_(2, "who") - 0.1)], 180, a=a3)
    src_tag(ctx, SRC_J, P(t, t1, t1 + 0.4) * (1 - P(t, W_(2, "so") - 0.3, W_(2, "so"))))
ev(0.2, "riser", 0.25)
for _k in range(6): ev(L(0) + _k * 0.18, "pop", 0.12)
ev(W_(0, "one") - 0.1, "drip", 0.4); ev(W_(0, "six") - 0.2, "tick", 0.3)
ev(W_(1, "eight") - 0.6, "stream", 0.35); ev(W_(1, "eight") - 0.1, "chime", 0.35)
ev(W_(2, "twelve") - 0.3, "rise", 0.4); ev(W_(2, "seven") - 0.3, "pop", 0.4)
for _k in range(9): ev(W_(2, "connected") - 0.4 + _k * 0.05, "drip", 0.12)
ev(W_(2, "so") - 0.3, "whoosh", 0.3); ev(W_(2, "who") - 0.2, "steps", 0.35)


# =========================================================== B  the walk to the well (3-8)
def story_keys():
    t4 = L(4)
    a_ = W_(4, "walks") - 0.2; b_ = W_(4, "fills") - 0.1; c_ = W_(4, "carries") - 0.1
    af, ev_ = W_(5, "afternoon") - 0.3, W_(5, "evening") - 0.3
    m1 = (af + ev_) / 2; m2 = (ev_ + LE(5) + 0.4) / 2
    return [(L(3), HOME_X), (a_, HOME_X), (b_, WELL_X + 130), (c_, WELL_X + 130), (LE(4) + 0.2, HOME_X),
            (af, HOME_X), (m1, WELL_X + 130), (ev_, HOME_X), (m2, WELL_X + 130), (LE(5) + 0.4, HOME_X)]


def hour_at(t):
    return (5.0 + 1.5 * P(t, W_(4, "walks"), LE(4) + 0.2, LIN)
            + 7.5 * P(t, W_(5, "afternoon") - 0.4, W_(5, "afternoon") + 0.3)
            + 4.0 * P(t, W_(5, "evening") - 0.4, W_(5, "evening") + 0.3)
            - 11.5 * P(t, W_(7, "tap") - 0.4, W_(7, "tap") + 0.2))


def scene_story(ctx, t):
    T = {i: L(i) for i in range(3, 9)}
    hr = hour_at(t)
    ctx.save(); cam(ctx, t, [(T[3] - 0.6, 1.1, 1180, 600), (W_(3, "five") + 0.4, 1.04, 1100, 580), (T[4], 1.0, 960, 560),
                             (W_(4, "fills"), 1.1, 700, 600), (W_(4, "carries") + 0.3, 1.06, 900, 590), (LE(4), 1.0, 960, 560),
                             (T[6], 1.0, 960, 560), (LE(6), 1.03, 960, 550), (W_(7, "tap") + 0.3, 1.12, 1230, 620),
                             (LE(7), 1.08, 1180, 610), (T[8] + 0.3, 1.0, 960, 560), (LE(8) + 0.5, 1.03, 960, 560)], wob=0.35)
    village_bg(ctx, t, 1.0, hr)
    tapon = P(t, W_(7, "tap") - 0.3, W_(7, "tap") + 0.3, eback)
    gone = P(t, W_(7, "walk") - 0.2, W_(7, "gone") + 0.4)
    # the well, far from home
    well(ctx, WELL_X, 830, 90, 1.0 - 0.55 * gone, 1.0, 0.8, t, bucket=P(t, W_(4, "fills") - 0.2, W_(4, "fills") + 0.5) * (1 - P(t, W_(4, "carries") - 0.5, W_(4, "carries"))))
    home_front(ctx, 1560, 830, 115, 1.0, t, tap_a=clamp(tapon), flow=P(t, W_(7, "tap") + 0.1, W_(7, "tap") + 0.6), night=clamp((hr - 17) / 2))
    path_dots(ctx, WELL_X + 120, HOME_X + 20, PATH_Y + 30, P(t, T[3] + 0.3, W_(4, "walks") + 0.4), 1.0, erase=gone)
    # the woman: walks, fills at the well, carries back
    keys = story_keys()
    x, mv, face = walk_x(t, keys)
    water = P(t, W_(4, "fills"), W_(4, "fills") + 0.6)
    trip_back = 1.0 if face < 0 else 0.0
    if t > W_(7, "tap") - 0.4:
        x = mix(x, 1265, P(t, W_(7, "tap") - 0.4, W_(7, "tap") + 0.3)); mv = 0.0; face = 1
    woman(ctx, x, PATH_Y + 40, 112, 1.0, t, walk=mv, pots=2, face=face, water=water if t < LE(4) + 0.3 else 1.0)
    ctx.restore()
    # the clock of her day
    ca = P(t, T[3] - 0.2, T[3] + 0.4) * (1 - P(t, T[8], T[8] + 0.5))
    if ca > 0:
        segs = [(5, 6.5, AMBER, P(t, W_(4, "walks"), LE(4))), (14, 15.5, AMBER, P(t, W_(5, "afternoon") - 0.2, W_(5, "afternoon") + 0.8)),
                (18, 19.5, AMBER, P(t, W_(5, "evening") - 0.2, W_(5, "evening") + 0.8))]
        fade = 1 - P(t, W_(7, "hours") - 0.3, W_(7, "hours") + 0.5)
        segs = [(a_, b_, c_, p_ * fade) for a_, b_, c_, p_ in segs]
        day_clock(ctx, 1640, 330, 92, ca, segs, hour=hr, label=("5 AM" if hr < 6.6 else ("2 PM" if hr < 14.8 else "6 PM")) if t < W_(7, "tap") else "HOURS BACK")
    pa = P(t, W_(6, "pays") - 0.3, W_(6, "pays")) * (1 - P(t, T[7] - 0.3, T[7]))
    if pa > 0:
        panel(ctx, 620, 230, 680, 230, pa, r=22, accent=AMBER)
        font(ctx, 30, "Black")
        text(ctx, "PAID FOR THESE HOURS?", 680, 310, A_(WHITE, pa), spacing=2)
        text(ctx, "COUNTED IN THE ECONOMY?", 680, 400, A_(WHITE, pa * P(t, W_(6, "measure") - 0.3, W_(6, "measure"))), spacing=2)
        cross_mark(ctx, 1220, 298, 32, P(t, W_(6, "pays") - 0.1, W_(6, "pays") + 0.4), col=CORAL)
        cross_mark(ctx, 1220, 388, 32, P(t, W_(6, "measure") - 0.1, W_(6, "measure") + 0.4), col=CORAL)
    chip(ctx, "TRIP 2", 960, 210, win(t, W_(5, "afternoon") - 0.2, W_(5, "evening") - 0.4), col=AMBER, size=32, fill=0.95, tcol=INK)
    chip(ctx, "TRIP 3", 960, 210, win(t, W_(5, "evening") - 0.2, LE(5) + 0.4), col=AMBER, size=32, fill=0.95, tcol=INK)
    chip(ctx, "A TAP IN HER COURTYARD", 960, 210, win(t, W_(7, "tap") - 0.2, W_(7, "walk") - 0.2), col=BLUE, size=34, fill=0.95, tcol=INK)
    chip(ctx, "THE WALK IS GONE, AND SO ARE THE HOURS", 960, 210, win(t, W_(7, "walk") - 0.2, T[8] + 0.2), col=BLUE, size=34, fill=0.95, tcol=INK)
    chip(ctx, "ONE SIMPLE CHANGE", 960, 210, win(t, T[8] + 0.2, LE(8) + 0.4), col=AMBER2, size=34, fill=0.95, tcol=INK)
    example_tag(ctx, P(t, T[3], T[3] + 0.4))
ev(L(3) - 0.2, "sunrise", 0.35); ev(W_(3, "five") - 0.2, "clocktick", 0.35)
for _t0, _t1 in ((W_(4, "walks") - 0.2, W_(4, "fills") - 0.1), (W_(4, "carries") - 0.1, LE(4) + 0.2)):
    for _k in range(int((_t1 - _t0) / 0.5)): ev(_t0 + _k * 0.5, "step", 0.14)
ev(W_(4, "fills") - 0.1, "pulley", 0.4); ev(W_(4, "fills") + 0.1, "potfill", 0.45)
ev(W_(5, "afternoon") - 0.3, "clocktick", 0.3); ev(W_(5, "afternoon") - 0.2, "steps", 0.3)
ev(W_(5, "evening") - 0.3, "clocktick", 0.3); ev(W_(5, "evening") - 0.2, "steps", 0.3); ev(W_(5, "evening"), "sunset", 0.3)
ev(W_(6, "pays") - 0.1, "cross", 0.4); ev(W_(6, "measure") - 0.1, "cross", 0.4)
ev(W_(7, "tap") - 0.2, "pop", 0.4); ev(W_(7, "tap") + 0.1, "stream", 0.45); ev(W_(7, "hours") - 0.2, "chime", 0.35)


# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9, t10 = L(9), L(10)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (LE(10) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.6)
    headline(ctx, "So, three questions", 300, t, t9, 64, WHITE, hi={2})
    items = (("How many homes have gained a tap?", "count", W_(10, "how")), ("What are the hours and the health worth?", "worth", W_(10, "what")),
             ("What still needs fixing?", "fix", W_(10, "what", 1)))
    for k, (s, kind, tt) in enumerate(items):
        q = P(t, tt - 0.3, tt + 0.2, eback)
        if q <= 0: continue
        x = 440 + k * 520; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        panel(ctx, x - 230, y - 200, 460, 400, 1.0, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"QUESTION {k + 1}", x, y - 150, A_(AMBER2, 1), align="center", spacing=5)
        if kind == "count":
            home_grid(ctx, x - 120, y - 60, 5, 2, 60, 40, 4 + 4 * (0.5 + 0.5 * math.sin(t * 2)), 1.0, t)
        elif kind == "worth":
            hourglass(ctx, x - 60, y + 10, 120, 0.5 + 0.4 * math.sin(t), 1.0, t, col=AMBER2)
            glass(ctx, x + 80, y + 70, 100, 1.0, 0.8, 0.0, t)
        else:
            tap(ctx, x - 40, y - 30, 70, 1.0, 0.5, t, base=y + 70, stream_to=y + 60)
            wrench(ctx, x + 90, y + 10, 70, 1.0, rot=0.6 + 0.2 * math.sin(t * 3))
        font(ctx, 28, "Black"); lines_in(ctx, s, x, y + 120, 400, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(9) - 0.1, "whoosh", 0.3)
for _w, _n in (("how", 0), ("what", 0), ("what", 1)): ev(W_(10, _w, _n) - 0.3, "pop", 0.45)


# =========================================================== D  how many homes (11-18)
def scene_count(ctx, t):
    T = {i: L(i) for i in range(11, 19)}
    ctx.save(); cam(ctx, t, [(T[11] - 0.6, 1.06, 960, 560), (T[12], 1.0, 960, 540), (W_(14, "twelve"), 1.04, 760, 560),
                             (T[15], 1.0, 960, 540), (T[17], 1.03, 1060, 540), (LE(18) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    ga = P(t, T[12] - 0.3, T[12] + 0.4)
    lit = 17 * P(t, W_(13, "seventeen") - 0.8, W_(13, "seventeen") + 0.2, LIN) + 65 * P(t, W_(14, "twelve") - 0.3, LE(14), LIN)
    home_grid(ctx, 230, 360, 10, 10, 62, 40, lit, ga, t, pop_p=P(t, T[12] - 0.2, T[12] + 1.4, LIN))
    label(ctx, "EACH HOME = 1% OF RURAL HOMES", 509, 905, ga * P(t, T[13] - 0.3, T[13]), 22, MUTED, 3)
    # right column: one card per line
    X = 1340
    a12 = win(t, T[12] + 0.1, T[13] - 0.1)
    if a12 > 0:
        cal44(ctx, X, 560, 200, "AUG", 2019, a12)
        label(ctx, "JAL JEEVAN MISSION BEGINS", X, 780, a12 * P(t, W_(12, "jal") - 0.3, W_(12, "jal")), 30, AMBER2, 3)
        label(ctx, "GOAL: TAP WATER IN EVERY RURAL HOME", X, 830, a12 * P(t, W_(12, "promise") - 0.3, W_(12, "promise")), 24, MUTED, 2)
    a13 = win(t, T[13], T[14] - 0.1)
    if a13 > 0:
        label(ctx, "AT THE START", X, 420, a13, 28, MUTED, 4)
        odo(ctx, "3.23 CRORE", X, 540, 96, WHITE, P(t, W_(13, "three") - 0.2, W_(13, "lakh") + 0.4), a13)
        label(ctx, "RURAL HOMES WITH A TAP", X, 610, a13, 28, WHITE, 3)
        chip(ctx, "ABOUT 17%", X, 720, a13 * P(t, W_(13, "seventeen") - 0.3, W_(13, "seventeen")), col=AMBER, size=40, fill=0.95, tcol=INK)
    a14 = win(t, T[14], T[15] - 0.1)
    if a14 > 0:
        label(ctx, "CONNECTED BY 3 MARCH 2026", X, 420, a14, 28, MUTED, 3)
        odo(ctx, "+12.58 CRORE", X, 540, 96, BLUE, P(t, W_(14, "twelve") - 0.2, W_(14, "lakh") + 0.4), a14)
        label(ctx, "MORE HOMES", X, 610, a14, 28, WHITE, 3)
    a15 = win(t, T[15], T[16] - 0.1)
    if a15 > 0:
        odo(ctx, "15.82 CRORE", X, 470, 84, BLUE, P(t, W_(15, "fifteen") - 0.2, W_(15, "lakh") + 0.4), a15)
        label(ctx, "OUT OF 19.36 CRORE", X, 540, a15 * P(t, W_(15, "nineteen") - 0.3, W_(15, "nineteen")), 34, WHITE, 3)
        odo(ctx, "82%", X, 720, 150, AMBER2, P(t, W_(15, "eighty", 1) - 0.2, W_(15, "eighty", 1) + 0.4), a15)
    a16 = win(t, T[16], T[17] - 0.1)
    if a16 > 0:
        label(ctx, "FEWER THAN", X - 210, 430, a16, 26, MUTED, 3); odo(ctx, "2 IN 10", X - 210, 520, 76, WHITE, P(t, W_(16, "fewer") - 0.2, W_(16, "fewer") + 0.4), a16)
        arrow(ctx, X - 90, 600, X + 90, 600, P(t, W_(16, "eight") - 0.6, W_(16, "eight")), AMBER, lw=8, head=22)
        label(ctx, "ABOUT", X + 210, 430, a16 * P(t, W_(16, "eight") - 0.3, W_(16, "eight")), 26, MUTED, 3)
        odo(ctx, "8 IN 10", X + 210, 520, 76, AMBER2, P(t, W_(16, "eight") - 0.2, W_(16, "eight") + 0.4), a16)
        label(ctx, "RURAL HOMES WITH A TAP", X, 720, a16, 30, WHITE, 3)
    a17 = win(t, T[17], T[18] - 0.1)
    if a17 > 0:
        flip = P(t, W_(17, "december") - 0.6, W_(17, "december"))
        cal44(ctx, X, 560, 200, "DEC", 2028, a17 * flip)
        cal44(ctx, X, 560, 200, "MAR", 2026, a17 * (1 - flip), flip=flip)
        stamp(ctx, "EXTENDED", X, 800, t, W_(17, "extended") - 0.1, 48, col=AMBER)
        label(ctx, "TO REACH THE HOMES STILL LEFT OUT", X, 880, a17 * P(t, W_(17, "reach") - 0.3, W_(17, "reach")), 22, MUTED, 2)
    a18 = P(t, T[18], T[18] + 0.3) * (1 - P(t, LE(18) + 0.2, LE(18) + 0.6))
    if a18 > 0:
        label(ctx, "TOTAL PLANNED SPENDING", X, 420, a18, 28, MUTED, 3)
        odo(ctx, "8.69", X, 560, 130, AMBER2, P(t, W_(18, "eight") - 0.2, W_(18, "nine") + 0.4), a18)
        label(ctx, "LAKH CRORE RUPEES", X, 640, a18 * P(t, W_(18, "crore") - 0.3, W_(18, "crore")), 40, WHITE, 4)
    ctx.restore()
    q_heading(ctx, t, T[11], T[12] + 0.2, 1, "How many homes have gained a tap?")
    src_tag(ctx, SRC_J, P(t, T[12], T[12] + 0.4) * (1 - P(t, T[17] - 0.3, T[17])))
    src_tag(ctx, SRC_C, P(t, T[17], T[17] + 0.4) * (1 - P(t, LE(18), LE(18) + 0.4)))
ev(L(11) - 0.2, "riser", 0.3)
for _k in range(10): ev(L(12) + _k * 0.12, "pop", 0.1)
ev(W_(12, "jal") - 0.2, "flip", 0.4)
ev(W_(13, "three") - 0.2, "tick", 0.3); ev(W_(13, "seventeen") - 0.3, "drip", 0.45)
ev(W_(14, "twelve") - 0.3, "stream", 0.45); ev(W_(14, "twelve") - 0.2, "tick", 0.3)
ev(W_(15, "eighty", 1) - 0.2, "chime", 0.4)
ev(W_(16, "eight") - 0.5, "whoosh", 0.3)
ev(W_(17, "december") - 0.6, "tear", 0.4); ev(W_(17, "extended") - 0.1, "inkstamp", 0.5); SHAKE.append((W_(17, "extended"), 0.3))
ev(W_(18, "eight") - 0.2, "tick", 0.35); ev(W_(18, "rupees") - 0.2, "clink", 0.4)


# =========================================================== E  what the hours and health are worth (19-29)
def scene_worth(ctx, t):
    T = {i: L(i) for i in range(19, 30)}
    ctx.save(); cam(ctx, t, [(T[19] - 0.6, 1.06, 960, 560), (T[20], 1.0, 960, 540), (LE(20), 1.08, 960, 600), (T[21] + 0.4, 1.0, 960, 540),
                             (T[23], 1.0, 960, 540), (LE(24), 1.04, 960, 560), (T[25], 1.0, 960, 540), (T[27], 1.03, 960, 560),
                             (T[28], 1.0, 960, 540), (T[29], 1.06, 960, 580), (LE(29) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 880, grid=0.4)
    # 20: the woman returns, 21: she steps aside for the hourglass
    wa = P(t, T[20] - 0.2, T[20] + 0.4) * (1 - P(t, T[22] - 0.3, T[22]))
    if wa > 0:
        wx = mix(1200, 960, P(t, T[20] - 0.2, LE(20), LIN)); wx = mix(wx, 470, P(t, T[21] - 0.2, T[21] + 0.8))
        woman(ctx, wx, 880, 130, wa, t, walk=1.0 - P(t, LE(20) - 0.3, LE(20)), pots=2, face=-1)
    ha = P(t, T[21] - 0.1, T[21] + 0.4) * (1 - P(t, T[22] - 0.3, T[22]))
    if ha > 0:
        hourglass(ctx, 960, 620, 300, 1 - P(t, T[21], LE(21), LIN) * 0.85, ha, t, col=AMBER2)
        odo(ctx, "5.5 CRORE", 1460, 560, 84, AMBER2, P(t, W_(21, "five") - 0.2, W_(21, "lakh") + 0.4), ha)
        label(ctx, "HOURS SAVED EVERY DAY", 1460, 630, ha * P(t, W_(21, "hours") - 0.3, W_(21, "hours")), 28, WHITE, 3)
        chip(ctx, "MOSTLY FOR WOMEN", 1460, 720, ha * P(t, W_(21, "mostly") - 0.3, W_(21, "mostly")), col=AMBER, size=32, fill=0.95, tcol=INK)
    # 22: seventy lakh people at work, eight hours a day
    a22 = win(t, T[22], T[23] - 0.1)
    if a22 > 0:
        group(ctx)
        figure_row(ctx, 260, 830, 7, 130, 62, t, W_(22, "seventy") - 0.4, 7, BLUE, SLATE, 1.0, female=False, stagger=0.07, lit_t=W_(22, "seventy"))
        label(ctx, "EACH FIGURE = 10 LAKH PEOPLE", 650, 900, P(t, W_(22, "seventy"), W_(22, "seventy") + 0.4), 22, MUTED, 3)
        odo(ctx, "70 LAKH", 650, 440, 96, BLUE, P(t, W_(22, "seventy") - 0.2, W_(22, "lakh") + 0.4))
        label(ctx, "PEOPLE WORKING FULL DAYS", 650, 510, P(t, W_(22, "people") - 0.3, W_(22, "people")), 28, WHITE, 3)
        day_clock(ctx, 1450, 600, 150, 1.0, [(9, 17, BLUE, P(t, W_(22, "eight") - 0.3, W_(22, "eight") + 0.8, LIN))], hour=9 + 8 * P(t, W_(22, "eight") - 0.3, W_(22, "eight") + 0.8, LIN),
                  label="8 HOURS A DAY", sub="EVERY DAY OF THE YEAR")
        ungroup(ctx, a22)
    # 23-24: what the hours could become
    a23 = P(t, T[23] - 0.2, T[23] + 0.3) * (1 - P(t, T[25] - 0.3, T[25]))
    if a23 > 0:
        hourglass(ctx, 960, 640, 220, 0.5 + 0.3 * math.sin(t * 0.8), a23, t, col=AMBER2)
        spots = (("work", "PAID WORK", 470, 580, W_(23, "paid")), ("shop", "A SMALL BUSINESS", 1450, 580, W_(23, "business")),
                 ("rest", "REST", 470, 840, W_(23, "rest")), ("study", "A CHILD'S HOMEWORK", 1450, 840, W_(23, "homework")))
        for kind, lab, x, y, tt in spots:
            q = P(t, tt - 0.3, tt + 0.2, eback)
            if q <= 0: continue
            arrow(ctx, 960 + (-140 if x < 960 else 140), 640, x + (150 if x < 960 else -150), y - 20, clamp(q), A_(AMBER, 0.6), lw=4, head=14, dash=True)
            ctx.save(); ctx.translate(x, y - 40); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -(y - 40))
            life_icon(ctx, kind, x, y - 40, 90, a23, AMBER2)
            ctx.restore()
            label(ctx, lab, x, y + 50, a23 * clamp(q), 28, WHITE, 3)
        oc = P(t, W_(24, "opportunity") - 0.3, W_(24, "opportunity") + 0.1)
        if oc > 0:
            ctx.set_source_rgba(0.03, 0.05, 0.1, 0.5 * oc * a23); ctx.rectangle(-300, 290, W + 600, 190); ctx.fill()
            headline(ctx, "OPPORTUNITY COST", 375, t, W_(24, "opportunity") - 0.2, 80, AMBER2, a=a23)
            label(ctx, "EVERYTHING ELSE THOSE HOURS COULD HAVE DONE", 960, 445, a23 * P(t, W_(24, "everything") - 0.3, W_(24, "everything")), 28, WHITE, 3)
    # 25-27: health
    a25 = P(t, T[25] - 0.2, T[25] + 0.3) * (1 - P(t, T[28] - 0.3, T[28]))
    if a25 > 0:
        chip(ctx, "GAIN 2: HEALTH", 960, 330, a25 * (1 - P(t, T[26] - 0.2, T[26] + 0.2)), col=GOOD, size=40, fill=0.95, tcol=INK)
        clean = P(t, W_(26, "safe") - 0.3, W_(26, "safe") + 0.6)
        gx = mix(960, 520, P(t, T[26] - 0.3, T[26] + 0.5))
        gx = mix(gx, 400, P(t, T[27] - 0.3, T[27] + 0.4))
        glass(ctx, gx, 860, 300, a25, 0.85, (1 - clean) * (1 - P(t, T[27] - 0.3, T[27])), t, tint=mixc(hexc("9C8B4E"), BLUE, clean))
        a26 = win(t, T[26], T[27] - 0.1)
        if a26 > 0:
            label(ctx, "NEARLY", 1300, 440, a26, 30, MUTED, 4)
            odo(ctx, "4 LAKH", 1300, 560, 120, GOOD, P(t, W_(26, "four") - 0.2, W_(26, "lakh") + 0.4), a26)
            label(ctx, "DEATHS FROM DIARRHOEA", 1300, 640, a26 * P(t, W_(26, "deaths") - 0.3, W_(26, "deaths")), 32, WHITE, 3)
            label(ctx, "COULD BE PREVENTED", 1300, 690, a26 * P(t, W_(26, "prevent") - 0.3, W_(26, "prevent")), 32, WHITE, 3)
        a27 = P(t, T[27], T[27] + 0.3) * (1 - P(t, T[28] - 0.3, T[28]))
        if a27 > 0:
            b1 = P(t, W_(27, "deaths") - 0.4, W_(27, "deaths") + 0.4); b2 = P(t, W_(27, "thirty") - 0.5, W_(27, "thirty") + 0.3)
            bar(ctx, 1000, 860, 200, 420 * eo3(b1), SLATE, a27); bar(ctx, 1380, 860, 200, 420 * 0.7 * eo3(b2), GOOD, a27)
            label(ctx, "TODAY", 1000, 900, a27 * b1, 26, WHITE, 3); label(ctx, "WITH SAFE WATER", 1380, 900, a27 * b2, 26, WHITE, 3)
            label(ctx, "DEATHS OF CHILDREN UNDER FIVE", 1190, 370, a27 * P(t, W_(27, "children") - 0.3, W_(27, "children")), 28, MUTED, 3)
            chip(ctx, "COULD BE NEARLY 30% FEWER", 1380, 500, a27 * P(t, W_(27, "thirty") - 0.2, W_(27, "thirty") + 0.1), col=GOOD, size=30, fill=0.95, tcol=INK)
    # 28: sick days
    a28 = win(t, T[28], T[29] - 0.1)
    if a28 > 0:
        well_ = P(t, W_(28, "fewer", 1) - 0.2, W_(28, "fewer", 1) + 0.6)
        for k, d in enumerate(("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")):
            q = P(t, T[28] - 0.3 + k * 0.06, T[28] + k * 0.06, eback)
            if q <= 0: continue
            x = 330 + k * 210; y = 520
            sick = k in (2, 3)
            col = mixc(RED, GOOD, well_) if sick else hexc("2B3E63")
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            ctx.new_path(); ctx.set_source_rgba(*col[:3], a28); rrect(ctx, x - 85, y - 90, 170, 180, 18); ctx.fill()
            label(ctx, d, x, y - 40, a28, 26, WHITE, 3)
            label(ctx, ("SICK" if well_ < 0.5 else "WORK") if sick else "WORK", x, y + 40, a28, 30, INK if sick else MUTED, 2)
            ctx.restore()
        label(ctx, "FEWER SICK DAYS", 960, 720, a28 * P(t, W_(28, "fewer", 1) - 0.3, W_(28, "fewer", 1)), 40, GOOD, 4)
        label(ctx, "MORE DAYS OF WAGES, LESS SPENT ON DOCTORS AND MEDICINES", 960, 790, a28 * P(t, W_(28, "doctors") - 0.4, W_(28, "doctors")), 26, WHITE, 2)
    # 29: the pay rise that never shows up
    a29 = P(t, T[29] - 0.2, T[29] + 0.3)
    if a29 > 0:
        tap(ctx, 520, 560, 130, a29, 1.0 - P(t, W_(29, "pay") - 0.3, W_(29, "pay")) * 0.0, t, base=870, stream_to=860)
        label(ctx, "A PIPE", 600, 930, a29 * (1 - P(t, W_(29, "pay") - 0.3, W_(29, "pay"))), 30, MUTED, 4)
        pp = P(t, W_(29, "pay") - 0.4, W_(29, "pay") + 0.3, eback)
        if pp > 0:
            ctx.save(); ctx.translate(1200, 600); ctx.rotate(-0.04); SC(ctx, clamp(pp, 0, 1.1)); ctx.translate(-1200, -600)
            payslip(ctx, 1200, 600, 560, 440, a29, ghost=P(t, W_(29, "never") - 0.2, W_(29, "never") + 0.5), t=t)
            ctx.restore()
        chip(ctx, "A PAY RISE THAT NEVER SHOWS UP ON A PAYSLIP", 960, 250, a29 * P(t, W_(29, "never") - 0.3, W_(29, "never")), col=AMBER, size=32, fill=0.95, tcol=INK)
    ctx.restore()
    q_heading(ctx, t, T[19], T[20] + 0.2, 2, "What are the hours and the health worth?")
    src_tag(ctx, SRC_W, P(t, T[21], T[21] + 0.4) * (1 - P(t, T[22] - 0.3, T[22])))
    src_tag(ctx, SRC_W, P(t, T[26], T[26] + 0.4) * (1 - P(t, T[27] - 0.3, T[27])))
    src_tag(ctx, SRC_K, P(t, T[27], T[27] + 0.4) * (1 - P(t, T[28] - 0.3, T[28])))
    example_tag(ctx, win(t, T[28], T[29] - 0.1))
ev(L(19) - 0.2, "riser", 0.3); ev(L(20) - 0.1, "steps", 0.35)
ev(W_(21, "five") - 0.3, "pour", 0.35); ev(W_(21, "five") - 0.2, "tick", 0.3); ev(W_(21, "mostly") - 0.3, "pop", 0.4)
for _k in range(7): ev(W_(22, "seventy") - 0.4 + _k * 0.07, "pop", 0.12)
ev(W_(22, "eight") - 0.3, "clocktick", 0.35)
for _w in ("paid", "business", "rest", "homework"): ev(W_(23, _w) - 0.3, "pop", 0.4)
ev(W_(24, "opportunity") - 0.3, "impact", 0.4); SHAKE.append((W_(24, "opportunity"), 0.25))
ev(L(25) - 0.2, "chime", 0.35); ev(W_(26, "safe") - 0.2, "glass", 0.4); ev(W_(26, "four") - 0.2, "tick", 0.3)
ev(W_(27, "deaths") - 0.4, "rise", 0.3); ev(W_(27, "thirty") - 0.4, "rise", 0.35)
for _k in range(7): ev(L(28) - 0.3 + _k * 0.06, "flip", 0.12)
ev(W_(28, "fewer", 1) - 0.2, "chime", 0.3)
ev(L(29) - 0.1, "stream", 0.3); ev(W_(29, "pay") - 0.3, "whoosh", 0.3); ev(W_(29, "never") - 0.2, "inkstamp", 0.4)


# =========================================================== F  what still needs fixing (30-38)
def scene_fix(ctx, t):
    T = {i: L(i) for i in range(30, 39)}
    ctx.save(); cam(ctx, t, [(T[30] - 0.7, 1.06, 960, 560), (T[31], 1.0, 960, 540), (LE(31), 1.05, 960, 580), (T[32], 1.0, 960, 560),
                             (T[35], 1.0, 960, 560), (LE(35), 1.03, 960, 560), (T[36], 1.0, 960, 540), (T[37], 1.02, 960, 540), (T[38], 1.0, 960, 540),
                             (LE(38) + 0.5, 1.03, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.4)
    a31 = win(t, T[30] + 0.6, T[32] - 0.1)
    if a31 > 0:
        group(ctx); ground(ctx, 880, 1.0)
        tap(ctx, 860, 520, 170, 1.0, 1.0, t, base=880, stream_to=780)
        glass(ctx, 980, 880, 150, 1.0, 0.3 + 0.5 * P(t, T[31], LE(31), LIN), 0.0, t)
        chip(ctx, "ONLY USEFUL IF CLEAN WATER COMES OUT", 960, 330, P(t, W_(31, "clean") - 0.4, W_(31, "clean")), col=BLUE, size=34, fill=0.95, tcol=INK)
        ungroup(ctx, a31)
    a32 = P(t, T[32] - 0.2, T[32] + 0.3) * (1 - P(t, T[36] - 0.3, T[36]))
    if a32 > 0:
        headline(ctx, "A government check of villages, 2024", 320, t, T[32], 50, WHITE, hi={5}, a=a32)
        gap = P(t, W_(35, "one") - 0.4, W_(35, "one") + 0.4)
        cards = ((420, 87, "GOT WATER IN THE", "WEEK BEFORE THE VISIT", 32, W_(32, "eighty"), "1 IN 8"),
                 (960, 80, "AT LEAST 55 LITRES", "PER PERSON A DAY", 33, W_(33, "eighty"), "1 IN 5"),
                 (1500, 76, "SAMPLES FREE FROM", "HARMFUL BACTERIA", 34, W_(34, "seventy"), "1 IN 4"))
        for x, v, l1, l2, ln, tt, miss in cards:
            q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 640); SCy(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -640)
            pct_arc(ctx, x, 660, 170, v, P(t, tt - 0.4, tt + 0.6), a32, col=BLUE, gap=gap)
            odo(ctx, f"{v}%", x, 640, 80, WHITE, P(t, tt - 0.2, tt + 0.4), a32)
            label(ctx, l1, x, 730, a32, 24, WHITE, 2); label(ctx, l2, x, 765, a32, 24, WHITE, 2)
            if gap > 0: chip(ctx, f"ABOUT {miss} SHORT", x, 840, a32 * gap, col=RED, size=26, fill=0.95, tcol=INK)
            ctx.restore()
        tg = P(t, W_(33, "fifty") - 0.3, W_(33, "fifty"))
        chip(ctx, "THE AMOUNT THE MISSION AIMS FOR", 960, 862, a32 * tg * (1 - P(t, T[34] - 0.3, T[34])), col=AMBER, size=24, fill=0.9, tcol=INK)
        chip(ctx, "STILL FALLS SHORT: HOW OFTEN, HOW MUCH, HOW CLEAN", 960, 930, a32 * P(t, W_(35, "falls") - 0.3, W_(35, "falls")), col=RED, size=28, fill=0.95, tcol=INK)
    a36 = win(t, T[36], T[37] - 0.1)
    if a36 > 0:
        group(ctx)
        rainin = P(t, W_(36, "rain") - 0.4, W_(36, "rain") + 0.4)
        lvl = 0.35 + 0.45 * rainin
        groundwater(ctx, -100, W + 100, 640, 400, lvl, 1.0, t, rain_in=rainin)
        if rainin > 0: rain(ctx, t, 0.7 * rainin, -100, W + 100, 0, 640)
        ctx.set_source_rgba(*STEEL4[:3], 1.0); ctx.rectangle(946, 560, 22, 440); ctx.fill()
        tap(ctx, 940, 520, 120, 1.0, P(t, T[36], T[36] + 0.5), t, base=640, stream_to=630)
        label(ctx, "PIPES NEED A SOURCE", 960, 300, P(t, W_(36, "pipes") - 0.3, W_(36, "pipes")), 40, WHITE, 4)
        label(ctx, "WATER UNDER THE GROUND", 1420, 900, P(t, W_(36, "ground") - 0.3, W_(36, "ground")), 30, WHITE, 3)
        chip(ctx, "REFILLED BY RAIN", 520, 400, rainin, col=BLUE, size=34, fill=0.95, tcol=INK)
        ungroup(ctx, a36)
    a37 = win(t, T[37], T[38] - 0.1)
    if a37 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        tank(ctx, 960, 700, 260, 300, 0.75, 1.0, t, label=None, col=BLUE)
        fixd = P(t, W_(37, "leaks") - 0.1, W_(37, "leaks") + 0.6)
        if fixd < 1:
            for k in range(3): drop_fall(ctx, 1140, 640 + ((t * 300 + k * 70) % 200), 10, (1 - fixd))
        ctx.set_source_rgba(*STEEL4[:3], 1.0); ctx.rectangle(1090, 620, 260, 26); ctx.fill()
        wrench(ctx, 1150, 600, 90, P(t, W_(37, "repair") - 0.4, W_(37, "repair")), rot=-0.6 + 0.5 * math.sin(t * 6) * (1 - fixd))
        figure_row(ctx, 380, 860, 4, 110, 50, t, W_(37, "committee") - 0.5, 4, AMBER, SLATE, 1.0, female=True, lit_t=W_(37, "committee"))
        figure_row(ctx, 1260, 860, 4, 110, 50, t, W_(37, "committee") - 0.3, 4, AMBER, SLATE, 1.0, female=False, lit_t=W_(37, "committee") + 0.2)
        label(ctx, "SOMEONE HAS TO RUN THE PUMPS AND FIX THE LEAKS", 960, 290, P(t, T[37], T[37] + 0.4), 32, WHITE, 2)
        chip(ctx, "A VILLAGE WATER COMMITTEE", 960, 370, P(t, W_(37, "committee") - 0.3, W_(37, "committee")), col=AMBER, size=32, fill=0.95, tcol=INK)
        ungroup(ctx, a37)
    a38 = P(t, T[38] - 0.2, T[38] + 0.3)
    if a38 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        dry = P(t, W_(38, "dry") - 0.4, W_(38, "dry") + 0.3)
        tap(ctx, 520, 560, 150, 1.0, 1 - dry, t, base=860, stream_to=850, col=hexc("8D8A84"))
        tap(ctx, 1240, 560, 150, 1.0, 1.0, t, base=860, stream_to=850)
        label(ctx, "RUNS DRY AFTER 2 YEARS", 640, 360, P(t, W_(38, "two") - 0.3, W_(38, "two")), 32, RED, 3)
        label(ctx, "RUNS FOR 20 YEARS", 1360, 360, P(t, W_(38, "twenty") - 0.3, W_(38, "twenty")), 32, GOOD, 3)
        label(ctx, "GIVES BACK FAR LESS", 640, 412, P(t, W_(38, "far") - 0.3, W_(38, "far")), 26, MUTED, 3)
        label(ctx, "KEEPS GIVING BACK", 1360, 412, P(t, W_(38, "twenty") - 0.1, W_(38, "twenty") + 0.3), 26, MUTED, 3)
        ungroup(ctx, a38)
    ctx.restore()
    q_heading(ctx, t, T[30], T[31] + 0.2, 3, "What still needs fixing?")
    src_tag(ctx, SRC_F, P(t, T[32], T[32] + 0.4) * (1 - P(t, T[36] - 0.3, T[36])))
    src_tag(ctx, SRC_J, win(t, T[37], T[38] - 0.1))
ev(L(30) - 0.2, "riser", 0.3); ev(L(31) - 0.2, "stream", 0.35)
ev(L(32) - 0.2, "gauge", 0.4); ev(L(33) - 0.2, "gauge", 0.4); ev(L(34) - 0.2, "gauge", 0.4)
ev(W_(35, "one") - 0.3, "cross", 0.4)
ev(L(36) - 0.2, "drip", 0.4); ev(W_(36, "rain") - 0.4, "rainloop", 0.45)
ev(W_(37, "repair") - 0.4, "clank", 0.4); ev(W_(37, "leaks") - 0.2, "drip", 0.3); ev(W_(37, "committee") - 0.3, "chime", 0.35)
ev(W_(38, "dry") - 0.3, "drain", 0.4); ev(W_(38, "twenty") - 0.2, "stream", 0.4)


# =========================================================== G  recap (39-42)
def scene_recap(ctx, t):
    t39, t40 = L(39), L(40)
    ctx.save(); cam(ctx, t, [(t39 - 0.4, 1.04, 960, 560), (t40, 1.0, 960, 540), (LE(42) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    headline(ctx, "Let us put it together", 300, t, t39 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t40 - 0.3, t40))
    cards = (("17% TO 82%", "Rural homes with a tap, 2019 to March 2026", 40),
             ("5.5 CRORE HOURS A DAY", "Could be saved, mostly for women, and nearly 4 lakh deaths prevented", 41),
             ("THE NEXT TEST", "Enough clean water from every tap, every day, for years", 42))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 480 + k * 480; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 210, y - 270, 420, 520, 1.0, r=26, accent=AMBER)
        if k == 0:
            home_grid(ctx, x - 132, y - 170, 5, 3, 66, 42, 12.3, 1.0, t)
        elif k == 1:
            hourglass(ctx, x, y - 70, 150, 0.4 + 0.3 * math.sin(t), 1.0, t, col=AMBER2)
        else:
            tap(ctx, x - 40, y - 130, 70, 1.0, 1.0, t, base=y + 10, stream_to=y)
        font(ctx, 28, "Black"); lines_in(ctx, big, x, y + 90, 360, 34, A_(AMBER2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 150, 360, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(39) - 0.3, "riser", 0.35)
for _l in (40, 41, 42): ev(L(_l) - 0.3, "stack", 0.5)


# =========================================================== H  take-away (43-44)
def scene_take(ctx, t):
    t43, t44 = L(43), L(44)
    ha = P(t, t43 - 0.1, t43 + 0.3) * (1 - P(t, t44 - 0.4, t44))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t43 - 0.5, 1.0, 960, 540), (t44, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0, grid=0.5)
        headline(ctx, "One thing to take with you", 540, t, t43, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t44 - 0.2, t44 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t44 - 0.2, 1.12, 1250, 620), (W_(44, "count") + 0.3, 1.06, 1150, 600), (W_(44, "some") - 0.2, 1.0, 960, 560),
                                 (LE(44) + 1.0, 1.04, 960, 560)], wob=0.3)
        group(ctx)
        village_bg(ctx, t, 1.0, 17.5)
        home_front(ctx, 1560, 830, 115, 1.0, t, tap_a=1.0, flow=1.0)
        woman(ctx, 1265, PATH_Y + 40, 112, 1.0, t, walk=0.0, pots=2, face=1)
        cnt = P(t, W_(44, "count") - 0.3, W_(44, "back") + 0.4, LIN)
        day_clock(ctx, 640, 430, 110, 1.0, [(5, 6.5, GOOD, cnt), (14, 15.5, GOOD, clamp(cnt * 1.5 - 0.3)), (18, 19.5, GOOD, clamp(cnt * 2 - 0.8))], hour=9.0, label="HOURS BACK")
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "COUNT THE HOURS IT GIVES BACK", 960, 210, P(t, W_(44, "count") - 0.3, W_(44, "count")) * (1 - P(t, W_(44, "some") - 0.3, W_(44, "some"))), col=GOOD, size=34, fill=0.95, tcol=INK)
        chip(ctx, "SOME OF THE BIGGEST GAINS NEVER SHOW UP ON ANY BILL", 960, 210, P(t, W_(44, "some") - 0.3, W_(44, "some")), col=AMBER, size=32, fill=0.95, tcol=INK)
ev(L(43) - 0.3, "riser", 0.4); ev(L(44) - 0.1, "stream", 0.35)
ev(W_(44, "count") - 0.2, "clocktick", 0.35); ev(W_(44, "some") - 0.3, "chime", 0.35)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(44) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Ministry of Jal Shakti and Union Cabinet via PIB, WHO estimate cited by the government. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(44) + 0.8, "chime", 0.5)


# =========================================================== edit plan
EXIT_T = LE(44) + 0.7
OUT_T = EXIT_T
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_story, "tapflow", 1.0), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.6, scene_count, "zoom", 0.6),
    (L(19) - 0.6, scene_worth, "ripple", 1.0), (L(30) - 0.7, scene_fix, "tapflow", 1.0),
    (L(39) - 0.4, scene_recap, "zoom", 0.6), (L(43) - 0.5, scene_take, "tapflow", 1.0),
    (EXIT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The walk to the well"), (L(9), "Three questions"), (L(11), "How many homes have a tap"),
            (L(19), "What the hours and health are worth"), (L(30), "What still needs fixing"), (L(39), "Recap"), (L(43), "One thing to take"), (EXIT_T, "")]
HIDE = [(LE(44) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(19)), (L(19), L(30)), (L(30), L(39))]
QLAB = ("HOW MANY", "WHAT IT IS WORTH", "WHAT NEEDS FIXING")
TRACK_END = L(39)
TRACK_HIDE = [(L(11) - 0.6, L(12) + 0.6), (L(19) - 0.6, L(20) + 0.5), (L(30) - 0.7, L(31) + 0.3)]
LEAKS = [L(9) - 0.3, L(24) - 0.3, L(36) - 0.3, L(39) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(39), L(39) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "one"), W_(1, "eight"), W_(2, "twelve"), W_(13, "three"), W_(14, "twelve"), W_(15, "fifteen"), W_(18, "eight"), W_(21, "five"), W_(22, "seventy"), W_(26, "four")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(7, "tap") - 0.5, W_(15, "eighty", 1) - 0.5, W_(24, "opportunity") - 0.5, W_(35, "one") - 0.5],
           progB=[(L(19), L(30))], progC=L(36), intro=L(3),
           beat=[(L(12) + 0.4, L(19) - 0.4), (L(20), L(30) - 0.4), (L(31), L(39) - 0.4), (L(40), L(43) - 0.4)],
           bass0=L(3) + 0.4, take=L(43),
           arp=[(L(4), L(9) - 0.4), (L(36), L(38) - 0.4), (LE(44) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(40) + 0.2], outro=LE(44) + 0.9)
