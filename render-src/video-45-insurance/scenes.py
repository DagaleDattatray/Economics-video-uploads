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
from obj9 import balance_scale, stall, office, coin
from obj29 import hospital, health_card, wallet, heavy_load
from obj39 import banknote, note_stack
from obj41 import magnifier
from obj16 import policy_paper
from obj45 import *
SRC_P = "Source: Finance Ministry, via PIB (19 Jan 2026)"
SRC_S = "Source: Finance Ministry, via PIB (21 Jul 2026)"
SRC_R = "Source: Finance Ministry, via PIB (31 May 2022)"
SRC_A = "Source: Government data, via PIB (Apr 2026)"
SRC_M = "Insurance regulator's annual report, as reported (Business Standard, 30 Dec 2025)"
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
NAVY_G = hexc("54688F")


def stage(ctx, a=1.0, floor=0, grid=0.0, warm=0.05):
    """dark stage with a soft blue and amber glow from above"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("101C38")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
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


def coin_grid(ctx, x0, y0, cell, gap, val, p, a=1.0, lit=1.0):
    """100 one-rupee squares; the first 'val' (can be fractional) light amber"""
    if a <= 0: return
    for k in range(100):
        r, c = divmod(k, 10)
        q = clamp((p * 120 - k) / 20)
        if q <= 0: continue
        cx_ = x0 + c * (cell + gap) + cell / 2; cy_ = y0 + r * (cell + gap) + cell / 2
        sz = cell * mix(0.4, 1.0, eo3(q))
        ctx.set_source_rgba(*SLATE[:3], a * q); ctx.new_path(); ctx.arc(cx_, cy_, sz / 2, 0, 6.283); ctx.fill()
        part = clamp(val - k)
        if part > 0 and lit > 0:
            ctx.save(); ctx.new_path(); ctx.rectangle(cx_ - sz / 2, cy_ - sz / 2, sz * part, sz); ctx.clip()
            ctx.set_source_rgba(*AMBER[:3], a * q * lit); ctx.new_path(); ctx.arc(cx_, cy_, sz / 2, 0, 6.283); ctx.fill(); ctx.restore()


def fly_note(ctx, x0, y0, x1, y1, q, s=26, a=1.0, arc=120):
    if q <= 0 or q >= 1: return
    x = mix(x0, x1, eio(q)); y = mix(y0, y1, eio(q)) - arc * math.sin(math.pi * q)
    banknote(ctx, x, y, s, a, rot=0.4 * math.sin(q * 6), denom="100")


def grid_xy(k, x0=250, y0=320, gap=58):
    return x0 + (k % 10) * gap, y0 + (k // 10) * gap


HIT = 46   # the family whose roof is hit


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.06, 960, 560), (W_(0, "four") + 0.4, 1.0, 960, 540), (t1, 1.02, 960, 540),
                             (t2, 1.0, 960, 540), (LE(2) + 0.6, 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.8)
    a1 = 1 - P(t, t2 - 0.3, t2 + 0.2)
    if a1 > 0:
        group(ctx)
        lit = P(t, W_(0, "less") - 0.2, W_(0, "insurance") + 0.4, LIN)
        coin_grid(ctx, 300, 250, 52, 10, 3.7, P(t, t0 - 0.2, t0 + 1.4, LIN), 1.0, lit)
        label(ctx, "EVERY 100 RUPEES INDIA EARNS IN A YEAR", 610, 900, P(t, W_(0, "hundred") - 0.2, W_(0, "hundred") + 0.3), 26, MUTED, 3)
        o1 = 1 - P(t, t1 - 0.3, t1)
        lab_a = P(t, W_(0, "insurance") - 0.3, W_(0, "insurance") + 0.2)
        label(ctx, "LESS THAN", 1330, 420, P(t, W_(0, "less") - 0.2, W_(0, "less") + 0.2) * o1, 40, WHITE, 6)
        odo(ctx, "4 IN 100", 1330, 530, 110, AMBER2, P(t, W_(0, "four") - 0.2, W_(0, "rupees", 1) + 0.3), o1)
        chip(ctx, "GOES ON INSURANCE", 1330, 620, lab_a * o1, col=AMBER, size=34, fill=0.95, tcol=INK)
        o2 = P(t, t1 - 0.1, t1 + 0.3)
        odo(ctx, "3.7%", 1330, 520, 150, AMBER2, P(t, W_(1, "three") - 0.2, W_(1, "percent") + 0.2), o2)
        label(ctx, "OF THE ECONOMY GOES ON INSURANCE", 1330, 600, o2, 28, MUTED, 3)
        chip(ctx, "SAME AS THE YEAR BEFORE", 1330, 690, o2 * P(t, W_(1, "same") - 0.3, W_(1, "same")), col=BLUE, size=30, fill=0.2)
        ungroup(ctx, a1)
    a2 = P(t, t2 - 0.2, t2 + 0.3)
    if a2 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        bounce = 1 - P(t, t2, t2 + 0.6, eback) if t < t2 + 0.6 else 0
        common_box(ctx, 960, 860, 300, 330 * (1 - 0.1 * bounce), 1.0, fill=0.4 + 0.3 * math.sin(t * 0.5) ** 2, t=t, amount=None)
        for k in range(8):
            q = clamp((t - t2 - 0.3 - k * 0.35) / 1.1)
            fly_note(ctx, 300 + k * 190, 300 + 40 * (k % 2), 960, 540, q, 22, 1.0, 160)
        ungroup(ctx, a2)
    ctx.restore()
    qchips(ctx, t, [("WHAT IS IT, REALLY?", W_(2, "what")), ("HOW MUCH OF INDIA IS COVERED?", W_(2, "how")), ("WHY DO SO MANY GO WITHOUT?", W_(2, "why"))], 180, a=a2)
    src_tag(ctx, SRC_P, P(t, t0 + 0.3, t0 + 0.7) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "riser", 0.25)
for _k in range(8): ev(L(0) + _k * 0.15, "pop", 0.1)
ev(W_(0, "less") - 0.1, "coins", 0.35); ev(W_(0, "insurance") - 0.2, "pop", 0.4)
ev(W_(1, "three") - 0.2, "rise", 0.35); ev(W_(1, "same") - 0.2, "tick", 0.3)
ev(L(2) - 0.1, "box", 0.45)
for _k in range(8): ev(L(2) + 0.3 + _k * 0.35 + 1.0, "notedrop", 0.15)


# =========================================================== B  the housing society (3-9)
def scene_story(ctx, t):
    T = [L(i) for i in range(3, 11)]   # T[0]=L3 ... T[7]=L10
    hit = W_(6, "tree") - 0.2
    zin = W_(6, "monsoon") - 0.3
    zout = L(8) - 0.3
    ctx.save(); cam(ctx, t, [(T[0], 1.04, 960, 560), (T[1], 1.0, 960, 540), (W_(5, "ten") + 0.5, 1.04, 1000, 560), (zin, 1.0, 960, 540),
                             (hit + 0.8, 1.1, 820, 560), (L(7), 1.03, 900, 540), (zout, 1.0, 960, 540), (L(9), 1.02, 960, 540), (LE(9) + 0.5, 1.05, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 0, grid=0.4)
    g_a = 1 - P(t, zin, zin + 0.4) + P(t, zout, zout + 0.4)
    g_a *= 1 - P(t, L(9) - 0.3, L(9))
    if g_a > 0:
        group(ctx)
        label(ctx, "100 FAMILIES, ONE HOUSING SOCIETY", 518, 270, P(t, W_(3, "hundred") - 0.2, W_(3, "society") + 0.2), 28, WHITE, 3)
        saved_p = P(t, W_(8, "one", 1) - 0.3, W_(8, "saved") + 0.2)
        green_p = P(t, W_(8, "ninety") - 0.3, W_(8, "hundred") + 0.3)
        for k in range(100):
            x, y = grid_xy(k)
            pop = P(t, T[0] - 0.1 + k * 0.012, T[0] + 0.3 + k * 0.012, eback)
            paid = P(t, W_(4, "puts") - 0.3 + (k % 10) * 0.05 + (k // 10) * 0.12, W_(4, "puts") + 0.1 + (k % 10) * 0.05 + (k // 10) * 0.12) * (1 - P(t, W_(4, "box") + 1.0, W_(4, "box") + 1.6))
            state = 0
            if k == HIT and t > hit and t < zout + 0.2: state = 1
            if k == HIT and t >= zout + 0.2: state = 2 if saved_p > 0.5 else 1
            if k != HIT and green_p > (k / 100): state = 2
            house_dot(ctx, x, y, 44, 1.0, state, clamp(pop, 0, 1.2), paid)
        if green_p > 0:
            chip(ctx, "99 FAMILIES GAVE ₹100 EACH", 518, 215, green_p, col=GOOD, size=28, fill=0.95, tcol=INK)
        if saved_p > 0:
            hx, hy = grid_xy(HIT)
            ctx.set_source_rgba(*GOOD[:3], 0.8 * saved_p); ctx.set_line_width(4); ctx.new_path(); ctx.arc(hx, hy, 40 + 10 * math.sin(t * 6), 0, 6.283); ctx.stroke()
            chip(ctx, "1 FAMILY SAVED", hx + 160, hy - 70, saved_p, col=GOOD, size=26, fill=0.95, tcol=INK)
        ungroup(ctx, g_a)
    # the box (stays on screen in the grid parts)
    b_a = P(t, W_(4, "common") - 0.4, W_(4, "common")) * (1 - P(t, zin, zin + 0.4) + P(t, zout, zout + 0.4)) * (1 - P(t, L(9) - 0.3, L(9)))
    fill = 0.0
    for k in range(100):
        dly = (k % 10) * 0.05 + (k // 10) * 0.12
        q = clamp((t - (W_(4, "puts") + 0.1 + dly)) / 0.9)
        if q >= 1: fill += 0.01
    fill = min(1.0, fill) * (1 - 0.8 * P(t, W_(7, "box") - 0.2, LE(7) - 0.2))
    if b_a > 0:
        group(ctx); ground(ctx, 860, 1.0)
        amt = "₹" + "{:,}".format(int(round(fill * 100)) * 100) if t < W_(7, "box") else "₹2,000 LEFT"
        common_box(ctx, 1380, 860, 360, 400, 1.0, fill=fill, t=t, amount=amt)
        for k in range(100):
            dly = (k % 10) * 0.05 + (k // 10) * 0.12
            q = clamp((t - (W_(4, "puts") + 0.1 + dly)) / 0.9)
            x, y = grid_xy(k)
            fly_note(ctx, x, y - 30, 1380, 470, q, 18, 1.0, 150)
        odo(ctx, "₹10,000", 1380, 360, 80, AMBER2, P(t, W_(5, "ten") - 0.2, W_(5, "thousand") + 0.3), 1 - P(t, zin - 0.3, zin))
        ungroup(ctx, b_a)
    # zoomed-in story: one house, a tree falls, the box pays
    s_a = P(t, zin, zin + 0.4) * (1 - P(t, zout, zout + 0.4))
    if s_a > 0:
        group(ctx)
        ctx.set_source_rgba(0.02, 0.03, 0.07, 0.4); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
        ground(ctx, 840, 1.0, hexc("1B2B45"))
        fall = P(t, hit - 0.9, hit, lambda x: x * x)
        fixed = P(t, W_(7, "box") + 0.8, LE(7) + 0.2)
        bungalow(ctx, 760, 840, 300, 1.0, 0.7, P(t, hit - 0.05, hit + 0.1), t=t, fixed=fixed)
        tr_a = 1 - P(t, W_(7, "box") + 0.2, W_(7, "box") + 0.7)
        big_tree(ctx, 330, 840, 520, tr_a, ang=1.02 * fall + 0.03 * math.sin(t * 9) * (1 - fall) * P(t, zin, zin + 1), t=t)
        rain(ctx, t, 0.7 * P(t, zin, zin + 0.6), -100, W + 100, 0, 840)
        rp = P(t, W_(6, "repair") - 0.3, W_(6, "repair"))
        chip(ctx, "REPAIR: ₹8,000", 760, 330, rp * (1 - fixed), col=RED, size=40, fill=0.95, tcol=INK)
        chip(ctx, "ROOF FIXED", 760, 330, fixed, col=GOOD, size=40, fill=0.95, tcol=INK)
        # family with an almost empty wallet
        al = P(t, W_(7, "alone") - 0.6, W_(7, "alone") - 0.2) * (1 - P(t, W_(7, "box") - 0.2, W_(7, "box") + 0.2))
        if al > 0:
            figure(ctx, 1060, 840, 52, hexc("D9B24A"), al); figure(ctx, 1150, 840, 48, hexc("6DBA4E"), al, female=True)
            wallet(ctx, 1110, 600, 70, al, fill=0.1)
            chip(ctx, "ALONE: CAN'T PAY", 1110, 500, al, col=RED, size=28, fill=0.2)
        # the box opens and pays
        bx = P(t, W_(7, "but") - 0.4, W_(7, "but"))
        if bx > 0:
            common_box(ctx, 1500, 840, 300, 330, bx, fill=fill, open_=P(t, W_(7, "box") - 0.1, W_(7, "box") + 0.4), t=t)
            for k in range(8):
                q = clamp((t - W_(7, "box") - 0.2 - k * 0.12) / 0.9)
                fly_note(ctx, 1500, 500, 800, 520, q, 26, 1.0, 220)
            chip(ctx, "BUT THE BOX CAN", 1500, 420, bx * P(t, W_(7, "can") - 0.3, W_(7, "can")), col=GOOD, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, s_a)
    # line 9: small certain cost vs big sudden loss
    c_a = P(t, L(9) - 0.2, L(9) + 0.3)
    if c_a > 0:
        group(ctx); ground(ctx, 840, 1.0)
        headline(ctx, "That is insurance", 330, t, L(9) - 0.1, 70, WHITE, hi={2})
        sa = P(t, W_(9, "small") - 0.3, W_(9, "small"))
        for k in range(10):
            banknote(ctx, 300 + (k % 5) * 110, 560 + (k // 5) * 80, 44, sa * P(t, W_(9, "many") - 0.3 + k * 0.04, W_(9, "many") + k * 0.04), denom="100")
        label(ctx, "SMALL, CERTAIN COST", 520, 760, sa, 32, AMBER2, 4)
        label(ctx, "PAID BY MANY", 520, 805, sa, 24, MUTED, 3)
        ba = P(t, W_(9, "big") - 0.3, W_(9, "big"))
        heavy_load(ctx, 1400, 610, 420 * eo3(ba), 200, ba, label="BIG, SUDDEN LOSS")
        label(ctx, "NO ONE CARRIES IT ALONE", 1400, 790, P(t, W_(9, "alone") - 0.4, W_(9, "alone")), 30, GOOD, 4)
        ungroup(ctx, c_a)
    ctx.restore()
    example_tag(ctx, P(t, T[0] + 0.3, T[0] + 0.8) * (1 - P(t, T[7] - 0.4, T[7])))
for _k in range(10): ev(L(3) + _k * 0.12, "pop", 0.08)
for _k in range(10): ev(W_(4, "puts") + 0.6 + _k * 0.12, "notedrop", 0.18)
ev(W_(5, "ten") - 0.2, "register", 0.45); ev(W_(6, "monsoon") - 0.3, "rainloop", 0.4); ev(W_(6, "monsoon") - 0.3, "thunder", 0.3)
ev(W_(6, "tree") - 1.3, "treefall", 0.6); SHAKE.append((W_(6, "tree") - 0.2, 0.8))
ev(W_(6, "repair") - 0.3, "pop", 0.35); ev(W_(7, "alone") - 0.6, "error", 0.25)
ev(W_(7, "box") - 0.1, "unlock", 0.4); ev(W_(7, "box") + 0.3, "riffle", 0.35); ev(LE(7) - 0.2, "hammer", 0.3)
ev(W_(8, "ninety") - 0.3, "chime", 0.3); ev(W_(8, "saved") - 0.2, "ding", 0.35)
ev(L(9) - 0.1, "whoosh", 0.3); ev(W_(9, "big") - 0.2, "stone", 0.4); ev(W_(9, "alone") - 0.3, "chime", 0.3)


# =========================================================== C  three questions (10-11)
def scene_q(ctx, t):
    t0 = L(10)
    stage(ctx, 1.0, 0, grid=0.4)
    headline(ctx, "So, three questions", 300, t, t0, 64, WHITE, hi={2})
    items = (("How does insurance work?", "box", W_(11, "how")), ("How much of India is covered?", "bar", W_(11, "how", 1)),
             ("Why are so many still left out?", "rain", W_(11, "why")))
    for k, (s, kind, tk) in enumerate(items):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 520
        ctx.save(); ctx.translate(x, 600); SC(ctx, clamp(p, 0, 1.2)); ctx.translate(-x, -600)
        panel(ctx, x - 230, 420, 460, 360, 1.0)
        font(ctx, 22, "Bold"); text(ctx, f"QUESTION {k + 1}", x, 470, A_(AMBER2, 1.0), align="center", spacing=6)
        if kind == "box": common_box(ctx, x, 660, 140, 160, 1.0, fill=0.6, t=t)
        elif kind == "bar":
            ring_bar(ctx, x - 160, 580, 320, 26, [(3.7, AMBER)], 1.0)
            label(ctx, "3.7%", x - 120, 650, 1.0, 34, AMBER2, 2)
        else:
            bungalow(ctx, x, 670, 110, 1.0, 0.5); rain(ctx, t, 0.6, x - 200, x + 200, 500, 670)
        font(ctx, 26, "Bold"); lines_in(ctx, s, x, 720, 380, 34, WHITE)
        ctx.restore()
ev(L(10) - 0.1, "whoosh", 0.3)
for _s in (W_(11, "how"), W_(11, "how", 1), W_(11, "why")): ev(_s - 0.3, "panelclick", 0.4)


# =========================================================== D  how insurance works (12-20)
def scene_works(ctx, t):
    T = [L(i) for i in range(12, 22)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 560), (W_(15, "claim") + 0.4, 1.06, 960, 560), (T[4], 1.0, 960, 540),
                             (W_(17, "few") + 0.3, 1.06, 960, 560), (T[6], 1.0, 960, 540), (T[7], 1.02, 960, 540), (T[8], 1.0, 960, 540), (LE(20), 1.05, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[0], T[1] - 0.2, 1, "How insurance works")
    # 13-15: a very large box, premiums in, a claim out
    a1 = P(t, T[1] - 0.3, T[1]) * (1 - P(t, T[4] - 0.4, T[4]))
    if a1 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        grow = P(t, T[1], W_(13, "large") + 0.3)
        common_box(ctx, 960, 860, mix(220, 420, eo3(grow)), mix(240, 470, eo3(grow)), 1.0, fill=0.75, t=t, label="INSURANCE COMPANY")
        people_dots(ctx, 120, 300, 8, 9, 44, 9, 1.0, pop_p=P(t, T[1], T[1] + 1.2))
        people_dots(ctx, 1500, 300, 8, 9, 44, 9, 1.0, pop_p=P(t, T[1], T[1] + 1.2))
        pr = P(t, W_(14, "premium") - 0.4, W_(14, "premium"))
        for k in range(14):
            q = ((t - W_(14, "small") + k * 0.21) % 1.6) / 1.6 if t > W_(14, "small") - 0.3 else 0
            sx = 290 if k % 2 == 0 else 1630; sy = 320 + (k * 53) % 360
            fly_note(ctx, sx, sy, 960, 400, q, 16, pr, 80)
        chip(ctx, "PREMIUM: THE SMALL AMOUNT EACH PERSON PAYS IN", 960, 300, pr, col=AMBER, size=28, fill=0.95, tcol=INK)
        cl = P(t, W_(15, "claim") - 0.4, W_(15, "claim"))
        if cl > 0:
            ctx.set_source_rgba(*GOOD[:3], 0.8 * cl); ctx.set_line_width(4); ctx.new_path(); ctx.arc(1780, 700, 34 + 8 * math.sin(t * 6), 0, 6.283); ctx.stroke()
            ctx.set_source_rgba(*RED[:3], cl); ctx.new_path(); ctx.arc(1780, 700, 14, 0, 6.283); ctx.fill()
            for k in range(6):
                q = clamp((t - W_(15, "money") - k * 0.15) / 1.0)
                fly_note(ctx, 960, 560, 1780, 690, q, 28, 1.0, 120)
            chip(ctx, "CLAIM: PAID OUT WHEN SOMETHING GOES WRONG", 960, 380, cl, col=GOOD, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a1)
    # 16-17: many thousands, a few face trouble
    a2 = P(t, T[4] - 0.3, T[4]) * (1 - P(t, T[6] - 0.4, T[6]))
    if a2 > 0:
        group(ctx)
        reds = (37, 151, 298, 402, 517, 633)
        rp = P(t, W_(17, "few") - 0.4, W_(17, "few") + 0.3)
        people_dots(ctx, 290, 360, 40, 16, 34, 8, 1.0, red=reds, red_p=rp, pop_p=P(t, T[4] - 0.2, T[4] + 1.6))
        headline(ctx, "How often does trouble happen?", 290, t, W_(16, "studying") - 0.2, 46, WHITE, hi={3})
        label(ctx, "MANY THOUSANDS OF PEOPLE", 960, 930, P(t, W_(17, "thousands") - 0.4, W_(17, "thousands")), 28, MUTED, 4)
        kinds = ("fire", "crash", "ill")
        for j, k in enumerate(reds):
            x = 290 + (k % 40) * 34; y = 360 + (k // 40) * 34
            ia = P(t, W_(17, ("fire", "crash", "serious")[j % 3]) - 0.3, W_(17, ("fire", "crash", "serious")[j % 3]) + 0.1)
            if ia > 0:
                ctx.set_source_rgba(0.04, 0.06, 0.12, 0.9 * ia); ctx.new_path(); ctx.arc(x, y - 52, 30, 0, 6.283); ctx.fill()
                risk_icon(ctx, kinds[j % 3], x, y - 52, 38, ia, RED)
        chip(ctx, "ONLY A FEW IN ANY ONE YEAR", 960, 880 - 20, P(t, W_(17, "year") - 0.4, W_(17, "year")), col=RED, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a2)
    # 18: small premium, large cover
    a3 = P(t, T[6] - 0.3, T[6]) * (1 - P(t, T[7] - 0.4, T[7]))
    if a3 > 0:
        group(ctx); ground(ctx, 820, 1.0)
        pa = P(t, W_(18, "premium") - 0.3, W_(18, "premium"))
        banknote(ctx, 600, 700, 46, pa, denom="100")
        label(ctx, "PREMIUM: SMALL", 600, 800 - 10, pa, 34, AMBER2, 4)
        ca = P(t, W_(18, "cover") - 0.3, W_(18, "cover") + 0.4)
        top = note_stack(ctx, 1320, 820, int(40 * eo3(ca)) + 1, 90, ca, denom="500") if ca > 0 else 820
        label(ctx, "COVER: LARGE", 1320, top - 90, ca, 34, GOOD, 4)
        ungroup(ctx, a3)
    # 19: three kinds
    a4 = P(t, T[7] - 0.3, T[7]) * (1 - P(t, T[8] - 0.4, T[8]))
    if a4 > 0:
        group(ctx)
        kinds = (("LIFE", "Pays the family if the earner dies", W_(19, "life"), BLUE),
                 ("HEALTH", "Pays hospital bills", W_(19, "health"), GOOD),
                 ("GENERAL", "A car, a shop or a crop", W_(19, "general"), AMBER))
        for k, (ttl, sub, tk, col) in enumerate(kinds):
            p = P(t, tk - 0.3, tk + 0.2, eback)
            if p <= 0: continue
            x = 960 + (k - 1) * 520
            ctx.save(); ctx.translate(x, 600); SC(ctx, clamp(p, 0, 1.2)); ctx.translate(-x, -600)
            panel(ctx, x - 230, 380, 460, 440, 1.0)
            if k == 0:
                figure(ctx, x - 50, 640, 50, col); figure(ctx, x + 40, 640, 44, mixc(col, WHITE, 0.3), female=True); figure(ctx, x + 105, 640, 28, mixc(col, WHITE, 0.5))
            elif k == 1: hospital(ctx, x, 650, 190, 1.0)
            else:
                stall(ctx, x - 90, 650, 70, 1.0, t)
                risk_icon(ctx, "crash", x + 100, 620, 80, 1.0, AMBER)
            font(ctx, 40, "Black"); text(ctx, ttl, x, 720, A_(col, 1.0), align="center", spacing=6)
            font(ctx, 26, "Bold"); lines_in(ctx, sub, x, 770, 400, 34, WHITE)
            ctx.restore()
        ungroup(ctx, a4)
    # 20: the box has to balance
    a5 = P(t, T[8] - 0.3, T[8])
    if a5 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        headline(ctx, "The box has to balance", 300, t, T[8] - 0.1, 60, WHITE, hi={4})
        over = P(t, W_(20, "above") - 0.5, W_(20, "above") + 0.4)
        lin_in = 0.4 + 0.6 * math.sin(t * 2) ** 2
        def lft(c, x, y): note_stack(c, x, y, 6, 60, 1.0, denom="100")
        def rgt(c, x, y): note_stack(c, x, y, 6 + int(10 * over), 60, 1.0, denom="500")
        balance_scale(ctx, 700, 470, 0.22 * eio(over), 1.0, t, floor=860, Lb=300, hang=190, pan_w=230, left=lft, right=rgt)
        label(ctx, "PREMIUMS IN", 400, 830, 1.0, 26, AMBER2, 3)
        label(ctx, "CLAIMS OUT", 1000, 830, 1.0, 26, RED, 3)
        dry = P(t, W_(20, "dry") - 0.8, W_(20, "dry") + 0.2)
        common_box(ctx, 1480, 860, 280, 320, 1.0, fill=0.8 * (1 - dry), t=t, shake=0.0)
        chip(ctx, "THE BOX RUNS DRY", 1480, 470, P(t, W_(20, "dry") - 0.3, W_(20, "dry")), col=RED, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a5)
    ctx.restore()
ev(L(12) - 0.1, "whoosh", 0.3); ev(L(13), "build", 0.4)
for _k in range(6): ev(W_(14, "small") + _k * 0.3, "notedrop", 0.12)
ev(W_(14, "premium") - 0.3, "pop", 0.4); ev(W_(15, "claim") - 0.3, "ding", 0.35); ev(W_(15, "money"), "riffle", 0.3)
ev(L(16) - 0.2, "murmur", 0.25)
for _w in ("fire", "crash", "serious"): ev(W_(17, _w) - 0.3, "alarm" if _w == "fire" else ("brake" if _w == "crash" else "beep"), 0.25)
ev(W_(17, "year") - 0.3, "pop", 0.3); ev(W_(18, "premium") - 0.3, "notedrop", 0.4); ev(W_(18, "cover") - 0.3, "stack", 0.45)
for _w in ("life", "health", "general"): ev(W_(19, _w) - 0.3, "panelclick", 0.35)
ev(W_(20, "above") - 0.5, "weigh", 0.45); ev(W_(20, "dry") - 0.8, "drain", 0.4); ev(W_(20, "dry") - 0.2, "error", 0.3)


# =========================================================== E  how much of India is covered (21-31)
def scene_covered(ctx, t):
    T = [L(i) for i in range(21, 33)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (T[2] - 0.2, 1.0, 960, 540), (T[2] + 1.5, 1.08, 760, 560), (T[3], 1.0, 960, 540),
                             (T[5], 1.0, 960, 540), (W_(29, "july") , 1.03, 960, 560), (T[9], 1.0, 960, 540), (T[10], 1.02, 960, 540), (LE(31), 1.05, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[0], T[1] - 0.2, 2, "How much of India is covered")
    # 22-23: share of the economy, split into life and the rest
    a1 = P(t, T[1] - 0.3, T[1]) * (1 - P(t, T[3] - 0.4, T[3]))
    if a1 > 0:
        group(ctx)
        label(ctx, "INDIA'S ECONOMY, 2024", 960, 330, 1.0, 28, MUTED, 4)
        ring_bar(ctx, 260, 370, 1400, 56, [(3.7, AMBER)], P(t, T[1], T[1] + 1.2))
        odo(ctx, "3.7%", 520, 560, 110, AMBER2, P(t, W_(22, "three") - 0.2, W_(22, "percent") + 0.2))
        label(ctx, "INSURANCE PREMIUMS", 520, 620, P(t, W_(22, "premiums") - 0.2, W_(22, "premiums") + 0.2), 28, WHITE, 3)
        # zoom-in split
        sp = P(t, T[2] - 0.2, W_(23, "everything") + 0.3)
        if sp > 0:
            ctx.set_source_rgba(*AMBER[:3], 0.25 * sp); ctx.new_path(); ctx.move_to(260, 426); ctx.line_to(312, 426); ctx.line_to(1660, 720); ctx.line_to(900, 720); ctx.close_path(); ctx.fill()
            la = P(t, W_(23, "life") - 0.3, W_(23, "life") + 0.3)
            oa = P(t, W_(23, "everything") - 0.3, W_(23, "everything") + 0.3)
            ring_bar(ctx, 900, 720, 760, 70, [(2.7 * la, BLUE), (1.0 * oa, TEAL)], 1.0, total=3.7)
            label(ctx, "LIFE 2.7%", 900 + 760 * 2.7 / 3.7 / 2, 850, la, 34, BLUE, 3)
            label(ctx, "HEALTH AND", 900 + 760 * (2.7 + 0.5) / 3.7, 840, oa, 24, TEAL, 2)
            label(ctx, "OTHERS 1.0%", 900 + 760 * (2.7 + 0.5) / 3.7, 875, oa, 24, TEAL, 2)
        ungroup(ctx, a1)
    # 24-25: per person, policies and claims
    a2 = P(t, T[3] - 0.3, T[3]) * (1 - P(t, T[5] - 0.4, T[5]))
    if a2 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        pa = P(t, T[3], T[3] + 0.4) * (1 - P(t, T[4] - 0.3, T[4]) * 0.6)
        figure(ctx, 480, 860, 90, hexc("D9B24A"), pa)
        odo(ctx, "$97", 480, 400, 110, AMBER2, P(t, W_(24, "ninety") - 0.2, W_(24, "dollars") + 0.2), pa)
        label(ctx, "PREMIUM PER PERSON, A YEAR", 480, 460, pa, 26, MUTED, 3)
        qa = P(t, T[4] - 0.3, T[4])
        if qa > 0:
            n = int(14 * P(t, W_(25, "forty") - 0.3, W_(25, "policies") + 0.3)) + 1
            for k in range(n):
                policy_paper(ctx, 1060 + (k % 2) * 8, 800 - k * 20, 90, qa, rot=0.03 * ((k * 7) % 5 - 2))
            odo(ctx, "42 CRORE", 1070, 380, 72, WHITE, P(t, W_(25, "forty") - 0.2, W_(25, "crore") + 0.2), qa)
            label(ctx, "POLICIES ISSUED, 2024-25", 1070, 430, qa, 24, MUTED, 3)
            ca = P(t, W_(25, "claims") - 0.3, W_(25, "claims"))
            odo(ctx, "₹8.36 LAKH CRORE", 1480, 600, 58, GOOD, P(t, W_(25, "eight") - 0.2, W_(25, "crore", 1) + 0.2), ca)
            label(ctx, "PAID IN CLAIMS", 1480, 650, ca, 26, MUTED, 3)
        ungroup(ctx, a2)
    # 26-30: the two government schemes
    a3 = P(t, T[5] - 0.3, T[5]) * (1 - P(t, T[10] - 0.4, T[10]))
    if a3 > 0:
        group(ctx)
        ba = P(t, W_(26, "bank") - 0.3, W_(26, "bank"))
        chip(ctx, "TWO VERY LOW COST SCHEMES, SOLD THROUGH BANK ACCOUNTS", 960, 300, P(t, T[5], T[5] + 0.4) * (1 - P(t, T[9] - 0.3, T[9])), col=BLUE, size=28, fill=0.2)
        sk = P(t, T[9], W_(30, "raised") + 0.2)
        j1 = P(t, T[6] - 0.3, T[6] + 0.2, eback); j2 = P(t, T[7] - 0.3, T[7] + 0.2, eback)
        c1 = "27.84 CRORE ENROLMENTS" if t > W_(29, "twenty", 1) else None
        c2 = "58.78 CRORE ENROLMENTS" if t > W_(29, "fifty") else None
        st = P(t, W_(30, "three") - 0.3, W_(30, "four") + 0.2)
        st2 = P(t, W_(30, "twelve") - 0.3, W_(30, "twenty", 2) + 0.2)
        def sc(x, y, p, **kw):
            if p <= 0: return
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-x, -y); scheme_card(ctx, x, y, 720, 360, 1.0, **kw); ctx.restore()
        sc(540, 560, j1, title="JEEVAN JYOTI", cover="₹2 LAKH", price="₹436", col=BLUE, icon="life", count=c1,
           old_price="₹330" if sk > 0 else None, strike_p=st)
        sc(1380, 560, j2, title="SURAKSHA", cover="₹2 LAKH", price="₹20", col=AMBER, icon="shield", count=c2,
           old_price="₹12" if sk > 0 else None, strike_p=st2)
        label(ctx, "LIFE COVER", 540, 790, j1, 26, BLUE, 3)
        label(ctx, "ACCIDENT COVER", 1380, 790, j2, 26, AMBER2, 3)
        jc = P(t, W_(29, "july") - 0.3, W_(29, "july"))
        chip(ctx, "BY JULY 2026", 960, 870, jc * (1 - P(t, T[9] - 0.3, T[9])), col=AMBER, size=26, fill=0.18)
        ch = P(t, W_(30, "claims") - 0.3, W_(30, "claims"))
        chip(ctx, "2022: CLAIMS RAN WELL ABOVE PREMIUMS, SO PRICES ROSE", 960, 300, ch, col=RED, size=28, fill=0.95, tcol=INK)
        chip(ctx, "THE BOX AT WORK", 960, 870, P(t, T[9] + 0.2, T[9] + 0.6), col=AMBER, size=26, fill=0.18)
        ungroup(ctx, a3)
    # 31: health cards
    a4 = P(t, T[10] - 0.3, T[10])
    if a4 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        hospital(ctx, 1420, 860, 330, a4, 0.7)
        n = int(9 * P(t, W_(31, "forty") - 0.4, W_(31, "lakh") + 0.3)) + 1
        for k in range(n):
            health_card(ctx, 600 + (k - 4) * 26, 700 - abs(k - 4) * 4, 380, a4, ang=(k - 4) * 0.07, title="AYUSHMAN BHARAT", sub="FREE HOSPITAL CARE")
        odo(ctx, "43.5 CRORE CARDS", 600, 330, 64, GOOD, P(t, W_(31, "forty") - 0.2, W_(31, "lakh") + 0.2), a4)
        label(ctx, "ISSUED BY FEBRUARY 2026", 600, 382, a4 * P(t, W_(31, "february") - 0.3, W_(31, "february")), 24, MUTED, 3)
        chip(ctx, "FOR ELIGIBLE FAMILIES, IN LISTED HOSPITALS", 1100, 920 - 20, P(t, W_(31, "eligible") - 0.3, W_(31, "eligible")), col=GOOD, size=26, fill=0.18)
        ungroup(ctx, a4)
    ctx.restore()
    src_tag(ctx, SRC_P, P(t, T[1], T[1] + 0.4) * (1 - P(t, T[5] - 0.3, T[5])))
    src_tag(ctx, SRC_S, P(t, T[5], T[5] + 0.4) * (1 - P(t, T[9] - 0.3, T[9])))
    src_tag(ctx, SRC_R, P(t, T[9], T[9] + 0.4) * (1 - P(t, T[10] - 0.3, T[10])))
    src_tag(ctx, SRC_A, P(t, T[10], T[10] + 0.4) * (1 - P(t, LE(31) + 0.2, LE(31) + 0.5)))
ev(L(21) - 0.1, "whoosh", 0.3); ev(L(22), "slide", 0.35); ev(W_(22, "three") - 0.2, "rise", 0.35)
ev(W_(23, "life") - 0.3, "panelclick", 0.35); ev(W_(23, "everything") - 0.3, "panelclick", 0.3)
ev(W_(24, "ninety") - 0.2, "pop", 0.35); ev(W_(25, "forty") - 0.3, "paper", 0.4); ev(W_(25, "claims") - 0.3, "register", 0.35)
ev(W_(26, "bank") - 0.3, "pop", 0.3); ev(L(27) - 0.3, "flip", 0.4); ev(L(28) - 0.3, "flip", 0.4)
ev(W_(29, "twenty", 1) - 0.1, "counter", 0.3); ev(W_(29, "fifty") - 0.1, "counter", 0.3)
ev(W_(30, "claims") - 0.3, "error", 0.3); ev(W_(30, "three") - 0.2, "scratch", 0.35); ev(W_(30, "twelve") - 0.2, "scratch", 0.35)
ev(L(31) - 0.2, "riffle", 0.4); ev(W_(31, "forty") - 0.2, "stack", 0.3)


# =========================================================== F  why so many are left out (32-41)
def scene_left(ctx, t):
    T = [L(i) for i in range(32, 43)]
    ctx.save(); cam(ctx, t, [(T[0], 1.02, 960, 540), (T[1], 1.0, 960, 540), (W_(34, "refused") + 0.3, 1.06, 1100, 560), (T[3], 1.0, 960, 540),
                             (T[4], 1.02, 960, 540), (T[5], 1.0, 960, 540), (T[6], 1.03, 960, 560), (T[8], 1.0, 960, 540), (LE(41), 1.04, 960, 560)], wob=0.35)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[0], T[1] - 0.2, 3, "Why so many are still left out")
    # reason chips row
    ra = P(t, T[1] - 0.2, T[1] + 0.2) * (1 - P(t, T[6] - 0.3, T[6]))
    if ra > 0:
        for k, (s, tk) in enumerate((("1  TRUST", T[1]), ("2  MONEY", T[4]), ("3  WORK", T[5]))):
            on = P(t, tk - 0.3, tk)
            nxt = (T[4], T[5], T[6])[k]
            hot = on * (1 - P(t, nxt - 0.3, nxt))
            chip(ctx, s, 640 + k * 320, 300, ra * (0.35 + 0.65 * on), col=AMBER if hot > 0.5 else SLATE, size=28, fill=0.95 if hot > 0.5 else 0.2, tcol=INK if hot > 0.5 else WHITE)
    # 33-35 trust
    a1 = P(t, T[1] - 0.3, T[1]) * (1 - P(t, T[4] - 0.4, T[4]))
    if a1 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        pa = P(t, W_(33, "premium") - 0.3, W_(33, "premium"))
        banknote(ctx, 420, 600, 70, pa, denom="100")
        label(ctx, "PAID TODAY", 420, 720, pa, 30, AMBER2, 4)
        ar = P(t, W_(33, "promise") - 0.5, W_(33, "promise"))
        if ar > 0:
            ctx.set_source_rgba(*WHITE[:3], 0.6 * ar); ctx.set_line_width(6); ctx.new_path(); ctx.move_to(570, 600); ctx.line_to(mix(570, 860, ar), 600); ctx.stroke()
            ctx.new_path(); ctx.move_to(mix(570, 860, ar) + 16, 600); ctx.line_to(mix(570, 860, ar) - 8, 584); ctx.line_to(mix(570, 860, ar) - 8, 616); ctx.close_path(); ctx.fill()
        fine = P(t, W_(34, "small") - 0.4, W_(34, "print") + 0.2)
        promise_slip(ctx, 1120, 580, 380, 480, ar, fine=fine, stamp_p=P(t, W_(34, "refused") - 0.2, W_(34, "refused") + 0.15))
        label(ctx, "A PROMISE FOR TOMORROW", 1120, 880 - 20, ar * (1 - P(t, W_(34, "small") - 0.6, W_(34, "small") - 0.2)), 28, WHITE, 3)
        sl = P(t, W_(34, "slow") - 0.3, W_(34, "slow"))
        hourglass(ctx, 1500, 520, 70, 1 - P(t, W_(34, "slow"), W_(34, "slow") + 3, LIN), sl, t)
        label(ctx, "SLOW", 1500, 640, sl, 28, RED, 4)
        mg = P(t, W_(34, "small") - 0.4, W_(34, "small"))
        if mg > 0: magnifier(ctx, 1170, 790, 70, mg)
        ms = P(t, T[3] - 0.3, T[3])
        chip(ctx, "MIS-SELLING: \"A SIGNIFICANT CONCERN\"", 1120, 880 - 20, ms, col=RED, size=28, fill=0.95, tcol=INK)
        bt = P(t, W_(34, "stop") - 0.3, W_(34, "stop"))
        label(ctx, "TRUST GOES", 420, 820, bt, 30, RED, 4)
        ungroup(ctx, a1)
    # 36 money
    a2 = P(t, T[4] - 0.3, T[4]) * (1 - P(t, T[5] - 0.4, T[5]))
    if a2 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        wallet(ctx, 560, 600, 120, 1.0, fill=0.25 * (1 - P(t, W_(36, "month") - 0.3, W_(36, "month") + 0.6)))
        label(ctx, "JUST ABOUT MANAGES EACH MONTH", 560, 760, P(t, W_(36, "manages") - 0.3, W_(36, "manages")), 26, MUTED, 3)
        q = P(t, W_(36, "paying") - 0.3, W_(36, "never") + 0.2)
        common_box(ctx, 1340, 820, 240, 280, q, fill=0.3, t=t)
        fly_note(ctx, 560, 560, 1340, 560, P(t, W_(36, "paying"), W_(36, "paying") + 1.2), 28, 1.0, 160)
        chip(ctx, "MAY NEVER BE USED", 1340, 460, P(t, W_(36, "never") - 0.3, W_(36, "never")), col=SLATE, size=28, fill=0.25, tcol=WHITE)
        chip(ctx, "FEELS LIKE A LOSS", 1340, 400 - 10, P(t, W_(36, "loss") - 0.3, W_(36, "loss")), col=RED, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a2)
    # 37 work
    a3 = P(t, T[5] - 0.3, T[5]) * (1 - P(t, T[6] - 0.4, T[6]))
    if a3 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        sa = P(t, W_(37, "themselves") - 0.4, W_(37, "themselves"))
        stall(ctx, 560, 860, 110, sa, t)
        label(ctx, "WORKS FOR THEMSELVES", 560, 420, sa, 28, WHITE, 3)
        chip(ctx, "NO EMPLOYER COVER", 560, 490, P(t, W_(37, "no") - 0.3, W_(37, "no")), col=RED, size=28, fill=0.95, tcol=INK)
        oa = P(t, W_(37, "employer") - 0.4, W_(37, "employer"))
        office(ctx, 1360, 860, 150, oa * 0.9, 1.0)
        label(ctx, "A SALARIED JOB", 1360, 420, oa * 0.9, 28, MUTED, 3)
        if oa > 0:
            shield_x, shield_y = 1500, 560
            ctx.set_source_rgba(*GOOD[:3], 0.9 * oa); ctx.set_line_width(8); ctx.new_path()
            s_ = 90; ctx.move_to(shield_x, shield_y - 0.5 * s_); ctx.line_to(shield_x + 0.42 * s_, shield_y - 0.32 * s_); ctx.curve_to(shield_x + 0.42 * s_, shield_y + 0.1 * s_, shield_x + 0.22 * s_, shield_y + 0.38 * s_, shield_x, shield_y + 0.5 * s_)
            ctx.curve_to(shield_x - 0.22 * s_, shield_y + 0.38 * s_, shield_x - 0.42 * s_, shield_y + 0.1 * s_, shield_x - 0.42 * s_, shield_y - 0.32 * s_); ctx.close_path(); ctx.stroke()
            label(ctx, "COVER BOUGHT BY EMPLOYER", 1360, 470, oa, 24, GOOD, 2)
        ungroup(ctx, a3)
    # 38-40 goal, law, hope
    a4 = P(t, T[6] - 0.3, T[6]) * (1 - P(t, T[9] - 0.4, T[9]))
    if a4 > 0:
        group(ctx)
        ga = P(t, T[6], T[6] + 0.4) * (1 - P(t, T[7] - 0.3, T[7]) * 0.5)
        cal45(ctx, 520, 340, 320, "GOAL", "2047", ga)
        label(ctx, "INSURANCE FOR ALL", 520, 760, ga * P(t, W_(38, "insurance") - 0.3, W_(38, "insurance")), 32, AMBER2, 4)
        la = P(t, T[7] - 0.3, T[7])
        if la > 0:
            label(ctx, "FOREIGN OWNERSHIP OF AN INDIAN INSURER ALLOWED", 1330, 360, la, 24, MUTED, 2)
            v = mix(74, 100, P(t, W_(39, "all", 1) - 0.2, W_(39, "all", 1) + 0.8))
            ring_bar(ctx, 1000, 420, 660, 50, [(v, BLUE)], 1.0)
            font(ctx, 64, "Black"); text(ctx, f"{int(round(v))}%", 1330, 560, A_(WHITE, la), align="center")
            label(ctx, "A NEW LAW IN 2025, UP FROM 74%", 1330, 610, la * P(t, W_(39, "seventy") - 0.3, W_(39, "seventy")), 24, MUTED, 2)
        ha = P(t, T[8] - 0.3, T[8])
        if ha > 0:
            for k in range(4):
                q = P(t, W_(40, "competition") - 0.4 + k * 0.12, W_(40, "competition") + k * 0.12, eback)
                common_box(ctx, 1060 + k * 180, 870, 120, 140, clamp(q), fill=0.5, t=t, label="INSURER")
            chip(ctx, "THE HOPE: SIMPLER, CHEAPER POLICIES", 1330, 690, P(t, W_(40, "simpler") - 0.3, W_(40, "simpler")), col=GOOD, size=26, fill=0.95, tcol=INK)
        ungroup(ctx, a4)
    # 41 not advice
    a5 = P(t, T[9] - 0.3, T[9])
    if a5 > 0:
        group(ctx); ground(ctx, 860, 1.0)
        promise_slip(ctx, 960, 560, 400, 500, a5, fine=1.0)
        mz = P(t, W_(41, "fine") - 0.5, W_(41, "fine"))
        magnifier(ctx, mix(1200, 1010, mz), mix(500, 760, mz), 80, a5)
        chip(ctx, "NOT ADVICE ON ANY POLICY", 960, 300, P(t, T[9], T[9] + 0.4), col=AMBER, size=30, fill=0.95, tcol=INK)
        label(ctx, "EVERY POLICY IS DIFFERENT: READ THE FINE PRINT", 960, 880 - 20, P(t, W_(41, "fine") - 0.3, W_(41, "fine")), 26, WHITE, 3)
        ungroup(ctx, a5)
    ctx.restore()
    src_tag(ctx, SRC_M, P(t, T[3], T[3] + 0.4) * (1 - P(t, T[4] - 0.3, T[4])))
    src_tag(ctx, SRC_P, P(t, T[6], T[6] + 0.4) * (1 - P(t, T[8] - 0.3, T[8])))
ev(L(32) - 0.1, "whoosh", 0.3); ev(W_(33, "premium") - 0.3, "notedrop", 0.35); ev(W_(33, "promise") - 0.4, "paper", 0.35)
ev(W_(34, "slow") - 0.3, "clocktick", 0.35); ev(W_(34, "refused") - 0.2, "stamp", 0.5); SHAKE.append((W_(34, "refused"), 0.4))
ev(L(35) - 0.3, "pop", 0.3)
ev(L(36) - 0.3, "panelclick", 0.35); ev(W_(36, "paying"), "notedrop", 0.3); ev(W_(36, "loss") - 0.3, "error", 0.25)
ev(L(37) - 0.3, "panelclick", 0.35); ev(W_(37, "no") - 0.3, "pop", 0.3); ev(W_(37, "employer") - 0.3, "chime", 0.25)
ev(L(38) - 0.2, "pageturn", 0.4); ev(W_(39, "all", 1) - 0.2, "rise", 0.35)
for _k in range(4): ev(W_(40, "competition") - 0.4 + _k * 0.12, "pop", 0.15)
ev(W_(40, "simpler") - 0.3, "chime", 0.3); ev(L(41) - 0.2, "paper", 0.35)


# =========================================================== G  recap (42-45)
def scene_recap(ctx, t):
    t0 = L(42)
    stage(ctx, 1.0, 0, grid=0.3)
    headline(ctx, "Let us put it together", 300, t, t0, 60, WHITE, hi={4})
    cards = ((L(43), "A SHARED BOX", "Many pay a small premium so the few in trouble get a large claim", "box"),
             (L(44), "ABOUT 3.7% OF THE ECONOMY", "Premiums in 2024, mostly life insurance", "bar"),
             (L(45), "SCHEMES REACH MANY CRORE", "But trust, money and the kind of work keep many out", "shield"))
    for k, (tk, ttl, sub, kind) in enumerate(cards):
        p = P(t, tk - 0.3, tk + 0.2, eback)
        if p <= 0: continue
        x = 960 + (k - 1) * 540
        ctx.save(); ctx.translate(x, 620); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-x, -620)
        panel(ctx, x - 240, 420, 480, 420, 1.0)
        if kind == "box": common_box(ctx, x, 620, 140, 160, 1.0, fill=0.6, t=t)
        elif kind == "bar":
            ring_bar(ctx, x - 170, 520, 340, 40, [(2.7, BLUE), (1.0, TEAL)], 1.0, total=3.7)
            label(ctx, "LIFE   OTHERS", x, 600, 1.0, 22, MUTED, 3)
        else:
            scheme_card(ctx, x, 540, 300, 150, 1.0, title="SCHEME", cover="₹2 LAKH", price="₹20", col=AMBER, icon="shield")
        font(ctx, 28, "Black"); text(ctx, ttl, x, 690, A_(AMBER2, 1.0), align="center", spacing=2)
        font(ctx, 24, "Bold"); lines_in(ctx, sub, x, 740, 420, 32, WHITE)
        ctx.restore()
ev(L(42) - 0.1, "whoosh", 0.3)
for _i in (43, 44, 45): ev(L(_i) - 0.3, "panelclick", 0.4)


# =========================================================== H  take-away (46-47)
def scene_take(ctx, t):
    t0, t1 = L(46), L(47)
    ctx.save(); cam(ctx, t, [(t0, 1.04, 960, 540), (t1, 1.0, 960, 540), (LE(47), 1.06, 960, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.2)
    op = P(t, W_(47, "promise") - 0.6, W_(47, "promise"))
    headline(ctx, "One thing to take with you", 300, t, t0, 64, WHITE, hi={1}, a=1 - op)
    a = P(t, t1 - 0.4, t1)
    if a > 0:
        group(ctx); ground(ctx, 860, 1.0)
        rain(ctx, t, 0.55 * (1 - 0.4 * op), -100, W + 100, 0, 860)
        if op > 0:
            ctx.save(); ctx.rectangle(0, 0, W, 858); ctx.clip()
            umbrella(ctx, 960, 610, mix(0.5, 1.9, eo3(op)), op, op, col=BLUE)
            ctx.restore()
        for k in range(5):
            bungalow(ctx, 560 + k * 200, 860, 110, 1.0, 0.75, t=t)
        bt = P(t, W_(47, "bet") - 0.3, W_(47, "bet"))
        chip(ctx, "NOT A BET YOU HOPE TO WIN", 960, 440, bt * (1 - P(t, W_(47, "promise") - 0.3, W_(47, "promise"))), col=SLATE, size=32, fill=0.3, tcol=WHITE)
        chip(ctx, "A PROMISE YOU HOPE NEVER TO USE", 960, 440, op, col=AMBER, size=34, fill=0.95, tcol=INK)
        chip(ctx, "THE LOSS YOU NEVER CARRY ALONE", 960, 520, P(t, W_(47, "alone") - 0.6, W_(47, "alone")), col=GOOD, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    ctx.restore()
ev(L(46) - 0.1, "whoosh", 0.3); ev(L(47) - 0.3, "rainloop", 0.35); ev(W_(47, "promise") - 0.5, "umbrella", 0.5); ev(W_(47, "alone") - 0.5, "chime", 0.35)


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
    text(ctx, "Data: Finance Ministry via PIB, and a news report on the insurance regulator. Sources in the description.", 960, 960, A_(MUTED, 0.8 * a), align="center")
    text(ctx, "For learning only, not financial advice.", 960, 990, A_(MUTED, 0.8 * a), align="center")


# =========================================================== edit plan
EXIT_T = LE(47) + 0.7
OUT_T = EXIT_T
ev(EXIT_T + 0.1, "chime", 0.3)
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_story, "canopy", 1.0), (L(10) - 0.3, scene_q, "cut", 0.18), (L(12) - 0.6, scene_works, "zoom", 0.6),
    (L(21) - 0.6, scene_covered, "canopy", 1.0), (L(32) - 0.6, scene_left, "zoom", 0.6),
    (L(42) - 0.4, scene_recap, "zoom", 0.6), (L(46) - 0.6, scene_take, "canopy", 1.0),
    (EXIT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "One housing society, one common box"), (L(10), "Three questions"), (L(12), "How insurance works"),
            (L(21), "How much of India is covered"), (L(32), "Why so many are left out"), (L(42), "Recap"), (L(46), "One thing to take"), (EXIT_T, "")]
HIDE = [(LE(47) + 0.5, DUR + 1)]
QSPAN = [(L(12), L(21)), (L(21), L(32)), (L(32), L(42))]
QLAB = ("HOW IT WORKS", "HOW MUCH COVERED", "WHY LEFT OUT")
TRACK_END = L(42)
TRACK_HIDE = [(L(12) - 0.6, L(13) + 0.3), (L(21) - 0.6, L(22) + 0.3), (L(32) - 0.6, L(33) + 0.3)]
LEAKS = [L(10) - 0.3, L(26) - 0.3, L(38) - 0.3, L(42) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(42), L(42) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "four"), W_(1, "three"), W_(5, "ten"), W_(6, "eight"), W_(22, "three"), W_(24, "ninety"), W_(25, "forty"), W_(25, "eight"), W_(29, "twenty", 1), W_(29, "fifty"), W_(31, "forty")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(6, "tree") - 1.0, W_(17, "few") - 0.5, W_(22, "three") - 0.5, W_(34, "refused") - 0.5, W_(47, "promise") - 0.5],
           progB=[(L(21), L(32))], progC=L(38), intro=L(3),
           beat=[(L(13) + 0.4, L(21) - 0.4), (L(22), L(32) - 0.4), (L(33), L(42) - 0.4), (L(43), L(46) - 0.4)],
           bass0=L(3) + 0.4, take=L(46),
           arp=[(L(4), L(10) - 0.4), (L(38), L(41) - 0.4), (LE(47) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(43) + 0.2], outro=LE(47) + 0.9)
