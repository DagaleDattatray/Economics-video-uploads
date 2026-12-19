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
from obj13 import *
from fx3 import any_flag, waffle
from obj4 import factory, field as field4

def src_wb(ctx, a): src_tag(ctx, "Source: World Bank, World Development Indicators, 2025 (current US$)", a)
def src_wbp(ctx, a): src_tag(ctx, "Source: World Bank, GDP per person, 2025 (current US$)", a)
def src_ppp(ctx, a): src_tag(ctx, "Source: World Bank, GDP per person, PPP (current international $), 2025", a)
def src_pop(ctx, a): src_tag(ctx, "Source: World Bank, population, 2025", a)
def src_mospi(ctx, a): src_tag(ctx, "Source: MoSPI, Second Advance Estimates 2025-26, 27 Feb 2026", a)
def src_plfs(ctx, a): src_tag(ctx, "Source: MoSPI PLFS 2025 (workers); MoSPI GVA 2025-26 (output)", a)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0, x=W / 2):
    kwords(ctx, s, x, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)

def bubble(ctx, x, y, w, h, a):
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * a); rrect(ctx, x, y, w, h, h / 2); ctx.fill()

# =========================================================== A  hook (lines 0-4): two equal pots, very unequal plates
def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 600), (t1, 1.0, 960, 560), (t2, 1.0, 960, 560), (t2 + 1.2, 1.04, 960, 540), (t4, 1.0, 960, 540)], wob=0.5)
    pa = P(t, 0.1, 0.8) * (1 - 0.8 * P(t, t2 - 0.3, t2 + 0.4))
    sw = 1 - 0.35 * P(t, t2 - 0.3, t2 + 0.5, eio)
    for k, (code, name, val, x) in enumerate((("in", "INDIA", "$3.96 TN", 620), ("gb", "BRITAIN", "$4.00 TN", 1300))):
        q = P(t, 0.2 + 0.25 * k, 0.9 + 0.25 * k, eback)
        if q <= 0: continue
        ctx.save(); ctx.translate(x, 760); SCx(ctx, clamp(q, 0, 1.1) * sw); ctx.translate(-x, -760)
        handi(ctx, x, 760, 200, pa, t + k, label="GDP", sub=name)
        any_flag(ctx, code, x, 400, 40, pa)
        ctx.restore()
        va = P(t, wt(1, "four") - 0.2, wt(1, "four") + 0.3) * (1 - P(t, t2 - 0.3, t2))
        if va > 0:
            odometer(ctx, val, x, 330, 70, AMBER2, P(t, wt(1, "four") - 0.2, wt(1, "four") + 0.9))
    # the plates: same pot, very different plate
    qa = P(t, t2 - 0.1, t2 + 0.5)
    if qa > 0:
        for k, (code, name, h, x) in enumerate((("in", "INDIA", 18, 620), ("gb", "BRITAIN", 380, 1300))):
            g = P(t, wt(2, "twenty") - 0.2 + 0.2 * k, wt(2, "twenty") + 0.8 + 0.2 * k, eo5)
            leaf_plate(ctx, x, 800, 190, qa, food=0.0, heap=max(1, h * g), heap_col=AMBER2)
            font(ctx, 26, "Bold"); text(ctx, name, x, 900, A_(WHITE, qa), align="center", spacing=4)
            font(ctx, 22, "Medium"); text(ctx, "on each plate", x, 932, A_(MUTED, qa), align="center")
        sa = P(t, wt(2, "twenty") + 0.4, wt(2, "twenty") + 0.8)
        if sa > 0: slam(ctx, "21x", 960, 640, t, wt(2, "twenty") + 0.4, 120, AMBER2)
    ctx.restore()
    src_wb(ctx, P(t, wt(1, "World") - 0.2, wt(1, "World") + 0.3) * (1 - P(t, t3, t3 + 0.4)))
    if t < t3 - 0.2:
        headline(ctx, "Same size economy?", 200, t, 0.4, 56, WHITE, hi={1}, a=1 - P(t, t2 - 0.6, t2 - 0.2))
    if t2 - 0.2 < t < t3 - 0.2:
        headline(ctx, "Income per person", 200, t, t2, 56, WHITE, hi={2}, a=1 - P(t, t3 - 0.6, t3 - 0.2))
    if t > t3 - 0.3:
        a = 1 - P(t, t4 - 0.3, t4)
        headline(ctx, "How can both be true?", 200, t, t3 - 0.1, 66, WHITE, hi={3, 4}, a=a)
    if t > t4 - 0.2:
        bubble(ctx, 560, 120, 800, 140, P(t, t4 - 0.2, t4 + 0.2))
        x0, tw = kwords(ctx, "PER PERSON", W / 2, 218, t, wt(4, "per") - 0.15, 96, AMBER2, weight="Black")
        marker(ctx, x0 - 10, 236, tw + 20, 12, P(t, wt(4, "per") + 0.3, wt(4, "per") + 0.8))
ev(0.3, "riser", 0.35); ev(0.25, "sizzle", 0.4); ev(wt(1, "four") - 0.2, "rise", 0.45)
ev(L(2) - 0.15, "whoosh", 0.4); ev(wt(2, "twenty") - 0.1, "fill", 0.4); boom_at(wt(2, "twenty") + 0.4, 0.6, 0.6)
ev(L(3) - 0.1, "pop", 0.35); boom_at(wt(4, "per") - 0.1, 0.4, 0.5)

# =========================================================== B  the wedding feast (lines 5-12)
NEAR = (760, 880); FAR = (1800, 560)
def feast_bg(ctx, t, a=1.0):
    ctx.set_source_rgba(*hexc("1A2640")[:3], a); ctx.rectangle(-400, 860, W + 800, 500); ctx.fill()
    # rows of dhurrie stripes on the floor, in perspective
    for k in range(6):
        ctx.set_source_rgba(*mixc(hexc("7A2E3A"), hexc("A2453A"), k % 2)[:3], 0.55 * a)
        y0 = mix(NEAR[1] + 40, FAR[1] + 20, 0);
    ctx.set_source_rgba(*hexc("7A2E3A")[:3], 0.7 * a)
    ctx.move_to(NEAR[0] - 160, NEAR[1] + 90); ctx.line_to(FAR[0] - 60, FAR[1] + 24); ctx.line_to(FAR[0] + 60, FAR[1] + 34); ctx.line_to(NEAR[0] + 260, NEAR[1] + 120); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 0.35 * a); ctx.set_line_width(3)
    ctx.move_to(NEAR[0] - 120, NEAR[1] + 96); ctx.line_to(FAR[0] - 40, FAR[1] + 27); ctx.stroke()
    string_lights(ctx, -60, 1000, 120, 140, t, a, n=20); string_lights(ctx, 900, W + 60, 90, 120, t, a, n=18, seed=2)
    marigold(ctx, -40, W + 40, 40, 0.9 * a, n=14)

def scene_feast(ctx, t):
    t5, t6, t7, t8, t9, t10, t11, t12, t13 = (L(i) for i in range(5, 14))
    ctx.save(); cam(ctx, t, [(t5 - 0.3, 1.12, 1100, 600), (t6, 1.0, 960, 540), (t7, 1.08, 640, 600), (t9 - 0.2, 1.08, 640, 600),
                             (t9 + 0.5, 1.0, 1100, 620), (t11, 1.18, 860, 760), (t12 - 0.3, 1.0, 960, 540)], wob=0.5)
    da = 1 - 0.85 * P(t, t12 - 0.2, t12 + 0.3)
    feast_bg(ctx, t, da)
    # the cook and the pot
    pp = P(t, wt(7, "pot") - 0.3, wt(7, "pot") + 0.4, eback)
    if pp > 0:
        cook(ctx, 160, 880, 90, da * clamp(pp), t)
        ctx.save(); ctx.translate(400, 860); SCx(ctx, clamp(pp, 0, 1.1)); ctx.translate(-400, -860)
        handi(ctx, 400, 860, 190, da, t, glow_=P(t, t8 - 0.2, t8 + 0.4) * (1 - P(t, t9, t9 + 0.5)))
        ctx.restore()
    gp = P(t, t6 - 0.2, wt(6, "guests") + 1.6)
    eat = P(t, wt(6, "leaf"), wt(6, "leaf") + 0.6)
    guest_line(ctx, NEAR[0], NEAR[1], FAR[0], FAR[1], 13, 74, 30, t, da, gp, food=eat, eat=eat)
    # guest counter ticks along the line
    if t9 - 0.2 < t < t11 + 0.3:
        ca = P(t, t10 - 0.2, t10 + 0.3) * (1 - P(t, t11, t11 + 0.3))
        for k in range(13):
            u = k / 12; x = mix(NEAR[0], FAR[0], u); y = mix(NEAR[1], FAR[1], u) - mix(74, 30, u) * 1.9
            q = P(t, t10 + 0.05 * k, t10 + 0.05 * k + 0.3, eback)
            if q > 0 and ca > 0:
                ctx.set_source_rgba(*AMBER[:3], ca); ctx.arc(x, y, 14 * clamp(q, 0, 1.2) * mix(1, 0.6, u), 0, 6.283); ctx.fill()
                font(ctx, int(mix(18, 12, u)), "Black"); text(ctx, str(k + 1), x, y + 6 * mix(1, 0.7, u), A_(INK, ca), align="center")
    ctx.restore()
    callout(ctx, t, wt(8, "GDP") - 0.2, 400, 690, 520, 430, "POT = GDP: everything produced in a year", AMBER, 28, t1=t9 + 0.2)
    callout(ctx, t, wt(10, "population") - 0.3, 1300, 640, 1220, 400, "GUESTS = POPULATION", TEAL, 30, t1=t11)
    callout(ctx, t, wt(11, "plate") - 0.2, 860, 960, 1010, 430, "PLATE = GDP PER PERSON", AMBER2, 32, t1=t12 - 0.1)
    # line 12: same pot, two lines
    sa = P(t, t12 - 0.2, t12 + 0.4)
    if sa > 0:
        for k, (n, food, lab, x) in enumerate(((3, 1.0, "SHORT LINE: FULL PLATES", 500), (14, 0.25, "LONG LINE: SMALL PLATES", 1420))):
            q = P(t, t12 + 0.3 * k - 0.1, t12 + 0.3 * k + 0.5, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 600); SCx(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -600)
            panel(ctx, x - 400, 290, 800, 560, sa, r=26, accent=AMBER)
            handi(ctx, x - 250, 720, 90, sa, t + k, steam_a=0.7, ladle=False)
            for j in range(n):
                col = j % 7; row = j // 7
                gx = x - 110 + col * 60 + (0 if n > 3 else j * 40); gy = 600 + row * 120
                seated(ctx, gx, gy, 30, SHIRT[j % 6], sa, t, 1.0, ph=j)
                leaf_plate(ctx, gx + 2, gy + 6, 22 if n > 3 else 26, sa, food)
                if n <= 3: leaf_plate(ctx, gx + 2, gy + 6, 26, sa, 0, heap=46)
            font(ctx, 26, "Black"); text(ctx, lab, x, 360, A_(AMBER2 if k == 0 else WHITE, sa), align="center", spacing=1)
            ctx.restore()
        example_tag(ctx, sa * (1 - P(t, t13 - 0.3, t13)))
    if t < t6 + 0.2:
        headline(ctx, "Picture a wedding feast", 220, t, t5 - 0.1, 60, WHITE, hi={2, 3}, a=1 - P(t, t6, t6 + 0.4))
ev(L(5) - 0.1, "dhol", 0.5); ev(wt(6, "guests") - 0.2, "murmur", 0.4); ev(wt(6, "leaf") - 0.1, "leaf", 0.5)
ev(wt(7, "pot") - 0.3, "clank", 0.4); ev(wt(7, "pot"), "sizzle", 0.5); ev(wt(8, "GDP") - 0.2, "pop", 0.45)
for _k in range(0, 13, 3): ev(L(10) + 0.05 * _k, "tick", 0.3)
ev(wt(10, "population") - 0.3, "pop", 0.45); ev(wt(11, "plate") - 0.2, "pop", 0.5); ev(L(12) - 0.1, "whoosh", 0.4)

# =========================================================== C  three questions (line 13)
QCARDS = (("pot", "HOW BIG IS THE POT?", "pot"), ("line", "HOW LONG IS THE LINE?", "line"), ("plate", "WHAT IS ON EACH PLATE?", "plate"))
def scene_q(ctx, t):
    t13 = L(13)
    ctx.save(); cam(ctx, t, [(t13 - 0.3, 1.04, 960, 540), (L(14), 1.0, 960, 540)], wob=0.3)
    for k, (kd, lab, w_) in enumerate(QCARDS):
        q = P(t, wt(13, w_) - 0.3, wt(13, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 560
        ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 260, 480, 500, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 210, A_(AMBER2, 1))
        if kd == "pot": handi(ctx, x, y + 70, 120, 1.0, t, ladle=False)
        elif kd == "line":
            for j in range(5): seated(ctx, x - 150 + j * 75, y + 60, 40, SHIRT[j], 1.0, t, 1.0, ph=j); leaf_plate(ctx, x - 148 + j * 75, y + 68, 26, 1.0)
        else: leaf_plate(ctx, x, y + 20, 150, 1.0, 1.0)
        font(ctx, 28, "Black"); text(ctx, lab, x, y + 190, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("pot", "line", "plate"): ev(wt(13, _w) - 0.3, "pop", 0.5)

# =========================================================== D  the pot: biggest economies (lines 14-21)
POTS = [("us", "UNITED STATES", 30.77, "United"), ("cn", "CHINA", 19.50, "China"), ("de", "GERMANY", 5.05, "Germany"),
        ("jp", "JAPAN", 4.44, "Japan"), ("gb", "BRITAIN", 4.00, "Britain"), ("in", "INDIA", 3.96, None)]
BX, BY0, BDY, BMAX = 470, 300, 92, 1150
def scene_pot(ctx, t):
    t14, t15, t16, t17, t18, t19, t20, t21, t22 = (L(i) for i in range(14, 23))
    ctx.save()
    cam(ctx, t, [(t14 - 0.3, 1.05, 960, 560), (t16, 1.0, 960, 560), (wt(17, "only") - 0.2, 1.0, 960, 560), (wt(17, "only") + 0.5, 1.4, 700, 760),
                 (t18 - 0.2, 1.4, 700, 760), (t18 + 0.4, 1.0, 960, 560), (t21, 1.0, 960, 560), (t22, 1.04, 700, 700)], wob=0.4)
    font(ctx, 24, "Bold"); text(ctx, "THE POT: TOTAL GDP, 2025", BX - 300, 230, A_(AMBER2, P(t, t14 - 0.2, t14 + 0.3)), spacing=4)
    for i, (code, name, v, w_) in enumerate(POTS):
        y = BY0 + i * BDY
        t0 = (wt(17, w_) - 0.3) if w_ else (wt(15, "three") - 0.4)
        q = P(t, t0, t0 + 0.6, eo5)
        gq = P(t, t14 + 0.1 * i, t14 + 0.1 * i + 0.5) * (1 - q)
        if gq > 0:
            ctx.set_source_rgba(*SLATE[:3], 0.25 * gq); rrect(ctx, BX + 40, y - 26, BMAX * (0.25 if code == "in" else 0.5), 52, 10); ctx.fill()
            font(ctx, 20, "Bold"); text(ctx, f"#{i + 1}", BX - 300, y + 8, A_(MUTED, 0.6 * gq), align="center")
            font(ctx, 26, "Black"); text(ctx, "?", BX - 250, y + 10, A_(MUTED, 0.6 * gq), align="center")
        if q <= 0: continue
        isin = code == "in"
        any_flag(ctx, code, BX - 250, y, 26, q)
        font(ctx, 24, "Black" if isin else "Bold"); text(ctx, name, BX - 210, y + 9, A_(AMBER2 if isin else WHITE, q))
        bw = BMAX * v / 31.0 * q
        ctx.set_source_rgba(*(AMBER if isin else SLATE)[:3], 0.95 * q); rrect(ctx, BX + 40, y - 26, max(8, bw), 52, 10); ctx.fill()
        if isin:
            glow(ctx, BX + 40 + bw, y, 80, AMBER, 0.4 * q * (0.6 + 0.4 * math.sin(t * 4)))
        font(ctx, 26, "Black"); text(ctx, f"${v:.2f} TN" if v < 10 else f"${v:.1f} TN", BX + 60 + bw, y + 10, A_(AMBER2 if isin else WHITE, q))
        font(ctx, 20, "Bold"); text(ctx, f"#{i + 1}", BX - 300, y + 8, A_(MUTED, q), align="center")
    # sixth
    ra = P(t, wt(16, "sixth") - 0.2, wt(16, "sixth") + 0.3)
    if ra > 0 and t < t18 + 0.3:
        stamp(ctx, "6TH", 1500, 820, t, wt(16, "sixth") - 0.1, 70, AMBER, rot=-0.06)
    ja = P(t, wt(17, "only") + 0.2, wt(17, "only") + 0.6) * (1 - P(t, t18 - 0.3, t18))
    if ja > 0:
        y5, y6 = BY0 + 4 * BDY, BY0 + 5 * BDY; xb = BX + 40 + BMAX * 4.0 / 31.0
        ctx.set_source_rgba(*AMBER2[:3], ja); ctx.set_line_width(3); ctx.move_to(xb + 4, y5 + 30); ctx.line_to(xb + 4, y6 - 30); ctx.stroke()
        font(ctx, 22, "Black"); text(ctx, "ONLY JUST", xb + 140, y5 + 52, A_(AMBER2, ja), align="center", spacing=2)
    # fourth? projections
    fa = P(t, wt(18, "fourth") - 0.3, wt(18, "fourth") + 0.2) * (1 - P(t, t20 - 0.3, t20))
    if fa > 0:
        bubble(ctx, 1100, 690, 700, 230, fa)
        font(ctx, 26, "Bold"); text(ctx, "\"INDIA IS 4TH\"", 1450, 760, A_(WHITE, fa), align="center", spacing=2)
        if t > wt(19, "projections") - 0.2: stamp(ctx, "PROJECTION", 1450, 840, t, wt(19, "projections") - 0.1, 44, CORAL, rot=-0.05)
    ma = P(t, wt(19, "rupee") - 0.2, wt(19, "rupee") + 0.3) * (1 - P(t, t20 - 0.3, t20))
    if ma > 0:
        font(ctx, 24, "Bold"); text(ctx, "Ranks in dollars move when the rupee moves", 1450, 960 - 330, A_(MUTED, ma), align="center")
    # growing fast
    ga = P(t, wt(21, "growing") - 0.3, wt(21, "growing") + 0.3)
    if ga > 0:
        y = BY0 + 5 * BDY; xb = BX + 40 + BMAX * 3.96 / 31.0
        arrow(ctx, xb + 200, y + 60, xb + 200, y - 120, P(t, wt(21, "climbing") - 0.4, wt(21, "climbing") + 0.4), GREEN, lw=10, head=26)
        chip(ctx, "GROWING FAST", xb + 200, y + 100, ga, col=GREEN, size=26, fill=0.22, tcol=WHITE)
    ctx.restore()
    src_wb(ctx, P(t, t15, t15 + 0.4) * (1 - P(t, t22 - 0.4, t22)))
ev(L(14) - 0.2, "riser", 0.35); ev(wt(15, "three") - 0.4, "fill", 0.4); boom_at(wt(16, "sixth") - 0.1, 0.5, 0.55)
for _n in ("United", "China", "Germany", "Japan", "Britain"): ev(wt(17, _n) - 0.3, "pop", 0.35)
ev(wt(17, "only"), "whoosh", 0.4); ev(wt(19, "projections") - 0.1, "stamp", 0.5); ev(wt(21, "growing") - 0.3, "rise", 0.4)

# =========================================================== E  the line: population (lines 22-26)
def scene_line(ctx, t):
    t22, t23, t24, t25, t26, t27 = (L(i) for i in range(22, 28))
    ctx.save(); cam(ctx, t, [(t22 - 0.3, 1.0, 960, 560), (t24, 1.0, 960, 560), (t25, 1.03, 960, 560), (t27, 1.0, 960, 560)], wob=0.4)
    font(ctx, 24, "Bold"); text(ctx, "THE LINE: PEOPLE, 2025", 160, 240, A_(TEAL, P(t, t22 - 0.2, t22 + 0.3)), spacing=4)
    # Britain: one guest
    ba = P(t, wt(24, "seven") - 0.4, wt(24, "seven") + 0.2)
    if ba > 0:
        any_flag(ctx, "gb", 210, 420, 30, ba); font(ctx, 24, "Bold"); text(ctx, "BRITAIN", 260, 430, A_(WHITE, ba), spacing=3)
        seated(ctx, 560, 470, 50, SHIRT[0], ba, t, 1); leaf_plate(ctx, 562, 480, 34, ba, 1.0)
        font(ctx, 22, "Medium"); text(ctx, "1 guest", 640, 450, A_(MUTED, ba))
        odometer(ctx, "7 CRORE", 1500, 450, 76, WHITE, P(t, wt(24, "seven") - 0.3, wt(24, "seven") + 0.8))
    # India: twenty one guests
    ia = P(t, wt(23, "one") - 0.4, wt(23, "one") + 0.2)
    if ia > 0:
        any_flag(ctx, "in", 210, 640, 30, ia); font(ctx, 24, "Bold"); text(ctx, "INDIA", 260, 650, A_(AMBER2, ia), spacing=3)
        n_on = 1 + int(20 * P(t, t25 - 0.2, t25 + 1.6)) if t > t25 - 0.2 else 1
        for k in range(21):
            x = 300 + k * 68; q = 1.0 if k < n_on else 0.12
            seated(ctx, x, 830, 34, SHIRT[k % 6], ia * q, t, 1, ph=k); leaf_plate(ctx, x + 2, 838, 22, ia * q, 0.4)
        odometer(ctx, "146 CRORE", 1500, 650, 76, AMBER2, P(t, wt(23, "one") - 0.3, wt(23, "one") + 1.0))
        font(ctx, 22, "Medium"); text(ctx, "the most of any country", 1500, 690, A_(MUTED, P(t, wt(23, "most") - 0.2, wt(23, "most") + 0.3)), align="center")
    ra = P(t, wt(25, "twenty") - 0.2, wt(25, "twenty") + 0.3) * (1 - P(t, t26 - 0.3, t26))
    if ra > 0:
        bubble(ctx, 760, 480, 400, 110, ra); kwords(ctx, "1 : 21", 960, 560, t, wt(25, "twenty") - 0.1, 80, AMBER2, weight="Black")
    ctx.restore()
    pa = P(t, t26 - 0.2, t26 + 0.3)
    if pa > 0:
        bubble(ctx, 400, 820, 1120, 80, pa)
        kwords(ctx, "Almost the same pot. 21 times the plates.", W / 2, 873, t, t26 - 0.1, 38, WHITE, weight="Black", hi={5, 6})
    src_pop(ctx, P(t, t23, t23 + 0.4) * (1 - P(t, t27 - 0.4, t27)))
ev(L(22) - 0.2, "whoosh", 0.35); ev(wt(23, "one") - 0.3, "murmur", 0.5); ev(wt(24, "seven") - 0.3, "pop", 0.4)
for _k in range(0, 20, 2): ev(L(25) - 0.2 + _k * 0.08, "tick", 0.3)
boom_at(wt(25, "twenty") - 0.1, 0.5, 0.5); ev(L(26) - 0.1, "ding", 0.35)

# =========================================================== F  the plate: GDP per person (lines 27-35)
PLATES = [("us", "US", 90027, (31, "ninety")), ("gb", "BRITAIN", 57602, (30, "fifty")), ("cn", "CHINA", 13862, (32, "thirteen")),
          ("vn", "VIETNAM", 5066, (33, "Vietnam")), ("lk", "SRI LANKA", 5002, (33, "Sri")), ("in", "INDIA", 2702, (29, "two")),
          ("bd", "BANGLADESH", 2597, (33, "Bangladesh"))]
PBASE, PMAX = 820, 470
def fmt_usd(v): return "$" + f"{v:,}"
def scene_plate(ctx, t):
    t27, t28, t29, t34, t35, t36 = L(27), L(28), L(29), L(34), L(35), L(36)
    ctx.save(); cam(ctx, t, [(t27 - 0.3, 1.04, 960, 540), (t29 - 0.3, 1.0, 960, 540), (wt(29, "two") + 0.3, 1.0, 960, 540), (wt(29, "two") + 1.0, 1.35, 1400, 700), (L(30) - 0.2, 1.35, 1400, 700),
                             (L(30) + 0.5, 1.0, 960, 540), (t34, 1.0, 960, 540), (t36, 1.03, 960, 540)], wob=0.4)
    # division: pot / line = plate
    da = P(t, t27 - 0.2, t27 + 0.3) * (1 - P(t, t29 - 0.5, t29 - 0.1))
    if da > 0:
        handi(ctx, 420, 680, 140, da, t, label="GDP", ladle=False)
        font(ctx, 120, "Black"); text(ctx, "÷" if False else "/", 720, 620, A_(AMBER2, P(t, wt(28, "Divide") - 0.2, wt(28, "Divide") + 0.2) * da), align="center")
        lq = P(t, wt(28, "line") - 0.2, wt(28, "line") + 0.3) * da
        for j in range(5): seated(ctx, 860 + j * 60, 640, 34, SHIRT[j], lq, t, 1, ph=j); leaf_plate(ctx, 862 + j * 60, 648, 22, lq, 0.5)
        font(ctx, 22, "Bold"); text(ctx, "PEOPLE", 980, 720, A_(TEAL, lq), align="center", spacing=3)
        eq = P(t, wt(28, "GDP") - 0.3, wt(28, "GDP") + 0.2) * da
        font(ctx, 120, "Black"); text(ctx, "=", 1280, 640, A_(AMBER2, eq), align="center")
        leaf_plate(ctx, 1550, 620, 140, eq, 1.0)
        font(ctx, 24, "Bold"); text(ctx, "GDP PER PERSON", 1550, 720, A_(AMBER2, eq), align="center", spacing=3)
    # the plates
    pa = P(t, t29 - 0.4, t29) * (1 - 0.75 * P(t, t34 - 0.2, t34 + 0.3))
    if pa > 0:
        font(ctx, 24, "Bold"); text(ctx, "ON EACH PLATE: GDP PER PERSON, 2025", 160, 240, A_(AMBER2, pa), spacing=4)
        ctx.set_source_rgba(*MUTED[:3], 0.4 * pa); ctx.set_line_width(2); ctx.move_to(140, PBASE + 50); ctx.line_to(1780, PBASE + 50); ctx.stroke()
        for i, (code, name, v, (li, w_)) in enumerate(PLATES):
            x = 250 + i * 235
            t0 = wt(li, w_) - 0.3
            q = P(t, t0, t0 + 0.9, eo5)
            if q <= 0:
                gq = pa * P(t, t29 - 0.2 + 0.08 * i, t29 + 0.3 + 0.08 * i)
                if gq > 0: leaf_plate(ctx, x, PBASE, 100, 0.35 * gq, food=0); font(ctx, 26, "Black"); text(ctx, "?", x, PBASE - 40, A_(MUTED, 0.5 * gq), align="center")
                continue
            isin = code == "in"
            h = max(6, PMAX * v / 90027) * q
            leaf_plate(ctx, x, PBASE, 100, pa, food=0, heap=h, heap_col=AMBER if isin else hexc("9FB2D4"))
            any_flag(ctx, code, x, PBASE + 100, 24, pa * clamp(q * 2))
            font(ctx, 20, "Bold"); text(ctx, name, x, PBASE + 154, A_(AMBER2 if isin else WHITE, pa * clamp(q * 2)), align="center", spacing=1)
            font(ctx, 30 if isin else 26, "Black"); text(ctx, fmt_usd(int(v * q)), x, PBASE - h - 30, A_(AMBER2 if isin else WHITE, pa * clamp(q * 2)), align="center")
        la = P(t, wt(33, "almost") - 0.3, wt(33, "almost") + 0.2) * (1 - P(t, t34 - 0.3, t34))
        if la > 0:
            x1, x2 = 250 + 5 * 235, 250 + 6 * 235
            ctx.set_source_rgba(*AMBER2[:3], la); ctx.set_line_width(3)
            ctx.move_to(x1 - 70, PBASE - 120); ctx.line_to(x2 + 70, PBASE - 120); ctx.stroke()
            font(ctx, 22, "Black"); text(ctx, "ALMOST LEVEL", (x1 + x2) / 2, PBASE - 136, A_(AMBER2, la), align="center", spacing=2)
    ctx.restore()
    # two ways of measuring the same India
    ba = P(t, wt(34, "size") - 0.3, wt(34, "size") + 0.2)
    if ba > 0:
        for k, (big, small, col, w_) in enumerate((("6TH", "BY THE SIZE OF THE POT", AMBER2, (34, "size")), ("LOWER MIDDLE", "BY WHAT IS ON THE PLATE", WHITE, (34, "lower")))):
            q = P(t, wt(*w_) - 0.3, wt(*w_) + 0.3, eback)
            if q <= 0: continue
            x = 560 + k * 800; y = 520
            ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            ctx.set_source_rgba(0.03, 0.06, 0.13, 0.92); rrect(ctx, x - 340, y - 140, 680, 260, 30); ctx.fill()
            ctx.set_source_rgba(*col[:3], 0.8); ctx.set_line_width(3); rrect(ctx, x - 340, y - 140, 680, 260, 30); ctx.stroke()
            any_flag(ctx, "in", x, y - 90, 26, 1.0)
            font(ctx, 72 if k == 0 else 60, "Black"); text(ctx, big, x, y + 20, A_(col, 1), align="center")
            font(ctx, 22, "Bold"); text(ctx, small, x, y + 80, A_(MUTED, 1), align="center", spacing=2)
            ctx.restore()
    ta = P(t, t35 - 0.2, t35 + 0.3)
    if ta > 0:
        bubble(ctx, 360, 760, 1200, 80, ta)
        kwords(ctx, "Same India. Two ways to measure. Two pictures.", W / 2, 813, t, t35 - 0.1, 36, WHITE, weight="Black", hi={4, 5})
    src_wbp(ctx, P(t, t29, t29 + 0.4) * (1 - P(t, t34, t34 + 0.4)))
ev(L(27) - 0.2, "whoosh", 0.35); ev(wt(28, "Divide") - 0.2, "pop", 0.4); ev(wt(28, "GDP") - 0.3, "leaf", 0.5)
for _li, _w in ((29, "two"), (30, "fifty"), (31, "ninety"), (32, "thirteen"), (33, "Bangladesh"), (33, "Sri"), (33, "Vietnam")): ev(wt(_li, _w) - 0.3, "fill", 0.35)
ev(wt(33, "almost") - 0.3, "draw", 0.35); ev(wt(34, "size") - 0.3, "pop", 0.5); ev(wt(34, "lower") - 0.3, "pop", 0.5); ev(L(35) - 0.1, "ding", 0.35)

# =========================================================== G  in rupees (lines 36-38)
def scene_rupee(ctx, t):
    t36, t37, t38, t39 = L(36), L(37), L(38), L(39)
    ctx.save(); cam(ctx, t, [(t36 - 0.3, 1.04, 960, 540), (t37, 1.0, 960, 540), (t38, 1.0, 960, 540), (t39, 1.03, 960, 600)], wob=0.4)
    ya = P(t, t36 - 0.1, t36 + 0.4) * (1 - P(t, t38 - 0.3, t38))
    if ya > 0:
        font(ctx, 26, "Bold"); text(ctx, "NATIONAL INCOME PER PERSON, 2025-26", W / 2, 300, A_(MUTED, ya), align="center", spacing=4)
        ia = ya * (1 - P(t, wt(36, "two") - 0.5, wt(36, "two") - 0.2))
        if ia > 0: kwords(ctx, "In rupees", W / 2, 440, t, t36 - 0.1, 110, WHITE, weight="Black", hi={1}, alpha=ia)
        odometer(ctx, "₹2,07,598", W / 2, 440, 130, AMBER2, P(t, wt(36, "two") - 0.3, wt(36, "two") + 1.2))
        font(ctx, 26, "Bold"); text(ctx, "FOR THE WHOLE YEAR", W / 2, 500, A_(WHITE, ya), align="center", spacing=4)
        ma = P(t, wt(37, "seventeen") - 0.3, wt(37, "seventeen") + 0.2)
        if ma > 0:
            for k in range(12):
                q = P(t, wt(37, "seventeen") - 0.3 + 0.05 * k, wt(37, "seventeen") + 0.1 + 0.05 * k, eback)
                x = 300 + k * 120
                leaf_plate(ctx, x, 700, 46, ya * clamp(q), food=1.0)
                font(ctx, 16, "Bold"); text(ctx, "JFMAMJJASOND"[k], x, 760, A_(MUTED, ya * clamp(q)), align="center")
            bubble(ctx, 660, 800, 600, 90, ma * ya)
            font(ctx, 44, "Black"); rtext(ctx, "about ₹17,300 a month", W / 2, 860, A_(WHITE, ma * ya), align="center")
    # average includes the richest: a few tall heaps
    aa = P(t, t38 - 0.3, t38 + 0.2)
    if aa > 0:
        hs = [30, 34, 40, 42, 48, 55, 62, 75, 95, 420]
        avg = sum(hs) / len(hs)
        for k, h in enumerate(hs):
            q = P(t, t38 - 0.2 + 0.06 * k, t38 + 0.5 + 0.06 * k, eo5)
            x = 330 + k * 140
            leaf_plate(ctx, x, 820, 60, aa, food=0, heap=h * q, heap_col=CORAL if k == 9 else hexc("9FB2D4"))
        y = 820 - avg * P(t, wt(38, "average") - 0.2, wt(38, "average") + 0.5)
        ctx.set_source_rgba(*AMBER2[:3], aa); ctx.set_line_width(4); ctx.set_dash([16, 10]); ctx.move_to(240, y); ctx.line_to(1700, y); ctx.stroke(); ctx.set_dash([])
        font(ctx, 24, "Black"); text(ctx, "AVERAGE", 240, y - 16, A_(AMBER2, aa), spacing=3)
        callout(ctx, t, wt(38, "richest") - 0.3, 1590, 420, 1250, 300, "a few very full plates", CORAL, 28)
        ra = P(t, wt(38, "less") - 0.3, wt(38, "less") + 0.2)
        if ra > 0:
            font(ctx, 26, "Bold"); text(ctx, "MANY PLATES SIT BELOW THE AVERAGE", 900, 900, A_(WHITE, ra), align="center", spacing=2)
        example_tag(ctx, aa)
    ctx.restore()
    src_mospi(ctx, P(t, t36, t36 + 0.4) * (1 - P(t, t38 - 0.4, t38)))
ev(wt(36, "two") - 0.3, "rise", 0.45); ev(wt(37, "seventeen") - 0.3, "leaf", 0.5); ev(L(38) - 0.2, "fill", 0.4); ev(wt(38, "richest") - 0.3, "pop", 0.4)

# =========================================================== H  a fair correction: prices (lines 39-46)
def price_card(ctx, x, y, title, code, coins_n, a, t):
    panel(ctx, x - 260, y - 200, 520, 400, a, r=24)
    any_flag(ctx, code, x - 180, y - 140, 26, a)
    font(ctx, 26, "Black"); text(ctx, title, x - 140, y - 130, A_(WHITE, a), spacing=2)
    # scissors and comb, for a haircut
    ctx.set_source_rgba(*WHITE[:3], 0.9 * a); ctx.set_line_width(5)
    ctx.arc(x - 150, y - 20, 22, 0, 6.283); ctx.stroke(); ctx.arc(x - 150, y + 40, 22, 0, 6.283); ctx.stroke()
    ctx.move_to(x - 130, y - 10); ctx.line_to(x - 40, y + 30); ctx.move_to(x - 130, y + 30); ctx.line_to(x - 40, y - 10); ctx.stroke()
    for k in range(coins_n):
        coin(ctx, x + 40 + (k % 4) * 46, y + 60 - (k // 4) * 46, 20, a)
    font(ctx, 20, "Bold"); text(ctx, "COST OF ONE HAIRCUT", x, y + 150, A_(MUTED, a), align="center", spacing=2)

def scene_ppp(ctx, t):
    t39, t40, t41, t42, t43, t44, t45, t46, t47 = (L(i) for i in range(39, 48))
    ctx.save(); cam(ctx, t, [(t39 - 0.3, 1.04, 960, 540), (t40, 1.0, 960, 540), (t42, 1.0, 960, 540), (t43, 1.0, 960, 560), (t44, 1.06, 960, 620), (t46, 1.0, 960, 560)], wob=0.4)
    if t < t39 + 1.4:
        headline(ctx, "One fair correction", 300, t, t39 - 0.1, 70, WHITE, hi={1}, a=1 - P(t, t40 - 0.3, t40))
    ca = P(t, t40 - 0.2, t40 + 0.3) * (1 - P(t, t42 - 0.3, t42))
    if ca > 0:
        price_card(ctx, 600, 560, "INDIA", "in", 2, ca, t)
        price_card(ctx, 1320, 560, "LONDON", "gb", 11, ca * P(t, wt(40, "London") - 0.3, wt(40, "London") + 0.2), t)
        example_tag(ctx, ca)
    ka = P(t, t42 - 0.2, t42 + 0.2) * (1 - P(t, t43 - 0.3, t43))
    if ka > 0:
        font(ctx, 26, "Bold"); text(ctx, "A SECOND WAY TO COMPARE", W / 2, 360, A_(MUTED, ka), align="center", spacing=4)
        kwords(ctx, "Purchasing power parity", W / 2, 500, t, wt(42, "purchasing") - 0.1, 86, AMBER2, weight="Black", alpha=ka)
        kwords(ctx, "adjusts for local prices", W / 2, 600, t, wt(42, "local") - 0.2, 48, WHITE, weight="ExtraBold", alpha=ka)
    sa = P(t, t43 - 0.3, t43 + 0.2)
    if sa > 0:
        font(ctx, 24, "Bold"); text(ctx, "GDP PER PERSON, 2025", 160, 300, A_(AMBER2, sa), spacing=4)
        for k, (code, name, v0, v1, w_) in enumerate((("in", "INDIA", 2702, 11748, "eleven"), ("gb", "BRITAIN", 57602, 64606, "sixty"))):
            x = 640 + k * 640
            g = P(t, wt(43, w_) - 0.3, wt(43, w_) + 0.9, eo5)
            h0 = max(6, 460 * v0 / 64606); h1 = 460 * v1 / 64606
            h = mix(h0, h1, g)
            leaf_plate(ctx, x, 820, 120, sa, food=0, heap=h, heap_col=AMBER if k == 0 else hexc("9FB2D4"))
            ctx.set_source_rgba(1, 1, 1, 0.5 * sa); ctx.set_line_width(3); ctx.set_dash([10, 8])
            ctx.move_to(x - 120, 820 - h0); ctx.line_to(x + 120, 820 - h0); ctx.stroke(); ctx.set_dash([])
            font(ctx, 18, "Bold"); text(ctx, "IN DOLLARS: " + fmt_usd(v0), x + 130, 826 - h0, A_(MUTED, sa))
            any_flag(ctx, code, x, 920, 24, sa)
            font(ctx, 22, "Bold"); text(ctx, name, x, 975, A_(WHITE, sa), align="center", spacing=2)
            font(ctx, 34, "Black"); text(ctx, fmt_usd(int(mix(v0, v1, g))), x, 790 - h, A_(AMBER2 if k == 0 else WHITE, sa), align="center")
            if g > 0.05: font(ctx, 18, "Bold"); text(ctx, "ADJUSTED FOR PRICES", x, 760 - h, A_(MUTED, sa * g), align="center", spacing=2)
        ga = P(t, wt(44, "twenty") - 0.3, wt(44, "twenty") + 0.2)
        if ga > 0:
            bubble(ctx, 240, 320, 640, 150, ga)
            font(ctx, 56, "Black"); text(ctx, "21 times", 410, 415, A_(MUTED, ga), align="center")
            strike(ctx, 295, 525, 397, P(t, wt(44, "five") - 0.4, wt(44, "five") - 0.1))
            fa = P(t, wt(44, "five") - 0.2, wt(44, "five") + 0.3)
            if fa > 0: slam(ctx, "5.5x", 720, 420, t, wt(44, "five") - 0.1, 72, AMBER2)
        ta = P(t, t46 - 0.2, t46 + 0.3)
        if ta > 0:
            bubble(ctx, 360, 140, 1200, 84, ta)
            kwords(ctx, "Prices explain part of the gap, not most of it", W / 2, 196, t, t46 - 0.1, 36, WHITE, weight="Black", hi={2})
    ctx.restore()
    src_ppp(ctx, P(t, t43, t43 + 0.4) * (1 - P(t, t46 - 0.4, t46)))
ev(L(39) - 0.1, "pop", 0.35); ev(L(40) - 0.1, "snip", 0.5); ev(wt(40, "London") - 0.2, "coins", 0.45)
ev(wt(42, "purchasing") - 0.2, "whoosh", 0.4); ev(wt(43, "eleven") - 0.3, "fill", 0.45); ev(wt(43, "sixty") - 0.3, "fill", 0.3)
ev(wt(44, "five") - 0.4, "scratch", 0.5); boom_at(wt(44, "five") - 0.1, 0.4, 0.5); ev(L(46) - 0.1, "ding", 0.35)

# =========================================================== I  why the plate is small (lines 47-53)
def coin_grid(ctx, x, y, cell, n_hi, p, a, col_hi=LEAF, col_lo=SLATE, gap=6):
    for k in range(100):
        i, j = k % 10, k // 10
        q = clamp((p * 130 - k) / 30)
        if q <= 0: continue
        c = col_hi if k < n_hi else col_lo
        cx = x + i * (cell + gap) + cell / 2; cy = y + j * (cell + gap) + cell / 2
        ctx.set_source_rgba(*c[:3], a); ctx.arc(cx, cy, cell / 2 * eback(q) * 0.85, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.arc(cx, cy, cell / 2 * eback(q) * 0.55, 0, 6.283); ctx.set_line_width(2); ctx.stroke()

def scene_why(ctx, t):
    t47, t48, t49, t50, t51, t52, t53, t54 = (L(i) for i in range(47, 55))
    ctx.save(); cam(ctx, t, [(t47 - 0.3, 1.04, 960, 540), (t48, 1.0, 960, 540), (t51, 1.0, 960, 540), (t52, 1.0, 960, 540), (t54, 1.03, 960, 540)], wob=0.4)
    if t < t49 - 0.2:
        headline(ctx, "So why is the plate small?", 440, t, t47 - 0.1, 66, WHITE, hi={4, 5}, a=1 - P(t, t49 - 0.6, t49 - 0.2))
        if t > t48 - 0.2: headline(ctx, "The kind of work people do", 560, t, t48 - 0.1, 44, AMBER2, a=1 - P(t, t49 - 0.6, t49 - 0.2))
    wa = P(t, t49 - 0.3, t49 + 0.2) * (1 - P(t, t52 - 0.4, t52))
    if wa > 0:
        font(ctx, 24, "Bold"); text(ctx, "OUT OF 100 WORKERS", 470, 285, A_(MUTED, wa), align="center", spacing=3)
        waffle(ctx, 240, 310, 40, 43, P(t, t49 - 0.2, t49 + 1.4), SLATE, LEAF, wa, order_from_end=False)
        odometer(ctx, "43 IN FARMING", 470, 830, 50, hexc("7FD38C"), P(t, wt(49, "forty") - 0.3, wt(49, "forty") + 0.8))
        oa = P(t, t50 - 0.3, t50 + 0.2)
        if oa > 0:
            font(ctx, 24, "Bold"); rtext(ctx, "OUT OF ₹100 OF OUTPUT", 1450, 285, A_(MUTED, oa * wa), align="center")
            coin_grid(ctx, 1220, 310, 40, 18, P(t, t50 - 0.2, t50 + 1.4), oa * wa)
            odometer(ctx, "18 FROM FARMING", 1450, 830, 50, hexc("7FD38C"), P(t, wt(50, "eighteen") - 0.3, wt(50, "eighteen") + 0.8))
        pa = P(t, t51 - 0.3, t51 + 0.2)
        if pa > 0:
            bubble(ctx, 360, 880, 1200, 80, pa * wa)
            kwords(ctx, "Many hands, little output each: small plates", W / 2, 933, t, t51 - 0.1, 34, WHITE, weight="Black", hi={6, 7}, alpha=wa)
    # move: from the field to factories, offices and services
    ma = P(t, t52 - 0.3, t52 + 0.2)
    if ma > 0:
        field4(ctx, 120, 560, 520, 300, t, ma)
        font(ctx, 24, "Bold"); text(ctx, "FARMS", 380, 900, A_(MUTED, ma), align="center", spacing=3)
        factory(ctx, 1420, 860, 120, ma * P(t, wt(52, "factories") - 0.3, wt(52, "factories") + 0.3), t, lit=0.6)
        for k, (lab, w_) in enumerate((("FACTORIES", "factories"), ("OFFICES", "offices"), ("SERVICES", "services"))):
            chip(ctx, lab, 1180 + k * 240, 320, P(t, wt(52, w_) - 0.2, wt(52, w_) + 0.3), col=AMBER, size=24, fill=0.22, tcol=WHITE)
        for k in range(8):
            u = clamp((t - (wt(52, "moved") if False else t52) - k * 0.25) / 2.4)
            if u <= 0: continue
            x = mix(520, 1120, eio(u)); figure(ctx, x, 860, 26, SHIRT[k % 6], ma * clamp(u * 5) * clamp((1 - u) * 6 + 0.4))
        for k, (code, w_) in enumerate((("kr", "South"), ("cn", "China"))):
            any_flag(ctx, code, 820 + k * 90, 360, 30, ma * P(t, wt(52, w_) - 0.2, wt(52, w_) + 0.3))
        pr = P(t, wt(53, "productivity") - 0.3, wt(53, "productivity") + 0.2)
        if pr > 0:
            ctx.set_source_rgba(0.03, 0.05, 0.1, 0.6 * pr); ctx.rectangle(-200, -200, W + 400, H + 400); ctx.fill()
            bubble(ctx, 460, 420, 1000, 220, pr)
            kwords(ctx, "PRODUCTIVITY", W / 2, 520, t, wt(53, "productivity") - 0.2, 90, AMBER2, weight="Black")
            font(ctx, 28, "Bold"); text(ctx, "how much one person's work produces", W / 2, 590, A_(WHITE, pr), align="center")
    ctx.restore()
    src_plfs(ctx, P(t, t49, t49 + 0.4) * (1 - P(t, t52 - 0.4, t52)))
ev(L(47) - 0.2, "riser", 0.35); ev(L(49) - 0.2, "beads", 0.45); ev(L(50) - 0.2, "coins", 0.45)
ev(wt(49, "forty") - 0.3, "pop", 0.4); ev(wt(50, "eighteen") - 0.3, "pop", 0.45); ev(L(52) - 0.2, "walk", 0.5)
for _w in ("factories", "offices", "services"): ev(wt(52, _w) - 0.2, "pop", 0.4)
boom_at(wt(53, "productivity") - 0.2, 0.4, 0.5)

# =========================================================== J  recap (lines 54-58)
RECAP = [("pot", "THE POT", "GDP, the total: about $4 trillion, 6th", 55),
         ("line", "THE LINE", "Population: the longest in the world", 56),
         ("plate", "THE PLATE", "GDP per person: about $2,700 a year", 57)]
def scene_recap(ctx, t):
    t54 = L(54)
    ctx.save(); cam(ctx, t, [(t54 - 0.3, 1.04, 960, 540), (L(57), 1.0, 960, 540), (L(59), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 250, A_(AMBER2, P(t, t54 - 0.2, t54 + 0.3)), align="center", spacing=6)
    for i, (kd, big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 400 + i * 560; y = 560
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 230, 480, 460, 1.0, r=24, accent=AMBER)
        if kd == "pot": handi(ctx, x, y + 10, 100, 1.0, t, ladle=False)
        elif kd == "line":
            for j in range(5): seated(ctx, x - 150 + j * 75, y - 10, 36, SHIRT[j], 1.0, t, 1.0, ph=j); leaf_plate(ctx, x - 148 + j * 75, y - 2, 24, 1.0)
        else: leaf_plate(ctx, x, y - 40, 120, 1.0, 1.0)
        font(ctx, 44, "Black"); text(ctx, big, x, y + 110, A_(AMBER2, 1), align="center")
        font(ctx, 22, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 400: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 150 + j * 30, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
    q = P(t, L(58) - 0.2, L(58) + 0.3)
    if q > 0:
        bubble(ctx, 310, 860, 1300, 80, q)
        kwords(ctx, "Bigger plates come from each worker producing more", W / 2, 913, t, L(58), 34, WHITE, weight="Black", hi={6, 7})
for _i in (55, 56, 57): ev(L(_i) - 0.2, "pop", 0.6)
ev(L(58) - 0.1, "ding", 0.35)

# =========================================================== K  take-away (lines 59-61)
def scene_take(ctx, t):
    t59, t60, t61 = L(59), L(60), L(61)
    ctx.save(); cam(ctx, t, [(t59 - 0.5, 1.0, 960, 540), (t60, 1.03, 960, 540), (LE(61) + 1, 1.07, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t59 - 0.3, t59 + 0.3)), align="center", spacing=6)
    ha = P(t, t59 - 0.1, t59 + 0.3) * (1 - P(t, t60 - 0.4, t60))
    if ha > 0:
        kwords(ctx, "One thing to take with you", W / 2, 520, t, t59, 84, WHITE, weight="Black", hi={1}, alpha=ha)
        for k in range(3):
            q = P(t, t59 + 0.3 + 0.12 * k, t59 + 0.8 + 0.12 * k, eback)
            leaf_plate(ctx, W / 2 + (k - 1) * 220, 720, 70, ha * clamp(q), 1.0)
    a = P(t, t60 - 0.2, t60 + 0.4) * (1 - P(t, t61 - 0.3, t61))
    if a > 0:
        font(ctx, 26, "Bold"); text(ctx, "WHEN YOU HEAR", W / 2, 320, A_(MUTED, a), align="center", spacing=4)
        kwords(ctx, "\"One of the largest economies\"", W / 2, 400, t, t60 + 0.4, 58, WHITE, weight="ExtraBold", alpha=a)
        qa = P(t, wt(60, "plate") - 0.6, wt(60, "plate") - 0.1)
        if qa > 0:
            font(ctx, 26, "Bold"); text(ctx, "ALSO ASK", W / 2, 520, A_(MUTED, qa * a), align="center", spacing=4)
            kwords(ctx, "How much is on each plate?", W / 2, 610, t, wt(60, "plate") - 0.6, 64, AMBER2, weight="Black", alpha=a)
            leaf_plate(ctx, W / 2, 790, 160, qa * a, 1.0)
    ba = P(t, t61 - 0.2, t61 + 0.3)
    if ba > 0:
        for k, (big, small, w_, kd) in enumerate((("THE TOTAL", "the size of the country", "total", "pot"), ("THE PLATE", "how people live", "plate", "plate"))):
            q = P(t, wt(61, w_) - 0.3, wt(61, w_) + 0.3, eback)
            if q <= 0: continue
            x = 600 + k * 720; y = 560
            ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 300, y - 230, 600, 460, 1.0, r=28, accent=AMBER)
            if kd == "pot": handi(ctx, x, y + 20, 110, 1.0, t, ladle=False)
            else: leaf_plate(ctx, x, y - 30, 130, 1.0, 1.0)
            font(ctx, 46, "Black"); text(ctx, big, x, y + 120, A_(AMBER2, 1), align="center")
            font(ctx, 28, "Bold"); text(ctx, small, x, y + 170, A_(WHITE, 1), align="center")
            ctx.restore()
    ctx.restore()
ev(L(59) - 0.3, "riser", 0.4); ev(L(59) + 0.3, "leaf", 0.35); ev(L(60) + 0.3, "pop", 0.4); ev(wt(60, "plate") - 0.6, "leaf", 0.45)
ev(wt(61, "total") - 0.3, "ping", 0.4); ev(wt(61, "plate") - 0.3, "ping", 0.45); ev(LE(61), "chime", 0.35)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(61) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: World Bank, MoSPI. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(61) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(61) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(5) - 0.3, scene_feast, "steam", 1.0), (L(13) - 0.3, scene_q, "cut", 0.18),
    (L(14) - 0.3, scene_pot, "iris", 0.6), (L(22) - 0.3, scene_line, "whip", 0.34),
    (L(27) - 0.3, scene_plate, "zoom", 0.45), (L(36) - 0.3, scene_rupee, "focus", 0.7),
    (L(39) - 0.3, scene_ppp, "steam", 1.0), (L(47) - 0.3, scene_why, "wipe", 0.55),
    (L(54) - 0.4, scene_recap, "whip", 0.34), (L(59) - 0.5, scene_take, "focus", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(5), "The wedding feast"), (L(13), "Three questions"), (L(14), "The pot"),
            (L(18), "Fourth or sixth?"), (L(22), "The line"), (L(27), "The plate"), (L(36), "In rupees"),
            (L(39), "Adjusting for prices"), (L(47), "Why the plate is small"), (L(54), "Recap"),
            (L(59), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(61) + 0.5, DUR + 1)]
QSPAN = [(L(14), L(22)), (L(22), L(27)), (L(27), L(54))]
QLAB = ("THE POT", "THE LINE", "THE PLATE")
TRACK_END = L(54)
TRACK_HIDE = [(L(34) - 0.3, L(36) - 0.3), (L(46) - 0.4, L(47)), (L(52) - 0.3, L(54))]
LEAKS = [L(5) - 0.3, L(22) - 0.3, L(39) - 0.3, L(54) - 0.4]
def steam_trans(ctx, old, new, p): steam_cover(ctx, old, new, p)
def bokeh_amt(t): return 0.6 * (1 - P(t, L(5) - 0.4, L(5))) + 0.5 * P(t, L(54), L(54) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [wt(1, "four"), wt(23, "one"), wt(24, "seven"), wt(36, "two"), wt(49, "forty"), wt(50, "eighteen")]
AUD = dict(drops=[L(2) - 0.4, wt(16, "sixth") - 0.4, wt(25, "twenty") - 0.4, wt(44, "five") - 0.5],
           progB=[(L(27), L(39))], progC=L(54), intro=L(5),
           beat=[(L(14) + 0.4, L(18) - 0.4), (L(22), L(25) - 0.4), (L(29), L(34) - 0.3), (L(47) + 0.3, L(54) - 0.4)],
           bass0=L(5) + 0.4, take=L(59),
           arp=[(L(5) + 0.4, L(13) - 0.6), (L(18), L(22) - 0.6), (L(36), L(39) - 0.6), (L(42), L(47) - 0.6), (LE(61) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(55) + 0.2], outro=LE(61) + 0.9)
