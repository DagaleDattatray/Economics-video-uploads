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
from obj37 import *

SRC_M = "Source: PIB (MeitY), 1 Apr 2026"
SRC_PLI = "Source: PIB (MeitY), 1 Apr 2026, data to Feb 2026"
SRC_IND = "Industry estimate, not an official figure"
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
    """dark stage with a warm lamp glow from above, for the data scenes"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("111D37")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *AMBER2[:3], 0.07 * a); sp.add_color_stop_rgba(1, *AMBER2[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    rnd = _rnd.Random(37)
    for k in range(40):   # faint puzzle pieces in the background
        x = rnd.random() * (W + 400) - 200; y = rnd.random() * (H + 200) - 100
        mini_piece(ctx, x, y, 40 + rnd.random() * 40, SLATE, 0.05 * a, rot=rnd.random() * 6, edges=(1, -1, -1, 1))
    if floor: ground(ctx, floor, a, hexc("17294A"))


def mob(ctx, x, y, h, a=1.0, scr=1.0, col=None):
    """a phone seen from the front, centre x,y"""
    if a <= 0: return
    w = h * 0.5; col = col or hexc("2A3D63")
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, x - w / 2 + 6, y - h / 2 + 10, w, h, w * 0.16); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, y - h / 2, w, h, w * 0.16); ctx.fill()
    g = cairo.LinearGradient(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    g.add_color_stop_rgba(0, *BLUE[:3], 0.75 * a * scr); g.add_color_stop_rgba(1, *TEAL[:3], 0.45 * a * scr)
    ctx.set_source(g); rrect(ctx, x - w / 2 + w * 0.07, y - h / 2 + w * 0.12, w * 0.86, h - w * 0.24, w * 0.1); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.arc(x, y - h / 2 + w * 0.07, w * 0.025 + 1, 0, 6.283); ctx.fill()


def tag(ctx, s, x, y, a, col, tcol=INK, size=22):
    """hanging tag on a string, for MADE ABROAD / MADE IN INDIA"""
    if a <= 0: return
    font(ctx, size, "Black"); w = text_w(ctx, s, 1) + 28; h = size * 1.6
    ctx.set_source_rgba(*MUTED[:3], 0.7 * a); ctx.set_line_width(2); ctx.move_to(x, y - 34); ctx.line_to(x, y - h / 2); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, y - h / 2, w, h, 8); ctx.fill()
    text(ctx, s, x, y + size * 0.36, A_(tcol, a), align="center", spacing=1)


def cartons(ctx, x0, base, n, cw, ch, t, t0, stagger, a=1.0, cols=6, col=None, gap=10):
    """big shipping cartons of phones stacked in a grid from the bottom up"""
    col = col or hexc("8A6440")
    for k in range(n):
        p = P(t, t0 + k * stagger, t0 + k * stagger + 0.3, eback)
        if p <= 0: continue
        r, c = divmod(k, cols)
        x = x0 + c * (cw + gap); y = base - (r + 1) * (ch + gap) - (1 - clamp(p)) * 120
        ctx.save(); ctx.translate(x + cw / 2, y + ch / 2); SCy(ctx, clamp(p, 0, 1.12)); ctx.translate(-(x + cw / 2), -(y + ch / 2))
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, cw, ch, 5); ctx.fill()
        ctx.set_source_rgba(*mixc(col, WHITE, 0.25)[:3], a); ctx.rectangle(x, y + ch * 0.42, cw, ch * 0.14); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.75 * a); ctx.set_line_width(2); rrect(ctx, x + cw * 0.38, y + ch * 0.16, cw * 0.24, ch * 0.62, 4); ctx.stroke()
        ctx.restore()


# =========================================================== A  hook (0-2)
PH_X = [600, 840, 1080, 1320]
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.12, 960, 560), (W_(0, "four") , 1.06, 960, 540), (t1 + 0.3, 1.0, 960, 540), (W_(1, "sold") - 0.2, 1.0, 960, 540),
                             (W_(1, "lakh"), 1.04, 1080, 520), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 860)
    chip(ctx, "2014-15", 960, 250, P(t, t0 + 0.2, t0 + 0.6) * (1 - P(t, t1, t1 + 0.3)), size=30, fill=0.2)
    chip(ctx, "2024-25", 960, 250, P(t, t1 + 0.1, t1 + 0.5) * (1 - P(t, t2 - 0.3, t2)), col=GOOD, tcol=GOOD, size=30, fill=0.2)
    fa = 1 - P(t, t2 - 0.3, t2 + 0.2)
    slide = P(t, W_(1, "sold") - 0.3, W_(1, "sold") + 0.5)
    for k, x in enumerate(PH_X):
        p = P(t, t0 + 0.1 + k * 0.12, t0 + 0.5 + k * 0.12, eback)
        if p <= 0: continue
        xx = x - 180 * slide
        ctx.save(); ctx.translate(xx, 590); SCy(ctx, clamp(p, 0, 1.15)); ctx.translate(-xx, -590)
        mob(ctx, xx, 590, 300, fa)
        abroad = k < 3
        ab = P(t, W_(0, "three") - 0.1 + k * 0.12, W_(0, "three") + 0.2 + k * 0.12) if abroad else 0
        home = P(t, W_(1, "almost") - 0.3 + k * 0.1, W_(1, "almost") + 0.1 + k * 0.1) if abroad else P(t, W_(0, "four"), W_(0, "four") + 0.3)
        if abroad:
            fl = clamp(home * 2 - 1)
            sx = abs(math.cos(math.pi * home))   # the tag flips over
            ctx.save(); ctx.translate(xx, 800); ctx.scale(max(0.02, sx), 1); ctx.translate(-xx, -800)
            if home < 0.5: tag(ctx, "MADE ABROAD", xx, 800, ab * fa, CORAL)
            else: tag(ctx, "MADE IN INDIA", xx, 800, fa, GOOD)
            ctx.restore()
        else:
            tag(ctx, "MADE IN INDIA", xx, 800, home * fa, GOOD)
        ctx.restore()
    big = P(t, W_(0, "three") - 0.2, W_(0, "three") + 0.2) * (1 - P(t, t1 - 0.2, t1 + 0.2))
    if big > 0:
        font(ctx, 72, "Black"); rtext(ctx, "3 OUT OF 4 BOUGHT ABROAD", 960, 380, A_(CORAL, big), align="center", shadow=big)
    al = P(t, W_(1, "almost") - 0.2, W_(1, "almost") + 0.3) * (1 - P(t, W_(1, "sold") - 0.3, W_(1, "sold")))
    if al > 0:
        font(ctx, 66, "Black"); rtext(ctx, "ALMOST EVERY PHONE MADE IN INDIA", 960, 380, A_(GOOD, al), align="center", shadow=al)
    # exports: arrow off to the world, with the amount
    ea = P(t, W_(1, "sold") - 0.1, W_(1, "sold") + 0.4) * fa
    if ea > 0:
        arrow(ctx, 1330, 600, 1700, 520, P(t, W_(1, "sold"), W_(1, "sold") + 0.6), AMBER, 10, 30, curve=-0.2)
        globe(ctx, 1720, 450, 90, 20 + 10 * t, 20, {}, alpha=ea)
        odo(ctx, "₹2 LAKH CRORE", 1500, 380, 66, AMBER2, P(t, W_(1, "two") - 0.2, W_(1, "lakh") + 0.6), a=ea)
        label(ctx, "PHONES SOLD ABROAD, 2024-25", 1500, 430, ea, 22, MUTED, 2)
    # the question: is a phone made in India really made here?
    qa = P(t, t2 - 0.3, t2 + 0.2)
    if qa > 0:
        pz = lambda i, j: (qa, 0, 0, 0)
        ol = lambda i, j: (CORAL, P(t, W_(2, "really") - 0.3, W_(2, "really") + 0.2)) if piece_kind(i, j) in HARD_KINDS else None
        x0, y0, w_, h_ = puzzle(ctx, 960, 560, 82 * mix(0.6, 1.0, eo5(qa)), t, pz, qa, outline=ol)
    ctx.restore()
    if qa > 0:
        bubble(ctx, 420, 870 - 60, 1080, 100, qa * P(t, W_(2, "how", 0) - 0.3, W_(2, "how", 0)))
        qchips(ctx, t, [("HOW DID IT START?", W_(2, "how", 0)), ("HOW MUCH IS MADE HERE?", W_(2, "how", 1))], 860, qa)
    src_tag(ctx, SRC_M, P(t, W_(0, "three"), W_(0, "three") + 0.5) * (1 - P(t, t2 - 0.3, t2)))
for _k in range(4): ev(L(0) + 0.1 + _k * 0.12, "pop", 0.3)
for _k in range(3): ev(W_(0, "three") + _k * 0.12, "stamp", 0.25)
ev(W_(0, "four"), "chime", 0.3)
for _k in range(3): ev(W_(1, "almost") - 0.2 + _k * 0.1, "flip", 0.4)
ev(W_(1, "sold") - 0.1, "whoosh", 0.4); ev(W_(1, "two") - 0.2, "tick", 0.3)
ev(L(2) - 0.2, "pieces", 0.45); ev(W_(2, "really") - 0.3, "blip", 0.4)
for _k in (0, 1): ev(W_(2, "how", _k) - 0.1, "pop", 0.4)


# =========================================================== B  the jigsaw (3-9)
PCX, PCY, PS = 820, 560, 105
_sr = _rnd.Random(9)
SCAT = {}
for _j in range(PZ_R):
    for _i in range(PZ_C):
        ang = _sr.random() * 6.283; rr = 330 + _sr.random() * 160
        SCAT[(_i, _j)] = (math.cos(ang) * rr * 1.25, math.sin(ang) * rr * 0.62, _sr.uniform(-1.2, 1.2))
ORDER = sorted(SCAT.keys(), key=lambda ij: (ij[1], ij[0]))


def scene_puzzle(ctx, t):
    t3, t4, t5, t6, t7, t8, t9 = (L(i) for i in range(3, 10))
    ctx.save(); cam(ctx, t, [(t3 - 0.6, 1.35, 820, 500), (LE(3), 1.05, 900, 560), (t4 + 0.2, 1.0, 1000, 560), (LE(4), 1.0, 1050, 560),
                             (t5 + 0.2, 1.1, 800, 560), (t7, 1.05, 900, 560), (t8 + 0.3, 1.12, 820, 560), (t9 + 0.3, 1.0, 960, 560),
                             (LE(9) + 0.5, 0.98, 960, 560)], wob=0.4)
    table_top(ctx, 1.0)
    hard_in = W_(9, "arrive") - 0.3
    def place(i, j):
        sx, sy_, sr = SCAT[(i, j)]
        kind = piece_kind(i, j)
        k = ORDER.index((i, j))
        if kind in HARD_KINDS:
            q = P(t, hard_in + 0.12 * HARD_KINDS.index(kind) + 0.05 * i, hard_in + 0.12 * HARD_KINDS.index(kind) + 0.05 * i + 0.6, eo3)
            # before then: lying on the table, small and tucked aside
            if q <= 0:
                pa = P(t, t3 - 0.4 + 0.03 * k, t3 + 0.1 + 0.03 * k)
                return (pa * (1 - P(t, t8 - 0.3, t8)), sx, sy_, sr)
            return (1.0, mix(1500, 0, q), mix(-200, 0, q), mix(0.6, 0, q))
        q = P(t, t8 + 0.05 * k, t8 + 0.05 * k + 0.45, eo3)
        pa = P(t, t3 - 0.4 + 0.03 * k, t3 + 0.1 + 0.03 * k)
        return (pa, mix(sx, 0, q), mix(sy_, 0, q), mix(sr, 0, q))
    def outline(i, j):
        kind = piece_kind(i, j)
        if kind in HARD_KINDS:
            return (CORAL, max(P(t, W_(6, "tiny") - 0.2, W_(6, "tiny") + 0.3) * (1 - P(t, t7 - 0.3, t7)), P(t, hard_in, hard_in + 0.4)))
        if kind == "case":
            return (AMBER2, P(t, W_(5, "big") - 0.2, W_(5, "big") + 0.3) * (1 - P(t, t6 - 0.3, t6)) * 0.6)
        return None
    da = 1 - 0.65 * P(t, t7 - 0.2, t7 + 0.3) * (1 - P(t, t8 - 0.3, t8))
    group(ctx)
    puzzle(ctx, PCX, PCY, PS, t, place, 1.0, outline=outline)
    ungroup(ctx, da)
    # the box with the picture
    ba = P(t, t4 - 0.3, t4 + 0.4, eo5)
    if ba > 0:
        puzzle_box(ctx, mix(2200, 1500, ba), 470, 360, 470, 1.0, rot=mix(0.4, 0.08, ba), label="SMARTPHONE", sub="MANY PIECES", t=t)
    # big simple and tiny hard pieces, held up for a closer look
    sa = P(t, t5 - 0.2, t5 + 0.3) * (1 - P(t, t7 - 0.3, t7))
    if sa > 0:
        for k, (kind, wd) in enumerate((("case", "case"), ("charger", "charger"))):
            x = 1340 + k * 230; y = 820
            q = P(t, W_(5, wd) - 0.3, W_(5, wd) + 0.2, eback)
            mini_piece(ctx, x, y, 150 * clamp(q, 0, 1.1), SLATE, sa, rot=0.1 - 0.2 * k)
            part_icon(ctx, kind, x, y, 80 * clamp(q, 0, 1.1), sa)
        chip(ctx, "BIG AND SIMPLE", 1455, 700, sa * P(t, W_(5, "big") - 0.2, W_(5, "big") + 0.2), col=AMBER, size=26, fill=0.9, tcol=INK)
    ha = P(t, t6 - 0.2, t6 + 0.3) * (1 - P(t, t7 - 0.3, t7))
    if ha > 0:
        for k, (kind, wd) in enumerate((("chip", "chips"), ("screen", "screen"), ("camera", "camera"))):
            y = 330 + k * 210
            q = P(t, W_(6, wd) - 0.3, W_(6, wd) + 0.2, eback)
            mini_piece(ctx, 190, y, 110 * clamp(q, 0, 1.1), CORAL, ha, rot=-0.1 + 0.1 * k)
            part_icon(ctx, kind, 190, y, 56 * clamp(q, 0, 1.1), ha)
        chip(ctx, "TINY AND HARD TO MAKE", 300, 230, ha * P(t, W_(6, "tiny") - 0.2, W_(6, "tiny") + 0.2), col=CORAL, size=26, fill=0.9, tcol=INK)
    # for years: India bought the finished puzzle
    fa = P(t, t7 - 0.2, t7 + 0.4) * (1 - P(t, t8 - 0.3, t8))
    if fa > 0:
        u = P(t, t7 - 0.2, LE(7), eio)
        bx = mix(1900, 820, u); by = 560
        puzzle_box(ctx, bx, by, 360 * 1.1, 470 * 1.1, fa, rot=0.04, label="READY-MADE", sub="FINISHED PHONE", t=t)
        arrow(ctx, 1700, 300, 1120, 380, P(t, t7, t7 + 0.6), CORAL, 8, 26, curve=0.25)
        chip(ctx, "BOUGHT FROM ABROAD", 1450, 250, fa, col=CORAL, size=28, fill=0.9, tcol=INK)
    ctx.restore()
    # screen-space labels
    chip(ctx, "ASSEMBLED IN INDIAN FACTORIES", 960, 960 - 60, P(t, t8 + 0.4, t8 + 0.8) * (1 - P(t, t9 - 0.3, t9)), col=GOOD, size=30, fill=0.9, tcol=INK)
    ia = P(t, hard_in - 0.1, hard_in + 0.3) * (1 - P(t, LE(9) + 0.3, LE(9) + 0.6))
    if ia > 0:
        chip(ctx, "HARDEST PIECES: STILL FROM ABROAD", 960, 900, ia, col=CORAL, size=30, fill=0.9, tcol=INK)
        for k in range(3):
            arrow(ctx, W + 40, 300 + k * 160, 1500, 340 + k * 150, P(t, hard_in + k * 0.1, hard_in + 0.5 + k * 0.1), CORAL, 6, 20, curve=0.1, dash=True)
    flag_circle(ctx, "in", 1640, 860 - 60, 34, P(t, t8 + 0.3, t8 + 0.7) * (1 - P(t, t9 - 0.3, t9)))
ev(L(3) - 0.5, "puzzle", 0.5); ev(L(3) + 0.1, "pieces", 0.4)
ev(L(4) - 0.2, "slide", 0.4); ev(L(4) + 0.2, "thud", 0.3)
for _w in ("case", "charger"): ev(W_(5, _w) - 0.25, "piece", 0.4)
for _w in ("chips", "screen", "camera"): ev(W_(6, _w) - 0.25, "piece", 0.35)
ev(L(7) - 0.1, "whoosh", 0.4); ev(LE(7) - 0.1, "thud", 0.4)
for _k in range(0, 20, 2): ev(L(8) + 0.05 * _k + 0.4, "piece", 0.3)
ev(W_(9, "arrive") - 0.4, "plane", 0.35)
for _k in range(4): ev(W_(9, "arrive") + 0.25 + 0.12 * _k, "piece", 0.35)


# =========================================================== C  three questions (10-11)
def scene_q(ctx, t):
    t10, t11 = L(10), L(11)
    ctx.save(); cam(ctx, t, [(t10 - 0.3, 1.04, 960, 540), (L(12), 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Three questions", 300, t, t10 - 0.3, 60, WHITE, hi={0})
    items = (("HOW DID INDIA START MAKING PHONES?", W_(11, "how")), ("WHAT DOES THE PLI SCHEME DO?", W_(11, "what")), ("HOW MUCH OF EACH PHONE IS MADE HERE?", W_(11, "how", 1)))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            factory(ctx, x, y + 20, 70, 1.0, t, 1.0, lit=0.7)
        elif k == 1:
            bonus_envelope(ctx, x, y - 50, 1.0, 1.0, open_=0.5 + 0.2 * math.sin(t * 3), fat=1.0, label="PLI")
        else:
            pz = lambda i, j: (1.0, 0, -8 if piece_kind(i, j) in HARD_KINDS else 0, 0)
            ol = lambda i, j: (CORAL, 1.0) if piece_kind(i, j) in HARD_KINDS else None
            puzzle(ctx, x, y - 50, 40, t, pz, 1.0, outline=ol, shadow=False)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 140, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w, _n in (("how", 0), ("what", 0), ("how", 1)): ev(W_(11, _w, _n) - 0.3, "piece", 0.45)


# =========================================================== D  how India started (12-21)
def scene_start(ctx, t):
    t12, t13, t14, t15, t16, t17, t18, t19, t20, t21 = (L(i) for i in range(12, 22))
    ctx.save(); cam(ctx, t, [(t12 - 0.6, 1.0, 960, 540), (t13 + 0.3, 1.0, 960, 560), (W_(14, "lakh"), 1.0, 960, 560), (W_(14, "thirty"), 1.06, 960, 560),
                             (t15, 1.0, 960, 540), (t17, 1.0, 960, 540), (t19, 1.0, 960, 540), (t20, 1.0, 960, 540), (t21, 1.04, 960, 540),
                             (LE(21) + 0.5, 1.06, 960, 540)], wob=0.35)
    stage(ctx, 1.0, 880)
    # -- production: one carton then thirty cartons
    pa = win(t, t13, t15 - 0.1)
    if pa > 0:
        group(ctx)
        BASE = 860
        label(ctx, "PHONES MADE IN INDIA, BY VALUE", 960, 290, P(t, t13 - 0.1, t13 + 0.4) * (1 - P(t, W_(14, "lakh") - 0.6, W_(14, "lakh") - 0.3)), 30, WHITE, 3)
        chip(ctx, "2014-15", 405, 560, P(t, W_(13, "twenty") - 0.2, W_(13, "twenty") + 0.2) * (1 - P(t, W_(13, "eighteen") - 0.3, W_(13, "eighteen"))), size=40, fill=0.2)
        cartons(ctx, 330, BASE, 1, 150, 100, t, W_(13, "eighteen") - 0.3, 0.05, cols=1)
        label(ctx, "2014-15", 405, BASE + 50, 1.0, 26, MUTED, 3)
        odo(ctx, "₹18,000 CR", 405, BASE - 150, 46, WHITE, P(t, W_(13, "eighteen") - 0.2, W_(13, "eighteen") + 0.8))
        cartons(ctx, 760, BASE, 30, 130, 88, t, W_(14, "grown") - 0.2, 0.045, cols=6, col=hexc("A87A4C"))
        label(ctx, "2024-25", 760 + 3 * 140, BASE + 50, P(t, t14, t14 + 0.4), 26, MUTED, 3)
        odo(ctx, "₹5,45,000 CR", 760 + 3 * 140 - 5, BASE - 5 * 98 - 70, 64, AMBER2, P(t, W_(14, "lakh") - 0.4, W_(14, "lakh") + 0.9))
        sa = P(t, W_(14, "thirty") - 0.2, W_(14, "thirty") + 0.1)
        if sa > 0:
            slam(ctx, "30×", 470, 470, t, W_(14, "thirty") - 0.15, 130, AMBER)
            label(ctx, "AS MUCH", 470, 535, sa, 28, WHITE, 4)
        ungroup(ctx, pa)
        rupee_note = P(t, W_(13, "eighteen") + 0.1, W_(13, "eighteen") + 0.5) * pa
        if rupee_note > 0:
            font(ctx, 22, "Bold"); rtext(ctx, "1 carton = ₹18,000 crore of phones made", 405, 640, A_(MUTED, rupee_note), align="center")
    # -- imports: a donut that empties
    ia = win(t, t15, t17 - 0.1)
    if ia > 0:
        group(ctx)
        fr = 0.75 * (1 - P(t, W_(16, "close") - 0.3, W_(16, "zero") + 0.3, eio))
        donut(ctx, 960, 590, 230, fr + 0.0002, P(t, W_(15, "imported") - 0.3, W_(15, "seventy") + 0.3), 1.0, col=CORAL, base=hexc("2A3D63"), lw=90)
        pct = f"{round(fr * 100)}%" if fr > 0.01 else "0.02%"
        font(ctx, 96, "Black"); rtext(ctx, pct, 960, 625, A_(CORAL if fr > 0.01 else GOOD, P(t, W_(15, "seventy") - 0.2, W_(15, "seventy") + 0.3)), align="center", shadow=1)
        label(ctx, "OF PHONES BOUGHT IN INDIA WERE IMPORTED", 960, 300, P(t, t15, t15 + 0.4), 30, WHITE, 3)
        chip(ctx, "2014-15", 620, 420, P(t, W_(15, "seventy") - 0.2, W_(15, "seventy")) * (1 - P(t, t16 - 0.2, t16)), size=28, fill=0.2)
        chip(ctx, "2024-25: CLOSE TO ZERO", 1330, 420, P(t, W_(16, "close") - 0.2, W_(16, "close") + 0.2), col=GOOD, size=28, fill=0.9, tcol=INK)
        for k in range(4):   # import ships fading away
            sa_ = 1 - P(t, W_(16, "close") - 0.3 + k * 0.1, W_(16, "zero") + k * 0.1)
            mob(ctx, 1330 + (k % 2) * 110, 560 + (k // 2) * 200, 140, sa_ * P(t, t15 + 0.3 + k * 0.1, t15 + 0.6 + k * 0.1), col=hexc("5B3A3F"))
        ungroup(ctx, ia)
    # -- exports and electronics: two pairs of bars
    ba = win(t, t17, t19 - 0.1)
    if ba > 0:
        group(ctx)
        base = 840
        def bar(x, val, mx, hmax, p, col, lab, num, numcol):
            h = hmax * val / mx * eo5(clamp(p))
            ctx.set_source_rgba(*col[:3], 1); rrect(ctx, x - 70, base - max(h, 4), 140, max(h, 4), 10); ctx.fill()
            font(ctx, 22, "Bold"); text(ctx, lab, x, base + 40, A_(MUTED, 1), align="center")
            font(ctx, 36, "Black"); rtext(ctx, num, x, base - max(h, 4) - 22, A_(numcol, clamp(p * 2)), align="center")
        label(ctx, "PHONE EXPORTS", 520, 300, P(t, t17, t17 + 0.4), 30, WHITE, 3)
        bar(400, 1500, 200000, 440, P(t, W_(17, "one") - 0.2, W_(17, "one") + 0.5), AMBER, "2014-15", "₹1,500 CR", WHITE)
        bar(640, 200000, 200000, 440, P(t, W_(17, "lakh") - 0.4, W_(17, "lakh") + 0.6), AMBER, "2024-25", "₹2 LAKH CR", AMBER2)
        ea = P(t, t18 - 0.1, t18 + 0.4)
        if ea > 0:
            label(ctx, "ALL ELECTRONICS MADE", 1400, 300, ea, 30, WHITE, 3)
            bar(1280, 190000, 1200000, 440, P(t, W_(18, "one") - 0.2, W_(18, "one") + 0.5), TEAL, "2014-15", "₹1.9 LAKH CR", WHITE)
            bar(1520, 1200000, 1200000, 440, P(t, W_(18, "twelve") - 0.4, W_(18, "twelve") + 0.6), TEAL, "2024-25", "₹12 LAKH CR", hexc("8FE3D6"))
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(260, base, 1400, 2); ctx.fill()
        ungroup(ctx, ba)
    # -- 300 factories, then calendar 2025 exports
    fa = win(t, t19, t21 - 0.1)
    if fa > 0:
        group(ctx)
        label(ctx, "MORE THAN 300 PHONE FACTORIES", 960, 300, P(t, t19 - 0.1, t19 + 0.4), 34, WHITE, 3)
        n = 30
        for k in range(n):
            p = P(t, W_(19, "three") - 0.2 + k * 0.03, W_(19, "three") + 0.15 + k * 0.03, eback)
            if p <= 0: continue
            r, c = divmod(k, 10)
            x = 470 + c * 108; y = 470 + r * 130
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(p, 0, 1.15)); ctx.translate(-x, -y)
            factory(ctx, x, y + 40, 26, 1.0, t, 0.6, lit=0.5 + 0.5 * P(t, t20, t20 + 0.5))
            ctx.restore()
        font(ctx, 20, "Bold"); text(ctx, "one icon = 10 factories", 960, 820, A_(MUTED, P(t, W_(19, "three"), W_(19, "three") + 0.5)), align="center")
        ga = P(t, t20 - 0.1, t20 + 0.4)
        if ga > 0:
            dim(ctx, ga * 0.9)
            bubble(ctx, 520, 440, 880, 260, ga)
            label(ctx, "SMARTPHONE EXPORTS, CALENDAR YEAR 2025", 960, 500, ga, 26, MUTED, 3)
            odo(ctx, "₹2,62,452 CRORE", 960, 620, 84, AMBER2, P(t, W_(20, "two") - 0.2, W_(20, "lakh") + 1.0))
        ungroup(ctx, fa)
    ctx.restore()
    q_heading(ctx, t, t12, t13, 1, "How India started making phones")
    ha = P(t, t21 - 0.2, t21 + 0.3) * (1 - P(t, LE(21) + 0.3, LE(21) + 0.6))
    if ha > 0:
        bubble(ctx, 210, 470, 1500, 130, ha)
        headline(ctx, "One of the biggest things India sells", 560, t, t21, 66, WHITE, hi={3}, a=ha)
    src_tag(ctx, SRC_M, P(t, t13, t13 + 0.5) * (1 - P(t, LE(21), LE(21) + 0.4)))
ev(L(12) - 0.4, "puzzle", 0.5)
ev(W_(13, "eighteen") - 0.3, "boxdrop", 0.5)
for _k in range(0, 30, 3): ev(W_(14, "grown") - 0.2 + _k * 0.045, "boxdrop", 0.3)
ev(W_(14, "thirty") - 0.15, "impact", 0.4)
ev(L(15) - 0.2, "swish", 0.3); ev(W_(16, "close") - 0.3, "drain", 0.35); ev(W_(16, "zero"), "chime", 0.3)
ev(W_(17, "one") - 0.2, "pop", 0.35); ev(W_(17, "lakh") - 0.4, "rise", 0.4)
ev(W_(18, "one") - 0.2, "pop", 0.35); ev(W_(18, "twelve") - 0.4, "rise", 0.4)
for _k in range(0, 30, 3): ev(W_(19, "three") - 0.2 + _k * 0.03, "pop", 0.22)
ev(L(20) - 0.1, "whoosh", 0.3); ev(L(21) - 0.2, "riser", 0.3)
SHAKE.append((W_(14, "thirty") - 0.05, 0.6))


# =========================================================== E  the PLI scheme (22-32)
def scene_pli(ctx, t):
    t22, t23, t24, t25, t26, t27, t28, t29, t30, t31, t32 = (L(i) for i in range(22, 33))
    ctx.save(); cam(ctx, t, [(t22 - 0.6, 1.0, 960, 540), (t24, 1.0, 960, 540), (W_(24, "more"), 1.08, 960, 560), (t25, 1.0, 960, 540),
                             (t27, 1.0, 960, 540), (LE(27), 1.04, 960, 540), (t28, 1.0, 960, 540), (LE(32) + 0.5, 1.02, 960, 540)], wob=0.35)
    stage(ctx, 1.0, 880)
    # -- the three words
    wa = win(t, t23 - 0.1, t24 - 0.1)
    if wa > 0:
        for k, (wd, key) in enumerate((("PRODUCTION", "production"), ("LINKED", "linked"), ("INCENTIVE", "incentive"))):
            ts = W_(23, key)
            p = P(t, ts - 0.2, ts + 0.2, eback)
            if p <= 0: continue
            y = 420 + k * 140
            font(ctx, 96, "Black")
            w0 = rw(ctx, wd[0])
            ctx.save(); ctx.translate(960, y); SCy(ctx, clamp(p, 0, 1.1)); ctx.translate(-960, -y)
            tw = rw(ctx, wd); x0 = 960 - tw / 2
            ctx.set_source_rgba(*AMBER[:3], wa); rrect(ctx, x0 - 12, y - 84, w0 + 24, 104, 12); ctx.fill()
            rtext(ctx, wd[0], x0, y, A_(INK, wa)); rtext(ctx, wd[1:], x0 + w0, y, A_(WHITE, wa), shadow=wa)
            ctx.restore()
    # -- the salesman's bonus
    sa = win(t, t24, t25 - 0.1)
    if sa > 0:
        group(ctx)
        more = P(t, W_(24, "more") - 0.3, W_(24, "more") + 0.4)
        nbox = int(8 * more)
        sales_counter(ctx, 760, 820, 1.25, nbox, 1.0, t)
        bonus_envelope(ctx, 1380, 560, mix(0.9, 1.4, more), 1.0, open_=more, fat=more, label="BONUS")
        noa = P(t, W_(24, "no", 0) - 0.2, W_(24, "no", 0) + 0.2) * (1 - P(t, W_(24, "more") - 0.3, W_(24, "more")))
        chip(ctx, "NO SALES, NO BONUS", 1380, 380, noa, col=MUTED, size=30, fill=0.9, tcol=INK)
        chip(ctx, "MORE SALES, MORE BONUS", 1380, 380, more, col=GOOD, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, sa)
        example_tag(ctx, sa)
    # -- the government pays a share of extra goods, only after they are made and sold
    ga = win(t, t25, t28 - 0.1)
    if ga > 0:
        group(ctx)
        factory(ctx, 470, 700, 90, 1.0, t, 1.0, lit=0.6)
        # conveyor of phone boxes leaving the factory
        ctx.set_source_rgba(*hexc("2C3F63")[:3], 1); rrect(ctx, 620, 690, 760, 26, 13); ctx.fill()
        for k in range(10):
            x = 640 + ((t * 120 + k * 80) % 760)
            phone_box(ctx, x, 660, 40, 56, P(t, t25, t25 + 0.4) * clamp((1380 - x) / 60))
        label(ctx, "MADE", 760, 780, P(t, W_(26, "made") - 0.2, W_(26, "made") + 0.2), 30, WHITE, 4)
        tick_mark(ctx, 860, 768, 26, P(t, W_(26, "made"), W_(26, "made") + 0.3))
        label(ctx, "SOLD", 1060, 780, P(t, W_(26, "sold") - 0.2, W_(26, "sold") + 0.2), 30, WHITE, 4)
        tick_mark(ctx, 1150, 768, 26, P(t, W_(26, "sold"), W_(26, "sold") + 0.3))
        # payment: a small share comes back
        pp = P(t, W_(25, "share") - 0.2, W_(25, "share") + 0.6)
        if pp > 0:
            arrow(ctx, 1500, 520, 640, 470, P(t, W_(25, "share"), W_(25, "share") + 0.6), GOOD, 7, 24, curve=-0.25)
            govt(ctx, 1600, 680, 1.3, pp)
            label(ctx, "GOVERNMENT", 1600, 730, pp, 24, MUTED, 3)
            chip(ctx, "A SMALL SHARE OF EXTRA SALES", 1080, 360, pp * (1 - P(t, t26 - 0.2, t26)), col=GOOD, size=28, fill=0.9, tcol=INK)
        na = P(t, W_(26, "after") - 0.2, W_(26, "after") + 0.2) * (1 - P(t, t27 - 0.2, t27))
        chip(ctx, "PAID AFTER, NOT BEFORE", 1080, 360, na, col=AMBER, size=30, fill=0.9, tcol=INK)
        oa = P(t, t27 - 0.1, t27 + 0.3)
        if oa > 0:
            dim(ctx, oa * 0.8)
            font(ctx, 70, "Black"); rtext(ctx, "PROMISES", 960, 440, A_(MUTED, oa), align="center")
            w_ = rw(ctx, "PROMISES")
            strike(ctx, 960 - w_ / 2 - 10, 960 + w_ / 2 + 10, 420, P(t, W_(27, "promises"), W_(27, "promises") + 0.3), CORAL, 10)
            stamp(ctx, "PAYS FOR OUTPUT", 960, 620, t, W_(27, "output") - 0.25, 84, GOOD, rot=-0.06)
        ungroup(ctx, ga)
    # -- results board
    ra = win(t, t28, LE(32) + 0.6)
    if ra > 0:
        group(ctx)
        # 32 companies
        label(ctx, "32 COMPANIES APPROVED", 520, 290, P(t, W_(28, "thirty") - 0.2, W_(28, "thirty") + 0.2), 28, WHITE, 3)
        for k in range(32):
            p = P(t, W_(28, "thirty") - 0.1 + k * 0.025, W_(28, "thirty") + 0.2 + k * 0.025, eback)
            if p <= 0: continue
            r, c = divmod(k, 8)
            x = 300 + c * 62; y = 360 + r * 62
            ctx.set_source_rgba(*mixc(SLATE, AMBER, 0.6)[:3], 1); ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(p, 0, 1.15))
            rrect(ctx, -22, -22, 44, 44, 8); ctx.fill(); ctx.set_source_rgba(*INK[:3], 1); ctx.rectangle(-10, -4, 8, 8); ctx.rectangle(4, -4, 8, 8); ctx.fill(); ctx.restore()
        # investment vs target
        ia = P(t, t29 - 0.2, t29 + 0.3)
        if ia > 0:
            base = 860; x0 = 290
            label(ctx, "INVESTED", 400, 655, ia, 24, MUTED, 3)
            tw = 440 * 7000 / 17519
            hp = P(t, W_(29, "seventeen") - 0.3, W_(29, "seventeen") + 0.6)
            ctx.set_source_rgba(*AMBER[:3], 1); rrect(ctx, x0, 690, 440 * eo5(hp), 54, 10); ctx.fill()
            font(ctx, 30, "Black"); rtext(ctx, "₹17,519 CR", x0 + 10, 790, A_(AMBER2, hp))
            tp = P(t, W_(29, "target") - 0.2, W_(29, "target") + 0.3)
            ctx.set_source_rgba(*WHITE[:3], tp); ctx.set_line_width(4); ctx.set_dash([10, 7]); ctx.move_to(x0 + tw, 675); ctx.line_to(x0 + tw, 760); ctx.stroke(); ctx.set_dash([])
            font(ctx, 20, "Bold"); rtext(ctx, "TARGET ₹7,000 CR", x0 + tw - 8, 830, A_(WHITE, tp), align="center")
            chip(ctx, "2.5× THE TARGET", 640, 596, P(t, W_(29, "target") + 0.3, W_(29, "target") + 0.6), col=GOOD, size=24, fill=0.9, tcol=INK)
        # production and exports
        oa = P(t, t30 - 0.2, t30 + 0.3)
        if oa > 0:
            panel(ctx, 1000, 250, 640, 300, oa, r=22, accent=AMBER)
            label(ctx, "GOODS PRODUCED", 1320, 300, oa, 22, MUTED, 3)
            odo(ctx, "₹11 LAKH CRORE", 1320, 368, 50, WHITE, P(t, W_(30, "eleven") - 0.2, W_(30, "eleven") + 0.7), a=oa)
            ea2 = P(t, W_(30, "exported") - 0.2, W_(30, "exported") + 0.2)
            label(ctx, "OF WHICH EXPORTED", 1320, 425, ea2, 22, MUTED, 3)
            odo(ctx, "₹6.2 LAKH CRORE", 1320, 493, 50, AMBER2, P(t, W_(30, "six") - 0.2, W_(30, "six") + 0.7), a=ea2)
            font(ctx, 18, "Bold"); text(ctx, "to February 2026", 1320, 535, A_(MUTED, oa), align="center")
        # jobs vs target
        ja = P(t, t31 - 0.2, t31 + 0.3)
        if ja > 0:
            panel(ctx, 1000, 590, 640, 300, ja, r=22, accent=AMBER)
            label(ctx, "DIRECT JOBS CREATED", 1320, 650, ja, 22, MUTED, 3)
            jp = P(t, W_(31, "one") - 0.2, W_(31, "one") + 0.8)
            fill = 560 * 185175 / 200000 * eo5(jp)
            ctx.set_source_rgba(*hexc("2A3D63")[:3], ja); rrect(ctx, 1040, 700, 560, 50, 12); ctx.fill()
            ctx.set_source_rgba(*GOOD[:3], ja); rrect(ctx, 1040, 700, max(fill, 1), 50, 12); ctx.fill()
            tp = P(t, W_(31, "target") - 0.2, W_(31, "target") + 0.3)
            ctx.set_source_rgba(*WHITE[:3], tp); ctx.set_line_width(4); ctx.set_dash([10, 7]); ctx.move_to(1600, 688); ctx.line_to(1600, 762); ctx.stroke(); ctx.set_dash([])
            font(ctx, 34, "Black"); rtext(ctx, "1,85,175", 1050, 810, A_(GOOD, jp))
            font(ctx, 20, "Bold"); text(ctx, "TARGET 2,00,000", 1600, 810, A_(WHITE, tp), align="right")
            ia2 = P(t, t32 - 0.2, t32 + 0.3)
            if ia2 > 0:
                font(ctx, 22, "Bold"); text(ctx, "All jobs linked to phone making: about 12 lakh", 1320, 860, A_(AMBER2, ia2), align="center")
        ungroup(ctx, ra)
    ctx.restore()
    q_heading(ctx, t, t22, t23, 2, "What the PLI scheme does")
    src_tag(ctx, SRC_PLI, win(t, t28, LE(31) + 0.3))
    src_tag(ctx, SRC_IND, win(t, t32, LE(32) + 0.4))
ev(L(22) - 0.4, "puzzle", 0.5)
for _w in ("production", "linked", "incentive"): ev(W_(23, _w) - 0.2, "stamp", 0.3)
ev(L(24) - 0.1, "register", 0.35); ev(W_(24, "no", 0) - 0.1, "error", 0.25); ev(W_(24, "more") - 0.2, "coins", 0.4)
ev(L(25), "belt", 0.35); ev(W_(25, "share") - 0.1, "coins", 0.35)
ev(W_(26, "made"), "pop", 0.35); ev(W_(26, "sold"), "pop", 0.35)
ev(W_(27, "promises"), "scratch", 0.35); ev(W_(27, "output") - 0.25, "stamp", 0.45)
for _k in range(0, 32, 4): ev(W_(28, "thirty") - 0.1 + _k * 0.025, "pop", 0.22)
ev(W_(29, "seventeen") - 0.3, "rise", 0.35); ev(W_(29, "target"), "tick", 0.3)
ev(W_(30, "eleven") - 0.2, "tick", 0.3); ev(W_(30, "six") - 0.2, "tick", 0.3)
ev(W_(31, "one") - 0.2, "rise", 0.3); ev(W_(31, "target"), "tick", 0.3)
SHAKE.append((W_(27, "output") - 0.1, 0.5))


# =========================================================== F  how much is made here (33-44)
def scene_value(ctx, t):
    t33, t34, t35, t36, t37, t38, t39, t40, t41, t42, t43, t44 = (L(i) for i in range(33, 45))
    ctx.save(); cam(ctx, t, [(t33 - 0.6, 1.0, 960, 540), (t34, 1.0, 960, 540), (t35 + 0.3, 1.1, 820, 560), (t36, 1.0, 960, 560),
                             (t37, 1.0, 960, 540), (t38, 1.0, 960, 540), (t41, 1.0, 960, 540), (t42, 1.0, 960, 540), (t44, 1.06, 900, 560),
                             (LE(44) + 0.5, 1.06, 900, 560)], wob=0.35)
    # -- the puzzle again: the costly pieces
    pa = win(t, t34 - 0.2, t37 - 0.1)
    if pa > 0:
        group(ctx)
        table_top(ctx, 1.0)
        def place(i, j):
            kind = piece_kind(i, j)
            if kind in HARD_KINDS:
                lift = P(t, W_(35, "expensive") - 0.2, W_(35, "expensive") + 0.4)
                out = P(t, W_(36, "abroad") - 0.3, W_(36, "abroad") + 0.4)
                back = P(t, W_(36, "shipped") - 0.1, W_(36, "shipped") + 0.6, eo3)
                return (1.0, mix(0, 1400, out) * (1 - back), -26 * lift + mix(0, -100, out) * (1 - back), 0.0)
            return (1.0, 0, 0, 0)
        ol = lambda i, j: (CORAL, P(t, W_(35, "expensive") - 0.2, W_(35, "expensive") + 0.3)) if piece_kind(i, j) in HARD_KINDS else None
        puzzle(ctx, 760, 560, 105, t, place, 1.0, outline=ol)
        # price tags on the costly parts
        for k, (kind, wd, y) in enumerate((("chip", "chips", 380), ("screen", "display", 560), ("camera", "camera", 740))):
            q = P(t, W_(35, wd) - 0.3, W_(35, wd) + 0.2, eback)
            if q <= 0: continue
            x = 1300
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
            panel(ctx, x - 40, y - 70, 400, 140, 1.0, r=20, accent=CORAL)
            part_icon(ctx, kind, x + 40, y, 70)
            font(ctx, 34, "Black"); text(ctx, {"chip": "CHIPS", "screen": "DISPLAY", "camera": "CAMERA"}[kind], x + 110, y - 6, A_(WHITE, 1))
            font(ctx, 22, "Bold"); text(ctx, "most costly", x + 110, y + 30, A_(CORAL, 1))
            ctx.restore()
        ungroup(ctx, pa)
        chip(ctx, "PUTTING IT TOGETHER: REAL WORK", 760, 950 - 60, P(t, t35 - 0.2, t35 + 0.2) * (1 - P(t, W_(35, "expensive") - 0.3, W_(35, "expensive"))), col=GOOD, size=28, fill=0.9, tcol=INK)
        chip(ctx, "MOSTLY MADE ABROAD, SHIPPED IN", 760, 950 - 60, P(t, W_(36, "abroad") - 0.3, W_(36, "abroad")) * pa, col=CORAL, size=28, fill=0.9, tcol=INK)
    # -- why chips are hard
    ca = win(t, t37, t38 - 0.1)
    if ca > 0:
        group(ctx)
        stage(ctx, 1.0, 860)
        clean_room(ctx, 960, 760, 1.35, 1.0, t)
        items = (("HUGE PLANTS", "huge"), ("VERY CLEAN ROOMS", "clean"), ("YEARS OF SKILL", "years"))
        for k, (s_, wd) in enumerate(items):
            chip(ctx, s_, 520 + k * 440, 300, P(t, W_(37, wd) - 0.3, W_(37, wd)), col=AMBER, size=30, fill=0.9, tcol=INK)
        chip(ctx, "ONLY A FEW COUNTRIES MAKE THEM AT SCALE", 960, 860, P(t, W_(37, "only") - 0.3, W_(37, "only")), col=WHITE, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    # -- out of every 100 rupees
    va = win(t, t38, t41 - 0.1)
    if va > 0:
        group(ctx)
        stage(ctx, 1.0, 0)
        lit = P(t, W_(38, "eighteen") - 0.3, W_(38, "twenty") + 0.4)
        unit_grid(ctx, 420, 300, 52, 20, P(t, t38 - 0.2, t38 + 1.0, LIN), hexc("2A3D63"), GOOD, 1.0, gap=8, lit=lit)
        for k in range(100):   # rupee sign on the lit cells
            if k >= 20 or lit <= 0: continue
            r, c = divmod(k, 10)
            rupee(ctx, 420 + c * 60 + 26 - 9, 300 + r * 60 + 36, 0.5, A_(INK, lit))
        font(ctx, 116, "Black"); rtext(ctx, "₹18–20", 1360, 520, A_(GOOD, lit), align="center", shadow=lit)
        font(ctx, 30, "Bold"); lines_in(ctx, "of every ₹100 a phone is worth is created in India", 1360, 590, 520, 40, A_(WHITE, P(t, W_(40, "hundred") - 0.3, W_(40, "hundred") + 0.2)))
        ma = P(t, t39 - 0.2, t39 + 0.3) * (1 - P(t, t40 - 0.3, t40))
        if ma > 0:
            panel(ctx, 1060, 640, 600, 200, ma, r=20, accent=AMBER)
            font(ctx, 26, "Black"); text(ctx, "VALUE ADDED", 1360, 700, A_(AMBER2, ma), align="center", spacing=3)
            font(ctx, 24, "Bold"); lines_in(ctx, "the part of the price that comes from work and parts in India", 1360, 745, 540, 32, A_(WHITE, ma))
        ungroup(ctx, va)
        font(ctx, 20, "Bold"); rtext(ctx, "each square = ₹1 of a ₹100 phone", 690, 330 - 50, A_(MUTED, va * P(t, t38, t38 + 0.5)), align="center")
    # -- why it matters, and the new scheme for components
    wa = win(t, t41, LE(44) + 0.6)
    if wa > 0:
        group(ctx)
        table_top(ctx, 1.0)
        def place2(i, j):
            return (1.0, 0, 0, 0)
        cut = P(t, W_(44, "cut") - 0.3, W_(44, "cut") + 0.8)
        def ol2(i, j):
            if piece_kind(i, j) in HARD_KINDS:
                return (mixc(CORAL, GOOD, cut), 1.0)
            return (GOOD, 0.5 * P(t, t41, t41 + 0.5))
        puzzle(ctx, 640, 560, 100, t, place2, 1.0, outline=ol2)
        ja = P(t, W_(41, "jobs") - 0.3, W_(41, "jobs"))
        chip(ctx, "MORE JOBS", 1300, 330, ja * (1 - P(t, t42 - 0.3, t42)), col=GOOD, size=32, fill=0.9, tcol=INK)
        chip(ctx, "LESS TO BUY FROM ABROAD", 1300, 430, P(t, W_(41, "trade") - 0.3, W_(41, "trade")) * (1 - P(t, t42 - 0.3, t42)), col=AMBER, size=32, fill=0.9, tcol=INK)
        sc = P(t, t42 - 0.2, t42 + 0.4)
        if sc > 0:
            panel(ctx, 1040, 260, 560, 420, sc, r=24, accent=AMBER)
            font(ctx, 24, "Black"); text(ctx, "NEW SCHEME", 1320, 320, A_(AMBER2, sc), align="center", spacing=4)
            font(ctx, 30, "Black"); lines_in(ctx, "for electronic components", 1320, 370, 500, 38, A_(WHITE, sc))
            for k, kind in enumerate(("chip", "camera", "battery", "screen")):
                part_icon(ctx, kind, 1160 + k * 105, 470, 56, sc * P(t, W_(42, "small") - 0.3 + 0.1 * k, W_(42, "small") + 0.1 * k))
            bp_ = P(t, W_(43, "forty") - 0.3, W_(43, "forty") + 0.8)
            odo(ctx, "₹40,000 CRORE", 1320, 600, 56, AMBER2, bp_, a=sc)
            font(ctx, 20, "Bold"); text(ctx, "money for the scheme, 2026 budget", 1320, 645, A_(MUTED, P(t, W_(43, "budget") - 0.2, W_(43, "budget") + 0.3) * sc), align="center")
        # a jigsaw cutting new pieces in India
        if cut > 0:
            jigsaw_saw(ctx, 1320, 760 + 30 * math.sin(t * 2), 0.8, cut * (1 - P(t, LE(44), LE(44) + 0.4)), t, on=1.0)
            for k in range(3):
                q = P(t, W_(44, "cut") + k * 0.25, W_(44, "cut") + k * 0.25 + 0.4, eback)
                mini_piece(ctx, 1460 + k * 80, 840 - 20 * k, 70 * clamp(q, 0, 1.1), GOOD, q * (1 - P(t, LE(44), LE(44) + 0.4)), rot=0.3 * k - 0.2)
            chip(ctx, "CUT IN INDIA, NOT ONLY FITTED HERE", 960, 950 - 60, P(t, W_(44, "cut") - 0.2, W_(44, "cut") + 0.2), col=GOOD, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, wa)
    ctx.restore()
    q_heading(ctx, t, t33, t34, 3, "How much of each phone is made in India")
    src_tag(ctx, SRC_IND, win(t, t38, t41 - 0.1))
    src_tag(ctx, SRC_M, win(t, t42, LE(43) + 0.3))
    example_tag(ctx, win(t, t34, t37 - 0.1) * 0)
ev(L(33) - 0.4, "puzzle", 0.5)
ev(L(34) - 0.1, "pieces", 0.35)
for _w in ("chips", "display", "camera"): ev(W_(35, _w) - 0.3, "pop", 0.4)
ev(W_(36, "abroad") - 0.3, "whoosh", 0.35); ev(W_(36, "shipped") - 0.1, "shiphorn", 0.3)
for _k in range(3): ev(W_(36, "shipped") + 0.4 + 0.1 * _k, "piece", 0.3)
ev(L(37) - 0.2, "cleanroom", 0.4)
for _w in ("huge", "clean", "years"): ev(W_(37, _w) - 0.3, "pop", 0.35)
ev(L(38) - 0.2, "swish", 0.3); ev(W_(38, "eighteen") - 0.3, "chime", 0.35)
ev(W_(41, "jobs") - 0.3, "pop", 0.35); ev(W_(41, "trade") - 0.3, "pop", 0.35)
ev(L(42) - 0.2, "riser", 0.3); ev(W_(43, "forty") - 0.3, "tick", 0.35)
ev(W_(44, "cut") - 0.3, "jigsaw", 0.45)


# =========================================================== G  recap (45-49)
def scene_recap(ctx, t):
    t45, t46 = L(45), L(46)
    ctx.save(); cam(ctx, t, [(t45 - 0.4, 1.04, 960, 560), (t46, 1.0, 960, 540), (LE(49) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Let us put it together", 300, t, t45 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t46 - 0.3, t46))
    cards = (("IMPORTS: 75% TO NEAR ZERO", "India now makes almost all the phones it uses", 46),
             ("EXPORTS: ₹2 LAKH CRORE", "From a small amount ten years earlier", 47),
             ("PLI: PAID FOR OUTPUT", "Only for phones actually made and sold", 48),
             ("MOST VALUE: STILL ABROAD", "About ₹18 to ₹20 of every ₹100 is added here", 49))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 330 + k * 420; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 195, y - 270, 390, 520, 1.0, r=26, accent=AMBER)
        if k == 0:
            mob(ctx, x - 50, y - 90, 150, 1.0); tag(ctx, "INDIA", x - 50, y + 20, 1.0, GOOD, size=18)
            mob(ctx, x + 60, y - 90, 150, 1.0); tag(ctx, "INDIA", x + 60, y + 20, 1.0, GOOD, size=18)
        elif k == 1:
            arrow(ctx, x - 120, y - 20, x + 120, y - 150, 1.0, AMBER, 12, 34, curve=-0.2)
            globe(ctx, x + 110, y - 160, 50, 30 + 10 * t, 20, {}, alpha=1.0)
        elif k == 2:
            bonus_envelope(ctx, x, y - 90, 0.9, 1.0, open_=0.6, fat=0.8, label="OUTPUT")
        else:
            pz = lambda i, j: (1.0, 0, 0, 0)
            ol = lambda i, j: (CORAL, 1.0) if piece_kind(i, j) in HARD_KINDS else None
            puzzle(ctx, x, y - 90, 36, t, pz, 1.0, outline=ol, shadow=False)
        font(ctx, 26, "Black"); lines_in(ctx, big, x, y + 110, 360, 32, A_(AMBER2, 1))
        font(ctx, 22, "Bold"); lines_in(ctx, small, x, y + 180, 350, 28, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(45) - 0.3, "riser", 0.35)
for _l in (46, 47, 48, 49): ev(L(_l) - 0.3, "piece", 0.5)


# =========================================================== H  take-away (50-51)
def scene_take(ctx, t):
    t50, t51 = L(50), L(51)
    ha = P(t, t50 - 0.1, t50 + 0.3) * (1 - P(t, t51 - 0.4, t51))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t50 - 0.5, 1.0, 960, 540), (t51, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0)
        headline(ctx, "One thing to take with you", 540, t, t50, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t51 - 0.2, t51 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t51 - 0.2, 1.05, 960, 560), (W_(51, "second") , 1.0, 960, 560), (LE(51) + 1.5, 0.94, 960, 560)], wob=0.3)
        group(ctx)
        table_top(ctx, 1.0)
        ask = P(t, W_(51, "many") - 0.3, W_(51, "many") + 0.5)
        pz = lambda i, j: (1.0, 0, -30 * ask if piece_kind(i, j) in HARD_KINDS else 0, 0)
        ol = lambda i, j: (CORAL, ask) if piece_kind(i, j) in HARD_KINDS else (GOOD, 0.5 * ask)
        puzzle(ctx, 960, 575, 84, t, pz, 1.0, outline=ol)
        tag(ctx, "MADE IN INDIA", 1300, 440, P(t, t51, t51 + 0.4), GOOD, size=28)
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "ASK A SECOND QUESTION", 960, 222, P(t, W_(51, "second") - 0.3, W_(51, "second")), col=WHITE, size=40, fill=0.9, tcol=INK)
        chip(ctx, "HOW MANY OF ITS PIECES WERE MADE IN INDIA?", 960, 880 - 40, P(t, W_(51, "many") - 0.3, W_(51, "many")), col=AMBER, size=40, fill=0.95, tcol=INK)
ev(L(50) - 0.3, "riser", 0.4); ev(L(51) - 0.1, "pieces", 0.35); ev(W_(51, "second") - 0.3, "chime", 0.35); ev(W_(51, "many") - 0.3, "piece", 0.5)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(51) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB (Ministry of Electronics and IT) and industry estimates. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(51) + 0.8, "chime", 0.5)


# =========================================================== edit plan
OUT_T = LE(51) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_puzzle, "puzzle", 1.0), (L(10) - 0.3, scene_q, "cut", 0.18), (L(12) - 0.6, scene_start, "puzzle", 1.0),
    (L(22) - 0.6, scene_pli, "puzzle", 1.0), (L(33) - 0.6, scene_value, "puzzle", 1.0),
    (L(45) - 0.4, scene_recap, "zoom", 0.6), (L(50) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The jigsaw"), (L(10), "Three questions"), (L(12), "How it started"),
            (L(22), "The PLI scheme"), (L(33), "How much is made here"), (L(45), "Recap"), (L(50), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(51) + 0.5, DUR + 1)]
QSPAN = [(L(12), L(22)), (L(22), L(33)), (L(33), L(45))]
QLAB = ("HOW IT STARTED", "PLI", "MADE HERE?")
TRACK_END = L(45)
TRACK_HIDE = [(L(12) - 0.6, L(13) + 0.2), (L(22) - 0.6, L(23) + 0.1), (L(33) - 0.6, L(34) + 0.1)]
LEAKS = [L(10) - 0.3, L(24) - 0.2, L(38) - 0.3, L(45) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(45), L(45) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(1, "two"), W_(13, "eighteen"), W_(14, "lakh"), W_(20, "two"), W_(29, "seventeen"), W_(30, "eleven"), W_(30, "six"), W_(43, "forty")]
AUD = dict(drops=[L(1) - 0.2, L(3) - 0.4, W_(14, "thirty") - 0.5, W_(27, "output") - 0.5, W_(40, "eighteen") - 0.5],
           progB=[(L(22), L(33))], progC=L(33), intro=L(3),
           beat=[(L(13) + 0.4, L(22) - 0.4), (L(23), L(33) - 0.4), (L(38), L(45) - 0.4), (L(46), L(50) - 0.4)],
           bass0=L(3) + 0.4, take=L(50),
           arp=[(L(4), L(10) - 0.4), (L(35), L(38) - 0.4), (LE(51) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(46) + 0.2], outro=LE(51) + 0.9)
