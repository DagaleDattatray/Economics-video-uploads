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
from obj7 import light_leak, figure, paint_blur
from obj18 import SCy
from obj20 import price_tag, home
from obj22 import bulb, pylon
from obj11 import truck
from objects import govt
from obj33 import *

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

from obj5 import envelope
LIN = lambda x: x
SRC_M = "Source: PIB, Railway Minister in Parliament, 17 Mar 2025"
SRC_S = "Source: PIB, passenger subsidy, 8 Aug 2025"
SRC_R = "Source: PIB, Indian Railways 2025-26 results, 1 Apr 2026"
SRC_S26 = "Source: PIB, Railway Minister in Parliament, 17 Mar 2026"
SRC_F = "Source: PIB, fare revisions, 30 Jun 2025 and 25 Dec 2025"
SRC_F2 = "Source: PIB, fare revision, 25 Dec 2025"
SRC_B = "Source: Railway Budget at a Glance 2026-27 (2024-25 actuals)"
SRC_C = "Source: CAG Report No. 3 of 2026, Railway Finances"
DIM = hexc("2A3550")

def tag(ctx, s, a, x=W - 80, y=108, col=AMBER, tcol=AMBER2):
    """small pill tag top right, under the source line (EXAMPLE, DERIVED)"""
    if a <= 0: return
    font(ctx, 20, "Bold"); w = text_w(ctx, s, 3) + 36
    ctx.set_source_rgba(*col[:3], 0.16 * a); rrect(ctx, x - w, y - 30, w, 42, 21); ctx.fill()
    text(ctx, s, x - w + 18, y - 1, A_(tcol, a), spacing=3)

def room(ctx, a=1.0, floor=True):
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0B1830")[:3], a); g.add_color_stop_rgba(1, *hexc("13233F")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    rnd = random.Random(5)
    for k in range(60):
        x = rnd.random() * W; y = rnd.random() * H
        ctx.set_source_rgba(1, 1, 1, 0.025 * a); ctx.new_path(); ctx.arc(x, y, 2 + rnd.random() * 3, 0, 6.283); ctx.fill()
    sp = cairo.RadialGradient(W / 2, 260, 40, W / 2, 500, 1100)
    sp.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.07 * a); sp.add_color_stop_rgba(1, 1, 0.85, 0.6, 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, 860, a, hexc("1A2C4A"))

def night(ctx, a=1.0, gy=800, t=0.0, hills=True):
    """night sky over open country: stars, a low moon glow, far hills and the ground"""
    if a <= 0: return
    g = cairo.LinearGradient(0, -300, 0, gy)
    g.add_color_stop_rgba(0, *hexc("081226")[:3], a); g.add_color_stop_rgba(1, *hexc("1E2D4E")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, gy + 400); ctx.fill()
    rnd = random.Random(11)
    for k in range(90):
        x = rnd.random() * (W + 600) - 300; y = rnd.random() * (gy - 200) - 200
        tw = 0.5 + 0.5 * math.sin(t * 2 + k)
        ctx.set_source_rgba(1, 1, 1, (0.15 + 0.25 * tw) * a); ctx.new_path(); ctx.arc(x, y, 1 + rnd.random() * 1.5, 0, 6.283); ctx.fill()
    sp = cairo.RadialGradient(W * 0.78, gy - 60, 10, W * 0.78, gy - 60, 600)
    sp.add_color_stop_rgba(0, *AMBER[:3], 0.16 * a); sp.add_color_stop_rgba(1, *AMBER[:3], 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if hills:
        ctx.set_source_rgba(*hexc("15213A")[:3], a); ctx.new_path(); ctx.move_to(-400, gy)
        for x in range(-400, W + 420, 40): ctx.line_to(x, gy - 70 - 45 * math.sin(x * 0.004) - 25 * math.sin(x * 0.011 + 1))
        ctx.line_to(W + 400, gy); ctx.close_path(); ctx.fill()
    g = cairo.LinearGradient(0, gy, 0, H)
    g.add_color_stop_rgba(0, *hexc("18202F")[:3], a); g.add_color_stop_rgba(1, *hexc("0E131D")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, gy, W + 800, H - gy + 400); ctx.fill()

def mini_ticket(ctx, cx, cy, w, a=1.0, rot=0.0, col=CARD):
    if a <= 0: return
    h = w * 0.52
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 3, -h / 2 + 5, w, h, 3); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 3); ctx.fill()
    ctx.set_source_rgba(*MAROON[:3], a); ctx.rectangle(-w / 2 + w * 0.06, -h / 2 + h * 0.1, w * 0.88, h * 0.2); ctx.fill()
    ctx.set_line_width(max(1, w * 0.02)); ctx.rectangle(-w / 2 + w * 0.06, -h / 2 + h * 0.1, w * 0.88, h * 0.8); ctx.stroke()
    ctx.set_source_rgba(*INK[:3], 0.6 * a); ctx.rectangle(-w * 0.2, h * 0.05, w * 0.4, h * 0.14); ctx.fill()
    ctx.restore()

def stub(ctx, px, py, w, a=1.0, rot=0.0, lab="₹45", sub="SOMEONE ELSE PAYS", glow_a=0.0):
    """only the torn-off right part of the ticket, centred near (px, py)"""
    if a <= 0: return
    if glow_a > 0: glow(ctx, px, py, w * 0.5, AMBER, 0.35 * glow_a)
    off = -w / 2 + 0.55 * w + 0.45 * w / 2
    ticket(ctx, px - off, py, w, a, tear=1.0, tear_dx=0, tear_dy=0, tear_rot=rot, big_a=0, lab_a=0, lab_ra=1.0, lab_r=lab, sub_r=sub, shadow=0, left_a=0)

def roll(xf, s):   # wheel angle from distance travelled
    return xf / (0.16 * s)

def buffer_stop(ctx, x, base, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("C8463C")[:3], a); ctx.rectangle(x - 0.1 * s, base - 0.9 * s, 0.2 * s, 0.9 * s); ctx.fill()
    ctx.set_source_rgba(*WHITE[:3], a)
    for k in range(3): ctx.rectangle(x - 0.1 * s, base - 0.8 * s + k * 0.25 * s, 0.2 * s, 0.1 * s); ctx.fill()
    ctx.set_source_rgba(*STEELC[:3], a); ctx.rectangle(x - 0.5 * s, base - 0.55 * s, 0.4 * s, 0.14 * s); ctx.fill()

def station_icon(ctx, cx, base, s, a=1.0, col=WHITE):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.rectangle(cx - s, base - 0.8 * s, 2 * s, 0.8 * s); ctx.fill()
    ctx.new_path(); ctx.move_to(cx - 1.2 * s, base - 0.78 * s); ctx.line_to(cx, base - 1.3 * s); ctx.line_to(cx + 1.2 * s, base - 0.78 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a)
    for k in range(3): ctx.rectangle(cx - 0.75 * s + k * 0.55 * s, base - 0.55 * s, 0.35 * s, 0.55 * s); ctx.fill()
    ctx.new_path(); ctx.arc(cx, base - 0.98 * s, 0.13 * s, 0, 6.283); ctx.fill()

def money_grid(ctx, x0, base, n, cols, bw, bh, a=1.0, col=NOTEC, p=1.0, gap=8):
    """bundles stacked from base upward in columns; p shows them one by one"""
    k_show = n * clamp(p)
    for k in range(int(math.ceil(k_show))):
        r, c = divmod(k, cols)
        q = clamp(k_show - k)
        y = base - bh / 2 - r * bh - (1 - eo3(q)) * 120
        bundle(ctx, x0 + c * (bw + gap) + bw / 2 + (3 if r % 2 else -3), y, bw, bh - 2, a * q, col)

def note_strip(ctx, x0, y, w, h, n_spent, p, a=1.0, lit=1.0):
    """100 thin bars, one per rupee earned; the first n_spent turn coral"""
    if a <= 0: return
    bw = w / 100
    for k in range(100):
        q = clamp(p * 110 - k)
        if q <= 0: continue
        sp = clamp(n_spent - k)
        col = mixc(NOTEC, CORAL, sp * lit) if sp > 0 else NOTEC
        hh = h * eo3(q)
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, x0 + k * bw + bw * 0.1, y + h - hh, bw * 0.78, hh, min(2, bw * 0.2)); ctx.fill()
        if 0 < sp < 1 and lit > 0:
            ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, x0 + k * bw + bw * 0.1, y + h - hh, bw * 0.78 * sp, hh, min(2, bw * 0.2)); ctx.fill()

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.12, 960, 640), (W_(0, "kilometre"), 1.04, 960, 600), (W_(0, "costs"), 1.0, 960, 540), (t2, 1.02, 960, 540), (t3, 1.0, 960, 560), (LE(3) + 0.5, 1.05, 960, 600)], wob=0.4)
    gy = 800
    night(ctx, 1.0, gy, t)
    overhead(ctx, -300, W + 300, 560, 1.0)
    km_post(ctx, 260, gy - 6, 120, "0", sub="KM", a=P(t, 0.1, 0.5))
    km_post(ctx, 1660, gy - 6, 120, "1", sub="KM", a=P(t, 0.3, 0.7), lit=P(t, W_(0, "kilometre") - 0.2, W_(0, "kilometre") + 0.3))
    track(ctx, -300, W + 300, gy, 1.0)
    u = P(t, 0.2, W_(0, "kilometre") + 0.9, eio)
    xf = mix(-120, 1640, u)
    passenger_train(ctx, xf, gy, 70, 2, t, 1.0, spin=roll(xf, 70))
    # the 1 km bracket
    ba = P(t, W_(0, "kilometre") - 0.2, W_(0, "kilometre") + 0.4)
    if ba > 0:
        ctx.set_source_rgba(*AMBER2[:3], ba); ctx.set_line_width(4)
        ctx.new_path(); ctx.move_to(260, gy + 70); ctx.line_to(260, gy + 90); ctx.line_to(260 + 1400 * ba, gy + 90); ctx.stroke()
        if ba > 0.98: ctx.new_path(); ctx.move_to(1660, gy + 70); ctx.line_to(1660, gy + 90); ctx.stroke()
        label(ctx, "1 KILOMETRE", 960, gy + 125, ba, 26, AMBER2, 4)
    # the fare meter
    ma = P(t, W_(0, "costs") - 0.4, W_(0, "costs") + 0.2)
    cx, cy, mw = 960, 330, 700
    if ma > 0:
        ctx.save(); ctx.translate(cx, cy); SC(ctx, mix(0.85, 1.0, eback(clamp(ma)))); ctx.translate(-cx, -cy)
        fare_meter(ctx, cx, cy, mw, ma, "FOR EACH KILOMETRE, ON AVERAGE")
        font(ctx, 23, "Black")
        text(ctx, "COST TO RAILWAYS", cx - mw * 0.46, cy - mw * 0.13 + 9, A_(CORAL, ma), spacing=2)
        text(ctx, "YOU PAY", cx - mw * 0.46, cy + mw * 0.1 + 9, A_(AMBER2, ma * P(t, W_(1, "pay") - 0.3, W_(1, "pay"))), spacing=2)
        odo(ctx, "₹1.38", cx + mw * 0.21, cy - mw * 0.13 + 28, 80, CORAL, P(t, W_(0, "one", 0) - 0.2, W_(0, "eight") + 0.3))
        odo(ctx, "₹0.73", cx + mw * 0.21, cy + mw * 0.1 + 28, 80, AMBER2, P(t, W_(1, "seventy") - 0.2, W_(1, "three") + 0.3))
        ctx.restore()
    ca = P(t, t2 - 0.2, t2 + 0.3) * (1 - P(t, t3 - 0.3, t3))
    chip(ctx, "RAILWAY MINISTER IN PARLIAMENT, MARCH 2025", 960, 620, ca, size=28, fill=0.85, tcol=INK)
    qa = P(t, W_(3, "who") - 0.5, W_(3, "who") - 0.2)
    if qa > 0:
        bubble(ctx, 380, 565, 1160, 110, qa)
        qchips(ctx, t, [("WHO PAYS THE REST?", W_(3, "who")), ("WHY DOES IT MATTER?", W_(3, "why"))], 620, qa)
    ctx.restore()
    src_tag(ctx, SRC_M, P(t, t1 - 0.3, t1) * (1 - P(t, LE(3), LE(3) + 0.4)))
ev(0.4, "railclack", 0.4); ev(1.2, "railclack", 0.35); ev(W_(0, "kilometre") - 0.1, "chime", 0.3)
ev(W_(0, "costs") - 0.4, "meterclick", 0.5); ev(W_(0, "one", 0) - 0.2, "tick", 0.4); ev(W_(1, "seventy") - 0.2, "tick", 0.4)
ev(L(2) - 0.2, "pop", 0.35)
for _w in ("who", "why"): ev(W_(3, _w) - 0.1, "pop", 0.4)

# =========================================================== B  the torn ticket (4-6)
TX, TY, TW = 960, 500, 1000
def scene_ticket(ctx, t):
    t4, t5, t6 = L(4), L(5), L(6)
    tw = W_(6, "torn")
    ctx.save(); cam(ctx, t, [(t4 - 0.6, 1.08, 960, 520), (t4 + 0.8, 1.0, 960, 540), (W_(5, "pay"), 1.1, 1010, 520), (t6, 1.06, 1060, 520), (tw + 1.0, 1.0, 960, 540), (LE(6) + 0.6, 1.02, 960, 540)], wob=0.4)
    room(ctx)
    q = P(t, t4 - 0.4, t4 + 0.4, eback)
    te = P(t, tw - 0.1, tw + 1.0, eio)
    cxx = mix(TX, 800, te)
    perf = P(t, W_(5, "pay") - 0.3, W_(5, "pay") + 0.4, LIN)
    la = P(t, W_(5, "fifty") - 0.3, W_(5, "fifty") + 0.1)
    lra = P(t, W_(6, "forty") - 0.3, W_(6, "forty") + 0.1)
    ticket(ctx, cxx, mix(900, TY, clamp(q, 0, 1.2)), TW, P(t, t4 - 0.4, t4 - 0.1), perf=perf, tear=te, big_a=1 - max(la, lra) * 0.999,
           lab_a=la, lab_ra=lra, rot=mix(-0.25, 0, clamp(q)) + 0.012 * math.sin(t * 1.3), tear_dx=380 * te, tear_dy=-150 * te, tear_rot=0.2 * te)
    ra = P(t, W_(5, "pay") - 0.3, W_(5, "pay") + 0.2) * (1 - te)
    ticket_scale(ctx, TX - TW / 2, TY + TW * 0.26 + 30, TW, ra, lit=55)
    ga = P(t, t5 - 0.2, t5 + 0.3) * (1 - P(t, t6 - 0.3, t6))
    chip(ctx, "THE GOVERNMENT SAYS", 960, 200, ga, size=26, fill=0.2)
    fa = P(t, W_(6, "someone") - 0.4, W_(6, "someone") + 0.1)
    if fa > 0:
        person_s(ctx, 1680, 880, 62, hexc("4A5D80"), fa)
        font(ctx, 90, "Black"); text(ctx, "?", 1680, 720, A_(AMBER2, fa), align="center")
        label(ctx, "SOMEONE ELSE", 1680, 920, fa, 26, WHITE, 3)
    ctx.restore()
    src_tag(ctx, SRC_S, P(t, t5 - 0.3, t5))
ev(L(4) - 0.4, "whoosh", 0.35); ev(L(4) + 0.3, "paper", 0.4); ev(W_(5, "pay") - 0.3, "perforate", 0.45)
ev(W_(5, "fifty") - 0.3, "pop", 0.45); ev(W_(6, "forty") - 0.3, "pop", 0.4); ev(W_(6, "torn") - 0.15, "rip", 0.6); ev(W_(6, "torn") + 0.4, "flutter", 0.35)
ev(W_(6, "someone") - 0.4, "pop", 0.35)

# =========================================================== C  three questions (7-8)
def scene_q(ctx, t):
    t7 = L(7)
    ctx.save(); cam(ctx, t, [(t7 - 0.3, 1.04, 960, 540), (L(9), 1.0, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Three questions", 280, t, t7 - 0.35, 60, WHITE, hi={0})
    items = (("HOW BIG IS THE GAP?", W_(8, "how")), ("WHO PAYS THE TORN OFF PART?", W_(8, "who")), ("WHAT DOES IT COST THE COUNTRY?", W_(8, "what")))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 630
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            ticket(ctx, x - 20, y - 50, 330, 1.0, tear=0.35, tear_dx=40, tear_dy=-12, tear_rot=0.12, big_a=0, lab_a=1.0, shadow=0.6)
        elif k == 1:
            track(ctx, x - 200, x + 200, y + 40, 1.0, s=0.6, ballast=False)
            wagon(ctx, x, y + 40, 130, "coal", 0.0, 1.0)
            font(ctx, 90, "Black"); text(ctx, "?", x + 150, y - 110, A_(AMBER2, 1), align="center")
        else:
            track(ctx, x - 200, x + 120, y + 40, 1.0, s=0.6, ballast=False)
            buffer_stop(ctx, x + 130, y + 40, 110, 1.0)
            for j in range(3): bundle(ctx, x - 110, y + 10 - j * 26, 120, 24, 1.0)
            font(ctx, 70, "Black"); text(ctx, "?", x + 40, y - 80, A_(AMBER2, 1), align="center")
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 140, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("how", "who", "what"): ev(W_(8, _w) - 0.3, "pop", 0.45)

# =========================================================== D  how big is the gap (9-14)
def scene_gap1(ctx, t):
    t9, t10, t11, t12, t13, t14 = (L(i) for i in range(9, 15))
    ctx.save(); cam(ctx, t, [(t9 - 0.6, 1.0, 960, 540), (t10, 1.0, 960, 540), (W_(10, "record"), 1.05, 960, 500), (t11, 1.0, 960, 560), (t12, 1.0, 960, 540),
                             (W_(12, "sixty", 0), 1.06, 1150, 520), (t13, 1.03, 1100, 540), (t14, 1.0, 960, 540), (LE(14) + 0.5, 1.03, 900, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t9, t10 + 0.1, 1, "How big is the gap")
    # A (10-11): journeys
    aa = P(t, t10 - 0.2, t10 + 0.3) * (1 - P(t, t12 - 0.4, t12))
    if aa > 0:
        group(ctx)
        sa = 1 - P(t, t11 - 0.3, t11 + 0.2)
        if sa > 0:
            for k in range(26):
                ph = ((t - t10) * 0.32 + k / 26) % 1
                x = mix(-120, W + 120, ph); y = 700 + 34 * math.sin(k * 1.7) + 10 * math.sin(t * 2 + k)
                mini_ticket(ctx, x, y, 92, sa * clamp(min(ph, 1 - ph) * 8), rot=0.25 * math.sin(k * 2.3 + t))
        odo(ctx, "741 CRORE", 960, 440, 150, AMBER2, P(t, W_(10, "seven") - 0.2, W_(10, "crore") + 0.5))
        label(ctx, "PASSENGER JOURNEYS IN 2025-26", 960, 510, P(t, W_(10, "passenger") - 0.3, W_(10, "passenger")), 30, WHITE, 3)
        chip(ctx, "A RECORD", 960, 575, P(t, W_(10, "record") - 0.3, W_(10, "record")), col=AMBER, size=30, fill=0.9, tcol=INK)
        pa = P(t, t11 - 0.2, t11 + 0.4)
        if pa > 0:
            person_s(ctx, 960, 900, 62, WHITE, pa, bag=True)
            for k in range(5):
                qk = P(t, W_(11, "five") - 0.5 + k * 0.1, W_(11, "five") - 0.1 + k * 0.1, eback)
                if qk <= 0: continue
                an = math.pi * (1.15 + 0.175 * k)
                mini_ticket(ctx, 960 + 200 * math.cos(an), 800 + 170 * math.sin(an) + 20, 110 * clamp(qk, 0, 1.1), 1.0, rot=(k - 2) * 0.15)
            chip(ctx, "MORE THAN 5 JOURNEYS FOR EVERY PERSON", 960, 590, P(t, W_(11, "five") - 0.2, W_(11, "five") + 0.2), col=WHITE, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    # B (12-14): the subsidy on the ticket
    ba = P(t, t12 - 0.3, t12 + 0.3)
    if ba > 0:
        group(ctx)
        q = P(t, t12 - 0.3, t12 + 0.4, eback)
        tw_, tcx, tcy = 820, 680, 580
        la = P(t, W_(14, "fifty") - 0.3, W_(14, "fifty") + 0.1)
        ticket(ctx, tcx, mix(800, tcy, clamp(q, 0, 1.2)), tw_, 1.0, perf=1.0, big_a=1 - la * 0.999, lab_a=la, rot=0.01 * math.sin(t))
        ha = P(t, W_(12, "subsidy") - 0.3, W_(12, "subsidy") + 0.3) * (1 - la)
        if ha > 0:
            h_ = tw_ * 0.52
            ctx.set_source_rgba(*CORAL[:3], 0.3 * ha); ctx.rectangle(tcx - tw_ / 2 + 0.55 * tw_, tcy - h_ / 2, 0.45 * tw_, h_); ctx.fill()
            ctx.set_source_rgba(*CORAL[:3], 0.9 * ha); ctx.set_line_width(5); ctx.rectangle(tcx - tw_ / 2 + 0.55 * tw_, tcy - h_ / 2, 0.45 * tw_, h_); ctx.stroke()
        label(ctx, "PASSENGER SUBSIDY, 2023-24", 1480, 340, P(t, W_(12, "subsidy") - 0.3, W_(12, "subsidy")), 26, MUTED, 2)
        odo(ctx, "₹60,466 CRORE", 1480, 430, 70, CORAL, P(t, W_(12, "sixty", 0) - 0.2, W_(12, "crore") + 0.4))
        font(ctx, 20, "Bold"); text(ctx, "provisional estimate", 1480, 470, A_(MUTED, P(t, W_(12, "crore"), W_(12, "crore") + 0.4)), align="center")
        pa = P(t, t13 - 0.3, t13 + 0.3, eback)
        if pa > 0:
            bignum(ctx, "45%", 1480, 640, 150, AMBER2, pa)
            label(ctx, "OF THE COST OF CARRYING PASSENGERS", 1480, 700, clamp(pa), 22, WHITE, 2)
        chip(ctx, "IF IT COSTS ₹100 TO PROVIDE", 680, 290, P(t, W_(14, "hundred") - 0.3, W_(14, "hundred")) * (1 - P(t, LE(14) + 0.2, LE(14) + 0.5)), size=28, fill=0.2)
        ungroup(ctx, ba)
    ctx.restore()
    src_tag(ctx, SRC_R, P(t, t10 - 0.3, t10) * (1 - P(t, t12 - 0.4, t12 - 0.1)))
    src_tag(ctx, SRC_S, P(t, t12 - 0.1, t12 + 0.2))
    tag(ctx, "DERIVED", P(t, t11 - 0.2, t11 + 0.2) * (1 - P(t, t12 - 0.4, t12 - 0.1)))
ev(L(10) - 0.2, "paper", 0.3); ev(W_(10, "seven") - 0.2, "tick", 0.4); ev(W_(10, "record") - 0.3, "chime", 0.4)
ev(L(11) - 0.2, "pop", 0.35); ev(W_(11, "five") - 0.5, "deal", 0.45)
ev(L(12) - 0.3, "paper", 0.4); ev(W_(12, "subsidy") - 0.3, "swish", 0.3); ev(W_(12, "sixty", 0) - 0.2, "tick", 0.45)
ev(L(13) - 0.3, "impact", 0.35); ev(W_(14, "hundred") - 0.3, "pop", 0.35); ev(W_(14, "fifty") - 0.3, "pop", 0.45)

# =========================================================== E  the 500 km example, fares (15-20)
KMX = [210 + k * 300 for k in range(6)]
def scene_gap2(ctx, t):
    t15, t16, t17, t18, t19, t20 = (L(i) for i in range(15, 21))
    ctx.save(); cam(ctx, t, [(t15 - 0.4, 1.0, 960, 540), (W_(15, "costs"), 1.0, 960, 540), (W_(15, "sixty"), 1.05, 960, 520), (t16, 1.0, 960, 540),
                             (t17, 1.04, 960, 560), (t18 - 0.3, 1.0, 960, 540), (t19, 1.0, 960, 540), (t20, 1.03, 960, 600), (LE(20) + 0.5, 1.0, 960, 560)], wob=0.4)
    # A (15-16): a 500 km journey on the meter
    aa = 1 - P(t, t17 - 0.4, t17)
    if aa > 0:
        group(ctx)
        gy = 800
        night(ctx, 1.0, gy, t)
        for k, x in enumerate(KMX):
            km_post(ctx, x, gy - 6, 104, f"{k * 100}", sub="KM", lit=P(t, W_(15, "five", 0) + k * 0.35, W_(15, "five", 0) + 0.3 + k * 0.35) * 0.0 + (1.0 if k == 5 and t > W_(15, "journey") else 0))
        track(ctx, -300, W + 300, gy, 1.0)
        u = P(t, W_(15, "five", 0) - 0.2, W_(15, "ninety") + 0.2, eio)
        xf = mix(KMX[0] - 40, KMX[5] + 40, u)
        passenger_train(ctx, xf, gy, 56, 2, t, 1.0, spin=roll(xf, 56))
        cx, cy, mw = 960, 430, 700
        da = P(t, t16 - 0.3, t16 + 0.2)
        ma = P(t, t15 - 0.3, t15 + 0.3) * (1 - da)
        fare_meter(ctx, cx, cy, mw, ma, "A 500 KM JOURNEY")
        font(ctx, 23, "Black")
        text(ctx, "COST TO RAILWAYS", cx - mw * 0.46, cy - mw * 0.13 + 9, A_(CORAL, ma), spacing=2)
        text(ctx, "PASSENGER PAYS", cx - mw * 0.46, cy + mw * 0.1 + 9, A_(AMBER2, ma), spacing=2)
        u1 = P(t, W_(15, "five", 0) - 0.2, W_(15, "ninety") + 0.2, LIN); u2 = P(t, W_(15, "five", 0) - 0.2, W_(15, "sixty") + 0.2, LIN)
        font(ctx, 76, "Black")
        rtext(ctx, f"₹{int(round(690 * u1))}", cx + mw * 0.21, cy - mw * 0.13 + 27, A_(CORAL, ma), align="center")
        rtext(ctx, f"₹{int(round(365 * u2))}", cx + mw * 0.21, cy + mw * 0.1 + 27, A_(AMBER2, ma), align="center")
        font(ctx, 22, "Bold"); text(ctx, "500 km × ₹1.38 and × ₹0.73, the minister's averages", 960, 625, A_(MUTED, ma), align="center")
        if da > 0:
            dim(ctx, da * 1.2)
            glow(ctx, 960, 470, 420, AMBER, 0.16 * da)
            chip(ctx, "MARCH 2026, IN PARLIAMENT", 960, 320, da, size=28, fill=0.2)
            font(ctx, 30, "Black"); text(ctx, "STILL ABOUT", 960, 410, A_(WHITE, da), align="center", spacing=4)
            odo(ctx, "₹60,000 CRORE", 960, 530, 120, AMBER2, P(t, W_(16, "sixty") - 0.2, W_(16, "crore") + 0.4), a=da)
            label(ctx, "EVERY YEAR", 960, 610, P(t, W_(16, "every") - 0.3, W_(16, "every")), 36, WHITE, 6)
        ungroup(ctx, aa)
    # B (17): suburban and ordinary second class
    ba = P(t, t17 - 0.4, t17) * (1 - P(t, t18 - 0.4, t18))
    if ba > 0:
        group(ctx)
        night(ctx, 1.0, 640, t, hills=False)
        label(ctx, "FARES KEPT ESPECIALLY LOW", 960, 300, 1.0, 40, WHITE, 4)
        track(ctx, -300, W + 300, 640, 1.0, off=0)
        xe = mix(1300, 1900, P(t, t17 - 0.4, LE(17) + 0.5, LIN))
        passenger_train(ctx, xe, 640, 80, 5, t, 1.0, spin=roll(xe, 80), col=EMU, band=EMU2, people=1.0, loco_col=EMU)
        track(ctx, -300, W + 300, 880, 1.0, off=0)
        xo = mix(2100, 1500, P(t, t17 - 0.4, LE(17) + 0.5, LIN))
        passenger_train(ctx, xo, 880, 74, 5, t, 1.0, spin=roll(xo, 74), people=0.9)
        chip(ctx, "SUBURBAN TRAINS", 420, 430, P(t, W_(17, "suburban") - 0.3, W_(17, "suburban")), col=AMBER, size=30, fill=0.9, tcol=INK)
        chip(ctx, "ORDINARY SECOND CLASS", 1380, 720, P(t, W_(17, "ordinary") - 0.3, W_(17, "ordinary")), col=PASSC, size=30, fill=0.9, tcol=INK)
        chip(ctx, "MILLIONS OF WORKERS AND STUDENTS, EVERY DAY", 960, 380, P(t, W_(17, "millions") - 0.3, W_(17, "millions")), col=WHITE, size=26, fill=0.2, tcol=WHITE)
        ungroup(ctx, ba)
    # C (18-20): fares rise slowly
    ca = P(t, t18 - 0.4, t18)
    if ca > 0:
        group(ctx)
        room(ctx, floor=False)
        headline(ctx, "Fares rise, but slowly", 300, t, t18 - 0.2, 64, WHITE, hi={3})
        ty = 500
        lp_ = P(t, t19 - 0.4, W_(19, "December") + 0.4, LIN)
        ctx.set_source_rgba(*MUTED[:3], 0.6); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(300, ty); ctx.line_to(300 + 1320 * lp_, ty); ctx.stroke()
        for k, (lab, x, ts) in enumerate((("JULY 2025", 640, W_(19, "July")), ("DECEMBER 2025", 1280, W_(19, "December")))):
            q = P(t, ts - 0.3, ts + 0.2, eback)
            if q <= 0: continue
            ctx.set_source_rgba(*AMBER[:3], 1); ctx.new_path(); ctx.arc(x, ty, 14 * clamp(q, 0, 1.2), 0, 6.283); ctx.fill()
            chip(ctx, lab, x, ty - 60, clamp(q), size=28, fill=0.2)
        pa = P(t, W_(19, "one") - 0.3, W_(19, "one") + 0.1)
        chip(ctx, "MOSTLY +1 OR +2 PAISE A KM", 640, ty + 62, pa, col=AMBER, size=28, fill=0.9, tcol=INK)
        chip(ctx, "MOSTLY +1 OR +2 PAISE A KM", 1280, ty + 62, pa, col=AMBER, size=28, fill=0.9, tcol=INK)
        q = P(t, W_(20, "five") - 0.4, W_(20, "five") + 0.3, eback)
        if q > 0:
            ticket(ctx, 960, mix(1100, 790, clamp(q, 0, 1.2)), 480, 1.0, price="+₹10", sub="500 KM, NON AC EXPRESS", rot=0.03, big_a=1.0)
        stamp(ctx, "ONLY ABOUT ₹10", 1430, 790, t, W_(20, "ten") - 0.1, 44, GREEN, -0.1)
        ungroup(ctx, ca)
    ctx.restore()
    tag(ctx, "EXAMPLE", P(t, t15 - 0.3, t15) * (1 - P(t, t16 - 0.4, t16 - 0.1)), y=66)
    src_tag(ctx, SRC_S26, P(t, t16 - 0.1, t16 + 0.2) * (1 - P(t, t17 - 0.4, t17 - 0.1)))
    src_tag(ctx, SRC_F, P(t, t19 - 0.3, t19) * (1 - P(t, t20 - 0.2, t20)))
    src_tag(ctx, SRC_F2, P(t, t20 - 0.1, t20 + 0.2))
ev(L(15) - 0.3, "meterclick", 0.45); ev(W_(15, "five", 0) - 0.2, "railclack", 0.4); ev(W_(15, "five", 0) + 1.2, "railclack", 0.35)
ev(W_(15, "ninety"), "ding", 0.35); ev(W_(15, "sixty") + 0.2, "ding", 0.3)
ev(L(16) - 0.3, "whoosh", 0.3); ev(W_(16, "sixty") - 0.2, "tick", 0.4)
ev(L(17) - 0.4, "trainpass", 0.35); ev(W_(17, "suburban") - 0.3, "pop", 0.35); ev(W_(17, "ordinary") - 0.3, "pop", 0.35); ev(W_(17, "millions") - 0.3, "murmur", 0.3)
ev(L(18) - 0.4, "whoosh", 0.3); ev(W_(19, "July") - 0.3, "pop", 0.35); ev(W_(19, "December") - 0.3, "pop", 0.35); ev(W_(19, "one") - 0.3, "tick", 0.3)
ev(W_(20, "five") - 0.4, "paper", 0.4); ev(W_(20, "ten") - 0.1, "stamp", 0.5)

# =========================================================== F  who pays: the goods train (21-28)
KINDS = ["coal", "ore", "cement", "grain", "fert", "box", "coal", "coal", "ore", "cement", "box", "coal", "grain", "coal"]
def drive_xf(t, s):
    ws = [W_(24, "coal"), W_(24, "ore"), W_(24, "cement"), W_(24, "grains"), W_(24, "fertil"), W_(24, "contain")]
    base = 960 + 3.13 * s; pitch = 1.78 * s
    keys = [(L(24) - 0.5, base - pitch * 1.6)] + [(w_, base + pitch * k) for k, w_ in enumerate(ws)] + [(LE(24) + 0.6, base + pitch * 5.6), (L(27), base + pitch * 9.5)]
    if t <= keys[0][0]: return keys[0][1]
    for (a0, v0), (a1, v1) in zip(keys, keys[1:]):
        if t <= a1: return mix(v0, v1, eio(lin(t, a0, a1)) if a1 - a0 < 2 else lin(t, a0, a1))
    return keys[-1][1]

def scene_pay1(ctx, t):
    t21, t22, t23, t24, t25, t26, t27, t28 = (L(i) for i in range(21, 29))
    ctx.save(); cam(ctx, t, [(t21 - 0.6, 1.0, 960, 540), (t22, 1.0, 960, 540), (W_(22, "goods"), 1.04, 960, 560), (t23, 1.0, 960, 540), (W_(23, "fees"), 1.05, 1100, 640),
                             (t24 - 0.3, 1.0, 960, 540), (t25, 1.0, 960, 520), (t26, 1.02, 960, 540), (t27, 1.0, 960, 540), (t28, 1.0, 960, 540), (LE(28) + 0.4, 1.03, 960, 540)], wob=0.4)
    q_heading(ctx, t, t21, t22 + 0.1, 2, "Who pays the torn off part")
    # A (22-23): the older brother
    aa = P(t, t22 - 0.3, t22 + 0.2) * (1 - P(t, t24 - 0.4, t24))
    if aa > 0:
        group(ctx)
        night(ctx, 1.0, 640, t)
        overhead(ctx, -300, W + 300, 420, 1.0)
        track(ctx, -300, W + 300, 640, 1.0)
        xg = mix(-300, 1720, P(t, t22 - 0.3, t22 + 1.6, eo3))
        xs = goods_train(ctx, xg, 640, 92, KINDS[:6], t, 1.0, spin=roll(xg, 92))
        track(ctx, -300, W + 300, 890, 1.0)
        pa_ = P(t, t23 - 0.4, t23 + 0.6, eo3)
        xp = mix(2300, 1560, pa_)
        passenger_train(ctx, xp, 890, 66, 3, t, pa_ ** 0.3, spin=roll(xp, 66))
        # the torn stub lands on the coal wagon
        sq = P(t, W_(22, "goods") - 0.2, W_(22, "goods") + 0.8, eo3)
        if sq > 0 and xs:
            wx = xs[0]
            stub(ctx, mix(1900, wx, sq), mix(120, 470, sq), 330, 1.0, rot=mix(0.6, -0.05, sq), glow_a=P(t, W_(22, "goods") + 0.6, W_(22, "goods") + 1.0))
        chip(ctx, "MOSTLY GOODS TRAINS", 960, 300, P(t, W_(22, "goods") - 0.3, W_(22, "goods")) * (1 - P(t, t23 - 0.3, t23)), col=AMBER, size=34, fill=0.9, tcol=INK)
        ba_ = P(t, W_(23, "older") - 0.3, W_(23, "older"))
        if ba_ > 0:
            chip(ctx, "OLDER BROTHER", 1250, 300, ba_, col=AMBER, size=32, fill=0.9, tcol=INK)
            label(ctx, "EARNS WELL", 1250, 362, P(t, W_(23, "earns") - 0.3, W_(23, "earns")), 24, AMBER2, 3)
        chip(ctx, "YOUNGER BROTHER", 1290, 700, P(t, W_(23, "younger") - 0.3, W_(23, "younger")), col=PASSC, size=30, fill=0.9, tcol=INK)
        fe = P(t, W_(23, "pays") - 0.2, W_(23, "fees") + 0.4, eio)
        if 0 < fe:
            ex = mix(1150, 1330, fe); ey = mix(520, 840, fe) - 160 * math.sin(math.pi * fe)
            envelope(ctx, ex, ey, 120, 1.0, rot=0.2 * math.sin(fe * 6))
            label(ctx, "SCHOOL FEES", ex, ey - 52, P(t, W_(23, "fees") - 0.3, W_(23, "fees")), 22, WHITE, 2)
        ungroup(ctx, aa)
    # B (24-26): the long goods train goes by
    ba = P(t, t24 - 0.4, t24) * (1 - P(t, t27 - 0.4, t27))
    if ba > 0:
        group(ctx)
        night(ctx, 1.0, 780, t)
        overhead(ctx, -300, W + 300, 560, 1.0, off=-drive_xf(t, 120) * 0.0)
        track(ctx, -300, W + 300, 780, 1.0, off=0)
        xf = drive_xf(t, 120)
        ws = [W_(24, "coal"), W_(24, "ore"), W_(24, "cement"), W_(24, "grains"), W_(24, "fertil"), W_(24, "contain")]
        labs = [P(t, ws[k] - 0.2, ws[k] + 0.2) if k < 6 else 0.0 for k in range(len(KINDS))]
        gk = None; gaa = 0.0
        for k, w_ in enumerate(ws):
            if w_ - 0.3 <= t < w_ + 0.6: gk = k; gaa = math.sin(math.pi * lin(t, w_ - 0.3, w_ + 0.6))
        goods_train(ctx, xf, 780, 120, KINDS, t, 1.0, spin=roll(xf, 120), labels=labs, glow_k=gk, glow_a=gaa)
        odo(ctx, "1,670 MILLION TONNES", 960, 330, 92, AMBER2, P(t, W_(25, "one") - 0.2, W_(25, "seventy") + 0.4))
        label(ctx, "OF GOODS LOADED IN 2025-26", 960, 395, P(t, W_(25, "loaded") - 0.3, W_(25, "loaded")), 28, WHITE, 3)
        chip(ctx, "ANOTHER RECORD", 960, 470, P(t, W_(25, "record") - 0.3, W_(25, "record")) * (1 - P(t, t26 - 0.3, t26)), col=AMBER, size=28, fill=0.9, tcol=INK)
        chip(ctx, "HIGHER RATES", 760, 470, P(t, W_(26, "higher") - 0.3, W_(26, "higher")), col=CORAL, size=30, fill=0.9, tcol=INK)
        chip(ctx, "MOST OF THE MONEY", 1160, 470, P(t, W_(26, "most") - 0.3, W_(26, "most")), col=AMBER, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ba)
    # C (27-28): two piles of money
    ca = P(t, t27 - 0.4, t27)
    if ca > 0:
        group(ctx)
        room(ctx)
        chip(ctx, "MONEY EARNED IN 2024-25", 960, 290, 1.0, size=28, fill=0.2)
        dimp = 1 - 0.95 * P(t, t28 - 0.3, t28 + 0.3)
        gp = P(t, W_(27, "one", 0) - 0.2, W_(27, "goods") + 0.2, LIN); pp = P(t, W_(27, "seventy", 1) - 0.2, W_(27, "passengers") + 0.2, LIN)
        money_grid(ctx, 300, 840, 34, 4, 150, 26, dimp, col=hexc("E8B85A"), p=gp)
        money_grid(ctx, 1220, 840, 15, 2, 150, 26, dimp, col=hexc("8DB8E0"), p=pp)
        la = 1 - P(t, t28 - 0.3, t28)
        odo(ctx, "₹1.71 LAKH CRORE", 620, 440, 60, AMBER2, P(t, W_(27, "one", 0) - 0.2, W_(27, "crore", 0) + 0.3), a=la)
        label(ctx, "FROM GOODS", 620, 490, P(t, W_(27, "goods") - 0.3, W_(27, "goods")) * la, 28, WHITE, 3)
        odo(ctx, "₹75,000 CRORE", 1380, 440, 60, PASSC, P(t, W_(27, "seventy", 1) - 0.2, W_(27, "passengers")), a=la)
        label(ctx, "FROM PASSENGERS", 1380, 490, P(t, W_(27, "passengers") - 0.3, W_(27, "passengers")) * la, 28, WHITE, 3)
        font(ctx, 22, "Bold"); text(ctx, "one bundle = ₹5,000 crore", 960, 885, A_(MUTED, P(t, W_(27, "goods"), W_(27, "goods") + 0.5) * la), align="center")
        na = P(t, t28 - 0.3, t28 + 0.3)
        if na > 0:
            for k in range(3):
                q = P(t, W_(28, "two") - 0.4 + k * 0.18, W_(28, "two") + k * 0.18, eback)
                if q <= 0: continue
                x = 700 + k * 260
                note(ctx, x, 540, 230 * clamp(q, 0, 1.1), 1.0, col=(hexc("E8B85A") if k < 2 else hexc("8DB8E0")), rot=(k - 1) * 0.06)
                label(ctx, "GOODS" if k < 2 else "PASSENGERS", x, 650, clamp(q), 26, AMBER2 if k < 2 else PASSC, 3)
            label(ctx, "ROUGHLY 2 OF EVERY 3 RUPEES", 960, 400, na, 44, WHITE, 3)
        ungroup(ctx, ca)
    ctx.restore()
    src_tag(ctx, SRC_R, P(t, t25 - 0.3, t25) * (1 - P(t, t27 - 0.4, t27 - 0.1)))
    src_tag(ctx, SRC_B, P(t, t27 - 0.1, t27 + 0.2))
    tag(ctx, "DERIVED", P(t, t28 - 0.2, t28 + 0.2))
ev(L(22) - 0.3, "trainhorn", 0.35); ev(L(22) - 0.2, "railclack", 0.45); ev(W_(22, "goods") - 0.2, "flutter", 0.35); ev(W_(22, "goods") + 0.7, "pop", 0.3)
ev(L(23) - 0.4, "railclack", 0.35); ev(W_(23, "older") - 0.3, "pop", 0.35); ev(W_(23, "younger") - 0.3, "pop", 0.35); ev(W_(23, "pays") - 0.2, "envelope", 0.4)
ev(L(24) - 0.4, "trainpass", 0.35)
for _w in ("coal", "ore", "cement", "grains", "fertil", "contain"): ev(W_(24, _w) - 0.25, "coupler", 0.35)
ev(W_(25, "one") - 0.2, "tick", 0.45); ev(W_(25, "record") - 0.3, "chime", 0.35); ev(W_(26, "higher") - 0.3, "pop", 0.35); ev(W_(26, "most") - 0.3, "pop", 0.35)
ev(L(27) - 0.4, "whoosh", 0.3); ev(W_(27, "one", 0) - 0.2, "rustle", 0.45); ev(W_(27, "seventy", 1) - 0.2, "rustle", 0.4)
ev(W_(28, "two") - 0.4, "deal", 0.45)

# =========================================================== G  the auditor: loss and profit (29-33)
ZY = 600; BW_, BH_ = 150, 24; PITX = 330; BLKX = 1110
def _pit_slot(j):
    r, c = divmod(j, 3); return PITX + c * (BW_ + 6) + BW_ / 2, ZY + 11 * BH_ - BH_ / 2 - r * BH_
def _blk_slot(k):
    r, c = divmod(k, 3); return BLKX + c * (BW_ + 6) + BW_ / 2, ZY - BH_ / 2 - r * BH_

def scene_pay2(ctx, t):
    t29, t30, t31, t32, t33 = (L(i) for i in range(29, 34))
    ctx.save(); cam(ctx, t, [(t29 - 0.4, 1.0, 960, 540), (t30, 1.0, 960, 540), (W_(30, "loss"), 1.05, 760, 620), (t31, 1.04, 1160, 520), (t32, 1.0, 960, 560),
                             (t33, 1.0, 960, 540), (LE(33) + 0.4, 1.03, 960, 540)], wob=0.4)
    room(ctx)
    # A (29): the report
    aa = P(t, t29 - 0.3, t29 + 0.3) * (1 - P(t, t30 - 0.4, t30))
    if aa > 0:
        group(ctx)
        doc_card(ctx, 330, 230, P(t, t29 - 0.3, t29 + 0.5), ["CAG Report", "No. 3 of 2026"], "Railway finances, 2023-24")
        label(ctx, "THE GOVERNMENT'S AUDITOR", 1290, 470, P(t, W_(29, "auditor", 0) - 0.3, W_(29, "auditor", 0)), 40, WHITE, 3)
        label(ctx, "COMPTROLLER AND AUDITOR GENERAL OF INDIA", 1290, 530, P(t, W_(29, "Comptroller") - 0.3, W_(29, "Comptroller")), 24, MUTED, 2)
        ungroup(ctx, aa)
    # B (30-32): a pit of loss, a block of profit, the profit poured across
    ba = P(t, t30 - 0.3, t30 + 0.3) * (1 - P(t, t33 - 0.4, t33))
    if ba > 0:
        group(ctx)
        chip(ctx, "2023-24", 960, 300, 1.0, size=28, fill=0.2)
        pd = P(t, W_(30, "loss") - 0.3, W_(30, "loss") + 0.6)
        pw = 3 * BW_ + 12; depth = 11 * BH_ * (64570 / 66000) * pd
        ctx.set_source_rgba(*hexc("2A1418")[:3], 1); ctx.rectangle(PITX - 10, ZY, pw + 20, depth + 8); ctx.fill()
        ctx.set_source_rgba(*CORAL[:3], 0.9); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(PITX - 10, ZY); ctx.line_to(PITX - 10, ZY + depth + 8); ctx.line_to(PITX + pw + 10, ZY + depth + 8); ctx.line_to(PITX + pw + 10, ZY); ctx.stroke()
        ctx.save(); ctx.rectangle(PITX - 10, ZY, pw + 20, depth + 8); ctx.clip()
        ctx.set_source_rgba(*CORAL[:3], 0.18); ctx.set_line_width(3)
        for k in range(-10, 30): ctx.new_path(); ctx.move_to(PITX + k * 30, ZY); ctx.line_to(PITX + k * 30 - 300, ZY + 300); ctx.stroke()
        ctx.restore()
        # profit block, then the pour
        bp = P(t, W_(31, "profit") - 0.3, W_(31, "profit") + 0.6, LIN)
        n_b = 28
        t_pour = W_(32, "cover") - 0.6
        for k in range(n_b):
            if k / n_b > bp: break
            j = k
            src_k = n_b - 1 - j
            qx = P(t, t_pour + j * 0.07, t_pour + j * 0.07 + 0.55, eio)
            x0, y0 = _blk_slot(src_k); x1, y1 = _pit_slot(j)
            x = mix(x0, x1, qx); y = mix(y0, y1, qx) - 220 * math.sin(math.pi * qx)
            bundle(ctx, x, y, BW_, BH_ - 2, 1.0, col=hexc("E8B85A"), rot=0.4 * math.sin(math.pi * qx))
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(200, ZY); ctx.line_to(1720, ZY); ctx.stroke()
        font(ctx, 22, "Bold"); text(ctx, "0", 180, ZY + 8, A_(MUTED, 1), align="right")
        la = P(t, W_(30, "passenger") - 0.3, W_(30, "passenger"))
        label(ctx, "PASSENGERS", PITX + pw / 2, 430, la, 30, PASSC, 3)
        odo(ctx, "LOSS ₹64,570 CRORE", PITX + pw / 2, 520, 46, CORAL, P(t, W_(30, "sixty") - 0.2, W_(30, "crore") + 0.3))
        ga = P(t, t31 - 0.3, t31)
        label(ctx, "GOODS", BLKX + pw / 2, 650, ga, 30, AMBER2, 3)
        odo(ctx, "PROFIT ₹55,889 CRORE", BLKX + pw / 2, 720, 46, AMBER2, P(t, W_(31, "fifty") - 0.2, W_(31, "crore") + 0.3))
        font(ctx, 20, "Bold"); text(ctx, "one bundle = ₹2,000 crore", BLKX + pw / 2, 770, A_(MUTED, ga), align="center")
        chip(ctx, "COVERS MOST OF THE LOSS", 960, 370, P(t, W_(32, "most") - 0.3, W_(32, "most")), col=GREEN, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, ba)
    # C (33): cross subsidy
    ca = P(t, t33 - 0.4, t33)
    if ca > 0:
        group(ctx)
        headline(ctx, "A cross subsidy", 300, t, t33 - 0.2, 72, WHITE, hi={1, 2})
        track(ctx, -300, W + 300, 660, 1.0)
        goods_train(ctx, 1000, 660, 74, KINDS[:6], t, 1.0, spin=0)
        track(ctx, -300, W + 300, 880, 1.0)
        passenger_train(ctx, 1700, 880, 66, 3, t, 1.0, spin=0)
        chip(ctx, "ONE GROUP PAYS MORE", 560, 460, P(t, W_(33, "more") - 0.3, W_(33, "more")), col=CORAL, size=30, fill=0.9, tcol=INK)
        chip(ctx, "ANOTHER CAN PAY LESS", 1380, 720, P(t, W_(33, "less") - 0.3, W_(33, "less")), col=PASSC, size=30, fill=0.9, tcol=INK)
        arrow(ctx, 800, 470, 1250, 690, P(t, W_(33, "less") - 0.4, W_(33, "less") + 0.2), AMBER2, 6, 18, curve=-0.2)
        ungroup(ctx, ca)
    ctx.restore()
    src_tag(ctx, SRC_C, P(t, t29 - 0.3, t29) * (1 - P(t, t33 - 0.4, t33)))
ev(L(29) - 0.3, "paper", 0.45); ev(W_(29, "auditor", 0) - 0.3, "pop", 0.3)
ev(W_(30, "loss") - 0.3, "dig", 0.45); ev(W_(30, "sixty") - 0.2, "tick", 0.4); ev(W_(31, "profit") - 0.3, "rustle", 0.45); ev(W_(31, "fifty") - 0.2, "tick", 0.4)
ev(W_(32, "cover") - 0.6, "pourbundles", 0.5); ev(W_(32, "most") - 0.3, "chime", 0.35)
ev(L(33) - 0.3, "whoosh", 0.3); ev(W_(33, "more") - 0.3, "pop", 0.35); ev(W_(33, "less") - 0.3, "pop", 0.35)

# =========================================================== H  what it costs the country (34-39)
SX0, SY0, SW_, SH_ = 260, 520, 1400, 230
def scene_cost1(ctx, t):
    t34, t35, t36, t37, t38, t39 = (L(i) for i in range(34, 40))
    ctx.save(); cam(ctx, t, [(t34 - 0.6, 1.0, 960, 540), (t35, 1.0, 960, 540), (t37, 1.0, 960, 540), (W_(37, "ninety") + 0.6, 1.04, 960, 560),
                             (W_(38, "leaving"), 1.14, 1350, 590), (t39 - 0.2, 1.1, 1300, 590), (t39 + 0.6, 1.0, 960, 540), (LE(39) + 0.4, 1.02, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t34, t35 + 0.1, 3, "What it costs the country")
    aa = P(t, t35 - 0.3, t35 + 0.3) * (1 - P(t, t39 - 0.4, t39))
    if aa > 0:
        group(ctx)
        label(ctx, "THE OPERATING RATIO", 960, 300, 1.0, 40, WHITE, 4)
        font(ctx, 24, "Bold"); text(ctx, "rupees spent to earn ₹100", 960, 345, A_(MUTED, P(t, t36 - 0.3, t36)), align="center")
        sp = P(t, t36, t36 + 1.6, LIN)
        lit = P(t, W_(37, "ninety") - 0.2, W_(37, "ninety") + 1.4, LIN)
        note_strip(ctx, SX0, SY0, SW_, SH_, 98.2 * lit + 0.001, sp, 1.0, lit=1.0)
        label(ctx, "₹100 EARNED", 960, SY0 - 22, P(t, W_(36, "earn") - 0.3, W_(36, "earn")) * (1 - P(t, t37 - 0.3, t37)), 28, NOTEC, 3)
        chip(ctx, "2024-25", 560, 420, P(t, t37 - 0.3, t37), size=26, fill=0.2)
        odo(ctx, "98.2", 960, 450, 100, CORAL, P(t, W_(37, "ninety") - 0.2, W_(37, "two") + 0.3))
        sa = P(t, W_(38, "spent") - 0.3, W_(38, "spent"))
        label(ctx, "₹98.2 SPENT", SX0 + SW_ * 0.49, SY0 + SH_ + 48, sa, 32, CORAL, 3)
        la = P(t, W_(38, "leaving") - 0.3, W_(38, "leaving"))
        if la > 0:
            glow(ctx, SX0 + SW_ * 0.99, SY0 + SH_ / 2, 120, AMBER, 0.35 * la)
            ctx.set_source_rgba(*AMBER2[:3], la); ctx.set_line_width(4); rrect(ctx, SX0 + SW_ * 0.979, SY0 - 8, SW_ * 0.026, SH_ + 16, 6); ctx.stroke()
            label(ctx, "₹1.8 LEFT", SX0 + SW_ - 10, SY0 + SH_ + 48, la, 30, AMBER2, 2, align="right")
            for k, (lab, ts) in enumerate((("NEW LINES", W_(38, "lines")), ("STATIONS", W_(38, "stations")), ("TRAINS", W_(38, "trains")))):
                q = P(t, ts - 0.3, ts + 0.1, eback)
                if q <= 0: continue
                x = 1240 + k * 150; y = 440
                ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1) * 0.8); ctx.translate(-x, -y)
                if k == 0: track(ctx, x - 60, x + 60, y, 0.6, s=0.8, ballast=False)
                elif k == 1: station_icon(ctx, x, y + 6, 40, 0.6, WHITE)
                else: loco(ctx, x, y + 8, 46, 0, 0.6, lights=0)
                ctx.restore()
                label(ctx, lab, x, y + 36, clamp(q) * 0.8, 16, MUTED, 1)
        ungroup(ctx, aa)
    ba = P(t, t39 - 0.4, t39)
    if ba > 0:
        group(ctx)
        govt(ctx, 460, 760, 1.5, 1.0, col=hexc("9FB4D8"))
        label(ctx, "THE GOVERNMENT BUDGET", 460, 820, 1.0, 30, hexc("9FB4D8"), 3)
        track(ctx, 1120, 1720, 760, 1.0)
        station_icon(ctx, 1300, 740, 90, 1.0, WHITE)
        loco(ctx, 1570, 760, 100, 0, 1.0)
        label(ctx, "NEW LINES, STATIONS AND TRAINS", 1420, 850, 1.0, 26, WHITE, 2)
        for k in range(6):
            ph = ((t - t39) * 0.7 + k / 6) % 1
            if t < t39: continue
            x = mix(640, 1280, ph); y = mix(560, 600, ph) - 160 * math.sin(math.pi * ph)
            bundle(ctx, x, y, 120, 26, clamp(min(ph, 1 - ph) * 6), col=hexc("8DB8E0"), rot=ph * 1.2)
        ungroup(ctx, ba)
    ctx.restore()
    src_tag(ctx, SRC_B, P(t, t37 - 0.3, t37) * (1 - P(t, t39 - 0.4, t39)))
ev(L(35) - 0.3, "pop", 0.35); ev(L(36), "riffle", 0.45); ev(W_(37, "ninety") - 0.2, "tick", 0.45); ev(W_(37, "ninety") - 0.1, "drain", 0.3)
ev(W_(38, "spent") - 0.3, "pop", 0.3); ev(W_(38, "leaving") - 0.3, "ping", 0.4)
for _w in ("lines", "stations", "trains"): ev(W_(38, _w) - 0.3, "pop", 0.3)
ev(L(39) - 0.3, "whoosh", 0.3); ev(L(39) + 0.2, "rustle", 0.35)

# =========================================================== I  the second cost, cheap but not free (40-44)
def scene_cost2(ctx, t):
    t40, t41, t42, t43, t44 = (L(i) for i in range(40, 45))
    ctx.save(); cam(ctx, t, [(t40 - 0.4, 1.0, 960, 540), (t41, 1.0, 960, 540), (W_(41, "price"), 1.04, 1150, 540), (t42, 1.0, 960, 540), (W_(42, "cleaner"), 1.04, 960, 600),
                             (t43, 1.0, 960, 540), (t44, 1.0, 960, 540), (LE(44) + 0.4, 1.02, 960, 540)], wob=0.4)
    # A (40-41): higher freight rates reach prices
    aa = 1 - P(t, t42 - 0.4, t42)
    if aa > 0:
        group(ctx)
        room(ctx)
        headline(ctx, "A second cost", 300, t, t40 - 0.2, 66, WHITE, hi={1})
        wa = P(t, t41 - 0.3, t41 + 0.3)
        track(ctx, 120, 860, 700, wa, s=1.0)
        for k, (kd, w_) in enumerate((("coal", "coal"), ("cement", "cement"), ("steel", "steel"))):
            q = P(t, W_(41, w_) - 0.3, W_(41, w_) + 0.1, eback)
            if q > 0: wagon(ctx, 240 + k * 250, 700 - (1 - clamp(q)) * 60, 135, kd, 0, clamp(q), label_a=1.0)
        chip(ctx, "HIGHER FREIGHT RATES", 490, 450, P(t, W_(41, "freight") - 0.3, W_(41, "freight")), col=CORAL, size=30, fill=0.9, tcol=INK)
        for k, (lab, w_) in enumerate((("ELECTRICITY", "electric"), ("HOUSES", "houses"), ("GOODS", "goods"))):
            q = P(t, W_(41, w_) - 0.3, W_(41, w_) + 0.1, eback)
            if q <= 0: continue
            x = 1170 + k * 230; y = 640
            arrow(ctx, 880, 560, x - 70, y - 70, clamp(q), mixc(CORAL, AMBER2, 0.4), 4, 14, curve=-0.15)
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            if k == 0:
                pylon(ctx, x - 40, y + 60, 150, 1.0); bulb(ctx, x + 40, y - 10, 60, 1.0, 0.8)
            elif k == 1: home(ctx, x, y + 60, 55, 1.0)
            else:
                ctx.set_source_rgba(*hexc("C9955A")[:3], 1); rrect(ctx, x - 55, y - 30, 110, 90, 6); ctx.fill()
                ctx.set_source_rgba(*hexc("A9773F")[:3], 1); ctx.rectangle(x - 10, y - 30, 20, 90); ctx.fill()
            ctx.restore()
            label(ctx, lab, x, y + 110, clamp(q), 24, WHITE, 2)
            price_tag(ctx, x + 50, y - 110, 90, 46, "+", clamp(q) * P(t, W_(41, "price") - 0.3, W_(41, "price")), col=CORAL, size=34, money=False, rot=0.1)
        ungroup(ctx, aa)
    # B (42): trucks instead of trains
    ba = P(t, t42 - 0.4, t42) * (1 - P(t, t43 - 0.4, t43))
    if ba > 0:
        group(ctx)
        night(ctx, 1.0, 600, t, hills=True)
        ctx.set_source_rgba(*hexc("2B3140")[:3], 1); ctx.rectangle(-300, 600, W + 600, 120); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5); off = (t * 200) % 90
        for k in range(26): ctx.rectangle(-300 + k * 90 - off, 658, 44, 5); ctx.fill()
        for k in range(3):
            x = mix(-200, 1500, ((t - t42) * 0.16 + k * 0.33) % 1)
            for j in range(4):
                ph = ((t * 1.2 + j * 0.25) % 1)
                cloud_puff(ctx, x - 80 - ph * 140, 640 - ph * 90, 26 + ph * 40, 0.35 * (1 - ph), hexc("7A8090"))
            truck(ctx, x, 700, 60, 1.0, col=[hexc("E0A33A"), hexc("C94F4F"), hexc("5CA0D9")][k])
        track(ctx, -300, W + 300, 900, 1.0)
        xg = mix(900, 1300, P(t, t42 - 0.4, LE(42) + 0.4, LIN))
        goods_train(ctx, xg, 900, 70, KINDS, t, 1.0, spin=roll(xg, 70))
        chip(ctx, "SOME BUSINESSES CHOOSE TRUCKS", 960, 330, P(t, W_(42, "trucks") - 0.3, W_(42, "trucks")), col=AMBER, size=32, fill=0.9, tcol=INK)
        chip(ctx, "TRAINS: OFTEN CHEAPER FOR THE COUNTRY", 1340, 410, P(t, W_(42, "cheaper") - 0.3, W_(42, "cheaper")), col=WHITE, size=26, fill=0.9, tcol=INK)
        chip(ctx, "AND CLEANER FOR THE AIR", 1340, 480, P(t, W_(42, "cleaner") - 0.3, W_(42, "cleaner")), col=GREEN, size=26, fill=0.9, tcol=INK)
        ungroup(ctx, ba)
    # C (43-44): a real help, not free
    ca = P(t, t43 - 0.4, t43)
    if ca > 0:
        group(ctx)
        room(ctx)
        te = P(t, W_(44, "pays") - 0.2, W_(44, "pays") + 0.8, eio)
        label(ctx, "A REAL HELP TO MILLIONS OF FAMILIES", 960, 300, P(t, W_(43, "help") - 0.3, W_(43, "help")) * (1 - P(t, t44 - 0.3, t44)), 36, WHITE, 3)
        ticket(ctx, mix(960, 720, te), 560, mix(900, 760, te), 1.0, perf=1.0, tear=te, big_a=0, lab_a=1.0, tear_dx=260 * te, tear_dy=-40 * te, tear_rot=0.12 * te)
        stamp(ctx, "NOT FREE", 1180, 875, t, W_(43, "free") - 0.1, 64, CORAL, -0.12)
        da = P(t, W_(44, "freight") - 0.3, W_(44, "freight"))
        label(ctx, "SOMEONE PAYS FOR THE TORN PART", 960, 300, P(t, t44 - 0.3, t44), 36, AMBER2, 3)
        if da > 0:
            wagon(ctx, 1600, 520, 110, "coal", 0, da)
            label(ctx, "FREIGHT RATES", 1600, 570, da, 26, AMBER2, 2)
        db = P(t, W_(44, "budget") - 0.3, W_(44, "budget"))
        if db > 0:
            govt(ctx, 1600, 800, 0.6, db, col=hexc("9FB4D8"))
            label(ctx, "THE BUDGET", 1600, 850, db, 26, hexc("9FB4D8"), 2)
        ungroup(ctx, ca)
    ctx.restore()
ev(L(40) - 0.3, "pop", 0.3)
for _w in ("coal", "cement", "steel"): ev(W_(41, _w) - 0.3, "coupler", 0.3)
ev(W_(41, "freight") - 0.3, "pop", 0.35)
for _w in ("electric", "houses", "goods"): ev(W_(41, _w) - 0.3, "swish", 0.3)
ev(W_(41, "price") - 0.3, "riser", 0.25)
ev(L(42) - 0.4, "truck", 0.4); ev(W_(42, "trucks") - 0.3, "horn", 0.25); ev(W_(42, "cheaper") - 0.3, "pop", 0.35); ev(W_(42, "cleaner") - 0.3, "chime", 0.3)
ev(L(43) - 0.4, "paper", 0.4); ev(W_(43, "free") - 0.1, "stamp", 0.5); ev(W_(44, "pays") - 0.2, "rip", 0.5)
ev(W_(44, "freight") - 0.3, "pop", 0.35); ev(W_(44, "budget") - 0.3, "pop", 0.35)

# =========================================================== J  recap (45-49)
def scene_recap(ctx, t):
    t45, t46 = L(45), L(46)
    ctx.save(); cam(ctx, t, [(t45 - 0.4, 1.04, 960, 560), (t46, 1.0, 960, 540), (LE(49) + 0.6, 1.02, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Let us put it together", 200, t, t45 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t46 - 0.3, t46))
    cards = (("₹1.38 COST, ₹0.73 PAID", "Per km, on average", 46),
             ("ABOUT ₹60,000 CRORE", "The gap in 2023-24", 47),
             ("GOODS PAY THE MOST", "Their profit covers much of the passenger loss", 48),
             ("OPERATING RATIO NEAR 98", "Little left over to invest", 49))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 300 + k * 440; y = 560
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 280, 400, 540, 1.0, r=26, accent=AMBER)
        if k == 0:
            fare_meter(ctx, x, y - 70, 340, 1.0, "PER KM")
            font(ctx, 40, "Black")
            rtext(ctx, "₹1.38", x + 340 * 0.21, y - 70 - 340 * 0.13 + 14, A_(CORAL, 1), align="center")
            rtext(ctx, "₹0.73", x + 340 * 0.21, y - 70 + 340 * 0.1 + 14, A_(AMBER2, 1), align="center")
        elif k == 1:
            ticket(ctx, x - 10, y - 70, 320, 1.0, tear=0.4, tear_dx=36, tear_dy=-14, tear_rot=0.12, big_a=0, lab_a=1.0, shadow=0.6)
        elif k == 2:
            track(ctx, x - 190, x + 190, y - 20, 1.0, s=0.6, ballast=False)
            wagon(ctx, x - 40, y - 20, 120, "coal", 0, 1.0)
            loco(ctx, x + 150, y - 20, 50, 0, 1.0, lights=0)
        else:
            note_strip(ctx, x - 170, y - 170, 340, 170, 98.2, 1.0, 1.0)
        font(ctx, 28, "Black"); lines_in(ctx, big, x, y + 110, 360, 34, A_(AMBER2, 1))
        font(ctx, 22, "Bold"); lines_in(ctx, small, x, y + 190, 340, 28, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(45) - 0.3, "riser", 0.35)
for _l in (46, 47, 48, 49): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== K  take-away (50-51)
def scene_take(ctx, t):
    t50, t51 = L(50), L(51)
    ha = P(t, t50 - 0.1, t50 + 0.3) * (1 - P(t, t51 - 0.4, t51))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t50 - 0.5, 1.0, 960, 540), (t51, 1.02, 960, 540)], wob=0.4)
        room(ctx, floor=False)
        headline(ctx, "One thing to take with you", 540, t, t50, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t51 - 0.2, t51 + 0.4)
    if pa > 0:
        ctx.save(); cam(ctx, t, [(t51 - 0.2, 1.1, 900, 480), (W_(51, "disappear"), 1.0, 960, 520), (W_(51, "who"), 1.02, 1000, 540), (LE(51) + 1, 1.04, 1000, 540)], wob=0.3)
        group(ctx)
        room(ctx)
        te = P(t, W_(51, "moves") - 0.2, W_(51, "moves") + 1.0, eio)
        ticket(ctx, 760, 470, 860, 1.0, perf=1.0, tear=te, big_a=0, lab_a=1.0, tear_dx=520 * te, tear_dy=60 * te, tear_rot=0.14 * te)
        chip(ctx, "KEPT LOW ON PURPOSE", 760, 200, P(t, W_(51, "low") - 0.3, W_(51, "low")), col=AMBER, size=32, fill=0.9, tcol=INK)
        label(ctx, "THE COST DOES NOT DISAPPEAR", 760, 790, P(t, W_(51, "disappear") - 0.3, W_(51, "disappear")) * (1 - P(t, W_(51, "moves") - 0.2, W_(51, "moves"))), 42, WHITE, 3)
        label(ctx, "IT MOVES TO SOMEONE ELSE", 760, 790, P(t, W_(51, "moves"), W_(51, "moves") + 0.3), 42, AMBER2, 3)
        fa = P(t, W_(51, "someone") - 0.2, W_(51, "someone") + 0.3)
        if fa > 0:
            person_s(ctx, 1640, 900, 56, hexc("4A5D80"), fa)
        wa = P(t, W_(51, "who") - 0.3, W_(51, "who") + 0.1, eback)
        if wa > 0:
            ctx.save(); ctx.translate(1330, 870); SC(ctx, clamp(wa, 0, 1.15)); ctx.translate(-1330, -870)
            chip(ctx, "ASK WHO", 1330, 870, 1.0, col=AMBER, size=44, fill=0.95, tcol=INK); ctx.restore()
        ungroup(ctx, pa)
        ctx.restore()
ev(L(50) - 0.3, "riser", 0.4); ev(L(51) - 0.1, "paper", 0.35); ev(W_(51, "low") - 0.3, "pop", 0.35); ev(W_(51, "moves") - 0.2, "rip", 0.5)
ev(W_(51, "someone") - 0.2, "pop", 0.3); ev(W_(51, "who") - 0.3, "punchclick", 0.5)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(51) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB (2025-26), Railway Budget at a Glance 2026-27, CAG Report No. 3 of 2026. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(51) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(51) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.6, scene_ticket, "rip", 1.0), (L(7) - 0.3, scene_q, "cut", 0.18), (L(9) - 0.6, scene_gap1, "punch", 1.1),
    (L(15) - 0.35, scene_gap2, "whip", 0.4), (L(21) - 0.6, scene_pay1, "punch", 1.1), (L(29) - 0.4, scene_pay2, "focus", 0.6),
    (L(34) - 0.6, scene_cost1, "punch", 1.1), (L(40) - 0.4, scene_cost2, "wipe", 0.6),
    (L(45) - 0.4, scene_recap, "zoom", 0.6), (L(50) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The torn ticket"), (L(7), "Three questions"), (L(9), "How big is the gap"),
            (L(21), "Who pays the torn off part"), (L(34), "What it costs the country"),
            (L(45), "Recap"), (L(50), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(51) + 0.5, DUR + 1)]
QSPAN = [(L(9), L(21)), (L(21), L(34)), (L(34), L(45))]
QLAB = ("THE GAP", "WHO PAYS", "THE COST")
TRACK_END = L(45)
TRACK_HIDE = [(L(9) - 0.6, L(10) + 0.2), (L(21) - 0.6, L(22) + 0.1), (L(34) - 0.6, L(35) + 0.1)]
LEAKS = [L(4) - 0.6, L(21) - 0.6, L(34) - 0.6, L(45) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(45), L(45) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "one", 0), W_(10, "seven"), W_(12, "sixty", 0), W_(25, "one"), W_(37, "ninety")]
AUD = dict(drops=[W_(1, "seventy") - 0.3, W_(6, "torn") - 0.3, W_(12, "sixty", 0) - 0.5, W_(27, "one", 0) - 0.5, W_(32, "cover") - 0.6, W_(37, "ninety") - 0.5],
           progB=[(L(21), L(34))], progC=L(34), intro=L(4),
           beat=[(L(10) + 0.4, L(21) - 0.4), (L(22), L(34) - 0.4), (L(35), L(45) - 0.4), (L(46), L(50) - 0.4)],
           bass0=L(4) + 0.4, take=L(50),
           arp=[(L(4) + 0.4, L(7) - 0.4), (L(24), L(27) - 0.4), (LE(51) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(46) + 0.2], outro=LE(51) + 0.9)
