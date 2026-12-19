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
from obj4 import factory
from obj7 import light_leak, figure, paint_blur
from obj18 import SCy
from obj36 import *

SRC_SV = "Source: PIB (Commerce), services exports, 24 Jul 2026"
SRC_GD = "Source: PIB (Commerce), exports, 28 Jul 2026"
SRC_GR = "Source: PIB (Commerce), 15 Apr and 24 Jul 2026"
SRC_RBI = "Source: RBI, balance of payments 2025-26, 8 Jun 2026"
SRC_GCC = "Source: PIB, global capability centres, 11 Dec 2025"
SRC_WTO = "Source: WTO, Global Trade Outlook, Oct 2026"
SRC_ES = "Source: Economic Survey 2025-26, 30 Jan 2026"
SRC_AI = "Source: PIB (MeitY), 15 Jun 2026"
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
OWL, OBED = 330, 880          # ocean scenes: waterline and sea bed (world coords)
XL, XR = 200, 1720             # the two coasts: India on the left, the world on the right
BLK_W, BLK_H, BLK_G = 300, 46, 5   # one block = $40 bn


def two_shore(xl, xr, wl, bed, y, seed=0.0, dy=0):
    mid = (xl + xr) / 2
    left = shore_path(xl, wl + dy, bed, mid, seed, y)
    right = shore_path(xr, wl + dy, bed, xr + (xr - mid), seed + 2.0, y)
    right = [(2 * xr - px, py) for px, py in right][::-1]
    return left + right[1:]


CABS = [Cable(two_shore(XL, XR, OWL, OBED, OBED + 4 + 30 * k, seed=k * 1.7, dy=k * 5)) for k in range(3)]


def stage(ctx, a=1.0, floor=870):
    """a dark stage with a soft cyan glow from below, for the data scenes"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("081327")[:3], a); g.add_color_stop_rgba(1, *hexc("0E1E3A")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    sp = cairo.RadialGradient(W / 2, H + 100, 50, W / 2, H, 1100)
    sp.add_color_stop_rgba(0, *GLOW[:3], 0.08 * a); sp.add_color_stop_rgba(1, *GLOW[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    rnd = random.Random(36)
    for k in range(50):
        x = rnd.random() * W; y = rnd.random() * H
        ctx.set_source_rgba(1, 1, 1, 0.025 * a); ctx.new_path(); ctx.arc(x, y, 2 + rnd.random() * 3, 0, 6.283); ctx.fill()
    if floor: ground(ctx, floor, a, hexc("17294A"))


def ocean_world(ctx, t, a=1.0, lit=1.0, u1=1.0, ships=True, ship_t0=0.0, cargo=1.0, coasts=True):
    """the whole cross-section: sky, two ships, water, sea bed, both coasts and three cables"""
    ocean(ctx, t, OWL, OBED, a)
    if ships:
        cargo_ship(ctx, 560 + 9 * (t - ship_t0), OWL, 0.55, t, a, cargo=cargo)
        cargo_ship(ctx, 1150 + 6 * (t - ship_t0), OWL, 0.42, t + 1.3, a * 0.9, icons=("rice", "steel", "medicine", "phone"), cargo=cargo)
    if coasts:
        coast(ctx, XL, OWL, OBED, a, "left", "INDIA", "in")
        coast(ctx, XR, OWL, OBED, a, "right", "THE WORLD", ["us", "gb", "de"])
    for k, cb in enumerate(CABS):
        cb.draw(ctx, a, lit * (1 - 0.25 * k), 14 - k * 2, t + k, u1=clamp(u1 * 1.15 - k * 0.07))


def legend_row(ctx, items, y, a=1.0, size=30):
    """screen-space row of [(icon kind or None, text, p)], centred"""
    font(ctx, size, "Bold")
    ws = [rw(ctx, s) + size * 1.4 + (size * 1.6 if ic else 0) for ic, s, _ in items]; gap = 24
    x = W / 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
    for (ic, s, p), w in zip(items, ws):
        q = clamp(p, 0, 1.15)
        if q > 0:
            ctx.save(); ctx.translate(x + w / 2, y); SC(ctx, q); ctx.translate(-(x + w / 2), -y)
            h = size * 1.75
            ctx.set_source_rgba(0.02, 0.05, 0.11, 0.86 * a); rrect(ctx, x, y - h / 2, w, h, h / 2); ctx.fill()
            ctx.set_source_rgba(*GLOW[:3], 0.6 * a); ctx.set_line_width(1.5); rrect(ctx, x, y - h / 2, w, h, h / 2); ctx.stroke()
            xx = x + size * 0.7
            if ic:
                pulse(ctx, xx + size * 0.55, y, size * 0.55, ic, a, 0.0) if ic in WORK_KINDS or ic == "money" else goods_icon(ctx, ic, xx + size * 0.55, y, size * 0.45, a, AMBER2)
                xx += size * 1.6
            font(ctx, size, "Bold"); rtext(ctx, s, xx, y + size * 0.36, A_(WHITE, a))
            ctx.restore()
        x += w + gap


# =========================================================== A  hook (0-3)
GX, SX, BASE0 = 640, 1280, 840
def scene_hook(ctx, t):
    t0, t1, t2, t3 = L(0), L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.14, 700, 560), (W_(0, "four") - 0.2, 1.08, 700, 520), (LE(0), 1.08, 720, 520), (t1 + 0.6, 1.08, 1220, 520), (W_(1, "touch"), 1.06, 1180, 530),
                             (t2, 1.0, 960, 540), (t3, 1.0, 960, 540), (LE(3) + 0.5, 1.04, 960, 560)], wob=0.4)
    stage(ctx, 1.0, BASE0)
    # goods: crates
    gp = P(t, t0 + 0.2, W_(0, "billion") + 0.3, LIN)
    stack_blocks(ctx, GX, BASE0, 441.8 / 40, BLK_W, BLK_H, 1.0, kind="crate", t=t, icons=(None, "steel", None, "phone", "rice", None, "medicine", "car"), gap=BLK_G, drop_p=gp)
    gtop = BASE0 - 441.8 / 40 * (BLK_H + BLK_G)
    odo(ctx, "$442 bn", GX, gtop - 40, 84, AMBER2, P(t, W_(0, "four") - 0.2, W_(0, "billion") + 0.4))
    label(ctx, "GOODS", GX, BASE0 + 46, P(t, t0 + 0.3, t0 + 0.8), 30, GOODS, 4)
    # services: blocks of light
    sp_ = P(t, t1 + 0.2, W_(1, "billion") + 0.3, LIN)
    ic_t = [W_(2, "software"), W_(2, "support"), W_(2, "design"), W_(2, "accounts"), W_(2, "advice")]
    kinds = ("code", "headset", "design", "ledger", "advice")
    stack_blocks(ctx, SX, BASE0, 421.3 / 40, BLK_W, BLK_H, 1.0, kind="light", t=t, gap=BLK_G, drop_p=sp_)
    for k, (ts, kd) in enumerate(zip(ic_t, kinds)):
        q = P(t, ts - 0.15, ts + 0.25, eback)
        if q <= 0: continue
        y = BASE0 - (2 * k + 1.5) * (BLK_H + BLK_G) + BLK_G
        glow(ctx, SX, y, 80, GLOW, 0.5 * clamp(q) * (1 - P(t, ts + 0.3, ts + 1.2)))
        work_icon(ctx, kd, SX + (k % 2 * 2 - 1) * 90, y, 15 * clamp(q, 0, 1.2), WHITE, clamp(q))
    stop = BASE0 - 421.3 / 40 * (BLK_H + BLK_G)
    odo(ctx, "$421 bn", SX, stop - 40, 84, GLOW2, P(t, W_(1, "four") - 0.2, W_(1, "billion") + 0.4))
    label(ctx, "SERVICES", SX, BASE0 + 46, P(t, t1 + 0.3, t1 + 0.8), 30, GLOW, 4)
    chip(ctx, "SOMETHING YOU CANNOT TOUCH", SX + 120, 560, P(t, W_(1, "touch") - 0.4, W_(1, "touch")) * (1 - P(t, t2 - 0.2, t2 + 0.2)), col=GLOW, size=28, fill=0.9, tcol=INK)
    chip(ctx, "2025-26", 960, 420, P(t, t0 + 0.4, t0 + 0.9) * (1 - P(t, W_(2, "almost") - 0.4, W_(2, "almost") - 0.1)), col=AMBER, size=28, fill=0.2)
    # almost as large
    la = P(t, W_(2, "almost") - 0.3, W_(2, "almost") + 0.3)
    if la > 0:
        ctx.set_source_rgba(*AMBER2[:3], la); ctx.set_line_width(3); ctx.set_dash([12, 9]); ctx.new_path()
        ctx.move_to(GX - 170, gtop); ctx.line_to(mix(GX - 170, SX + 170, la), gtop); ctx.stroke(); ctx.set_dash([])
        arrow(ctx, SX + 200, stop + 4, SX + 200, gtop + 2, P(t, W_(2, "almost"), W_(2, "almost") + 0.5), AMBER2, 4, 12)
        chip(ctx, "ALMOST AS LARGE", 960, 420, P(t, W_(2, "almost") - 0.1, W_(2, "almost") + 0.2), col=AMBER, size=26, fill=0.95, tcol=INK)
    font(ctx, 20, "Bold"); text(ctx, "one block = $40 bn", 960, BASE0 + 46, A_(MUTED, P(t, t1, t1 + 0.6)), align="center")
    # the three questions
    qa = P(t, t3 - 0.3, t3) * (1 - P(t, LE(3) + 0.3, LE(3) + 0.6))
    if qa > 0:
        dim(ctx, qa)
        bubble(ctx, 260, 470, 1400, 110, qa)
        qchips(ctx, t, [("WHAT IS IT?", W_(3, "what", 0)), ("HOW BIG?", W_(3, "big")), ("WHAT LIMITS?", W_(3, "limits"))], 525, qa)
    ctx.restore()
    src_tag(ctx, "Source: PIB (Commerce), 24 and 28 Jul 2026", P(t, W_(0, "four"), W_(0, "four") + 0.5) * (1 - P(t, t3 - 0.3, t3)))
for _k in range(11): ev(L(0) + 0.25 + _k * (W_(0, "billion") - L(0)) / 11, "boxdrop", 0.25)
ev(W_(0, "four") - 0.2, "tick", 0.35); ev(W_(1, "four") - 0.2, "tick", 0.35)
for _k in range(10): ev(L(1) + 0.25 + _k * (W_(1, "billion") - L(1)) / 10.5, "blip", 0.3)
ev(W_(1, "touch") - 0.4, "shimmer", 0.4)
for _w in ("software", "support", "design", "accounts", "advice"): ev(W_(2, _w) - 0.15, "pop", 0.35)
ev(W_(2, "almost") - 0.3, "draw", 0.35)
for _w in ("what", "big", "limits"): ev(W_(3, _w) - 0.1, "pop", 0.4)


# =========================================================== B  the ocean (4-9)
def scene_ocean(ctx, t):
    t4, t5, t6, t7, t8, t9 = (L(i) for i in range(4, 10))
    ctx.save(); cam(ctx, t, [(t4 - 0.6, 1.4, 940, 250), (W_(4, "floor"), 1.3, 960, 330), (LE(4) + 0.1, 1.15, 760, 720),
                             (t5 + 0.4, 1.15, 700, 720), (LE(5), 1.1, 1200, 720), (t6, 0.9, 960, 560), (LE(6) - 0.4, 0.9, 960, 560),
                             (t7 + 0.4, 1.3, 1000, 800), (LE(7), 1.22, 980, 790), (t8 + 0.4, 1.0, 960, 600), (t9 + 0.3, 0.9, 960, 560),
                             (LE(9) + 0.6, 0.92, 960, 570)], wob=0.4)
    lit = P(t, t5 - 0.2, LE(5) - 0.3, LIN)
    ocean_world(ctx, t, 1.0, lit=lit, u1=lit, ship_t0=t4)
    # the work: pulses of light along the cables
    pa = P(t, t7 - 0.2, t7 + 0.4) * (1 - 0.3 * P(t, W_(9, "money") - 0.4, W_(9, "money") + 0.4))
    if pa > 0:
        for k, cb in enumerate(CABS):
            flow_pulses(ctx, cb, t, t7 - 0.3 + k * 0.6, WORK_KINDS, pa, speed=0.085, s=26 - k * 3, gap=0.25)
    ma = P(t, W_(9, "money") - 0.3, W_(9, "money") + 0.2)
    if ma > 0:
        for k, cb in enumerate(CABS[:2]):
            flow_pulses(ctx, cb, t, W_(9, "money") - 0.2 + k * 0.4, ("money",) * 4, ma, speed=0.16, s=24, rev=True, col=AMBER, gap=0.25)
        glow(ctx, 120, OWL - 90, 260, AMBER, 0.35 * ma * (0.7 + 0.3 * math.sin(t * 5)))
    ctx.restore()
    # screen-space labels
    ga = P(t, t6, t6 + 0.3) * (1 - P(t, t7 - 0.3, t7))
    if ga > 0:
        legend_row(ctx, [("steel", "STEEL", P(t, W_(6, "steel") - 0.2, W_(6, "steel") + 0.15, eback)), ("phone", "PHONES", P(t, W_(6, "phones") - 0.2, W_(6, "phones") + 0.15, eback)),
                         ("rice", "RICE", P(t, W_(6, "rice") - 0.2, W_(6, "rice") + 0.15, eback)), ("medicine", "MEDICINES", P(t, W_(6, "medicines") - 0.2, W_(6, "medicines") + 0.15, eback))], 330, ga)
    wa = P(t, t7 + 0.2, t7 + 0.5) * (1 - P(t, t8 - 0.3, t8))
    if wa > 0:
        legend_row(ctx, [("code", "CODE", P(t, W_(7, "code") - 0.2, W_(7, "code") + 0.15, eback)), ("design", "DESIGNS", P(t, W_(7, "designs") - 0.2, W_(7, "designs") + 0.15, eback)),
                         ("ledger", "ACCOUNTS", P(t, W_(7, "accounts") - 0.2, W_(7, "accounts") + 0.15, eback)), ("headset", "CUSTOMER CALLS", P(t, W_(7, "calls") - 0.2, W_(7, "calls") + 0.15, eback))], 300, wa)
    ha = P(t, t8 - 0.2, t8 + 0.2) * (1 - P(t, t9 - 0.3, t9))
    if ha > 0:
        bubble(ctx, 330, 475, 1260, 120, ha)
        headline(ctx, "Work, sent without a single box", 560, t, t8, 62, WHITE, hi={0}, a=ha)
    na = P(t, t9 - 0.2, t9 + 0.2) * (1 - P(t, LE(9) + 0.2, LE(9) + 0.6))
    if na > 0:
        items = (("NO PORT", W_(9, "port")), ("NO CRANE", W_(9, "crane")), ("NO CUSTOMS CHECK", W_(9, "customs")))
        font(ctx, 30, "Bold"); xs = [700, 960, 1260]
        for (s_, ts), x in zip(items, xs):
            q = P(t, ts - 0.25, ts + 0.1, eback)
            chip(ctx, s_, x, 140, na * clamp(q), col=MUTED, size=30, fill=0.85, tcol=INK)
            w_ = rw(ctx, s_) + 42
            strike(ctx, x - w_ / 2 + 10, x + w_ / 2 - 10, 140, P(t, ts + 0.05, ts + 0.3), CORAL, 6)
        chip(ctx, "THE MONEY STILL COMES HOME", 960, 400, na * P(t, W_(9, "money") - 0.3, W_(9, "money")), col=AMBER, size=34, fill=0.9, tcol=INK)
ev(L(4) - 0.4, "waves", 0.4); ev(W_(4, "floor") - 0.2, "underwater", 0.5); ev(W_(4, "far"), "bubbles", 0.35)
ev(L(5) - 0.1, "hum", 0.35); ev(L(5) + 0.2, "datarun", 0.4)
ev(L(6) - 0.2, "shiphorn", 0.3)
for _w in ("steel", "phones", "rice", "medicines"): ev(W_(6, _w) - 0.2, "boxdrop", 0.3)
for _w in ("code", "designs", "accounts", "calls"): ev(W_(7, _w) - 0.2, "blip", 0.45)
ev(L(7) - 0.2, "datarun", 0.35); ev(L(8) - 0.2, "whoosh", 0.3)
for _w in ("port", "crane", "customs"): ev(W_(9, _w) + 0.05, "swish", 0.35)
ev(W_(9, "money") - 0.3, "coins", 0.4); ev(W_(9, "home") - 0.1, "chime", 0.35)


# =========================================================== C  three questions (10-11)
def mini_ocean(ctx, cx, cy, s, t, a=1.0, kind=0):
    ctx.save(); rrect(ctx, cx - s, cy - s * 0.75, 2 * s, 1.5 * s, 18); ctx.clip()
    wl = cy - s * 0.45; bed = cy + s * 0.45
    ocean(ctx, t, wl, bed, a, rays=0.4, x0=cx - s - 20, x1=cx + s + 20)
    cb = Cable(bed_path(cx - s - 20, cx + s + 20, bed + 6, 4, 20, 1.0))
    cb.draw(ctx, a, 1.0 if kind != 2 else 0.6, 10, t)
    if kind == 0:
        flow_pulses(ctx, cb, t, 0.0, ("code", "ledger"), a, speed=0.25, s=18, gap=0.5)
    ctx.restore()


def scene_q(ctx, t):
    t10, t11 = L(10), L(11)
    ctx.save(); cam(ctx, t, [(t10 - 0.3, 1.04, 960, 540), (L(12), 1.0, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Three questions", 270, t, t10 - 0.3, 60, WHITE, hi={0})
    items = (("WHAT IS A SERVICES EXPORT?", W_(11, "what")), ("HOW BIG HAS IT BECOME?", W_(11, "how")), ("WHERE ARE THE LIMITS?", W_(11, "where")))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 620
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=GLOW)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(GLOW2, 1))
        if k == 0:
            mini_ocean(ctx, x, y - 40, 170, t, 1.0, 0)
        elif k == 1:
            for j in range(5):
                light_block(ctx, x - 110, y + 60 - (j + 1) * 40 * clamp(q), 220, 34, 1.0, t=t, k=j)
        else:
            mini_ocean(ctx, x, y - 40, 170, t, 1.0, 2)
            warn_tri(ctx, x, y - 60, 90, AMBER, 1.0, fillc=AMBER)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 150, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("what", "how", "where"): ev(W_(11, _w) - 0.3, "pop", 0.45)


# =========================================================== D  what a services export is (12-17)
INDIA_C = (480, 620)
def india(ctx, a=1.0, glowa=0.0):
    if a <= 0: return
    if glowa > 0: glow(ctx, INDIA_C[0], INDIA_C[1], 360, AMBER, 0.18 * glowa)
    country_shape(ctx, "356", INDIA_C[0], INDIA_C[1], 470, hexc("2A3E63"), a, stroke=AMBER)
    label(ctx, "INDIA", INDIA_C[0] - 20, INDIA_C[1] - 10, a, 34, AMBER2, 4)


def pt_map(lon, lat):
    return proj(lon, lat)


def scene_what(ctx, t):
    t12, t13, t14, t15, t16, t17 = (L(i) for i in range(12, 18))
    ctx.save(); cam(ctx, t, [(t12 - 0.4, 1.0, 960, 540), (t13, 1.0, 960, 540), (W_(13, "leaves"), 1.04, 1000, 560), (t14, 1.0, 960, 540),
                             (LE(14), 1.04, 960, 560), (t15, 1.0, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 0)
    q_heading(ctx, t, t12, t13 + 0.1, 1, "What a services export is")
    # A (13): a goods export, a thing leaves the country
    aa = P(t, t13 - 0.2, t13 + 0.3) * (1 - P(t, t14 - 0.3, t14 + 0.1))
    ba = P(t, t14 - 0.2, t14 + 0.3) * (1 - P(t, t15 - 0.4, t15))
    if aa + ba > 0:
        group(ctx)
        india(ctx, 1.0, ba)
        # the border and the sea
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(3); ctx.set_dash([14, 10]); ctx.new_path(); ctx.move_to(900, 300); ctx.line_to(900, 900); ctx.stroke(); ctx.set_dash([])
        font(ctx, 22, "Bold"); text(ctx, "BORDER", 900, 285, A_(MUTED, 1), align="center", spacing=3)
        ungroup(ctx, max(aa, ba))
    if aa > 0:
        group(ctx)
        for k, (kd, ts) in enumerate((("car", W_(13, "car")), ("rice", W_(13, "rice")))):
            q = P(t, ts - 0.4, ts + 1.6, eio)
            if t < ts - 0.6: continue
            x = mix(520, 1380, q); y = 560 + k * 170 - 60 * math.sin(math.pi * q)
            goods_icon(ctx, kd, x, y, 58, 1.0, (AMBER2 if k else WHITE))
            label(ctx, ("A CAR", "A BAG OF RICE")[k], x, y + 100, P(t, ts - 0.3, ts), 24, WHITE, 2)
        ocean(ctx, t, 820, 2000, 1.0, rays=0, x0=1000, x1=W + 300, sky=False)
        cargo_ship(ctx, 1500, 820, 0.42, t, 1.0)
        chip(ctx, "A GOODS EXPORT: A THING LEAVES THE COUNTRY", 960, 960 - 60, 1.0, col=GOODS, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    if ba > 0:
        group(ctx)
        # a worker at a desk in India, work goes out, money comes back
        glow(ctx, 470, 740, 160, GLOW, 0.25)
        figure(ctx, 440, 820, 52, hexc("E0874A"), 1.0)
        ctx.set_source_rgba(*hexc("8D99AE")[:3], 1); rrect(ctx, 380, 752, 220, 14, 4); ctx.fill(); ctx.rectangle(580, 766, 10, 60); ctx.fill()
        ctx.set_source_rgba(*GLOW[:3], 0.95); rrect(ctx, 500, 690, 82, 58, 5); ctx.fill()
        work_icon(ctx, "code", 541, 719, 14, INK, 1.0)
        cb = Cable([(585, 720), (760, 700), (1000, 640), (1250, 640), (1440, 690)])
        cb.draw(ctx, 1.0, P(t, t14, t14 + 0.6), 10, t)
        if t > t14 + 0.3: flow_pulses(ctx, cb, t, t14 + 0.3, ("code", "ledger"), 1.0, speed=0.35, s=24, gap=0.5)
        if t > W_(14, "paid") - 0.2: flow_pulses(ctx, cb, t, W_(14, "paid") - 0.2, ("money", "money"), 1.0, speed=0.35, s=22, rev=True, col=AMBER, gap=0.5)
        figure(ctx, 1520, 700, 46, hexc("7FB8F0"), P(t, W_(14, "someone") - 0.3, W_(14, "someone")))
        label(ctx, "SOMEONE ABROAD", 1520, 760, P(t, W_(14, "someone") - 0.3, W_(14, "someone")), 26, WHITE, 2)
        chip(ctx, "WORK DONE IN INDIA", 480, 300 + 40, P(t, W_(14, "work") - 0.3, W_(14, "work")), col=GLOW, size=30, fill=0.9, tcol=INK)
        chip(ctx, "PAID FOR FROM ABROAD", 1210, 450, P(t, W_(14, "paid") - 0.3, W_(14, "paid")), col=AMBER, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ba)
    ctx.restore()
    # C (15-16): examples on the map
    ma = P(t, t15 - 0.4, t15 + 0.1) * (1 - P(t, t17 - 0.4, t17))
    if ma > 0:
        group(ctx)
        z = mix(2.15, 2.25, P(t, t15, t17, LIN)); fx_, fy_ = 1135, 455
        def M(x, y): return (x - fx_) * z + W / 2, (y - fy_) * z + H / 2 + 40
        ctx.save(); ctx.translate(W / 2, H / 2 + 40); ctx.scale(z, z); ctx.translate(-fx_, -fy_)
        ctx.set_source_rgba(*OCEAN[:3], 1); ctx.rectangle(0, 0, W * 1.2, H); ctx.fill()
        world_map(ctx, {"356": 0.55, "826": (0.5, GLOW), "276": (0.5, GLOW)}, 1.0)
        ctx.restore()
        routes = ((73.86, 18.52, -0.13, 51.5, "code", W_(15, "engineer"), "ENGINEER IN PUNE", "BANK IN LONDON", W_(15, "bank")),
                  (78.49, 17.39, 10.0, 51.0, "ledger", W_(16, "team"), "PAYROLL TEAM IN HYDERABAD", "COMPANY IN GERMANY", W_(16, "company")))
        for k, (lo0, la0, lo1, la1, kd, ts, l0, l1, ts1) in enumerate(routes):
            q = P(t, ts - 0.3, ts1 + 0.2, eio)
            if q <= 0: continue
            x0, y0 = M(*pt_map(lo0, la0)); x1, y1 = M(*pt_map(lo1, la1))
            mx, my = (x0 + x1) / 2, min(y0, y1) - 120 - 70 * k
            pts = [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1) for u in [j / 40 for j in range(41)]]
            cb = Cable(pts)
            cb.draw(ctx, 1.0, 1.0, 8, t, u1=q)
            if q >= 1: flow_pulses(ctx, cb, t, ts1, (kd, kd), 1.0, speed=0.45, s=22, gap=0.5)
            for (xx, yy, s_, tt_, dx) in ((x0, y0, l0, ts, 1), (x1, y1, l1, ts1, -1)):
                pa_ = P(t, tt_ - 0.3, tt_)
                pin(ctx, xx, yy, pa_, AMBER if dx > 0 else GLOW)
                if pa_ > 0:
                    font(ctx, 24, "Black"); w_ = text_w(ctx, s_, 2) + 30
                    right = dx > 0 or k == 1
                    lx = xx + 20 if right else xx - 20 - w_
                    lx = clamp(lx, 160, 1760 - w_); ly = yy + (40 + 46 * k if dx > 0 else -34)
                    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85 * pa_); rrect(ctx, lx, ly - 30, w_, 42, 21); ctx.fill()
                    text(ctx, s_, lx + 15, ly - 1, A_(WHITE, pa_), spacing=2)
        chip(ctx, "BOTH ARE SERVICES EXPORTS", 960, 920 - 20, P(t, W_(16, "too") - 0.4, W_(16, "too")), col=GLOW, size=30, fill=0.9, tcol=INK)
        example_tag(ctx, 1.0)
        ungroup(ctx, ma)
    # D (17): a tourist in Goa, a freight charge
    da = P(t, t17 - 0.3, t17 + 0.2)
    if da > 0:
        group(ctx)
        stage(ctx, 1.0, 0)
        for k in range(2):
            x = 560 + k * 800; y = 560
            q = P(t, (t17 - 0.1, W_(17, "shipping") - 0.3)[k], (t17 + 0.4, W_(17, "shipping") + 0.1)[k], eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 340, y - 270, 680, 520, 1.0, r=26, accent=(GLOW if k == 0 else AMBER))
            ctx.save(); rrect(ctx, x - 310, y - 240, 620, 340, 18); ctx.clip()
            if k == 0:
                g = cairo.LinearGradient(0, y - 240, 0, y + 100); g.add_color_stop_rgba(0, *hexc("2B5C8A")[:3], 1); g.add_color_stop_rgba(1, *hexc("F2C27B")[:3], 1)
                ctx.set_source(g); ctx.rectangle(x - 310, y - 240, 620, 340); ctx.fill()
                ctx.set_source_rgba(*hexc("1F6E8C")[:3], 1); ctx.rectangle(x - 310, y + 10, 620, 40); ctx.fill()
                ctx.set_source_rgba(*hexc("E8C98A")[:3], 1); ctx.rectangle(x - 310, y + 50, 620, 60); ctx.fill()
                ctx.set_source_rgba(*AMBER2[:3], 1); ctx.new_path(); ctx.arc(x + 200, y - 150, 40, 0, 6.283); ctx.fill()
                # palm
                ctx.set_source_rgba(*hexc("6B4A2E")[:3], 1); ctx.set_line_width(12); ctx.new_path(); ctx.move_to(x - 230, y + 70); ctx.curve_to(x - 240, y - 20, x - 220, y - 90, x - 190, y - 150); ctx.stroke()
                ctx.set_source_rgba(*hexc("3E9B4F")[:3], 1)
                for j in range(6):
                    an = -math.pi / 2 + (j - 2.5) * 0.5 + 0.05 * math.sin(t * 2 + j)
                    ctx.new_path(); ctx.move_to(x - 190, y - 150); ctx.curve_to(x - 190 + math.cos(an) * 60, y - 150 + math.sin(an) * 60 - 20, x - 190 + math.cos(an) * 110, y - 150 + math.sin(an) * 110, x - 190 + math.cos(an) * 130, y - 150 + math.sin(an) * 130 + 30)
                    ctx.set_line_width(10); ctx.stroke()
                # hotel
                ctx.set_source_rgba(*hexc("E3E8F0")[:3], 1); rrect(ctx, x - 20, y - 130, 220, 180, 8); ctx.fill()
                ctx.set_source_rgba(*hexc("2B5C8A")[:3], 1)
                for r_ in range(3):
                    for c_ in range(4): ctx.rectangle(x + c_ * 50, y - 110 + r_ * 50, 30, 30); ctx.fill()
                figure(ctx, x - 90, y + 95, 38, hexc("F0B27A"), 1.0, prop="case")
            else:
                ctx.set_source_rgba(*hexc("0E2A4C")[:3], 1); ctx.rectangle(x - 310, y - 240, 620, 340); ctx.fill()
                ocean(ctx, t, y - 20, y + 300, 1.0, rays=0, x0=x - 320, x1=x + 320, sky=False)
                cargo_ship(ctx, x - 20 + 10 * math.sin(t * 0.4), y - 20, 0.5, t, 1.0, icons=("box", "box", "box", "box"))
            ctx.restore()
            pulse(ctx, x + 250, y - 200, 30, ("bed" if k == 0 else "money"), 1.0, t, col=(GLOW if k == 0 else AMBER))
            font(ctx, 26, "Black"); lines_in(ctx, ("A FOREIGN TOURIST STAYS IN GOA", "A SHIPPING COMPANY'S FREIGHT CHARGE")[k], x, y + 160, 620, 32, A_(WHITE, 1))
            font(ctx, 22, "Bold"); text(ctx, ("TRAVEL", "TRANSPORT")[k], x, y + 220, A_(GLOW2 if k == 0 else AMBER2, 1), align="center", spacing=4)
            ctx.restore()
        example_tag(ctx, 1.0)
        ungroup(ctx, da)
ev(L(13) - 0.1, "whoosh", 0.3); ev(W_(13, "car") - 0.4, "engine", 0.35); ev(W_(13, "rice") - 0.4, "bag", 0.35)
ev(L(14) - 0.2, "whoosh", 0.3); ev(L(14) + 0.3, "blip", 0.4); ev(W_(14, "paid") - 0.2, "coins", 0.35)
ev(L(15) - 0.4, "focus", 0.35)
for _w, _l in (("engineer", 15), ("bank", 15), ("team", 16), ("company", 16)): ev(W_(_l, _w) - 0.3, "pin", 0.4)
ev(W_(15, "bank") + 0.2, "datarun", 0.3); ev(W_(16, "company") + 0.2, "datarun", 0.3)
ev(L(17) - 0.3, "whoosh", 0.3); ev(L(17), "pop", 0.4); ev(W_(17, "shipping") - 0.3, "shiphorn", 0.3)


# =========================================================== E  how big (18-26)
def scene_big(ctx, t):
    t18, t19, t20, t21, t22, t23, t24, t25, t26 = (L(i) for i in range(18, 27))
    ctx.save(); cam(ctx, t, [(t18 - 0.4, 1.0, 960, 540), (t19, 1.0, 960, 540), (W_(19, "twenty", 2), 1.05, 1000, 560), (t20, 1.0, 960, 540),
                             (t22, 1.0, 960, 540), (t23, 1.0, 960, 540), (t24, 1.03, 960, 540), (t25, 1.0, 960, 540), (LE(26), 1.04, 960, 560)], wob=0.4)
    stage(ctx, 1.0, 0)
    q_heading(ctx, t, t18, t19 + 0.1, 2, "How big it has become")
    # A (19): 388 to 421
    aa = P(t, t19 - 0.2, t19 + 0.3) * (1 - P(t, t20 - 0.4, t20))
    if aa > 0:
        group(ctx)
        base = 860
        label(ctx, "INDIA'S SERVICES EXPORTS", 960, 290, 1.0, 30, WHITE, 3)
        for k, (yr, v, ts) in enumerate((("2024-25", 387.5, W_(19, "three")), ("2025-26", 421.3, W_(19, "four", 1)))):
            x = 720 + k * 480
            n = v / 40 * P(t, (t19 + 0.2, ts - 0.6)[k], ts + 0.8, LIN)
            stack_blocks(ctx, x, base, n, BLK_W, 40, 1.0, "light", t, gap=BLK_G)
            top = base - v / 40 * (40 + BLK_G)
            odo(ctx, ("$388 bn", "$421 bn")[k], x, top - 30, 64, (WHITE, GLOW2)[k], P(t, ts - 0.2, ts + 0.8))
            label(ctx, yr, x, base + 44, P(t, (t19, ts - 0.6)[k], (t19 + 0.4, ts - 0.2)[k]), 28, MUTED, 2)
        src_tag(ctx, SRC_SV, 1.0)
        ungroup(ctx, aa)
    # B (20-21): growth, services against goods
    ba = P(t, t20 - 0.3, t20 + 0.3) * (1 - P(t, t22 - 0.4, t22))
    if ba > 0:
        group(ctx)
        label(ctx, "GROWTH IN 2025-26", 960, 300, 1.0, 30, WHITE, 3)
        for k in range(2):
            x0 = 300; y0 = 560 + k * 230
            ts = (t20, t21)[k]
            q = P(t, ts - 0.2, ts + 1.0, eo3)
            if q <= 0: continue
            ang = (-0.30, -0.012)[k]
            ln = 820 * q
            col = (GLOW, GOODS)[k]
            x1 = x0 + ln * math.cos(ang); y1 = y0 + ln * math.sin(ang)
            glow(ctx, x1, y1, 90, col, 0.3)
            arrow(ctx, x0, y0, x1, y1, 1.0, col, 16, 40)
            label(ctx, ("SERVICES", "GOODS")[k], x0, y0 + 50, 1.0, 26, col, 3, align="left")
            odo(ctx, ("+8.7%", "+0.9%")[k], 1420, y0 - 10 - (60 if k == 0 else 0), 92, (GLOW2, AMBER2)[k], P(t, ts, ts + 0.9), align="left")
            chip(ctx, ("CLOSE TO 9%", "LESS THAN 1%")[k], 1560, y0 + 50 - (60 if k == 0 else 0), P(t, ts + 0.5, ts + 0.9), col=col, size=28, fill=0.9, tcol=INK)
        src_tag(ctx, SRC_GR, 1.0)
        ungroup(ctx, ba)
    # C (22): close to half of all exports
    ca = P(t, t22 - 0.3, t22 + 0.3) * (1 - P(t, t23 - 0.4, t23))
    if ca > 0:
        group(ctx)
        label(ctx, "EVERYTHING INDIA SOLD ABROAD, 2025-26: $863 bn", 960, 330, 1.0, 30, WHITE, 2)
        x0, y0, wbar, hb = 200, 470, 1520, 170
        gw = wbar * 441.8 / 863.1
        q = P(t, t22, t22 + 1.0, eio)
        for j in range(22):
            x = x0 + j * gw / 22
            if j / 22 > q * 1.3: break
            crate(ctx, x + 2, y0, gw / 22 - 4, hb, CRATE_COLS[j % 6], 1.0)
        nsv = 21
        for j in range(nsv):
            x = x0 + gw + j * (wbar - gw) / nsv
            if j / nsv > q * 1.3 - 0.25: break
            light_block(ctx, x + 2, y0, (wbar - gw) / nsv - 4, hb, 1.0, t=t, k=j)
        label(ctx, "GOODS $442 bn", x0 + gw / 2, y0 + hb + 60, q, 30, GOODS, 2)
        label(ctx, "SERVICES $421 bn", x0 + gw + (wbar - gw) / 2, y0 + hb + 60, q, 30, GLOW, 2)
        ha = P(t, W_(22, "half") - 0.4, W_(22, "half"))
        if ha > 0:
            ctx.set_source_rgba(*AMBER2[:3], ha); ctx.set_line_width(4); ctx.new_path()
            ctx.move_to(x0 + gw + 6, y0 - 20); ctx.line_to(x0 + gw + 6, y0 - 44); ctx.line_to(x0 + wbar - 4, y0 - 44); ctx.line_to(x0 + wbar - 4, y0 - 20); ctx.stroke()
            chip(ctx, "CLOSE TO HALF: 49%", x0 + gw + (wbar - gw) / 2, y0 - 84, ha, col=AMBER, size=32, fill=0.9, tcol=INK)
        src_tag(ctx, SRC_GD, 1.0)
        ungroup(ctx, ca)
    # D (23-24): the cable, cut open
    da = P(t, t23 - 0.3, t23 + 0.3) * (1 - P(t, t25 - 0.4, t25))
    if da > 0:
        group(ctx)
        cx, cy, r = 640, 630, 205
        label(ctx, "WHAT INDIA'S SERVICES EXPORTS ARE MADE OF, 2025-26", 960, 300, 1.0, 26, WHITE, 2)
        p1 = P(t, W_(23, "computer") - 0.2, W_(23, "computer") + 1.0, eio)
        p2 = P(t, W_(24, "business") - 0.2, W_(24, "business") + 1.0, eio)
        p3 = P(t, W_(24, "add") - 0.2, W_(24, "add") + 0.8, eio)
        cable_pie(ctx, cx, cy, r, (0.4903, 0.2948, 0.2149), (GLOW, AMBER, SLATE), [p1, p2, p3], 1.0, t)
        rows = ((W_(23, "two") - 0.3, "COMPUTER, TELECOM AND INFORMATION", "$207 bn", "49%", GLOW, ("code", "headset")),
                (W_(24, "one") - 0.3, "BUSINESS SERVICES", "$124 bn", "29%", AMBER, ("ledger", "design", "advice")),
                (W_(24, "add") + 0.6, "ALL OTHER SERVICES", "", "", SLATE, ()))
        for k, (ts, nm, v, pc, col, ics) in enumerate(rows):
            q = P(t, ts - 0.2, ts + 0.3)
            if q <= 0: continue
            y = 430 + k * 170
            ctx.set_source_rgba(*col[:3], q); rrect(ctx, 990, y - 26, 22, 22, 5); ctx.fill()
            font(ctx, 28, "Black"); text(ctx, nm, 1030, y - 4, A_(WHITE, q), spacing=1)
            if v:
                font(ctx, 54, "Black"); text(ctx, v, 1030, y + 62, A_(col if k else GLOW2, q))
                font(ctx, 30, "Bold"); text(ctx, pc, 1290, y + 60, A_(MUTED, q))
            for j, ic in enumerate(ics):
                work_icon(ctx, ic, 1420 + j * 70, y + 42, 22, col, q)
        sub = P(t, W_(24, "such") - 0.2, W_(24, "such") + 0.3) * (1 - P(t, W_(24, "add") + 0.4, W_(24, "add") + 0.8))
        if sub > 0:
            font(ctx, 22, "Bold"); text(ctx, "accounting, consulting, research, design", 1030, 430 + 170 + 104, A_(MUTED, sub))
        chip(ctx, "ROUGHLY HALF", cx + r * 0.52, cy + 6, P(t, W_(23, "roughly") - 0.3, W_(23, "roughly")) * (1 - P(t, t24 - 0.2, t24 + 0.1)), col=WHITE, size=21, fill=0.95, tcol=INK)
        src_tag(ctx, SRC_SV, 1.0)
        ungroup(ctx, da)
    # E (25-26): global capability centres
    ea = P(t, t25 - 0.3, t25 + 0.3)
    if ea > 0:
        group(ctx)
        base = 800
        ground(ctx, base, 1.0, hexc("17294A"))
        cb = Cable(bed_path(-100, W + 100, base + 46, 4, 30, 0.6))
        cb.draw(ctx, 1.0, P(t, t25, t25 + 0.8), 10, t)
        if t > t25 + 0.6: flow_pulses(ctx, cb, t, t25 + 0.6, WORK_KINDS * 2, 1.0, speed=0.09, s=18, gap=0.125)
        for k in range(7):
            x = 300 + k * 200 + (k % 2) * 20; w_ = 120 + (k * 37) % 50; h_ = 260 + (k * 83) % 220
            q = P(t, t25 - 0.1 + k * 0.1, t25 + 0.4 + k * 0.1, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, base); SCy(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -base)
            tower(ctx, x - w_ / 2, base, w_, h_, P(t, W_(26, "more") - 0.4 + k * 0.12, W_(26, "seven") + 0.6 + k * 0.12, LIN), t, 1.0, seed=k)
            ctx.restore()
        chip(ctx, "GLOBAL CAPABILITY CENTRES", 960, 300, P(t, W_(25, "global") - 0.3, W_(25, "global")), col=GLOW, size=32, fill=0.9, tcol=INK)
        font(ctx, 22, "Bold"); text(ctx, "big foreign companies' own offices in India", 960, 360, A_(MUTED, P(t, W_(25, "offices") - 0.3, W_(25, "offices"))), align="center")
        na = P(t, W_(26, "more") - 0.3, W_(26, "more"))
        if na > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85 * na); rrect(ctx, 520, 410, 880, 150, 24); ctx.fill()
            odo(ctx, "1,700+", 760, 520, 96, AMBER2, P(t, W_(26, "one") - 0.2, W_(26, "seven") + 0.6), a=na)
            label(ctx, "CENTRES", 760, 550, na, 20, MUTED, 3)
            pa_ = P(t, W_(26, "nineteen") - 0.3, W_(26, "nineteen") + 0.6)
            odo(ctx, "19 lakh", 1170, 520, 96, GLOW2, pa_, a=na)
            label(ctx, "PEOPLE EMPLOYED", 1170, 550, pa_, 20, MUTED, 3)
        src_tag(ctx, SRC_GCC, P(t, W_(26, "government") - 0.3, W_(26, "government")))
        ungroup(ctx, ea)
    ctx.restore()
ev(L(19) - 0.2, "whoosh", 0.3); ev(W_(19, "three") - 0.4, "blip", 0.35); ev(W_(19, "four", 1) - 0.4, "blip", 0.4); ev(W_(19, "four", 1) - 0.2, "tick", 0.3)
ev(L(20) - 0.2, "rise", 0.4); ev(L(21) - 0.2, "slide", 0.35); ev(W_(20, "nine") - 0.1, "chime", 0.3)
ev(L(22) - 0.2, "boxes", 0.35); ev(L(22) + 0.4, "shimmer", 0.3); ev(W_(22, "half") - 0.4, "draw", 0.4)
ev(L(23) - 0.3, "cablecut", 0.5); ev(W_(23, "computer") - 0.2, "slide", 0.3); ev(W_(24, "business") - 0.2, "slide", 0.3); ev(W_(24, "add") - 0.2, "slide", 0.25)
ev(L(25) - 0.3, "build", 0.4); ev(W_(25, "global") - 0.3, "pop", 0.4); ev(W_(26, "more") - 0.3, "lightson", 0.45); ev(W_(26, "nineteen") - 0.3, "tick", 0.35)


# =========================================================== F  the balance (27-31)
PITX, PITW, PITD = 760, 560, 300      # the goods gap: 337 bn = 300 px deep
def scene_bal(ctx, t):
    t27, t28, t29, t30, t31 = (L(i) for i in range(27, 32))
    bwl, bbed = 330, 640
    ctx.save(); cam(ctx, t, [(t27 - 0.6, 1.0, 960, 560), (t28, 1.0, 960, 560), (W_(28, "gap"), 1.06, 900, 620), (t29, 1.02, 1000, 600),
                             (t30, 1.04, 900, 620), (t31 - 0.2, 1.0, 960, 560), (LE(31) + 0.4, 1.0, 960, 560)], wob=0.4)
    ocean(ctx, t, bwl, bbed, 1.0, rays=0.7)
    cargo_ship(ctx, 420 + 10 * (t - t27), bwl, 0.5, t, 1.0)
    cargo_ship(ctx, 1000 + 5 * (t - t27), bwl, 0.36, t + 1, 0.85, icons=("rice", "phone", "steel", "medicine"))
    # the pit under the ships
    pq = P(t, W_(28, "gap") - 0.6, W_(28, "gap") + 0.4, eo3)
    depth = PITD * pq
    if pq > 0:
        pit(ctx, PITX, bbed + 6, PITW, depth, 1.0)
    # the fill of light from services
    fl = P(t, t30 - 0.3, t30 + 1.4, eio) * (216.6 / 337.3)
    pile = P(t, W_(29, "two") - 0.4, W_(29, "two") + 0.9, eio) * (1 - P(t, t30 - 0.3, t30 + 1.4, eio))
    cb = Cable(bed_path(-200, W + 200, bbed + 12, 3, 30, 2.0))
    cb.draw(ctx, 1.0, 1.0, 12, t)
    if pile > 0:   # blocks pile up on the right, fed by the cable
        nb = 8
        for k in range(nb):
            q = clamp(pile * nb - k)
            if q <= 0: continue
            bh = 216.6 / 337.3 * PITD / nb
            light_block(ctx, 1290, bbed - (k + 1) * bh - (1 - eo3(q)) * 60, 300, bh - 4, clamp(q * 2), t=t, k=k)
    if fl > 0:
        hh = PITD * fl
        ctx.save(); ctx.rectangle(PITX - PITW / 2, bbed + 6 + PITD - hh, PITW, hh); ctx.clip()
        for k in range(int(hh / 36) + 1):
            light_block(ctx, PITX - PITW / 2 + 40, bbed + 6 + PITD - (k + 1) * 36, PITW - 80, 32, 1.0, t=t, k=k)
        ctx.restore()
        # stream from the pile to the pit
        if fl < 216.6 / 337.3 * 0.98:
            for j in range(10):
                u = ((t * 1.6) + j / 10) % 1
                x = mix(1300, PITX + 100, u); y = bbed - 120 + 220 * u * u
                light_block(ctx, x - 22, y - 14, 44, 28, 0.9, t=t, k=j)
    ga = pq * (1 - P(t, t31 - 0.4, t31))
    if ga > 0:
        ctx.set_source_rgba(*CORAL[:3], ga); ctx.set_line_width(4); ctx.set_dash([10, 8]); ctx.new_path()
        ctx.move_to(PITX - PITW / 2 - 70, bbed + 6); ctx.line_to(PITX - PITW / 2 - 70, bbed + 6 + depth); ctx.stroke(); ctx.set_dash([])
        label(ctx, "GOODS GAP", PITX - PITW / 2 - 90, bbed + 70, ga, 28, CORAL, 2, align="right")
        odo(ctx, "$337 bn", PITX - PITW / 2 - 90, bbed + 140, 54, CORAL, P(t, W_(28, "three") - 0.2, W_(28, "seven") + 0.4), a=ga, align="right")
        font(ctx, 20, "Bold"); text(ctx, "bought more goods than it sold", PITX - PITW / 2 - 90, bbed + 178, A_(MUTED, ga), align="right")
    sa = P(t, W_(29, "two") - 0.3, W_(29, "two") + 0.2) * (1 - P(t, t31 - 0.4, t31))
    if sa > 0:
        label(ctx, "SERVICES SURPLUS", 1440, bbed + 70, sa, 28, GLOW, 2)
        odo(ctx, "+$217 bn", 1440, bbed + 140, 54, GLOW2, P(t, W_(29, "two") - 0.2, W_(29, "seven") + 0.4), a=sa)
        font(ctx, 20, "Bold"); text(ctx, "earned more than it spent on services", 1440, bbed + 178, A_(MUTED, sa), align="center")
    ctx.restore()
    headline(ctx, "The balance with the world", 500, t, t27 - 0.2, 64, WHITE, hi={1}, a=1 - P(t, t28 - 0.3, t28))
    chip(ctx, "THE CABLES FILLED MUCH OF THE HOLE", 960, 480, P(t, W_(30, "filled") - 0.4, W_(30, "filled")) * (1 - P(t, t31 - 0.4, t31)), col=GLOW, size=34, fill=0.9, tcol=INK)
    # 31: the current account deficit
    ca = P(t, t31 - 0.3, t31 + 0.3)
    if ca > 0:
        group(ctx)
        dim(ctx, 1.0)
        panel(ctx, 260, 300, 1400, 470, 1.0, r=26, accent=AMBER)
        label(ctx, "CURRENT ACCOUNT DEFICIT, 2025-26", 960, 370, 1.0, 30, WHITE, 3)
        font(ctx, 22, "Bold"); text(ctx, "India's overall gap with the world, as a share of the economy", 960, 410, A_(MUTED, 1), align="center")
        bx, by, bw = 360, 520, 1200
        q = P(t, t31, t31 + 0.8)
        ctx.set_source_rgba(*SLATE[:3], 1); rrect(ctx, bx, by, bw * q, 70, 12); ctx.fill()
        font(ctx, 24, "Bold"); text(ctx, "THE WHOLE ECONOMY (GDP) = 100%", bx + 20, by + 45, A_(WHITE, q))
        cq = P(t, W_(31, "zero") - 0.3, W_(31, "zero") + 0.3)
        if cq > 0:
            sw = bw * 0.006
            ctx.set_source_rgba(*CORAL[:3], cq); ctx.rectangle(bx + bw - sw, by - 10 * cq, max(3, sw), 90); ctx.fill()
            arrow(ctx, bx + bw - 60, by + 170, bx + bw - 6, by + 90, cq, CORAL, 5, 14)
            odo(ctx, "0.6%", bx + bw - 90, by + 200, 72, CORAL, P(t, W_(31, "zero") - 0.2, W_(31, "six") + 0.3), align="right")
            font(ctx, 22, "Bold"); text(ctx, "about $25 bn", bx + bw - 380, by + 194, A_(MUTED, cq), align="right")
        src_tag(ctx, SRC_RBI, 1.0)
        ungroup(ctx, ca)
    src_tag(ctx, SRC_RBI, P(t, t28 - 0.3, t28) * (1 - P(t, t31 - 0.3, t31)))
ev(L(28) - 0.2, "shiphorn", 0.25); ev(W_(28, "gap") - 0.6, "hole", 0.55); ev(W_(28, "three") - 0.2, "tick", 0.3)
ev(W_(29, "two") - 0.4, "blip", 0.4); ev(W_(29, "two") + 0.1, "shimmer", 0.35); ev(L(30) - 0.3, "pourlight", 0.5)
ev(W_(30, "filled") - 0.4, "chime", 0.3); ev(L(31) - 0.3, "whoosh", 0.3); ev(W_(31, "zero") - 0.3, "pop", 0.45)
SHAKE.append((W_(28, "gap") - 0.1, 0.4))


# =========================================================== G  the world stage (32-34)
def scene_world(ctx, t):
    t32, t33, t34 = L(32), L(33), L(34)
    ctx.save(); cam(ctx, t, [(t32 - 0.6, 1.05, 960, 560), (t32 + 0.6, 1.0, 960, 540), (W_(32, "eighth"), 1.04, 1120, 560), (t33, 1.0, 960, 540),
                             (t34, 1.0, 960, 540), (LE(34) + 0.4, 1.03, 960, 540)], wob=0.4)
    stage(ctx, 1.0, 0)
    aa = P(t, t32 - 0.3, t32 + 0.2) * (1 - P(t, t34 - 0.4, t34))
    if aa > 0:
        group(ctx)
        label(ctx, "WORLD'S TOP EXPORTERS OF COMMERCIAL SERVICES, 2025", 960, 300, 1.0, 28, WHITE, 2)
        # sonar screen with ten ranked blips
        cx, cy, R = 960, 540, 170
        for k in range(10):
            x = 285 + k * 150; y = 470
            q = P(t, t32 + 0.2 + k * 0.08, t32 + 0.5 + k * 0.08, eback)
            if q <= 0: continue
            me = k == 7
            hi_ = P(t, W_(32, "eighth") - 0.3, W_(32, "eighth") + 0.2) if me else 0
            rr = 46 * clamp(q, 0, 1.1) * (1 + 0.35 * hi_)
            if me and hi_ > 0:
                glow(ctx, x, y, 150, AMBER, 0.4 * hi_)
                for j in range(2):
                    ph = ((t - W_(32, "eighth")) * 0.8 + j / 2) % 1
                    if t > W_(32, "eighth"):
                        ctx.set_source_rgba(*AMBER[:3], 0.6 * (1 - ph)); ctx.set_line_width(3); ctx.new_path(); ctx.arc(x, y, rr + ph * 70, 0, 6.283); ctx.stroke()
                flag_circle(ctx, "in", x, y, rr, clamp(q))
            else:
                ctx.set_source_rgba(*SLATE[:3], 0.8 * clamp(q)); ctx.new_path(); ctx.arc(x, y, rr, 0, 6.283); ctx.fill()
            font(ctx, 30 if not me else 36, "Black"); text(ctx, f"{k + 1}", x, y + 100 + 20 * hi_, A_(AMBER2 if me else MUTED, clamp(q)), align="center")
        chip(ctx, "INDIA: 8TH", 1335, 640 + 30, P(t, W_(32, "eighth") - 0.2, W_(32, "eighth") + 0.1), col=AMBER, size=34, fill=0.9, tcol=INK)
        # share of the world, 2005 and 2025
        sa = P(t, W_(32, "four") - 0.4, W_(32, "four"))
        for k, (yr, v, ts, src) in enumerate((("2005", 2.0, W_(33, "two", 0) - 0.3, "Economic Survey"), ("2025", 4.3, W_(32, "four") - 0.3, "WTO"))):
            q = P(t, ts, ts + 0.8, eio)
            if q <= 0: continue
            y = 760 + k * 80
            label(ctx, yr, 420, y + 38, q, 30, MUTED, 2, align="right")
            ctx.set_source_rgba(1, 1, 1, 0.08); rrect(ctx, 450, y, 1000, 50, 12); ctx.fill()
            col = (SLATE, GLOW)[k]
            ctx.set_source_rgba(*col[:3], 1); rrect(ctx, 450, y, max(20, 1000 * v / 5 * q), 50, 12); ctx.fill()
            font(ctx, 34, "Black"); text(ctx, f"{v:g}%", 470 + 1000 * v / 5 * q, y + 38, A_(WHITE, q))
            font(ctx, 18, "Bold"); text(ctx, src, 1475, y + 32, A_(MUTED, q))
        if sa > 0:
            font(ctx, 22, "Bold"); text(ctx, "share of the world's services exports", 960, 735, A_(MUTED, sa), align="center")
        ungroup(ctx, aa)
    ba = P(t, t34 - 0.3, t34 + 0.3)
    if ba > 0:
        group(ctx)
        label(ctx, "AT HOME: EVERY ₹100 OF VALUE INDIA PRODUCES", 960, 300, 1.0, 30, WHITE, 2)
        value_grid(ctx, 560, 360, 46, 56, P(t, W_(34, "fifty") - 0.4, W_(34, "fifty") + 1.0, LIN), GLOW, hexc("2A3550"), 1.0, gap=6)
        q = P(t, W_(34, "fifty") - 0.2, W_(34, "fifty") + 0.8)
        odo(ctx, "₹56", 1360, 560, 120, GLOW2, q)
        label(ctx, "FROM SERVICES", 1360, 620, q, 30, GLOW, 3)
        label(ctx, "THE BIGGEST PART", 1360, 680, P(t, W_(34, "biggest") - 0.3, W_(34, "biggest")), 24, MUTED, 3)
        font(ctx, 20, "Bold"); text(ctx, "share of gross value added, 2025-26 estimate", 1360, 720, A_(MUTED, q), align="center")
        ungroup(ctx, ba)
    ctx.restore()
    src_tag(ctx, SRC_WTO, P(t, t32, t32 + 0.4) * (1 - P(t, t33 - 0.3, t33)))
    src_tag(ctx, SRC_ES, P(t, t33 - 0.2, t33 + 0.2))
for _k in range(10): ev(L(32) + 0.2 + _k * 0.08, "blip", 0.15)
ev(W_(32, "eighth") - 0.3, "sonar", 0.45); ev(W_(32, "four") - 0.3, "slide", 0.35); ev(W_(33, "two", 0) - 0.3, "slide", 0.3)
ev(L(34) - 0.3, "whoosh", 0.3); ev(W_(34, "fifty") - 0.4, "fill", 0.35); ev(W_(34, "fifty") - 0.2, "tick", 0.35)


# =========================================================== H  the limits (35-42)
def scene_limits(ctx, t):
    t35, t36, t37, t38, t39, t40, t41, t42 = (L(i) for i in range(35, 43))
    ctx.save(); cam(ctx, t, [(t35 - 0.4, 1.0, 960, 540), (t36 - 0.3, 1.0, 960, 540), (t36 + 0.6, 0.92, 960, 560), (W_(37, "cut"), 0.94, 1000, 560), (t38 - 0.4, 0.93, 980, 560), (t38, 1.0, 960, 540),
                             (t39, 1.0, 960, 540), (t40, 1.0, 960, 540), (t41, 1.03, 960, 560), (t42, 1.0, 960, 540), (LE(42) + 0.3, 1.04, 960, 560)], wob=0.4)
    stage(ctx, 1.0, 0)
    q_heading(ctx, t, t35, t36 + 0.1, 3, "Where the limits are")
    # A (36-37): one thick cable carries half the work; big customers cut spending
    aa = P(t, t36 - 0.3, t36 + 0.3) * (1 - P(t, t38 - 0.4, t38))
    if aa > 0:
        group(ctx)
        ocean(ctx, t, 330, 740, 1.0, rays=0.5)
        coast(ctx, XL, 330, 740, 1.0, "left", "INDIA", "in")
        coast(ctx, XR, 330, 740, 1.0, "right", "", None)
        cut = P(t, W_(37, "cut") - 0.2, W_(37, "cut") + 1.2)
        thick = Cable(two_shore(XL, XR, 330, 740, 752, 0.4))
        thin = [Cable(two_shore(XL, XR, 330, 740, 752 + 40 + 24 * k, 1.3 + k, dy=6 + 5 * k)) for k in range(3)]
        for k, cb in enumerate(thin):
            cb.draw(ctx, 1.0, 0.5, 7, t + k)
            flow_pulses(ctx, cb, t, t36 + k * 0.7, ("ledger", "design"), 1.0, speed=0.1, s=14, gap=0.5)
        thick.draw(ctx, 1.0, 1.0 - 0.75 * cut, 24, t)
        sp = 0.1 * (1 - 0.7 * cut)
        flow_pulses(ctx, thick, t, t36, ("code", "headset", "code", "headset", "code", "headset"), 1.0 - 0.6 * cut, speed=0.1, s=26, gap=1 / 6)
        chip(ctx, "ABOUT HALF: COMPUTER AND INFORMATION SERVICES", 960, 890, P(t, W_(36, "half") - 0.3, W_(36, "half")), col=GLOW, size=28, fill=0.9, tcol=INK)
        ca_ = P(t, W_(37, "customers") - 0.3, W_(37, "customers"))
        if ca_ > 0:
            chip(ctx, "BIG CUSTOMERS IN AMERICA AND EUROPE", 1330, 400, ca_, col=WHITE, size=26, fill=0.9, tcol=INK)
            for k, fc in enumerate(("us", "gb", "de")): flag_circle(ctx, fc, 1500 + k * 60, 470, 22, ca_)
        if cut > 0:
            glow(ctx, 1840, 300, 260, CORAL, 0.25 * cut)
            chip(ctx, "SPENDING CUT", 1330, 540, cut, col=CORAL, size=30, fill=0.9, tcol=INK)
            chip(ctx, "INDIA FEELS IT QUICKLY", 560, 480, P(t, W_(37, "feels") - 0.3, W_(37, "feels")), col=AMBER, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    # B (38-39): a robot arm lifts routine tasks off the cable; government and industry talk
    ba = P(t, t38 - 0.3, t38 + 0.3) * (1 - P(t, t40 - 0.4, t40))
    if ba > 0:
        group(ctx)
        base = 760
        cb = Cable(bed_path(-200, W + 200, base, 3, 30, 0.9))
        cb.draw(ctx, 1.0, 1.0, 16, t)
        flow_pulses(ctx, cb, t, t38 - 1.0, ("ledger", "headset", "code", "ledger", "design", "headset"), 1.0, speed=0.06, s=26, gap=1 / 6)
        ra = P(t, W_(38, "artificial") - 0.4, W_(38, "artificial") + 0.2, eback)
        if ra > 0:
            ph = ((t - W_(38, "artificial")) * 0.45) % 1
            dn = 0.5 + 0.5 * math.cos(ph * 6.283)          # 1 = reaching down to the cable
            a1 = math.pi - 0.62 + 0.18 * math.sin(ph * 6.283); a2 = mix(0.2, 1.05, dn)
            bx, by = 1000, 300 - (1 - clamp(ra)) * 400
            robot_arm(ctx, bx, by, a1, a2, 170, 1.0, grip=1 - dn, ceiling=True)
            tx, ty = arm_tip(bx, by, a1, a2, 170)
            if t > W_(38, "routine") - 0.3 and dn < 0.7:
                pulse(ctx, tx, ty + 10, 24, ("ledger", "headset")[int((t - W_(38, "artificial")) * 0.45) % 2], 0.9, t, GLOW)
        chip(ctx, "NEW TECHNOLOGY", 960, 900, P(t, t38 - 0.1, t38 + 0.3) * (1 - P(t, W_(38, "routine") - 0.6, W_(38, "routine") - 0.3)), col=WHITE, size=30, fill=0.9, tcol=INK)
        chip(ctx, "AI CAN DO SOME ROUTINE TASKS", 960, 900, P(t, W_(38, "routine") - 0.3, W_(38, "routine")) * (1 - P(t, t39 - 0.3, t39)), col=CORAL, size=30, fill=0.9, tcol=INK)
        ga = P(t, t39 - 0.3, t39 + 0.3)
        if ga > 0:
            govt(ctx, 380, 600, 0.9, ga, col=hexc("8FB3E8"))
            tower(ctx, 1500, 600, 150, 300, 0.8, t, ga, seed=3)
            label(ctx, "GOVERNMENT", 380, 650, ga, 24, hexc("8FB3E8"), 3)
            label(ctx, "INDUSTRY", 1575, 650, ga, 24, AMBER2, 3)
            for k in range(2):
                q = P(t, t39 + 0.2 + k * 0.5, t39 + 0.5 + k * 0.5, eback)
                if q <= 0: continue
                x = (560, 1340)[k]; y = 360
                ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                work_icon(ctx, "advice", x, y, 50, (hexc("8FB3E8"), AMBER2)[k], 1.0)
                ctx.restore()
            chip(ctx, "TALKS ON HOW AI WILL CHANGE THE WORK", 960, 900, P(t, W_(39, "talking") - 0.3, W_(39, "talking")), col=AMBER, size=30, fill=0.9, tcol=INK)
            src_tag(ctx, SRC_AI, ga)
        ungroup(ctx, ba)
    # C (40-41): who the jobs are for
    ca = P(t, t40 - 0.3, t40 + 0.3) * (1 - P(t, t42 - 0.4, t42))
    if ca > 0:
        group(ctx)
        for k in range(2):
            x = 560 + k * 800; y = 580
            q = P(t, (t40 - 0.2, t41 - 0.2)[k], (t40 + 0.3, t41 + 0.3)[k], eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 350, y - 280, 700, 560, 1.0, r=26, accent=(GLOW if k == 0 else AMBER))
            if k == 0:
                tower(ctx, x - 270, y + 120, 150, 330, 0.9, t, 1.0, seed=4)
                for j in range(4):
                    fx_ = x - 40 + j * 80
                    figure(ctx, fx_, y + 120, 34, hexc("7FB8F0"), 1.0)
                    work_icon(ctx, "cap", fx_, y + 120 - 2.1 * 34 - 18, 18, AMBER2, P(t, W_(40, "education") - 0.3 + j * 0.08, W_(40, "education") + j * 0.08))
                lab = "GOOD JOBS, MOSTLY FOR STRONG SKILLS"
            else:
                field(ctx, x - 130, y + 120, 300, 1.0, t)
                shop(ctx, x + 180, y + 120, 70, 1.0)
                for j in range(9):
                    figure(ctx, x - 270 + j * 62, y + 210, 22, mixc(hexc("E0874A"), hexc("F0B27A"), (j % 3) / 2), 1.0, female=(j % 2 == 1))
                lab = "MILLIONS ON FARMS AND IN SMALL SHOPS"
            font(ctx, 26, "Black"); lines_in(ctx, lab, x, y - 210, 620, 32, A_(WHITE, 1))
            ctx.restore()
        chip(ctx, "THEY NEED JOBS WITHOUT A COMPUTER SCIENCE DEGREE", 960, 920 - 20, P(t, W_(41, "degree") - 0.6, W_(41, "degree") - 0.2), col=AMBER, size=28, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    # D (42): strong factories as well as strong services
    da = P(t, t42 - 0.3, t42 + 0.3)
    if da > 0:
        group(ctx)
        ocean(ctx, t, 470, 800, 1.0, rays=0.6)
        coast(ctx, XL + 160, 470, 800, 1.0, "left", "", None, station=False)
        factory(ctx, 200, 482, 50, 1.0, t, smoke=0.6, lit=0.6)
        cargo_ship(ctx, 1000 + 15 * (t - t42), 470, 0.5, t, 1.0)
        cb = Cable(two_shore(XL + 160, XR + 400, 470, 800, 816, 0.2))
        cb.draw(ctx, 1.0, 1.0, 14, t)
        flow_pulses(ctx, cb, t, t42 - 1, WORK_KINDS * 2, 1.0, speed=0.1, s=20, gap=0.125)
        chip(ctx, "MANY ECONOMISTS SAY", 960, 280, P(t, W_(42, "economists") - 0.3, W_(42, "economists")), size=24, fill=0.2)
        chip(ctx, "STRONG FACTORIES", 560, 360, P(t, W_(42, "factories") - 0.3, W_(42, "factories")), col=GOODS, size=32, fill=0.9, tcol=INK)
        chip(ctx, "AS WELL AS STRONG SERVICES", 1200, 900, P(t, W_(42, "services") - 0.3, W_(42, "services")), col=GLOW, size=32, fill=0.9, tcol=INK)
        ungroup(ctx, da)
    ctx.restore()
ev(L(36) - 0.2, "hum", 0.3); ev(W_(36, "half") - 0.3, "pop", 0.4); ev(W_(37, "cut") - 0.2, "powerdown", 0.5); ev(W_(37, "feels") - 0.3, "impact", 0.35)
ev(L(38) - 0.2, "whoosh", 0.3); ev(W_(38, "artificial") - 0.4, "servo", 0.5); ev(W_(38, "routine") - 0.2, "servo", 0.35)
ev(L(39) - 0.1, "pop", 0.35); ev(L(39) + 0.5, "pop", 0.3); ev(W_(39, "talking") - 0.2, "murmur", 0.3)
ev(L(40) - 0.2, "pop", 0.4); ev(W_(40, "education") - 0.3, "chime", 0.3); ev(L(41) - 0.2, "pop", 0.4); ev(W_(41, "farms") - 0.2, "leaf", 0.3)
ev(L(42) - 0.3, "whoosh", 0.3); ev(W_(42, "factories") - 0.3, "build", 0.35); ev(W_(42, "services") - 0.3, "blip", 0.4)
SHAKE.append((W_(37, "cut") - 0.05, 0.3))


# =========================================================== I  recap (43-46)
def scene_recap(ctx, t):
    t43, t44 = L(43), L(44)
    ctx.save(); cam(ctx, t, [(t43 - 0.4, 1.04, 960, 560), (t44, 1.0, 960, 540), (LE(46) + 0.6, 1.02, 960, 540)], wob=0.3)
    stage(ctx, 1.0, 0)
    headline(ctx, "Let us put it together", 300, t, t43 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t44 - 0.3, t44))
    cards = (("$421 bn OF SERVICES", "Almost as much as India's goods exports, 2025-26", 44),
             ("FASTER, AND A SURPLUS", "Services grew close to 9% and covered much of the goods gap", 45),
             ("SOFTWARE AND SKILLS", "Earnings lean on software, and the jobs need high skills", 46))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 560, 1.0, r=26, accent=GLOW)
        if k == 0:
            stack_blocks(ctx, x - 80, y + 60, 4.42, 110, 40, 1.0, "crate", t, gap=4)
            stack_blocks(ctx, x + 80, y + 60, 4.21, 110, 40, 1.0, "light", t, gap=4)
        elif k == 1:
            pit(ctx, x - 40, y - 60, 260, 150, 1.0)
            ctx.save(); ctx.rectangle(x - 170, y - 54 + 150 - 97, 260, 97); ctx.clip()
            for j in range(3): light_block(ctx, x - 140, y - 54 + 150 - (j + 1) * 32, 200, 28, 1.0, t=t, k=j)
            ctx.restore()
            arrow(ctx, x + 140, y + 60, x + 200, y - 120, 1.0, GLOW, 8, 22)
        else:
            cable_pie(ctx, x, y - 50, 95, (0.4903, 0.2948, 0.2149), (GLOW, AMBER, SLATE), [1, 1, 1], 1.0, t)
        font(ctx, 30, "Black"); lines_in(ctx, big, x, y + 150, 440, 34, A_(GLOW2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 200, 420, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(43) - 0.3, "riser", 0.35)
for _l in (44, 45, 46): ev(L(_l) - 0.3, "pop", 0.5)


# =========================================================== J  take-away (47-48)
def scene_take(ctx, t):
    t47, t48 = L(47), L(48)
    ha = P(t, t47 - 0.1, t47 + 0.3) * (1 - P(t, t48 - 0.4, t48))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t47 - 0.5, 1.0, 960, 540), (t48, 1.02, 960, 540)], wob=0.4)
        stage(ctx, 1.0, 0)
        headline(ctx, "One thing to take with you", 540, t, t47, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t48 - 0.2, t48 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t48 - 0.2, 0.95, 960, 565), (W_(48, "box") + 0.2, 0.93, 960, 570), (W_(48, "biggest"), 0.9, 960, 575), (LE(48) + 1.5, 0.87, 960, 580)], wob=0.3)
        group(ctx)
        ocean_world(ctx, t, 1.0, lit=1.0, ship_t0=t48)
        for k, cb in enumerate(CABS):
            flow_pulses(ctx, cb, t, t48 - 2 + k * 0.5, WORK_KINDS * 2, 1.0, speed=0.08, s=26 - k * 3, gap=0.125)
        ungroup(ctx, pa)
        ctx.restore()
        chip(ctx, "EXPORT WITHOUT SHIPPING A SINGLE BOX", 960, 470, P(t, W_(48, "export", 0) - 0.3, W_(48, "export", 0)), col=WHITE, size=40, fill=0.9, tcol=INK)
        chip(ctx, "INDIA'S BIGGEST EXPORT: ITS PEOPLE'S WORK", 960, 570, P(t, W_(48, "biggest") - 0.3, W_(48, "biggest")), col=GLOW, size=40, fill=0.9, tcol=INK)
ev(L(47) - 0.3, "riser", 0.4); ev(L(48) - 0.1, "underwater", 0.4); ev(W_(48, "export", 0) - 0.3, "chime", 0.4); ev(W_(48, "biggest") - 0.3, "datarun", 0.4)


# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(48) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB, RBI, WTO and the Economic Survey 2025-26. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(48) + 0.8, "chime", 0.5)


# =========================================================== edit plan
OUT_T = LE(48) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.6, scene_ocean, "sonar", 1.0), (L(10) - 0.3, scene_q, "cut", 0.18), (L(12) - 0.6, scene_what, "sonar", 1.0),
    (L(18) - 0.6, scene_big, "sonar", 1.0), (L(27) - 0.6, scene_bal, "focus", 0.7), (L(32) - 0.6, scene_world, "iris", 0.7),
    (L(35) - 0.6, scene_limits, "sonar", 1.0), (L(43) - 0.4, scene_recap, "zoom", 0.6), (L(47) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "Under the sea"), (L(10), "Three questions"), (L(12), "What it is"),
            (L(18), "How big"), (L(27), "The balance"), (L(32), "On the world stage"), (L(35), "The limits"),
            (L(43), "Recap"), (L(47), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(48) + 0.5, DUR + 1)]
QSPAN = [(L(12), L(18)), (L(18), L(35)), (L(35), L(43))]
QLAB = ("WHAT IT IS", "HOW BIG", "LIMITS")
TRACK_END = L(43)
TRACK_HIDE = [(L(12) - 0.6, L(13) + 0.2), (L(18) - 0.6, L(19) + 0.1), (L(35) - 0.6, L(36) + 0.1)]
LEAKS = [L(10) - 0.3, L(27) - 0.6, L(32) - 0.6, L(43) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(43), L(43) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "four"), W_(1, "four"), W_(19, "four", 1), W_(26, "one"), W_(28, "three"), W_(29, "two")]
AUD = dict(drops=[L(1) - 0.2, L(4) - 0.4, W_(28, "gap") - 0.5, W_(32, "eighth") - 0.5, W_(37, "cut") - 0.5],
           progB=[(L(27), L(35))], progC=L(35), intro=L(4),
           beat=[(L(13) + 0.4, L(18) - 0.4), (L(19), L(27) - 0.4), (L(32), L(35) - 0.4), (L(36), L(43) - 0.4), (L(44), L(47) - 0.4)],
           bass0=L(4) + 0.4, take=L(47),
           arp=[(L(5), L(10) - 0.4), (L(23), L(27) - 0.4), (LE(48) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(44) + 0.2], outro=LE(48) + 0.9)
