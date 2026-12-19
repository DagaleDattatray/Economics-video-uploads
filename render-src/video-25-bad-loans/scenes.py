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
from obj4 import factory, key, cloud
from obj5 import *
from obj5 import person as person5
from obj6 import *
from obj7 import light_leak, figure, day_ring
from obj18 import SCy
from obj19 import bank
from obj14 import tractor
from obj9 import stall
from obj15 import house_icon
from obj21 import magnifier
from obj20 import price_tag
from obj25 import *

SRC_FSR = "Source: RBI Financial Stability Report, June 2026"
SRC_PIB = "Source: PIB, Ministry of Finance, Dec 2025"
SRC_RULE = "Rule: Reserve Bank of India"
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

def stall_bg(ctx, a=1.0):
    """a fruit seller's stall: warm back wall and a striped awning"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("1B1E33")[:3], a); g.add_color_stop_rgba(1, *hexc("2A2233")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    for k in range(-4, 26):
        x = -400 + k * 110
        ctx.set_source_rgba(*(AMBER if k % 2 == 0 else WHITE)[:3], 0.85 * a)
        ctx.move_to(x, -400); ctx.line_to(x + 110, -400); ctx.line_to(x + 110, 60); ctx.arc(x + 55, 60, 55, 0, math.pi); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("3A2A1C")[:3], a); ctx.rectangle(-400, 980, W + 800, 500); ctx.fill()
    ctx.set_source_rgba(*WOOD[:3], a); ctx.rectangle(-400, 970, W + 800, 18); ctx.fill()

R11 = [3, 14, 27, 33, 48, 55, 61, 72, 80, 89, 95]          # mangoes that rot in the hook
R2 = [33, 72]                                               # what is left in 2026 (one whole, one most of the way)

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t1, t2 = L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.1, 820, 560), (W_(0, "eleven"), 1.0, 960, 540), (t1, 1.0, 960, 540), (t2, 1.03, 960, 540)], wob=0.4)
    stall_bg(ctx)
    ro = P(t, W_(0, "eleven") - 0.6, W_(0, "eleven") + 0.6)
    fx_ = P(t, W_(1, "fallen") - 0.5, W_(1, "two") + 0.3)
    def rot(k):
        if k in R11:
            base = ro * clamp(1.2 - R11.index(k) * 0.02)
            if k in R2: return base * (1.0 if k == 33 else mix(1.0, 0.8, fx_))
            return base * (1 - fx_)
        if k == 40: return 0.25 * ro * (1 - fx_)
        return 0.0
    pop = lambda k: P(t, 0.05 + (k % 10) * 0.03 + (k // 10) * 0.04, 0.45 + (k % 10) * 0.03 + (k // 10) * 0.04, eback)
    mango_crate(ctx, 640, 520, 760, 600, 1.0, rot=rot, pop=pop, t=t)
    a1 = 1 - P(t, t1 - 0.3, t1)
    if a1 > 0:
        group(ctx)
        chip(ctx, "MARCH 2018", 1440, 250, P(t, 0.3, 0.8), size=28)
        label(ctx, "MORE THAN", 1440, 360, P(t, W_(0, "more") - 0.3, W_(0, "more")), 28, MUTED, 4)
        odo(ctx, "11", 1440, 560, 220, CORAL, P(t, W_(0, "eleven") - 0.4, W_(0, "eleven") + 0.4))
        label(ctx, "RUPEES GONE BAD", 1440, 640, P(t, W_(0, "bad") - 0.3, W_(0, "bad")), 34, WHITE, 3)
        label(ctx, "OUT OF EVERY ₹100 LENT", 1440, 690, P(t, W_(0, "hundred") - 0.3, W_(0, "hundred")), 26, MUTED, 3)
        ungroup(ctx, a1)
    a2 = P(t, t1 - 0.2, t1 + 0.3)
    if a2 > 0:
        group(ctx)
        chip(ctx, "MARCH 2026", 1440, 250, 1.0, size=28, col=GREEN, tcol=GOOD)
        label(ctx, "BELOW", 1440, 360, P(t, W_(1, "below") - 0.3, W_(1, "below")), 28, MUTED, 4)
        odo(ctx, "1.8", 1440, 560, 220, GOOD, P(t, W_(1, "two") - 0.4, W_(1, "two") + 0.5))
        label(ctx, "RUPEES GONE BAD", 1440, 640, 1.0, 34, WHITE, 3)
        label(ctx, "LOWEST IN DECADES", 1440, 690, P(t, W_(1, "lowest") - 0.3, W_(1, "lowest")), 26, GOOD, 3)
        ungroup(ctx, a2)
    label(ctx, "ONE MANGO = ₹1 LENT", 1450, 790, P(t, 0.8, 1.4) * (1 - P(t, t2 - 0.4, t2)), 22, AMBER2, 4)
    ctx.restore()
    if t > t2 - 0.3:
        b = P(t, t2 - 0.3, t2)
        dim(ctx, b); bubble(ctx, 110, 470, 1700, 150, b)
        headline(ctx, "What is a bad loan, and how did banks clean them up?", 555, t, t2 - 0.1, 50, WHITE, hi={3, 4}, a=b)
    src_tag(ctx, SRC_PIB if t < t1 else SRC_FSR, P(t, 0.4, 1.0) * (1 - P(t, t1 - 0.3, t1) * (1 - P(t, t1, t1 + 0.3))))
ev(0.05, "crate", 0.5); ev(0.2, "riser", 0.3)
for _k in range(4): ev(0.2 + _k * 0.12, "pop", 0.2)
ev(W_(0, "eleven") - 0.5, "squelch", 0.55); ev(W_(0, "eleven") - 0.4, "tick", 0.4); ev(W_(0, "bad") - 0.2, "impact", 0.45)
SHAKE.append((W_(0, "bad") - 0.15, 0.35))
ev(W_(1, "fallen") - 0.4, "whooshup", 0.35); ev(W_(1, "two") - 0.3, "tick", 0.4); ev(W_(1, "lowest") - 0.2, "chime", 0.45); ev(L(2) - 0.3, "swish", 0.4)

# =========================================================== B  the crate (3-7)
def scene_crate(ctx, t):
    t3, t4, t5, t6, t7 = L(3), L(4), L(5), L(6), L(7)
    pick = 45
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.25, 960, 620), (t3 + 1.2, 1.0, 960, 540), (t4, 1.0, 960, 540), (W_(4, "mango") + 0.2, 1.35, 900, 520),
                             (LE(4) + 0.1, 1.3, 900, 520), (t5 + 0.3, 1.0, 960, 540), (t7, 1.02, 960, 540), (LE(7), 1.12, 960, 560)], wob=0.4)
    stall_bg(ctx)
    drop = P(t, t3 - 0.5, t3 + 0.2, eo5)
    cy = mix(-300, 560, drop)
    lift = win(t, W_(4, "mango") - 0.3, LE(4) + 0.4, 0.4, 0.5)
    rot_a = P(t, W_(6, "rot") - 0.5, W_(6, "rot") + 0.6)
    spread = P(t, W_(7, "spreads") - 0.4, LE(7) + 0.4)
    seeds = [22, 47, 68, 84]
    def rot(k):
        if k in seeds: return rot_a
        if spread <= 0: return 0.0
        r0, c0 = divmod(k, 10); best = 9
        for s in seeds:
            r1, c1 = divmod(s, 10); best = min(best, max(abs(r0 - r1), abs(c0 - c1)))
        return clamp(spread * 2.2 - best * 0.75) * 0.9
    gl = win(t, W_(5, "fresh"), W_(6, "rot") - 0.1, 0.3, 0.4)
    pop = lambda k: P(t, t3 + 0.1 + (k % 10) * 0.025 + (k // 10) * 0.05, t3 + 0.5 + (k % 10) * 0.025 + (k // 10) * 0.05, eback)
    mango_crate(ctx, 960, cy, 900, 640, 1.0, rot=rot, pop=pop, glow_fn=lambda k: gl if k not in seeds else 0.0,
                hide=lambda k: k == pick and lift > 0.02, t=t)
    if lift > 0.02:
        mx, my, r = mango_xy(960, cy, 900, 640, pick)
        lx, ly = mix(mx, 900, eio(lift)), mix(my, 380, eio(lift))
        glow(ctx, lx, ly, 160, AMBER, 0.4 * lift)
        mango(ctx, lx, ly, r * mix(1, 2.4, eio(lift)), 0.0, 1.0, seed=pick)
        ta = P(t, W_(4, "loan") - 0.3, W_(4, "loan") + 0.2) * lift
        chip(ctx, "ONE LOAN", 900, 230, ta, size=30)
        chip(ctx, "BACK WITH INTEREST", 900, 530, P(t, W_(4, "back") - 0.3, W_(4, "back")) * lift, size=28, fill=0.92, tcol=INK)
    label(ctx, "FRESH = PAID ON TIME", 960, 170, win(t, W_(5, "fresh"), W_(6, "rot") - 0.1), 40, GOOD, 3)
    ra = win(t, W_(6, "rot") - 0.2, L(7) + 0.4)
    if ra > 0:
        x, y, r = mango_xy(960, cy, 900, 640, 47)
        callout(ctx, t, W_(6, "bad") - 0.3, x, y, 1560, 300, "BAD LOANS", col=CORAL, size=32, t1=L(7) + 0.4)
    va = P(t, W_(7, "value") - 0.6, W_(7, "value"))
    if va > 0:
        panel(ctx, 1500, 380, 300, 170, va, r=18)
        label(ctx, "CRATE VALUE", 1650, 430, va, 22, MUTED, 3)
        meter(ctx, 1530, 480, 240, mix(1.0, 0.55, P(t, W_(7, "value") - 0.3, LE(7) + 0.6)), va, col=CORAL)
    ctx.restore()
    example_tag(ctx, P(t, t3, t3 + 0.4) * (1 - P(t, LE(7) + 0.3, LE(7) + 0.7)))
ev(L(3) - 0.5, "whoosh", 0.3); ev(L(3) + 0.1, "crate", 0.6)
for _k in range(5): ev(L(3) + 0.15 + _k * 0.1, "pop", 0.2)
ev(W_(4, "mango") - 0.3, "whooshup", 0.35); ev(W_(4, "loan") - 0.2, "pop", 0.45); ev(W_(4, "back") - 0.2, "coins", 0.35)
ev(W_(5, "fresh") - 0.2, "chime", 0.35); ev(W_(6, "rot") - 0.4, "squelch", 0.6); ev(W_(6, "bad") - 0.2, "pop", 0.4)
ev(W_(7, "spreads") - 0.3, "squelch", 0.45); ev(W_(7, "spreads") + 0.3, "squelch", 0.35); ev(W_(7, "value") - 0.3, "fall", 0.35)

# =========================================================== C  three questions (8-9)
def scene_q(ctx, t):
    t8 = L(8)
    ctx.save(); cam(ctx, t, [(t8 - 0.3, 1.04, 960, 540), (L(10), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 250, t, t8 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHAT MAKES A LOAN GO BAD?", "makes"), ("WHY DID SO MANY GO BAD?", "why"), ("HOW WERE THEY CLEANED UP?", "cleaned"))):
        q = P(t, W_(9, w_) - 0.3, W_(9, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            mango(ctx, x - 70, y + 10, 70, 0.0, seed=1); mango(ctx, x + 80, y + 10, 70, 1.0, seed=4)
            arrow(ctx, x - 20, y + 10, x + 20, y + 10, 1.0, MUTED, lw=6, head=14)
        elif k == 1:
            project_icon(ctx, "power", x - 90, y + 90, 130, 1.0, t, stuck=1.0)
            project_icon(ctx, "steel", x + 90, y + 90, 130, 1.0, t, stuck=1.0)
        else:
            coin_box(ctx, x, y + 100, 170, 200, 0.7, 1.0, label=None)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("makes", "why", "cleaned"): ev(W_(9, _w) - 0.3, "pop", 0.5)

# =========================================================== D  what makes a loan go bad (10-17)
def scene_ninety(ctx, t):
    t10, t11, t12, t13, t14 = L(10), L(11), L(12), L(13), L(14)
    ctx.save(); cam(ctx, t, [(t10 - 0.4, 1.0, 960, 540), (t11, 1.0, 960, 540), (t13, 1.04, 960, 560), (t14 - 0.2, 1.0, 960, 540), (LE(14), 1.03, 960, 540)], wob=0.4)
    q_heading(ctx, t, t10, t11 + 0.1, 1, "What makes a loan go bad")
    ca = P(t, t11 - 0.2, t11 + 0.3) * (1 - P(t, t14 - 0.4, t14))
    if ca > 0:
        group(ctx)
        hi3 = win(t, W_(13, "three"), LE(13) + 0.2, 0.2, 0.3)
        for k, m in enumerate(("JAN", "FEB", "MAR")):
            p = P(t, W_(11, "stops") - 0.3 + k * 0.25, W_(11, "stops") + 0.1 + k * 0.25, eback)
            x = 560 + k * 300
            ctx.save(); ctx.translate(x, 480); SC(ctx, clamp(p, 0, 1.1) * (1 + 0.08 * hi3)); ctx.translate(-x, -480)
            month_sheet(ctx, x, 480, 230, m, P(t, W_(11, "ninety") - 0.5 + k * 0.3, W_(11, "ninety") - 0.1 + k * 0.3), 1.0)
            ctx.restore()
        odo(ctx, "90", 1560, 470, 180, CORAL, P(t, W_(11, "ninety") - 0.4, W_(11, "ninety") + 0.4))
        label(ctx, "DAYS UNPAID", 1560, 530, P(t, W_(11, "days") - 0.3, W_(11, "days")), 30, WHITE, 3)
        label(ctx, "THE LOAN STOPS EARNING", 860, 730, P(t, W_(11, "earning") - 0.4, W_(11, "earning")), 40, AMBER2, 3)
        na = P(t, t12 - 0.3, t12 + 0.2)
        if na > 0:
            chip(ctx, "NON PERFORMING ASSET (NPA)", 860, 815, na, size=30, col=MUTED, tcol=WHITE)
            chip(ctx, "= A BAD LOAN", 1270, 815, P(t, W_(12, "bad") - 0.4, W_(12, "bad")), size=30, col=CORAL, tcol=WHITE)
        label(ctx, "ABOUT 3 MISSED PAYMENTS IN A ROW", 960, 220, hi3, 36, WHITE, 3)
        ungroup(ctx, ca)
    ta = P(t, t14 - 0.3, t14 + 0.3)
    if ta > 0:
        group(ctx)
        ground(ctx, 820, 1.0)
        house(ctx, 640, 820, 1.5, P(t, t14 - 0.2, t14 + 1.0), WHITE, 1.0, fillc=AMBER)
        label(ctx, "THE HOUSE IS STILL THERE", 640, 900, P(t, W_(14, "house") - 0.3, W_(14, "house")), 28, WHITE, 3)
        for k, m in enumerate(("JAN", "FEB", "MAR")):
            p = P(t, W_(14, "rent") - 0.3 + k * 0.2, W_(14, "rent") + 0.1 + k * 0.2, eback)
            x = 1180 + k * 210
            ctx.save(); ctx.translate(x, 520); SC(ctx, clamp(p, 0, 1.1)); ctx.translate(-x, -520)
            month_sheet(ctx, x, 520, 170, m, P(t, W_(14, "three") - 0.3 + k * 0.2, W_(14, "three") + 0.1 + k * 0.2), 1.0)
            ctx.restore()
        label(ctx, "NO RENT FOR 3 MONTHS", 1390, 700, P(t, W_(14, "three") - 0.2, W_(14, "three") + 0.3), 30, CORAL, 3)
        label(ctx, "BUT THE INCOME HAS STOPPED", 1390, 900, P(t, W_(14, "income") - 0.3, W_(14, "income")), 28, AMBER2, 3)
        ungroup(ctx, ta)
    ctx.restore()
    src_tag(ctx, SRC_RULE, ca * P(t, W_(11, "reserve") - 0.3, W_(11, "reserve")))
    example_tag(ctx, P(t, t14, t14 + 0.4) * (1 - P(t, LE(14) + 0.2, LE(14) + 0.6)))
ev(L(10) - 0.3, "riser", 0.35); ev(L(11) - 0.1, "whoosh", 0.3)
for _k in range(3): ev(W_(11, "stops") - 0.3 + _k * 0.25, "paper", 0.35); ev(W_(11, "ninety") - 0.4 + _k * 0.3, "scratch", 0.35)
ev(W_(11, "ninety") - 0.4, "tick", 0.4); ev(W_(11, "earning") - 0.3, "thud", 0.4); ev(W_(12, "bad") - 0.3, "pop", 0.45)
ev(W_(13, "three") - 0.2, "pop", 0.35); ev(L(14) - 0.2, "whoosh", 0.3); ev(L(14) + 0.1, "draw", 0.3)
for _k in range(3): ev(W_(14, "three") - 0.3 + _k * 0.2, "scratch", 0.3)
ev(W_(14, "income") - 0.2, "thud", 0.35)

def scene_ratio(ctx, t):
    t15, t16, t17 = L(15), L(16), L(17)
    ctx.save(); cam(ctx, t, [(t15 - 0.4, 1.0, 960, 540), (t16, 1.0, 960, 540), (t17, 1.0, 960, 560), (LE(17) + 0.5, 1.04, 960, 560)], wob=0.4)
    headline(ctx, "The gross bad loan ratio", 275, t, t15 - 0.1, 66, WHITE, hi={2, 3})
    ga = P(t, t16 - 0.3, t16 + 0.2) * (1 - P(t, t17 - 0.4, t17))
    if ga > 0:
        group(ctx)
        unit_grid(ctx, 430, 320, 52, 8, P(t, t16 - 0.2, t16 + 1.2), hexc("3D5A88"), CORAL, lit=P(t, W_(16, "stopped") - 0.4, W_(16, "stopped") + 0.4))
        label(ctx, "₹100 LENT", 700, 930, 1.0, 26, MUTED, 4)
        label(ctx, "BAD LOANS", 1380, 520, P(t, W_(16, "stopped") - 0.3, W_(16, "stopped")), 44, CORAL, 3)
        label(ctx, "÷", 1380, 600, P(t, W_(16, "stopped"), W_(16, "stopped") + 0.3), 50, WHITE, 0)
        label(ctx, "ALL LOANS", 1380, 680, P(t, W_(16, "lent") - 0.3, W_(16, "lent")), 44, WHITE, 3)
        ungroup(ctx, ga)
    ca = P(t, t17 - 0.3, t17 + 0.3)
    if ca > 0:
        group(ctx)
        lo = P(t, W_(17, "low") - 0.4, W_(17, "low") + 0.2, eback); hi_ = P(t, W_(17, "high") - 0.4, W_(17, "high") + 0.2, eback)
        if lo > 0:
            mango_crate(ctx, 560, 580, 560 * clamp(lo, 0.05, 1.1), 430 * clamp(lo, 0.05, 1.1), 1.0, rot=lambda k: 1.0 if k in (33, 72) else 0.0)
            label(ctx, "LOW NUMBER", 560, 880, clamp(lo), 36, GOOD, 3); label(ctx, "MOSTLY FRESH", 560, 925, clamp(lo), 24, WHITE, 3)
        if hi_ > 0:
            ro = P(t, W_(17, "rot") - 0.4, W_(17, "rot") + 0.3)
            mango_crate(ctx, 1360, 580, 560 * clamp(hi_, 0.05, 1.1), 430 * clamp(hi_, 0.05, 1.1), 1.0,
                        rot=lambda k: ro if (k * 37) % 100 < 22 else 0.0)
            label(ctx, "HIGH NUMBER", 1360, 880, clamp(hi_), 36, CORAL, 3); label(ctx, "A LOT OF ROT", 1360, 925, clamp(hi_), 24, WHITE, 3)
        ungroup(ctx, ca)
    ctx.restore()
    example_tag(ctx, ca * (1 - P(t, LE(17) + 0.2, LE(17) + 0.6)))
ev(L(15) - 0.3, "whoosh", 0.3); ev(L(16) - 0.1, "fill", 0.35); ev(W_(16, "stopped") - 0.3, "squelch", 0.4)
ev(L(17) - 0.2, "crate", 0.4); ev(W_(17, "low") - 0.3, "pop", 0.4); ev(W_(17, "high") - 0.3, "crate", 0.45); ev(W_(17, "rot") - 0.3, "squelch", 0.45)

# =========================================================== E  why so many went bad (18-25)
PROJ = (("power", "power"), ("steel", "steel"), ("road", "roads"))
def scene_projects(ctx, t):
    t18, t19, t20 = L(18), L(19), L(20)
    ctx.save(); cam(ctx, t, [(t18 - 0.4, 1.0, 960, 540), (t19, 1.0, 960, 540), (t20, 1.02, 1100, 560), (LE(20) + 0.5, 1.06, 1140, 560)], wob=0.4)
    q_heading(ctx, t, t18, t19 + 0.1, 2, "Why so many went bad")
    a = P(t, t19 - 0.3, t19 + 0.3)
    if a > 0:
        group(ctx)
        ground(ctx, 820, 1.0)
        bank(ctx, 360, 820, 170, 1.0, label="BANK")
        chip(ctx, "BEFORE 2015", 360, 330, P(t, W_(19, "before") - 0.3, W_(19, "before")), size=28)
        stuck = P(t, W_(20, "stuck") - 0.4, W_(20, "stuck") + 0.4)
        for k, (kind, w_) in enumerate(PROJ):
            x = 980 + k * 340
            p = P(t, W_(19, w_) - 0.4, W_(19, w_) + 0.2, eback)
            if p <= 0: continue
            ctx.save(); ctx.translate(x, 820); SC(ctx, clamp(p, 0, 1.1)); ctx.translate(-x, -820)
            project_icon(ctx, kind, x, 820, 220, 1.0, t, stuck=stuck)
            ctx.restore()
            label(ctx, ("POWER PLANT", "STEEL MILL", "ROAD")[k], x, 880, clamp(p), 26, WHITE, 3)
            # money travels along an arc
            u = P(t, W_(19, w_) - 0.6, W_(19, w_) + 0.4, eio)
            if 0 < u < 1:
                bx = mix(480, x, u); by = mix(620, 520, u) - math.sin(u * math.pi) * 160
                for j in range(3):
                    falling_coin(ctx, bx - j * 30, by + j * 10, 16, 1.0 - j * 0.25, spin=t * 9 + j)
            if stuck > 0.3:
                stamp(ctx, "STUCK", x, 520, t, W_(20, "stuck") - 0.1 + k * 0.15, 50, CORAL)
        for k, (s, w_) in enumerate((("DELAYS", "delays"), ("FALLING PRICES", "prices"), ("WEAK DEMAND", "demand"))):
            chip(ctx, s, 820 + k * 330, 300, P(t, W_(20, w_) - 0.3, W_(20, w_)), size=26, col=CORAL, tcol=WHITE)
        label(ctx, "COULD NOT REPAY", 1320, 390, P(t, W_(20, "repay") - 0.3, W_(20, "repay")), 34, CORAL, 3)
        ungroup(ctx, a)
    ctx.restore()
ev(L(18) - 0.3, "riser", 0.35); ev(L(19) - 0.1, "whoosh", 0.3)
for _k, _w in PROJ: ev(W_(19, _w) - 0.5, "coins", 0.35); ev(W_(19, _w) - 0.2, "build", 0.35)
ev(W_(20, "stuck") - 0.2, "stamp", 0.5); ev(W_(20, "stuck") + 0.1, "stamp", 0.4); ev(W_(20, "stuck") + 0.25, "stamp", 0.35)
for _w in ("delays", "prices", "demand"): ev(W_(20, _w) - 0.3, "pop", 0.35)
ev(W_(20, "repay") - 0.2, "thud", 0.4)

def side_crate(ctx, cx, base, w, layers, a=1.0, bottom_rot=1.0, top_off=0.0, hi_bottom=0.0):
    """a crate seen from the side with its front board cut away: rows of mangoes, the bottom row soft"""
    if a <= 0: return
    h = layers * w * 0.12 + 40
    x0 = cx - w / 2; y0 = base - h
    ctx.set_source_rgba(*WOODD[:3], a); rrect(ctx, x0, y0, w, h, 8); ctx.fill()
    n = 8; r = w / n * 0.48
    for L_ in range(layers):
        yy = base - 26 - r - L_ * r * 1.75
        off = top_off * (L_ + 1) / layers if L_ > 0 else 0.0
        for k in range(n):
            xx = x0 + w / n * (k + 0.5) + (L_ % 2) * r * 0.3
            ro = bottom_rot if L_ == 0 else 0.0
            if L_ == 0 and hi_bottom > 0: glow(ctx, xx, yy, r * 1.8, CORAL, 0.25 * hi_bottom * a)
            mango(ctx, xx, yy - off, r, ro, a * (1 - clamp(off / 400) if L_ > 0 else 1.0), ang=0.1 * (k % 3 - 1), seed=k + L_ * 13, leaf=False)
    for (rx, ry, rw_, rh_) in ((x0 - 16, y0, 16, h + 14), (x0 + w, y0, 16, h + 14), (x0 - 16, base, w + 32, 18)):
        ctx.set_source_rgba(*WOOD2[:3], a); rrect(ctx, rx, ry, rw_, rh_, 4); ctx.fill()

def scene_hidden(ctx, t):
    t21, t22, t23, t24, t25 = L(21), L(22), L(23), L(24), L(25)
    ctx.save(); cam(ctx, t, [(t21 - 0.4, 1.0, 960, 540), (t22, 1.08, 960, 600), (LE(22), 1.12, 960, 640), (t23, 1.0, 960, 540), (LE(23) + 0.4, 1.0, 960, 540)], wob=0.4)
    ha = 1 - P(t, t24 - 0.4, t24)
    if ha > 0:
        group(ctx)
        stall_bg(ctx)
        reveal = P(t, W_(23, "honestly") - 0.8, W_(23, "honestly") + 0.6)
        side_crate(ctx, 1100, 880, 900, 4, 1.0, bottom_rot=P(t, t21 - 0.2, t21 + 0.8) * 0.85 + 0.15 * reveal,
                   top_off=420 * reveal, hi_bottom=win(t, W_(22, "soft"), LE(23) + 0.6, 0.3, 0.3))
        label(ctx, "GIVEN MORE TIME", 1100, 230, win(t, W_(21, "time") - 0.2, L(22)), 40, AMBER2, 3)
        label(ctx, "NOT COUNTED AS BAD", 1100, 290, win(t, W_(21, "counted") - 0.2, L(22)), 30, WHITE, 3)
        label(ctx, "SOFT MANGOES HIDDEN AT THE BOTTOM", 1100, 230, win(t, W_(22, "soft") - 0.2, L(23)), 36, CORAL, 2)
        da = P(t, t23 - 0.3, t23 + 0.4)
        if da > 0:
            doc_card(ctx, 90, 250, da, ["ASSET QUALITY", "REVIEW"], "Reserve Bank, 2015", 7, 1.0)
            mp = P(t, W_(23, "look") - 0.4, W_(23, "honestly"), eio)
            magnifier(ctx, mix(800, 1400, mp), 640 + 60 * math.sin(mp * 6), 110, da)
        label(ctx, "THE HIDDEN ROT CAME OUT", 1100, 230, P(t, W_(23, "honestly") - 0.2, W_(23, "honestly") + 0.3), 40, CORAL, 3)
        ungroup(ctx, ha)
    ba = P(t, t24 - 0.3, t24 + 0.3)
    if ba > 0:
        group(ctx)
        base = 840; top = 300
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(500, base, 920, 3); ctx.fill()
        v = 11.2 * P(t, W_(24, "climbed") - 0.4, W_(24, "peaked") + 0.4, eio)
        hh = (base - top) * v / 12.0
        g = cairo.LinearGradient(0, base - hh, 0, base)
        g.add_color_stop_rgba(0, *CORAL[:3], 1); g.add_color_stop_rgba(1, *mixc(CORAL, INK, 0.4)[:3], 1)
        ctx.set_source(g); rrect(ctx, 820, base - hh, 280, hh, 14); ctx.fill()
        label(ctx, "MARCH 2018", 960, 890, 1.0, 30, WHITE, 3)
        label(ctx, "BAD LOAN RATIO", 960, 940, 1.0, 22, MUTED, 4)
        label(ctx, "MORE THAN", 960, base - hh - 120, P(t, W_(24, "peaked") - 0.2, W_(24, "peaked") + 0.3), 26, MUTED, 4)
        odo(ctx, "11", 960, base - hh - 30, 110, CORAL, P(t, W_(24, "eleven") - 0.4, W_(24, "eleven") + 0.4))
        label(ctx, "PER ₹100 LENT", 1300, base - hh + 10, P(t, W_(24, "hundred") - 0.3, W_(24, "hundred")), 26, WHITE, 3, align="left")
        if t > W_(24, "peaked"): stamp(ctx, "PEAK", 1300, base - hh - 80, t, W_(24, "peaked"), 52, CORAL)
        la = P(t, t25 - 0.3, t25 + 0.3)
        if la > 0:
            dim(ctx, 0.6 * la)
            chip(ctx, "BANKS MADE LOSSES", 1500, 470, la, size=34, col=CORAL, tcol=WHITE)
            chip(ctx, "LESS MONEY TO LEND", 1500, 560, P(t, W_(25, "less") - 0.3, W_(25, "less")), size=34, col=CORAL, tcol=WHITE)
            for k in range(5):
                figure(ctx, 640 + k * 160, 760, 70, MUTED, la * 0.7)
            label(ctx, "NEW BORROWERS WAIT", 960, 820, P(t, W_(25, "borrowers") - 0.3, W_(25, "borrowers")), 26, MUTED, 3)
        ungroup(ctx, ba)
    ctx.restore()
    example_tag(ctx, P(t, t21, t21 + 0.4) * (1 - P(t, t23 - 0.3, t23)))
    src_tag(ctx, SRC_PIB, ba)
ev(L(21) - 0.3, "slide", 0.3); ev(W_(21, "time") - 0.3, "clocktick", 0.4); ev(W_(22, "soft") - 0.3, "squelch", 0.45)
ev(L(23) - 0.2, "paper", 0.45); ev(W_(23, "look") - 0.3, "scan", 0.35); ev(W_(23, "honestly") - 0.4, "crate", 0.45); ev(W_(23, "honestly") - 0.2, "squelch", 0.5)
ev(L(24) - 0.2, "whoosh", 0.3); ev(W_(24, "climbed") - 0.3, "rise", 0.45); ev(W_(24, "eleven") - 0.4, "tick", 0.4); ev(W_(24, "peaked") - 0.1, "stamp", 0.5)
ev(L(25) - 0.2, "fall", 0.35); ev(W_(25, "less") - 0.3, "thud", 0.35)

# =========================================================== F  how banks cleaned up (26-32)
FOUR = (("RECOGNISE", "recognise", "Name the bad loans"), ("RESOLVE", "resolve", "Deal with them"),
        ("RECAPITALISE", "fresh", "Put in fresh money"), ("REFORM", "reform", "Change how banks run"))
def scene_four(ctx, t):
    t26, t27, t28 = L(26), L(27), L(28)
    ctx.save(); cam(ctx, t, [(t26 - 0.4, 1.0, 960, 540), (t27, 1.0, 960, 540), (t28, 1.0, 960, 540), (LE(28) + 0.4, 1.04, 1060, 560)], wob=0.4)
    q_heading(ctx, t, t26, t27 + 0.1, 3, "How the banks cleaned up")
    fa = P(t, t27 - 0.2, t27 + 0.3) * (1 - P(t, t28 - 0.4, t28))
    if fa > 0:
        group(ctx)
        label(ctx, "THE GOVERNMENT'S FOUR PART PLAN", 960, 220, 1.0, 32, AMBER2, 4)
        for k, (big, w_, small) in enumerate(FOUR):
            q = P(t, W_(27, w_) - 0.3, W_(27, w_) + 0.3, eback)
            if q <= 0: continue
            x = 300 + k * 440; y = 600
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 190, y - 230, 380, 460, 1.0, r=24, accent=AMBER)
            if k == 0: magnifier(ctx, x, y - 70, 70, 1.0)
            elif k == 1: key(ctx, x + 10, y - 70, 70, 0.0, 1.0)
            elif k == 2:
                for j in range(4): falling_coin(ctx, x - 60 + j * 40, y - 70 - (j % 2) * 30, 26, 1.0, spin=j)
            else: icon(ctx, "tools", x, y - 70, 120, AMBER2, 1.0)
            font(ctx, 30, "Black"); text(ctx, big, x, y + 80, A_(AMBER2, 1), align="center", spacing=1)
            font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 125, 320, 32, A_(WHITE, 1))
            ctx.restore()
            tick_mark(ctx, x + 150, y - 200, 34, P(t, W_(27, w_) + 0.2, W_(27, w_) + 0.6))
        ungroup(ctx, fa)
    ba = P(t, t28 - 0.3, t28 + 0.3)
    if ba > 0:
        group(ctx)
        doc_card(ctx, 140, 230, ba, ["BANKRUPTCY", "LAW"], "Insolvency and Bankruptcy Code, 2016", 7, 1.0)
        ground(ctx, 840, 1.0)
        factory(ctx, 1300, 840, 130, 1.0, t, smoke=P(t, W_(28, "owner") - 0.3, W_(28, "owner") + 0.6),
                lit=P(t, W_(28, "owner") - 0.3, W_(28, "owner") + 0.6))
        sell = P(t, W_(28, "selling") - 0.3, W_(28, "selling"))
        own = P(t, W_(28, "owner") - 0.3, W_(28, "owner"))
        chip(ctx, "FAILING COMPANY", 1300, 330, ba * (1 - own), size=28, col=CORAL, tcol=WHITE)
        chip(ctx, "SOLD", 1120, 470, sell * (1 - own), size=28)
        chip(ctx, "NEW OWNER", 1300, 330, own, size=30, col=GREEN, tcol=GOOD)
        kp = P(t, W_(28, "owner") - 0.6, W_(28, "owner") + 0.2, eio)
        if 0 < kp: key(ctx, mix(800, 1180, kp), 560 - 80 * math.sin(kp * math.pi), 70, kp * 6.283, min(1, kp * 3))
        label(ctx, "A FASTER WAY TO DEAL WITH A FAILING COMPANY", 960, 900, P(t, W_(28, "faster") - 0.3, W_(28, "faster")), 28, WHITE, 2)
        ungroup(ctx, ba)
    ctx.restore()
ev(L(26) - 0.3, "riser", 0.35); ev(L(27) - 0.1, "whoosh", 0.3)
for _b, _w, _s in FOUR: ev(W_(27, _w) - 0.3, "pop", 0.45); ev(W_(27, _w) + 0.3, "tick", 0.3)
ev(L(28) - 0.2, "paper", 0.45); ev(W_(28, "selling") - 0.2, "stamp", 0.35); ev(W_(28, "owner") - 0.5, "keyturn", 0.45); ev(W_(28, "owner") - 0.1, "unlock", 0.4)

def scene_provision(ctx, t):
    t29, t30, t31, t32 = L(29), L(30), L(31), L(32)
    ctx.save(); cam(ctx, t, [(t29 - 0.4, 1.0, 960, 540), (t31, 1.0, 960, 540), (t31 + 0.5, 1.06, 1140, 560), (t32 - 0.3, 1.06, 1140, 560), (t32 + 0.3, 1.0, 960, 540), (LE(32) + 0.4, 1.03, 960, 540)], wob=0.4)
    pa = 1 - P(t, t32 - 0.4, t32)
    if pa > 0:
        group(ctx)
        stall_bg(ctx)
        mango_crate(ctx, 600, 560, 640, 480, 1.0, rot=lambda k: 1.0 if k in (7, 22, 46, 63, 81) else 0.0, front=1.0)
        bp = P(t, W_(29, "aside") - 0.5, W_(29, "aside") + 0.1, eback)
        fill = mix(0.05, 0.76, P(t, W_(31, "seventy") - 0.8, W_(31, "seventy") + 0.6))
        if bp > 0:
            ctx.save(); ctx.translate(1380, 900); SC(ctx, clamp(bp, 0, 1.1)); ctx.translate(-1380, -900)
            coin_box(ctx, 1380, 900, 380, 460, fill * P(t, W_(29, "aside"), W_(29, "aside") + 1.0) if t < W_(31, "seventy") - 0.8 else fill, 1.0,
                     label="PROVISION" if t > W_(29, "provision") - 0.3 else None)
            ctx.restore()
        for j in range(8):   # coins dropping into the slot
            u = ((t - W_(29, "aside")) * 1.3 + j / 8) % 1
            if W_(29, "aside") < t < LE(31) + 0.3:
                falling_coin(ctx, 1380 + (j % 3 - 1) * 20, mix(220, 470, u), 20, 1 - u * 0.6, spin=t * 8 + j)
        lk = win(t, t30, LE(30) + 0.3, 0.3, 0.3)
        if lk > 0:
            for k in (7, 46, 81):
                x, y, r = mango_xy(600, 560, 640, 480, k)
                arrow(ctx, x + 20, y - 10, 1200, 560, lk, CORAL, lw=4, head=14, curve=-0.2, dash=True)
            label(ctx, "PAYS FOR THE ROTTEN ONES", 1380, 330, lk, 30, AMBER2, 3)
        va = P(t, t31 - 0.3, t31 + 0.3)
        if va > 0:
            odo(ctx, "76", 1720, 560, 120, AMBER2, P(t, W_(31, "seventy") - 0.4, W_(31, "seventy") + 0.5), va)
            _sa = P(t, W_(31, "hundred", 0) - 0.3, W_(31, "hundred", 0))
            label(ctx, "SET ASIDE PER ₹100", 1720, 640, _sa, 22, WHITE, 2)
            label(ctx, "OF BAD LOANS", 1720, 675, _sa, 22, WHITE, 2)
            chip(ctx, "MARCH 2026", 1720, 430, va, size=24)
        ungroup(ctx, pa)
    ma = P(t, t32 - 0.3, t32 + 0.3)
    if ma > 0:
        group(ctx)
        label(ctx, "PUBLIC SECTOR BANKS", 960, 220, 1.0, 34, AMBER2, 4)
        m = P(t, W_(32, "twelve") - 1.2, W_(32, "twelve") + 0.2, eio)
        for k in range(27):
            r0, c0 = divmod(k, 9); x0 = 560 + c0 * 100; y0 = 420 + r0 * 130
            tgt = k % 12; r1, c1 = divmod(tgt, 6); x1 = 660 + c1 * 120; y1 = 480 + r1 * 170
            x = mix(x0, x1, m); y = mix(y0, y1, m)
            sz = mix(30, 42, m) if k < 12 else 30
            bank_dot(ctx, x, y, sz, ma * (1.0 if k < 12 else 1 - 0.9 * m), BLUE)
        odo(ctx, "27" if t < W_(32, "twelve") - 0.4 else "12", 1560, 560, 150, AMBER2, P(t, W_(32, "twenty") - 0.4, W_(32, "twenty") + 0.4) if t < W_(32, "twelve") - 0.4 else P(t, W_(32, "twelve") - 0.4, W_(32, "twelve") + 0.4))
        label(ctx, "BANKS", 1560, 630, ma, 30, WHITE, 4)
        chip(ctx, "BY 2020", 1560, 720, P(t, W_(32, "twenty", 2) - 0.3, W_(32, "twenty", 2)), size=26)
        label(ctx, "SMALLER BANKS MERGED INTO BIGGER ONES", 960, 880, P(t, W_(32, "merged") - 0.3, W_(32, "merged")), 28, WHITE, 2)
        ungroup(ctx, ma)
    ctx.restore()
    example_tag(ctx, P(t, t30 - 0.2, t30 + 0.2) * (1 - P(t, LE(30) + 0.2, LE(30) + 0.5)))
    src_tag(ctx, SRC_FSR, P(t, t31 - 0.3, t31) * (1 - P(t, t32 - 0.4, t32)))
    src_tag(ctx, SRC_PIB, ma)
ev(L(29) - 0.3, "whoosh", 0.3); ev(W_(29, "aside") - 0.4, "clunk", 0.45); ev(W_(29, "aside") + 0.1, "coins", 0.4); ev(W_(29, "provision") - 0.2, "pop", 0.4)
ev(L(30) + 0.2, "coins", 0.35); ev(W_(31, "seventy") - 0.4, "tick", 0.4); ev(W_(31, "seventy") - 0.2, "coins", 0.45)
ev(L(32) - 0.2, "whoosh", 0.3); ev(W_(32, "twelve") - 1.0, "merge", 0.5); ev(W_(32, "twelve") - 0.3, "tick", 0.4)

# =========================================================== G  the results (33-41)
def bar_pair(ctx, t, a, t_new, v_new, lab_new, base=820, top=330, show_old=1.0):
    ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.rectangle(420, base, 1080, 3); ctx.fill()
    for k, (v, lab, col, tt) in enumerate(((11.2, "MARCH 2018", CORAL, None), (v_new, lab_new, GOOD, t_new))):
        if k == 0 and show_old <= 0: continue
        x = 700 + k * 520
        p = 1.0 if tt is None else P(t, tt - 0.5, tt + 0.5, eio)
        hh = (base - top) * v / 12.0 * p
        aa = a * (show_old if k == 0 else 1.0)
        g = cairo.LinearGradient(0, base - hh, 0, base)
        g.add_color_stop_rgba(0, *col[:3], aa); g.add_color_stop_rgba(1, *mixc(col, INK, 0.4)[:3], aa)
        ctx.set_source(g); rrect(ctx, x - 130, base - hh, 260, max(hh, 1), 12); ctx.fill()
        label(ctx, lab, x, base + 50, aa, 28, WHITE, 3)
        if k == 0: label(ctx, "11.2", x, base - hh - 30, aa, 72, CORAL, 0)
        else: odo(ctx, f"{v_new:g}", x, base - hh - 30, 90, GOOD, P(t, tt - 0.3, tt + 0.4), aa)

def scene_results(ctx, t):
    t33, t34, t35 = L(33), L(34), L(35)
    ctx.save(); cam(ctx, t, [(t33 - 0.4, 1.0, 960, 540), (t34, 1.0, 960, 540), (t35, 1.0, 960, 540), (LE(35) + 0.5, 1.04, 960, 540)], wob=0.4)
    ra = 1 - P(t, t35 - 0.4, t35)
    if ra > 0:
        group(ctx)
        headline(ctx, "The results show up in the numbers", 200, t, t33 - 0.1, 60, WHITE, hi={2, 3}, x=780)
        bar_pair(ctx, t, P(t, t33, t33 + 0.4), W_(34, "one"), 1.8, "MARCH 2026")
        label(ctx, "BAD LOAN RATIO, PER ₹100 LENT", 960, 960, P(t, t34 - 0.3, t34), 24, MUTED, 4)
        ungroup(ctx, ra)
    sa = P(t, t35 - 0.3, t35 + 0.3)
    if sa > 0:
        group(ctx)
        headline(ctx, "Slippages", 200, t, t35 - 0.1, 66, WHITE, hi={0})
        label(ctx, "NEW LOANS TURNING BAD IN ONE YEAR", 960, 270, 1.0, 26, MUTED, 4)
        # a belt of new mangoes rolling in
        ctx.set_source_rgba(*hexc("39435A")[:3], 1); rrect(ctx, 160, 640, 1600, 30, 15); ctx.fill()
        for k in range(20):
            x = 160 + ((k * 85 + (t - t35) * 140) % 1700)
            bad = (k == 7) or (k == 15)
            ro = (1.0 if k == 7 else 0.2) * P(t, W_(35, "one") - 0.4, W_(35, "one") + 0.4) if bad else 0.0
            mango(ctx, x, 600, 36, ro, 1.0 * clamp((x - 160) / 80) * clamp((1760 - x) / 80), seed=k, leaf=False)
        odo(ctx, "1.2", 960, 840, 130, AMBER2, P(t, W_(35, "one") - 0.4, W_(35, "one") + 0.5))
        label(ctx, "OUT OF EVERY ₹100, IN 2025-26", 960, 900, P(t, W_(35, "hundred") - 0.3, W_(35, "hundred")), 26, WHITE, 3)
        ungroup(ctx, sa)
    ctx.restore()
    src_tag(ctx, SRC_FSR, P(t, t34 - 0.3, t34))
ev(L(33) - 0.3, "riser", 0.35); ev(W_(34, "fell") - 0.3, "fall", 0.4); ev(W_(34, "one") - 0.3, "tick", 0.45); ev(W_(34, "eight") - 0.1, "chime", 0.4)
ev(L(35) - 0.2, "whoosh", 0.3); ev(L(35) + 0.1, "belt", 0.35); ev(W_(35, "one") - 0.3, "squelch", 0.35); ev(W_(35, "one") - 0.2, "tick", 0.4)

def scene_cushion(ctx, t):
    t36, t37 = L(36), L(37)
    ctx.save(); cam(ctx, t, [(t36 - 0.4, 1.06, 960, 600), (t36 + 1.0, 1.0, 960, 540), (t37, 1.0, 960, 540), (LE(37) + 0.5, 1.04, 960, 520)], wob=0.4)
    ca = 1 - P(t, t37 - 0.4, t37)
    if ca > 0:
        group(ctx)
        stall_bg(ctx)
        land = W_(36, "money") - 0.2
        cp = P(t, t36 - 0.3, t36 + 0.3, eback)
        dp = P(t, land - 0.6, land, lambda x: x * x)
        sq = math.exp(-max(0, t - land) * 5) * math.sin(max(0, t - land) * 18) * 0.5 + (0.35 if t > land else 0) * dp
        cushion(ctx, 960, 880, 1000 * clamp(cp, 0.05, 1.1), 170, 1.0, squash=clamp(sq), label="CAPITAL: THE BANK'S OWN MONEY" if t > W_(36, "own") - 0.3 else None)
        cy = mix(-300, 560, dp) - (0 if t < land else -10 * clamp(sq))
        mango_crate(ctx, 960, cy, 640, 430, 1.0, rot=lambda k: 1.0 if k in (33, 72) else 0.0)
        va = P(t, W_(36, "seventeen") - 0.4, W_(36, "seventeen") + 0.3)
        if va > 0:
            panel(ctx, 1380, 210, 460, 300, va, r=22, accent=AMBER)
            odo(ctx, "17.7", 1610, 340, 110, AMBER2, P(t, W_(36, "seventeen") - 0.3, W_(36, "seven", 1) + 0.4), va)
            label(ctx, "OWN MONEY PER ₹100", 1610, 400, va, 22, WHITE, 2)
            label(ctx, "OF RISKY LENDING", 1610, 440, P(t, W_(36, "risky") - 0.3, W_(36, "risky")), 22, WHITE, 2)
            label(ctx, "MARCH 2026", 1610, 482, va, 20, MUTED, 3)
        label(ctx, "A CUSHION AGAINST LOSSES", 760, 245, P(t, W_(36, "cushion") - 0.3, W_(36, "cushion")), 34, CUSH2, 3)
        ungroup(ctx, ca)
    ga = P(t, t37 - 0.3, t37 + 0.3)
    if ga > 0:
        group(ctx)
        ground(ctx, 860, 1.0)
        g = P(t, W_(37, "grew") - 0.4, W_(37, "fourteen") + 0.8)
        for k in range(4):
            q = clamp(g * 4 - k)
            if q <= 0: continue
            hh = 120
            y = 860 - (k + 1) * hh * 0.98
            ctx.save(); ctx.translate(560, y + hh / 2); SC(ctx, eback(clamp(q))); ctx.translate(-560, -(y + hh / 2))
            ctx.set_source_rgba(*WOOD2[:3], 1); rrect(ctx, 400, y, 320, hh - 6, 8); ctx.fill()
            for j in range(5): mango(ctx, 440 + j * 60, y + 30, 26, 0.0, 1.0, seed=k * 5 + j, leaf=False)
            ctx.set_source_rgba(*WOOD[:3], 1); ctx.rectangle(400, y + 54, 320, hh - 60); ctx.fill()
            ctx.restore()
        arrow(ctx, 800, 800, 980, 420, P(t, W_(37, "growing") - 0.3, W_(37, "growing") + 0.6), GOOD, lw=12, head=34)
        label(ctx, "LENDING IS GROWING AGAIN", 1320, 330, P(t, W_(37, "growing") - 0.3, W_(37, "growing")), 34, GOOD, 3)
        odo(ctx, "14.5%", 1320, 560, 150, GOOD, P(t, W_(37, "fourteen") - 0.4, W_(37, "half") + 0.3))
        label(ctx, "BANK CREDIT GROWTH, 2025-26", 1320, 630, P(t, W_(37, "credit") - 0.3, W_(37, "credit")), 26, WHITE, 3)
        ungroup(ctx, ga)
    ctx.restore()
    src_tag(ctx, SRC_FSR, P(t, W_(36, "seventeen") - 0.3, W_(36, "seventeen")))
ev(L(36) - 0.3, "pop", 0.4); ev(W_(36, "money") - 0.8, "whoosh", 0.35); ev(W_(36, "money") - 0.2, "cushion", 0.6)
ev(W_(36, "seventeen") - 0.4, "tick", 0.4); ev(W_(36, "cushion") - 0.2, "chime", 0.35)
ev(L(37) - 0.2, "whoosh", 0.3)
for _k in range(4): ev(W_(37, "grew") - 0.4 + _k * 0.3, "crate", 0.3)
ev(W_(37, "fourteen") - 0.3, "tick", 0.4); ev(W_(37, "growing") - 0.2, "whooshup", 0.35)

def scene_farm(ctx, t):
    t38, t39, t40, t41 = L(38), L(39), L(40), L(41)
    ctx.save(); cam(ctx, t, [(t38 - 0.4, 1.0, 960, 540), (t39, 1.0, 960, 540), (t39 + 1.0, 1.06, 1300, 560), (t40 - 0.3, 1.06, 1300, 560), (t40 + 0.3, 1.0, 960, 540), (LE(41) + 0.5, 1.04, 960, 560)], wob=0.4)
    fa = 1 - P(t, t40 - 0.4, t40)
    if fa > 0:
        group(ctx)
        headline(ctx, "Not every part of the crate is equally fresh", 255, t, t38 - 0.1, 52, WHITE, hi={5}, a=1 - P(t, W_(39, "monsoon") - 0.7, W_(39, "monsoon") - 0.3))
        p1 = P(t, t38, t38 + 0.5, eback)
        mango_crate(ctx, 560, 580, 600 * clamp(p1, 0.05, 1.1), 440 * clamp(p1, 0.05, 1.1), 1.0, rot=lambda k: 1.0 if k in (33, 72) else 0.0)
        label(ctx, "ALL BANK LOANS", 560, 880, clamp(p1), 30, WHITE, 3); label(ctx, "1.8 PER ₹100", 560, 925, clamp(p1), 28, GOOD, 3)
        p2 = P(t, t39 - 0.3, t39 + 0.3, eback)
        if p2 > 0:
            ro = P(t, W_(39, "five") - 0.4, W_(39, "five") + 0.4)
            mango_crate(ctx, 1360, 580, 600 * clamp(p2, 0.05, 1.1), 440 * clamp(p2, 0.05, 1.1), 1.0,
                        rot=lambda k: (ro if k in (5, 18, 41, 66, 87) else (0.3 * ro if k == 53 else 0.0)))
            label(ctx, "FARM LOANS", 1360, 880, clamp(p2), 30, WHITE, 3)
            label(ctx, "ABOUT 5 PER ₹100", 1360, 925, P(t, W_(39, "five") - 0.3, W_(39, "five")), 28, CORAL, 3)
            ma = P(t, W_(39, "monsoon") - 0.3, W_(39, "monsoon") + 0.3)
            if ma > 0:
                cloud(ctx, 1240, 240, 110, ma)
                cross_mark(ctx, 1240, 240, 40, P(t, W_(39, "failed") - 0.3, W_(39, "failed") + 0.2) if t > W_(39, "monsoon") - 0.3 else 0)
                label(ctx, "FAILED MONSOON", 1240, 325, ma, 22, WHITE, 2)
            pa_ = P(t, W_(39, "prices") - 0.3, W_(39, "prices") + 0.3)
            if pa_ > 0:
                arrow(ctx, 1500, 200, 1560, 290, pa_, CORAL, lw=10, head=26)
                label(ctx, "CROP PRICES FALL", 1540, 325, pa_, 22, WHITE, 2)
        ungroup(ctx, fa)
    sa = P(t, t40 - 0.3, t40 + 0.3)
    if sa > 0:
        group(ctx)
        stall_bg(ctx, 0.9)
        dark = win(t, t40, LE(41) + 1.0, 0.4, 0.4)
        ctx.set_source_rgba(0.02, 0.03, 0.08, 0.5 * dark); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
        rain(ctx, t, 0.6 * P(t, W_(41, "toughest") - 0.6, W_(41, "toughest")))
        mango_crate(ctx, 620, 600, 620, 460, 1.0, rot=lambda k: 1.0 if k in (33, 72) else 0.0)
        chip(ctx, "STRESS TEST: A FIRE DRILL FOR BANKS", 960, 180, P(t, W_(40, "tests") - 0.3, W_(40, "tests")), size=28)
        base = 860; top = 360; x0 = 1230
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(x0 - 40, base, 640, 3); ctx.fill()
        for k, (v, lab, col, w_, sw) in enumerate(((1.8, "NOW", GOOD, None, "1.8"), (1.9, "NORMAL CASE", AMBER2, "normal", "1.9"), (4.1, "TOUGHEST TEST", CORAL, "toughest", "4+"))):
            x = x0 + 40 + k * 200
            p = 1.0 if w_ is None else P(t, W_(41, w_) - 0.3, W_(41, w_) + 0.6, eio)
            if p <= 0: continue
            hh = (base - top) * v / 5.0 * p
            ctx.set_source_rgba(*col[:3], 1); rrect(ctx, x - 60, base - hh, 120, max(1, hh), 10); ctx.fill()
            label(ctx, sw, x, base - hh - 20, clamp(p * 2), 40, col, 0)
            font(ctx, 20, "Black"); lines_in(ctx, lab, x, base + 40, 170, 26, A_(WHITE, clamp(p * 2)))
        label(ctx, "BAD LOAN RATIO BY MARCH 2028", 1430, 280, P(t, W_(41, "march") - 0.3, W_(41, "march")), 24, MUTED, 3)
        ungroup(ctx, sa)
    ctx.restore()
    src_tag(ctx, SRC_FSR, P(t, W_(39, "five") - 0.3, W_(39, "five")))
ev(L(38) - 0.3, "crate", 0.4); ev(L(39) - 0.2, "crate", 0.4); ev(W_(39, "five") - 0.3, "squelch", 0.45); ev(W_(39, "monsoon") - 0.2, "thunder", 0.35)
ev(W_(39, "prices") - 0.2, "fall", 0.35)
ev(L(40) - 0.2, "alarm", 0.35); ev(W_(41, "normal") - 0.2, "tick", 0.35); ev(W_(41, "toughest") - 0.5, "rainloop", 0.35); ev(W_(41, "four") - 0.2, "impact", 0.4)
SHAKE.append((W_(41, "four") - 0.15, 0.3))

# =========================================================== H  recap (42-45)
def scene_recap(ctx, t):
    t42, t43 = L(42), L(43)
    ctx.save(); cam(ctx, t, [(t42 - 0.4, 1.04, 960, 560), (t43, 1.0, 960, 540), (LE(45) + 0.6, 1.02, 960, 540)], wob=0.3)
    headline(ctx, "Let us put it together", 200, t, t42 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t43 - 0.3, t43))
    cards = (("A RUPEE NOT COMING BACK", "A bad loan has stopped paying for 90 days", 43),
             ("HIDDEN, THEN COUNTED", "Counted honestly, set money aside, cleaned up", 44),
             ("UNDER 2 IN 100", "Fewer bad loans, and a thicker cushion", 45))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=AMBER)
        if k == 0:
            mango(ctx, x, y - 60, 100, 1.0, seed=9)
        elif k == 1:
            side_crate(ctx, x - 40, y + 40, 260, 2, 1.0, bottom_rot=1.0)
            coin_box(ctx, x + 150, y + 40, 90, 110, 0.7, 1.0, label=None)
        else:
            cushion(ctx, x, y + 30, 300, 60, 1.0)
            mango_crate(ctx, x, y - 70, 240, 170, 1.0, rot=lambda k_: 1.0 if k_ in (33, 72) else 0.0)
        font(ctx, 30, "Black"); text(ctx, big, x, y + 150, A_(AMBER2, 1), align="center", spacing=1)
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 195, 420, 32, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(42) - 0.3, "riser", 0.35)
for _l in (43, 44, 45): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== I  take-away (46-47)
def scene_take(ctx, t):
    t46, t47 = L(46), L(47)
    ha = P(t, t46 - 0.1, t46 + 0.3) * (1 - P(t, t47 - 0.4, t47))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t46 - 0.5, 1.0, 960, 540), (t47, 1.02, 960, 540)], wob=0.4)
        headline(ctx, "One thing to take with you", 540, t, t46, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t47 - 0.2, t47 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t47 - 0.2, 1.2, 960, 620), (W_(47, "room") , 1.0, 960, 560), (LE(47) + 1, 1.04, 960, 560)], wob=0.3)
        group(ctx)
        ground(ctx, 800, 1.0)
        bank(ctx, 960, 800, 190, 1.0, label="BANK", lit=P(t, W_(47, "low") - 0.3, W_(47, "low") + 0.5))
        mango_crate(ctx, 960, 900, 300, 120, 1.0, rot=lambda k: 0.0, n=30, cols=10, front=0.0)
        targets = ((380, 780, "FARMERS", "farmers"), (1540, 780, "SHOPS", "shops"), (960, 300, "FAMILIES", "families"))
        for k, (x, y, lab, w_) in enumerate(targets):
            p = P(t, W_(47, w_) - 0.5, W_(47, w_) + 0.2)
            if p <= 0: continue
            arrow(ctx, 960 + (x - 960) * 0.25, 560 + (y - 560) * 0.1, x + (60 if x < 960 else -60 if x > 960 else 0), y + (0 if y > 500 else 90), p, GOOD, lw=7, head=20, curve=0.15)
            if k == 0: tractor(ctx, x + 30, y + 60, 120, clamp(p * 2))
            elif k == 1: stall(ctx, x, y + 60, 150, clamp(p * 2), t)
            else: house_icon(ctx, x, y + 20, 110, clamp(p * 2))
            label(ctx, lab, x if k < 2 else x + 160, y + 110 if y > 500 else y + 30, clamp(p * 2), 26, WHITE, 3, align="center" if k < 2 else "left")
        sv = P(t, W_(47, "savings") - 0.4, W_(47, "savings"))
        if sv > 0:
            bubble(ctx, 420, 95, 1080, 110, sv)
            label(ctx, "AND YOUR SAVINGS STAY SAFER", 960, 168, sv, 38, AMBER2, 2)
        ungroup(ctx, pa)
        ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "A BANK IS ONLY AS HEALTHY AS ITS LOANS", W / 2, 150, A_(AMBER2, pa * (1 - P(t, W_(47, "savings") - 0.4, W_(47, "savings")))), align="center", spacing=5)
ev(L(46) - 0.3, "riser", 0.4); ev(L(47) - 0.1, "whoosh", 0.3); ev(W_(47, "low") - 0.2, "chime", 0.35)
for _w in ("farmers", "shops", "families"): ev(W_(47, _w) - 0.4, "swish", 0.35)
ev(W_(47, "savings") - 0.3, "chime", 0.45)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(47) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: RBI Financial Stability Report (June 2026), PIB (Dec 2025). Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(47) + 0.8, "chime", 0.5)

def slats_tr(ctx, old, new, p): slats_cover(ctx, old, new, p)

# =========================================================== edit plan
OUT_T = LE(47) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_crate, "slats", 1.1), (L(8) - 0.3, scene_q, "cut", 0.18), (L(10) - 0.6, scene_ninety, "slats", 1.1),
    (L(15) - 0.4, scene_ratio, "wipe", 0.55), (L(18) - 0.6, scene_projects, "slats", 1.1), (L(21) - 0.4, scene_hidden, "whip", 0.4),
    (L(26) - 0.6, scene_four, "slats", 1.1), (L(29) - 0.4, scene_provision, "wipe", 0.55), (L(33) - 0.4, scene_results, "zoom", 0.6),
    (L(36) - 0.4, scene_cushion, "whip", 0.4), (L(38) - 0.4, scene_farm, "wipe", 0.55),
    (L(42) - 0.4, scene_recap, "slats", 1.1), (L(46) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "A crate of mangoes"), (L(8), "Three questions"), (L(10), "What makes a loan go bad"),
            (L(18), "Why so many went bad"), (L(26), "How the banks cleaned up"), (L(33), "Where things stand now"),
            (L(42), "Recap"), (L(46), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(47) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(18)), (L(18), L(26)), (L(26), L(42))]
QLAB = ("WHAT", "WHY", "CLEAN UP")
TRACK_END = L(42)
TRACK_HIDE = [(L(10) - 0.6, L(11) + 0.2), (L(15) - 0.4, L(16) - 0.2), (L(18) - 0.6, L(19) + 0.1), (L(26) - 0.6, L(27) + 0.1), (L(33) - 0.4, L(34) - 0.2), (L(35) - 0.4, L(36) - 0.2)]
LEAKS = [L(3) - 0.6, L(18) - 0.6, L(33) - 0.4, L(42) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(42), L(42) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "eleven"), W_(1, "two"), W_(24, "eleven"), W_(31, "seventy"), W_(34, "one"), W_(36, "seventeen"), W_(37, "fourteen")]
AUD = dict(drops=[L(1) - 0.4, L(2) - 0.4, W_(23, "honestly") - 0.5, W_(34, "one") - 0.5, W_(41, "toughest") - 0.5],
           progB=[(L(18), L(26))], progC=L(42), intro=L(3),
           beat=[(L(10) + 0.4, L(15) - 0.4), (L(19) + 0.4, L(21) - 0.4), (L(27) + 0.4, L(33) - 0.4), (L(43), L(46) - 0.4)],
           bass0=L(3) + 0.4, take=L(46),
           arp=[(L(3) + 0.4, L(7) - 0.4), (L(33), L(38) - 0.4), (LE(47) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(43) + 0.2], outro=LE(47) + 0.9)
