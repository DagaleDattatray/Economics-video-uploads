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
from obj9 import coin
from obj14 import *
from fx3 import any_flag, waffle

def src_plfs(ctx, a): src_tag(ctx, "Source: MoSPI, PLFS Annual Report 2025 (usual status)", a)
def src_gva(ctx, a): src_tag(ctx, "Source: MoSPI, Second Advance Estimates 2025-26 (GVA, current prices)", a)
def src_census(ctx, a): src_tag(ctx, "Source: Agriculture Census 2021-22 (released Dec 2026)", a)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0, x=W / 2):
    kwords(ctx, s, x, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)
def bubble(ctx, x, y, w, h, a):
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * a); rrect(ctx, x, y, w, h, h / 2); ctx.fill()

def coin_grid(ctx, x, y, cell, n_hi, p, a, col_hi=CROP, col_lo=SLATE, gap=6):
    for k in range(100):
        i, j = k % 10, k // 10
        q = clamp((p * 130 - k) / 30)
        if q <= 0: continue
        c = col_hi if k < n_hi else col_lo
        cx = x + i * (cell + gap) + cell / 2; cy = y + j * (cell + gap) + cell / 2
        ctx.set_source_rgba(*c[:3], a); ctx.arc(cx, cy, cell / 2 * eback(q) * 0.85, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.arc(cx, cy, cell / 2 * eback(q) * 0.55, 0, 6.283); ctx.set_line_width(2); ctx.stroke()

def two_grids(ctx, t, tw, to, a, y0=300, labels=True):
    """43 of 100 workers (figures) beside 18 of 100 rupees (coins)"""
    if a <= 0: return
    font(ctx, 24, "Bold"); text(ctx, "OUT OF 100 WORKERS", 470, y0 - 25, A_(MUTED, a), align="center", spacing=3)
    waffle(ctx, 240, y0, 40, 43, P(t, tw - 0.2, tw + 1.4), SLATE, CROP, a, order_from_end=False)
    ob = P(t, to - 0.2, to + 0.3)
    if ob > 0:
        font(ctx, 24, "Bold"); rtext(ctx, "OUT OF ₹100 EARNED", 1450, y0 - 25, A_(MUTED, a * ob), align="center")
        coin_grid(ctx, 1220, y0, 40, 18, P(t, to - 0.2, to + 1.4), a * ob)
    if labels:
        odometer(ctx, "43 FARM", 470, y0 + 520, 52, hexc("7FD38C"), P(t, tw, tw + 0.9) * a)
        if ob > 0: odometer(ctx, "18 FROM FARMS", 1450, y0 + 520, 52, hexc("7FD38C"), P(t, to, to + 0.9) * a * ob)

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.08, 600, 560), (t1 - 0.3, 1.0, 620, 560), (t1 + 0.6, 1.0, 960, 560), (t3, 1.03, 960, 540)], wob=0.4)
    ga = (1 - P(t, t3 - 0.4, t3)) * (1 - 0.6 * P(t, t2 - 0.3, t2 + 0.2))
    two_grids(ctx, t, wt(0, "forty") - 0.3, wt(1, "eighteen") - 0.4, ga)
    ctx.restore()
    if t > t2 - 0.3 and t < t3:
        a = P(t, t2 - 0.3, t2 + 0.2) * (1 - P(t, t3 - 0.4, t3))
        bubble(ctx, 360, 470, 1200, 120, a)
        kwords(ctx, "Almost half the workers. Less than a fifth of the income.", W / 2, 548, t, t2 - 0.1, 40, WHITE, weight="Black", hi={2, 3, 6, 7, 8}, alpha=a)
    if t > t3 - 0.3:
        a = 1 - P(t, t4 - 0.4, t4)
        headline(ctx, "Why does that happen?", 470, t, t3 - 0.1, 76, WHITE, hi={3}, a=a)
        headline(ctx, "And what would change it?", 580, t, wt(3, "what") - 0.2, 56, AMBER2, a=a)
    src_plfs(ctx, P(t, 0.8, 1.3) * (1 - P(t, t3 - 0.4, t3)))
ev(0.3, "riser", 0.3); ev(wt(0, "forty") - 0.3, "beads", 0.5); ev(wt(1, "eighteen") - 0.4, "coins", 0.45)
boom_at(L(2) - 0.1, 0.4, 0.5); ev(L(3) - 0.1, "pop", 0.4)

# =========================================================== B  the cart (4-10)
SX0, SY0, SX1, SY1 = 120, 900, 1800, 640
ANG = math.atan2(SY0 - SY1, SX1 - SX0)
def on_slope(x): return SY0 - (x - SX0) * (SY0 - SY1) / (SX1 - SX0)
def cart_team(ctx, t, x, n, a, hi_from=99, hi_a=0.0, lean_hi=1.0, roll=0.0, walk_off=None):
    """cart at ground x with n pushers behind (downhill). pushers k>=hi_from can be highlighted;
    walk_off = (t0) makes the highlighted ones step away down the slope and fade"""
    cart(ctx, x, on_slope(x), 150, ANG, a, roll=roll)
    for k in range(n):
        px = x - 220 - k * 95
        off = 0
        if walk_off is not None and k >= hi_from:
            u = clamp((t - walk_off - 0.25 * (k - hi_from)) / 1.4)
            off = eio(u); px = px - off * 0 ;
            if u >= 1: continue
        col = SHIRTS[k % 6]
        hi = (k >= hi_from) and hi_a > 0
        if hi: glow(ctx, px, on_slope(px) - 80, 80, CORAL, 0.45 * hi_a)
        idle = hi and lean_hi < 0.5
        ox = 0; oy = 0
        if walk_off is not None and k >= hi_from:
            ox = -off * 260; oy = off * 60
        aa = a * (1 - (off if walk_off is not None and k >= hi_from else 0))
        pusher(ctx, px + ox, on_slope(px + ox) + oy, 92, col, aa, t, effort=1.0 if not idle else 0.2, ph=k * 1.3, idle=idle)

def speedo(ctx, x, y, r, v, a, label):
    if a <= 0: return
    ctx.set_source_rgba(0.03, 0.06, 0.13, 0.9 * a); ctx.arc(x, y, r + 16, 0, 6.283); ctx.fill()
    ctx.set_line_width(10)
    ctx.set_source_rgba(*SLATE[:3], a); ctx.arc(x, y, r, math.pi * 0.8, math.pi * 2.2); ctx.stroke()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(x, y, r, math.pi * 0.8, math.pi * (0.8 + 1.4 * v)); ctx.stroke()
    an = math.pi * (0.8 + 1.4 * v)
    ctx.set_source_rgba(*WHITE[:3], a); ctx.set_line_width(5); ctx.move_to(x, y); ctx.line_to(x + (r - 12) * math.cos(an), y + (r - 12) * math.sin(an)); ctx.stroke()
    font(ctx, 18, "Bold"); text(ctx, label, x, y + r + 44, A_(MUTED, a), align="center", spacing=2)

def scene_cart(ctx, t):
    t4, t5, t6, t7, t8, t9, t10, t11 = (L(i) for i in range(4, 12))
    ctx.save(); cam(ctx, t, [(t4 - 0.3, 1.1, 900, 640), (t5, 1.0, 960, 560), (t6, 1.0, 960, 560), (t7, 1.06, 900, 620),
                             (t8, 1.0, 960, 540), (t9, 1.0, 960, 560), (t10, 1.04, 960, 560)], wob=0.5)
    slope(ctx, SX0, SY0, SX1, SY1, 1.0)
    # the field at the top of the slope
    ctx.save(); ctx.translate(1560, 600); SCx(ctx, 1, 0.35); plot(ctx, -200, -120, 400, 240, 0.9, t); ctx.restore()
    # cart moving up at the same pace, whoever pushes
    prog = clamp((t - t5) / (t11 - t5))
    x = mix(1080, 1300, prog)
    n = 3 if t < t6 - 0.1 else 5
    hi_a = P(t, wt(7, "Two") - 0.2, wt(7, "Two") + 0.3) * (1 - P(t, t10 + 0.5, t11))
    walk = wt(9, "left") - 0.2 if t > wt(9, "left") - 0.2 and t < t10 else None
    if walk is not None:
        cart_team(ctx, t, x, 5, P(t, t4 - 0.2, t4 + 0.4), hi_from=3, hi_a=hi_a, roll=-t * 1.2, walk_off=walk)
    else:
        cart_team(ctx, t, x, n, P(t, t4 - 0.2, t4 + 0.4), hi_from=3, hi_a=hi_a, roll=-t * 1.2)
    if n == 5 and t < t7:
        q = P(t, t6 - 0.2, t6 + 0.4, eback)
        font(ctx, 30, "Black"); text(ctx, "5 PEOPLE, ONE FAMILY", 560, 560, A_(WHITE, clamp(q)), align="center", spacing=2)
    if t < t6 and t > t5 - 0.2:
        font(ctx, 30, "Black"); text(ctx, "NEEDS 3 PEOPLE", 820, 600, A_(WHITE, P(t, t5, t5 + 0.4) * (1 - P(t, t6 - 0.3, t6))), align="center", spacing=2)
    ctx.restore()
    # speed: same with 3 or 5
    sa = P(t, wt(7, "speed") - 0.3, wt(7, "speed") + 0.2) * (1 - P(t, t8 - 0.3, t8))
    if sa > 0:
        speedo(ctx, 1480, 330, 80, 0.5, sa, "SPEED WITH 3")
        speedo(ctx, 1730, 330, 80, 0.5 + 0.02 * P(t, wt(7, "speed"), wt(7, "speed") + 0.6), sa, "SPEED WITH 5")
    na = P(t, wt(7, "nothing") - 0.3, wt(7, "nothing") + 0.2) * (1 - P(t, t8 - 0.3, t8))
    if na > 0: callout(ctx, t, wt(7, "nothing") - 0.3, 600, 780, 420, 470, "they add almost nothing", CORAL, 28)
    if t > t8 - 0.3 and t < t9 + 0.2:
        a = P(t, t8 - 0.3, t8 + 0.2) * (1 - P(t, t9 - 0.2, t9 + 0.2))
        bubble(ctx, 360, 150, 1200, 200, a)
        font(ctx, 24, "Bold"); text(ctx, "ECONOMISTS CALL THIS", W / 2, 205, A_(MUTED, a), align="center", spacing=4)
        kwords(ctx, "DISGUISED UNEMPLOYMENT", W / 2, 300, t, wt(8, "disguised") - 0.2, 70, AMBER2, weight="Black", alpha=a)
    oa = P(t, wt(9, "produce") - 0.3, wt(9, "produce") + 0.2) * (1 - P(t, t10 - 0.3, t10))
    if oa > 0:
        meter(ctx, 1480, 260, 380, 36, 0.98, oa, label="FARM OUTPUT: ALMOST THE SAME") if False else None
        panel(ctx, 1260, 220, 560, 140, oa, r=20)
        font(ctx, 22, "Bold"); text(ctx, "FARM OUTPUT", 1300, 268, A_(MUTED, oa), spacing=3)
        ctx.set_source_rgba(*SLATE[:3], oa); rrect(ctx, 1300, 290, 480, 34, 10); ctx.fill()
        ctx.set_source_rgba(*CROP[:3], oa); rrect(ctx, 1300, 290, 480 * (0.98 - 0.02 * P(t, wt(9, "produce"), wt(9, "produce") + 1)), 34, 10); ctx.fill()
        font(ctx, 22, "Black"); text(ctx, "ALMOST THE SAME", 1780, 268, A_(hexc("7FD38C"), oa), align="right")
    if t > t10 - 0.3:
        a = P(t, t10 - 0.3, t10 + 0.2) * (1 - P(t, t11 - 0.3, t11))
        bubble(ctx, 360, 150, 1200, 170, a)
        kwords(ctx, "Not lazy.", W / 2, 225, t, t10 - 0.1, 48, WHITE, weight="Black", alpha=a)
        kwords(ctx, "Too many hands on too little work.", W / 2, 290, t, wt(10, "many") - 0.2, 46, AMBER2, weight="Black", alpha=a)
    example_tag(ctx, P(t, t5, t5 + 0.4) * (1 - P(t, t11 - 0.3, t11)))
ev(L(4) - 0.1, "soil", 0.4); ev(L(5) - 0.1, "cartcreak", 0.5); ev(L(6) - 0.1, "steps", 0.4)
ev(wt(7, "speed") - 0.3, "gauge", 0.4); ev(wt(7, "Two") - 0.2, "pop", 0.4); boom_at(wt(8, "disguised") - 0.2, 0.4, 0.5)
ev(wt(9, "left") - 0.2, "steps", 0.4); ev(L(10) - 0.1, "ding", 0.3)

# =========================================================== C  three questions (11-12)
def scene_q(ctx, t):
    t11, t12 = L(11), L(12)
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.04, 960, 540), (L(13), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three things to ask", 240, t, t11 - 0.1, 56, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW MANY FARM?", "many"), ("HOW MUCH LAND?", "land"), ("WHERE CAN HANDS GO?", "where"))):
        q = P(t, wt(12, w_) - 0.3, wt(12, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            for j in range(5): figure(ctx, x - 140 + j * 70, y + 70, 40, SHIRTS[j], 1.0)
        elif k == 1:
            split_field(ctx, x - 160, y - 120, 320, 190, t, 1, 0, 1.0)
        else:
            village(ctx, x - 120, y + 60, 90, 1.0); road(ctx, x - 70, y + 40, x + 70, y + 40, 1.0, 24); town(ctx, x + 90, y + 60, 50, 1.0, t, 0.5)
        font(ctx, 28, "Black"); text(ctx, lab, x, y + 180, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("many", "land", "where"): ev(wt(12, _w) - 0.3, "pop", 0.5)

# =========================================================== D  how many farm (13-17)
SECT = [("FARMING", 43.0, 44.8, CROP, None), ("OTHER SERVICES", 13.1, 12.2, SLATE, None), ("TRADE, HOTELS", 12.9, 12.5, SLATE, None),
        ("MANUFACTURING", 12.1, 11.6, SLATE, None), ("CONSTRUCTION", 12.0, 12.3, SLATE, None)]
def scene_many(ctx, t):
    t13, t14, t15, t16, t17, t18 = (L(i) for i in range(13, 19))
    ctx.save(); cam(ctx, t, [(t13 - 0.3, 1.04, 960, 560), (t14, 1.0, 960, 560), (t16, 1.0, 960, 560), (t17, 1.04, 760, 520), (t18, 1.0, 960, 540)], wob=0.4)
    font(ctx, 24, "Bold"); text(ctx, "OUT OF 100 WORKERS, 2025", 160, 250, A_(AMBER2, P(t, t13 - 0.2, t13 + 0.3)), spacing=4)
    ga0 = P(t, t13, t13 + 0.6)
    for i in range(len(SECT)):
        y = 340 + i * 110
        ctx.set_source_rgba(1, 1, 1, 0.06 * ga0); rrect(ctx, 540, y - 30, 22 * 46, 60, 12); ctx.fill()
    for i, (name, v, v0, col, _) in enumerate(SECT):
        y = 340 + i * 110
        t0 = wt(14, "forty") - 0.3 if i == 0 else wt(16, ("services", "trade", "manufacturing", "construction")[i - 1]) - 0.3
        q = P(t, t0, t0 + 0.7, eo5)
        if q <= 0: continue
        font(ctx, 26, "Black" if i == 0 else "Bold"); text(ctx, name, 500, y + 10, A_(AMBER2 if i == 0 else WHITE, q), align="right")
        bw = 22 * v * q
        ctx.set_source_rgba(*col[:3], 0.95 * q); rrect(ctx, 540, y - 30, bw, 60, 12); ctx.fill()
        if i == 0:
            # last year's level as a ghost bar
            ga = P(t, wt(15, "earlier") - 0.3, wt(15, "earlier") + 0.2)
            if ga > 0:
                ctx.set_source_rgba(1, 1, 1, 0.6 * ga); ctx.set_line_width(3); ctx.set_dash([10, 8]); rrect(ctx, 540, y - 30, 22 * v0, 60, 12); ctx.stroke(); ctx.set_dash([])
                font(ctx, 20, "Bold"); text(ctx, "DASHED: 2024, ABOUT 45", 540 + 22 * v0, y + 56, A_(MUTED, ga), align="right")
        font(ctx, 34, "Black"); text(ctx, f"{v:.0f}" if i == 0 else f"{v:.0f}", 560 + bw, y + 13, A_(AMBER2 if i == 0 else WHITE, q))
    ba = P(t, wt(17, "biggest") - 0.3, wt(17, "biggest") + 0.2)
    if ba > 0: stamp(ctx, "BIGGEST EMPLOYER", 1460, 380, t, wt(17, "biggest") - 0.2, 46, AMBER, rot=-0.05)
    ctx.restore()
    src_plfs(ctx, P(t, t14, t14 + 0.4) * (1 - P(t, t18 - 0.4, t18)))
ev(L(13) - 0.2, "whoosh", 0.35); ev(wt(14, "forty") - 0.3, "fill", 0.45); ev(wt(15, "earlier") - 0.3, "draw", 0.35)
for _w in ("services", "trade", "manufacturing", "construction"): ev(wt(16, _w) - 0.3, "pop", 0.3)
ev(wt(17, "biggest") - 0.2, "stamp", 0.5)

# =========================================================== E  what farming produces (18-23)
def basket(ctx, x, base, s, fill, a, col=WHEAT):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    h = s * 1.6 * fill
    if h > 2:
        ctx.move_to(x - s * 0.6, base - s * 0.6); ctx.curve_to(x - s * 0.6, base - s * 0.6 - h, x + s * 0.6, base - s * 0.6 - h, x + s * 0.6, base - s * 0.6); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*WOOD[:3], a); ctx.move_to(x - s * 0.7, base - s * 0.62); ctx.line_to(x + s * 0.7, base - s * 0.62); ctx.line_to(x + s * 0.5, base); ctx.line_to(x - s * 0.5, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*WOOD_D[:3], a); ctx.set_line_width(3)
    for k in range(3): ctx.move_to(x - s * 0.6 + k * 0.02 * s, base - s * 0.45 + k * s * 0.18); ctx.line_to(x + s * 0.6 - k * 0.02 * s, base - s * 0.45 + k * s * 0.18)
    ctx.stroke()

def scene_output(ctx, t):
    t18, t19, t20, t21, t22, t23, t24 = (L(i) for i in range(18, 25))
    ctx.save(); cam(ctx, t, [(t18 - 0.3, 1.04, 960, 540), (t19, 1.0, 960, 540), (t21, 1.0, 960, 560), (t22, 1.0, 960, 560), (t23, 1.04, 960, 560), (t24, 1.0, 960, 540)], wob=0.4)
    da = P(t, t19 - 0.2, t19 + 0.3) * (1 - P(t, t21 - 0.3, t21))
    if da > 0:
        font(ctx, 24, "Bold"); text(ctx, "VALUE ADDED, 2025-26 (RUPEES)", W / 2, 260, A_(MUTED, da), align="center", spacing=4)
        cx, cy, r = 700, 600, 230
        ctx.new_path()
        ctx.set_source_rgba(*SLATE[:3], da); ctx.arc(cx, cy, r, 0, 6.283); ctx.arc_negative(cx, cy, r * 0.58, 6.283, 0); ctx.fill()
        sh = 0.179 * P(t, wt(20, "eighteen") - 0.5, wt(20, "eighteen") + 0.6, eo3)
        ctx.set_source_rgba(*CROP[:3], da); ctx.arc(cx, cy, r + 8, -math.pi / 2, -math.pi / 2 + 6.283 * sh); ctx.arc_negative(cx, cy, r * 0.55, -math.pi / 2 + 6.283 * sh, -math.pi / 2); ctx.close_path(); ctx.fill()
        na = da * P(t, wt(20, "eighteen") - 0.5, wt(20, "eighteen") - 0.2)
        font(ctx, 64, "Black"); text(ctx, f"{int(round(sh * 100))}", cx, cy + 10, A_(hexc("7FD38C"), na), align="center")
        font(ctx, 20, "Bold"); text(ctx, "OUT OF 100", cx, cy + 46, A_(MUTED, na), align="center", spacing=2)
        odometer(ctx, "₹56 LAKH CRORE", 1360, 520, 60, hexc("7FD38C"), P(t, wt(19, "fifty") - 0.3, wt(19, "fifty") + 1.0) * da)
        font(ctx, 22, "Bold"); text(ctx, "FARMING, LIVESTOCK, FORESTRY, FISHING", 1360, 570, A_(MUTED, da * P(t, wt(19, "fifty"), wt(19, "fifty") + 0.4)), align="center", spacing=1)
        wa = P(t, wt(20, "three") - 0.3, wt(20, "three") + 0.3) * da
        odometer(ctx, "₹314 LAKH CRORE", 1360, 700, 50, WHITE, P(t, wt(20, "three") - 0.3, wt(20, "three") + 1.0) * da)
        font(ctx, 22, "Bold"); text(ctx, "THE WHOLE ECONOMY", 1360, 745, A_(MUTED, wa), align="center", spacing=2)
    ca = P(t, t21 - 0.3, t21 + 0.2) * (1 - P(t, t22 - 0.3, t22))
    if ca > 0:
        ctx.save(); ctx.translate(0, -40); two_grids(ctx, t, t21 - 0.6, t21 - 0.3, ca, labels=False); ctx.restore()
        font(ctx, 60, "Black"); text(ctx, "43", 470, 860, A_(hexc("7FD38C"), ca), align="center"); text(ctx, "18", 1450, 860, A_(hexc("7FD38C"), ca), align="center")
        font(ctx, 26, "Bold"); text(ctx, "WORKERS", 470, 900, A_(MUTED, ca), align="center", spacing=3); text(ctx, "RUPEES", 1450, 900, A_(MUTED, ca), align="center", spacing=3)
    ba = P(t, t22 - 0.3, t22 + 0.2)
    if ba > 0:
        font(ctx, 24, "Bold"); text(ctx, "OUTPUT PER WORKER", W / 2, 270, A_(MUTED, ba), align="center", spacing=4)
        for k, (lab, f, x) in enumerate((("FARM WORKER", 0.29, 640), ("WORKER OUTSIDE FARMING", 1.0, 1280))):
            q = P(t, t22 - 0.2 + 0.4 * k, t22 + 0.8 + 0.4 * k, eo5)
            figure(ctx, x - 150, 780, 70, SHIRTS[k * 2], ba)
            basket(ctx, x + 60, 780, 150, f * q, ba, WHEAT if k == 0 else AMBER2)
            font(ctx, 24, "Black"); text(ctx, lab, x, 850, A_(WHITE, ba), align="center", spacing=2)
        la = P(t, wt(22, "third") - 0.3, wt(22, "third") + 0.2)
        if la > 0:
            bubble(ctx, 560, 900, 800, 76, la); font(ctx, 34, "Black"); text(ctx, "less than a third", W / 2, 950, A_(AMBER2, la), align="center")
        ra = P(t, t23 - 0.3, t23 + 0.2)
        if ra > 0: stamp(ctx, "LOW FARM INCOMES", W / 2, 400, t, t23 - 0.1, 50, CORAL, rot=-0.04)
    ctx.restore()
    src_gva(ctx, P(t, t19, t19 + 0.4) * (1 - P(t, t21 - 0.4, t21)))
    src_tag(ctx, "Computed from MoSPI PLFS 2025 and GVA 2025-26", P(t, t22, t22 + 0.4) * (1 - P(t, t24 - 0.4, t24)))
ev(L(18) - 0.2, "whoosh", 0.35); ev(wt(19, "fifty") - 0.3, "rise", 0.45); ev(wt(20, "eighteen") - 0.5, "fill", 0.45)
ev(L(21) - 0.2, "pop", 0.4); ev(L(22) - 0.2, "fill", 0.4); boom_at(wt(22, "third") - 0.2, 0.3, 0.4); ev(L(23) - 0.1, "stamp", 0.5)

# =========================================================== F  how much land (24-28)
PX, PY = 560, 300
def scene_land(ctx, t):
    t24, t25, t26, t27, t28, t29 = (L(i) for i in range(24, 30))
    ctx.save(); cam(ctx, t, [(t24 - 0.3, 1.04, 960, 560), (t25, 1.0, 960, 560), (t26, 1.0, 960, 560), (t28, 1.0, 960, 560), (t29, 1.03, 960, 560)], wob=0.4)
    font(ctx, 24, "Bold"); text(ctx, "THE AVERAGE FARM IN INDIA", 160, 250, A_(AMBER2, P(t, t24 - 0.2, t24 + 0.3)), spacing=4)
    fa = P(t, t25 - 0.3, t25 + 0.3) * (1 - P(t, t28 - 0.3, t28))
    if fa > 0:
        # 1.08 ha in 2015-16 shrinks to 0.96 ha (square side ~ sqrt)
        s_old = 440; s_new = s_old * math.sqrt(0.96 / 1.08)
        g = P(t, wt(25, "zero") - 0.2, wt(25, "zero") + 1.0, eio)
        sw = mix(s_old, s_new, g) if t < t27 else s_new
        if t > wt(27, "one") - 0.3:
            ga = P(t, wt(27, "one") - 0.3, wt(27, "one") + 0.2)
            ctx.set_source_rgba(1, 1, 1, 0.55 * ga * fa); ctx.set_line_width(3); ctx.set_dash([12, 9]); ctx.rectangle(PX, PY, s_old, s_old); ctx.stroke(); ctx.set_dash([])
            font(ctx, 22, "Bold"); text(ctx, "2015-16: 1.08 HECTARES", PX, PY - 16, A_(MUTED, ga * fa))
        plot(ctx, PX, PY + s_old - sw, sw, sw, fa, t)
        font(ctx, 26, "Black"); text(ctx, "2021-22", PX + sw / 2, PY + s_old + 50, A_(WHITE, fa), align="center", spacing=2)
        odometer(ctx, "0.96 HA", 1400, 450, 90, hexc("7FD38C"), P(t, wt(25, "zero") - 0.3, wt(25, "zero") + 1.0) * fa)
        font(ctx, 22, "Bold"); text(ctx, "HECTARES PER FARM", 1400, 500, A_(MUTED, fa), align="center", spacing=3)
        ba = P(t, wt(26, "football") - 0.3, wt(26, "football") + 0.3)
        if ba > 0:
            # 0.96 ha vs one football ground 0.714 ha: 1.34 grounds
            fw, fh = 300, 196
            football(ctx, 1100, 600, fw, fh, ba * fa)
            football(ctx, 1420, 600, fw, fh, 0.18 * ba * fa)
            ctx.save(); ctx.rectangle(1418, 590, fw * 0.34 + 2, fh + 20); ctx.clip(); football(ctx, 1420, 600, fw, fh, ba * fa); ctx.restore()
            font(ctx, 26, "Black"); text(ctx, "ABOUT 1 1/3 FOOTBALL GROUNDS", 1400, 850, A_(WHITE, ba * fa), align="center")
        example_tag(ctx, ba * fa if t < t27 else 0)
    wa = P(t, t28 - 0.3, t28 + 0.2)
    if wa > 0:
        font(ctx, 24, "Bold"); text(ctx, "OUT OF EVERY 100 FARMS", 560, 300, A_(MUTED, wa), align="center", spacing=3)
        for k in range(100):
            i, j = k % 10, k // 10
            q = clamp((P(t, t28 - 0.2, t28 + 1.4) * 130 - k) / 30)
            if q <= 0: continue
            small = k < 72
            sz = 32 if small else 40
            x = 330 + i * 48; y = 330 + j * 48
            ss = sz * eback(q); ctx.set_source_rgba(*(CROP if small else SLATE)[:3], wa); rrect(ctx, x + 20 - ss / 2, y + 20 - ss / 2, ss, ss, 5); ctx.fill()
        font(ctx, 72, "Black"); text(ctx, "MORE THAN 70", 1350, 560, A_(hexc("7FD38C"), wa), align="center")
        font(ctx, 30, "Bold"); text(ctx, "are smaller than one hectare", 1350, 620, A_(WHITE, wa), align="center")
    ctx.restore()
    src_census(ctx, P(t, t25, t25 + 0.4) * (1 - P(t, t28 - 0.3, t28)))
    src_tag(ctx, "Agriculture Census 2015-16 (share of marginal farms)", P(t, t28, t28 + 0.4) * (1 - P(t, t29 - 0.4, t29)))
ev(L(24) - 0.2, "whoosh", 0.35); ev(wt(25, "zero") - 0.2, "slide", 0.45); ev(wt(26, "football") - 0.3, "whistle", 0.4)
ev(wt(27, "one") - 0.3, "draw", 0.35); ev(L(28) - 0.2, "beads", 0.45)

# =========================================================== G  why farms keep shrinking (29-37)
def tree_node(ctx, x, y, s, col, a, old=False):
    figure(ctx, x, y, s, col, a, prop="cane" if old else None)

def scene_split(ctx, t):
    t29, t30, t31, t32, t33, t34, t35, t36, t37, t38 = (L(i) for i in range(29, 39))
    ctx.save(); cam(ctx, t, [(t29 - 0.3, 1.04, 960, 540), (t30, 1.0, 960, 540), (t33 - 0.3, 1.0, 960, 540), (t33 + 0.4, 1.0, 960, 540), (t35, 1.0, 960, 560), (t38, 1.03, 960, 560)], wob=0.4)
    if t < t30 + 0.2:
        headline(ctx, "Why do farms keep getting smaller?", 470, t, t29 - 0.1, 60, WHITE, hi={4, 5}, a=1 - P(t, t30 - 0.2, t30 + 0.2))
    ta = P(t, t30 - 0.2, t30 + 0.4) * (1 - P(t, t33 - 0.4, t33))
    if ta > 0:
        # family tree on the left
        gx, gy = 420, 380
        tree_node(ctx, gx, gy, 46, hexc("C9D4E6"), ta, old=True)
        font(ctx, 18, "Bold"); text(ctx, "GRANDFATHER", gx, gy + 34, A_(MUTED, ta), align="center", spacing=2)
        sp = P(t, wt(30, "three") - 0.3, wt(30, "three") + 0.5)
        kids = []
        for i in range(3):
            x = gx - 220 + i * 220; y = gy + 220
            if sp > 0:
                ctx.set_source_rgba(*MUTED[:3], 0.6 * ta * sp); ctx.set_line_width(3); ctx.move_to(gx, gy + 50); ctx.line_to(x, y - 110); ctx.stroke()
                tree_node(ctx, x, y, 40, SHIRTS[i], ta * sp)
            n2 = (2, 3, 2)[i]
            sp2 = P(t, wt(31, "children") - 0.3, wt(31, "children") + 0.6)
            for j in range(n2):
                xx = x - (n2 - 1) * 40 + j * 80; yy = y + 190
                if sp2 > 0:
                    ctx.set_source_rgba(*MUTED[:3], 0.5 * ta * sp2); ctx.set_line_width(2); ctx.move_to(x, y + 10); ctx.line_to(xx, yy - 84); ctx.stroke()
                    tree_node(ctx, xx, yy, 30, SHIRTS[(i + j + 3) % 6], ta * sp2)
        p1 = P(t, wt(31, "split") - 0.3, wt(31, "split") + 0.6)
        p2 = P(t, wt(31, "again") - 0.3, wt(31, "again") + 0.6)
        split_field(ctx, 900, 300, 820, 560, t, p1, p2, ta)
        if t > t32 - 0.3:
            a2 = P(t, t32 - 0.3, t32 + 0.2) * ta
            bubble(ctx, 900, 880, 820, 70, a2); font(ctx, 30, "Black"); text(ctx, "More people, the same land", 1310, 925, A_(AMBER2, a2), align="center")
        example_tag(ctx, ta)
    ha = P(t, t33 - 0.3, t33 + 0.2) * (1 - P(t, t35 - 0.3, t35))
    if ha > 0:
        font(ctx, 24, "Bold"); text(ctx, "NUMBER OF FARM HOLDINGS", W / 2, 300, A_(MUTED, ha), align="center", spacing=4)
        for k, (yr, v, w_) in enumerate((("2015-16", "14.6 CRORE", "fourteen"), ("2021-22", "16.8 CRORE", "sixteen"))):
            x = 520 + k * 880
            odometer(ctx, v, x, 500, 80, hexc("7FD38C") if k else WHITE, P(t, wt(33, w_) - 0.3, wt(33, w_) + 1.0) * ha)
            font(ctx, 26, "Bold"); text(ctx, yr, x, 560, A_(MUTED, ha), align="center", spacing=3)
        arrow(ctx, 860, 470, 1060, 470, P(t, wt(33, "up") - 0.3, wt(33, "up") + 0.3) * ha, AMBER, lw=8, head=22)
        fa = P(t, t34 - 0.3, t34 + 0.2)
        if fa > 0:
            bubble(ctx, 460, 680, 1000, 80, fa * ha); font(ctx, 32, "Bold"); text(ctx, "A small plot can still feed a family", W / 2, 732, A_(WHITE, fa * ha), align="center")
    ea = P(t, t35 - 0.3, t35 + 0.2)
    if ea > 0:
        font(ctx, 24, "Bold"); text(ctx, "HARD TO AFFORD ON UNDER ONE HECTARE", W / 2, 280, A_(MUTED, ea), align="center", spacing=3)
        for k, (lab, w_) in enumerate((("TRACTOR", "tractor"), ("PUMP", "pump"), ("COLD STORE", "cold"))):
            x = 480 + k * 480; y = 600
            q = P(t, wt(35, w_) - 0.3, wt(35, w_) + 0.3, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 190, y - 200, 380, 340, ea, r=24)
            if k == 0: tractor(ctx, x + 20, y + 60, 120, ea)
            elif k == 1: pump(ctx, x - 40, y + 50, 150, ea, t)
            else: cold_store(ctx, x, y + 60, 140, ea)
            font(ctx, 24, "Black"); text(ctx, lab, x, y + 115, A_(WHITE, ea), align="center", spacing=2)
            ctx.restore()
            la = P(t, wt(35, w_) + 0.3, wt(35, w_) + 0.6)
            padlock_price(ctx, x + 140, y - 150, 56, la * ea)
        sa = P(t, t36 - 0.3, t36 + 0.2) * (1 - P(t, t37 - 0.3, t37))
        if sa > 0:
            bubble(ctx, 360, 840, 1200, 80, sa)
            kwords(ctx, "Slow work. Small income per person.", W / 2, 893, t, t36 - 0.1, 38, WHITE, weight="Black", hi={2, 3}, alpha=sa)
        ra = P(t, t37 - 0.3, t37 + 0.2)
        if ra > 0:
            bubble(ctx, 360, 840, 1200, 80, ra)
            kwords(ctx, "Rain fails or prices fall: little to fall back on", W / 2, 893, t, t37 - 0.1, 36, WHITE, weight="Black", hi={7, 8, 9}, alpha=ra)
    ctx.restore()
    src_census(ctx, P(t, t33, t33 + 0.4) * (1 - P(t, t35 - 0.4, t35)))
ev(L(29) - 0.1, "pop", 0.35); ev(wt(30, "three") - 0.3, "pop", 0.4); ev(wt(31, "split") - 0.3, "split", 0.5)
ev(wt(31, "again") - 0.3, "split", 0.45); ev(L(32) - 0.1, "ding", 0.3); ev(wt(33, "fourteen") - 0.3, "rise", 0.4); ev(wt(33, "sixteen") - 0.3, "rise", 0.45)
for _w in ("tractor", "pump", "cold"): ev(wt(35, _w) - 0.3, "pop", 0.4); ev(wt(35, _w) + 0.3, "keyturn", 0.35)
ev(L(37) - 0.2, "thunder", 0.35)

# =========================================================== H  where the hands can go (38-43)
def scene_where(ctx, t):
    t38, t39, t40, t41, t42, t43, t44 = (L(i) for i in range(38, 45))
    ctx.save(); cam(ctx, t, [(t38 - 0.3, 1.04, 960, 540), (t40, 1.0, 960, 540), (t42 - 0.2, 1.0, 960, 560), (t42 + 1.5, 1.05, 1100, 600), (t44, 1.0, 960, 560)], wob=0.4)
    if t < t40:
        a = 1 - P(t, t40 - 0.3, t40)
        headline(ctx, "Where can the extra hands go?", 460, t, t38 - 0.1, 64, WHITE, hi={4, 5}, a=a)
        if t > t39 - 0.2: chip(ctx, "THE MOST IMPORTANT PART", W / 2, 580, P(t, t39 - 0.2, t39 + 0.3) * a, col=AMBER, size=30, fill=0.22, tcol=WHITE)
    ga = P(t, t40 - 0.3, t40 + 0.2) * (1 - P(t, t42 - 0.4, t42))
    if ga > 0:
        font(ctx, 24, "Bold"); text(ctx, "FARMING IS NOT FAILING", 160, 250, A_(AMBER2, ga), spacing=4)
        # rising output: crops vs livestock and fishing (shape only, no figures)
        x0, y0, w_, h_ = 260, 820, 1000, 440
        ctx.set_source_rgba(*MUTED[:3], 0.4 * ga); ctx.set_line_width(2); ctx.move_to(x0, y0); ctx.line_to(x0 + w_, y0); ctx.stroke()
        for k, (lab, slope_, col, w2) in enumerate((("CROPS", 0.45, CROP, "output"), ("LIVESTOCK AND FISHING", 0.95, AMBER2, "livestock"))):
            p = P(t, wt(40, w2) - 0.3, wt(40, w2) + 1.4)
            if p <= 0: continue
            ctx.set_source_rgba(*col[:3], ga); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(x0, y0 - 80)
            for j in range(1, int(40 * p) + 1):
                u = j / 40; ctx.line_to(x0 + w_ * u, y0 - 80 - h_ * 0.8 * slope_ * u + 8 * math.sin(u * 20 + k))
            ctx.stroke()
            if p > 0.95:
                font(ctx, 24, "Black"); text(ctx, lab, x0 + w_ + 20, y0 - 80 - h_ * 0.8 * slope_ + 8, A_(col, ga))
        font(ctx, 20, "Bold"); text(ctx, "SHAPE ONLY, NOT TO SCALE", x0, y0 + 40, A_(MUTED, ga))
        da = P(t, t41 - 0.3, t41 + 0.2)
        if da > 0:
            bubble(ctx, 360, 300, 1200, 90, da); font(ctx, 36, "Black"); text(ctx, "The problem: too many people depend on it", W / 2, 358, A_(WHITE, da), align="center")
    ma = P(t, t42 - 0.3, t42 + 0.2)
    if ma > 0:
        village(ctx, 340, 780, 120, ma)
        font(ctx, 22, "Bold"); text(ctx, "FARMS", 340, 840, A_(MUTED, ma), align="center", spacing=3)
        road(ctx, 480, 760, 1300, 760, ma, 50)
        town(ctx, 1500, 780, 110, ma, t, 0.6)
        labs = (("FACTORIES", "factories"), ("BUILDING SITES", "building"), ("SHOPS", "shops"), ("OFFICES", "offices"))
        for k, (lab, w_) in enumerate(labs):
            chip(ctx, lab, 1060 + (k % 2) * 300, 320 + (k // 2) * 70, P(t, wt(42, w_) - 0.2, wt(42, w_) + 0.3), col=AMBER, size=24, fill=0.22, tcol=WHITE)
        for k in range(7):
            u = clamp((t - t42 - k * 0.35) / 3.0)
            if u <= 0: continue
            x = mix(480, 1320, eio(u)); figure(ctx, x, 760 - 10, 28, SHIRTS[k % 6], ma * clamp(u * 5) * clamp((1 - u) * 6 + 0.3), bob=3 * abs(math.sin(t * 8 + k)))
        for k, (code, w_) in enumerate((("kr", "South"), ("cn", "China"))):
            q = P(t, wt(43, w_) - 0.2, wt(43, w_) + 0.3)
            any_flag(ctx, code, 380 + k * 90, 360, 30, ma * q)
        da = P(t, wt(43, "decades") - 0.3, wt(43, "decades") + 0.2)
        if da > 0: font(ctx, 30, "Black"); text(ctx, "a few decades", 425, 440, A_(AMBER2, da * ma), align="center")
    ctx.restore()
    src_tag(ctx, "Livestock and fishing growth: Economic Survey (general finding)", P(t, wt(40, "livestock"), wt(40, "livestock") + 0.4) * (1 - P(t, t42 - 0.4, t42)))
ev(L(38) - 0.2, "riser", 0.35); ev(L(39) - 0.1, "pop", 0.35); ev(wt(40, "output") - 0.3, "draw", 0.4); ev(wt(40, "livestock") - 0.3, "draw", 0.4)
ev(L(41) - 0.1, "ding", 0.3); ev(L(42) - 0.2, "walk", 0.45); ev(wt(42, "factories") - 0.2, "pop", 0.3); ev(wt(43, "South") - 0.2, "pop", 0.35)

# =========================================================== I  back to the cart (44-51)
def scene_back(ctx, t):
    t44, t45, t46, t47, t48, t49, t50, t51, t52 = (L(i) for i in range(44, 53))
    ctx.save(); cam(ctx, t, [(t44 - 0.3, 1.06, 900, 600), (t45, 1.0, 960, 560), (t48 + 1, 1.0, 960, 560), (t49, 1.0, 960, 540)], wob=0.4)
    ca = 1 - P(t, t49 - 0.4, t49)
    if ca > 0:
        slope(ctx, SX0, SY0, SX1, SY1, ca)
        prog = clamp((t - t44) / (t49 - t44)); x = mix(1080, 1260, prog)
        cart(ctx, x, on_slope(x), 150, ANG, ca, roll=-t * 1.2)
        for k in range(3):
            px = x - 220 - k * 95; pusher(ctx, px, on_slope(px), 92, SHIRTS[k], ca, t, ph=k * 1.3)
        # the two who leave walk to a town at top-left
        town(ctx, 330, 470, 80, ca * P(t, t45 - 0.3, t45 + 0.3), t, 0.7)
        for k in range(2):
            u = clamp((t - wt(45, "jobs") - k * 0.3) / 2.2)
            sx, sy = x - 220 - (3 + k) * 95, on_slope(x - 220 - (3 + k) * 95)
            fx, fy = mix(sx, 380 + k * 60, eio(u)), mix(sy, 470, eio(u))
            figure(ctx, fx, fy, 40 * mix(1, 0.75, u), SHIRTS[3 + k], ca, bob=3 * abs(math.sin(t * 8 + k)) * (u < 1))
            if u >= 1:
                coin(ctx, 380 + k * 60, 380 - 20 * P(t, wt(47, "more") - 0.3, wt(47, "more") + 0.4), 18, ca * P(t, wt(47, "more") - 0.3, wt(47, "more") + 0.2))
        # checklist of three things
        items = (("The farm produces about the same", t46), ("The two now earn more in town", t47), ("The family's total income goes up", t48))
        for k, (lab, t0) in enumerate(items):
            q = P(t, t0 - 0.3, t0 + 0.2) * ca
            if q <= 0: continue
            y = 250 + k * 70
            panel(ctx, 1100, y - 40, 720, 60, q, r=16)
            tick_mark(ctx, 1140, y - 10, 22, P(t, t0, t0 + 0.4), GREEN)
            font(ctx, 26, "Bold"); text(ctx, lab, 1180, y, A_(WHITE, q))
        ma = P(t, t48 - 0.2, t48 + 0.4) * ca
        if ma > 0:
            font(ctx, 20, "Bold"); text(ctx, "FAMILY INCOME", 1100, 448, A_(MUTED, ma), spacing=3)
            ctx.set_source_rgba(*SLATE[:3], ma); rrect(ctx, 1100, 462, 600, 26, 10); ctx.fill()
            ctx.set_source_rgba(*GREEN[:3], ma); rrect(ctx, 1100, 462, 600 * mix(0.45, 0.78, P(t, t48, t48 + 1.2, eo3)), 26, 10); ctx.fill()
        example_tag(ctx, ca * P(t, t44, t44 + 0.4))
    ja = P(t, t49 - 0.3, t49 + 0.2) * (1 - P(t, t50 - 0.3, t50))
    if ja > 0:
        font(ctx, 24, "Bold"); text(ctx, "JOBS CLOSE TO VILLAGES", W / 2, 300, A_(AMBER2, ja), align="center", spacing=4)
        labs = (("SMALL FACTORIES", "factories"), ("FOOD PROCESSING", "food"), ("REPAIRS", "repairs"), ("TRANSPORT", "transport"), ("SERVICES", "services"))
        for k, (lab, w_) in enumerate(labs):
            q = P(t, wt(49, w_) - 0.3, wt(49, w_) + 0.3, eback)
            if q <= 0: continue
            x = 300 + k * 330; y = 560
            ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 150, y - 130, 300, 260, 1.0, r=22, accent=AMBER)
            icon_ = ("factory", "pot", "tools", "truck", "shop")[k]
            if k == 0: town(ctx, x - 40, y + 30, 40, 1.0, t, 0.5)
            elif k == 1: basket(ctx, x, y + 30, 70, 1.0, 1.0, AMBER2)
            elif k == 2: pump(ctx, x - 20, y + 30, 90, 1.0, t)
            elif k == 3: tractor(ctx, x + 10, y + 40, 80, 1.0, hexc("5B8DEF"))
            else: cold_store(ctx, x, y + 40, 80, 1.0)
            font(ctx, 22, "Black"); text(ctx, lab, x, y + 100, A_(WHITE, 1), align="center", spacing=1)
            ctx.restore()
    sa = P(t, t50 - 0.3, t50 + 0.2)
    if sa > 0:
        font(ctx, 24, "Bold"); text(ctx, "FARM SHARE OF WORKERS", W / 2, 280, A_(MUTED, sa), align="center", spacing=4)
        for k, (yr, v) in enumerate((("2024", 44.8), ("2025", 43.0))):
            x = 760 + k * 400; g = P(t, t50 - 0.1 + 0.4 * k, t50 + 0.9 + 0.4 * k, eo5)
            h = 9 * v * g
            ctx.set_source_rgba(*CROP[:3], sa); rrect(ctx, x - 80, 820 - h, 160, h, 14); ctx.fill()
            font(ctx, 40, "Black"); text(ctx, f"{v:.1f}", x, 800 - h, A_(WHITE, sa * clamp(g * 2)), align="center")
            font(ctx, 26, "Bold"); text(ctx, yr, x, 865, A_(MUTED, sa), align="center")
        arrow(ctx, 870, 380, 1050, 420, P(t, wt(50, "fell") - 0.3, wt(50, "fell") + 0.4) * sa, CORAL, lw=8, head=22)
        font(ctx, 20, "Medium"); text(ctx, "The survey design changed in 2025, so the two years are not strictly comparable.", W / 2, 930, A_(MUTED, sa), align="center")
        oa = P(t, t51 - 0.3, t51 + 0.2)
        if oa > 0: stamp(ctx, "THE SHIFT", 1500, 500, t, t51 - 0.1, 56, GREEN, rot=-0.06)
    ctx.restore()
    src_plfs(ctx, P(t, t50, t50 + 0.4) * (1 - P(t, t52 - 0.4, t52)))
ev(L(44) - 0.1, "cartcreak", 0.4); ev(wt(45, "jobs") - 0.1, "steps", 0.4)
for _i in (46, 47, 48): ev(L(_i) - 0.1, "tick", 0.5); ev(L(_i) + 0.05, "ding", 0.25)
ev(L(48) - 0.1, "rise", 0.35)
for _w in ("factories", "food", "repairs", "transport", "services"): ev(wt(49, _w) - 0.3, "pop", 0.35)
ev(L(50) - 0.1, "fill", 0.4); ev(L(51) - 0.1, "stamp", 0.5)

# =========================================================== J  recap (52-56)
RECAP = [("43 : 18", "workers in farming : rupees from farming", 53), ("UNDER 1 HA", "the average farm, getting smaller", 54),
         ("5 FOR 3", "more hands than the work needs", 55), ("MORE PER HAND", "incomes rise when hands produce more", 56)]
def scene_recap(ctx, t):
    t52 = L(52)
    ctx.save(); cam(ctx, t, [(t52 - 0.3, 1.04, 960, 540), (L(56), 1.0, 960, 540), (L(57), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 250, A_(AMBER2, P(t, t52 - 0.2, t52 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 300 + (i % 2) * 0 + i * 440; y = 560
        x = 300 + i * 440
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 200, 400, 400, 1.0, r=24, accent=AMBER)
        font(ctx, 40 if len(big) < 12 else 30, "Black"); text(ctx, big, x, y, A_(AMBER2, 1), align="center")
        font(ctx, 22, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 330: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 60 + j * 30, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (53, 54, 55, 56): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== K  take-away (57-59)
def scene_take(ctx, t):
    t57, t58, t59 = L(57), L(58), L(59)
    ctx.save(); cam(ctx, t, [(t57 - 0.5, 1.0, 960, 540), (t58, 1.03, 960, 540), (LE(59) + 1, 1.07, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t57 - 0.3, t57 + 0.3)), align="center", spacing=6)
    a = P(t, t58 - 0.2, t58 + 0.4)
    if a > 0:
        font(ctx, 26, "Bold"); text(ctx, "WHEN YOU READ ABOUT FARM INCOMES, LOOK AT TWO NUMBERS", W / 2, 320, A_(MUTED, a), align="center", spacing=2)
        for k, (lab, v, w_) in enumerate((("SHARE OF WORKERS", 43, "workers"), ("SHARE OF OUTPUT", 18, "output"))):
            q = P(t, wt(58, w_) - 0.3, wt(58, w_) + 0.9, eo5)
            x = 760 + k * 400; h = 9 * v * q
            ctx.set_source_rgba(*(CROP if k == 0 else AMBER)[:3], a * clamp(q * 3)); rrect(ctx, x - 90, 860 - h, 180, h, 14); ctx.fill()
            font(ctx, 44, "Black"); text(ctx, str(v), x, 840 - h, A_(WHITE, a * clamp(q * 2)), align="center")
            font(ctx, 22, "Bold"); text(ctx, lab, x, 905, A_(MUTED, a), align="center", spacing=2)
        ga = P(t, t59 - 0.3, t59 + 0.3)
        if ga > 0:
            y1, y2 = 860 - 9 * 43, 860 - 9 * 18
            ctx.set_source_rgba(*AMBER2[:3], ga); ctx.set_line_width(5); ctx.set_dash([12, 8])
            ctx.move_to(850, y1); ctx.line_to(1300, y1); ctx.stroke(); ctx.set_dash([])
            arrow(ctx, 1290, y2, 1290, y1 + 6, P(t, t59 - 0.2, t59 + 0.5), AMBER2, lw=7, head=20)
            font(ctx, 32, "Black"); text(ctx, "THE GAP", 1330, (y1 + y2) / 2 - 6, A_(AMBER2, ga))
            font(ctx, 24, "Bold"); text(ctx, "= room for incomes to grow", 1330, (y1 + y2) / 2 + 32, A_(WHITE, ga))
    ctx.restore()
ev(L(57) - 0.3, "riser", 0.4); ev(wt(58, "workers") - 0.3, "fill", 0.4); ev(wt(58, "output") - 0.3, "fill", 0.4)
ev(L(59) - 0.2, "draw", 0.4); ev(LE(59), "chime", 0.35)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: MoSPI (PLFS, national accounts), Agriculture Census. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(59) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(59) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.3, scene_cart, "furrow", 0.9), (L(11) - 0.3, scene_q, "cut", 0.18),
    (L(13) - 0.3, scene_many, "iris", 0.6), (L(18) - 0.3, scene_output, "whip", 0.34),
    (L(24) - 0.3, scene_land, "furrow", 0.9), (L(29) - 0.3, scene_split, "focus", 0.7),
    (L(38) - 0.3, scene_where, "zoom", 0.45), (L(44) - 0.3, scene_back, "wipe", 0.55),
    (L(52) - 0.4, scene_recap, "whip", 0.34), (L(57) - 0.5, scene_take, "focus", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "Five people, one cart"), (L(11), "Three questions"), (L(13), "How many people farm"),
            (L(18), "What farming produces"), (L(24), "How much land"), (L(29), "Why farms keep shrinking"),
            (L(38), "Where the extra hands can go"), (L(44), "Back to the cart"), (L(52), "Recap"),
            (L(57), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(59) + 0.5, DUR + 1)]
QSPAN = [(L(13), L(24)), (L(24), L(38)), (L(38), L(52))]
QLAB = ("WHO FARMS", "THE LAND", "NEW WORK")
TRACK_END = L(52)
TRACK_HIDE = [(L(29) - 0.3, L(30) + 0.3), (L(38) - 0.3, L(40))]
LEAKS = [L(4) - 0.3, L(24) - 0.3, L(44) - 0.3, L(52) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(52), L(52) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [wt(0, "forty"), wt(1, "eighteen"), wt(19, "fifty"), wt(25, "zero"), wt(33, "fourteen"), wt(33, "sixteen")]
AUD = dict(drops=[L(2) - 0.4, wt(8, "disguised") - 0.5, wt(22, "third") - 0.4, wt(25, "zero") - 0.4],
           progB=[(L(24), L(38))], progC=L(52), intro=L(4),
           beat=[(L(13) + 0.4, L(18) - 0.4), (L(18) + 0.4, L(22) - 0.4), (L(38) + 0.4, L(44) - 0.4), (L(49), L(52) - 0.4)],
           bass0=L(4) + 0.4, take=L(57),
           arp=[(L(4) + 0.4, L(8) - 0.6), (L(24) + 0.3, L(28) - 0.4), (L(44), L(49) - 0.6), (LE(59) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(53) + 0.2], outro=LE(59) + 0.9)
