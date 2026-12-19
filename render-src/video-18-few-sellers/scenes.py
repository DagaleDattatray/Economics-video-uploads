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
from obj8 import plane, calendar_page
from obj10 import shield_icon
from objects import world_map, proj
from obj18 import *
from obj18 import _r

def src_trai(ctx, a): src_tag(ctx, "Source: TRAI, Telecom Subscription Data, October 2026", a)
def src_dgca(ctx, a): src_tag(ctx, "Source: DGCA monthly domestic traffic, October 2026, as reported by news agencies", a)
def src_dgca2(ctx, a): src_tag(ctx, "Source: DGCA order, December 2025, as reported by All India Radio News", a)
def src_cci(ctx, a): src_tag(ctx, "Source: Government reply in Parliament on CCI cases in 2025, as reported", a)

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

def share_stalls(ctx, t, x0, x1, base, items, a, t_in, hi=None, h=240):
    """stalls whose widths are their share of customers. items = [(name, share, col, t_show, sub)]"""
    tot = sum(v for _, v, _, _, _ in items); gap = 14
    ww = (x1 - x0 - gap * (len(items) - 1))
    x = x0
    for k, (name, v, col, ts, sub) in enumerate(items):
        w = ww * v / tot
        q = P(t, ts - 0.3, ts + 0.5, eo5)
        if q > 0:
            lit = 1.0 if (hi and k in hi) else 0.0
            ctx.save(); ctx.translate(x + w / 2, base); SCy(ctx, clamp(q, 0, 1.06)); ctx.translate(-(x + w / 2), -base)
            tea_stall(ctx, x + w / 2, base, w, col, a, t, label=name if w > 90 else None, sub=None, lit=lit * a, h=h, k=k, lab_size=24 if w > 160 else 18)
            ctx.restore()
            crowd(ctx, x + 10, x + w - 10, base + 26, max(1, int(v / 2.2)), a * clamp(q), t, seed=k)
            if sub:
                font(ctx, 54 if w > 120 else 34, "Black"); text(ctx, sub, x + w / 2, base - h - (78 if w > 90 else 52), A_(mixc(col, WHITE, 0.35), a * clamp(q)), align="center")
            if w <= 90 and name:
                font(ctx, 16, "Bold"); text(ctx, name, x + w / 2, base - h - 16, A_(WHITE, a * clamp(q)), align="center")
        x += w + gap

# =========================================================== A  hook (0-3)
TEL = [("JIO", 39.34, JIO), ("AIRTEL", 38.05, AIRTEL), ("VI", 15.35, VI), ("BSNL", 7.26, BSNL)]
def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 520), (t1 - 0.3, 1.0, 960, 540), (t2, 1.0, 960, 540), (t3, 1.03, 960, 540), (t4, 1.0, 960, 540)], wob=0.4)
    a0 = P(t, 0, 0.6) * (1 - P(t, t2 - 0.4, t2))
    if a0 > 0:
        mobile_tower(ctx, 300, 900, 520, a0, t)
        odometer(ctx, "131", 1110, 330, 180, AMBER2, P(t, W_(0, "hundred") - 0.6, W_(0, "thirty") + 0.6))
        font(ctx, 44, "Black"); text(ctx, "CRORE MOBILE CONNECTIONS", 1110, 400, A_(WHITE, a0 * P(t, W_(0, "crore") - 0.3, W_(0, "crore"))), align="center", spacing=3)
        q = P(t, W_(0, "four") - 0.4, W_(0, "four") + 0.2)
        if q > 0:
            share_stalls(ctx, t, 520, 1780, 880, [(n, v, c, W_(0, "four") - 0.2 + 0.12 * k, None) for k, (n, v, c) in enumerate(TEL)], a0, 0,
                         hi=(0, 1) if t > W_(1, "two") - 0.2 else None, h=220)
        r = P(t, W_(1, "seventy") - 0.4, W_(1, "seventy") + 0.4)
        if r > 0:
            ctx.set_source_rgba(*AMBER[:3], a0 * r); ctx.set_line_width(6)
            xr = 520 + (1780 - 520 - 42) * (39.34 + 38.05) / 100 + 14
            xm = (520 + xr) / 2
            ctx.move_to(520, 640); ctx.line_to(520, 620); ctx.line_to(xr, 620); ctx.line_to(xr, 640); ctx.stroke()
            bubble(ctx, xm - 230, 470, 460, 130, a0 * r)
            odometer(ctx, "77", xm - 100, 565, 96, AMBER2, P(t, W_(1, "seventy") - 0.4, W_(1, "seventy") + 0.8))
            font(ctx, 22, "Bold"); text(ctx, "OUT OF 100", xm + 90, 525, A_(WHITE, a0 * r), align="center", spacing=2)
            text(ctx, "TWO BIGGEST", xm + 90, 557, A_(AMBER2, a0 * r), align="center", spacing=2)
    pa = P(t, t2 - 0.3, t2 + 0.3) * (1 - 0.85 * P(t, t3 - 0.3, t3))
    if pa > 0:
        u = P(t, t2 - 0.3, t3 + 0.5, eio)
        plane(ctx, mix(150, 760, u), mix(700, 470, u), 150, pa, rot=-0.25 * (1 - u), col=hexc("DCE4F0"))
        odometer(ctx, "66", 1320, 520, 200, AMBER2, P(t, W_(2, "sixty") - 0.4, W_(2, "sixty") + 0.8))
        font(ctx, 28, "Black"); text(ctx, "OUT OF 100 DOMESTIC", 1320, 590, A_(WHITE, pa * P(t, W_(2, "sixty"), W_(2, "sixty") + 0.3)), align="center", spacing=3)
        text(ctx, "PASSENGERS, ONE AIRLINE", 1320, 630, A_(WHITE, pa * P(t, W_(2, "sixty"), W_(2, "sixty") + 0.3)), align="center", spacing=3)
    ctx.restore()
    if t > t3 - 0.3:
        a = 1 - P(t, t4 - 0.4, t4)
        dim(ctx, P(t, t3 - 0.3, t3) * a)
        bubble(ctx, 190, 460, 1540, 150, P(t, t3 - 0.3, t3) * a)
        headline(ctx, "What happens when a market has only a few sellers?", 555, t, t3 - 0.1, 54, WHITE, hi={7, 8, 9}, a=a)
    src_trai(ctx, P(t, 0.8, 1.3) * (1 - P(t, t2 - 0.3, t2)))
    src_dgca(ctx, P(t, t2, t2 + 0.4) * (1 - P(t, t3 - 0.4, t3)))
ev(0.1, "riser", 0.3); ev(0.4, "signal", 0.3); ev(W_(0, "hundred") - 0.6, "tick", 0.4); ev(W_(0, "four") - 0.3, "pop", 0.4)
ev(W_(1, "seventy") - 0.4, "chime", 0.35); ev(L(2) - 0.3, "jet", 0.45); ev(W_(2, "sixty") - 0.4, "tick", 0.35); boom_at(L(3) - 0.1, 0.3, 0.4)

# =========================================================== B  the platform (4-11)
PL_X0, PL_X1, PL_Y = 80, 1840, 760
def six_stalls(ctx, t, a, t0, price_t=None, walk_t=None):
    for k in range(6):
        x = 250 + k * 284
        q = P(t, t0 + 0.12 * k, t0 + 0.12 * k + 0.4, eback)
        if q <= 0: continue
        ctx.save(); ctx.translate(x, PL_Y); SCy(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -PL_Y)
        tea_stall(ctx, x, PL_Y, 220, STALL_COLS[k], a, t, k=k, h=250)
        ctx.restore()
        pr = "₹30" if k == 1 else "₹10"
        if price_t is not None:
            price_board(ctx, x, PL_Y - 320, 40, pr, a * P(t, price_t - 0.3 + 0.05 * k, price_t + 0.05 * k), col=CORAL if k == 1 else WHITE,
                        strike=P(t, walk_t - 0.2, walk_t + 0.2) if (k == 1 and walk_t) else 0)

def scene_platform(ctx, t):
    t4, t5, t6, t7, t8, t9, t10, t11, t12 = (L(i) for i in range(4, 13))
    # three platforms stacked; the camera travels between them
    ctx.save()
    cam(ctx, t, [(t4 - 0.4, 1.12, 960, 640), (t5, 1.0, 960, 560), (t6, 1.04, 760, 580), (t7 - 0.3, 1.0, 960, 560), (t7 + 0.5, 1.0, 960, 1660),
                 (t8 + 0.5, 1.04, 960, 1660), (t9 - 0.3, 1.0, 960, 1660), (t9 + 0.4, 1.0, 960, 560), (t10 - 0.3, 1.0, 960, 560), (t10 + 0.4, 1.0, 960, 1660),
                 (t11 - 0.3, 1.0, 960, 1660), (t11 + 0.5, 1.0, 960, 2760), (t12, 1.0, 960, 2760)], wob=0.4)
    # platform 1: six stalls
    platform(ctx, PL_X0, PL_X1, PL_Y, 1.0, t=t)
    six_stalls(ctx, t, 1.0, t5 - 0.2, price_t=W_(6, "charges"), walk_t=W_(6, "walk"))
    u = P(t, W_(6, "walk") - 0.1, LE(6) + 0.3, eio)
    if t > L(6):
        walker(ctx, mix(534 + 60, 818 - 70, u) if u > 0 else 534 + 60, PL_Y + 36, 44, 1.0, t, face=1, carry=u >= 1)
    if t5 - 0.3 < t < t7 + 0.8 or t9 - 0.5 < t < t10 + 0.6:
        platform_sign(ctx, 960, 230, "PLATFORM 1", P(t, t4, t4 + 0.4), sub="SIX STALLS")
    la = P(t, t9 + 0.1, t9 + 0.5)
    if la > 0:
        bubble(ctx, 560, 900, 800, 96, la); font(ctx, 40, "Black"); text(ctx, "COMPETITIVE MARKET", 960, 962, A_(AMBER2, la), align="center", spacing=4)
    # platform 2: one stall
    ox = 1100
    ctx.save(); ctx.translate(0, ox)
    platform(ctx, PL_X0, PL_X1, PL_Y, 1.0, t=t)
    platform_sign(ctx, 960, 230, "PLATFORM 2", 1.0, sub="ONE STALL")
    sh = P(t, W_(8, "closes") - 0.3, W_(8, "closes") + 0.7, eio)
    tea_stall(ctx, 1240, PL_Y, 300, hexc("E07B53"), 1.0, t, shut=sh, h=280)
    price_board(ctx, 1240, PL_Y - 360, 46, "₹40", P(t, W_(8, "price") - 0.3, W_(8, "price")), col=CORAL)
    qn = int(14 * P(t, W_(8, "queue") - 0.4, W_(8, "queue") + 0.8))
    for k in range(qn):
        figure(ctx, 1040 - k * 64, PL_Y + 40, 34, hexc("C9D3E6") if k % 2 else hexc("A9B6CF"), 1.0, female=k % 3 == 1, bob=math.sin(t * 2 + k) * 1.5)
    ca = P(t, W_(8, "closes") + 0.4, W_(8, "closes") + 0.8)
    if ca > 0:
        stamp(ctx, "NO TEA AT ALL", 1240, 640, t, W_(8, "closes") + 0.4, 50, CORAL, rot=-0.06)
    la = P(t, t10 + 0.1, t10 + 0.5)
    if la > 0:
        bubble(ctx, 460, 900, 1000, 96, la); font(ctx, 40, "Black"); text(ctx, "MONOPOLY = ONE SELLER", 960, 962, A_(AMBER2, la), align="center", spacing=4)
    ctx.restore()
    # platform 3: a few big stalls
    ctx.save(); ctx.translate(0, 2200)
    platform(ctx, PL_X0, PL_X1, PL_Y, 1.0, t=t)
    platform_sign(ctx, 960, 230, "PLATFORM 3", 1.0, sub="A FEW BIG STALLS")
    for k, (x, w, c) in enumerate(((420, 460, hexc("5B8DEF")), (980, 420, hexc("E6B84A")), (1480, 380, hexc("9C6ADE")))):
        q = P(t, t11 + 0.1 + 0.15 * k, t11 + 0.5 + 0.15 * k, eback)
        if q <= 0: continue
        ctx.save(); ctx.translate(x, PL_Y); SCy(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -PL_Y)
        tea_stall(ctx, x, PL_Y, w, c, 1.0, t, k=k, h=290); ctx.restore()
        crowd(ctx, x - w / 2 + 20, x + w / 2 - 20, PL_Y + 26, 8, clamp(q), t, seed=k + 3)
    la = P(t, W_(11, "oligopoly") - 0.2, W_(11, "oligopoly") + 0.3)
    if la > 0:
        bubble(ctx, 410, 900, 1100, 96, la); font(ctx, 40, "Black"); text(ctx, "OLIGOPOLY = A FEW SELLERS", 960, 962, A_(AMBER2, la), align="center", spacing=4)
    ctx.restore()
    ctx.restore()
    example_tag(ctx, P(t, t5, t5 + 0.4) * (1 - P(t, t12 - 0.4, t12)))
ev(L(4) + 0.2, "bell", 0.35); ev(L(5) - 0.2, "chatter", 0.25)
for _k in range(6): ev(L(5) - 0.2 + 0.12 * _k, "pop", 0.25)
ev(W_(6, "walk") - 0.2, "steps", 0.35); ev(LE(6) + 0.2, "clink", 0.4)
ev(L(7) - 0.2, "whoosh", 0.35); ev(W_(8, "queue") - 0.3, "chatter", 0.25); ev(W_(8, "closes") - 0.3, "rattle", 0.5); ev(W_(8, "closes") + 0.4, "stamp", 0.45)
ev(L(9) - 0.2, "whoosh", 0.3); ev(L(9) + 0.2, "ding", 0.3); ev(L(10) - 0.2, "whoosh", 0.3); ev(L(10) + 0.2, "ding", 0.3)
ev(L(11) - 0.2, "whoosh", 0.3); ev(W_(11, "oligopoly") - 0.2, "ding", 0.35)

# =========================================================== C  three questions (12-13)
def scene_q(ctx, t):
    t12, t13 = L(12), L(13)
    ctx.save(); cam(ctx, t, [(t12 - 0.3, 1.04, 960, 540), (L(14), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 240, t, t12 - 0.1, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW MANY STALLS?", "many"), ("WHY SO FEW?", "why"), ("WHY DOES IT MATTER?", "matter"))):
        q = P(t, W_(13, w_) - 0.3, W_(13, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            for j in range(3): tea_stall(ctx, x - 130 + j * 130, y + 90, 110, STALL_COLS[j], 1.0, t, h=150, k=j)
        elif k == 1:
            price_board(ctx, x - 70, y - 20, 70, "₹₹₹", 1.0, col=AMBER2); mobile_tower(ctx, x + 110, y + 100, 220, 1.0, t)
        else:
            ctx.save(); ctx.translate(x, y); ctx.translate(-x, -y)
            tea_stall(ctx, x, y + 90, 200, hexc("E07B53"), 1.0, t, h=200)
            crowd(ctx, x - 150, x + 150, y + 110, 7, 1.0, t, seed=9)
            ctx.restore()
        font(ctx, 28, "Black"); text(ctx, lab, x, y + 200, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("many", "why", "matter"): ev(W_(13, _w) - 0.3, "pop", 0.5)

# =========================================================== D  how many stalls (14-25)
AIR = [("INDIGO", 66.2, INDIGO), ("AIR INDIA GROUP", 24.5, AIRINDIA), ("AKASA", 6.7, AKASA), ("OTHERS", 2.6, OTHERC)]
def scene_many(ctx, t):
    t14, t15, t16, t17, t18, t19, t20, t21, t22, t23, t24, t25, t26 = (L(i) for i in range(14, 27))
    ctx.save(); cam(ctx, t, [(t14 - 0.3, 1.0, 960, 540), (t15, 1.03, 960, 540), (t16, 1.0, 960, 540), (t17, 1.0, 960, 560), (t19, 1.03, 960, 560), (t20, 1.0, 960, 560),
                             (t21, 1.0, 960, 560), (t22, 1.02, 960, 560), (t24, 1.03, 900, 580), (t25, 1.0, 960, 540), (t26, 1.0, 960, 540)], wob=0.4)
    # mobile phones
    ma = P(t, t15 - 0.2, t15 + 0.4) * (1 - P(t, t20 - 0.3, t20))
    if ma > 0:
        mobile_tower(ctx, 200, 640, 300, ma * (1 - P(t, t17 - 0.5, t17)), t)
        pha = P(t, t15, t15 + 0.4) * (1 - P(t, t16 - 0.3, t16))
        for k in range(7):
            q = P(t, t15 + 0.1 * k, t15 + 0.35 + 0.1 * k, eback)
            if q <= 0 or pha <= 0: continue
            x = 560 + k * 160; y = 560 + math.sin(t * 2 + k) * 6
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            ctx.set_source_rgba(*SLATE[:3], pha); rrect(ctx, x - 50, y - 95, 100, 190, 16); ctx.fill()
            ctx.set_source_rgba(*mixc(INK, AMBER, 0.15 * (k % 3))[:3], pha); rrect(ctx, x - 42, y - 80, 84, 150, 8); ctx.fill()
            for j in range(3):
                ctx.set_source_rgba(*AMBER[:3], pha * (0.4 + 0.6 * ((int(t * 3) + j + k) % 3 == 0)))
                ctx.rectangle(x - 20 + j * 14, y - 60 - j * 8, 9, 14 + j * 8); ctx.fill()
            ctx.restore()
        da = P(t, t16 - 0.2, t16 + 0.4) * (1 - P(t, t17 - 0.4, t17))
        if da > 0:
            doc_card(ctx, 420, 300, da, ["Telecom Regulatory", "Authority of India"], "Subscription data, October 2026", 6)
            odometer(ctx, "131", 1320, 560, 170, AMBER2, P(t, W_(16, "hundred") - 0.5, W_(16, "thirty") + 0.6))
            font(ctx, 34, "Black"); text(ctx, "CRORE WIRELESS CONNECTIONS", 1320, 630, A_(WHITE, da * P(t, W_(16, "crore") - 0.3, W_(16, "crore"))), align="center", spacing=2)
        sa = P(t, t17 - 0.3, t17 + 0.3)
        if sa > 0:
            platform(ctx, 140, 1780, 760, ma, roof=False, t=t)
            items = [("JIO", 39.34, JIO, W_(17, "jio"), "39"), ("AIRTEL", 38.05, AIRTEL, W_(17, "airtel"), "38"),
                     ("VI", 15.35, VI, W_(18, "vodafone"), "15"), ("BSNL", 7.26, BSNL, W_(18, "b", 0, 0.7), "7")]
            share_stalls(ctx, t, 240, 1680, 760, items, ma, 0, hi=(0, 1) if t > t19 - 0.2 else None, h=260)
            ra = P(t, t19 - 0.2, t19 + 0.4)
            font(ctx, 22, "Bold"); text(ctx, "STALL WIDTH = SHARE OF CONNECTIONS", 960, 300, A_(MUTED, ma * sa * (1 - ra)), align="center", spacing=3)
            if ra > 0:
                xr = 240 + (1680 - 240 - 42) * (39.34 + 38.05) / 100 + 14
                ctx.set_source_rgba(*AMBER[:3], ra * ma); ctx.set_line_width(6)
                ctx.move_to(240, 400); ctx.line_to(240, 380); ctx.line_to(xr, 380); ctx.line_to(xr, 400); ctx.stroke()
                bubble(ctx, (240 + xr) / 2 - 330, 235, 660, 120, ra * ma)
                font(ctx, 36, "Black"); text(ctx, "MORE THAN 3 OUT OF 4", (240 + xr) / 2, 290, A_(AMBER2, ra * ma), align="center", spacing=2)
                font(ctx, 22, "Bold"); text(ctx, "CUSTOMERS, AT TWO STALLS", (240 + xr) / 2, 328, A_(WHITE, ra * ma), align="center", spacing=2)
    # broadband
    ba = P(t, t20 - 0.3, t20 + 0.3) * (1 - P(t, t21 - 0.3, t21))
    if ba > 0:
        font(ctx, 26, "Black"); text(ctx, "HOME BROADBAND", 960, 260, A_(WHITE, ba), align="center", spacing=4)
        x0, x1, y = 260, 1660, 520
        u = P(t, t20, t20 + 1.2, eo5)
        ctx.set_source_rgba(*AMBER[:3], ba); rrect(ctx, x0, y, (x1 - x0) * 0.986 * u, 110, 18); ctx.fill()
        ctx.set_source_rgba(*SLATE[:3], ba); rrect(ctx, x0 + (x1 - x0) * 0.986 * u + 6, y, (x1 - x0) * 0.014, 110, 6); ctx.fill()
        for k in range(1, 5):
            xx = x0 + (x1 - x0) * 0.986 * u * k / 5
            ctx.set_source_rgba(0.03, 0.05, 0.1, ba); ctx.rectangle(xx - 3, y, 6, 110); ctx.fill()
        font(ctx, 30, "Black"); text(ctx, "TOP FIVE COMPANIES: ABOUT 99 OUT OF 100", (x0 + x1) / 2, y + 190, A_(AMBER2, ba * P(t, W_(20, "ninety") - 0.3, W_(20, "ninety"))), align="center", spacing=2)
        font(ctx, 22, "Bold"); text(ctx, "EVERYONE ELSE", x1 - 20, y - 24, A_(MUTED, ba * u), align="right", spacing=2)
        arrow(ctx, x1 - 40, y - 14, x1 - 10, y + 6, ba * u, MUTED, 3, 10)
    # flying
    fa = P(t, t21 - 0.3, t21 + 0.3) * (1 - P(t, t25 - 0.3, t25))
    if fa > 0:
        u = P(t, t21 - 0.3, t22, eio)
        plane(ctx, mix(-200, 1700, u), mix(420, 250, u), 90, fa * (1 - u), rot=-0.12)
        platform(ctx, 140, 1780, 780, fa, roof=False, t=t)
        items = [("INDIGO", 66.2, INDIGO, min(W_(22, "indigo"), L(22) + 0.6), "66"), ("AIR INDIA GROUP", 24.5, AIRINDIA, W_(23, "air"), "25"),
                 ("AKASA", 6.7, AKASA, W_(23, "akasa"), "7"), ("OTHERS", 2.6, OTHERC, W_(23, "akasa") + 0.4, None)]
        share_stalls(ctx, t, 240, 1680, 780, items, fa, 0, hi=(0,) if t > t24 - 0.2 else None, h=280)
        la = P(t, t24 - 0.2, t24 + 0.4)
        font(ctx, 22, "Bold"); text(ctx, "STALL WIDTH = SHARE OF DOMESTIC PASSENGERS, OCTOBER 2026", 960, 300, A_(MUTED, fa * P(t, L(22), L(22) + 0.4) * (1 - la)), align="center", spacing=2)
        if la > 0: stamp(ctx, "ONE VERY LARGE STALL", 740, 330, t, t24 - 0.1, 46, AMBER, rot=-0.04)
    # not the only examples
    wa = P(t, t25 - 0.3, t25 + 0.4)
    if wa > 0:
        world_map(ctx, {}, wa * 0.6, 160, 230, 1600)
        for k, (lon, lat) in enumerate(((-100, 40), (10, 50), (105, 35), (78, 22), (-50, -12), (135, -25), (25, -28), (139, 36))):
            x, y = proj(lon, lat, 160, 230, 1600)
            q = P(t, t25 + 0.2 + 0.15 * k, t25 + 0.5 + 0.15 * k, eback)
            if q > 0:
                ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1) * 0.35); ctx.translate(-x, -y)
                tea_stall(ctx, x, y, 200, STALL_COLS[k % 6], wa, t, h=200, k=k); ctx.restore()
        font(ctx, 28, "Black"); text(ctx, "A HANDFUL OF BIG SELLERS IN MANY MARKETS", 960, 930, A_(WHITE, wa * P(t, W_(25, "many") - 0.3, W_(25, "many"))), align="center", spacing=2)
    ctx.restore()
    q_heading(ctx, t, t14, t15 - 0.05, 1, "How many stalls")
    src_trai(ctx, P(t, t16, t16 + 0.4) * (1 - P(t, t21 - 0.4, t21)))
    src_dgca(ctx, P(t, t22, t22 + 0.4) * (1 - P(t, t25 - 0.4, t25)))
ev(L(14) - 0.2, "whoosh", 0.3); ev(L(15) - 0.1, "signal", 0.35); ev(L(16) - 0.1, "paper", 0.4); ev(W_(16, "hundred") - 0.5, "tick", 0.4)
ev(L(17) - 0.2, "whoosh", 0.3); ev(W_(17, "jio") - 0.3, "pop", 0.35); ev(W_(17, "airtel") - 0.3, "pop", 0.35); ev(W_(18, "vodafone") - 0.3, "pop", 0.3); ev(W_(18, "b", 0, 0.7) - 0.3, "pop", 0.3)
ev(L(19) - 0.2, "draw", 0.35); boom_at(L(19) + 0.3, 0.2, 0.3); ev(L(20) - 0.2, "fill", 0.4); ev(W_(20, "ninety") - 0.3, "chime", 0.3)
ev(L(21) - 0.3, "jet", 0.45); ev(W_(22, "indigo") - 0.3, "pop", 0.4); ev(W_(23, "air") - 0.3, "pop", 0.3); ev(W_(23, "akasa") - 0.3, "pop", 0.3)
ev(L(24) - 0.1, "stamp", 0.45); ev(L(25) - 0.2, "whoosh", 0.3)
for _k in range(8): ev(L(25) + 0.2 + 0.15 * _k, "pop", 0.2)

# =========================================================== E  why so few (26-33)
def scene_few(ctx, t):
    t26, t27, t28, t29, t30, t31, t32, t33, t34 = (L(i) for i in range(26, 35))
    ctx.save(); cam(ctx, t, [(t26 - 0.4, 1.0, 960, 540), (t27, 1.0, 960, 560), (t28, 1.0, 960, 560), (t29, 1.03, 960, 600), (t30, 1.0, 960, 560),
                             (t31, 1.0, 960, 560), (t32, 1.0, 960, 560), (t33, 1.02, 960, 560), (t34, 1.0, 960, 540)], wob=0.4)
    # cost before the first cup
    ca = P(t, t27 - 0.2, t27 + 0.4) * (1 - P(t, t29 - 0.3, t29))
    if ca > 0:
        platform(ctx, 100, 1820, 800, ca, roof=False, t=t)
        tea_stall(ctx, 520, 800, 300, hexc("E07B53"), ca * 0.6, t, steam=0, h=280, shut=0.95)
        n = int(18 * P(t, t27 + 0.2, LE(27), eio))
        coin_stack_cost(ctx, 900, 790, n, ca)
        font(ctx, 36, "Black"); text(ctx, "MONEY NEEDED", 900, 380, A_(WHITE, ca), align="center", spacing=3)
        text(ctx, "BEFORE THE FIRST CUP", 900, 428, A_(AMBER2, ca), align="center", spacing=3)
        ia = P(t, t28 - 0.2, t28 + 0.3)
        if ia > 0:
            # telecom kit
            aa = P(t, W_(28, "airline") - 0.3, W_(28, "airline"))
            ib = ia * (1 - aa)
            if ib > 0:
                mobile_tower(ctx, 1230, 760, 280, ib * P(t, W_(28, "towers") - 0.3, W_(28, "towers")), t)
                cable_reel(ctx, 1420, 700, 70, ib * P(t, W_(28, "cables") - 0.3, W_(28, "cables")))
                ctx.save(); ctx.translate(1640, 560); SC(ctx, 0.4); ctx.translate(-1640, -560)
                doc_card(ctx, 1400, 260, ib * P(t, W_(28, "licences") - 0.3, W_(28, "licences")), ["LICENCE"], "", 4)
                ctx.restore()
            if aa > 0:
                plane(ctx, 1260, 620, 130, aa, rot=-0.08)
                figure(ctx, 1480, 720, 50, hexc("DCE4F0"), aa)
                calendar_page(ctx, 1680, 630, 80, "SLOT", aa * P(t, W_(28, "slots") - 0.3, W_(28, "slots")))
                font(ctx, 22, "Bold")
                for x_, s_, w_ in ((1260, "PLANES", "planes"), (1480, "PILOTS", "pilots"), (1680, "AIRPORT SLOTS", "slots")):
                    text(ctx, s_, x_, 770, A_(WHITE, aa * P(t, W_(28, w_) - 0.3, W_(28, w_))), align="center", spacing=2)
    # only a few can afford: a narrow gate
    ga = P(t, t29 - 0.2, t29 + 0.4) * (1 - P(t, t30 - 0.3, t30))
    if ga > 0:
        platform(ctx, 100, 1820, 800, ga, roof=False, t=t)
        for k in range(3):
            tea_stall(ctx, 560 + k * 400, 800, 340, STALL_COLS[k + 1], ga * P(t, t29 + 0.15 * k, t29 + 0.4 + 0.15 * k), t, h=300, k=k)
        for k in range(8):
            x = 330 + k * 180
            q = P(t, t29 + 0.4 + 0.1 * k, t29 + 0.8 + 0.1 * k)
            if q > 0:
                ctx.save(); ctx.translate(x, 400); SC(ctx, 0.35); ctx.translate(-x, -400)
                tea_stall(ctx, x, 400, 220, OTHERC, ga * q * 0.7, t, steam=0, h=220); ctx.restore()
                cross_mark(ctx, x, 360, 26, ga * P(t, t29 + 0.8 + 0.1 * k, t29 + 1.1 + 0.1 * k))
        font(ctx, 34, "Black"); text(ctx, "ONLY A FEW CAN AFFORD TO OPEN", 960, 250, A_(WHITE, ga), align="center", spacing=3)
    # stalls leave: shutters, merger, price war
    la = P(t, t30 - 0.2, t30 + 0.4) * (1 - P(t, t32 - 0.3, t32))
    if la > 0:
        platform(ctx, 100, 1820, 760, la, roof=True, t=t)
        yr = int(mix(2011, 2026, P(t, t31, LE(31), eio)))
        font(ctx, 26, "Bold"); text(ctx, "MOBILE COMPANIES", 960, 210, A_(MUTED, la * P(t, t31 - 0.2, t31 + 0.2)), align="center", spacing=4)
        font(ctx, 70, "Black"); text(ctx, f"{yr}", 960, 300, A_(AMBER2, la * P(t, t31 - 0.2, t31 + 0.2)), align="center")
        for k in range(7):
            x = 220 + k * 247
            shut = P(t, W_(31, "shut") - 0.3 + 0.25 * k, W_(31, "shut") + 0.3 + 0.25 * k) if k in (1, 3, 5) else 0
            mg = P(t, W_(31, "merged") - 0.3, W_(31, "merged") + 0.6, eio) if k in (4, 6) else 0
            dx = (-120 if k == 6 else 0) * mg
            tea_stall(ctx, x + dx, 760, 200, STALL_COLS[k % 6], la * (1 - 0.6 * mg if k == 6 else 1), t, shut=shut * 1.0, h=250, k=k)
            if k in (1, 3, 5) and shut > 0.9: font(ctx, 20, "Black"); text(ctx, "CLOSED", x, 860, A_(CORAL, la), align="center", spacing=2)
        wa = P(t, W_(31, "price") - 0.3, W_(31, "price") + 0.3)
        if wa > 0:
            for k in range(4):
                rot = math.sin(t * 6 + k) * 0.15
                price_board(ctx, 400 + k * 380, 420, 36, ["₹10", "₹8", "₹6", "₹5"][min(3, int((t - W_(31, "price")) * 3) + k) % 4], la * wa, rot=rot, col=AMBER2)
            font(ctx, 22, "Black"); text(ctx, "PRICE WARS", 960, 380, A_(AMBER2, la * wa), align="center", spacing=4)
        if mg > 0 if False else False: pass
    # big stalls charge less per cup
    ba = P(t, t32 - 0.2, t32 + 0.4)
    if ba > 0:
        platform(ctx, 100, 1820, 760, ba, roof=False, t=t)
        tea_stall(ctx, 560, 760, 560, hexc("5B8DEF"), ba, t, h=320, cups=10, label="BIG STALL")
        crowd(ctx, 300, 820, 786, 16, ba, t, seed=4)
        push = P(t, W_(33, "push") - 0.2, LE(33) + 0.4, eio)
        sx = 1180 + push * 820
        tea_stall(ctx, sx, 760, 200, hexc("E07B53"), ba * (1 - push * 0.8), t, h=230, label="SMALL STALL", lab_size=20)
        crowd(ctx, sx - 70, sx + 70, 786, max(0, int(4 * (1 - push))), ba, t, seed=8)
        # cost per cup bars
        font(ctx, 26, "Black"); text(ctx, "COST PER CUP", 1610, 250, A_(WHITE, ba), align="center", spacing=3)
        for k, (lab, v, x) in enumerate((("BIG", 0.45, 1530), ("SMALL", 1.0, 1700))):
            q = P(t, W_(32, "less") - 0.3 + 0.2 * k, W_(32, "less") + 0.5 + 0.2 * k, eo5)
            ctx.set_source_rgba(*(hexc("5B8DEF") if k == 0 else hexc("E07B53"))[:3], ba); rrect(ctx, x - 55, 500 - 200 * v * q, 110, 200 * v * q, 10); ctx.fill()
            font(ctx, 22, "Bold"); text(ctx, lab, x, 535, A_(WHITE, ba * q), align="center", spacing=2)
        ha = P(t, W_(33, "helps") - 0.3, W_(33, "helps"))
        if ha > 0: chip(ctx, "CHEAPER FOR CUSTOMERS AT FIRST", 560, 920, ha * ba * (1 - P(t, W_(33, "push") - 0.4, W_(33, "push"))), col=hexc("6FB36B"), size=30, fill=0.25)
        pa = P(t, W_(33, "push") - 0.2, W_(33, "push") + 0.2)
        if pa > 0: chip(ctx, "SMALLER RIVALS PUSHED OFF", 1180, 920, pa * ba, col=CORAL, size=30, fill=0.25)
    ctx.restore()
    q_heading(ctx, t, t26, t27 - 0.05, 2, "Why so few stalls?")
    src_tag(ctx, "Illustration; not to scale", P(t, t27, t27 + 0.4) * (1 - P(t, t30 - 0.4, t30)))
ev(L(26) - 0.2, "whoosh", 0.3); ev(L(27) + 0.2, "coins", 0.4); ev(W_(28, "towers") - 0.3, "pop", 0.3); ev(W_(28, "cables") - 0.3, "pop", 0.3); ev(W_(28, "licences") - 0.3, "paper", 0.35)
ev(W_(28, "airline") - 0.3, "jet", 0.35); ev(L(29) - 0.1, "thud", 0.35)
for _k in range(8): ev(L(29) + 0.8 + 0.1 * _k, "error", 0.12)
ev(L(30) - 0.1, "whoosh", 0.3); ev(L(31), "tick", 0.3)
for _k in (1, 3, 5): ev(W_(31, "shut") - 0.3 + 0.25 * _k, "rattle", 0.35)
ev(W_(31, "merged") - 0.3, "slide", 0.4); ev(W_(31, "price") - 0.3, "clank", 0.3)
ev(L(32) - 0.1, "whoosh", 0.3); ev(W_(32, "less") - 0.3, "fill", 0.35); ev(W_(33, "push") - 0.2, "slide", 0.4)

# =========================================================== F  why it matters (34-43)
def scene_matter(ctx, t):
    t34, t35, t36, t37, t38, t39, t40, t41, t42, t43, t44 = (L(i) for i in range(34, 45))
    ctx.save(); cam(ctx, t, [(t34 - 0.3, 1.0, 960, 540), (t35, 1.0, 960, 560), (t36, 1.0, 960, 560), (t37, 1.03, 960, 520), (t38, 1.0, 960, 560),
                             (t39, 1.0, 960, 540), (t40, 1.0, 960, 560), (t41, 1.04, 960, 560), (t42, 1.0, 960, 540), (t44, 1.0, 960, 540)], wob=0.4)
    # many vs few: one gauge "pressure to keep prices low"
    ma = P(t, t35 - 0.2, t35 + 0.4) * (1 - P(t, t38 - 0.3, t38))
    if ma > 0:
        n = 6 if t < t36 - 0.2 else 2
        sw = 1640 / 6 if n == 6 else 1640 / 2.6
        platform(ctx, 140, 1780, 820, ma, roof=False, t=t)
        for k in range(n):
            x = (300 + k * 264) if n == 6 else (460 + k * 640)
            tea_stall(ctx, x, 820, 220 if n == 6 else 420, STALL_COLS[k], ma, t, h=230 if n == 6 else 300, k=k)
        u = ((t - t35) * 0.35) % 1.0
        if n == 6:
            walker(ctx, mix(370, 610, eio(clamp(u * 1.5))), 856, 38, ma, t, face=1)
        gv = mix(85, 40, P(t, t37 - 0.2, t37 + 1.2, eio)) if t > t36 else 85
        gauge(ctx, 1500, 450, 150, gv, ma, lo=0, hi=100, ticks=(0, 50, 100))
        font(ctx, 20, "Bold"); text(ctx, "PRESSURE TO KEEP", 1500, 530, A_(WHITE, ma), align="center", spacing=2)
        text(ctx, "PRICES LOW", 1500, 556, A_(WHITE, ma), align="center", spacing=2)
        font(ctx, 26, "Black"); text(ctx, "MANY STALLS" if n == 6 else "FEW STALLS", 420, 300, A_(AMBER2, ma), align="center", spacing=4)
        if n == 2:
            chip(ctx, "FEWER PLACES TO WALK TO", 420, 360, ma * P(t, t36, t36 + 0.4), col=CORAL, size=24, fill=0.25)
        else:
            chip(ctx, "CUSTOMERS CAN WALK AWAY", 420, 360, ma * P(t, W_(35, "walk") - 0.3, W_(35, "walk")), size=24, fill=0.25)
    # a new stall cannot squeeze in
    na = P(t, t38 - 0.2, t38 + 0.4) * (1 - P(t, t39 - 0.3, t39))
    if na > 0:
        platform(ctx, 140, 1780, 820, na, roof=True, t=t)
        tea_stall(ctx, 560, 820, 760, hexc("5B8DEF"), na, t, h=320, cups=12)
        tea_stall(ctx, 1460, 820, 600, hexc("E6B84A"), na, t, h=310, cups=10, k=2)
        crowd(ctx, 200, 1740, 846, 30, na, t, seed=2)
        u = P(t, t38 + 0.3, LE(38), eio)
        x = mix(2100, 1080, u) + math.sin(t * 20) * 6 * (u > 0.95)
        ctx.save(); ctx.translate(x, 600); SCy(ctx, 0.45); ctx.translate(-x, -600)
        tea_stall(ctx, x, 600, 200, hexc("E07B53"), na, t, h=220, label="NEW STALL"); ctx.restore()
        font(ctx, 28, "Black"); text(ctx, "VERY HARD TO OPEN", 1080, 390, A_(CORAL, na * P(t, W_(38, "hard") - 0.3, W_(38, "hard"))), align="center", spacing=3)
    # one big stall's problems
    pa = P(t, t39 - 0.2, t39 + 0.4)
    if pa > 0:
        e = 1 - P(t, t42 - 0.3, t42)
        if e > 0:
            platform(ctx, 140, 1780, 860, pa * e, roof=False, t=t)
            tea_stall(ctx, 640, 860, 900, INDIGO, pa * e, t, h=340, cups=14, steam=1 - P(t, t40, t40 + 1.0))
            crowd(ctx, 220, 1060, 886, 26, pa * e, t, seed=5)
            ra = P(t, W_(39, "problems") - 0.3, W_(39, "problems") + 0.3)
            if ra > 0:
                ctx.set_source_rgba(*CORAL[:3], ra * pa * e); ctx.set_line_width(6)
                ctx.move_to(380, 540); ctx.line_to(430, 620); ctx.line_to(400, 680); ctx.line_to(460, 760); ctx.stroke()
            ba = P(t, t40 - 0.2, t40 + 0.4)
            if ba > 0:
                rows = [("06:10", "DELHI", "CANCELLED", CORAL), ("07:25", "MUMBAI", "CANCELLED", CORAL), ("08:40", "BENGALURU", "DELAYED", AMBER), ("09:15", "CHENNAI", "CANCELLED", CORAL)]
                dep_board(ctx, 1180, 240, 620, rows, pa * e * ba, t, flip_t=[t40 + 0.5 + 0.35 * k for k in range(4)])
                font(ctx, 18, "Bold"); text(ctx, "ILLUSTRATION", 1490, 600, A_(MUTED, pa * e * ba), align="center", spacing=3)
                oa = P(t, W_(40, "cut") - 0.4, W_(40, "cut"))
                if oa > 0:
                    bubble(ctx, 1180, 650, 620, 120, oa * e)
                    font(ctx, 26, "Black"); text(ctx, "REGULATOR'S ORDER, LATE 2025", 1490, 698, A_(WHITE, oa * e), align="center", spacing=2)
                    text(ctx, "CUT WINTER FLIGHTS BY 10 OUT OF 100", 1490, 740, A_(AMBER2, oa * e * P(t, W_(40, "ten") - 0.3, W_(40, "ten"))), align="center", spacing=1)
            ta = P(t, t41 - 0.2, t41 + 0.3)
            if ta > 0:
                for k in range(26):
                    q = P(t, t41 + 0.04 * k, t41 + 0.3 + 0.04 * k)
                    if q > 0:
                        x = 220 + (1060 - 220) * (k + 0.5) / 26
                        ctx.set_source_rgba(*CORAL[:3], 0.8 * q * e); ctx.new_path(); ctx.arc(x, 820, 9, 0, 6.283); ctx.fill()
                font(ctx, 32, "Black"); text(ctx, "ONE PROBLEM, MOST TRAVELLERS", 640, 460, A_(CORAL, ta * e), align="center", spacing=2)
        ga = P(t, t42 - 0.3, t42 + 0.3)
        if ga > 0:
            tea_stall(ctx, 600, 800, 640, INDIGO, ga, t, h=320, cups=10)
            crowd(ctx, 320, 880, 826, 16, ga, t, seed=1)
            tick_mark(ctx, 1260, 450, 70, P(t, W_(42, "big") - 0.3, W_(42, "big") + 0.3), col=hexc("6FB36B"))
            font(ctx, 30, "Black"); text(ctx, "BEING BIG: ALLOWED", 1440, 465, A_(WHITE, ga * P(t, W_(42, "big") - 0.3, W_(42, "big"))), spacing=2)
            cross_mark(ctx, 1260, 640, 70, P(t, W_(43, "misusing") - 0.3, W_(43, "misusing") + 0.3))
            text(ctx, "MISUSING SIZE: NOT", 1440, 655, A_(WHITE, ga * P(t, W_(43, "misusing") - 0.3, W_(43, "misusing"))), spacing=2)
    ctx.restore()
    q_heading(ctx, t, t34, t35 - 0.05, 3, "Why does it matter?")
    src_dgca2(ctx, P(t, t40, t40 + 0.4) * (1 - P(t, t42 - 0.4, t42)))
ev(L(34) - 0.2, "whoosh", 0.3); ev(L(35) - 0.1, "chatter", 0.25); ev(L(35) + 0.2, "steps", 0.3); ev(L(36) - 0.2, "slide", 0.35); ev(L(37) - 0.1, "gauge", 0.4)
ev(L(38) + 0.2, "slide", 0.4); ev(LE(38) - 0.3, "error", 0.35); ev(L(39) - 0.1, "thud", 0.35); ev(W_(39, "problems") - 0.3, "crack", 0.4)
ev(L(40) - 0.1, "paper", 0.3)
for _k in range(4): ev(L(40) + 0.5 + 0.35 * _k, "flap", 0.3)
ev(W_(40, "cut") - 0.4, "stamp", 0.35); ev(L(41) - 0.1, "fill", 0.3); ev(L(42) - 0.2, "whoosh", 0.3); ev(W_(42, "big") - 0.3, "ding", 0.35); ev(W_(43, "misusing") - 0.3, "error", 0.35)

# =========================================================== G  who keeps an eye (44-50)
def scene_watch(ctx, t):
    t44, t45, t46, t47, t48, t49, t50, t51 = (L(i) for i in range(44, 52))
    ctx.save(); cam(ctx, t, [(t44 - 0.3, 1.06, 960, 560), (t45, 1.0, 960, 540), (t46, 1.0, 960, 540), (t47, 1.03, 900, 560), (t48, 1.03, 1020, 560),
                             (t49, 1.0, 960, 540), (t50, 1.0, 960, 540), (t51, 1.0, 960, 540)], wob=0.4)
    platform(ctx, 100, 1820, 840, 1.0, roof=False, t=t)
    # big stalls along the platform
    mg = P(t, W_(48, "joining") - 0.4, W_(48, "joining") + 0.8, eio)
    sa = 1 - P(t, t49 - 0.3, t49)
    for k, (x, w, c) in enumerate(((760, 380, hexc("5B8DEF")), (1160, 360, hexc("E6B84A")), (1560, 340, hexc("9C6ADE")))):
        if t > t48 - 0.3 and k == 2: x -= 200 * mg
        if t > t48 - 0.3 and k == 1: x += 0
        tea_stall(ctx, x, 840, w, c, sa * (0.9 if k else 1.0), t, h=290, k=k)
    crowd(ctx, 600, 1700, 866, 18, sa, t, seed=6)
    look = math.sin(t * 0.7)
    watchman(ctx, 290, 840, 120, 1.0, t, lamp=P(t, t44, t44 + 0.6), look=look)
    da = P(t, t45 - 0.2, t45 + 0.4) * (1 - P(t, t46 - 0.2, t46 + 0.3))
    if da > 0:
        bubble(ctx, 500, 170, 920, 150, da)
        font(ctx, 34, "Black"); text(ctx, "COMPETITION COMMISSION OF INDIA", 960, 235, A_(AMBER2, da), align="center", spacing=2)
        font(ctx, 24, "Bold"); text(ctx, "UNDER THE COMPETITION ACT, 2002", 960, 280, A_(WHITE, da * P(t, W_(45, "act") - 0.3, W_(45, "act"))), align="center", spacing=3)
    ca = P(t, t46 - 0.2, t46 + 0.3) * (1 - P(t, t49 - 0.3, t49))
    if ca > 0:
        for k, (lab, li) in enumerate((("1  MISUSE OF A BIG POSITION", 47), ("2  BIG MERGERS, BEFORE THEY HAPPEN", 48))):
            q = P(t, L(li) - 0.2, L(li) + 0.3, eback)
            on = P(t, L(li) - 0.2, L(li) + 0.2) * (1 - (P(t, L(48) - 0.3, L(48)) if k == 0 else 0))
            x = 700 + k * 620
            ctx.set_source_rgba(*mixc(SLATE, AMBER, on)[:3], ca * clamp(q) * (0.55 + 0.45 * on)); rrect(ctx, x - 290, 150, 580, 70, 35); ctx.fill()
            font(ctx, 22, "Black"); text(ctx, lab, x, 194, A_(INK if on > 0.5 else WHITE, ca * clamp(q)), align="center", spacing=1)
        # misuse: the big stall pushes a heavy contract on a small seller
        ua = P(t, W_(47, "forcing") - 0.3, W_(47, "forcing") + 0.3) * (1 - P(t, L(48) - 0.3, L(48)))
        if ua > 0:
            ctx.save(); ctx.translate(980, 420); SCy(ctx, 0.5); ctx.translate(-980, -420)
            doc_card(ctx, 780, 260, ua, ["UNFAIR", "TERMS"], "", 4); ctx.restore()
            arrow(ctx, 860, 520, 1060, 640, ua, CORAL, 5, 16, curve=0.2)
            font(ctx, 22, "Bold"); text(ctx, "ON CUSTOMERS OR RIVALS", 1330, 440, A_(CORAL, ua), align="center", spacing=2)
        ra = P(t, W_(48, "reviews") - 0.3, W_(48, "reviews"))
        if ra > 0:
            ctx.set_source_rgba(*AMBER[:3], 0.9 * ra * ca); ctx.set_line_width(5); ctx.set_dash([12, 9])
            rrect(ctx, 920, 470, 600, 400, 20); ctx.stroke(); ctx.set_dash([])
            font(ctx, 24, "Black"); text(ctx, "MERGER CHECK", 1220, 455, A_(AMBER2, ra * ca), align="center", spacing=3)
            ma = P(t, W_(48, "choice") - 0.3, W_(48, "choice"))
            if ma > 0: chip(ctx, "ENOUGH CHOICE LEFT?", 1220, 940, ma * ca, size=26, fill=0.25)
    ka = P(t, t49 - 0.3, t49 + 0.3) * (1 - P(t, t50 - 0.3, t50))
    if ka > 0:
        for k, (n, lab, wd) in enumerate((("54", "CASES OF UNFAIR BUSINESS BEHAVIOUR", "fifty"), ("149", "MERGER FILINGS", "hundred"))):
            x = 850 + k * 640
            odometer(ctx, n, x, 520, 150, AMBER2, P(t, W_(49, wd) - 0.5, W_(49, wd) + 0.8))
            font(ctx, 22, "Bold"); text(ctx, lab, x, 580, A_(WHITE, ka * P(t, W_(49, wd) - 0.3, W_(49, wd))), align="center", spacing=2)
        font(ctx, 26, "Black"); text(ctx, "HANDLED BY THE COMMISSION IN 2025", 1170, 320, A_(MUTED, ka), align="center", spacing=3)
    ra = P(t, t50 - 0.2, t50 + 0.4)
    if ra > 0:
        for k, (lab, sub) in enumerate((("TELECOM REGULATOR", "TRAI"), ("AVIATION REGULATOR", "DGCA"))):
            x = 850 + k * 640
            shield_icon(ctx, x, 440, 90, ra * P(t, t50 + 0.2 * k, t50 + 0.4 + 0.2 * k), col=AMBER)
            font(ctx, 24, "Black"); text(ctx, lab, x, 600, A_(WHITE, ra), align="center", spacing=2)
            font(ctx, 20, "Bold"); text(ctx, "PRICES, SERVICE, SAFETY", x, 636, A_(MUTED, ra * P(t, W_(50, "prices") - 0.3, W_(50, "prices"))), align="center", spacing=2)
    ctx.restore()
    if t < t45 + 0.3:
        headline(ctx, "Who keeps an eye on the platform?", 250, t, t44 - 0.1, 68, WHITE, hi={3, 4}, a=1 - P(t, t45 - 0.2, t45 + 0.3))
    src_cci(ctx, P(t, t49, t49 + 0.4) * (1 - P(t, t50 - 0.4, t50)))
ev(L(44) - 0.2, "whoosh", 0.3); ev(L(44) + 0.4, "bell", 0.3); ev(L(45) - 0.1, "chime", 0.35); ev(L(46) - 0.1, "pop", 0.3); ev(L(47) - 0.2, "pop", 0.35)
ev(W_(47, "forcing") - 0.3, "paper", 0.35); ev(L(48) - 0.2, "pop", 0.35); ev(W_(48, "reviews") - 0.3, "draw", 0.35); ev(W_(48, "joining") - 0.4, "slide", 0.4)
ev(L(49) - 0.2, "whoosh", 0.3); ev(W_(49, "fifty") - 0.5, "tick", 0.4); ev(W_(49, "hundred") - 0.5, "tick", 0.4); ev(L(50) - 0.1, "chime", 0.35)

# =========================================================== H  recap (51-56)
RECAP = [("A RAILWAY PLATFORM", "a market is like a platform with tea stalls", 52), ("MANY STALLS", "keep prices and service in check", 53),
         ("A FEW BIG STALLS", "mobile phones and air travel", 54), ("WHY FEW", "high starting costs, mergers, price wars", 55), ("WATCHERS", "the Commission and sector regulators", 56)]
def scene_recap(ctx, t):
    t51 = L(51)
    ctx.save(); cam(ctx, t, [(t51 - 0.3, 1.0, 960, 540), (L(56), 1.0, 960, 540), (L(57), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t51 - 0.2, t51 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 960 + (i - 2) * 350; y = 600
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 165, y - 220, 330, 440, 1.0, r=24, accent=AMBER)
        if i == 0:
            platform(ctx, x - 130, x + 130, y - 20, 1.0, roof=False, track=False)
            for j in range(3): tea_stall(ctx, x - 80 + j * 80, y - 20, 64, STALL_COLS[j], 1.0, t, h=90, k=j)
        elif i == 1:
            for j in range(6): tea_stall(ctx, x - 125 + j * 50, y - 20, 44, STALL_COLS[j], 1.0, t, h=80, k=j)
            walker(ctx, x, y + 20, 22, 1.0, t)
        elif i == 2:
            tea_stall(ctx, x - 50, y - 20, 150, INDIGO, 1.0, t, h=150); tea_stall(ctx, x + 85, y - 20, 90, AIRTEL, 1.0, t, h=120, k=1)
        elif i == 3:
            coin_stack_cost(ctx, x - 60, y - 20, 10, 1.0, r=24); tea_stall(ctx, x + 60, y - 20, 100, OTHERC, 1.0, t, h=120, shut=1.0, steam=0)
        else:
            watchman(ctx, x, y + 10, 50, 1.0, t, lamp=1.0, look=math.sin(t))
        font(ctx, 26, "Black"); text(ctx, big, x, y + 70, A_(AMBER2, 1), align="center")
        font(ctx, 20, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 280: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 120 + j * 28, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (52, 53, 54, 55, 56): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== I  take-away (57-59)
def scene_take(ctx, t):
    t57, t58, t59 = L(57), L(58), L(59)
    ctx.save(); cam(ctx, t, [(t57 - 0.5, 1.0, 960, 540), (t58, 1.0, 960, 560), (LE(59) + 1, 1.06, 960, 560)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 200, A_(AMBER2, P(t, t58 - 0.3, t58 + 0.3)), align="center", spacing=6)
    ha = P(t, t57 - 0.1, t57 + 0.3) * (1 - P(t, t58 - 0.4, t58))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t57, 84, WHITE, hi={1}, a=ha)
    pa = P(t, t58 - 0.2, t58 + 0.4)
    if pa > 0:
        platform(ctx, 100, 1820, 780, pa, roof=True, t=t)
        n = 5
        for k in range(n):
            x = 300 + k * 330
            tea_stall(ctx, x, 780, 240, STALL_COLS[k], pa, t, h=260, k=k)
            c = P(t, W_(58, "count") - 0.1 + 0.3 * k, W_(58, "count") + 0.15 + 0.3 * k, eback)
            if c > 0:
                ctx.set_source_rgba(*AMBER[:3], pa); ctx.new_path(); ctx.arc(x, 380, 40 * clamp(c, 0, 1.15), 0, 6.283); ctx.fill()
                font(ctx, 40, "Black"); text(ctx, f"{k + 1}", x, 395, A_(INK, pa * clamp(c)), align="center")
        font(ctx, 32, "Black"); text(ctx, "COUNT THE STALLS", 960, 300, A_(WHITE, pa), align="center", spacing=4)
    ca = P(t, t59 - 0.2, t59 + 0.4)
    if ca > 0:
        dim(ctx, 0.7 * ca)
        bubble(ctx, 360, 430, 1200, 230, ca)
        font(ctx, 36, "Black"); text(ctx, "MORE REAL CHOICES", 960, 510, A_(AMBER2, ca), align="center", spacing=3)
        font(ctx, 30, "Bold"); text(ctx, "usually means fairer prices and better service", 960, 575, A_(WHITE, ca * P(t, W_(59, "prices") - 0.3, W_(59, "prices"))), align="center")
        font(ctx, 20, "Bold"); text(ctx, "NOT ALWAYS, BUT IT IS THE FIRST THING TO CHECK", 960, 625, A_(MUTED, ca * P(t, W_(59, "service") - 0.2, W_(59, "service") + 0.3)), align="center", spacing=2)
    ctx.restore()
ev(L(57) - 0.3, "riser", 0.4); ev(L(58) - 0.1, "whoosh", 0.3)
for _k in range(5): ev(W_(58, "count") - 0.1 + 0.3 * _k, "pop", 0.4)
ev(L(59) - 0.1, "chime", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(59) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: TRAI, DGCA (as reported), Competition Commission of India. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(59) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(59) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.4, scene_platform, "train", 1.2), (L(12) - 0.3, scene_q, "cut", 0.18),
    (L(14) - 0.3, scene_many, "iris", 0.6), (L(26) - 0.4, scene_few, "train", 1.2),
    (L(34) - 0.3, scene_matter, "focus", 0.6), (L(44) - 0.3, scene_watch, "whip", 0.34),
    (L(51) - 0.4, scene_recap, "wipe", 0.55), (L(57) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The railway platform"), (L(12), "Three questions"), (L(14), "How many stalls"),
            (L(26), "Why so few stalls"), (L(34), "Why it matters"), (L(44), "Who keeps an eye"),
            (L(51), "Recap"), (L(57), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(59) + 0.5, DUR + 1)]
QSPAN = [(L(14), L(26)), (L(26), L(34)), (L(34), L(51))]
QLAB = ("HOW MANY", "WHY FEW", "WHY IT MATTERS")
TRACK_END = L(51)
TRACK_HIDE = [(L(14) - 0.3, L(15) + 0.2), (L(26) - 0.4, L(27) + 0.2), (L(29) - 0.3, L(30) - 0.1), (L(34) - 0.3, L(35) + 0.2), (L(44) - 0.3, L(51))]
LEAKS = [L(4) - 0.4, L(26) - 0.4, L(44) - 0.3, L(51) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(51), L(51) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "hundred"), W_(1, "seventy"), W_(2, "sixty"), W_(16, "hundred"), W_(49, "fifty"), W_(49, "hundred")]
AUD = dict(drops=[L(3) - 0.4, L(19) - 0.4, L(24) - 0.4, W_(8, "closes") - 0.4, W_(40, "cut") - 0.4],
           progB=[(L(26), L(44))], progC=L(51), intro=L(4),
           beat=[(L(14) + 0.4, L(17) - 0.4), (L(21), L(24) - 0.4), (L(30), L(32) - 0.4), (L(44) + 0.4, L(47) - 0.4)],
           bass0=L(4) + 0.4, take=L(57),
           arp=[(L(4) + 0.4, L(7) - 0.6), (L(9), L(11) - 0.4), (L(35), L(37) - 0.4), (LE(59) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(52) + 0.2], outro=LE(59) + 0.9)
