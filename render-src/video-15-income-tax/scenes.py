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

from obj4 import *
from obj5 import *
from obj5 import person as person5

from obj6 import *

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

from obj7 import figure, light_leak, paint_blur
from obj9 import coin, balance_scale, scale_geom
from obj10 import shopfront, rupee_note
from obj15 import *
from obj15 import _rand
from fx3 import any_flag, waffle, thali, house

def src_itd(ctx, a): src_tag(ctx, "Source: Income Tax Dept returns data, as reported (see description)", a)
def src_budget(ctx, a): src_tag(ctx, "Source: Union Budget 2025-26; MoSPI per capita NNI 2025-26", a)
def src_cbdt(ctx, a): src_tag(ctx, "Source: CBDT, provisional direct tax collections 2025-26 (net)", a)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0, x=W / 2):
    kwords(ctx, s, x, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)
def bubble(ctx, x, y, w, h, a):
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82 * a); rrect(ctx, x, y, w, h, h / 2); ctx.fill()

def lump(ctx, x, y, r, a, label=None, lab_a=1.0, glow_=0.0):
    if a <= 0: return
    if glow_ > 0: glow(ctx, x, y, r * 2.4, AMBER, 0.4 * glow_ * a)
    ctx.set_source_rgba(*BRAN_D[:3], a)
    ctx.move_to(x - r, y + 2); ctx.curve_to(x - r * 1.05, y - r * 0.9, x + r * 0.9, y - r * 1.1, x + r, y)
    ctx.curve_to(x + r * 0.9, y + r * 0.6, x - r * 0.8, y + r * 0.7, x - r, y + 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*BRAN[:3], a)
    ctx.move_to(x - r * 0.85, y - 2); ctx.curve_to(x - r * 0.9, y - r * 0.85, x + r * 0.75, y - r, x + r * 0.85, y - r * 0.1)
    ctx.curve_to(x + r * 0.6, y + r * 0.3, x - r * 0.6, y + r * 0.35, x - r * 0.85, y - 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.arc(x - r * 0.3, y - r * 0.45, r * 0.18, 0, 6.283); ctx.fill()
    if label and lab_a > 0:
        font(ctx, 24, "Black"); text(ctx, label, x, y - r - 22, A_(WHITE, a * lab_a), align="center", spacing=2)

def weight_block(ctx, x, base, s, a, label="", col=STEEL):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(x - s * 0.5, base); ctx.line_to(x - s * 0.36, base - s * 0.7); ctx.line_to(x + s * 0.36, base - s * 0.7); ctx.line_to(x + s * 0.5, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*STEEL_D[:3], a); ctx.set_line_width(s * 0.07); ctx.arc(x, base - s * 0.78, s * 0.14, math.pi, 0); ctx.stroke()
    if label: font(ctx, int(s * 0.22), "Black"); rtext(ctx, label, x, base - s * 0.22, A_(INK, a), align="center")

def plate_icon(ctx, x, y, r, a):
    if a <= 0: return
    ctx.set_source_rgba(*STEEL[:3], a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("E3E8EF")[:3], a); ctx.arc(x, y, r * 0.78, 0, 6.283); ctx.fill()
    for k, c in enumerate((CORAL, AMBER, GREEN)):
        an = k * 2.1 + 0.4
        ctx.set_source_rgba(*c[:3], a); ctx.arc(x + r * 0.4 * math.cos(an), y + r * 0.4 * math.sin(an), r * 0.24, 0, 6.283); ctx.fill()
def book_icon(ctx, x, y, s, a):
    if a <= 0: return
    for sx in (-1, 1):
        ctx.set_source_rgba(*(hexc("5B8DEF") if sx < 0 else hexc("4A7BD9"))[:3], a)
        ctx.move_to(x, y - s * 0.32); ctx.line_to(x + sx * s * 0.5, y - s * 0.4); ctx.line_to(x + sx * s * 0.5, y + s * 0.32); ctx.line_to(x, y + s * 0.4); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(2)
    for k in range(3):
        for sx in (-1, 1):
            ctx.move_to(x + sx * s * 0.1, y - s * 0.15 + k * s * 0.15); ctx.line_to(x + sx * s * 0.4, y - s * 0.2 + k * s * 0.15)
    ctx.stroke()

# ------------------------------------------------ the crowd of dots used in the hook
CROWD = [(160 + 34 * i + (17 if j % 2 else 0), 300 + 34 * j) for j in range(14) for i in range(48)]
FILERS = sorted(range(len(CROWD)), key=lambda k: _rand(k, 11))[:40]
ZERO = set(FILERS[:27])

# =========================================================== A  hook (0-4)
def scene_hook(ctx, t):
    t1, t2, t3, t4, t5 = (L(i) for i in range(1, 6))
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 560), (t1 - 0.2, 1.0, 960, 540), (t2, 1.0, 960, 540), (t3, 1.05, 960, 560), (t4, 1.0, 960, 540)], wob=0.4)
    fa = 1 - P(t, t4 - 0.4, t4)
    rev = P(t, 0.2, 2.2)
    f1 = P(t, wt(1, "eight") - 0.2, wt(1, "eight") + 0.5)
    f2 = P(t, wt(2, "two") - 0.2, wt(2, "two") + 0.6)
    for k, (x, y) in enumerate(CROWD):
        q = clamp((rev * 900 - (x - 160) * 0.5 - (y - 300) * 0.4) / 60)
        if q <= 0: continue
        isf = k in FILERS
        col = SLATE
        a = 0.85 * q * fa
        if f1 > 0:
            a *= 1 - 0.55 * f1 * (0 if isf else 1)
            if isf: col = mixc(SLATE, AMBER, f1)
        if f2 > 0 and k in ZERO: col = mixc(AMBER, CORAL, f2)
        ctx.set_source_rgba(*col[:3], a); ctx.arc(x, y, 10 * eback(q) if isf and f1 > 0 else 9 * eback(q), 0, 6.283); ctx.fill()
    ctx.restore()
    # labels
    la = P(t, 0.6, 1.1) * (1 - P(t, t1 - 0.3, t1))
    if la > 0:
        bubble(ctx, 560, 820, 800, 110, la)
        odometer(ctx, "146 CRORE PEOPLE", W / 2, 897, 64, AMBER2, P(t, 0.6, 2.0))
        font(ctx, 20, "Bold"); text(ctx, "EACH DOT = ABOUT 22 LAKH PEOPLE", W / 2, 260, A_(MUTED, la), align="center", spacing=3)
    lb = P(t, t1 - 0.2, t1 + 0.3) * (1 - P(t, t2 - 0.3, t2))
    if lb > 0:
        bubble(ctx, 460, 820, 1000, 110, lb)
        odometer(ctx, "8.80 CRORE RETURNS", W / 2, 897, 60, AMBER2, P(t, wt(1, "eight") - 0.2, wt(1, "eight") + 1.0))
        font(ctx, 20, "Bold"); text(ctx, "INCOME TAX RETURNS FILED IN 2025: ABOUT 40 DOTS", W / 2, 260, A_(MUTED, lb), align="center", spacing=3)
    lc = P(t, t2 - 0.2, t2 + 0.3) * (1 - P(t, t3 - 0.3, t3))
    if lc > 0:
        bubble(ctx, 410, 820, 1100, 110, lc)
        kwords(ctx, "2 of 3 returns: zero tax", W / 2, 895, t, wt(2, "two") - 0.1, 58, WHITE, weight="Black", hi={4, 5}, hicol=CORAL, alpha=lc)
        font(ctx, 20, "Bold"); text(ctx, "RETURNS FILED IN 2024", W / 2, 260, A_(MUTED, lc), align="center", spacing=3)
    ld = P(t, t3 - 0.2, t3 + 0.3) * (1 - P(t, t4 - 0.3, t4))
    if ld > 0:
        bubble(ctx, 360, 820, 1200, 110, ld)
        kwords(ctx, "Only a small share pays income tax.", W / 2, 895, t, t3 - 0.1, 54, WHITE, weight="Black", hi={1, 2}, alpha=ld)
    if t > t4 - 0.3:
        a = 1 - P(t, t5 - 0.4, t5)
        headline(ctx, "Why is that?", 470, t, t4 - 0.1, 84, WHITE, hi={2}, a=a)
        headline(ctx, "And does it mean most people pay no tax?", 590, t, wt(4, "does") - 0.2, 50, AMBER2, a=a)
    src_tag(ctx, "Source: World Bank population 2025; Income Tax Dept returns data", P(t, 0.8, 1.3) * (1 - P(t, t4 - 0.4, t4)))
ev(0.2, "riser", 0.3); ev(0.6, "beads", 0.4); ev(wt(1, "eight") - 0.2, "chime", 0.3); ev(wt(2, "two") - 0.2, "stamp", 0.4)
boom_at(L(3) - 0.1, 0.35, 0.45); ev(L(4) - 0.1, "pop", 0.4)

# =========================================================== B  the sieve (5-10)
def scene_sieve(ctx, t):
    t5, t6, t7, t8, t9, t10, t11 = (L(i) for i in range(5, 12))
    ctx.save(); cam(ctx, t, [(t5 - 0.3, 1.08, 960, 520), (t6, 1.0, 960, 520), (t7, 0.95, 900, 540), (t8, 1.0, 960, 560),
                             (t9, 1.15, 960, 430), (t10, 1.0, 960, 520), (t11, 1.03, 960, 520)], wob=0.5)
    sa = P(t, t6 - 0.3, t6 + 0.4, eback)
    pour = P(t, wt(7, "pour") - 0.2, wt(7, "pour") + 0.4) * (1 - P(t, t8 + 0.5, t8 + 1.2))
    shake = P(t, wt(7, "shake") - 0.1, wt(7, "shake") + 0.3) * (1 - P(t, t9 - 0.2, t9 + 0.4))
    falling = P(t, wt(8, "falls") - 0.4, wt(8, "falls") + 0.2) * (1 - P(t, t9 + 0.4, t9 + 1.4) * 0.8)
    fill = P(t, wt(8, "falls") - 0.2, t9 + 1.0, eio)
    # lower bowl catching flour
    bowl(ctx, 960, 960, 640, P(t, t7 - 0.2, t7 + 0.3), fill=fill)
    flour_fall(ctx, 960, 520, 520, 850, t, falling, dens=1.0, n=110)
    # pouring bowl, tilted, top left
    if pour > 0:
        ctx.save(); ctx.translate(560, 250); ctx.rotate(0.9 * eo3(pour)); bowl(ctx, 0, 90, 300, pour, fill=0.7 * (1 - P(t, wt(7, "pour"), t8 + 0.6))); ctx.restore()
        pour_stream(ctx, 690, 250, 860, 430, t, pour * P(t, wt(7, "pour"), wt(7, "pour") + 0.3) * (1 - P(t, t8, t8 + 0.6)))
    if sa > 0:
        ctx.save(); ctx.translate(960, 470); SCx(ctx, clamp(sa, 0, 1.1)); ctx.translate(-960, -470)
        sieve(ctx, 960, 470, 330, 1.0, t, shake=shake, lumps=8, lump_t=wt(9, "bigger") - 0.3)
        ctx.restore()
    if t > wt(9, "bigger"):
        callout(ctx, t, wt(9, "bigger"), 1100, 440, 1340, 300, "the bigger pieces stay on top", AMBER, 28, t1=t10)
    if t > t10 - 0.3:
        q = P(t, t10 - 0.2, t10 + 0.3, eback)
        chip(ctx, "INCOME TAX", 960, 640, clamp(q), size=34, fill=0.3)
    ctx.restore()
    # words
    if t < t6 + 0.4:
        headline(ctx, "A kitchen tool", 300, t, t5 - 0.1, 60, WHITE, hi={1, 2}, a=1 - P(t, t6, t6 + 0.4))
    la = P(t, t6 - 0.1, t6 + 0.3) * (1 - P(t, t7, t7 + 0.4))
    if la > 0: font(ctx, 28, "Black"); text(ctx, "A FLOUR SIEVE", 960, 780, A_(AMBER2, la), align="center", spacing=6)
    if t > t8 - 0.3:
        a = P(t, t8 - 0.2, t8 + 0.3) * (1 - P(t, t9 - 0.3, t9))
        bubble(ctx, 1240, 200, 560, 90, a); font(ctx, 32, "Black"); text(ctx, "Most of it falls through", 1520, 257, A_(WHITE, a), align="center")
    if t > t10 - 0.3:
        a = P(t, t10 - 0.2, t10 + 0.4) * (1 - P(t, t11 - 0.4, t11))
        headline(ctx, "India's income tax works like this sieve.", 170, t, t10 - 0.1, 50, WHITE, hi={1, 2}, a=a)
ev(L(5) - 0.1, "whoosh", 0.3); ev(L(6) - 0.2, "pop", 0.5); ev(wt(7, "pour") - 0.1, "flour", 0.5); ev(wt(7, "shake") - 0.1, "sieve", 0.6)
ev(wt(8, "falls") - 0.3, "flour", 0.45); ev(wt(8, "falls") + 0.4, "sieve", 0.4); ev(wt(9, "bigger") - 0.3, "stone", 0.4)
ev(L(10) - 0.1, "ding", 0.35)

# =========================================================== C  three questions (11-12)
def scene_q(ctx, t):
    t11, t12 = L(11), L(12)
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.04, 960, 540), (L(13), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 240, t, t11 - 0.1, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHO FALLS THROUGH?", "falls"), ("WHO STAYS ON TOP?", "stays"), ("HOW MUCH DO THEY PAY?", "much"))):
        q = P(t, wt(12, w_) - 0.3, wt(12, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            sieve(ctx, x, y - 90, 120, 1.0, t, tilt=0.32); flour_fall(ctx, x, y - 60, 180, y + 70, t, 1.0, 1.0, 40); bowl(ctx, x, y + 110, 240, 1.0, fill=0.5)
        elif k == 1:
            sieve(ctx, x, y + 10, 150, 1.0, t, tilt=0.32)
            for j in range(4): lump(ctx, x - 80 + j * 52, y - 10 + (j % 2) * 18, 22, 1.0)
        else:
            weight_block(ctx, x - 60, y + 100, 150, 1.0, "₹", AMBER); weight_block(ctx, x + 85, y + 100, 100, 1.0, "₹")
        font(ctx, 28, "Black"); text(ctx, lab, x, y + 185, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("falls", "stays", "much"): ev(wt(12, _w) - 0.3, "pop", 0.5)

# =========================================================== D  the holes: the limit (13-20)
SV = (560, 580, 360, 0.55)
def hole_pos(k, cx, cy, r, tilt, n=3):
    return cx + (k - (n - 1) / 2) * r * 0.55, cy + r * 0.1 * (k % 2) * tilt

def scene_limit(ctx, t):
    t13, t14, t15, t16, t17, t18, t19, t20, t21 = (L(i) for i in range(13, 22))
    cx, cy, r, tl = SV
    ctx.save(); cam(ctx, t, [(t13 - 0.3, 1.0, 960, 560), (t14, 1.12, 640, 600), (t15, 1.0, 960, 540), (t17, 1.0, 960, 560),
                             (t19, 1.03, 1040, 580), (t20, 1.0, 960, 560), (t21, 1.0, 960, 560)], wob=0.4)
    hole_hi = 0 if t > t14 - 0.2 else -1
    sieve(ctx, cx, cy, r, 1.0, t, shake=0.25 * P(t, t20 - 0.2, t20 + 0.3), holes=["LIMIT", "FARM", "CASH"], hole_hi=hole_hi, tilt=tl)
    hx, hy = hole_pos(0, cx, cy, r, tl)
    if hole_hi == 0: glow(ctx, hx, hy, 140, AMBER, 0.35 * (0.6 + 0.4 * math.sin(t * 4)))
    # people (dots) falling through the big hole at line 20
    fa = P(t, t20 - 0.2, t20 + 0.3)
    if fa > 0:
        for k in range(36):
            u = ((t - t20) * 0.7 + _rand(k, 3)) % 1
            x = hx + (_rand(k, 4) - 0.5) * 110; y = hy + u * 420
            ctx.set_source_rgba(*SLATE[:3], fa * (1 - u)); ctx.arc(x, y, 9, 0, 6.283); ctx.fill()
        font(ctx, 26, "Black"); text(ctx, "MOST INCOMES ARE BELOW IT", hx, 960, A_(WHITE, fa), align="center", spacing=2)
    # right side
    if t > t14 - 0.2 and t < t17 + 0.3:
        callout(ctx, t, wt(14, "biggest") - 0.2, hx + 20, hy - 20, 1080, 330, "the tax-free limit", AMBER, 30, t1=t17 + 0.3)
    ba = P(t, wt(15, "twelve") - 0.3, wt(15, "twelve") + 0.2)
    if ba > 0:
        slam(ctx, "₹12 LAKH", 1420, 520, t, wt(15, "twelve") - 0.2, 120, AMBER2)
        font(ctx, 24, "Bold"); text(ctx, "A YEAR WITH NO INCOME TAX (NEW REGIME)", 1420, 580, A_(WHITE, ba), align="center", spacing=2)
    sa = P(t, wt(16, "twelve") - 0.3, wt(16, "twelve") + 0.3)
    if sa > 0: chip(ctx, "₹12.75 LAKH FOR SALARIED PEOPLE", 1420, 650, sa, size=28, fill=0.22)
    # the comparison bars
    ca = P(t, t17 - 0.2, t17 + 0.3)
    if ca > 0:
        y1, y2 = 760, 860; x0 = 1080; full = 680
        font(ctx, 22, "Bold"); text(ctx, "TAX-FREE LIMIT", x0, y1 - 36, A_(MUTED, ca), spacing=2)
        ctx.set_source_rgba(*AMBER[:3], ca); rrect(ctx, x0, y1 - 20, full * P(t, t17, t17 + 0.8, eo5), 44, 12); ctx.fill()
        pa = P(t, wt(18, "two") - 0.3, wt(18, "two") + 0.6, eo5)
        if pa > 0:
            font(ctx, 22, "Bold"); text(ctx, "INCOME PER PERSON, 2025-26", x0, y2 - 36, A_(MUTED, pa), spacing=2)
            ctx.set_source_rgba(*SLATE[:3], pa); rrect(ctx, x0, y2 - 20, full / 5.77 * pa, 44, 12); ctx.fill()
            font(ctx, 30, "Black"); rtext(ctx, "₹2,08,000", x0 + full / 5.77 + 24, y2 + 13, A_(WHITE, pa))
        if t > wt(19, "six") - 0.2: stamp(ctx, "ABOUT 6 TIMES", 1640, 870, t, wt(19, "six") - 0.2, 40, AMBER, rot=-0.06)
    ctx.restore()
    if t > t13 - 0.3:
        a = P(t, t13 - 0.2, t13 + 0.3) * (1 - P(t, t14 + 0.6, t14 + 1.1))
        font(ctx, 26, "Bold"); text(ctx, "QUESTION 1", W / 2, 160, A_(AMBER2, a), align="center", spacing=8)
        headline(ctx, "The holes", 245, t, t13 - 0.1, 76, WHITE, a=a)
    src_budget(ctx, P(t, t15, t15 + 0.4) * (1 - P(t, t21 - 0.4, t21)))
ev(L(13) - 0.2, "whoosh", 0.3); ev(wt(14, "biggest") - 0.2, "draw", 0.4); boom_at(wt(15, "twelve") - 0.2, 0.3, 0.45)
ev(wt(16, "twelve") - 0.3, "pop", 0.4); ev(L(17) - 0.1, "fill", 0.4); ev(wt(18, "two") - 0.3, "fill", 0.35)
ev(wt(19, "six") - 0.2, "stamp", 0.5); ev(L(20) - 0.2, "sieve", 0.5); ev(L(20) + 0.2, "flour", 0.35)

# =========================================================== E  the other holes (21-28)
SV2 = (960, 330, 300, 0.4)
def scene_holes(ctx, t):
    t21, t22, t23, t24, t25, t26, t27, t28, t29 = (L(i) for i in range(21, 30))
    cx, cy, r, tl = SV2
    ctx.save(); cam(ctx, t, [(t21 - 0.3, 1.05, 960, 520), (t22, 1.0, 960, 540), (t24, 1.0, 960, 540), (t25, 1.03, 960, 600),
                             (t27, 1.0, 960, 540), (t28, 1.02, 1100, 600), (t29, 1.0, 960, 540)], wob=0.4)
    hh = 0 if t < t21 - 0.1 else (1 if t < t24 - 0.1 else 2)
    sieve(ctx, cx, cy, r, 1.0, t, shake=0.2 * P(t, t27 - 0.2, t27 + 0.3) * (1 - P(t, t28, t28 + 0.5)), holes=["LIMIT", "FARM", "CASH"], hole_hi=hh, tilt=tl)
    for k, lab in enumerate(("LIMIT", "FARM INCOME", "CASH WORK")):
        if k > hh: continue
        hx, hy = hole_pos(k, cx, cy, r, tl)
        lx = (700, 960, 1220)[k]
        q = P(t, (t13x := (L(13), t21, t24)[k]) - 0.2, t13x + 0.3) if k else 1.0
        cur = (k == hh)
        ctx.set_source_rgba(*AMBER[:3], 0.7 * q); ctx.set_line_width(2.5); ctx.move_to(hx, hy + 26); ctx.line_to(lx, 505); ctx.stroke()
        chip(ctx, lab, lx, 530, q * (1.0 if cur else 0.55), size=24, fill=0.3 if cur else 0.12)
    # farm
    fa = P(t, t21, t21 + 0.4) * (1 - P(t, t24 - 0.4, t24))
    if fa > 0:
        waffle(ctx, 560, 600, 24, 43, P(t, wt(23, "forty") - 0.4, wt(23, "forty") + 1.2), SLATE, hexc("7FD38C"), fa, order_from_end=False, gap=5)
        ka = P(t, wt(22, "farming") - 0.3, wt(22, "farming") + 0.3)
        if ka > 0:
            font(ctx, 30, "Black"); text(ctx, "FARM INCOME", 1000, 680, A_(WHITE, fa * ka))
            text(ctx, "IS NOT TAXED", 1000, 725, A_(AMBER2, fa * ka))
            font(ctx, 20, "Bold"); text(ctx, "UNDER THE INCOME TAX LAW", 1000, 760, A_(MUTED, fa * ka), spacing=2)
        oa = P(t, wt(23, "forty") - 0.3, wt(23, "forty") + 1.0)
        if oa > 0:
            odometer(ctx, "43 OF 100 WORKERS", 1000, 850, 46, hexc("7FD38C"), oa * fa, align="left")
            font(ctx, 20, "Bold"); text(ctx, "WORK IN FARMING (PLFS 2025)", 1000, 890, A_(MUTED, fa * oa), spacing=2)
    # cash work
    ka = P(t, t24, t24 + 0.4) * (1 - P(t, t27 - 0.4, t27))
    if ka > 0:
        items = (("SMALL SHOPS", "small"), ("BUILDING SITES", "building"), ("DAILY WORK", "daily"))
        for j, (lab, w_) in enumerate(items):
            q = P(t, wt(25, w_) - 0.3, wt(25, w_) + 0.3, eback)
            if q <= 0: continue
            x = 560 + j * 400; base = 800
            ctx.save(); ctx.translate(x, base); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -base)
            if j == 0: shopfront(ctx, x, base, 190, 150, hexc("4A6FA5"), ka)
            elif j == 1:
                ibeam(ctx, x - 110, base - 150, 220, ka); ibeam(ctx, x - 80, base - 90, 160, ka)
                figure(ctx, x + 60, base, 60, SHIRTS[3], ka)
            else:
                figure(ctx, x, base, 70, SHIRTS[1], ka); rupee_note(ctx, x + 70, base - 60, 60, ka, rot=-0.2)
            font(ctx, 24, "Black"); text(ctx, lab, x, base + 50, A_(WHITE, ka), align="center", spacing=2)
            ctx.restore()
        ca = P(t, wt(25, "cash") - 0.3, wt(25, "cash") + 0.2)
        if ca > 0: chip(ctx, "OFTEN PAID IN CASH, NO SALARY SLIP", 960, 935, ca * ka, size=26, fill=0.25)
        ua = P(t, t26 - 0.2, t26 + 0.3)
        if ua > 0:
            bubble(ctx, 460, 590, 1000, 76, ua * ka); font(ctx, 28, "Black"); text(ctx, "Small incomes, many never reach the limit", W / 2, 638, A_(WHITE, ua * ka), align="center")
    # some try to stay outside: a lump rolls off the rim, records are matched
    ra = P(t, t27 - 0.3, t27 + 0.2) * (1 - P(t, t29 - 0.4, t29))
    if ra > 0:
        u = P(t, t27, t27 + 1.6, eio)
        lump(ctx, mix(1200, 1480, u), cy - 20 + 120 * u * u, 26, ra)
        if u > 0.2: font(ctx, 24, "Black"); text(ctx, "TRIES TO STAY OUTSIDE", 1500, cy - 70, A_(CORAL, ra * P(t, t27 + 0.4, t27 + 0.8)), align="center", spacing=2)
        recs = (("BANK INTEREST", "interest"), ("SHARE SALES", "share"), ("PROPERTY PURCHASES", "property"))
        for j, (lab, w_) in enumerate(recs):
            q = P(t, wt(28, w_) - 0.3, wt(28, w_) + 0.3, eback)
            if q <= 0: continue
            y = 650 + j * 105
            panel(ctx, 380, y - 40, 470, 80, ra * clamp(q), r=16)
            font(ctx, 26, "Black"); text(ctx, lab, 615, y + 10, A_(WHITE, ra * clamp(q)), align="center", spacing=1)
            arrow(ctx, 860, y, 1250, 760, P(t, wt(28, w_), wt(28, w_) + 0.6) * ra, AMBER, lw=4, head=14, curve=0.15)
        fq = P(t, wt(28, "matches") - 0.3, wt(28, "matches") + 0.3)
        return_form(ctx, 1400, 760, 240, ra * fq)
        if t > wt(28, "property") + 0.3: stamp(ctx, "MATCHED", 1400, 760, t, wt(28, "property") + 0.3, 40, GREEN, rot=-0.1)
    ctx.restore()
    if t < t25 and t > t21 - 0.3: src_tag(ctx, "Source: Income-tax Act s.10(1); MoSPI PLFS 2025", P(t, t22, t22 + 0.4) * (1 - P(t, t24 - 0.4, t24)))
ev(L(21) - 0.2, "pop", 0.4); ev(wt(23, "forty") - 0.4, "beads", 0.5); ev(L(24) - 0.2, "pop", 0.4)
for _w in ("small", "building", "daily"): ev(wt(25, _w) - 0.3, "pop", 0.35)
ev(wt(25, "cash") - 0.3, "paper", 0.4); ev(L(27) - 0.1, "roll", 0.4)
for _w in ("interest", "share", "property"): ev(wt(28, _w) - 0.2, "scan", 0.45)
ev(wt(28, "property") + 0.3, "stamp", 0.5)

# =========================================================== F  who stays on top (29-32)
TOP = [(700, 540, 70, "SALARIED", "salaried", 0), (960, 500, 82, "PROFESSIONALS", "professionals", 1), (1220, 545, 76, "BUSINESS OWNERS", "business", 0)]
def scene_top(ctx, t):
    t29, t30, t31, t32, t33 = (L(i) for i in range(29, 34))
    ctx.save(); cam(ctx, t, [(t29 - 0.3, 1.1, 960, 540), (t30, 1.0, 960, 560), (t31, 1.12, 960, 520), (t32, 1.0, 960, 540), (t33, 1.03, 960, 540)], wob=0.4)
    sieve(ctx, 960, 560, 430, 1.0, t, shake=0.15 * P(t, t31 - 0.1, t31 + 0.2) * (1 - P(t, t31 + 0.6, t31 + 1.0)), tilt=0.34)
    for x, y, rr, lab, w_, up in TOP:
        q = P(t, wt(30, w_) - 0.3, wt(30, w_) + 0.4, eback)
        if q <= 0: continue
        drop = (1 - clamp(q)) * 160
        lump(ctx, x, y - drop, rr * clamp(q, 0, 1.1), 1.0)
        la_ = P(t, wt(30, w_), wt(30, w_) + 0.3) * (1 - P(t, t32 - 0.3, t32))
        if la_ > 0: chip(ctx, lab, x, y - drop + rr * 0.9 + 40 + up * 0, la_, size=24, fill=0.35)
    # forms float up from the pieces
    fa = P(t, t32 - 0.2, t32 + 0.4)
    if fa > 0:
        for j, (x, y, rr, _, _, _) in enumerate(TOP):
            u = P(t, t32 + 0.1 * j, t32 + 0.1 * j + 0.9, eo3)
            return_form(ctx, x + (j - 1) * 40, y - 140 - 120 * u, 140, fa * clamp(u * 2), zero=P(t, wt(32, "no") + 0.1 * j - 0.1, wt(32, "no") + 0.1 * j + 0.2))
    ctx.restore()
    if t > t29 - 0.3:
        a = P(t, t29 - 0.2, t29 + 0.3) * (1 - P(t, t30 + 0.4, t30 + 0.9))
        font(ctx, 26, "Bold"); text(ctx, "QUESTION 2", W / 2, 190, A_(AMBER2, a), align="center", spacing=8)
        headline(ctx, "Who stays on top", 280, t, t29 - 0.1, 72, WHITE, hi={2, 3}, a=a)
    if t > t31 - 0.3:
        a = P(t, t31 - 0.2, t31 + 0.3) * (1 - P(t, t32 - 0.3, t32))
        headline(ctx, "But the sieve has a surprise", 230, t, t31 - 0.1, 60, AMBER2, hi={4}, a=a)
    if t > t32 - 0.3:
        a = P(t, t32 - 0.2, t32 + 0.3) * (1 - P(t, t33 - 0.4, t33))
        bubble(ctx, 360, 850, 1200, 96, a)
        kwords(ctx, "Many file a return even when they owe no tax.", W / 2, 913, t, t32 - 0.1, 42, WHITE, weight="Black", hi={7, 8, 9}, hicol=CORAL, alpha=a)
for _x, _y, _r, _l, _w, _u in TOP: ev(wt(30, _w) - 0.3, "stone", 0.45)
ev(L(31) - 0.1, "sieve", 0.4); ev(L(31), "ping", 0.3); ev(L(32) - 0.1, "paper", 0.45); ev(wt(32, "no"), "stamp", 0.4)

# =========================================================== G  a return is proof of income (33-37)
def scene_proof(ctx, t):
    t33, t34, t35, t36, t37, t38 = (L(i) for i in range(33, 39))
    ctx.save(); cam(ctx, t, [(t33 - 0.3, 1.1, 960, 540), (t34, 1.0, 960, 560), (t35, 1.04, 960, 520), (t36, 1.0, 960, 540), (t37, 1.03, 960, 560), (t38, 1.0, 960, 540)], wob=0.4)
    wa = P(t, t33 - 0.2, t33 + 0.2) * (1 - P(t, t34 - 0.3, t34))
    if wa > 0: slam(ctx, "Why?", W / 2, 580, t, t33 - 0.1, 180, AMBER2)
    pa = P(t, t34 - 0.3, t34 + 0.2) * (1 - P(t, t36 - 0.3, t36))
    if pa > 0:
        return_form(ctx, 960, 520, 300, pa)
        if t > wt(34, "proof") - 0.2: stamp(ctx, "PROOF OF INCOME", 960, 760, t, wt(34, "proof") - 0.2, 40, AMBER, rot=-0.04)
        hq = P(t, wt(34, "home") - 0.3, wt(34, "home") + 0.3, eback)
        if hq > 0:
            arrow(ctx, 800, 520, 560, 520, P(t, wt(34, "home") - 0.3, wt(34, "home") + 0.2) * pa, AMBER2, lw=5)
            house_icon(ctx, 420, 540, 170 * clamp(hq, 0, 1.1), pa)
            font(ctx, 26, "Black"); text(ctx, "HOME LOAN", 420, 680, A_(WHITE, pa), align="center", spacing=2)
            font(ctx, 20, "Bold"); text(ctx, "THE BANK ASKS FOR IT", 420, 715, A_(MUTED, pa), align="center", spacing=2)
        vq = P(t, wt(34, "visa") - 0.3, wt(34, "visa") + 0.3, eback)
        if vq > 0:
            arrow(ctx, 1120, 520, 1360, 520, P(t, wt(34, "visa") - 0.3, wt(34, "visa") + 0.2) * pa, AMBER2, lw=5)
            passport_icon(ctx, 1500, 520, 190 * clamp(vq, 0, 1.1), pa)
            font(ctx, 26, "Black"); text(ctx, "VISA", 1500, 680, A_(WHITE, pa), align="center", spacing=2)
            font(ctx, 20, "Bold"); text(ctx, "THE EMBASSY ASKS FOR IT", 1500, 715, A_(MUTED, pa), align="center", spacing=2)
        ra = P(t, t35 - 0.2, t35 + 0.3)
        if ra > 0:
            for k in range(6):
                u = ((t - t35) * 0.6 + k / 6) % 1
                x = mix(1500, 960, u); y = 250 - math.sin(u * math.pi) * 60
                coin(ctx, x, y, 18, ra * (1 - abs(u - 0.5) * 1.4))
            chip(ctx, "SALARY, BANK INTEREST", 1500, 250, ra, size=22, col=SLATE, tcol=WHITE)
            chip(ctx, "TAX ALREADY CUT, CLAIMED BACK", 760, 250, ra, size=24, fill=0.25)
    ca = P(t, t36 - 0.2, t36 + 0.3) * (1 - P(t, t37 - 0.3, t37))
    if ca > 0:
        q1 = P(t, wt(36, "filing") - 0.3, wt(36, "filing") + 0.3, eback); q2 = P(t, wt(36, "paying") - 0.3, wt(36, "paying") + 0.3, eback)
        panel(ctx, 260, 440, 560, 200, ca * clamp(q1), r=24, accent=AMBER)
        font(ctx, 44, "Black"); text(ctx, "FILING A RETURN", 540, 555, A_(WHITE, ca * clamp(q1)), align="center")
        panel(ctx, 1100, 440, 560, 200, ca * clamp(q2), r=24, accent=AMBER)
        text(ctx, "PAYING INCOME TAX", 1380, 555, A_(WHITE, ca * clamp(q2)), align="center")
        na = P(t, wt(36, "same") - 0.3, wt(36, "same") + 0.2)
        if na > 0:
            font(ctx, 40, "Black"); text(ctx, "IS NOT", 960, 555, A_(CORAL, ca * na), align="center")
            font(ctx, 26, "Bold"); text(ctx, "THE SAME THING", 960, 700, A_(MUTED, ca * na), align="center", spacing=4)
    fa = P(t, t37 - 0.2, t37 + 0.3) * (1 - P(t, t38 - 0.3, t38))
    if fa > 0:
        for j in range(3):
            q = P(t, t37 + 0.12 * j - 0.2, t37 + 0.12 * j + 0.3, eback)
            return_form(ctx, 640 + j * 320, 520, 260 * clamp(q, 0, 1.1), fa, zero=P(t, wt(37, "zero") - 0.2 + 0.15 * j, wt(37, "zero") + 0.15 * j) if j < 2 else 0.0)
        oa = P(t, wt(37, "two") - 0.3, wt(37, "two") + 0.6)
        odometer(ctx, "2 OF EVERY 3 RETURNS", W / 2, 820, 52, AMBER2, oa * fa)
        font(ctx, 20, "Bold"); text(ctx, "RETURNS FILED IN 2024, AS REPORTED", W / 2, 865, A_(MUTED, fa * oa), align="center", spacing=3)
    ctx.restore()
ev(L(33) - 0.1, "impact", 0.4); ev(L(34) - 0.2, "paper", 0.4); ev(wt(34, "proof") - 0.2, "stamp", 0.5)
ev(wt(34, "home") - 0.3, "pop", 0.35); ev(wt(34, "visa") - 0.3, "pop", 0.35); ev(L(35) - 0.1, "coins", 0.45)
ev(wt(36, "filing") - 0.3, "pop", 0.4); ev(wt(36, "paying") - 0.3, "pop", 0.4); ev(wt(36, "same") - 0.3, "error", 0.3)
ev(L(37) - 0.2, "paper", 0.4); ev(wt(37, "zero") - 0.2, "stamp", 0.45); ev(wt(37, "zero") - 0.05, "stamp", 0.35)

# =========================================================== H  how much they pay (38-45)
def blocks(ctx, x, y, n, a, col, hi_top=0.0, lab=None):
    """a stack of heavy blocks sitting on a pan rim at y"""
    if a <= 0: return
    for k in range(n):
        q = clamp(a * 1.0)
        bw, bh = 220 - (k % 2) * 30, 46
        yy = y - bh * (k + 1) - 2
        c = col
        if hi_top > 0 and k == n - 1:
            glow(ctx, x, yy + bh / 2, 120, AMBER, 0.5 * hi_top); c = mixc(col, AMBER, hi_top)
        ctx.set_source_rgba(*c[:3], q); rrect(ctx, x - bw / 2, yy, bw, bh - 4, 8); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.12 * q); rrect(ctx, x - bw / 2 + 6, yy + 4, bw - 12, 8, 4); ctx.fill()

def scene_heavy(ctx, t):
    t38, t39, t40, t41, t42, t43, t44, t45, t46 = (L(i) for i in range(38, 47))
    ctx.save(); cam(ctx, t, [(t38 - 0.3, 1.06, 960, 540), (t40, 1.0, 960, 540), (t41, 1.0, 960, 500), (t42, 1.0, 960, 560),
                             (t44, 1.03, 960, 560), (t45, 1.06, 1080, 560), (t46, 1.0, 960, 540)], wob=0.4)
    sca = P(t, t40 - 0.4, t40 + 0.3)
    la = P(t, wt(42, "Companies") - 0.4, wt(42, "Companies") + 0.2)
    ra = P(t, wt(43, "Individuals") - 0.4, wt(43, "Individuals") + 0.2)
    tilt = mix(0.0, -0.17, P(t, wt(42, "Companies") - 0.2, wt(42, "Companies") + 0.5, eback)) + mix(0, 0.185, P(t, wt(43, "Individuals") - 0.2, wt(43, "Individuals") + 0.8, eback))
    tilt += 0.004 * math.sin(t * 2.3)
    hi = P(t, t45 - 0.2, t45 + 0.5)
    if sca > 0:
        ctx.save(); ctx.translate(960, 560); SCx(ctx, mix(0.9, 1.0, eo3(sca))); ctx.translate(-960, -560)
        balance_scale(ctx, 960, 400, tilt, sca, t, floor=930, Lb=430, hang=200, pan_w=300,
                      left=lambda c, x, y: blocks(c, x, y, 4, la, SLATE), right=lambda c, x, y: blocks(c, x, y, 4, ra, BRAN, hi_top=hi))
        (lx, ly), (rx, ry) = scale_geom(960, 400, tilt, 430, 200)
        if la > 0:
            font(ctx, 24, "Black"); text(ctx, "COMPANIES", lx, ly + 80, A_(WHITE, la), align="center", spacing=2)
            font(ctx, 34, "Black"); rtext(ctx, "₹11 LAKH CRORE", lx, ly + 125, A_(AMBER2, la), align="center")
        if ra > 0:
            font(ctx, 24, "Black"); text(ctx, "INDIVIDUALS AND OTHERS", rx, ry + 80, A_(WHITE, ra), align="center", spacing=2)
            font(ctx, 34, "Black"); rtext(ctx, "₹11.80 LAKH CRORE", rx, ry + 125, A_(AMBER2, ra), align="center")
        ctx.restore()
    if hi > 0:
        (rx, ry) = scale_geom(960, 400, tilt, 430, 200)[1]
        callout(ctx, t, t45 - 0.2, rx + 60, ry - 190, 1480, 360, "a small group with high incomes", AMBER, 26)
    # the few heavy pieces drop in at line 40
    da = P(t, t39 - 0.2, t39 + 0.3) * (1 - P(t, t40 + 0.2, t40 + 0.7))
    if da > 0:
        for j in range(3):
            u = P(t, t39 + 0.2 * j, t39 + 0.2 * j + 0.6, eback)
            lump(ctx, 800 + j * 160, mix(120, 330, clamp(u)), 46, da)
    ctx.restore()
    if t > t38 - 0.3:
        a = P(t, t38 - 0.2, t38 + 0.3) * (1 - P(t, t39 + 0.6, t39 + 1.1))
        font(ctx, 26, "Bold"); text(ctx, "QUESTION 3", W / 2, 470, A_(AMBER2, a), align="center", spacing=8)
        headline(ctx, "How much do they pay?", 580, t, t38 - 0.1, 76, WHITE, hi={2, 3}, a=a)
    if t > t40 - 0.3 and t < t41 + 0.3:
        a = P(t, t40 - 0.2, t40 + 0.3) * (1 - P(t, t41 - 0.2, t41 + 0.3))
        headline(ctx, "Few pieces. Heavy pieces.", 210, t, t40 - 0.1, 60, WHITE, hi={2, 3}, a=a)
    ta = P(t, wt(41, "twenty") - 0.4, wt(41, "twenty") + 0.2) * (1 - P(t, t44 - 0.4, t44))
    if ta > 0:
        odometer(ctx, "₹23.40 LAKH CRORE", W / 2, 215, 72, AMBER2, P(t, wt(41, "twenty") - 0.3, wt(41, "twenty") + 1.3) * ta)
        font(ctx, 20, "Bold"); text(ctx, "DIRECT TAXES 2025-26, AFTER REFUNDS (PROVISIONAL)", W / 2, 258, A_(MUTED, ta), align="center", spacing=2)
    if t > t44 - 0.3:
        a = P(t, t44 - 0.2, t44 + 0.3) * (1 - P(t, t45 - 0.3, t45 + 0.2))
        bubble(ctx, 310, 170, 1300, 90, a)
        kwords(ctx, "A few crore people pay about as much as all companies.", W / 2, 228, t, t44 - 0.1, 36, WHITE, weight="Black", hi={1, 2}, alpha=a)
    src_cbdt(ctx, P(t, t41, t41 + 0.4) * (1 - P(t, t46 - 0.4, t46)))
ev(L(38) - 0.2, "whoosh", 0.35); for_ = None
for _j in range(3): ev(L(39) + 0.2 * _j + 0.4, "stone", 0.4)
ev(L(40) - 0.3, "build", 0.4); ev(wt(41, "twenty") - 0.3, "tick", 0.2)
ev(wt(42, "Companies") - 0.2, "weigh", 0.6); ev(wt(43, "Individuals") - 0.2, "weigh", 0.6); ev(wt(43, "Individuals") + 0.6, "creak", 0.35)
ev(L(44) - 0.1, "ding", 0.3); ev(L(45) - 0.2, "draw", 0.4)

# =========================================================== I  tax inside the price (46-50)
PRODS = [("soap", 560, "soap"), ("phone", 960, "phone"), ("bus", 1360, "bus")]
def scene_inside(ctx, t):
    t46, t47, t48, t49, t50, t51 = (L(i) for i in range(46, 52))
    ctx.save(); cam(ctx, t, [(t46 - 0.3, 1.04, 960, 540), (t48, 1.0, 960, 560), (t49, 0.98, 960, 540), (t50, 1.04, 960, 500), (t51, 1.0, 960, 540)], wob=0.4)
    if t < t48 + 0.2:
        a = P(t, t46 - 0.2, t46 + 0.3) * (1 - P(t, t48 - 0.2, t48 + 0.2))
        font(ctx, 26, "Bold"); text(ctx, "AN IMPORTANT CORRECTION", W / 2, 340, A_(AMBER2, a), align="center", spacing=8)
        if t > t47 - 0.3:
            kwords(ctx, "Not paying income tax", W / 2, 500, t, t47 - 0.1, 70, WHITE, weight="Black", hi={2, 3}, alpha=a)
            kwords(ctx, "does not mean not paying tax.", W / 2, 600, t, wt(47, "does") - 0.1, 70, WHITE, weight="Black", hi={4, 5}, hicol=AMBER2, alpha=a)
    pa = P(t, t48 - 0.3, t48 + 0.2) * (1 - P(t, t49 + 0.2, t49 + 0.7))
    if pa > 0:
        for kind, x, w_ in PRODS:
            q = P(t, wt(48, w_) - 0.3, wt(48, w_) + 0.3, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 720); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -720)
            product(ctx, kind, x, 720, 200, pa, inside=P(t, wt(48, w_) + 0.1, wt(48, w_) + 0.5))
            ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "A TAX IS ALREADY INSIDE THE PRICE", W / 2, 880, A_(MUTED, pa * P(t, wt(48, "inside") - 0.3, wt(48, "inside") + 0.3)), align="center", spacing=3)
    # a small sieve on top, flour falls through into a wide tray that catches it all
    sa = P(t, t49 - 0.2, t49 + 0.4)
    if sa > 0:
        sieve(ctx, 960, 290, 230, sa, t, shake=0.3, tilt=0.32)
        chip(ctx, "INCOME TAX", 960, 435, sa, size=26, fill=0.3)
        flour_fall(ctx, 960, 330, 380, 760, t, sa, 1.0, 90)
        tw = 1300
        g = cairo.LinearGradient(0, 760, 0, 830)
        g.add_color_stop_rgba(0, *STEEL[:3], sa); g.add_color_stop_rgba(1, *STEEL_D[:3], sa)
        ctx.move_to(960 - tw / 2, 760); ctx.line_to(960 + tw / 2, 760); ctx.line_to(960 + tw / 2 - 40, 830); ctx.line_to(960 - tw / 2 + 40, 830); ctx.close_path(); ctx.set_source(g); ctx.fill()
        ctx.set_source_rgba(*FLOUR[:3], sa); ctx.move_to(960 - 300, 762); ctx.curve_to(960 - 120, 720, 960 + 120, 720, 960 + 300, 762); ctx.close_path(); ctx.fill()
        font(ctx, 30, "Black"); text(ctx, "TAXES ON SPENDING", 960, 885, A_(AMBER2, sa), align="center", spacing=3)
        font(ctx, 22, "Bold"); text(ctx, "REACH ALMOST EVERYONE", 960, 922, A_(WHITE, sa), align="center", spacing=3)
    ca = P(t, t50 - 0.2, t50 + 0.3)
    if ca > 0:
        callout(ctx, t, t50 - 0.2, 1160, 290, 1380, 200, "catches income tax only", AMBER, 28)
    ctx.restore()
ev(L(46) - 0.2, "whoosh", 0.3); ev(L(47) - 0.1, "pop", 0.35)
for _k, _x, _w in PRODS: ev(wt(48, _w) - 0.3, "pop", 0.4); ev(wt(48, _w) + 0.15, "ding", 0.2)
ev(L(49) - 0.1, "flour", 0.45); ev(L(49) + 0.3, "sieve", 0.4); ev(L(50) - 0.2, "draw", 0.35)

# =========================================================== J  why keep big holes (51-55)
def scene_why(ctx, t):
    t51, t52, t53, t54, t55, t56 = (L(i) for i in range(51, 57))
    ctx.save(); cam(ctx, t, [(t51 - 0.3, 1.05, 960, 540), (t52, 1.0, 960, 560), (t53, 1.0, 960, 560), (t54, 1.05, 960, 540), (t55, 1.0, 960, 540), (t56, 1.03, 960, 540)], wob=0.4)
    ca = 1 - P(t, t54 - 0.4, t54)
    if t < t54:
        headline(ctx, "Why keep such big holes?", 230, t, t51 - 0.1, 66, WHITE, hi={3, 4}, a=ca)
    q1 = P(t, t52 - 0.3, t52 + 0.3, eback)
    if q1 > 0 and ca > 0:
        x = 560; y = 590
        panel(ctx, x - 330, y - 230, 660, 460, ca, r=26, accent=AMBER)
        font(ctx, 40, "Black"); text(ctx, "FAIRNESS", x, y - 150, A_(AMBER2, ca), align="center", spacing=4)
        for j, (lab, w_) in enumerate((("FOOD", "food"), ("RENT", "rent"), ("SCHOOL FEES", "school"))):
            qq = P(t, wt(52, w_) - 0.3, wt(52, w_) + 0.3, eback)
            if qq <= 0: continue
            cx = x - 210 + j * 210
            if j == 0: plate_icon(ctx, cx, y, 60 * clamp(qq, 0, 1.1), ca)
            elif j == 1: house_icon(ctx, cx, y + 20, 110 * clamp(qq, 0, 1.1), ca)
            else: book_icon(ctx, cx, y, 90 * clamp(qq, 0, 1.1), ca)
            font(ctx, 22, "Black"); text(ctx, lab, cx, y + 110, A_(WHITE, ca * clamp(qq)), align="center", spacing=2)
        font(ctx, 22, "Bold"); text(ctx, "SMALL INCOMES NEED EVERY RUPEE", x, y + 180, A_(MUTED, ca * P(t, wt(52, "every") - 0.3, wt(52, "every") + 0.3)), align="center", spacing=2)
    q2 = P(t, t53 - 0.3, t53 + 0.3, eback)
    if q2 > 0 and ca > 0:
        x = 1360; y = 590
        panel(ctx, x - 330, y - 230, 660, 460, ca * clamp(q2), r=26, accent=AMBER)
        font(ctx, 40, "Black"); text(ctx, "COST", x, y - 150, A_(AMBER2, ca * clamp(q2)), align="center", spacing=4)
        for k in range(40):
            i, j = k % 10, k // 10
            coin(ctx, x - 230 + i * 50, y - 50 + j * 40, 12, ca * clamp(q2) * P(t, t53 + k * 0.02, t53 + k * 0.02 + 0.3))
        meter(ctx, x - 230, y + 130, 460, 0.92 * P(t, wt(53, "cost") - 0.3, wt(53, "cost") + 0.9), ca * clamp(q2), CORAL)
        font(ctx, 22, "Bold"); text(ctx, "COLLECTING FROM CRORES OF SMALL EARNERS", x, y + 195, A_(MUTED, ca * clamp(q2)), align="center", spacing=1)
    # incomes rise: the same sieve, the flour changes
    ga = P(t, t54 - 0.3, t54 + 0.3)
    if ga > 0:
        sieve(ctx, 960, 520, 360, ga, t, shake=0.15, tilt=0.34)
        grow = P(t, t54, t55 + 1.2, eio)
        for k in range(26):
            x = 960 + (_rand(k, 21) - 0.5) * 600; y = 520 + (_rand(k, 23) - 0.5) * 220
            base_r = 6 + 10 * _rand(k, 25)
            rr = base_r * (1 + 1.6 * grow * _rand(k, 27))
            stays = rr > 20
            if stays: lump(ctx, x, y - 4, rr, ga)
            else:
                u = ((t * 0.7 + _rand(k, 29)) % 1)
                ctx.set_source_rgba(*FLOUR[:3], ga * (1 - u)); ctx.arc(x, y + 30 + u * 300, rr * 0.4, 0, 6.283); ctx.fill()
        font(ctx, 26, "Bold"); text(ctx, "AS INCOMES RISE, MORE STAY ON TOP", W / 2, 250, A_(MUTED, ga), align="center", spacing=3)
        if t > t55 - 0.3:
            a = P(t, t55 - 0.2, t55 + 0.3)
            bubble(ctx, 360, 820, 1200, 110, a)
            kwords(ctx, "The sieve stays the same. The flour changes.", W / 2, 893, t, t55 - 0.1, 46, WHITE, weight="Black", hi={1, 6}, alpha=a)
        font(ctx, 20, "Bold"); text(ctx, "SHAPE ONLY, NOT TO SCALE", W / 2, 290, A_(MUTED, 0.8 * ga), align="center", spacing=3)
    ctx.restore()
ev(L(51) - 0.1, "pop", 0.35); ev(L(52) - 0.3, "pop", 0.45)
for _w in ("food", "rent", "school"): ev(wt(52, _w) - 0.3, "pop", 0.3)
ev(L(53) - 0.3, "coins", 0.45); ev(wt(53, "cost") - 0.3, "fill", 0.4); ev(L(54) - 0.2, "sieve", 0.5); ev(L(55) - 0.1, "chime", 0.35)

# =========================================================== K  recap (56-61)
RECAP = [("A SIEVE", "income tax has large holes", 57), ("3 HOLES", "the limit, farm income, small cash incomes", 58),
         ("FILING IS NOT PAYING", "a return is also proof of income", 59), ("FEW PAY A LOT", "about as much as all companies", 60),
         ("TAX INSIDE PRICES", "almost everyone pays it", 61)]
def scene_recap(ctx, t):
    t56 = L(56)
    ctx.save(); cam(ctx, t, [(t56 - 0.3, 1.04, 960, 540), (L(61), 1.0, 960, 540), (L(62), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t56 - 0.2, t56 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 232 + i * 364; y = 570
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 165, y - 190, 330, 380, 1.0, r=24, accent=AMBER)
        font(ctx, 34 if len(big) < 10 else 26, "Black")
        bl = big.split(" ") if len(big) > 12 else [big]
        if len(bl) > 2: bl = [" ".join(bl[:2]), " ".join(bl[2:])]
        for j, ln in enumerate(bl): text(ctx, ln, x, y - 20 + j * 36 - (len(bl) - 1) * 18, A_(AMBER2, 1), align="center")
        font(ctx, 21, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 270: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 70 + j * 30, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (57, 58, 59, 60, 61): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== L  take-away (62-64)
DOTS = [((k + 0.5) / 170) ** 2.1 for k in range(170)]
def scene_take(ctx, t):
    t62, t63, t64 = L(62), L(63), L(64)
    ctx.save(); cam(ctx, t, [(t62 - 0.5, 1.0, 960, 540), (t63, 1.03, 960, 540), (LE(64) + 1, 1.07, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t62 - 0.3, t62 + 0.3)), align="center", spacing=6)
    a = P(t, t63 - 0.2, t63 + 0.4)
    if a > 0:
        x0, x1, base = 260, 1660, 640
        ctx.set_source_rgba(*MUTED[:3], a); ctx.set_line_width(3); ctx.move_to(x0, base + 30); ctx.line_to(x1, base + 30); ctx.stroke()
        font(ctx, 20, "Bold"); text(ctx, "LOWER INCOMES", x0, base + 68, A_(MUTED, a), spacing=2); text(ctx, "HIGHER INCOMES", x1, base + 68, A_(MUTED, a), align="right", spacing=2)
        lim = x0 + 0.78 * (x1 - x0)
        cnt = {}
        p = P(t, t63, t63 + 1.6)
        for k, v in enumerate(DOTS):
            if k / len(DOTS) > p: break
            x = x0 + 20 + v * (x1 - x0 - 40)
            b = int((x - x0) / 18); x = x0 + b * 18 + 9; cnt[b] = cnt.get(b, 0) + 1
            y = base + 14 - (cnt[b] - 1) * 14
            col = AMBER if x > lim else SLATE
            ctx.set_source_rgba(*col[:3], a); ctx.arc(x, y, 7, 0, 6.283); ctx.fill()
        la = P(t, wt(63, "size") - 0.3, wt(63, "size") + 0.3)
        ctx.set_source_rgba(*AMBER2[:3], a * la); ctx.set_line_width(4); ctx.set_dash([12, 8]); ctx.move_to(lim, base + 40); ctx.line_to(lim, 330); ctx.stroke(); ctx.set_dash([])
        if la > 0:
            font(ctx, 24, "Black"); text(ctx, "THE TAX-FREE LIMIT", lim, 300, A_(AMBER2, a * la), align="center", spacing=2)
        font(ctx, 18, "Bold"); text(ctx, "SHAPE ONLY, NOT TO SCALE", x1, 330, A_(MUTED, 0.8 * a), align="right", spacing=3)
        ba = P(t, t64 - 0.2, t64 + 0.4)
        if ba > 0:
            tick_mark(ctx, 520, 820, 40, P(t, wt(64, "picture") - 0.2, wt(64, "picture") + 0.4))
            font(ctx, 30, "Black"); text(ctx, "IT SHOWS HOW MANY EARN ABOVE THE LIMIT", 570, 832, A_(WHITE, ba))
            nb = P(t, wt(64, "not") - 0.2, wt(64, "not") + 0.3)
            cross_mark(ctx, 520, 910, 40, nb)
            text(ctx, "NOT WHO PAYS TAX AT ALL", 570, 922, A_(MUTED, nb))
    ctx.restore()
ev(L(62) - 0.3, "riser", 0.4); ev(L(63), "beads", 0.4); ev(wt(63, "size") - 0.3, "draw", 0.4)
ev(wt(64, "picture") - 0.2, "ding", 0.35); ev(wt(64, "not") - 0.2, "error", 0.25); ev(LE(64), "chime", 0.35)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(64) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Union Budget 2025-26, CBDT, MoSPI, Income Tax Department. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(64) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(64) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(5) - 0.3, scene_sieve, "sift", 1.0), (L(11) - 0.3, scene_q, "cut", 0.18),
    (L(13) - 0.3, scene_limit, "iris", 0.6), (L(21) - 0.3, scene_holes, "whip", 0.34),
    (L(29) - 0.3, scene_top, "zoom", 0.45), (L(33) - 0.3, scene_proof, "focus", 0.6),
    (L(38) - 0.3, scene_heavy, "sift", 1.0), (L(46) - 0.3, scene_inside, "wipe", 0.55),
    (L(51) - 0.3, scene_why, "whip", 0.34), (L(56) - 0.4, scene_recap, "focus", 0.7),
    (L(62) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(5), "A flour sieve"), (L(11), "Three questions"), (L(13), "The tax-free limit"),
            (L(21), "Farm income and cash work"), (L(29), "Who stays on top"), (L(33), "Why people file with zero tax"),
            (L(38), "How much they pay"), (L(46), "Tax inside the price"), (L(51), "Why the holes are big"),
            (L(56), "Recap"), (L(62), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(64) + 0.5, DUR + 1)]
QSPAN = [(L(13), L(29)), (L(29), L(38)), (L(38), L(46))]
QLAB = ("THE HOLES", "ON TOP", "HOW MUCH")
TRACK_END = L(46)
TRACK_HIDE = [(L(13) - 0.3, L(14) + 1.1), (L(29) - 0.3, L(30) + 0.9), (L(38) - 0.3, L(40)), (L(41) - 0.4, L(46) + 0.3)]
LEAKS = [L(5) - 0.3, L(29) - 0.3, L(46) - 0.3, L(56) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(5) - 0.4, L(5))) + 0.5 * P(t, L(56), L(56) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [wt(0, "one"), wt(1, "eight"), wt(37, "two"), wt(41, "twenty")]
AUD = dict(drops=[L(3) - 0.4, wt(15, "twelve") - 0.5, wt(19, "six") - 0.4, wt(36, "same") - 0.4, wt(44, "few") - 0.4],
           progB=[(L(29), L(46))], progC=L(56), intro=L(5),
           beat=[(L(13) + 0.4, L(17) - 0.4), (L(21) + 0.4, L(27) - 0.4), (L(38) + 0.4, L(44) - 0.4), (L(48), L(51) - 0.4)],
           bass0=L(5) + 0.4, take=L(62),
           arp=[(L(5) + 0.4, L(9) - 0.6), (L(29) + 0.3, L(32) - 0.4), (L(51), L(54) - 0.6), (LE(64) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(57) + 0.2], outro=LE(64) + 0.9)
