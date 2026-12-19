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

from obj7 import figure, SCs, light_leak, paint_blur
from obj9 import coin
from obj10 import shopfront, cal_icon
from obj6 import series_xy, dense, draw_series
from obj11 import *

def src_wb(ctx, a): src_tag(ctx, "Source: World Bank, urban population (% of total), 2025 estimate", a)
def src_un(ctx, a): src_tag(ctx, "Source: UN World Urbanization Prospects 2025, as reported by PTI, Nov 2025", a)
def src_census(ctx, a): src_tag(ctx, "Source: Census of India 2001 and 2011", a)
def src_hces(ctx, a): src_tag(ctx, "Source: Household Consumption Expenditure Survey 2023-24, MoSPI, Dec 2024", a)
def src_unfaq(ctx, a): src_tag(ctx, "Source: UN World Urbanization Prospects 2025, FAQ", a)
def illus_tag(ctx, a, y=66):
    if a <= 0: return
    font(ctx, 20, "Bold"); w = text_w(ctx, "ILLUSTRATION, NOT A REAL MAP", 3) + 36; x = W - 80
    ctx.set_source_rgba(*TEAL[:3], 0.16 * a); rrect(ctx, x - w, y - 30, w, 42, 21); ctx.fill()
    text(ctx, "ILLUSTRATION, NOT A REAL MAP", x - w + 18, y - 1, A_(TEAL, a), spacing=3)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0):
    kwords(ctx, s, W / 2, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)

# ---------------------------------------------------------- 100 Indians (20 columns x 5 rows, filled column by column)
CX0, CGAP, CY0, RGAP, CS = 314, 68, 430, 92, 27
def crowd_xy(k):
    c, r = k // 5, k % 5
    return CX0 + c * CGAP, CY0 + r * RGAP
def india_col(k): return (CITY_C if k < 36 else SLATE)
def un_col(k): return CITY_C if k < 40 else (TOWN_C if k < 84 else RURAL_C)
def crowd(ctx, t, t0, colfn, a=1.0, pop=True, glow_=0.0):
    for k in range(100):
        q = P(t, t0 + k * 0.012, t0 + k * 0.012 + 0.35, eback) if pop else 1.0
        if q <= 0: continue
        x, y = crowd_xy(k); col = colfn(k)
        if glow_ > 0 and col != SLATE: glow(ctx, x, y - CS, CS * 1.5, col, 0.2 * glow_ * a)
        ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
        figure(ctx, x, y, CS, col, a, female=(k * 7) % 3 == 0)
        ctx.restore()
def blend_col(f0, f1, t, t0, gap=0.012):
    def f(k):
        q = P(t, t0 + k * gap, t0 + k * gap + 0.3)
        return mixc(f0(k), f1(k), q)
    return f
def group_label(ctx, x0, x1, y, big, small, col, a):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], 0.9 * a); ctx.set_line_width(3)
    ctx.move_to(x0, y + 14); ctx.line_to(x0, y); ctx.line_to(x1, y); ctx.line_to(x1, y + 14); ctx.stroke()
    font(ctx, 54, "Black"); rtext(ctx, big, (x0 + x1) / 2, y - 48, A_(col, a), align="center", shadow=a)
    font(ctx, 22, "Bold"); text(ctx, small, (x0 + x1) / 2, y - 16, A_(WHITE, a), align="center", spacing=2)
def col_x(k0, k1): return crowd_xy(k0)[0] - 26, crowd_xy(k1)[0] + 26

# =========================================================== A  hook (lines 0-4)
def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 600), (t1, 1.0, 960, 560), (t3, 1.0, 960, 560), (L(5), 1.05, 960, 600)], wob=0.5)
    ta = wt(1, "thirty") - 0.2; tb = wt(2, "united") - 0.1
    f = blend_col(lambda k: SLATE, india_col, t, ta)
    if t > tb: f = blend_col(india_col, un_col, t, tb, 0.008)
    crowd(ctx, t, 0.3, f, glow_=P(t, ta, ta + 0.5))
    a1 = P(t, ta + 0.3, ta + 0.8) * (1 - P(t, tb - 0.3, tb))
    x0, x1 = col_x(0, 35); group_label(ctx, x0, x1, 340, "36", "IN 100: URBAN", CITY_C, a1)
    a2 = P(t, tb + 0.6, tb + 1.1) * (1 - P(t, t3 + 1.5, t3 + 2.0))
    x0, x1 = col_x(0, 39); group_label(ctx, x0, x1, 340, "40", "CITIES", CITY_C, a2)
    x0, x1 = col_x(40, 83); group_label(ctx, x0, x1, 340, "44", "TOWNS", TOWN_C, a2)
    x0, x1 = col_x(84, 99); group_label(ctx, x0, x1, 340, "16", "RURAL", RURAL_C, a2)
    # the line that moves
    tl = wt(4, "line") - 0.3
    q = P(t, tl, tl + 0.4)
    if q > 0:
        xl = mix(crowd_xy(35)[0] + 34, crowd_xy(83)[0] + 34, 0.5 - 0.5 * math.cos((t - tl) * 1.6))
        ctx.set_source_rgba(*AMBER2[:3], q); ctx.set_line_width(5); ctx.set_dash([18, 12])
        ctx.move_to(xl, 360); ctx.line_to(xl, 860); ctx.stroke(); ctx.set_dash([])
        font(ctx, 22, "Black"); text(ctx, "VILLAGE | TOWN", xl, 900, A_(AMBER2, q), align="center", spacing=3)
    ctx.restore()
    if t < t1:
        headline(ctx, "How many Indians live in towns and cities?", 220, t, 0.15, 56, WHITE, hi={5, 6, 7, 8})
    a3 = P(t, t3 - 0.2, t3 + 0.3)
    if a3 > 0:
        headline(ctx, "Same people, two counts", 220, t, t3 - 0.1, 62, WHITE, hi={3, 4})
    src_wb(ctx, P(t, ta, ta + 0.5) * (1 - P(t, tb - 0.3, tb)))
    src_un(ctx, P(t, tb, tb + 0.5) * (1 - P(t, t3 + 1.5, t3 + 2.0)))
ev(0.2, "riser", 0.35); ev(0.3, "cascade", 0.35); ev(wt(1, "thirty") - 0.2, "rise", 0.5); ev(wt(2, "united") - 0.1, "swish", 0.5)
boom_at(wt(2, "six") - 0.05, 0.3, 0.45); ev(wt(4, "line") - 0.3, "slide", 0.4)

# =========================================================== B  the name and three questions (lines 5-6)
def scene_name(ctx, t):
    t5, t6, t7 = L(5), L(6), L(7)
    ctx.save(); cam(ctx, t, [(t5 - 0.3, 0.97, 960, 540), (t7, 1.04, 960, 540)], wob=0.4)
    p = P(t, t5 - 0.1, t5 + 0.5, eback); a0 = 1 - P(t, t6 - 0.3, t6 + 0.1) * 0.6
    if p > 0:
        ctx.save(); ctx.translate(960, 330); SCs(ctx, clamp(p, 0, 1.1)); ctx.translate(-960, -330)
        panel(ctx, 460, 190, 1000, 280, a0, r=24, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, "THE WORD", 520, 250, A_(AMBER2, a0), spacing=5)
        font(ctx, 84, "Black"); text(ctx, "Urbanisation", 520, 350, A_(WHITE, a0))
        font(ctx, 30, "Medium"); text(ctx, "the share of people who live in towns and cities", 520, 410, A_(MUTED, a0))
        ctx.restore()
    labs = (("HOW INDIA COUNTS", "how"), ("BETWEEN THE LINES", "between"), ("WHY IT MATTERS", "matter"))
    for i, (lab, w_) in enumerate(labs):
        tq = wt(6, w_) - 0.25
        q = P(t, tq, tq + 0.5, eback)
        if q <= 0: continue
        x = 460 + i * 500; y = 680
        ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        panel(ctx, x - 220, y - 90, 440, 180, 1.0, r=22, accent=AMBER)
        font(ctx, 64, "Black"); text(ctx, str(i + 1), x - 150, y + 24, A_(AMBER, 1), align="center")
        font(ctx, 28, "Black"); text(ctx, lab, x + 40, y + 12, A_(WHITE, 1), align="center", spacing=1)
        ctx.restore()
    ctx.restore()
ev(L(5) - 0.1, "pop", 0.5)
for _w in ("how", "between", "matter"): ev(wt(6, _w) - 0.25, "pop", 0.5)

# =========================================================== C  how India counts (lines 7-13)
def test_card(ctx, x, y, kind, lab1, lab2, q, ok, miss, t):
    if q <= 0: return
    ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
    panel(ctx, x - 170, y - 150, 340, 300, 1.0, r=20, accent=TEAL if miss <= 0 else CORAL)
    cy = y - 40
    if kind == "people":
        for k in range(10): figure(ctx, x - 108 + (k % 5) * 54, cy - 30 + (k // 5) * 62, 15, WHITE, 1.0)
    elif kind == "dense":
        for i in range(4):
            for j in range(3):
                ctx.set_source_rgba(*TOWN_C[:3], 0.25 + 0.2 * ((i + j) % 2)); rrect(ctx, x - 100 + i * 52, cy - 60 + j * 44, 46, 38, 5); ctx.fill()
        for k in range(14): ctx.set_source_rgba(1, 1, 1, 0.9); ctx.arc(x - 90 + (k * 37) % 200, cy - 50 + (k * 23) % 120, 4, 0, 6.283); ctx.fill()
    else:
        for k in range(4):
            figure(ctx, x - 96 + k * 64, cy + 50, 24, (FIELD2 if k == 3 else AMBER2), 1.0)
        font(ctx, 18, "Bold"); text(ctx, "FARM", x + 96, cy + 78, A_(FIELD2, 1), align="center")
    font(ctx, 34, "Black"); text(ctx, lab1, x, y + 82, A_(WHITE, 1), align="center")
    font(ctx, 20, "Bold"); text(ctx, lab2, x, y + 114, A_(MUTED, 1), align="center", spacing=2)
    if ok > 0 and miss <= 0: tick_mark(ctx, x + 130, y - 118, 26, ok, GREEN)
    if miss > 0: cross_mark(ctx, x + 130, y - 118, 26, miss, CORAL)
    ctx.restore()

def scene_census(ctx, t):
    t7, t9, t10, t11, t12, t13, t14 = L(7), L(9), L(10), L(11), L(12), L(13), L(14)
    ctx.save()
    cam(ctx, t, [(t7 - 0.3, 1.0, 960, 560), (t9, 1.08, 520, 600), (t10, 1.08, 1400, 600), (t12 - 0.2, 1.0, 960, 540), (t14, 1.03, 960, 540)], wob=0.5)
    a_b = 1 - P(t, t12 - 0.5, t12 - 0.1)
    if a_b > 0:
        ctx.set_source_rgba(*hexc("1A2640")[:3], a_b); ctx.rectangle(-1200, 760, W + 2400, 600); ctx.fill()
        q1 = P(t, t9 - 0.2, t9 + 0.6, eback)
        if q1 > 0:
            ctx.save(); ctx.translate(520, 760); SCs(ctx, 1, clamp(q1, 0, 1.1)); ctx.translate(-520, -760)
            town_hall(ctx, 520, 760, 170, a_b); ctx.restore()
            font(ctx, 40, "Black"); text(ctx, "STATUTORY TOWN", 520, 850, A_(WHITE, a_b * clamp(q1)), align="center", spacing=2)
            font(ctx, 24, "Bold"); text(ctx, "declared urban by the state, has a municipality", 520, 892, A_(MUTED, a_b * clamp(q1)), align="center")
        q2 = P(t, t10 - 0.2, t10 + 0.6, eback)
        if q2 > 0:
            for k, (dx, kd) in enumerate(((-170, "shop"), (-60, "rooms"), (50, "shop"), (160, "rooms"), (260, "workshop"))):
                qq = P(t, t10 - 0.1 + k * 0.08, t10 + 0.4 + k * 0.08, eback)
                if qq <= 0: continue
                x = 1360 + dx
                ctx.save(); ctx.translate(x, 760); SCs(ctx, 1, clamp(qq, 0, 1.1)); ctx.translate(-x, -760)
                if kd == "shop": shopfront(ctx, x, 760, 96, 104, hexc("3A3D63"), a_b, kind=k)
                elif kd == "rooms": rooms(ctx, x, 760, 92, a_b, floors=3)
                else: workshop(ctx, x, 760, 60, a_b, t)
                ctx.restore()
            font(ctx, 40, "Black"); text(ctx, "CENSUS TOWN", 1400, 850, A_(TOWN_C, a_b * clamp(q2)), align="center", spacing=2)
            font(ctx, 24, "Bold"); text(ctx, "no municipality, but passes three tests", 1400, 892, A_(MUTED, a_b * clamp(q2)), align="center")
            nm = P(t, wt(11, "no") - 0.2, wt(11, "no") + 0.3)
            if nm > 0: stamp(ctx, "NO MUNICIPALITY", 1400, 380, t, wt(11, "no") - 0.2, 34, CORAL, rot=-0.06)
    # the three tests
    if t > t12 - 0.4:
        a = 1.0
        headline(ctx, "Three tests for a census town", 230, t, t12 - 0.3, 56, WHITE, hi={1, 2})
        tw = (("people", "5,000+", "PEOPLE", wt(12, "five")), ("dense", "400+", "PEOPLE PER SQ KM", wt(12, "four")), ("work", "3 IN 4", "WORKING MEN NOT FARMING", wt(12, "three")))
        tm = wt(13, "miss") - 0.1
        for i, (kd, l1, l2, tt) in enumerate(tw):
            q = P(t, tt - 0.3, tt + 0.3, eback)
            miss = P(t, tm, tm + 0.3) if i == 2 else 0.0
            test_card(ctx, 520 + i * 440, 560, kd, l1, l2, q, P(t, tt + 0.6, tt + 1.0), miss, t)
        if t > tm + 0.4:
            stamp(ctx, "STILL A VILLAGE", 960, 900, t, wt(13, "village") - 0.2, 58, CORAL, rot=-0.05)
    ctx.restore()
    src_census(ctx, P(t, t12, t12 + 0.6))
ev(L(9) - 0.2, "hammer", 0.35); ev(L(10) - 0.1, "pop", 0.4)
for _w in ("five", "four", "three"): ev(wt(12, _w) - 0.3, "pop", 0.5); ev(wt(12, _w) + 0.6, "tick", 0.5)
ev(wt(11, "no") - 0.2, "stamp", 0.5); ev(wt(13, "miss") - 0.1, "error", 0.5); ev(wt(13, "village") - 0.2, "stamp", 0.6)

# =========================================================== D  the counts, 2001 and 2011, and the long line (lines 14-18)
URB = [(1960, 17.9), (1970, 19.7), (1980, 23.5), (1990, 25.6), (2000, 27.6), (2011, 31.3), (2020, 34.1), (2025, 35.7)]
def town_bar(ctx, x, base, stat, cens, q1, q2, year, a=1.0, scale=0.085):
    hs, hc = stat * scale * q1, cens * scale * q2
    ctx.set_source_rgba(*SLATE[:3], a); rrect(ctx, x - 90, base - hs, 180, hs, 6); ctx.fill()
    if hc > 0:
        ctx.set_source_rgba(*TOWN_C[:3], a); rrect(ctx, x - 90, base - hs - hc - 6, 180, hc, 6); ctx.fill()
    font(ctx, 34, "Black"); text(ctx, year, x, base + 50, A_(WHITE, a), align="center")
    return base - hs, base - hs - hc - 6

def scene_counts(ctx, t):
    t14, t15, t16, t17, t18, t19 = L(14), L(15), L(16), L(17), L(18), L(19)
    ctx.save(); cam(ctx, t, [(t14 - 0.3, 1.0, 960, 540), (t16 - 0.2, 1.02, 960, 540), (t16 + 0.3, 1.0, 960, 540), (t19, 1.04, 1100, 540)], wob=0.5)
    a_b = 1 - P(t, t16 - 0.5, t16 - 0.1)
    if a_b > 0:
        base = 820
        tb = wt(14, "four") - 0.2; tc = wt(14, "three") - 0.2; t01 = wt(15, "ten") - 0.2
        q11s, q11c = P(t, tb, tb + 0.8), P(t, tc, tc + 0.8)
        q01 = P(t, t01, t01 + 0.8)
        y1s, y1c = town_bar(ctx, 1240, base, 4041, 3894, q11s, q11c, "2011", a_b)
        y0s, y0c = town_bar(ctx, 680, base, 3799, 1362, q01, q01, "2001", a_b * clamp(q01 * 3))
        odometer(ctx, "4,041", 1240, (base + y1s) / 2 + 20, 48, A_(WHITE, a_b), q11s)
        odometer(ctx, "3,894", 1240, (y1s + y1c) / 2 + 20, 48, A_(INK, a_b), q11c)
        if q01 > 0:
            odometer(ctx, "3,799", 680, (base + y0s) / 2 + 20, 48, A_(WHITE, a_b), q01)
            odometer(ctx, "1,362", 680, (y0s + y0c) / 2 + 20, 40, A_(INK, a_b), q01)
            arrow(ctx, 800, y0c - 30, 1120, y1c - 30, P(t, t01 + 0.8, t01 + 1.6), TOWN_C, 6, 22, curve=-0.2)
            font(ctx, 30, "Black"); text(ctx, "NEARLY 3 TIMES AS MANY", 960, y1c - 120, A_(TOWN_C, P(t, t01 + 1.2, t01 + 1.8) * a_b), align="center", spacing=2)
        for i, (lab, col) in enumerate((("STATUTORY TOWNS", SLATE), ("CENSUS TOWNS", TOWN_C))):
            ctx.set_source_rgba(*col[:3], a_b * clamp(q11s)); rrect(ctx, 1460, 660 - i * 70, 28, 28, 6); ctx.fill()
            font(ctx, 26, "Bold"); text(ctx, lab, 1504, 684 - i * 70, A_(WHITE, a_b * clamp(q11s)), spacing=2)
        if t < t16: headline(ctx, "Towns counted by the census", 220, t, t14 - 0.2, 56, WHITE, hi={3})
    # long line: share urban by India's definition
    if t > t16 - 0.4:
        x0, x1, y0, y1 = 320, 1560, 820, 330
        a = P(t, t16 - 0.4, t16)
        ctx.set_source_rgba(*MUTED[:3], 0.4 * a); ctx.set_line_width(2)
        for v in (10, 20, 30, 40):
            yy = y0 - v / 40 * (y0 - y1); ctx.move_to(x0, yy); ctx.line_to(x1, yy); ctx.stroke()
            font(ctx, 22, "Bold"); text(ctx, f"{v}", x0 - 20, yy + 8, A_(MUTED, a), align="right")
        for yr in (1960, 1980, 2000, 2025):
            font(ctx, 24, "Bold"); text(ctx, str(yr), x0 + (yr - 1960) / 65 * (x1 - x0), y0 + 40, A_(MUTED, a), align="center")
        pts = series_xy(dense(URB, 0.5), x0, x1, y0, y1, 1960, 2025, 0, 40)
        tp = wt(16, "thirty") - 0.6; te = wt(17, "thirty")
        pr = mix(0, 0.78, P(t, t16, tp, eio)) + 0.22 * P(t, te - 1.2, te, eio)
        draw_series(ctx, pts, pr, CITY_C, a, 7)
        font(ctx, 24, "Bold"); text(ctx, "URBAN, OUT OF 100 (INDIA'S DEFINITION)", x0, y1 - 40, A_(MUTED, a), spacing=2)
        p11 = series_xy([(2011, 31.3)], x0, x1, y0, y1, 1960, 2025, 0, 40)[0]
        p25 = series_xy([(2025, 35.7)], x0, x1, y0, y1, 1960, 2025, 0, 40)[0]
        p60 = series_xy([(1960, 17.9)], x0, x1, y0, y1, 1960, 2025, 0, 40)[0]
        callout(ctx, t, t16 + 0.2, p60[0], p60[1], p60[0] + 60, p60[1] - 90, "1960: 18", CITY_C, 26)
        callout(ctx, t, tp + 0.5, p11[0], p11[1], p11[0] - 120, p11[1] - 120, "2011 CENSUS: 31", CITY_C, 28)
        callout(ctx, t, te - 0.1, p25[0], p25[1], p25[0] - 40, p25[1] + 110, "2025: ABOUT 36", AMBER2, 28)
        q = P(t, t18 - 0.2, t18 + 0.4, eback)
        if q > 0:
            ctx.save(); ctx.translate(1660, 430); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-1660, -430)
            cal_icon(ctx, 1660, 430, 120, 1.0)
            font(ctx, 30, "Black"); text(ctx, "2027", 1660, 540, A_(AMBER2, 1), align="center")
            font(ctx, 20, "Bold"); text(ctx, "NEXT CENSUS", 1660, 572, A_(WHITE, 1), align="center", spacing=2)
            ctx.restore()
    ctx.restore()
    src_census(ctx, P(t, t14, t14 + 0.5) * (1 - P(t, t17 - 0.4, t17)))
    src_wb(ctx, P(t, t17, t17 + 0.5))
ev(wt(14, "four") - 0.2, "rise", 0.5); ev(wt(14, "three") - 0.2, "rise", 0.5); ev(wt(15, "ten") - 0.2, "slide", 0.4)
ev(L(16), "draw", 0.4); ev(wt(17, "thirty") - 0.1, "chime", 0.4); ev(L(18) - 0.2, "pop", 0.5)

# =========================================================== E  the UN method: one rule, 1 km squares (lines 19-28)
GX0, GY0, GCELL = 300, 200, 56
def legend(ctx, x, y, a, lit):
    rows = (("CITIES", "1,500+ per sq km, 50,000+ people", CITY_C), ("TOWNS", "300+ per sq km, 5,000+ people", TOWN_C), ("RURAL", "everything else", RURAL_C))
    for i, (n, d, c) in enumerate(rows):
        q = lit[i]
        if q <= 0: continue
        yy = y + i * 110
        ctx.set_source_rgba(*c[:3], a * q); rrect(ctx, x, yy - 30, 44, 44, 8); ctx.fill()
        font(ctx, 34, "Black"); text(ctx, n, x + 64, yy, A_(WHITE, a * q), spacing=2)
        font(ctx, 20, "Bold"); text(ctx, d, x + 64, yy + 32, A_(MUTED, a * q))

def scene_grid(ctx, t):
    t19, t20, t21, t22, t23, t24, t25, t28, t29 = L(19), L(20), L(21), L(22), L(23), L(24), L(25), L(28), L(29)
    ctx.save()
    a_map = 1 - P(t, t25 - 0.5, t25 - 0.1)
    if a_map > 0:
        cam(ctx, t, [(t19 - 0.3, 1.0, 960, 560), (t21, 1.0, 960, 560), (t21 + 1.5, 1.55, 640, 480), (t22 - 0.2, 1.0, 960, 560), (t25, 1.0, 960, 560)], wob=0.4)
        p_cells = P(t, t20 + 0.2, t21 + 0.6, eio)
        p_nums = P(t, wt(21, "counts") - 0.4, wt(21, "counts") + 1.2) * (1 - P(t, t22 - 0.4, t22))
        cls = P(t, t22 - 0.1, t24 + 1.0, eio)
        only = None
        if t22 - 0.1 < t < t23 - 0.1: only = {2}
        elif t23 - 0.1 <= t < t24 - 0.1: only = {1, 2}
        grid_map(ctx, GX0, GY0, GCELL, t, p_cells, p_nums, cls, a_map, only=only)
        # lit 1 km square box
        q = P(t, wt(21, "squares") - 0.3, wt(21, "squares") + 0.3) * (1 - P(t, t22 - 0.3, t22))
        if q > 0:
            x, y = GX0 + 7 * GCELL, GY0 + 5 * GCELL
            ctx.set_source_rgba(*AMBER2[:3], q); ctx.set_line_width(4); ctx.rectangle(x, y, GCELL, GCELL); ctx.stroke()
            font(ctx, 22, "Black"); text(ctx, "1 KM", x + GCELL / 2, y - 14, A_(AMBER2, q), align="center", spacing=2)
    ctx.restore()
    if a_map > 0:
        legend(ctx, 1690 - 300, 420, a_map, (P(t, t22 - 0.1, t22 + 0.4), P(t, t23 - 0.1, t23 + 0.4), P(t, t24 - 0.1, t24 + 0.4)))
        if t < t22 - 0.3:
            headline(ctx, "One rule for every country", 140, t, t20 - 0.1, 50, WHITE, hi={1, 2})
        illus_tag(ctx, P(t, t21, t21 + 0.5) * a_map)
    # India under the UN rule
    if t > t25 - 0.5:
        a = P(t, t25 - 0.5, t25)
        ctx.save(); cam(ctx, t, [(t25 - 0.5, 1.0, 960, 560), (t28, 1.0, 960, 560), (t29, 1.04, 960, 560)], wob=0.4)
        f = blend_col(lambda k: SLATE, un_col, t, t25 - 0.2, 0.01)
        dimq = 1 - 0.6 * P(t, t28 - 0.3, t28 + 0.2)
        crowd(ctx, t, t25 - 0.4, f, a * dimq, glow_=0.6)
        x0, x1 = col_x(0, 39); group_label(ctx, x0, x1, 340, "4 IN 10", "IN CITIES", CITY_C, P(t, t25 + 0.3, t25 + 0.8) * dimq)
        x0, x1 = col_x(40, 83); group_label(ctx, x0, x1, 340, "44", "IN TOWNS", TOWN_C, P(t, L(26) - 0.1, L(26) + 0.4) * dimq)
        x0, x1 = col_x(84, 99); group_label(ctx, x0, x1, 340, "1 IN 6", "RURAL", RURAL_C, P(t, L(27) - 0.1, L(27) + 0.4) * dimq)
        ctx.restore()
        tm = wt(25, "eighty") - 0.6
        a2 = P(t, tm, tm + 0.4) * (1 - P(t, L(26) - 0.4, L(26)))
        if a2 > 0:
            odometer(ctx, "589", 820, 240, 90, A_(CITY_C, a2), P(t, tm, tm + 1.0))
            font(ctx, 30, "Black"); text(ctx, "MILLION INDIANS IN CITIES", 900, 226, A_(WHITE, a2), spacing=2)
            font(ctx, 22, "Bold"); text(ctx, "UN METHOD, 2025", 900, 260, A_(MUTED, a2), spacing=2)
        if t < t25 - 0.1:
            pass
        q = P(t, t28 - 0.2, t28 + 0.5, eback)
        if q > 0:
            ctx.save(); ctx.translate(960, 560); SCs(ctx, clamp(q, 0, 1.08)); ctx.translate(-960, -560)
            panel(ctx, 330, 400, 1260, 320, 1.0, r=24, accent=TEAL)
            font(ctx, 26, "Bold"); text(ctx, "THE UNITED NATIONS NOTES", 400, 470, A_(TEAL, 1), spacing=4)
            kwords(ctx, "Countries like India often count only", 400, 560, t, t28, 50, WHITE, weight="ExtraBold", align="left")
            kwords(ctx, "their cities as urban, and many towns as rural", 400, 640, t, t28 + 0.5, 50, AMBER2, weight="ExtraBold", align="left")
            ctx.restore()
        src_un(ctx, P(t, t25, t25 + 0.5) * (1 - P(t, t28 - 0.4, t28)))
        src_unfaq(ctx, P(t, t28, t28 + 0.5))
ev(L(20), "swish", 0.4); ev(L(21) - 0.1, "tiles", 0.35); ev(wt(21, "counts") - 0.3, "type", 0.4)
for _i in (22, 23, 24): ev(L(_i) - 0.1, "fill", 0.4)
ev(L(25) - 0.3, "cascade", 0.4); boom_at(wt(25, "eighty") - 0.3, 0.3, 0.4); ev(L(28) - 0.2, "paper", 0.5)

# =========================================================== F  which number is right: two rulers (lines 29-32)
def scene_rulers(ctx, t):
    t29, t30, t31, t32, t33 = L(29), L(30), L(31), L(32), L(33)
    ctx.save(); cam(ctx, t, [(t29 - 0.3, 1.05, 960, 560), (t31, 1.0, 960, 560), (t33, 1.03, 960, 540)], wob=0.4)
    headline(ctx, "So which number is right?", 200, t, t29, 64, WHITE, hi={3, 4})
    # one settlement in the middle
    base = 700
    q = P(t, t29 + 0.2, t29 + 0.8, eback)
    ctx.set_source_rgba(*hexc("1A2640")[:3], clamp(q)); ctx.rectangle(500, base, 920, 14); ctx.fill()
    for k, (dx, kd) in enumerate(((-300, "field"), (-190, "rooms"), (-80, "shop"), (30, "rooms"), (140, "workshop"), (250, "shop"), (330, "field"))):
        qq = P(t, t29 + 0.2 + k * 0.06, t29 + 0.7 + k * 0.06, eback)
        if qq <= 0: continue
        x = 960 + dx
        ctx.save(); ctx.translate(x, base); SCs(ctx, 1, clamp(qq, 0, 1.1)); ctx.translate(-x, -base)
        if kd == "field": field(ctx, x - 50, base, 100, 1.0, t)
        elif kd == "rooms": rooms(ctx, x, base, 80, 1.0, floors=2 + k % 2)
        elif kd == "shop": shopfront(ctx, x, base, 90, 96, hexc("3A3D63"), 1.0, kind=k)
        else: workshop(ctx, x, base, 56, 1.0, t)
        ctx.restore()
    for k in range(12): figure(ctx, 560 + k * 70 + 20 * math.sin(t + k), base + 4, 12, WHITE, clamp(q) * 0.8)
    # two rulers
    pa = P(t, t31 - 0.2, t31 + 0.6)
    ruler(ctx, 260, 300, 620, clamp(pa * 2), "INDIA'S COUNT", AMBER, p=pa)
    font(ctx, 28, "ExtraBold"); text(ctx, "Is it run and working like a town?", 260, 420, A_(WHITE, pa), )
    pb = P(t, t32 - 0.2, t32 + 0.6)
    ruler(ctx, 1040, 300, 620, clamp(pb * 2), "THE UN COUNT", TEAL, p=pb)
    font(ctx, 28, "ExtraBold"); text(ctx, "How crowded is the ground?", 1040, 420, A_(WHITE, pb))
    a30 = P(t, t30 - 0.2, t30 + 0.3) * (1 - P(t, t31 - 0.4, t31))
    if a30 > 0:
        chip(ctx, "BOTH RIGHT, FOR WHAT THEY MEASURE", W / 2, 860, a30, col=GREEN, size=34, fill=0.2, tcol=WHITE)
    if t > t31 + 0.4:
        chip(ctx, "BOTH RIGHT, FOR WHAT THEY MEASURE", W / 2, 860, P(t, t31 + 0.4, t31 + 0.8) * 0.85, col=GREEN, size=30, fill=0.16, tcol=WHITE)
    ctx.restore()
ev(L(29) + 0.2, "build", 0.4); ev(L(30) - 0.2, "ding", 0.4); ev(L(31) - 0.2, "slide", 0.4); ev(L(32) - 0.2, "slide", 0.4)

# =========================================================== G  a big village on a highway (EXAMPLE, lines 33-41)
VX0, VBASE = 230, 720
def scene_village(ctx, t):
    t33, t34, t35, t36, t37, t38 = L(33), L(34), L(35), L(36), L(37), L(38)
    ctx.save()
    cam(ctx, t, [(t33 - 0.4, 1.0, 960, 560), (t34, 1.0, 960, 560), (t36 - 0.2, 1.0, 960, 560), (t36 + 0.4, 1.5, 330, 500), (t37 - 0.1, 1.3, 520, 560), (t38, 1.0, 960, 560)], wob=0.5)
    grow = P(t, t34 - 0.2, t35 + 1.2, eio)
    # sky tint gets busier
    ctx.set_source_rgba(*hexc("1A2640")[:3], 1); ctx.rectangle(-300, VBASE, W + 600, 500); ctx.fill()
    growing_village(ctx, VX0, VBASE, grow, t, 1.0)
    highway(ctx, -300, W + 300, VBASE + 70, 90, t, 1.0)
    signboard(ctx, 150, VBASE + 10, 80, "VILLAGE", "GRAM PANCHAYAT" if t > L(37) - 0.2 else None, 1.0, shake=P(t, t36, t36 + 0.3) * (1 - P(t, t36 + 0.8, t36 + 1.2)), t=t)
    q = P(t, t37 - 0.2, t37 + 0.5, eback)
    if q > 0:
        ctx.save(); ctx.translate(1700, VBASE); SCs(ctx, 1, clamp(q, 0, 1.1)); ctx.translate(-1700, -VBASE)
        panchayat(ctx, 1700, VBASE, 130, 1.0); ctx.restore()
    ctx.restore()
    yr = int(round(mix(2005, 2025, grow)))
    ay = P(t, t34 - 0.3, t34) * (1 - P(t, t36 - 0.3, t36))
    if ay > 0:
        font(ctx, 26, "Bold"); text(ctx, "YEAR", 960, 200, A_(MUTED, ay), align="center", spacing=4)
        font(ctx, 96, "Black"); text(ctx, str(yr), 960, 300, A_(WHITE, ay), align="center")
    a35 = P(t, wt(35, "no") - 0.2, wt(35, "no") + 0.3) * (1 - P(t, t36 - 0.3, t36))
    if a35 > 0: chip(ctx, "MOST NO LONGER FARM", W / 2, 380, a35, col=TEAL, size=30, fill=0.2, tcol=WHITE)
    if t < t34 - 0.2: headline(ctx, "A big village on a highway", 230, t, t33, 60, WHITE, hi={2})
    a36 = P(t, wt(36, "still") - 0.2, wt(36, "still") + 0.3) * (1 - P(t, t38 - 0.3, t38))
    if a36 > 0:
        font(ctx, 44, "Black"); text(ctx, "Still says: village", 960, 220, A_(AMBER2, a36), align="center")
    example_tag(ctx, P(t, t33, t33 + 0.5))
ev(L(33), "truck", 0.4); ev(L(34) - 0.2, "build", 0.4)
for _k in range(6): ev(L(34) + 0.4 + _k * 0.55, "hammer", 0.25)
ev(L(35), "murmur", 0.35); ev(L(36) - 0.1, "creak", 0.4); ev(L(37) - 0.2, "pop", 0.4); ev(L(34) + 1.5, "horn", 0.2)

def scene_runs(ctx, t):
    t38, t39, t40, t41, t42 = L(38), L(39), L(40), L(41), L(42)
    ctx.save(); cam(ctx, t, [(t38 - 0.3, 1.0, 960, 560), (t39, 1.05, 560, 560), (t40, 1.05, 1360, 560), (t41, 1.0, 960, 560), (t42, 1.03, 960, 560)], wob=0.4)
    base = 620
    q1 = P(t, t38 + 0.2, t38 + 0.8, eback); q2 = P(t, t38 + 0.5, t38 + 1.1, eback)
    if q1 > 0:
        ctx.save(); ctx.translate(560, base); SCs(ctx, clamp(q1, 0, 1.1)); ctx.translate(-560, -base)
        town_hall(ctx, 560, base, 150, 1.0); ctx.restore()
    if q2 > 0:
        ctx.save(); ctx.translate(1360, base); SCs(ctx, clamp(q2, 0, 1.1)); ctx.translate(-1360, -base)
        panchayat(ctx, 1360, base, 150, 1.0); ctx.restore()
    kinds = (("road", "road"), ("drain", "drains"), ("water", "water"), ("waste", "rubbish"))
    for i, (kd, w_) in enumerate(kinds):
        tq = wt(39, w_) - 0.2
        q = P(t, tq, tq + 0.4, eback)
        if q > 0:
            x = 380 + i * 120
            ctx.save(); ctx.translate(x, 760); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -760)
            ctx.set_source_rgba(*AMBER[:3], 0.16); ctx.arc(x, 760, 50, 0, 6.283); ctx.fill()
            service(ctx, x, 760, 60, kd, 1.0, AMBER2); ctx.restore()
        q2_ = P(t, t40 + 0.3 + i * 0.12, t40 + 0.7 + i * 0.12, eback)
        if q2_ > 0:
            x = 1180 + i * 120
            ctx.set_source_rgba(*SLATE[:3], 0.18 * clamp(q2_)); ctx.arc(x, 760, 50, 0, 6.283); ctx.fill()
            service(ctx, x, 760, 60 * clamp(q2_, 0, 1.1), kd, clamp(q2_) * 0.55, MUTED)
    font(ctx, 26, "Bold")
    text(ctx, "MEANT TO PLAN FOR A CROWDED PLACE", 560, 860, A_(AMBER2, P(t, t39, t39 + 0.5) * (1 - P(t, t41 - 0.3, t41))), align="center", spacing=2)
    text(ctx, "SMALLER BUDGET, FEWER POWERS", 1360, 860, A_(MUTED, P(t, t40 + 0.3, t40 + 0.8) * (1 - P(t, t41 - 0.3, t41))), align="center", spacing=2)
    ctx.restore()
    headline(ctx, "Towns and villages are run differently", 250, t, t38, 54, WHITE, hi={4, 5}, a=1 - P(t, t39 - 0.3, t39))
    if t > t41 - 0.3:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * P(t, t41 - 0.3, t41)); rrect(ctx, 250, 830, 1420, 96, 48); ctx.fill()
        kwords(ctx, "Grows like a town, run like a village", W / 2, 895, t, t41, 52, WHITE, weight="Black", hi={3, 7})
for _w in ("road", "drains", "water", "rubbish"): ev(wt(39, _w) - 0.2, "pop", 0.45)
ev(L(40) + 0.3, "slide", 0.3); boom_at(L(41), 0.3, 0.4)

# =========================================================== H  money: spending per person (lines 42-47)
def note_stack(ctx, x, base, h, w, col, a=1.0, n=None):
    n = n or int(h / 14)
    for k in range(n):
        y = base - (k + 1) * 14
        if base - y > h: break
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2 + 4 * math.sin(k * 1.7), y, w, 11, 3); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.rectangle(x - w / 2 + 10 + 4 * math.sin(k * 1.7), y + 4, w - 20, 2); ctx.fill()

def scene_money(ctx, t):
    t42, t43, t44, t45, t46, t47, t48 = L(42), L(43), L(44), L(45), L(46), L(47), L(48)
    ctx.save(); cam(ctx, t, [(t42 - 0.3, 1.0, 960, 540), (t45, 1.05, 760, 560), (t46, 1.05, 1160, 560), (t47, 1.0, 960, 540), (t48, 1.03, 960, 540)], wob=0.4)
    if t < t44 + 0.3:
        headline(ctx, "Why does the count matter?", 420, t, t42, 76, WHITE, hi={4})
        if t > t43 - 0.2: chip(ctx, "1. MONEY", W / 2, 560, P(t, t43 - 0.2, t43 + 0.3), size=40, fill=0.2)
    else:
        base = 830
        tu = wt(45, "six") - 0.5; tr = wt(46, "four") - 0.5
        pu = P(t, tu, tu + 1.2, eio); pr = P(t, tr, tr + 1.2, eio)
        hu, hr = 6996 / 7000 * 460 * pu, 4122 / 7000 * 460 * pr
        ctx.set_source_rgba(*hexc("1A2640")[:3], 1); ctx.rectangle(300, base, 1320, 10); ctx.fill()
        note_stack(ctx, 700, base, hu, 220, CITY_C)
        note_stack(ctx, 1220, base, hr, 220, RURAL_C)
        font(ctx, 34, "Black"); text(ctx, "URBAN", 700, base + 56, A_(CITY_C, 1), align="center", spacing=3)
        text(ctx, "RURAL", 1220, base + 56, A_(RURAL_C, 1), align="center", spacing=3)
        if pu > 0:
            font(ctx, 76, "Black"); rtext(ctx, "₹", 590, base - hu - 40, A_(WHITE, clamp(pu * 3)), align="right")
            odometer(ctx, "6,996", 720, base - hu - 40, 76, A_(WHITE, 1), pu)
        if pr > 0:
            font(ctx, 76, "Black"); rtext(ctx, "₹", 1110, base - hr - 40, A_(WHITE, clamp(pr * 3)), align="right")
            odometer(ctx, "4,122", 1240, base - hr - 40, 76, A_(WHITE, 1), pr)
        font(ctx, 24, "Bold"); text(ctx, "SPENDING PER PERSON, PER MONTH (2023-24)", 960, 265, A_(MUTED, P(t, tu, tu + 0.5)), align="center", spacing=3)
        tg = wt(47, "seventy") - 0.4
        qg = P(t, tg, tg + 0.5, eback)
        if qg > 0:
            arrow(ctx, 1110, base - hr - 140, 830, base - hu + 40, P(t, tg, tg + 0.6), AMBER2, 6, 22, curve=0.25)
            ctx.save(); ctx.translate(1590, 350); SCs(ctx, clamp(qg, 0, 1.1)); ctx.translate(-1590, -350)
            panel(ctx, 1380, 250, 420, 200, 1.0, r=20, accent=AMBER)
            font(ctx, 22, "Bold"); text(ctx, "URBAN IS HIGHER BY", 1590, 300, A_(MUTED, 1), align="center", spacing=2)
            font(ctx, 72, "Black"); text(ctx, "70%", 1590, 384, A_(AMBER2, 1), align="center")
            q84 = P(t, wt(47, "eighty") - 0.2, wt(47, "eighty") + 0.3)
            font(ctx, 26, "Bold"); text(ctx, "2011-12: 84%", 1590, 430, A_(WHITE, q84), align="center")
            ctx.restore()
    ctx.restore()
    src_hces(ctx, P(t, L(45), L(45) + 0.5))
ev(L(42), "riser", 0.35); ev(L(43) - 0.2, "pop", 0.5); ev(wt(45, "six") - 0.5, "coins", 0.5); ev(wt(46, "four") - 0.5, "coins", 0.45)
ev(wt(47, "seventy") - 0.4, "ding", 0.4)

# =========================================================== I  being close together (lines 48-53)
SPREAD = scatter_pts(26, 5, 280, 300, 1360, 520)
CLUST = cluster_pts(26, 9, 960, 560, 250)
KIND_N = [WHITE, TEAL, AMBER2] * 9
def scene_close(ctx, t):
    t48, t49, t50, t51, t52, t53, t54 = L(48), L(49), L(50), L(51), L(52), L(53), L(54)
    ctx.save(); cam(ctx, t, [(t48 - 0.3, 1.0, 960, 560), (t50, 1.0, 960, 560), (t51, 1.12, 960, 560), (t53, 1.0, 960, 560), (t54, 1.03, 960, 560)], wob=0.4)
    m = P(t, t49 + 0.4, t50 + 0.2, eio)
    pts = [(mix(a_[0], b_[0], m), mix(a_[1], b_[1], m)) for a_, b_ in zip(SPREAD, CLUST)]
    a = P(t, t48 - 0.2, t48 + 0.4)
    links = network(ctx, pts, 150, a, AMBER2, t, kinds=KIND_N, pulse=t > t51 - 0.4)
    ctx.restore()
    if t < t49 + 0.2: headline(ctx, "Why are towns better off?", 250, t, t48, 64, WHITE, hi={3, 4})
    ab = P(t, t49 + 0.3, t49 + 0.8)
    if ab > 0:
        font(ctx, 24, "Bold"); text(ctx, "LINKS BETWEEN PEOPLE", 1660, 520, A_(MUTED, ab), align="center", spacing=3)
        font(ctx, 84, "Black"); text(ctx, str(links), 1660, 610, A_(AMBER2, ab), align="center")
    for i, (lab, w_, col) in enumerate((("A JOB", "job", WHITE), ("A SUPPLIER", "supplier", TEAL), ("A CUSTOMER", "customer", AMBER2))):
        q = P(t, wt(50, w_) - 0.2, wt(50, w_) + 0.3) * (1 - P(t, t52 - 0.4, t52))
        if q > 0: chip(ctx, lab, 520 + i * 440, 920, q, col=col, size=30, fill=0.2, tcol=WHITE)
    q = P(t, t51 - 0.2, t51 + 0.3) * (1 - P(t, t52 - 0.4, t52))
    if q > 0: chip(ctx, "IDEAS SPREAD FASTER", W / 2, 200, q, col=TEAL, size=32, fill=0.2, tcol=WHITE)
    if t > t52 - 0.3:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * P(t, t52 - 0.3, t52)); rrect(ctx, 360, 150, 1200, 150, 30); ctx.fill()
        font(ctx, 24, "Bold"); text(ctx, "ECONOMISTS CALL IT", W / 2, 200, A_(MUTED, P(t, t52, t52 + 0.4)), align="center", spacing=4)
        kwords(ctx, "Agglomeration", W / 2, 272, t, wt(52, "agglomeration") - 0.2, 64, AMBER2, weight="Black")
    if t > t53 - 0.2:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * P(t, t53 - 0.2, t53 + 0.2)); rrect(ctx, 200, 860, 1520, 96, 48); ctx.fill()
        kwords(ctx, "Being close together can make people more productive", W / 2, 925, t, t53, 44, WHITE, weight="Black", hi={6})
ev(L(48), "pop", 0.4); ev(L(49) + 0.4, "whoosh", 0.4); ev(L(50) + 0.2, "ping", 0.35)
for _w in ("job", "supplier", "customer"): ev(wt(50, _w) - 0.2, "pop", 0.4)
ev(L(51) - 0.2, "ping", 0.4); ev(wt(52, "agglomeration") - 0.2, "stamp", 0.4)

# =========================================================== J  planning, K the future, L the costs (lines 54-59)
def scene_plan(ctx, t):
    t54, t55, t56, t57, t58, t59, t60 = L(54), L(55), L(56), L(57), L(58), L(59), L(60)
    if t < t56 - 0.3:
        ctx.save(); cam(ctx, t, [(t54 - 0.3, 1.0, 960, 560), (t55 + 1.5, 1.08, 960, 600)], wob=0.4)
        ctx.set_source_rgba(*hexc("1A2640")[:3], 1); ctx.rectangle(-300, VBASE, W + 600, 500); ctx.fill()
        growing_village(ctx, VX0, VBASE, 1.0, t, 1.0)
        highway(ctx, -300, W + 300, VBASE + 70, 90, t, 1.0)
        signboard(ctx, 150, VBASE + 10, 80, "VILLAGE", "GRAM PANCHAYAT", 1.0)
        ctx.restore()
        chip(ctx, "2. PLANNING", W / 2, 200, P(t, t54 - 0.2, t54 + 0.3), size=40, fill=0.2)
        for i, (kd, w_) in enumerate((("drain", "drains"), ("bus", "buses"), ("water", "water"))):
            tq = wt(55, w_) - 0.2
            q = P(t, tq, tq + 0.4, eback)
            if q <= 0: continue
            x = 700 + i * 260; y = 360
            ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 100, y - 90, 200, 180, 1.0, r=20)
            service(ctx, x, y, 90, kd, 1.0, WHITE, missing=P(t, tq + 0.3, tq + 0.6))
            ctx.restore()
        example_tag(ctx, P(t, t54, t54 + 0.4))
    elif t < t58 - 0.3:
        ctx.save(); cam(ctx, t, [(t56 - 0.3, 1.0, 960, 560), (t57 + 2, 1.25, 1290, 520)], wob=0.4)
        world_map(ctx, {"356": (P(t, t57 - 0.2, t57 + 0.6), AMBER)}, 0.55 * P(t, t56 - 0.3, t56 + 0.3), x0=60, y0=170, w=1800)
        for k in range(8):
            ph = (t * 0.5 + k / 8) % 1
            x = 1290 + 120 * math.cos(k * 0.8); y = 640 - 80 * math.sin(k * 1.3) - ph * 140
            q = P(t, t57, t57 + 0.4)
            figure(ctx, x, y, 10, AMBER2, q * (1 - ph))
        ctx.restore()
        chip(ctx, "3. THE FUTURE", W / 2, 200, P(t, t56 - 0.2, t56 + 0.3), size=40, fill=0.2)
        a = P(t, wt(57, "most") - 0.3, wt(57, "most") + 0.3)
        if a > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * a); rrect(ctx, 260, 820, 1400, 110, 30); ctx.fill()
            font(ctx, 36, "Black"); text(ctx, "ONE OF A FEW COUNTRIES ADDING THE MOST", W / 2, 866, A_(WHITE, a), align="center", spacing=1)
            text(ctx, "CITY DWELLERS BY 2050", W / 2, 912, A_(AMBER2, a), align="center", spacing=1)
        src_un(ctx, P(t, t57, t57 + 0.5))
    else:
        ctx.save(); cam(ctx, t, [(t58 - 0.3, 1.08, 960, 560), (t59, 1.0, 960, 560), (t60, 1.02, 960, 560)], wob=0.6)
        from obj5 import tower
        for k in range(9):
            tower(ctx, 260 + k * 180, 720, 130, 260 + (k * 97) % 260, 1.0, hexc("2A3D63"), lit=0.5, t=t)
        ctx.set_source_rgba(*ROAD_C[:3], 1); ctx.rectangle(-200, 720, W + 400, 160); ctx.fill()
        for k in range(16):
            x = 120 + k * 118 + (6 * math.sin(t * 3 + k) if t < t59 else (t - t59) * 120 % 118)
            car(ctx, x, 790 + (k % 2) * 60, 40, [WHITE, AMBER2, CORAL, hexc("7FB6D9")][k % 4])
        smog(ctx, 0, W, 430, t, P(t, wt(58, "pollution") - 0.3, wt(58, "pollution") + 0.4) * (1 - 0.8 * P(t, t59, t59 + 1.0)))
        q = P(t, wt(58, "rents") - 0.3, wt(58, "rents") + 0.3, eback)
        if q > 0:
            ctx.save(); ctx.translate(1560, 360); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-1560, -360)
            price_tag(ctx, 1460, 300, 220, 110, 1.0, CORAL, rot=0.12)
            font(ctx, 34, "Black"); text(ctx, "RENT", 1580, 366, A_(WHITE, 1), align="center")
            arrow(ctx, 1700, 400, 1700, 260, P(t, wt(58, "rents"), wt(58, "rents") + 0.5), CORAL, 8, 24)
            ctx.restore()
        # blueprint grid when planned
        bp = P(t, t59 + 0.2, t59 + 1.0)
        if bp > 0:
            ctx.set_source_rgba(*BLUE[:3], 0.35 * bp); ctx.set_line_width(1.5)
            for k in range(0, W, 60): ctx.move_to(k, 180); ctx.line_to(k, 900); ctx.stroke()
            for k in range(180, 900, 60): ctx.move_to(0, k); ctx.line_to(W, k); ctx.stroke()
        ctx.restore()
        for i, (lab, w_) in enumerate((("TRAFFIC", "traffic"), ("POLLUTION", "pollution"), ("HIGH RENTS", "rents"))):
            q = P(t, wt(58, w_) - 0.2, wt(58, w_) + 0.3) * (1 - P(t, t59 - 0.3, t59))
            if q > 0: chip(ctx, lab, 560 + i * 400, 200, q, col=CORAL, size=32, fill=0.2, tcol=WHITE)
        if t > t59 - 0.2:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * P(t, t59 - 0.2, t59 + 0.2)); rrect(ctx, 280, 200, 1360, 96, 48); ctx.fill()
            kwords(ctx, "Closeness helps most when the place is planned for it", W / 2, 265, t, t59, 44, WHITE, weight="Black", hi={6, 7})
ev(L(54) - 0.2, "pop", 0.5)
for _w in ("drains", "buses", "water"): ev(wt(55, _w) - 0.2, "pop", 0.4); ev(wt(55, _w) + 0.1, "error", 0.25)
ev(L(56) - 0.2, "whoosh", 0.4); ev(L(57), "rise", 0.4); ev(L(58) - 0.2, "horn", 0.35); ev(wt(58, "pollution") - 0.2, "wind", 0.3)
ev(wt(58, "rents") - 0.3, "register", 0.4); ev(L(59) + 0.2, "draw", 0.4)

# =========================================================== M  recap (lines 60-65)
RECAP = [
    ("share", "URBANISATION", "Share of people in towns and cities", 61),
    ("third", "ABOUT 1 IN 3", "Urban by India's own count", 62),
    ("eight", "8 IN 10+", "In cities or towns by the UN rule", 63),
    ("village", "IN BETWEEN", "Grew like towns, run as villages", 64),
]
def scene_recap(ctx, t):
    t60 = L(60)
    ctx.save(); cam(ctx, t, [(t60 - 0.3, 1.04, 960, 540), (L(64), 1.0, 960, 540), (L(66), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 200, A_(AMBER2, P(t, t60 - 0.2, t60 + 0.3)), align="center", spacing=6)
    for i, (kd, big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 300 + i * 440; y = 560
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 230, 400, 460, 1.0, r=24, accent=AMBER)
        cy = y - 90
        if kd == "share":
            for k in range(10):
                figure(ctx, x - 150 + (k % 5) * 75, cy - 40 + (k // 5) * 85, 20, CITY_C if k < 4 else RURAL_C, 1.0)
        elif kd == "third":
            town_hall(ctx, x, cy + 90, 72, 1.0)
        elif kd == "eight":
            grid_map(ctx, x - 132, cy - 80, 11, t, 1.0, 0.0, 1.0, 1.0)
        else:
            signboard(ctx, x, cy + 70, 70, "VILLAGE", None, 1.0)
        font(ctx, 42, "Black"); text(ctx, big, x, y + 110, A_(AMBER2, 1), align="center")
        font(ctx, 22, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 340: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 150 + j * 30, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
    q = P(t, L(65) - 0.2, L(65) + 0.3)
    if q > 0:
        for i, (lab, w_) in enumerate((("INCOMES", "incomes"), ("PLANNING", "planning"), ("SERVICES", "services"))):
            qq = P(t, wt(65, w_) - 0.2, wt(65, w_) + 0.3)
            if qq > 0: chip(ctx, lab, 560 + i * 400, 900, qq, col=TEAL, size=30, fill=0.2, tcol=WHITE)
for _i in (61, 62, 63, 64): ev(L(_i) - 0.2, "pop", 0.6)
for _w in ("incomes", "planning", "services"): ev(wt(65, _w) - 0.2, "ping", 0.35)

# =========================================================== N  take-away (lines 66-68)
def scene_take(ctx, t):
    t66, t67, t68 = L(66), L(67), L(68)
    ctx.save(); cam(ctx, t, [(t66 - 0.5, 1.0, 960, 540), (t68, 1.03, 960, 540), (LE(68) + 1, 1.07, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 200, A_(AMBER2, P(t, t66 - 0.3, t66 + 0.3)), align="center", spacing=6)
    a = P(t, t67 - 0.2, t67 + 0.4) * (1 - P(t, t68 - 0.3, t68 + 0.2) * 0.5)
    font(ctx, 26, "Bold"); text(ctx, "WHEN YOU HEAR", W / 2, 270, A_(MUTED, a), align="center", spacing=4)
    kwords(ctx, "\"India is only one third urban\"", W / 2, 345, t, wt(67, "india") - 0.2, 58, WHITE, weight="ExtraBold", alpha=a)
    qa = P(t, wt(67, "whose") - 0.6, wt(67, "whose") - 0.1)
    if qa > 0:
        ruler(ctx, 560, 470, 800, qa, "INDIA'S RULE", AMBER, mark=0.36, p=qa)
        ruler(ctx, 560, 560, 800, qa, "UN RULE", TEAL, mark=0.84, p=qa)
        font(ctx, 26, "Bold"); text(ctx, "ASK", W / 2, 425, A_(AMBER2, qa), align="center", spacing=5)
        kwords(ctx, "Urban by whose rule?", W / 2, 690, t, wt(67, "urban") - 0.1, 56, AMBER2, weight="Black", alpha=1 - P(t, t68 - 0.3, t68 + 0.2))
    ctx.restore()
    if t > t68 - 0.2:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.78 * P(t, t68 - 0.2, t68 + 0.3)); rrect(ctx, 160, 730, 1600, 200, 50); ctx.fill()
        kwords(ctx, "Is the place planned and run", W / 2, 805, t, t68 + 0.4, 52, WHITE, weight="Black", hi={3, 5})
        kwords(ctx, "for the people who actually live there?", W / 2, 880, t, t68 + 1.0, 52, AMBER2, weight="Black")
ev(L(66) - 0.3, "riser", 0.4); ev(L(67), "pop", 0.4); ev(wt(67, "whose") - 0.6, "draw", 0.4); ev(L(68) - 0.2, "drumroll", 0.3); ev(LE(68), "chime", 0.35)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(68) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Census of India, UN World Urbanization Prospects 2025, World Bank, MoSPI. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(68) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(68) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(5) - 0.3, scene_name, "focus", 0.7), (L(7) - 0.4, scene_census, "zoom", 0.45),
    (L(14) - 0.3, scene_counts, "whip", 0.34), (L(19) - 0.4, scene_grid, "tiles", 1.0),
    (L(29) - 0.3, scene_rulers, "cut", 0.18), (L(33) - 0.4, scene_village, "dip", 0.7),
    (L(38) - 0.3, scene_runs, "doors", 0.7), (L(42) - 0.3, scene_money, "iris", 0.6),
    (L(48) - 0.3, scene_close, "wipe", 0.55), (L(54) - 0.3, scene_plan, "shutter", 0.9),
    (L(60) - 0.4, scene_recap, "whip", 0.34), (L(66) - 0.5, scene_take, "focus", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(5), "Three questions"), (L(7), "How India counts"), (L(14), "Towns in the census"),
            (L(19), "The UN method"), (L(29), "Which number is right"), (L(33), "A village on a highway"),
            (L(38), "Run like a village"), (L(42), "Why it matters: money"), (L(48), "Being close together"),
            (L(54), "Planning and the future"), (L(58), "The costs of crowding"), (L(60), "Recap"),
            (L(66), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(68) + 0.5, DUR + 1)]
QSPAN = [(L(7), L(29)), (L(29), L(42)), (L(42), L(60))]
QLAB = ("HOW INDIA COUNTS", "BETWEEN THE LINES", "WHY IT MATTERS")
TRACK_END = L(60)
TRACK_HIDE = [(L(19) - 0.4, L(22) - 0.2), (L(29) - 0.4, L(33) - 0.4)]
LEAKS = [L(7) - 0.3, L(19) - 0.3, L(42) - 0.3, L(60) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(5) - 0.4, L(5))) + 0.5 * P(t, L(60), L(60) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = []
for _li, _w in ((1, "thirty"), (14, "four"), (14, "three"), (15, "thirteen"), (16, "thirty"), (17, "thirty"), (25, "five"), (45, "six"), (46, "four"), (47, "seventy")):
    _tk.append(wt(_li, _w))
AUD = dict(drops=[wt(2, "one") - 0.4, wt(13, "village") - 0.4, L(42), wt(57, "most") - 0.3],
           progB=[(L(42), L(56))], progC=L(60), intro=L(3),
           beat=[(L(7) + 1.0, L(13) - 0.5), (L(19) + 0.6, L(25) - 0.5), (L(33) + 0.3, L(37) - 0.4), (L(48) + 0.3, L(52) - 0.4), (L(58), L(60) - 0.4)],
           bass0=L(5) + 0.4, take=L(66),
           arp=[(L(5) + 0.4, L(13) - 0.6), (L(14), L(28) - 0.6), (L(29), L(42) - 0.8), (L(48), L(56) - 1.2), (LE(68) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(61) + 0.2], outro=LE(68) + 0.9)
