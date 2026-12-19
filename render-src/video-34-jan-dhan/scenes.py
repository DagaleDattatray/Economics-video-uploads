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
from obj5 import envelope
from obj7 import light_leak, figure, day_ring, paint_blur
from obj18 import SCy
from obj20 import coin_stack
from obj19 import note_bundle
from obj34 import *

SRC_REC = "Source: PIB backgrounder, 12 years of PMJDY, 27 Aug 2026"
SRC_PIB = "Source: PIB, 27 Aug 2026 (data as on 19 Aug 2026)"
SRC_DEP = "Source: PIB, 27 Aug 2026, and PIB backgrounder (March 2015)"
SRC_F14 = "Source: World Bank, Global Findex 2014"
SRC_F17 = "Source: World Bank, Global Findex 2017"
SRC_F25 = "Source: PIB factsheet, 12 Aug 2026, citing World Bank Global Findex 2025"
SRC_F25B = "Source: World Bank, Global Findex 2025"
SRC_DBT = "Source: PIB, 28 Aug 2025"
SRC_LS = "Source: Lok Sabha, Unstarred Question 2304, 3 Aug 2026"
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
NAME = "SUNITA DEVI"      # made-up example family for the metaphor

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
    sp.add_color_stop_rgba(0, 0.6, 0.85, 1, 0.08 * a); sp.add_color_stop_rgba(1, 0.6, 0.85, 1, 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, 860, a, hexc("1A2C4A"))

def wall_bg(ctx, a=1.0, col=hexc("C9B08A"), gy=900, dim_=0.0):
    """close-up of a lime-plastered village wall with a mud floor"""
    if a <= 0: return
    c = mixc(col, INK, 0.25 + 0.45 * dim_)
    ctx.set_source_rgba(*c[:3], a); ctx.rectangle(-400, -400, W + 800, gy + 400); ctx.fill()
    rnd = random.Random(9)
    for k in range(140):
        x = rnd.random() * (W + 400) - 200; y = rnd.random() * gy - 100; r = 6 + rnd.random() * 40
        ctx.set_source_rgba(0, 0, 0, 0.035 * a * rnd.random()); ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    g = cairo.RadialGradient(W / 2, 420, 60, W / 2, 500, 1100)
    g.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.1 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0.45 * a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, gy + 400); ctx.fill()
    ctx.set_source_rgba(*mixc(c, hexc("7A3B2E"), 0.6)[:3], a); ctx.rectangle(-400, gy - 120, W + 800, 120); ctx.fill()
    g = cairo.LinearGradient(0, gy, 0, H)
    g.add_color_stop_rgba(0, *hexc("4A3C2E")[:3], a); g.add_color_stop_rgba(1, *hexc("1E1914")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, gy, W + 800, H - gy + 400); ctx.fill()

def big_door(ctx, cx, base, dw, dh, t, a=1.0, door=1.0, open_=0.0, name=NAME, dust=0.0, plate_a=1.0, lamp=0.6, lit=0.0, inside=None):
    """a front door seen up close, with its step and frame"""
    if a <= 0: return
    x, y = cx - dw / 2, base - dh
    ctx.set_source_rgba(*mixc(WOOD2, INK, 0.3)[:3], a); ctx.rectangle(x - 30, y - 34, dw + 60, dh + 34); ctx.fill()
    ctx.set_source_rgba(*WOOD3[:3], 0.6 * a); ctx.rectangle(x - 30, y - 34, dw + 60, 10); ctx.fill()
    doorway(ctx, x, y, dw, dh, a, door, open_, name, dust, t, lamp, plate_a, inside=inside, lit=lit)
    ctx.set_source_rgba(*hexc("6C5A47")[:3], a); ctx.rectangle(x - 50, base, dw + 100, 26); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.1 * a); ctx.rectangle(x - 50, base, dw + 100, 3); ctx.fill()

def bez(p0, p1, p2, u):
    return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])

def coin_fall(ctx, x0, y0, t, t0, gy, seed=0, a=1.0, r=16):
    """a coin slips out at (x0, y0) at time t0, falls, bounces once and fades"""
    u = t - t0
    if u < 0 or u > 2.2: return
    rnd = random.Random(seed); vx = (rnd.random() - 0.5) * 220; vy = -120 - rnd.random() * 120
    g = 1800
    y = y0 + vy * u + 0.5 * g * u * u; x = x0 + vx * u
    if y > gy:
        # time of the first hit
        tb = (-vy + math.sqrt(vy * vy + 2 * g * (gy - y0))) / g; ub = u - tb
        y = gy - max(0, 260 * ub - 0.5 * g * ub * ub); x = x0 + vx * tb + vx * 0.4 * ub
        y = min(gy, y)
    coin(ctx, x, y, r, a * (1 - clamp((u - 1.5) / 0.7)), rot=u * 9 + seed)

def hands_chain(ctx, t, xs, base, s, t0, dur, a=1.0, ncoin=8, gy=None, lose=2, col=hexc("B9C3D6")):
    """help money carried hand to hand from xs[0] to xs[-1]; at each hand-over some coins slip and fall"""
    if a <= 0: return
    gy = base if gy is None else gy
    n = len(xs) - 1
    for k, x in enumerate(xs[1:-1], 1):
        villager(ctx, x, base, s, col, a, face=-1)
    u = clamp((t - t0) / dur) * n
    seg = min(n - 1, int(u)); f = u - seg
    left = max(1, ncoin - lose * seg)
    if t >= t0 and u < n:
        x0, x1 = xs[seg], xs[seg + 1]
        px, py = bez((x0, base - 1.3 * s), ((x0 + x1) / 2, base - 2.4 * s), (x1, base - 1.3 * s), eio(f))
        for j in range(left):
            coin(ctx, px + (j % 3 - 1) * s * 0.26, py - (j // 3) * s * 0.2, s * 0.17, a)
    for k in range(1, min(n, seg + 1) + (1 if u >= n else 0)):
        if k >= n: break
        for j in range(lose):
            coin_fall(ctx, xs[k], base - 1.3 * s, t, t0 + k * dur / n + j * 0.08, gy, seed=k * 7 + j, a=a, r=s * 0.17)

# =========================================================== A  hook (0-3)
FR_X = [200, 560, 920, 1280, 1640]
BACK = [(-120 + k * 205, k % 5) for k in range(11)]
FAR = [(-300 + k * 130, k % 5) for k in range(20)]
def hook_doors(t):
    a0, a1 = W_(0, "week"), LE(0) - 0.2
    return [mix(a0, a1, k / 4) + 0.1 * math.sin(k * 3) for k in range(5)]

def scene_hook(ctx, t):
    t0, t1, t2, t3 = L(0), L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 600), (t1, 1.0, 960, 560), (t2, 1.0, 960, 560), (LE(2), 0.9, 960, 560), (LE(3) + 0.6, 0.9, 960, 560)], wob=0.4)
    village_bg(ctx, 1.0, t, gy=780)
    lit = P(t, t2 - 0.2, t2 + 1.0)
    fa = P(t, t2, t2 + 1.2)
    if fa > 0:
        for k, (x, w) in enumerate(FAR):
            tk = t2 + 0.2 + (k * 0.37) % 1.0
            village_house(ctx, x, 700, 34, fa * 0.55, door=P(t, tk, tk + 0.25), wall=w, roof=k, t=t, lamp=0.3, win=False, plate_a=0, lit=lit)
    a0, a1 = W_(0, "week"), LE(0)
    for k, (x, w) in enumerate(BACK):
        tk = mix(a0, a1, ((k * 0.61) % 1.0))
        village_house(ctx, x, 760, 64, 0.78, door=P(t, tk, tk + 0.3), wall=w, roof=k, t=t, lamp=0.4, win=False, plate_a=0.6, lit=lit)
    ctx.set_source_rgba(0.03, 0.05, 0.1, 0.25); ctx.rectangle(-400, 560, W + 800, 230); ctx.fill()
    for k, x in enumerate(FR_X):
        tk = hook_doors(t)[k]
        gd = math.exp(-max(0, t - tk - 0.3) * 3) * (t > tk + 0.25)
        village_house(ctx, x, 900, 138, 1.0, door=P(t, tk, tk + 0.35, eback), wall=k, roof=k, t=t, lamp=0.5, glow_door=max(gd, 0.5 * lit), lit=lit)
    ctx.restore()
    # counter, in screen space
    ca = P(t, W_(0, "about") - 0.4, W_(0, "about")) * (1 - P(t, t2 - 0.3, t2))
    if ca > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.55 * ca); rrect(ctx, 560, 180, 800, 350, 30); ctx.fill()
        chip(ctx, "AUGUST 2014", 960, 230, ca, size=26, fill=0.2)
        odo(ctx, "1,80,96,130", 960, 360, 116, WHITE, P(t, W_(0, "about"), W_(0, "accounts") + 0.3, LIN), ca)
        label(ctx, "NEW BANK ACCOUNTS", 960, 410, ca, 28, AMBER2, 4)
        n = P(t, W_(0, "week") - 0.2, LE(0), LIN) * 7
        for d in range(7):
            q = clamp(n - d); x = 960 - 3.5 * 62 + d * 62 + 4
            ctx.set_source_rgba(*mixc(SLATE, AMBER, q)[:3], ca * (0.5 + 0.5 * q)); rrect(ctx, x, 446, 52, 40, 8); ctx.fill()
            font(ctx, 22, "Black"); text(ctx, f"{d + 1}", x + 26, 474, A_(INK if q > 0.5 else MUTED, ca), align="center")
        label(ctx, "ONE WEEK", 960, 512, ca * P(t, W_(0, "week") - 0.2, W_(0, "week") + 0.3), 18, MUTED, 4)
    sa = 1 - P(t, t2 - 0.3, t2)
    if sa > 0 and t > t1 - 0.1:
        group(ctx); stamp(ctx, "WORLD RECORD", 1560, 470, t, t1 - 0.05, 46, AMBER2, -0.1); ungroup(ctx, sa)
    src_tag(ctx, SRC_REC, P(t, W_(0, "about") - 0.3, W_(0, "about")) * (1 - P(t, t2 - 0.3, t2)))
    na = P(t, t2 - 0.1, t2 + 0.4) * (1 - P(t, t3 - 0.4, t3))
    if na > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.55 * na); rrect(ctx, 560, 180, 800, 330, 30); ctx.fill()
        chip(ctx, "12 YEARS LATER", 960, 230, P(t, W_(2, "twelve") - 0.2, W_(2, "twelve") + 0.2) * na, size=26, fill=0.2)
        odo(ctx, "59 CRORE", 960, 380, 130, AMBER2, P(t, W_(2, "twelve") - 0.1, W_(2, "fifty") + 0.6, LIN), na)
        label(ctx, "JAN DHAN ACCOUNTS", 960, 432, P(t, W_(2, "accounts") - 0.3, W_(2, "accounts")) * na, 28, WHITE, 4)
        font(ctx, 22, "Medium"); text(ctx, "59.09 crore, as on 19 Aug 2026", 960, 476, A_(MUTED, P(t, W_(2, "accounts"), W_(2, "accounts") + 0.4) * na), align="center")
        src_tag(ctx, SRC_PIB, na)
    qa = P(t, W_(3, "what", 0) - 0.5, W_(3, "what", 0) - 0.2) * (1 - P(t, LE(3) + 0.3, LE(3) + 0.6))
    if qa > 0:
        bubble(ctx, 300, 170, 1320, 110, qa)
        qchips(ctx, t, [("WHAT IS JAN DHAN?", W_(3, "what", 0)), ("WHY IT MATTERED", W_(3, "why")), ("WHAT IS MISSING?", W_(3, "missing"))], 225, qa)
for _k, _tk in enumerate(hook_doors(0)): ev(_tk, "doorfit", 0.35 + 0.05 * (_k % 2))
ev(W_(0, "about") - 0.4, "pop", 0.35); ev(L(1) - 0.05, "stamp", 0.6); SHAKE.append((L(1) + 0.15, 0.4))
ev(L(2) - 0.1, "whooshup", 0.35); ev(W_(2, "fifty") - 0.3, "pop", 0.4); ev(L(2) + 0.3, "lightson", 0.35)
for _w in ("what", "why", "missing"): ev(W_(3, _w) - 0.1, "pop", 0.4)

# =========================================================== B  the house with no door (4-9)
HX, HB, HS = 700, 880, 280
GVX = 1720
def scene_house(ctx, t):
    t4, t5, t6, t7, t8, t9 = (L(i) for i in range(4, 10))
    dx, dyc, dw, dh = door_pos(HX, HB, HS)
    ctx.save(); cam(ctx, t, [(t4 - 0.6, 1.25, 700, 640), (W_(4, "front"), 1.12, 690, 640), (t5, 1.0, 900, 600), (t6 - 0.2, 1.0, 900, 600),
                             (W_(6, "hands"), 0.9, 1180, 560), (t7 - 0.2, 0.9, 1180, 560), (t7 + 0.6, 1.3, 680, 640), (t8 - 0.2, 1.25, 700, 640),
                             (t8 + 0.4, 0.92, 1160, 560), (t9 - 0.1, 0.95, 1100, 560), (t9 + 0.6, 1.05, 820, 560), (LE(9) + 0.5, 1.07, 800, 560)], wob=0.4)
    village_bg(ctx, 1.0, t, gy=880)
    # the government office far right
    ga = P(t, t5 - 0.2, t5 + 0.4)
    if ga > 0:
        ga *= 1 - P(t, t9 - 0.2, t9 + 0.4)
        govt(ctx, GVX, HB, 1.1, ga, col=hexc("C8D4E8"))
        label(ctx, "GOVERNMENT", GVX, HB + 50, ga, 26, hexc("C8D4E8"), 3)
    rise = P(t, t4 - 0.5, t4 + 0.4, eback)
    door = P(t, W_(7, "door") - 0.2, W_(7, "door") + 0.5, eback)
    village_house(ctx, HX, HB + (1 - clamp(rise, 0, 1)) * 60, HS, clamp(rise * 2), door=clamp(door), name=NAME, wall=0, roof=0, t=t, lamp=0.6,
                  glow_door=0.6 * P(t, t8 + 0.8, t8 + 1.2) * (1 - P(t, LE(9), LE(9) + 1)), plate_a=P(t, W_(7, "name") - 0.2, W_(7, "name") + 0.2))
    callout(ctx, t, W_(4, "front") - 0.2, dx + dw / 2, dyc, 330, 420, "NO FRONT DOOR", CORAL, 30, t1=t5 + 0.2)
    # line 5: money and letters cannot be delivered
    e5 = W_(5, "Money"); l5 = W_(5, "Letters")
    for k, (ts, kind) in enumerate(((e5 - 0.2, "money"), (l5 - 0.2, "letter"))):
        u = (t - ts) / 2.2
        if 0 <= u < 1:
            p0 = (GVX - 60, HB - 300); p1 = (1250, HB - 560); p2 = (dx + dw * 0.5, dyc - 10)
            if u < 0.55:
                px, py = bez(p0, p1, p2, eio(u / 0.55)); rot = 0.2 * math.sin(u * 20)
            else:
                v = (u - 0.55) / 0.45; px = p2[0] + 260 * v + 30 * math.sin(v * 12); py = p2[1] - 120 * math.sin(math.pi * min(1, v * 1.6)) + 300 * v * v; rot = 2.2 * v
            aa = 1 - clamp((u - 0.85) / 0.15)
            if kind == "money": money_env(ctx, px, py, 120, aa, rot, 0.6, t=t)
            else: envelope(ctx, px, py, 120, aa, rot, seal=hexc("5B8DEF"))
            if 0.5 < u < 0.85:
                font(ctx, 70, "Black"); text(ctx, "?", p2[0] + 40, p2[1] - 90, A_(CORAL, math.sin(math.pi * (u - 0.5) / 0.35)), align="center")
    chip(ctx, "NOWHERE SAFE TO DELIVER", HX, 300, P(t, W_(5, "cannot", 0) - 0.2, W_(5, "cannot", 0) + 0.2) * (1 - P(t, t6 - 0.3, t6)), col=CORAL, size=30, fill=0.85, tcol=INK)
    # line 6: help passes through many hands, and some is lost
    ca = P(t, t6 - 0.3, t6 + 0.3) * (1 - P(t, t7 + 0.2, t7 + 0.7))
    if ca > 0:
        hands_chain(ctx, t, [GVX - 80, 1470, 1230, 990, dx + dw + 40], HB, 84, W_(6, "pass") - 0.3, LE(6) - W_(6, "pass") + 0.1, ca, ncoin=9, lose=2)
        label(ctx, "MANY HANDS", 1230, HB - 250, ca * P(t, W_(6, "hands") - 0.2, W_(6, "hands") + 0.2), 30, WHITE, 3)
        chip(ctx, "SOME GETS LOST ON THE WAY", 1220, 300, ca * P(t, W_(6, "lost") - 0.3, W_(6, "lost")), col=CORAL, size=30, fill=0.85, tcol=INK)
    # line 7: a door with the family's name
    if door > 0.6:
        callout(ctx, t, W_(7, "family") - 0.1, dx + dw / 2, dyc - dh * 0.23, 560, 380, "THE FAMILY'S NAME", AMBER, 28, t1=W_(8, "straight") + 0.2)
    # line 8: money straight to the people inside
    u = (t - (W_(8, "delivered") - 0.4)) / 1.3
    if 0 <= u < 1.2:
        p0 = (GVX - 60, HB - 300); p2 = (dx + dw / 2, dyc); p1 = ((p0[0] + p2[0]) / 2, p0[1] - 60)
        px, py = bez(p0, p1, p2, eio(clamp(u)))
        sz = mix(120, 40, clamp((u - 0.8) / 0.2))
        ctx.set_source_rgba(*AMBER2[:3], 0.5 * (1 - clamp(u))); ctx.set_line_width(5); ctx.new_path()
        for j in range(21):
            qx, qy = bez(p0, p1, p2, eio(clamp(u)) * j / 20)
            if j == 0: ctx.move_to(qx, qy)
            else: ctx.line_to(qx, qy)
        ctx.stroke()
        money_env(ctx, px, py, sz, 1 - clamp((u - 1.0) / 0.2), 0, 1.0, t=t)
    chip(ctx, "STRAIGHT TO THE PEOPLE INSIDE", 1240, 300, P(t, W_(8, "straight") - 0.2, W_(8, "straight") + 0.2) * (1 - P(t, t9 - 0.3, t9)), size=30, fill=0.85, tcol=INK)
    ctx.restore()
    # line 9: a bank account is that front door
    ba = P(t, t9 - 0.1, t9 + 0.4)
    if ba > 0:
        headline(ctx, "A bank account", 290, t, t9, 76, AMBER2, a=ba)
        label(ctx, "= THE FRONT DOOR TO THE MONEY SYSTEM", 960, 360, P(t, W_(9, "front") - 0.3, W_(9, "front")) * ba, 34, WHITE, 3)
    example_tag(ctx, P(t, t4, t4 + 0.4) * (1 - P(t, LE(9), LE(9) + 0.4)))
ev(L(4) - 0.4, "thud", 0.35); ev(W_(4, "front") - 0.2, "pop", 0.35)
ev(W_(5, "Money") - 0.2, "envelope", 0.4); ev(W_(5, "Money") + 1.0, "error", 0.3); ev(W_(5, "Letters") - 0.2, "letter", 0.4); ev(W_(5, "Letters") + 1.2, "wind", 0.3)
ev(W_(6, "pass") - 0.3, "coins", 0.3)
for _k in range(1, 4):
    ev(W_(6, "pass") - 0.3 + _k * (LE(6) - W_(6, "pass") + 0.1) / 4 + 0.3, "coindrop", 0.4)
ev(W_(7, "door") - 0.2, "hinge", 0.45); ev(W_(7, "door") + 0.35, "doorfit", 0.55); ev(W_(7, "name") - 0.1, "knock", 0.3)
ev(W_(8, "delivered") - 0.4, "whooshup", 0.3); ev(W_(8, "delivered") + 0.85, "slot", 0.55); ev(L(9) - 0.1, "riser", 0.3)

# =========================================================== C  three questions (10-11)
def scene_q(ctx, t):
    t10 = L(10)
    ctx.save(); cam(ctx, t, [(t10 - 0.3, 1.04, 960, 540), (LE(11) + 0.5, 1.0, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Three questions", 280, t, t10 - 0.3, 60, WHITE, hi={0})
    items = (("WHY SO MANY HAD NO ACCOUNT", W_(11, "why")), ("WHAT JAN DHAN CHANGED", W_(11, "what", 0)), ("WHAT IS STILL MISSING", W_(11, "missing")))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        village_house(ctx, x, y + 90, 105, 1.0, door=(0, 1, 1)[k], name="", wall=k, roof=k, t=t, dust=(0, 0, 1.0)[k], lamp=0.5, glow_door=(0, 0.5, 0)[k], plate_a=1)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("why", "what", "missing"): ev(W_(11, _w) - 0.3, "pop", 0.45)

# =========================================================== D  why so many had no account (12-18)
def gender_bars(ctx, t, x, base, men, wom, a, yr, ann=None, sc=6.0):
    if a <= 0: return
    for k, (v, lab, col) in enumerate(((men, "MEN", hexc("9FC2FF")), (wom, "WOMEN", WOMC))):
        bx = x + k * 230
        h = v * sc
        ctx.set_source_rgba(*SLATE[:3], 0.35 * a); rrect(ctx, bx - 70, base - 100 * sc, 140, 100 * sc, 14); ctx.fill()
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, bx - 70, base - h, 140, h, 14); ctx.fill()
        door_icon(ctx, bx, base - h - 60, 70, WOOD, a, plate=PLATE)
        label(ctx, lab, bx, base + 46, a, 28, col, 3)
    y0, y1 = base - men * sc, base - wom * sc
    bx = x + 400
    ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(5)
    ctx.new_path(); ctx.move_to(bx - 20, y0); ctx.line_to(bx, y0); ctx.line_to(bx, y1); ctx.line_to(bx - 20, y1); ctx.stroke()
    for yy in (y0, y1):
        ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.set_line_width(2); ctx.set_dash([8, 8]); ctx.new_path(); ctx.move_to(x - 70, yy); ctx.line_to(bx - 24, yy); ctx.stroke(); ctx.set_dash([])
    if ann:
        font(ctx, 44, "Black"); rtext(ctx, ann, bx + 26, (y0 + y1) / 2 + 16, A_(CORAL, a))
        font(ctx, 22, "Bold"); text(ctx, "GAP", bx + 28, (y0 + y1) / 2 + 48, A_(MUTED, a), spacing=3)
    chip(ctx, yr, x - 190, base - 100 * sc + 20, a, size=28, fill=0.2)

def scene_q1(ctx, t):
    t12, t13, t14, t15, t16, t17, t18 = (L(i) for i in range(12, 19))
    ctx.save(); cam(ctx, t, [(t12 - 0.6, 1.0, 960, 540), (t13, 1.0, 960, 540), (t14, 1.04, 900, 560), (t15, 1.0, 960, 540),
                             (t16 - 0.1, 1.0, 960, 540), (t17, 1.06, 820, 560), (t18 - 0.2, 1.0, 960, 540), (LE(18), 1.03, 960, 540)], wob=0.35)
    room(ctx)
    q_heading(ctx, t, t12, t13 + 0.1, 1, "Why so many had no account")
    # A: 100 adults, 53 with an account
    aa = P(t, t13 - 0.2, t13 + 0.3) * (1 - P(t, t15 - 0.4, t15))
    if aa > 0:
        group(ctx)
        pg = P(t, t13 - 0.2, t13 + 1.0, LIN); lt = P(t, W_(13, "fifty") - 0.2, W_(13, "fifty") + 0.8, LIN)
        people_grid(ctx, 260, 330, 46, 53, pg, SLATE, AMBER, 1.0, lit=lt, gap=10)
        chip(ctx, "2014", 1360, 330, 1.0, size=28, fill=0.2)
        odo(ctx, "53%", 1360, 520, 150, AMBER2, P(t, W_(13, "fifty") - 0.3, W_(13, "fifty") + 0.8))
        label(ctx, "OF ADULTS HAD AN ACCOUNT", 1360, 590, P(t, W_(13, "adults") - 0.3, W_(13, "adults")), 30, WHITE, 3)
        font(ctx, 22, "Medium"); text(ctx, "at a bank or a similar place", 1360, 630, A_(MUTED, P(t, W_(13, "bank", 1) - 0.3, W_(13, "bank", 1))), align="center")
        # line 14: the other 47 have no front door
        ha = P(t, W_(14, "half") - 0.3, W_(14, "half") + 0.3)
        if ha > 0:
            for k in range(53, 100):
                r, c = divmod(k, 10); q = clamp(ha * 2.2 - (k - 53) / 47 * 1.2)
                if q <= 0: continue
                cx_, cy_ = 260 + c * 56 + 23, 330 + r * 56 + 23
                ctx.set_source_rgba(*mixc(WOOD2, INK, 0.2)[:3], q); ctx.rectangle(cx_ - 13, cy_ - 20, 26, 40); ctx.fill()
                ctx.set_source_rgba(*GAPC[:3], q); ctx.rectangle(cx_ - 9, cy_ - 16, 18, 36); ctx.fill()
            ctx.set_source_rgba(*CORAL[:3], ha); ctx.set_line_width(4)
            ctx.new_path(); ctx.move_to(838, 330 + 5 * 56 + 4); ctx.line_to(852, 330 + 5 * 56 + 4); ctx.line_to(852, 330 + 10 * 56 - 6); ctx.line_to(838, 330 + 10 * 56 - 6); ctx.stroke()
            chip(ctx, "ALMOST HALF: NO FRONT DOOR", 1360, 760, ha, col=CORAL, size=32, fill=0.88, tcol=INK)
        src_tag(ctx, SRC_F14, 1.0)
        ungroup(ctx, aa)
    # B: the gap between men and women
    ba = P(t, t15 - 0.3, t15 + 0.3) * (1 - P(t, t16 - 0.4, t16))
    if ba > 0:
        group(ctx)
        headline(ctx, "Women were further behind", 300, t, t15 - 0.1, 56, WHITE, hi={0})
        gp = P(t, t15, t15 + 1.0)
        gender_bars(ctx, t, 760, 860, 63 * gp, 43 * gp, 1.0, "2014", ann="20 POINTS" if P(t, W_(15, "twenty", 0) - 0.3, W_(15, "twenty", 0)) > 0.5 else None, sc=5.0)
        src_tag(ctx, SRC_F14, 1.0)
        ungroup(ctx, ba)
    # C: the road to a branch, papers, a minimum balance
    ca = P(t, t16 - 0.3, t16 + 0.3) * (1 - P(t, t18 - 0.4, t18))
    if ca > 0:
        group(ctx)
        ctx.set_source_rgba(*hexc("5A4A38")[:3], 1); ctx.new_path(); ctx.move_to(200, 850)
        ctx.curve_to(600, 800, 1100, 900, 1720, 830); ctx.line_to(1720, 870); ctx.curve_to(1100, 940, 600, 840, 200, 890); ctx.close_path(); ctx.fill()
        village_house(ctx, 215, 880, 140, 1.0, door=0, wall=0, t=t)
        branch(ctx, 1630, 860, 130, 1.0, lit=0.3)
        rp = P(t, W_(16, "long") - 0.3, W_(16, "trip") + 0.4, eio)
        arrow(ctx, 400, 600, 1520, 600, rp, MUTED, 4, 16, curve=-0.12, dash=True)
        chip(ctx, "A LONG TRIP", 990, 470, P(t, W_(16, "trip") - 0.3, W_(16, "trip")), col=WHITE, size=30, fill=0.85, tcol=INK)
        pa = P(t, W_(16, "papers") - 0.3, W_(16, "papers") + 0.4, eback)
        if pa > 0:
            ctx.save(); ctx.translate(760, 850); SC(ctx, clamp(pa, 0.01, 1.1)); ctx.translate(-760, -850)
            papers(ctx, 760, 850, 170, 13, 1.0); ctx.restore()
            label(ctx, "MANY PAPERS", 760, 610, pa, 30, WHITE, 3)
        ma = P(t, W_(16, "minimum") - 0.3, W_(16, "minimum") + 0.4, eback)
        if ma > 0:
            ctx.save(); ctx.translate(1260, 870); SC(ctx, clamp(ma, 0.01, 1.1)); ctx.translate(-1260, -870)
            for k in range(5): coin_stack(ctx, 1160 + k * 50, 880, 5 + 3 * k, 24, 1.0)
            ctx.set_source_rgba(*CORAL[:3], 1); rrect(ctx, 1110, 690, 300, 18, 9); ctx.fill()
            ctx.set_source_rgba(*CORAL[:3], 1); ctx.rectangle(1112, 690, 8, 190); ctx.rectangle(1400, 690, 8, 190); ctx.fill()
            ctx.restore()
            label(ctx, "A MINIMUM BALANCE", 1260, 660, ma, 30, CORAL, 3)
        # the worker
        wk = P(t, t17 - 0.2, LE(17) - 1.2, LIN); back = P(t, W_(17, "never") - 0.4, W_(17, "never") + 0.6)
        if t > t17 - 0.4:
            wx = mix(380, 620, wk) - 220 * back
            villager(ctx, wx, 880, 80, WHITE, P(t, t17 - 0.4, t17), walk=1.0 if (wk < 1 or 0 < back < 1) else 0, ph=t * 7, face=-1 if back > 0 else 1)
            dr = P(t, W_(17, "day's") - 0.6, W_(17, "earnings") + 0.4, LIN)
            day_ring(ctx, 520, 400, 90, dr, AMBER, P(t, t17, t17 + 0.4) * (1 - back), lw=26)
            for k in range(6):
                q = P(t, W_(17, "cost") + k * 0.12, W_(17, "cost") + 0.4 + k * 0.12)
                coin(ctx, 680 + (k % 3) * 46, 390 - (k // 3) * 46 - 120 * q, 21, P(t, t17, t17 + 0.4) * (1 - q) * (1 - back))
            label(ctx, "A FULL DAY'S EARNINGS", 600, 550, P(t, W_(17, "full") - 0.3, W_(17, "full")) * (1 - back), 28, AMBER2, 3)
            chip(ctx, "SO MANY NEVER WENT", 960, 300, back, col=CORAL, size=32, fill=0.88, tcol=INK)
            example_tag(ctx, P(t, t17, t17 + 0.4))
        ungroup(ctx, ca)
    # D: what people did instead
    da = P(t, t18 - 0.3, t18 + 0.3)
    if da > 0:
        group(ctx)
        label(ctx, "WITHOUT AN ACCOUNT", 960, 300, P(t, t18 - 0.1, t18 + 0.3), 34, WHITE, 4)
        items = (("CASH AT HOME", W_(18, "cash")), ("MONEYLENDERS, HIGH INTEREST", W_(18, "moneylenders")), ("HELP THROUGH MIDDLEMEN", W_(18, "middlemen")))
        for k, (lab, ts) in enumerate(items):
            q = P(t, ts - 0.3, ts + 0.3, eback)
            if q <= 0: continue
            x = 400 + k * 560; y = 640
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 240, y - 260, 480, 440, 1.0, r=26, accent=CORAL)
            if k == 0:
                tin_box(ctx, x, y + 50, 260, 1.0, open_=P(t, ts, ts + 0.6), coins_n=5)
            elif k == 1:
                lender(ctx, x - 40, y + 60, 110, 1.0, t)
                font(ctx, 64, "Black"); text(ctx, "%", x + 130, y - 70, A_(CORAL, 1), align="center")
                arrow(ctx, x + 130, y - 30, x + 130, y - 150, P(t, ts + 0.2, ts + 0.7), CORAL, 6, 16)
            else:
                govt(ctx, x + 150, y + 60, 0.45, 1.0, col=hexc("C8D4E8"))
                village_house(ctx, x - 170, y + 60, 52, 1.0, door=0, t=t, win=False)
                hands_chain(ctx, t, [x + 110, x + 30, x - 50, x - 120], y + 60, 54, ts, 1.8, 1.0, ncoin=7, lose=2, gy=y + 60)
            font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 130, 420, 32, A_(WHITE, 1))
            ctx.restore()
        ungroup(ctx, da)
    ctx.restore()
ev(L(13) - 0.2, "pop", 0.35); ev(W_(13, "fifty") - 0.3, "tick", 0.3); ev(W_(14, "half") - 0.3, "slide", 0.35); ev(W_(14, "half") + 0.2, "error", 0.3)
ev(L(15) - 0.2, "pop", 0.35); ev(W_(15, "twenty", 0) - 0.3, "hit", 0.4)
ev(W_(16, "long") - 0.3, "walk", 0.35); ev(W_(16, "papers") - 0.3, "paper", 0.5); ev(W_(16, "minimum") - 0.3, "coins", 0.4)
ev(L(17) - 0.2, "walk", 0.35); ev(W_(17, "cost") - 0.1, "coindrop", 0.35); ev(W_(17, "never") - 0.3, "error", 0.35)
ev(W_(18, "cash") - 0.3, "tin", 0.45); ev(W_(18, "moneylenders") - 0.3, "pop", 0.4); ev(W_(18, "middlemen") - 0.3, "pop", 0.4); ev(W_(18, "middlemen") + 0.4, "coindrop", 0.3)

# =========================================================== E1  what Jan Dhan changed: the scheme (19-24)
DOOR_CX, DOOR_B, DOOR_W, DOOR_H = 960, 880, 300, 520
def scene_q2a(ctx, t):
    t19, t20, t21, t22, t23, t24 = (L(i) for i in range(19, 25))
    ctx.save(); cam(ctx, t, [(t19 - 0.6, 1.0, 960, 540), (t20, 1.0, 960, 540), (t21, 1.0, 960, 560), (t22 - 0.4, 1.02, 960, 560),
                             (t22, 1.0, 960, 540), (t23, 1.0, 960, 540), (LE(23), 1.0, 960, 540), (t24, 1.0, 960, 540), (LE(24) + 0.4, 1.06, 900, 560)], wob=0.35)
    room(ctx, 1.0, floor=False)
    q_heading(ctx, t, t19, t20 + 0.1, 2, "What Jan Dhan changed")
    # A: the launch date
    aa = P(t, t20 - 0.2, t20 + 0.3) * (1 - P(t, t21 - 0.3, t21))
    if aa > 0:
        group(ctx)
        kwords(ctx, "Pradhan Mantri Jan Dhan Yojana", W / 2, 340, t, t20 - 0.1, 64, WHITE, weight="Black", hi={2, 3})
        q = P(t, W_(20, "twenty", 0) - 0.3, W_(20, "twenty", 0) + 0.3, eback)
        if q > 0:
            ctx.save(); ctx.translate(960, 640); SC(ctx, clamp(q, 0.01, 1.1)); ctx.translate(-960, -640)
            panel(ctx, 800, 470, 320, 340, 1.0, r=22)
            ctx.set_source_rgba(*CORAL[:3], 1); rrect(ctx, 800, 470, 320, 80, 22); ctx.fill(); ctx.rectangle(800, 520, 320, 30); ctx.fill()
            font(ctx, 30, "Black"); text(ctx, "AUGUST 2014", 960, 523, A_(WHITE, 1), align="center", spacing=3)
            font(ctx, 170, "Black"); text(ctx, "28", 960, 740, A_(WHITE, 1), align="center")
            ctx.restore()
        label(ctx, "THE SCHEME BEGINS", 960, 880, P(t, W_(20, "began") - 0.3, W_(20, "began")), 28, AMBER2, 4)
        src_tag(ctx, SRC_PIB, 1.0)
        ungroup(ctx, aa)
    # B: one account for every household that had none
    ba = P(t, t21 - 0.3, t21 + 0.3) * (1 - P(t, t22 - 0.4, t22))
    if ba > 0:
        group(ctx)
        village_bg(ctx, 1.0, t, gy=820, moon=False)
        label(ctx, "ONE ACCOUNT FOR EVERY HOUSEHOLD WITHOUT ONE", 960, 300, P(t, W_(21, "One", 0) - 0.3, W_(21, "One", 0)), 34, WHITE, 3)
        for k in range(5):
            tk = W_(21, "every") - 0.2 + k * 0.22
            village_house(ctx, 230 + k * 365, 880, 125, 1.0, door=P(t, tk, tk + 0.35, eback), wall=k + 1, roof=k, t=t, lamp=0.5,
                          glow_door=math.exp(-max(0, t - tk - 0.3) * 3) * (t > tk + 0.25), plate_a=1)
        ungroup(ctx, ba)
    # C: the door up close, with what comes with it
    ca = P(t, t22 - 0.4, t22 + 0.2) * (1 - P(t, t24 - 0.4, t24))
    if ca > 0:
        group(ctx)
        wall_bg(ctx, 1.0, gy=DOOR_B + 20)
        big_door(ctx, DOOR_CX, DOOR_B, DOOR_W, DOOR_H, t, 1.0, door=1.0, name=NAME)
        z = P(t, W_(22, "no") - 0.3, W_(22, "no") + 0.3, eback)
        if z > 0:
            ctx.save(); ctx.translate(450, 470); ctx.rotate(-0.05 + 0.03 * math.sin(t * 1.5)); SC(ctx, clamp(z, 0.01, 1.1))
            ctx.set_source_rgba(*INK[:3], 0.9); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(0, -150); ctx.line_to(-60, -80); ctx.move_to(0, -150); ctx.line_to(60, -80); ctx.stroke()
            panel(ctx, -190, -80, 380, 190, 1.0, r=18, accent=GOOD)
            font(ctx, 96, "Black"); rtext(ctx, "₹0", 0, 32, A_(GOOD, 1), align="center")
            font(ctx, 24, "Black"); text(ctx, "MINIMUM BALANCE", 0, 82, A_(WHITE, 1), align="center", spacing=3)
            ctx.restore()
        cu = P(t, W_(23, "RuPay") - 0.4, W_(23, "RuPay") + 0.5, eio)
        if cu > 0:
            cx_ = mix(DOOR_CX, 1480, cu); cy_ = mix(DOOR_B - DOOR_H * 0.5, 420, cu)
            debit_card(ctx, cx_, cy_, mix(80, 300, cu), 1.0, rot=mix(0, -0.12, cu), glow_a=1 - cu * 0.5)
            label(ctx, "DEBIT CARD", 1480, 560, cu, 26, WHITE, 3)
        sh = P(t, W_(23, "accident") - 0.3, W_(23, "accident") + 0.4, eback)
        if sh > 0:
            ctx.save(); ctx.translate(1400, 740); SC(ctx, clamp(sh, 0.01, 1.1)); ctx.translate(-1400, -740)
            shield(ctx, 1320, 740, 70, 1.0)
            font(ctx, 26, "Black"); text(ctx, "ACCIDENT COVER", 1410, 726, A_(WHITE, 1))
            font(ctx, 34, "Black"); rtext(ctx, "UP TO ₹2 LAKH", 1410, 772, A_(TEAL, P(t, W_(23, "two") - 0.3, W_(23, "two"))))
            ctx.restore()
        od = P(t, W_(23, "overdraft") - 0.4, W_(23, "overdraft") + 0.2, eback)
        if od > 0:
            chip(ctx, "A SMALL OVERDRAFT", 450, 740, od, col=AMBER, size=32, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    # D: bank agents walk to the villages
    da = P(t, t24 - 0.3, t24 + 0.3)
    if da > 0:
        group(ctx)
        village_bg(ctx, 1.0, t, gy=760, moon=True)
        ctx.set_source_rgba(*hexc("5A4A38")[:3], 1); ctx.new_path(); ctx.move_to(1700, 760); ctx.curve_to(1300, 790, 900, 840, 500, 1100)
        ctx.line_to(1100, 1100); ctx.curve_to(1300, 860, 1600, 790, 1760, 760); ctx.close_path(); ctx.fill()
        branch(ctx, 1830, 760, 40, 1.0, lit=0.5)
        label(ctx, "BRANCH", 1830, 795, 1.0, 18, MUTED, 3)
        for k in range(3): village_house(ctx, 170 + k * 300, 900, 110, 1.0, door=P(t, W_(24, "opened") + 0.3 * k, W_(24, "opened") + 0.3 * k + 0.35, eback), wall=k + 2, roof=k, t=t)
        wu = P(t, t24 - 0.3, LE(24) - 0.2, LIN)
        u = clamp(wu); ax, ay = bez((1650, 770), (1300, 820), (1020, 960), u)
        villager(ctx, ax, ay, mix(28, 90, u), WHITE, 1.0, walk=1.0 if u < 1 else 0, ph=t * 6.5, carry="device", face=-1)
        callout(ctx, t, W_(24, "business") - 0.3, ax - 20, ay - mix(28, 90, u) * 1.9, 1300, 330, "BUSINESS CORRESPONDENT", AMBER, 30)
        label(ctx, "FAR FROM ANY BRANCH", 1500, 650, P(t, W_(24, "far") - 0.3, W_(24, "far")), 26, MUTED, 3)
        ia = P(t, W_(24, "opened") - 0.3, W_(24, "opened") + 0.3, eback)
        if ia > 0:
            ctx.save(); ctx.translate(1120, 480); SC(ctx, clamp(ia, 0.01, 1.1)); ctx.translate(-1120, -480)
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85); ctx.new_path(); ctx.arc(1120, 480, 150, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*TEAL[:3], 0.8); ctx.set_line_width(4); ctx.new_path(); ctx.arc(1120, 480, 150, 0, 6.283); ctx.stroke()
            handheld(ctx, 1120, 480, 190, 1.0, glow_a=0.6 + 0.4 * math.sin(t * 6), big=True)
            ctx.restore()
            chip(ctx, "ACCOUNTS OPENED IN THE VILLAGE", 1120, 680, ia, col=TEAL, size=26, fill=0.9, tcol=INK)
        ungroup(ctx, da)
    ctx.restore()
ev(W_(20, "twenty", 0) - 0.3, "flip", 0.5); ev(L(20) - 0.1, "pop", 0.3)
for _k in range(5): ev(W_(21, "every") - 0.2 + _k * 0.22, "doorfit", 0.3)
ev(L(22) - 0.4, "whoosh", 0.3); ev(W_(22, "no") - 0.3, "pin", 0.5)
ev(W_(23, "RuPay") - 0.4, "cardslide", 0.5); ev(W_(23, "accident") - 0.3, "pop", 0.45); ev(W_(23, "overdraft") - 0.4, "pop", 0.4)
ev(L(24) - 0.2, "walk", 0.4); ev(W_(24, "opened") - 0.2, "devbeep", 0.5); ev(W_(24, "opened") + 0.3, "doorfit", 0.3)

# =========================================================== E2  the numbers (25-31)
def door_grid(ctx, x, y, cols, rows, s, gx, gy, p, a=1.0, lit_n=0, lit_col=WOMC, dust_n=0, seed=0, lit_p=1.0):
    if a <= 0: return
    n = cols * rows
    for k in range(n):
        q = clamp((p * (n + 25) - k) / 25)
        if q <= 0: continue
        r, c = divmod(k, cols)
        pc = mixc(PLATE, lit_col, clamp(lit_p * 1.5 - k / max(1, lit_n) * 0.5)) if k < lit_n else PLATE
        dust = 1.0 if (k * 37 + seed) % n < dust_n else 0
        ctx.save(); cx_, cy_ = x + c * gx, y + r * gy; ctx.translate(cx_, cy_); SC(ctx, mix(0.4, 1, eo3(q))); ctx.translate(-cx_, -cy_)
        door_icon(ctx, cx_, cy_, s, WOOD, a * q, dust=dust, plate=pc)
        ctx.restore()

def scene_num(ctx, t):
    t25, t26, t27, t28, t29, t30, t31 = (L(i) for i in range(25, 32))
    ctx.save(); cam(ctx, t, [(t25 - 0.4, 1.0, 960, 540), (t26, 1.0, 960, 540), (t27, 1.0, 960, 540), (W_(27, "five", 0), 1.0, 960, 540), (t28, 1.0, 960, 540),
                             (t29, 1.0, 960, 540), (t30, 1.0, 960, 540), (t31, 1.0, 960, 540), (LE(31) + 0.5, 1.03, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    # A: doors appear fast, 59 crore
    aa = P(t, t25 - 0.3, t25 + 0.2) * (1 - P(t, t27 - 0.4, t27))
    if aa > 0:
        group(ctx)
        headline(ctx, "The numbers grew fast", 300, t, t25 - 0.1, 64, WHITE, hi={3}, a=1 - P(t, t26 - 0.3, t26))
        door_grid(ctx, 240, 430, 25, 6, 58, 58, 82, P(t, t25, t26 + 0.8, LIN), 0.5 + 0.5 * (1 - P(t, t26 - 0.2, t26 + 0.3)))
        ba = P(t, t26 - 0.2, t26 + 0.3)
        if ba > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.75 * ba); rrect(ctx, 540, 300, 840, 400, 30); ctx.fill()
            chip(ctx, "19 AUG 2026", 960, 360, P(t, W_(26, "nineteenth") - 0.3, W_(26, "nineteenth")) * ba, size=26, fill=0.2)
            odo(ctx, "59.09 CRORE", 960, 530, 120, AMBER2, P(t, L(26) + 0.2, W_(26, "fifty") + 0.5, LIN), ba)
            label(ctx, "JAN DHAN ACCOUNTS", 960, 600, P(t, W_(26, "accounts") - 0.4, W_(26, "accounts")) * ba, 32, WHITE, 4)
            src_tag(ctx, SRC_PIB, ba)
        ungroup(ctx, aa)
    # B: deposits, 20 times, the average
    ba = P(t, t27 - 0.3, t27 + 0.3) * (1 - P(t, t28 - 0.4, t28))
    if ba > 0:
        group(ctx)
        sl = P(t, W_(27, "five", 0) - 0.5, W_(27, "five", 0) + 0.3, eio)
        ctx.save(); ctx.translate(mix(0, -170, sl), 0)
        # March 2015: one bundle stack
        q0 = P(t, W_(27, "March") - 0.4, W_(27, "March") + 0.2, eback)
        if q0 > 0:
            coin_stack(ctx, 360, 790, 10, 30, clamp(q0))
            label(ctx, "MARCH 2015", 360, 870, clamp(q0), 26, MUTED, 3)
            font(ctx, 30, "Black"); rtext(ctx, "₹15,670 CRORE", 360, 910, A_(WHITE, clamp(q0)), align="center")
        # August 2026: twenty stacks
        for k in range(20):
            r, c = divmod(k, 10); tk = W_(27, "held") - 0.2 + k * 0.06
            q = P(t, tk, tk + 0.3, eback)
            if q <= 0: continue
            coin_stack(ctx, 735 + c * 70 + r * 35, 790 - (1 - r) * 150, int(10 * clamp(q)) + 1, 30, 1.0)
        a2 = P(t, W_(27, "held") - 0.2, W_(27, "held") + 0.3)
        label(ctx, "AUGUST 2026", 1050, 870, a2, 26, MUTED, 3)
        font(ctx, 30, "Black"); rtext(ctx, "₹3,16,514 CRORE", 1050, 910, A_(AMBER2, a2), align="center")
        label(ctx, "IN DEPOSITS", 1050, 330, a2, 30, WHITE, 4)
        chip(ctx, "ABOUT 20 TIMES", 1070, 440, P(t, W_(27, "twenty", 0) - 0.3, W_(27, "twenty", 0)), size=32, fill=0.9, tcol=INK)
        ctx.restore()
        av = P(t, W_(27, "five", 0) - 0.3, W_(27, "five", 0) + 0.4)
        if av > 0:
            panel(ctx, 1290, 330, 520, 560, av, r=26, accent=AMBER)
            door_icon(ctx, 1550, 520, 190, WOOD, av, plate=PLATE)
            coin(ctx, 1630, 600, 34, av)
            odo(ctx, "₹5,356", 1550, 740, 96, AMBER2, P(t, W_(27, "five", 0) - 0.2, W_(27, "five", 0) + 1.0), av)
            label(ctx, "IN EACH ACCOUNT,", 1550, 800, av, 26, WHITE, 3)
            label(ctx, "ON AVERAGE", 1550, 838, av, 26, WHITE, 3)
        src_tag(ctx, SRC_DEP, 1.0)
        ungroup(ctx, ba)
    # C: 56 percent women
    ca = P(t, t28 - 0.3, t28 + 0.3) * (1 - P(t, t29 - 0.4, t29))
    if ca > 0:
        group(ctx)
        door_grid(ctx, 250, 330, 10, 10, 46, 56, 62, P(t, t28 - 0.3, t28 + 0.6, LIN), 1.0, lit_n=56, lit_p=P(t, W_(28, "fifty") - 0.2, W_(28, "fifty") + 0.8, LIN))
        odo(ctx, "56%", 1350, 560, 160, WOMC, P(t, W_(28, "fifty") - 0.3, W_(28, "fifty") + 0.8))
        label(ctx, "OF JAN DHAN ACCOUNTS", 1350, 630, P(t, W_(28, "accounts") - 0.3, W_(28, "accounts")), 30, WHITE, 3)
        label(ctx, "BELONG TO WOMEN", 1350, 674, P(t, W_(28, "women") - 0.3, W_(28, "women")), 30, WOMC, 3)
        font(ctx, 22, "Medium"); text(ctx, "55.7% as on 19 Aug 2026", 1350, 716, A_(MUTED, P(t, W_(28, "women"), W_(28, "women") + 0.4)), align="center")
        src_tag(ctx, SRC_PIB, 1.0)
        ungroup(ctx, ca)
    # D: the gap shrinks
    da = P(t, t29 - 0.3, t29 + 0.3) * (1 - P(t, t30 - 0.4, t30))
    if da > 0:
        group(ctx)
        g = P(t, W_(29, "shrunk") - 0.5, W_(29, "shrunk") + 0.6, eio)
        gender_bars(ctx, t, 760, 900, mix(63, 83, g), mix(43, 77, g), 1.0, "2014" if g < 0.5 else "2017", ann="20 POINTS" if g < 0.5 else "6 POINTS", sc=5.2)
        label(ctx, "THE GAP SHRANK", 960, 290, P(t, W_(29, "shrunk") - 0.3, W_(29, "shrunk")), 40, WHITE, 4)
        src_tag(ctx, SRC_F17, 1.0)
        ungroup(ctx, da)
    # E: RuPay cards
    ea = P(t, t30 - 0.3, t30 + 0.3) * (1 - P(t, t31 - 0.4, t31))
    if ea > 0:
        group(ctx)
        for k in range(9):
            q = P(t, t30 - 0.2 + k * 0.07, t30 + 0.3 + k * 0.07, eo5)
            if q <= 0: continue
            an = mix(-0.6, 0.6, k / 8) * q
            ctx.save(); ctx.translate(620, 860); ctx.rotate(an); debit_card(ctx, 0, -280, 300, 1.0, rot=0, col=mixc(hexc("1F5FA8"), hexc("2E9E6A"), (k % 3) / 3)); ctx.restore()
        odo(ctx, "41.29 CRORE", 1320, 540, 110, AMBER2, P(t, W_(30, "forty") - 0.3, W_(30, "forty") + 0.9))
        label(ctx, "RUPAY CARDS ISSUED", 1320, 610, P(t, W_(30, "cards") - 0.3, W_(30, "cards")), 32, WHITE, 4)
        src_tag(ctx, SRC_PIB, 1.0)
        ungroup(ctx, ea)
    # F: 89 percent of adults
    fa = P(t, t31 - 0.3, t31 + 0.3)
    if fa > 0:
        group(ctx)
        lt = P(t, W_(31, "eighty") - 0.3, W_(31, "eighty") + 0.9, LIN)
        people_grid(ctx, 260, 330, 46, int(round(mix(53, 89, lt))), 1.0, SLATE, AMBER, 1.0, lit=1.0, gap=10)
        chip(ctx, "2014" if lt < 0.3 else "2025", 1360, 330, 1.0, size=28, fill=0.2)
        odo(ctx, "89%" if lt > 0.05 else "53%", 1360, 520, 150, AMBER2, max(0.01, lt) if lt > 0.05 else 1.0)
        label(ctx, "OF ADULTS HAVE AN ACCOUNT", 1360, 590, 1.0, 30, WHITE, 3)
        font(ctx, 22, "Medium"); text(ctx, "World Bank survey, 2025, as cited by the government", 1360, 630, A_(MUTED, P(t, W_(31, "summary") - 0.3, W_(31, "summary"))), align="center")
        src_tag(ctx, SRC_F25, 1.0)
        ungroup(ctx, fa)
    ctx.restore()
ev(L(25) - 0.1, "cascade", 0.35); ev(W_(26, "fifty") - 0.3, "pop", 0.4)
ev(W_(27, "March") - 0.4, "coins", 0.4); ev(W_(27, "held") - 0.2, "jingle", 0.4); ev(W_(27, "twenty", 0) - 0.3, "hit", 0.45); ev(W_(27, "five", 0) - 0.3, "pop", 0.4)
ev(L(28) - 0.3, "cascade", 0.3); ev(W_(28, "fifty") - 0.3, "tick", 0.3)
ev(W_(29, "shrunk") - 0.5, "slide", 0.45); ev(W_(29, "six") - 0.2, "ding", 0.4)
ev(L(30) - 0.2, "cardslide", 0.45); ev(L(30) + 0.3, "cardslide", 0.3); ev(W_(30, "forty") - 0.3, "pop", 0.35)
ev(W_(31, "eighty") - 0.3, "riser", 0.35); ev(W_(31, "eighty") + 0.6, "chime", 0.35)

# =========================================================== E3  direct benefit transfer (32-36)
DB_X = [230, 560, 890, 1220]
def scene_dbt(ctx, t):
    t32, t33, t34, t35, t36 = (L(i) for i in range(32, 37))
    ctx.save(); cam(ctx, t, [(t32 - 0.6, 1.0, 960, 560), (t33, 1.0, 960, 560), (t34 - 0.2, 1.0, 960, 560), (t35, 1.0, 960, 540),
                             (t36 - 0.2, 1.0, 960, 540), (t36 + 0.4, 1.0, 960, 540), (LE(36) + 0.5, 1.04, 960, 540)], wob=0.35)
    village_bg(ctx, 1.0, t, gy=840)
    va = 1 - P(t, t35 - 0.4, t35)
    if va > 0:
        group(ctx)
        govt(ctx, 1680, 860, 1.2, 1.0, col=hexc("C8D4E8"))
        label(ctx, "GOVERNMENT", 1680, 910, 1.0, 26, hexc("C8D4E8"), 3)
        for k, x in enumerate(DB_X):
            village_house(ctx, x, 880, 120, 1.0, door=1.0, name="", wall=k, roof=k, t=t, lamp=0.5, glow_door=0.6 * P(t, t32, t32 + 0.6), plate_a=1)
        # the pipes from the government to every door
        cp = P(t, W_(32, "connected") - 0.4, W_(32, "connected") + 0.8, eio)
        paths = []
        for k, x in enumerate(DB_X):
            dx, dyc, dw, dh = door_pos(x, 880, 120)
            p0 = (1560, 700); p2 = (dx + dw / 2, dyc); p1 = ((p0[0] + p2[0]) / 2, 520 - k * 30)
            paths.append((p0, p1, p2))
            if cp > 0:
                ctx.set_source_rgba(*AMBER[:3], 0.7); ctx.set_line_width(5); ctx.new_path()
                for j in range(31):
                    qx, qy = bez(p0, p1, p2, cp * j / 30)
                    if j == 0: ctx.move_to(qx, qy)
                    else: ctx.line_to(qx, qy)
                ctx.stroke()
        label(ctx, "CONNECTED TO GOVERNMENT PAYMENTS", 960, 330, P(t, W_(32, "connected") - 0.3, W_(32, "connected")) * (1 - P(t, t33 - 0.3, t33)), 32, AMBER2, 3)
        # envelopes travel to the doors
        kinds = (("PENSION", W_(33, "pensions")), ("SCHOLARSHIP", W_(33, "scholarships")), ("GAS SUBSIDY", W_(33, "cooking")), ("FARMER SUPPORT", W_(33, "farmer")))
        for k, (lab, ts) in enumerate(kinds):
            u = (t - ts + 0.2) / 1.4
            p0, p1, p2 = paths[3 - k]
            if 0 <= u < 1:
                px, py = bez(p0, p1, p2, eio(u))
                money_env(ctx, px, py, mix(110, 70, u), 1 - clamp((u - 0.85) / 0.15), 0, 1.0, t=t)
            if u > 0.2:
                la = P(t, ts - 0.2, ts + 0.2) * (1 - P(t, t34 - 0.3, t34))
                dx, dyc, dw, dh = door_pos(DB_X[3 - k], 880, 120)
                chip(ctx, lab, DB_X[3 - k], 620, la, size=24, fill=0.9, tcol=INK)
        # streams of money after the list
        if t > W_(33, "straight") - 0.3:
            for k in range(4):
                p0, p1, p2 = paths[k]
                for j in range(3):
                    u = ((t - W_(33, "straight") + j * 0.45 + k * 0.2) % 1.35) / 1.35
                    px, py = bez(p0, p1, p2, u)
                    money_env(ctx, px, py, 46, 0.9 * (1 - clamp((u - 0.85) / 0.15)) * P(t, W_(33, "straight") - 0.3, W_(33, "straight")), 0, 0.6, t=t)
        ungroup(ctx, va)
    ctx.restore()
    ha = P(t, t33 - 0.2, t33 + 0.3) * (1 - P(t, t35 - 0.4, t35))
    if ha > 0:
        kwords(ctx, "Direct Benefit Transfer", W / 2, 320, t, t33 - 0.1, 70, WHITE, weight="Black", hi={0, 1, 2}, alpha=ha * (1 - P(t, t34 - 0.3, t34)))
    na = P(t, t34 - 0.2, t34 + 0.3) * (1 - P(t, t35 - 0.4, t35))
    if na > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.7 * na); rrect(ctx, 520, 200, 880, 290, 30); ctx.fill()
        chip(ctx, "2024-25", 960, 250, na, size=26, fill=0.2)
        odo(ctx, "₹6.9 LAKH CRORE", 960, 380, 100, AMBER2, P(t, L(34), W_(34, "six") + 0.5, LIN), na)
        label(ctx, "SENT THROUGH DBT IN ONE YEAR", 960, 446, P(t, W_(34, "sent") - 0.3, W_(34, "sent")) * na, 28, WHITE, 3)
        src_tag(ctx, SRC_DBT, na)
    # fewer hands, less lost: before and after
    fa = P(t, t35 - 0.3, t35 + 0.3) * (1 - P(t, t36 - 0.4, t36))
    if fa > 0:
        group(ctx)
        room(ctx, 1.0, floor=False)
        for side, (x0, title, col) in enumerate(((120, "MANY HANDS", CORAL), (1000, "STRAIGHT TO THE DOOR", GOOD))):
            panel(ctx, x0, 280, 800, 600, 1.0, r=26, accent=col)
            label(ctx, title, x0 + 400, 350, 1.0, 32, col, 3)
            village_house(ctx, x0 + 150, 820, 100, 1.0, door=1.0 if side else 0.0, wall=side, t=t, plate_a=1, win=False)
            govt(ctx, x0 + 680, 820, 0.7, 1.0, col=hexc("C8D4E8"))
        hands_chain(ctx, t, [760, 600, 470, 340, 220], 820, 56, t35, 2.6, 1.0, ncoin=8, lose=2, gy=820)
        u = ((t - t35) % 1.6) / 1.6
        for j in range(2):
            uu = (u + j * 0.5) % 1
            px, py = bez((1640, 640), (1420, 480), (1115, 740), eio(uu))
            money_env(ctx, px, py, 90, 1 - clamp((uu - 0.85) / 0.15), 0, 1.0, t=t)
        chip(ctx, "LESS MONEY LOST ON THE WAY", 960, 940, P(t, W_(35, "less") - 0.3, W_(35, "less")), col=GOOD, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, fa)
    # the envelope with her name meets the door with her name
    ga = P(t, t36 - 0.3, t36 + 0.3)
    if ga > 0:
        group(ctx)
        wall_bg(ctx, 1.0, gy=DOOR_B + 20)
        big_door(ctx, 760, DOOR_B, DOOR_W, DOOR_H, t, 1.0, door=1.0, name=NAME)
        u = P(t, t36 + 0.1, W_(36, "name") + 0.2, eio)
        px, py = mix(1500, 900, u), mix(380, 470, u)
        money_env(ctx, px, py, mix(260, 200, u), 1.0, mix(0.15, 0, u), 1.0, t=t, name=NAME)
        hi = P(t, W_(36, "name") - 0.2, W_(36, "name") + 0.3)
        if hi > 0:
            ctx.set_source_rgba(*AMBER2[:3], hi); ctx.set_line_width(5)
            rrect(ctx, 760 - DOOR_W * 0.37, DOOR_B - DOOR_H + DOOR_H * 0.27 - 45, DOOR_W * 0.74, 90, 16); ctx.stroke()
            tick_mark(ctx, 1250, 600, 70, hi, GOOD)
        label(ctx, "IN THE RIGHT NAME", 1300, 760, P(t, W_(36, "meant") - 0.3, W_(36, "meant")), 34, AMBER2, 3)
        example_tag(ctx, 1.0)
        ungroup(ctx, ga)
ev(W_(32, "connected") - 0.4, "whooshup", 0.4); ev(W_(32, "connected") + 0.4, "lightson", 0.3)
for _w in ("pensions", "scholarships", "cooking", "farmer"): ev(W_(33, _w) - 0.2, "envelope", 0.35); ev(W_(33, _w) + 1.0, "slot", 0.35)
ev(W_(34, "six") - 0.3, "pop", 0.4)
ev(L(35) + 0.6, "coindrop", 0.3); ev(L(35) + 1.5, "coindrop", 0.3); ev(L(35) + 0.2, "whoosh", 0.25)
ev(L(36) + 0.1, "envelope", 0.4); ev(W_(36, "name") - 0.1, "ding", 0.45)

# =========================================================== F  what is still missing (37-45)
def scene_q3(ctx, t):
    t37, t38, t39, t40, t41, t42, t43, t44, t45 = (L(i) for i in range(37, 46))
    ctx.save(); cam(ctx, t, [(t37 - 0.6, 1.0, 960, 540), (t38, 1.0, 960, 540), (LE(38), 1.08, 960, 600), (t39, 1.0, 960, 540), (t41, 1.0, 960, 540),
                             (t42, 1.0, 960, 540), (t43, 1.0, 960, 540), (t44, 1.0, 960, 540), (t45, 1.0, 960, 540), (LE(45) + 0.5, 1.03, 960, 540)], wob=0.35)
    # A: the door gathers dust
    aa = P(t, t37 - 0.6, t37) * (1 - P(t, t40 - 0.4, t40))
    if aa > 0:
        group(ctx)
        dust = P(t, t38, LE(38) + 0.3, LIN)
        sl = P(t, t39 - 0.3, t39 + 0.5, eio)
        wall_bg(ctx, 1.0, gy=DOOR_B + 20, dim_=0.5 * dust)
        big_door(ctx, mix(960, 560, sl), DOOR_B, DOOR_W, DOOR_H, t, 1.0, door=1.0, name=NAME, dust=dust, lamp=0.4 * (1 - dust))
        dust_specks(ctx, 0, 0, W, H, dust * 0.6, t, seed=3)
        q_heading(ctx, t, t37, t38 + 0.1, 3, "What is still missing")
        label(ctx, "NEVER USED", 960, 290, P(t, W_(38, "never") - 0.3, W_(38, "never")) * (1 - sl), 40, MUTED, 6)
        na = P(t, t39 - 0.1, t39 + 0.4)
        if na > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.7 * na); rrect(ctx, 960, 330, 800, 380, 30); ctx.fill()
            chip(ctx, "AUGUST 2026", 1360, 390, na, size=26, fill=0.2)
            odo(ctx, "15 CRORE", 1360, 540, 120, hexc("C9C4BA"), P(t, L(39) + 0.2, W_(39, "fifteen") + 0.5, LIN), na)
            label(ctx, "JAN DHAN ACCOUNTS", 1360, 600, na, 28, WHITE, 3)
            label(ctx, "WERE INACTIVE", 1360, 640, P(t, W_(39, "inactive") - 0.3, W_(39, "inactive")) * na, 28, CORAL, 3)
            font(ctx, 22, "Medium"); text(ctx, "15.32 crore, told to Parliament", 1360, 680, A_(MUTED, na), align="center")
            src_tag(ctx, SRC_LS, na)
        ungroup(ctx, aa)
    # B: one in four, then India vs other countries
    ba = P(t, t40 - 0.3, t40 + 0.3) * (1 - P(t, t42 - 0.4, t42))
    if ba > 0:
        group(ctx)
        room(ctx, 1.0)
        f4 = 1 - P(t, t41 - 0.4, t41)
        if f4 > 0:
            for k in range(4):
                q = P(t, t40 - 0.2 + k * 0.12, t40 + 0.2 + k * 0.12, eback)
                if q <= 0: continue
                x = 480 + k * 320
                ctx.save(); ctx.translate(x, 800); SC(ctx, clamp(q, 0.01, 1.1)); ctx.translate(-x, -800)
                big_door(ctx, x, 800, 180, 320, t, f4, door=1.0, name="", dust=1.0 if k == 2 else 0.0, plate_a=1)
                ctx.restore()
            label(ctx, "ROUGHLY 1 IN 4", 960, 330, P(t, W_(40, "one") - 0.3, W_(40, "one")) * f4, 56, CORAL, 4)
        wa = P(t, t41 - 0.3, t41 + 0.3)
        if wa > 0:
            label(ctx, "ACCOUNT OWNERS WITH NO ACTIVE ACCOUNT", 960, 300, wa, 30, WHITE, 3)
            for r, (nm, n, pct, ts) in enumerate((("INDIA", 4, "16%", W_(41, "sixteen")), ("OTHER LOW AND MIDDLE INCOME COUNTRIES", 1, "4%", W_(41, "four")))):
                y = 470 + r * 250
                q = P(t, ts - 0.4, ts + 0.6, LIN)
                for k in range(25):
                    qq = clamp(q * 2 - k / 25)
                    if qq <= 0: continue
                    dusty = (k * 7) % 25 < n
                    door_icon(ctx, 260 + k * 46, y, 64, WOOD, wa * qq, dust=1.0 if dusty else 0, plate=PLATE)
                label(ctx, nm, 240, y - 62, wa * clamp(q * 3), 24, MUTED, 3, align="left")
                odo(ctx, pct, 1620, y + 30, 96, CORAL if r == 0 else hexc("C9C4BA"), P(t, ts - 0.3, ts + 0.6), wa)
            src_tag(ctx, SRC_F25B, wa)
        ungroup(ctx, ba)
    # C: why people do not use them, and money taken out at once
    ca = P(t, t42 - 0.3, t42 + 0.3) * (1 - P(t, t44 - 0.4, t44))
    if ca > 0:
        group(ctx)
        room(ctx, 1.0, floor=False)
        ra = 1 - P(t, t43 - 0.4, t43)
        if ra > 0:
            label(ctx, "SOME COMMON REASONS", 960, 300, ra, 30, MUTED, 4)
            items = (("STILL PREFER CASH", W_(42, "prefer")), ("TRUST A LOCAL LENDER MORE", W_(42, "trust")), ("NO WORKING BANK AGENT NEARBY", W_(42, "far")))
            for k, (lab, ts) in enumerate(items):
                q = P(t, ts - 0.3, ts + 0.3, eback)
                if q <= 0: continue
                x = 400 + k * 560; y = 640
                ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                panel(ctx, x - 240, y - 260, 480, 440, ra, r=26, accent=CORAL)
                if k == 0: tin_box(ctx, x, y + 40, 200, ra, open_=1.0, coins_n=5)
                elif k == 1: lender(ctx, x, y + 50, 92, ra, t)
                else:
                    ctx.set_source_rgba(*hexc("5A4A38")[:3], ra); ctx.new_path(); ctx.move_to(x - 200, y + 60); ctx.line_to(x + 200, y + 10); ctx.line_to(x + 200, y + 24); ctx.line_to(x - 200, y + 80); ctx.close_path(); ctx.fill()
                    village_house(ctx, x - 140, y + 70, 60, ra, door=1.0, t=t, plate_a=0)
                    villager(ctx, x + 170, y + 14, 22, WHITE, ra, carry="device", face=-1)
                    arrow(ctx, x - 60, y - 60, x + 150, y - 90, 1.0, MUTED, 4, 14, curve=-0.2, dash=True)
                font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 130, 420, 32, A_(WHITE, ra))
                ctx.restore()
        wa = P(t, t43 - 0.3, t43 + 0.3)
        if wa > 0:
            big_door(ctx, 760, 900, 260, 450, t, wa, door=1.0, name="", plate_a=1, open_=P(t, W_(43, "withdraw") - 0.6, W_(43, "withdraw") - 0.1) * (1 - P(t, W_(43, "never") - 0.3, W_(43, "never"))))
            # the balance meter beside the door
            arr = P(t, t43 + 0.2, W_(43, "money") + 0.6); out = P(t, W_(43, "withdraw") - 0.2, W_(43, "once") + 0.3)
            lvl = arr * (1 - out)
            panel(ctx, 1040, 470, 90, 400, wa, r=20)
            ctx.set_source_rgba(*AMBER[:3], wa); rrect(ctx, 1056, 856 - 370 * lvl, 58, max(1, 370 * lvl), 12); ctx.fill()
            label(ctx, "BALANCE", 1085, 910, wa, 22, MUTED, 3)
            u = (t - t43 - 0.1) / 1.0
            if 0 <= u < 1: money_env(ctx, mix(1500, 760, eio(u)), mix(380, 660, eio(u)), mix(150, 60, u), 1 - clamp((u - 0.85) / 0.15), 0, 1.0, t=t)
            for k in range(8):
                ts = W_(43, "withdraw") - 0.1 + k * 0.1
                uu = (t - ts) / 0.9
                if 0 <= uu < 1: coin(ctx, mix(720, 260 + k * 18, eio(uu)), 700 - 200 * math.sin(math.pi * uu), 20, 1 - clamp((uu - 0.8) / 0.2), rot=uu * 8)
            chip(ctx, "ALL TAKEN OUT AT ONCE", 1450, 560, P(t, W_(43, "all") - 0.3, W_(43, "all")), col=CORAL, size=30, fill=0.88, tcol=INK)
            chip(ctx, "NEVER A PLACE TO SAVE", 1450, 660, P(t, W_(43, "never") - 0.3, W_(43, "never")), col=WHITE, size=30, fill=0.88, tcol=INK)
            example_tag(ctx, wa)
        ungroup(ctx, ca)
    # D: more can come through the same door, and people walking through it
    da = P(t, t44 - 0.3, t44 + 0.3)
    if da > 0:
        group(ctx)
        wall_bg(ctx, 1.0, gy=DOOR_B + 20)
        cl = P(t, t45 - 0.2, t45 + 0.8)
        op = P(t, W_(45, "use") - 0.6, W_(45, "use") + 0.2, eio)
        def inside(c):
            g = cairo.LinearGradient(0, DOOR_B - DOOR_H, 0, DOOR_B)
            g.add_color_stop_rgba(0, *AMBER2[:3], 0.35 * op); g.add_color_stop_rgba(1, *AMBER[:3], 0.2 * op)
            c.set_source(g); c.paint()
        big_door(ctx, DOOR_CX, DOOR_B, DOOR_W, DOOR_H, t, 1.0, door=1.0, name=NAME, dust=0.7 * (1 - cl), open_=op, inside=inside, lamp=0.7)
        items = ((0, "SMALL SAVINGS", W_(44, "savings")), (1, "LOW COST INSURANCE", W_(44, "insurance")), (2, "PENSIONS", W_(44, "pension")))
        for k, lab, ts in items:
            q = P(t, ts - 0.3, ts + 0.3, eback); gone = P(t, t45 - 0.4, t45)
            if q <= 0 or gone >= 1: continue
            x = (330, 1500, 330)[k]; y = (430, 560, 720)[k]
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0.01, 1.1)); ctx.translate(-x, -y)
            group(ctx)
            if k == 0:
                coin_stack(ctx, x - 150, y + 40, 8, 36, 1.0); coin(ctx, x - 150, y - 70, 28, 1.0)
            elif k == 1: shield(ctx, x - 160, y, 66, 1.0)
            else: figure(ctx, x - 160, y + 70, 62, hexc("C7B9A8"), 1.0, prop="cane")
            font(ctx, 34, "Black"); text(ctx, lab, x - 80, y + 12, A_(WHITE, 1))
            ungroup(ctx, 1 - gone)
            ctx.restore()
        arr = P(t, W_(44, "same") - 0.3, W_(44, "door") + 0.3)
        if arr > 0 and t < t45:
            for k in range(3):
                x0 = (330, 1500, 330)[k] - 120; y0 = (430, 560, 720)[k]
                arrow(ctx, x0 + (420 if k != 1 else -240), y0, DOOR_CX + (-DOOR_W * 0.6 if k != 1 else DOOR_W * 0.6), DOOR_B - DOOR_H * 0.5, arr, AMBER2, 5, 16, curve=0.15)
            label(ctx, "THROUGH THE SAME DOOR", DOOR_CX, 300, arr, 32, AMBER2, 3)
        # people walk in and out of the open door
        if op > 0.5:
            for k in range(4):
                u = ((t - W_(45, "use") + k * 0.9) % 3.6) / 3.6
                x = DOOR_CX + (mix(-700, 0, u) if k % 2 == 0 else mix(0, 700, u))
                s = mix(58, 46, abs(x - DOOR_CX) / 700) * 1.3
                villager(ctx, x, DOOR_B + 10, s, (WHITE, AMBER2, WOMC, hexc("9FC2FF"))[k], (1 - abs(u - 0.5) * 1.6) * op, female=k % 2 == 1, walk=1.0, ph=t * 7 + k, face=1 if k % 2 == 0 else -1)
        cs = [(lab, W_(45, w)) for lab, w in (("SAVING", "saving"), ("INSURANCE", "insurance"), ("SMALL LOANS", "small"), ("PENSIONS", "pensions"))]
        if t > W_(45, "saving") - 0.4:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.6 * P(t, W_(45, "saving") - 0.4, W_(45, "saving"))); rrect(ctx, 330, 238, 1260, 90, 45); ctx.fill()
            qchips(ctx, t, cs, 283, 1.0)
        ungroup(ctx, da)
    ctx.restore()
ev(L(38) - 0.1, "dust", 0.45); ev(L(38) + 0.8, "web", 0.35); ev(W_(38, "never") - 0.3, "creak", 0.25)
ev(L(39) - 0.3, "slide", 0.35); ev(W_(39, "fifteen") - 0.3, "pop", 0.4)
ev(L(40) - 0.2, "pop", 0.35); ev(W_(40, "one") - 0.3, "hit", 0.4)
ev(W_(41, "sixteen") - 0.4, "cascade", 0.3); ev(W_(41, "four") - 0.4, "cascade", 0.25)
for _w in ("prefer", "trust", "far"): ev(W_(42, _w) - 0.3, "pop", 0.4)
ev(L(43) + 0.1, "envelope", 0.4); ev(L(43) + 1.0, "slot", 0.4); ev(W_(43, "withdraw") - 0.6, "hinge", 0.35); ev(W_(43, "withdraw") - 0.1, "coins", 0.45)
for _w in ("savings", "insurance", "pension"): ev(W_(44, _w) - 0.3, "pop", 0.4)
ev(L(45) - 0.2, "dust", 0.35); ev(W_(45, "use") - 0.6, "hinge", 0.45); ev(W_(45, "use") + 0.2, "walk", 0.35)
for _w in ("saving", "insurance", "small", "pensions"): ev(W_(45, _w) - 0.1, "pop", 0.35)

# =========================================================== G  recap (46-51)
RC = ((47, "HALF", "2014: ABOUT HALF OF ADULTS HAD NO ACCOUNT", 0.0), (48, "59 CRORE", "ACCOUNTS WITH NO MINIMUM BALANCE, MORE THAN HALF FOR WOMEN", 0.0),
      (49, "₹3 LAKH CRORE+", "NOW HELD IN THESE ACCOUNTS", 0.0), (50, "DBT", "GOVERNMENT MONEY FLOWS STRAIGHT IN", 0.0), (51, "1 IN 4", "JAN DHAN ACCOUNTS INACTIVE", 1.0))
def scene_recap(ctx, t):
    t46, t47 = L(46), L(47)
    ctx.save(); cam(ctx, t, [(t46 - 0.4, 1.04, 960, 560), (t47, 1.0, 960, 540), (LE(51) + 0.6, 1.02, 960, 540)], wob=0.3)
    wall_bg(ctx, 1.0, gy=740)
    headline(ctx, "Let us put it together", 300, t, t46 - 0.2, 64, WHITE, hi={4}, a=1 - P(t, t47 - 0.3, t47))
    for k, (ln, big, small, dust) in enumerate(RC):
        x = 230 + k * 365
        op = P(t, L(ln) - 0.3, L(ln) + 0.4, eio)
        pa = P(t, t46 + k * 0.1, t46 + 0.4 + k * 0.1, eback)
        if pa <= 0: continue
        def inside(c, k=k, big=big):
            c.set_source_rgba(*AMBER[:3], 0.25 * op); c.paint()
        ctx.save(); ctx.translate(x, 720); SC(ctx, clamp(pa, 0.01, 1.1)); ctx.translate(-x, -720)
        big_door(ctx, x, 720, 190, 300, t, 1.0, door=1.0, name="", open_=op * 0.85, dust=dust * P(t, L(ln) + 0.2, L(ln) + 0.8), plate_a=1, inside=inside, lamp=0.6)
        ctx.restore()
        if op > 0:
            g = P(t, L(ln) - 0.1, L(ln) + 0.5, eback)
            if dust == 0: glow(ctx, x, 560, 160, AMBER, 0.25 * clamp(g))
            font(ctx, 48 if len(big) < 9 else 36, "Black"); rtext(ctx, big, x, 370 - 16 * (1 - clamp(g)), A_(CORAL if dust else AMBER2, clamp(g)), align="center", shadow=1)
            font(ctx, 22, "Bold"); lines_in(ctx, small, x, 800, 320, 28, A_(WHITE, clamp(g)))
    ctx.restore()
ev(L(46) - 0.3, "riser", 0.35)
for _l in (47, 48, 49, 50, 51): ev(L(_l) - 0.3, "hinge", 0.3); ev(L(_l) + 0.1, "pop", 0.35)

# =========================================================== H  take-away (52-53)
def scene_take(ctx, t):
    t52, t53 = L(52), L(53)
    ha = P(t, t52 - 0.1, t52 + 0.3) * (1 - P(t, t53 - 0.4, t53))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t52 - 0.5, 1.0, 960, 540), (t53, 1.02, 960, 540)], wob=0.4)
        room(ctx, floor=False)
        headline(ctx, "One thing to take with you", 540, t, t52, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t53 - 0.2, t53 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t53 - 0.2, 1.15, 960, 640), (W_(53, "Real"), 1.0, 960, 560), (LE(53) + 1, 0.96, 960, 560)], wob=0.3)
        group(ctx)
        wall_bg(ctx, 1.0, gy=DOOR_B + 20)
        op = P(t, W_(53, "door") - 0.3, W_(53, "first") + 0.2, eio)
        def inside(c):
            g = cairo.RadialGradient(DOOR_CX, DOOR_B - 180, 20, DOOR_CX, DOOR_B - 180, 420)
            g.add_color_stop_rgba(0, *AMBER2[:3], 0.7 * op); g.add_color_stop_rgba(1, *AMBER[:3], 0.15 * op)
            c.set_source(g); c.paint()
        if op > 0: glow(ctx, DOOR_CX, DOOR_B - 230, 480, AMBER, 0.3 * op)
        big_door(ctx, DOOR_CX, DOOR_B, 260, 450, t, 1.0, door=1.0, name=NAME, open_=op, inside=inside, lamp=0.8)
        wk = P(t, W_(53, "walk") - 0.6, W_(53, "walk"))
        if wk > 0:
            for k in range(4):
                ph_ = ((t - W_(53, "walk") + 0.6) / 2.4 + k * 0.25) % 1.0
                side = -1 if k % 2 == 0 else 1
                if k < 2:   # walking in: from the side to the doorway, getting smaller
                    x = mix(DOOR_CX + side * 700, DOOR_CX, eio(ph_)); sc_ = mix(80, 52, ph_); al = clamp(ph_ * 4) * (1 - clamp((ph_ - 0.85) / 0.15))
                else:       # walking out: from the doorway to the side, getting bigger
                    x = mix(DOOR_CX, DOOR_CX + side * 700, eio(ph_)); sc_ = mix(52, 80, ph_); al = clamp(ph_ * 6) * (1 - clamp((ph_ - 0.8) / 0.2))
                villager(ctx, x, DOOR_B + 10, sc_, (WHITE, WOMC, AMBER2, hexc("9FC2FF"))[k], al * wk, female=k in (1, 2), walk=1.0, ph=t * 7 + k, face=(-side if k < 2 else side))
        chip(ctx, "OPENING A DOOR IS THE FIRST STEP", 960, 280, P(t, W_(53, "Opening") - 0.2, W_(53, "Opening") + 0.3), col=WHITE, size=40, fill=0.9, tcol=INK)
        label(ctx, "REAL CHANGE: USING IT EVERY DAY", 960, 370, P(t, W_(53, "Real") - 0.3, W_(53, "Real")), 40, AMBER2, 3)
        ungroup(ctx, pa)
        ctx.restore()
ev(L(52) - 0.3, "riser", 0.4); ev(W_(53, "door") - 0.3, "latch", 0.5); ev(W_(53, "door") - 0.1, "hinge", 0.5); ev(W_(53, "Real") - 0.3, "chime", 0.45); ev(W_(53, "walk") - 0.4, "walk", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(53) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB (2025, 2026), Lok Sabha (Aug 2026), World Bank Global Findex. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "Pictures are examples. For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(53) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(53) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.6, scene_house, "dip", 0.8), (L(10) - 0.3, scene_q, "cut", 0.18), (L(12) - 0.6, scene_q1, "hinge", 1.2),
    (L(19) - 0.6, scene_q2a, "hinge", 1.2), (L(25) - 0.4, scene_num, "whip", 0.4), (L(32) - 0.6, scene_dbt, "focus", 0.9),
    (L(37) - 0.6, scene_q3, "hinge", 1.2), (L(46) - 0.4, scene_recap, "zoom", 0.6), (L(52) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The front door"), (L(10), "Three questions"), (L(12), "Why no account"),
            (L(19), "What Jan Dhan changed"), (L(32), "Money to the door"), (L(37), "What is still missing"),
            (L(46), "Recap"), (L(52), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(53) + 0.5, DUR + 1)]
QSPAN = [(L(12), L(19)), (L(19), L(37)), (L(37), L(46))]
QLAB = ("NO ACCOUNT", "WHAT CHANGED", "STILL MISSING")
TRACK_END = L(46)
TRACK_HIDE = [(L(12) - 0.6, L(13) + 0.2), (L(19) - 0.6, L(20) + 0.1), (L(37) - 0.6, L(38) + 0.1)]
LEAKS = [L(4) - 0.6, L(19) - 0.6, L(32) - 0.6, L(46) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(46), L(46) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "about"), W_(26, "fifty"), W_(34, "six"), W_(39, "fifteen")]
AUD = dict(drops=[L(1) - 0.3, L(7) - 0.4, W_(26, "fifty") - 0.5, W_(34, "six") - 0.5, W_(39, "fifteen") - 0.5],
           progB=[(L(12), L(19)), (L(37), L(46))], progC=L(46), intro=L(4),
           beat=[(L(13) + 0.4, L(19) - 0.4), (L(20), L(32) - 0.4), (L(33), L(37) - 0.4), (L(47), L(52) - 0.4)],
           bass0=L(4) + 0.4, take=L(52),
           arp=[(L(4) + 0.4, L(10) - 0.4), (L(26), L(31) - 0.4), (LE(53) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(47) + 0.2], outro=LE(53) + 0.9)
