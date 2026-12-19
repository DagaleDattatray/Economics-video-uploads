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
from obj9 import sewing_machine, coin
from obj10 import *

def src_plfs(ctx, a): src_tag(ctx, "Source: Periodic Labour Force Survey 2025, MoSPI, March 2026", a)
def src_sal(ctx, a): src_tag(ctx, "Source: PLFS 2023-24 (MoSPI), as summarised by JustJobs Network, June 2025", a)
def src_asuse(ctx, a): src_tag(ctx, "Source: Survey of Unincorporated Enterprises 2025, MoSPI, March 2026", a)
def src_eshram(ctx, a): src_tag(ctx, "Source: Ministry of Labour, e-Shram figures, August 2026", a)
def src_ilo(ctx, a): src_tag(ctx, "Source: ILO, World Employment and Social Outlook: Trends 2025", a)

# ---------------------------------------------------------- the crowd of 100 workers (20 columns x 5 rows, column by column)
CX0, CGAP, CY0, RGAP, CS = 314, 68, 390, 92, 27
def grp(k): return 0 if k < 56 else (1 if k < 76 else 2)
GCOL = (SELF_C, CAS_C, REG_C)
def crowd_xy(k, split=0.0):
    c, r = k // 5, k % 5
    return CX0 + c * CGAP + (grp(k) - 1) * 70 * split, CY0 + r * RGAP

def crowd(ctx, t, t0, a=1.0, cols=None, split=0.0, dim=None, female_every=3, pop=True):
    """cols(k) -> (colour, glow 0..1); dim(k) -> alpha factor"""
    for k in range(100):
        q = P(t, t0 + k * 0.012, t0 + k * 0.012 + 0.35, eback) if pop else 1.0
        if q <= 0: continue
        x, y = crowd_xy(k, split)
        col, g = cols(k) if cols else (SLATE, 0.0)
        aa = a * (dim(k) if dim else 1.0)
        if g > 0: glow(ctx, x, y - CS, CS * 1.6, col, 0.22 * g * aa)
        ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -y)
        figure(ctx, x, y, CS, col, aa, female=(k * 7) % female_every == 0)
        ctx.restore()

def lit(t, t0, k, k0, col, base=SLATE, gap=0.025):
    q = P(t, t0 + (k - k0) * gap, t0 + (k - k0) * gap + 0.3)
    return mixc(base, col, q), q

# ---------------------------------------------------------- small people objects
def tea_stall(ctx, cx, base, s, a=1.0, t=0.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B4E2E")[:3], a); rrect(ctx, cx - s, base - 0.55 * s, 2 * s, 0.55 * s, 6); ctx.fill()
    for sx in (-1, 1): ctx.rectangle(cx + sx * 0.95 * s - 0.04 * s, base - 1.5 * s, 0.08 * s, 1.0 * s); ctx.fill()
    for j in range(6):
        ctx.set_source_rgba(*(TEAL if j % 2 == 0 else WHITE)[:3], a)
        x = cx - 1.1 * s + j * 2.2 * s / 6
        ctx.rectangle(x, base - 1.58 * s, 2.2 * s / 6, 0.26 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("C9D1DE")[:3], a)    # kettle
    ctx.arc(cx - 0.4 * s, base - 0.8 * s, 0.22 * s, 0, 6.283); ctx.fill()
    ctx.set_line_width(0.06 * s); ctx.move_to(cx - 0.2 * s, base - 0.86 * s); ctx.line_to(cx - 0.02 * s, base - 0.98 * s); ctx.stroke()
    for k in range(3):                                # little glasses of tea
        ctx.set_source_rgba(*hexc("C98A3E")[:3], a); ctx.rectangle(cx + 0.15 * s + k * 0.22 * s, base - 0.78 * s, 0.14 * s, 0.2 * s); ctx.fill()
    for k in range(3):                                # steam
        ph = t * 1.3 + k
        ctx.set_source_rgba(1, 1, 1, 0.25 * a * (1 - (ph % 1))); ctx.set_line_width(4)
        yy = base - 1.05 * s - (ph % 1) * 0.3 * s
        ctx.move_to(cx - 0.45 * s + k * 0.08 * s, yy); ctx.curve_to(cx - 0.35 * s + k * 0.08 * s, yy - 20, cx - 0.55 * s + k * 0.08 * s, yy - 40, cx - 0.42 * s + k * 0.08 * s, yy - 60); ctx.stroke()
    font(ctx, int(0.2 * s), "Black"); text(ctx, "CHAI", cx, base - 0.2 * s, A_(WHITE, a), align="center", spacing=3)

def wheat(ctx, x, base, h, a=1.0, sway=0.0):
    ctx.set_source_rgba(*hexc("D9B65C")[:3], a); ctx.set_line_width(4)
    ctx.move_to(x, base); ctx.curve_to(x, base - h * 0.5, x + sway, base - h * 0.8, x + sway * 1.3, base - h); ctx.stroke()
    for j in range(5):
        yy = base - h + j * 10; xx = x + sway * 1.3 - sway * 0.1 * j
        ctx.save(); ctx.translate(xx, yy); ctx.scale(1, 0.45)
        ctx.arc(-6, 0, 6, 0, 6.283); ctx.fill(); ctx.arc(6, 4, 6, 0, 6.283); ctx.fill(); ctx.restore()

def worker_card(ctx, cx, cy, p, title, kind, t, ok=0.0):
    if p <= 0: return
    a = clamp(p)
    ctx.save(); ctx.translate(cx, cy + (1 - eo3(clamp(p))) * 120); SCs(ctx, mix(0.85, 1, clamp(p, 0, 1.1)))
    panel(ctx, -170, -210, 340, 420, a, r=22, accent=AMBER)
    base = 90
    if kind == "tea": tea_stall(ctx, 0, base, 95, a, t)
    elif kind == "tailor":
        sewing_machine(ctx, 10, base, 110, a, t, run=1.0)
    elif kind == "farm":
        for j in range(7): wheat(ctx, -120 + j * 40, base, 90 + 10 * (j % 2), a, 6 * math.sin(t * 2 + j))
        figure(ctx, 40, base, 46, hexc("E6B87A"), a)
    elif kind == "rider":
        bicycle(ctx, 0, base - 60, 0.75, 1.0, a, WHITE, spin=t * 6)
        parcel(ctx, -60, base - 150, 0.35, a)
    font(ctx, 26, "Black"); text(ctx, title, 0, 160, A_(WHITE, a), align="center", spacing=2)
    if ok > 0:
        ctx.set_source_rgba(*GREEN[:3], 0.18 * ok * a); rrect(ctx, -110, -190, 220, 46, 23); ctx.fill()
        tick_mark(ctx, -80, -167, 26, ok, GREEN)
        font(ctx, 22, "Black"); text(ctx, "LEGAL WORK", 10, -159, A_(GREEN, ok * a), align="center", spacing=2)
    ctx.restore()

def rig(ctx, t, x0, x1, y, floor, a=1.0, twang=0.0):
    platform(ctx, x0, y, floor, a, -1); platform(ctx, x1, y, floor, a, 1)
    wire(ctx, x0, x1, y, a, 10, t, twang)

def headline(ctx, s, y, t, t0, size=72, col=WHITE, hi=None, a=1.0):
    kwords(ctx, s, W / 2, y, t, t0, size, col, weight="Black", hi=hi, alpha=a)

# =========================================================== A  hook (lines 0-3)
def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.12, 960, 560), (t1, 1.0, 960, 560), (t3, 1.0, 960, 560), (t4, 1.06, 960, 560)], wob=0.5)
    tl = wt(1, "twenty") - 0.2
    tc = wt(2, "more") - 0.1
    def cols(k):
        if k >= 76 and t > tl: return lit(t, tl, k, 76, REG_C)
        return SLATE, 0.0
    dim = lambda k: (1 - 0.55 * P(t, t3 - 0.2, t3 + 0.4))
    crowd(ctx, t, 0.3, 1.0, cols, dim=dim)
    # no-contract marks over 14 of the 24 salaried
    for j, k in enumerate(range(76, 100)):
        if j % 12 >= 7 or j >= 24: continue
        q = P(t, tc + j * 0.06, tc + j * 0.06 + 0.3, eback)
        if q <= 0: continue
        x, y = crowd_xy(k)
        ctx.save(); ctx.translate(x, y - 2.5 * CS); SCs(ctx, clamp(q, 0, 1.2)); ctx.translate(-x, -(y - 2.5 * CS))
        doc_icon(ctx, x, y - 2.5 * CS, 30, (1 - 0.55 * P(t, t3 - 0.2, t3 + 0.4)), WHITE, sign=False)
        cross_mark(ctx, x, y - 2.5 * CS, 22, 1.0, CORAL)
        ctx.restore()
    ctx.restore()
    # words above
    a0 = 1 - P(t, t1 - 0.3, t1)
    if t < t1: headline(ctx, "100 people who work in India", 250, t, wt(0, "hundred") - 0.2, 56, WHITE, hi={0}, a=a0)
    a1 = P(t, tl, tl + 0.4) * (1 - P(t, t3 - 0.3, t3))
    odometer(ctx, "24", 760, 285, 110, A_(REG_C, a1), P(t, tl, tl + 1.0), spins=1)
    font(ctx, 30, "Black"); text(ctx, "GET A REGULAR WAGE OR SALARY", 860, 270, A_(WHITE, a1), spacing=3)
    font(ctx, 26, "Bold"); text(ctx, "OUT OF 100", 860, 306, A_(MUTED, a1), spacing=3)
    a2 = P(t, tc, tc + 0.4) * (1 - P(t, t3 - 0.3, t3))
    if a2 > 0:
        chip(ctx, "MORE THAN HALF OF THEM: NO WRITTEN CONTRACT", W / 2, 880, a2, col=CORAL, size=28, fill=0.22, tcol=WHITE)
    if t > t3 - 0.2:
        headline(ctx, "The informal economy", 560, t, wt(3, "informal") - 0.2, 110, WHITE, hi={1})
        font(ctx, 34, "Bold"); text(ctx, "where most Indians earn their living", W / 2, 650, A_(AMBER2, P(t, wt(3, "most") - 0.2, wt(3, "most") + 0.4)), align="center")
    src_plfs(ctx, P(t, tl, tl + 0.5) * (1 - P(t, tc - 0.3, tc)))
    src_sal(ctx, P(t, tc, tc + 0.5) * (1 - P(t, t3 - 0.3, t3)))
ev(0.2, "riser", 0.35); ev(0.3, "cascade", 0.35); ev(wt(1, "twenty") - 0.2, "rise", 0.5)
for _j in range(0, 14, 2): ev(wt(2, "more") - 0.1 + _j * 0.06, "pop", 0.35)
boom_at(wt(3, "informal") - 0.1, 0.35, 0.5)

# =========================================================== B  three questions (lines 4-7)
def scene_questions(ctx, t):
    t4, t8 = L(4), L(8)
    ctx.save(); cam(ctx, t, [(t4 - 0.3, 0.96, 960, 540), (t8, 1.04, 960, 540)], wob=0.4)
    headline(ctx, "Three questions", 400, t, t4, 96, WHITE, hi={0})
    p = P(t, t4 + 0.3, t4 + 0.9, eback)
    if p > 0:
        ctx.save(); ctx.translate(W / 2, 800); SCs(ctx, 0.42 * clamp(p, 0, 1.1)); ctx.translate(-W / 2, -800)
        rig(ctx, t, 560, 1360, 560, 900, 1.0)
        acrobat(ctx, 960 + 180 * math.sin(t * 0.7), wire_y(960 + 180 * math.sin(t * 0.7), 560, 1360, 560), 40, AMBER2, 1.0, t)
        net(ctx, 600, 1320, 760, 90, 1.0, labels=False)
        ctx.restore()
    ctx.restore()
    qchips(ctx, t, [("1  WHAT IT IS", wt(5, "what") - 0.1), ("2  HOW BIG", wt(6, "how") - 0.1), ("3  WHY IT MATTERS", wt(7, "why") - 0.1)], 580)
ev(wt(5, "what") - 0.1, "pop", 0.55); ev(wt(6, "how") - 0.1, "pop", 0.55); ev(wt(7, "why") - 0.1, "pop", 0.55)

# =========================================================== C  the circus (lines 8-14)
LX0, LX1, RX0, RX1, WY, FLOOR = 170, 850, 1070, 1750, 360, 905
def walker_x(t, x0, x1, t0, speed=0.06, ph=0.0):
    u = 0.5 + 0.38 * math.sin((t - t0) * speed * 6.283 + ph)
    return mix(x0 + 90, x1 - 90, u)

def scene_circus(ctx, t):
    t8, t9, t10, t11, t12, t13, t14, t15 = L(8), L(9), L(10), L(11), L(12), L(13), L(14), L(15)
    ts = wt(11, "slip") - 0.1             # the slip
    ctx.save()
    cam(ctx, t, [(t8 - 0.3, 1.25, 960, 300), (t9, 1.0, 960, 540), (t10, 1.25, 520, 560), (ts, 1.25, 520, 600), (ts + 1.6, 1.2, 520, 640),
                 (t12, 1.25, 1410, 560), (t13, 1.0, 960, 540), (t14, 1.05, 960, 540), (t14 + 1.2, 1.3, 1410, 640), (t15, 1.3, 1410, 700)], wob=0.7)
    tent_bg(ctx, P(t, t8 - 0.3, t8 + 0.8), t)
    spotlight(ctx, 520, -60, 520, FLOOR, 600, P(t, t9, t9 + 0.8))
    spotlight(ctx, 1410, -60, 1410, FLOOR, 600, P(t, t9 + 0.3, t9 + 1.1))
    # ring floor
    ctx.set_source_rgba(*hexc("3A2A2A")[:3], 0.8); ctx.rectangle(-400, FLOOR, W + 800, 300); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 0.5); ctx.rectangle(-400, FLOOR, W + 800, 6); ctx.fill()
    ra = P(t, t9 - 0.2, t9 + 0.6)
    rig(ctx, t, LX0, LX1, WY, FLOOR, ra, twang=0.7 * math.exp(-max(0, t - ts) * 2) * (t > ts))
    rig(ctx, t, RX0, RX1, WY, FLOOR, ra, twang=0.6 * math.exp(-max(0, t - t14 - 0.4) * 2.5) * (t > t14 + 0.4))
    # the net under the left wire
    tn = wt(10, "safety") - 0.2
    pn = P(t, tn, tn + 0.9, eo5)
    land = ts + 0.85
    bnc = 0.0
    if t > land: bnc = math.exp(-(t - land) * 3) * abs(math.sin((t - land) * 9))
    if pn > 0:
        net(ctx, LX0 + 20, LX1 - 20, 700, 110, pn, bounce=bnc * 1.4, mesh=pn)
    # left walker: walks, slips, falls into the net, bounces, waves
    xl = walker_x(t, LX0, LX1, t9, 0.05)
    if t < ts:
        acrobat(ctx, xl, wire_y(xl, LX0, LX1, WY), 46, AMBER2, ra, t)
    else:
        xs = walker_x(ts, LX0, LX1, t9, 0.05)
        u = clamp((t - ts) / 0.85)
        yfall = mix(wire_y(xs, LX0, LX1, WY), 700 + 100 + 60 * bnc * 1.4 - 40, u * u)
        if u >= 1: yfall = 700 + 100 + 60 * bnc * 1.4 - 40 - 40 * bnc
        acrobat(ctx, xs + 60 * u, yfall, 46, AMBER2, ra, t, fall=min(u, 1) * (0.6 if u < 1 else 0.6 - 0.6 * P(t, land + 0.8, land + 1.4)), pole=u < 0.3)
    # right walker: no net
    xr = walker_x(t, RX0, RX1, t9, 0.045, 1.7)
    wob = 1.6 * P(t, t14 + 0.2, t14 + 0.6) * (1 - P(t, t14 + 2.2, t14 + 3.0))
    acrobat(ctx, xr, wire_y(xr, RX0, RX1, WY), 46, hexc("9FC0FF"), ra, t, wob=wob)
    # equal skill meters (line 13)
    tk = wt(13, "skilled") - 0.4
    for x, col in ((520, AMBER), (1410, AMBER)):
        q = P(t, tk, tk + 0.6) * (1 - P(t, t14 - 0.2, t14 + 0.2))
        if q > 0:
            panel(ctx, x - 170, 200, 340, 90, q, r=18)
            font(ctx, 20, "Bold"); text(ctx, "SKILL", x - 140, 236, A_(MUTED, q), spacing=3)
            text(ctx, "EFFORT", x - 140, 270, A_(MUTED, q), spacing=3)
            for j, yy in enumerate((230, 264)):
                ctx.set_source_rgba(*SLATE[:3], q); rrect(ctx, x - 40, yy - 10, 190, 14, 7); ctx.fill()
                ctx.set_source_rgba(*col[:3], q); rrect(ctx, x - 40, yy - 10, 190 * 0.85 * P(t, tk + 0.2 + j * 0.2, tk + 0.9 + j * 0.2), 14, 7); ctx.fill()
    ctx.restore()
    # screen-space labels
    la = P(t, tn + 0.5, tn + 1.0) * (1 - P(t, t13 - 0.3, t13))
    chip(ctx, "SAFETY NET", 520, 880, la, col=GREEN, size=28, fill=0.25, tcol=WHITE)
    lb = P(t, wt(12, "nothing") - 0.2, wt(12, "nothing") + 0.3) * (1 - P(t, t13 - 0.3, t13))
    chip(ctx, "NOTHING UNDERNEATH", 1410, 880, lb, col=CORAL, size=28, fill=0.25, tcol=WHITE)
    if t > t14 - 0.2:
        qa = P(t, t14 - 0.2, t14 + 0.3)
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.7 * qa); rrect(ctx, 360, 800, 1200, 100, 50); ctx.fill()
        headline(ctx, "The difference: what happens when it goes wrong", 868, t, t14, 46, WHITE, hi={5, 6})
ev(L(8) - 0.2, "drumroll", 0.35); ev(L(9) + 0.2, "cymbal", 0.25); ev(L(9) + 0.4, "applause", 0.3)
ev(wt(10, "safety") - 0.2, "slide", 0.4)
ev(wt(11, "slip") - 0.1, "gasp", 0.5); ev(wt(11, "slip") - 0.05, "twang", 0.5); ev(wt(11, "slip") + 0.8, "netbounce", 0.7); ev(wt(11, "slip") + 1.6, "applause", 0.3)
ev(wt(12, "nothing") - 0.2, "impact", 0.3); ev(L(14) + 0.3, "gasp", 0.5); ev(L(14) + 0.4, "twang", 0.45)

# =========================================================== D  three strands (lines 15-18)
def scene_strands(ctx, t):
    t15, t16, t17, t18, t19 = L(15), L(16), L(17), L(18), L(19)
    ctx.save(); cam(ctx, t, [(t15 - 0.3, 1.0, 960, 540), (t16, 1.03, 960, 560), (t18, 1.06, 960, 580), (t19, 1.08, 960, 580)], wob=0.4)
    tent_bg(ctx, 0.35, t)
    tts = [wt(16, "written") - 0.2, wt(17, "paid") - 0.2, wt(18, "social") - 0.2]
    st = tuple(P(t, x, x + 1.0, eio) for x in tts)
    net(ctx, 220, 1700, 560, 220, 1.0, strands=st, labels=True, mesh=0.6, bounce=0.05 * math.sin(t * 2))
    # icon cards above with what each strand does
    info = (("doc", "JOB CANNOT VANISH", "OVERNIGHT"), ("bed", "SICK DAY IS", "STILL PAID"), ("shield", "PENSION OR", "HEALTH COVER"))
    for i in range(3):
        q = P(t, tts[i] + 0.3, tts[i] + 0.8, eback)
        if q <= 0: continue
        x = 480 + i * 480
        ctx.save(); ctx.translate(x, 330); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -330)
        panel(ctx, x - 200, 230, 400, 200, 1.0, r=22, accent=NET_C[i])
        if i == 0: doc_icon(ctx, x - 120, 330, 90, 1.0)
        elif i == 1: bed_icon(ctx, x - 120, 330, 90, 1.0, WHITE)
        else: shield_icon(ctx, x - 120, 330, 100, 1.0, NET_C[2])
        font(ctx, 24, "Black"); text(ctx, info[i][1], x - 50, 320, A_(WHITE, 1.0), spacing=1)
        text(ctx, info[i][2], x - 50, 354, A_(NET_C[i], 1.0), spacing=1)
        ctx.restore()
    ctx.restore()
    chip(ctx, "THE SAFETY NET OF A JOB", W / 2, 200, P(t, t15 - 0.1, t15 + 0.4), size=30, fill=0.22)
for _w, _i in (("written", 16), ("paid", 17), ("social", 18)): ev(wt(_i, _w) - 0.2, "slide", 0.45); ev(wt(_i, _w) + 0.4, "pop", 0.4)

# =========================================================== E  informal is not illegal (lines 19-22)
def scene_informal(ctx, t):
    t19, t20, t21, t22, t23 = L(19), L(20), L(21), L(22), L(23)
    ctx.save(); cam(ctx, t, [(t19 - 0.3, 1.0, 960, 540), (t20, 1.0, 960, 540), (t21, 0.98, 960, 560), (t22, 1.0, 960, 560), (t23, 1.04, 960, 560)], wob=0.4)
    # net loses its strands
    ah = 1 - P(t, t20 - 0.4, t20)
    if ah > 0:
        rem = 1 - P(t, wt(19, "without") - 0.2, wt(19, "without") + 0.8)
        net(ctx, 220, 1700, 560, 220, ah, strands=(rem, rem, rem), holes=1 - rem, mesh=0.6 * rem + 0.2, labels=False)
        headline(ctx, "No net = informal work", 330, t, wt(19, "informal") - 0.3, 72, WHITE, hi={3}, a=ah)
    # stamp
    if t > t20 - 0.2:
        a = 1 - P(t, t21 - 0.3, t21)
        stamp(ctx, "INFORMAL IS NOT ILLEGAL", W / 2, 520, t, wt(20, "illegal") - 0.1, 80, GREEN, rot=-0.05) if a > 0.01 else None
    # four honest jobs
    kinds = (("TEA STALL", "tea", "tea"), ("TAILOR", "tailor", "tailor"), ("FARM WORKER", "farm", "farm"), ("DELIVERY RIDER", "rider", "delivery"))
    okt = wt(21, "honest") - 0.1
    for i, (ttl, kd, w0) in enumerate(kinds):
        p = P(t, wt(21, w0) - 0.3, wt(21, w0) + 0.3, eback)
        x = 330 + i * 420
        outp = P(t, t22 + 0.3, t22 + 1.2)
        worker_card(ctx, x, 560 + 30 * outp, p, ttl, kd, t, ok=P(t, okt + i * 0.12, okt + i * 0.12 + 0.4))
    # the system box they are outside of
    q = P(t, t22 + 0.2, t22 + 1.0, eo5)
    if q > 0:
        ctx.set_source_rgba(*BLUE[:3], 0.12 * q); rrect(ctx, 560, 170, 800, 170, 26); ctx.fill()
        ctx.set_source_rgba(*BLUE[:3], 0.8 * q); ctx.set_line_width(4); ctx.set_dash([18, 12]); rrect(ctx, 560, 170, 800, 170, 26); ctx.stroke(); ctx.set_dash([])
        font(ctx, 24, "Bold"); text(ctx, "THE SYSTEM", W / 2, 215, A_(BLUE, q), align="center", spacing=5)
        font(ctx, 34, "Black"); text(ctx, "contracts  ·  records  ·  benefits", W / 2, 275, A_(WHITE, q), align="center")
        font(ctx, 24, "Bold"); text(ctx, "THE WORK HAPPENS OUTSIDE IT", W / 2, 900, A_(AMBER2, q), align="center", spacing=4)
    ctx.restore()
ev(wt(19, "without") - 0.2, "snap", 0.5); ev(wt(19, "without") + 0.2, "snap", 0.4); ev(wt(19, "without") + 0.5, "snap", 0.35)
ev(wt(20, "illegal") - 0.1, "stamp", 0.7); boom_at(wt(20, "illegal"), 0.25, 0.3)
for _w in ("tea", "tailor", "farm", "delivery"): ev(wt(21, _w) - 0.3, "pop", 0.5)
ev(wt(21, "honest"), "ding", 0.35); ev(L(22) + 0.2, "slide", 0.4)

# =========================================================== F  how big: the shape of work (lines 23-29)
def scene_shape(ctx, t):
    t23, t24, t25, t26, t27, t28, t29, t30 = L(23), L(24), L(25), L(26), L(27), L(28), L(29), L(30)
    ta, tb, tc = wt(25, "fifty") - 0.2, wt(27, "twenty") - 0.2, wt(28, "twenty") - 0.2
    sp = P(t, tc + 0.9, tc + 1.8, eio)
    ctx.save(); cam(ctx, t, [(t23 - 0.3, 1.0, 960, 540), (t25, 1.0, 960, 560), (t29, 1.0, 960, 560), (t30, 1.04, 960, 580)], wob=0.4)
    def cols(k):
        g = grp(k)
        t0 = (ta, tb, tc)[g]
        if t > t0: return lit(t, t0, k, (0, 56, 76)[g], GCOL[g], gap=0.015)
        return SLATE, 0.0
    show = P(t, t24 + 0.2, t24 + 0.8)
    if show > 0: crowd(ctx, t, t24 + 0.1, show, cols, split=sp)
    # farming bracket (line 29)
    tf = wt(29, "forty") - 0.2
    q = P(t, tf, tf + 1.0, eio)
    if q > 0:
        x0 = crowd_xy(0, sp)[0] - 30; x1 = crowd_xy(40, sp)[0] + 30
        ctx.set_source_rgba(*GREEN[:3], 0.18 * q); rrect(ctx, x0, 795, (x1 - x0) * q, 22, 11); ctx.fill()
        ctx.set_source_rgba(*GREEN[:3], q); ctx.set_line_width(4); ctx.move_to(x0, 830); ctx.line_to(x0 + (x1 - x0) * q, 830); ctx.stroke()
        for j in range(int(12 * q)): wheat(ctx, x0 + 20 + j * (x1 - x0 - 40) / 11, 820, 40, q * 0.9, 3 * math.sin(t * 2 + j))
        font(ctx, 30, "Black"); text(ctx, "43 OF 100 WORK IN FARMING", x0, 880, A_(GREEN, q))
    ctx.restore()
    if t < t25:
        headline(ctx, "How big is it in India?", 300 if t < t24 else 250, t, t23, 76 if t < t24 else 56, WHITE, hi={2})
    a = P(t, t24, t24 + 0.4) * (1 - P(t, t25 - 0.3, t25))
    font(ctx, 26, "Bold"); text(ctx, "OUT OF EVERY 100 WORKERS", W / 2 - 220, 165, A_(MUTED, P(t, t24 + 0.6, t24 + 1.0)), align="center", spacing=4)
    # three group labels on top
    labs = (("56", "SELF EMPLOYED", ta), ("20", "CASUAL", tb), ("24", "REGULAR SALARY", tc))
    for g, (n, lab, t0) in enumerate(labs):
        p = P(t, t0, t0 + 0.6)
        if p <= 0: continue
        ks = (0, 56, 76)[g]; ke = (55, 75, 99)[g]
        xm = (crowd_xy(ks, sp)[0] + crowd_xy(ke, sp)[0]) / 2
        if g == 0 and sp < 0.5: xm = mix(560, xm, sp * 2)
        odometer(ctx, n, xm, 272, 72, A_(GCOL[g], 1.0), p)
        font(ctx, 22, "Black"); text(ctx, lab, xm, 306, A_(WHITE, clamp(p * 2)), align="center", spacing=2)
    # what self employed means
    q2 = P(t, t26 - 0.1, t26 + 0.4) * (1 - P(t, t27 - 0.3, t27))
    if q2 > 0: chip(ctx, "a farm, a shop, a small business, or helping in a family one", W / 2, 875, q2, col=AMBER, size=26, fill=0.2, tcol=WHITE)
    q3 = P(t, wt(27, "paid") - 0.2, wt(27, "paid") + 0.3) * (1 - P(t, t28 - 0.3, t28))
    if q3 > 0: chip(ctx, "paid by the day or by the task", W / 2, 875, q3, col=CORAL, size=26, fill=0.2, tcol=WHITE)
    src_plfs(ctx, P(t, t24, t24 + 0.5) * (1 - P(t, t30 - 0.3, t30)))
ev(L(24), "paper", 0.4); ev(wt(25, "fifty") - 0.2, "rise", 0.45); ev(wt(27, "twenty") - 0.2, "rise", 0.4); ev(wt(28, "twenty") - 0.2, "rise", 0.4)
ev(wt(28, "twenty") + 0.9, "slide", 0.45); ev(wt(29, "forty") - 0.2, "slide", 0.4)

# =========================================================== G  a salary is not a net (lines 30-33)
def scene_salaried(ctx, t):
    t30, t31, t32, t33, t34 = L(30), L(31), L(32), L(33), L(34)
    t58, t53 = wt(31, "fifty") - 0.2, wt(32, "fifty") - 0.2
    ctx.save(); cam(ctx, t, [(t30 - 0.3, 1.04, 960, 540), (t31, 1.0, 960, 540), (t33, 1.0, 960, 540), (t34, 1.05, 960, 520)], wob=0.4)
    fa = 1 - P(t, t33 - 0.3, t33 + 0.2)
    if t < t31 + 0.3:
        headline(ctx, "A salary alone is not a safety net", 300, t, t30, 64, WHITE, hi={5, 6}, a=1 - P(t, t31 - 0.2, t31 + 0.2))
    for i, (x, t0, n, lab) in enumerate(((560, t58, 58, "NO WRITTEN CONTRACT"), (1360, t53, 53, "NO SOCIAL SECURITY"))):
        p = P(t, t31 + 0.1 + i * 0.6, t31 + 1.4 + i * 0.6)
        if p <= 0 or fa <= 0: continue
        panel(ctx, x - 330, 250, 660, 640, fa * clamp(p * 2), r=24)
        font(ctx, 22, "Bold"); text(ctx, "100 SALARIED WORKERS", x, 300, A_(MUTED, fa * clamp(p * 2)), align="center", spacing=3)
        hp = P(t, t0, t0 + 1.4)
        waffle(ctx, x - 225, 330, 40, int(round(n * hp)), p, REG_C, CORAL, fa, order_from_end=False, gap=5)
        q = P(t, t0, t0 + 0.8)
        odometer(ctx, str(n), x - 120, 850, 74, A_(CORAL, fa), q)
        font(ctx, 24, "Black"); text(ctx, lab, x - 60, 838, A_(WHITE, fa * clamp(q * 2)))
        font(ctx, 20, "Bold"); text(ctx, "IN EVERY 100", x - 60, 866, A_(MUTED, fa * clamp(q * 2)), spacing=2)
    # line 33: salaried walker on a wire, no net
    q = P(t, t33 - 0.2, t33 + 0.6)
    if q > 0:
        tent_bg(ctx, 0.4 * q, t)
        rig(ctx, t, 460, 1460, 460, 930, q)
        x = 960 + 220 * math.sin((t - t33) * 0.9)
        acrobat(ctx, x, wire_y(x, 460, 1460, 460), 54, REG_C, q, t, prop="case", wob=0.5)
        chip(ctx, "MONTHLY SALARY", x, 300, q, col=BLUE, size=26, fill=0.25, tcol=WHITE)
        font(ctx, 40, "Black"); text(ctx, "...but still no net underneath", 960, 800, A_(CORAL, P(t, wt(33, "without") - 0.2, wt(33, "without") + 0.3)), align="center")
    ctx.restore()
    src_sal(ctx, P(t, t31, t31 + 0.5) * (1 - P(t, t34 - 0.3, t34)))
ev(L(31) + 0.2, "pop", 0.4); ev(L(31) + 0.8, "pop", 0.4); ev(wt(32, "fifty") - 0.1, "chime", 0.25); ev(L(33) - 0.2, "swish", 0.4); ev(L(33) + 0.6, "twang", 0.3)

# =========================================================== H  small businesses (lines 34-38)
def scene_street(ctx, t):
    t34, t35, t36, t37, t38, t39 = L(34), L(35), L(36), L(37), L(38), L(39)
    t79, t128 = wt(36, "seven") - 0.2, wt(37, "twelve") - 0.2
    ctx.save(); cam(ctx, t, [(t34 - 0.3, 1.1, 960, 560), (t35, 1.0, 960, 540), (t37, 1.0, 960, 540), (t38, 1.12, 700, 560), (t39, 1.16, 700, 580)], wob=0.5)
    # dusk sky and road
    ctx.set_source_rgba(*hexc("3D2C4E")[:3], 0.35); ctx.rectangle(-200, 300, W + 400, 380); ctx.fill()
    ctx.set_source_rgba(*hexc("2A3550")[:3], 1); ctx.rectangle(-200, 815, W + 400, 200); ctx.fill()
    for k in range(14):
        ctx.set_source_rgba(*AMBER2[:3], 0.5); ctx.rectangle(-100 + k * 160 + (t * 40) % 160, 860, 70, 6); ctx.fill()
    # 79 shops in three rows, one shop = 10 lakh businesses
    street(ctx, 120, 1800, 560, 79, t, L(35) + 0.2, 1.0, per=0.03, h=100, w=58, rows=3, gapy=125)
    # workers in front, one figure = 40 lakh workers (32 figures)
    for k in range(32):
        q = P(t, t128 + k * 0.03, t128 + k * 0.03 + 0.3, eback)
        if q <= 0: continue
        x = 150 + k * 52; b = 905
        ctx.save(); ctx.translate(x, b); SCs(ctx, clamp(q, 0, 1.15)); ctx.translate(-x, -b)
        figure(ctx, x, b, 20, (AMBER2, TEAL, WHITE)[k % 3], 1.0, female=k % 3 == 1); ctx.restore()
    ctx.restore()
    if t < t36: headline(ctx, "Now the small businesses", 300, t, t34, 70, WHITE, hi={3})
    q = P(t, t35 - 0.1, t35 + 0.4) * (1 - P(t, t36 - 0.2, t36))
    if q > 0: chip(ctx, "SMALL, UNREGISTERED BUSINESSES OUTSIDE FARMING", W / 2, 230, q, size=28, fill=0.22)
    # counters top
    ah = 1 - P(t, t39 - 0.4, t39)
    p1 = P(t, t79, t79 + 1.2)
    if p1 > 0:
        panel(ctx, 220, 160, 680, 120, ah * clamp(p1 * 2), r=20, accent=AMBER)
        odometer(ctx, "7.9", 360, 252, 76, A_(AMBER2, ah), p1)
        font(ctx, 30, "Black"); text(ctx, "CRORE BUSINESSES", 450, 228, A_(WHITE, ah * clamp(p1 * 2)))
        font(ctx, 20, "Bold"); text(ctx, "1 SHOP = 10 LAKH", 450, 260, A_(MUTED, ah * clamp(p1 * 2)), spacing=2)
    p2 = P(t, t128, t128 + 1.2)
    if p2 > 0:
        panel(ctx, 1020, 160, 680, 120, ah * clamp(p2 * 2), r=20, accent=TEAL)
        odometer(ctx, "12.8", 1180, 252, 76, A_(TEAL, ah), p2)
        font(ctx, 30, "Black"); text(ctx, "CRORE WORKERS", 1290, 228, A_(WHITE, ah * clamp(p2 * 2)))
        font(ctx, 20, "Bold"); text(ctx, "1 FIGURE = 40 LAKH", 1290, 260, A_(MUTED, ah * clamp(p2 * 2)), spacing=2)
    q = P(t, t38, t38 + 0.5) * ah
    if q > 0: chip(ctx, "SHOPS, WORKSHOPS AND STALLS ON ALMOST EVERY STREET", W / 2, 330, q, col=AMBER, size=26, fill=0.25, tcol=WHITE)
    src_asuse(ctx, P(t, t36, t36 + 0.5) * ah)
ev(L(35) + 0.2, "cascade", 0.4)
for _k in range(0, 79, 6): ev(L(35) + 0.2 + _k * 0.03, "pop", 0.2)
for _k in range(0, 32, 4): ev(wt(37, "twelve") - 0.2 + _k * 0.03, "step", 0.25)
ev(L(38), "swish", 0.35)

# =========================================================== I  e-Shram (line 39)
def scene_eshram(ctx, t):
    t39, t40 = L(39), L(40)
    te = L(39) + 0.1
    tn = wt(39, "thirty") - 0.2
    ctx.save(); cam(ctx, t, [(t39 - 0.3, 1.0, 960, 540), (tn, 1.04, 960, 520), (t40, 1.1, 960, 520)], wob=0.4)
    # a growing fan of cards
    for k in range(9):
        q = P(t, tn - 0.4 + k * 0.08, tn + k * 0.08, eo5)
        if q <= 0: continue
        eshram_card(ctx, mix(960, 700 + k * 65, q), mix(900, 560 - 8 * math.sin(k), q), 150, 0.8 * q, rot=(k - 4) * 0.06 * q)
    p = P(t, te, te + 0.6, eback)
    if p > 0: eshram_card(ctx, 960, mix(1100, 500, clamp(p)), 230, 1.0, rot=0.02 * math.sin(t), glow_=P(t, tn, tn + 0.8))
    ctx.restore()
    font(ctx, 26, "Bold"); text(ctx, "GOVERNMENT PORTAL FOR UNORGANISED WORKERS", W / 2, 230, A_(MUTED, P(t, t39, t39 + 0.5)), align="center", spacing=3)
    q = P(t, tn, tn + 1.2)
    if q > 0:
        font(ctx, 34, "Black"); text(ctx, "MORE THAN", 640, 860, A_(WHITE, clamp(q * 2)), align="center")
        odometer(ctx, "31", 900, 880, 110, A_(AMBER2, 1), q)
        font(ctx, 40, "Black"); text(ctx, "CRORE REGISTERED", 1220, 860, A_(WHITE, clamp(q * 2)), align="center")
    src_eshram(ctx, P(t, t39, t39 + 0.5))
ev(L(39) + 0.1, "whoosh", 0.4); ev(wt(39, "thirty") - 0.2, "rise", 0.45); boom_at(wt(39, "thirty") + 0.9, 0.2, 0.3)

# =========================================================== J  the world (lines 40-42)
def scene_world(ctx, t):
    t40, t41, t42, t43 = L(40), L(41), L(42), L(43)
    ctx.save(); cam(ctx, t, [(t40 - 0.3, 1.08, 960, 520), (t41, 1.0, 960, 540), (t42, 1.0, 960, 540), (t43, 1.04, 960, 540)], wob=0.4)
    world_map(ctx, {"356": (P(t, t40, t40 + 0.6), AMBER)}, 0.55 * P(t, t40 - 0.3, t40 + 0.5), x0=60, y0=170, w=1800)
    ctx.restore()
    headline(ctx, "India is not alone", 240, t, t40, 64, WHITE, hi={3}, a=1 - P(t, t41 - 0.3, t41))
    t58 = wt(41, "fifty") - 0.3
    p = P(t, t41 + 0.2, t41 + 1.6)
    if p > 0:
        panel(ctx, 1080, 250, 640, 620, clamp(p * 2), r=24)
        font(ctx, 22, "Bold"); text(ctx, "100 WORKERS IN THE WORLD", 1400, 300, A_(MUTED, clamp(p * 2)), align="center", spacing=3)
        waffle(ctx, 1160, 330, 42, int(58 * P(t, t58, t58 + 1.4)), p, SLATE, AMBER, 1.0, order_from_end=False, gap=6)
        odometer(ctx, "58", 1260, 850, 70, A_(AMBER2, 1), P(t, t58, t58 + 0.9))
        font(ctx, 24, "Black"); text(ctx, "IN INFORMAL WORK", 1320, 838, A_(WHITE, P(t, t58, t58 + 0.5)))
        font(ctx, 20, "Bold"); text(ctx, "ABOUT, IN 2024", 1320, 866, A_(MUTED, P(t, t58, t58 + 0.5)), spacing=2)
    q = P(t, t42 - 0.1, t42 + 0.6)
    if q > 0:
        for i, (lab, up, col, w0) in enumerate((("POORER COUNTRIES", True, CORAL, "poorer"), ("RICHER COUNTRIES", False, GREEN, "richer"))):
            qq = P(t, wt(42, w0) - 0.3, wt(42, w0) + 0.4, eback)
            if qq <= 0: continue
            y = 420 + i * 230
            panel(ctx, 200, y - 80, 760, 170, clamp(qq), r=22, accent=col)
            font(ctx, 34, "Black"); text(ctx, lab, 250, y, A_(WHITE, clamp(qq)))
            font(ctx, 26, "Bold"); text(ctx, "share much higher" if up else "share lower", 250, y + 44, A_(col, clamp(qq)))
            ay = y + 10
            arrow(ctx, 860, ay + (40 if up else -50), 860, ay + (-50 if up else 40), clamp(qq), col, lw=10, head=26)
    src_ilo(ctx, P(t, t41, t41 + 0.5))
ev(L(40), "swish", 0.4); ev(wt(41, "fifty") - 0.3, "rise", 0.4); ev(wt(42, "poorer") - 0.3, "pop", 0.5); ev(wt(42, "richer") - 0.3, "pop", 0.5)

# =========================================================== K  why it matters: the worker (lines 43-47)
def scene_worker(ctx, t):
    t43, t44, t45, t46, t47, t48 = L(43), L(44), L(45), L(46), L(47), L(48)
    ctx.save(); cam(ctx, t, [(t43 - 0.3, 1.0, 960, 540), (t45, 1.0, 960, 540), (t46, 1.02, 960, 540), (t47, 1.06, 1300, 560), (t48, 1.1, 1300, 560)], wob=0.4)
    if t < t45 - 0.1:
        headline(ctx, "So why does it matter?", 420, t, t43, 90, WHITE, hi={3})
        font(ctx, 34, "Bold"); text(ctx, "Start with the worker", W / 2, 540, A_(AMBER2, P(t, t44 - 0.2, t44 + 0.3) * (1 - P(t, t45 - 0.4, t45 - 0.1))), align="center")
    ts = wt(45, "sick") - 0.3
    a = P(t, t45 - 0.3, t45 + 0.3)
    if a > 0:
        # sick in bed
        bed_icon(ctx, 400, 600, 300, a, hexc("9FB3D9"))
        font(ctx, 24, "Black"); text(ctx, "DAILY WAGE WORKER, SICK", 400, 760, A_(WHITE, a), align="center", spacing=2)
        # a week calendar: each day the wage coin drops away
        days = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")
        for k, dname in enumerate(days):
            x = 760 + k * 150; y = 420
            q = P(t, t45 + 0.1 * k, t45 + 0.1 * k + 0.4, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            ctx.set_source_rgba(*hexc("E8ECF3")[:3], 1); rrect(ctx, x - 60, y - 70, 120, 140, 12); ctx.fill()
            ctx.set_source_rgba(*CORAL[:3], 1); rrect(ctx, x - 60, y - 70, 120, 36, 12); ctx.fill(); ctx.rectangle(x - 60, y - 46, 120, 12); ctx.fill()
            font(ctx, 20, "Black"); text(ctx, dname, x, y - 45, A_(WHITE, 1), align="center", spacing=2)
            ctx.restore()
            # coin falls away
            td = ts + 0.45 + k * 0.3
            u = P(t, td, td + 0.7)
            cy = y + 20 + 420 * u * u
            ca = 1 - P(t, td + 0.4, td + 0.7)
            if ca > 0: coin(ctx, x, cy, 34, ca * clamp(q))
            if t > td + 0.3: cross_mark(ctx, x, y + 20, 28, P(t, td + 0.3, td + 0.6), CORAL)
        q = P(t, wt(45, "loses") - 0.2, wt(45, "loses") + 0.4)
        font(ctx, 38, "Black"); text(ctx, "ONE WEEK SICK = ONE WEEK OF NO PAY", 1210, 610, A_(CORAL, q * (1 - P(t, t46 - 0.2, t46))), align="center")
    # line 46: no paid leave, no savings jar
    q = P(t, t46 - 0.1, t46 + 0.5) * (1 - P(t, t47 - 0.2, t47 + 0.3))
    if q > 0:
        chip(ctx, "NO PAID LEAVE", 1000, 640, q, col=CORAL, size=28, fill=0.25, tcol=WHITE)
        # empty savings jar
        jx, jy = 1420, 700
        ctx.set_source_rgba(0.8, 0.9, 1.0, 0.25 * q); rrect(ctx, jx - 70, jy - 100, 140, 180, 30); ctx.fill()
        ctx.set_source_rgba(0.8, 0.9, 1.0, 0.7 * q); ctx.set_line_width(4); rrect(ctx, jx - 70, jy - 100, 140, 180, 30); ctx.stroke()
        ctx.set_source_rgba(*hexc("6E7C96")[:3], q); rrect(ctx, jx - 55, jy - 118, 110, 22, 6); ctx.fill()
        coin(ctx, jx, jy + 58, 16, q)
        font(ctx, 24, "Black"); text(ctx, "SAVINGS", jx, jy + 130, A_(WHITE, q), align="center", spacing=3)
    # line 47: old age, empty pension box
    q = P(t, t47 - 0.1, t47 + 0.6)
    if q > 0:
        figure(ctx, 1080, 820, 70, hexc("C9D1DE"), q, prop="cane")
        bx, by = 1420, 720
        ctx.set_source_rgba(*hexc("2E4268")[:3], q); rrect(ctx, bx - 150, by - 120, 300, 220, 14); ctx.fill()
        ctx.set_source_rgba(*hexc("1B2944")[:3], q); rrect(ctx, bx - 120, by - 60, 240, 130, 10); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], q); ctx.rectangle(bx - 60, by - 100, 120, 10); ctx.fill()
        font(ctx, 28, "Black"); text(ctx, "PENSION", bx, by + 150, A_(WHITE, q), align="center", spacing=4)
        font(ctx, 26, "Bold"); text(ctx, "empty", bx, by + 15, A_(MUTED, q), align="center")
        # cobweb lines
        ctx.set_source_rgba(1, 1, 1, 0.25 * q); ctx.set_line_width(1.5)
        for k in range(5): ctx.move_to(bx - 120, by - 60); ctx.line_to(bx - 120 + 30 * k, by - 60 + 30 * (4 - k)); ctx.stroke()
    ctx.restore()
ev(L(43), "riser", 0.35); ev(wt(45, "sick") - 0.3, "pop", 0.4)
for _k in range(7): ev(wt(45, "sick") + 0.15 + _k * 0.3, "coins", 0.18)
ev(L(46), "pop", 0.4); ev(L(47), "impact", 0.25); ev(L(47) + 0.3, "wind", 0.25)

# =========================================================== L  the small business and the bank (lines 48-51)
def scene_bank(ctx, t):
    t48, t49, t50, t51, t52 = L(48), L(49), L(50), L(51), L(52)
    ctx.save(); cam(ctx, t, [(t48 - 0.3, 1.0, 960, 540), (t50, 1.0, 960, 540), (t51, 1.03, 960, 560), (t52, 1.06, 960, 560)], wob=0.4)
    ctx.set_source_rgba(*hexc("2A3550")[:3], 1); ctx.rectangle(-200, 820, W + 400, 200); ctx.fill()
    shopfront(ctx, 420, 820, 360, 300, hexc("3A3D63"), 1.0, (AMBER, TENT2), kind=2)
    figure(ctx, 640, 820, 52, AMBER2, 1.0)
    bank(ctx, 1450, 820, 230, P(t, t48, t48 + 0.6))
    # line 49: owner with no records walks to bank, door stays shut
    tw = wt(49, "records") - 0.4
    u = P(t, t49, t49 + 1.6, eio) * (1 - P(t, t50 - 0.3, t50 + 0.6))
    if u > 0:
        x = mix(640, 1180, u)
        figure(ctx, x, 820, 52, AMBER2, 1.0)
        ledger(ctx, x + 50, 690, 80, P(t, tw, tw + 0.4), empty=True)
    q = P(t, wt(49, "hard") - 0.2, wt(49, "hard") + 0.3)
    if q > 0 and t < t50:
        chip(ctx, "NO RECORDS = HARD TO SHOW INCOME", 1450, 300, q, col=CORAL, size=26, fill=0.25, tcol=WHITE)
        cross_mark(ctx, 1450, 700, 50, q, CORAL)
    # line 50: moneylender
    q = P(t, wt(50, "moneylenders") - 0.4, wt(50, "moneylenders") + 0.3, eback)
    if q > 0:
        mx = 1000
        figure(ctx, mx, 820, 58, hexc("B48CE0"), clamp(q))
        money_bag(ctx, mx + 90, 720, 110 * clamp(q, 0, 1.1), clamp(q), "%")
        font(ctx, 24, "Black"); text(ctx, "MONEYLENDER", mx, 880, A_(WHITE, clamp(q)), align="center", spacing=3)
        qq = P(t, wt(50, "higher") - 0.2, wt(50, "higher") + 0.3)
        chip(ctx, "MUCH HIGHER INTEREST", mx + 60, 560, qq, col=AMBER, size=28, fill=0.25, tcol=WHITE)
        arrow(ctx, mx - 100, 650, mx + 80, 560 - 60, qq * 0, AMBER)
    # line 51: what it blocks
    q = P(t, t51 - 0.1, t51 + 0.5)
    if q > 0:
        for i, (lab, w0) in enumerate((("A NEW MACHINE", "machine"), ("ONE MORE PERSON", "person"))):
            qq = P(t, wt(51, w0) - 0.3, wt(51, w0) + 0.3, eback)
            if qq <= 0: continue
            x = 400 + i * 520; y = 300
            panel(ctx, x - 200, y - 90, 400, 180, clamp(qq), r=20)
            if i == 0: sewing_machine(ctx, x - 100, y + 60, 90, clamp(qq) * 0.6, t)
            else: figure(ctx, x - 100, y + 70, 40, SLATE, clamp(qq))
            font(ctx, 24, "Black"); text(ctx, lab, x + 40, y + 8, A_(WHITE, clamp(qq)), align="center")
            cross_mark(ctx, x + 150, y - 50, 26, P(t, wt(51, w0), wt(51, w0) + 0.4), CORAL)
    ctx.restore()
    if t < t49: headline(ctx, "Now the small business", 300, t, t48, 66, WHITE, hi={3})
ev(L(48), "swish", 0.35); ev(L(49) + 0.2, "step", 0.3); ev(wt(49, "hard") - 0.2, "error", 0.4)
ev(wt(50, "moneylenders") - 0.4, "coins", 0.4); ev(wt(51, "machine") - 0.3, "pop", 0.4); ev(wt(51, "person") - 0.3, "pop", 0.4)

# =========================================================== M  Meena, an EXAMPLE (lines 52-56)
def meena_shop(ctx, t, x, base, s, a=1.0, ghost=0.0):
    if ghost > 0:
        ctx.set_source_rgba(*AMBER2[:3], 0.7 * ghost); ctx.set_line_width(4); ctx.set_dash([16, 12])
        rrect(ctx, x - 1.6 * s - 260, base - 2.4 * s, 3.2 * s + 520, 2.4 * s, 10); ctx.stroke(); ctx.set_dash([])
        font(ctx, 26, "Black"); text(ctx, "THE SHOP IT COULD BECOME", x, base - 2.4 * s - 20, A_(AMBER2, ghost), align="center", spacing=3)
    shopfront(ctx, x, base, 3.2 * s, 1.3 * s, hexc("4A3A55"), a, (CORAL, TENT2), lit=0.8, kind=2)
    font(ctx, int(0.2 * s), "Black"); text(ctx, "MEENA TAILORS", x, base - 1.3 * s - 0.48 * s, A_(WHITE, a), align="center", spacing=3)
    sewing_machine(ctx, x - 0.8 * s, base - 0.05 * s, 0.6 * s, a, t, run=1.0)
    sewing_machine(ctx, x + 0.8 * s, base - 0.05 * s, 0.6 * s, a, t + 0.3, run=1.0)
    figure(ctx, x - 0.8 * s + 0.6 * s, base, 0.3 * s, TEAL, a)
    figure(ctx, x + 0.8 * s + 0.6 * s, base, 0.3 * s, TEAL, a, female=True)

def scene_meena(ctx, t):
    t52, t53, t54, t55, t56, t57 = L(52), L(53), L(54), L(55), L(56), L(57)
    ctx.save(); cam(ctx, t, [(t52 - 0.3, 1.0, 960, 540), (t53, 1.0, 960, 560), (t54, 1.08, 700, 600), (t55, 1.0, 960, 560), (t56, 0.92, 960, 520), (t57, 0.94, 960, 520)], wob=0.4)
    ctx.set_source_rgba(*hexc("2A3550")[:3], 1); ctx.rectangle(-300, 830, W + 600, 300); ctx.fill()
    ga = P(t, wt(56, "grow") - 0.6, wt(56, "grow") + 0.3)
    a = P(t, t53 - 0.2, t53 + 0.5)
    if a > 0:
        meena_shop(ctx, t, 640, 830, 150, a, ghost=ga)
        figure(ctx, 980, 830, 60, AMBER2, a, female=True)
        font(ctx, 24, "Black"); text(ctx, "MEENA", 980, 880, A_(AMBER2, a), align="center", spacing=3)
    # cash flying, empty ledger
    tc = wt(54, "cash") - 0.3
    for k in range(10):
        q = P(t, tc + k * 0.08, tc + k * 0.08 + 0.8)
        if q <= 0 or q >= 1: continue
        rupee_note(ctx, mix(500 + k * 40, 1100 + 50 * math.sin(k), q), mix(560, 260 + 30 * (k % 3), q) , 60, 1 - q * q, rot=k + q * 3)
    ql = P(t, wt(54, "written") - 0.3, wt(54, "written") + 0.3, eback)
    if ql > 0 and t < t55 + 0.4:
        ledger(ctx, 1300, 420, 200 * clamp(ql, 0, 1.1), 1.0, empty=True, rot=-0.05)
        font(ctx, 28, "Black"); text(ctx, "NO WRITTEN ACCOUNTS", 1300, 570, A_(CORAL, clamp(ql)), align="center", spacing=2)
    # bank asks for records
    qb = P(t, t55 - 0.2, t55 + 0.5)
    if qb > 0:
        bank(ctx, 1520, 830, 190, qb * (1 - P(t, t56 + 0.2, t56 + 0.8)))
        qq = P(t, wt(55, "record") - 0.2, wt(55, "record") + 0.3) * (1 - P(t, t56 + 0.2, t56 + 0.8))
        chip(ctx, "SHOW US YOUR RECORDS", 1520, 360, qq, col=BLUE, size=26, fill=0.25, tcol=WHITE)
        cross_mark(ctx, 1520, 640, 46, P(t, wt(55, "no") - 0.1, wt(55, "no") + 0.3) * (1 - P(t, t56 + 0.2, t56 + 0.8)), CORAL)
    q = P(t, wt(56, "small") - 0.2, wt(56, "small") + 0.3)
    font(ctx, 40, "Black"); text(ctx, "So she stays small", 1440, 520, A_(WHITE, q * (1 - P(t, t57 - 0.4, t57))), align="center")
    ctx.restore()
    example_tag(ctx, P(t, t52, t52 + 0.4))
    if t < t53: headline(ctx, "An example", 480, t, t52, 90, WHITE, hi={1})
ev(L(53), "sew", 0.35); ev(wt(54, "cash") - 0.3, "paper", 0.4); ev(wt(54, "written") - 0.3, "pop", 0.4)
ev(L(55), "doorbell", 0.3); ev(wt(55, "no") - 0.1, "error", 0.45); ev(wt(56, "grow") - 0.6, "chime", 0.3)

# =========================================================== N  for the country: fog (lines 57-58)
def scene_fog(ctx, t):
    t57, t58, t59 = L(57), L(58), L(59)
    ctx.save(); cam(ctx, t, [(t57 - 0.3, 1.08, 960, 560), (t58, 1.0, 960, 540), (t59, 1.03, 960, 540)], wob=0.4)
    ctx.set_source_rgba(*hexc("2A3550")[:3], 1); ctx.rectangle(-200, 815, W + 400, 200); ctx.fill()
    street(ctx, 120, 1800, 560, 60, t, -10, 1.0, per=0.0, h=100, w=74, rows=3, gapy=125, seed=5)
    # fog layer with a moving magnifier hole
    mx = 960 + 520 * math.sin((t - t57) * 0.55); my = 620
    fogp = P(t, t57 - 0.3, t57 + 0.8)
    ctx.save()
    ctx.rectangle(-300, -300, W + 600, H + 600); ctx.new_sub_path(); ctx.arc_negative(mx, my, 170, 6.283, 0)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.clip()
    for k in range(9):
        fx_ = (k * 260 + (t * 30)) % (W + 400) - 200
        g = cairo.RadialGradient(fx_, 600 + 80 * math.sin(k), 0, fx_, 600 + 80 * math.sin(k), 420)
        g.add_color_stop_rgba(0, 0.72, 0.76, 0.84, 0.55 * fogp); g.add_color_stop_rgba(1, 0.72, 0.76, 0.84, 0)
        ctx.set_source(g); ctx.rectangle(-300, 0, W + 600, H); ctx.fill()
    ctx.set_source_rgba(0.55, 0.6, 0.7, 0.45 * fogp); ctx.paint()
    ctx.restore()
    if fogp > 0:
        ctx.set_source_rgba(*hexc("C9D1DE")[:3], fogp); ctx.set_line_width(14); ctx.arc(mx, my, 170, 0, 6.283); ctx.stroke()
        ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(mx + 125, my + 125); ctx.line_to(mx + 240, my + 240); ctx.stroke()
    ctx.restore()
    for i, (lab, w0, li) in enumerate((("HARDER TO SEE", "see", 57), ("HARDER TO TAX", "tax", 57), ("HARDER TO PLAN", "plan", 58), ("HARDER TO REACH IN A CRISIS", "reach", 58))):
        q = P(t, wt(li, w0) - 0.3, wt(li, w0) + 0.2, eback)
        if q <= 0: continue
        x = 960 - 420 + (i % 2) * 840 if i < 2 else 960 - 420 + (i % 2) * 840
        y = 220 if i < 2 else 300
        ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        chip(ctx, lab, x, y, 1.0, col=CORAL if i < 2 else AMBER, size=30, fill=0.3, tcol=WHITE); ctx.restore()
ev(L(57) - 0.2, "fog", 0.45); ev(wt(57, "see") - 0.3, "pop", 0.45); ev(wt(57, "tax") - 0.3, "pop", 0.45); ev(wt(58, "plan") - 0.3, "pop", 0.4); ev(wt(58, "reach") - 0.3, "pop", 0.4)

# =========================================================== O  what can help (lines 59-61)
def scene_paths(ctx, t):
    t59, t60, t61, t62 = L(59), L(60), L(61), L(62)
    ctx.save(); cam(ctx, t, [(t59 - 0.3, 1.0, 960, 540), (t60, 1.0, 960, 540), (t61, 1.02, 960, 540), (t62, 1.06, 960, 540)], wob=0.4)
    headline(ctx, "What can bring more work into the net", 230, t, t59, 54, WHITE, hi={7})
    tiles = (("SIMPLE REGISTRATION", "registration", "reg"), ("DIGITAL PAYMENTS", "digital", "pay"), ("EASIER CREDIT", "credit", "credit"), ("SOCIAL SECURITY THAT FOLLOWS THE WORKER", "follows", "follow"))
    for i, (lab, w0, kd) in enumerate(tiles):
        q = P(t, wt(60, w0) - 0.4, wt(60, w0) + 0.2, eback)
        if q <= 0: continue
        x = 300 + i * 440; y = 560
        ctx.save(); ctx.translate(x, y); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 230, 400, 460, 1.0, r=24, accent=AMBER)
        cy = y - 50
        if kd == "reg":
            doc_icon(ctx, x, cy, 170, 1.0); tick_mark(ctx, x + 70, cy + 70, 40, P(t, wt(60, w0) + 0.2, wt(60, w0) + 0.6), GREEN)
        elif kd == "pay":
            phone_qr(ctx, x - 50, cy, 200, 1.0, t)
            for k in range(4):
                ctx.set_source_rgba(*GREEN[:3], 0.8); rrect(ctx, x + 40, cy + 60 - k * 34 * P(t, wt(60, w0) + k * 0.15, wt(60, w0) + k * 0.15 + 0.3), 110, 24, 6); ctx.fill()
            font(ctx, 18, "Bold"); text(ctx, "A RECORD", x + 95, cy + 110, A_(GREEN, 1), align="center", spacing=2)
        elif kd == "credit":
            bank(ctx, x, cy + 90, 85, 1.0, open_=P(t, wt(60, w0), wt(60, w0) + 0.6))
        else:
            ph = (t * 0.6) % 1
            fxx = x - 110 + 220 * ph
            ctx.save(); ctx.rectangle(x - 190, cy - 160, 380, 320); ctx.clip()
            net(ctx, fxx - 80, fxx + 80, cy + 60, 40, 1.0, mesh=0.8)
            figure(ctx, fxx, cy + 30, 40, AMBER2, 1.0, prop="case")
            ctx.restore()
        font(ctx, 26, "Black")
        words = lab.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 340: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 130 + j * 34, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
    q = P(t, t61 - 0.1, t61 + 0.5)
    font(ctx, 30, "Bold"); text(ctx, "None of this happens overnight. Each country finds its own path.", W / 2, 885, A_(MUTED, q), align="center")
for _w in ("registration", "digital", "credit", "follows"): ev(wt(60, _w) - 0.4, "pop", 0.5)
ev(wt(60, "registration") + 0.2, "ding", 0.25)

# =========================================================== P  recap (lines 62-66)
def scene_recap(ctx, t):
    t62, t67 = L(62), L(67)
    ctx.save(); cam(ctx, t, [(t62 - 0.3, 1.0, 960, 540), (t67, 1.04, 960, 540)], wob=0.4)
    headline(ctx, "Let us put it together", 220, t, t62, 60, WHITE, hi={4})
    cards = ((63, "NO NET", "no contract, paid leave or social security", "net"),
             (64, "1 IN 4", "has a regular salary, and many of them no contract", "crowd"),
             (65, "MILLIONS", "of small firms and workers outside the system", "shop"),
             (66, "THE COST", "shows up when something goes wrong", "cal"))
    for i, (li, big, sub, kd) in enumerate(cards):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 300 + i * 440; y = 560
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCs(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 200, y - 230, 400, 460, 1.0, r=24, accent=AMBER)
        cy = y - 80
        if kd == "net":
            net(ctx, x - 150, x + 150, cy - 40, 80, 1.0, strands=(0.3, 0.3, 0.3), holes=0.8, mesh=0.5)
        elif kd == "crowd":
            for k in range(8):
                figure(ctx, x - 140 + (k % 4) * 90, cy - 10 + (k // 4) * 90, 22, REG_C if k in (6, 7) else SLATE, 1.0)
        elif kd == "shop":
            for k in range(3): shopfront(ctx, x - 110 + k * 110, cy + 60, 90, 110, hexc("3A3D63"), 1.0, kind=k)
        else:
            cal_icon(ctx, x - 60, cy, 110, 1.0); bed_icon(ctx, x + 80, cy + 20, 90, 1.0, hexc("9FB3D9"))
        font(ctx, 46, "Black"); text(ctx, big, x, y + 110, A_(AMBER2, 1), align="center")
        font(ctx, 22, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if text_w(ctx, (cur + " " + wd).strip()) > 340: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): text(ctx, ln, x, y + 150 + j * 30, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (63, 64, 65, 66): ev(L(_i) - 0.2, "pop", 0.6)

# =========================================================== Q  take-away (lines 67-69)
def scene_take(ctx, t):
    t67, t68, t69 = L(67), L(68), L(69)
    ctx.save(); cam(ctx, t, [(t67 - 0.5, 1.0, 960, 540), (t69, 1.03, 960, 540), (LE(69) + 1, 1.07, 960, 540)], wob=0.4)
    tent_bg(ctx, 0.5 * P(t, t69 - 0.3, t69 + 0.5), t)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t67 - 0.3, t67 + 0.3)), align="center", spacing=6)
    a = P(t, t68 - 0.2, t68 + 0.4) * (1 - P(t, t69 - 0.3, t69 + 0.2) * 0.4)
    font(ctx, 26, "Bold"); text(ctx, "WHEN YOU HEAR", W / 2, 320, A_(MUTED, a), align="center", spacing=4)
    kwords(ctx, "\"India has created new jobs\"", W / 2, 400, t, wt(68, "india") - 0.2, 58, WHITE, weight="ExtraBold", alpha=a)
    q = P(t, t69 - 0.3, t69 + 0.6)
    if q > 0:
        rig(ctx, t, 520, 1400, 560, 930, q)
        x = 960 + 240 * math.sin((t - t69) * 0.8)
        acrobat(ctx, x, wire_y(x, 520, 1400, 560), 46, AMBER2, q, t)
        net(ctx, 560, 1360, 780, 80, q * P(t, wt(69, "safety") - 0.3, wt(69, "safety") + 0.6), mesh=1.0)
        font(ctx, 26, "Bold"); text(ctx, "ASK", W / 2, 480, A_(AMBER2, q), align="center", spacing=5)
    ctx.restore()
    if t > t69 - 0.2:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.75 * P(t, t69 - 0.2, t69 + 0.3)); rrect(ctx, 300, 845, 1320, 100, 50); ctx.fill()
        kwords(ctx, "How many of those jobs come with a safety net?", W / 2, 900, t, t69, 50, AMBER2, weight="Black")
ev(L(67) - 0.3, "riser", 0.4); ev(L(68), "pop", 0.4); ev(L(69) - 0.2, "drumroll", 0.3); ev(wt(69, "safety") - 0.2, "cymbal", 0.3); ev(LE(69), "chime", 0.35)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(69) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: MoSPI (PLFS, ASUSE), Ministry of Labour, ILO. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(69) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(69) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.3, scene_questions, "focus", 0.7), (L(8) - 0.4, scene_circus, "curtain", 1.2),
    (L(15) - 0.3, scene_strands, "zoom", 0.45), (L(19) - 0.3, scene_informal, "cut", 0.18),
    (L(23) - 0.3, scene_shape, "wipe", 0.55), (L(30) - 0.3, scene_salaried, "iris", 0.6),
    (L(34) - 0.3, scene_street, "whip", 0.34), (L(39) - 0.3, scene_eshram, "zoom", 0.45),
    (L(40) - 0.3, scene_world, "dip", 0.7), (L(43) - 0.3, scene_worker, "focus", 0.7),
    (L(48) - 0.3, scene_bank, "shutter", 0.9), (L(52) - 0.4, scene_meena, "curtain", 1.2),
    (L(57) - 0.3, scene_fog, "dip", 0.7), (L(59) - 0.3, scene_paths, "doors", 0.7),
    (L(62) - 0.3, scene_recap, "whip", 0.34), (L(67) - 0.5, scene_take, "focus", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "Three questions"), (L(8), "The circus net"), (L(15), "Three strands"), (L(19), "Informal is not illegal"),
            (L(23), "How big in India"), (L(30), "A salary is not a net"), (L(34), "Small businesses"), (L(40), "The world"),
            (L(43), "The worker"), (L(48), "The small business"), (L(52), "An example"), (L(57), "The country"),
            (L(59), "What can help"), (L(62), "Recap"), (L(67), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(69) + 0.5, DUR + 1)]
QSPAN = [(L(8), L(23)), (L(23), L(43)), (L(43), L(62))]
QLAB = ("WHAT IT IS", "HOW BIG", "WHY IT MATTERS")
TRACK_END = L(62)
TRACK_HIDE = [(L(8) - 0.4, L(15) - 0.3), (L(52) - 0.4, L(53) + 0.5)]
LEAKS = [L(8) - 0.2, L(23) - 0.3, L(43) - 0.3, L(62) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(62), L(62) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = []
for _li, _w in ((1, "twenty"), (25, "fifty"), (27, "twenty"), (28, "twenty"), (31, "fifty"), (32, "fifty"), (36, "seven"), (37, "twelve"), (39, "thirty"), (41, "fifty")):
    _tk.append(wt(_li, _w))
AUD = dict(drops=[wt(11, "slip") - 0.4, wt(20, "illegal") - 0.4, L(43), wt(56, "small") - 0.3],
           progB=[(L(43), L(57))], progC=L(62), intro=L(3),
           beat=[(L(8) + 1.0, L(11) - 0.5), (L(23) + 0.4, L(30) - 0.5), (L(34) + 0.3, L(39) - 0.4), (L(48) + 0.3, L(52) - 0.4), (L(59) + 0.3, L(62) - 0.4)],
           bass0=L(4) + 0.4, take=L(67),
           arp=[(L(4) + 0.4, L(11) - 0.6), (L(15), L(30) - 0.6), (L(30), L(43) - 0.8), (L(48), L(56) - 1.2), (LE(69) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(63) + 0.2], outro=LE(69) + 0.9)
