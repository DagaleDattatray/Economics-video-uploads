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
from obj7 import light_leak, figure, paint_blur, bus
from obj18 import SCy
from obj41 import village_land
from obj23 import godown, godown_row, jute_sack, grain_stream, grain_heap, bowl, ration_shop
from obj43 import *
SRC_P = "Source: Agriculture Ministry, via PIB (26 Nov 2026)"
SRC_X = "Commerce Ministry data, as reported (PTI, 23 Apr 2026)"
SRC_A = "Source: APEDA market dashboard, April 2026 (USDA data)"
SRC_F = "Source: APEDA market dashboard, April 2026 (FAO prices)"
SRC_B = "Export ban and its end: government orders, as reported"
SRC_W = "Food agencies, as reported"
GOOD = hexc("7BD389")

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
def label(ctx, s, x, y, a, size=28, col=WHITE, sp=3, align="center"):
    if a <= 0: return
    font(ctx, size, "Black"); text(ctx, s, x, y, A_(col, a), align=align, spacing=sp)
def ground(ctx, y, a=1.0, col=hexc("1A2640")):
    if a <= 0: return
    g = cairo.LinearGradient(0, y, 0, H)
    g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *col[:3], 0)
    ctx.set_source(g); ctx.rectangle(-300, y, W + 600, H - y + 300); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.rectangle(-300, y, W + 600, 2); ctx.fill()
def group(ctx):
    ctx.push_group()
def ungroup(ctx, a):
    ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(a))
def odo(ctx, s, x, y, size, col, p, a=1.0, align="center"):
    if a <= 0 or p <= 0: return
    if a >= 0.999: odometer(ctx, s, x, y, size, col, p, align=align); return
    group(ctx); odometer(ctx, s, x, y, size, col, p, align=align); ungroup(ctx, a)
def unit_grid(ctx, x, y, cell, n_hi, p, col_lo, col_hi, a=1.0, gap=6, lit=1.0):
    if a <= 0: return
    for k in range(100):
        r, c = divmod(k, 10)
        q = clamp((p * 120 - k) / 20)
        if q <= 0: continue
        col = mixc(col_lo, col_hi, clamp(lit * 1.4 - k / 140)) if k < n_hi else col_lo
        sz = cell * mix(0.4, 1.0, eo3(q))
        cx_ = x + c * (cell + gap) + cell / 2; cy_ = y + r * (cell + gap) + cell / 2
        ctx.set_source_rgba(*col[:3], a * q); rrect(ctx, cx_ - sz / 2, cy_ - sz / 2, sz, sz, cell * 0.18); ctx.fill()

LIN = lambda x: x
BLUE = hexc("5AA9E6")
RED = hexc("E8625D")
SEPIA = hexc("C8A878")
NB = hexc("F2EEE3")      # ordinary white rice
BAS = hexc("E9DDB8")     # basmati


def stage(ctx, a=1.0, floor=0, grid=0.0, warm=0.06):
    """dark kitchen stage with a warm glow from above"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("0F1D36")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, -100, 50, W / 2, 200, 1200)
    sp.add_color_stop_rgba(0, *AMBER[:3], warm * a); sp.add_color_stop_rgba(1, *AMBER[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if grid > 0:
        ctx.set_source_rgba(*BLUE[:3], 0.05 * grid * a); ctx.set_line_width(1)
        for x in range(-400, W + 400, 60): ctx.new_path(); ctx.move_to(x, -400); ctx.line_to(x, H + 400); ctx.stroke()
        for y in range(-400, H + 400, 60): ctx.new_path(); ctx.move_to(-400, y); ctx.line_to(W + 400, y); ctx.stroke()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def coin(ctx, x, y, r, a=1.0, sym="$"):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*mixc(AMBER, hexc("6B4A10"), 0.35)[:3], a); ctx.arc(x, y + r * 0.12, r, 0, 6.283); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    font(ctx, int(r * 1.1), "Black"); rtext(ctx, sym, x, y + r * 0.38, A_(INK, 0.75 * a), align="center")


def bar(ctx, x, base, w, h, col, a=1.0, dash=False):
    if a <= 0 or h <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, base - h, w, h, min(14, h / 2)); ctx.fill()


# the serving counter (B, F, take-away)
CT = 700                                     # counter top y
POTS = ((560, "INDIA", "in", 1.0), (1000, "VIETNAM", "vn", 0.5), (1230, "THAILAND", "th", 0.48), (1440, "PAKISTAN", "pk", 0.4),
        (1620, "USA", "us", 0.36), (1790, "OTHERS", None, 0.38))
def counter_scene(ctx, t, a=1.0, lid=0.0, queue_long=0.0, show_pots=1.0, small_a=1.0, ladle_p=0.0, n_lad=0, tags=0.0, plates_rice=0.6, notice=0.0, wait=0.0, price=0.0):
    if a <= 0: return
    group(ctx)
    stage(ctx, 1.0, 0, grid=0.0, warm=0.1)
    # back wall tiles
    ctx.set_source_rgba(1, 1, 1, 0.03)
    for x in range(0, W, 90):
        for y in range(80, CT, 90): ctx.new_path(); rrect(ctx, x + 4, y + 4, 82, 82, 6); ctx.fill()
    # queue of diners in front of the counter (seen from behind the counter, they face us)
    cols = (hexc("5B8DEF"), hexc("F0656A"), hexc("3CC8B4"), hexc("D9B24A"), hexc("9B7BE0"), hexc("E07FB0"))
    counter_top(ctx, 140, W - 40, CT, 1.0, depth=110)
    for k, (x, lab, fl, s) in enumerate(POTS):
        big = k == 0
        q = clamp(show_pots * 7 - k) if not big else clamp(show_pots * 3)
        al = q * (1.0 if big else small_a)
        if al <= 0: continue
        rice_pot(ctx, x, CT, 190 * s if not big else 190, al, t + k, lid=(lid if big else 0.0), label=lab, fill=0.9, lsize=(34 if big else 20), flag=fl)
        if big and price > 0:
            pass
    # ladles: n_lad drawn above the pots that serve them (4 India, 6 others)
    if n_lad > 0:
        spots = [(560 - 120 + 80 * j, CT - 260) for j in range(4)] + [(1000, CT - 150), (1230, CT - 150), (1440, CT - 140), (1620, CT - 140), (1790, CT - 140), (1880, CT - 140)]
        for j in range(n_lad):
            q = clamp(ladle_p * 10 - j) * ((1 - lid) if j < 4 else 1.0)
            if q <= 0: continue
            x, y = spots[j]
            ladle(ctx, x, y - 30 * (1 - eo3(q)), 46 if j < 4 else 34, q, ang=-0.4, full=1.0)
    ctx.restore() if False else None
    ungroup(ctx, a)


def queue(ctx, t, x0, base, n, gap, s, a=1.0, rice=0.6, wait=0.0, notice=0.0, flags=None, shrink=0.0):
    """a line of people holding out plates, the front at x0, the line running right"""
    cols = (hexc("5B8DEF"), hexc("F0656A"), hexc("3CC8B4"), hexc("D9B24A"), hexc("9B7BE0"), hexc("E07FB0"))
    for k in range(n - 1, -1, -1):
        x = x0 + k * gap
        sc = s * (1 - shrink * k / max(1, n))
        diner(ctx, x, base, sc, cols[k % 6], a, rice, t, k * 0.7, flag=(flags[k % len(flags)] if flags else None), wait=wait)
        if notice > 0:
            font(ctx, int(sc * 0.5), "Black"); text(ctx, "!", x, base - sc * 2.55 - 6 * math.sin(t * 9 + k), A_(RED, notice * a), align="center")


# =========================================================== A  hook (0-2)
def scene_hook(ctx, t):
    t0, t1, t2 = L(0), L(1), L(2)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 600), (W_(0, "four") + 0.6, 1.04, 960, 560), (t1 + 0.2, 1.0, 960, 540),
                             (LE(1), 1.03, 960, 540), (t2, 1.0, 960, 540), (LE(2) + 0.5, 1.03, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 0, grid=0.8)
    a1 = 1 - P(t, t1 - 0.3, t1 + 0.2)
    if a1 > 0:
        group(ctx); ground(ctx, 830, 1.0)
        four = P(t, W_(0, "four") - 0.2, W_(0, "four") + 0.4)
        for k in range(10):
            r, c = divmod(k, 5)
            x = 560 + c * 200 + (60 if r == 0 else 0); y = 830 - (1 - r) * 0 - r * 0
            base = 830 if r == 1 else 830 - 210
            x = 560 + c * 200 + (100 if r == 0 else 0)
            q = P(t, t0 - 0.1 + k * 0.07, t0 + 0.3 + k * 0.07, eback)
            if q <= 0: continue
            ind = k < 4
            ctx.save(); ctx.translate(x, base); SC(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -base)
            sack(ctx, x, base, 170, 1.0, col=mixc(hexc("D8CDB2"), AMBER, 0.85 * four) if ind else hexc("6C7A93"),
                 label=("INDIA" if ind and four > 0.5 else None), flag=("in" if ind and four > 0.3 else None))
            ctx.restore()
        odo(ctx, "4 IN EVERY 10", 960, 330, 84, AMBER2, P(t, W_(0, "four") - 0.1, W_(0, "ten") + 0.4))
        label(ctx, "BAGS OF RICE SOLD BETWEEN COUNTRIES", 960, 400, P(t, t0 + 0.2, t0 + 0.7), 28, MUTED, 3)
        ungroup(ctx, a1)
    a2 = P(t, t1 - 0.2, t1 + 0.3) * (1 - P(t, t2 - 0.3, t2))
    if a2 > 0:
        group(ctx); ground(ctx, 840, 1.0)
        for k, (x, v, lab, fl, tt) in enumerate(((560, 23.0, "INDIA", "in", t1), (960, 8.0, "VIETNAM", "vn", W_(1, "vietnam")), (1360, 7.5, "THAILAND", "th", W_(1, "thailand")))):
            p = P(t, tt - 0.3, tt + 0.6)
            h = v * 19 * eo3(p)
            bar(ctx, x, 840, 220, h, AMBER if k == 0 else hexc("5B6E91"), 1.0)
            if p > 0: flag43(ctx, fl, x, 840 - h - 60, 34, clamp(p * 2))
            label(ctx, lab, x, 890, p, 30, WHITE, 3)
        chip(ctx, "ABOUT A THIRD AS MUCH, EACH", 1160, 520, P(t, W_(1, "third") - 0.3, W_(1, "third")), col=AMBER, size=32, fill=0.95, tcol=INK)
        label(ctx, "RICE EXPORTS, 2026 ESTIMATES", 960, 290, P(t, t1, t1 + 0.4), 28, MUTED, 3)
        ungroup(ctx, a2)
    a3 = P(t, t2 - 0.3, t2 + 0.2)
    if a3 > 0:
        group(ctx)
        old = 1 - P(t, W_(2, "how") - 0.4, W_(2, "how"))
        # 1960s: a grain ship coming in, sepia tint
        water(ctx, 760, t, 1.0)
        sx = mix(-500, 300, P(t, t2 - 0.3, W_(2, "shipped") + 0.6, eo3))
        ship(ctx, sx, 770, 1.0, 1.0, stack=[])
        for k in range(14):
            sack(ctx, sx + 80 + (k % 7) * 66, 710 - (k // 7) * 60, 70, 1.0, col=hexc("D8C8A0"))
        font(ctx, 30, "Black"); text(ctx, "GRAIN FROM ABROAD", sx + 330, 650 - 90, A_(INK, 0.0))
        chip(ctx, "1960s: INDIA IMPORTED GRAIN", 960, 300, P(t, W_(2, "nineteen") - 0.2, W_(2, "nineteen") + 0.2) * old, col=SEPIA, size=36, fill=0.95, tcol=INK)
        ctx.set_source_rgba(*SEPIA[:3], 0.22 * old); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
        # now: the big pot
        na = 1 - old
        if na > 0:
            dim(ctx, na)
            rice_pot(ctx, 960, 760, 220, na, t, label="INDIA", flag="in", lsize=40)
            label(ctx, "THE WORLD'S BIGGEST RICE SELLER", 960, 300, P(t, W_(2, "biggest") - 0.3, W_(2, "biggest")), 34, AMBER2, 3)
            ld = P(t, W_(2, "stops") - 0.3, W_(2, "stops") + 0.4, eback)
            if ld > 0:
                rice_pot(ctx, 960, 760, 220, na * ld, t, lid=clamp(ld), steam_a=0)
        ungroup(ctx, a3)
    ctx.restore()
    qchips(ctx, t, [("HOW DID IT BECOME THE BIGGEST?", W_(2, "how")), ("WHAT IF IT STOPS SELLING?", W_(2, "what") - 0.1)], 960, a=P(t, t2, t2 + 0.3))
    src_tag(ctx, SRC_A, P(t, t1, t1 + 0.4) * (1 - P(t, t2 - 0.3, t2)))
ev(0.2, "riser", 0.25)
for _k in range(10): ev(L(0) - 0.1 + _k * 0.07, "sackdrop", 0.25)
ev(W_(0, "four") - 0.2, "tick", 0.3)
for _w in ("vietnam", "thailand"): ev(W_(1, _w) - 0.3, "rise", 0.3)
ev(L(1) - 0.3, "rise", 0.35); ev(W_(1, "third") - 0.3, "pop", 0.35)
ev(L(2) - 0.2, "shiphorn", 0.4); ev(W_(2, "how") - 0.3, "whoosh", 0.3)
ev(W_(2, "stops") - 0.1, "lidclank", 0.55); SHAKE.append((W_(2, "stops") + 0.2, 0.45))


# =========================================================== B  the serving counter (3-8)
def scene_counter(ctx, t):
    T = {i: L(i) for i in range(3, 9)}
    ctx.save(); cam(ctx, t, [(T[3] - 0.6, 1.12, 960, 520), (LE(3), 1.0, 960, 540), (T[5] - 0.2, 1.0, 960, 540),
                             (W_(5, "india") + 0.3, 1.14, 640, 560), (LE(5), 1.14, 660, 560), (T[6] + 0.4, 1.06, 1250, 560),
                             (LE(6), 1.06, 1280, 560), (T[7], 1.0, 960, 540), (W_(7, "lid") + 0.4, 1.08, 820, 560), (T[8], 1.0, 960, 540), (LE(8) + 0.4, 1.02, 960, 540)], wob=0.35)
    lid = P(t, W_(7, "closed") - 0.3, W_(7, "closed") + 0.1, eio) * (1 - P(t, T[8] + 0.2, T[8] + 1.0))
    counter_scene(ctx, t, 1.0, lid=lid, show_pots=P(t, T[3], T[3] + 1.0) if t < T[5] else 1.0,
                  small_a=1.0, ladle_p=P(t, W_(4, "ten") - 0.2, W_(4, "served") + 0.4, LIN) if t < T[5] else 1.0, n_lad=10)
    # India's four ladles glow
    g = P(t, W_(5, "four") - 0.3, W_(5, "four") + 0.3) * (1 - P(t, T[6], T[6] + 0.5))
    if g > 0: glow(ctx, 600, CT - 280, 260, AMBER, 0.35 * g)
    # the queue in front (lower part of the frame)
    queue(ctx, t, 200, 985, 12, 150, 66, 1.0, rice=0.0 if t < T[4] else 0.6 * P(t, T[4], T[5]),
          notice=P(t, W_(7, "every") - 0.2, W_(7, "every") + 0.3), wait=lid)
    ctx.restore()
    chip(ctx, "EVERY BUYER COMES WITH A PLATE", 960, 190, win(t, W_(3, "every"), T[4] - 0.1), col=WHITE, size=32, fill=0.92, tcol=INK)
    chip(ctx, "10 LADLES OF RICE", 960, 190, win(t, W_(4, "ten"), T[5] - 0.1), col=AMBER2, size=34, fill=0.95, tcol=INK)
    chip(ctx, "4 OF 10 FROM INDIA'S POT", 960, 190, win(t, W_(5, "four"), T[6] - 0.1), col=AMBER, size=34, fill=0.95, tcol=INK)
    chip(ctx, "6 FROM MANY SMALLER POTS", 960, 190, win(t, W_(6, "six"), T[7] - 0.1), col=hexc("8FA6CC"), size=34, fill=0.95, tcol=INK)
    chip(ctx, "ONE LID, EVERY PLATE NOTICES", 960, 190, win(t, W_(7, "notices") - 0.2, T[8] + 0.2), col=RED, size=34, fill=0.95, tcol=INK)
    example_tag(ctx, P(t, T[3], T[3] + 0.4))
ev(L(3) - 0.1, "plates", 0.4)
for _k in range(10): ev(W_(4, "ten") - 0.2 + _k * 0.1, "ladle", 0.22)
ev(W_(5, "four") - 0.3, "chime", 0.3); ev(W_(6, "six") - 0.3, "pop", 0.3)
ev(W_(7, "closed") - 0.1, "lidclank", 0.6); SHAKE.append((W_(7, "closed") + 0.05, 0.5))
ev(W_(7, "every") - 0.2, "murmur", 0.4)
ev(L(8) + 0.3, "lidlift", 0.4)


# =========================================================== C  three questions (9-10)
def scene_q(ctx, t):
    t9, t10 = L(9), L(10)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.04, 960, 540), (LE(10) + 0.4, 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.6)
    headline(ctx, "So, three questions", 300, t, t9, 64, WHITE, hi={2})
    items = (("How does India grow so much rice?", "grow", W_(10, "how")), ("How much does it sell abroad?", "sell", W_(10, "how", 1)),
             ("What happened when it closed the lid?", "lid", W_(10, "what")))
    for k, (s, kind, tt) in enumerate(items):
        q = P(t, tt - 0.3, tt + 0.2, eback)
        if q <= 0: continue
        x = 440 + k * 520; y = 640
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.12)); ctx.translate(-x, -y)
        panel(ctx, x - 230, y - 200, 460, 400, 1.0, r=26, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"QUESTION {k + 1}", x, y - 150, A_(AMBER2, 1), align="center", spacing=5)
        if kind == "grow":
            for j in range(4): paddy(ctx, x - 90 + j * 60, y + 70, 110, 1.0, t, ripe=0.7)
        elif kind == "sell":
            sack(ctx, x - 50, y + 70, 110, 1.0, col=AMBER, flag="in"); sack(ctx, x + 60, y + 70, 100, 1.0, col=hexc("D8CDB2"))
        else:
            rice_pot(ctx, x, y + 70, 95, 1.0, t, lid=0.5 + 0.5 * math.sin(t * 2) ** 2, steam_a=0)
        font(ctx, 28, "Black"); lines_in(ctx, s, x, y + 120, 400, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(9) - 0.1, "whoosh", 0.3)
for _w, _n in (("how", 0), ("how", 1), ("what", 0)): ev(W_(10, _w, _n) - 0.3, "pop", 0.45)


# =========================================================== D  how India grows so much (11-18)
def scene_grow(ctx, t):
    T = {i: L(i) for i in range(11, 19)}
    ctx.save(); cam(ctx, t, [(T[11] - 0.6, 1.04, 960, 560), (T[12], 1.0, 960, 560), (LE(12), 1.03, 960, 560),
                             (T[14], 1.0, 960, 560), (LE(14), 1.02, 960, 560), (T[15], 1.0, 960, 560), (W_(15, "stores") + 0.4, 1.04, 1100, 580),
                             (T[16], 1.0, 960, 560), (LE(16), 1.02, 960, 560), (T[17], 1.0, 960, 560), (LE(18) + 0.4, 1.04, 1060, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    q_heading(ctx, t, T[11], T[12], 1, "How India grows so much rice")
    # 12-13: record harvest bars
    a = win(t, T[12], T[14])
    if a > 0:
        group(ctx); ground(ctx, 840, 1.0)
        pr = P(t, W_(12, "one") - 0.3, W_(12, "million") + 0.5)
        p0 = P(t, T[13] - 0.3, W_(13, "before") + 0.3)
        bar(ctx, 1260, 840, 240, 150.2 * 3.2 * eo3(p0), hexc("5B6E91"), 1.0)
        bar(ctx, 660, 840, 240, 155.2 * 3.2 * eo3(pr), AMBER, 1.0)
        odo(ctx, "155", 660, 840 - 155.2 * 3.2 - 60, 72, AMBER2, pr)
        label(ctx, "MILLION TONNES", 660, 840 - 155.2 * 3.2 - 22, pr, 24, AMBER2, 3)
        label(ctx, "2025-26, A RECORD", 660, 890, pr, 28, WHITE, 3)
        odo(ctx, "150", 1260, 840 - 150.2 * 3.2 - 60, 64, WHITE, p0, a=p0)
        label(ctx, "MILLION TONNES", 1260, 840 - 150.2 * 3.2 - 22, p0, 24, MUTED, 3)
        label(ctx, "2024-25", 1260, 890, p0, 28, MUTED, 3)
        chip(ctx, "+5 MILLION TONNES", 960, 470, P(t, W_(13, "five") - 0.3, W_(13, "five")), col=GOOD, size=34, fill=0.95, tcol=INK)
        # rice grains rain into the record bar
        if pr > 0 and pr < 1:
            for k in range(24):
                ph = (t * 1.6 + k / 24) % 1
                grain(ctx, 560 + (k * 37) % 200, 300 + ph * (540 - 155.2 * 3.2 * eo3(pr)), 16, 6, k, 0.9 * (1 - ph * 0.3))
        ungroup(ctx, a)
    # 14: twice a year, monsoon and dry season
    a = win(t, T[14], T[15])
    if a > 0:
        group(ctx); ground(ctx, 820, 1.0)
        tw = P(t, W_(14, "twice") - 0.3, W_(14, "twice") + 0.3)
        # season ring
        cx, cy, R = 960, 470, 170
        ctx.set_source_rgba(*SLATE[:3], 0.5); ctx.set_line_width(36); ctx.new_path(); ctx.arc(cx, cy, R, 0, 6.283); ctx.stroke()
        pm = P(t, W_(14, "monsoon") - 0.3, W_(14, "monsoon") + 0.6)
        pd = P(t, W_(14, "dry") - 0.3, W_(14, "dry") + 0.6)
        ctx.set_line_width(36)
        if pm > 0: ctx.set_source_rgba(*BLUE[:3], 1); ctx.new_path(); ctx.arc(cx, cy, R, -1.57, -1.57 + 3.0 * pm); ctx.stroke()
        if pd > 0: ctx.set_source_rgba(*AMBER[:3], 1); ctx.new_path(); ctx.arc(cx, cy, R, 1.65, 1.65 + 3.0 * pd); ctx.stroke()
        font(ctx, 34, "Black"); text(ctx, "ONE YEAR", cx, cy + 12, A_(WHITE, tw), align="center", spacing=3)
        label(ctx, "MONSOON CROP", cx + 330, cy - 60, pm, 28, BLUE, 3); label(ctx, "DRY SEASON CROP", cx - 330, cy + 60, pd, 28, AMBER2, 3)
        paddy_field(ctx, 1100, 1780, 820, 120, 1.0, t, ripe=0.0, water=pm, rows=2, grow=0.3 + 0.7 * pm)
        paddy_field(ctx, 160, 820, 820, 120, 1.0, t, ripe=0.8, water=0.0, rows=2, grow=0.2 + 0.8 * pd)
        if pm > 0: rain(ctx, t, 0.5 * pm * (1 - pd), 1060, 1800, 0, 800)
        label(ctx, "GROWN IN MANY STATES", 960, 900, P(t, W_(14, "many") - 0.3, W_(14, "many")) * (1 - tw * 0.0), 26, MUTED, 3)
        ungroup(ctx, a)
    # 15-16: the government buys and stores
    a = win(t, T[15], T[17])
    if a > 0:
        group(ctx); ground(ctx, 820, 1.0)
        fa = P(t, T[15], T[15] + 0.4)
        for k in range(3): figure(ctx, 260 + k * 110, 820, 60, hexc("6DBA4E") if k % 2 else hexc("D9B24A"), fa, female=(k == 1))
        for k in range(5):
            ph = clamp((t - W_(15, "buys") - k * 0.35) / 1.6)
            if 0 < ph < 1:
                jute_sack(ctx, mix(430, 1150, eio(ph)), 820 - 120 * math.sin(math.pi * ph), 60, 1.0)
        godown(ctx, 1320, 820, 520, P(t, T[15] + 0.2, T[15] + 0.7), label="GOVERNMENT STORES", fill=0.5 + 0.4 * P(t, W_(15, "stores"), T[17]))
        chip(ctx, "BOUGHT AT A GUARANTEED PRICE", 760, 330, P(t, W_(15, "guaranteed") - 0.3, W_(15, "guaranteed")) * (1 - P(t, T[16] - 0.3, T[16])), col=AMBER, size=30, fill=0.95, tcol=INK)
        f1 = P(t, W_(16, "free") - 0.3, W_(16, "free"))
        if f1 > 0:
            bowl(ctx, 720, 560, 120, f1, fill=0.8, col=RICEW)
            label(ctx, "FREE GRAIN SCHEME", 720, 620, f1, 26, GOOD, 3)
        f2 = P(t, W_(16, "protect") - 0.3, W_(16, "protect"))
        if f2 > 0:
            ctx.new_path(); umbrella(ctx, 300, 470, 0.5, f2, f2, col=BLUE)
            label(ctx, "A BAD YEAR", 300, 620, f2, 26, BLUE, 3)
            if t > W_(16, "bad") - 0.2: rain(ctx, t, 0.6 * P(t, W_(16, "bad") - 0.2, W_(16, "bad") + 0.3), 180, 440, 280, 640)
        ungroup(ctx, a)
    # 17-18: stores full, rice to spare goes to a ship
    a = P(t, T[17] - 0.3, T[17])
    if a > 0:
        group(ctx); ground(ctx, 820, 1.0)
        full = P(t, W_(17, "full") - 0.4, W_(17, "full") + 0.2)
        godown_row(ctx, 260, 1040, 820, 3, 250, 1.0, 1.0)
        chip(ctx, "STORES FULL", 650, 560, full, col=RED, size=32, fill=0.95, tcol=INK)
        sp = P(t, W_(17, "spare") - 0.3, W_(17, "spare") + 0.6)
        grain_heap(ctx, 1200, 820, 300 * sp + 1, 130 * sp + 1, sp, col=RICEW)
        label(ctx, "RICE TO SPARE", 1200, 870, sp, 28, AMBER2, 3)
        wa = P(t, W_(18, "sells") - 0.5, W_(18, "sells"))
        if wa > 0:
            water(ctx, 830, t, wa)
            sx = mix(1900, 1350, P(t, W_(18, "sells") - 0.5, W_(18, "world") + 0.4, eo3))
            ship(ctx, sx, 860, 0.7, wa, stack=[])
            for k in range(8): sack(ctx, sx + 50 + (k % 4) * 60, 812 - (k // 4) * 52, 64, wa, col=AMBER if k % 3 == 0 else hexc("D8CDB2"))
            label(ctx, "SOLD TO THE WORLD", 1560, 560, P(t, W_(18, "world") - 0.3, W_(18, "world")), 32, AMBER2, 3)
        ungroup(ctx, a)
    ctx.restore()
    src_tag(ctx, SRC_P, win(t, T[12], T[14]))
for _w in ("one", "five"): pass
ev(W_(12, "one") - 0.3, "tick", 0.35); ev(W_(12, "record") - 0.2, "rise", 0.35); ev(W_(12, "one") + 0.2, "ricepour", 0.35)
ev(W_(13, "five") - 0.3, "pop", 0.35)
ev(W_(14, "monsoon") - 0.3, "rainloop", 0.35); ev(W_(14, "dry") - 0.3, "leaf", 0.3); ev(W_(14, "twice") - 0.3, "chime", 0.25)
for _k in range(5): ev(W_(15, "buys") + _k * 0.35 + 1.4, "sackdrop", 0.25)
ev(W_(15, "guaranteed") - 0.3, "pop", 0.3); ev(W_(16, "free") - 0.3, "pop", 0.3); ev(W_(16, "protect") - 0.3, "whoosh", 0.25)
ev(W_(17, "full") - 0.3, "inkstamp", 0.4); ev(W_(17, "spare") - 0.2, "ricepour", 0.35)
ev(W_(18, "sells") - 0.5, "shiphorn", 0.35)


# =========================================================== E  how much India sells abroad (19-29)
def scene_sell(ctx, t):
    T = {i: L(i) for i in range(19, 30)}
    ctx.save(); cam(ctx, t, [(T[19] - 0.6, 1.04, 960, 560), (T[20], 1.0, 960, 560), (LE(21), 1.03, 960, 560),
                             (T[22], 1.0, 960, 560), (LE(22), 1.02, 960, 560), (T[23], 1.0, 960, 560), (LE(25), 1.02, 960, 560),
                             (T[26], 1.0, 960, 560), (LE(27), 1.03, 960, 560), (T[28], 1.0, 960, 560), (LE(28), 1.03, 960, 580),
                             (T[29], 1.0, 960, 560), (LE(29) + 0.4, 1.03, 960, 560)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.4)
    q_heading(ctx, t, T[19], T[20], 2, "How much India sells abroad")
    # 20-21: a world map with routes from India; tonnes, dollars, countries
    a = win(t, T[20], T[22])
    if a > 0:
        group(ctx)
        world_map(ctx, {"356": 1.0}, 0.9, 160, 230, 1600)
        ix, iy = proj(78, 22, 160, 230, 1600)
        dests = ((45, 25), (50, 30), (55, 24), (30, 0), (10, 8), (38, 9), (-5, 14), (100, 14), (115, -2), (121, 15), (-75, 40), (8, 50), (25, -28), (90, 23), (44, 33), (35, 32))
        pr = P(t, W_(20, "abroad") - 0.6, LE(21), LIN)
        for k, (lo, la) in enumerate(dests):
            q = clamp(pr * len(dests) * 1.2 - k)
            if q <= 0: continue
            dx, dy = proj(lo, la, 160, 230, 1600)
            mx_, my_ = (ix + dx) / 2, min(iy, dy) - 80
            ctx.set_source_rgba(*AMBER2[:3], 0.7); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(ix, iy)
            u = eo3(q); ctx.curve_to(ix + (mx_ - ix) * u, iy + (my_ - iy) * u, mx_ + (dx - mx_) * u * 0.5, my_ + (dy - my_) * u * 0.5, ix + (dx - ix) * u, iy + (dy - iy) * u); ctx.stroke()
            if q >= 1: ctx.new_path(); ctx.arc(dx, dy, 7, 0, 6.283); ctx.fill()
        panel(ctx, 1240, 640, 520, 300, P(t, T[20] - 0.2, T[20] + 0.3), r=22, accent=AMBER)
        odo(ctx, "20 MILLION TONNES", 1500, 720, 46, AMBER2, P(t, W_(20, "twenty") - 0.2, W_(20, "million") + 0.3))
        odo(ctx, "$12.5 BILLION", 1500, 800, 46, GOOD, P(t, W_(21, "twelve") - 0.2, W_(21, "billion") + 0.3))
        odo(ctx, "170+ COUNTRIES", 1500, 880, 46, WHITE, P(t, W_(21, "one") - 0.2, W_(21, "countries") + 0.3))
        label(ctx, "RICE SOLD ABROAD, 2024-25", 1500, 920, P(t, T[20], T[20] + 0.4), 22, MUTED, 3)
        ungroup(ctx, a)
    # 22: 13 of 100
    a = win(t, T[22], T[23])
    if a > 0:
        group(ctx)
        unit_grid(ctx, 340, 330, 44, 13, P(t, T[22] - 0.1, W_(22, "thirteen") + 0.2, LIN), hexc("33476B"), AMBER, lit=P(t, W_(22, "thirteen") - 0.3, W_(22, "percent")))
        odo(ctx, "ABOUT 13%", 1260, 480, 96, AMBER2, P(t, W_(22, "thirteen") - 0.2, W_(22, "percent") + 0.3))
        label(ctx, "OF THE HARVEST WAS SOLD ABROAD", 1260, 550, P(t, W_(22, "thirteen"), W_(22, "thirteen") + 0.4), 28, WHITE, 3)
        hm = P(t, W_(22, "most") - 0.3, W_(22, "home") + 0.2)
        if hm > 0:
            plate(ctx, 1260, 720, 110, hm, rice=1.0)
            label(ctx, "MOST IS EATEN AT HOME", 1260, 830, hm, 30, GOOD, 3)
        ungroup(ctx, a)
    # 23-27: two kinds of rice, two prices
    a = win(t, T[23], T[28])
    if a > 0:
        group(ctx); ground(ctx, 860, 1.0)
        bp_ = P(t, W_(24, "basmati") - 0.3, W_(24, "basmati") + 0.4)
        np_ = P(t, W_(25, "ordinary") - 0.3, W_(25, "ordinary") + 0.4)
        # two steel plates wait for the two kinds
        pa_ = P(t, T[23] - 0.1, T[23] + 0.5, eback) * (1 - P(t, T[26] - 0.3, T[26]))
        for k, (px, q_) in enumerate(((470, bp_), (1450, np_))):
            plate(ctx, px, 560, 230, pa_ * (0.9 - 0.4 * q_), 0.0, 0.3)
            font(ctx, 90, "Black"); text(ctx, "?", px, 540, A_(MUTED, pa_ * (1 - q_)), align="center")
        chip(ctx, "TWO KINDS", 960, 470, P(t, W_(23, "two") - 0.3, W_(23, "two")) * (1 - P(t, W_(24, "basmati") - 0.3, W_(24, "basmati"))), col=AMBER, size=32, fill=0.95, tcol=INK)
        # big grains
        if bp_ > 0:
            for k in range(7):
                grain(ctx, 470 + (k - 3) * 52, 470 + (k % 2) * 30, 190 * eo3(bp_), 26, 1.35 + 0.08 * (k - 3), bp_, BAS)
            label(ctx, "BASMATI", 470, 330, bp_, 40, AMBER2, 4)
            label(ctx, "LONG, FRAGRANT", 470, 380, P(t, W_(24, "long") - 0.3, W_(24, "long")), 24, WHITE, 3)
            chip(ctx, "MUCH OF IT TO THE MIDDLE EAST", 470, 640, P(t, W_(24, "middle") - 0.3, W_(24, "middle")) * (1 - P(t, T[26] - 0.3, T[26])), col=AMBER, size=26, fill=0.95, tcol=INK)
        if np_ > 0:
            for k in range(9):
                grain(ctx, 1450 + (k % 3 - 1) * 70, 450 + (k // 3) * 50, 90 * eo3(np_), 34, 0.3 * (k - 4), np_, NB)
            label(ctx, "ORDINARY WHITE RICE", 1450, 330, np_, 40, WHITE, 4)
            label(ctx, "CHEAPER, FEEDS MANY COUNTRIES", 1450, 380, P(t, W_(25, "cheaper") - 0.3, W_(25, "cheaper")), 24, WHITE, 3)
            chip(ctx, "ASIA AND AFRICA", 1450, 640, P(t, W_(25, "asia") - 0.3, W_(25, "asia")) * (1 - P(t, T[26] - 0.3, T[26])), col=GOOD, size=26, fill=0.95, tcol=INK)
        # price tags as bars
        p1 = P(t, W_(26, "thousand") - 0.3, W_(26, "thousand") + 0.6)
        p2 = P(t, W_(27, "three") - 0.3, W_(27, "forty") + 0.4)
        if p1 > 0:
            bar(ctx, 470, 860, 220, 1050 * 0.18 * eo3(p1), AMBER, 1.0)
            odo(ctx, "$1,050", 470, 860 - 1050 * 0.18 * eo3(p1) - 24, 52, AMBER2, p1)
        if p2 > 0:
            bar(ctx, 1450, 860, 220, 342 * 0.18 * eo3(p2), hexc("8FA6CC"), 1.0)
            odo(ctx, "$340", 1450, 860 - 342 * 0.18 * eo3(p2) - 24, 52, WHITE, p2)
        label(ctx, "PRICE OF ONE TONNE, APRIL 2026", 960, 910, P(t, W_(26, "april") - 0.3, W_(26, "april")), 26, MUTED, 3)
        chip(ctx, "LESS THAN A THIRD", 1450, 660, P(t, W_(27, "third") - 0.3, W_(27, "third")), col=RED, size=30, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    # 28: war disrupts shipments to the Gulf, value falls
    a = win(t, T[28], T[29])
    if a > 0:
        group(ctx)
        water(ctx, 700, t, 1.0)
        sx = 300 + 500 * P(t, T[28] - 0.2, W_(28, "disrupted"), eo3)
        stop = P(t, W_(28, "disrupted") - 0.2, W_(28, "disrupted") + 0.2)
        ship(ctx, sx, 740, 0.6, 1.0, stack=[])
        for k in range(6): sack(ctx, sx + 40 + (k % 3) * 60, 704 - (k // 3) * 50, 60, 1.0, col=BAS)
        # warning band across the route
        if stop > 0:
            ctx.set_source_rgba(*RED[:3], 0.85 * stop); ctx.new_path(); ctx.rectangle(1320, 520, 30, 300); ctx.fill()
            warn_tri(ctx, 1335, 470, 70, AMBER, stop, fillc=AMBER)
        label(ctx, "TO THE GULF", 1600, 650, P(t, W_(28, "gulf") - 0.3, W_(28, "gulf")), 30, WHITE, 3)
        fp = P(t, W_(28, "fell") - 0.3, W_(28, "eleven") + 0.4)
        odo(ctx, "-7.5%", 700, 330, 90, RED, P(t, W_(28, "seven") - 0.3, W_(28, "seven") + 0.4))
        odo(ctx, "$11.5 BILLION", 1250, 330, 64, WHITE, P(t, W_(28, "eleven") - 0.2, W_(28, "eleven") + 0.5))
        label(ctx, "VALUE OF RICE EXPORTS, 2025-26", 960, 410, fp, 26, MUTED, 3)
        ungroup(ctx, a)
    # 29: 40% of world trade
    a = P(t, T[29] - 0.3, T[29])
    if a > 0:
        group(ctx)
        pp = P(t, W_(29, "forty") - 0.3, W_(29, "forty") + 0.8)
        pb = P(t, T[29] - 0.1, T[29] + 1.2)
        ctx.save(); ctx.set_line_width(90); ctx.set_source_rgba(*SLATE[:3], 0.55); ctx.new_path(); ctx.arc(760, 590, 220, -math.pi / 2, -math.pi / 2 + 6.283 * eo3(pb)); ctx.stroke()
        if pp > 0: ctx.set_source_rgba(*AMBER[:3], 1); ctx.new_path(); ctx.arc(760, 590, 220, -math.pi / 2, -math.pi / 2 + 6.283 * 0.40 * eo3(pp)); ctx.stroke()
        ctx.restore()
        label(ctx, "ALL RICE TRADED IN THE WORLD", 760, 920, pb * (1 - pp), 26, MUTED, 3)
        flag43(ctx, "in", 760, 590, 70, pp)
        odo(ctx, "ABOUT 40%", 1340, 560, 100, AMBER2, P(t, W_(29, "forty") - 0.2, W_(29, "forty") + 0.5))
        label(ctx, "OF ALL RICE TRADED IN THE WORLD", 1340, 630, P(t, W_(29, "traded") - 0.3, W_(29, "traded")), 28, WHITE, 3)
        label(ctx, "INDIA'S SHARE", 760, 880, pp, 28, MUTED, 3)
        ungroup(ctx, a)
    ctx.restore()
    src_tag(ctx, SRC_X, win(t, T[20], T[22]) + win(t, T[28], T[29]))
    src_tag(ctx, SRC_F, win(t, T[26], T[28]))
    src_tag(ctx, SRC_A, P(t, T[29], T[29] + 0.4))
ev(W_(20, "abroad") - 0.5, "shiphorn", 0.3)
for _w, _n in (("twenty", 0), ("twelve", 0), ("one", 0)): ev(W_(20 if _w == "twenty" else 21, _w, _n) - 0.2, "tick", 0.3)
ev(W_(22, "thirteen") - 0.3, "pop", 0.3); ev(W_(22, "home") - 0.3, "plates", 0.3)
ev(W_(24, "basmati") - 0.3, "ricepour", 0.3); ev(W_(25, "ordinary") - 0.3, "ricepour", 0.3)
ev(W_(26, "thousand") - 0.3, "rise", 0.35); ev(W_(27, "three") - 0.3, "rise", 0.3); ev(W_(27, "third") - 0.3, "pop", 0.3)
ev(W_(28, "disrupted") - 0.2, "impact", 0.45); SHAKE.append((W_(28, "disrupted"), 0.35)); ev(W_(28, "seven") - 0.3, "fall", 0.35)
ev(W_(29, "forty") - 0.3, "rise", 0.35); ev(W_(29, "forty"), "chime", 0.3)


# =========================================================== F  closing the lid (30-41)
def scene_lid(ctx, t):
    T = {i: L(i) for i in range(30, 42)}
    ctx.save(); cam(ctx, t, [(T[30] - 0.6, 1.04, 960, 560), (T[31], 1.0, 960, 560), (W_(31, "stopped") + 0.4, 1.06, 760, 580),
                             (T[32], 1.0, 960, 560), (LE(32), 1.04, 1040, 600), (T[33], 1.0, 960, 560), (LE(34), 1.03, 960, 560),
                             (T[35], 1.0, 960, 560), (LE(36), 1.04, 800, 580), (T[37], 1.0, 960, 560), (LE(39), 1.02, 960, 560),
                             (T[40], 1.0, 960, 560), (LE(41) + 0.4, 1.04, 960, 600)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.4)
    q_heading(ctx, t, T[30], T[31], 3, "What happened when India closed the lid")
    # 31-32 and 35-36: the counter again; the lid closes, the queue lengthens, then the lid lifts
    a = win(t, T[31], T[33]) + win(t, T[35], T[37])
    if a > 0:
        closed = P(t, W_(31, "stopped") - 0.3, W_(31, "stopped") + 0.1, eio)
        if t > T[35]: closed = 1 - P(t, W_(35, "lifted") - 0.3, W_(35, "lifted") + 0.3, eio)
        longq = P(t, W_(32, "queue") - 0.3, W_(32, "longer") + 0.6) if t < T[33] else (1 - P(t, W_(36, "picked") - 0.3, W_(36, "picked") + 0.6))
        group(ctx)
        counter_scene(ctx, t, 1.0, lid=closed, show_pots=1.0, small_a=1.0, n_lad=0)
        # queues: a short line at India, a long one at the others
        nq = int(4 + 8 * longq)
        queue(ctx, t, 1000, 980, nq, 95, 50, 1.0, rice=0.0, wait=longq, shrink=0.2)
        queue(ctx, t, 440, 980, max(1, int(4 * (1 - closed)) + 1), 95, 50, 1.0 - 0.6 * closed, rice=0.5)
        if t < T[33]:
            stamp(ctx, "WHITE RICE EXPORTS STOPPED", 560, 300, t, W_(31, "stopped") - 0.05, 46, RED)
            label(ctx, "JULY 2023", 560, 380, P(t, W_(31, "july") - 0.3, W_(31, "july")), 30, WHITE, 3)
            chip(ctx, "TO KEEP PRICES IN CHECK AT HOME", 1320, 300, P(t, W_(31, "prices") - 0.3, W_(31, "prices")) * (1 - P(t, T[32] - 0.2, T[32] + 0.2)), col=GOOD, size=28, fill=0.95, tcol=INK)
            chip(ctx, "THE QUEUE GROWS LONGER", 1320, 300, P(t, W_(32, "longer") - 0.3, W_(32, "longer")), col=RED, size=30, fill=0.95, tcol=INK)
        else:
            label(ctx, "SEPTEMBER 2024", 560, 300, P(t, W_(35, "september") - 0.3, W_(35, "september")) * (1 - P(t, T[36] - 0.2, T[36])), 34, WHITE, 3)
            chip(ctx, "BAN LIFTED, WITH A MINIMUM PRICE", 560, 380, P(t, W_(35, "lifted") - 0.3, W_(35, "lifted")) * (1 - P(t, T[36] - 0.2, T[36])), col=GOOD, size=28, fill=0.95, tcol=INK)
            label(ctx, "OCTOBER 2024", 560, 300, P(t, W_(36, "october") - 0.3, W_(36, "october")), 34, WHITE, 3)
            chip(ctx, "MINIMUM PRICE REMOVED", 560, 380, P(t, W_(36, "removed") - 0.3, W_(36, "removed")), col=GOOD, size=28, fill=0.95, tcol=INK)
            chip(ctx, "STORES FULL AFTER GOOD HARVESTS", 1320, 300, P(t, W_(35, "stores") - 0.3, W_(35, "stores")) * (1 - P(t, T[36] - 0.2, T[36])), col=AMBER, size=28, fill=0.95, tcol=INK)
            chip(ctx, "EXPORTS PICKED UP AGAIN", 1320, 300, P(t, W_(36, "picked") - 0.3, W_(36, "picked")), col=AMBER, size=28, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    # 33-34: world prices rise; plates far away cost more
    a = win(t, T[33], T[35])
    if a > 0:
        group(ctx); ground(ctx, 860, 1.0)
        x0, y0, w, h = 300, 330, 900, 420
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x0, y0 + h); ctx.line_to(x0 + w, y0 + h); ctx.stroke()
        pts = [(0, 0.25), (0.15, 0.28), (0.3, 0.32), (0.45, 0.45), (0.6, 0.62), (0.75, 0.78), (0.9, 0.9), (1.0, 0.92)]
        price_line(ctx, x0, y0, w, h, pts, P(t, W_(33, "prices") - 0.3, W_(33, "highest") + 0.4, LIN), 1.0, RED, 7)
        label(ctx, "WORLD RICE PRICES", x0 + w / 2, y0 + h + 50, P(t, T[33], T[33] + 0.4), 28, MUTED, 3)
        chip(ctx, "HIGHEST IN ABOUT 15 YEARS", x0 + w - 120, y0 - 20, P(t, W_(33, "highest") - 0.3, W_(33, "highest")), col=RED, size=30, fill=0.95, tcol=INK)
        pa = P(t, W_(34, "pay") - 0.4, W_(34, "pay"))
        if pa > 0:
            for k in range(3):
                x = 1400 + k * 150
                plate(ctx, x, 600, 60, pa, rice=0.8)
                price_tag(ctx, x - 50, 660 - 30 * P(t, W_(34, "more") - 0.2 + k * 0.1, W_(34, "more") + 0.2 + k * 0.1, eback), 100, 56, pa, col=RED)
            label(ctx, "MORE FOR EVERY PLATE", 1550, 800, P(t, W_(34, "more") - 0.3, W_(34, "more")), 30, RED, 3)
        ungroup(ctx, a)
    # 37-39: the hard choice: two roads
    a = win(t, T[37], T[40])
    if a > 0:
        group(ctx); ground(ctx, 860, 1.0)
        headline(ctx, "A hard choice", 300, t, T[37], 66, WHITE, hi={1}, a=1.0)
        pl = P(t, T[38] - 0.3, T[38] + 0.2, eback)
        pr = P(t, T[39] - 0.3, T[39] + 0.2, eback)
        wq = P(t, W_(37, "choice") - 0.3, W_(37, "choice") + 0.2) * (1 - pl)
        if wq > 0:
            sack(ctx, 960, 800, 220, wq, col=hexc("D8CDB2"), flag="in")
            for sd, col_ in ((-1, AMBER), (1, GOOD)):
                ctx.set_source_rgba(*col_[:3], wq); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
                ctx.move_to(960 + sd * 150, 640); ctx.curve_to(960 + sd * 260, 560, 960 + sd * 360, 560, 960 + sd * 440, 600); ctx.stroke()
                ctx.new_path(); ctx.move_to(960 + sd * 440, 600); ctx.line_to(960 + sd * 405, 575); ctx.line_to(960 + sd * 410, 625); ctx.close_path(); ctx.fill()
            chip(ctx, "WHERE SHOULD THE RICE GO?", 960, 460, wq, col=AMBER, size=30, fill=0.95, tcol=INK)
        if pl > 0:
            ctx.save(); ctx.translate(560, 620); SC(ctx, clamp(pl, 0, 1.1)); ctx.translate(-560, -620)
            panel(ctx, 300, 440, 520, 380, 1.0, r=24, accent=AMBER)
            label(ctx, "SELL ABROAD", 560, 500, 1.0, 32, AMBER2, 4)
            ship(ctx, 420, 650, 0.38, 1.0, stack=[])
            coin(ctx, 680, 600, 30, P(t, W_(38, "dollars") - 0.3, W_(38, "dollars"), eback))
            label(ctx, "EARNS DOLLARS", 560, 740, P(t, W_(38, "dollars") - 0.3, W_(38, "dollars")), 24, WHITE, 3)
            label(ctx, "BETTER PRICE FOR FARMERS", 560, 785, P(t, W_(38, "farmers") - 0.3, W_(38, "farmers")), 24, GOOD, 3)
            ctx.restore()
        if pr > 0:
            ctx.save(); ctx.translate(1360, 620); SC(ctx, clamp(pr, 0, 1.1)); ctx.translate(-1360, -620)
            panel(ctx, 1100, 440, 520, 380, 1.0, r=24, accent=GOOD)
            label(ctx, "KEEP AT HOME", 1360, 500, 1.0, 32, GOOD, 4)
            plate(ctx, 1300, 640, 60, 1.0, rice=1.0); plate(ctx, 1430, 650, 50, 1.0, rice=1.0)
            label(ctx, "LOWER PRICES AT HOME", 1360, 760, P(t, W_(39, "lower") - 0.3, W_(39, "lower")), 24, WHITE, 3)
            ctx.restore()
        if t > T[38] + 0.3:
            font(ctx, 60, "Black"); text(ctx, "OR", 960, 660, A_(MUTED, P(t, T[38] + 0.3, T[38] + 0.7)), align="center")
        ungroup(ctx, a)
    # 40-41: the water inside the rice
    a = P(t, T[40] - 0.3, T[40])
    if a > 0:
        group(ctx); ground(ctx, 640, 1.0)
        lv = 0.75 - 0.45 * P(t, W_(40, "pumped"), LE(41), LIN)
        g_ = cairo.LinearGradient(0, 640, 0, 970); g_.add_color_stop_rgba(0, *hexc("5A3E26")[:3], 1); g_.add_color_stop_rgba(1, *hexc("2E2016")[:3], 1)
        ctx.new_path(); ctx.rectangle(160, 640, 1140, 330); ctx.set_source(g_); ctx.fill()
        wy_ = 640 + 330 * (1 - lv * 0.85)
        ctx.new_path(); ctx.rectangle(160, wy_, 1140, 970 - wy_); ctx.set_source_rgba(*WATER_C[:3], 0.55); ctx.fill()
        label(ctx, "WATER UNDER THE GROUND", 1040, wy_ + 40, P(t, W_(40, "pumped") - 0.3, W_(40, "pumped")), 22, WHITE, 3)
        tubewell(ctx, 560, 640, 90, 1.0, t, flow=P(t, W_(40, "pumped") - 0.3, W_(40, "pumped") + 0.3), depth=330, level=0.75 - 0.45 * P(t, W_(40, "pumped"), LE(41), LIN))
        paddy_field(ctx, 720, 1280, 640, 120, 1.0, t, ripe=0.2, water=P(t, W_(40, "water") - 0.3, W_(40, "water")), rows=2)
        label(ctx, "PUNJAB", 560, 330, P(t, W_(40, "punjab") - 0.3, W_(40, "punjab")), 34, WHITE, 4)
        label(ctx, "WATER PUMPED FROM UNDER THE GROUND", 560, 380, P(t, W_(40, "pumped") - 0.3, W_(40, "pumped")), 24, BLUE, 3)
        sw = P(t, W_(41, "selling") - 0.4, W_(41, "selling") + 0.3)
        sack(ctx, 1520, 760, 230, P(t, W_(41, "sells") - 0.4, W_(41, "sells")), col=hexc("D8CDB2"), flag="in")
        if sw > 0:
            water_drop(ctx, 1520, 610, 46 * eback(sw), sw)
            chip(ctx, "SELLING RICE = SELLING WATER", 1520, 330, sw, col=BLUE, size=32, fill=0.95, tcol=INK)
        ungroup(ctx, a)
    ctx.restore()
    src_tag(ctx, SRC_B, win(t, T[31], T[33]) + win(t, T[35], T[37]))
    src_tag(ctx, SRC_W, win(t, T[33], T[35]))
ev(W_(31, "stopped") - 0.05, "lidclank", 0.6); SHAKE.append((W_(31, "stopped") + 0.1, 0.5)); ev(W_(31, "stopped") + 0.05, "inkstamp", 0.4)
ev(W_(32, "queue") - 0.2, "murmur", 0.45); ev(W_(32, "longer") - 0.3, "steps", 0.35)
ev(W_(33, "prices") - 0.3, "rise", 0.4); ev(W_(33, "highest") - 0.3, "impact", 0.4)
for _k in range(3): ev(W_(34, "more") - 0.2 + _k * 0.1, "pop", 0.25)
ev(W_(35, "lifted") - 0.3, "lidlift", 0.55); ev(W_(36, "removed") - 0.3, "pop", 0.3); ev(W_(36, "picked") - 0.3, "ladle", 0.3)
ev(L(37) - 0.2, "whoosh", 0.3); ev(L(38) - 0.3, "pop", 0.35); ev(L(39) - 0.3, "pop", 0.35)
ev(W_(40, "pumped") - 0.3, "pump", 0.45); ev(W_(41, "selling") - 0.3, "plop", 0.45)


# =========================================================== G  recap (42-45)
def scene_recap(ctx, t):
    t42, t43 = L(42), L(43)
    ctx.save(); cam(ctx, t, [(t42 - 0.4, 1.04, 960, 560), (t43, 1.0, 960, 540), (LE(45) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0, grid=0.5)
    headline(ctx, "Let us put it together", 300, t, t42 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t43 - 0.3, t43))
    cards = (("A RECORD HARVEST", "About 155 million tonnes in 2025-26, mostly eaten at home", 43),
             ("THE BIGGEST SELLER", "About 40% of the rice traded in the world", 44),
             ("THE LID, 2023 TO 2024", "The ban raised prices for buyers far away, until it was lifted", 45))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 480 + k * 480; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 210, y - 270, 420, 520, 1.0, r=26, accent=AMBER)
        if k == 0:
            for j in range(4): paddy(ctx, x - 100 + j * 66, y - 20, 120, 1.0, t, ripe=0.8)
        elif k == 1:
            donut(ctx, x, y - 90, 80, 0.4, 1.0, 1.0, col=AMBER, base=SLATE, lw=34); flag43(ctx, "in", x, y - 90, 30, 1.0)
        else:
            rice_pot(ctx, x, y - 10, 90, 1.0, t, lid=1.0, steam_a=0)
        font(ctx, 28, "Black"); lines_in(ctx, big, x, y + 90, 360, 34, A_(AMBER2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 160, 360, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(42) - 0.3, "riser", 0.35)
for _l in (43, 44, 45): ev(L(_l) - 0.3, "stack", 0.5)


# =========================================================== H  take-away (46-47)
def scene_take(ctx, t):
    t46, t47 = L(46), L(47)
    ha = P(t, t46 - 0.1, t46 + 0.3) * (1 - P(t, t47 - 0.4, t47))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t46 - 0.5, 1.0, 960, 540), (t47, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0, grid=0.5)
        headline(ctx, "One thing to take with you", 540, t, t46, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t47 - 0.2, t47 + 0.4)
    if pa > 0:
        lid = P(t, W_(47, "lid") - 0.3, W_(47, "lid") + 0.1, eio)
        ctx.save(); cam(ctx, t, [(t47 - 0.2, 1.12, 620, 600), (W_(47, "lid") + 0.4, 1.12, 620, 600), (W_(47, "far") - 0.2, 1.0, 960, 560),
                                 (W_(47, "trade") + 0.2, 1.0, 960, 560), (LE(47) + 1.0, 1.04, 960, 560)], wob=0.3)
        group(ctx)
        counter_scene(ctx, t, 1.0, lid=lid, show_pots=1.0, n_lad=0)
        far = P(t, W_(47, "far") - 0.4, W_(47, "far") + 0.3)
        queue(ctx, t, 1000, 980, 10, 95, 50, 1.0, rice=0.4, wait=lid, shrink=0.35)
        if far > 0:
            for k in range(4):
                x = 1150 + k * 190
                price_tag(ctx, x - 45, 820 - 40 * P(t, W_(47, "far") - 0.2 + k * 0.12, W_(47, "far") + 0.2 + k * 0.12, eback), 90, 50, far, col=RED)
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "THE PRICE CHANGES ON PLATES FAR AWAY", 960, 250, P(t, W_(47, "price") - 0.3, W_(47, "price")) * (1 - P(t, W_(47, "trade") - 0.3, W_(47, "trade"))), col=RED, size=32, fill=0.95, tcol=INK)
        chip(ctx, "ONE COUNTRY'S CHOICE IS NEVER ONLY ITS OWN", 960, 250, P(t, W_(47, "trade") - 0.3, W_(47, "trade")), col=AMBER, size=32, fill=0.95, tcol=INK)
ev(L(46) - 0.3, "riser", 0.4); ev(W_(47, "lid") - 0.05, "lidclank", 0.5); SHAKE.append((W_(47, "lid") + 0.1, 0.35))
ev(W_(47, "far") - 0.2, "murmur", 0.35); ev(W_(47, "trade") - 0.3, "chime", 0.35)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(47) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Agriculture Ministry via PIB, APEDA (USDA and FAO data), and news reports. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(47) + 0.8, "chime", 0.5)


# =========================================================== edit plan
EXIT_T = LE(47) + 0.7
OUT_T = EXIT_T
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.6, scene_counter, "winnow", 1.0), (L(9) - 0.3, scene_q, "cut", 0.18), (L(11) - 0.6, scene_grow, "zoom", 0.6),
    (L(19) - 0.6, scene_sell, "whip", 0.5), (L(30) - 0.7, scene_lid, "lid", 1.1),
    (L(42) - 0.4, scene_recap, "zoom", 0.6), (L(46) - 0.5, scene_take, "winnow", 1.0),
    (EXIT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "The world's rice counter"), (L(9), "Three questions"), (L(11), "How India grows so much rice"),
            (L(19), "How much India sells abroad"), (L(30), "When India closed the lid"), (L(42), "Recap"), (L(46), "One thing to take"), (EXIT_T, "")]
HIDE = [(LE(47) + 0.5, DUR + 1)]
QSPAN = [(L(11), L(19)), (L(19), L(30)), (L(30), L(42))]
QLAB = ("HOW GROWN", "HOW MUCH SOLD", "THE LID")
TRACK_END = L(42)
TRACK_HIDE = [(L(11) - 0.6, L(12) + 0.6), (L(19) - 0.6, L(20) + 0.5), (L(30) - 0.7, L(31) + 0.3)]
LEAKS = [L(9) - 0.3, L(23) - 0.3, L(37) - 0.3, L(42) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(42), L(42) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "four"), W_(12, "one"), W_(20, "twenty"), W_(21, "twelve"), W_(22, "thirteen"), W_(26, "thousand"), W_(28, "eleven"), W_(29, "forty")]
AUD = dict(drops=[L(2) - 0.2, L(3) - 0.4, W_(7, "closed") - 0.5, W_(31, "stopped") - 0.5, W_(33, "highest") - 0.5, W_(41, "selling") - 0.5],
           progB=[(L(19), L(30))], progC=L(37), intro=L(3),
           beat=[(L(12) + 0.4, L(19) - 0.4), (L(20), L(30) - 0.4), (L(31), L(42) - 0.4), (L(43), L(46) - 0.4)],
           bass0=L(3) + 0.4, take=L(46),
           arp=[(L(4), L(9) - 0.4), (L(38), L(40) - 0.4), (LE(47) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(43) + 0.2], outro=LE(47) + 0.9)
