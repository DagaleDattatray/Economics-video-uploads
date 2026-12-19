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
from obj9 import coin, sewing_machine
from obj10 import shopfront, rupee_note, bank, shield_icon, money_bag
from obj4 import factory, padlock
from obj16 import *
from obj16 import _rand
from fx3 import house
def house_w(ctx, cx, base, w, p, col=WHITE, a=1.0, fillc=None, lw=5): house(ctx, cx, base, w / 240.0, p, col, a, fillc, lw)

def src_rbi(ctx, a): src_tag(ctx, "Source: Reserve Bank of India, Annual Report 2025-26 (household saving, % of GNDI)", a)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0, x=W / 2):
    kwords(ctx, s, x, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)
def bubble(ctx, x, y, w, h, a):
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82 * a); rrect(ctx, x, y, w, h, h / 2); ctx.fill()
def dim(ctx, a):
    if a > 0: ctx.set_source_rgba(0.03, 0.05, 0.1, 0.6 * a); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()

def money_items(ctx, cx, top, w, a):
    passbook(ctx, cx - w * 0.3, top - 34, 92, a, -0.12)
    policy_paper(ctx, cx - w * 0.1, top - 40, 96, a, 0.05)
    pension_slip(ctx, cx + w * 0.1, top - 22, 96, a, -0.06)
    share_cert(ctx, cx + w * 0.3, top - 24, 96, a, 0.1)
def prop_items(ctx, cx, top, w, a):
    deed(ctx, cx - w * 0.28, top - 40, 96, a, -0.1)
    house_w(ctx, cx, top - 8, 70, 1.0, WHITE, a, fillc=hexc("E8D7B9"), lw=5)
    deed(ctx, cx + w * 0.28, top - 36, 90, a, 0.12)
def phys_items(ctx, cx, top, w, a):
    house_w(ctx, cx - w * 0.3, top - 6, 90, 1.0, WHITE, a, fillc=hexc("E8D7B9"), lw=6)
    deed(ctx, cx - w * 0.08, top - 46, 100, a, 0.08)
    sewing_machine(ctx, cx + w * 0.16, top - 4, 36, a)
    ctx.set_source_rgba(*hexc("6FB36B")[:3], a); rrect(ctx, cx + w * 0.3, top - 40, 110, 36, 8); ctx.fill()
    font(ctx, 16, "Black"); text(ctx, "LAND", cx + w * 0.3 + 55, top - 16, A_(INK, a), align="center", spacing=2)

# =========================================================== A  hook (0-3)
HX, HY, HC = 330, 290, 52
SAVE = set(range(79, 100))
TO_BANK = list(range(79, 86)); TO_HOUSE = list(range(86, 100))
BANK_P = (1120, 470); HOUSE_P = (1120, 830)

def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.08, 700, 560), (t1 - 0.2, 1.0, 960, 560), (t2, 1.0, 960, 560), (t3, 1.04, 960, 560), (t4, 1.0, 960, 540)], wob=0.4)
    fa = 1 - 0.7 * P(t, t3 - 0.3, t3 + 0.2)
    f1 = P(t, wt(0, "twenty") - 0.3, wt(0, "twenty") + 0.4)
    mb = P(t, wt(1, "seven") - 0.3, wt(1, "seven") + 1.0, eio)
    mh = P(t, wt(2, "houses") - 0.4, wt(2, "houses") + 1.0, eio)
    def cols(k):
        if k in SAVE and f1 > 0: return mixc(SLATE, AMBER, f1)
        return SLATE
    def lift(k):
        i, j = k % 10, k // 10
        cx = HX + i * HC + HC / 2; cy = HY + j * HC + HC / 2
        if k in TO_BANK and mb > 0:
            m = clamp(mb * 1.4 - TO_BANK.index(k) * 0.06)
            tx, ty = BANK_P[0] - 60 + (TO_BANK.index(k) % 4) * 40, BANK_P[1] - 30
            return (tx - cx) * m, (ty - cy) * m - math.sin(m * math.pi) * 120, 1 - 0.85 * P(m, 0.85, 1.0)
        if k in TO_HOUSE and mh > 0:
            m = clamp(mh * 1.4 - TO_HOUSE.index(k) * 0.03)
            tx, ty = HOUSE_P[0] - 80 + (TO_HOUSE.index(k) % 5) * 40, HOUSE_P[1] - 60
            return (tx - cx) * m, (ty - cy) * m - math.sin(m * math.pi) * 100, 1 - 0.85 * P(m, 0.85, 1.0)
        dimk = 1 - 0.55 * f1 * (0 if k in SAVE else 1)
        return 0, 0, dimk
    hundred(ctx, HX, HY, HC, fa, cols, t, lift, reveal=P(t, 0.1, 1.6))
    font(ctx, 24, "Bold"); text(ctx, "OUT OF EVERY ₹100 INDIA EARNS", HX + 5 * HC, HY - 34, A_(MUTED, fa * P(t, 0.3, 0.8)), align="center", spacing=3)
    # right side
    la = P(t, wt(0, "twenty") - 0.2, wt(0, "twenty") + 0.3) * (1 - P(t, t1 - 0.3, t1))
    if la > 0:
        odometer(ctx, "₹21", 1320, 520, 180, AMBER2, P(t, wt(0, "twenty") - 0.3, wt(0, "twenty") + 1.0))
        font(ctx, 28, "Bold"); text(ctx, "FAMILIES SAVE ABOUT", 1320, 360, A_(WHITE, la), align="center", spacing=3)
        text(ctx, "OUT OF EVERY ₹100", 1320, 600, A_(MUTED, la), align="center", spacing=3)
    ba = P(t, t1 - 0.2, t1 + 0.3) * fa
    if ba > 0:
        bank(ctx, BANK_P[0], BANK_P[1] + 40, 150, ba, open_=mb, label="BANK")
        passbook(ctx, BANK_P[0] + 150, BANK_P[1] - 20, 70, ba, 0.15)
        q = P(t, wt(1, "seven") + 0.4, wt(1, "seven") + 1.0)
        font(ctx, 54, "Black"); rtext(ctx, "about ₹7", BANK_P[0] + 230, BANK_P[1] - 4, A_(AMBER2, ba * q))
        font(ctx, 20, "Bold"); text(ctx, "MONEY SAVINGS, AFTER LOANS", BANK_P[0] + 230, BANK_P[1] + 30, A_(WHITE, ba * q), spacing=2)
    ha = P(t, t2 - 0.2, t2 + 0.3) * fa
    if ha > 0:
        house_w(ctx, HOUSE_P[0], HOUSE_P[1] + 50, 170, P(t, t2 - 0.2, t2 + 0.8), WHITE, ha, fillc=hexc("E8D7B9"))
        bangles(ctx, HOUSE_P[0] + 170, HOUSE_P[1] + 20, 70, ha * P(t, wt(2, "touch") - 0.5, wt(2, "touch")))
        q = P(t, wt(2, "land") - 0.2, wt(2, "land") + 0.4)
        font(ctx, 54, "Black"); rtext(ctx, "most of the rest", HOUSE_P[0] + 230, HOUSE_P[1] + 6, A_(AMBER2, ha * q))
        font(ctx, 20, "Bold"); text(ctx, "HOUSES, LAND, THINGS TO TOUCH", HOUSE_P[0] + 230, HOUSE_P[1] + 40, A_(WHITE, ha * q), spacing=2)
    ctx.restore()
    if t > t3 - 0.3:
        a = 1 - P(t, t4 - 0.4, t4)
        bubble(ctx, 260, 470, 1400, 150, P(t, t3 - 0.3, t3) * a)
        headline(ctx, "Where do Indian families keep their savings?", 565, t, t3 - 0.1, 60, WHITE, hi={5}, a=a)
    src_rbi(ctx, P(t, 0.8, 1.3) * (1 - P(t, t3 - 0.4, t3)))
ev(0.1, "riser", 0.3); ev(0.3, "beads", 0.4); ev(wt(0, "twenty") - 0.3, "chime", 0.35)
ev(wt(1, "seven") - 0.2, "coins", 0.45); ev(wt(2, "houses") - 0.3, "coins", 0.4); ev(L(2) - 0.1, "build", 0.3)
boom_at(L(3) - 0.1, 0.3, 0.4)

# =========================================================== B  the almirah (4-10)
AX, AB, AW, AH = 960, 975, 620, 800
def scene_alm(ctx, t):
    t4, t5, t6, t7, t8, t9, t10, t11 = (L(i) for i in range(4, 12))
    ctx.save(); cam(ctx, t, [(t4 - 0.3, 1.0, 960, 600), (t5, 0.95, 960, 560), (t6, 0.95, 960, 560), (wt(6, "passbooks") - 0.2, 1.2, 960, 520),
                             (t7, 1.2, 960, 600), (t8, 1.25, 900, 400), (t9, 1.05, 1080, 520), (t10, 0.92, 960, 560), (t11, 0.95, 960, 560)], wob=0.4)
    ap = P(t, t4 - 0.2, t4 + 0.5, eback)
    door = P(t, wt(5, "drawers") - 0.6, wt(5, "drawers") + 0.6, eio)
    dm = P(t, wt(6, "drawer") - 0.2, wt(6, "drawer") + 0.6, eo3) * (1 - 0.8 * P(t, t7 - 0.3, t7 + 0.3)) + 0.6 * P(t, wt(10, "every") - 0.3, wt(10, "every") + 0.3)
    dp = P(t, wt(7, "drawer") - 0.2, wt(7, "drawer") + 0.6, eo3) * (1 - 0.6 * P(t, t8 - 0.3, t8 + 0.3)) + 0.6 * P(t, wt(10, "every"), wt(10, "every") + 0.5)
    lo = P(t, wt(8, "locker") - 0.2, wt(8, "locker") + 0.7, eio)
    sa = P(t, wt(9, "slip") - 0.4, wt(9, "slip"))
    sw = 0.25 * math.sin((t - wt(9, "slip")) * 5) * math.exp(-max(0, t - wt(9, "slip")) * 1.2) if t > wt(9, "slip") - 0.4 else 0
    sw += 0.3 * math.sin((t - wt(10, "slip")) * 5) * math.exp(-max(0, t - wt(10, "slip")) * 1.4) if t > wt(10, "slip") else 0
    hm = P(t, t6, t6 + 0.4) * (1 - P(t, t7 - 0.3, t7))
    hp_ = P(t, t7, t7 + 0.4) * (1 - P(t, t8 - 0.3, t8))
    hl = P(t, t8, t8 + 0.4) * (1 - P(t, t9 - 0.3, t9))
    hs = P(t, t9, t9 + 0.4) * (1 - P(t, t10 - 0.3, t10)) + P(t, wt(10, "slip") - 0.2, wt(10, "slip") + 0.3)
    ctx.save(); ctx.translate(AX, AB); SCx(ctx, clamp(ap, 0, 1.1)); ctx.translate(-AX, -AB)
    almirah(ctx, AX, AB, AW, AH, 1.0, t, door=door, d_money=dm, d_prop=dp, lock_o=lo, slip_a=sa, slip_sw=sw,
            hi_money=hm, hi_prop=hp_, hi_lock=hl, hi_slip=clamp(hs), money_items=money_items, prop_items=prop_items)
    ctx.restore()
    # labels with leader lines, left and right
    callout(ctx, t, wt(6, "money") - 0.3, 1180, 450, 1380, 330, "MONEY SAVINGS", AMBER, 30, t1=t7)
    callout(ctx, t, wt(7, "physical") - 0.3, 760, 640, 600, 720, "PHYSICAL SAVINGS", AMBER, 30, t1=t8)
    callout(ctx, t, wt(8, "gold") - 0.3, 800, 300, 440, 230, "GOLD", GOLD, 30, t1=t9)
    callout(ctx, t, wt(9, "owes") - 0.3, 1330, 520, 1560, 700, "WHAT THE FAMILY OWES", SLIP, 28, t1=t10)
    ctx.restore()
    if t < t5 + 0.4:
        headline(ctx, "A steel almirah", 125, t, t4 - 0.1, 64, WHITE, hi={1, 2}, a=1 - P(t, t5 + 0.1, t5 + 0.4))
    ra = P(t, wt(10, "open") - 0.2, wt(10, "open") + 0.3)
    if ra > 0:
        dim(ctx, ra * (1 - P(t, t11 - 0.3, t11)))
        bubble(ctx, 360, 480, 1200, 100, ra * (1 - P(t, t11 - 0.3, t11)))
        kwords(ctx, "Open every drawer. Then read the loan slip.", W / 2, 545, t, wt(10, "open") - 0.1, 40, WHITE, weight="Black", hi={1, 2, 6, 7}, alpha=1 - P(t, t11 - 0.3, t11))
    example_tag(ctx, P(t, t4, t4 + 0.4) * (1 - P(t, t10 - 0.4, t10)))
ev(L(4) - 0.2, "whoosh", 0.35); ev(L(4) + 0.1, "thud", 0.4); ev(wt(5, "drawers") - 0.6, "creak", 0.5)
ev(wt(6, "drawer") - 0.2, "drawer", 0.55); ev(wt(6, "passbooks") - 0.1, "paper", 0.35)
ev(wt(7, "drawer") - 0.2, "drawer", 0.55); ev(wt(8, "locker") - 0.3, "locker", 0.55); ev(wt(8, "gold") - 0.1, "jingle", 0.4)
ev(wt(9, "slip") - 0.4, "paper", 0.4); ev(wt(10, "every") - 0.3, "drawer", 0.4); ev(wt(10, "slip") - 0.2, "flip", 0.3)

# =========================================================== C  three questions (11-12)
def scene_q(ctx, t):
    t11, t12 = L(11), L(12)
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.04, 960, 540), (L(13), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 240, t, t11 - 0.1, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW MUCH?", "much"), ("WHICH DRAWER?", "which"), ("WHAT DO LOANS CHANGE?", "loan"))):
        q = P(t, wt(12, w_) - 0.3, wt(12, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            hundred(ctx, x - 130, y - 190, 26, 1.0, lambda kk: AMBER if kk >= 79 else SLATE)
        elif k == 1:
            for j, (hh, lab2) in enumerate(((110, ""), (16, ""), (95, ""))):
                pass
            drawer(ctx, x - 170, y - 180, 340, 120, 0.0, 1.0, "HOUSE & LAND")
            locker(ctx, x - 170, y - 40, 340, 26, 0.0, 1.0, t)
            drawer(ctx, x - 170, y + 6, 340, 100, 0.3, 1.0, "MONEY", contents=lambda c, cx, tp, w, a: passbook(c, cx, tp - 20, 60, a))
        else:
            loan_tag(ctx, x, y - 200, 190, 1.0, swing=0.12 * math.sin(t * 2.2), label="LOANS")
        font(ctx, 28, "Black"); text(ctx, lab, x, y + 185, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("much", "which", "loan"): ev(wt(12, _w) - 0.3, "pop", 0.5)

def q_heading(ctx, t, t0, t1, num, s):
    a = P(t, t0 - 0.2, t0 + 0.3) * (1 - P(t, t1 - 0.4, t1))
    if a <= 0: return
    font(ctx, 26, "Bold"); text(ctx, f"QUESTION {num}", W / 2, 160, A_(AMBER2, a), align="center", spacing=8)
    headline(ctx, s, 245, t, t0 - 0.1, 76, WHITE, a=a)

# =========================================================== D  how much (13-19)
BARS = [("2022-23", 19.7, (17, "nineteen")), ("2023-24", 20.2, (17, "nineteen")), ("2024-25", 21.3, (16, "one"))]
def scene_much(ctx, t):
    t13, t14, t15, t16, t17, t18, t19, t20 = (L(i) for i in range(13, 21))
    ctx.save(); cam(ctx, t, [(t13 - 0.3, 1.0, 960, 560), (t14, 1.0, 960, 540), (t15, 1.04, 760, 560), (t16, 1.0, 960, 540),
                             (t17, 1.0, 960, 560), (t18, 1.05, 1300, 560), (t19, 1.0, 960, 540), (t20, 1.03, 960, 540)], wob=0.4)
    # the report
    da = P(t, t14 - 0.2, t14 + 0.5) * (1 - P(t, t16 - 0.4, t16))
    if da > 0:
        doc_card(ctx, 240, 300, da, ["Reserve Bank", "Annual Report"], "2025-26", 6)
        ea = P(t, wt(14, "household") - 0.3, wt(14, "household") + 0.3)
        if ea > 0:
            font(ctx, 30, "Black"); text(ctx, "HOUSEHOLD SAVINGS", 1260, 470, A_(AMBER2, ea * da), align="center", spacing=3)
            ctx.set_source_rgba(*WHITE[:3], ea * da); ctx.set_line_width(4); ctx.move_to(980, 505); ctx.line_to(1540, 505); ctx.stroke()
            fb = P(t, wt(14, "disposable") - 0.3, wt(14, "disposable") + 0.3)
            font(ctx, 30, "Black"); text(ctx, "DISPOSABLE INCOME", 1260, 560, A_(WHITE, fb * da), align="center", spacing=3)
        ra = P(t, t15 - 0.2, t15 + 0.3)
        if ra > 0: chip(ctx, "ROUGHLY: THE WHOLE COUNTRY'S INCOME", 1260, 650, ra * da, size=26, fill=0.22)
    # the 100 tokens and the share
    ha = P(t, t16 - 0.3, t16 + 0.3) * (1 - P(t, t19 - 0.4, t19))
    if ha > 0:
        sp = P(t, wt(16, "one") - 0.2, wt(16, "one") + 1.2)
        n = 21.3 * sp
        def cols(k):
            kk = 99 - k
            if kk < int(n): return AMBER
            return SLATE
        hundred(ctx, 220, 300, 54, ha, cols, t, reveal=P(t, t16 - 0.3, t16 + 0.9))
        font(ctx, 22, "Bold"); text(ctx, "OUT OF EVERY ₹100 OF INCOME", 220 + 270, 270, A_(MUTED, ha), align="center", spacing=3)
        if n % 1 > 0 and sp >= 1:
            pass
    # bars
    ba = P(t, t16 - 0.1, t16 + 0.3) * (1 - P(t, t19 - 0.4, t19))
    if ba > 0:
        x0, base, sc = 1000, 860, 22
        for k, (yr, v, wd) in enumerate(BARS):
            q = P(t, wt(*wd) - 0.3 + 0.15 * k, wt(*wd) + 0.8 + 0.15 * k, eo5)
            if q <= 0: continue
            x = x0 + k * 230; h = v * sc * q
            col = AMBER if k == 2 else hexc("9FB2D4")
            ctx.set_source_rgba(*col[:3], ba); rrect(ctx, x, base - h, 150, h, 12); ctx.fill()
            font(ctx, 40, "Black"); text(ctx, f"{v:.1f}" if q >= 1 else f"{v * q:.1f}", x + 75, base - h - 20, A_(AMBER2 if k == 2 else WHITE, ba), align="center")
            font(ctx, 22, "Bold"); text(ctx, yr, x + 75, base + 40, A_(MUTED, ba), align="center", spacing=1)
        ctx.set_source_rgba(*MUTED[:3], 0.5 * ba); ctx.set_line_width(2); ctx.move_to(x0 - 20, base); ctx.line_to(x0 + 680, base); ctx.stroke()
        font(ctx, 20, "Bold"); text(ctx, "SAVED OUT OF EVERY ₹100 OF INCOME", x0 + 330, base + 95, A_(MUTED, ba), align="center", spacing=2)
        aa = P(t, t18 - 0.2, t18 + 0.6)
        if aa > 0:
            arrow(ctx, x0 + 75, base - 19.7 * sc - 80, x0 + 460 + 75, base - 21.3 * sc - 80, aa, GREEN, 6, 22, curve=-0.15)
            chip(ctx, "A SLIGHTLY BIGGER SHARE", x0 + 340, 270, P(t, t18, t18 + 0.4), col=GREEN, size=26, tcol=WHITE)
    # share of a very big economy
    ea = P(t, t19 - 0.2, t19 + 0.4)
    if ea > 0:
        cx, cy, r = 960, 590, 300 * mix(0.7, 1.0, P(t, t19, t19 + 1.5, eo5))
        glow(ctx, cx, cy, r * 1.4, AMBER, 0.15 * ea)
        ctx.set_source_rgba(*SLATE[:3], ea); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
        ang = 2 * math.pi * 0.213 * P(t, t19, t19 + 0.8)
        ctx.set_source_rgba(*AMBER[:3], ea); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + ang); ctx.close_path(); ctx.fill()
        font(ctx, 24, "Bold"); text(ctx, "INDIA'S INCOME: HUNDREDS OF LAKH CRORE RUPEES", cx, cy + r + 60, A_(WHITE, ea), align="center", spacing=2)
        font(ctx, 48, "Black"); text(ctx, "21.3%", cx + r * 0.42, cy - r * 0.5, A_(INK, ea), align="center")
    ctx.restore()
    q_heading(ctx, t, t13, t14 + 0.8, 1, "How much")
    src_rbi(ctx, P(t, t14, t14 + 0.4) * (1 - P(t, t20 - 0.4, t20)))
ev(L(13) - 0.2, "whoosh", 0.3); ev(L(14) - 0.1, "paper", 0.4); ev(wt(15, "roughly") - 0.2, "pop", 0.35)
ev(wt(16, "one") - 0.2, "beads", 0.45); ev(wt(17, "nineteen") - 0.3, "fill", 0.4); ev(L(18) - 0.1, "draw", 0.35); ev(L(19), "riser", 0.3)

# =========================================================== E  which drawer (20-27)
CB_X, CB_W = 200, 700
DR = {"phys": (314, 286), "gold": (608, 30), "money": (646, 248)}
def scene_drawers(ctx, t):
    t20, t21, t22, t23, t24, t25, t26, t27, t28 = (L(i) for i in range(20, 29))
    ctx.save(); cam(ctx, t, [(t20 - 0.3, 1.0, 960, 560), (t21, 1.0, 960, 560), (t22, 1.04, 900, 560), (t23, 1.0, 960, 540), (t24, 1.0, 960, 540),
                             (t25, 1.1, 800, 600), (t26, 1.0, 960, 600), (t27, 1.04, 900, 660), (t28, 1.0, 960, 560)], wob=0.4)
    ca = P(t, t20 + 0.6, t21)
    # cabinet body
    if ca > 0:
        steel_grad(ctx, CB_X - 20, 0, CB_X + CB_W + 20, 0, ca); rrect(ctx, CB_X - 24, 290, CB_W + 48, 624, 14); ctx.fill()
        ctx.set_source_rgba(*STEELIN[:3], ca); rrect(ctx, CB_X - 8, 304, CB_W + 16, 596, 8); ctx.fill()
        op = P(t, t21 - 0.2, t21 + 0.6, eo3) * (1 - 0.7 * P(t, t25 - 0.3, t25 + 0.2))
        og = P(t, wt(25, "gold") - 0.3, wt(25, "gold") + 0.4) * (1 - P(t, t26 - 0.2, t26 + 0.3))
        om = P(t, t26 - 0.2, t26 + 0.6, eo3)
        y, h = DR["money"]
        drawer(ctx, CB_X, y, CB_W, h, om * 0.55, ca, "MONEY", contents=money_items, hi=om * (1 - P(t, t28 - 0.4, t28)))
        y, h = DR["gold"]
        drawer(ctx, CB_X, y, CB_W, h, og * 0.6, ca, col=GOLD, hi=og, contents=lambda c, cx, tp, w, a: bangles(c, cx, tp - 14, 40, a))
        y, h = DR["phys"]
        drawer(ctx, CB_X, y, CB_W, h, op * 0.35, ca, "HOUSES, LAND, TOOLS", contents=phys_items, hi=op * (1 - P(t, t24, t24 + 0.5)))
        font(ctx, 18, "Bold"); text(ctx, "DRAWER SIZE = SHARE OF INCOME, 2024-25", CB_X + CB_W / 2, 950, A_(MUTED, ca), align="center", spacing=2)
    # right column: the numbers
    RX = 1380
    pa = P(t, t21 - 0.2, t21 + 0.3) * (1 - P(t, t25 - 0.4, t25))
    if pa > 0:
        font(ctx, 28, "Black"); text(ctx, "PHYSICAL SAVINGS", RX, 340, A_(WHITE, pa), align="center", spacing=3)
        font(ctx, 22, "Bold"); text(ctx, "THE BIGGEST DRAWER", RX, 380, A_(MUTED, pa), align="center", spacing=3)
        odometer(ctx, "₹13.6", RX, 540, 150, AMBER2, P(t, wt(22, "thirteen") - 0.3, wt(22, "thirteen") + 1.1))
        q = P(t, wt(22, "thirteen") + 0.2, wt(22, "thirteen") + 0.6)
        font(ctx, 22, "Bold"); text(ctx, "OUT OF EVERY ₹100 OF INCOME", RX, 600, A_(WHITE, pa * q), align="center", spacing=2)
        for k, (wd, lab) in enumerate((("houses", "HOUSES"), ("land", "LAND"), ("tools", "TOOLS AND MACHINES"))):
            cq = P(t, wt(22, wd) - 0.2, wt(22, wd) + 0.3)
            if cq > 0: chip(ctx, lab, RX - 250 + [0, 175, 410][k] + 60, 680, cq * pa, size=22, fill=0.2)
        ha = P(t, wt(23, "half") - 0.3, wt(23, "half") + 0.2)
        if ha > 0:
            bx, by, bw = RX - 300, 780, 600
            ctx.set_source_rgba(*SLATE[:3], ha * pa); rrect(ctx, bx, by, bw, 40, 12); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], ha * pa); rrect(ctx, bx, by, bw * 13.6 / 21.3 * P(t, wt(23, "half") - 0.2, wt(23, "half") + 0.6, eo5), 40, 12); ctx.fill()
            ctx.set_source_rgba(*WHITE[:3], 0.8 * ha * pa); ctx.set_line_width(3); ctx.move_to(bx + bw / 2, by - 10); ctx.line_to(bx + bw / 2, by + 50); ctx.stroke()
            font(ctx, 20, "Bold"); text(ctx, "13.6 OF THE 21.3 SAVED", bx, by + 80, A_(MUTED, ha * pa), spacing=2)
            if t > wt(23, "half"): stamp(ctx, "MORE THAN HALF", RX + 130, 900, t, wt(23, "half"), 34, AMBER, rot=-0.06)
    ba = P(t, t24 - 0.2, t24 + 0.3) * (1 - P(t, t25 - 0.4, t25))
    if ba > 0:
        dim(ctx, ba)
        bubble(ctx, 300, 480, 1320, 100, ba)
        kwords(ctx, "A house is not only a home. It is how many families save.", W / 2, 545, t, t24 - 0.1, 36, WHITE, weight="Black", hi={6, 7, 8}, alpha=ba)
    ga = P(t, t25 - 0.2, t25 + 0.3) * (1 - P(t, t26 - 0.3, t26))
    if ga > 0:
        font(ctx, 28, "Black"); text(ctx, "GOLD AND VALUABLES", RX, 420, A_(GOLD, ga), align="center", spacing=3)
        odometer(ctx, "₹0.7", RX, 580, 150, GOLD, P(t, wt(25, "zero") - 0.3, wt(25, "zero") + 1.0))
        font(ctx, 22, "Bold"); text(ctx, "OUT OF EVERY ₹100 OF INCOME", RX, 640, A_(WHITE, ga * P(t, wt(25, "zero"), wt(25, "zero") + 0.4)), align="center", spacing=2)
        chip(ctx, "SMALL IN THIS COUNT", RX, 740, P(t, wt(25, "small") - 0.2, wt(25, "small") + 0.3) * ga, col=GOLD, size=24)
        arrow(ctx, RX - 300, 600, CB_X + CB_W + 40, DR["gold"][0] + 15, ga * P(t, wt(25, "gold"), wt(25, "gold") + 0.5), GOLD, 4, 14, curve=0.2)
    ma = P(t, t26 - 0.2, t26 + 0.3) * (1 - P(t, t28 - 0.4, t28))
    if ma > 0:
        font(ctx, 28, "Black"); text(ctx, "MONEY SAVINGS", RX, 330, A_(WHITE, ma), align="center", spacing=3)
        font(ctx, 22, "Bold"); text(ctx, "BEFORE COUNTING LOANS", RX, 370, A_(SLIP, ma * P(t, t27 - 0.2, t27 + 0.3)), align="center", spacing=3)
        odometer(ctx, "₹11.8", RX, 530, 150, AMBER2, P(t, wt(27, "eleven") - 0.3, wt(27, "eleven") + 1.1))
        font(ctx, 22, "Bold"); text(ctx, "OUT OF EVERY ₹100 OF INCOME", RX, 590, A_(WHITE, ma * P(t, wt(27, "eleven"), wt(27, "eleven") + 0.4)), align="center", spacing=2)
        for k, (wd, lab) in enumerate((("bank", "BANK DEPOSITS"), ("insurance", "INSURANCE"), ("pension", "PENSION FUNDS"),
                                        ("small", "SMALL SAVINGS"), ("shares", "SHARES AND FUNDS"))):
            cq = P(t, wt(27, wd) - 0.2, wt(27, wd) + 0.3)
            if cq > 0: chip(ctx, lab, RX - 150 + (k % 2) * 300, 680 + (k // 2) * 64, cq * ma, size=22, fill=0.2)
    ctx.restore()
    q_heading(ctx, t, t20, t21 - 0.1, 2, "Which drawer")
    src_rbi(ctx, P(t, t21, t21 + 0.4) * (1 - P(t, t28 - 0.4, t28)))
ev(L(20) - 0.2, "whoosh", 0.3); ev(L(20) + 0.6, "thud", 0.35); ev(L(21) - 0.2, "drawer", 0.55)
ev(wt(22, "thirteen") - 0.3, "tick", 0.4); boom_at(wt(23, "half"), 0.3, 0.45); ev(wt(23, "half") - 0.1, "stamp", 0.45)
ev(L(24) - 0.1, "pop", 0.3); ev(wt(25, "gold") - 0.3, "drawer", 0.4); ev(wt(25, "zero") - 0.2, "jingle", 0.4)
ev(L(26) - 0.2, "drawer", 0.55); ev(wt(27, "eleven") - 0.3, "tick", 0.4)
for _w in ("bank", "insurance", "pension", "small", "shares"): ev(wt(27, _w) - 0.2, "pop", 0.3)

# =========================================================== F  the loan slip (28-35)
LOANS = [("HOMES", "homes"), ("VEHICLES", "vehicles"), ("PHONES", "phones"), ("PERSONAL NEEDS", "personal")]
def loan_icon(ctx, k, x, y, a, t):
    if k == 0: house_w(ctx, x, y + 50, 100, 1.0, WHITE, a, fillc=hexc("E8D7B9"), lw=5)
    elif k == 1:
        ctx.set_source_rgba(*hexc("5B8DEF")[:3], a); rrect(ctx, x - 60, y - 10, 120, 40, 12); ctx.fill(); rrect(ctx, x - 34, y - 36, 64, 34, 10); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a)
        for dx in (-34, 34): ctx.arc(x + dx, y + 32, 15, 0, 6.283); ctx.fill()
    elif k == 2:
        ctx.set_source_rgba(*INK[:3], a); rrect(ctx, x - 30, y - 50, 60, 104, 10); ctx.fill()
        ctx.set_source_rgba(*hexc("5B8DEF")[:3], a); rrect(ctx, x - 24, y - 42, 48, 84, 6); ctx.fill()
    else: rupee_note(ctx, x, y, 110, a, -0.08)

def scene_loan(ctx, t):
    t28, t29, t30, t31, t32, t33, t34, t35, t36 = (L(i) for i in range(28, 37))
    ctx.save(); cam(ctx, t, [(t28 - 0.3, 1.0, 960, 560), (t29, 1.0, 960, 540), (t30, 1.0, 960, 540), (t31, 1.04, 960, 500),
                             (t32, 1.0, 960, 540), (t33, 1.0, 960, 560), (t34, 1.03, 900, 560), (t35, 1.0, 960, 560), (t36, 1.02, 960, 560)], wob=0.4)
    sa = P(t, t28 - 0.2, t28 + 0.4, eback) * (1 - P(t, t32 - 0.4, t32))
    if sa > 0:
        sw = 0.18 * math.sin(t * 2.3) * (1 if t < t31 else 0.5)
        loan_tag(ctx, 960, 300, 260 * clamp(sa, 0, 1.1), 1.0, swing=sw, label="LOANS")
    la = P(t, t29 - 0.2, t29 + 0.3) * (1 - P(t, t31 - 0.4, t31))
    if la > 0:
        for k, (lab, wd) in enumerate(LOANS):
            q = P(t, wt(29, wd) - 0.3, wt(29, wd) + 0.3, eback)
            if q <= 0: continue
            x = 420 + k * 360; y = 760
            ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            loan_icon(ctx, k, x, y, la, t)
            font(ctx, 22, "Bold"); text(ctx, lab, x, y + 100, A_(WHITE, la), align="center", spacing=2)
            ctx.restore()
            if k == 0:
                hl = P(t, wt(30, "home") - 0.3, wt(30, "home") + 0.3)
                if hl > 0:
                    glow(ctx, x, y, 150, AMBER, 0.3 * hl * la)
                    drawer(ctx, 120, 420, 380, 110, 0.5 * P(t, wt(30, "fills") - 0.3, wt(30, "fills") + 0.4), la * hl, "PHYSICAL", contents=lambda c, cx, tp, w, a: house_w(c, cx, tp - 4, 60, 1.0, WHITE, a, fillc=hexc("E8D7B9"), lw=4))
                    arrow(ctx, x, y - 70, 330, 570, P(t, wt(30, "fills") - 0.4, wt(30, "fills") + 0.2) * la, AMBER, 5, 18, curve=0.25)
        ca = P(t, wt(30, "not") - 0.3, wt(30, "not") + 0.3)
        if ca > 0: chip(ctx, "A LOAN IS NOT BAD IN ITSELF", 1440, 470, ca * la, col=GREEN, size=26, tcol=WHITE)
    pa = P(t, t31 - 0.2, t31 + 0.3) * (1 - P(t, t32 - 0.4, t32))
    if pa > 0:
        bubble(ctx, 420, 600, 1080, 110, pa)
        kwords(ctx, "A promise to pay from future income", W / 2, 672, t, t31 + 0.1, 46, WHITE, weight="Black", hi={3, 5, 6}, alpha=pa)
        for k in range(12):
            q = P(t, wt(31, "future") - 0.2 + 0.06 * k, wt(31, "future") + 0.3 + 0.06 * k)
            x = 420 + k * 98
            ctx.set_source_rgba(*SLATE[:3], pa * q); rrect(ctx, x, 760, 82, 82, 10); ctx.fill()
            font(ctx, 18, "Bold"); text(ctx, "JFMAMJJASOND"[k], x + 41, 790, A_(MUTED, pa * q), align="center")
            u = clamp((t - wt(31, "future") - 0.6 - 0.08 * k) / 0.8)
            coin(ctx, x + 41, 825 - u * 90, 16, pa * q * (1 - u * 0.9), SLIP if u > 0 else AMBER2)
    # the subtraction
    ea = P(t, t32 - 0.2, t32 + 0.3)
    if ea > 0:
        x0, sc = 380, 92
        font(ctx, 28, "Black"); text(ctx, "NEW LOANS, 2024-25", W / 2, 260, A_(WHITE, ea * (1 - P(t, t33 - 0.3, t33))), align="center", spacing=3)
        odometer(ctx, "₹4.8", W / 2, 420, 150, SLIP, P(t, wt(32, "eight") - 0.4, wt(32, "eight") + 0.9))
        font(ctx, 22, "Bold"); text(ctx, "OUT OF EVERY ₹100 OF INCOME", W / 2, 480, A_(MUTED, ea * P(t, wt(32, "eight"), wt(32, "eight") + 0.4)), align="center", spacing=2)
        ba = P(t, t33 - 0.3, t33 + 0.3)
        if ba > 0:
            y1 = 620
            cut = P(t, wt(33, "away") - 0.2, wt(33, "away") + 0.7, eio)
            font(ctx, 22, "Bold"); text(ctx, "PUT INTO THE MONEY DRAWER: 11.8", x0, y1 - 26, A_(MUTED, ba), spacing=2)
            ctx.set_source_rgba(*AMBER[:3], ba); rrect(ctx, x0, y1, 7.0 * sc, 70, 12); ctx.fill()
            ctx.set_source_rgba(*SLIP[:3], ba * (1 - 0.6 * cut)); rrect(ctx, x0 + 7.0 * sc + 30 * cut, y1 + cut * 150, 4.8 * sc, 70, 12); ctx.fill()
            font(ctx, 30, "Black"); rtext(ctx, "-₹4.8 LOANS", x0 + 7.0 * sc + 30 * cut + 2.4 * sc, y1 + 48 + cut * 150, A_(WHITE, ba), align="center")
            na = P(t, wt(33, "net") - 0.3, wt(33, "net") + 0.3)
            if na > 0:
                font(ctx, 30, "Black"); text(ctx, "NET FINANCIAL SAVINGS", x0 + 3.5 * sc, y1 + 48, A_(INK, na), align="center", spacing=2)
        oa = P(t, t34 - 0.2, t34 + 0.3)
        if oa > 0:
            cx = 1560
            odometer(ctx, "₹7.0", cx, 660, 110, AMBER2, P(t, wt(34, "seven") - 0.3, wt(34, "seven") + 0.9))
            q = P(t, wt(34, "five") - 0.3, wt(34, "five") + 0.4)
            font(ctx, 22, "Bold"); text(ctx, "2024-25", cx, 710, A_(WHITE, oa), align="center", spacing=2)
            text(ctx, "UP FROM 5.2 IN 2022-23", cx, 750, A_(GREEN, q * oa), align="center", spacing=2)
        da = P(t, t35 - 0.2, t35 + 0.3)
        if da > 0:
            rows = (("PUT IN", "11.2", "11.8", "a little more", AMBER2), ("BORROWED", "6.0", "4.8", "less", SLIP))
            for k, (lab, a0, a1, note, col) in enumerate(rows):
                y = 940
                x = 520 + k * 760
                q = P(t, (wt(35, "borrowed") if k == 1 else wt(35, "putting")) - 0.4, (wt(35, "borrowed") if k == 1 else wt(35, "putting")) + 0.2)
                if q <= 0: continue
                ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85 * da * q); rrect(ctx, x - 330, y - 50, 660, 90, 45); ctx.fill()
                font(ctx, 26, "Black"); text(ctx, f"{lab}: {a0} TO {a1}", x - 290, y + 8, A_(col, da * q), spacing=2)
                font(ctx, 22, "Bold"); text(ctx, note.upper(), x + 300, y + 7, A_(WHITE, da * q), align="right", spacing=2)
    ctx.restore()
    q_heading(ctx, t, t28, t29 - 0.1, 3, "The loan slip")
    src_rbi(ctx, P(t, t32, t32 + 0.4) * (1 - P(t, t36 - 0.4, t36)))
ev(L(28) - 0.2, "paper", 0.45); ev(L(28) + 0.2, "swish", 0.3)
for _w in ("homes", "vehicles", "phones", "personal"): ev(wt(29, _w) - 0.3, "pop", 0.4)
ev(wt(30, "not") - 0.3, "ding", 0.3); ev(wt(30, "fills") - 0.3, "drawer", 0.45); ev(wt(31, "future") - 0.2, "clocktick", 0.35)
ev(wt(32, "eight") - 0.4, "tick", 0.4); ev(wt(33, "away") - 0.2, "snip", 0.5); boom_at(wt(33, "net") - 0.1, 0.3, 0.4)
ev(wt(34, "seven") - 0.3, "tick", 0.4); ev(wt(35, "borrowed") - 0.4, "pop", 0.35); ev(wt(35, "putting") - 0.4, "pop", 0.35)

# =========================================================== G  why it matters (36-43)
DRW = (110, 560, 360, 120)
BANK_X, SH_X = (760, 540), (760, 860)
DEST = [("SHOP", 1290, 340), ("FACTORY", 1530, 340), ("HOME BUYER", 1770, 340)]
BONDS = [("GOVT BOND", 1380, 820), ("COMPANY BOND", 1680, 820)]
def scene_flow(ctx, t):
    t36, t37, t38, t39, t40, t41, t42, t43, t44 = (L(i) for i in range(36, 45))
    ctx.save(); cam(ctx, t, [(t36 - 0.3, 1.0, 960, 540), (t37, 1.0, 960, 540), (t38, 0.97, 960, 560), (t39, 0.97, 960, 600),
                             (t40, 0.95, 960, 560), (t41, 0.97, 960, 560), (t42, 1.0, 960, 560), (t43, 1.04, 960, 560), (t44, 1.0, 960, 540)], wob=0.4)
    fa = P(t, t37 - 0.2, t37 + 0.3) * (1 - P(t, t42 - 0.4, t42))
    if fa > 0:
        x, y, w, h = DRW
        drawer(ctx, x, y, w, h, 0.6 * P(t, t37, t37 + 0.6, eo3), fa, "MONEY", contents=money_items, hi=0.5 + 0.5 * math.sin(t * 3))
        dp = P(t, wt(37, "still") - 0.3, wt(37, "still") + 0.3)
        ba = P(t, t38 - 0.2, t38 + 0.3)
        if ba > 0:
            bank(ctx, BANK_X[0], BANK_X[1] + 60, 150, fa * ba, open_=1.0)
            flow_dots(ctx, [(x + w, y + 80), (600, BANK_X[1] - 10)], t, fa * ba, 8)
            for k, (lab, dx, dy) in enumerate(DEST):
                q = P(t, wt(38, ["shopkeeper", "factory", "home"][k]) - 0.3, wt(38, ["shopkeeper", "factory", "home"][k]) + 0.3, eback)
                if q <= 0: continue
                if k == 0: shopfront(ctx, dx, dy + 60, 170, 130, hexc("E07B53"), fa * clamp(q), kind=0)
                elif k == 1: factory(ctx, dx, dy + 60, 60, fa * clamp(q), t, lit=0.6)
                else: house_w(ctx, dx, dy + 60, 130, 1.0, WHITE, fa * clamp(q), fillc=hexc("E8D7B9"), lw=5)
                font(ctx, 20, "Bold"); text(ctx, lab, dx, dy + 100, A_(WHITE, fa * clamp(q)), align="center", spacing=2)
                flow_dots(ctx, [(BANK_X[0] + 90, BANK_X[1] - 20), (dx - 40 + 0 * k, dy + 120)], t, fa * clamp(q), 6, seed=k)
        sa = P(t, t39 - 0.2, t39 + 0.3)
        if sa > 0:
            shield_icon(ctx, SH_X[0], SH_X[1], 120, fa * sa, col=GREEN)
            pension_slip(ctx, SH_X[0] + 110, SH_X[1] + 20, 90, fa * sa, 0.1)
            font(ctx, 20, "Bold"); text(ctx, "INSURANCE AND PENSION FUNDS", SH_X[0] + 40, SH_X[1] + 110, A_(WHITE, fa * sa), align="center", spacing=2)
            flow_dots(ctx, [(x + w, y + 100), (SH_X[0] - 80, SH_X[1])], t, fa * sa, 8, seed=3)
            for k, (lab, bx, by) in enumerate(BONDS):
                q = P(t, wt(39, ["government", "company"][k]) - 0.3, wt(39, ["government", "company"][k]) + 0.3, eback)
                if q <= 0: continue
                bond_paper(ctx, bx, by, 220 * clamp(q, 0, 1.1), fa)
                flow_dots(ctx, [(SH_X[0] + 140, SH_X[1]), (bx - 110, by)], t, fa * clamp(q), 6, seed=5 + k)
        pa = P(t, t40 - 0.2, t40 + 0.3) * (1 - P(t, t41 + 0.6, t41 + 1.0))
        if pa > 0:
            bubble(ctx, 260, 140, 1400, 90, pa)
            kwords(ctx, "Family money savings help pay for roads, factories and houses", W / 2, 200, t, t40 - 0.1, 36, WHITE, weight="Black", hi={6, 7, 8, 9}, alpha=pa)
            road_icon(ctx, 1500, 560, 140, pa, P(t, wt(40, "roads") - 0.2, wt(40, "roads") + 0.8))
        ea = P(t, t41 - 0.2, t41 + 0.3)
        if ea > 0: chip(ctx, "ECONOMISTS WATCH: NET FINANCIAL SAVINGS", W / 2, 190, ea, size=30, fill=0.3)
    # physical savings help too, but a house cannot be lent
    pa = P(t, t42 - 0.2, t42 + 0.4)
    if pa > 0:
        house_w(ctx, 640, 700, 300, P(t, t42, t42 + 0.9), WHITE, pa, fillc=hexc("E8D7B9"))
        tick_mark(ctx, 640, 790, 40, P(t, wt(42, "security") - 0.3, wt(42, "security") + 0.3))
        font(ctx, 24, "Bold"); text(ctx, "SECURITY FOR THE FAMILY", 640, 860, A_(WHITE, pa * P(t, wt(42, "security") - 0.3, wt(42, "security"))), align="center", spacing=2)
        ma = P(t, wt(42, "machine") - 0.3, wt(42, "machine") + 0.3)
        if ma > 0:
            sewing_machine(ctx, 1300, 700, 110, pa * ma, t, run=1.0)
            tick_mark(ctx, 1300, 790, 40, ma)
            font(ctx, 24, "Bold"); text(ctx, "A SMALL BUSINESS GROWS", 1300, 860, A_(WHITE, pa * ma), align="center", spacing=2)
        ha = P(t, t43 - 0.2, t43 + 0.3)
        if ha > 0:
            dim_a = ha * (1 - 0.0)
            u = P(t, wt(43, "lent") - 0.4, wt(43, "lent") + 0.9)
            bump = math.sin(u * math.pi) * 60
            arrow(ctx, 820, 520, 1300, 430, ha * P(t, wt(43, "lent") - 0.4, wt(43, "lent")), MUTED, 5, 18, curve=-0.2, dash=True)
            padlock(ctx, 640, 400 - bump * 0.2, 70, 0.0, ha, col=AMBER)
            cross_mark(ctx, 1300, 430, 40, P(t, wt(43, "lent"), wt(43, "lent") + 0.4))
            bubble(ctx, 360, 140, 1200, 90, ha)
            kwords(ctx, "A house cannot easily be lent to someone else", W / 2, 200, t, t43 - 0.1, 38, WHITE, weight="Black", hi={2, 3, 5}, alpha=ha)
    ctx.restore()
    if t < t37 + 0.3:
        a = 1 - P(t, t37 - 0.1, t37 + 0.3)
        headline(ctx, "Why does this matter", 470, t, t36 - 0.1, 76, WHITE, a=a)
        headline(ctx, "beyond the family?", 570, t, wt(36, "beyond") - 0.2, 76, AMBER2, a=a)
ev(L(36) - 0.2, "whoosh", 0.3); ev(L(37) - 0.1, "drawer", 0.5); ev(L(38) - 0.1, "coins", 0.45)
for _w in ("shopkeeper", "factory", "home"): ev(wt(38, _w) - 0.3, "pop", 0.35)
ev(L(39) - 0.1, "coins", 0.4); ev(wt(39, "government") - 0.3, "paper", 0.35); ev(wt(39, "company") - 0.3, "paper", 0.35)
ev(wt(40, "roads") - 0.2, "build", 0.4); ev(L(41) - 0.1, "ding", 0.35); ev(L(42) - 0.1, "whoosh", 0.3); ev(wt(42, "machine") - 0.3, "sew", 0.4)
ev(wt(43, "lent") - 0.1, "error", 0.3); ev(wt(43, "lent") + 0.1, "thud", 0.35)

# =========================================================== H  shares, not amounts (44-47)
def disc(ctx, cx, cy, r, share, a, col=AMBER, lab=None):
    ctx.set_source_rgba(*SLATE[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * share); ctx.close_path(); ctx.fill()
    if lab: font(ctx, int(max(16, r * 0.2)), "Black"); text(ctx, lab, cx + r * 0.38, cy - r * 0.42, A_(INK, a), align="center")

def scene_share(ctx, t):
    t44, t45, t46, t47, t48 = (L(i) for i in range(44, 49))
    ctx.save(); cam(ctx, t, [(t44 - 0.3, 1.04, 960, 540), (t45, 1.0, 960, 540), (t46, 1.0, 960, 560), (t47, 1.03, 960, 560), (t48, 1.0, 960, 560)], wob=0.4)
    if t < t45 + 0.3:
        headline(ctx, "One more thing to notice", 520, t, t44 - 0.1, 76, WHITE, hi={2}, a=1 - P(t, t45 - 0.2, t45 + 0.3))
    a = P(t, t45 - 0.2, t45 + 0.4)
    ra = P(t, t47 - 0.2, t47 + 0.3)
    if a > 0:
        a0 = a; a = a * (1 - 0.85 * ra)
        g = P(t, wt(46, "grow") - 0.3, wt(46, "grow") + 1.2, eio)
        r2 = mix(170, 290, g)
        disc(ctx, 560, 560, 170, 0.213, a, lab="21%")
        disc(ctx, 1360, 560, r2, 0.213, a * P(t, wt(46, "grow") - 0.4, wt(46, "grow")), lab="21%")
        font(ctx, 24, "Bold"); text(ctx, "INCOME NOW", 560, 800, A_(WHITE, a), align="center", spacing=3)
        text(ctx, "INCOME LATER, SAME SHARE", 1360, 560 + r2 + 50, A_(WHITE, a * P(t, wt(46, "grow"), wt(46, "grow") + 0.4)), align="center", spacing=3)
        ca = P(t, wt(45, "shares") - 0.2, wt(45, "shares") + 0.3)
        chip(ctx, "SHARES OF INCOME, NOT AMOUNTS", W / 2, 230, ca, size=30, fill=0.25)
        ma = P(t, wt(46, "more") - 0.2, wt(46, "more") + 0.3)
        if ma > 0: callout(ctx, t, wt(46, "more") - 0.2, 1360 + r2 * 0.4, 560 - r2 * 0.6, 1500, 190, "MORE RUPEES SAVED", GREEN, 28, t1=t47)
        example_tag(ctx, a * (1 - P(t, t47 - 0.3, t47)))
        if ra > 0:
            bubble(ctx, 360, 380, 1200, 360, ra)
            font(ctx, 26, "Bold"); text(ctx, "SHARE OF INCOME SAVED", W / 2, 450, A_(MUTED, ra), align="center", spacing=3)
            font(ctx, 110, "Black"); text(ctx, "19.7", 740, 600, A_(WHITE, ra * P(t, wt(47, "nineteen") - 0.3, wt(47, "nineteen"))), align="center")
            arrow(ctx, 870, 565, 1040, 565, P(t, wt(47, "twenty") - 0.6, wt(47, "twenty") - 0.2), GREEN, 7, 24)
            font(ctx, 110, "Black"); text(ctx, "21.3", 1180, 600, A_(AMBER2, ra * P(t, wt(47, "twenty") - 0.3, wt(47, "twenty"))), align="center")
            kwords(ctx, "a lot of extra money across the country", W / 2, 690, t, wt(47, "lot") - 0.2, 40, WHITE, weight="Black", hi={1, 2, 3, 4}, alpha=ra)
    ctx.restore()
ev(L(44) - 0.2, "pop", 0.35); ev(wt(45, "shares") - 0.2, "pop", 0.35); ev(wt(46, "grow") - 0.3, "fill", 0.45)
ev(wt(46, "more") - 0.2, "coins", 0.4); ev(L(47) - 0.1, "whoosh", 0.3); ev(wt(47, "twenty") - 0.5, "draw", 0.4); boom_at(wt(47, "lot") - 0.1, 0.25, 0.4)

# =========================================================== I  recap (48-52)
RECAP = [("₹21 SAVED", "out of every ₹100 of income", 49), ("MORE THAN HALF", "goes into houses, land and tools", 50),
         ("12 IN, 5 OUT", "about 7 left as net money savings", 51), ("THE MONEY DRAWER", "funds banks, insurers, pensions", 52)]
def scene_recap(ctx, t):
    t48 = L(48)
    ctx.save(); cam(ctx, t, [(t48 - 0.3, 1.04, 960, 540), (L(52), 1.0, 960, 540), (L(53), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t48 - 0.2, t48 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 300 + i * 440; y = 580
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 220, 400, 440, 1.0, r=24, accent=AMBER)
        if i == 0: hundred(ctx, x - 80, y - 190, 16, 1.0, lambda kk: AMBER if kk >= 79 else SLATE)
        elif i == 1: house_w(ctx, x, y - 40, 120, 1.0, WHITE, 1.0, fillc=hexc("E8D7B9"), lw=5)
        elif i == 2: loan_tag(ctx, x, y - 200, 110, 1.0, label="LOANS")
        else: bank(ctx, x, y - 30, 120, 1.0, open_=1.0)
        font(ctx, 30, "Black"); rtext(ctx, big, x, y + 50, A_(AMBER2, 1), align="center")
        font(ctx, 21, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 330: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): rtext(ctx, ln, x, y + 110 + j * 30, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (49, 50, 51, 52): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== J  take-away (53-55)
def newspaper(ctx, x, y, w, h, a, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.03)
    ctx.set_source_rgba(*hexc("EEF1F6")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.fill()
    font(ctx, 22, "Black"); text(ctx, "THE DAILY NEWS", 0, -h / 2 + 46, A_(INK, a), align="center", spacing=4)
    ctx.set_source_rgba(*INK[:3], a); ctx.rectangle(-w / 2 + 30, -h / 2 + 62, w - 60, 3); ctx.fill()
    font(ctx, 40, "Black"); text(ctx, "INDIANS SAVING MORE?", 0, -h / 2 + 130, A_(INK, a), align="center")
    font(ctx, 40, "Black"); text(ctx, "OR LESS?", 0, -h / 2 + 180, A_(INK, a), align="center")
    ctx.set_source_rgba(*hexc("AEB8C9")[:3], a)
    for k in range(5): rrect(ctx, -w / 2 + 40, -h / 2 + 220 + k * 26, (w - 80) * (0.95 - 0.12 * (k % 3)), 10, 5); ctx.fill()
    ctx.restore()

def scene_take(ctx, t):
    t53, t54, t55 = L(53), L(54), L(55)
    ctx.save(); cam(ctx, t, [(t53 - 0.5, 1.0, 960, 540), (t54, 1.03, 960, 540), (LE(55) + 1, 1.07, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t53 - 0.3, t53 + 0.3)), align="center", spacing=6)
    ha = P(t, t53 - 0.1, t53 + 0.3) * (1 - P(t, t54 - 0.4, t54))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t53, 84, WHITE, hi={1}, a=ha)
    na = P(t, t54 - 0.2, t54 + 0.4) * (1 - P(t, t55 - 0.3, t55 + 0.2))
    if na > 0:
        newspaper(ctx, 640, 600, 640, 460, na, t)
        qa = P(t, wt(54, "ask") - 0.2, wt(54, "ask") + 0.4)
        if qa > 0:
            headline(ctx, "Ask: which drawer?", 1380, 520, wt(54, "ask") - 0.1, 70, AMBER2, a=qa * na, x=1380) if False else kwords(ctx, "Ask: which drawer?", 1380, 520, t, wt(54, "ask") - 0.1, 70, WHITE, weight="Black", hi={1, 2}, alpha=qa * na)
            drawer(ctx, 1180, 600, 400, 110, 0.4 + 0.2 * math.sin(t * 2), qa * na, "?", contents=money_items)
    ra = P(t, t55 - 0.2, t55 + 0.3)
    if ra > 0:
        items = (("TOTAL SAVINGS", "total", AMBER2), ("MONEY SAVINGS", "money", AMBER2), ("AFTER LOANS", "after", SLIP))
        for k, (lab, wd, col) in enumerate(items):
            q = P(t, wt(55, wd) - 0.3, wt(55, wd) + 0.3, eback)
            if q <= 0: continue
            x = 480 + k * 480; y = 620
            ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 200, y - 200, 400, 360, ra, r=24, accent=col)
            font(ctx, 28, "Black"); text(ctx, lab, x, y - 130, A_(col, ra), align="center", spacing=2)
            dir_ = [1, -1, 0][k]
            ang = -0.9 * dir_
            ctx.save(); ctx.translate(x, y + 20); ctx.rotate(ang)
            arrow(ctx, -90, 0, 90, 0, P(t, wt(55, "different") - 0.3, wt(55, "different") + 0.4), [GREEN, SLIP, MUTED][k], 10, 30)
            ctx.restore()
            font(ctx, 22, "Bold"); text(ctx, "A DIFFERENT STORY", x, y + 130, A_(WHITE, ra * P(t, wt(55, "story") - 0.5, wt(55, "story"))), align="center", spacing=2)
            ctx.restore()
        example_tag(ctx, ra * P(t, wt(55, "different") - 0.3, wt(55, "different")))
    ctx.restore()
ev(L(53) - 0.3, "riser", 0.4); ev(L(54) - 0.1, "paper", 0.45); ev(wt(54, "ask") - 0.2, "drawer", 0.45)
for _w in ("total", "money", "after"): ev(wt(55, _w) - 0.3, "pop", 0.4)
ev(wt(55, "different") - 0.3, "whoosh", 0.35); ev(LE(55), "chime", 0.35)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(55) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Reserve Bank of India, Annual Report 2025-26. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(55) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(55) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.3, scene_alm, "drawer", 0.9), (L(11) - 0.3, scene_q, "cut", 0.18),
    (L(13) - 0.3, scene_much, "iris", 0.6), (L(20) - 0.3, scene_drawers, "drawer", 0.9),
    (L(28) - 0.3, scene_loan, "whip", 0.34), (L(36) - 0.3, scene_flow, "drawer", 0.9),
    (L(44) - 0.3, scene_share, "focus", 0.6), (L(48) - 0.4, scene_recap, "wipe", 0.55),
    (L(53) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The steel almirah"), (L(11), "Three questions"), (L(13), "How much families save"),
            (L(20), "Which drawer gets the most"), (L(28), "The loan slip"), (L(36), "Why it matters beyond the family"),
            (L(44), "Shares, not amounts"), (L(48), "Recap"), (L(53), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(55) + 0.5, DUR + 1)]
QSPAN = [(L(13), L(20)), (L(20), L(28)), (L(28), L(36))]
QLAB = ("HOW MUCH", "WHICH DRAWER", "LOANS")
TRACK_END = L(36)
TRACK_HIDE = [(L(13) - 0.3, L(14) + 0.6), (L(20) - 0.3, L(21)), (L(24) - 0.4, L(25)), (L(28) - 0.3, L(29))]
LEAKS = [L(4) - 0.3, L(20) - 0.3, L(44) - 0.3, L(48) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(48), L(48) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [wt(0, "twenty"), wt(16, "one"), wt(22, "thirteen"), wt(27, "eleven"), wt(32, "eight"), wt(34, "seven")]
AUD = dict(drops=[L(3) - 0.4, wt(16, "one") - 0.5, wt(23, "half") - 0.4, wt(33, "net") - 0.4, wt(43, "lent") - 0.4],
           progB=[(L(28), L(44))], progC=L(48), intro=L(4),
           beat=[(L(13) + 0.4, L(16) - 0.4), (L(20) + 0.4, L(23) - 0.4), (L(28) + 0.4, L(32) - 0.4), (L(37), L(41) - 0.4)],
           bass0=L(4) + 0.4, take=L(53),
           arp=[(L(4) + 0.4, L(8) - 0.6), (L(26) + 0.3, L(28) - 0.4), (L(44), L(47) - 0.6), (LE(55) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(49) + 0.2], outro=LE(55) + 0.9)
