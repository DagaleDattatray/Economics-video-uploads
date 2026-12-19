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
from obj18 import SCy, walker
from obj19 import shop
from obj21 import *

def src_plfs(ctx, a): src_tag(ctx, "Source: PLFS Monthly Bulletin, Oct 2026, Ministry of Statistics (released 16 Nov 2026)", a)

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

# photo contents for the polaroids
def pic_rider(ctx, w): scooter(ctx, 0, w * 0.34, w * 0.62, 1.0, rcol=hexc("2B3A55"))
def pic_student(ctx, w):
    figure(ctx, -w * 0.16, w * 0.4, w * 0.3, hexc("2B3A55"), 1.0, female=True); laptop(ctx, w * 0.2, w * 0.36, w * 0.3, 1.0)
def pic_gran(ctx, w): figure(ctx, 0, w * 0.42, w * 0.34, hexc("2B3A55"), 1.0, female=True, prop="cane")
def pic_family(ctx, w):
    for k, (dx, f) in enumerate(((-0.27, False), (-0.09, True), (0.09, False), (0.27, True))):
        figure(ctx, dx * w, w * 0.4, w * 0.2, hexc("2B3A55"), 1.0, female=f)
def pic_worker(ctx, w): figure(ctx, 0, w * 0.42, w * 0.34, hexc("2B3A55"), 1.0, prop="case")
def pic_auto(ctx, w): auto_rickshaw(ctx, 0, w * 0.34, w * 0.7, 1.0)
def pic_sew(ctx, w): sewing_machine(ctx, 0, w * 0.3, w * 0.55, 1.0)

ALBX = (520, 960, 1400)

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.06, 960, 540), (t1 - 0.2, 1.0, 960, 540), (t2, 1.0, 960, 540), (t2 + 1.2, 1.05, 960, 560), (t3, 1.0, 960, 540)], wob=0.4)
    a = 1 - P(t, t2 - 0.3, t2 + 0.1)
    sp = P(t, t1 - 0.3, t1 + 0.4, eio)
    if a > 0:
        ctx.push_group()
        cell = mix(42, 30, sp); xa = mix(300, 110, sp); xn = mix(1300, 690, sp); yw = mix(300, 340, sp)
        waffle(ctx, xa, yw, cell, 5, P(t, 0.1, W_(0, "rate") + 0.4), hexc("3A4A6A"), CORAL, 1.0)
        odometer(ctx, "4.9", xn, 590, mix(190, 150, sp), AMBER2, P(t, W_(0, "four") - 0.4, W_(0, "nine") + 0.5))
        font(ctx, 26, "Black"); text(ctx, "OUT OF EVERY 100", xn, 650, A_(WHITE, P(t, W_(0, "hundred") - 0.3, W_(0, "hundred"))), align="center", spacing=3)
        font(ctx, 22, "Bold"); text(ctx, "UNEMPLOYMENT RATE, OCT 2026", xn, 692, A_(MUTED, P(t, 0.4, 1.0)), align="center", spacing=2)
        if sp > 0:
            waffle(ctx, 1010, 340, 30, 25, P(t, t1, W_(1, "twenty") + 0.6), hexc("3A4A6A"), CORAL, sp)
            odometer(ctx, "25", 1610, 590, 150, CORAL, P(t, W_(1, "twenty") - 0.4, W_(1, "five") + 0.5))
            font(ctx, 26, "Black"); text(ctx, "OUT OF EVERY 100", 1610, 650, A_(WHITE, sp * P(t, W_(1, "hundred") - 0.3, W_(1, "hundred"))), align="center", spacing=3)
            ctx.set_source_rgba(1, 1, 1, 0.14 * sp); ctx.rectangle(958, 300, 4, 520); ctx.fill()
            font(ctx, 28, "Black"); text(ctx, "ALL ADULTS", 480, 860, A_(WHITE, sp), align="center", spacing=3)
            text(ctx, "YOUNG WOMEN IN CITIES", 1440, 860, A_(CORAL, sp * P(t, W_(1, "women") - 0.3, W_(1, "women"))), align="center", spacing=3)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    # one hour
    ha = P(t, t2 - 0.1, t2 + 0.4) * (1 - P(t, t3 - 0.4, t3))
    if ha > 0:
        hourglass(ctx, 700, 560, 360, ha, p=P(t, t2, t3 + 1.5), rot=0.0)
        slam(ctx, "ONE HOUR", 1220, 600, t, W_(2, "one", 1) - 0.2, 130, AMBER2)
        font(ctx, 28, "Black"); text(ctx, "DECIDES WHO COUNTS AS WORKING", 1220, 680, A_(WHITE, ha * P(t, W_(2, "rule") - 0.3, W_(2, "rule"))), align="center", spacing=3)
    ctx.restore()
    if t > t3 - 0.3:
        b = P(t, t3 - 0.3, t3)
        dim(ctx, b); bubble(ctx, 110, 470, 1700, 150, b)
        headline(ctx, "How does India count the jobless, and what does one number hide?", 555, t, t3 - 0.1, 46, WHITE, hi={5, 11}, a=b)
    src_plfs(ctx, P(t, 0.4, 1.0) * (1 - P(t, t2 - 0.4, t2)))
ev(0.1, "riser", 0.3); ev(0.4, "fill", 0.3); ev(W_(0, "four") - 0.4, "tick", 0.4); ev(L(1) - 0.3, "slide", 0.4); ev(W_(1, "twenty") - 0.4, "tick", 0.4)
ev(L(2) - 0.1, "whoosh", 0.35); ev(L(2) + 0.2, "sand", 0.5); boom_at(W_(2, "one", 1) - 0.2, 0.5, 0.5); ev(L(3) - 0.2, "whoosh", 0.3)

# =========================================================== B  the photographer and three albums (4-10)
def scene_photo(ctx, t):
    ts_ = [L(i) for i in range(4, 12)]
    t4, t5, t6, t7, t8, t9, t10, t11 = ts_
    ctx.save(); cam(ctx, t, [(t4 - 0.4, 1.0, 960, 540), (t4 + 2.0, 1.05, 900, 560), (t5, 1.0, 960, 540), (t9, 1.0, 960, 540), (t9 + 1.0, 1.04, 960, 560), (t10, 1.0, 960, 540)], wob=0.4)
    # part 1: a home, a family, the camera
    ha = P(t, t4 - 0.3, t4 + 0.4) * (1 - P(t, t5 + 0.2, t5 + 0.8))
    if ha > 0:
        house(ctx, 640, 860, 1.5, P(t, t4 - 0.2, t4 + 0.8), WHITE, ha, fillc=hexc("1C2A45"))
        for k, (dx, f) in enumerate(((-150, False), (-50, True), (50, False), (150, True))):
            q = P(t, t4 + 0.3 + 0.12 * k, t4 + 0.7 + 0.12 * k, eback)
            ctx.save(); ctx.translate(640 + dx, 900); SCs(ctx, clamp(q, 0, 1.2)); ctx.translate(-(640 + dx), -900)
            figure(ctx, 640 + dx, 900, 70, hexc("DCE4F0"), ha, female=f); ctx.restore()
        tripod(ctx, 1380, 600, 300, ha)
        fl = math.exp(-max(0, t - W_(4, "asks")) * 5) if t > W_(4, "asks") else 0
        camera(ctx, 1380, 540, 260, ha * P(t, t4, t4 + 0.4, eback), flash=fl, tilt=-0.05)
        # last seven days
        da = P(t, W_(4, "last") - 0.3, W_(4, "last") + 0.2) * ha
        if da > 0:
            for d in range(7):
                q = P(t, W_(4, "last") - 0.2 + d * 0.06, W_(4, "last") + 0.2 + d * 0.06, eback)
                x = 1080 + d * 92
                ctx.set_source_rgba(*hexc("1C2A45")[:3], da * clamp(q)); rrect(ctx, x, 240, 76, 80, 12); ctx.fill()
                ctx.set_source_rgba(*AMBER[:3], da * clamp(q)); ctx.set_line_width(3); rrect(ctx, x, 240, 76, 80, 12); ctx.stroke()
                font(ctx, 26, "Black"); text(ctx, str(d + 1), x + 38, 292, A_(WHITE, da * clamp(q)), align="center")
            font(ctx, 24, "Black"); text(ctx, "THE LAST 7 DAYS", 1390, 220, A_(AMBER2, da), align="center", spacing=4)
    # part 2: the photo and three albums
    aa = P(t, t5 - 0.3, t5 + 0.3)
    if aa > 0:
        # a photo of the family pops out at the top
        pa = P(t, t5 - 0.2, t5 + 0.5) * (1 - P(t, t6 - 0.2, t6 + 0.2))
        if pa > 0:
            polaroid(ctx, 960, 340, 260, -0.06, pa, dev=P(t, t5 + 0.2, t5 + 1.4), draw=pic_family, label="ONE PHOTO EACH")
        lab_a = 1 - P(t, t9 - 0.3, t9 + 0.2) * 0
        for k in range(3):
            q = P(t, L(6 + k) - 0.3, L(6 + k) + 0.3, eback) if t < t9 else 1.0
            if t < L(6 + k) - 0.3 and t > t5: q = 0.0
            pre = P(t, t5, t5 + 0.5) * 0.35 if t < L(6 + k) - 0.3 else 0
            dimk = P(t, W_(9, "first") - 0.3, W_(9, "first") + 0.2) if k == 2 else 0.0
            lit = P(t, L(6 + k) - 0.2, L(6 + k) + 0.2) * (1 - P(t, L(6 + k) + 1.5, L(6 + k) + 2.2)) if t < t9 else 0
            x = ALBX[k]; y = 690
            sc = clamp(max(q, pre), 0, 1.15)
            ctx.save(); ctx.translate(x, y + 180); SCs(ctx, sc); ctx.translate(-x, -(y + 180))
            album(ctx, x, y, 330, 360, aa, ALB[k], ALB_T[k] if q > 0.2 else "", ALB_S[k] if q > 0.6 else None, n=0, lit=lit, dim_=0.7 * dimk, num=k + 1)
            ctx.restore()
        # the rate compares only the first two
        ba = P(t, W_(9, "first") - 0.3, W_(9, "first") + 0.3) * (1 - P(t, t11 - 0.4, t11))
        if ba > 0:
            ctx.set_source_rgba(*AMBER2[:3], ba); ctx.set_line_width(6)
            ctx.move_to(340, 480); ctx.line_to(340, 450); ctx.line_to(1140, 450); ctx.line_to(1140, 480); ctx.stroke()
            chip(ctx, "COUNTED IN THE RATE", 740, 420, ba, size=28, fill=0.9, tcol=INK)
            font(ctx, 24, "Black"); text(ctx, "LEFT OUT OF THE RATE", 1400, 430, A_(MUTED, ba), align="center", spacing=2)
        # the fraction
        fa = P(t, t10 - 0.2, t10 + 0.4) * (1 - P(t, t11 - 0.4, t11))
        if fa > 0:
            bubble(ctx, 560, 190, 800, 210, fa)
            font(ctx, 26, "Black"); text(ctx, "RATE  =", 700, 305, A_(MUTED, fa), align="center", spacing=3)
            font(ctx, 36, "Black"); text(ctx, "LOOKING", 1060, 262, A_(ALB[1], fa), align="center", spacing=2)
            ctx.set_source_rgba(1, 1, 1, fa); ctx.rectangle(820, 290, 480 * P(t, t10, t10 + 0.5), 4); ctx.fill()
            x = 1060 - (rw(ctx, "WORKED") + rw(ctx, "  +  ") + rw(ctx, "LOOKING")) / 2
            x += text(ctx, "WORKED", x, 345, A_(ALB[0], fa)); x += text(ctx, "  +  ", x, 345, A_(WHITE, fa)); text(ctx, "LOOKING", x, 345, A_(ALB[1], fa))
    ctx.restore()
ev(L(4) - 0.2, "whoosh", 0.3); ev(L(4) + 0.4, "pop", 0.3); ev(W_(4, "asks") - 0.1, "shutter", 0.55); ev(W_(4, "last") - 0.2, "tick", 0.3)
ev(L(5) - 0.1, "wind", 0.45); ev(L(5) + 0.3, "swish", 0.3)
for _i in (6, 7, 8): ev(L(_i) - 0.2, "album", 0.55)
ev(W_(9, "first") - 0.3, "slide", 0.35); ev(L(10) - 0.1, "pop", 0.35)

# =========================================================== C  three neighbours (11-14)
NB = [(12, "RAVI", pic_rider, "first"), (13, "SUNITA", pic_student, "second"), (14, "HER GRANDMOTHER", pic_gran, "third")]
def scene_nb(ctx, t):
    t11, t12, t13, t14, t15 = (L(i) for i in range(11, 16))
    ctx.save(); cam(ctx, t, [(t11 - 0.4, 1.0, 960, 540), (t12, 1.03, 960, 520), (t13, 1.0, 960, 540), (t14, 1.03, 960, 520), (t15, 1.0, 960, 540)], wob=0.4)
    headline(ctx, "Take three neighbours", 300, t, t11 - 0.1, 62, WHITE, hi={1}, a=1 - P(t, t12 - 0.3, t12))
    # albums along the bottom
    counts = [0, 0, 0]
    for k, (li, name, fn, wa) in enumerate(NB):
        if t > W_(li, wa) + 0.4: counts[k] = 1
    for k in range(3):
        lit = P(t, W_(NB[k][0], NB[k][3]) + 0.2, W_(NB[k][0], NB[k][3]) + 0.4) * (1 - P(t, W_(NB[k][0], NB[k][3]) + 1.2, W_(NB[k][0], NB[k][3]) + 1.8))
        album(ctx, ALBX[k], 830, 230, 250, P(t, t11 - 0.3, t11 + 0.3), ALB[k], ALB_T[k], n=counts[k], lit=lit, num=k + 1)
    for k, (li, name, fn, wa) in enumerate(NB):
        t0 = L(li); t1 = L(li + 1) if li < 14 else t15
        a = P(t, t0 - 0.3, t0 + 0.3) * (1 - P(t, t1 - 0.4, t1))
        if a <= 0: continue
        sx = 960
        if k == 0:
            x = mix(-300, 760, P(t, t0 - 0.3, t0 + 1.4, eo3))
            scooter(ctx, x, 560, 300, a, t=t)
            for j in range(3): parcel(ctx, 1150 + j * 110, 500, 0.4, a * P(t, t0 + 0.4 + j * 0.15, t0 + 0.7 + j * 0.15), rot=0.1 * j)
        elif k == 1:
            figure(ctx, 760, 560, 100, hexc("DCE4F0"), a, female=True)
            laptop(ctx, 1000, 560, 190, a, glow_=0.5 + 0.5 * math.sin(t * 3))
            for j in range(4):
                q = P(t, W_(li, "applied") - 0.2 + j * 0.25, W_(li, "applied") + 0.1 + j * 0.25)
                if q > 0:
                    yy = 440 - 140 * q
                    ctx.set_source_rgba(1, 1, 1, a * (1 - q) * 0.9); rrect(ctx, 1100 + j * 40, yy, 60, 44, 6); ctx.fill()
            chip(ctx, "APPLIED FOR JOBS ALL WEEK", 960, 270, a * P(t, W_(li, "applied") - 0.2, W_(li, "applied") + 0.2), size=26, fill=0.2)
        else:
            figure(ctx, 860, 560, 100, hexc("DCE4F0"), a, female=True, prop="cane")
            house(ctx, 1150, 560, 0.9, 1.0, WHITE, a * 0.8, fillc=hexc("1C2A45"), lw=6)
            chip(ctx, "NOT LOOKING FOR PAID WORK", 960, 270, a * P(t, W_(li, "looking") - 0.2, W_(li, "looking") + 0.2), size=26, fill=0.2, col=MUTED, tcol=WHITE)
        font(ctx, 40, "Black"); text(ctx, name, 960, 650, A_(AMBER2, a * P(t, t0, t0 + 0.4)), align="center", spacing=4)
        # flash and the photo flying to its album
        tp = W_(li, "photo") - 0.2; ta = W_(li, wa) + 0.3
        fl = math.exp(-max(0, t - tp) * 6) if t > tp else 0
        if fl > 0.02: glow(ctx, 960, 420, 700, WHITE, 0.4 * fl * a)
        q = P(t, tp, ta, eio)
        if 0 < q < 1:
            x = mix(1500, ALBX[k], q); y = mix(380, 760, q) - 120 * math.sin(math.pi * q)
            polaroid(ctx, x, y, mix(170, 90, q), mix(0.1, -0.15, q), 1.0, dev=clamp(q * 2), draw=fn)
    ctx.restore()
    example_tag(ctx, P(t, t12 - 0.2, t12 + 0.3) * (1 - P(t, t15 - 0.4, t15)))
ev(L(11) - 0.2, "whoosh", 0.3); ev(L(12) - 0.2, "scooter", 0.5)
for _li, _n, _f, _wa in NB: ev(W_(_li, "photo") - 0.25, "shutter", 0.5); ev(W_(_li, _wa) + 0.25, "album", 0.45)
ev(W_(13, "applied") - 0.2, "swish", 0.3)

# =========================================================== D  three questions (15-16)
def scene_q(ctx, t):
    t15, t16, t17 = L(15), L(16), L(17)
    ctx.save(); cam(ctx, t, [(t15 - 0.3, 1.04, 960, 540), (t17, 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 240, t, t15 - 0.1, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHO TAKES THE PHOTO?", "takes"), ("THE ONE HOUR RULE", "hour"), ("WHAT DOES IT HIDE?", "hide"))):
        q = P(t, W_(16, w_) - 0.3, W_(16, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0: camera(ctx, x, y - 40, 200, 1.0, flash=0.3 + 0.3 * math.sin(t * 3) ** 2)
        elif k == 1: hourglass(ctx, x, y - 40, 230, 1.0, p=(t * 0.15) % 1)
        else:
            album(ctx, x, y - 20, 170, 200, 1.0, ALB[2], "", num=3)
            font(ctx, 70, "Black"); text(ctx, "?", x + 110, y - 80, A_(AMBER2, 1), align="center")
        font(ctx, 26, "Black"); text(ctx, lab, x, y + 190, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("takes", "hour", "hide"): ev(W_(16, _w) - 0.3, "pop", 0.5)

# =========================================================== E  who takes the photo (17-21)
def scene_who(ctx, t):
    t17, t18, t19, t20, t21, t22 = (L(i) for i in range(17, 23))
    ctx.save(); cam(ctx, t, [(t17 - 0.3, 1.0, 960, 540), (t18, 1.0, 960, 540), (t19, 1.04, 960, 560), (t20, 1.0, 960, 540), (t21, 1.03, 960, 560), (t22, 1.0, 960, 540)], wob=0.4)
    # the survey
    sa = P(t, t18 - 0.2, t18 + 0.4) * (1 - P(t, t19 - 0.3, t19))
    if sa > 0:
        doc_card(ctx, 380, 300, P(t, t18 - 0.2, t18 + 0.5, eback), ["PERIODIC LABOUR", "FORCE SURVEY", "(PLFS)"], "Ministry of Statistics (MoSPI)", 6, sa)
        govt(ctx, 1380, 860, 1.3, sa * P(t, W_(18, "Ministry") - 0.3, W_(18, "Ministry") + 0.2), WHITE)
        camera(ctx, 1380, 400, 220, sa * P(t, t18 + 0.3, t18 + 0.7, eback), flash=math.exp(-max(0, t - t18 - 0.8) * 4) if t > t18 + 0.8 else 0)
        font(ctx, 28, "Black"); text(ctx, "MINISTRY OF STATISTICS", 1380, 930, A_(WHITE, sa * P(t, W_(18, "Ministry") - 0.3, W_(18, "Ministry") + 0.2)), align="center", spacing=3)
    # every month since 2025
    ma = P(t, t19 - 0.2, t19 + 0.4) * (1 - P(t, t21 - 0.3, t21))
    if ma > 0:
        font(ctx, 30, "Black"); text(ctx, "A PHOTO EVERY MONTH, SINCE 2025", 960, 300, A_(AMBER2, ma), align="center", spacing=4)
        ya = P(t, t20 - 0.2, t20 + 0.3)
        film_strip(ctx, 560, mix(560, 760, ya), 12, 90, ma, P(t, t19, t19 + 1.6), col=AMBER, lit=-2, label="EVERY MONTH", fh=70)
        if ya > 0:
            film_strip(ctx, 560, 610, 4, 290, ma * ya, P(t, t20 + 0.1, t20 + 0.9), col=hexc("6E7FA8"), lit=-2, label="EVERY QUARTER", fh=70)
            film_strip(ctx, 560, 460, 1, 1190, ma * ya, P(t, t20 + 0.4, t20 + 1.0), col=hexc("3A4A6A"), lit=-2, label="EVERY YEAR", fh=70)
            font(ctx, 26, "Black"); text(ctx, "SHOWS CHANGES MUCH FASTER", 1180, 900, A_(WHITE, ma * P(t, W_(20, "faster") - 0.3, W_(20, "faster"))), align="center", spacing=3)
    # the sample
    na = P(t, t21 - 0.2, t21 + 0.4) * (1 - P(t, t22 - 0.3, t22))
    if na > 0:
        font(ctx, 30, "Black"); text(ctx, "OCTOBER 2026 SURVEY", 960, 290, A_(AMBER2, na), align="center", spacing=4)
        for k in range(30):
            q = P(t, t21 + 0.04 * k, t21 + 0.3 + 0.04 * k, eback)
            hx = 330 + (k % 10) * 62; hy = 470 + (k // 10) * 92
            house(ctx, hx, hy, 0.17, 1.0, WHITE, na * clamp(q), fillc=hexc("1C2A45"), lw=14)
        odometer(ctx, "89,243", 640, 800, 90, AMBER2, P(t, W_(21, "eighty") - 0.4, W_(21, "thousand") + 0.4))
        font(ctx, 26, "Black"); text(ctx, "HOMES VISITED", 640, 850, A_(WHITE, na), align="center", spacing=3)
        for k in range(30):
            q = P(t, W_(21, "recorded") - 0.3 + 0.03 * k, W_(21, "recorded") + 0.03 * k, eback)
            figure(ctx, 1080 + (k % 10) * 62, 440 + (k // 10) * 100, 34, hexc("DCE4F0"), na * clamp(q), female=(k % 2 == 1))
        odometer(ctx, "3,70,475", 1360, 800, 90, AMBER2, P(t, W_(21, "lakh") - 0.4, W_(21, "people") + 0.3))
        font(ctx, 26, "Black"); text(ctx, "PEOPLE RECORDED", 1360, 850, A_(WHITE, na), align="center", spacing=3)
    ctx.restore()
    q_heading(ctx, t, t17, t18 - 0.05, 1, "Who takes the photo?")
    src_plfs(ctx, P(t, t21, t21 + 0.4) * (1 - P(t, t22 - 0.4, t22)))
ev(L(17) - 0.2, "whoosh", 0.3); ev(L(18) - 0.1, "paper", 0.4); ev(L(18) + 0.75, "shutter", 0.4); ev(L(19) - 0.1, "wind", 0.45)
ev(L(20) + 0.1, "slide", 0.35); ev(L(21) - 0.1, "stack", 0.3); ev(W_(21, "eighty") - 0.4, "tick", 0.35); ev(W_(21, "lakh") - 0.4, "tick", 0.35)

# =========================================================== F  the one hour rule (22-28)
LIT = [(2, 10)]
def scene_hour(ctx, t):
    ts_ = [L(i) for i in range(22, 30)]
    t22, t23, t24, t25, t26, t27, t28, t29 = ts_
    ctx.save(); cam(ctx, t, [(t22 - 0.3, 1.0, 960, 540), (t23, 1.0, 960, 540), (t23 + 2.5, 1.05, 900, 560), (t24, 1.0, 960, 540), (t25, 1.0, 960, 540),
                             (t26, 1.04, 960, 560), (t27, 1.0, 960, 540), (t28, 1.0, 960, 540), (t29, 1.02, 960, 540)], wob=0.4)
    # the week grid: 168 hours
    ga = P(t, t23 - 0.2, t23 + 0.4) * (1 - P(t, t26 - 0.3, t26))
    if ga > 0:
        zero = P(t, t25 - 0.2, t25 + 0.3)
        lit_a = P(t, W_(23, "hour") - 0.3, W_(23, "hour"))
        gx = 300
        week_grid(ctx, gx, 330, 72, 19, ga, lit=LIT if (lit_a > 0.5 and zero < 0.5) else (), pop=P(t, t23, t23 + 1.2))
        font(ctx, 24, "Black"); text(ctx, "THE LAST 7 DAYS: 168 HOURS", gx + 7 * 86 / 2 - 7, 270, A_(AMBER2, ga), align="center", spacing=3)
        if lit_a > 0 and t < t24 - 0.2:
            stamp(ctx, "WORKING", 1450, 380, t, W_(23, "hour") + 0.1, 60, GREEN, rot=-0.06)
            font(ctx, 28, "Black"); text(ctx, "1 HOUR ON ANY DAY", 1450, 470, A_(WHITE, ga * lit_a * (1 - zero)), align="center", spacing=3)
        # family shop and farm
        fa = P(t, t24 - 0.2, t24 + 0.4) * (1 - P(t, t25 - 0.3, t25))
        if fa > 0:
            ctx.save(); ctx.translate(1300, 800); ctx.scale(0.55, 0.55); ctx.translate(-1300, -800)
            shop(ctx, 1100, 1500, 800, fa, t, sign="FAMILY SHOP", keeper=True); ctx.restore()
            # farm rows
            for r in range(4):
                ctx.set_source_rgba(*hexc("5B8C3A")[:3], fa); ctx.set_line_width(10)
                ctx.move_to(1530, 790 - r * 28); ctx.line_to(1760, 790 - r * 28); ctx.stroke()
                for j in range(6):
                    ctx.set_source_rgba(*GREEN[:3], fa); ctx.arc(1545 + j * 42, 780 - r * 28, 9, 0, 6.283); ctx.fill()
            font(ctx, 22, "Black"); text(ctx, "FAMILY FARM", 1645, 830, A_(WHITE, fa), align="center", spacing=2)
            font(ctx, 24, "Black"); text(ctx, "NO SEPARATE WAGE, STILL WORKING", 1490, 880, A_(AMBER2, fa * P(t, W_(24, "wage") - 0.3, W_(24, "wage"))), align="center", spacing=2)
        # unemployed: zero hours, and looking
        if zero > 0:
            ua = zero * (1 - P(t, t26 - 0.3, t26))
            mx = gx + 300 + 220 * math.sin((t - t25) * 1.6); my = 560 + 120 * math.cos((t - t25) * 1.2)
            magnifier(ctx, mx, my, 70, ua)
            font(ctx, 72, "Black"); text(ctx, "0", 1450, 440, A_(CORAL, ua), align="center")
            font(ctx, 26, "Black"); text(ctx, "HOURS OF WORK", 1450, 490, A_(WHITE, ua), align="center", spacing=3)
            font(ctx, 26, "Black"); text(ctx, "+ LOOKING OR READY", 1450, 560, A_(ALB[1], ua * P(t, W_(25, "looked") - 0.3, W_(25, "looked"))), align="center", spacing=3)
            stamp(ctx, "UNEMPLOYED", 1450, 680, t, W_(25, "ready") + 0.1, 56, CORAL, rot=-0.05)
    # one hour of 168: a long strip
    la = P(t, t26 - 0.2, t26 + 0.4) * (1 - P(t, t27 - 0.3, t27))
    if la > 0:
        font(ctx, 34, "Black"); text(ctx, "THE BAR TO COUNT AS WORKING IS VERY LOW", 960, 330, A_(WHITE, la), align="center", spacing=2)
        for k in range(168):
            q = P(t, t26 + k * 0.006, t26 + 0.2 + k * 0.006)
            x = 200 + k * 9.4
            ctx.set_source_rgba(*(AMBER if k == 0 else hexc("26324D"))[:3], la * q); rrect(ctx, x, 520, 7, 90, 2); ctx.fill()
        glow(ctx, 204, 565, 80, AMBER, 0.6 * la)
        arrow(ctx, 330, 700, 214, 620, la * P(t, t26 + 0.8, t26 + 1.3), AMBER, 5, 16, curve=0.2)
        font(ctx, 30, "Black"); text(ctx, "1 HOUR OUT OF 168 IS ENOUGH", 360, 730, A_(AMBER2, la * P(t, t26 + 0.8, t26 + 1.3)), spacing=2)
    # examples: an afternoon in an auto, help at a tailoring shop
    ea = P(t, t27 - 0.2, t27 + 0.4) * (1 - P(t, t28 - 0.3, t28))
    if ea > 0:
        x = mix(-200, 520, P(t, t27 - 0.2, t27 + 1.2, eo3))
        auto_rickshaw(ctx, x, 700, 300, ea, t=t)
        sewing_machine(ctx, 1080, 700, 260, ea * P(t, W_(27, "helped") - 0.3, W_(27, "helped") + 0.1, eback), t=t, run=1.0)
        font(ctx, 24, "Black"); text(ctx, "ONE AFTERNOON", 520, 760, A_(WHITE, ea * P(t, W_(27, "afternoon") - 0.3, W_(27, "afternoon"))), align="center", spacing=3)
        text(ctx, "HELPED A RELATIVE", 1080, 760, A_(WHITE, ea * P(t, W_(27, "helped") - 0.3, W_(27, "helped"))), align="center", spacing=3)
        album(ctx, 1560, 600, 260, 300, ea, ALB[0], ALB_T[0], n=2 if t > W_(27, "album") else 0, num=1, lit=P(t, W_(27, "album") - 0.2, W_(27, "album") + 0.2))
        q = P(t, W_(27, "goes") - 0.3, W_(27, "album") + 0.1, eio)
        if 0 < q < 1:
            polaroid(ctx, mix(520, 1560, q), mix(560, 520, q) - 140 * math.sin(math.pi * q), 110, 0.1 - 0.2 * q, ea, dev=1.0, draw=pic_auto)
            polaroid(ctx, mix(1080, 1560, q), mix(560, 520, q) - 90 * math.sin(math.pi * q), 110, -0.1 + 0.2 * q, ea, dev=1.0, draw=pic_sew)
        example_tag(ctx, ea)
    # the international standard, and what it tells you
    ia = P(t, t28 - 0.2, t28 + 0.4)
    if ia > 0:
        chip(ctx, "THE INTERNATIONAL STANDARD", 960, 310, ia, size=28, fill=0.2)
        for k, (s, ok, w_) in enumerate((("WHO HAS NO WORK AT ALL", True, "all"), ("WHO HAS ENOUGH WORK", False, "enough"))):
            q = P(t, W_(28, w_) - 0.4, W_(28, w_) + 0.1)
            y = 480 + k * 170
            panel(ctx, 440, y - 70, 1040, 130, ia * q, r=22, accent=GREEN if ok else CORAL)
            font(ctx, 40, "Black"); text(ctx, s, 520, y + 14, A_(WHITE, ia * q))
            (tick_mark if ok else cross_mark)(ctx, 1400, y - 4, 44, q)
        font(ctx, 24, "Bold"); text(ctx, "WHAT THE RATE TELLS YOU", 960, 410, A_(MUTED, ia * P(t, W_(28, "tells") - 0.3, W_(28, "tells"))), align="center", spacing=3)
    ctx.restore()
    q_heading(ctx, t, t22, t23 - 0.05, 2, "The one hour rule")
ev(L(22) - 0.2, "whoosh", 0.3); ev(L(23) - 0.1, "fill", 0.3); ev(W_(23, "hour") - 0.2, "ding", 0.45); ev(W_(23, "hour") + 0.1, "stamp", 0.45)
ev(L(24) - 0.1, "pop", 0.35); ev(L(25) - 0.1, "swish", 0.3); ev(W_(25, "ready") + 0.1, "stamp", 0.45)
ev(L(26) - 0.1, "fill", 0.3); ev(L(27) - 0.2, "scooter", 0.35); ev(W_(27, "helped") - 0.3, "sewing", 0.4); ev(W_(27, "album") - 0.1, "album", 0.45)
ev(W_(28, "international") - 0.3, "pop", 0.3); ev(W_(28, "all") - 0.4, "ding", 0.3); ev(W_(28, "enough") - 0.4, "error", 0.3)

# =========================================================== G  what the number hides (29-34): the third album
def scene_hide(ctx, t):
    t29, t30, t31, t32, t33, t34, t35 = (L(i) for i in range(29, 36))
    ctx.save(); cam(ctx, t, [(t29 - 0.3, 1.0, 960, 540), (t30, 1.0, 960, 540), (t31, 1.03, 960, 560), (t32, 1.0, 960, 540), (t33, 1.0, 960, 540), (t34, 1.04, 960, 560), (t35, 1.0, 960, 540)], wob=0.4)
    # albums small along the top
    aa = P(t, t30 - 0.2, t30 + 0.4) * (1 - P(t, t33 - 0.3, t33) * 0)
    big = P(t, t30 - 0.2, t30 + 0.5, eio) * (1 - P(t, t31 - 0.4, t31 + 0.2, eio))
    for k in range(3):
        x = mix(ALBX[k], 1300 + k * 200, 1 - big); y = mix(640, 380, 1 - big); w = mix(320, 150, 1 - big); h = mix(360, 170, 1 - big)
        if t > t34 - 0.3: x = ALBX[k]; y = 690; w = 280; h = 320
        if t < t34 - 0.3 or True:
            sa = aa * (1 - P(t, t33 - 0.3, t33)) + P(t, t34 - 0.3, t34 + 0.2)
            album(ctx, x, y, w, h, clamp(sa), ALB[k], ALB_T[k] if w > 200 else "", n=0, lit=(big if k == 2 else 0), num=k + 1)
    # 100 adults
    wa = P(t, t31 - 0.2, t31 + 0.4) * (1 - P(t, t33 - 0.3, t33))
    if wa > 0:
        wom = P(t, t32 - 0.2, t32 + 0.3)
        n = int(round(mix(56, 35, wom)))
        waffle(ctx, 240, 300, 50, n, P(t, t31, t31 + 1.4), hexc("6E7FA8"), AMBER, wa, order_from_end=False)
        lab = "ADULTS 15 AND OVER" if wom < 0.5 else "WOMEN 15 AND OVER"
        font(ctx, 130, "Black"); text(ctx, str(n), 1080, 700, A_(AMBER2, wa * P(t, W_(31, "fifty") - 0.4, W_(31, "fifty"))), align="center")
        font(ctx, 26, "Black"); text(ctx, "OUT OF 100 ARE WORKING", 1080, 760, A_(WHITE, wa), align="center", spacing=2)
        text(ctx, "OR LOOKING FOR WORK", 1080, 796, A_(WHITE, wa), align="center", spacing=2)
        font(ctx, 24, "Bold"); text(ctx, lab, 1080, 850, A_(MUTED, wa), align="center", spacing=3)
        font(ctx, 22, "Black"); text(ctx, "THE REST ARE IN ALBUM 3", 1500, 560, A_(ALB[2], wa * P(t, t31 + 1.5, t31 + 2.0)), align="center", spacing=2)
    # women: villages vs cities
    va = P(t, t33 - 0.2, t33 + 0.4) * (1 - P(t, t34 - 0.3, t34))
    if va > 0:
        font(ctx, 30, "Black"); text(ctx, "WOMEN WORKING OR LOOKING, OUT OF 100", 960, 300, A_(AMBER2, va), align="center", spacing=3)
        for k, (lab, v, w_) in enumerate((("VILLAGES", 40, "villages"), ("CITIES", 26, "cities"))):
            x = 720 + k * 480; q = P(t, W_(33, w_) - 0.3, W_(33, w_) + 0.6, eio)
            ctx.set_source_rgba(*hexc("26324D")[:3], va); rrect(ctx, x - 90, 420, 180, 440, 14); ctx.fill()
            hh = 440 * v / 50 * q
            ctx.set_source_rgba(*(GREEN if k == 0 else CORAL)[:3], va); rrect(ctx, x - 90, 860 - hh, 180, hh, 14); ctx.fill()
            font(ctx, 70, "Black"); text(ctx, str(int(round(v * q))), x, 860 - hh - 24, A_(WHITE, va * clamp(q * 3)), align="center")
            font(ctx, 28, "Black"); text(ctx, lab, x, 910, A_(WHITE, va), align="center", spacing=3)
    # stopped looking: moves to album 3
    sa = P(t, t34 - 0.2, t34 + 0.4) * (1 - P(t, t35 - 0.3, t35))
    if sa > 0:
        q = P(t, W_(34, "move") - 0.6, W_(34, "album") + 0.2, eio)
        x = mix(ALBX[1], ALBX[2], q)
        figure(ctx, x, 530, 85, hexc("DCE4F0"), sa, female=True, bob=abs(math.sin(t * 9)) * 6 if 0 < q < 1 else 0)
        chip(ctx, "STOPPED LOOKING", 960, 262, sa, size=28, fill=0.2, col=CORAL, tcol=WHITE)
        font(ctx, 26, "Black"); text(ctx, "NOT COUNTED AS UNEMPLOYED", 960, 940, A_(CORAL, sa * P(t, W_(34, "unemployed") - 0.3, W_(34, "unemployed"))), align="center", spacing=3)
        if 0 < q < 1: arrow(ctx, ALBX[1] + 120, 380, ALBX[2] - 120, 380, sa, MUTED, 5, 16, curve=-0.2, dash=True)
    ctx.restore()
    q_heading(ctx, t, t29, t30 - 0.05, 3, "What does the number hide?")
    src_plfs(ctx, P(t, t31, t31 + 0.4) * (1 - P(t, t34 - 0.4, t34)))
ev(L(29) - 0.2, "whoosh", 0.3); ev(L(30) - 0.1, "album", 0.5); ev(L(31) - 0.1, "fill", 0.35); ev(W_(31, "fifty") - 0.4, "tick", 0.35)
ev(L(32) - 0.1, "slide", 0.35); ev(W_(33, "villages") - 0.3, "rise", 0.35); ev(W_(33, "cities") - 0.3, "rise", 0.35)
ev(L(34) - 0.1, "steps", 0.35); ev(W_(34, "album") - 0.1, "album", 0.4)

# =========================================================== H  the average hides gaps (35-43)
ROWS = [("ALL INDIA", 4.9, 35, "four", WHITE), ("VILLAGES", 4.2, 36, "four", GREEN), ("CITIES", 6.7, 36, "six", AMBER),
        ("CITY MEN", 6.0, 37, "six", hexc("6FA8DC")), ("CITY WOMEN", 8.7, 37, "nine", CORAL), ("AGED 15 TO 29", 14.7, 38, "fifteen", AMBER),
        ("AGED 15 TO 29, CITIES", 18.3, 39, "eighteen", AMBER), ("YOUNG WOMEN, CITIES", 25.1, 39, "twenty", CORAL)]
def scene_gaps(ctx, t):
    ts_ = [L(i) for i in range(35, 45)]
    t35, t36, t37, t38, t39, t40, t41, t42, t43, t44 = ts_
    ctx.save(); cam(ctx, t, [(t35 - 0.3, 1.0, 960, 540), (t36, 1.0, 960, 540), (t38, 1.0, 960, 560), (t39, 1.04, 1000, 600), (t40, 1.0, 960, 540),
                             (t41, 1.0, 960, 540), (t42, 1.04, 960, 560), (t43, 1.0, 960, 540), (t44, 1.02, 960, 540)], wob=0.4)
    ca = P(t, t35 - 0.2, t35 + 0.4) * (1 - P(t, t40 - 0.3, t40))
    if ca > 0:
        font(ctx, 26, "Black"); text(ctx, "UNEMPLOYMENT RATE, OUT OF 100, OCT 2026", 960, 290, A_(AMBER2, ca), align="center", spacing=3)
        for k, (lab, v, li, w_, c) in enumerate(ROWS):
            t0 = t35 + 0.4 if k == 0 else W_(li, w_) - 0.3
            q = P(t, t0, t0 + 0.7, eio)
            if q <= 0: continue
            y = 370 + k * 76
            font(ctx, 26, "Black"); text(ctx, lab, 640, y + 10, A_(WHITE, ca * clamp(q * 3)), align="right", spacing=1)
            ctx.set_source_rgba(*hexc("26324D")[:3], ca); rrect(ctx, 670, y - 22, 1100, 44, 10); ctx.fill()
            bw = 1000 * v / 26 * q
            ctx.set_source_rgba(*c[:3], ca); rrect(ctx, 670, y - 22, max(bw, 2), 44, 10); ctx.fill()
            font(ctx, 30, "Black"); text(ctx, f"{v:.1f}", 690 + bw, y + 11, A_(WHITE, ca * clamp(q * 2)), spacing=0)
        # average line
        xa = 670 + 1000 * 4.9 / 26
        ctx.set_source_rgba(1, 1, 1, 0.5 * ca * P(t, t36, t36 + 0.5)); ctx.set_line_width(2); ctx.set_dash([8, 8])
        ctx.move_to(xa, 330); ctx.line_to(xa, 930); ctx.stroke(); ctx.set_dash([])
    # educated youth waiting for a matching job
    ya = P(t, t40 - 0.2, t40 + 0.4) * (1 - P(t, t41 - 0.3, t41))
    if ya > 0:
        figure(ctx, 600, 860, 170, hexc("DCE4F0"), ya, prop="book")
        degree(ctx, 820, 640, 170, ya * P(t, W_(40, "education") - 0.3, W_(40, "education") + 0.2, eback))
        for k, (s, ok) in enumerate((("ANY WORK", False), ("ANY WORK", False), ("A JOB THAT MATCHES", True))):
            q = P(t, t40 + 0.6 + 0.4 * k, t40 + 1.0 + 0.4 * k, eback)
            x = 1100 + k * 0; y = 400 + k * 160
            panel(ctx, x, y - 55, 520, 110, ya * clamp(q), r=18, accent=AMBER if ok else MUTED)
            font(ctx, 32, "Black"); text(ctx, s, x + 40, y + 12, A_(WHITE if ok else MUTED, ya * clamp(q)))
            if ok: magnifier(ctx, x + 450, y, 30, ya * q)
            else: strike(ctx, x + 30, x + 330, y, P(t, W_(40, "instead") - 0.2 + 0.2 * k, W_(40, "instead") + 0.2 + 0.2 * k), MUTED, 6)
        font(ctx, 26, "Black"); text(ctx, "ONE COMMON REASON", 960, 290, A_(AMBER2, ya), align="center", spacing=4)
    # the photo does not show the quality of work
    pa = P(t, t41 - 0.2, t41 + 0.4) * (1 - P(t, t43 - 0.3, t43))
    if pa > 0:
        polaroid(ctx, 700, 580, 380, -0.04, pa, dev=P(t, t41, t41 + 1.2), draw=pic_worker, label="WORKING")
        for k, (s, w_) in enumerate((("PAYS ENOUGH?", "pays"), ("LASTS THE WHOLE YEAR?", "whole"), ("WRITTEN CONTRACT?", "contract"))):
            q = P(t, W_(42, w_) - 0.3, W_(42, w_) + 0.2, eback)
            y = 400 + k * 150
            chip(ctx, s, 1340, y, pa * clamp(q), size=34, fill=0.2, col=AMBER)
            ctx.set_source_rgba(*MUTED[:3], 0.6 * pa * clamp(q)); ctx.set_line_width(3); ctx.set_dash([8, 8])
            ctx.move_to(900, 580); ctx.line_to(1340 - 210, y); ctx.stroke(); ctx.set_dash([])
        font(ctx, 28, "Black"); text(ctx, "THE PHOTO ONLY SAYS: WORKING", 960, 290, A_(AMBER2, pa * P(t, t41 + 0.6, t41 + 1.1)), align="center", spacing=3)
        font(ctx, 26, "Black"); text(ctx, "NOT IN THE PHOTO", 1340, 880, A_(CORAL, pa * P(t, t42 + 1.5, t42 + 2.0)), align="center", spacing=4)
    # a different photo
    da = P(t, t43 - 0.2, t43 + 0.4) * (1 - P(t, t44 - 0.3, t44))
    if da > 0:
        for k, (lab, sub, fn) in enumerate((("ONE WEEK", "MONTHLY NUMBER", pic_family), ("A WHOLE YEAR", "YEARLY NUMBER", pic_family))):
            q = P(t, t43 + 0.5 * k, t43 + 0.5 + 0.5 * k, eback)
            x = 640 + k * 640
            polaroid(ctx, x, 560, 300, -0.05 + 0.1 * k, da * clamp(q), dev=1.0, draw=fn, label=lab)
            font(ctx, 24, "Black"); text(ctx, sub, x, 800, A_(WHITE, da * clamp(q)), align="center", spacing=3)
        font(ctx, 34, "Black"); text(ctx, "A DIFFERENT PHOTO CAN GIVE A DIFFERENT NUMBER", 960, 900, A_(AMBER2, da * P(t, W_(43, "different") - 0.3, W_(43, "different"))), align="center", spacing=1)
        font(ctx, 26, "Black"); text(ctx, "THE SURVEY ALSO PUBLISHES YEARLY NUMBERS", 960, 300, A_(AMBER2, da), align="center", spacing=3)
    ctx.restore()
    if t < t40: headline(ctx, "The average hides big gaps", 232, t, t35 - 0.1, 46, WHITE, hi={3}, a=P(t, t35 - 0.2, t35 + 0.2) * (1 - P(t, t36 - 0.2, t36 + 0.2)))
    src_plfs(ctx, P(t, t35, t35 + 0.4) * (1 - P(t, t40 - 0.4, t40)))
ev(L(35) - 0.2, "whoosh", 0.3)
for _lab, _v, _li, _w, _c in ROWS[1:]: ev(W_(_li, _w) - 0.3, "slide", 0.3)
ev(W_(39, "twenty") + 0.3, "impact", 0.3); ev(L(40) - 0.1, "swish", 0.3); ev(W_(40, "education") - 0.3, "pop", 0.35)
ev(L(41) - 0.2, "shutter", 0.45)
for _w in ("pays", "whole", "contract"): ev(W_(42, _w) - 0.3, "pop", 0.35)
ev(L(43) - 0.1, "wind", 0.4); ev(L(43) + 0.5, "shutter", 0.35)

# =========================================================== I  recap (44-48)
RECAP = [("A PHOTO OF ONE WEEK", "who worked in the last 7 days", 45), ("NO WORK AT ALL", "it counts people who want work and have none", 46),
         ("ABOUT 5 IN 100", "low, because one hour of work counts as working", 47), ("WIDE GAPS", "cities and villages, young and old, women and men", 48)]
def scene_recap(ctx, t):
    t44 = L(44)
    ctx.save(); cam(ctx, t, [(t44 - 0.3, 1.0, 960, 540), (L(48), 1.0, 960, 540), (L(49), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t44 - 0.2, t44 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 960 + (i - 1.5) * 420; y = 600
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 190, y - 230, 380, 460, 1.0, r=24, accent=AMBER)
        if i == 0: camera(ctx, x, y - 90, 170, 1.0, flash=0.2)
        elif i == 1:
            for k in range(3): album(ctx, x - 90 + k * 90, y - 80, 80, 100, 1.0, ALB[k], "", dim_=0.6 if k != 1 else 0)
        elif i == 2: hourglass(ctx, x, y - 90, 170, 1.0, p=0.5)
        else:
            for k, v in enumerate((4.2, 6.7, 14.7, 25.1)):
                hh = 150 * v / 26
                ctx.set_source_rgba(*(GREEN, AMBER, AMBER, CORAL)[k][:3], 1); rrect(ctx, x - 100 + k * 54, y - 10 - hh, 40, hh, 6); ctx.fill()
        font(ctx, 28, "Black"); rtext(ctx, big, x, y + 80, A_(AMBER2, 1), align="center")
        font(ctx, 21, "Bold"); lines_in(ctx, sub, x, y + 125, 320, 29, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _i in (45, 46, 47, 48): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== J  take-away (49-50)
def scene_take(ctx, t):
    t49, t50 = L(49), L(50)
    ctx.save(); cam(ctx, t, [(t49 - 0.5, 1.0, 960, 540), (t50, 1.0, 960, 560), (LE(50) + 1, 1.05, 960, 560)], wob=0.4)
    ha = P(t, t49 - 0.1, t49 + 0.3) * (1 - P(t, t50 - 0.4, t50))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t49, 84, WHITE, hi={1}, a=ha)
    pa = P(t, t50 - 0.2, t50 + 0.4)
    if pa > 0:
        font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 200, A_(AMBER2, pa), align="center", spacing=6)
        font(ctx, 50, "Black"); text(ctx, "HEARD THE UNEMPLOYMENT RATE?", 960, 300, A_(WHITE, pa), align="center", spacing=2)
        font(ctx, 30, "Black"); text(ctx, "ASK TWO MORE QUESTIONS", 960, 360, A_(AMBER2, pa * P(t, W_(50, "two") - 0.3, W_(50, "two"))), align="center", spacing=4)
        for k, (s, w_) in enumerate((("HOW MANY ARE NOT EVEN LOOKING?", "many"), ("HOW GOOD IS THE WORK THEY HAVE?", "good"))):
            q = P(t, W_(50, w_) - 0.4, W_(50, w_) + 0.2, eback)
            x = 560 + k * 800; y = 650
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 340, y - 200, 680, 400, pa, r=26, accent=AMBER)
            if k == 0:
                album(ctx, x, y - 40, 160, 190, pa, ALB[2], "", num=3, lit=0.6)
            else:
                polaroid(ctx, x, y - 40, 150, 0.05, pa, dev=1.0, draw=pic_worker)
                font(ctx, 60, "Black"); text(ctx, "?", x + 120, y - 60, A_(AMBER2, pa), align="center")
            font(ctx, 28, "Black"); text(ctx, s, x, y + 140, A_(WHITE, pa), align="center", spacing=1)
            ctx.restore()
    ctx.restore()
ev(L(49) - 0.3, "riser", 0.4); ev(L(50) - 0.1, "whoosh", 0.3); ev(W_(50, "many") - 0.4, "pop", 0.45); ev(W_(50, "good") - 0.4, "pop", 0.45)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(50) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PLFS, Ministry of Statistics (MoSPI). Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(50) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(50) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.5, scene_photo, "polaroid", 0.9), (L(11) - 0.4, scene_nb, "wipe", 0.55), (L(15) - 0.3, scene_q, "cut", 0.18),
    (L(17) - 0.4, scene_who, "polaroid", 0.9), (L(22) - 0.4, scene_hour, "polaroid", 0.9),
    (L(29) - 0.4, scene_hide, "polaroid", 0.9), (L(35) - 0.3, scene_gaps, "whip", 0.4), (L(44) - 0.4, scene_recap, "wipe", 0.55),
    (L(49) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "A photographer and three albums"), (L(15), "Three questions"), (L(17), "Who takes the photo"),
            (L(22), "The one hour rule"), (L(29), "What the number hides"), (L(44), "Recap"), (L(49), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(50) + 0.5, DUR + 1)]
QSPAN = [(L(17), L(22)), (L(22), L(29)), (L(29), L(44))]
QLAB = ("WHO", "ONE HOUR", "HIDDEN")
TRACK_END = L(44)
TRACK_HIDE = [(L(17) - 0.4, L(18) + 0.2), (L(22) - 0.4, L(23) + 0.2), (L(29) - 0.4, L(30) + 0.2)]
LEAKS = [L(4) - 0.5, L(17) - 0.4, L(29) - 0.4, L(44) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(44), L(44) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "four"), W_(1, "twenty"), W_(21, "eighty"), W_(21, "lakh"), W_(31, "fifty")]
AUD = dict(drops=[L(2) - 0.4, L(3) - 0.4, W_(23, "hour") - 0.5, W_(39, "twenty") - 0.3, L(41) - 0.4],
           progB=[(L(22), L(29))], progC=L(44), intro=L(4),
           beat=[(L(11) + 0.4, L(15) - 0.4), (L(19), L(22) - 0.4), (L(35) + 0.4, L(40) - 0.4), (L(45), L(49) - 0.4)],
           bass0=L(4) + 0.4, take=L(49),
           arp=[(L(4) + 0.4, L(6) - 0.4), (L(26), L(28) - 0.4), (LE(50) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(45) + 0.2], outro=LE(50) + 0.9)
