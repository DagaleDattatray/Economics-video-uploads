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
from obj8 import calendar_page
from obj10 import shield_icon
from obj18 import crowd, walker, SCy
from obj19 import *

def src_dicgc(ctx, a): src_tag(ctx, "Source: DICGC newsletter Safety Net, issue 5, 2026", a)
def src_about(ctx, a): src_tag(ctx, "Source: DICGC, About Us", a)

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
def drop(t, t0, h=420):
    """lift of a cover that drops at t0 (lands with a small bounce)"""
    q = P(t, t0 - 0.35, t0 + 0.05, lambda x: x * x)
    b = 14 * math.sin(math.pi * clamp((t - t0 - 0.05) / 0.25)) * (t > t0 + 0.05)
    return (1 - q) * h + b
def covered(ctx, t, cx, base, n, bw, dome_w, dome_h, t_drop, a=1.0, over_col=CORAL, col=NOTE, frost=0.0, ring=None, p=1.0):
    """a stand with a stack of n bundles and a cover of dome_h dropped at t_drop; bundles above the dome top turn over_col"""
    stand(ctx, cx, base, dome_w, a)
    lift = drop(t, t_drop, dome_h + 200) if t_drop is not None else 0
    over = (base - dome_h) if (t_drop is not None and t > t_drop - 0.05) else None
    top = money_stack(ctx, cx, base - 4, n, bw, 26, a, col, over_y=over, over_col=over_col, p=p)
    if t_drop is not None and lift < dome_h + 190:
        cloche(ctx, cx, base, dome_w, dome_h, a * clamp(1 - lift / (dome_h + 200) + 0.3), lift=lift, t=t, frost=frost, ring=ring)
        # what sticks out is drawn again on top of the glass
        if over is not None:
            ctx.save(); ctx.rectangle(cx - dome_w, base - dome_h - 2000, dome_w * 2, 2000 - 8); ctx.clip()
            money_stack(ctx, cx, base - 4, n, bw, 26, a, col, over_y=over, over_col=over_col, p=p); ctx.restore()
    return top

# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 520), (W_(0, "five") - 0.3, 1.0, 960, 540), (t1 - 0.2, 1.03, 960, 540), (t1 + 0.4, 1.0, 960, 540), (t3, 1.04, 960, 540)], wob=0.4)
    a0 = P(t, 0, 0.5) * (1 - P(t, t1 - 0.3, t1))
    if a0 > 0:
        sh = P(t, W_(0, "shuts") - 0.2, W_(0, "shuts") + 0.5, eio)
        bank(ctx, 520, 880, 300, a0, shut=sh)
        if sh > 0.6: stamp(ctx, "CLOSED", 520, 560, t, W_(0, "down") , 64, CORAL, rot=-0.08)
        pa = P(t, W_(0, "five") - 0.3, W_(0, "five") + 0.2)
        if pa > 0:
            covered(ctx, t, 1340, 860, 8, 200, 440, 300, W_(0, "protected"), a0 * pa)
            odometer(ctx, "₹5 LAKH", 1340, 330, 110, AMBER2, P(t, W_(0, "five") - 0.3, W_(0, "five") + 0.6))
            font(ctx, 26, "Black"); text(ctx, "PROTECTED BY LAW", 1340, 395, A_(WHITE, a0 * P(t, W_(0, "law") - 0.3, W_(0, "law"))), align="center", spacing=4)
    b = P(t, t1 - 0.3, t1 + 0.3) * (1 - P(t, t2 - 0.4, t2))
    if b > 0:
        waffle(ctx, 300, 300, 40, 97, P(t, t1, W_(1, "hundred") + 0.3), MUTED, AMBER, b, order_from_end=False, gap=10)
        odometer(ctx, "97", 1290, 560, 220, AMBER2, P(t, W_(1, "ninety") - 0.4, W_(1, "ninety") + 0.6))
        font(ctx, 30, "Black"); text(ctx, "OUT OF 100 BANK ACCOUNTS", 1290, 640, A_(WHITE, b * P(t, W_(1, "hundred") - 0.3, W_(1, "hundred"))), align="center", spacing=3)
        font(ctx, 28, "Bold"); text(ctx, "COVERED DOWN TO THE LAST RUPEE", 1290, 690, A_(AMBER2, b * P(t, W_(1, "covers") - 0.3, W_(1, "covers"))), align="center", spacing=2)
    ctx.restore()
    if t > t2 - 0.3:
        a = 1 - P(t, t3 - 0.4, t3)
        dim(ctx, P(t, t2 - 0.3, t2) * a)
        bubble(ctx, 170, 460, 1580, 150, P(t, t2 - 0.3, t2) * a)
        headline(ctx, "Who protects this money, and what is left outside?", 555, t, t2 - 0.1, 52, WHITE, hi={1, 7, 8}, a=a)
    src_dicgc(ctx, P(t, t1, t1 + 0.4) * (1 - P(t, t2 - 0.4, t2)))
ev(0.1, "riser", 0.3); ev(W_(0, "shuts") - 0.2, "rattle", 0.5); ev(W_(0, "down"), "stamp", 0.4); ev(W_(0, "five") - 0.3, "tick", 0.4)
ev(W_(0, "protected") - 0.35, "whoosh", 0.35); ev(W_(0, "protected"), "glass", 0.6)
ev(L(1) - 0.2, "whoosh", 0.3); ev(W_(1, "ninety") - 0.4, "tick", 0.4); ev(W_(1, "covers") - 0.3, "chime", 0.35); boom_at(L(2) - 0.1, 0.3, 0.4)

# =========================================================== B  the sweet shop (3-7)
def scene_shop(ctx, t):
    t3, t4, t5, t6, t7, t8 = (L(i) for i in range(3, 9))
    ctx.save(); cam(ctx, t, [(t3 - 0.4, 1.0, 960, 560), (t4, 1.0, 960, 560), (t4 + 1.2, 1.18, 760, 600), (t5, 1.18, 760, 600), (t6 - 0.2, 1.0, 960, 560),
                             (t6 + 0.6, 1.14, 1180, 580), (t7 - 0.2, 1.1, 1100, 580), (t7 + 0.6, 1.0, 960, 560), (t8, 1.02, 960, 560)], wob=0.4)
    shop(ctx, 220, 1700, 980, 1.0, t)
    base = 744; tdrop = W_(4, "cover", 0, 0.7)
    # left stand: laddoos, later money
    stand(ctx, 760, base, 400)
    mo = P(t, W_(7, "deposit") - 0.2, W_(7, "deposit") + 0.6)
    if mo < 1: laddoo_pile(ctx, 760, base - 2, 40, 3, 1 - mo)
    if mo > 0: money_stack(ctx, 760, base - 4, 6, 210, 26, mo)
    lift = drop(t, tdrop, 520)
    cloche(ctx, 760, base, 380, 300, 1.0, lift=lift, t=t, ring=AMBER if t > t7 else None, glow_a=P(t, t5, t5 + 0.4) * (1 - P(t, t6 - 0.3, t6)))
    # flies: around the sweets, then pushed outside the glass
    for k in range(3):
        out = P(t, tdrop - 0.2, tdrop + 0.6)
        x, y = fly_path(t, k, 760, base - 120, mix(110, 280, out), mix(70, 200, out))
        if out > 0.5 and abs(x - 760) < 230 and y > base - 340: y = min(y, base - 340 - 20 * k)
        fly(ctx, x, y, 14, 1 - P(t, t6 - 0.4, t6), t + k)
    sa = P(t, t5 - 0.2, t5 + 0.3) * (1 - P(t, t6 - 0.3, t6))
    if sa > 0:
        tick_mark(ctx, 1020, 470, 50, P(t, t5, t5 + 0.4), col=GREEN)
        font(ctx, 34, "Black"); text(ctx, "SAFE", 1080, 484, A_(GREEN, sa), spacing=4)
    # right stand: a tall stack of boxes, taller than its cover
    ra = P(t, t6 - 0.3, t6 + 0.2)
    if ra > 0:
        stand(ctx, 1240, base, 340, ra)
        cols = [hexc("E46A6A"), hexc("5B8DEF"), hexc("E8C35A"), hexc("9C6ADE"), hexc("E46A6A"), hexc("5B8DEF")]
        hh = 62; top = base - 300
        n = int(1 + 5 * P(t, t6, W_(6, "taller") + 0.3, eio)) if t > t6 else 1
        def boxes(clip_top):
            for k in range(n):
                y = base - 4 - k * hh
                c = CORAL if (y - hh < top and t > W_(6, "sticks") - 0.2) else cols[k]
                sweet_box(ctx, 1240, y, 200 - k * 8, hh - 6, ra, c)
        boxes(None)
        cloche(ctx, 1240, base, 320, 300, ra, lift=drop(t, t6 + 0.2, 400), t=t)
        ctx.save(); ctx.rectangle(1000, -500, 500, top - 8 + 500); ctx.clip(); boxes(None); ctx.restore()
        if t > W_(6, "sticks") - 0.2:
            chip(ctx, "STICKS OUT", 1490, 470, ra * P(t, W_(6, "sticks") - 0.2, W_(6, "sticks") + 0.2), col=CORAL, size=30, fill=0.95, tcol=WHITE)
    la = P(t, t7 - 0.1, t7 + 0.4)
    if la > 0:
        bubble(ctx, 440, 820, 640, 90, la); font(ctx, 38, "Black"); text(ctx, "DEPOSIT INSURANCE", 760, 879, A_(AMBER2, la), align="center", spacing=4)
        arrow(ctx, 760, 816, 760, 772, la, AMBER, 5, 16)
    ctx.restore()
ev(L(3) - 0.2, "bell", 0.35); ev(L(3) + 0.4, "buzz", 0.35)
ev(W_(4, "cover", 0, 0.7) - 0.35, "whoosh", 0.35); ev(W_(4, "cover", 0, 0.7), "glass", 0.6); ev(W_(4, "flies") - 0.2, "buzz", 0.3)
ev(L(5) + 0.1, "ding", 0.35); ev(L(6) + 0.2, "glass", 0.4)
for _k in range(5): ev(L(6) + 0.1 + _k * (W_(6, "taller") + 0.3 - L(6)) / 5, "pop", 0.3)
ev(W_(6, "sticks") - 0.2, "error", 0.35); ev(L(7) - 0.1, "chime", 0.35); ev(W_(7, "deposit"), "coins", 0.35)

# =========================================================== C  what it is and why (8-13)
def scene_why(ctx, t):
    t8, t9, t10, t11, t12, t13, t14 = (L(i) for i in range(8, 15))
    ctx.save(); cam(ctx, t, [(t8 - 0.3, 1.0, 960, 540), (t9, 1.02, 960, 540), (t10, 1.0, 960, 540), (t11, 1.03, 900, 560), (t12, 1.0, 960, 560),
                             (t13, 1.04, 1100, 560), (t14, 1.0, 960, 540)], wob=0.4)
    da = P(t, t8 - 0.2, t8 + 0.3) * (1 - P(t, t9 - 0.3, t9))
    if da > 0:
        font(ctx, 30, "Black"); text(ctx, "DEPOSIT", 960, 260, A_(AMBER2, da), align="center", spacing=8)
        font(ctx, 40, "Bold"); text(ctx, "money you keep in a bank", 960, 330, A_(WHITE, da * P(t, W_(8, "money") - 0.3, W_(8, "money"))), align="center")
        for k, (ti, sub, w_, c) in enumerate((("SAVINGS", "ACCOUNT", "savings", BLUE), ("CURRENT", "ACCOUNT", "current", hexc("9C6ADE")), ("FIXED", "DEPOSIT", "fixed", hexc("3CA58C")))):
            q = P(t, W_(8, w_) - 0.3, W_(8, w_) + 0.3, eback)
            if q > 0:
                card(ctx, 460 + k * 500, 640 + (1 - clamp(q)) * 80, 400, 250, ti, sub, da * clamp(q), col=c, rot=(k - 1) * 0.04)
    ia = P(t, t9 - 0.2, t9 + 0.3) * (1 - P(t, t10 - 0.3, t10))
    if ia > 0:
        font(ctx, 30, "Black"); text(ctx, "INSURANCE", 960, 260, A_(AMBER2, ia), align="center", spacing=8)
        shield_icon(ctx, 960, 560, 190 * clamp(P(t, t9, t9 + 0.5, eback), 0, 1.1), ia, col=AMBER)
        headline(ctx, "a promise to pay you back", 820, t, W_(9, "promise") - 0.2, 54, WHITE, hi={1}, a=ia)
        font(ctx, 26, "Bold"); text(ctx, "IF SOMETHING GOES WRONG", 960, 880, A_(MUTED, ia * P(t, W_(9, "wrong") - 0.3, W_(9, "wrong"))), align="center", spacing=3)
    qa = P(t, t10 - 0.2, t10 + 0.2) * (1 - P(t, t11 - 0.3, t11))
    if qa > 0: headline(ctx, "Why is such a promise needed?", 540, t, t10 - 0.1, 76, WHITE, hi={4}, a=qa)
    va = P(t, t11 - 0.2, t11 + 0.3) * (1 - P(t, t13 - 0.3, t13))
    if va > 0:
        lend = P(t, W_(11, "lends") - 0.2, LE(11) + 0.2, eio)
        run = P(t, t12 + 0.3, LE(12), eio)
        vault(ctx, 560, 540, 230, va, spin=P(t, t11, t11 + 1.0) * 2.5, open_=P(t, t11 + 0.3, t11 + 1.0, eio), fill=mix(1.0, 0.3, lend) * (1 - 0.95 * run))
        font(ctx, 26, "Black"); text(ctx, "THE BANK'S VAULT", 560, 840, A_(WHITE, va), align="center", spacing=3)
        if t < t12 + 0.2:
            for k, ic in enumerate(("land", "business", "farm", "car")):
                q = P(t, W_(11, "lends") - 0.2 + 0.15 * k, W_(11, "lends") + 0.5 + 0.15 * k)
                if q <= 0: continue
                y = 300 + k * 160
                arrow(ctx, 820, 540, 1220, y, q * va * (1 - P(t, t12 - 0.2, t12 + 0.2)), AMBER, 5, 16, curve=0.15)
                ctx.save(); ctx.translate(1300, y); SC(ctx, clamp(q)); ctx.translate(-1300, -y)
                ctx.set_source_rgba(*SLATE[:3], va); ctx.new_path(); ctx.arc(1300, y, 62, 0, 6.283); ctx.fill()
                icon(ctx, ic, 1300, y, 70, WHITE, va); ctx.restore()
            font(ctx, 26, "Black"); text(ctx, "MOST OF IT IS LENT OUT", 1300, 230, A_(AMBER2, va * P(t, W_(11, "lends"), W_(11, "lends") + 0.4) * (1 - P(t, t12 - 0.2, t12))), align="center", spacing=3)
        if t > t12 - 0.3:
            n = int(16 * P(t, t12, W_(12, "day") + 0.2, eio))
            for k in range(n):
                figure(ctx, 1700 - k * 52, 880, 34, hexc("C9D3E6") if k % 2 else hexc("A9B6CF"), va, female=k % 3 == 1, bob=abs(math.sin(t * 7 + k)) * 6)
            font(ctx, 28, "Black"); text(ctx, "EVERYONE WANTS THEIR MONEY ON THE SAME DAY", 1240, 300, A_(CORAL, va * P(t, W_(12, "same") - 0.3, W_(12, "same"))), align="center", spacing=1)
            if t > W_(12, "short") - 0.2: stamp(ctx, "RUNS SHORT", 560, 540, t, W_(12, "short"), 54, CORAL, rot=-0.08)
    ca = P(t, t13 - 0.3, t13 + 0.3)
    if ca > 0:
        bank(ctx, 960, 860, 260, ca)
        cloche(ctx, 960, 870, 760, 560, ca, lift=drop(t, t13 + 0.3, 700), t=t, glow_a=P(t, t13 + 0.3, t13 + 0.8))
        crowd(ctx, 300, 640, 890, 6, ca, t, seed=3)
        for k in range(4): figure(ctx, 1380 + k * 90, 890, 34, hexc("C9D3E6"), ca * (1 - P(t, W_(13, "calm") - 0.3 + 0.1 * k, W_(13, "calm") + 0.3 + 0.1 * k)))
        chip(ctx, "A CLEAR PROMISE KEEPS DEPOSITORS CALM", 960, 200, ca * P(t, W_(13, "calm") - 0.3, W_(13, "calm")), size=30, fill=0.2)
    ctx.restore()
ev(L(8) - 0.2, "whoosh", 0.3)
for _w in ("savings", "current", "fixed"): ev(W_(8, _w) - 0.3, "pop", 0.4)
ev(L(9) - 0.1, "chime", 0.35); ev(L(10) - 0.2, "whoosh", 0.3); ev(L(11) - 0.1, "vault", 0.55); ev(W_(11, "lends") - 0.2, "swish", 0.35)
ev(L(12) + 0.2, "chatter", 0.35); ev(W_(12, "short") - 0.05, "stamp", 0.45); boom_at(W_(12, "short"), 0.25, 0.3)
ev(L(13) - 0.1, "whoosh", 0.35); ev(L(13) + 0.3, "glass", 0.6); ev(W_(13, "calm") - 0.3, "chime", 0.3)

# =========================================================== D  three questions (14-15)
def scene_q(ctx, t):
    t14, t15 = L(14), L(15)
    ctx.save(); cam(ctx, t, [(t14 - 0.3, 1.04, 960, 540), (L(16), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 240, t, t14 - 0.1, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHO HOLDS IT?", "who"), ("HOW TALL IS IT?", "tall"), ("WHAT STICKS OUT?", "sticks"))):
        q = P(t, W_(15, w_) - 0.3, W_(15, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        stand(ctx, x, y + 90, 220)
        if k == 0:
            money_stack(ctx, x, y + 86, 3, 130, 22)
            cloche(ctx, x, y + 90, 220, 180, 1.0, t=t)
            font(ctx, 56, "Black"); text(ctx, "?", x, y - 150, A_(AMBER2, 1), align="center")
        elif k == 1:
            money_stack(ctx, x, y + 86, 4, 130, 22)
            cloche(ctx, x, y + 90, 220, 180, 1.0, t=t); ruler(ctx, x - 160, y + 90, 180, 1.0, 4)
        else:
            money_stack(ctx, x, y + 86, 10, 130, 22, over_y=y + 90 - 180)
            cloche(ctx, x, y + 90, 220, 180, 1.0, t=t)
            ctx.save(); ctx.rectangle(x - 200, y - 300, 400, 300 - 90 + 90 - 8 + 0); ctx.clip(); money_stack(ctx, x, y + 86, 10, 130, 22, over_y=y + 90 - 180); ctx.restore()
        font(ctx, 28, "Black"); text(ctx, lab, x, y + 200, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("who", "tall", "sticks"): ev(W_(15, _w) - 0.3, "pop", 0.5)

# =========================================================== E  who holds the cover (16-24)
TYPES = [("PUBLIC SECTOR", "public"), ("PRIVATE", "private"), ("SMALL FINANCE", "small"), ("PAYMENTS", "payments"),
         ("REGIONAL RURAL", "regional"), ("COOPERATIVE", "cooperative"), ("FOREIGN BANKS IN INDIA", "foreign")]
def scene_who(ctx, t):
    t16, t17, t18, t19, t20, t21, t22, t23, t24, t25 = (L(i) for i in range(16, 26))
    ctx.save(); cam(ctx, t, [(t16 - 0.3, 1.0, 960, 540), (t17, 1.0, 960, 560), (t18, 1.03, 960, 560), (t19, 1.0, 960, 560), (t20, 1.0, 960, 560),
                             (t21, 1.04, 960, 560), (t22, 1.0, 960, 560), (t23, 1.0, 960, 560), (t24, 1.03, 960, 560), (t25, 1.0, 960, 540)], wob=0.4)
    na = P(t, t17 - 0.2, t17 + 0.3) * (1 - P(t, t20 - 0.3, t20))
    if na > 0:
        sm = P(t, t18 - 0.4, t18 + 0.3, eio)
        y0 = mix(420, 250, sm); sz = mix(1.0, 0.62, sm)
        font(ctx, int(40 * sz + 0.5), "Bold")
        text(ctx, "Deposit Insurance and Credit Guarantee Corporation", 960, y0, A_(WHITE, na * P(t, t17, t17 + 0.5)), align="center")
        if t > W_(17, "d", 1, 0.8) - 0.2:
            slam(ctx, "DICGC", 960, y0 + 130 * sz + 40 * (1 - sm), t, W_(17, "d", 1, 0.8) - 0.1, int(150 * sz), AMBER2)
        ra = P(t, t18 - 0.2, t18 + 0.3)
        if ra > 0:
            bank(ctx, 560, 900, 200, na * ra, label="RBI", lit=0.0)
            font(ctx, 22, "Bold"); text(ctx, "THE RESERVE BANK", 560, 940, A_(MUTED, na * ra), align="center", spacing=3)
            arrow(ctx, 790, 700, 1090, 700, P(t, W_(18, "owned") - 0.3, W_(18, "owned") + 0.4) * na, AMBER, 6, 18)
            font(ctx, 24, "Black"); text(ctx, "OWNS 100 OUT OF 100", 940, 670, A_(AMBER2, na * P(t, W_(18, "fully") - 0.3, W_(18, "fully"))), align="center", spacing=2)
            stand(ctx, 1340, 880, 300, na * ra)
            cloche(ctx, 1340, 880, 300, 240, na * ra, t=t)
            font(ctx, 26, "Black"); text(ctx, "DICGC", 1340, 940, A_(AMBER2, na * ra), align="center", spacing=4)
            ya = P(t, W_(18, "nineteen") - 0.3, W_(18, "nineteen") + 0.8)
            if ya > 0:
                bubble(ctx, 1150, 380, 380, 120, na * clamp(ya * 3))
                font(ctx, 20, "Bold"); text(ctx, "STARTED IN", 1340, 418, A_(MUTED, na * ya), align="center", spacing=3)
                odometer(ctx, "1962", 1340, 482, 64, AMBER2, ya)
        ca = P(t, t19 - 0.2, t19 + 0.4)
        if ca > 0:
            money_stack(ctx, 1340, 876, 1, 90, 20, na * ca)
            bubble(ctx, 1110, 560, 460, 110, na * ca)
            font(ctx, 20, "Bold"); text(ctx, "COVER IN 1962, PER DEPOSITOR", 1340, 596, A_(MUTED, na * ca), align="center", spacing=2)
            odometer(ctx, "₹1,500", 1340, 652, 54, AMBER2, P(t, W_(19, "thousand") - 0.4, W_(19, "thousand") + 0.6))
    ba = P(t, t20 - 0.2, t20 + 0.3) * (1 - P(t, t22 - 0.3, t22))
    if ba > 0:
        sp = P(t, t21 - 0.2, t21 + 0.4, eio)
        font(ctx, 30, "Black"); text(ctx, "ALMOST EVERY BANK IS COVERED", 960, 262, A_(WHITE, ba), align="center", spacing=3)
        for k, (lab, w_) in enumerate(TYPES):
            q = P(t, W_(20, w_) - 0.3, W_(20, w_) + 0.2, eback)
            if q <= 0: continue
            col_, row = k % 4, k // 4
            x = 330 + col_ * 420 + (210 if row else 0); y = mix(440 + row * 120, 330 + row * 66, sp)
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.12) * mix(1, 0.7, sp)); ctx.translate(-x, -y)
            chip(ctx, lab, x, y, ba, size=30, fill=0.2); ctx.restore()
        if sp > 0:
            n = int(1950 * P(t, t21 + 0.1, W_(21, "fifty") + 0.4, eio))
            cols = 100
            for k in range(n):
                i, j = k % cols, k // cols
                ctx.set_source_rgba(*(AMBER if k < 124 else hexc("6FA8DC"))[:3], ba * sp)
                ctx.rectangle(362 + i * 12, 500 + j * 12, 9, 9)
            ctx.fill()
            odometer(ctx, "1,950", 960, 840, 84, AMBER2, P(t, W_(21, "thousand") - 0.4, W_(21, "fifty") + 0.6))
            font(ctx, 22, "Bold"); text(ctx, "INSURED BANKS, 31 MARCH 2026", 960, 900, A_(MUTED, ba * sp * P(t, W_(21, "fifty"), W_(21, "fifty") + 0.4)), align="center", spacing=3)
            font(ctx, 20, "Bold")
            text(ctx, "COMMERCIAL 124", 362, 482, A_(AMBER2, ba * sp * P(t, W_(21, "fifty"), W_(21, "fifty") + 0.4)), spacing=2)
            text(ctx, "COOPERATIVE 1,826", 1559, 482, A_(hexc("6FA8DC"), ba * sp * P(t, W_(21, "fifty"), W_(21, "fifty") + 0.4)), align="right", spacing=2)
    pa = P(t, t22 - 0.2, t22 + 0.3) * (1 - P(t, t23 - 0.3, t23))
    if pa > 0:
        figure(ctx, 700, 820, 120, hexc("DCE4F0"), pa)
        for k, (s_, w_) in enumerate((("YOU PAY NOTHING", "pay"), ("NO NEED TO SIGN UP", "sign"))):
            q = P(t, W_(22, w_) - 0.3, W_(22, w_) + 0.2)
            tick_mark(ctx, 980, 450 + k * 150, 46, q, col=GREEN)
            font(ctx, 44, "Black"); text(ctx, s_, 1050, 466 + k * 150, A_(WHITE, pa * q), spacing=2)
    fa = P(t, t23 - 0.2, t23 + 0.3)
    if fa > 0:
        e = 1 - P(t, t24 - 0.3, t24)
        if e > 0:
            bank(ctx, 480, 860, 230, fa * e)
            stand(ctx, 1440, 860, 360, fa * e); cloche(ctx, 1440, 860, 360, 300, fa * e, t=t)
            font(ctx, 26, "Black"); text(ctx, "DICGC", 1440, 920, A_(AMBER2, fa * e), align="center", spacing=4)
            for k in range(9):
                u = ((t - t23) * 0.8 + k / 9) % 1.0
                if t - t23 < k / 9 / 0.8: continue
                x = mix(700, 1300, u); y = 560 - 220 * math.sin(math.pi * u)
                ctx.set_source_rgba(*AMBER[:3], fa * e); ctx.new_path(); ctx.arc(x, y, 18, 0, 6.283); ctx.fill()
                ctx.set_source_rgba(*AMBER2[:3], fa * e); ctx.new_path(); ctx.arc(x - 4, y - 4, 8, 0, 6.283); ctx.fill()
            chip(ctx, "BANKS PAY A SMALL FEE: THE PREMIUM", 960, 220, fa * e * P(t, W_(23, "premium") - 0.3, W_(23, "premium")), size=30, fill=0.2)
        ga = P(t, t24 - 0.2, t24 + 0.3)
        if ga > 0:
            ctx.set_source_rgba(*NOTE[:3], ga); rrect(ctx, 300, 380, 520, 260, 22); ctx.fill()
            ctx.set_source_rgba(*NOTE2[:3], ga); ctx.set_line_width(6); rrect(ctx, 318, 398, 484, 224, 16); ctx.stroke()
            font(ctx, 110, "Black"); rtext(ctx, "₹100", 560, 560, A_(WHITE, ga), align="center")
            font(ctx, 22, "Bold"); text(ctx, "OF DEPOSITS", 560, 690, A_(MUTED, ga), align="center", spacing=3)
            arrow(ctx, 860, 510, 1060, 510, P(t, W_(24, "twelve") - 0.4, W_(24, "twelve")) * ga, AMBER, 6, 18)
            q = P(t, W_(24, "twelve") - 0.3, W_(24, "twelve") + 0.3, eback)
            if q > 0:
                ctx.save(); ctx.translate(1230, 510); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-1230, -510)
                ctx.set_source_rgba(*hexc("C9D3E0")[:3], ga); ctx.new_path(); ctx.arc(1230, 510, 110, 0, 6.283); ctx.fill()
                ctx.set_source_rgba(*hexc("8D99AE")[:3], ga); ctx.set_line_width(8); ctx.new_path(); ctx.arc(1230, 510, 96, 0, 6.283); ctx.stroke()
                font(ctx, 64, "Black"); text(ctx, "12", 1230, 520, A_(INK, ga), align="center")
                font(ctx, 22, "Black"); text(ctx, "PAISE", 1230, 560, A_(INK, ga), align="center", spacing=3); ctx.restore()
            font(ctx, 26, "Black"); text(ctx, "A YEAR, AT MOST", 1230, 680, A_(AMBER2, ga * P(t, W_(24, "year") - 0.3, W_(24, "year"))), align="center", spacing=3)
            sa = P(t, W_(24, "safer") - 0.3, W_(24, "safer") + 0.3)
            if sa > 0:
                bubble(ctx, 460, 790, 1000, 100, sa * ga)
                font(ctx, 32, "Black"); text(ctx, "SAFER BANKS CAN PAY LESS", 960, 852, A_(GREEN, sa * ga), align="center", spacing=3)
            font(ctx, 22, "Bold"); text(ctx, "SINCE APRIL 2026", 960, 300, A_(MUTED, ga), align="center", spacing=4)
    ctx.restore()
    q_heading(ctx, t, t16, t17 - 0.05, 1, "Who holds the cover?")
    src_about(ctx, P(t, t18, t18 + 0.4) * (1 - P(t, t20 - 0.4, t20)))
    src_dicgc(ctx, P(t, t21, t21 + 0.4) * (1 - P(t, t22 - 0.4, t22)) + P(t, t24, t24 + 0.4) * (1 - P(t, t25 - 0.4, t25)))
ev(L(16) - 0.2, "whoosh", 0.3); ev(L(17) + 0.2, "paper", 0.3); ev(W_(17, "d", 1, 0.8) - 0.1, "impact", 0.4); ev(L(18) - 0.1, "slide", 0.35)
ev(W_(18, "owned") - 0.3, "swish", 0.35); ev(W_(18, "nineteen") - 0.3, "tick", 0.4); ev(W_(19, "thousand") - 0.4, "tick", 0.35)
for _l, _w in TYPES: ev(W_(20, _w) - 0.3, "pop", 0.3)
ev(L(21) + 0.1, "fill", 0.4); ev(W_(21, "thousand") - 0.4, "tick", 0.4); ev(L(22) - 0.1, "whoosh", 0.3)
ev(W_(22, "pay") - 0.3, "ding", 0.35); ev(W_(22, "sign") - 0.3, "ding", 0.35); ev(L(23) + 0.1, "coins", 0.45); ev(W_(23, "premium") - 0.3, "pop", 0.3)
ev(L(24) - 0.1, "whoosh", 0.3); ev(W_(24, "twelve") - 0.3, "coinflip", 0.45); ev(W_(24, "safer") - 0.3, "chime", 0.3)

# =========================================================== F  how tall (25-38)
def scene_tall(ctx, t):
    ts_ = [L(i) for i in range(25, 40)]
    t25, t26, t27, t28, t29, t30, t31, t32, t33, t34, t35, t36, t37, t38, t39 = ts_
    ctx.save(); cam(ctx, t, [(t25 - 0.3, 1.0, 960, 540), (t26, 1.0, 960, 560), (t26 + 1.2, 1.06, 960, 520), (t27, 1.0, 960, 560), (t28, 1.0, 960, 560),
                             (t29, 1.03, 900, 560), (t30, 1.0, 960, 560), (t32, 1.0, 960, 560), (t33, 1.04, 960, 540), (t34, 1.0, 960, 540),
                             (t35, 1.0, 960, 560), (t37, 1.02, 960, 560), (t38, 1.02, 1060, 560), (t39, 1.0, 960, 540)], wob=0.4)
    BASE = 840; UNIT = 52    # one lakh = one bundle 52 px high
    # the limit, then its history
    la = P(t, t26 - 0.2, t26 + 0.3) * (1 - P(t, t28 - 0.3, t28))
    if la > 0:
        hist = P(t, t27 - 0.1, t27 + 0.2)
        grow = P(t, W_(27, "raised") - 0.2, W_(27, "february") + 0.2, eio)
        lakhs = mix(1, 5, grow) if hist > 0 else 5
        dh = lakhs * UNIT + 40
        stand(ctx, 960, BASE, 420, la)
        nb = 5 if hist <= 0 else max(1, int(round(lakhs)))
        for k in range(nb): note_bundle(ctx, 960 + (2 if k % 2 else -2), BASE - 4 - UNIT / 2 - k * UNIT, 240, UNIT - 6, la)
        cloche(ctx, 960, BASE, 420, dh, la, t=t, ring=AMBER, lift=drop(t, t26 + 0.3, 600) if hist <= 0 else 0)
        ruler(ctx, 680, BASE, 5 * UNIT, la, 5, ["0", "1 LAKH", "2", "3", "4", "5 LAKH"])
        ctx.set_source_rgba(*AMBER[:3], 0.7 * la); ctx.set_dash([10, 8]); ctx.set_line_width(3)
        ctx.move_to(680, BASE - dh + 40); ctx.line_to(1200, BASE - dh + 40); ctx.stroke(); ctx.set_dash([])
        if hist <= 0:
            odometer(ctx, "₹5 LAKH", 1450, 450, 90, AMBER2, P(t, W_(26, "five") - 0.3, W_(26, "five") + 0.6))
            font(ctx, 24, "Bold"); text(ctx, "FOR EACH DEPOSITOR", 1450, 510, A_(WHITE, la * P(t, W_(26, "depositor") - 0.3, W_(26, "depositor"))), align="center", spacing=2)
            text(ctx, "IN EACH BANK", 1450, 546, A_(AMBER2, la * P(t, W_(26, "bank") - 0.3, W_(26, "bank"))), align="center", spacing=2)
        else:
            yr = "1993" if grow < 0.5 else "2020"
            font(ctx, 72, "Black"); text(ctx, yr, 1450, 470, A_(AMBER2, la * hist), align="center")
            font(ctx, 26, "Bold"); text(ctx, "₹1 LAKH" if grow < 0.5 else "₹5 LAKH, FROM 4 FEBRUARY", 1450, 530, A_(WHITE, la * hist), align="center", spacing=2)
            if grow < 0.5: text(ctx, "FROM 1993", 1450, 570, A_(MUTED, la * hist), align="center", spacing=2)
    # one bank, many branches, one cover
    ba = P(t, t28 - 0.2, t28 + 0.3) * (1 - P(t, t30 - 0.3, t30))
    if ba > 0:
        ex = P(t, t29 - 0.2, t29 + 0.3)
        for k in range(3):
            x = 360 + k * 260
            bank(ctx, x, 470, 90, ba * (1 - ex), label="BRANCH")
            arrow(ctx, x, 500, 1240, 560, ba * (1 - ex) * P(t, W_(28, "branches") - 0.4 + 0.15 * k, W_(28, "branches") + 0.1 + 0.15 * k), AMBER, 4, 14, curve=0.1)
        font(ctx, 28, "Black"); text(ctx, "ALL YOUR ACCOUNTS IN ONE BANK ADD UP", 640, 260, A_(WHITE, ba * (1 - ex)), align="center", spacing=1)
        # the example: 3 + 4 = 7 under a 5 lakh cover
        n_sav = 3 if ex > 0 else 2; n_fd = 4 if ex > 0 else 2
        qs = P(t, W_(29, "three") - 0.3, W_(29, "three") + 0.6); qf = P(t, W_(29, "four") - 0.3, W_(29, "four") + 0.6)
        dh = 5 * UNIT + 40
        stand(ctx, 1260, BASE, 440, ba)
        def stack(clip):
            ns = int(round(n_sav * (qs if ex > 0 else 1))); nf = int(round(n_fd * (qf if ex > 0 else 1)))
            for k in range(ns + nf):
                y = BASE - 4 - UNIT / 2 - k * UNIT
                c = NOTE if k < ns else hexc("6FA8DC")
                if k >= 5: c = CORAL
                note_bundle(ctx, 1260 + (2 if k % 2 else -2), y, 250, UNIT - 6, ba, c)
        stack(False)
        cloche(ctx, 1260, BASE, 440, dh, ba, t=t, ring=AMBER)
        ctx.save(); ctx.rectangle(900, -400, 800, BASE - dh - 8 + 400); ctx.clip(); stack(True); ctx.restore()
        if ex > 0:
            example_tag(ctx, ba * ex)
            font(ctx, 26, "Black")
            text(ctx, "SAVINGS  ₹3 LAKH", 560, 500, A_(NOTE, ba * qs), spacing=2) if False else rtext(ctx, "SAVINGS ₹3 LAKH", 560, 470, A_(NOTE, ba * qs), align="center")
            rtext(ctx, "FIXED DEPOSIT ₹4 LAKH", 560, 530, A_(hexc("6FA8DC"), ba * qf), align="center")
            ctx.set_source_rgba(*WHITE[:3], 0.5 * ba * qf); ctx.rectangle(360, 560, 400, 3); ctx.fill()
            font(ctx, 34, "Black"); rtext(ctx, "TOTAL ₹7 LAKH", 560, 615, A_(WHITE, ba * P(t, W_(29, "seven") - 0.6, W_(29, "seven") - 0.2)), align="center")
            rtext(ctx, "COVERED ₹5 LAKH", 560, 680, A_(AMBER2, ba * P(t, W_(29, "five") - 0.3, W_(29, "five"))), align="center")
            ca = P(t, W_(29, "seven") - 0.3, W_(29, "seven") + 0.2)
            if ca > 0: chip(ctx, "₹2 LAKH STICKS OUT", 1260, BASE - 7 * UNIT - 60, ca * ba, col=CORAL, size=26, fill=0.3, tcol=WHITE)
    # different banks, separate covers
    sa = P(t, t30 - 0.2, t30 + 0.3) * (1 - P(t, t32 - 0.3, t32))
    if sa > 0:
        for k, (x, lab) in enumerate(((620, "BANK A"), (1300, "BANK B"))):
            q = P(t, t30 + 0.2 * k, t30 + 0.5 + 0.2 * k, eback)
            ctx.save(); ctx.translate(x, BASE); SCy(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -BASE)
            covered(ctx, t, x, BASE, 5, 240, 420, 5 * UNIT + 40, t30 + 0.5 + 0.3 * k, sa, col=NOTE)
            ctx.restore()
            font(ctx, 30, "Black"); text(ctx, lab, x, BASE + 104, A_(WHITE, sa * clamp(q)), align="center", spacing=3)
            tq = P(t, W_(31, "full") - 0.4 + 0.2 * k, W_(31, "full") + 0.1 + 0.2 * k)
            tick_mark(ctx, x + 250, 420, 50, tq, col=GREEN)
        font(ctx, 30, "Black"); text(ctx, "DIFFERENT BANKS ARE COVERED SEPARATELY", 960, 262, A_(WHITE, sa), align="center", spacing=1)
        chip(ctx, "₹5 LAKH + ₹5 LAKH, BOTH IN FULL", 960, 330, sa * P(t, W_(31, "full") - 0.3, W_(31, "full")), col=GREEN, size=28, fill=0.25)
    # speed
    pa = P(t, t32 - 0.2, t32 + 0.3) * (1 - P(t, t35 - 0.3, t35))
    if pa > 0:
        cx, cy, r = 600, 560, 190
        ctx.set_source_rgba(*hexc("1A2A47")[:3], pa); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], pa); ctx.set_line_width(10); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()
        ctx.rectangle(cx - 22, cy - r - 46, 44, 30); ctx.fill()
        sw = P(t, t33, W_(33, "ninety") + 0.3, eio)
        ctx.set_source_rgba(*AMBER[:3], 0.35 * pa); ctx.move_to(cx, cy); ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r - 16, -math.pi / 2, -math.pi / 2 + 6.283 * sw); ctx.close_path(); ctx.fill()
        for k in range(12):
            an = k * 6.283 / 12
            ctx.set_source_rgba(*WHITE[:3], pa); ctx.set_line_width(5)
            ctx.move_to(cx + math.cos(an) * (r - 30), cy + math.sin(an) * (r - 30)); ctx.line_to(cx + math.cos(an) * (r - 12), cy + math.sin(an) * (r - 12)); ctx.stroke()
        an = -math.pi / 2 + (t - t32) * 2.4
        ctx.set_source_rgba(*CORAL[:3], pa); ctx.set_line_width(7); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(an) * (r - 40), cy + math.sin(an) * (r - 40)); ctx.stroke()
        ctx.new_path(); ctx.arc(cx, cy, 12, 0, 6.283); ctx.fill()
        font(ctx, 34, "Black"); text(ctx, "SPEED MATTERS TOO", 600, 860, A_(WHITE, pa), align="center", spacing=3)
        lw = P(t, t33 - 0.2, t33 + 0.3) * (1 - 0.85 * P(t, t34 - 0.3, t34 + 0.1))
        if lw > 0:
            chip(ctx, "LAW CHANGED IN 2021", 1330, 300, lw * pa, size=28, fill=0.2)
            font(ctx, 24, "Bold"); text(ctx, "IF THE RESERVE BANK STOPS A WEAK BANK", 1330, 410, A_(MUTED, lw * pa), align="center", spacing=2)
            text(ctx, "FROM PAYING, INSURED DEPOSITORS ARE PAID", 1330, 446, A_(MUTED, lw * pa), align="center", spacing=2)
            odometer(ctx, "90", 1260, 620, 190, AMBER2, P(t, W_(33, "ninety") - 0.4, W_(33, "ninety") + 0.6))
            font(ctx, 54, "Black"); text(ctx, "DAYS", 1440, 610, A_(WHITE, lw * pa * P(t, W_(33, "days") - 0.3, W_(33, "days"))), spacing=3)
            font(ctx, 24, "Bold"); text(ctx, "AT MOST", 1330, 690, A_(AMBER2, lw * pa * P(t, W_(33, "days"), W_(33, "days") + 0.3)), align="center", spacing=4)
        oa = P(t, t34 - 0.2, t34 + 0.3)
        if oa > 0:
            dim(ctx, 0.7 * oa)
            for k in range(9):
                q = P(t, t34 + 0.15 * k, t34 + 0.4 + 0.15 * k)
                if q <= 0: continue
                calendar_page(ctx, 420 + (k % 5) * 270 + (k // 5) * 135, 470 + (k // 5) * 200 + (1 - q) * 60, 90, ["2010", "2012", "2014", "2015", "2016", "2017", "2018", "2019", "2020"][k], oa * q, lit=0.3)
            font(ctx, 40, "Black"); text(ctx, "BEFORE: OFTEN MUCH LONGER WAITS", 960, 330, A_(CORAL, oa * P(t, W_(34, "longer") - 0.4, W_(34, "longer"))), align="center", spacing=2)
            font(ctx, 18, "Bold"); text(ctx, "ILLUSTRATION", 960, 940, A_(MUTED, oa), align="center", spacing=3)
    # how it works: the 45 + 45 day timeline
    ha = P(t, t35 - 0.2, t35 + 0.3)
    if ha > 0:
        font(ctx, 30, "Black"); text(ctx, "HERE IS HOW IT WORKS", 960, 270, A_(AMBER2, ha), align="center", spacing=6)
        sh = P(t, W_(36, "stops") - 0.2, W_(36, "stops") + 0.4, eio)
        bank(ctx, 960, 610, 150, ha * P(t, t36 - 0.2, t36 + 0.3), label="CO-OP BANK", shut=sh)
        if t > W_(36, "trouble") - 0.3: example_tag(ctx, ha * P(t, t36, t36 + 0.4))
        pr = 0.0
        if t > t37 - 0.2: pr = 0.5 * P(t, t37, W_(37, "list") + 0.2, eio)
        if t > t38 - 0.2: pr = 0.5 + 0.5 * P(t, t38, W_(38, "paid") + 0.2, eio)
        marks = [(0, "BANK STOPPED", "FROM PAYING OUT", P(t, W_(36, "stops") - 0.2, W_(36, "stops") + 0.2)),
                 (45, "LIST OF DEPOSITORS", "SENT BY THE BANK", P(t, W_(37, "list") - 0.3, W_(37, "list"))),
                 (90, "DEPOSITORS PAID", "UP TO ₹5 LAKH EACH", P(t, W_(38, "paid") - 0.3, W_(38, "paid")))]
        day_line(ctx, 360, 1560, 800, pr, ha * P(t, t36, t36 + 0.4), marks, t)
        if pr > 0.99:
            for k in range(6):
                q = P(t, W_(38, "paid") + 0.05 * k, W_(38, "paid") + 0.4 + 0.05 * k)
                note_bundle(ctx, 1560 + (k - 2.5) * 36, 690 - 40 * q - k * 6, 80, 22, ha * q, NOTE, rot=0.2 * (k - 2.5) / 2.5)
    ctx.restore()
    q_heading(ctx, t, t25, t26 - 0.05, 2, "How tall is the cover?")
    src_dicgc(ctx, P(t, t26, t26 + 0.4) * (1 - P(t, t28 - 0.4, t28)) + P(t, t33, t33 + 0.4) * (1 - P(t, t34 - 0.4, t34)))
ev(L(25) - 0.2, "whoosh", 0.3); ev(L(26) + 0.3, "glass", 0.55); ev(W_(26, "five") - 0.3, "tick", 0.4)
ev(L(27) - 0.1, "flip", 0.35); ev(W_(27, "raised") - 0.2, "rise", 0.45); ev(W_(27, "february"), "ding", 0.35)
ev(L(28) - 0.2, "whoosh", 0.3); ev(W_(28, "branches") - 0.4, "swish", 0.35)
ev(W_(29, "three") - 0.3, "stack", 0.35); ev(W_(29, "four") - 0.3, "stack", 0.35); ev(W_(29, "seven") - 0.3, "error", 0.4)
ev(L(30) - 0.1, "whoosh", 0.3); ev(L(30) + 0.5, "glass", 0.45); ev(L(30) + 0.8, "glass", 0.4); ev(W_(31, "full") - 0.4, "ding", 0.35); ev(W_(31, "full") - 0.2, "ding", 0.35)
ev(L(32) - 0.1, "stopwatch", 0.5); ev(L(33) - 0.1, "paper", 0.3); ev(W_(33, "ninety") - 0.4, "tick", 0.4); ev(L(34) - 0.1, "flip", 0.3)
for _k in range(9): ev(L(34) + 0.15 * _k, "paper", 0.12)
ev(L(35) - 0.1, "whoosh", 0.3); ev(W_(36, "stops") - 0.2, "rattle", 0.45); ev(L(37) - 0.1, "draw", 0.35); ev(W_(37, "list") - 0.3, "paper", 0.35)
ev(L(38) - 0.1, "draw", 0.35); ev(W_(38, "paid") - 0.2, "coins", 0.5); ev(W_(38, "paid"), "chime", 0.35)

# =========================================================== G  what sticks out (39-48)
def scene_out(ctx, t):
    t39, t40, t41, t42, t43, t44, t45, t46, t47, t48, t49 = (L(i) for i in range(39, 50))
    ctx.save(); cam(ctx, t, [(t39 - 0.3, 1.0, 960, 540), (t40, 1.04, 960, 540), (t41, 1.0, 960, 560), (t41 + 0.8, 1.06, 560, 560), (t42, 1.06, 560, 560),
                             (t42 + 0.8, 1.0, 960, 560), (t43, 1.05, 1100, 560), (t44, 1.05, 1100, 560), (t45, 1.0, 960, 560), (t46, 1.0, 960, 560),
                             (t47, 1.03, 960, 560), (t49, 1.0, 960, 540)], wob=0.4)
    sa = P(t, t40 - 0.2, t40 + 0.2) * (1 - P(t, t41 - 0.3, t41))
    if sa > 0: headline(ctx, "Here is the surprising part", 540, t, t40 - 0.1, 80, WHITE, hi={3}, a=sa)
    ma = P(t, t41 - 0.2, t41 + 0.3) * (1 - P(t, t46 - 0.3, t46))
    if ma > 0:
        # left: accounts
        font(ctx, 30, "Black"); text(ctx, "BY NUMBER OF ACCOUNTS", 560, 270, A_(WHITE, ma), align="center", spacing=3)
        waffle(ctx, 340, 375, 36, 97, P(t, t41, W_(41, "hundred") + 0.3), CORAL, AMBER, ma, order_from_end=False, gap=8)
        cloche(ctx, 560, 840, 540, 510, ma * P(t, W_(41, "fit") - 0.2, W_(41, "fit") + 0.3), lift=drop(t, W_(41, "fit"), 600), t=t)
        odometer(ctx, "97 OUT OF 100", 560, 910, 54, AMBER2, P(t, W_(41, "ninety") - 0.4, W_(41, "ninety") + 0.6))
        font(ctx, 22, "Bold"); text(ctx, "FULLY UNDER THE COVER", 560, 960, A_(MUTED, ma * P(t, W_(41, "fully") - 0.3, W_(41, "fully"))), align="center", spacing=3)
        # right: money
        ra = P(t, t42 - 0.2, t42 + 0.4)
        if ra > 0:
            font(ctx, 30, "Black"); text(ctx, "BY AMOUNT OF MONEY", 1300, 270, A_(WHITE, ma * ra), align="center", spacing=3)
            n = 18; bh = 30; base = 880; dh = int(0.41 * n * bh)
            stand(ctx, 1300, base, 360, ma * ra)
            g = P(t, t42, LE(42) + 0.2, eio)
            def col_stack():
                for k in range(int(math.ceil(n * g))):
                    y = base - 4 - bh / 2 - k * bh
                    c = NOTE if (y - bh / 2 >= base - dh - 1 or t < t44 - 0.3) else mixc(NOTE, CORAL, P(t, t44 - 0.3, t44 + 0.3))
                    note_bundle(ctx, 1300 + (2 if k % 2 else -2), y, 220, bh - 5, ma * ra, c)
            col_stack()
            cloche(ctx, 1300, base, 340, dh + 18, ma * ra * P(t, t43 - 0.2, t43 + 0.2), lift=drop(t, t43 + 0.2, 500), t=t, ring=AMBER)
            ctx.save(); ctx.rectangle(1020, -400, 600, base - dh - 18 - 8 + 400); ctx.clip(); col_stack(); ctx.restore()
            if t > t43 - 0.3:
                bubble(ctx, 1520, 690, 360, 150, ma * P(t, t43 - 0.3, t43))
                font(ctx, 20, "Bold"); text(ctx, "INSURED DEPOSITS", 1700, 730, A_(MUTED, ma), align="center", spacing=2)
                odometer(ctx, "₹104", 1700, 790, 58, AMBER2, P(t, W_(43, "hundred") - 0.4, W_(43, "four") + 0.6))
                font(ctx, 20, "Bold"); text(ctx, "LAKH CRORE, SEPT 2025", 1700, 824, A_(WHITE, ma * P(t, W_(43, "crore") - 0.3, W_(43, "crore"))), align="center", spacing=2)
            if t > t44 - 0.3:
                q = P(t, t44 - 0.3, t44 + 0.2)
                bubble(ctx, 1520, 330, 360, 150, ma * q)
                odometer(ctx, "41", 1620, 430, 90, AMBER2, P(t, W_(44, "forty") - 0.4, W_(44, "forty") + 0.6))
                font(ctx, 20, "Bold"); text(ctx, "OUT OF", 1760, 390, A_(WHITE, ma * q), align="center", spacing=2); text(ctx, "EVERY ₹100", 1730, 392, A_(WHITE, ma * q), align="center", spacing=2) if False else rtext(ctx, "EVERY ₹100", 1765, 430, A_(WHITE, ma * q), align="center")
                font(ctx, 18, "Bold"); text(ctx, "UNDER THE COVER", 1700, 462, A_(MUTED, ma * q), align="center", spacing=2)
            ba = P(t, t45 - 0.2, t45 + 0.4)
            if ba > 0:
                for k, (ic, lab, w_) in enumerate((("factory", "COMPANIES", "companies"), ("savings", "BIG SAVINGS", "big"))):
                    q = P(t, W_(45, w_) - 0.3, W_(45, w_) + 0.2, eback)
                    if q <= 0: continue
                    x = 1010; y = 430 + 220 * k
                    ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                    ctx.set_source_rgba(*CORAL[:3], 0.9 * ma); ctx.new_path(); ctx.arc(x, y, 58, 0, 6.283); ctx.fill()
                    icon(ctx, ic, x, y, 64, WHITE, ma); ctx.restore()
                    font(ctx, 22, "Black"); text(ctx, lab, x, y + 92, A_(WHITE, ma * clamp(q)), align="center", spacing=2)
                chip(ctx, "ABOVE THE COVER", 1700, 560, ma * ba * P(t, W_(45, "sticks") - 0.3, W_(45, "sticks")), col=CORAL, size=26, fill=0.3, tcol=WHITE)
    # not a bank deposit at all
    na = P(t, t46 - 0.2, t46 + 0.3)
    if na > 0:
        covered(ctx, t, 960, 840, 4, 220, 380, 280, None, na)
        cloche(ctx, 960, 840, 380, 280, na, t=t, ring=AMBER)
        font(ctx, 26, "Black"); text(ctx, "BANK DEPOSITS", 960, 932, A_(AMBER2, na), align="center", spacing=3)
        font(ctx, 30, "Black"); text(ctx, "NOT EVERYTHING IS A BANK DEPOSIT", 960, 262, A_(WHITE, na), align="center", spacing=2)
        items = [("MUTUAL FUNDS", 47, "mutual", 330, 470, hexc("9C6ADE")), ("SHARES", 47, "shares", 330, 760, BLUE),
                 ("BONDS", 47, "bonds", 1590, 470, hexc("3CA58C")), ("FINANCE COMPANIES", 48, "finance", 1590, 760, hexc("E07B53"))]
        for lab, li, w_, x, y, c in items:
            q = P(t, W_(li, w_) - 0.3, W_(li, w_) + 0.2, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            card(ctx, x, y, 380, 200, lab, "NOT BANKS" if w_ == "finance" else "", na, col=c)
            ctx.restore()
            cross_mark(ctx, x + 180, y - 90, 34, P(t, W_(li, "covered" if li == 47 else "either") - 0.3 + 0.1 * (x > 960), W_(li, "covered" if li == 47 else "either") + 0.1 + 0.1 * (x > 960)))
        if t > W_(47, "covered") - 0.2:
            chip(ctx, "NOT COVERED BY THIS INSURANCE", 960, 332, na * P(t, W_(47, "covered") - 0.3, W_(47, "covered")), col=CORAL, size=26, fill=0.3, tcol=WHITE)
    ctx.restore()
    q_heading(ctx, t, t39, t40 - 0.05, 3, "What sticks out?")
    src_dicgc(ctx, P(t, t41, t41 + 0.4) * (1 - P(t, t46 - 0.4, t46)))
ev(L(39) - 0.2, "whoosh", 0.3); ev(L(40) - 0.1, "riser", 0.35); ev(L(41) + 0.1, "fill", 0.35); ev(W_(41, "fit") - 0.3, "whoosh", 0.3); ev(W_(41, "fit"), "glass", 0.5)
ev(W_(41, "ninety") - 0.4, "tick", 0.35); ev(L(42) - 0.1, "slide", 0.35); ev(L(42) + 0.2, "stack", 0.4); ev(L(43) + 0.2, "glass", 0.55); ev(W_(43, "hundred") - 0.4, "tick", 0.4)
ev(L(44) - 0.3, "error", 0.35); ev(W_(44, "forty") - 0.4, "tick", 0.35); ev(W_(45, "companies") - 0.3, "pop", 0.35); ev(W_(45, "big") - 0.3, "pop", 0.35)
ev(L(46) - 0.1, "whoosh", 0.3)
for _w in ("mutual", "shares", "bonds"): ev(W_(47, _w) - 0.3, "pop", 0.35)
ev(W_(47, "covered") - 0.3, "error", 0.35); ev(W_(48, "finance") - 0.3, "pop", 0.35); ev(W_(48, "either") - 0.3, "error", 0.3)

# =========================================================== H  how often is it used (49-51)
def scene_used(ctx, t):
    t49, t50, t51, t52 = L(49), L(50), L(51), L(52)
    ctx.save(); cam(ctx, t, [(t49 - 0.3, 1.04, 960, 540), (t50, 1.0, 960, 540), (t51, 1.03, 960, 560), (t52, 1.0, 960, 540)], wob=0.4)
    ha = P(t, t49 - 0.2, t49 + 0.2) * (1 - P(t, t50 - 0.3, t50))
    if ha > 0: headline(ctx, "How often is the cover used?", 540, t, t49 - 0.1, 76, WHITE, hi={2}, a=ha)
    ca = P(t, t50 - 0.2, t50 + 0.3)
    if ca > 0:
        font(ctx, 24, "Bold"); text(ctx, "CLAIMS PAID IN 2025-26", 960, 250, A_(MUTED, ca), align="center", spacing=4)
        odometer(ctx, "₹1,988", 880, 420, 150, AMBER2, P(t, W_(50, "thousand") - 0.5, W_(50, "eighty") + 0.6))
        font(ctx, 60, "Black"); text(ctx, "CRORE", 1215, 415, A_(WHITE, ca * P(t, W_(50, "crore") - 0.3, W_(50, "crore"))), align="left", spacing=2)
        sp = P(t, t51 - 0.2, t51 + 0.4)
        if sp > 0:
            for k, (lab, v, c, w_) in enumerate((("COOPERATIVE BANKS", 1.0, AMBER, "cooperative"), ("COMMERCIAL BANKS", 0.0, MUTED, "commercial"))):
                y = 600 + k * 150
                q = P(t, W_(51, w_) - 0.3, W_(51, w_) + 0.6, eo5)
                font(ctx, 28, "Black"); text(ctx, lab, 330, y + 12, A_(WHITE, ca * sp), spacing=2)
                ctx.set_source_rgba(*SLATE[:3], 0.5 * ca * sp); rrect(ctx, 760, y - 30, 900, 60, 30); ctx.fill()
                if v > 0:
                    ctx.set_source_rgba(*c[:3], ca * sp); rrect(ctx, 760, y - 30, 900 * v * q, 60, 30); ctx.fill()
                font(ctx, 30, "Black"); text(ctx, "ALL OF IT" if v > 0 else "NONE", 1700, y + 12, A_(AMBER2 if v > 0 else MUTED, ca * sp * q), spacing=2)
    ctx.restore()
    src_dicgc(ctx, P(t, t50, t50 + 0.4) * (1 - P(t, t52 - 0.4, t52)))
ev(L(49) - 0.2, "riser", 0.3); ev(L(50) - 0.1, "paper", 0.3); ev(W_(50, "thousand") - 0.5, "tick", 0.45); ev(W_(51, "cooperative") - 0.3, "fill", 0.4); ev(W_(51, "none") - 0.2, "error", 0.3)

# =========================================================== I  recap (52-56)
RECAP = [("A GLASS COVER", "over your money in a bank", 53), ("WHO HOLDS IT", "DICGC, owned by the Reserve Bank, paid for by banks", 54),
         ("HOW TALL", "₹5 lakh per depositor per bank, paid within 90 days", 55), ("WHAT STICKS OUT", "most accounts fit; much of the money is above the cover", 56)]
def scene_recap(ctx, t):
    t52 = L(52)
    ctx.save(); cam(ctx, t, [(t52 - 0.3, 1.0, 960, 540), (L(56), 1.0, 960, 540), (L(57), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t52 - 0.2, t52 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 960 + (i - 1.5) * 420; y = 600
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 190, y - 230, 380, 460, 1.0, r=24, accent=AMBER)
        stand(ctx, x, y + 10, 200)
        if i == 0:
            money_stack(ctx, x, y + 6, 3, 120, 22); cloche(ctx, x, y + 10, 200, 160, 1.0, t=t)
        elif i == 1:
            money_stack(ctx, x, y + 6, 3, 120, 22); cloche(ctx, x, y + 10, 200, 160, 1.0, t=t)
            font(ctx, 22, "Black"); text(ctx, "DICGC", x, y - 175, A_(AMBER2, 1), align="center", spacing=3)
        elif i == 2:
            money_stack(ctx, x, y + 6, 5, 120, 22); cloche(ctx, x, y + 10, 200, 140, 1.0, t=t, ring=AMBER); ruler(ctx, x - 130, y + 10, 120, 1.0, 5)
        else:
            money_stack(ctx, x, y + 6, 9, 120, 22, over_y=y + 10 - 140); cloche(ctx, x, y + 10, 200, 140, 1.0, t=t)
            ctx.save(); ctx.rectangle(x - 150, y - 300, 300, 300 + 10 - 140 - 8); ctx.clip(); money_stack(ctx, x, y + 6, 9, 120, 22, over_y=y + 10 - 140); ctx.restore()
        font(ctx, 26, "Black"); text(ctx, big, x, y + 80, A_(AMBER2, 1), align="center")
        font(ctx, 20, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if rw(ctx, (cur + " " + wd).strip()) > 320: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): rtext(ctx, ln, x, y + 125 + j * 28, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (53, 54, 55, 56): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== J  take-away (57-58)
def scene_take(ctx, t):
    t57, t58 = L(57), L(58)
    ctx.save(); cam(ctx, t, [(t57 - 0.5, 1.0, 960, 540), (t58, 1.0, 960, 560), (LE(58) + 1, 1.06, 960, 560)], wob=0.4)
    ha = P(t, t57 - 0.1, t57 + 0.3) * (1 - P(t, t58 - 0.4, t58))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t57, 84, WHITE, hi={1}, a=ha)
    pa = P(t, t58 - 0.2, t58 + 0.4)
    if pa > 0:
        font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 190, A_(AMBER2, pa), align="center", spacing=6)
        font(ctx, 34, "Black"); text(ctx, "KNOW YOUR NUMBER", 960, 260, A_(WHITE, pa), align="center", spacing=4)
        for k, (x, n, lab) in enumerate(((480, 3, "BANK A"), (960, 6, "BANK B"), (1440, 2, "BANK C"))):
            q = P(t, W_(58, "add") - 0.3 + 0.3 * k, W_(58, "add") + 0.5 + 0.3 * k)
            covered(ctx, t, x, 800, n, 200, 340, 5 * 26 + 16, W_(58, "check") + 0.1 * k, pa, p=q)
            font(ctx, 26, "Black"); text(ctx, lab, x, 888, A_(WHITE, pa), align="center", spacing=3)
            if t > W_(58, "fits") - 0.2:
                if n <= 5: tick_mark(ctx, x + 150, 600, 40, P(t, W_(58, "fits") - 0.2 + 0.15 * k, W_(58, "fits") + 0.2 + 0.15 * k), col=GREEN)
                else: chip(ctx, "₹1 LAKH ABOVE", x, 560, pa * P(t, W_(58, "fits") - 0.2, W_(58, "fits") + 0.2), col=CORAL, size=24, fill=0.3, tcol=WHITE)
        font(ctx, 18, "Bold"); text(ctx, "EXAMPLE: ONE BUNDLE = ₹1 LAKH", 960, 960, A_(MUTED, pa), align="center", spacing=3) if False else rtext(ctx, "EXAMPLE: ONE BUNDLE = ₹1 LAKH", 960, 940, A_(MUTED, pa), align="center")
    ctx.restore()
ev(L(57) - 0.3, "riser", 0.4); ev(L(58) - 0.1, "whoosh", 0.3)
for _k in range(3): ev(W_(58, "add") - 0.3 + 0.3 * _k, "stack", 0.35)
for _k in range(3): ev(W_(58, "check") + 0.1 * _k, "glass", 0.4)
ev(W_(58, "fits") - 0.2, "chime", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(58) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: DICGC (owned by the Reserve Bank of India). Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(58) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(58) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.5, scene_shop, "cloche", 1.2), (L(8) - 0.3, scene_why, "whip", 0.34),
    (L(14) - 0.3, scene_q, "cut", 0.18), (L(16) - 0.4, scene_who, "cloche", 1.2),
    (L(25) - 0.3, scene_tall, "iris", 0.6), (L(39) - 0.4, scene_out, "cloche", 1.2),
    (L(49) - 0.3, scene_used, "focus", 0.6), (L(52) - 0.4, scene_recap, "wipe", 0.55),
    (L(57) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The sweet shop's glass cover"), (L(8), "Why a promise is needed"), (L(14), "Three questions"),
            (L(16), "Who holds the cover"), (L(25), "How tall is the cover"), (L(39), "What sticks out"),
            (L(49), "How often it is used"), (L(52), "Recap"), (L(57), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(58) + 0.5, DUR + 1)]
QSPAN = [(L(16), L(25)), (L(25), L(39)), (L(39), L(52))]
QLAB = ("WHO HOLDS IT", "HOW TALL", "WHAT STICKS OUT")
TRACK_END = L(52)
TRACK_HIDE = [(L(16) - 0.4, L(17) + 0.2), (L(25) - 0.3, L(26) + 0.2), (L(39) - 0.4, L(40) + 0.2), (L(49) - 0.3, L(52))]
LEAKS = [L(3) - 0.5, L(16) - 0.4, L(39) - 0.4, L(52) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(52), L(52) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "five"), W_(1, "ninety"), W_(18, "nineteen"), W_(21, "thousand"), W_(26, "five"), W_(33, "ninety"), W_(43, "hundred"), W_(50, "thousand")]
AUD = dict(drops=[L(2) - 0.4, W_(4, "cover", 0, 0.7) - 0.45, W_(29, "seven") - 0.4, L(42) - 0.4, W_(50, "thousand") - 0.5],
           progB=[(L(25), L(39))], progC=L(52), intro=L(3),
           beat=[(L(16) + 0.4, L(19) - 0.4), (L(20), L(22) - 0.4), (L(35), L(38) - 0.2), (L(46), L(49) - 0.4)],
           bass0=L(3) + 0.4, take=L(57),
           arp=[(L(3) + 0.4, L(6) - 0.4), (L(8), L(10) - 0.4), (L(30), L(32) - 0.4), (LE(58) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(53) + 0.2], outro=LE(58) + 0.9)
