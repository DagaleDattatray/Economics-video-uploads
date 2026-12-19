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
from obj8 import bond, gold_bar
from obj9 import shirt, coin
from obj10 import bank
from obj4 import truck, stopwatch
from objects import world_map, proj
from obj17 import *
from obj17 import _rand

def src_bis(ctx, a): src_tag(ctx, "Source: Bank for International Settlements, Triennial Survey, April 2025", a)
def src_imf(ctx, a): src_tag(ctx, "Source: IMF, Currency Composition of Official Foreign Exchange Reserves, 2026 Q2", a)
def src_imf99(ctx, a): src_tag(ctx, "Source: IMF (1999 share, IMF blog 2021; 2026 share, COFER 2026 Q2)", a)
def src_rbi(ctx, a): src_tag(ctx, "Source: Reserve Bank of India, circular of 11 July 2022", a)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0, x=W / 2):
    kwords(ctx, s, x, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)
def bubble(ctx, x, y, w, h, a):
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82 * a); rrect(ctx, x, y, w, h, h / 2); ctx.fill()
def dim(ctx, a):
    if a > 0: ctx.set_source_rgba(0.03, 0.05, 0.1, 0.6 * a); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
def W_(i, pre, nth=0, f=0.5):
    """word time, or a point inside the line if the word was heard differently"""
    try: return wt(i, pre, nth)
    except KeyError: return L(i) + f * (LE(i) - L(i))

def q_heading(ctx, t, t0, t1, num, s):
    a = P(t, t0 - 0.2, t0 + 0.3) * (1 - P(t, t1 - 0.4, t1))
    if a <= 0: return
    font(ctx, 26, "Bold"); text(ctx, f"QUESTION {num}", W / 2, 160, A_(AMBER2, a), align="center", spacing=8)
    headline(ctx, s, 245, t, t0 - 0.1, 76, WHITE, a=a)

# =========================================================== A  hook (0-3)
CITIES = [(-74, 40.7), (-0.1, 51.5), (139.7, 35.7), (72.8, 19.1), (103.8, 1.35), (8.7, 50.1), (-46.6, -23.5), (151.2, -33.9), (55.3, 25.2), (114.2, 22.3)]
PAIRS = [(0, 1), (1, 5), (0, 2), (3, 8), (4, 9), (2, 9), (0, 6), (1, 3), (4, 7), (5, 8), (0, 9), (6, 1), (2, 4), (3, 0)]
MX, MY, MW = 160, 210, 1600

def coins_on_map(ctx, t, a, rate=1.0):
    for k, (i, j) in enumerate(PAIRS):
        x0, y0 = proj(*CITIES[i], MX, MY, MW); x1, y1 = proj(*CITIES[j], MX, MY, MW)
        mx, my = (x0 + x1) / 2, min(y0, y1) - abs(x1 - x0) * 0.18 - 30
        ctx.set_source_rgba(*AMBER[:3], 0.22 * a); ctx.set_line_width(2)
        ctx.move_to(x0, y0); ctx.curve_to(mx, my, mx, my, x1, y1); ctx.stroke()
        for m in range(2):
            u = ((t * 0.35 * rate + _rand(k, m) + m * 0.5) % 1.0)
            bx = (1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * mx + 3 * (1 - u) * u * u * mx + u ** 3 * x1
            by = (1 - u) ** 3 * y0 + 3 * (1 - u) ** 2 * u * my + 3 * (1 - u) * u * u * my + u ** 3 * y1
            sym, col = (("$", USD) if (k + m) % 10 < 9 else ("€", EUR))
            cur_coin(ctx, bx, by, 15, sym, col, a * math.sin(u * math.pi) ** 0.5)
    for (lon, lat) in CITIES:
        x, y = proj(lon, lat, MX, MY, MW)
        ctx.set_source_rgba(*AMBER2[:3], a); ctx.new_path(); ctx.arc(x, y, 6, 0, 6.283); ctx.fill()

GX, GY, GC = 250, 330, 52
def trade_grid(ctx, x0, y0, c, a, t, lit, t_lit, cnt=89, two=0.0):
    """100 trades; the first cnt have the dollar on one side once lit"""
    for k in range(100):
        i, j = k % 10, k // 10
        x, y = x0 + i * c, y0 + j * c
        p = P(t, t_lit + 0.012 * k, t_lit + 0.012 * k + 0.25)
        if k < cnt and lit > 0 and p > 0:
            c2 = [EUR, CNY, JPY, GBP, OTHER, INR, CAD, AUDC][(k * 7) % 8]
            trade_tile(ctx, x + 4, y + 4, c - 10, mixc(SLATE, USD, p), mixc(SLATE, c2, p * two), a, split=two)
        else:
            ctx.set_source_rgba(*SLATE[:3], a); rrect(ctx, x + 4, y + 4, c - 8, c - 8, 6); ctx.fill()

def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 520), (t1 - 0.3, 1.0, 960, 540), (t2, 1.0, 960, 540), (t3, 1.03, 960, 540), (t4, 1.0, 960, 540)], wob=0.4)
    ma = P(t, 0, 0.8) * (1 - 0.8 * P(t, t1 - 0.4, t1 + 0.2))
    world_map(ctx, {"840": 0.5 * P(t, wt(1, "eighty") - 0.3, wt(1, "eighty") + 0.4)}, ma * 0.55, MX, MY, MW)
    coins_on_map(ctx, t, ma, 1.0 + 1.5 * P(t, 0.5, 3))
    oa = P(t, wt(0, "nine") - 0.4, wt(0, "nine") + 0.2) * (1 - P(t, t1 - 0.4, t1))
    if oa > 0:
        bubble(ctx, 560, 410, 800, 300, oa)
        odometer(ctx, "$9.6", 960, 590, 150, AMBER2, P(t, wt(0, "nine") - 0.4, wt(0, "nine") + 1.0))
        font(ctx, 40, "Black"); text(ctx, "TRILLION", 960, 650, A_(WHITE, oa * P(t, W_(0, "trillion") - 0.3, W_(0, "trillion"))), align="center", spacing=6)
        font(ctx, 22, "Bold"); text(ctx, "OF CURRENCIES TRADED EVERY DAY", 960, 690, A_(MUTED, oa * P(t, W_(0, "trillion"), W_(0, "trillion") + 0.4)), align="center", spacing=3)
    ga = P(t, t1 - 0.3, t1 + 0.3) * (1 - 0.75 * P(t, t3 - 0.3, t3 + 0.2))
    if ga > 0:
        trade_grid(ctx, GX, GY, GC, ga, t, 1, wt(1, "eighty") - 0.4, two=0.0)
        font(ctx, 22, "Bold"); text(ctx, "100 CURRENCY TRADES", GX + 5 * GC, GY - 30, A_(MUTED, ga), align="center", spacing=3)
        ra = P(t, wt(1, "eighty") - 0.2, wt(1, "eighty") + 0.3) * (1 - P(t, t2 - 0.3, t2))
        if ra > 0:
            odometer(ctx, "89", 1330, 560, 190, USD, P(t, wt(1, "eighty") - 0.3, wt(1, "eighty") + 1.0))
            font(ctx, 24, "Bold"); text(ctx, "OUT OF 100 HAVE THE", 1330, 640, A_(WHITE, ra), align="center", spacing=3)
            text(ctx, "US DOLLAR ON ONE SIDE", 1330, 676, A_(USD, ra), align="center", spacing=3)
        sa = P(t, t2 - 0.2, t2 + 0.4)
        if sa > 0:
            op = P(t, W_(2, "keep") - 0.2, W_(2, "keep") + 0.6, eo3)
            travel_case(ctx, 1210, 860, 330, 420, sa, open_=op, bands=((0.567, USD, "$"), (0.206, EUR, "€"), (0.227, OTHER, None)),
                        fill=P(t, W_(2, "keep"), W_(2, "keep") + 1.2), label="CENTRAL BANK RESERVES")
            odometer(ctx, "57", 1560, 560, 150, USD, P(t, wt(2, "fifty") - 0.3, wt(2, "fifty") + 1.0))
            font(ctx, 22, "Bold"); text(ctx, "OUT OF EVERY $100", 1560, 620, A_(WHITE, sa * P(t, wt(2, "fifty"), wt(2, "fifty") + 0.4)), align="center", spacing=2)
            text(ctx, "HELD IN DOLLARS", 1560, 652, A_(USD, sa * P(t, wt(2, "fifty"), wt(2, "fifty") + 0.4)), align="center", spacing=2)
    ctx.restore()
    if t > t3 - 0.3:
        a = 1 - P(t, t4 - 0.4, t4)
        dim(ctx, P(t, t3 - 0.3, t3) * a)
        bubble(ctx, 240, 460, 1440, 150, P(t, t3 - 0.3, t3) * a)
        headline(ctx, "Why does the world lean on one country's money?", 555, t, t3 - 0.1, 56, WHITE, hi={7, 8}, a=a)
    src_bis(ctx, P(t, 0.8, 1.3) * (1 - P(t, t2 - 0.3, t2)))
    src_imf(ctx, P(t, t2, t2 + 0.4) * (1 - P(t, t3 - 0.4, t3)))
ev(0.1, "riser", 0.3); ev(0.4, "coins", 0.3); ev(wt(0, "nine") - 0.4, "tick", 0.4)
ev(L(1) - 0.2, "tiles", 0.4); ev(wt(1, "eighty") - 0.3, "chime", 0.35)
ev(L(2) - 0.1, "thud", 0.35); ev(W_(2, "keep") - 0.2, "lid", 0.4); ev(W_(2, "keep") + 0.2, "coins", 0.35)
boom_at(L(3) - 0.1, 0.3, 0.4)

# =========================================================== B  the adapter (4-8)
SOCK = [("IN", "in", "INDIA", 480, "₹"), ("UK", "gb", "BRITAIN", 960, "£"), ("JP", "jp", "JAPAN", 1440, "¥")]
SY, SS = 420, 190
def scene_adapter(ctx, t):
    t4, t5, t6, t7, t8, t9 = (L(i) for i in range(4, 10))
    ctx.save(); cam(ctx, t, [(t4 - 0.3, 1.06, 960, 560), (t5, 1.0, 960, 540), (t6, 1.0, 960, 560), (t7, 1.02, 960, 520), (t8, 1.05, 960, 560), (t9, 1.0, 960, 540)], wob=0.4)
    # the hero adapter at the start
    ha = P(t, t4 - 0.1, t4 + 0.5, eback) * (1 - P(t, t5 - 0.3, t5))
    if ha > 0:
        adapter(ctx, 960, 600 - (1 - clamp(ha)) * 200, 380 * clamp(ha, 0, 1.1), 1.0, t, kind=["IN", "UK", "US", "EU"][int(t * 1.5) % 4], label=None)
        headline(ctx, "A travel plug adapter", 250, t, t4 + 0.2, 70, WHITE, hi={2})
    # sockets
    sa = P(t, t5 - 0.2, t5 + 0.3)
    if sa > 0:
        for k, (kind, fl, name, x, sym) in enumerate(SOCK):
            q = P(t, W_(5, name.lower()[:5]) - 0.3, W_(5, name.lower()[:5]) + 0.3, eback)
            if q <= 0: continue
            lit = 0.0
            if t > t7: lit = P(t, t7 + 0.5 + 0.9 * k, t7 + 0.8 + 0.9 * k) * (1 - P(t, t7 + 1.3 + 0.9 * k, t7 + 1.6 + 0.9 * k)) + P(t, t8 + 0.3, t8 + 0.8)
            ctx.save(); ctx.translate(x, SY); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -SY)
            socket(ctx, x, SY, SS, kind, sa, glow_=lit)
            cflag(ctx, fl, x - SS / 2 + 10, SY - SS / 2 + 10, 28, sa)
            font(ctx, 26, "Black"); text(ctx, name, x, SY + SS / 2 + 50, A_(WHITE, sa), align="center", spacing=3)
            ctx.restore()
            ca = P(t, t8 + 0.4, t8 + 0.9)
            if ca > 0: cur_coin(ctx, x + SS / 2 - 6, SY - SS / 2 + 6, 30, sym, [INR, GBP, JPY][k], ca * sa, tcol=INK if k == 2 else WHITE)
    # a bag of many adapters, crossed out
    pa = P(t, t6 - 0.2, t6 + 0.4) * (1 - P(t, t7 - 0.3, t7 + 0.1))
    if pa > 0:
        kinds = ["IN", "UK", "JP", "EU", "BR", "US", "UK", "IN", "EU"]
        for k, kd in enumerate(kinds):
            q = P(t, t6 + 0.06 * k, t6 + 0.3 + 0.06 * k, eback)
            x = 720 + (k % 5) * 120 + (k // 5) * 60; y = 790 + (k // 5) * 70 + _rand(k) * 20
            plug(ctx, x, y - (1 - clamp(q)) * 120, 70, kd, pa * clamp(q), rot=(_rand(k, 2) - 0.5) * 0.8, cable=False)
        cross_mark(ctx, 980, 820, 110, P(t, W_(6, "not") - 0.2, W_(6, "not") + 0.3))
        font(ctx, 22, "Bold"); text(ctx, "ONE FOR EVERY PAIR OF COUNTRIES?", 980, 980, A_(MUTED, pa), align="center", spacing=3)
    # one universal adapter visits each socket
    ua = P(t, t7 - 0.2, t7 + 0.3)
    if ua > 0:
        u = clamp((t - t7 - 0.2) / 2.9)
        seg = min(2, int(u * 3)); f = u * 3 - seg
        kind = SOCK[seg][0]
        xs = [s[3] for s in SOCK]
        if t < t8:
            hop = math.sin(clamp(f / 0.35) * math.pi) * 120 if f < 0.35 else 0
            x = mix(xs[max(0, seg - 1)] if seg > 0 else 960, xs[seg], eio(clamp(f / 0.35)))
            y = SY + SS * 0.05 + (1 - clamp(f / 0.35)) * 0 - hop if f >= 0.0 else 800
            if u <= 0: x, y = 960, 800
            elif seg == 0 and f < 0.35: y = mix(800, SY + 10, eio(clamp(f / 0.35))) - hop * 0.3
            ext = 1.0 if f > 0.2 else clamp(f / 0.2)
            adapter(ctx, x, y, 170, ua, t, kind=kind, ext=ext, label="$")
            if f > 0.35 and f < 0.6: spark(ctx, x, y - 90, 90, (f - 0.35) / 0.25)
        else:
            q = P(t, t8 - 0.1, t8 + 0.7, eio)
            x = mix(xs[2], 820, q); y = mix(SY + 10, 790, q); s = mix(170, 240, q)
            adapter(ctx, x, y, s, ua, t, kind="US", ext=1.0, label="$", glow_=P(t, t8 + 0.4, t8 + 1.0))
            la = P(t, W_(8, "dollar") - 0.2, W_(8, "dollar") + 0.3)
            if la > 0:
                font(ctx, 52, "Black"); text(ctx, "US DOLLAR", 1000, 790, A_(USD, la), spacing=6)
                font(ctx, 24, "Bold"); text(ctx, "THE WORLD'S UNIVERSAL ADAPTER", 1000, 840, A_(WHITE, la * P(t, W_(8, "universal") - 0.2, W_(8, "universal") + 0.3)), spacing=3)
    ctx.restore()
    example_tag(ctx, P(t, t5, t5 + 0.4) * (1 - P(t, t9 - 0.4, t9)))
ev(L(4) - 0.1, "whoosh", 0.35); ev(L(4) + 0.3, "plugin", 0.4)
for _k, _n in enumerate(("india", "brita", "japan")): ev(W_(5, _n) - 0.3, "pop", 0.4)
ev(L(6) - 0.1, "clank", 0.3); ev(W_(6, "not") - 0.2, "error", 0.3)
for _k in range(3): ev(L(7) + 0.5 + 0.97 * _k, "plugin", 0.45)
ev(L(8) - 0.1, "whoosh", 0.3); ev(L(8) + 0.4, "chime", 0.4)

# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9, t10 = L(9), L(10)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (L(11), 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 240, t, t9 - 0.1, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW MUCH?", "how"), ("WHY THE DOLLAR?", "why"), ("IS IT CHANGING?", "changing"))):
        q = P(t, W_(10, w_) - 0.3, W_(10, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0: trade_grid(ctx, x - 130, y - 190, 26, 1.0, t, 1, -99)
        elif k == 1: adapter(ctx, x, y - 60, 220, 1.0, t, kind="US", label="$")
        else: snail(ctx, x - 30 + 20 * math.sin(t * 0.5), y + 20, 110, 1.0, t)
        font(ctx, 28, "Black"); text(ctx, lab, x, y + 185, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("how", "why", "changing"): ev(W_(10, _w) - 0.3, "pop", 0.5)

# =========================================================== D  how much (11-21)
def scene_much(ctx, t):
    t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21, t22 = (L(i) for i in range(11, 23))
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.0, 960, 560), (t12, 1.0, 960, 540), (t13, 1.03, 960, 560), (t14, 1.0, 960, 560), (t15, 1.02, 1200, 560),
                             (t16, 1.0, 960, 560), (t17, 1.0, 960, 540), (t19, 1.0, 960, 540), (t20, 1.03, 900, 560), (t22, 1.0, 960, 540)], wob=0.4)
    # the survey
    da = P(t, t12 - 0.2, t12 + 0.5) * (1 - P(t, t14 - 0.4, t14))
    if da > 0:
        doc_card(ctx, 220, 250, da, ["Bank for International", "Settlements"], "Triennial Survey, April 2025", 6)
        c1 = P(t, W_(12, "owned") - 0.3, W_(12, "owned") + 0.3)
        if c1 > 0: chip(ctx, "A BANK OWNED BY CENTRAL BANKS", 460, 905, c1 * da, size=24, fill=0.2)
        c0 = P(t, W_(12, "three") - 0.3, W_(12, "three") + 0.3)
        if c0 > 0: chip(ctx, "COUNTS EVERY 3 YEARS", 460, 960, c0 * da, size=24, fill=0.2)
        ba = P(t, t13 - 0.2, t13 + 0.3)
        if ba > 0:
            base, sc = 820, 52
            for k, (yr, v, wd) in enumerate((("2022", 7.5, (13, "seven")), ("APRIL 2025", 9.6, (13, "nine")))):
                tq = W_(*wd)
                q = P(t, tq - 0.4, tq + 0.6, eo5)
                if q <= 0: continue
                x = 1150 + k * 300; h = v * sc * q
                col = AMBER if k == 1 else hexc("9FB2D4")
                ctx.set_source_rgba(*col[:3], ba * da); rrect(ctx, x, base - h, 180, h, 14); ctx.fill()
                font(ctx, 46, "Black"); text(ctx, f"${v * q:.1f}", x + 90, base - h - 24, A_(AMBER2 if k == 1 else WHITE, ba * da), align="center")
                font(ctx, 22, "Bold"); text(ctx, yr, x + 90, base + 40, A_(MUTED, ba * da), align="center", spacing=2)
            font(ctx, 20, "Bold"); text(ctx, "TRILLION DOLLARS TRADED PER DAY", 1390, base + 85, A_(MUTED, ba * da), align="center", spacing=2)
    # 100 trades, then the shares
    ga = P(t, t14 - 0.3, t14 + 0.3) * (1 - P(t, t17 - 0.4, t17))
    if ga > 0:
        two = P(t, t16 - 0.2, t16 + 0.6)
        trade_grid(ctx, 200, 300, 56, ga, t, 1, wt(14, "eighty") - 0.6, two=two)
        font(ctx, 22, "Bold"); text(ctx, "100 TRADES", 200 + 280, 270, A_(MUTED, ga), align="center", spacing=3)
        x0, sc = 900, 6.6
        rows = [("US DOLLAR", 89.2, USD, (14, "eighty"), "$"), ("EURO", 28.9, EUR, (15, "twenty"), "€"), ("CHINESE YUAN", 8.5, CNY, (15, "eight"), "¥")]
        for k, (lab, v, col, wd, sym) in enumerate(rows):
            tq = W_(*wd)
            q = P(t, tq - 0.4, tq + 0.7, eo5)
            if q <= 0: continue
            y = 380 + k * 120
            cur_coin(ctx, x0 - 50, y + 24, 30, sym, col, ga)
            ctx.set_source_rgba(*col[:3], ga); rrect(ctx, x0, y, v * sc * q, 48, 12); ctx.fill()
            font(ctx, 36, "Black"); text(ctx, f"{v * q:.1f}", x0 + v * sc * q + 18, y + 38, A_(WHITE, ga))
            font(ctx, 20, "Bold"); text(ctx, lab, x0, y - 12, A_(MUTED, ga), spacing=2)
        oa = P(t, t16 - 0.2, t16 + 0.4)
        if oa > 0:
            y = 740
            segs = [(89.2, USD), (28.9, EUR), (8.5, CNY), (73.4, OTHER)]
            xx = x0; sc2 = 4.2
            for v, col in segs:
                w = v * sc2 * P(t, t16, t16 + 1.0, eo5)
                ctx.set_source_rgba(*col[:3], oa); ctx.rectangle(xx, y, w, 44); ctx.fill(); xx += w
            font(ctx, 20, "Bold"); text(ctx, "ALL CURRENCIES TOGETHER", x0, y - 12, A_(MUTED, oa), spacing=2)
            font(ctx, 40, "Black"); text(ctx, "= 200", xx + 20, y + 38, A_(AMBER2, oa * P(t, W_(16, "two") - 0.3, W_(16, "two"))))
            chip(ctx, "EVERY TRADE HAS TWO CURRENCIES", x0 + 420, 860, P(t, W_(16, "every") - 0.3, W_(16, "every") + 0.2) * oa, size=26, fill=0.25)
    # central bank reserves
    ra = P(t, t17 - 0.3, t17 + 0.3)
    if ra > 0:
        e1 = 1 - P(t, t19 - 0.4, t19)
        if e1 > 0:
            for k, fl in enumerate(("in", "jp", "br", "gb", "cn", "kr")):
                q = P(t, t17 + 0.1 * k, t17 + 0.4 + 0.1 * k, eback)
                x = 300 + k * 264
                bank(ctx, x, 470, 70, ra * e1 * clamp(q), label="")
                cflag(ctx, fl, x, 520, 22, ra * e1 * clamp(q))
            font(ctx, 24, "Bold"); text(ctx, "CENTRAL BANKS", 960, 590, A_(MUTED, ra * e1), align="center", spacing=4)
            ia = P(t, t18 - 0.2, t18 + 0.4)
            if ia > 0:
                glow(ctx, 300, 400, 160, AMBER, 0.3 * ia * e1)
                arrow(ctx, 300, 640, 840, 800, ia * e1, AMBER, 5, 18, curve=0.2)
                travel_case(ctx, 960, 960, 220, 260, ia * e1, label=None)
                font(ctx, 24, "Black"); text(ctx, "A STORE OF FOREIGN CURRENCY", 1380, 820, A_(WHITE, ia * e1), align="center", spacing=2)
                font(ctx, 22, "Bold"); text(ctx, "FOR HARD TIMES", 1380, 860, A_(AMBER2, ia * e1 * P(t, W_(18, "hard") - 0.3, W_(18, "hard"))), align="center", spacing=3)
        ia = P(t, t19 - 0.2, t19 + 0.5) * (1 - P(t, t20 - 0.4, t20))
        if ia > 0: doc_card(ctx, 700, 280, ia, ["International", "Monetary Fund"], "Reserves by currency, 2026 Q2", 6)
        sa = P(t, t20 - 0.2, t20 + 0.4)
        if sa > 0:
            op = P(t, t20, t20 + 0.6, eo3)
            fl = P(t, wt(20, "fifty") - 0.4, W_(21, "two") + 0.8)
            travel_case(ctx, 640, 920, 520, 600, sa, open_=op, bands=((0.567, USD, "$"), (0.206, EUR, "€"), (0.021, CNY, None), (0.206, OTHER, None)), fill=fl)
            rows = [("US DOLLAR", "56.7", USD, (20, "fifty")), ("EURO", "20.6", EUR, (21, "twenty")), ("CHINESE YUAN", "ABOUT 2", CNY, (21, "two"))]
            for k, (lab, v, col, wd) in enumerate(rows):
                tq = W_(*wd)
                q = P(t, tq - 0.4, tq + 0.3)
                if q <= 0: continue
                y = 420 + k * 180
                font(ctx, 22, "Bold"); text(ctx, lab, 1080, y - 50, A_(col if k else USD, sa * q), spacing=3)
                if v[0].isdigit(): odometer(ctx, v, 1080, y + 30, 92, col, P(t, tq - 0.4, tq + 0.8), align="left")
                else: font(ctx, 80, "Black"); text(ctx, v, 1080, y + 30, A_(col, sa * q))
            font(ctx, 22, "Bold"); text(ctx, "OUT OF EVERY $100 OF CENTRAL BANK RESERVES", 1080, 880, A_(MUTED, sa), spacing=2)
    ctx.restore()
    q_heading(ctx, t, t11, t12 - 0.05, 1, "How much")
    src_bis(ctx, P(t, t12, t12 + 0.4) * (1 - P(t, t17 - 0.4, t17)))
    src_imf(ctx, P(t, t19, t19 + 0.4) * (1 - P(t, t22 - 0.4, t22)))
ev(L(11) - 0.2, "whoosh", 0.3); ev(L(12) - 0.1, "paper", 0.4); ev(W_(13, "nine") - 0.3, "tick", 0.4); ev(W_(13, "seven") - 0.4, "fill", 0.3)
ev(L(14) - 0.3, "tiles", 0.4); ev(wt(14, "eighty") - 0.3, "chime", 0.35); ev(W_(15, "twenty") - 0.3, "fill", 0.3); ev(W_(15, "eight") - 0.3, "fill", 0.3)
ev(L(16) - 0.2, "split", 0.4); boom_at(W_(16, "two") - 0.1, 0.25, 0.4)
ev(L(17) - 0.2, "whoosh", 0.3); ev(L(18) - 0.1, "lid", 0.3); ev(L(19) - 0.1, "paper", 0.4); ev(L(20) - 0.1, "lid", 0.4)
ev(wt(20, "fifty") - 0.3, "tick", 0.4); ev(W_(21, "twenty") - 0.3, "coins", 0.3); ev(W_(21, "two") - 0.3, "coinflip", 0.35)

# =========================================================== E  why it matters (22-28)
IN_X, BR_X, MID_X, RY = 330, 1590, 960, 560
def scene_matter(ctx, t):
    t22, t23, t24, t25, t26, t27, t28, t29 = (L(i) for i in range(22, 30))
    ctx.save(); cam(ctx, t, [(t22 - 0.3, 1.04, 960, 540), (t23, 1.0, 960, 540), (t24, 1.0, 960, 560), (t25, 0.98, 960, 560), (t26, 1.04, 960, 520),
                             (t27, 1.0, 960, 540), (t28, 1.0, 960, 540), (t29, 1.02, 960, 540)], wob=0.4)
    if t < t23 + 0.3:
        headline(ctx, "Why does the adapter matter?", 520, t, t22 - 0.1, 76, WHITE, hi={4}, a=1 - P(t, t23 - 0.2, t23 + 0.3))
    a = P(t, t23 - 0.2, t23 + 0.4) * (1 - P(t, t27 - 0.4, t27))
    if a > 0:
        cflag(ctx, "in", IN_X, 300, 44, a); cflag(ctx, "br", BR_X, 300, 44, a)
        font(ctx, 24, "Black"); text(ctx, "INDIAN COMPANY", IN_X, 380, A_(WHITE, a), align="center", spacing=2)
        text(ctx, "BUYER IN BRAZIL", BR_X, 380, A_(WHITE, a * P(t, W_(23, "brazil") - 0.3, W_(23, "brazil"))), align="center", spacing=2)
        for k in range(3): shirt(ctx, IN_X - 100 + k * 100, 480, 90, [hexc("5B8DEF"), hexc("E07B53"), hexc("6FB36B")][k], a)
        u = P(t, W_(23, "shirts"), W_(23, "shirts") + 1.4, eio) * (1 - P(t, t24 - 0.2, t24 + 0.2))
        if u > 0:
            x = mix(IN_X + 140, BR_X - 140, u)
            shirt(ctx, x, 470 - math.sin(u * math.pi) * 90, 80, hexc("5B8DEF"), a)
        # direct swap: plugs that do not fit
        da = P(t, t24 - 0.2, t24 + 0.4) * (1 - P(t, t25 - 0.2, t25 + 0.3))
        if da > 0:
            j = P(t, t24 + 0.4, t24 + 1.4, eio)
            plug(ctx, mix(IN_X + 80, MID_X - 160, j), RY + 140, 240, "IN", a * da, rot=math.pi / 2, label="₹", cable=False)
            socket(ctx, BR_X - 160, RY + 140, 230, "BR", a * da, label="R$")
            if j >= 1:
                cross_mark(ctx, MID_X + 120, RY + 140, 80, P(t, t24 + 1.4, t24 + 1.8))
            chip(ctx, "FEW PEOPLE SWAP RUPEES FOR REAIS DIRECTLY", 960, 900, P(t, t24 + 1.0, t24 + 1.5) * da * a, size=26, fill=0.22)
        # through the dollar
        va = P(t, t25 - 0.2, t25 + 0.4)
        if va > 0:
            adapter(ctx, MID_X, RY + 140, 200, a * va, t, kind="US", label="$", glow_=P(t, t26 - 0.2, t26 + 0.4))
            r1 = P(t, W_(25, "dollars") - 0.4, W_(25, "dollars") + 0.4)
            r2 = P(t, W_(25, "rupees") - 0.4, W_(25, "rupees") + 0.4)
            arrow(ctx, BR_X - 170, RY + 140, MID_X + 150, RY + 140, r1 * a, BRL, 6, 20)
            arrow(ctx, MID_X - 150, RY + 140, IN_X + 170, RY + 140, r2 * a, INR, 6, 20)
            cur_coin(ctx, BR_X - 90, RY + 140, 44, "R$", BRL, a * va)
            cur_coin(ctx, IN_X + 90, RY + 140, 44, "₹", INR, a * va)
            if r1 > 0.5: cur_coin(ctx, mix(BR_X - 170, MID_X + 150, (t * 0.6) % 1), RY + 90, 18, "R$", BRL, a * r1)
            if r2 > 0.5: cur_coin(ctx, mix(MID_X - 150, IN_X + 170, (t * 0.6) % 1), RY + 90, 18, "$", USD, a * r2)
            fa = P(t, t26 - 0.2, t26 + 0.3)
            if fa > 0: chip(ctx, "THE PLUG THAT FITS BOTH SIDES", 960, 900, fa * a, col=USD, size=28, tcol=WHITE)
    ba = P(t, t27 - 0.2, t27 + 0.4) * (1 - P(t, t28 - 0.3, t28))
    if ba > 0:
        adapter(ctx, 960, 520, 200, ba, t, kind="US", label="$")
        for k, fl in enumerate(("in", "br", "jp", "gb", "de", "za", "kr", "id")):
            an = k / 8 * 6.283 - 1.2
            x, y = 960 + math.cos(an) * 560, 520 + math.sin(an) * 290
            q = P(t, t27 + 0.1 * k, t27 + 0.4 + 0.1 * k, eback)
            bank(ctx, x, y + 40, 55, ba * clamp(q), label="")
            cur_coin(ctx, x + 60, y - 40, 22, "$", USD, ba * clamp(q))
            cflag(ctx, fl, x - 60, y - 40, 18, ba * clamp(q))
            ctx.set_source_rgba(*USD[:3], 0.3 * ba * clamp(q)); ctx.set_line_width(2); ctx.move_to(960, 520); ctx.line_to(x, y); ctx.stroke()
        font(ctx, 26, "Black"); text(ctx, "BANKS EVERYWHERE HOLD DOLLARS", 960, 950, A_(WHITE, ba * P(t, W_(27, "banks") - 0.3, W_(27, "banks"))), align="center", spacing=3)
    qa = P(t, t28 - 0.2, t28 + 0.4)
    if qa > 0:
        stopwatch(ctx, 620, 560, 140, P(t, t28, t28 + 1.2) * 0.25, qa, col=USD)
        font(ctx, 30, "Black"); text(ctx, "QUICKER", 620, 780, A_(WHITE, qa), align="center", spacing=4)
        cq = P(t, W_(28, "cost") - 0.3, W_(28, "cost") + 0.3)
        if cq > 0:
            font(ctx, 24, "Bold"); text(ctx, "COST OF CHANGING MONEY", 1340, 470, A_(WHITE, qa * cq), align="center", spacing=2)
            fr = mix(0.85, 0.35, P(t, W_(28, "lower") - 0.3, W_(28, "lower") + 0.8, eio))
            meter(ctx, 1110, 520, 460, fr, qa * cq, col=mixc(CORAL, USD, 1 - fr))
            font(ctx, 30, "Black"); text(ctx, "USUALLY LOWER", 1340, 620, A_(USD, qa * P(t, W_(28, "lower") - 0.1, W_(28, "lower") + 0.4)), align="center", spacing=4)
    ctx.restore()
    src_tag(ctx, "Example of how a deal can be paid; not real company data", P(t, t23, t23 + 0.4) * (1 - P(t, t27 - 0.4, t27)))
ev(L(22) - 0.2, "whoosh", 0.3); ev(L(23) - 0.1, "pop", 0.35); ev(W_(23, "shirts") - 0.1, "swish", 0.35)
ev(L(24) + 0.4, "slide", 0.35); ev(L(24) + 1.35, "error", 0.35)
ev(L(25) - 0.1, "plugin", 0.5); ev(W_(25, "dollars") - 0.3, "coins", 0.35); ev(W_(25, "rupees") - 0.3, "coins", 0.35)
ev(L(26) - 0.1, "zap", 0.25); ev(L(26) + 0.1, "ding", 0.35); ev(L(27) - 0.1, "build", 0.35); ev(L(28) - 0.1, "clocktick", 0.35); ev(W_(28, "lower") - 0.2, "gauge", 0.35)

# =========================================================== F  why the dollar (29-37)
REASONS = [("SIZE", 31), ("TRUST IN THE RULES", 33), ("HABIT", 34)]
def reason_row(ctx, t, a):
    x0 = 960 - 3 * 300 / 2
    for k, (lab, li) in enumerate(REASONS):
        q = P(t, L(30) + 0.3 + 0.3 * k, L(30) + 0.6 + 0.3 * k, eback)
        if q <= 0: continue
        on = P(t, L(li) - 0.2, L(li) + 0.2) * (1 - (P(t, L(REASONS[k + 1][1]) - 0.3, L(REASONS[k + 1][1])) if k < 2 else 0))
        done = P(t, L(REASONS[k + 1][1]) - 0.3, L(REASONS[k + 1][1])) if k < 2 else P(t, L(38) - 0.5, L(38))
        x = x0 + k * 300 + 150; y = 160
        col = mixc(SLATE, AMBER, on)
        ctx.set_source_rgba(*col[:3], a * clamp(q) * (0.5 + 0.5 * max(on, done))); rrect(ctx, x - 135, y - 30, 270, 60, 30); ctx.fill()
        font(ctx, 20, "Black"); text(ctx, f"{k + 1}  {lab}", x, y + 8, A_(INK if on > 0.5 else WHITE, a * clamp(q)), align="center", spacing=2)

def scene_why(ctx, t):
    t29, t30, t31, t32, t33, t34, t35, t36, t37, t38 = (L(i) for i in range(29, 39))
    ctx.save(); cam(ctx, t, [(t29 - 0.3, 1.0, 960, 540), (t31, 1.0, 960, 560), (t32, 1.02, 900, 600), (t33, 1.0, 960, 560), (t34, 1.0, 960, 560),
                             (t35, 0.97, 960, 560), (t36, 1.0, 960, 560), (t37, 1.03, 960, 560), (t38, 1.0, 960, 540)], wob=0.4)
    # size: a tall pile of US bonds
    sa = P(t, t31 - 0.2, t31 + 0.4) * (1 - P(t, t33 - 0.3, t33))
    if sa > 0:
        piles = [("us", 14), ("jp", 6), ("gb", 4), ("de", 3), ("in", 3), ("cn", 5)]
        for k, (fl, n) in enumerate(piles):
            x = 360 + k * 240; base = 900
            g = P(t, W_(31, "bonds") - 0.6 + 0.05 * k, W_(31, "bonds") + 0.6 + 0.05 * k, eo5) if k else P(t, W_(31, "largest") - 0.4, W_(31, "largest") + 1.0, eo5)
            m = int(n * g + 0.999)
            for j in range(m):
                bond(ctx, x, base - 22 - j * 36, 170, 32, sa, label="US BOND" if k == 0 else "BOND", col=hexc("EAF0FA") if k else hexc("DFF0E2"))
            cflag(ctx, fl, x, base + 40, 24, sa * clamp(g * 3))
        font(ctx, 24, "Black"); text(ctx, "LARGEST ECONOMY", 1300, 340, A_(WHITE, sa * P(t, W_(31, "economy") - 0.3, W_(31, "economy"))), spacing=3)
        text(ctx, "LARGEST MARKET FOR", 1300, 390, A_(WHITE, sa * P(t, W_(31, "bonds") - 0.5, W_(31, "bonds"))), spacing=3)
        text(ctx, "GOVERNMENT BONDS", 1300, 430, A_(AMBER2, sa * P(t, W_(31, "bonds") - 0.5, W_(31, "bonds"))), spacing=3)
        font(ctx, 18, "Bold"); text(ctx, "ILLUSTRATION, NOT TO SCALE", 1300, 470, A_(MUTED, sa * P(t, W_(31, "bonds"), W_(31, "bonds") + 0.4)), spacing=2)
        pa = P(t, t32 - 0.2, t32 + 0.3)
        if pa > 0:
            u = clamp((t - t32) / 3.2)
            x = mix(1900, 520, eo3(clamp(u / 0.45))) if u < 0.55 else mix(520, -300, eio(clamp((u - 0.62) / 0.38)))
            truck(ctx, x, 980, 70, pa, col=USD)
            font(ctx, 24, "Black"); text(ctx, "PARK A LOT OF MONEY", 1300, 560, A_(WHITE, pa), spacing=3)
            text(ctx, "TAKE IT OUT QUICKLY", 1300, 600, A_(AMBER2, pa * P(t, W_(32, "out") - 0.3, W_(32, "out"))), spacing=3)
    # trust in the rules
    ta = P(t, t33 - 0.2, t33 + 0.4) * (1 - P(t, t34 - 0.3, t34))
    if ta > 0:
        open_gate(ctx, 600, 820, 300, P(t, W_(33, "money") - 0.3, W_(33, "money") + 0.8, eio), ta)
        for k in range(5):
            u = ((t - t33) * 0.5 + k * 0.2) % 1.0
            cur_coin(ctx, mix(220, 980, u), 700 + 30 * math.sin(k), 18, "$", USD, ta * P(t, W_(33, "freely") - 0.5, W_(33, "freely")) * math.sin(u * math.pi))
        font(ctx, 24, "Black"); text(ctx, "MONEY MOVES IN AND OUT", 600, 900, A_(WHITE, ta * P(t, W_(33, "freely") - 0.5, W_(33, "freely"))), align="center", spacing=3)
        gq = P(t, W_(33, "courts") - 0.6, W_(33, "courts") - 0.2)
        gavel(ctx, 1400, 560, 220, ta, rot=-0.8 + 0.8 * eback(gq))
        ctx.set_source_rgba(*hexc("6B4426")[:3], ta); rrect(ctx, 1280, 760, 220, 34, 10); ctx.fill()
        doc_icon_a = P(t, W_(33, "contracts") - 0.3, W_(33, "contracts"))
        bond(ctx, 1460, 700, 220, 110, ta * doc_icon_a, rot=0.06, label="CONTRACT", col=hexc("F4EBD8"))
        font(ctx, 24, "Black"); text(ctx, "CONTRACTS ENFORCED BY COURTS", 1400, 900, A_(WHITE, ta * gq), align="center", spacing=3)
    # habit: a network that grows
    na = P(t, t34 - 0.2, t34 + 0.4) * (1 - P(t, t36 - 0.3, t36))
    if na > 0:
        n = 3 + int(11 * P(t, t35 - 0.4, LE(35)))
        pts = []
        for k in range(14):
            an = k * 2.39996; r = 60 + 36 * math.sqrt(k) * 3.2
            pts.append((960 + math.cos(an) * r * 1.5, 560 + math.sin(an) * r * 0.8))
        links = 0
        ctx.set_line_width(2)
        for i in range(n):
            for j in range(i):
                links += 1
                ctx.set_source_rgba(*USD[:3], 0.25 * na); ctx.move_to(*pts[i]); ctx.line_to(*pts[j]); ctx.stroke()
        for i in range(n):
            q = P(t, t34 + 0.15 * i if i < 3 else t35 - 0.4 + (i - 3) * (LE(35) - t35 + 0.4) / 11, (t34 + 0.15 * i if i < 3 else t35 - 0.4 + (i - 3) * (LE(35) - t35 + 0.4) / 11) + 0.3, eback)
            figure(ctx, pts[i][0], pts[i][1] + 40, 36, WHITE, na * clamp(q))
            adapter(ctx, pts[i][0] + 34, pts[i][1] - 10, 44, na * clamp(q), t, kind="US", label=None)
        font(ctx, 24, "Black"); text(ctx, f"{n} USERS", 1640, 860, A_(WHITE, na), align="center", spacing=3)
        text(ctx, f"{links} LINKS", 1640, 900, A_(USD, na), align="center", spacing=3)
        chip(ctx, "EACH NEW USER MAKES IT MORE USEFUL", 960, 945, P(t, t35 - 0.2, t35 + 0.3) * na, size=26, fill=0.22)
    # like a language
    la = P(t, t36 - 0.2, t36 + 0.4) * (1 - P(t, t37 - 0.3, t37))
    if la > 0:
        for k in range(6):
            x = 300 + k * 264; q = P(t, t36 + 0.15 * k, t36 + 0.45 + 0.15 * k, eback)
            figure(ctx, x, 800, 90, WHITE, la * clamp(q), female=k % 2 == 1)
            cflag(ctx, ["in", "jp", "br", "de", "cn", "ng"][k], x, 845, 22, la * clamp(q))
            speech(ctx, x + 40, 540 - (k % 2) * 60, 34, "Hello", la * clamp(q), tail=1)
        font(ctx, 26, "Black"); text(ctx, "PEOPLE LEARN THE LANGUAGE OTHERS ALREADY USE", 960, 935, A_(WHITE, la), align="center", spacing=2)
    oa = P(t, t37 - 0.2, t37 + 0.4)
    if oa > 0:
        for k in range(3):
            q = P(t, t37 + 0.2 * k, t37 + 0.5 + 0.2 * k, eback)
            oil_barrel(ctx, 640 + k * 300, 800, 260 * clamp(q, 0, 1.1), oa, tag="$")
        font(ctx, 28, "Black"); text(ctx, "OIL IS USUALLY PRICED IN DOLLARS", 960, 920, A_(WHITE, oa * P(t, W_(37, "oil") - 0.2, W_(37, "oil") + 0.3)), align="center", spacing=3)
    ctx.restore()
    reason_row(ctx, t, P(t, t30, t30 + 0.4) * (1 - P(t, t38 - 0.4, t38)))
    q_heading(ctx, t, t29, t30 + 0.2, 2, "Why the dollar")
ev(L(29) - 0.2, "whoosh", 0.3)
for _k in range(3): ev(L(30) + 0.3 + 0.3 * _k, "pop", 0.35)
ev(W_(31, "largest") - 0.3, "stack", 0.4); ev(W_(31, "bonds") - 0.5, "stack", 0.35); ev(L(32) + 0.1, "truck", 0.45)
ev(L(33) - 0.1, "gate", 0.35); ev(W_(33, "courts") - 0.25, "hammer", 0.5); ev(L(34) - 0.1, "pop", 0.35); ev(L(35) - 0.2, "chatter", 0.3)
ev(L(36) - 0.1, "chatter", 0.35); ev(L(37) - 0.1, "clank", 0.35)

# =========================================================== G  is it changing (38-49)
SMALLS = [("ca", "C$", CAD), ("au", "A$", AUDC), (None, "OTHER", OTHER), (None, "OTHER", OTHER), (None, "OTHER", OTHER), ("cn", "¥", CNY)]
def scene_change(ctx, t):
    t38, t39, t40, t41, t42, t43, t44, t45, t46, t47, t48, t49, t50 = (L(i) for i in range(38, 51))
    ctx.save(); cam(ctx, t, [(t38 - 0.3, 1.0, 960, 540), (t39, 1.03, 960, 600), (t41, 1.0, 960, 540), (t43, 1.0, 960, 560), (t44, 0.98, 960, 560),
                             (t46, 1.0, 960, 540), (t48, 1.03, 960, 560), (t49, 1.0, 960, 560), (t50, 1.0, 960, 540)], wob=0.4)
    # slowly
    sa = P(t, t39 - 0.2, t39 + 0.3) * (1 - P(t, t41 - 0.3, t41))
    if sa > 0:
        snail(ctx, mix(500, 700, P(t, t39, t41)), 760, 160, sa, t)
        kwords(ctx, "Slowly, yes.", 960, 470, t, t39 - 0.1, 110, WHITE, weight="Black", hi={0}, alpha=sa)
        marker(ctx, 650, 1050, 500, P(t, W_(40, "slowly") - 0.2, W_(40, "slowly") + 0.4), AMBER) if False else None
        if t > t40 - 0.2:
            ctx.set_source_rgba(*AMBER[:3], sa); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            u = P(t, W_(40, "slowly") - 0.2, W_(40, "slowly") + 0.4)
            ctx.move_to(640, 500); ctx.line_to(mix(640, 1040, u), 500 + math.sin(u * 9) * 4); ctx.stroke()
            chip(ctx, "THE IMPORTANT WORD", 960, 600, P(t, W_(40, "important") - 0.2, W_(40, "important") + 0.3) * sa, size=26, fill=0.22)
    # 1999 to 2026
    ba = P(t, t41 - 0.2, t41 + 0.4) * (1 - P(t, t46 - 0.3, t46))
    if ba > 0:
        base, sc = 880, 6.4
        for k, (yr, v, wd) in enumerate((("1999", 71, (41, "seventy")), ("2026", 57, (42, "fifty")))):
            tq = W_(*wd)
            q = P(t, tq - 0.5, tq + 0.6, eo5)
            if q <= 0: continue
            x = 360 + k * 300; h = v * sc * q
            ctx.set_source_rgba(*USD[:3], ba * (0.65 if k == 0 else 1)); rrect(ctx, x, base - h, 190, h, 14); ctx.fill()
            font(ctx, 52, "Black"); text(ctx, f"{v * q:.0f}", x + 95, base - h - 24, A_(WHITE, ba), align="center")
            font(ctx, 24, "Bold"); text(ctx, yr, x + 95, base + 40, A_(MUTED, ba), align="center", spacing=2)
        font(ctx, 20, "Bold"); text(ctx, "DOLLAR SHARE OF CENTRAL BANK RESERVES", 600, base + 85, A_(MUTED, ba), align="center", spacing=2)
        e = P(t, W_(41, "euro") - 0.3, W_(41, "euro") + 0.3) * (1 - P(t, t42, t42 + 0.4))
        if e > 0:
            cur_coin(ctx, 220, 560, 50, "€", EUR, ba * e); font(ctx, 22, "Bold"); text(ctx, "EURO LAUNCHED", 220, 650, A_(WHITE, ba * e), align="center", spacing=2)
        # the lost slice scatters to many small currencies
        ga = P(t, t43 - 0.3, t43 + 0.3)
        if ga > 0:
            gap_h = 14 * sc
            x = 660; ytop = base - 71 * sc
            ctx.set_source_rgba(*AMBER[:3], ba * ga); ctx.set_line_width(4); ctx.set_dash([10, 8])
            rrect(ctx, x, ytop, 190, gap_h, 10); ctx.stroke(); ctx.set_dash([])
            font(ctx, 22, "Bold"); text(ctx, "ABOUT 14 POINTS", x + 95, ytop - 16, A_(AMBER2, ba * ga), align="center", spacing=2)
            rq = P(t, W_(44, "rival") - 0.3, W_(44, "rival") + 0.3)
            if rq > 0:
                ctx.set_source_rgba(*WHITE[:3], 0.25 * ba * rq); rrect(ctx, 1080, 300, 220, 160, 18); ctx.fill()
                font(ctx, 24, "Black"); text(ctx, "ONE RIVAL?", 1190, 390, A_(WHITE, ba * rq), align="center", spacing=2)
                cross_mark(ctx, 1190, 380, 70, P(t, W_(44, "rival") + 0.1, W_(44, "rival") + 0.5))
            for k, (fl, sym, col) in enumerate(SMALLS):
                u = P(t, W_(44, "spread") - 0.4 + 0.12 * k, W_(44, "spread") + 0.6 + 0.12 * k, eio)
                if u <= 0: continue
                tx, ty = 1060 + (k % 3) * 260, 640 + (k // 3) * 210
                x0, y0 = x + 95, ytop + gap_h / 2
                cx_, cy_ = mix(x0, tx, u), mix(y0, ty, u) - math.sin(u * math.pi) * 140
                hl = k == 5 and t > t45 - 0.3
                cur_coin(ctx, cx_, cy_, 44 if k < 5 else 30, sym, col, ba * (1 if (k < 5 or hl or t < t45 - 0.3) else 0.6))
                if u >= 1:
                    if fl: cflag(ctx, fl, tx + 60, ty - 36, 18, ba)
                    font(ctx, 18, "Bold"); text(ctx, ["CANADIAN DOLLAR", "AUSTRALIAN DOLLAR", "", "", "", "CHINESE YUAN"][k], tx, ty + 76, A_(MUTED, ba), align="center", spacing=2)
            ya = P(t, t45 - 0.3, t45 + 0.3)
            if ya > 0:
                glow(ctx, 1580, 850, 120, CNY, 0.3 * ya * ba)
                font(ctx, 26, "Black"); text(ctx, "ABOUT 2 OUT OF 100", 1580, 960, A_(CNY, ya * ba), align="center", spacing=2)
    # India's own plug
    ia = P(t, t46 - 0.2, t46 + 0.4) * (1 - P(t, t49 - 0.3, t49))
    if ia > 0:
        plug(ctx, 330, 470, 260, "IN", ia, rot=math.pi / 2, label="₹", cable=False)
        cflag(ctx, "in", 330, 320, 34, ia)
        socket(ctx, 1600, 470, 220, "BR", ia, label="TRADE PARTNER")
        da = P(t, t47 - 0.2, t47 + 0.5)
        if da > 0:
            ctx.save(); ctx.translate(960, 150); SCx(ctx, 0.55); ctx.translate(-960, -150)
            doc_card(ctx, 720, 150, da, ["Reserve Bank", "of India"], "July 2022: trade in rupees", 4)
            ctx.restore()
        # two routes
        r1 = P(t, L(48) - 0.2, L(48) + 0.4)
        y1, y2 = 680, 880
        font(ctx, 20, "Bold"); text(ctx, "THROUGH THE DOLLAR", 960, y1 - 60, A_(MUTED, ia * r1), align="center", spacing=2)
        adapter(ctx, 960, y1, 90, ia * r1, t, kind="US", label="$")
        arrow(ctx, 420, y1, 900, y1, ia * r1, OTHER, 5, 16); arrow(ctx, 1020, y1, 1500, y1, ia * r1, OTHER, 5, 16)
        for k, xx in enumerate((660, 1260)):
            if r1 > 0.5: cut_ = P(t, W_(48, "twice") - 0.3 + 0.25 * k, W_(48, "twice") - 0.1 + 0.25 * k); font(ctx, 22, "Black"); text(ctx, "FEE", xx, y1 - 18, A_(CORAL, ia * cut_), align="center", spacing=2)
        r2 = P(t, W_(47, "rupees") - 0.3, W_(47, "rupees") + 0.6)
        if r2 > 0:
            font(ctx, 20, "Bold"); text(ctx, "IN RUPEES, DIRECTLY", 960, y2 - 60, A_(AMBER2, ia * r2), align="center", spacing=2)
            arrow(ctx, 420, y2, 1500, y2, ia * r2, AMBER, 6, 18)
            font(ctx, 22, "Black"); text(ctx, "ONE CHANGE", 960, y2 - 18, A_(AMBER2, ia * r2), align="center", spacing=2)
    # habits change slowly
    ha = P(t, t49 - 0.2, t49 + 0.4)
    if ha > 0:
        figure(ctx, 760, 850, 140, WHITE, ha, prop="case")
        adapter(ctx, 900, 620, 110, ha, t, kind="US", label="$")
        snail(ctx, 1150 + (t - t49) * 12, 850, 140, ha, t)
        font(ctx, 28, "Black"); text(ctx, "HABITS CHANGE SLOWLY", 960, 935, A_(WHITE, ha), align="center", spacing=4)
    ctx.restore()
    q_heading(ctx, t, t38, t39 - 0.05, 3, "Is it changing?")
    src_imf99(ctx, P(t, t41, t41 + 0.4) * (1 - P(t, t46 - 0.4, t46)))
    src_rbi(ctx, P(t, t47, t47 + 0.4) * (1 - P(t, t49 - 0.4, t49)))
ev(L(38) - 0.2, "whoosh", 0.3); ev(L(39) - 0.1, "snailslide", 0.4); ev(W_(40, "slowly") - 0.2, "draw", 0.35)
ev(L(41) - 0.1, "coinflip", 0.3); ev(W_(41, "seventy") - 0.4, "fill", 0.35); ev(W_(42, "fifty") - 0.4, "fill", 0.35); boom_at(W_(42, "fifty") + 0.2, 0.2, 0.35)
ev(L(43) - 0.2, "draw", 0.3); ev(W_(44, "rival") + 0.1, "error", 0.3); ev(W_(44, "spread") - 0.4, "coins", 0.45)
ev(L(45) - 0.2, "ping", 0.3); ev(L(46) - 0.1, "pop", 0.35); ev(L(47) - 0.1, "paper", 0.4); ev(W_(48, "twice") - 0.3, "snip", 0.35); ev(W_(47, "rupees") - 0.3, "plugin", 0.4); ev(L(48) - 0.2, "whoosh", 0.25)
ev(L(49) - 0.1, "snailslide", 0.35)

# =========================================================== H  recap (50-55)
RECAP = [("UNIVERSAL ADAPTER", "the dollar fits almost every deal", 51), ("89 OUT OF 100", "currency trades have the dollar", 52),
         ("57 OUT OF 100", "dollars of central bank reserves", 53), ("SIZE, TRUST, HABIT", "how it got there", 54), ("FALLING SLOWLY", "to many small currencies", 55)]
def scene_recap(ctx, t):
    t50 = L(50)
    ctx.save(); cam(ctx, t, [(t50 - 0.3, 1.04, 960, 540), (L(55), 1.0, 960, 540), (L(56), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t50 - 0.2, t50 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 240 + i * 360; y = 600
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCx(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 165, y - 220, 330, 440, 1.0, r=24, accent=AMBER)
        if i == 0: adapter(ctx, x, y - 90, 130, 1.0, t, kind="US", label="$")
        elif i == 1: trade_grid(ctx, x - 75, y - 180, 15, 1.0, t, 1, -99)
        elif i == 2: travel_case(ctx, x, y - 10, 140, 150, 1.0, open_=1.0, bands=((0.567, USD, None), (0.206, EUR, None), (0.227, OTHER, None)))
        elif i == 3:
            for k, sym in enumerate(("1", "2", "3")): cur_coin(ctx, x - 80 + k * 80, y - 90, 32, sym, [USD, EUR, AMBER][k])
        else: snail(ctx, x - 10, y - 40, 80, 1.0, t)
        font(ctx, 26, "Black"); text(ctx, big, x, y + 60, A_(AMBER2, 1), align="center")
        font(ctx, 20, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 280: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 115 + j * 28, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (51, 52, 53, 54, 55): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== I  take-away (56-58)
def strip_head(ctx, x, y, s, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    font(ctx, 34, "Black"); w = text_w(ctx, s) + 70
    ctx.set_source_rgba(*hexc("EEF1F6")[:3], a); rrect(ctx, -w / 2, -45, w, 90, 10); ctx.fill()
    text(ctx, s, 0, 12, A_(INK, a), align="center")
    ctx.restore()

def scene_take(ctx, t):
    t56, t57, t58 = L(56), L(57), L(58)
    ctx.save(); cam(ctx, t, [(t56 - 0.5, 1.0, 960, 540), (t57, 1.03, 960, 540), (LE(58) + 1, 1.07, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t56 - 0.3, t56 + 0.3)), align="center", spacing=6)
    ha = P(t, t56 - 0.1, t56 + 0.3) * (1 - P(t, t57 - 0.4, t57))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t56, 84, WHITE, hi={1}, a=ha)
    na = P(t, t57 - 0.2, t57 + 0.4) * (1 - P(t, t58 - 0.3, t58 + 0.2))
    if na > 0:
        q1 = P(t, W_(57, "lose") - 0.4, W_(57, "lose"), eback); q2 = P(t, W_(57, "never") - 0.4, W_(57, "never"), eback)
        strip_head(ctx, 960, 400, "THE DOLLAR IS ABOUT TO LOSE ITS PLACE!", na * clamp(q1), -0.03)
        strip_head(ctx, 960, 540, "THE DOLLAR WILL ALWAYS RULE!", na * clamp(q2), 0.02)
        lk = P(t, W_(57, "look") - 0.2, W_(57, "look") + 0.4)
        if lk > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.55 * lk * na); ctx.rectangle(0, 330, W, 290); ctx.fill()
            chip(ctx, "LOOK AT THE SHARES", 960, 720, lk * na, size=34, fill=0.3)
            for k, (lab, wd) in enumerate((("IN RESERVES", "reserves"), ("IN TRADING", "trading"))):
                cq = P(t, W_(57, wd) - 0.3, W_(57, wd) + 0.3)
                font(ctx, 26, "Black"); text(ctx, lab, 640 + k * 640, 830, A_(WHITE, cq * na), align="center", spacing=3)
    ga = P(t, t58 - 0.2, t58 + 0.4)
    if ga > 0:
        for k, (lab, v, v0) in enumerate((("DOLLAR SHARE OF RESERVES", 57, 71), ("DOLLAR SHARE OF TRADES", 89, 88))):
            x = 620 + k * 680
            val = mix(v0, v, P(t, t58, LE(58), eio))
            gauge(ctx, x, 640, 230, val, ga, lo=0, hi=100, ticks=(0, 50, 100))
            font(ctx, 54, "Black"); text(ctx, f"{val:.0f}", x, 620, A_(AMBER2, ga), align="center")
            font(ctx, 22, "Bold"); text(ctx, lab, x, 720, A_(WHITE, ga), align="center", spacing=2)
        snail(ctx, 960, 900, 90, ga, t)
        font(ctx, 26, "Black"); text(ctx, "THESE MOVE SLOWLY", 960, 990, A_(WHITE, ga * P(t, W_(58, "slowly") - 0.2, W_(58, "slowly") + 0.3)), align="center", spacing=4)
    ctx.restore()
ev(L(56) - 0.3, "riser", 0.4); ev(W_(57, "lose") - 0.4, "paper", 0.4); ev(W_(57, "never") - 0.4, "paper", 0.4); ev(W_(57, "look") - 0.2, "ding", 0.35)
ev(L(58) - 0.1, "gauge", 0.4); ev(LE(58), "chime", 0.35)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: BIS Triennial Survey 2025, IMF COFER 2026, Reserve Bank of India. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(58) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(58) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.4, scene_adapter, "plug", 1.1), (L(9) - 0.3, scene_q, "cut", 0.18),
    (L(11) - 0.3, scene_much, "iris", 0.6), (L(22) - 0.3, scene_matter, "whip", 0.34),
    (L(29) - 0.4, scene_why, "plug", 1.1), (L(38) - 0.3, scene_change, "focus", 0.6),
    (L(50) - 0.4, scene_recap, "wipe", 0.55), (L(56) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The travel adapter"), (L(9), "Three questions"), (L(11), "How much the world uses the dollar"),
            (L(22), "Why the adapter matters"), (L(29), "Why the dollar"), (L(38), "Is it changing?"),
            (L(50), "Recap"), (L(56), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(58) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(29)), (L(29), L(38)), (L(38), L(50))]
QLAB = ("HOW MUCH", "WHY THE DOLLAR", "CHANGING?")
TRACK_END = L(50)
TRACK_HIDE = [(L(11) - 0.3, L(12) + 0.2), (L(29) - 0.3, L(38) + 0.2)]
LEAKS = [L(4) - 0.4, L(22) - 0.3, L(38) - 0.3, L(50) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(50), L(50) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [wt(0, "nine"), wt(1, "eighty"), wt(2, "fifty"), wt(20, "fifty")]
AUD = dict(drops=[L(3) - 0.4, wt(14, "eighty") - 0.5, W_(16, "two") - 0.4, W_(42, "fifty") - 0.4, W_(57, "look") - 0.4],
           progB=[(L(29), L(46))], progC=L(50), intro=L(4),
           beat=[(L(11) + 0.4, L(14) - 0.4), (L(17) + 0.4, L(20) - 0.4), (L(29) + 0.4, L(33) - 0.4), (L(43), L(45) - 0.4)],
           bass0=L(4) + 0.4, take=L(56),
           arp=[(L(4) + 0.4, L(8) - 0.6), (L(23) + 0.3, L(26) - 0.4), (L(34), L(37) - 0.6), (LE(58) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(51) + 0.2], outro=LE(58) + 0.9)
