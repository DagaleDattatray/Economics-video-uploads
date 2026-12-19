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
from obj18 import crowd, walker, SCy
from objects import world_map
from obj20 import *

def src_wb(ctx, a): src_tag(ctx, "Source: World Bank, Poverty and Equity Brief: India, Oct 2025", a)
def src_lines(ctx, a): src_tag(ctx, "Source: World Bank, global poverty lines update, 5 June 2025", a)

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

# ---- the line-up of 100 people by daily spending (heights in px; the $3 bar at Y3, the $4.20 bar at Y42)
Y3, Y42 = 150.0, 210.0
D11 = [q_curve([(0, 0.42 * Y3), (27, Y3), (58, Y42), (90, 2.2 * Y3), (100, 3.0 * Y3)], k + 0.5) for k in range(100)]
D22 = [q_curve([(0, 0.62 * Y3), (5, Y3), (24, Y42), (90, 2.5 * Y3), (100, 3.3 * Y3)], k + 0.5) for k in range(100)]
assert count_below(D11, Y3) == 27 and count_below(D22, Y3) == 5 and count_below(D11, Y42) == 58 and count_below(D22, Y42) == 24
def dmix(u): return [mix(a, b, u) for a, b in zip(D11, D22)]

def lineup_scene(ctx, t, x0, x1, base, u, bar_h, a, p=1.0, lit=1.0, bar_lab=None, bar_a=1.0):
    hs = dmix(u)
    lineup(ctx, x0, x1, base, hs, bar_h, a, p, lit=lit)
    # the bar across the line-up, with uprights
    upright(ctx, x0 - 40, base, 560, a * bar_a); upright(ctx, x1 + 40, base, 560, a * bar_a)
    crossbar(ctx, x0 - 36, x1 + 36, base - bar_h, a * bar_a, glow=0.4)
    ctx.set_source_rgba(*WHITE[:3], 0.25 * a); ctx.rectangle(x0 - 60, base, x1 - x0 + 120, 3); ctx.fill()
    if bar_lab:
        font(ctx, 26, "Black"); rtext(ctx, bar_lab, x0 - 60, base - bar_h + 9, A_(AMBER2, a * bar_a), align="right")
    return count_below(hs, bar_h)

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 560), (t1, 1.0, 960, 560), (t2, 1.0, 960, 560), (t2 + 1.0, 1.04, 900, 560), (t3, 1.04, 900, 560)], wob=0.4)
    a = 1 - P(t, t3 - 0.4, t3)
    u = P(t, W_(1, "twenty") - 0.2, W_(1, "five") - 0.1, eio)
    bh = mix(Y3, Y42, P(t, W_(2, "raise") - 0.1, W_(2, "little") + 0.2, eback))
    p = P(t, 0.1, W_(0, "hundred") + 0.2, eio)
    n = lineup_scene(ctx, t, 380, 1380, 860, u, bh, a, p, lit=P(t, W_(0, "extreme") - 0.3, W_(0, "extreme") + 0.3),
                     bar_lab="$3.00 A DAY" if bh < Y3 + 5 else "$4.20 A DAY")
    # big count on the right
    if t > W_(0, "twenty") - 0.4:
        cnt = n if t > W_(0, "extreme") else int(27 * P(t, W_(0, "twenty") - 0.4, W_(0, "extreme")))
        if t > W_(1, "twenty") - 0.2 and t < W_(1, "five"): cnt = int(round(mix(27, 5, u)))
        font(ctx, 150, "Black"); text(ctx, str(cnt), 1660, 560, A_(CORAL, a), align="center")
        font(ctx, 26, "Black"); text(ctx, "OUT OF 100", 1660, 610, A_(WHITE, a), align="center", spacing=3)
        text(ctx, "BELOW THE BAR", 1660, 650, A_(WHITE, a), align="center", spacing=3)
        yr = "2011-12" if u < 0.5 else "2022-23"
        font(ctx, 54, "Black"); text(ctx, yr, 880, 250, A_(AMBER2, a), align="center")
        font(ctx, 22, "Bold"); text(ctx, "EACH COLUMN IS ONE PERSON, BY DAILY SPENDING", 880, 300, A_(MUTED, a), align="center", spacing=2)
    ctx.restore()
    if t > t3 - 0.3:
        b = P(t, t3 - 0.3, t3)
        dim(ctx, b); bubble(ctx, 120, 470, 1680, 150, b)
        headline(ctx, "How is the line drawn, and why does moving it matter?", 555, t, t3 - 0.1, 50, WHITE, hi={4, 9, 10}, a=b)
    src_wb(ctx, P(t, 0.4, 1.0) * (1 - P(t, t3 - 0.4, t3)))
ev(0.1, "riser", 0.3); ev(0.3, "fill", 0.35); ev(W_(0, "twenty") - 0.4, "tick", 0.4); ev(W_(1, "twenty") - 0.2, "slide", 0.4); ev(W_(1, "five"), "ding", 0.3)
ev(W_(2, "raise") - 0.1, "rise", 0.45); ev(W_(2, "little") + 0.1, "clack", 0.5); ev(L(3) - 0.2, "whoosh", 0.3)

# =========================================================== B  the high jump (4-9)
KIDS = [(0, 1.0), (1, 1.0), (2, 0.0), (3, 1.0)]
def scene_jump(ctx, t):
    t4, t5, t6, t7, t8, t9, t10 = (L(i) for i in range(4, 11))
    ctx.save(); cam(ctx, t, [(t4 - 0.4, 1.0, 960, 540), (t5, 1.06, 960, 560), (t6, 1.0, 960, 540), (t7, 1.08, 1000, 600), (t8, 1.0, 960, 540), (t9, 1.0, 960, 540), (t10, 1.03, 960, 540)], wob=0.5)
    # field
    ctx.set_source_rgba(*GRASS[:3], 1); ctx.rectangle(-200, 760, W + 400, 500); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(4)
    for k in range(6): ctx.move_to(-200, 790 + k * 44); ctx.line_to(W + 200, 790 + k * 44)
    ctx.stroke()
    # bunting and a banner
    ctx.set_source_rgba(*MUTED[:3], 0.7); ctx.set_line_width(2); ctx.move_to(0, 190); ctx.curve_to(600, 270, 1300, 270, 1920, 190); ctx.stroke()
    for k in range(24):
        x = 40 + k * 80; y = 190 + 75 * math.sin(math.pi * x / 1920) * 0.95
        ctx.set_source_rgba(*(AMBER, CORAL, TEAL, BLUE)[k % 4][:3], 0.85)
        ctx.move_to(x - 18, y); ctx.line_to(x + 18, y); ctx.line_to(x, y + 34); ctx.close_path(); ctx.fill()
    # bar height: normal, raised on "Raise", lowered on "Lower"
    up = P(t, W_(6, "raise") - 0.1, W_(6, "raise") + 0.4, eback); dn = P(t, W_(6, "lower") - 0.1, W_(6, "lower") + 0.4, eback)
    bar_y = 560 - 120 * up + 200 * dn
    ra = 1 - P(t, t8 - 0.3, t8)
    period = 1.7
    kk = int(max(0, t - t5) / period); ph_ = max(0, t - t5) / period - kk; tj_ = t5 + kk * period
    knock = 0.0
    if W_(6, "raise") - 0.2 < tj_ < W_(6, "lower") - 0.2 and ph_ > 0.66: knock = P(ph_, 0.66, 0.85)
    if ra > 0:
        jump_rig(ctx, 1060, 770, 300, 470, bar_y + 160 * knock * knock, ra, rot=0.35 * knock, matw=520, labels=None)
    # children: one jumps every ~1.6 s from t5
    if t > t5 - 0.2 and ra > 0:
        period = 1.7
        k = int((t - t5) / period); ph = (t - t5) / period - k
        clears = True
        tj = t5 + k * period
        if tj > W_(6, "raise") - 0.2 and tj < W_(6, "lower") - 0.2: clears = False
        col = KID[k % len(KID)]
        if ph < 0.45:
            kid_run(ctx, mix(200, 700, ph / 0.45), 770, 46, t, col, ra)
        else:
            u = (ph - 0.45) / 0.55
            peak = (770 - bar_y) + (60 if clears else -10)
            x, y = jump_path(u, 700, 1180, 740, peak)
            kid_fly(ctx, x, y, 46, -0.6 + 1.2 * u, col, ra)
        # waiting line of children
        for j in range(4):
            kid_run(ctx, 120 - j * 70, 770, 40, 0, KID[(k + 1 + j) % len(KID)], ra * 0.8)
    hda = P(t, t4, t4 + 0.4) * (1 - P(t, t8 - 0.3, t8))
    if hda > 0:
        bubble(ctx, 690, 302, 540, 62, hda)
        font(ctx, 30, "Black"); text(ctx, "SCHOOL SPORTS DAY", 960, 345, A_(WHITE, hda), align="center", spacing=6)
    # knocked bar when it is too high
    oa = P(t, t7 - 0.2, t7 + 0.3) * (1 - P(t, t8 - 0.3, t8))
    if oa > 0:
        bubble(ctx, 360, 840, 1200, 110, oa)
        font(ctx, 38, "Black"); text(ctx, "SAME CHILDREN.  ONLY THE BAR MOVED.", 960, 908, A_(AMBER2, oa), align="center", spacing=3)
    # the bar becomes a poverty line
    pa = P(t, t8 - 0.2, t8 + 0.4)
    if pa > 0:
        hs = [q_curve([(0, 100), (30, 190), (70, 300), (100, 430)], k + 0.5) for k in range(20)]
        for k, h in enumerate(hs):
            x = 380 + k * 60
            below = h < 230
            c = CORAL if (below and t > W_(9, "poor") - 0.3) else hexc("6FA8DC")
            qq = P(t, t8 + 0.03 * k, t8 + 0.4 + 0.03 * k, eback)
            ctx.set_source_rgba(*c[:3], pa)
            rrect(ctx, x - 20, 820 - h * clamp(qq, 0, 1.1), 40, h * clamp(qq, 0, 1.1), 8); ctx.fill()
            ctx.new_path(); ctx.arc(x, 820 - h * clamp(qq, 0, 1.1) - 26, 17, 0, 6.283); ctx.fill()
        crossbar(ctx, 330, 1590, 820 - 230, pa, glow=0.6)
        font(ctx, 30, "Black"); text(ctx, "THE POVERTY LINE", 960, 330, A_(AMBER2, pa), align="center", spacing=6)
        font(ctx, 26, "Bold"); text(ctx, "A LEVEL OF DAILY SPENDING", 960, 378, A_(WHITE, pa * P(t, W_(9, "spending") - 0.3, W_(9, "spending"))), align="center", spacing=3)
        font(ctx, 24, "Black"); text(ctx, "SPEND LESS EACH DAY: COUNTED AS POOR", 960, 900, A_(CORAL, pa * P(t, W_(9, "poor") - 0.3, W_(9, "poor"))), align="center", spacing=2)
    ctx.restore()
ev(L(4) - 0.2, "whistle", 0.5); ev(L(4) + 0.3, "chatter", 0.25)
for _k in range(12):
    _tj = L(5) + _k * 1.7
    if _tj > L(8) - 0.5: break
    ev(_tj + 0.1, "steps", 0.25)
    if W_(6, "raise") - 0.2 < _tj < W_(6, "lower") - 0.2: ev(_tj + 1.2, "clack", 0.45)
    else: ev(_tj + 1.5, "thud", 0.35)
ev(W_(6, "raise") - 0.1, "rise", 0.35); ev(W_(6, "lower") - 0.1, "slide", 0.35); ev(L(7) - 0.1, "chime", 0.35)
ev(L(8) - 0.1, "whoosh", 0.35); ev(L(8) + 0.2, "fill", 0.35); ev(W_(9, "poor") - 0.3, "error", 0.3)

# =========================================================== C  three questions (10-11)
def scene_q(ctx, t):
    t10, t11, t12 = L(10), L(11), L(12)
    ctx.save(); cam(ctx, t, [(t10 - 0.3, 1.04, 960, 540), (t12, 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 240, t, t10 - 0.1, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("WHERE IS THE BAR?", "where"), ("HOW MANY ARE BELOW?", "many"), ("WHAT IT DOES NOT SHOW", "show"))):
        q = P(t, W_(11, w_) - 0.3, W_(11, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 600
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            upright(ctx, x - 120, y + 120, 280, 1.0, 5); upright(ctx, x + 120, y + 120, 280, 1.0, 5)
            crossbar(ctx, x - 116, x + 116, y - 40 + 30 * math.sin(t * 2), 1.0)
            font(ctx, 64, "Black"); text(ctx, "?", x, y - 90, A_(AMBER2, 1), align="center")
        elif k == 1:
            hs = [q_curve([(0, 40), (10, 110), (20, 200)], j + 0.5) for j in range(20)]
            lineup(ctx, x - 180, x + 180, y + 120, hs, 90, 1.0)
            crossbar(ctx, x - 190, x + 190, y + 30, 1.0)
        else:
            upright(ctx, x - 120, y + 120, 280, 1.0); upright(ctx, x + 120, y + 120, 280, 1.0)
            crossbar(ctx, x - 116, x + 116, y - 30, 1.0)
            for j, kd in enumerate(("water", "school", "health")):
                need_icon(ctx, kd, x - 80 + j * 80, y + 60, 50, 0.7, MUTED)
        font(ctx, 26, "Black"); text(ctx, lab, x, y + 200, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _w in ("where", "many", "show"): ev(W_(11, _w) - 0.3, "pop", 0.5)

# =========================================================== D  where is the bar (12-22)
def scene_where(ctx, t):
    ts_ = [L(i) for i in range(12, 24)]
    t12, t13, t14, t15, t16, t17, t18, t19, t20, t21, t22, t23 = ts_
    ctx.save(); cam(ctx, t, [(t12 - 0.3, 1.0, 960, 540), (t13, 1.0, 960, 540), (t14, 1.05, 960, 560), (t15, 1.0, 960, 540), (t16, 1.0, 960, 540),
                             (t17, 1.04, 960, 540), (t18, 1.0, 960, 540), (t19, 1.04, 960, 560), (t20, 1.0, 960, 540), (t21, 1.0, 960, 540), (t22, 1.03, 960, 560), (t23, 1.0, 960, 540)], wob=0.4)
    # the three dollar bar
    da = P(t, t13 - 0.2, t13 + 0.3) * (1 - P(t, t16 - 0.3, t16))
    if da > 0:
        sp = P(t, t14 - 0.3, t14 + 0.4, eio)
        upright(ctx, 360, 880, 520, da * (1 - sp), 5); upright(ctx, 1560, 880, 520, da * (1 - sp), 5)
        crossbar(ctx, 364, 1556, 560, da * (1 - sp), glow=0.6)
        if t > W_(13, "three") - 0.3:
            slam(ctx, "$3", mix(960, 560, sp), mix(470, 430, sp), t, W_(13, "three") - 0.2, int(mix(200, 130, sp)), AMBER2)
            font(ctx, 30, "Black"); text(ctx, "A DAY, PER PERSON", mix(960, 560, sp), mix(540, 500, sp), A_(WHITE, da * P(t, W_(13, "person") - 0.3, W_(13, "person"))), align="center", spacing=3)
            font(ctx, 24, "Bold"); text(ctx, "WORLD BANK EXTREME POVERTY LINE", mix(960, 560, sp), mix(320, 300, sp), A_(MUTED, da), align="center", spacing=3)
        if sp > 0:
            chip(ctx, "NOT PICKED AT RANDOM", 560, 640, da * P(t, W_(14, "random") - 0.4, W_(14, "random") + 0.1, eback) * (1 - P(t, L(15) + 1.0, L(15) + 1.5)), col=AMBER, size=28, fill=0.25)
            mx, my = sticks23(ctx, 1000, 1660, 880, P(t, L(15) - 0.2, W_(15, "countries") + 0.6, eio), da * sp, P(t, W_(15, "middle") - 0.3, W_(15, "middle") + 0.3))
            font(ctx, 22, "Bold"); text(ctx, "NATIONAL POVERTY LINES OF 23 POOR COUNTRIES, SMALLEST TO LARGEST", 1330, 930, A_(MUTED, da * sp * P(t, L(15) - 0.2, L(15) + 0.4)), align="center", spacing=1)
            ma = P(t, W_(15, "middle") - 0.2, W_(15, "middle") + 0.3)
            if ma > 0:
                chip(ctx, "THE ONE IN THE MIDDLE", mx, my - 60, da * ma, size=26, fill=0.9, tcol=INK)
                arrow(ctx, mx - 220, my - 60, 760, 470, da * ma, AMBER, 5, 16, curve=-0.15)
    # not an exchange-rate conversion: purchasing power
    pa = P(t, t16 - 0.2, t16 + 0.3) * (1 - P(t, t20 - 0.3, t20))
    if pa > 0:
        xa = P(t, W_(16, "rupees") - 0.4, W_(16, "rupees") + 0.2)
        price_tag(ctx, 640, 360, 300, 110, "$3", pa, AMBER, INK, rot=-0.05, size=60)
        arrow(ctx, 820, 360, 1080, 360, pa * xa, MUTED, 5, 16, dash=True)
        font(ctx, 22, "Bold"); text(ctx, "AT THE BANK'S EXCHANGE RATE", 960, 290, A_(MUTED, pa * xa), align="center", spacing=2)
        price_tag(ctx, 1280, 360, 300, 110, "₹ ?", pa * xa, SLATE, WHITE, rot=0.05, size=54)
        cross_mark(ctx, 1440, 300, 40, P(t, W_(16, "bank") - 0.3, W_(16, "bank") + 0.2))
        ka = P(t, t17 - 0.2, t17 + 0.4)
        if ka > 0:
            font(ctx, 44, "Black"); text(ctx, "PURCHASING POWER PARITY", 960, 540, A_(AMBER2, pa * ka), align="center", spacing=3)
            font(ctx, 26, "Bold"); text(ctx, "WHAT THE MONEY CAN BUY", 960, 590, A_(WHITE, pa * ka * P(t, t18 - 0.3, t18)), align="center", spacing=3)
            font(ctx, 22, "Bold"); text(ctx, "MEASURED AT US PRICES OF 2021", 960, 630, A_(MUTED, pa * ka * P(t, W_(18, "twenty") - 0.3, W_(18, "twenty"))), align="center", spacing=3)
        ia = P(t, t19 - 0.2, t19 + 0.4)
        if ia > 0:
            for k, (kind, w_) in enumerate((("cut", "haircut"), ("plate", "plate"))):
                x = 700 + k * 520; y = 790
                q = P(t, W_(19, w_) - 0.3, W_(19, w_) + 0.2, eback)
                ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                if kind == "cut": scissors(ctx, x - 40, y, 90, pa * ia, WHITE, 0.25 + 0.15 * math.sin(t * 6))
                else: plate(ctx, x, y + 10, 80, pa * ia)
                ctx.restore()
                price_tag(ctx, x + 150, y - 60, 120, 60, "US $", pa * ia * clamp(q), AMBER, INK, rot=-0.08, size=28)
                price_tag(ctx, x + 150, y + 30, 80, 44, "₹", pa * ia * clamp(q) * P(t, W_(19, "less") - 0.3, W_(19, "less")), GREEN, INK, rot=0.06, size=26)
            font(ctx, 26, "Black"); text(ctx, "COSTS LESS IN INDIA", 960, 930, A_(GREEN, pa * ia * P(t, W_(19, "less") - 0.3, W_(19, "less"))), align="center", spacing=3)
            example_tag(ctx, pa * ia)
    # the bar was raised in June 2025
    ra = P(t, t20 - 0.2, t20 + 0.3) * (1 - P(t, t21 - 0.3, t21))
    if ra > 0:
        rise = P(t, W_(20, "three") - 0.4, W_(20, "three") + 0.3, eback)
        y = mix(880 - 2.15 * 120, 880 - 3.0 * 120, rise)
        upright(ctx, 560, 880, 520, ra, 0, [(880 - 2.15 * 120, "$2.15"), (880 - 3.0 * 120, "$3.00")], -1); upright(ctx, 1360, 880, 520, ra)
        crossbar(ctx, 564, 1356, y, ra, glow=rise)
        ctx.set_source_rgba(*MUTED[:3], 0.6 * ra); ctx.set_dash([10, 8]); ctx.set_line_width(3); ctx.move_to(564, 880 - 2.15 * 120); ctx.line_to(1356, 880 - 2.15 * 120); ctx.stroke(); ctx.set_dash([])
        font(ctx, 54, "Black"); text(ctx, "JUNE 2025", 960, 300, A_(AMBER2, ra), align="center")
        font(ctx, 24, "Bold"); text(ctx, "BAR RAISED BECAUSE PRICES WERE UPDATED", 960, 350, A_(WHITE, ra * P(t, W_(20, "updated") - 0.3, W_(20, "updated"))), align="center", spacing=2)
    # three bars for three kinds of countries
    ba = P(t, t21 - 0.2, t21 + 0.3)
    if ba > 0:
        e = 1 - P(t, t23 - 0.4, t23)
        S = 75; base = 900
        upright(ctx, 760, base, 690, ba * e); upright(ctx, 1160, base, 690, ba * e)
        bars = [(3.00, "$3.00", "EXTREME POVERTY", t21 - 0.2, CORAL),
                (4.20, "$4.20", "LOWER MIDDLE INCOME, LIKE INDIA", W_(22, "four") - 0.3, AMBER),
                (8.30, "$8.30", "UPPER MIDDLE INCOME", W_(22, "eight") - 0.3, hexc("6FA8DC"))]
        for v, lab, sub, t0, c in bars:
            q = P(t, t0, t0 + 0.4, eback)
            if q <= 0: continue
            y = base - v * S * clamp(q, 0, 1.05)
            crossbar(ctx, 764, 1156, y, ba * e, col2=c, glow=0.5 if v == 4.20 else 0)
            font(ctx, 40, "Black"); text(ctx, lab, 700, y + 14, A_(c, ba * e * clamp(q)), align="right")
            font(ctx, 24, "Black"); text(ctx, sub, 1220, y + 10, A_(WHITE, ba * e * clamp(q)), spacing=2)
        font(ctx, 22, "Bold"); text(ctx, "PER PERSON, PER DAY, 2021 PRICES", 960, base + 50, A_(MUTED, ba * e), align="center", spacing=3)
    ctx.restore()
    q_heading(ctx, t, t12, t13 - 0.05, 1, "Where is the bar?")
    src_lines(ctx, P(t, t13, t13 + 0.4) * (1 - P(t, t16 - 0.4, t16)) + P(t, t20, t20 + 0.4) * (1 - P(t, t23 - 0.4, t23)))
ev(L(12) - 0.2, "whoosh", 0.3); ev(L(13) - 0.1, "clack", 0.45); ev(W_(13, "three") - 0.2, "impact", 0.4)
ev(L(14) - 0.2, "slide", 0.3); ev(W_(15, "twenty") - 0.3, "stack", 0.35); ev(W_(15, "middle") - 0.3, "ding", 0.4)
ev(L(16) - 0.1, "whoosh", 0.3); ev(W_(16, "rupees") - 0.4, "swish", 0.3); ev(W_(16, "bank") - 0.3, "error", 0.3); ev(L(17) - 0.1, "chime", 0.35)
ev(W_(19, "haircut") - 0.3, "snip", 0.45); ev(W_(19, "plate") - 0.3, "pop", 0.35); ev(W_(19, "less") - 0.3, "coins", 0.3)
ev(L(20) - 0.1, "flip", 0.3); ev(W_(20, "three") - 0.4, "rise", 0.45); ev(W_(20, "three") + 0.1, "clack", 0.45)
ev(L(21) - 0.1, "clack", 0.4); ev(W_(22, "four") - 0.3, "clack", 0.45); ev(W_(22, "eight") - 0.3, "clack", 0.45)

# =========================================================== E  how many are below (23-36)
def scene_many(ctx, t):
    ts_ = [L(i) for i in range(23, 38)]
    t23, t24, t25, t26, t27, t28, t29, t30, t31, t32, t33, t34, t35, t36, t37 = ts_
    ctx.save(); cam(ctx, t, [(t23 - 0.3, 1.0, 960, 540), (t24, 1.0, 960, 560), (t25, 1.04, 1000, 560), (t26, 1.0, 960, 560), (t27, 1.03, 960, 560), (t28, 1.0, 960, 560),
                             (t29, 1.04, 1000, 560), (t30, 1.0, 960, 560), (t31, 1.0, 960, 560), (t33, 1.06, 960, 600), (t34, 1.0, 960, 560), (t35, 1.0, 960, 540), (t36, 1.04, 960, 540), (t37, 1.0, 960, 540)], wob=0.4)
    la = P(t, t24 - 0.2, t24 + 0.3) * (1 - P(t, t31 - 0.3, t31))
    if la > 0:
        u = P(t, W_(24, "twenty", 1) - 0.3, W_(24, "five") + 0.2, eio) if t > t24 else 0.0
        bh = mix(Y3, Y42, P(t, W_(27, "raise") - 0.1, W_(27, "four") + 0.3, eback))
        u = u * (1 - P(t, t27 + 0.2, t27 + 0.9, eio)) + P(t, W_(28, "twenty") - 0.3, W_(28, "four") + 0.2, eio) * (t > t27)
        n = lineup_scene(ctx, t, 300, 1300, 900, u, bh, la, P(t, t24 - 0.2, t24 + 0.6, eio), bar_lab="$3.00" if bh < Y3 + 5 else "$4.20")
        yr = "2011-12" if u < 0.5 else "2022-23"
        font(ctx, 54, "Black"); text(ctx, yr, 800, 270, A_(AMBER2, la), align="center")
        font(ctx, 140, "Black"); text(ctx, str(n), 1640, 470, A_(CORAL, la), align="center")
        font(ctx, 24, "Black"); text(ctx, "OUT OF 100 BELOW THE BAR", 1640, 520, A_(WHITE, la), align="center", spacing=2)
        # people counts
        def crore(s, sub, y, a, col=WHITE, tag=None):
            if a <= 0: return
            bubble(ctx, 1440, y - 60, 400, 130, a)
            odometer(ctx, s, 1640, y + 8, 56, col, a)
            font(ctx, 20, "Bold"); text(ctx, sub, 1640, y + 48, A_(MUTED, a), align="center", spacing=2)
            if tag: chip(ctx, tag, 1640, y - 84, a, col=CORAL, size=20, fill=0.3, tcol=WHITE)
        crore("7.5 CRORE", "PEOPLE BELOW $3, 2022-23", 680, P(t, t25 - 0.2, t25 + 0.6) * (1 - P(t, t27 - 0.3, t27)), CORAL)
        crore("27 CRORE", "MOVED ABOVE IN 11 YEARS", 680, P(t, t26 - 0.2, t26 + 0.6) * (1 - P(t, t27 + 0.2, t27 + 0.5)), GREEN, "NEWS REPORT, NOT CHECKED")
        crore("34 CRORE", "PEOPLE BELOW $4.20, 2022-23", 680, P(t, t29 - 0.2, t29 + 0.6), CORAL)
        if t > t26 - 0.2 and t < t27 + 0.5:
            arrow(ctx, 900, 870, 900, 640, P(t, t26, t26 + 0.6) * (1 - P(t, t27 + 0.2, t27 + 0.5)), GREEN, 7, 22)
        if t > t28 - 0.3:
            font(ctx, 26, "Bold"); text(ctx, "58 TO 24", 1640, 330, A_(AMBER2, la * P(t, W_(28, "twenty") - 0.3, W_(28, "four"))), align="center", spacing=3)
    # same country, only the bar moved
    sa = P(t, t30 - 0.2, t30 + 0.3) * (1 - P(t, t31 - 0.3, t31))
    if sa > 0:
        for k, (w_, s_) in enumerate((("country", "SAME COUNTRY"), ("survey", "SAME SURVEY"), ("years", "SAME YEARS"))):
            q = P(t, W_(30, w_) - 0.3, W_(30, w_) + 0.2, eback)
            if q > 0: chip(ctx, s_, 400 + k * 400, 965, sa * clamp(q), size=28, fill=0.25)
        if t > W_(30, "moved") - 0.4: stamp(ctx, "ONLY THE BAR MOVED", 800, 560, t, W_(30, "moved") - 0.3, 56, AMBER2, rot=-0.04)
    # two families, two homes either side of the bar
    fa = P(t, t31 - 0.2, t31 + 0.3) * (1 - P(t, t34 - 0.3, t34))
    if fa > 0:
        base = 860
        for k, (x, n_) in enumerate(((620, 9), (1300, 11))):
            home(ctx, x, base, 110, fa, lit=0.6)
            coin_stack(ctx, x + 240, base, n_, 46, fa, AMBER, P(t, W_(32, "less" if k == 0 else "more") - 0.4, W_(32, "less" if k == 0 else "more") + 0.4))
        bar_y = base - 4 - 10 * 46 * 0.42 + 8
        crossbar(ctx, 300, 1640, bar_y, fa * P(t, t32 - 0.2, t32 + 0.3), glow=0.4)
        ra = P(t, t33 - 0.2, t33 + 0.4)
        if ra > 0:
            chip(ctx, "COUNTED POOR", 720, 300, fa * ra, col=CORAL, size=28, fill=0.3, tcol=WHITE)
            chip(ctx, "NOT COUNTED POOR", 1400, 300, fa * ra, col=GREEN, size=28, fill=0.25)
            font(ctx, 30, "Black"); text(ctx, "ALMOST THE SAME LIFE", 960, 940, A_(WHITE, fa * P(t, W_(33, "same") - 0.3, W_(33, "same"))), align="center", spacing=3)
        example_tag(ctx, fa)
    # both numbers are true
    ba = P(t, t34 - 0.2, t34 + 0.3) * (1 - P(t, t36 - 0.3, t36))
    if ba > 0:
        for k, (lab, sub, sub2, c, w_) in enumerate((("$3.00 BAR", "WHO LIVES IN THE", "DEEPEST HARDSHIP", CORAL, "lower"), ("$4.20 BAR", "WHO IS STILL STRUGGLING", "AT INDIA'S STAGE OF GROWTH", AMBER, "higher"))):
            x = 600 + k * 720
            q = P(t, t34 + 0.3 * k, t34 + 0.4 + 0.3 * k, eback)
            panel(ctx, x - 300, 330, 600, 480, ba * clamp(q), r=26, accent=c)
            upright(ctx, x - 180, 700, 300, ba * clamp(q)); upright(ctx, x + 180, 700, 300, ba * clamp(q))
            crossbar(ctx, x - 176, x + 176, 700 - (120 if k == 0 else 170), ba * clamp(q), col2=c)
            font(ctx, 40, "Black"); rtext(ctx, lab, x, 420, A_(c, ba * clamp(q)), align="center")
            ia = P(t, W_(35, w_) - 0.2, W_(35, w_) + 0.3)
            font(ctx, 24, "Bold"); text(ctx, "ASKS", x, 750, A_(MUTED, ba * ia), align="center", spacing=3)
            font(ctx, 26, "Black"); text(ctx, sub, x, 782, A_(WHITE, ba * ia), align="center", spacing=1)
            text(ctx, sub2, x, 862 - 50, A_(WHITE, ba * ia), align="center", spacing=1)
        font(ctx, 34, "Black"); text(ctx, "BOTH NUMBERS ARE TRUE", 960, 270, A_(WHITE, ba), align="center", spacing=4)
    # the world
    wa = P(t, t36 - 0.2, t36 + 0.4)
    if wa > 0:
        e = 1 - P(t, t37 - 0.4, t37)
        world_map(ctx, {}, wa * e * 0.8, 260, 260, 1400)
        bubble(ctx, 610, 680, 700, 180, wa * e)
        odometer(ctx, "84 CRORE", 960, 770, 80, CORAL, P(t, W_(36, "eighty") - 0.4, W_(36, "four") + 0.6))
        font(ctx, 22, "Bold"); text(ctx, "PEOPLE IN THE WORLD BELOW $3 A DAY, 2022", 960, 820, A_(WHITE, wa * e), align="center", spacing=2)
    ctx.restore()
    q_heading(ctx, t, t23, t24 - 0.05, 2, "How many are below it?")
    src_wb(ctx, P(t, t24, t24 + 0.4) * (1 - P(t, t26 - 0.4, t26)) + P(t, t27, t27 + 0.4) * (1 - P(t, t31 - 0.4, t31)))
    src_tag(ctx, "Source: The Tribune, citing World Bank data (secondary)", P(t, t26, t26 + 0.4) * (1 - P(t, t27 - 0.2, t27 + 0.2)))
    src_lines(ctx, P(t, t36, t36 + 0.4) * (1 - P(t, t37 - 0.4, t37)))
ev(W_(14, "random") - 0.4, "pop", 0.3); ev(L(23) - 0.2, "whoosh", 0.3); ev(L(24) - 0.1, "fill", 0.35); ev(W_(24, "twenty", 1) - 0.3, "slide", 0.4); ev(W_(24, "five"), "ding", 0.35)
ev(L(25) - 0.1, "tick", 0.35); ev(L(26) - 0.1, "rise", 0.35); ev(W_(27, "raise") - 0.1, "rise", 0.4); ev(W_(27, "four") + 0.2, "clack", 0.5)
ev(W_(28, "twenty") - 0.3, "slide", 0.35); ev(L(29) - 0.1, "tick", 0.35)
for _w in ("country", "survey", "years"): ev(W_(30, _w) - 0.3, "pop", 0.35)
ev(W_(30, "moved") - 0.3, "stamp", 0.45); ev(L(31) - 0.1, "whoosh", 0.3); ev(W_(32, "less") - 0.4, "coins", 0.3); ev(W_(32, "more") - 0.4, "coins", 0.3)
ev(L(32) - 0.1, "clack", 0.35); ev(L(33) - 0.1, "pop", 0.3); ev(L(34) - 0.1, "whoosh", 0.3); ev(W_(35, "lower") - 0.3, "pop", 0.35); ev(W_(35, "higher") - 0.3, "pop", 0.35)
ev(L(36) - 0.2, "whoosh", 0.3); ev(W_(36, "eighty") - 0.4, "tick", 0.4)

# =========================================================== F  what the bar does not show (37-42)
def scene_not(ctx, t):
    t37, t38, t39, t40, t41, t42, t43 = (L(i) for i in range(37, 44))
    ctx.save(); cam(ctx, t, [(t37 - 0.3, 1.0, 960, 540), (t38, 1.0, 960, 540), (t39, 1.04, 960, 560), (t40, 1.0, 960, 540), (t41, 1.03, 960, 540), (t42, 1.0, 960, 540), (t43, 1.02, 960, 540)], wob=0.4)
    # spending, not income or wealth
    ma = P(t, t38 - 0.2, t38 + 0.3) * (1 - P(t, t39 - 0.3, t39))
    if ma > 0:
        font(ctx, 26, "Bold"); text(ctx, "THE SURVEY ASKS HOUSEHOLDS WHAT THEY SPEND", 960, 290, A_(MUTED, ma), align="center", spacing=3)
        for k, (lab, ok, w_) in enumerate((("SPENDING", True, "spending"), ("INCOME", False, "income"), ("WEALTH", False, "wealth"))):
            x = 480 + k * 480
            q = P(t, W_(38, w_) - 0.3, W_(38, w_) + 0.2, eback)
            if q <= 0: continue
            panel(ctx, x - 200, 400, 400, 300, ma * clamp(q), r=24, accent=GREEN if ok else CORAL)
            font(ctx, 40, "Black"); text(ctx, lab, x, 560, A_(WHITE, ma * clamp(q)), align="center", spacing=2)
            if ok: tick_mark(ctx, x, 640, 50, P(t, W_(38, w_), W_(38, w_) + 0.4), col=GREEN)
            else: cross_mark(ctx, x, 640, 40, P(t, W_(38, "not") - 0.2 + 0.2 * k, W_(38, "not") + 0.2 + 0.2 * k))
    # a family just above the bar, on a thin plank
    pa = P(t, t39 - 0.2, t39 + 0.3) * (1 - P(t, t40 - 0.3, t40))
    if pa > 0:
        y = 600
        crossbar(ctx, 300, 1620, 700, pa, glow=0.4)
        font(ctx, 24, "Black"); text(ctx, "THE BAR", 280, 708, A_(AMBER2, pa), align="right", spacing=3)
        hits = [W_(39, "illness") - 0.2, W_(39, "harvest") - 0.2, W_(39, "job") - 0.2]
        crack = P(t, hits[2] + 0.2, hits[2] + 0.8, lambda x: x * x)
        plank(ctx, 700, 1220, y, pa, crack, t)
        drop_y = 160 * crack * crack
        for j, (x, fem) in enumerate(((880, False), (960, True), (1040, False))):
            figure(ctx, x, y - 10 + drop_y * 1.4, 48 if j != 1 else 40, hexc("DCE4F0"), pa, female=fem)
        for k, (kd, lab) in enumerate((("health", "ONE ILLNESS"), ("harvest", "ONE BAD HARVEST"), ("job", "ONE LOST JOB"))):
            q = P(t, hits[k] - 0.4, hits[k], lambda x: x * x)
            if q <= 0: continue
            x = 760 + k * 200; yy = mix(-60, y - 80, q)
            ctx.set_source_rgba(*CORAL[:3], pa); ctx.new_path(); ctx.arc(x, yy, 44, 0, 6.283); ctx.fill()
            need_icon(ctx, kd, x, yy, 54, pa, WHITE)
            font(ctx, 22, "Black"); text(ctx, lab, 1500, 380 + k * 50, A_(CORAL, pa * P(t, hits[k], hits[k] + 0.3)), align="center", spacing=2)
        example_tag(ctx, pa)
    # what life looks like is not in the number
    la = P(t, t40 - 0.2, t40 + 0.3) * (1 - P(t, t42 - 0.3, t42))
    if la > 0:
        font(ctx, 30, "Black"); text(ctx, "THE BAR DOES NOT SEE", 960, 280, A_(WHITE, la * (1 - P(t, t41 - 0.3, t41))), align="center", spacing=4)
        font(ctx, 30, "Black"); text(ctx, "NITI AAYOG INDEX: WHAT HOUSEHOLDS LACK", 960, 280, A_(AMBER2, la * P(t, t41 - 0.2, t41 + 0.3)), align="center", spacing=3)
        items = [("water", "CLEAN WATER", "water"), ("toilet", "A TOILET", "toilet"), ("school", "SCHOOLING", "schooling"), ("health", "HEALTH CARE", "health")]
        for k, (kd, lab, w_) in enumerate(items):
            x = 420 + k * 360
            q = P(t, W_(40, w_) - 0.3, W_(40, w_) + 0.2, eback)
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 540); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -540)
            ctx.set_source_rgba(*SLATE[:3], 0.6 * la); ctx.new_path(); ctx.arc(x, 540, 110, 0, 6.283); ctx.fill()
            need_icon(ctx, kd, x, 540, 120, la, WHITE)
            ctx.restore()
            font(ctx, 26, "Black"); text(ctx, lab, x, 720, A_(WHITE, la * clamp(q)), align="center", spacing=2)
            na = P(t, t41 + 0.3 + 0.2 * k, t41 + 0.6 + 0.2 * k)
            if na > 0: tick_mark(ctx, x + 90, 450, 40, na, col=AMBER2)
        if t > t41 - 0.2:
            font(ctx, 24, "Bold"); text(ctx, "COUNTS WHAT IS MISSING, NOT JUST SPENDING", 960, 820, A_(WHITE, la * P(t, W_(41, "lack") - 0.3, W_(41, "lack"))), align="center", spacing=2)
    # inequality
    ia = P(t, t42 - 0.2, t42 + 0.3)
    if ia > 0:
        e = 1 - P(t, t43 - 0.4, t43)
        font(ctx, 54, "Black"); text(ctx, "INEQUALITY", 960, 430, A_(WHITE, ia * e), align="center", spacing=4)
        font(ctx, 30, "Bold"); text(ctx, "A SEPARATE QUESTION", 960, 490, A_(MUTED, ia * e), align="center", spacing=4)
        q = P(t, W_(42, "understated") - 0.3, W_(42, "understated") + 0.3)
        if q > 0:
            bubble(ctx, 360, 600, 1200, 140, ia * e * q)
            font(ctx, 30, "Black"); text(ctx, "WORLD BANK: MAY BE UNDERSTATED", 960, 662, A_(AMBER2, ia * e * q), align="center", spacing=2)
            font(ctx, 22, "Bold"); text(ctx, "BECAUSE OF LIMITS IN THE DATA", 960, 704, A_(WHITE, ia * e * q), align="center", spacing=3)
    ctx.restore()
    q_heading(ctx, t, t37, t38 - 0.05, 3, "What does the bar not show?")
    src_wb(ctx, P(t, t42, t42 + 0.4) * (1 - P(t, t43 - 0.4, t43)))
ev(L(37) - 0.2, "whoosh", 0.3)
for _w in ("spending", "income", "wealth"): ev(W_(38, _w) - 0.3, "pop", 0.35)
ev(W_(38, "not"), "error", 0.3); ev(L(39) - 0.1, "whoosh", 0.3)
for _w in ("illness", "harvest", "job"): ev(W_(39, _w) - 0.25, "thud", 0.45)
ev(W_(39, "job") + 0.3, "crack", 0.55); boom_at(W_(39, "job") + 0.5, 0.3, 0.4)
for _w in ("water", "toilet", "schooling", "health"): ev(W_(40, _w) - 0.3, "pop", 0.3)
ev(L(41) - 0.1, "flip", 0.3)
for _k in range(4): ev(L(41) + 0.3 + 0.2 * _k, "tick", 0.25)
ev(L(42) - 0.1, "whoosh", 0.3); ev(W_(42, "understated") - 0.3, "chime", 0.3)

# =========================================================== G  recap (43-47)
RECAP = [("A HIGH JUMP BAR", "a poverty line is a level of daily spending", 44), ("WHERE IT IS SET", "decides how many are counted as poor", 45),
         ("$3.00 BAR", "India: about 27 to about 5 out of 100", 46), ("$4.20 BAR", "about 24 out of 100 still below it", 47)]
def scene_recap(ctx, t):
    t43 = L(43)
    ctx.save(); cam(ctx, t, [(t43 - 0.3, 1.0, 960, 540), (L(47), 1.0, 960, 540), (L(48), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t43 - 0.2, t43 + 0.3)), align="center", spacing=6)
    for i, (big, sub, li) in enumerate(RECAP):
        q = P(t, L(li) - 0.2, L(li) + 0.4, eback)
        if q <= 0: continue
        x = 960 + (i - 1.5) * 420; y = 600
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 190, y - 230, 380, 460, 1.0, r=24, accent=AMBER)
        upright(ctx, x - 110, y + 30, 200, 1.0); upright(ctx, x + 110, y + 30, 200, 1.0)
        if i == 0:
            crossbar(ctx, x - 106, x + 106, y - 80, 1.0)
            kid_fly(ctx, x, y - 130, 26, 0.0, KID[1], 1.0)
        elif i == 1:
            crossbar(ctx, x - 106, x + 106, y - 60 + 40 * math.sin(t * 2), 1.0)
            font(ctx, 40, "Black"); text(ctx, "?", x, y - 140, A_(AMBER2, 1), align="center")
        else:
            hs = [q_curve([(0, 30), (10, 90), (20, 180)], j + 0.5) for j in range(20)]
            bar = 66 if i == 2 else 110
            lineup(ctx, x - 100, x + 100, y + 30, hs, bar, 1.0)
            crossbar(ctx, x - 106, x + 106, y + 30 - bar, 1.0, col2=CORAL if i == 2 else AMBER)
        font(ctx, 26, "Black"); rtext(ctx, big, x, y + 80, A_(AMBER2, 1), align="center")
        font(ctx, 20, "Bold")
        words = sub.split(" "); lines = []; cur = ""
        for wd in words:
            if rw(ctx, (cur + " " + wd).strip()) > 320: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): rtext(ctx, ln, x, y + 125 + j * 28, A_(WHITE, 1), align="center")
        ctx.restore()
    ctx.restore()
for _i in (44, 45, 46, 47): ev(L(_i) - 0.2, "pop", 0.55)

# =========================================================== H  take-away (48-49)
def scene_take(ctx, t):
    t48, t49 = L(48), L(49)
    ctx.save(); cam(ctx, t, [(t48 - 0.5, 1.0, 960, 540), (t49, 1.0, 960, 560), (LE(49) + 1, 1.06, 960, 560)], wob=0.4)
    ha = P(t, t48 - 0.1, t48 + 0.3) * (1 - P(t, t49 - 0.4, t49))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t48, 84, WHITE, hi={1}, a=ha)
    pa = P(t, t49 - 0.2, t49 + 0.4)
    if pa > 0:
        font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 200, A_(AMBER2, pa), align="center", spacing=6)
        font(ctx, 56, "Black"); text(ctx, "WHERE WAS THE BAR SET?", 960, 300, A_(WHITE, pa * P(t, W_(49, "bar") - 0.4, W_(49, "bar"))), align="center", spacing=3)
        y = 640 + 160 * math.sin(max(0, t - t49) * 1.3)
        u = 0.5 + 0.5 * math.sin(max(0, t - t49) * 1.3)
        bh = mix(120, 300, 1 - u)
        lineup(ctx, 560, 1360, 900, dmix(0.6), bh, pa)
        upright(ctx, 520, 900, 520, pa); upright(ctx, 1400, 900, 520, pa)
        crossbar(ctx, 524, 1396, 900 - bh, pa, glow=0.6)
        n = count_below(dmix(0.6), bh)
        font(ctx, 90, "Black"); text(ctx, str(n), 1620, 620, A_(CORAL, pa * P(t, W_(49, "depends") - 0.3, W_(49, "depends"))), align="center")
        font(ctx, 22, "Black"); text(ctx, "COUNTED", 1620, 660, A_(WHITE, pa * P(t, W_(49, "depends") - 0.3, W_(49, "depends"))), align="center", spacing=3)
        font(ctx, 20, "Bold"); text(ctx, "ILLUSTRATION", 960, 950, A_(MUTED, pa), align="center", spacing=3)
    ctx.restore()
ev(L(48) - 0.3, "riser", 0.4); ev(L(49) - 0.1, "whoosh", 0.3); ev(W_(49, "bar") - 0.4, "impact", 0.35)
for _k in range(4): ev(L(49) + 1.2 + _k * 2.42, "clack", 0.25)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(49) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: World Bank. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(49) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(49) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.5, scene_jump, "highbar", 0.9), (L(10) - 0.3, scene_q, "cut", 0.18),
    (L(12) - 0.4, scene_where, "highbar", 0.9), (L(23) - 0.4, scene_many, "highbar", 0.9),
    (L(37) - 0.4, scene_not, "highbar", 0.9), (L(43) - 0.4, scene_recap, "wipe", 0.55),
    (L(48) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "A high jump at sports day"), (L(10), "Three questions"), (L(12), "Where is the bar"),
            (L(23), "How many are below it"), (L(37), "What the bar does not show"), (L(43), "Recap"), (L(48), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(49) + 0.5, DUR + 1)]
QSPAN = [(L(12), L(23)), (L(23), L(37)), (L(37), L(43))]
QLAB = ("WHERE", "HOW MANY", "NOT SHOWN")
TRACK_END = L(43)
TRACK_HIDE = [(L(12) - 0.4, L(13) + 0.2), (L(23) - 0.4, L(24) + 0.2), (L(37) - 0.4, L(38) + 0.2)]
LEAKS = [L(4) - 0.5, L(12) - 0.4, L(23) - 0.4, L(43) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(43), L(43) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "twenty"), W_(13, "three"), W_(25, "seven"), W_(29, "thirty"), W_(36, "eighty")]
AUD = dict(drops=[L(3) - 0.4, W_(6, "raise") - 0.4, W_(27, "raise") - 0.4, W_(30, "moved") - 0.5, W_(39, "job") + 0.1],
           progB=[(L(23), L(37))], progC=L(43), intro=L(4),
           beat=[(L(13) + 0.4, L(16) - 0.4), (L(20), L(23) - 0.4), (L(31), L(34) - 0.2), (L(44), L(48) - 0.4)],
           bass0=L(4) + 0.4, take=L(48),
           arp=[(L(4) + 0.4, L(6) - 0.4), (L(8), L(10) - 0.4), (L(24), L(26) - 0.4), (LE(49) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(44) + 0.2], outro=LE(49) + 0.9)
