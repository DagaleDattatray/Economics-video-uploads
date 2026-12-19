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

from obj9 import *
from obj7 import day_ring

def src_goods(ctx, a): src_tag(ctx, "Source: Ministry of Commerce, India, 15 April 2026 (year to March 2026)", a)
def src_cad(ctx, a): src_tag(ctx, "Source: Reserve Bank of India, balance of payments, June 2026", a)

PX, PY, LB, HANG = 960, 410, 520, 250
ONE = 50.0     # one crate or one glass box = about 50 billion dollars

# ---------------------------------------------------------- weights on the scale over time
T_SG = lambda: wt(9, "four") - 0.3          # goods sold land
T_BG = lambda: wt(11, "seven") - 0.3        # goods bought land
T_SS = lambda: wt(17, "four") - 0.3         # services sold land
T_BS = lambda: wt(17, "two") - 0.3          # services bought land
T_RM = lambda: wt(22, "adds") - 0.6         # money sent home lands
T_OUT = lambda: wt(23, "interest") - 0.2    # interest and profits paid out
T_INV = lambda: wt(28, "foreign") - 0.2     # investment comes in

def drops(t0, n, gap=0.11): return [t0 + k * gap for k in range(n)]

def weights(t):
    s = 442 * P(t, T_SG(), T_SG() + 1.1) + 418 * P(t, T_SS(), T_SS() + 1.0) + 130 * P(t, T_RM(), T_RM() + 1.2) + 25 * P(t, T_INV() + 0.6, T_INV() + 2.0)
    b = 775 * P(t, T_BG(), T_BG() + 1.8) + 204 * P(t, T_BS(), T_BS() + 0.6) + 36 * P(t, T_OUT(), T_OUT() + 1.0)
    return s, b

def tilt_at(t):
    s, b = weights(t)
    base = clamp((b - s) / 333.0 * 0.2, -0.22, 0.22)
    wob = 0.0
    for tc in (T_SG() + 0.6, T_BG() + 1.2, T_SS() + 0.6, T_BS() + 0.4, T_RM() + 0.8, T_OUT() + 0.6, T_INV() + 1.6):
        u = t - tc
        if 0 < u < 3: wob += 0.025 * math.exp(-u * 2.2) * math.sin(u * 9)
    return base + wob

def left_load(t, a=1.0):
    def f(ctx, x, y):
        crate_stack(ctx, x, y, 9, a, w=56, h=40, per_row=5, t0_list=drops(T_SG(), 9), t=t)
        yy = y - 2 * 43 - 6
        n_s = 8
        if t > T_SS() - 0.2: glass_row(ctx, x, yy, n_s, 50, a, t, t0_list=drops(T_SS(), n_s, 0.12), per=4)
        if t > T_RM() - 0.3:
            for k in range(6):
                q = P(t, T_RM() + k * 0.12, T_RM() + k * 0.12 + 0.5, eo5)
                if q > 0: envelope(ctx, x - 100 + (k % 3) * 100 + 30 * (k // 3), mix(yy - 420, yy - 2 * 55 - 26 - 30 * (k // 3), q), 50, a, rot=0.12 * math.sin(k * 2.1))
        if t > T_INV() + 0.4:
            q = P(t, T_INV() + 0.6, T_INV() + 1.4, eo5)
            if q > 0: bag(ctx, x + 120, mix(y - 300, y - 40, q), 50, 58, a, col=hexc("3F7F5F"), label="$")
    return f

def right_load(t, a=1.0):
    def f(ctx, x, y):
        crate_stack(ctx, x, y, 16, a, w=56, h=40, per_row=5, t0_list=drops(T_BG(), 16, 0.09), t=t)
        yy = y - 4 * 43 - 6
        if t > T_BS() - 0.2: glass_row(ctx, x, yy, 4, 50, a, t, t0_list=drops(T_BS(), 4, 0.12), per=4)
        if t > T_OUT() - 0.2:
            for k in range(5):
                q = P(t, T_OUT() + k * 0.1, T_OUT() + k * 0.1 + 0.4, eo5)
                if q > 0: coin(ctx, x + 132 - k * 4, mix(y - 400, y - 18 - k * 11, q), 26, a)
    return f

def draw_scale(ctx, t, a=1.0, labels=True, glow_side=None, gate=True):
    if gate:
        border_gate(ctx, PX, PY + 470, 1.0, a * 0.9, t)
        ctx.set_source_rgba(*hexc("8A9BB8")[:3], a); ctx.rectangle(PX - 763, PY - 190, 6, 120); ctx.fill()
        flag(ctx, "in", PX - 757, PY - 190, 96, a)
    balance_scale(ctx, PX, PY, tilt_at(t), a, t, floor=PY + 470, Lb=LB, hang=HANG,
                  left=left_load(t, a), right=right_load(t, a), labels=("SELLS TO THE WORLD", "BUYS FROM THE WORLD") if labels else None, glow_side=glow_side)

def pans(t):
    return scale_geom(PX, PY, tilt_at(t), LB, HANG)

def news_card(ctx, x, y, w, h, rot, head, a=1.0, sub=None):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("EFEAE0")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 6); ctx.fill()
    font(ctx, 18, "Black"); text(ctx, "THE DAILY PAPER", -w / 2 + 24, -h / 2 + 36, A_(hexc("5C6B86"), a), spacing=4)
    ctx.set_source_rgba(*INK[:3], 0.4 * a); ctx.rectangle(-w / 2 + 24, -h / 2 + 48, w - 48, 3); ctx.fill()
    font(ctx, 40, "Black"); yy = -h / 2 + 100
    for ln in head: text(ctx, ln, -w / 2 + 24, yy, A_(INK, a)); yy += 46
    if sub: font(ctx, 20, "Medium"); text(ctx, sub, -w / 2 + 24, yy + 4, A_(hexc("5C6B86"), a)); yy += 30
    ctx.set_source_rgba(*hexc("B9B2A4")[:3], a)
    for k in range(4): rrect(ctx, -w / 2 + 24, yy + 10 + k * 26, (w - 48) * (0.9 - 0.15 * (k % 2)), 10, 5); ctx.fill()
    ctx.restore()

def gap_bracket(ctx, t, ly, ry, x, val, p, col=CORAL, old=None, oldp=0.0):
    """vertical bracket between the two pan heights with the gap value beside it"""
    if p <= 0: return
    y0, y1 = min(ly, ry), max(ly, ry)
    ctx.set_source_rgba(*col[:3], p); ctx.set_line_width(5)
    ctx.move_to(x - 18, y0); ctx.line_to(x, y0); ctx.line_to(x, mix(y0, y1, eo5(p))); ctx.stroke()
    if p > 0.6: ctx.move_to(x - 18, y1); ctx.line_to(x, y1); ctx.stroke()
    q = P(p, 0.5, 1.0)
    font(ctx, 54, "Black"); rtext(ctx, val, x + 30, (y0 + y1) / 2 + 10, A_(col, q), shadow=q)
    font(ctx, 22, "Bold"); text(ctx, "BILLION $ GAP", x + 32, (y0 + y1) / 2 + 42, A_(MUTED, q), spacing=2)
    if old and oldp > 0:
        font(ctx, 34, "Black"); text(ctx, old, x + 30, (y0 + y1) / 2 - 50, A_(MUTED, oldp))
        strike(ctx, x + 24, x + 30 + 90, (y0 + y1) / 2 - 62, P(oldp, 0.3, 1.0), CORAL, 6)

def side_list(ctx, t, items, x, y0, col, a=1.0):
    for k, (s, tk) in enumerate(items):
        q = P(t, tk - 0.15, tk + 0.3, eback)
        if q <= 0: continue
        ctx.save(); ctx.translate(x, y0 + k * 56); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -(y0 + k * 56))
        chip(ctx, s, x, y0 + k * 56, a, col=col, size=21, fill=0.22, tcol=WHITE); ctx.restore()

# =========================================================== A  hook (lines 0-2)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.1, 960, 520), (t1, 1.0, 960, 540), (t2, 1.02, 960, 540), (t3, 1.08, 960, 560)], wob=0.6)
    op = P(t, wt(0, "three") - 0.3, wt(0, "three") + 1.0)
    dim = 1 - 0.65 * P(t, t1 + 0.4, t1 + 1.0)
    odometer(ctx, "333", 960, 500, 230, A_(CORAL, dim), op, spins=2)
    font(ctx, 34, "Black"); text(ctx, "BILLION DOLLARS", 960, 570, A_(WHITE, op * dim), align="center", spacing=6)
    font(ctx, 28, "Bold"); text(ctx, "MORE GOODS BOUGHT THAN SOLD", 960, 620, A_(MUTED, P(t, wt(0, "more") - 0.2, wt(0, "more") + 0.4) * dim), align="center", spacing=3)
    # headlines fly in
    th = wt(1, "headlines") - 0.6
    for k, (x, y, r, hd) in enumerate(((520, 430, -0.12, ("TRADE DEFICIT", "HITS A RECORD")), (1420, 400, 0.1, ("GAP WIDENS", "AGAIN")), (980, 760, -0.04, ("IMPORTS RACE", "AHEAD")))):
        q = P(t, th + k * 0.25, th + k * 0.25 + 0.45, eo5)
        if q > 0:
            news_card(ctx, mix(x + (700 if k % 2 else -700), x, q), y, 470, 300, r * (2 - q), hd, clamp(q * 2) * (1 - 0.6 * P(t, t2 + 0.2, t2 + 0.7)))
    ctx.restore()
    tn = wt(1, "trade") - 0.15
    chip(ctx, "THE TRADE DEFICIT", W / 2, 230, P(t, tn, tn + 0.4) * (1 - P(t, t2 - 0.3, t2)), size=34, fill=0.25)
    if t > t2 - 0.2:
        kwords(ctx, "Is buying more than you sell always bad?", W / 2, 240, t, t2, 58, WHITE, weight="Black", hi={6}, alpha=1 - P(t, t3 - 0.3, t3))
    src_goods(ctx, P(t, 0.8, 1.4) * (1 - P(t, t1 - 0.3, t1)))
ev(0.2, "riser", 0.35); ev(wt(0, "three") - 0.3, "rise", 0.5); boom_at(wt(0, "three") + 0.8, 0.3, 0.45)
for _k in range(3): ev(wt(1, "headlines") - 0.6 + _k * 0.25, "paper", 0.55)
ev(wt(1, "trade") - 0.15, "pop", 0.5); ev(L(2), "swish", 0.4)

# =========================================================== B  three questions (lines 3-4)
def scene_questions(ctx, t):
    t3, t4, t5 = L(3), L(4), L(5)
    ctx.save(); cam(ctx, t, [(t3 - 0.3, 0.96, 960, 540), (t5, 1.04, 960, 540)], wob=0.4)
    kwords(ctx, "Three questions", W / 2, 400, t, t3, 96, WHITE, weight="Black", hi={0})
    ctx.restore()
    qchips(ctx, t, [("1  WHAT IS COUNTED", wt(4, "what") - 0.1), ("2  WHO FILLS THE GAP", wt(4, "who") - 0.1), ("3  WHEN IT HURTS", wt(4, "when") - 0.1)], 600)
    # little scale icon
    p = P(t, t3 + 0.3, t3 + 0.9, eback)
    if p > 0:
        ctx.save(); ctx.translate(W / 2, 760); SC(ctx, 0.32 * clamp(p, 0, 1.1)); ctx.translate(-W / 2, -760)
        balance_scale(ctx, W / 2, 620, 0.08 * math.sin(t * 2), 1.0, t, floor=1060, Lb=420, hang=200, pan_w=260)
        ctx.restore()
for _w in ("what", "who", "when"): ev(wt(4, _w) - 0.1, "pop", 0.55)

# =========================================================== C  the scale, goods only (lines 5-13)
def scene_goods(ctx, t):
    t5, t6, t7, t8, t13 = L(5), L(6), L(7), L(8), L(13)
    tg = wt(6, "giant") - 0.2
    drop_in = P(t, tg, tg + 0.8, eback)
    ctx.save()
    cam(ctx, t, [(t5 - 0.3, 1.15, 960, 520), (tg + 1.0, 0.95, 960, 560), (L(9), 1.0, 700, 560), (L(11) - 0.6, 1.0, 700, 560), (L(11) + 0.4, 1.0, 1220, 560), (L(13) - 0.4, 1.0, 1220, 560), (wt(13, "tips"), 1.0, 960, 560), (wt(13, "three") - 0.2, 1.12, 960, 520), (L(14), 1.08, 960, 530)], wob=0.5)
    ga = P(t, t5 - 0.3, t5 + 0.5)
    border_gate(ctx, PX, PY + 470, 1.0, ga * 0.9, t)
    ctx.set_source_rgba(*hexc("8A9BB8")[:3], ga); ctx.rectangle(PX - 763, PY - 190, 6, 120); ctx.fill()
    flag(ctx, "in", PX - 757, PY - 190, 96, ga)
    font(ctx, 26, "Black"); text(ctx, "INDIA'S BORDER", PX, PY - 100, A_(MUTED, ga * (1 - P(t, tg, tg + 0.4))), align="center", spacing=8)
    ctx.save(); ctx.translate(0, (1 - clamp(drop_in)) * -900)
    draw_scale(ctx, t, clamp(drop_in * 2), gate=False, labels=t > wt(7, "one") - 0.3,
               glow_side=0 if L(9) - 0.2 < t < L(11) - 0.3 else (1 if L(11) - 0.3 < t < L(13) else None))
    ctx.restore()
    (lx, ly), (rx, ry) = pans(t)
    so = P(t, T_SG() - 0.1, T_SG() + 0.9); bo = P(t, T_BG() - 0.1, T_BG() + 0.9)
    if so > 0: odometer(ctx, "442", lx, ly - HANG - 70, 80, A_(SELL_C, 1.0), so); font(ctx, 21, "Bold"); text(ctx, "BILLION $ OF GOODS", lx, ly - HANG - 38, A_(MUTED, so), align="center", spacing=2)
    if bo > 0: odometer(ctx, "775", rx, ry - HANG - 70, 80, A_(BUY_C, 1.0), bo); font(ctx, 21, "Bold"); text(ctx, "BILLION $ OF GOODS", rx, ry - HANG - 38, A_(MUTED, bo), align="center", spacing=2)
    gp = P(t, wt(13, "three") - 0.3, wt(13, "three") + 0.8)
    gap_bracket(ctx, t, ly, ry, PX + 40, "333", gp)
    ctx.restore()
    # screen-space parts
    tf = wt(8, "goods") - 0.2
    gq = P(t, tf, tf + 0.4) * (1 - P(t, L(9) - 0.4, L(9)))
    chip(ctx, "ONLY GOODS: THINGS YOU COULD DROP ON YOUR FOOT", W / 2, 230, gq, size=30, fill=0.24)
    side_list(ctx, t, [("ENGINEERING GOODS", wt(10, "engineering")), ("MEDICINES", wt(10, "medicines")), ("RICE", wt(10, "rice")), ("REFINED FUELS", wt(10, "refined")), ("PHONES", wt(10, "phones"))],
              170, 330, SELL_C, 1 - P(t, L(11) - 0.4, L(11)))
    side_list(ctx, t, [("CRUDE OIL", wt(12, "crude")), ("GOLD", wt(12, "gold")), ("ELECTRONICS", wt(12, "electronics")), ("MACHINES", wt(12, "machines")), ("FERTILISERS", wt(12, "fertil")), ("COOKING OIL", wt(12, "cooking"))],
              1750, 300, BUY_C, 1 - P(t, L(13) - 0.3, L(13)))
    src_goods(ctx, P(t, L(9), L(9) + 0.6) * (1 - P(t, L(14) - 0.6, L(14) - 0.2)))
ev(wt(6, "giant") - 0.2, "whooshup", 0.4); boom_at(wt(6, "giant") + 0.5, 0.35, 0.5); ev(wt(6, "giant") + 0.6, "clank9", 0.6)
for _t in drops(T_SG(), 9): ev(_t + 0.3, "crate", 0.35)
for _t in drops(T_BG(), 16, 0.09): ev(_t + 0.3, "crate", 0.3)
ev(T_BG() + 1.2, "clank9", 0.6); ev(wt(8, "goods") - 0.2, "pop", 0.5)
for _w in ("engineering", "medicines", "rice", "refined", "phones"): ev(wt(10, _w) - 0.1, "tick", 0.4)
for _w in ("crude", "gold", "electronics", "machines", "fertil", "cooking"): ev(wt(12, _w) - 0.1, "tick", 0.4)
boom_at(wt(13, "three") - 0.2, 0.5, 0.6)

# =========================================================== D  services (lines 14-19)
def scene_services(ctx, t):
    t14, t15, t16, t17, t18, t19, t20 = [L(i) for i in range(14, 21)]
    ctx.save()
    cam(ctx, t, [(t14 - 0.3, 1.0, 960, 560), (t15, 0.94, 960, 560), (t16 + 0.5, 1.0, 960, 560), (t17, 0.96, 960, 540), (t18, 1.04, 700, 520), (t19, 0.96, 960, 540), (t20, 1.04, 960, 520)], wob=0.5)
    draw_scale(ctx, t, 1.0, glow_side=0 if t17 - 0.2 < t < t19 else None)
    (lx, ly), (rx, ry) = pans(t)
    sp = P(t, T_SS() - 0.1, T_SS() + 0.9); bp_ = P(t, T_BS() - 0.1, T_BS() + 0.8)
    if sp > 0: odometer(ctx, "418", lx, ly - HANG - 70, 80, A_(TEAL, sp * (1 - P(t, t19 - 0.3, t19))), sp); font(ctx, 21, "Bold"); text(ctx, "BILLION $ OF SERVICES", lx, ly - HANG - 38, A_(MUTED, sp * (1 - P(t, t19 - 0.3, t19))), align="center", spacing=2)
    if bp_ > 0: odometer(ctx, "204", rx, ry - HANG - 70, 80, A_(TEAL, bp_ * (1 - P(t, t19 - 0.3, t19))), bp_); font(ctx, 21, "Bold"); text(ctx, "BILLION $ OF SERVICES", rx, ry - HANG - 38, A_(MUTED, bp_ * (1 - P(t, t19 - 0.3, t19))), align="center", spacing=2)
    gp = P(t, wt(19, "one") - 0.3, wt(19, "one") + 0.8)
    old_p = 1 - gp
    if t < t19: gap_bracket(ctx, t, ly, ry, PX + 40, "333", 1.0 - P(t, t17, t17 + 0.3))
    gap_bracket(ctx, t, ly, ry, PX + 40, "119", gp, old="333", oldp=gp)
    ctx.restore()
    # floating glass boxes with icons while they are named
    tf = wt(15, "cannot") - 0.3
    fl = P(t, tf, tf + 0.5) * (1 - P(t, T_SS() - 0.5, T_SS()))
    if fl > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85 * fl); ctx.paint()
        for k, (kind, lab, w0) in enumerate((("laptop", "SOFTWARE", "software"), ("headset", "CALL CENTRES", "call"), ("plan", "ENGINEERING DESIGN", "engineering"), ("chat", "CONSULTING", "consulting"))):
            q = P(t, wt(16, w0) - 0.2, wt(16, w0) + 0.3, eback)
            x = 420 + k * 360
            if q > 0:
                ctx.save(); ctx.translate(x, 560); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -560)
                glass_box(ctx, x, 620, 170, fl, kind, t)
                font(ctx, 26, "Black"); text(ctx, lab, x, 700, A_(WHITE, fl), align="center", spacing=2)
                ctx.restore()
        tc = wt(16, "services") - 0.3
        kwords(ctx, "Services", W / 2, 360, t, tc, 90, hexc("7FE3D6"), weight="Black", alpha=fl)
        if t < tc: kwords(ctx, "Things you cannot drop on your foot", W / 2, 360, t, tf, 56, WHITE, weight="Black", alpha=fl)
    sq = P(t, wt(18, "surplus") - 0.2, wt(18, "surplus") + 0.3, eback) * (1 - P(t, t19 - 0.3, t19))
    if sq > 0: chip(ctx, "SERVICES SURPLUS: ABOUT 214 BILLION $", W / 2, 205, clamp(sq), col=GREEN, size=32, fill=0.25, tcol=WHITE)
    gq = P(t, t19 - 0.1, t19 + 0.4)
    chip(ctx, "GOODS + SERVICES TOGETHER", W / 2, 205, gq * (1 - P(t, t20 - 0.4, t20)), size=32, fill=0.24)
    src_tag(ctx, "Source: Ministry of Commerce, India, 15 April 2026. Services figures are estimates", P(t, t17 - 0.2, t17 + 0.4) * (1 - P(t, t20 - 0.4, t20)))
ev(L(14) + 0.2, "whoosh", 0.35)
for _w in ("software", "call", "engineering", "consulting"): ev(wt(16, _w) - 0.2, "glass", 0.5)
for _t in drops(T_SS(), 8, 0.12): ev(_t + 0.35, "glass", 0.3)
for _t in drops(T_BS(), 4, 0.12): ev(_t + 0.35, "glass", 0.3)
ev(T_SS() + 0.8, "clank9", 0.5); ev(wt(18, "surplus") - 0.2, "ding", 0.5); ev(wt(19, "one") - 0.3, "rise", 0.45)

# =========================================================== E  who fills the gap (lines 20-28)
def scene_fill(ctx, t):
    t20, t21, t22, t23, t24, t25, t26, t27, t28, t29 = [L(i) for i in range(20, 30)]
    ctx.save()
    cam(ctx, t, [(t20 - 0.3, 1.0, 960, 540), (t21, 0.95, 960, 520), (t23, 1.0, 1150, 540), (t24, 0.96, 960, 540), (t25, 1.04, 960, 520), (t28, 0.96, 960, 540), (t29, 1.0, 960, 540)], wob=0.5)
    dimmer = 1 - 0.9 * P(t, wt(26, "zero") - 0.6, wt(26, "zero")) * (1 - P(t, t28 - 0.6, t28 - 0.1))
    draw_scale(ctx, t, dimmer)
    (lx, ly), (rx, ry) = pans(t)
    # envelopes travelling home on arcs
    te = wt(21, "send") - 0.3
    for k in range(6):
        u = P(t, te + k * 0.22, te + k * 0.22 + 1.6, eio)
        if 0 < u < 1:
            x = mix(1900, lx - 100 + (k % 3) * 100, u); y = mix(200, ly - 600, u) - 260 * math.sin(math.pi * u)
            envelope(ctx, x, y, 50, 1.0, rot=0.4 * (1 - u))
    # coins leaving to foreign investors (arrow) and landing on the buying side
    if t23 - 0.2 < t < t24:
        arrow(ctx, rx + 200, ry - 260, 1880, 300, P(t, t23, t23 + 0.6), CORAL, lw=6, curve=0.15)
    if t > t24 - 0.3:
        q = P(t, t24 - 0.2, t24 + 0.5, eback)
        ctx.save(); ctx.translate(PX, PY - 60); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-PX, -(PY - 60))
        chip(ctx, "THE CURRENT ACCOUNT", PX, PY - 150, dimmer * (1 - P(t, t28 - 0.3, t28)), size=34, fill=0.3)
        ctx.restore()
    gp = P(t, wt(25, "twenty") - 0.3, wt(25, "twenty") + 0.8) * (1 - P(t, t28 + 0.6, t28 + 1.4))
    if gp > 0: gap_bracket(ctx, t, ly, ry, PX + 40, "25", gp * dimmer)
    # investors walk in
    ti = T_INV()
    for k in range(3):
        u = P(t, ti - 0.6 + k * 0.3, ti + 1.4 + k * 0.3, eio)
        if u > 0:
            x = mix(2050, 1160 + k * 120, u)
            figure(ctx, x, PY + 470, 46, [BLUE, TEAL, AMBER2][k], 1.0, bob=abs(math.sin(t * 8 + k)) * 6 * (1 - u), prop="case")
    ctx.restore()
    # titles in screen space
    a20 = P(t, t20 - 0.2, t20 + 0.3) * (1 - P(t, t21 + 0.8, t21 + 1.2))
    if a20 > 0: kwords(ctx, "Who fills the rest of the gap?", W / 2, 250, t, wt(20, "who") - 0.1, 62, WHITE, weight="Black", hi={2, 3}, alpha=a20)
    chip(ctx, "MONEY SENT HOME BY INDIANS ABROAD", W / 2, 240, P(t, wt(22, "dollars") - 0.5, wt(22, "dollars")) * (1 - P(t, t23 - 0.3, t23)), col=GREEN, size=30, fill=0.24, tcol=WHITE)
    chip(ctx, "INTEREST AND PROFITS PAID TO FOREIGN INVESTORS", W / 2, 240, P(t, t23, t23 + 0.4) * (1 - P(t, t24 - 0.3, t24)), col=CORAL, size=30, fill=0.24, tcol=WHITE)
    co = P(t, wt(25, "twenty") - 0.3, wt(25, "twenty") + 0.9) * (1 - P(t, wt(26, "zero") - 0.6, wt(26, "zero") - 0.2))
    if co > 0:
        odometer(ctx, "25", W / 2, 330, 130, A_(CORAL, co), co)
        font(ctx, 26, "Bold"); text(ctx, "BILLION $ CURRENT ACCOUNT DEFICIT", W / 2, 380, A_(MUTED, co), align="center", spacing=3)
    # the size of the economy
    ze = wt(26, "zero") - 0.4
    ea = P(t, ze, ze + 0.5) * (1 - P(t, t28 - 0.6, t28 - 0.1))
    if ea > 0:
        font(ctx, 26, "Bold"); text(ctx, "THE WHOLE INDIAN ECONOMY IN ONE YEAR", 200, 430, A_(MUTED, ea), spacing=3)
        gdp_bar(ctx, 200, 460, 1520, 90, 0.006 * P(t, ze + 0.4, ze + 1.0), ea)
        callout(ctx, t, ze + 1.0, 1716, 505, 1560, 640, "0.6% = THE GAP", CORAL, 30, t1=t27 - 0.2)
        # 333 shrinks to 25
        sh = P(t, t27 + 0.3, t27 + 1.8, eio)
        if t > t27 - 0.2:
            w0 = 1520 * mix(333, 25, sh) / 333
            ctx.set_source_rgba(*CORAL[:3], ea * P(t, t27 - 0.2, t27 + 0.2)); rrect(ctx, 200, 690, max(20, w0), 60, 8); ctx.fill()
            font(ctx, 44, "Black"); rtext(ctx, f"{int(round(mix(333, 25, sh)))}", 220 + max(20, w0), 736, A_(WHITE, ea * P(t, t27 - 0.2, t27 + 0.2)), shadow=1)
            font(ctx, 22, "Bold"); text(ctx, "BILLION $: GOODS GAP, THEN EVERYTHING COUNTED", 200, 670, A_(MUTED, ea * P(t, t27, t27 + 0.4)), spacing=2)
    iq = P(t, wt(28, "foreign") - 0.2, wt(28, "foreign") + 0.3, eback) * (1 - P(t, t29 - 0.3, t29))
    if iq > 0:
        chip(ctx, "FOREIGN INVESTMENT", W / 2 - 220, 240, clamp(iq), col=BLUE, size=30, fill=0.25, tcol=WHITE)
        lq = P(t, wt(28, "loans") - 0.2, wt(28, "loans") + 0.3, eback)
        chip(ctx, "LOANS", W / 2 + 230, 240, clamp(lq) * clamp(iq), col=BLUE, size=30, fill=0.25, tcol=WHITE)
    src_cad(ctx, P(t, t25 - 0.2, t25 + 0.4) * (1 - P(t, t28 - 0.4, t28)))
ev(L(20), "swish", 0.4)
for _k in range(6): ev(wt(21, "send") - 0.3 + _k * 0.22, "envelope", 0.35)
ev(T_RM() + 0.9, "clank9", 0.5); ev(L(23), "coins", 0.5); ev(L(24) - 0.2, "pop", 0.5)
ev(wt(25, "twenty") - 0.3, "rise", 0.4); ev(wt(26, "zero") - 0.4, "slide", 0.4); ev(L(27) + 0.3, "drain", 0.4)
ev(T_INV() - 0.5, "step", 0.4); ev(wt(28, "loans") - 0.2, "pop", 0.4); ev(T_INV() + 1.6, "clank9", 0.5)

# =========================================================== F  two families (lines 29-35)
def scene_families(ctx, t):
    t29, t30, t31, t32, t33, t34, t35, t36 = [L(i) for i in range(29, 37)]
    # title card for question 3
    ta = P(t, t29 - 0.2, t29 + 0.4) * (1 - P(t, t30 - 0.4, t30))
    if ta > 0:
        font(ctx, 28, "Bold"); text(ctx, "QUESTION 3", W / 2, 400, A_(AMBER2, ta), align="center", spacing=8)
        kwords(ctx, "When does a gap", W / 2, 520, t, wt(29, "when") - 0.1, 96, WHITE, weight="Black", alpha=ta)
        kwords(ctx, "become a problem?", W / 2, 630, t, wt(29, "become") - 0.1, 96, AMBER2, weight="Black", alpha=ta)
    fa = P(t, t30 - 0.3, t30 + 0.3)
    if fa <= 0: return
    ctx.save(); cam(ctx, t, [(t30 - 0.3, 0.96, 960, 540), (t31, 1.04, 760, 540), (t32, 1.04, 1160, 540), (t33, 0.98, 960, 540), (t34, 0.96, 960, 540), (t36, 1.02, 960, 540)], wob=0.5)
    ctx.set_source_rgba(*hexc("2E4268")[:3], 0.6 * fa); ctx.rectangle(958, 260, 4, 620); ctx.fill()
    base = 820
    country = P(t, t34 - 0.2, t34 + 0.6)
    for side in (0, 1):
        cx = 480 if side == 0 else 1440
        # family
        fam = fa * (1 - country)
        for j, (s, col, fem) in enumerate(((84, WHITE, False), (78, hexc("F2B8C6"), True), (50, AMBER2, False))):
            figure(ctx, cx - 340 + j * 105, base, s, col, fam, female=fem)
        chip(ctx, "SPENDS MORE THAN IT EARNS", cx, 280, fam * P(t, t30 + 0.3, t30 + 0.8), col=SLATE, size=26, tcol=WHITE)
    # left: sewing machine, then clothes and coins next year
    sm = P(t, wt(31, "sewing") - 0.3, wt(31, "sewing") + 0.4, eback)
    run = P(t, wt(31, "stitching") - 0.6, wt(31, "stitching"))
    ny = P(t, wt(31, "next") - 0.2, wt(31, "next") + 0.4)
    if sm > 0:
        ctx.save(); ctx.translate(640, base); SC(ctx, clamp(sm, 0, 1.1) * (1 - country)); ctx.translate(-640, -base)
        sewing_machine(ctx, 640, base, 200, 1.0, t, run)
        ctx.restore()
        for k in range(4):
            q = P(t, wt(31, "stitching") - 0.4 + k * 0.25, wt(31, "stitching") + k * 0.25, eback)
            if q > 0: shirt(ctx, 300 + k * 140, 520 - 30 * math.sin(k), 120 * clamp(q, 0, 1.1), [CORAL, TEAL, AMBER, hexc("8C7BD6")][k], 1 - country)
        if ny > 0:
            for k in range(6): coin(ctx, 320 + k * 66, 420 - 22 * (k % 2) - (1 - P(t, wt(31, "earn") - 0.2 + k * 0.06, wt(31, "earn") + 0.3 + k * 0.06, eo5)) * 120, 28, P(t, wt(31, "earn") - 0.2 + k * 0.06, wt(31, "earn") + k * 0.06) * (1 - country))
            chip(ctx, "NEXT YEAR: MORE INCOME", 480, 350, ny * (1 - P(t, t33 - 0.3, t33)), col=GREEN, size=24, tcol=WHITE)
    # right: party, then the bill
    pq = P(t, wt(32, "party") - 0.4, wt(32, "party") + 0.3, eback)
    gone = P(t, wt(32, "next") - 0.2, wt(32, "next") + 0.8)
    if pq > 0:
        ctx.save(); ctx.translate(1580, base); SC(ctx, clamp(pq, 0, 1.1) * (1 - country)); ctx.translate(-1580, -base)
        party(ctx, 1580, base, 190, 1.0, t, gone)
        ctx.restore()
        bq = P(t, wt(32, "bill") - 0.3, wt(32, "bill") + 0.3, eback)
        if bq > 0: bill_paper(ctx, 1420, 520, 200 * clamp(bq, 0, 1.1), 1 - country, rot=0.12)
        chip(ctx, "NEXT YEAR: ONLY THE BILL", 1440, 350, P(t, wt(32, "next") - 0.2, wt(32, "next") + 0.3) * (1 - P(t, t33 - 0.3, t33)), col=CORAL, size=24, tcol=WHITE)
    # same gap, different use
    sg = P(t, t33 - 0.2, t33 + 0.4) * (1 - country)
    if sg > 0:
        for side, col in ((0, GREEN), (1, CORAL)):
            cx = 480 if side == 0 else 1440
            ctx.set_source_rgba(*CORAL[:3], sg); rrect(ctx, cx - 200, 870, 400 * eo5(sg), 30, 8); ctx.fill()
        chip(ctx, "SAME GAP", W / 2, 200, sg * (1 - P(t, wt(33, "only") - 0.3, wt(33, "only"))), size=30, fill=0.25)
        bq = P(t, wt(33, "building") - 0.3, wt(33, "building") + 0.3)
        chip(ctx, "ONLY ONE IS BUILDING SOMETHING", W / 2, 200, bq * sg, col=GREEN, size=30, fill=0.25, tcol=WHITE)
        tick_mark(ctx, 820, 470, 60, bq * sg, GREEN); cross_mark(ctx, 1100, 470, 54, bq * sg, CORAL)
    # the country version
    if country > 0:
        factory(ctx, 420, base, 150, country, t, smoke=1.0, lit=P(t, t34 + 0.6, t34 + 1.2))
        gear(ctx, 740, 640, 70, 10, t * 1.4, AMBER, country)
        gear(ctx, 828, 560, 46, 8, -t * 2.1, AMBER2, country)
        for k in range(5):
            u = ((t - t34) * 0.5 + k / 5) % 1
            if t > wt(34, 'help') - 0.3: coin(ctx, 740 + 40 * math.sin(k * 2), 560 - 260 * u, 22, country * math.sin(math.pi * u))
        chip(ctx, "MACHINES AND NEW FACTORIES", 480, 300, country, col=GREEN, size=26, tcol=WHITE)
        chip(ctx, "CAN HELP PAY FOR ITSELF LATER", 480, 360, P(t, wt(34, "help") - 0.3, wt(34, "help") + 0.2), col=GREEN, size=22, fill=0.12, tcol=WHITE)
        uq = P(t, t35 - 0.2, t35 + 0.4)
        chip(ctx, "THINGS THAT GET USED UP", 1440, 300, uq, col=CORAL, size=26, tcol=WHITE)
        chip(ctx, "HARDER TO PAY BACK", 1440, 360, P(t, wt(35, "harder") - 0.3, wt(35, "harder") + 0.2), col=CORAL, size=22, fill=0.12, tcol=WHITE)
        if uq > 0:
            party(ctx, 1440, base, 150, uq * 0.9, t, 1.0)
            for k in range(3): bill_paper(ctx, 1340 + k * 100, 560 + 10 * k, 130, uq, rot=-0.25 + 0.25 * k)
            stamp(ctx, "USED UP", 1440, 640, t, wt(35, "used") - 0.1, 60, CORAL)
    ctx.restore()
    example_tag(ctx, fa * (1 - P(t, t34 - 0.4, t34)))
ev(L(29) - 0.2, "riser", 0.4); boom_at(wt(29, "become"), 0.3, 0.45)
ev(wt(31, "sewing") - 0.3, "pop", 0.5); ev(wt(31, "stitching") - 0.6, "sew", 0.6); ev(wt(31, "earn") - 0.2, "coins", 0.45)
ev(wt(32, "party") - 0.4, "party", 0.6); ev(wt(32, "next") - 0.1, "slide", 0.35); ev(wt(32, "bill") - 0.3, "paper", 0.6)
ev(wt(33, "building") - 0.3, "ding", 0.5); ev(L(34) - 0.2, "build", 0.45); ev(wt(35, "used") - 0.1, "stamp", 0.6)

# =========================================================== G  2013 (lines 36-42)
def scene_2013(ctx, t):
    t36, t37, t38, t39, t40, t41, t42, t43 = [L(i) for i in range(36, 44)]
    ctx.save(); cam(ctx, t, [(t36 - 0.3, 1.0, 960, 540), (t37, 1.02, 960, 540), (t38, 1.0, 960, 560), (t39, 1.04, 1000, 540), (t40, 1.0, 960, 540), (t41, 0.98, 960, 540), (t43, 1.02, 960, 540)], wob=0.6)
    a36 = P(t, t36 - 0.2, t36 + 0.3) * (1 - P(t, t37 - 0.3, t37))
    if a36 > 0:
        kwords(ctx, "The other danger", W / 2, 380, t, t36, 72, WHITE, weight="Black", alpha=a36)
        chip(ctx, "SIZE", W / 2 - 180, 520, P(t, wt(36, "size") - 0.2, wt(36, "size") + 0.3) * a36, size=36, fill=0.25)
        chip(ctx, "HOW IT IS PAID FOR", W / 2 + 150, 520, P(t, wt(36, "paid") - 0.5, wt(36, "paid")) * a36, size=36, fill=0.25)
    arch = P(t, t37 - 0.3, t37 + 0.2) * (1 - P(t, t41 - 0.4, t41))
    if arch > 0:
        # big year
        font(ctx, 120, "Black"); text(ctx, "2012-13", 480, 330, A_(AMBER2, arch), align="center", shadow=arch)
        # bars: record vs last year
        bq = P(t, wt(37, "four") - 0.3, wt(37, "four") + 1.0, eo5)
        for k, (v, lab, col) in enumerate(((4.8, "2012-13", CORAL), (0.6, "2025-26", SLATE))):
            x = 300 + k * 260; h = 420 * v / 4.8 * (bq if k == 0 else P(t, wt(37, "four") + 0.6, wt(37, "four") + 1.2))
            ctx.set_source_rgba(*col[:3], arch); rrect(ctx, x, 860 - h, 160, max(2, h), 10); ctx.fill()
            font(ctx, 24, "Bold"); text(ctx, lab, x + 80, 900, A_(MUTED, arch), align="center", spacing=2)
            if k == 0: odometer(ctx, "4.8%", x + 80, 840 - h, 60, A_(WHITE, arch), bq)
            else: font(ctx, 40, "Black"); text(ctx, "0.6%", x + 80, 840 - h, A_(WHITE, arch * P(t, wt(37, "four") + 0.9, wt(37, "four") + 1.3)), align="center")
        font(ctx, 22, "Bold"); text(ctx, "CURRENT ACCOUNT GAP, SHARE OF ECONOMY", 430, 210, A_(MUTED, arch * bq), align="center", spacing=2)
        # oil and gold
        oq = P(t, wt(38, "oil") - 0.3, wt(38, "oil") + 0.3, eback)
        if oq > 0:
            for k in range(3): oil_drum(ctx, 1080 + k * 150, 680, 130, clamp(oq) * arch)
        gq = P(t, wt(38, "gold") - 0.3, wt(38, "gold") + 0.6)
        if gq > 0: gold_stack(ctx, 1640, 680, 60, int(10 * gq), arch)
        # summer 2013: investors leave, rupee falls in the rain
        rq = P(t, t39 - 0.2, t39 + 0.4)
        if rq > 0:
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.55 * rq * arch); ctx.rectangle(960, 180, 960, 760); ctx.fill()
            font(ctx, 30, "Black"); text(ctx, "SUMMER 2013", 1420, 250, A_(WHITE, rq * arch), align="center", spacing=4)
            for k in range(3):
                u = P(t, wt(39, "pulled") - 0.4 + k * 0.3, wt(39, "pulled") + 1.6 + k * 0.3, eio)
                if 0 < u < 1: plane(ctx, mix(1200, 2050, u), mix(560 - k * 90, 260 - k * 60, u), 120, rq * arch, rot=-0.3)
            fu = P(t, wt(39, "rupee") - 0.3, wt(39, "rupee") + 1.6)
            if fu > 0:
                ctx.set_source_rgba(*CORAL[:3], arch); ctx.set_line_width(7)
                n = int(40 * fu) + 1
                for j in range(n):
                    x = 1040 + j * 20; y = 700 + j * j * 0.12 + 14 * math.sin(j * 1.3)
                    (ctx.move_to if j == 0 else ctx.line_to)(x, y)
                ctx.stroke()
                note_x = 1040 + (n - 1) * 20
                font(ctx, 44, "Black"); rtext(ctx, "₹", note_x + 14, 712 + (n - 1) ** 2 * 0.12, A_(CORAL, arch))
                font(ctx, 30, "Black"); text(ctx, "THE RUPEE FELL SHARPLY", 1420, 330, A_(CORAL, arch * fu), align="center", spacing=2)
            rain(ctx, t, 0.5 * rq * arch, x0=960, x1=W, y0=180, y1=940)
        # gold limits
        lq = P(t, wt(40, "limits") - 0.4, wt(40, "limits"), eback)
        if lq > 0:
            padlock(ctx, 1560, 520, 80 * clamp(lq, 0, 1.1), open_=0.0, a=arch)
            chip(ctx, "NEW LIMITS ON GOLD IMPORTS", 1420, 860, clamp(lq) * arch, col=AMBER, size=26)
        archive_look(ctx, 0.55 * arch, t)
    # lesson: two panels
    lp_ = P(t, t41 - 0.3, t41 + 0.4)
    if lp_ > 0:
        for k, (title, sub, col, w0, li) in enumerate((("SMALL AND STEADY", "investors happy to fund it", GREEN, "small", 41), ("LARGE, HOT MONEY", "money that can leave quickly", CORAL, "large", 42))):
            q = P(t, wt(li, w0) - 0.3, wt(li, w0) + 0.3, eback)
            if q <= 0: continue
            x = 560 + k * 800
            panel(ctx, x - 340, 300, 680, 520, clamp(q) * lp_, r=24, accent=col)
            font(ctx, 40, "Black"); text(ctx, title, x, 380, A_(WHITE, clamp(q) * lp_), align="center")
            font(ctx, 26, "Medium"); text(ctx, sub, x, 425, A_(MUTED, clamp(q) * lp_), align="center")
            if k == 0:
                handshake(ctx, x, 590, 170, P(t, wt(41, "investors") - 0.2, wt(41, "investors") + 0.6), clamp(q) * lp_)
                chip(ctx, "USUALLY MANAGEABLE", x, 760, P(t, wt(41, "manageable") - 0.3, wt(41, "manageable")) * lp_, col=GREEN, size=26, tcol=WHITE)
            else:
                door(ctx, x - 230, 720, 0.78, open_=P(t, wt(42, "leave") - 0.4, wt(42, "leave") + 0.3), a=clamp(q) * lp_)
                for j in range(4):
                    u = P(t, wt(42, "leave") - 0.2 + j * 0.15, wt(42, "leave") + 0.7 + j * 0.15, eio)
                    if 0 < u < 1: coin(ctx, mix(x - 100, x + 300, u), 600 - 40 * j + 20 * math.sin(u * 6), 26, (1 - u) * lp_)
                chip(ctx, "WHAT WORRIES ECONOMISTS", x, 760, P(t, wt(42, "worries") - 0.3, wt(42, "worries")) * lp_, col=CORAL, size=26, tcol=WHITE)
    ctx.restore()
    src_tag(ctx, "Source: Reserve Bank of India, balance of payments for 2012-13 (June 2013)", P(t, t37, t37 + 0.5) * (1 - P(t, t39 - 0.4, t39)))
ev(L(36), "swish", 0.35); ev(L(37) - 0.4, "projector", 0.4); ev(wt(37, "four") - 0.3, "rise", 0.5); boom_at(wt(37, "four") + 0.7, 0.35, 0.45)
ev(wt(38, "oil") - 0.3, "clunk", 0.5); ev(wt(38, "gold") - 0.3, "clink", 0.6); ev(L(39) - 0.2, "rainloop", 0.35)
ev(wt(39, "pulled") - 0.4, "plane", 0.45); ev(wt(39, "rupee") - 0.3, "fall", 0.5); ev(wt(40, "limits") - 0.4, "keyturn", 0.55)
ev(wt(41, "small") - 0.3, "pop", 0.5); ev(wt(42, "large") - 0.3, "pop", 0.5); ev(wt(42, "leave") - 0.4, "creak", 0.4)

# =========================================================== H  China and the US (lines 43-46)
def scene_countries(ctx, t):
    t43, t44, t45, t46, t47 = [L(i) for i in range(43, 48)]
    ctx.save(); cam(ctx, t, [(t43 - 0.3, 1.04, 960, 540), (t44, 1.0, 960, 560), (t45, 1.0, 960, 560), (t46, 1.04, 960, 520), (t47, 1.06, 960, 520)], wob=0.5)
    hq = P(t, t43 - 0.5, t43 + 0.2, eo5) * (1 - P(t, t44 - 0.3, t44))
    if hq > 0: news_card(ctx, W / 2, mix(800, 520, hq), 640, 360, -0.04, ("TRADE DEFICIT", "WITH CHINA"), hq)
    bq = P(t, t44 - 0.3, t44 + 0.2)
    if bq > 0:
        zy = 450
        ctx.set_source_rgba(*MUTED[:3], 0.6 * bq); ctx.rectangle(300, zy - 2, 1320, 4); ctx.fill()
        font(ctx, 20, "Bold"); text(ctx, "INDIA'S GOODS TRADE IN THE YEAR TO MARCH 2026", 300, zy - 300, A_(MUTED, bq), spacing=3)
        cq = P(t, wt(44, "one") - 0.3, wt(44, "one") + 1.0, eo5)
        flag_circle(ctx, "cn", 640, zy - 60, 44, bq)
        h = 270 * cq
        ctx.set_source_rgba(*CORAL[:3], bq); rrect(ctx, 560, zy + 10, 160, max(2, h), 10); ctx.fill()
        odometer(ctx, "-112", 640, zy + 60 + h, 64, A_(WHITE, bq), cq)
        font(ctx, 22, "Bold"); text(ctx, "BILLION $ DEFICIT WITH CHINA", 640, zy + 100 + h, A_(MUTED, cq), align="center", spacing=2)
        uq = P(t, wt(45, "thirty") - 0.3, wt(45, "thirty") + 0.9, eo5)
        if t > t45 - 0.3:
            flag_circle(ctx, "us", 1280, zy + 60, 44, P(t, t45 - 0.3, t45 + 0.2))
            h2 = 270 * 34.4 / 112.2 * uq
            ctx.set_source_rgba(*GREEN[:3], 1.0); rrect(ctx, 1200, zy - 10 - h2, 160, max(2, h2), 10); ctx.fill()
            odometer(ctx, "+34", 1280, zy - 30 - h2, 64, A_(WHITE, 1.0), uq)
            font(ctx, 22, "Bold"); text(ctx, "BILLION $ SURPLUS WITH THE US", 1280, zy + 150, A_(MUTED, uq), align="center", spacing=2)
    ctx.restore()
    wq = P(t, t46 - 0.2, t46 + 0.3)
    if wq > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.84 * wq); ctx.paint()
        kwords(ctx, "Should we worry about", W / 2, 470, t, t46, 76, WHITE, weight="Black")
        kwords(ctx, "each country separately?", W / 2, 570, t, wt(46, "each") - 0.1, 76, AMBER2, weight="Black")
    src_goods(ctx, P(t, t44, t44 + 0.5) * (1 - P(t, t46 - 0.4, t46)))
ev(L(43) - 0.2, "paper", 0.6); ev(wt(44, "one") - 0.3, "fall", 0.45); boom_at(wt(44, "one") + 0.7, 0.3, 0.4)
ev(wt(45, "thirty") - 0.3, "rise", 0.45); ev(L(46) - 0.1, "swish", 0.4)

# =========================================================== I  the grocer and the employer (lines 47-51)
def scene_grocer(ctx, t):
    t47, t48, t49, t50, t51, t52 = [L(i) for i in range(47, 53)]
    ctx.save(); cam(ctx, t, [(t47 - 0.3, 1.0, 960, 560), (t48, 1.08, 640, 580), (t49, 1.08, 1280, 580), (t50, 0.98, 960, 560), (t52, 1.02, 960, 540)], wob=0.5)
    base = 820
    figure(ctx, 960, base, 70, AMBER2, 1.0, bob=abs(math.sin(t * 2)) * 2)
    font(ctx, 26, "Black"); text(ctx, "YOU", 960, base + 44, A_(WHITE, 1.0), align="center", spacing=4)
    gq = P(t, t48 - 0.4, t48 + 0.3, eback)
    if gq > 0:
        ctx.save(); ctx.translate(420, base); SC(ctx, clamp(gq, 0, 1.1)); ctx.translate(-420, -base)
        stall(ctx, 420, base, 200, 1.0, t); ctx.restore()
        for k in range(5):
            u = ((t - t48) * 0.6 + k / 5) % 1
            if t > t48: coin(ctx, mix(900, 520, u), 560 - 80 * math.sin(math.pi * u), 18, 0.9 * clamp((t - t48) * 2))
        chip(ctx, "YOUR DEFICIT WITH THE GROCER", 420, 330, P(t, wt(48, "grocer") - 0.2, wt(48, "grocer") + 0.3), col=CORAL, size=24, tcol=WHITE)
    oq = P(t, t49 - 0.4, t49 + 0.3, eback)
    if oq > 0:
        ctx.save(); ctx.translate(1500, base); SC(ctx, clamp(oq, 0, 1.1)); ctx.translate(-1500, -base)
        office(ctx, 1500, base, 180, 1.0); ctx.restore()
        for k in range(8):
            u = ((t - t49) * 0.6 + k / 8) % 1
            if t > t49: coin(ctx, mix(1380, 1020, u), 520 - 100 * math.sin(math.pi * u), 18, 0.9 * clamp((t - t49) * 2))
        chip(ctx, "YOUR SURPLUS WITH YOUR EMPLOYER", 1500, 330, P(t, wt(49, "employer") - 0.2, wt(49, "employer") + 0.3), col=GREEN, size=24, tcol=WHITE)
    nq = P(t, t50 - 0.2, t50 + 0.3, eback) * (1 - P(t, t51 - 0.3, t51))
    chip(ctx, "NORMAL: EACH SIDE IS GOOD AT DIFFERENT THINGS", W / 2, 240, clamp(nq), size=30, fill=0.25)
    ctx.restore()
    a51 = P(t, t51 - 0.2, t51 + 0.3)
    if a51 > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.84 * a51); ctx.paint()
        kwords(ctx, "One gap with one country", W / 2, 470, t, t51, 74, WHITE, weight="Black")
        kwords(ctx, "is not, by itself, trouble", W / 2, 570, t, wt(51, "is") - 0.1, 74, AMBER2, weight="Black")
    example_tag(ctx, P(t, t47, t47 + 0.4) * (1 - P(t, t51 - 0.3, t51)))
ev(L(48) - 0.4, "pop", 0.5); ev(L(48) + 0.3, "register", 0.5); ev(L(49) - 0.4, "pop", 0.5); ev(L(49) + 0.3, "coins", 0.45)
ev(L(50), "ding", 0.4); ev(L(51) - 0.1, "swish", 0.4)

# =========================================================== J  depending on one supplier (lines 52-54)
def scene_parts(ctx, t):
    t52, t53, t54, t55 = L(52), L(53), L(54), L(55)
    ts = wt(53, "sudden") - 0.2
    br = P(t, ts, ts + 0.5, eback)
    ctx.save(); cam(ctx, t, [(t52 - 0.3, 1.0, 960, 560), (t53, 1.02, 900, 560), (ts, 1.0, 960, 560), (ts + 0.4, 1.1, 960, 580), (t54, 1.0, 960, 560), (t55, 1.02, 960, 540)], wob=0.6)
    base = 760
    factory(ctx, 240, base, 100, 1.0, t, smoke=1.0, lit=0.6)
    flag_circle(ctx, "cn", 240, 370, 34, 1.0)
    factory(ctx, 1680, base, 100, 1.0, t, smoke=1.0 - br, lit=1.0 - 0.8 * br)
    flag_circle(ctx, "in", 1680, 370, 34, 1.0)
    chain_link(ctx, 430, 660, 1490, 660, 1.0, broken=br)
    # parts riding the chain
    for k in range(10):
        u = ((t - t52) * 0.12 + k / 10) % 1
        x = mix(450, 1470, u)
        if br > 0 and x > 940:
            if u > 0.5: continue
        y = 620
        fall = 0.0
        if br > 0 and 880 < x < 960: fall = 300 * br
        if k % 2 == 0: chip_part(ctx, x, y + fall, 34, 1.0)
        else: pill(ctx, x, y + fall, 22, 1.0, rot=0.3 + k)
    lq = P(t, wt(53, "electronic") - 0.3, wt(53, "electronic") + 0.2, eback)
    chip(ctx, "ELECTRONIC PARTS", 760, 520, clamp(lq), col=TEAL, size=24, tcol=WHITE)
    mq = P(t, wt(53, "medicine") - 0.3, wt(53, "medicine") + 0.2, eback)
    chip(ctx, "MEDICINE INGREDIENTS", 1180, 520, clamp(mq), col=TEAL, size=24, tcol=WHITE)
    ctx.restore()
    a52 = P(t, t52 - 0.2, t52 + 0.3) * (1 - P(t, t53 - 0.3, t53))
    if a52 > 0: kwords(ctx, "Why watch the China gap?", W / 2, 250, t, t52 + 0.6, 60, WHITE, weight="Black", hi={3}, alpha=a52)
    hq = P(t, ts + 0.3, ts + 0.8) * (1 - P(t, t54 - 0.3, t54))
    chip(ctx, "A SUDDEN STOP WOULD HURT INDIAN FACTORIES", W / 2, 250, hq, col=CORAL, size=30, fill=0.25, tcol=WHITE)
    a54 = P(t, t54 - 0.2, t54 + 0.3)
    if a54 > 0:
        panel(ctx, 380, 210, 1160, 200, a54, r=24, accent=AMBER)
        kwords(ctx, "Depending on one supplier", W / 2, 290, t, wt(54, "depending") - 0.1, 56, AMBER2, weight="Black", alpha=a54)
        font(ctx, 36, "Black"); text(ctx, "not the size of the deficit", W / 2, 365, A_(MUTED, P(t, wt(54, "size") - 0.4, wt(54, "size"))), align="center")
        font(ctx, 36, "Black"); w_ = text_w(ctx, "not the size of the deficit")
        strike(ctx, W / 2 - w_ / 2 + 70, W / 2 + w_ / 2, 353, P(t, wt(54, "deficit"), wt(54, "deficit") + 0.5), CORAL, 6)
ev(L(52) - 0.1, "belt", 0.35); ev(wt(53, "electronic") - 0.3, "pop", 0.4); ev(wt(53, "medicine") - 0.3, "pop", 0.4)
ev(wt(53, "sudden") - 0.2, "snap", 0.8); boom_at(wt(53, "sudden"), 0.6, 0.6); ev(wt(54, "deficit"), "scratch", 0.5)

# =========================================================== K  recap (lines 55-59)
def scene_recap(ctx, t):
    t55, t56, t57, t58, t59, t60 = [L(i) for i in range(55, 61)]
    ctx.save(); cam(ctx, t, [(t55 - 0.3, 1.0, 960, 540), (t59 + 1.0, 1.04, 960, 540)], wob=0.5)
    if t < t56: kwords(ctx, "Let us put it together", W / 2, 540, t, t55, 84, WHITE, weight="Black", alpha=1 - P(t, t56 - 0.3, t56))
    cards = [(t56, "GOODS GAP:", "ABOUT 333 BILLION $"), (t57, "SERVICES AND MONEY", "SENT HOME FILL MOST"), (t58, "BIG, USED UP OR", "FAST MONEY = RISK"), (t59, "ONE COUNTRY TELLS", "LESS THAN THE TOTAL")]
    for k, (tc, l1, l2) in enumerate(cards):
        q = P(t, tc - 0.2, tc + 0.4, eback)
        if q <= 0: continue
        x = 120 + k * 430; y = 330
        ctx.save(); ctx.translate(x + 195, y + 230); SC(ctx, clamp(q, 0, 1.08)); ctx.translate(-(x + 195), -(y + 230))
        hot = tc <= t < (cards[k + 1][0] if k < 3 else t60)
        panel(ctx, x, y, 390, 460, 1.0, accent=AMBER if hot else SLATE)
        cx = x + 195
        if k == 0:
            ctx.save(); ctx.translate(cx, y + 230); SC(ctx, 0.28); ctx.translate(-cx, -(y + 230))
            balance_scale(ctx, cx, y - 160, 0.2, 1.0, t, floor=y + 460, Lb=520, hang=250,
                          left=lambda c, xx, yy: crate_stack(c, xx, yy, 9, 1.0, w=56, h=40, per_row=5),
                          right=lambda c, xx, yy: crate_stack(c, xx, yy, 16, 1.0, w=56, h=40, per_row=5))
            ctx.restore()
        elif k == 1:
            glass_box(ctx, cx - 70, y + 260, 90, 1.0, "laptop", t)
            envelope(ctx, cx + 70, y + 210, 60, 1.0, rot=0.1)
        elif k == 2:
            for j, (s_, col) in enumerate((("TOO LARGE", CORAL), ("USED UP", CORAL), ("CAN LEAVE FAST", CORAL))):
                chip(ctx, s_, cx, y + 110 + j * 70, 1.0, col=col, size=22, tcol=WHITE)
        else:
            flag_circle(ctx, "cn", cx - 60, y + 190, 40, 1.0); flag_circle(ctx, "us", cx + 60, y + 190, 40, 1.0)
        font(ctx, 26, "Black"); text(ctx, l1, cx, y + 380, A_(WHITE, 1.0), align="center"); text(ctx, l2, cx, y + 416, A_(AMBER2, 1.0), align="center")
        ctx.restore()
    ctx.restore()
ev(L(55) - 0.2, "whoosh", 0.4)
for _i in (56, 57, 58, 59): ev(L(_i) - 0.2, "pop", 0.6)

# =========================================================== L  take-away (lines 60-63)
def scene_take(ctx, t):
    t60, t61, t62, t63 = L(60), L(61), L(62), L(63)
    ctx.save(); cam(ctx, t, [(t60 - 0.5, 1.0, 960, 540), (t62, 1.03, 960, 540), (LE(63) + 1, 1.06, 960, 540)], wob=0.4)
    font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 230, A_(AMBER2, P(t, t60 - 0.3, t60 + 0.3)), align="center", spacing=6)
    a = P(t, t61 - 0.2, t61 + 0.4)
    font(ctx, 26, "Bold"); text(ctx, "WHEN YOU HEAR", W / 2, 320, A_(MUTED, a), align="center", spacing=4)
    kwords(ctx, "\"The trade deficit hit a record\"", W / 2, 390, t, wt(61, "trade") - 0.2, 52, WHITE, weight="ExtraBold")
    for k, (q_, w0, x) in enumerate((("Only goods, or goods and services?", "only", 560), ("How is the gap being paid for?", "how", 1360))):
        tk = wt(62, w0) - 0.3
        p = P(t, tk, tk + 0.5, eback)
        if p <= 0: continue
        panel(ctx, x - 360, 470, 720, 330, clamp(p), r=24, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, f"ASK {k + 1}", x, 520, A_(AMBER2, clamp(p)), align="center", spacing=4)
        font(ctx, 32, "Black"); text(ctx, q_, x, 580, A_(WHITE, clamp(p)), align="center")
        if k == 0:
            crate_stack(ctx, x - 90, 760, 6, clamp(p), w=50, h=36, per_row=3)
            glass_row(ctx, x + 110, 760, 3, 56, clamp(p), t)
        else:
            figure(ctx, x - 100, 770, 40, BLUE, clamp(p), prop="case")
            bag(ctx, x + 10, 740, 46, 54, clamp(p), col=hexc("3F7F5F"), label="$")
            envelope(ctx, x + 120, 720, 46, clamp(p))
    ctx.restore()
    if t > t63 - 0.2:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.45 * P(t, t63 - 0.2, t63 + 0.3)); ctx.paint()
        kwords(ctx, "A scary headline becomes a useful one", W / 2, 900, t, wt(63, "scary") - 0.1, 50, AMBER2, weight="Black")
ev(L(60) - 0.3, "riser", 0.4); ev(L(61), "pop", 0.4); ev(wt(62, "only") - 0.3, "pop", 0.5); ev(wt(62, "how") - 0.3, "pop", 0.5); ev(L(63), "chime", 0.35)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(63) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Ministry of Commerce, India; Reserve Bank of India. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(63) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(63) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(3) - 0.3, scene_questions, "focus", 0.7), (L(5) - 0.3, scene_goods, "tip", 0.9),
    (L(14) - 0.3, scene_services, "zoom", 0.45), (L(20) - 0.3, scene_fill, "wipe", 0.55),
    (L(29) - 0.3, scene_families, "iris", 0.6), (L(36) - 0.3, scene_2013, "dip", 0.7),
    (L(43) - 0.3, scene_countries, "cut", 0.18), (L(47) - 0.3, scene_grocer, "doors", 0.7),
    (L(52) - 0.3, scene_parts, "whip", 0.34), (L(55) - 0.3, scene_recap, "tip", 0.9),
    (L(60) - 0.5, scene_take, "focus", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(3), "Three questions"), (L(5), "The weighing scale"), (L(14), "Services"), (L(20), "Who fills the gap"),
            (L(29), "When a gap is a problem"), (L(36), "2013"), (L(43), "China and the US"), (L(47), "Your grocer"),
            (L(52), "One supplier"), (L(55), "Recap"), (L(60), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(63) + 0.5, DUR + 1)]
QSPAN = [(L(5), L(20)), (L(20), L(29)), (L(29), L(55))]
QLAB = ("WHAT IS COUNTED", "WHO FILLS THE GAP", "WHEN IT HURTS")
TRACK_END = L(55)
TRACK_HIDE = [(L(29) - 0.3, L(30)), (L(36) - 0.3, L(41))]
LEAKS = [L(5) - 0.2, L(29) - 0.3, L(43) - 0.3, L(60) - 0.4]
def bokeh_amt(t): return 0.6 * (1 - P(t, L(3) - 0.4, L(3))) + 0.5 * P(t, L(55), L(55) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = []
for _li, _w in ((0, "three"), (9, "four"), (11, "seven"), (17, "four"), (17, "two"), (25, "twenty"), (37, "four"), (44, "one"), (45, "thirty")):
    _tk.append(wt(_li, _w))
AUD = dict(drops=[wt(13, "three"), wt(19, "one"), L(29), wt(53, "sudden")],
           progB=[(L(36), L(43))], progC=L(55), intro=L(2),
           beat=[(L(5) + 0.4, L(9) - 0.5), (L(14) + 0.3, L(17) - 0.4), (L(20) + 0.4, L(25) - 0.6), (L(43) + 0.2, L(47) - 0.4), (L(47) + 0.3, L(51) - 0.4)],
           bass0=L(3) + 0.4, take=L(60),
           arp=[(L(3) + 0.4, L(13) - 0.6), (L(14) + 0.6, L(29) - 0.6), (L(30), L(36) - 0.8), (L(43), L(53) - 1.2), (LE(63) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(56) + 0.2], outro=LE(63) + 0.9)
