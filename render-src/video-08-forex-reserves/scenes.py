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

from obj8 import *
from obj7 import day_ring

DIM = hexc("2A3B5C")
USD = hexc("9FD3FF")
def src_rbi(ctx, a): src_tag(ctx, "Source: Reserve Bank of India, weekly data for the week ended 27 November 2026", a)
def src_imf(ctx, a): src_tag(ctx, "Source: IMF International Financial Statistics via FRED, reserves excluding gold", a)
LAYERS = [(91.2 / 699.4, GOLD_C, "GOLD"), (585.0 / 699.4, FCA_C, "FOREIGN CURRENCY ASSETS"), (23.2 / 699.4, IMF_C, "WITH THE IMF")]

def reason_bar(ctx, t, a=1.0, y=930):
    if a <= 0: return
    items = [("1", "IMPORTS", wt(26, "first")), ("2", "THE RUPEE", wt(39, "second")), ("3", "TRUST", wt(49, "third"))]
    xs = [W / 2 - 330, W / 2, W / 2 + 330]
    for k, ((n, lab, ts), x) in enumerate(zip(items, xs)):
        on = t >= ts - 0.2
        cur = on and (k == 2 or t < items[k + 1][2] - 0.2)
        col = AMBER if cur else (SLATE if not on else hexc("5A6E92"))
        chip(ctx, f"{n}  {lab}", x, y, a, col=col, size=24, fill=0.3 if cur else 0.12, tcol=WHITE if cur else MUTED)

def note_card(ctx, col):
    """a banknote-like card centred at the origin"""
    ctx.set_source_rgba(0, 0, 0, 0.35); rrect(ctx, -104, -56, 220, 124, 14); ctx.fill()
    ctx.set_source_rgba(*col[:3], 1); rrect(ctx, -110, -62, 220, 124, 14); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.35); ctx.set_line_width(3); rrect(ctx, -98, -50, 196, 100, 10); ctx.stroke()
    for sx in (-1, 1):
        ctx.arc(sx * 78, 0, 10, 0, 6.283); ctx.stroke()

def money_label(ctx, s, x, y, size, col, a):
    font(ctx, size, "Black"); text(ctx, s, x, y, A_(col, a), align="center", shadow=a)

# =========================================================== A  hook: a full dam, then 1991 (lines 0-2)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ty = wt(1, "June") - 0.2
    back = P(t, ty, ty + 1.6, eio)
    level = mix(0.86, 0.02, back)
    ctx.save(); cam(ctx, t, [(0, 1.08, 900, 560), (t1, 1.0, 960, 540), (ty + 1.6, 1.0, 960, 560), (t3, 1.06, 900, 600)], wob=0.6)
    dam(ctx, 1150, 800, 440, level, t, 1.0, inflow=0.6 * (1 - back), crack=P(t, ty + 1.2, ty + 1.8), dry=0.0)
    # odometer of the amount
    op = P(t, wt(0, "seven") - 0.3, wt(0, "seven") + 0.9)
    if back < 0.5: odometer(ctx, "700", 640, 420, 150, A_(WHITE, 1 - back * 2), op)
    else: odometer(ctx, "1.1", 640, 420, 150, A_(CORAL, back * 2 - 1), P(t, ty + 0.8, ty + 1.6))
    font(ctx, 30, "Black"); text(ctx, "BILLION DOLLARS", 640, 480, A_(MUTED, op), align="center", spacing=4)
    yr = "2026" if back < 0.5 else "1991"
    font(ctx, 64, "Black"); text(ctx, yr, 1600, 380, A_(AMBER2 if back < 0.5 else CORAL, P(t, 0.4, 1.0)), align="center")
    font(ctx, 22, "Bold"); text(ctx, "NOT COUNTING GOLD" if back > 0.5 else "IN THE RESERVE", 1600, 420, A_(MUTED, P(t, 0.6, 1.2)), align="center", spacing=3)
    ctx.restore()
    if back > 0: archive_look(ctx, 0.6 * back * (1 - P(t, t2 + 0.6, t3 - 0.2)), t)
    a0 = 1 - P(t, t1 - 0.4, t1 - 0.1)
    if a0 > 0: kwords(ctx, "A reserve India hopes never to use", W / 2, 200, t, 0.2, 56, WHITE, weight="Black", alpha=a0, hi={3, 4})
    tc = wt(2, "currencies") - 0.6
    chip(ctx, "WHY SAVE IN OTHER COUNTRIES' MONEY?", W / 2, 200, P(t, tc, tc + 0.4), size=30)
    src_tag(ctx, "RBI weekly data, Nov 2026; IMF data for June 1991", P(t, 1.0, 1.6) * (1 - P(t, t3 - 0.4, t3)))
ev(0.2, "rush", 0.4); ev(wt(0, "seven") - 0.3, "rise", 0.5); ev(wt(1, "June") - 0.3, "rewind", 0.6); ev(wt(1, "June") + 0.2, "drain", 0.5)
ev(wt(1, "June") + 1.4, "crack", 0.5); boom_at(wt(1, "June") + 1.6, 0.4, 0.5); ev(wt(2, "currencies") - 0.6, "pop", 0.5)

# =========================================================== B  the name (lines 3-5)
def scene_name(ctx, t):
    t3, t4, t5, t6 = L(3), L(4), L(5), L(6)
    ts = L(5) - 0.1
    ctx.save(); cam(ctx, t, [(t3 - 0.3, 0.94, 960, 540), (t5, 1.04, 960, 520), (t6, 1.06, 960, 520)], wob=0.5)
    p = P(t, t3 - 0.2, t3 + 0.6, eo5); fade = 1 - P(t, ts - 0.3, ts + 0.1)
    if p > 0 and fade > 0:
        ctx.save(); ctx.translate(0, (1 - p) * 140)
        panel(ctx, 300, 250, 1320, 560, p * fade, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, "THE NAME ECONOMISTS USE", 360, 310, A_(AMBER2, p * fade), spacing=5)
        tl = wt(3, "foreign") - 0.1
        kwords(ctx, "Foreign exchange", 960, 430, t, tl, 92, WHITE, weight="Black", alpha=fade)
        kwords(ctx, "reserves", 960, 540, t, tl + 0.35, 92, AMBER2, weight="Black", alpha=fade)
        font(ctx, 26, "Medium"); text(ctx, "a country's savings, kept in other countries' money", 960, 610, A_(MUTED, P(t, tl + 0.8, tl + 1.3) * fade), align="center")
        # who holds it
        hq = P(t, t4 - 0.1, t4 + 0.4)
        if hq > 0:
            for k, (lab, good, x) in enumerate((("RESERVE BANK OF INDIA", True, 700), ("GOVERNMENT BUDGET", False, 1220))):
                tk = wt(4, "Reserve") - 0.1 if good else wt(4, "budget") - 0.1
                q = P(t, tk, tk + 0.4, eback)
                chip(ctx, lab, x, 720, clamp(q) * fade, col=GREEN if good else SLATE, size=26, tcol=WHITE if good else MUTED)
                if good: tick_mark(ctx, x + 230, 720, 30, P(t, tk + 0.3, tk + 0.7), GREEN)
                else: cross_mark(ctx, x + 200, 720, 28, P(t, tk + 0.3, tk + 0.7), CORAL)
        ctx.restore()
    if t > ts - 0.3:
        kwords(ctx, "Three questions", W / 2, 470, t, ts - 0.1, 96, WHITE, weight="Black")
        qchips(ctx, t, [("WHAT IS INSIDE", wt(5, "What") + 0.1), ("WHY SO MUCH", wt(5, "need")), ("WHAT IT COSTS", wt(5, "cost") - 0.2)], 620)
    ctx.restore()
ev(L(3) - 0.2, "paper", 0.6); ev(wt(3, "foreign") - 0.1, "swish", 0.5); ev(wt(4, "Reserve") + 0.2, "ding", 0.4); ev(wt(4, "budget") + 0.2, "error", 0.35)
for _w in ("What", "need", "cost"): ev(wt(5, _w), "pop", 0.45)

# =========================================================== C  a simple problem: paying for imports (lines 6-10)
GOODS = [("OIL", hexc("3F6FB5")), ("GAS", TEAL), ("MACHINES", hexc("8C7BD6")), ("ELECTRONICS", CORAL)]
def scene_problem(ctx, t):
    t6, t7, t8, t9, t10, t11 = [L(i) for i in range(6, 12)]
    ctx.save(); cam(ctx, t, [(t6 - 0.3, 1.0, 960, 540), (t8 - 0.2, 1.0, 960, 540), (t8 + 0.4, 1.12, 1100, 520), (t10 - 0.3, 1.12, 1100, 520), (t10 + 0.6, 1.0, 960, 540)], wob=0.6)
    water(ctx, 700, t, 1.0)
    sx = mix(-900, 360, P(t, t7 - 0.6, t7 + 1.6, eo5))
    bob = 4 * math.sin(t * 1.7)
    ship(ctx, sx, 700 + bob, 1.05, 1.0, stack=[])
    for k, (lab, col) in enumerate(GOODS):
        q = P(t, wt(7, ["oil", "gas", "machines", "electronics"][k]) - 0.2, wt(7, ["oil", "gas", "machines", "electronics"][k]) + 0.2, eback)
        if q <= 0: continue
        x = sx + 60 * 1.05 + k * 150 * 1.05; y = 700 + bob - 63 - 64 * clamp(q, 0, 1.1)
        container(ctx, x, y, 140, 60, col, 1.0); font(ctx, 20, "Black"); text(ctx, lab, x + 70, y + 38, A_(WHITE, 1), align="center")
    # the seller on the quay
    qx = 1480
    ctx.set_source_rgba(*hexc("2B3A55")[:3], 1); ctx.rectangle(1250, 700, 800, 40); ctx.fill()
    fa = P(t, t8 - 0.4, t8)
    figure(ctx, 1560, 700, 52, MUTED, fa)
    font(ctx, 22, "Bold"); text(ctx, "SELLER", 1560, 760, A_(MUTED, fa), align="center", spacing=3)
    # rupee offered, refused
    rq = P(t, wt(8, "rupees") - 0.4, wt(8, "rupees") + 0.1, eback)
    if rq > 0:
        ctx.save(); ctx.translate(1330, 470); SC(ctx, clamp(rq, 0, 1.1)); note_card(ctx, AMBER2)
        font(ctx, 70, "Black"); rtext(ctx, "₹", 0, 26, A_(INK, 1), align="center"); ctx.restore()
        cross_mark(ctx, 1330, 470, 80, P(t, wt(8, "want") - 0.1, wt(8, "want") + 0.3), CORAL)
    dq = P(t, wt(9, "dollars") - 0.3, wt(9, "dollars") + 0.2, eback)
    if dq > 0:
        ctx.save(); ctx.translate(1760, 470); SC(ctx, clamp(dq, 0, 1.1)); note_card(ctx, hexc("8FD19E"))
        font(ctx, 70, "Black"); text(ctx, "$", 0, 26, A_(INK, 1), align="center"); ctx.restore()
        tick_mark(ctx, 1760, 470, 40, P(t, wt(9, "dollars") + 0.1, wt(9, "dollars") + 0.5), GREEN)
        chip(ctx, "OR ANOTHER MAJOR CURRENCY", 1600, 370, P(t, wt(9, "another") - 0.1, wt(9, "another") + 0.3), size=22)
    ctx.restore()
    # three sources of dollars flow into one stream
    sp = P(t, t10 - 0.3, t10 + 0.3)
    if sp > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.72 * sp); ctx.paint()
        srcs = [("EXPORTS", "exports", 330), ("MONEY SENT HOME", "home", 960), ("FOREIGN INVESTORS", "investors", 1590)]
        for k, (lab, w0, x) in enumerate(srcs):
            tk = wt(10, w0) - 0.3; q = P(t, tk, tk + 0.5, eback)
            if q <= 0: continue
            panel(ctx, x - 190, 250, 380, 120, clamp(q), r=18, accent=AMBER)
            font(ctx, 28, "Black"); text(ctx, lab, x, 322, A_(WHITE, clamp(q)), align="center", spacing=2)
            fq = P(t, tk + 0.3, tk + 1.2, eio)
            ctx.set_source_rgba(*USD[:3], 0.5 * fq); ctx.set_line_width(14)
            ctx.move_to(x, 380); ctx.curve_to(x, 520, 960, 520, 960, 640 * fq + 380 * (1 - fq)); ctx.stroke()
            for j in range(4):
                u = (t * 0.6 + j / 4 + k * 0.13) % 1.0
                if u > fq: continue
                bx = (1 - u) ** 3 * x + 3 * (1 - u) ** 2 * u * x + 3 * (1 - u) * u ** 2 * 960 + u ** 3 * 960
                by = (1 - u) ** 3 * 380 + 3 * (1 - u) ** 2 * u * 520 + 3 * (1 - u) * u ** 2 * 520 + u ** 3 * 640
                dollar_drop(ctx, bx, by, 16, sp)
        q = P(t, wt(10, "steady") - 0.2, wt(10, "steady") + 0.4)
        river_flow(ctx, 200, 1720, 820, 60, t, 0.55 * q, q)
        chip(ctx, "A STEADY SUPPLY OF DOLLARS", 960, 700, q, size=28)
ev(L(6) - 0.2, "waves", 0.5); ev(L(7) - 0.5, "horn", 0.4)
for _w in ("oil", "gas", "machines", "electronics"): ev(wt(7, _w) - 0.2, "clank", 0.35)
ev(wt(8, "rupees") - 0.4, "pop", 0.5); ev(wt(8, "want") - 0.1, "error", 0.5); ev(wt(9, "dollars") - 0.3, "pop", 0.5); ev(wt(9, "dollars") + 0.1, "ding", 0.45)
ev(L(10) - 0.3, "whoosh", 0.4)
for _w in ("exports", "home", "investors"): ev(wt(10, _w) - 0.3, "pop", 0.45)
ev(wt(10, "steady") - 0.2, "rush", 0.4)

# =========================================================== D  the river and the dam (lines 11-15)
def flow_at(t):
    t12 = L(12)
    if t < wt(12, "floods") - 0.2: return 0.5
    fl = wt(12, "floods") - 0.2; dr = wt(12, "dries") - 0.3
    if t < dr: return mix(0.5, 1.0, P(t, fl, fl + 0.6))
    if t < L(13): return mix(1.0, 0.06, P(t, dr, dr + 0.9))
    return 0.5 + 0.45 * math.sin((t - L(13)) * 1.6)

def scene_river(ctx, t):
    t11, t12, t13, t14, t15, t16 = [L(i) for i in range(11, 17)]
    tb = wt(14, "dam") - 0.3
    built = P(t, tb, tb + 1.4, eo5)
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.0, 960, 540), (t13, 1.0, 960, 540), (tb, 1.04, 960, 560), (t15, 1.0, 960, 540), (t16, 1.04, 900, 540)], wob=0.6)
    f = flow_at(t)
    if built < 0.02:
        hills(ctx, -300, 2200, 640, 420, 1.0)
        river_flow(ctx, 100, 1820, 900, 60, t, f, 1.0)
        field(ctx, 640, 640, 1180, 110, t, 1.0)
        dry = P(t, wt(12, "dries") - 0.1, wt(12, "dries") + 0.8) * (1 - P(t, t13, t13 + 0.6))
        ctx.set_source_rgba(*hexc("C9A24A")[:3], 0.65 * dry); ctx.rectangle(636, 638, 1188, 114); ctx.fill()
        rain = P(t, wt(12, "floods") - 0.4, wt(12, "floods")) * (1 - P(t, wt(12, "dries") - 0.5, wt(12, "dries") - 0.1))
        if rain > 0:
            for k in range(3):
                cxk = 520 + k * 420 + 20 * math.sin(t + k)
                for j, (dx, dy, r) in enumerate(((0, 0, 60), (60, 10, 48), (-60, 12, 46), (30, -30, 50))):
                    ctx.set_source_rgba(*hexc("54688C")[:3], 0.95 * rain); ctx.arc(cxk + dx, 330 + dy, r, 0, 6.283); ctx.fill()
                for j in range(14):
                    u = (t * 1.6 + j / 14 + k * 0.3) % 1.0; x = cxk - 90 + (j * 37) % 180
                    ctx.set_source_rgba(*hexc("8FC6FF")[:3], 0.7 * rain); ctx.set_line_width(3); ctx.move_to(x, 380 + u * 220); ctx.line_to(x - 6, 380 + u * 220 + 22); ctx.stroke()
        sun = P(t, wt(12, "dries") - 0.3, wt(12, "dries") + 0.3) * (1 - P(t, t13 - 0.3, t13))
        if sun > 0:
            glow(ctx, 1500, 360, 220, AMBER, 0.5 * sun)
            ctx.set_source_rgba(*AMBER2[:3], sun); ctx.arc(1500, 360, 70, 0, 6.283); ctx.fill()
            for k in range(12):
                an = k * 0.5236 + t * 0.4
                ctx.set_source_rgba(*AMBER[:3], sun); ctx.set_line_width(6); ctx.move_to(1500 + 95 * math.cos(an), 360 + 95 * math.sin(an)); ctx.line_to(1500 + 130 * math.cos(an), 360 + 130 * math.sin(an)); ctx.stroke()
        for k, (lab, w0, col) in enumerate((("FLOOD", "floods", BLUE), ("NEARLY DRY", "dries", CORAL))):
            tk = wt(12, w0) - 0.2
            chip(ctx, lab, 420 + k * 260, 560, P(t, tk, tk + 0.3) * (1 - P(t, t13 - 0.2, t13 + 0.1)), col=col, size=26, tcol=WHITE)
        if t > t13 - 0.3:
            chip(ctx, "DOLLARS COMING INTO INDIA", 960, 560, P(t, wt(13, "Dollars") - 0.2, wt(13, "Dollars") + 0.3), col=AMBER, size=28)
    else:
        lv = mix(0.15, 0.8, P(t, tb + 0.6, t15 + 0.4, eio))
        dam(ctx, 1100, 780, 420, lv, t, 1.0, built=built, inflow=max(0.2, f), gauge=None, dry=0.0)
        if t > t15 - 0.3:
            q = P(t, t15 - 0.2, t15 + 0.4, eback)
            ctx.save(); ctx.translate(1140, 280); SC(ctx, clamp(q, 0, 1.1)); flag_circle(ctx, "in", 0, 0, 40, 1.0); ctx.restore()
        tg = wt(14, "good") - 0.2; tbd = wt(14, "bad") - 0.2
        chip(ctx, "GOOD MONTHS: FILL UP", 520, 300, P(t, tg, tg + 0.3) * (1 - P(t, t15 - 0.2, t15)), col=BLUE, size=24, tcol=WHITE)
        chip(ctx, "BAD MONTHS: FIELDS STILL WATERED", 1540, 560, P(t, tbd, tbd + 0.3) * (1 - P(t, t15 - 0.2, t15)), col=GREEN, size=24, tcol=WHITE)
    ctx.restore()
    if t > t15 - 0.3:
        kwords(ctx, "The reserves are India's dam", W / 2, 200, t, t15 - 0.1, 62, WHITE, weight="Black", hi={3, 4})
    if t < t13 + 0.3:
        kwords(ctx, "A river a country depends on", W / 2, 200, t, t11, 56, WHITE, weight="Black", alpha=1 - P(t, t13 - 0.1, t13 + 0.3), hi={1})
    example_tag(ctx, P(t, t11, t11 + 0.5) * (1 - P(t, t15 - 0.3, t15)))
ev(L(11) - 0.2, "rush", 0.4); ev(wt(12, "floods") - 0.2, "rush", 0.6); ev(wt(12, "dries") - 0.2, "drip", 0.5)
ev(wt(14, "dam") - 0.3, "build", 0.6); boom_at(wt(14, "dam") + 1.0, 0.4, 0.5); ev(wt(14, "good") - 0.2, "fill", 0.5)
ev(L(15) - 0.2, "chime", 0.5)

# =========================================================== E  what is inside (lines 16-24)
def scene_inside(ctx, t):
    t16, t17, t18, t20, t21, t23, t24, t25 = L(16), L(17), L(18), L(20), L(21), L(23), L(24), L(25)
    ctx.save(); cam(ctx, t, [(t16 - 0.3, 1.0, 960, 540), (t17, 1.0, 960, 540), (t18, 1.08, 760, 600), (t21 + 0.4, 1.08, 760, 600), (t23, 1.0, 960, 540)], wob=0.5)
    cut = P(t, t16 + 0.2, t16 + 1.2, eio)
    lay = [(f, mixc(RES, c, cut), lab) for f, c, lab in LAYERS]
    dam(ctx, 1380, 860, 560, 0.9, t, 1.0, inflow=0.3, layers=lay, fields=True, x_right=1900, x_left=80)
    base = 860; Hh = 560 * 0.9
    yg = base - LAYERS[0][0] * Hh; yf = yg - LAYERS[1][0] * Hh; yi = yf - LAYERS[2][0] * Hh
    # foreign currency assets: bonds and deposits floating in the layer
    tf = wt(18, "five") - 0.2; q = P(t, tf, tf + 0.6)
    if q > 0:
        for k in range(6):
            x = 300 + (k % 3) * 220 + 16 * math.sin(t * 0.8 + k); y = yf + 150 + (k // 3) * 150 + 10 * math.sin(t * 1.1 + k * 2)
            bond(ctx, x, y, 170, 100, P(t, tf + 0.1 * k, tf + 0.1 * k + 0.4) * (0.55 if t < wt(19, "bonds") - 0.3 else 1.0), rot=0.05 * math.sin(k * 1.7), label="BOND" if k % 3 != 1 else "DEPOSIT")
        odometer(ctx, "585", 1060, yf + 190, 100, A_(WHITE, 1), q)
        font(ctx, 24, "Bold"); text(ctx, "BILLION $", 1060, yf + 230, A_(WHITE, q), align="center", spacing=2)
        font(ctx, 24, "Black"); text(ctx, "FOREIGN CURRENCY ASSETS", 1060, yf + 268, A_(AMBER2, q), align="center", spacing=1)
        tb = wt(19, "bonds") - 0.2
        chip(ctx, "SAFE BONDS OF OTHER GOVERNMENTS", 700, yf + 60, P(t, tb, tb + 0.4), size=22)
    tg = wt(20, "ninety") - 0.2; gq = P(t, tg, tg + 0.6)
    if gq > 0:
        gold_stack(ctx, 520, base - 10, 44, int(10 * gq), 1.0)
        odometer(ctx, "91", 1060, base - 22, 70, A_(INK, 1), gq); font(ctx, 22, "Black"); text(ctx, "BILLION $ IN GOLD", 1170, base - 30, A_(INK, gq))
    ti = wt(21, "rest") - 0.2; iq = P(t, ti, ti + 0.5)
    if iq > 0:
        callout(ctx, t, ti, 820, yi + 8, 980, yi - 80, "ABOUT 23 BILLION $ WITH THE IMF", col=IMF_C, size=24)
        tsd = wt(22, "special") - 0.2
        chip(ctx, "SPECIAL DRAWING RIGHTS: RESERVE MONEY THE FUND CREATES", 960, 210, P(t, tsd, tsd + 0.4) * (1 - P(t, t23 - 0.3, t23)), col=IMF_C, size=22, tcol=WHITE)
    ctx.restore()
    # total (screen space, only while it is spoken)
    tt = wt(17, "six") - 0.3
    tq = P(t, tt, tt + 1.0); tf_ = 1 - P(t, L(18) - 0.2, L(18) + 0.2)
    if tq > 0 and tf_ > 0:
        odometer(ctx, "699", 760, 280, 110, A_(WHITE, tf_), tq); font(ctx, 28, "Black"); text(ctx, "BILLION $ IN ALL", 930, 266, A_(AMBER2, tq * tf_), spacing=2)
    if t < t17 + 0.2: kwords(ctx, "What is inside the dam?", W / 2, 200, t, t16, 62, WHITE, weight="Black", alpha=1 - P(t, t17 - 0.1, t17 + 0.3), hi={3})
    # not cash in a vault
    vq = P(t, t23 - 0.2, t23 + 0.3)
    if vq > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82 * vq); ctx.paint()
        panel(ctx, 560, 300, 360, 360, vq, r=26, accent=SLATE)
        ctx.set_source_rgba(*MUTED[:3], vq); ctx.set_line_width(10); ctx.arc(740, 470, 110, 0, 6.283); ctx.stroke()
        for k in range(6):
            an = k * 1.047 + t * 0.3; ctx.move_to(740, 470); ctx.line_to(740 + 80 * math.cos(an), 470 + 80 * math.sin(an)); ctx.stroke()
        font(ctx, 24, "Black"); text(ctx, "CASH IN A VAULT", 740, 630, A_(MUTED, vq), align="center", spacing=2)
        cross_mark(ctx, 740, 470, 140, P(t, t23 + 0.2, t23 + 0.6), CORAL)
        sq = P(t, t24 - 0.2, t24 + 0.4, eback)
        if sq > 0:
            panel(ctx, 1000, 300, 420, 360, clamp(sq), r=26, accent=GREEN)
            for k in range(3): bond(ctx, 1210 - 40 + k * 40, 430 + k * 20, 200, 110, clamp(sq), rot=-0.1 + k * 0.08, label="BOND")
            arrow(ctx, 1150, 590, 1290, 590, P(t, t24 + 0.3, t24 + 0.8), USD, lw=5, head=16)
            font(ctx, 40, "Black"); text(ctx, "$", 1320, 604, A_(USD, P(t, t24 + 0.6, t24 + 0.9)), align="center")
            font(ctx, 24, "Black"); text(ctx, "QUICK TO TURN INTO DOLLARS", 1210, 630 + 10, A_(WHITE, clamp(sq)), align="center", spacing=1)
    src_rbi(ctx, P(t, t17, t17 + 0.6))
ev(L(16) - 0.2, "rush", 0.4); ev(L(16) + 0.2, "slide", 0.5); ev(wt(17, "six") - 0.3, "rise", 0.5); ev(wt(18, "five") - 0.2, "pop", 0.5)
for _k in range(6): ev(wt(18, "five") - 0.1 + 0.1 * _k, "paper", 0.25)
ev(wt(19, "bonds") - 0.2, "pop", 0.4)
for _k in range(10): ev(wt(20, "ninety") - 0.2 + _k * 0.06, "clink", 0.3)
ev(wt(21, "rest") - 0.2, "draw", 0.4); ev(wt(22, "special") - 0.2, "pop", 0.4)
ev(L(23) - 0.2, "clunk", 0.5); ev(L(23) + 0.2, "error", 0.4); ev(L(24) - 0.2, "pop", 0.5); ev(L(24) + 0.6, "ding", 0.4)

# =========================================================== F  reason 1: imports (lines 25-28)
def scene_months(ctx, t):
    t25, t26, t27, t28, t29 = [L(i) for i in range(25, 30)]
    tm = wt(27, "ten") - 0.2
    drain = P(t, tm, tm + 4.5, lambda x: x)
    ctx.save(); cam(ctx, t, [(t25 - 0.3, 1.0, 960, 540), (t26, 1.0, 960, 560), (tm, 1.04, 960, 580), (t29, 1.0, 960, 560)], wob=0.5)
    dam(ctx, 760, 820, 400, mix(0.88, 0.1, drain) if t > tm else 0.88, t, 1.0, gate=0.3 + 0.6 * P(t, tm - 0.4, tm), inflow=0.5 * (1 - P(t, tm - 0.6, tm)), x_left=60, x_right=1100, fields=False)
    # calendar pages, one per month of imports
    if t > tm - 0.4:
        for k in range(10):
            x = 1200 + (k % 5) * 130; y = 380 + (k // 5) * 200
            lit = 1.0 - P(drain, k / 10, k / 10 + 0.06)
            calendar_page(ctx, x, y, 100, f"MONTH {k + 1}", P(t, tm - 0.3 + 0.05 * k, tm + 0.05 * k), lit=lit)
        odometer(ctx, "10", 1460, 300, 90, A_(AMBER2, 1), P(t, tm, tm + 0.8)); font(ctx, 26, "Black"); text(ctx, "MONTHS OF IMPORTS", 1560, 290, A_(WHITE, P(t, tm + 0.3, tm + 0.7)))
    # ship lane fed by the gate
    if t > t28 - 0.4:
        chip(ctx, "EVEN IF NEW DOLLARS STOP", 520, 300, P(t, wt(28, "stop") - 0.4, wt(28, "stop")), col=CORAL, size=26, tcol=WHITE)
    ctx.restore()
    if t < t26 + 0.3: kwords(ctx, "Why does India need a dam this big?", W / 2, 230, t, t25, 58, WHITE, weight="Black", hi={6, 7}, alpha=1 - P(t, t26 - 0.1, t26 + 0.3))
    reason_bar(ctx, t, P(t, t26 - 0.3, t26 + 0.2) * (1 - P(t, t29 - 0.4, t29)))
    src_tag(ctx, "Source: Reserve Bank of India Governor, policy statement, 5 December 2026", P(t, t27, t27 + 0.6))
ev(L(25) - 0.2, "whoosh", 0.4); ev(wt(26, "first") - 0.2, "pop", 0.6); ev(wt(27, "ten") - 0.6, "gate", 0.6)
for _k in range(10): ev(wt(27, "ten") - 0.3 + 0.05 * _k, "flip", 0.25)
ev(wt(28, "stop") - 0.4, "error", 0.4)

# =========================================================== G  1991 (lines 29-34)
def scene_crisis(ctx, t):
    t29, t30, t31, t32, t33, t34, t35 = [L(i) for i in range(29, 36)]
    ctx.save(); cam(ctx, t, [(t29 - 0.3, 1.08, 960, 540), (t30, 1.0, 960, 540), (t31, 1.0, 960, 540), (t32, 1.12, 700, 600), (t34 - 0.2, 1.12, 700, 600), (t34 + 0.6, 1.0, 960, 540), (t35, 1.0, 960, 540)], wob=0.8)
    lv = mix(0.35, 0.03, P(t, t30, t32 + 0.8, eio))
    dam(ctx, 820, 820, 400, lv, t, 1.0, inflow=0.25 * (1 - P(t, t31, t32)), crack=P(t, t32, t32 + 1.0), x_left=60, x_right=1200, dry=P(t, t32, t33), fields=True)
    # oil price jumps, lenders walk away
    to = wt(31, "Oil") - 0.2
    if t > to:
        q = P(t, to, to + 0.5)
        oil_drum(ctx, 1380, 640, 110, q)
        arrow(ctx, 1460, 640, 1520, 470, P(t, to + 0.2, to + 0.7), CORAL, lw=8, head=24)
        font(ctx, 24, "Black"); text(ctx, "OIL PRICES UP", 1400, 700, A_(WHITE, q), align="center", spacing=2)
        tl = wt(31, "lenders") - 0.2; wq = P(t, tl, tl + 2.4, lambda x: x)
        for k in range(3):
            fx = 1620 + k * 80 + wq * 360; figure(ctx, fx, 700, 40, MUTED, P(t, tl, tl + 0.3) * (1 - P(t, tl + 1.8, tl + 2.4)), prop="case", bob=abs(math.sin(t * 8 + k)) * 6 * (wq > 0))
        font(ctx, 24, "Black"); text(ctx, "LENDERS PULL BACK", 1720, 780, A_(WHITE, P(t, tl, tl + 0.4) * (1 - P(t, t33 - 0.3, t33))), align="center", spacing=2)
    # reserves
    tr = wt(32, "one") - 0.3
    rq = P(t, tr, tr + 0.9)
    if rq > 0:
        odometer(ctx, "1.2", 520, 420, 110, A_(CORAL, 1), rq); font(ctx, 24, "Bold"); text(ctx, "BILLION $, NOT COUNTING GOLD", 520, 466, A_(WHITE, rq), align="center", spacing=2)
        font(ctx, 20, "Bold"); text(ctx, "JUNE 1991", 520, 330, A_(MUTED, rq), align="center", spacing=3)
    tw = wt(33, "few") - 0.2
    if t > tw:
        for k in range(3): calendar_page(ctx, 380 + k * 140, 620, 90, f"WEEK {k + 1}", P(t, tw + 0.1 * k, tw + 0.1 * k + 0.3), lit=1.0)
        chip(ctx, "ONLY A FEW WEEKS OF IMPORTS", 520, 740, P(t, tw + 0.3, tw + 0.7), col=CORAL, size=24, tcol=WHITE)
    ctx.restore()
    yq = P(t, t29 - 0.2, t29 + 0.5, eback)
    ctx.save(); ctx.translate(1560, 300); SC(ctx, clamp(yq, 0, 1.1)); font(ctx, 120, "Black"); text(ctx, "1991", 0, 40, A_(CORAL, 1), align="center"); ctx.restore()
    # gold pledged: bars into a plane (screen space)
    tg = wt(34, "gold") - 0.4
    gq = P(t, tg, tg + 0.4)
    if gq > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.65 * gq); ctx.paint()
        u = P(t, tg + 0.8, tg + 3.0, eio)
        px = mix(1100, 2300, u); py = mix(560, 160, u ** 1.6)
        gold_stack(ctx, mix(640, px, P(t, tg + 0.2, tg + 0.9, eio)), mix(700, py + 30, P(t, tg + 0.2, tg + 0.9, eio)), 64, 6, gq * (1 - P(t, tg + 0.8, tg + 0.9)))
        if u > 0: motion_trail(ctx, lambda x, y, a: plane(ctx, x, y, 150, a, rot=-0.32 * u), mix(1100, 2300, max(0, u - 0.08)), mix(560, 160, max(0, u - 0.08) ** 1.6), px, py, 4, gq)
        else: plane(ctx, px, py, 150, gq, rot=0)
        stamp(ctx, "GOLD PLEDGED", 760, 420, t, tg + 0.5, size=60, col=AMBER, rot=-0.07, sub="JULY 1991, TO BORROW MONEY")
    archive_look(ctx, P(t, t29 - 0.3, t29 + 0.4) * (1 - P(t, t35 - 0.5, t35)), t)
    src_imf(ctx, P(t, t32, t32 + 0.6))
ev(L(29) - 0.3, "projector", 0.4); boom_at(L(29) + 0.1, 0.5, 0.6); ev(wt(31, "Oil") - 0.2, "riser", 0.4); ev(wt(31, "lenders") - 0.2, "steps", 0.4)
ev(wt(32, "one") - 0.3, "drain", 0.5); ev(wt(33, "few") - 0.2, "flip", 0.4); ev(wt(33, "few") + 0.0, "flip", 0.3); ev(wt(33, "few") + 0.2, "flip", 0.3)
for _k in range(6): ev(wt(34, "gold") - 0.2 + _k * 0.08, "clink", 0.3)
ev(wt(34, "gold") + 0.5, "plane", 0.6); ev(wt(34, "gold") + 0.3, "stamp", 0.6)

# =========================================================== H  filling the dam again (lines 35-38)
REFILL = [("1991", 1.19, 35, "After"), ("2000", 37.9, 36, "two"), ("2010", 275.3, 37, "twenty"), ("2026", 631.7, 38, "twenty")]
def scene_refill(ctx, t):
    t35, t36, t39 = L(35), L(36), L(39)
    ts = [wt(li, w0) - 0.2 for _, _, li, w0 in REFILL]
    v = REFILL[0][1]
    for k in range(1, 4):
        v = mix(v, REFILL[k][1], P(t, ts[k], ts[k] + 1.2, eio))
    yr = REFILL[0][0]
    for k in range(4):
        if t >= ts[k]: yr = REFILL[k][0]
    ctx.save(); cam(ctx, t, [(t35 - 0.3, 1.04, 900, 560), (t36, 1.0, 960, 540), (t39, 1.03, 960, 540)], wob=0.5)
    dam(ctx, 760, 820, 460, v / 700, t, 1.0, inflow=0.7, x_left=60, x_right=1060, fields=True, gauge=[(0.2, "140"), (0.4, "280"), (0.6, "420"), (0.8, "560")])
    # bars on the same scale
    bx0 = 1180; base = 820; k_ = 500 / 700
    for k, (y_, val, li, w0) in enumerate(REFILL):
        q = P(t, ts[k], ts[k] + 1.0, eo5)
        x = bx0 + k * 160
        font(ctx, 24, "Bold"); text(ctx, y_, x + 60, base + 40, A_(MUTED if k < 3 else AMBER2, P(t, ts[k] - 0.3, ts[k])), align="center")
        if q <= 0: continue
        h = max(3, val * k_ * q)
        ctx.set_source_rgba(*mixc(SLATE, FCA_C, q)[:3], 1); rrect(ctx, x, base - h, 120, h, 8); ctx.fill()
        lab = ["1.2", "38", "275", "600+"][k]
        font(ctx, 34, "Black"); text(ctx, lab, x + 60, base - h - 18, A_(WHITE, P(t, ts[k] + 0.3, ts[k] + 0.8)), align="center")
    ctx.set_source_rgba(*SLATE[:3], 1); ctx.rectangle(bx0 - 20, base, 680, 3); ctx.fill()
    font(ctx, 22, "Bold"); text(ctx, "BILLION $, NOT COUNTING GOLD", bx0 + 310, 250, A_(MUTED, P(t, t35, t35 + 0.6)), align="center", spacing=3)
    ctx.restore()
    font(ctx, 110, "Black"); text(ctx, yr, 470, 260, A_(AMBER2, P(t, t35, t35 + 0.4)), align="center", shadow=1)
    src_imf(ctx, P(t, t35, t35 + 0.6))
ev(L(35) - 0.2, "rush", 0.5)
for _li, _w in ((36, "two"), (37, "twenty"), (38, "twenty")): ev(wt(_li, _w) - 0.2, "fill", 0.5); ev(wt(_li, _w) - 0.2, "flip", 0.4)

# =========================================================== I  reason 2: calm the rupee (lines 39-44)
def rupee_path(u, calm):
    """an example path of the rupee: a sudden fall, then wild swings, damped by calm 0..1"""
    drop = -160 * P(u, 0.25, 0.42, eio)
    wild = 70 * math.sin(u * 38) * math.exp(-0.5 * max(0, u - 0.3)) * (u > 0.28)
    return drop * (1 - 0.55 * calm) + wild * (1 - 0.8 * calm)

def scene_rupee(ctx, t):
    t39, t40, t41, t42, t43, t44, t45 = [L(i) for i in range(39, 46)]
    tg = wt(42, "opens") - 0.2
    calm = P(t, tg, tg + 1.2)
    ctx.save(); cam(ctx, t, [(t39 - 0.3, 1.0, 960, 540), (t40, 1.06, 1260, 540), (tg - 0.3, 1.06, 1260, 540), (tg + 0.4, 1.0, 960, 540), (t45, 1.02, 960, 540)], wob=0.5)
    dam(ctx, 460, 820, 380, 0.82 - 0.1 * calm, t, 1.0, gate=calm, inflow=0.4, x_left=40, x_right=780, fields=False)
    # chart of the rupee
    x0, x1, y0 = 900, 1780, 470
    ax = P(t, t39, t39 + 0.6)
    panel(ctx, x0 - 40, 260, x1 - x0 + 80, 520, ax, r=24)
    font(ctx, 24, "Bold"); text(ctx, "VALUE OF THE RUPEE", x0, 310, A_(AMBER2, ax), spacing=3)
    u_now = P(t, t40 - 0.2, t44 + 0.8, lambda x: x)
    for calm_, col, dash, a_ in ((0.0, CORAL, True, 0.55 * calm), (calm, WOMC if False else GREEN, False, 1.0)):
        if a_ <= 0 or u_now <= 0: continue
        ctx.set_source_rgba(*col[:3] if calm_ > 0 or a_ < 1 else CORAL[:3], a_); ctx.set_line_width(6 if not dash else 4)
        if dash: ctx.set_dash([12, 10])
        ctx.move_to(x0, y0)
        n = int(200 * u_now)
        for i in range(1, n + 1):
            u = i / 200; ctx.line_to(mix(x0, x1, u), y0 - rupee_path(u, calm_ if not dash else 0) * -1 * -1 + 0)
        ctx.stroke(); ctx.set_dash([])
    if u_now > 0:
        u = u_now; xx = mix(x0, x1, u); yy = y0 - rupee_path(u, calm) * -1 * -1
        glow(ctx, xx, yy, 40, AMBER, 0.5); ctx.set_source_rgba(*AMBER2[:3], 1); ctx.arc(xx, yy, 10, 0, 6.283); ctx.fill()
    ts_ = wt(40, "sell") - 0.2
    chip(ctx, "MANY SELL RUPEES AT ONCE", x0 + 300, 360, P(t, ts_, ts_ + 0.3) * (1 - P(t, tg - 0.3, tg)), col=CORAL, size=24, tcol=WHITE)
    tc = wt(41, "costlier") - 0.2
    chip(ctx, "IMPORTS COST MORE OVERNIGHT", x0 + 440, 720, P(t, tc, tc + 0.3) * (1 - P(t, tg - 0.3, tg)), col=CORAL, size=22, tcol=WHITE)
    # the swap: dollars out, rupees in
    te = wt(43, "sells") - 0.2
    if t > te:
        q = P(t, te, te + 0.4)
        for k in range(4):
            u = (t * 0.7 + k / 4) % 1.0
            dollar_drop(ctx, mix(620, 860, u), 640 - 60 * math.sin(u * math.pi), 14, q)
            rtext(ctx, "₹", mix(860, 620, (u + 0.5) % 1.0), 560 - 40 * math.sin(((u + 0.5) % 1.0) * math.pi), A_(AMBER2, q * 0.9), align="center")
        chip(ctx, "SELLS DOLLARS, BUYS RUPEES", 460, 300, q, size=24)
    tsw = wt(44, "swings") - 0.3
    chip(ctx, "SWINGS SLOWED, NOT STOPPED", x0 + 440, 720, P(t, tsw, tsw + 0.4), col=GREEN, size=24, tcol=WHITE)
    ctx.restore()
    example_tag(ctx, P(t, t40, t40 + 0.5) * (1 - P(t, t45 - 0.4, t45)))
    reason_bar(ctx, t, P(t, t39 - 0.3, t39 + 0.2) * (1 - P(t, t40 - 0.2, t40 + 0.2)))
ev(wt(39, "second") - 0.2, "pop", 0.6); ev(wt(40, "sell") - 0.2, "alarm" if False else "error", 0.4); boom_at(wt(40, "fall") + 0.1, 0.4, 0.5)
ev(wt(42, "opens") - 0.6, "gate", 0.7); ev(wt(43, "sells") - 0.2, "coins", 0.4); ev(wt(44, "swings") - 0.3, "ding", 0.4)

# =========================================================== J  2022 (lines 45-48)
def scene_y22(ctx, t):
    t45, t46, t47, t48, t49 = [L(i) for i in range(45, 50)]
    ctx.save(); cam(ctx, t, [(t45 - 0.3, 1.0, 960, 540), (t46, 1.0, 960, 540), (t47 - 0.2, 1.06, 1100, 560), (t49, 1.06, 1100, 560)], wob=0.5)
    base = 840; k_ = 440 / 640
    ta = wt(46, "August") - 0.2; tb = wt(46, "September") - 0.2
    for k, (lab, v, ts) in enumerate((("AUG 2021", 603.1, ta), ("SEP 2022", 495.2, tb))):
        q = P(t, ts, ts + 0.9, eo5)
        x = 560 + k * 420
        font(ctx, 26, "Bold"); text(ctx, lab, x + 100, base + 44, A_(MUTED, P(t, ts - 0.3, ts)), align="center", spacing=2)
        if q <= 0: continue
        h = v * k_ * q
        ctx.set_source_rgba(*FCA_C[:3], 1); rrect(ctx, x, base - h, 200, h, 10); ctx.fill()
        odometer(ctx, str(int(round(v))), x + 100, base - h - 24, 60, A_(WHITE, 1), q)
    ctx.set_source_rgba(*SLATE[:3], 1); ctx.rectangle(480, base, 860, 3); ctx.fill()
    # the gap
    tg = wt(46, "hundred") - 0.3
    gq = P(t, tg, tg + 0.6, eo5)
    if gq > 0:
        x = 980; ytop = base - 603.1 * k_; ybot = base - 495.2 * k_
        ctx.set_source_rgba(*CORAL[:3], 0.2 * gq); rrect(ctx, x, ytop, 200, ybot - ytop, 8); ctx.fill()
        ctx.set_source_rgba(*CORAL[:3], gq); ctx.set_line_width(4); ctx.set_dash([14, 10]); rrect(ctx, x, ytop, 200, ybot - ytop, 8); ctx.stroke(); ctx.set_dash([])
        ctx.move_to(760, ytop); ctx.line_to(x, ytop); ctx.stroke()
        chip(ctx, "MORE THAN 100 BILLION $ LESS", 1080, ytop - 60, gq, col=CORAL, size=26, tcol=WHITE)
    # two causes
    for k, (lab, sub, li, w0) in enumerate((("SELLING DOLLARS", "to steady the rupee", 47, "selling"), ("VALUE CHANGES", "of the other currencies and bonds it holds", 48, "changes"))):
        tk = wt(li, w0) - 0.3; q = P(t, tk, tk + 0.5, eback)
        if q <= 0: continue
        y = 360 + k * 190
        panel(ctx, 1290, y, 520, 150, clamp(q), r=18, accent=AMBER if k == 0 else IMF_C)
        font(ctx, 30, "Black"); text(ctx, lab, 1320, y + 62, A_(WHITE, clamp(q)), spacing=2)
        font(ctx, 22, "Medium"); text(ctx, sub, 1320, y + 104, A_(MUTED, clamp(q)))
        arrow(ctx, 1190, base - 550 * k_ + k * 40, 1280, y + 75, P(t, tk + 0.2, tk + 0.6), AMBER if k == 0 else IMF_C, lw=4, head=14, curve=0.15)
    ctx.restore()
    yq = P(t, t45 - 0.2, t45 + 0.4)
    ya = P(t, t45 - 0.1, t45 + 0.4, eback) * (1 - P(t, wt(46, "August") - 0.4, wt(46, "August")))
    if ya > 0:
        ctx.save(); ctx.translate(W / 2, 520); SC(ctx, clamp(ya, 0, 1.1)); font(ctx, 200, "Black"); text(ctx, "2022", 0, 70, A_(AMBER2, clamp(ya)), align="center", shadow=1); ctx.restore()
    font(ctx, 26, "Bold"); text(ctx, "RESERVES NOT COUNTING GOLD, BILLION $", 560, 205, A_(MUTED, yq), spacing=3)
    src_imf(ctx, P(t, t46, t46 + 0.6))
ev(L(45) - 0.2, "whoosh", 0.4); ev(wt(46, "August") - 0.2, "rise", 0.5); ev(wt(46, "September") - 0.2, "rise", 0.4); ev(wt(46, "hundred") - 0.3, "drain", 0.5)
boom_at(wt(46, "hundred") + 0.2, 0.3, 0.4); ev(wt(47, "selling") - 0.3, "pop", 0.5); ev(wt(48, "changes") - 0.3, "pop", 0.5)

# =========================================================== K  reason 3: trust (lines 49-51)
def scene_trust(ctx, t):
    t49, t50, t51, t52 = L(49), L(50), L(51), L(52)
    ctx.save(); cam(ctx, t, [(t49 - 0.3, 1.0, 960, 540), (t51, 1.04, 1000, 540), (t52, 1.06, 1000, 540)], wob=0.5)
    dam(ctx, 520, 800, 360, 0.85, t, 1.0, inflow=0.5, x_left=40, x_right=900, fields=True)
    tl = wt(50, "Lenders") - 0.2
    for k in range(4):
        q = P(t, tl + 0.15 * k, tl + 0.15 * k + 0.5)
        x = mix(1900, 1060 + k * 100, P(t, tl + 0.15 * k, tl + 0.15 * k + 1.2, eo5))
        figure(ctx, x, 770, 62, BLUE if k % 2 else AMBER2, q, prop="case", bob=abs(math.sin(t * 7 + k)) * 5 * (1 - P(t, tl + 1.0, tl + 1.4)))
    hq = P(t, wt(50, "safer") - 0.3, wt(50, "safer") + 0.4)
    handshake(ctx, 1300, 480, 110, hq, hq)
    chip(ctx, "FEEL SAFER", 1300, 360, hq, col=GREEN, size=26, tcol=WHITE)
    tc = wt(51, "cheaper") - 0.2
    if t > tc:
        q = P(t, tc, tc + 0.4, eback)
        ctx.save(); ctx.translate(1640, 580); SC(ctx, clamp(q, 0, 1.1)); price_tag(ctx, -110, -60, 220, 120, 1.0, col=AMBER)
        font(ctx, 40, "Black"); text(ctx, "%", 20, 16, A_(INK, 1), align="center"); ctx.restore()
        arrow(ctx, 1800, 520, 1800, 700, P(t, tc + 0.3, tc + 0.8), GREEN, lw=8, head=22)
        chip(ctx, "CHEAPER TO BORROW FROM ABROAD", 1640, 440, P(t, tc + 0.4, tc + 0.8), col=GREEN, size=22, tcol=WHITE)
    ctx.restore()
    reason_bar(ctx, t, P(t, t49 - 0.3, t49 + 0.2) * (1 - P(t, t52 - 0.4, t52)))
ev(wt(49, "third") - 0.2, "pop", 0.6); ev(wt(50, "Lenders") - 0.2, "steps", 0.5); ev(wt(50, "safer") - 0.1, "ding", 0.4); ev(wt(51, "cheaper") - 0.2, "pop", 0.5); ev(wt(51, "cheaper") + 0.3, "whooshdown" if False else "slide", 0.4)

# =========================================================== L  is a bigger dam always better? (lines 52-57)
def scene_cost(ctx, t):
    t52, t53, t54, t55, t56, t57, t58 = [L(i) for i in range(52, 59)]
    ctx.save(); cam(ctx, t, [(t52 - 0.3, 1.0, 960, 540), (t54, 1.0, 960, 540), (t54 + 0.6, 1.08, 1220, 600), (t55 - 0.2, 1.08, 1220, 600), (t55 + 0.5, 1.0, 960, 540), (t58, 1.02, 960, 540)], wob=0.5)
    dry = P(t, wt(54, "fields") - 0.3, wt(54, "fields") + 0.8)
    dam(ctx, 860, 800, 440, 0.95, t, 1.0, inflow=0.4, x_left=60, x_right=1860, dry=dry * 0.8)
    chip(ctx, "WATER HELD BACK", 460, 300, P(t, wt(54, "held") - 0.2, wt(54, "held") + 0.3), col=BLUE, size=24, tcol=WHITE)
    chip(ctx, "FIELDS WAITING TODAY", 1450, 560, P(t, wt(54, "fields") - 0.2, wt(54, "fields") + 0.3) * (1 - P(t, t55 - 0.2, t55)), col=hexc("C9A24A"), size=24, tcol=WHITE)
    ctx.restore()
    # bonds pay little, could earn more
    tl = wt(55, "low") - 0.3
    q = P(t, t55 - 0.2, t55 + 0.4)
    if q > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.6 * q); ctx.paint()
        panel(ctx, 380, 300, 520, 440, q, r=24, accent=FCA_C)
        bond(ctx, 640, 470, 300, 170, q, label="SAFE BOND")
        lq = P(t, tl, tl + 0.5)
        font(ctx, 30, "Black"); text(ctx, "LOW INTEREST", 640, 660, A_(AMBER2, lq), align="center", spacing=2)
        meter(ctx, 480, 690, 320, 0.18 * lq, lq, col=AMBER)
        te = wt(56, "more") - 0.3; eq = P(t, te, te + 0.5, eback)
        if eq > 0:
            panel(ctx, 1020, 300, 520, 440, clamp(eq), r=24, accent=GREEN)
            factory(ctx, 1280, 560, 90, clamp(eq), t, smoke=1.0, lit=0.6)
            font(ctx, 30, "Black"); text(ctx, "INVESTED ELSEWHERE", 1280, 660, A_(WHITE, clamp(eq)), align="center", spacing=2)
            meter(ctx, 1120, 690, 320, 0.6 * clamp(eq), clamp(eq), col=GREEN)
            chip(ctx, "COULD EARN MORE", 1280, 270, clamp(eq), col=GREEN, size=24, tcol=WHITE)
            example_tag(ctx, clamp(eq))
    tq = wt(57, "decide") - 0.3
    if t > tq:
        a = P(t, tq, tq + 0.4)
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.75 * a); ctx.paint()
        kwords(ctx, "How big should the dam be?", W / 2, 470, t, tq, 80, WHITE, weight="Black", hi={1})
        for k, (lab, col) in enumerate((("SAFETY", BLUE), ("COST", AMBER))):
            chip(ctx, lab, W / 2 - 220 + 440 * k, 600, P(t, tq + 0.5 + 0.15 * k, tq + 0.9 + 0.15 * k), col=col, size=30, tcol=WHITE)
    if t < t53 + 0.6:
        kwords(ctx, "Is a bigger dam always better?", W / 2, 250, t, t52, 60, WHITE, weight="Black", hi={2}, alpha=1 - P(t, t54 - 0.2, t54 + 0.2))
        stamp(ctx, "NOT ALWAYS", W / 2, 320, t, t53, size=50, col=CORAL, rot=-0.05) if t < t54 else None
ev(L(52) - 0.2, "whoosh", 0.4); ev(L(53), "stamp", 0.6); ev(wt(54, "fields") - 0.3, "wind", 0.4); ev(L(55) - 0.2, "slide", 0.4)
ev(wt(55, "low") - 0.3, "error", 0.3); ev(wt(56, "more") - 0.3, "pop", 0.5); ev(wt(57, "decide") - 0.3, "riser", 0.4)

# =========================================================== M  other countries, honest scale (lines 58-59)
CMP = [("CHINA", "cn", 3482, (58, "China")), ("JAPAN", "jp", 1065, (58, "Japan")), ("INDIA", "in", 632, (59, "India's"))]
def scene_compare(ctx, t):
    t58, t59, t60 = L(58), L(59), L(60)
    pull = P(t, wt(58, "China") - 0.3, wt(58, "China") + 1.6, eio)
    ctx.save(); cam(ctx, t, [(t58 - 0.3, 1.5, 1480, 700), (wt(58, "China") - 0.3, 1.5, 1480, 700), (wt(58, "China") + 1.6, 1.0, 960, 540), (t60, 1.02, 960, 540)], wob=0.4)
    base = 790; k_ = 470 / 3500
    for k, (nm, code, v, (li, w0)) in enumerate(CMP):
        x = [300, 940, 1400][k]; w_ = 300
        ts = wt(li, w0) - 0.3 if k < 2 else t58 - 0.3
        q = P(t, ts, ts + 1.0, eo5)
        h = v * k_ * q
        g = cairo.LinearGradient(0, base - h, 0, base)
        g.add_color_stop_rgba(0, *mixc(RES, WHITE, 0.15)[:3], 1); g.add_color_stop_rgba(1, *RES2[:3], 1)
        ctx.set_source(g); rrect(ctx, x, base - h, w_, h, 12); ctx.fill()
        ctx.set_source_rgba(*(AMBER if code == "in" else SLATE)[:3], 1); ctx.set_line_width(4); rrect(ctx, x, base - h, w_, h, 12); ctx.stroke()
        flag_circle(ctx, code, x + w_ / 2, base + 50, 26, P(t, ts, ts + 0.4))
        font(ctx, 26, "Black"); text(ctx, nm, x + w_ / 2, base + 108, A_(WHITE, P(t, ts, ts + 0.4)), align="center", spacing=3)
        lab = {"cn": "3.5 TRILLION $", "jp": "1.1 TRILLION $", "in": "0.6 TRILLION $"}[code]
        font(ctx, 30, "Black"); text(ctx, lab, x + w_ / 2, base - h - 24, A_(WHITE, P(t, ts + 0.4, ts + 0.9)), align="center")
    tg = wt(59, "generation") - 0.4
    if t > tg:
        q = P(t, tg, tg + 0.5, eback)
        chip(ctx, "IN 1991: ABOUT 1 BILLION $", 1550, 590, clamp(q), col=CORAL, size=24, tcol=WHITE)
    ctx.restore()
    font(ctx, 24, "Bold"); text(ctx, "RESERVES NOT COUNTING GOLD, SAME SCALE (2026)", W / 2, 220, A_(MUTED, P(t, t58, t58 + 0.6)), align="center", spacing=3)
    src_tag(ctx, "Source: IMF via FRED, reserves excluding gold, latest months of 2026", P(t, t58, t58 + 0.6))
ev(L(58) - 0.3, "whoosh", 0.4); ev(wt(58, "China") - 0.3, "rise", 0.6); boom_at(wt(58, "China") + 0.8, 0.3, 0.4); ev(wt(58, "Japan") - 0.3, "rise", 0.5)
ev(wt(59, "generation") - 0.4, "pop", 0.5)

# =========================================================== N  recap (lines 60-64)
def scene_recap(ctx, t):
    t60, t61, t62, t63, t64, t65 = [L(i) for i in range(60, 66)]
    ctx.save(); cam(ctx, t, [(t60 - 0.3, 1.0, 960, 540), (t64 + 1.0, 1.04, 960, 540)], wob=0.5)
    if t < t61: kwords(ctx, "Let us put it together", W / 2, 540, t, t60, 84, WHITE, weight="Black", alpha=1 - P(t, t61 - 0.3, t61))
    cards = [(t61, "SAVINGS IN OTHER", "COUNTRIES' MONEY"), (t62, "ABOUT 700 BILLION $,", "MOSTLY SAFE BONDS"), (t63, "IMPORTS, THE RUPEE,", "TRUST"), (t64, "SAFE SAVINGS", "EARN LITTLE")]
    for k, (tc, l1, l2) in enumerate(cards):
        q = P(t, tc - 0.2, tc + 0.4, eback)
        if q <= 0: continue
        x = 120 + k * 430; y = 330
        ctx.save(); ctx.translate(x + 195, y + 230); SC(ctx, clamp(q, 0, 1.08)); ctx.translate(-(x + 195), -(y + 230))
        hot = tc <= t < (cards[k + 1][0] if k < 3 else t65)
        panel(ctx, x, y, 390, 460, 1.0, accent=AMBER if hot else SLATE)
        cx = x + 195
        if k == 0:
            for j, s_ in enumerate(("$", "€", "¥")):
                dollar_drop(ctx, cx - 100 + j * 100, y + 200, 44, 1.0)
        elif k == 1:
            ctx.save(); ctx.rectangle(x + 20, y + 60, 350, 260); ctx.clip()
            dam(ctx, cx + 60, y + 300, 200, 0.85, t, 1.0, layers=LAYERS, inflow=0.2, x_left=x + 20, x_right=x + 370, fields=False, drops=False)
            ctx.restore()
        elif k == 2:
            for j, (ic, col) in enumerate(((None, BLUE), (None, AMBER2), (None, GREEN))):
                chip(ctx, ["10 MONTHS", "STEADIER", "SAFER"][j], cx, y + 120 + j * 70, 1.0, col=col, size=24, tcol=WHITE)
        else:
            bond(ctx, cx, y + 190, 240, 140, 1.0, label="SAFE BOND")
        font(ctx, 26, "Black"); text(ctx, l1, cx, y + 380, A_(WHITE, 1.0), align="center"); text(ctx, l2, cx, y + 416, A_(AMBER2, 1.0), align="center")
        ctx.restore()
    ctx.restore()
ev(L(60) - 0.2, "whoosh", 0.4)
for _i in (61, 62, 63, 64): ev(L(_i) - 0.2, "pop", 0.6)

# =========================================================== O  take-away (lines 65-67)
def scene_take(ctx, t):
    t65, t66, t67 = L(65), L(66), L(67)
    ctx.save(); cam(ctx, t, [(t65 - 0.5, 1.0, 960, 540), (t67, 1.03, 960, 540), (LE(67) + 1, 1.06, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t65 - 0.3, t65 + 0.3)), align="center", spacing=6)
    a = P(t, t66 - 0.2, t66 + 0.4)
    font(ctx, 26, "Bold"); text(ctx, "WHEN YOU HEAR", W / 2, 330, A_(MUTED, a), align="center", spacing=4)
    kwords(ctx, "\"India's forex reserves went up or down\"", W / 2, 400, t, t66, 50, WHITE, weight="ExtraBold")
    for k, (q_, w0, x) in enumerate((("How many months of imports?", "months", 560), ("Did the Reserve Bank open the gates?", "gates", 1360))):
        tk = wt(67, w0) - 0.8
        p = P(t, tk, tk + 0.5, eback)
        if p <= 0: continue
        panel(ctx, x - 340, 480, 680, 320, clamp(p), r=24, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"ASK {k + 1}", x, 530, A_(AMBER2, clamp(p)), align="center", spacing=4)
        font(ctx, 34, "Black"); text(ctx, q_, x, 590, A_(WHITE, clamp(p)), align="center")
        if k == 0:
            for j in range(10): calendar_page(ctx, x - 270 + j * 60, 720, 46, "", clamp(p) * P(t, tk + 0.3 + 0.05 * j, tk + 0.5 + 0.05 * j))
        else:
            ctx.save(); ctx.rectangle(x - 320, 620, 640, 170); ctx.clip()
            dam(ctx, x - 40, 780, 120, 0.8, t, clamp(p), gate=P(t, tk + 0.8, tk + 1.4), inflow=0.2, x_left=x - 320, x_right=x + 320, fields=False, drops=False)
            ctx.restore()
    ctx.restore()
ev(L(65) - 0.3, "riser", 0.4); ev(L(66), "pop", 0.4); ev(wt(67, "months") - 0.8, "pop", 0.5); ev(wt(67, "gates") - 0.8, "pop", 0.5); ev(wt(67, "gates") + 0.2, "gate", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(67) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Reserve Bank of India; IMF International Financial Statistics via FRED. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(67) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(67) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.3, scene_name, "focus", 0.7), (L(6) - 0.3, scene_problem, "wipe", 0.55),
    (L(11) - 0.3, scene_river, "flood", 0.9), (L(16) - 0.3, scene_inside, "zoom", 0.45),
    (L(25) - 0.3, scene_months, "whip", 0.34), (L(29) - 0.3, scene_crisis, "dip", 0.7),
    (L(35) - 0.3, scene_refill, "flood", 0.9), (L(39) - 0.3, scene_rupee, "iris", 0.6),
    (L(45) - 0.3, scene_y22, "cut", 0.18), (L(49) - 0.3, scene_trust, "shutter", 0.8),
    (L(52) - 0.3, scene_cost, "doors", 0.7), (L(58) - 0.3, scene_compare, "focus", 0.7),
    (L(60) - 0.3, scene_recap, "fade", 0.6), (L(65) - 0.5, scene_take, "flood", 0.9),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The name"), (L(6), "Paying for imports"), (L(11), "The dam"), (L(16), "What is inside"),
            (L(25), "Reason 1: imports"), (L(29), "1991"), (L(35), "Filling the dam"), (L(39), "Reason 2: the rupee"), (L(45), "2022"),
            (L(49), "Reason 3: trust"), (L(52), "The cost"), (L(58), "Other countries"), (L(60), "Recap"), (L(65), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(67) + 0.5, DUR + 1)]
QSPAN = [(L(16), L(25)), (L(25), L(52)), (L(52), L(60))]
QLAB = ("WHAT IS INSIDE", "WHY SO MUCH", "WHAT IT COSTS")
TRACK_END = L(60)
TRACK_HIDE = [(L(29) - 0.3, L(35)), (L(57) + 0.2, L(58))]
LEAKS = [L(11) - 0.2, L(35) - 0.3, L(52) - 0.3, L(65) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(60), L(60) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = []
for _li, _w in ((0, "seven"), (17, "six"), (18, "five"), (20, "ninety"), (27, "ten"), (32, "one"), (46, "August"), (46, "September")):
    _tk.append(wt(_li, _w))
AUD = dict(drops=[wt(1, "June"), wt(17, "six"), L(29), wt(58, "China")],
           progB=[(L(29), L(39))], progC=L(60), intro=L(2),
           beat=[(L(6) + 0.4, L(10) - 0.5), (L(16) + 0.3, L(17) - 0.4), (L(39) + 0.4, L(42) - 0.6), (L(45) + 0.2, L(49) - 0.4), (L(49) + 0.3, L(52) - 0.4)],
           bass0=L(3) + 0.4, take=L(65),
           arp=[(L(3) + 0.4, L(11) - 0.6), (L(11) + 0.6, L(29) - 0.6), (L(35), L(52) - 0.8), (L(52), L(65) - 1.2), (LE(67) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(61) + 0.2], outro=LE(67) + 0.9)
