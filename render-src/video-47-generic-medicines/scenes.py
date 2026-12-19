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
from obj29 import chemist, med_bottle, pill_strip
from objects import world_map, proj, ship
from obj47 import *
from obj47 import _r, SCx
SRC_P = "Source: PIB backgrounder on India's medicine industry (21 Mar 2026)"
SRC_L = "Source: Patents Act, 1970, and its 2005 amendment"
SRC_N = "As reported: ThePrint (23 Jun 2026), on a NITI Aayog report"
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


def shelf(ctx, y, a=1.0, x0=-200, x1=2200):
    """a wooden shop counter top"""
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*hexc("5A3A26")[:3], a); ctx.rectangle(x0, y, x1 - x0, 26); ctx.fill()
    ctx.set_source_rgba(*hexc("8A5C3C")[:3], a); ctx.rectangle(x0, y, x1 - x0, 6); ctx.fill()
    g = cairo.LinearGradient(0, y + 26, 0, y + 260)
    g.add_color_stop_rgba(0, *hexc("3A2618")[:3], a); g.add_color_stop_rgba(1, *hexc("3A2618")[:3], 0)
    ctx.set_source(g); ctx.rectangle(x0, y + 26, x1 - x0, 240); ctx.fill()


def price_card(ctx, s, x, y, a=1.0, col=AMBER, size=56, rot=-0.05):
    """a hanging price card with a string"""
    if a <= 0: return
    font(ctx, size, "Black"); w = rw(ctx, s) + size * 0.9; h = size * 1.5
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.move_to(0, -h / 2 - 50); ctx.line_to(0, -h / 2); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 12); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.arc(0, -h / 2 + 14, 6, 0, 6.283); ctx.fill()
    rtext(ctx, s, 0, size * 0.42, A_(INK, a), align="center")
    ctx.restore()


def coin_stack(ctx, x, base, n, a=1.0, r=30):
    for k in range(n):
        coin(ctx, x, base - r * 0.6 - k * r * 0.42, r, a)


def pill_heap(ctx, cx, base, w, h, p, a=1.0, t=0.0):
    """a heap of many small capsules, growing with p"""
    if a <= 0 or p <= 0: return
    cols = (AMBER, hexc("F4F6FA"), BLUE, CORAL, GREEN)
    n = int(140 * p)
    for k in range(n):
        u = _r(k, 3) * 2 - 1; v = _r(k, 4)
        hh = h * p * (1 - u * u) * v
        x = cx + u * w / 2; y = base - 12 - hh
        pill(ctx, x, y, 34, 15, cols[k % 5], a, _r(k, 5) * 3.1)


def risk_tabs(ctx, t, on, a=1.0):
    """three small tabs naming the risks; on = list of lit amounts"""
    if a <= 0: return
    labs = ("1  QUALITY", "2  SUPPLY", "3  VALUE")
    for k, s in enumerate(labs):
        x = 960 + (k - 1) * 300
        chip(ctx, s, x, 340, a, col=AMBER if on[k] > 0.5 else SLATE, size=24, fill=0.2 + 0.7 * on[k], tcol=INK if on[k] > 0.5 else WHITE)


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.06, 960, 560), (W_(0, "five") + 0.3, 1.0, 960, 540), (t1, 1.02, 960, 540),
                             (t2, 1.0, 960, 540), (LE(2) + 0.6, 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.8)
    a0 = 1 - P(t, t1 - 0.3, t1)
    if a0 > 0:
        group(ctx)
        ca = P(t, W_(0, "one") - 0.3, W_(0, "one"))
        odo(ctx, "1 IN 5", 960, 390, 150, AMBER2, P(t, W_(0, "one") - 0.2, W_(0, "five") + 0.2), ca)
        chip(ctx, "GENERIC MEDICINES SUPPLIED IN THE WORLD", 960, 470, P(t, W_(0, "generic") - 0.3, W_(0, "generic")), col=AMBER, size=30, fill=0.2)
        lit = P(t, W_(0, "world") - 0.4, W_(0, "world"))
        for k in range(5):
            pk = P(t, t0 + 0.2 + k * 0.15, t0 + 0.6 + k * 0.15, eback)
            if pk <= 0: continue
            x = 960 + (k - 2) * 230
            col = mixc(hexc("4A5A78"), ORANGE, lit) if k == 2 else hexc("4A5A78")
            ctx.save(); ctx.translate(x, 780); SC(ctx, clamp(pk, 0.01, 1.15)); ctx.translate(-x, -780)
            med_bottle(ctx, x, 780, 190, 1.0, col=col)
            ctx.restore()
        flag_circle(ctx, "in", 960, 560, 34, lit)
        ungroup(ctx, a0)
    a1 = P(t, t1 - 0.2, t1 + 0.2) * (1 - P(t, t2 - 0.3, t2 + 0.2))
    if a1 > 0:
        group(ctx)
        odo(ctx, "60%", 960, 390, 150, AMBER2, P(t, W_(1, "sixty") - 0.2, W_(1, "percent") + 0.2))
        chip(ctx, "OF THE VACCINES BOUGHT BY UNICEF", 960, 470, P(t, W_(1, "unicef") - 0.4, W_(1, "unicef")), col=AMBER, size=30, fill=0.2)
        lit = P(t, W_(1, "vaccines") - 0.3, W_(1, "unicef"))
        for k in range(10):
            pk = P(t, t1 + 0.1 + k * 0.07, t1 + 0.5 + k * 0.07, eback)
            if pk <= 0: continue
            x = 960 + (k - 4.5) * 120
            ctx.save(); ctx.translate(x, 790); SC(ctx, clamp(pk, 0.01, 1.15)); ctx.translate(-x, -790)
            vial(ctx, x, 790, 170, 1.0, col=BLUE, lit=clamp(lit * 10 - k) if k < 6 else 0.0)
            ctx.restore()
        font(ctx, 22, "Bold"); text(ctx, "UNICEF: THE UNITED NATIONS CHILDREN'S AGENCY", 960, 860, A_(MUTED, P(t, W_(1, "united") - 0.3, W_(1, "united"))), align="center", spacing=2)
        ungroup(ctx, a1)
    a2 = P(t, t2 - 0.2, t2 + 0.2)
    if a2 > 0:
        group(ctx)
        masala_tin(ctx, 760, 760, 260, 1.0, label="MASALA", lock=P(t, W_(2, "generic") - 0.2, W_(2, "generic") + 0.4), timer=None)
        big_pill(ctx, 1180, 640, 260, CAPA, 1.0, -0.4)
        ungroup(ctx, a2)
    ctx.restore()
    if a2 > 0:
        qchips(ctx, t, [("WHAT IS A GENERIC?", W_(2, "what")), ("HOW DID INDIA GET SO GOOD?", W_(2, "how")), ("WHAT ARE THE RISKS?", W_(2, "risks") - 0.3)], 300, a=a2)
    src_tag(ctx, SRC_P, P(t, t0 + 0.4, t0 + 0.9) * (1 - P(t, t2 - 0.3, t2)))
ev(0.25, "whoosh", 0.3)
for _k in range(5): ev(L(0) + 0.3 + _k * 0.15, "pop", 0.2)
ev(W_(0, "one") - 0.2, "counter", 0.4); ev(W_(0, "world") - 0.3, "chime", 0.35)
ev(L(1) - 0.2, "whoosh", 0.3); ev(W_(1, "sixty") - 0.2, "counter", 0.4)
for _k in range(10): ev(L(1) + 0.2 + _k * 0.07, "clink", 0.12)
ev(L(2) - 0.1, "tin", 0.4); ev(W_(2, "generic") - 0.1, "unlock", 0.35)
for _s in (W_(2, "what"), W_(2, "how"), W_(2, "risks") - 0.3): ev(_s - 0.1, "pop", 0.3)


# =========================================================== B  story: the masala tin (3-7)
def scene_story(ctx, t):
    T = [L(i) for i in range(3, 9)]
    tpub = W_(5, "public")
    ctx.save(); cam(ctx, t, [(T[0] - 0.6, 1.2, 760, 620), (W_(4, "only"), 1.08, 900, 580), (W_(5, "opens") + 0.3, 1.12, 760, 600),
                             (tpub + 0.4, 1.0, 960, 540), (T[4], 1.02, 960, 540), (LE(7), 1.05, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.2, warm=0.12)
    a_shop = 1 - P(t, W_(7, "medicines") - 0.4, W_(7, "medicines") + 0.2)
    if a_shop > 0:
        group(ctx)
        shelf(ctx, 800, 1.0)
        mv = P(t, tpub - 0.3, tpub + 0.5, eio)
        tx = mix(760, 330, mv); ts = mix(400, 300, mv)
        tin_in = P(t, W_(3, "masala") - 0.5, W_(3, "masala"), eback)
        lock_in = P(t, W_(3, "lock") - 0.3, W_(3, "lock"))
        timer = None
        if t > W_(4, "fixed") - 0.3:
            timer = 1 - clamp((t - W_(4, "fixed")) / max(0.5, W_(5, "runs") - W_(4, "fixed")))
        opn = P(t, W_(5, "opens") - 0.2, W_(5, "opens") + 0.3, eback)
        if tin_in > 0:
            ctx.save(); ctx.translate(tx, 800); SC(ctx, clamp(tin_in, 0.01, 1.1)); ctx.translate(-tx, -800)
            masala_tin(ctx, tx, 800, ts, 1.0, label="FAMOUS MASALA", sub="ONE SHOP ONLY", lid=0.6 * opn,
                       lock=(opn if lock_in > 0 else None) if lock_in > 0 else None, timer=timer if opn < 0.5 else None,
                       glow_=0.5 * (1 - mv))
            ctx.restore()
            if 0 < lock_in < 1:
                ctx.new_path(); ctx.set_source_rgba(*AMBER2[:3], 0.4 * (1 - lock_in)); ctx.arc(tx, 800 - ts * 0.88, 60 + 80 * lock_in, 0, 6.283); ctx.set_line_width(4); ctx.stroke()
        # the recipe: shown going in, then flying out
        rin = P(t, W_(4, "recipe") - 0.4, W_(4, "recipe") + 0.2) * (1 - P(t, W_(4, "so") - 0.2, W_(4, "so") + 0.3))
        if rin > 0:
            recipe_card(ctx, 520, 430 + (1 - rin) * 40, 240, 170, rin, rot=-0.08)
            chip(ctx, "YEARS TO GET THE RECIPE RIGHT", 520, 310, rin, col=SLATE, size=24, fill=0.6, tcol=WHITE)
        rout = P(t, tpub - 0.5, tpub + 0.3, eo3)
        if rout > 0:
            rx = mix(tx, 1100, rout); ry = mix(560, 360, rout)
            recipe_card(ctx, rx, ry, 240, 170, 1.0, rot=0.05 * math.sin(t * 2))
            chip(ctx, "THE RECIPE IS NOW PUBLIC", 1100, 250, P(t, tpub - 0.2, tpub + 0.2) * (1 - P(t, W_(5, "every") - 0.5, W_(5, "every") - 0.3)), col=GOOD, size=28, fill=0.9, tcol=INK)
        # only this shop + high price
        oa = P(t, W_(4, "only") - 0.3, W_(4, "only")) * (1 - P(t, W_(5, "then") - 0.3, W_(5, "then")))
        chip(ctx, "ONLY THIS SHOP MAY SELL IT", 1240, 330, oa, col=AMBER, size=28, fill=0.2)
        hp = P(t, W_(4, "high") - 0.3, W_(4, "high"), eback)
        fall = P(t, W_(6, "price") - 0.2, W_(6, "falls") + 0.3)
        if hp > 0 and fall < 1:
            px_ = mix(1240, 330, mv); py_ = mix(560, 400, mv)
            price_card(ctx, "₹500", px_, py_, hp * (1 - fall * 0.6), col=AMBER, size=60)
            if fall > 0: strike(ctx, px_ - 100, px_ + 100, py_ + 4, fall, CORAL, 8)
        if fall > 0:
            price_card(ctx, "₹100", 330, 400, P(t, W_(6, "falls") - 0.1, W_(6, "falls") + 0.3, eback), col=GOOD, size=60, rot=0.04)
        # kitchens light up, then each sells its own tin
        for k in range(6):
            x = 820 + k * 180
            kin = P(t, tpub + 0.1 + k * 0.12, tpub + 0.4 + k * 0.12, eback)
            if kin <= 0: continue
            klit = P(t, W_(5, "every") - 0.2 + k * 0.1, W_(5, "kitchen") + 0.3 + k * 0.1)
            ctx.save(); ctx.translate(x, 560); SC(ctx, clamp(kin, 0.01, 1.1)); ctx.translate(-x, -560)
            kitchen(ctx, x, 560, 120, 1.0, lit=klit, t=t)
            ctx.restore()
            sin_ = P(t, W_(6, "many") - 0.3 + k * 0.1, W_(6, "many") + k * 0.1, eback)
            if sin_ > 0:
                ctx.save(); ctx.translate(x, 800); SC(ctx, clamp(sin_, 0.01, 1.1)); ctx.translate(-x, -800)
                masala_tin(ctx, x, 800, 150, 1.0, label="MASALA", col=(SPICE, hexc("B5462F"), hexc("D2683A"), hexc("A63E2B"), SPICE2, hexc("C45A33"))[k])
                ctx.restore()
        chip(ctx, "EVERY KITCHEN MAY MAKE IT", 1100, 250, P(t, W_(5, "every") - 0.3, W_(5, "every")) * (1 - P(t, L(6) - 0.3, L(6))), col=AMBER, size=26, fill=0.2)
        chip(ctx, "MANY SELLERS, THE PRICE FALLS", 1100, 250, P(t, W_(6, "many") - 0.3, W_(6, "many")), col=GOOD, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, a_shop)
    # medicine: the lock has a name
    ma = P(t, W_(7, "medicines") - 0.3, W_(7, "medicines") + 0.3)
    if ma > 0:
        group(ctx)
        big_pill(ctx, 960, 600, 460, CAPA, 1.0, -0.3)
        lp = P(t, W_(7, "lock") - 0.3, W_(7, "lock"), eback)
        if lp > 0: lock_dial(ctx, 960, 470, 110 * clamp(lp, 0, 1.1), 0.0, timer=0.8, a=1.0)
        chip(ctx, "THE LOCK IS A PATENT", 960, 300, P(t, W_(7, "patent") - 0.3, W_(7, "patent")), col=AMBER, size=40, fill=0.95, tcol=INK)
        ungroup(ctx, ma)
    ctx.restore()
    example_tag(ctx, P(t, T[0], T[0] + 0.4) * (1 - P(t, W_(7, "medicines") - 0.3, W_(7, "medicines"))))
ev(L(3) - 0.2, "rush", 0.25); ev(W_(3, "masala") - 0.3, "tin", 0.5); ev(W_(3, "lock") - 0.2, "lidclank", 0.4)
ev(W_(4, "recipe") - 0.3, "paper", 0.3); ev(W_(4, "fixed") - 0.1, "clocktick", 0.3); ev(W_(4, "high") - 0.2, "register", 0.35)
ev(W_(5, "runs") - 0.1, "ding", 0.4); ev(W_(5, "opens") - 0.15, "unlock", 0.5); ev(W_(5, "public") - 0.4, "whoosh", 0.35)
for _k in range(6): ev(W_(5, "every") - 0.2 + _k * 0.1, "pop", 0.15)
for _k in range(6): ev(W_(6, "many") - 0.3 + _k * 0.1, "tin", 0.15)
ev(W_(6, "falls") - 0.2, "slide", 0.35); ev(W_(7, "medicines") - 0.3, "whoosh", 0.3); ev(W_(7, "lock") - 0.2, "lidclank", 0.4)
ev(W_(7, "patent") - 0.2, "stamp", 0.4)


# =========================================================== C  three questions (8-9)
def scene_q(ctx, t):
    t0 = L(8)
    stage(ctx, 1.0, 0, grid=0.4)
    headline(ctx, "So, three questions", 300, t, t0, 64, WHITE, hi={2})
    items = (("What is a generic medicine?", "pill", W_(9, "what")), ("How did India get so good at it?", "factory", W_(9, "how")),
             ("What are the risks?", "risk", W_(9, "risks") - 0.3))
    for k, (s, kind, tk) in enumerate(items):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 520
        ctx.save(); ctx.translate(x, 600); SC(ctx, clamp(p, 0, 1.2)); ctx.translate(-x, -600)
        panel(ctx, x - 230, 420, 460, 360, 1.0)
        font(ctx, 22, "Bold"); text(ctx, f"QUESTION {k + 1}", x, 470, A_(AMBER2, 1.0), align="center", spacing=6)
        if kind == "pill":
            big_pill(ctx, x - 40, 600, 150, CAPA, 1.0, -0.4); lock_dial(ctx, x + 80, 570, 44, 1.0)
        elif kind == "factory": factory(ctx, x, 660, 52, 1.0, t, 1.0, 0.6)
        else: warn_tri(ctx, x, 590, 90, AMBER, 1.0)
        font(ctx, 26, "Bold"); lines_in(ctx, s, x, 720, 380, 34, WHITE)
        ctx.restore()
ev(L(8) - 0.1, "whoosh", 0.3)
for _s in (W_(9, "what"), W_(9, "how"), W_(9, "risks") - 0.3): ev(_s - 0.3, "panelclick", 0.4)


# =========================================================== D  what a generic is (10-15)
def scene_what(ctx, t):
    T = [L(i) for i in range(10, 17)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (W_(11, "twenty") + 0.3, 1.04, 1060, 540), (T[2], 1.0, 960, 540),
                             (T[3], 1.03, 960, 560), (T[4], 1.0, 960, 540), (T[5], 1.02, 960, 540), (LE(15), 1.05, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    ctx.restore()
    q_heading(ctx, t, T[0], T[1] - 0.2, 1, "What a generic medicine is")
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (W_(11, "twenty") + 0.3, 1.04, 1060, 540), (T[2], 1.0, 960, 540),
                             (T[3], 1.03, 960, 560), (T[4], 1.0, 960, 540), (T[5], 1.02, 960, 540), (LE(15), 1.05, 960, 560)], wob=0.35)
    tend = W_(13, "ends")
    # --- part 1: the patent bar, research and failed trials (11-13)
    a1 = P(t, T[1] - 0.2, T[1] + 0.3) * (1 - P(t, W_(13, "other") - 0.3, W_(13, "other") + 0.2))
    if a1 > 0:
        group(ctx)
        fl = P(t, W_(11, "invents") - 0.4, W_(11, "invents"), eback)
        flask(ctx, 300, 640, 200 * clamp(fl, 0.01, 1.1), 1.0, TEAL, 0.6)
        rise = P(t, W_(11, "new") - 0.2, W_(11, "medicine") + 0.3, eo3)
        if rise > 0: big_pill(ctx, 300, mix(560, 370, rise), 140, CAPA, rise, -0.4)
        label(ctx, "A NEW MEDICINE", 300, 720, P(t, W_(11, "medicine") - 0.2, W_(11, "medicine") + 0.2), size=26, col=AMBER2)
        done = P(t, tend - 0.2, tend + 0.3)
        lk = P(t, W_(11, "patent") - 0.3, W_(11, "patent"), eback)
        if lk > 0: lock_dial(ctx, 380, 330, 46 * clamp(lk, 0.01, 1.1), done, a=1.0)
        ba = P(t, W_(11, "patent") - 0.2, W_(11, "patent") + 0.3)
        fillp = clamp((t - W_(11, "lasts")) / max(0.5, tend - W_(11, "lasts")))
        patent_bar(ctx, 560, 560, 1080, fillp * ba, ba, done)
        label(ctx, "PATENT: 20 YEARS FROM THE DAY IT IS FILED", 1100, 490, P(t, W_(11, "twenty") - 0.3, W_(11, "twenty")), size=28, col=WHITE)
        chip(ctx, "NO ONE ELSE MAY SELL IT", 900, 700, P(t, W_(12, "no") - 0.3, W_(12, "no")) * (1 - done), col=CORAL, size=26, fill=0.2)
        chip(ctx, "HIGH PRICE PAYS FOR RESEARCH", 1340, 700, P(t, W_(12, "high") - 0.3, W_(12, "high")) * (1 - done), col=AMBER, size=26, fill=0.2)
        fa = P(t, W_(12, "research") - 0.4, W_(12, "research")) * (1 - done)
        if fa > 0:
            for k in range(7):
                x = 640 + k * 150
                fail = P(t, W_(12, "failed") - 0.3 + k * 0.08, W_(12, "failed") + 0.1 + k * 0.08) if k != 3 else 0.0
                flask(ctx, x, 860, 100, fa, TEAL if k == 3 else BLUE, 0.5, fail)
        chip(ctx, "THE PATENT ENDS: THE LOCK OPENS", 1100, 700, done, col=GOOD, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, a1)
    # --- part 2: original and generic (13-14)
    a2 = P(t, W_(13, "other") - 0.2, W_(13, "other") + 0.3) * (1 - P(t, T[5] - 0.3, T[5] + 0.1))
    if a2 > 0:
        group(ctx)
        pl = P(t, W_(13, "other") - 0.2, W_(13, "other") + 0.3, eback)
        big_pill(ctx, 620, 520, 240 * clamp(pl, 0.01, 1.1), CAPA, 1.0, -0.35)
        label(ctx, "ORIGINAL", 620, 680, pl, size=30, col=AMBER2)
        gp = P(t, W_(13, "same") - 0.3, W_(13, "same") + 0.2, eback)
        if gp > 0:
            big_pill(ctx, 1300, 520, 240 * clamp(gp, 0.01, 1.1), BLUE, 1.0, -0.35)
            label(ctx, "GENERIC", 1300, 680, P(t, W_(14, "generic") - 0.3, W_(14, "generic")), size=30, col=hexc("9DB9F5"))
        eq = P(t, W_(13, "active") - 0.3, W_(13, "active"))
        if eq > 0:
            font(ctx, 110, "Black"); text(ctx, "=", 960, 560, A_(WHITE, eq), align="center")
        chip(ctx, "SAME ACTIVE INGREDIENT", 760, 320, eq, col=WHITE, size=26, fill=0.12, tcol=WHITE)
        chip(ctx, "SAME STRENGTH", 1180, 320, P(t, W_(13, "strength") - 0.3, W_(13, "strength")), col=WHITE, size=26, fill=0.12, tcol=WHITE)
        chip(ctx, "MUST WORK IN THE SAME WAY", 960, 400, P(t, W_(14, "work") - 0.3, W_(14, "work")), col=GOOD, size=26, fill=0.2)
        cs = P(t, W_(14, "far") - 0.4, W_(14, "far") + 0.2)
        if cs > 0:
            for k in range(9): coin(ctx, 620 + (k % 3 - 1) * 64, 820 - (k // 3) * 30, 26, clamp(cs * 9 - k))
            for k in range(2): coin(ctx, 1300 + (k - 0.5) * 64, 820, 26, clamp(cs * 9 - k))
        chip(ctx, "THE RESEARCH IS ALREADY PAID FOR", 1300, 760 - 20, P(t, W_(14, "research") - 0.3, W_(14, "research")), col=AMBER, size=24, fill=0.9, tcol=INK)
        ungroup(ctx, a2)
    # --- part 3: many sellers push the price down (15)
    a3 = P(t, T[5] - 0.2, T[5] + 0.3)
    if a3 > 0:
        group(ctx)
        cols = (BLUE, GOOD, CORAL, TEAL, hexc("B48CF0"), ORANGE)
        for k in range(6):
            x = 520 + k * 170
            bp = P(t, W_(15, "many") - 0.3 + k * 0.1, W_(15, "many") + k * 0.1, eback)
            if bp <= 0: continue
            ctx.save(); ctx.translate(x, 840); SC(ctx, clamp(bp, 0.01, 1.1)); ctx.translate(-x, -840)
            med_bottle(ctx, x, 840, 150, 1.0, col=cols[k]); ctx.restore()
        lp = P(t, W_(15, "competition") - 0.3, W_(15, "down") + 0.4)
        if lp > 0:
            pts = [(480, 420), (700, 440), (860, 520), (1020, 580), (1200, 620), (1400, 640)]
            route(ctx, pts, lp, CORAL, 1.0, lw=8)
            label(ctx, "PRICE", 440, 400, lp, size=26, col=CORAL, align="right")
        chip(ctx, "COMPETITION PUSHES THE PRICE DOWN", 960, 330, P(t, W_(15, "competition") - 0.3, W_(15, "competition")), col=AMBER, size=30, fill=0.9, tcol=INK)
        mt = P(t, W_(15, "masala") - 0.4, W_(15, "masala"), eback)
        if mt > 0:
            masala_tin(ctx, 1640, 680, 200 * clamp(mt, 0.01, 1.1), 1.0, label="MASALA", lock=1.0)
            label(ctx, "JUST LIKE THE MASALA", 1640, 740, mt, size=22, col=MUTED)
        ungroup(ctx, a3)
    ctx.restore()
    src_tag(ctx, SRC_L, P(t, W_(11, "twenty") - 0.3, W_(11, "twenty")) * (1 - P(t, W_(13, "other") - 0.3, W_(13, "other"))))
ev(L(10) - 0.1, "whoosh", 0.3); ev(W_(11, "invents") - 0.3, "bubbles", 0.3); ev(W_(11, "patent") - 0.2, "lidclank", 0.4)
ev(W_(11, "lasts") - 0.1, "clocktick", 0.3); ev(W_(12, "no") - 0.2, "error", 0.25)
for _k in range(6): ev(W_(12, "failed") - 0.2 + _k * 0.09, "cross", 0.12)
ev(W_(13, "ends") - 0.15, "unlock", 0.5); ev(W_(13, "other") - 0.2, "whoosh", 0.3); ev(W_(13, "same") - 0.2, "pillpop", 0.4)
ev(W_(13, "active") - 0.2, "ding", 0.3); ev(W_(14, "far") - 0.3, "coins", 0.35); ev(W_(14, "research") - 0.2, "chime", 0.3)
for _k in range(6): ev(W_(15, "many") - 0.3 + _k * 0.1, "pop", 0.15)
ev(W_(15, "competition") - 0.2, "slide", 0.35); ev(W_(15, "masala") - 0.3, "tin", 0.3)


# =========================================================== E  how India got so good (16-27)
def scene_how(ctx, t):
    T = [L(i) for i in range(16, 29)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[2], 1.03, 1060, 540), (T[3], 1.0, 960, 540),
                             (T[4], 1.04, 1060, 560), (T[5], 1.0, 960, 540), (T[7], 1.02, 960, 540), (T[8], 1.0, 960, 540),
                             (T[9], 1.03, 960, 560), (T[10], 1.0, 960, 540), (T[11], 1.0, 960, 540), (LE(27), 1.05, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    ctx.restore()
    q_heading(ctx, t, T[0], T[1] - 0.2, 2, "How India got so good at it")
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[2], 1.03, 1060, 540), (T[3], 1.0, 960, 540),
                             (T[4], 1.04, 1060, 560), (T[5], 1.0, 960, 540), (T[7], 1.02, 960, 540), (T[8], 1.0, 960, 540),
                             (T[9], 1.03, 960, 560), (T[10], 1.0, 960, 540), (T[11], 1.0, 960, 540), (LE(27), 1.05, 960, 560)], wob=0.35)
    # --- A/B/C/D: the law, two methods, 2005, decades of practice (17-20)
    aA = P(t, T[1] - 0.2, T[1] + 0.3) * (1 - P(t, T[5] - 0.3, T[5] + 0.1))
    if aA > 0:
        group(ctx)
        bk = P(t, W_(17, "patents") - 0.4, W_(17, "patents"), eback)
        if bk > 0:
            ctx.save(); ctx.translate(330, 560); SC(ctx, clamp(bk, 0.01, 1.1)); ctx.translate(-330, -560)
            law_book(ctx, 330, 560, 340, 1.0); ctx.restore()
        stamp(ctx, "2005", 330, 470, t, W_(19, "two") - 0.1, size=72, col=AMBER2, rot=-0.1)
        label(ctx, "PATENTED AGAIN", 330, 790, P(t, W_(19, "two") + 0.2, W_(19, "two") + 0.6), size=24, col=AMBER2)
        # part A: medicine not patentable, method was
        pa = P(t, W_(17, "medicine") - 0.3, W_(17, "medicine")) * (1 - P(t, L(18) - 0.2, L(18) + 0.2))
        if pa > 0:
            big_pill(ctx, 900, 520, 200, CAPA, pa, -0.35)
            label(ctx, "THE MEDICINE ITSELF", 900, 650, pa, size=24, col=WHITE)
            cross_mark(ctx, 900, 520, 70, P(t, W_(17, "not") - 0.2, W_(17, "not") + 0.2))
            label(ctx, "COULD NOT BE PATENTED", 900, 700, P(t, W_(17, "not") - 0.2, W_(17, "not") + 0.2) * pa, size=22, col=CORAL)
            ma = P(t, W_(17, "method") - 0.3, W_(17, "method")) * pa
            if ma > 0:
                route(ctx, [(1250, 600), (1330, 460), (1450, 620), (1560, 470), (1650, 540)], ma, AMBER, ma, lw=8)
                lock_dial(ctx, 1450, 420, 46, 0.0, a=ma)
                label(ctx, "ONLY THE METHOD OF MAKING IT", 1450, 700, ma, size=22, col=AMBER2)
        # part B: same medicine, a different method
        pb = P(t, L(18) - 0.2, L(18) + 0.3) * (1 - P(t, W_(20, "decades") - 0.3, W_(20, "decades")))
        if pb > 0:
            group(ctx)
            ctx.new_path(); ctx.set_source_rgba(*SLATE[:3], 1); ctx.arc(720, 560, 34, 0, 6.283); ctx.fill()
            label(ctx, "START", 720, 630, 1.0, size=20, col=MUTED)
            route(ctx, [(760, 540), (900, 400), (1100, 380), (1300, 420), (1440, 520)], 1.0, AMBER, 0.8, lw=8)
            lock_dial(ctx, 1100, 330, 40, 0.0, a=1.0)
            label(ctx, "THE INVENTOR'S METHOD", 1100, 290, 1.0, size=20, col=AMBER2)
            dm = P(t, W_(18, "different") - 0.5, W_(18, "methods") + 0.4)
            route(ctx, [(760, 590), (880, 720), (1060, 760), (1200, 680), (1300, 740), (1440, 600)], dm, GOOD, 1.0, lw=8)
            label(ctx, "A DIFFERENT METHOD", 1060, 820, dm, size=22, col=GOOD)
            big_pill(ctx, 1540, 560, 170, CAPA, 1.0, -0.35)
            label(ctx, "THE SAME MEDICINE", 1560, 680, P(t, W_(18, "same") - 0.3, W_(18, "same")), size=22, col=WHITE)
            chip(ctx, "SOLD CHEAPLY", 1560, 440, P(t, W_(18, "cheaply") - 0.3, W_(18, "cheaply")), col=GOOD, size=26, fill=0.9, tcol=INK)
            chip(ctx, "TO MEET WORLD TRADE RULES", 1100, 470, P(t, W_(19, "world") - 0.3, W_(19, "world")), col=SLATE, size=24, fill=0.7, tcol=WHITE)
            ungroup(ctx, pb)
        # part D: decades of practice
        pd = P(t, W_(20, "decades") - 0.3, W_(20, "decades") + 0.2)
        if pd > 0:
            gr = P(t, W_(20, "decades") - 0.2, W_(20, "large") + 0.4, eio)
            for k in range(3):
                fx_ = 900 + k * 300
                fa = P(t, W_(20, "decades") - 0.2 + k * 0.35, W_(20, "decades") + 0.2 + k * 0.35, eback)
                if fa > 0: factory(ctx, fx_, 720, (40 + 26 * gr) * clamp(fa, 0.01, 1.1), pd, t, 1.0, gr)
            chip(ctx, "DECADES OF PRACTICE", 1200, 330, pd, col=AMBER, size=28, fill=0.2)
            chip(ctx, "LOW COST, VERY LARGE SCALE", 1200, 400, P(t, W_(20, "low") - 0.3, W_(20, "low")), col=GOOD, size=26, fill=0.9, tcol=INK)
        ungroup(ctx, aA)
    # --- E: third by volume, eleventh by value (21-22)
    aE = P(t, T[5] - 0.2, T[5] + 0.3) * (1 - P(t, T[7] - 0.3, T[7] + 0.1))
    if aE > 0:
        group(ctx)
        hv = P(t, W_(21, "volume") - 0.6, W_(21, "volume") + 0.6)
        pill_heap(ctx, 600, 820, 520, 300, hv, 1.0, t)
        odo(ctx, "3RD", 600, 400, 110, AMBER2, P(t, W_(21, "third") - 0.2, W_(21, "third") + 0.3))
        label(ctx, "BY VOLUME", 600, 460, P(t, W_(21, "volume") - 0.3, W_(21, "volume")), size=28, col=WHITE)
        cv = P(t, W_(21, "value") - 0.4, W_(21, "value") + 0.3)
        if cv > 0: coin_stack(ctx, 1320, 820, int(1 + 4 * cv), 1.0, 34)
        odo(ctx, "11TH", 1320, 400, 110, hexc("9DB9F5"), P(t, W_(21, "eleventh") - 0.2, W_(21, "eleventh") + 0.3))
        label(ctx, "BY VALUE", 1320, 460, P(t, W_(21, "value") - 0.3, W_(21, "value")), size=28, col=WHITE)
        chip(ctx, "A LOT OF MEDICINE, MOSTLY CHEAP MEDICINE", 960, 235, P(t, W_(22, "lot") - 0.3, W_(22, "lot")), col=AMBER, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, aE)
    # --- F: measles vaccine (23)
    aF = P(t, T[7] - 0.2, T[7] + 0.3) * (1 - P(t, T[8] - 0.3, T[8] + 0.1))
    if aF > 0:
        group(ctx)
        odo(ctx, "90%", 960, 420, 140, AMBER2, P(t, W_(23, "ninety") - 0.2, W_(23, "percent") + 0.2))
        chip(ctx, "OF THE MEASLES VACCINE BOUGHT BY THE WHO", 960, 500, P(t, W_(23, "measles") - 0.3, W_(23, "measles")), col=AMBER, size=28, fill=0.2)
        lit = P(t, W_(23, "measles") - 0.3, W_(23, "world"))
        for k in range(10):
            x = 960 + (k - 4.5) * 120
            pk = P(t, T[7] + 0.1 + k * 0.06, T[7] + 0.5 + k * 0.06, eback)
            if pk <= 0: continue
            ctx.save(); ctx.translate(x, 820); SC(ctx, clamp(pk, 0.01, 1.1)); ctx.translate(-x, -820)
            vial(ctx, x, 820, 170, 1.0, col=CORAL, lit=clamp(lit * 10 - k) if k < 9 else 0.0); ctx.restore()
        font(ctx, 22, "Bold"); text(ctx, "WHO: THE WORLD HEALTH ORGANIZATION", 960, 870, A_(MUTED, P(t, W_(23, "world") - 0.3, W_(23, "world"))), align="center", spacing=2)
        ungroup(ctx, aF)
    # --- G: companies and factories (24)
    aG = P(t, T[8] - 0.2, T[8] + 0.3) * (1 - P(t, T[9] - 0.3, T[9] + 0.1))
    if aG > 0:
        group(ctx)
        odo(ctx, "3,000+", 620, 440, 120, AMBER2, P(t, W_(24, "three") - 0.2, W_(24, "thousand") + 0.3))
        label(ctx, "DRUG COMPANIES", 620, 510, P(t, W_(24, "drug") - 0.3, W_(24, "drug")), size=30, col=WHITE)
        odo(ctx, "10,500", 1300, 440, 120, AMBER2, P(t, W_(24, "ten") - 0.2, W_(24, "hundred") + 0.3))
        label(ctx, "FACTORIES", 1300, 510, P(t, W_(24, "factories") - 0.3, W_(24, "factories")), size=30, col=WHITE)
        for k in range(10):
            fa = P(t, W_(24, "ten") - 0.2 + k * 0.12, W_(24, "ten") + 0.2 + k * 0.12, eback)
            if fa > 0: factory(ctx, 1040 + (k % 5) * 130, 690 + (k // 5) * 120, 22 * clamp(fa, 0.01, 1.1), 1.0, t, 0.6, 0.5)
        for k in range(10):
            fa = P(t, W_(24, "three") - 0.2 + k * 0.1, W_(24, "three") + 0.2 + k * 0.1, eback)
            if fa > 0:
                ctx.new_path(); ctx.set_source_rgba(*hexc("4A6491")[:3], clamp(fa)); rrect(ctx, 380 + (k % 5) * 100, 610 + (k // 5) * 120, 70, 80, 8); ctx.fill()
                ctx.set_source_rgba(*AMBER2[:3], 0.7 * clamp(fa)); ctx.rectangle(395 + (k % 5) * 100, 630 + (k // 5) * 120, 40, 8); ctx.fill()
        ungroup(ctx, aG)
    # --- H: exports (25)
    aH = P(t, T[9] - 0.2, T[9] + 0.3) * (1 - P(t, T[10] - 0.3, T[10] + 0.1))
    if aH > 0:
        group(ctx)
        k_ = 390 / 30.5
        b1 = P(t, W_(25, "one") - 0.2, W_(25, "one") + 0.6)
        bar(ctx, 700, 830, 220, 1.9 * k_ * b1, hexc("5B7BB5"), 1.0)
        odo(ctx, "$1.9 BN", 700, 830 - 1.9 * k_ - 40, 56, WHITE, P(t, W_(25, "one") - 0.2, W_(25, "billion") + 0.2))
        label(ctx, "2000-01", 700, 880, b1, size=26, col=MUTED)
        b2 = P(t, W_(25, "thirty") - 0.3, W_(25, "thirty") + 1.0, eio)
        bar(ctx, 1220, 830, 220, 30.5 * k_ * b2, AMBER, 1.0)
        odo(ctx, "$30.5 BN", 1220, 830 - 30.5 * k_ * b2 - 40, 64, AMBER2, P(t, W_(25, "thirty") - 0.2, W_(25, "billion", 1) + 0.2))
        label(ctx, "2024-25", 1220, 880, b2, size=26, col=MUTED)
        label(ctx, "MEDICINE EXPORTS, US DOLLARS", 960, 300, P(t, T[9] - 0.2, T[9] + 0.3), size=26, col=WHITE)
        ungroup(ctx, aH)
    # --- I: world map (26)
    aI = P(t, T[10] - 0.2, T[10] + 0.3) * (1 - P(t, T[11] - 0.3, T[11] + 0.1))
    if aI > 0:
        group(ctx)
        hp = P(t, W_(26, "strict") - 0.3, W_(26, "united") + 0.3)
        eu = ("250", "276", "380", "724", "620", "528", "56", "40", "752", "208", "246", "578", "616", "203", "348", "642", "300", "372", "826", "756", "100", "703", "705", "191", "440", "428", "233", "442", "470")
        hi = {"356": 1.0, "840": (hp, GOOD)}
        for c in eu: hi[c] = (hp, GOOD)
        world_map(ctx, hi, 1.0, x0=160, y0=250, w=1600)
        ix, iy = proj(78, 22, x0=160, y0=250, w=1600)
        dests = [(-100, 40), (10, 50), (-50, -10), (30, 0), (115, -25), (100, 15), (45, 25), (-75, 5), (20, -28), (135, 35), (-3, 7), (60, 45)]
        for k, (lo, la) in enumerate(dests):
            dx, dy = proj(lo, la, x0=160, y0=250, w=1600)
            ap = P(t, W_(26, "sold") - 0.2 + k * 0.1, W_(26, "sold") + 0.5 + k * 0.1)
            if ap > 0: arrow(ctx, ix, iy, dx, dy, ap, AMBER, lw=3, head=10, curve=0.25)
        chip(ctx, "191 COUNTRIES", 960, 330, P(t, W_(26, "hundred") - 0.3, W_(26, "countries")), col=AMBER, size=32, fill=0.95, tcol=INK)
        chip(ctx, "ABOUT HALF TO STRICT MARKETS, SUCH AS THE US AND EUROPE", 960, 860, hp, col=GOOD, size=24, fill=0.9, tcol=INK)
        ungroup(ctx, aI)
    # --- J: Jan Aushadhi (27)
    aJ = P(t, T[11] - 0.2, T[11] + 0.3)
    if aJ > 0:
        group(ctx)
        for k in range(3):
            cp = P(t, T[11] + 0.1 + k * 0.2, T[11] + 0.5 + k * 0.2, eback)
            if cp > 0:
                x = 480 + k * 260
                ctx.save(); ctx.translate(x, 820); SC(ctx, clamp(cp, 0.01, 1.1)); ctx.translate(-x, -820)
                chemist(ctx, x, 820, 220 if k == 1 else 170, 1.0, t); ctx.restore()
        odo(ctx, "18,600+", 1380, 560, 120, AMBER2, P(t, W_(27, "eighteen") - 0.2, W_(27, "hundred") + 0.3))
        label(ctx, "JAN AUSHADHI STORES", 1380, 630, P(t, W_(27, "jan") - 0.3, W_(27, "jan")), size=30, col=WHITE)
        chip(ctx, "GENERIC MEDICINES AT LOW PRICES", 1380, 720, P(t, W_(27, "low") - 0.3, W_(27, "low")), col=GOOD, size=26, fill=0.9, tcol=INK)
        ungroup(ctx, aJ)
    ctx.restore()
    src_tag(ctx, SRC_L, P(t, T[1], T[1] + 0.4) * (1 - P(t, T[5] - 0.3, T[5])))
    src_tag(ctx, SRC_P, P(t, T[5], T[5] + 0.4))
ev(L(16) - 0.1, "whoosh", 0.3); ev(W_(17, "patents") - 0.3, "pageturn", 0.4); ev(W_(17, "not") - 0.2, "cross", 0.35)
ev(W_(17, "method") - 0.2, "lidclank", 0.3); ev(L(18) - 0.1, "whoosh", 0.25); ev(W_(18, "different") - 0.3, "draw", 0.35)
ev(W_(18, "cheaply") - 0.2, "register", 0.3); ev(W_(19, "two") - 0.1, "stamp", 0.5); SHAKE.append((W_(19, "two") + 0.05, 0.5))
ev(W_(20, "decades") - 0.2, "build", 0.3); ev(W_(20, "large") - 0.2, "hum", 0.25)
ev(L(21) - 0.1, "whoosh", 0.3); ev(W_(21, "volume") - 0.6, "rattle", 0.4); ev(W_(21, "third") - 0.2, "counter", 0.35)
ev(W_(21, "value") - 0.3, "coins", 0.3); ev(W_(21, "eleventh") - 0.2, "counter", 0.35); ev(W_(22, "lot") - 0.2, "pop", 0.3)
ev(L(23) - 0.1, "whoosh", 0.3); ev(W_(23, "ninety") - 0.2, "counter", 0.4)
for _k in range(10): ev(L(23) + 0.2 + _k * 0.06, "clink", 0.1)
ev(L(24) - 0.1, "whoosh", 0.3); ev(W_(24, "three") - 0.2, "counter", 0.35); ev(W_(24, "ten") - 0.2, "counter", 0.35)
ev(L(25) - 0.1, "whoosh", 0.3); ev(W_(25, "one") - 0.2, "rise", 0.25); ev(W_(25, "thirty") - 0.3, "riser", 0.4); ev(W_(25, "thirty") + 0.8, "impact", 0.35)
ev(L(26) - 0.1, "whoosh", 0.3); ev(W_(26, "sold") - 0.2, "plane", 0.3); ev(W_(26, "strict") - 0.2, "chime", 0.3)
ev(L(27) - 0.1, "whoosh", 0.3); ev(W_(27, "eighteen") - 0.2, "counter", 0.35); ev(W_(27, "low") - 0.2, "register", 0.3)


# =========================================================== F  the risks (28-37)
def scene_risk(ctx, t):
    T = [L(i) for i in range(28, 39)]
    keys = [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (W_(29, "mistake"), 1.04, 1000, 560), (T[2], 1.0, 960, 540),
            (T[3], 1.02, 960, 540), (T[4], 1.03, 960, 560), (T[5], 1.0, 960, 540), (T[7], 1.02, 960, 540), (T[8], 1.0, 960, 540),
            (T[9], 1.03, 960, 560), (LE(37), 1.0, 960, 540)]
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    ctx.restore()
    q_heading(ctx, t, T[0], T[1] - 0.2, 3, "What the risks are")
    on = [P(t, W_(29, "quality") - 0.3, W_(29, "quality")) * (1 - P(t, T[3] - 0.3, T[3])),
          P(t, W_(31, "supply") - 0.3, W_(31, "supply")) * (1 - P(t, T[7] - 0.3, T[7])),
          P(t, W_(35, "third") - 0.3, W_(35, "third"))]
    ctx.save(); cam(ctx, t, keys, wob=0.35)
    # --- A: quality (29-30)
    aA = P(t, T[1] - 0.2, T[1] + 0.3) * (1 - P(t, T[3] - 0.3, T[3] + 0.1))
    if aA > 0:
        group(ctx)
        fp = P(t, W_(29, "factory") - 0.4, W_(29, "factory"), eback)
        if fp > 0: factory(ctx, 470, 700, 80 * clamp(fp, 0.01, 1.1), 1.0, t, 1.0, 0.5)
        mk = W_(29, "mistake")
        for k in range(8):
            y = 430 + k * 62; x = 1500 + (k % 2) * 90
            lp = P(t, W_(29, "many") - 0.3 + k * 0.06, W_(29, "many") + 0.3 + k * 0.06)
            if lp <= 0: continue
            route(ctx, [(680, 580), (x - 30, y)], lp, hexc("3D5A88"), 1.0, lw=3)
            red = P(t, mk + 0.2 + k * 0.08, mk + 0.6 + k * 0.08)
            ctx.new_path(); ctx.set_source_rgba(*mixc(hexc("5B8DEF"), CORAL, red)[:3], lp); ctx.arc(x, y, 18, 0, 6.283); ctx.fill()
            mp = clamp((t - mk - 0.1 - k * 0.05) / 0.6)
            if 0 < mp < 1:
                ctx.new_path(); ctx.set_source_rgba(*CORAL[:3], 1); ctx.arc(mix(680, x - 30, mp), mix(580, y, mp), 9, 0, 6.283); ctx.fill()
        label(ctx, "ONE FACTORY", 470, 800, fp, size=24, col=WHITE)
        label(ctx, "MANY COUNTRIES", 1540, 950 - 60, P(t, W_(29, "countries") - 0.3, W_(29, "countries")), size=22, col=MUTED)
        chip(ctx, "ONE MISTAKE CAN TRAVEL VERY FAR", 1080, 420, P(t, mk - 0.3, mk), col=CORAL, size=26, fill=0.9, tcol=INK)
        ins = P(t, W_(30, "inspect") - 0.4, W_(30, "inspect") + 0.6)
        if ins > 0:
            magnifier(ctx, mix(300, 520, ins), 560 + 20 * math.sin(t * 2), 70, clamp(ins * 3))
            chip(ctx, "REGULATORS INSPECT FACTORIES", 470, 440, clamp(ins * 3) * (1 - P(t, W_(30, "warned") - 0.3, W_(30, "warned"))), col=SLATE, size=24, fill=0.7, tcol=WHITE)
        stamp(ctx, "WARNED", 470, 450, t, W_(30, "warned") - 0.1, size=52, col=AMBER2, rot=-0.08)
        chip(ctx, "OR STOPPED FROM SELLING", 1080, 500, P(t, W_(30, "stopped") - 0.3, W_(30, "stopped")), col=CORAL, size=26, fill=0.2)
        ungroup(ctx, aA)
    # --- B: supply (31-32)
    aB = P(t, T[3] - 0.2, T[3] + 0.3) * (1 - P(t, T[5] - 0.3, T[5] + 0.1))
    if aB > 0:
        group(ctx)
        part2 = P(t, L(32) - 0.3, L(32) + 0.2)
        if part2 < 1:
            group(ctx)
            ctx.new_path(); ctx.set_source_rgba(*hexc("10264A")[:3], 1); ctx.rectangle(-300, 760, W + 600, 300); ctx.fill()
            sp = P(t, W_(31, "raw") - 0.6, W_(31, "abroad") + 0.4, eo3)
            ship(ctx, mix(1500, 900, sp), 770, 0.5, 1.0)
            for k in range(4):
                spice_sack(ctx, mix(1640, 1040, sp) + k * 70, 720, 70, 1.0, label=None)
            factory(ctx, 380, 720, 70, 1.0, t, 1.0, 0.4)
            label(ctx, "INDIAN FACTORIES", 380, 800, 1.0, size=24, col=WHITE)
            chip(ctx, "RAW INGREDIENTS FROM ABROAD", 1200, 470, P(t, W_(31, "raw") - 0.3, W_(31, "raw")), col=AMBER, size=26, fill=0.2)
            ungroup(ctx, 1 - part2)
        if part2 > 0:
            group(ctx)
            spice_sack(ctx, 400, 720, 220, 1.0, label="ONE SUPPLIER")
            stp = P(t, W_(32, "stops") - 0.2, W_(32, "stops") + 0.3)
            gate_pipe(ctx, 540, 1260, 640, stp, 1.0, t)
            kitchen(ctx, 1440, 760, 220, 1.0, lit=1 - stp, t=t)
            label(ctx, "THE KITCHEN", 1440, 820, 1.0, size=24, col=WHITE)
            chip(ctx, "ALL THE RAW SPICES FROM ONE SUPPLIER", 900, 470, P(t, W_(32, "raw") - 0.3, W_(32, "raw")) * (1 - stp), col=AMBER, size=26, fill=0.2)
            chip(ctx, "THE SUPPLIER STOPS, THE KITCHEN STOPS", 900, 470, P(t, W_(32, "kitchen") - 0.3, W_(32, "kitchen")), col=CORAL, size=28, fill=0.9, tcol=INK)
            ungroup(ctx, part2)
        ungroup(ctx, aB)
    # --- C: making ingredients in India (33-34)
    aC = P(t, T[5] - 0.2, T[5] + 0.3) * (1 - P(t, T[7] - 0.3, T[7] + 0.1))
    if aC > 0:
        group(ctx)
        fp = P(t, W_(33, "firms") - 0.4, W_(33, "firms"), eback)
        if fp > 0: factory(ctx, 500, 800, 80 * clamp(fp, 0.01, 1.1), 1.0, t, 1.0, 0.8)
        flag_circle(ctx, "in", 500, 500, 40, fp)
        cp = P(t, W_(33, "incentives") - 0.3, W_(33, "incentives") + 0.3)
        if cp > 0:
            for k in range(5): coin(ctx, 260 + k * 50, mix(420, 730, clamp(cp * 1.3 - k * 0.08)), 24, clamp(cp * 3))
        chip(ctx, "GOVERNMENT INCENTIVES", 500, 420, P(t, W_(33, "incentives") - 0.3, W_(33, "incentives")) * (1 - P(t, L(34) - 0.3, L(34))), col=AMBER, size=24, fill=0.2)
        odo(ctx, "55,100", 1300, 500, 120, AMBER2, P(t, W_(34, "fifty") - 0.2, W_(34, "tonnes") + 0.2))
        label(ctx, "TONNES A YEAR", 1300, 570, P(t, W_(34, "tonnes") - 0.3, W_(34, "tonnes")), size=30, col=WHITE)
        chip(ctx, "OF 26 KEY INGREDIENTS", 1300, 660, P(t, W_(34, "key") - 0.4, W_(34, "key")), col=GOOD, size=28, fill=0.9, tcol=INK)
        for k in range(5):
            sp = P(t, W_(34, "tonnes") - 0.2 + k * 0.1, W_(34, "tonnes") + 0.2 + k * 0.1, eback)
            if sp > 0: spice_sack(ctx, 1100 + k * 100, 840, 90 * clamp(sp, 0.01, 1.1), 1.0, col=hexc("E6E0D2"), spice=hexc("F4F6FA"))
        ungroup(ctx, aC)
    # --- D/E: value (35-36)
    aD = P(t, T[7] - 0.2, T[7] + 0.3) * (1 - P(t, T[8] - 0.3, T[8] + 0.1))
    if aD > 0:
        group(ctx)
        ea = 1 - P(t, W_(35, "policy") - 0.3, W_(35, "policy") + 0.2)
        if ea > 0:
            big_pill(ctx, 760, 560, 220, CAPA, ea, -0.35)
            coin(ctx, 1120, 560, 30, ea * P(t, W_(35, "earns") - 0.3, W_(35, "earns")))
            chip(ctx, "CHEAP MEDICINE EARNS LESS", 960, 420, ea * P(t, W_(35, "cheap") - 0.3, W_(35, "cheap")), col=AMBER, size=28, fill=0.2)
        ra = P(t, W_(35, "policy") - 0.3, W_(35, "policy") + 0.3)
        if ra > 0:
            ctx.save(); ctx.translate(420, 380); SC(ctx, 0.75)
            doc_card(ctx, 0, 0, ra, ["NITI AAYOG", "TRADE WATCH"], "Policy report, as reported", 7, 1.0)
            ctx.restore()
            chip(ctx, "GO BEYOND COPIES", 1340, 520, P(t, W_(35, "beyond") - 0.3, W_(35, "beyond")), col=AMBER, size=30, fill=0.9, tcol=INK)
            chip(ctx, "INVENT NEW MEDICINES TOO", 1340, 600, P(t, W_(35, "invent") - 0.3, W_(35, "invent")), col=GOOD, size=30, fill=0.9, tcol=INK)
            chip(ctx, "AS REPORTED", 1340, 690, P(t, W_(35, "reported") - 0.4, W_(35, "reported")), col=SLATE, size=22, fill=0.7, tcol=WHITE)
        ungroup(ctx, aD)
    aE = P(t, T[8] - 0.2, T[8] + 0.3) * (1 - P(t, T[9] - 0.3, T[9] + 0.1))
    if aE > 0:
        group(ctx)
        funnel(ctx, 960, 540, 520, 250, 1.0)
        for k in range(9):
            x = 760 + k * 50
            fail = P(t, W_(36, "fail") - 0.3 + k * 0.05, W_(36, "fail") + 0.1 + k * 0.05) if k != 4 else 0.0
            flask(ctx, x, 520 - (k % 2) * 30, 60, 1.0, TEAL if k == 4 else BLUE, 0.5, fail)
        out = P(t, W_(36, "reach") - 0.3, W_(36, "patient") + 0.3, eo3)
        if out > 0: big_pill(ctx, 960, mix(800, 850, out), 90, GOOD, out, -0.3)
        chip(ctx, "SLOW AND COSTLY", 500, 560, P(t, W_(36, "slow") - 0.3, W_(36, "slow")), col=SLATE, size=26, fill=0.7, tcol=WHITE)
        chip(ctx, "MOST NEW MEDICINES FAIL", 1440, 560, P(t, W_(36, "most") - 0.3, W_(36, "most")), col=CORAL, size=26, fill=0.9, tcol=INK)
        label(ctx, "BEFORE THEY REACH A PATIENT", 1440, 640, P(t, W_(36, "reach") - 0.3, W_(36, "reach")), size=22, col=MUTED)
        ungroup(ctx, aE)
    # --- F: not medical advice (37)
    aF = P(t, T[9] - 0.2, T[9] + 0.3)
    if aF > 0:
        group(ctx)
        med_bottle(ctx, 960, 760, 220, 1.0, col=GOOD)
        chip(ctx, "NOT MEDICAL ADVICE", 960, 420, 1.0, col=CORAL, size=34, fill=0.9, tcol=INK)
        chip(ctx, "FOR ANY MEDICINE, FOLLOW YOUR DOCTOR", 960, 500, P(t, W_(37, "follow") - 0.4, W_(37, "follow")), col=AMBER, size=28, fill=0.2)
        ungroup(ctx, aF)
    ctx.restore()
    risk_tabs(ctx, t, on, P(t, T[1] - 0.3, T[1]) * (1 - P(t, T[9] - 0.3, T[9])))
    src_tag(ctx, SRC_P, P(t, T[5], T[5] + 0.4) * (1 - P(t, T[7] - 0.3, T[7])))
    src_tag(ctx, SRC_N, P(t, W_(35, "policy") - 0.3, W_(35, "policy")) * (1 - P(t, T[8] - 0.3, T[8])))
ev(L(28) - 0.1, "whoosh", 0.3); ev(W_(29, "quality") - 0.2, "panelclick", 0.35); ev(W_(29, "factory") - 0.3, "hum", 0.3)
for _k in range(8): ev(W_(29, "many") - 0.2 + _k * 0.06, "blip", 0.1)
ev(W_(29, "mistake") - 0.1, "error", 0.35)
for _k in range(8): ev(W_(29, "mistake") + 0.3 + _k * 0.08, "blip", 0.12)
ev(W_(30, "inspect") - 0.3, "scan", 0.3); ev(W_(30, "warned") - 0.1, "stamp", 0.45); ev(W_(30, "stopped") - 0.2, "error", 0.3)
ev(W_(31, "supply") - 0.2, "panelclick", 0.35); ev(W_(31, "raw") - 0.6, "shiphorn", 0.3); ev(W_(31, "abroad") - 0.2, "waves", 0.25)
ev(L(32) - 0.2, "whoosh", 0.3); ev(W_(32, "raw") - 0.3, "sackdrop", 0.35); ev(W_(32, "stops") - 0.15, "gate", 0.45)
ev(W_(32, "kitchen") - 0.1, "powerdown", 0.35); SHAKE.append((W_(32, "stops") + 0.1, 0.4))
ev(L(33) - 0.1, "whoosh", 0.3); ev(W_(33, "incentives") - 0.3, "coins", 0.35); ev(W_(34, "fifty") - 0.2, "counter", 0.4)
for _k in range(5): ev(W_(34, "tonnes") - 0.1 + _k * 0.1, "sackdrop", 0.12)
ev(W_(35, "third") - 0.2, "panelclick", 0.35); ev(W_(35, "earns") - 0.3, "clink", 0.3); ev(W_(35, "policy") - 0.3, "paper", 0.35)
ev(W_(35, "beyond") - 0.2, "pop", 0.3); ev(W_(35, "invent") - 0.2, "pop", 0.3)
ev(L(36) - 0.2, "whoosh", 0.3)
for _k in range(8): ev(W_(36, "fail") - 0.2 + _k * 0.05, "cross", 0.1)
ev(W_(36, "patient") - 0.2, "chime", 0.3); ev(L(37) - 0.2, "whoosh", 0.25); ev(W_(37, "follow") - 0.3, "ding", 0.25)


# =========================================================== G  recap (38-41)
def scene_recap(ctx, t):
    t0 = L(38)
    stage(ctx, 1.0, 0, grid=0.3)
    headline(ctx, "Let us put it together", 300, t, t0, 60, WHITE, hi={4})
    cards = ((L(39), "A COPY AFTER THE PATENT", "Same medicine, sold for much less", "pill"),
             (L(40), "1 IN 5 GENERICS", "Made in India, sold to 191 countries", "world"),
             (L(41), "THREE RISKS", "Quality, imported ingredients, low value", "risk"))
    for k, (tk, ttl, sub, kind) in enumerate(cards):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 540
        ctx.save(); ctx.translate(x, 620); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-x, -620)
        panel(ctx, x - 240, 420, 480, 420, 1.0)
        if kind == "pill":
            big_pill(ctx, x - 60, 590, 130, CAPA, 1.0, -0.35); lock_dial(ctx, x + 80, 560, 46, 1.0)
        elif kind == "world":
            for j in range(5): med_bottle(ctx, x + (j - 2) * 72, 640, 90, 1.0, col=ORANGE if j == 2 else hexc("4A5A78"))
        else:
            warn_tri(ctx, x, 580, 80, AMBER, 1.0)
        font(ctx, 28, "Black"); text(ctx, ttl, x, 700, A_(AMBER2, 1.0), align="center", spacing=2)
        font(ctx, 24, "Bold"); lines_in(ctx, sub, x, 750, 420, 32, WHITE)
        ctx.restore()
ev(L(38) - 0.1, "whoosh", 0.3)
for _i in (39, 40, 41): ev(L(_i) - 0.3, "panelclick", 0.4)


# =========================================================== H  take-away (42-43)
def scene_take(ctx, t):
    t0, t1 = L(42), L(43)
    ctx.save(); cam(ctx, t, [(t0, 1.04, 960, 540), (t1, 1.0, 960, 540), (LE(43), 1.06, 960, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.2, warm=0.14)
    la = P(t, W_(43, "lock") - 0.4, W_(43, "lock"))
    headline(ctx, "One thing to take with you", 300, t, t0, 64, WHITE, hi={1}, a=1 - la)
    a = P(t, t1 - 0.4, t1)
    if a > 0:
        group(ctx)
        shelf(ctx, 800, 1.0)
        opn = P(t, W_(43, "comes") - 0.2, W_(43, "off") + 0.3, eback)
        masala_tin(ctx, 560, 800, 340, 1.0, label="MEDICINE", col=hexc("2F5FAF"), lid=0.7 * opn, lock=opn, timer=None, glow_=0.5)
        pour = P(t, W_(43, "price") - 0.3, W_(43, "everyone") + 0.6)
        cols = (AMBER, hexc("F4F6FA"), BLUE, GOOD, CORAL)
        for k in range(40):
            u = clamp(pour * 1.6 - k / 40)
            if u <= 0: continue
            x = 560 + 120 * math.sin(k * 1.7) * u + 600 * u * _r(k, 7)
            y = 500 - 200 * math.sin(math.pi * min(1, u)) + 300 * u
            pill(ctx, x, min(y, 780 - 10 * (k % 4)), 44, 19, cols[k % 5], 1.0, _r(k, 8) * 3)
        fall = P(t, W_(43, "price") - 0.2, W_(43, "fall") + 0.3)
        price_card(ctx, "PRICE", 1380, mix(420, 640, eo3(fall)), 1.0, col=mixc(AMBER, GOOD, fall), size=48)
        ungroup(ctx, a)
    ctx.restore()
    chip(ctx, "WHEN THE LOCK COMES OFF, THE PRICE CAN FALL FOR EVERYONE", 960, 300, la * (1 - P(t, W_(43, "cheap") - 0.3, W_(43, "cheap"))), col=AMBER, size=30, fill=0.95, tcol=INK)
    chip(ctx, "A CHEAP PILL IS OFTEN AN OLD IDEA", 1110, 300, P(t, W_(43, "cheap") - 0.3, W_(43, "cheap")), col=AMBER, size=34, fill=0.95, tcol=INK)
    chip(ctx, "MADE WELL, AT A VERY LARGE SCALE", 1110, 380, P(t, W_(43, "made") - 0.3, W_(43, "made")), col=GOOD, size=30, fill=0.95, tcol=INK)
ev(L(42) - 0.1, "whoosh", 0.3); ev(L(43) - 0.2, "tin", 0.35); ev(W_(43, "comes") - 0.15, "unlock", 0.5)
ev(W_(43, "price") - 0.3, "rattle", 0.45); ev(W_(43, "fall") - 0.2, "slide", 0.35); ev(W_(43, "made") - 0.3, "chime", 0.35)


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
    text(ctx, "Data: PIB backgrounder on India's medicine industry, the Patents Act, and one news report. Sources in the description.", 960, 960, A_(MUTED, 0.8 * a), align="center")
    text(ctx, "For learning only. Not medical or investment advice.", 960, 990, A_(MUTED, 0.8 * a), align="center")


# =========================================================== edit plan
EXIT_T = LE(43) + 0.7
OUT_T = EXIT_T
ev(EXIT_T + 0.1, "chime", 0.3)
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_story, "capsule", 1.0), (L(8) - 0.3, scene_q, "cut", 0.18), (L(10) - 0.6, scene_what, "zoom", 0.6),
    (L(16) - 0.6, scene_how, "capsule", 1.0), (L(28) - 0.6, scene_risk, "zoom", 0.6),
    (L(38) - 0.4, scene_recap, "zoom", 0.6), (L(42) - 0.6, scene_take, "capsule", 1.0),
    (EXIT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "A masala tin with a lock"), (L(8), "Three questions"), (L(10), "What a generic medicine is"),
            (L(16), "How India got so good at it"), (L(28), "What the risks are"), (L(38), "Recap"), (L(42), "One thing to take"), (EXIT_T, "")]
HIDE = [(LE(43) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(16)), (L(16), L(28)), (L(28), L(38))]
QLAB = ("WHAT A GENERIC IS", "HOW INDIA GOT GOOD", "THE RISKS")
TRACK_END = L(38)
TRACK_HIDE = [(L(10) - 0.6, L(11) + 0.3), (L(16) - 0.6, L(17) + 0.3), (L(28) - 0.6, L(29) + 0.3)]
LEAKS = [L(8) - 0.3, L(21) - 0.3, L(33) - 0.3, L(38) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(38), L(38) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "one"), W_(1, "sixty"), W_(21, "third"), W_(23, "ninety"), W_(24, "three"), W_(24, "ten"), W_(25, "thirty"), W_(27, "eighteen"), W_(34, "fifty")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(5, "opens") - 0.8, W_(13, "ends") - 0.6, W_(21, "third") - 0.5, W_(25, "thirty") - 0.5, W_(32, "stops") - 0.6, W_(43, "comes") - 0.5],
           progB=[(L(16), L(28))], progC=L(33), intro=L(3),
           beat=[(L(11) + 0.4, L(16) - 0.4), (L(17), L(28) - 0.4), (L(29), L(38) - 0.4), (L(39), L(42) - 0.4)],
           bass0=L(3) + 0.4, take=L(42),
           arp=[(L(4), L(8) - 0.4), (L(33), L(37) - 0.4), (LE(43) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(39) + 0.2], outro=LE(43) + 0.9)
