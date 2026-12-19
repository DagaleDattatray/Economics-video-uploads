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
from obj9 import coin, glass_box
from obj10 import money_bag
from obj12 import *
from objects import FLAT, proj, world_map
from fx3 import umbrella, any_flag

def src_rbi(ctx, a): src_tag(ctx, "Source: RBI Bulletin, Foreign Direct Investment Flows table, 2025-26 (provisional), Aug 2026", a)
def src_dpiit(ctx, a): src_tag(ctx, "Source: DPIIT FDI equity data 2025-26, as reported by Outlook Money, 5 Jun 2026", a)
def src_rbi25(ctx, a): src_tag(ctx, "Source: RBI Bulletin, May 2025, as reported by Business Standard", a)
def src_gov(ctx, a): src_tag(ctx, "Source: RBI Governor, 6 Jun 2025, as reported by Business Standard", a)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0, x=W / 2):
    kwords(ctx, s, x, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)

def mini_flag(ctx, code, cx, cy, r, a=1.0):
    """flags drawn in code for the ones not in the flag set"""
    if a <= 0: return
    if code in ("us", "jp", "in"): any_flag(ctx, code, cx, cy, r, a); return
    ctx.save(); ctx.arc(cx, cy, r, 0, 6.283); ctx.clip()
    if code == "sg":
        ctx.set_source_rgba(*hexc("EF3340")[:3], a); ctx.rectangle(cx - r, cy - r, 2 * r, r); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, a); ctx.rectangle(cx - r, cy, 2 * r, r); ctx.fill()
        ctx.arc(cx - r * 0.45, cy - r * 0.5, r * 0.32, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("EF3340")[:3], a); ctx.arc(cx - r * 0.33, cy - r * 0.5, r * 0.3, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, a)
        for k in range(5):
            an = -math.pi / 2 + k * 2 * math.pi / 5; ctx.arc(cx - r * 0.05 + math.cos(an) * r * 0.2, cy - r * 0.5 + math.sin(an) * r * 0.2, r * 0.05, 0, 6.283); ctx.fill()
    elif code == "nl":
        for k, c in enumerate(("AE1C28", "FFFFFF", "21468B")):
            ctx.set_source_rgba(*hexc(c)[:3], a); ctx.rectangle(cx - r, cy - r + k * 2 * r / 3, 2 * r, 2 * r / 3 + 1); ctx.fill()
    elif code == "mu":
        for k, c in enumerate(("EA2839", "1A206D", "FFD500", "00A551")):
            ctx.set_source_rgba(*hexc(c)[:3], a); ctx.rectangle(cx - r, cy - r + k * r / 2, 2 * r, r / 2 + 1); ctx.fill()
    ctx.restore()
    ctx.set_line_width(3); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

def india_path(ctx, cx, cy, size):
    for fid, rings in FLAT:
        if fid != "356": continue
        allp = np.concatenate(rings)
        lon0, lon1 = allp[:, 0].min(), allp[:, 0].max(); lat0, lat1 = allp[:, 1].min(), allp[:, 1].max()
        k = math.cos(math.radians((lat0 + lat1) / 2)); sc = size / max((lon1 - lon0) * k, lat1 - lat0)
        mx, my = (lon0 + lon1) / 2, (lat0 + lat1) / 2
        for r in rings:
            if len(r) < 30: continue
            xs = cx + (r[:, 0] - mx) * k * sc; ys = cy - (r[:, 1] - my) * sc
            ctx.move_to(xs[0], ys[0])
            for x, y in zip(xs[1:], ys[1:]): ctx.line_to(x, y)
            ctx.close_path()
        return cy - (lat1 - my) * sc, cy - (lat0 - my) * sc

def arc_pts(x0, y0, x1, y1, lift=0.3, n=60):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2; d = math.hypot(x1 - x0, y1 - y0)
    cx, cy = mx, my - d * lift
    return [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1) for u in [k / (n - 1) for k in range(n)]]

def draw_arc(ctx, pts, p, col, lw, a=1.0, t=0.0, dots=True):
    if p <= 0 or a <= 0: return
    m = max(2, int(len(pts) * clamp(p)))
    ctx.set_source_rgba(*col[:3], 0.85 * a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(*pts[0])
    for q in pts[1:m]: ctx.line_to(*q)
    ctx.stroke()
    if p >= 1 and dots:
        for k in range(3):
            u = (t * 0.45 + k / 3) % 1; i = int(u * (len(pts) - 1))
            coin(ctx, pts[i][0], pts[i][1], lw * 0.9 + 5, a)
    elif p < 1:
        x, y = pts[m - 1]; glow(ctx, x, y, 30, col, 0.5 * a)

# =========================================================== A  hook (lines 0-2): India fills up, then drains
IX, IY, ISZ = 1230, 590, 640
def scene_hook(ctx, t):
    t1, t2 = L(1), L(2)
    tn = wt(0, "ninety"); ts = wt(1, "seven")
    ctx.save(); cam(ctx, t, [(0, 1.08, 1100, 580), (t1, 1.0, 960, 560), (t2, 1.0, 960, 560), (L(3), 1.05, 1050, 560)], wob=0.5)
    # gauge on the left of the shape
    gx = IX - 420; top, bot = IY - ISZ / 2 + 10, IY + ISZ / 2 - 10
    fill_in = P(t, 0.8, tn + 0.9, eio); fill_out = P(t, ts - 1.4, ts + 0.3, eio)
    frac = 0.95 * fill_in - (0.95 - 0.07) * fill_out
    ga = P(t, 0.3, 0.9)
    if ga > 0:
        ctx.set_source_rgba(*MUTED[:3], 0.6 * ga); ctx.set_line_width(3); ctx.move_to(gx, bot); ctx.line_to(gx, top); ctx.stroke()
        font(ctx, 20, "Bold")
        for v in (0, 25, 50, 75, 100):
            y = bot - (bot - top) * v / 100
            ctx.move_to(gx - 12, y); ctx.line_to(gx, y); ctx.stroke()
            text(ctx, f"${v}", gx - 22, y + 7, A_(MUTED, ga), align="right")
        text(ctx, "BN", gx - 22, top - 34, A_(MUTED, ga), align="right", spacing=2)
    # silhouette
    pa = P(t, 0.1, 0.8)
    india_path(ctx, IX, IY, ISZ); ctx.set_source_rgba(*LAND[:3], 0.95 * pa); ctx.fill_preserve()
    ctx.set_source_rgba(*LANDS[:3], pa); ctx.set_line_width(3); ctx.stroke()
    if frac > 0.001:
        ctx.save(); india_path(ctx, IX, IY, ISZ); ctx.clip()
        yl = bot - (bot - top) * frac
        ctx.move_to(IX - 400, bot + 60)
        for x in range(IX - 400, IX + 420, 20): ctx.line_to(x, yl + 8 * math.sin(x * 0.02 + t * 3))
        ctx.line_to(IX + 420, bot + 60); ctx.close_path()
        lg = cairo.LinearGradient(0, yl, 0, bot); lg.add_color_stop_rgba(0, *AMBER2[:3], 0.95); lg.add_color_stop_rgba(1, *AMBER[:3], 0.85)
        ctx.set_source(lg); ctx.fill(); ctx.restore()
        ctx.set_source_rgba(*AMBER2[:3], 0.8); ctx.set_line_width(2); ctx.set_dash([10, 8])
        ctx.move_to(gx, yl); ctx.line_to(IX - 160, yl); ctx.stroke(); ctx.set_dash([])
    # money pouring in from the world (top left)
    if 0.8 < t < tn + 1.2:
        k_a = P(t, 0.8, 1.2) * (1 - P(t, tn + 0.8, tn + 1.2))
        for k in range(16):
            u = ((t - 0.8) * 0.9 + k / 16) % 1
            x = mix(520, IX - 20, u); y = mix(120, IY - 120, u) - 140 * math.sin(math.pi * u)
            coin(ctx, x, y, 13, k_a * clamp(u * 5) * clamp((1 - u) * 5))
    # money leaving (bottom right)
    if ts - 1.5 < t < ts + 0.8:
        k_a = P(t, ts - 1.5, ts - 1.1) * (1 - P(t, ts + 0.4, ts + 0.8))
        for k in range(16):
            u = ((t - ts) * 1.0 + k / 16) % 1
            x = mix(IX + 60, W + 120, u); y = mix(IY + 200, IY + 40, u) - 160 * math.sin(math.pi * u)
            coin(ctx, x, y, 13, k_a * clamp(u * 5) * clamp((1 - u) * 5))
    ctx.restore()
    # counters (screen space)
    ca = P(t, tn - 0.3, tn + 0.3)
    if ca > 0:
        font(ctx, 26, "Bold"); text(ctx, "CAME IN", 330, 420, A_(MUTED, ca), align="center", spacing=4)
        odometer(ctx, "$95 BN", 330, 510, 92, AMBER2, P(t, tn - 0.3, tn + 1.0))
    sa = P(t, ts - 0.2, ts + 0.4)
    if sa > 0:
        font(ctx, 26, "Bold"); text(ctx, "STAYED", 330, 650, A_(MUTED, sa), align="center", spacing=4)
        odometer(ctx, "$7 BN", 330, 740, 92, GREEN, P(t, ts - 0.2, ts + 0.9))
        font(ctx, 22, "Medium"); text(ctx, "net, after money went out", 330, 784, A_(MUTED, sa), align="center")
    src_rbi(ctx, P(t, tn, tn + 0.5) * (1 - P(t, t2 + 0.5, t2 + 1.0)))
    if t < tn - 0.5:
        headline(ctx, "Foreign money into India, 2025-26", 200, t, 0.3, 54, WHITE, hi={0, 1})
    if t > t2 - 0.3:
        headline(ctx, "Where did the rest go?", 200, t, t2 - 0.1, 66, WHITE, hi={4})
ev(0.3, "riser", 0.35); ev(0.8, "coins", 0.5); ev(1.6, "fill", 0.35); ev(wt(0, "ninety") - 0.3, "rise", 0.5)
ev(wt(1, "seven") - 1.4, "drain", 0.5); ev(wt(1, "seven") - 0.2, "pop", 0.5); ev(L(2) - 0.1, "whoosh", 0.35)

# =========================================================== B  what FDI is (lines 3-9)
def scene_what(ctx, t):
    t3, t4, t5, t6, t7, t8, t9, t10 = (L(i) for i in range(3, 11))
    ctx.save()
    cam(ctx, t, [(t3 - 0.3, 1.0, 960, 540), (t5 - 0.2, 1.0, 960, 540), (t5 + 0.6, 1.06, 960, 560), (t6 - 0.2, 1.0, 960, 540), (t9 - 0.3, 1.0, 960, 540), (t10, 1.03, 960, 540)], wob=0.4)
    # definition card (lines 3-4), shrinks to the top when the example comes in
    p = P(t, t3 - 0.1, t3 + 0.5, eback); d_out = P(t, t5 - 0.4, t5 + 0.1)
    if p > 0 and d_out < 1:
        a0 = 1 - d_out
        ctx.save(); ctx.translate(960, 400); SCs(ctx, clamp(p, 0, 1.1)); ctx.translate(-960, -400)
        panel(ctx, 380, 250, 1160, 330, a0, r=24, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, "THE WORD", 440, 312, A_(AMBER2, a0), spacing=5)
        font(ctx, 88, "Black"); text(ctx, "FDI", 440, 420, A_(WHITE, a0))
        font(ctx, 40, "Bold"); text(ctx, "foreign direct investment", 640, 418, A_(MUTED, a0))
        q = P(t, wt(4, "puts") - 0.2, wt(4, "puts") + 0.4)
        font(ctx, 32, "Medium"); text(ctx, "A company from one country puts money into a business", 440, 490, A_(WHITE, a0 * q))
        q2 = P(t, wt(4, "own") - 0.2, wt(4, "own") + 0.4)
        text(ctx, "in another, to ", 440, 536, A_(WHITE, a0 * q2))
        font(ctx, 32, "Black"); x2 = 440 + text_w(ctx, "in another, to ") + 6
        font(ctx, 32, "Medium"); x2 = 440 + text_w(ctx, "in another, to ")
        font(ctx, 32, "Black"); text(ctx, "own and run a real part of it", x2, 536, A_(AMBER2, a0 * q2))
        ctx.restore()
    # example: Japanese car maker builds a factory in India (line 5)
    e_in = P(t, t5 - 0.3, t5 + 0.4); e_out = P(t, t6 - 0.4, t6)
    ea = e_in * (1 - e_out)
    if ea > 0:
        ctx.set_source_rgba(*hexc("1A2640")[:3], ea); ctx.rectangle(-300, 760, W + 600, 500); ctx.fill()
        bp = P(t, t5, t5 + 1.2, eback)
        ctx.save(); ctx.translate(820, 760); SCs(ctx, 1, clamp(bp, 0, 1.1)); ctx.translate(-820, -760)
        plant_factory(ctx, 820, 760, 150, ea, t, lit=bp); ctx.restore()
        mini_flag(ctx, "jp", 470, 470, 52, ea * P(t, t5 - 0.1, t5 + 0.4, eback))
        mini_flag(ctx, "in", 820, 840, 40, ea * P(t, t5 + 0.6, t5 + 1.0, eback))
        arrow(ctx, 530, 500, 680, 620, P(t, t5 + 0.2, t5 + 0.9), AMBER2, lw=6, curve=0.25)
        font(ctx, 26, "Bold"); text(ctx, "CAR MAKER FROM JAPAN", 470, 395, A_(WHITE, ea), align="center", spacing=2)
        text(ctx, "FACTORY IN INDIA", 1230, 700, A_(AMBER2, ea * P(t, t5 + 0.8, t5 + 1.2)), align="left", spacing=2)
        q = P(t, wt(5, "buys") - 0.2, wt(5, "buys") + 0.3)
        chip(ctx, "or buys a big share of an Indian company", 1420, 760, ea * q, col=TEAL, size=26, fill=0.2, tcol=WHITE)
        example_tag(ctx, ea)
    # tree (FDI) versus birds (portfolio money), lines 6-8
    s_in = P(t, t6 - 0.3, t6 + 0.3); s_out = P(t, t9 - 0.4, t9)
    sa = s_in * (1 - s_out)
    if sa > 0:
        ctx.set_source_rgba(*hexc("1A2640")[:3], sa); ctx.rectangle(-300, 760, W + 600, 500); ctx.fill()
        # birds on a stock screen (left)
        stock_screen(ctx, 560, 560, 620, 300, t, sa, red=P(t, wt(7, "leave") - 0.3, wt(7, "leave") + 1.2))
        perch = [(330 + k * 64, 402) for k in range(8)]
        tf = wt(7, "leave") - 0.2
        if t < tf:
            for k, (x, y) in enumerate(perch): bird(ctx, x, y + 2 * math.sin(t * 3 + k), 24, 0.3, sa)
        else: flock(ctx, t, tf, perch, 900, -700, sa, 24)
        font(ctx, 30, "Black"); text(ctx, "PORTFOLIO MONEY", 560, 790, A_(PORT_C, sa * P(t, wt(7, "portfolio") - 0.2, wt(7, "portfolio") + 0.3)), align="center", spacing=2)
        font(ctx, 24, "Bold"); text(ctx, "shares bought to sell later", 560, 830, A_(WHITE, sa * P(t, wt(7, "portfolio"), wt(7, "portfolio") + 0.4)), align="center")
        qd = P(t, wt(7, "day") - 0.2, wt(7, "day") + 0.3)
        chip(ctx, "CAN LEAVE IN A DAY", 560, 880, sa * qd, col=PORT_C, size=26, fill=0.22, tcol=WHITE)
        # tree (right)
        tp = P(t, t6 - 0.1, t6 + 0.8, eback)
        ctx.save(); ctx.translate(1360, 760); SCs(ctx, clamp(tp, 0, 1.1)); ctx.translate(-1360, -760)
        tree(ctx, 1360, 760, 150, sa, roots=P(t, t8 - 0.3, t8 + 1.0), t=t); ctx.restore()
        font(ctx, 30, "Black"); text(ctx, "FDI", 1720, 520, A_(FDI_C, sa * tp), align="center", spacing=2)
        font(ctx, 24, "Bold"); text(ctx, "a stake in a real business", 1720, 556, A_(WHITE, sa * tp), align="center")
        qy = P(t, wt(8, "years") - 0.3, wt(8, "years") + 0.3)
        chip(ctx, "USUALLY STAYS FOR YEARS", 1360, 880, sa * qy, col=GREEN, size=26, fill=0.22, tcol=WHITE)
    ctx.restore()
    # three questions (line 9)
    if t > t9 - 0.4:
        a9 = P(t, t9 - 0.3, t9 + 0.2)
        headline(ctx, "Three questions", 420, t, t9 - 0.2, 80, WHITE, hi={0})
        qchips(ctx, t, [("1  WHERE IT COMES FROM", wt(9, "where") - 0.1), ("2  WHY IT GOES BACK OUT", wt(9, "why") - 0.1), ("3  DOES WHAT STAYS MATTER", wt(9, "does") - 0.1)], 580, a9)
ev(L(3) - 0.1, "pop", 0.5); ev(L(5) - 0.2, "whoosh", 0.4); ev(L(5), "build", 0.45); ev(L(5) + 0.3, "hammer", 0.3)
ev(L(6) - 0.2, "slide", 0.35); ev(L(6), "grow", 0.4) if False else None
ev(wt(7, "leave") - 0.2, "birds", 0.55); ev(L(8) - 0.2, "rise", 0.35)
for _w in ("where", "why", "does"): ev(wt(9, _w) - 0.1, "pop", 0.5)

# =========================================================== C  where it comes from (lines 10-15): world map
IND = proj(78.9, 22.5)
SRC = [("sg", "SINGAPORE", 103.8, 1.35, 19.8, 12, "~$20 BN", (40, 70)),
       ("us", "UNITED STATES", -98.0, 39.0, 11.17, 13, "~$11 BN", (0, -70)),
       ("mu", "MAURITIUS", 57.5, -20.2, 6.57, 14, "~$6.6 BN", (-40, 70)),
       ("jp", "JAPAN", 138.0, 36.0, 3.74, 14, "~$3.7 BN", (20, -70)),
       ("nl", "NETHERLANDS", 5.3, 52.1, 3.37, 14, "~$3.4 BN", (-20, -70))]
def src_time(i):
    nm, li = SRC[i][1], SRC[i][5]
    key = {"SINGAPORE": "singapore", "UNITED STATES": "united", "MAURITIUS": "mauritius", "JAPAN": "japan", "NETHERLANDS": "netherlands"}[nm]
    return wt(li, key) - 0.2
def scene_from(ctx, t):
    t10, t11, t12, t13, t14, t15, t16 = (L(i) for i in range(10, 17))
    ctx.save()
    cam(ctx, t, [(t10 - 0.3, 1.0, 960, 560), (t11, 1.0, 960, 560), (t12, 1.12, 1200, 560), (t13, 1.05, 900, 520), (t14, 1.1, 1100, 520), (t15, 1.0, 960, 560), (t16, 1.0, 960, 560)], wob=0.4)
    world_map(ctx, {"356": (P(t, t10, t10 + 0.6), AMBER)}, 1.0)
    glow(ctx, IND[0], IND[1], 90, AMBER, 0.25 * P(t, t10, t10 + 0.6))
    hub = P(t, t15 - 0.2, t15 + 0.3)
    for i, (code, nm, lon, lat, v, li, lab, off) in enumerate(SRC):
        ts_ = src_time(i)
        p = P(t, ts_, ts_ + 0.9, eio)
        if p <= 0: continue
        x0, y0 = proj(lon, lat)
        pts = arc_pts(x0, y0, IND[0], IND[1], lift=0.25 if i else -0.35)
        draw_arc(ctx, pts, p, FDI_C, 3 + v * 0.55, 1 - 0.5 * hub, t)
        fa = P(t, ts_ - 0.1, ts_ + 0.3, eback)
        mini_flag(ctx, code, x0, y0, 26 * clamp(fa, 0, 1.15), 1.0)
        la = P(t, ts_ + 0.3, ts_ + 0.7) * (1 - 0.8 * hub * (code not in ("sg", "mu")))
        if la > 0:
            lx, ly = x0 + off[0], y0 + off[1]
            font(ctx, 22, "Bold"); w_ = max(text_w(ctx, nm, 2), 120) + 40
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * la); rrect(ctx, lx - w_ / 2, ly - 42, w_, 84, 14); ctx.fill()
            text(ctx, nm, lx, ly - 10, A_(MUTED, la), align="center", spacing=2)
            font(ctx, 32, "Black"); text(ctx, lab, lx, ly + 28, A_(WHITE, la), align="center")
            if code == "us":
                q = P(t, wt(13, "double") - 0.2, wt(13, "double") + 0.3)
                chip(ctx, "2x THE YEAR BEFORE", lx, ly + 76, q * (1 - hub), col=GREEN, size=22, fill=0.25, tcol=WHITE)
    # hub: money from far away passes through Singapore or Mauritius (line 15)
    if hub > 0:
        sg = proj(103.8, 1.35); eu = proj(-0.1, 51.5); us = proj(-74, 40.7)
        u = P(t, wt(15, "many") - 0.3, wt(15, "many") + 2.2, eio)
        legs = [arc_pts(us[0], us[1], sg[0], sg[1], lift=0.12), arc_pts(sg[0], sg[1], IND[0], IND[1], lift=-0.35)]
        for k, pts in enumerate(legs):
            ctx.set_source_rgba(*AMBER2[:3], 0.7 * hub); ctx.set_line_width(4); ctx.set_dash([14, 10])
            ctx.move_to(*pts[0])
            for q in pts[1:]: ctx.line_to(*q)
            ctx.stroke(); ctx.set_dash([])
        pts = legs[0] + legs[1]
        i = min(len(pts) - 1, int(u * (len(pts) - 1)))
        px, py = pts[i]
        parcel(ctx, px, py - 30, 0.55, hub)
        if u > 0.5: sticker(ctx, px + 60, py - 80, 0.75, hub * P(t, wt(15, "many") + 0.9, wt(15, "many") + 1.2, eback))
        font(ctx, 22, "Bold"); text(ctx, "GLOBAL FUND", us[0], us[1] + 60, A_(WHITE, hub), align="center", spacing=2)
    ctx.restore()
    # screen-space headline
    a11 = P(t, t11 - 0.2, t11 + 0.3) * (1 - P(t, t15 - 0.5, t15 - 0.1))
    if a11 > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * a11); rrect(ctx, 80, 230, 620, 190, 22); ctx.fill()
        font(ctx, 22, "Bold"); text(ctx, "NEW FDI AS FRESH SHARES, 2025-26", 110, 280, A_(MUTED, a11), spacing=2)
        odometer(ctx, "~$59 BN", 110, 370, 80, AMBER2, P(t, wt(11, "fifty") - 0.3, wt(11, "fifty") + 0.9), align="left")
        font(ctx, 20, "Medium"); text(ctx, "government count (DPIIT)", 110, 402, A_(MUTED, a11))
    if hub > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82 * hub); rrect(ctx, 80, 230, 760, 150, 22); ctx.fill()
        font(ctx, 36, "Black"); text(ctx, "The country on paper", 110, 290, A_(WHITE, hub))
        text(ctx, "is not always where it began", 110, 340, A_(AMBER2, hub * P(t, wt(15, "paper") - 0.2, wt(15, "paper") + 0.3)))
    src_dpiit(ctx, P(t, t11, t11 + 0.5))
ev(L(10) - 0.2, "riser", 0.3)
for _i in range(5): ev(src_time(_i), "plane" if _i == 1 else "whoosh", 0.35); ev(src_time(_i) + 0.85, "pop", 0.4)
ev(wt(11, "fifty") - 0.3, "rise", 0.4); ev(wt(13, "double") - 0.2, "ding", 0.4)
ev(wt(15, "many") - 0.3, "plane", 0.4); ev(wt(15, "many") + 0.9, "stamp", 0.45)

# =========================================================== D  where it lands (lines 16-17)
def scene_lands(ctx, t):
    t16, t17, t18 = L(16), L(17), L(18)
    ctx.save(); cam(ctx, t, [(t16 - 0.3, 1.04, 960, 560), (t17, 1.0, 960, 540), (t18, 1.03, 960, 540)], wob=0.4)
    font(ctx, 24, "Bold"); text(ctx, "WHERE IT LANDED, APRIL TO DECEMBER 2025", 520, 290, A_(MUTED, P(t, t16 - 0.2, t16 + 0.3)), align="center", spacing=3)
    for k, (lab, v, kd, w_) in enumerate((("SOFTWARE AND HARDWARE", 13.94, "chip", "software"), ("SERVICES", 10.0, "business", "services"))):
        ts_ = wt(16, w_) - 0.3
        q = P(t, ts_, ts_ + 0.6, eback)
        if q <= 0: continue
        y = 420 + k * 220
        panel(ctx, 140, y - 80, 760, 180, clamp(q), r=20, accent=FDI_C)
        icon(ctx, kd, 240, y + 10, 46, FDI_C, clamp(q))
        font(ctx, 26, "Bold"); text(ctx, lab, 320, y - 18, A_(WHITE, clamp(q)), spacing=1)
        bw = 520 * v / 14.0 * clamp(q)
        ctx.set_source_rgba(*FDI_C[:3], 0.9); rrect(ctx, 320, y + 6, bw, 34, 10); ctx.fill()
        font(ctx, 30, "Black"); text(ctx, f"~${v:.0f} BN", 330 + bw + 10 if bw < 400 else 320 + bw - 12, y + 35, A_(WHITE if bw < 400 else INK, clamp(q)), align="left" if bw < 400 else "right")
    # states
    sa = P(t, t17 - 0.2, t17 + 0.3)
    if sa > 0:
        font(ctx, 24, "Bold"); text(ctx, "MOST OF IT WENT TO A FEW STATES", 1400, 290, A_(MUTED, sa), align="center", spacing=3)
        india_path(ctx, 1400, 600, 520); ctx.set_source_rgba(*LAND[:3], sa); ctx.fill_preserve(); ctx.set_source_rgba(*LANDS[:3], sa); ctx.set_line_width(2); ctx.stroke()
        for k, (nm, x, y, w_) in enumerate((("MAHARASHTRA", 1300, 640, "maharashtra"), ("KARNATAKA", 1330, 760, "karnataka"))):
            ts_ = wt(17, w_) - 0.2
            q = P(t, ts_, ts_ + 0.5, eback)
            if q <= 0: continue
            glow(ctx, x, y, 60, AMBER, 0.4 * clamp(q))
            ctx.set_source_rgba(*AMBER[:3], clamp(q)); ctx.arc(x, y, 14 * clamp(q, 0, 1.2), 0, 6.283); ctx.fill()
            lx = 1560
            ctx.set_source_rgba(*AMBER2[:3], 0.7 * clamp(q)); ctx.set_line_width(2); ctx.move_to(x + 14, y); ctx.line_to(lx - 10, y); ctx.stroke()
            font(ctx, 52, "Black"); text(ctx, str(k + 1), lx + 10, y + 18, A_(AMBER, clamp(q)))
            font(ctx, 28, "Black"); text(ctx, nm, lx + 56, y + 12, A_(WHITE, clamp(q)), spacing=1)
    ctx.restore()
    src_tag(ctx, "Source: DPIIT data, as reported by Outlook Money, 5 Jun 2026", P(t, t16, t16 + 0.5))
for _w in ("software", "services"): ev(wt(16, _w) - 0.3, "pop", 0.5); ev(wt(16, _w) - 0.1, "slide", 0.3)
for _w in ("maharashtra", "karnataka"): ev(wt(17, _w) - 0.2, "pin", 0.45)

# =========================================================== E  profits put back in (lines 18-20)
def scene_profit(ctx, t):
    t18, t19, t20, t21 = L(18), L(19), L(20), L(21)
    ctx.save(); cam(ctx, t, [(t18 - 0.3, 1.06, 700, 600), (t19, 1.0, 760, 560), (t20 - 0.3, 1.0, 760, 560), (t20 + 0.6, 1.0, 960, 540)], wob=0.4)
    fa = 1 - P(t, t20 - 0.3, t20 + 0.2)
    ctx.set_source_rgba(*hexc("1A2640")[:3], fa); ctx.rectangle(-300, 800, W + 600, 500); ctx.fill()
    plant_factory(ctx, 640, 800, 140, fa, t, lit=1.0)
    font(ctx, 24, "Bold"); text(ctx, "FOREIGN COMPANY ALREADY IN INDIA", 640, 860, A_(MUTED, fa), align="center", spacing=2)
    # profit coins rise from the factory; most loop back in
    tp = wt(19, "profits") - 0.3
    if t > tp:
        for k in range(14):
            u = ((t - tp) * 0.5 + k / 14) % 1
            back = (k % 5) != 0
            if back:   # up, over and back down into the roof
                x = 640 + 260 * math.sin(math.pi * u) ; y = 560 - 260 * math.sin(math.pi * u * 0.98)
                x = mix(700, 520, u) + 240 * math.sin(math.pi * u)
            else:
                x = mix(700, 1100, u); y = 560 - 300 * u
            if fa > 0: coin(ctx, x, y, 16, fa * clamp(u * 6) * clamp((1 - u) * 6) * P(t, tp, tp + 0.4))
        if fa > 0: arrow(ctx, 760, 520, 560, 560, P(t, wt(19, "invest") - 0.3, wt(19, "invest") + 0.6) * fa, GREEN, lw=7, curve=-0.6)
    q = P(t, wt(19, "twenty") - 0.3, wt(19, "twenty") + 0.3)
    if q > 0:
        ctx.save(); ctx.translate(0, -P(t, t20 - 0.3, t20 + 0.3) * 40)
        font(ctx, 24, "Bold"); text(ctx, "PROFITS PUT BACK IN, 2025-26", 1300, 380, A_(MUTED, q * fa), align="center", spacing=3)
        odometer(ctx, "~$26 BN", 1300, 480, 96, GREEN, P(t, wt(19, "twenty") - 0.3, wt(19, "twenty") + 1.0))
        ctx.restore()
    # RBI wider count: a stacked bar
    sa = P(t, t20 - 0.2, t20 + 0.4)
    if sa > 0:
        x0, y0, bw, hh = 260, 650, 1400, 90
        font(ctx, 24, "Bold"); text(ctx, "THE RESERVE BANK'S WIDER COUNT OF MONEY COMING IN", x0, y0 - 40, A_(AMBER2, sa), spacing=3)
        segs = [("FRESH SHARES", 62.3, FDI_C, "adds"), ("PROFITS PUT BACK IN", 25.7, GREEN, "profits"), ("LOANS FROM PARENT", 6.9, TEAL, "loans")]
        x = x0
        for k, (lab, v, col, w_) in enumerate(segs):
            ts_ = wt(20, w_) - 0.2
            q = P(t, ts_, ts_ + 0.5, eio)
            if q <= 0: x += bw * v / 94.8; continue
            ww = bw * v / 94.8 * q
            ctx.set_source_rgba(*col[:3], 0.92 * sa); ctx.rectangle(x, y0, ww, hh); ctx.fill()
            font(ctx, 20 if v < 10 else 24, "Black")
            if v > 10: text(ctx, lab, x + 20, y0 + 40, A_(INK, sa * q), spacing=1); text(ctx, f"~${v:.0f} BN", x + 20, y0 + 72, A_(INK, sa * q))
            else:
                text(ctx, lab, x + ww - 4, y0 + hh + 40, A_(TEAL, sa * q), align="right", spacing=1); text(ctx, f"~${v:.0f} BN", x + ww / 2, y0 + 58, A_(INK, sa * q), align="center")
            x += bw * v / 94.8
        tq = P(t, wt(20, "ninety") - 0.3, wt(20, "ninety") + 0.4)
        if tq > 0:
            ctx.set_source_rgba(*AMBER2[:3], tq); ctx.set_line_width(4)
            ctx.move_to(x0, y0 + hh + 70); ctx.line_to(x0, y0 + hh + 84); ctx.line_to(x0 + bw, y0 + hh + 84); ctx.line_to(x0 + bw, y0 + hh + 70); ctx.stroke()
            odometer(ctx, "~$95 BN IN TOTAL", W / 2, y0 + hh + 150, 56, AMBER2, P(t, wt(20, "ninety") - 0.3, wt(20, "ninety") + 0.9))
        font(ctx, 20, "Medium"); text(ctx, "The RBI counts fresh shares a little differently from the government, so its figure is not the same as $59 BN", W / 2, y0 + hh + 196, A_(MUTED, sa * P(t, t20 + 1.5, t20 + 2.0)), align="center")
    ctx.restore()
    if t < t19 + 0.5:
        headline(ctx, "One more piece", 230, t, t18, 64, WHITE, hi={2}, a=1 - P(t, t19 - 0.2, t19 + 0.3))
    src_rbi(ctx, P(t, wt(19, "twenty") - 0.2, wt(19, "twenty") + 0.3))
ev(L(18) - 0.2, "pop", 0.4); ev(wt(19, "profits") - 0.3, "coins", 0.5); ev(wt(19, "invest") - 0.3, "whooshup", 0.35); ev(wt(19, "twenty") - 0.3, "rise", 0.4)
for _w in ("adds", "profits", "loans"): ev(wt(20, _w) - 0.2, "slide", 0.4)
ev(wt(20, "ninety") - 0.3, "ding", 0.45)

# =========================================================== F  question two card (lines 21-22)
def q_card(ctx, t, t0, num, l1, l2, hi1=None, hi2=None):
    p = P(t, t0 - 0.1, t0 + 0.5, eback)
    if p <= 0: return
    ctx.save(); ctx.translate(W / 2, 360); SCs(ctx, clamp(p, 0, 1.12)); ctx.translate(-W / 2, -360)
    ctx.set_source_rgba(*AMBER[:3], 0.18); ctx.arc(W / 2, 360, 110, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 1); ctx.set_line_width(6); ctx.arc(W / 2, 360, 110, 0, 6.283); ctx.stroke()
    font(ctx, 130, "Black"); text(ctx, str(num), W / 2, 408, A_(AMBER2, 1), align="center")
    ctx.restore()
    font(ctx, 28, "Bold"); text(ctx, f"QUESTION {num}", W / 2, 540, A_(MUTED, clamp(p)), align="center", spacing=8)
    kwords(ctx, l1, W / 2, 650, t, t0 + 0.2, 84, WHITE, weight="Black", hi=hi1)
    if l2: kwords(ctx, l2, W / 2, 760, t, t0 + 0.4, 84, WHITE, weight="Black", hi=hi2)
def scene_q2(ctx, t):
    ctx.save(); cam(ctx, t, [(L(21) - 0.3, 1.0, 960, 540), (L(23), 1.05, 960, 540)], wob=0.4)
    q_card(ctx, t, L(21), 2, "Why does so much", "go back out?", hi1={3}, hi2={1, 2})
    ctx.restore()
ev(L(21) - 0.1, "pop", 0.6); ev(L(22) - 0.2, "swish", 0.35)

# =========================================================== G  the revolving door (lines 23-32)
DA = 700; DB = 1480; BASE = 800
def room(ctx, x0, x1, a, t, lit=1.0, label="INDIA", stay=0, stay_col=STAY_C):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("162441")[:3], a); ctx.rectangle(x0, 400, x1 - x0, BASE - 400); ctx.fill()
    lg = cairo.LinearGradient(0, 400, 0, BASE); lg.add_color_stop_rgba(0, *AMBER[:3], 0.0); lg.add_color_stop_rgba(1, *AMBER[:3], 0.10 * lit * a)
    ctx.set_source(lg); ctx.rectangle(x0, 400, x1 - x0, BASE - 400); ctx.fill()
    ctx.set_source_rgba(*LANDS[:3], a); ctx.set_line_width(4); ctx.rectangle(x0, 400, x1 - x0, BASE - 400); ctx.stroke()
    font(ctx, 34, "Black"); text(ctx, label, (x0 + x1) / 2, 460, A_(AMBER2, a), align="center", spacing=8)
def scene_door(ctx, t):
    t23, t24, t25, t26, t27, t28, t29, t30, t31, t32, t33 = (L(i) for i in range(23, 34))
    ctx.save()
    cam(ctx, t, [(t23 - 0.4, 1.2, DA, 560), (t24, 1.0, 900, 560), (t26, 1.0, 900, 560), (t27, 1.08, 760, 560), (t28, 1.0, 960, 540),
                 (t30, 1.0, 960, 540), (t31, 0.95, 1100, 560), (t33, 0.95, 1100, 560)], wob=0.5)
    ang = (t - t23) * 1.4 if t > t23 else 0
    # world (left), India (middle), abroad (right)
    ctx.set_source_rgba(*hexc("1A2640")[:3], 1); ctx.rectangle(-600, BASE, W + 1400, 600); ctx.fill()
    room(ctx, DA + 190, DB - 190 if t > t30 - 0.4 else DA + 1000, 1.0, t, label="INDIA")
    font(ctx, 30, "Black"); text(ctx, "THE WORLD", 250, 460, A_(MUTED, 1), align="center", spacing=8)
    # door A
    revolving_door(ctx, DA, BASE, 170, 380, ang, 1.0, label="FOREIGN INVESTORS", glow_=P(t, t23, t23 + 0.6) * (1 - P(t, t24 + 1, t24 + 2)))
    # lanes through door A: in (front, left to right), out (behind, right to left)
    la_in = P(t, t24 - 0.3, t24 + 0.3); la_out = P(t, wt(24, "out") - 0.4, wt(24, "out"))
    lane(ctx, t, -200, DA - 150, BASE + 70, 34, IN_C, 5, 120, la_in, seed=1)
    lane(ctx, t, DA + 150, DA + 420, BASE + 70, 34, IN_C, 3, 120, la_in, seed=2)
    lane(ctx, t, DA + 130, DA + 340, BASE - 20, 28, OUT_C, 2, 120, la_out * 0.9, seed=3)
    lane(ctx, t, DA - 160, -200, BASE - 20, 28, OUT_C, 4, 120, la_out * 0.9, seed=4)
    # people who stay inside (green)
    st_a = P(t, wt(25, "left") - 0.4, wt(25, "left") + 0.2)
    for k in range(5):
        x = DA + 470 + k * 70 if t < t30 - 0.4 else DA + 330 + k * 60
        figure(ctx, x, BASE - 40, 30, STAY_C, st_a * P(t, wt(25, "left") - 0.3 + k * 0.08, wt(25, "left") + k * 0.08), female=k % 2 == 1)
    if st_a > 0:
        font(ctx, 22, "Bold"); text(ctx, "STAYED INSIDE", (DA + 610) if t < t30 - 0.4 else DA + 450, BASE - 130, A_(STAY_C, st_a), align="center", spacing=2)
    # door B (Indian companies going abroad), from line 30
    bb = P(t, t30 - 0.3, t30 + 0.6, eback)
    if bb > 0:
        ctx.save(); ctx.translate(DB, BASE); SCs(ctx, clamp(bb, 0, 1.08)); ctx.translate(-DB, -BASE)
        revolving_door(ctx, DB, BASE, 150, 340, -ang * 1.1, 1.0, label="INDIAN COMPANIES", sign_col=ABROAD_C, col=hexc("FFD58A"))
        ctx.restore()
        font(ctx, 30, "Black"); text(ctx, "ABROAD", DB + 420, 460, A_(MUTED, bb), align="center", spacing=8)
        lb = P(t, wt(31, "invest") - 0.4, wt(31, "invest"))
        lane(ctx, t, DB - 360, DB - 140, BASE + 70, 30, ABROAD_C, 3, 120, lb, seed=5)
        lane(ctx, t, DB + 140, DB + 700, BASE + 70, 30, ABROAD_C, 5, 120, lb, seed=6)
    ctx.restore()
    # counters (screen space, top)
    ca = P(t, t24 + 0.3, t24 + 0.8)
    if ca > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.78 * ca); rrect(ctx, 90, 220, 1740, 130, 24); ctx.fill()
        font(ctx, 22, "Bold"); text(ctx, "CAME IN", 300, 268, A_(MUTED, ca), align="center", spacing=3)
        odometer(ctx, "~$95 BN", 300, 330, 54, IN_C, P(t, t24 + 0.3, t24 + 1.2))
        oa = P(t, wt(26, "fifty") - 0.3, wt(26, "fifty") + 0.2)
        if oa > 0:
            font(ctx, 22, "Bold"); text(ctx, "TAKEN HOME", 760, 268, A_(MUTED, oa), align="center", spacing=3)
            odometer(ctx, "~$54 BN", 760, 330, 54, OUT_C, P(t, wt(26, "fifty") - 0.3, wt(26, "fifty") + 0.9))
        ba = P(t, wt(32, "thirty") - 0.3, wt(32, "thirty") + 0.2)
        if ba > 0:
            font(ctx, 22, "Bold"); text(ctx, "SENT ABROAD BY INDIAN FIRMS", 1260, 268, A_(MUTED, ba), align="center", spacing=3)
            odometer(ctx, "~$34 BN", 1260, 330, 54, ABROAD_C, P(t, wt(32, "thirty") - 0.3, wt(32, "thirty") + 0.9))
        ka = P(t, wt(25, "left") - 0.3, wt(25, "left") + 0.3)
        font(ctx, 22, "Bold"); text(ctx, "LEFT INSIDE", 1640, 268, A_(MUTED, ca * ka), align="center", spacing=3)
        font(ctx, 54, "Black"); text(ctx, "?", 1640, 330, A_(STAY_C, ca * ka), align="center")
    # repatriation definition (line 27)
    da = P(t, t27 - 0.2, t27 + 0.3) * (1 - P(t, t28 - 0.4, t28))
    if da > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85 * da); rrect(ctx, 360, 410, 1200, 150, 24); ctx.fill()
        font(ctx, 40, "Black"); text(ctx, "Repatriation", 400, 470, A_(OUT_C, da))
        font(ctx, 30, "Medium"); text(ctx, "foreign investors sell their stake and take the money home", 400, 525, A_(WHITE, da))
    # example: a fund exits when a start up lists (lines 28-29)
    ea = P(t, t28 - 0.3, t28 + 0.3) * (1 - P(t, t30 - 0.5, t30 - 0.1))
    if ea > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.9 * ea); rrect(ctx, 520, 400, 880, 440, 28); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.12 * ea); ctx.set_line_width(2); rrect(ctx, 520, 400, 880, 440, 28); ctx.stroke()
        tb = wt(28, "lists") - 0.2
        swing = 0.35 * math.sin((t - tb) * 14) * math.exp(-max(0, t - tb) * 2.5) if t > tb else 0
        bell(ctx, 700, 560, 70, swing, ea)
        font(ctx, 24, "Bold"); text(ctx, "START UP LISTS ON", 700, 700, A_(WHITE, ea), align="center", spacing=2)
        text(ctx, "THE STOCK MARKET", 700, 732, A_(WHITE, ea), align="center", spacing=2)
        font(ctx, 20, "Bold"); text(ctx, "8 YEARS AFTER THE FUND CAME IN", 700, 780, A_(MUTED, ea), align="center", spacing=1)
        wx = mix(1060, 1340, P(t, wt(28, "sells") - 0.2, wt(28, "sells") + 2.5))
        walker(ctx, wx, 740, 44, OUT_C, ea, t, prop="case")
        money_bag(ctx, wx - 60, 690, 0.45, ea * P(t, wt(28, "sells") - 0.2, wt(28, "sells") + 0.3), label="$")
        font(ctx, 22, "Bold"); text(ctx, "FUND SELLS ITS SHARES", 1180, 500, A_(OUT_C, ea * P(t, wt(28, "sells") - 0.2, wt(28, "sells") + 0.3)), align="center", spacing=2)
        nq = P(t, t29 - 0.2, t29 + 0.3)
        if nq > 0:
            tick_mark(ctx, 1000, 600, 34, nq, GREEN)
            chip(ctx, "the normal end of a good investment", 960, 815, nq, col=GREEN, size=26, fill=0.25, tcol=WHITE)
        example_tag(ctx, ea, x=1380, y=450)
    src_rbi(ctx, P(t, wt(26, "fifty"), wt(26, "fifty") + 0.5) * (1 - P(t, t28 - 0.4, t28)) + P(t, wt(32, "thirty"), wt(32, "thirty") + 0.5))
ev(L(23) + 0.3, "revolve", 0.5); ev(L(24) - 0.2, "steps", 0.4); ev(wt(24, "out") - 0.3, "steps", 0.35); ev(wt(25, "left") - 0.3, "pop", 0.45)
ev(wt(26, "fifty") - 0.3, "rise", 0.4); ev(L(27) - 0.2, "pop", 0.4); ev(L(28) - 0.2, "whoosh", 0.35); ev(wt(28, "lists") - 0.2, "bell", 0.55)
ev(L(29) - 0.1, "ding", 0.35); ev(L(30) - 0.2, "revolve", 0.4); ev(wt(32, "thirty") - 0.3, "rise", 0.4)

# =========================================================== H  what stays: waterfall (lines 33-35)
def scene_net(ctx, t):
    t33, t34, t35, t36 = L(33), L(34), L(35), L(36)
    ctx.save(); cam(ctx, t, [(t33 - 0.3, 1.03, 960, 540), (t34, 1.0, 960, 540), (t35, 0.98, 960, 540), (t36, 1.0, 960, 540)], wob=0.4)
    sc_ = 5.0; base = 850; x0 = 300; bw = 260; gap = 90
    items = [("CAME IN", 94.8, "in"), ("TAKEN HOME", 54.0, "out"), ("ABROAD", 33.8, "out"), ("STAYED", 0, "net")]
    pl = [P(t, wt(33, "ninety") - 0.3, wt(33, "ninety") + 0.6, eio), P(t, wt(33, "fifty") - 0.3, wt(33, "fifty") + 0.6, eio),
          P(t, wt(33, "thirty") - 0.3, wt(33, "thirty") + 0.6, eio), P(t, wt(34, "seven") - 0.4, wt(34, "seven") + 0.4, eback)]
    shrink = P(t, t35 - 0.3, t35 + 0.4)
    ctx.save(); ctx.translate(x0, base); SCs(ctx, mix(1.0, 0.62, shrink)); ctx.translate(-x0, -base)
    ctx.set_source_rgba(*MUTED[:3], 0.6); ctx.set_line_width(3); ctx.move_to(x0 - 30, base); ctx.line_to(x0 + 4 * (bw + gap), base); ctx.stroke()
    geo = waterfall(ctx, x0, base, items, sc_, bw, gap, pl)
    labs = ["~$95 BN", "-$54 BN", "-$34 BN", "~$7 BN"]
    for k, ((x, y0, y1, col), p) in enumerate(zip(geo, pl)):
        if p <= 0: continue
        font(ctx, 24, "Bold"); text(ctx, items[k][0], x + bw / 2, base + 46, A_(WHITE, clamp(p)), align="center", spacing=2)
        ytop = base - (y1 if items[k][2] != "out" else y1) * sc_
        if items[k][2] == "out": ytop = base - y0 * sc_ + 50
        if items[k][2] == "net": ytop = base - geo[2][1] * sc_
        if k == 2:
            ymid = base - (y0 + y1) / 2 * sc_ + 16
            font(ctx, 44, "Black"); text(ctx, labs[k], x + bw / 2, ymid, A_(INK, clamp(p)), align="center")
        else:
            font(ctx, 44, "Black"); text(ctx, labs[k], x + bw / 2, ytop - 18 if items[k][2] != "out" else ytop, A_(col, clamp(p)), align="center", shadow=1)
    na = P(t, wt(34, "net") - 0.2, wt(34, "net") + 0.3)
    if na > 0:
        x = geo[3][0]
        glow(ctx, x + bw / 2, base - 20, 160, GREEN, 0.3 * na)
        chip(ctx, "NET FDI", x + bw / 2, base - 160, na, col=GREEN, size=30, fill=0.25, tcol=WHITE)
    ctx.restore()
    # the year before (line 35), on the right
    ya = P(t, t35 - 0.1, t35 + 0.5)
    if ya > 0:
        x1 = 1180; b2 = 850; s2 = 4.0
        panel(ctx, x1 - 40, 300, 700, 620, ya, r=24)
        font(ctx, 24, "Bold"); text(ctx, "A YEAR EARLIER, 2024-25", x1 + 310, 350, A_(AMBER2, ya), align="center", spacing=3)
        items2 = [("IN", 81.0, "in"), ("HOME", 51.5, "out"), ("ABROAD", 29.2, "out"), ("STAYED", 0, "net")]
        pl2 = [P(t, wt(35, "eighty") - 0.3, wt(35, "eighty") + 0.6, eio)] * 3 + [P(t, wt(35, "eighty") + 0.5, wt(35, "eighty") + 0.9)]
        pl2[0] = P(t, t35, t35 + 0.6, eio); pl2[1] = P(t, t35 + 0.4, t35 + 1.0, eio); pl2[2] = P(t, t35 + 0.8, t35 + 1.4, eio)
        pl2[3] = P(t, wt(35, "half") - 0.3, wt(35, "half") + 0.3)
        ctx.set_source_rgba(*MUTED[:3], 0.6 * ya); ctx.set_line_width(2); ctx.move_to(x1 - 10, b2); ctx.line_to(x1 + 640, b2); ctx.stroke()
        g2 = waterfall(ctx, x1, b2, items2, s2, 120, 40, pl2, a=ya)
        for k, (x, y0, y1, col) in enumerate(g2):
            font(ctx, 18, "Bold"); text(ctx, items2[k][0], x + 60, b2 + 32, A_(WHITE, ya * clamp(pl2[k])), align="center", spacing=1)
        font(ctx, 36, "Black"); text(ctx, "~$81 BN", g2[0][0] + 60, b2 - 81 * s2 - 16, A_(IN_C, ya * clamp(pl2[0])), align="center")
        q = pl2[3]
        if q > 0:
            x = g2[3][0] + 60
            ctx.set_source_rgba(*GREEN[:3], q); ctx.arc(x, b2 - 6, 7, 0, 6.283); ctx.fill()
            arrow(ctx, x, b2 - 160, x, b2 - 30, q, GREEN, lw=4)
            font(ctx, 30, "Black"); text(ctx, "UNDER $0.5 BN", x - 20, b2 - 180, A_(GREEN, q), align="center")
        src_rbi25(ctx, ya)
    ctx.restore()
    if t < t35 - 0.2:
        headline(ctx, "What stayed", 220, t, t33 - 0.1, 60, WHITE, hi={1}, a=1 - P(t, t35 - 0.4, t35 - 0.1))
    src_rbi(ctx, P(t, t33, t33 + 0.5) * (1 - P(t, t35 - 0.4, t35 - 0.1)))
for _w in ("ninety", "fifty", "thirty"): ev(wt(33, _w) - 0.3, "slide", 0.4)
ev(wt(34, "seven") - 0.4, "pop", 0.55); boom_at(wt(34, "seven") - 0.1, 0.25, 0.4); ev(L(35) - 0.1, "whoosh", 0.35); ev(wt(35, "half") - 0.3, "drop", 0.4)

# =========================================================== I  question three and the calm reading (lines 36-43)
def reading_card(ctx, x, y, w, h, q, title, sub, kind, col, t):
    if q <= 0: return
    ctx.save(); ctx.translate(x + w / 2, y + h / 2 + (1 - clamp(q)) * 60); SCs(ctx, clamp(q, 0, 1.08)); ctx.translate(-(x + w / 2), -(y + h / 2))
    panel(ctx, x, y, w, h, 1.0, r=22, accent=col)
    cx, cy = x + 110, y + h / 2
    if kind == "door": revolving_door(ctx, cx, cy + 55, 40, 90, t * 1.6, 1.0)
    elif kind == "exit":
        arrow(ctx, cx - 60, cy - 18, cx + 60, cy - 18, 1, IN_C, lw=7); arrow(ctx, cx + 60, cy + 22, cx - 60, cy + 22, 1, OUT_C, lw=7)
    elif kind == "quote":
        font(ctx, 120, "Black"); text(ctx, "“", cx, cy + 70, A_(col, 1), align="center")
    elif kind == "globe":
        ctx.set_source_rgba(*col[:3], 1); ctx.set_line_width(5); ctx.arc(cx, cy, 52, 0, 6.283); ctx.stroke()
        ctx.save(); ctx.translate(cx, cy); ctx.scale(0.45, 1); ctx.arc(0, 0, 52, 0, 6.283); ctx.restore(); ctx.stroke()
        ctx.move_to(cx - 52, cy); ctx.line_to(cx + 52, cy); ctx.stroke()
    font(ctx, 30, "Black"); text(ctx, title, x + 210, cy - 6, A_(WHITE, 1))
    font(ctx, 24, "Medium"); text(ctx, sub, x + 210, cy + 34, A_(MUTED, 1))
    ctx.restore()
def scene_read(ctx, t):
    t36, t37, t38, t39, t40, t41, t42, t43, t44 = (L(i) for i in range(36, 45))
    ctx.save(); cam(ctx, t, [(t36 - 0.3, 1.0, 960, 540), (t38, 1.0, 960, 540), (t39, 1.0, 960, 540), (t44, 1.03, 960, 540)], wob=0.4)
    qa = 1 - P(t, t38 - 0.3, t38 + 0.1)
    if qa > 0:
        ctx.push_group(); q_card(ctx, t, t36, 3, "Does the small number", "that stays matter?", hi1={2, 3}, hi2={2}); ctx.pop_group_to_source(); ctx.paint_with_alpha(qa)
    # two ways to read it (line 38): two lenses side by side, then the calm one takes over
    r_in = P(t, t38 - 0.1, t38 + 0.5, eback); r_go = P(t, t39 - 0.3, t39 + 0.4, eio)
    if r_in > 0 and t < t39 + 0.5:
        for k, (lab, col, kd) in enumerate((("CALM", GREEN, "sun"), ("CAREFUL", AMBER, "umb"))):
            x = 640 + k * 640; y = 540
            aa = clamp(r_in) * (1 - r_go * (1 if k == 1 else 0))
            if aa <= 0: continue
            xx = mix(x, 420 if k == 0 else x, r_go); ss = mix(1.0, 0.6, r_go) if k == 0 else 1.0
            ctx.save(); ctx.translate(xx, y); SCs(ctx, clamp(r_in, 0, 1.08) * ss); ctx.translate(-xx, -y)
            ctx.set_source_rgba(*col[:3], 0.14 * aa); ctx.arc(xx, y, 200, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*col[:3], aa); ctx.set_line_width(8); ctx.arc(xx, y, 200, 0, 6.283); ctx.stroke()
            if kd == "sun":
                ctx.arc(xx, y - 30, 56, 0, 6.283); ctx.fill()
                for j in range(8):
                    an = j * math.pi / 4 + t * 0.4
                    ctx.set_line_width(7); ctx.move_to(xx + math.cos(an) * 76, y - 30 + math.sin(an) * 76); ctx.line_to(xx + math.cos(an) * 100, y - 30 + math.sin(an) * 100); ctx.stroke()
            else: umbrella(ctx, xx, y - 40, 0.9, 1.0, aa, col)
            font(ctx, 40, "Black"); text(ctx, lab, xx, y + 130, A_(col, aa), align="center", spacing=6)
            ctx.restore()
    # calm reading: four cards (lines 39-43)
    if t > t39 - 0.3:
        ha = P(t, t39 - 0.2, t39 + 0.3)
        ctx.set_source_rgba(*GREEN[:3], 0.15 * ha); rrect(ctx, 150, 220, 520, 70, 35); ctx.fill()
        font(ctx, 32, "Black"); text(ctx, "THE CALM READING", 410, 268, A_(GREEN, ha), align="center", spacing=4)
        cards = [(t40, "Big money still comes in", "foreign companies still want to invest", "door"),
                 (t41, "Easy to leave, easier to come", "an easy exit brings more investors in", "exit"),
                 (t42, "\"A sign of a mature market\"", "RBI governor on rising repatriation, Jun 2025", "quote"),
                 (t43, "Buying abroad can show strength", "Indian firms growing in other countries", "globe")]
        for k, (t0, ti, sub, kd) in enumerate(cards):
            q = P(t, t0 - 0.2, t0 + 0.4, eback)
            reading_card(ctx, 150 + (k % 2) * 830, 340 + (k // 2) * 270, 790, 230, q, ti, sub, kd, GREEN, t)
    ctx.restore()
    src_gov(ctx, P(t, t42 - 0.2, t42 + 0.3) * (1 - P(t, t43 + 1, t43 + 1.5)))
ev(L(36) - 0.1, "pop", 0.6); ev(L(37) - 0.2, "swish", 0.35); ev(L(38) - 0.1, "pop", 0.5); ev(L(38) + 0.4, "umbrella", 0.35)
for _i in (40, 41, 42, 43): ev(L(_i) - 0.2, "pop", 0.45)
ev(L(39) - 0.2, "chime", 0.3)

# =========================================================== J  the careful reading (lines 44-47)
def scene_careful(ctx, t):
    t44, t45, t46, t47, t48 = (L(i) for i in range(44, 49))
    ctx.save(); cam(ctx, t, [(t44 - 0.3, 1.03, 960, 560), (t45, 1.0, 960, 560), (t47, 1.04, 960, 520), (t48, 1.0, 960, 540)], wob=0.4)
    ha = P(t, t44 - 0.2, t44 + 0.3)
    ctx.set_source_rgba(*AMBER[:3], 0.15 * ha); rrect(ctx, 150, 220, 600, 70, 35); ctx.fill()
    font(ctx, 32, "Black"); text(ctx, "THE CAREFUL READING", 450, 268, A_(AMBER, ha), align="center", spacing=4)
    umbrella(ctx, 860, 250, 0.35, 1.0, ha, AMBER)
    # the gap: two cliffs, India buys more than it sells; a gap bridged by planks
    ga = P(t, t45 - 0.3, t45 + 0.3)
    if ga > 0:
        y = 640
        ctx.set_source_rgba(*hexc("2A3D63")[:3], ga)
        ctx.move_to(-200, y); ctx.line_to(560, y); ctx.line_to(520, 1100); ctx.line_to(-200, 1100); ctx.close_path(); ctx.fill()
        ctx.move_to(1360, y); ctx.line_to(2100, y); ctx.line_to(2100, 1100); ctx.line_to(1400, 1100); ctx.close_path(); ctx.fill()
        font(ctx, 24, "Bold"); text(ctx, "WHAT INDIA SELLS", 300, y + 60, A_(WHITE, ga), align="center", spacing=2)
        text(ctx, "WHAT INDIA BUYS", 1640, y + 60, A_(WHITE, ga), align="center", spacing=2)
        gw = P(t, wt(45, "gap") - 0.3, wt(45, "gap") + 0.4)
        if gw > 0:
            ctx.set_source_rgba(*CORAL[:3], 0.8 * gw); ctx.set_line_width(4); ctx.set_dash([12, 8])
            ctx.move_to(560, y - 120); ctx.line_to(1360, y - 120); ctx.stroke(); ctx.set_dash([])
            font(ctx, 26, "Black"); text(ctx, "THE GAP TO PAY FOR", 960, y - 140, A_(CORAL, gw), align="center", spacing=3)
        # planks: net FDI (small, solid green) then the rest from faster money (birds holding a plank)
        pf = P(t, wt(45, "net") - 0.3, wt(45, "net") + 0.4, eback)
        if pf > 0:
            ctx.set_source_rgba(*GREEN[:3], ga); rrect(ctx, 560, y - mix(300, 0, clamp(pf)), 110, 26, 6); ctx.fill()
            font(ctx, 20, "Black"); text(ctx, "NET FDI", 615, y + 70 - mix(300, 0, clamp(pf)), A_(GREEN, ga), align="center")
        pb = P(t, wt(46, "other") - 0.3, wt(46, "other") + 0.6, eio)
        fly = P(t, wt(47, "more") - 0.3, wt(47, "eighteen") + 1.0, eio)
        if pb > 0:
            px0 = 670; pw = 690; py = y - mix(-220, 0, 1) - (1 - pb) * 260 - fly * 300
            tilt = 0.25 * fly
            ctx.save(); ctx.translate(px0 + pw / 2, py + 13); ctx.rotate(tilt); ctx.translate(-(px0 + pw / 2), -(py + 13))
            ctx.set_source_rgba(*PORT_C[:3], ga * (1 - fly)); rrect(ctx, px0, py, pw, 26, 6); ctx.fill()
            for k in range(6):
                bird(ctx, px0 + 60 + k * 115, py - 34 + 6 * math.sin(t * 9 + k), 26, t * 14 + k, ga * (1 - fly))
            font(ctx, 20, "Black"); text(ctx, "PORTFOLIO MONEY: CAN LEAVE FAST", px0 + pw / 2, py + 64, A_(PORT_C, ga * (1 - fly)), align="center", spacing=1)
            ctx.restore()
        qa = P(t, wt(47, "eighteen") - 0.3, wt(47, "eighteen") + 0.3)
        if qa > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82 * qa); rrect(ctx, 1130, 320, 650, 170, 24); ctx.fill()
            font(ctx, 22, "Bold"); text(ctx, "PORTFOLIO MONEY, 2025-26", 1455, 370, A_(MUTED, qa), align="center", spacing=3)
            odometer(ctx, "-$18 BN", 1455, 460, 74, PORT_C, P(t, wt(47, "eighteen") - 0.3, wt(47, "eighteen") + 0.9))
            font(ctx, 20, "Medium"); text(ctx, "more left than came in", 1455, 500, A_(MUTED, qa), align="center")
    ctx.restore()
    src_rbi(ctx, P(t, wt(47, "eighteen") - 0.2, wt(47, "eighteen") + 0.3))
ev(L(44) - 0.2, "umbrella", 0.4); ev(L(45) - 0.2, "whoosh", 0.35); ev(wt(45, "gap") - 0.3, "draw", 0.4); ev(wt(45, "net") - 0.3, "drop", 0.45)
ev(wt(46, "other") - 0.3, "birds", 0.4); ev(wt(47, "more") - 0.3, "birds", 0.6); ev(wt(47, "eighteen") - 0.3, "rise", 0.4)

# =========================================================== K  what would make more stay (lines 48-50): the door again
def scene_stay(ctx, t):
    t48, t49, t50, t51 = L(48), L(49), L(50), L(51)
    ctx.save(); cam(ctx, t, [(t48 - 0.4, 1.0, 960, 560), (t49, 1.0, 960, 560), (t50, 1.02, 1060, 540), (t51, 1.0, 960, 540)], wob=0.4)
    ang = (t - t48) * 1.4
    ctx.set_source_rgba(*hexc("1A2640")[:3], 1); ctx.rectangle(-600, BASE, W + 1400, 600); ctx.fill()
    room(ctx, 790, 1820, 1.0, t, label="INDIA", lit=1 + P(t, t50, t50 + 1))
    revolving_door(ctx, 600, BASE, 170, 380, ang, 1.0, label="FOREIGN INVESTORS")
    lane(ctx, t, -200, 450, BASE + 70, 34, IN_C, 4, 120, 1.0, seed=1)
    lane(ctx, t, 760, 1000, BASE + 70, 34, IN_C, 2, 120, 1.0, seed=2)
    lane(ctx, t, 450, -200, BASE - 20, 28, OUT_C, 3, 120, 0.9 * (1 - 0.5 * P(t, t50, t50 + 1.5)), seed=4)
    ok = P(t, wt(48, "good") - 0.3, wt(48, "good") + 0.3)
    ok *= 1 - P(t, wt(50, "earn") - 0.4, wt(50, "earn"))
    chip(ctx, "BUSY DOOR: GOOD NEWS", 600, 300, ok, col=GREEN, size=28, fill=0.25, tcol=WHITE)
    tick_mark(ctx, 820, 300, 26, ok, GREEN)
    # people inside: more of them stay as the line goes on
    n = int(3 + 9 * P(t, wt(49, "stay") - 0.5, wt(50, "growing") + 0.5))
    for k in range(n):
        x = 1060 + (k % 6) * 110; yb = BASE - 30 - (k // 6) * 130
        figure(ctx, x, yb, 32, STAY_C, P(t, 0, 0.5) if k < 3 else 1.0, female=k % 3 == 1)
    for k, (lab, w_) in enumerate((("BUILD FACTORIES", "factories"), ("HIRE WORKERS", "hiring"), ("GROW HERE", "growing"))):
        q = P(t, wt(50, w_) - 0.2, wt(50, w_) + 0.3)
        chip(ctx, lab, 1060 + k * 270, 470, q, col=AMBER, size=24, fill=0.22, tcol=WHITE)
    ctx.restore()
    ea = P(t, wt(50, "earn") - 0.3, wt(50, "earn") + 0.3)
    if ea > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * ea); rrect(ctx, 360, 210, 1200, 80, 40); ctx.fill()
        kwords(ctx, "More stay when they can earn more by staying", W / 2, 265, t, wt(50, "earn") - 0.2, 40, WHITE, weight="Black", hi={6, 7, 8})
ev(L(48) + 0.2, "revolve", 0.45); ev(wt(48, "good") - 0.3, "ding", 0.4); ev(wt(49, "stay") - 0.3, "steps", 0.35)
for _w in ("factories", "hiring", "growing"): ev(wt(50, _w) - 0.2, "pop", 0.4)

# =========================================================== L  recap (lines 51-56)
RECAP = [("tree", "FDI", "Long-term money that owns and runs part of a business", 52),
         ("in", "~$95 BN", "Gross: everything that came in, 2025-26", 53),
         ("out", "BACK OUT", "Investors selling, and Indian firms investing abroad", 54),
         ("stay", "~$7 BN", "Net FDI: what stayed", 55)]
def scene_recap(ctx, t):
    t51 = L(51)
    ctx.save(); cam(ctx, t, [(t51 - 0.3, 1.04, 960, 540), (L(55), 1.0, 960, 540), (L(57), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t51 - 0.2, t51 + 0.3)), align="center", spacing=6)
    for i, (kd, big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 300 + i * 440; y = 580
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 230, 400, 460, 1.0, r=24, accent=AMBER)
        cy = y - 70
        if kd == "tree": tree(ctx, x, cy + 40, 60, 1.0, roots=1.0, t=t)
        elif kd == "in":
            revolving_door(ctx, x, cy + 80, 46, 105, t * 1.5, 1.0)
            for k in range(3): figure(ctx, x - 150 + k * 26, cy + 80, 16, IN_C, 1.0)
        elif kd == "out":
            arrow(ctx, x + 40, cy - 20, x - 140, cy - 20, 1, OUT_C, lw=10); arrow(ctx, x - 40, cy + 50, x + 140, cy + 50, 1, ABROAD_C, lw=10)
        else:
            for k in range(3): figure(ctx, x - 60 + k * 60, cy + 70, 26, STAY_C, 1.0, female=k == 1)
        font(ctx, 44, "Black"); text(ctx, big, x, y + 110, A_(AMBER2, 1), align="center")
        font(ctx, 22, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 340: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 150 + j * 30, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
    q = P(t, L(56) - 0.2, L(56) + 0.3)
    if q > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * q); rrect(ctx, 360, 860, 1200, 80, 40); ctx.fill()
        kwords(ctx, "Both numbers are true. They answer different questions.", W / 2, 913, t, L(56), 36, WHITE, weight="Black", hi={1, 6, 7})
for _i in (52, 53, 54, 55): ev(L(_i) - 0.2, "pop", 0.6)
ev(L(56) - 0.1, "ding", 0.35)

# =========================================================== M  take-away (lines 57-58)
def scene_take(ctx, t):
    t57, t58 = L(57), L(58)
    ctx.save(); cam(ctx, t, [(t57 - 0.5, 1.0, 960, 540), (t58, 1.03, 960, 540), (LE(58) + 1, 1.07, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t57 - 0.3, t57 + 0.3)), align="center", spacing=6)
    a = P(t, t58 - 0.2, t58 + 0.4)
    font(ctx, 26, "Bold"); text(ctx, "WHEN YOU HEAR", W / 2, 300, A_(MUTED, a), align="center", spacing=4)
    kwords(ctx, "\"Record foreign investment\"", W / 2, 375, t, wt(58, "record") - 0.2, 60, WHITE, weight="ExtraBold", alpha=a)
    qa = P(t, wt(58, "ask") - 0.3, wt(58, "ask") + 0.2)
    if qa > 0:
        revolving_door(ctx, W / 2, 780, 110, 250, t * 1.4, qa, label="ASK")
        for k, (lab, col, x, w_) in enumerate((("CAME IN?", IN_C, 560, "came"), ("STAYED?", STAY_C, 1360, "stayed"))):
            q = P(t, wt(58, w_) - 0.2, wt(58, w_) + 0.3, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 640); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -640)
            ctx.set_source_rgba(*col[:3], 0.16); rrect(ctx, x - 200, 580, 400, 120, 60); ctx.fill()
            ctx.set_source_rgba(*col[:3], 0.9); ctx.set_line_width(4); rrect(ctx, x - 200, 580, 400, 120, 60); ctx.stroke()
            font(ctx, 52, "Black"); text(ctx, lab, x, 660, A_(col, 1), align="center")
            ctx.restore()
            lane(ctx, t, x - 300 if k == 0 else 1000, 880 if k == 0 else 1700, 840, 24, col, 3, 100, q, seed=k)
    ctx.restore()
ev(L(57) - 0.3, "riser", 0.4); ev(wt(58, "record") - 0.2, "pop", 0.4); ev(wt(58, "ask") - 0.3, "revolve", 0.35)
ev(wt(58, "came") - 0.2, "ping", 0.4); ev(wt(58, "stayed") - 0.2, "ping", 0.45); ev(LE(58), "chime", 0.35)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: Reserve Bank of India, DPIIT. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(58) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(58) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.3, scene_what, "focus", 0.7), (L(10) - 0.3, scene_from, "iris", 0.6),
    (L(16) - 0.3, scene_lands, "whip", 0.34), (L(18) - 0.3, scene_profit, "shutter", 0.9),
    (L(21) - 0.3, scene_q2, "dip", 0.6), (L(23) - 0.4, scene_door, "revolve", 1.1),
    (L(33) - 0.3, scene_net, "cut", 0.18), (L(36) - 0.3, scene_read, "zoom", 0.45),
    (L(44) - 0.3, scene_careful, "wipe", 0.55), (L(48) - 0.4, scene_stay, "revolve", 1.0),
    (L(51) - 0.4, scene_recap, "whip", 0.34), (L(57) - 0.5, scene_take, "focus", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "What FDI is"), (L(9), "Three questions"), (L(10), "Where it comes from"),
            (L(15), "Why Singapore and Mauritius"), (L(16), "Where it lands"), (L(18), "Profits put back in"),
            (L(21), "Why so much goes back"), (L(23), "The revolving door"), (L(30), "Indian firms abroad"),
            (L(33), "What stays"), (L(36), "Does it matter"), (L(39), "The calm reading"),
            (L(44), "The careful reading"), (L(48), "What makes more stay"), (L(51), "Recap"),
            (L(57), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(58) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(21)), (L(21), L(36)), (L(36), L(51))]
QLAB = ("WHERE FROM", "WHY IT LEAVES", "DOES IT MATTER")
TRACK_END = L(51)
TRACK_HIDE = [(L(21) - 0.4, L(23) - 0.4), (L(36) - 0.4, L(38) - 0.3), (L(23) - 0.4, L(33) - 0.3)]
LEAKS = [L(3) - 0.3, L(23) - 0.4, L(36) - 0.3, L(51) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(51), L(51) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = []
for _li, _w in ((0, "ninety"), (1, "seven"), (11, "fifty"), (19, "twenty"), (20, "ninety"), (26, "fifty"), (32, "thirty"), (47, "eighteen")):
    _tk.append(wt(_li, _w))
AUD = dict(drops=[wt(1, "only") - 0.4, L(23) - 0.4, wt(34, "seven") - 0.5, wt(47, "more") - 0.3],
           progB=[(L(36), L(48))], progC=L(51), intro=L(3),
           beat=[(L(10) + 0.6, L(15) - 0.4), (L(24) + 0.3, L(28) - 0.4), (L(30), L(33) - 0.3), (L(48) + 0.3, L(51) - 0.4)],
           bass0=L(3) + 0.4, take=L(57),
           arp=[(L(3) + 0.4, L(9) - 0.6), (L(16), L(21) - 0.6), (L(33), L(36) - 0.8), (L(39), L(44) - 0.6), (LE(58) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(52) + 0.2], outro=LE(58) + 0.9)
