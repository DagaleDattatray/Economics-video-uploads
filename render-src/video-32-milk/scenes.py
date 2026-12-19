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
from obj4 import cloud
from obj5 import *
from obj5 import person as person5
from obj6 import *
from obj7 import light_leak, figure, day_ring, paint_blur
from obj18 import SCy
from obj14 import tractor
from obj9 import stall
from obj20 import price_tag
from obj23 import jute_sack, godown, ration_shop, ration_card, india_frame
from obj24 import tanker, waves, mustard
from obj22 import water_drop
from obj17 import gavel
from obj26 import paddle, wheat_ear, paddy_stalk, crop_tile, cost_tower
from obj28 import svc
from obj29 import pill
from obj32 import *

SRC_W = "Source: PIB, National Milk Day, 26 Nov 2026"
SRC_H = "Source: PIB, the journey of India's dairy sector, 7 Sep 2022"
SRC_B = "Source: DAHD, Basic Animal Husbandry Statistics 2025"
SRC_C = "Source: PIB, National Milk Day, 25 Nov 2025"
SRC_F = "Source: PIB, World Milk Day, 31 May 2025"
SRC_Y = "Source: PIB, 11 Feb 2025"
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


from obj20 import coin_stack
from obj22 import water_drop
from obj29 import GOVB, GOVB2
LIN = lambda x: x
GLASS_G = 250.0      # one glass on screen = about 250 g of milk
GY = 850             # ground line of the village lane world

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
    sp.add_color_stop_rgba(0, 1.0, 0.95, 0.85, 0.07 * a); sp.add_color_stop_rgba(1, 1.0, 0.95, 0.85, 0)
    ctx.set_source(sp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    if floor: ground(ctx, 860, a, hexc("1A2C4A"))

def lane_world(ctx, t, a=1.0, x0=-2600, x1=7000):
    """the village lane at dawn, in world space: hills, a dirt lane, huts and trees"""
    hills(ctx, x0, x1, 700, a, hexc("2A3456"), 90, 1)
    hills(ctx, x0, x1, 760, a, hexc("223051"), 60, 4)
    g = cairo.LinearGradient(0, 780, 0, 1500)
    g.add_color_stop_rgba(0, *hexc("3A3140")[:3], a); g.add_color_stop_rgba(0.2, *hexc("2A2735")[:3], a); g.add_color_stop_rgba(1, *hexc("151726")[:3], a)
    ctx.set_source(g); ctx.new_path(); ctx.rectangle(x0, 780, x1 - x0, 900); ctx.fill()
    ctx.set_source_rgba(*hexc("6A5148")[:3], 0.55 * a); ctx.new_path(); ctx.rectangle(x0, 812, x1 - x0, 70); ctx.fill()
    ctx.set_source_rgba(1, 0.85, 0.6, 0.1 * a); ctx.new_path(); ctx.rectangle(x0, 812, x1 - x0, 3); ctx.fill()
    for x, s in ((-900, 90), (-420, 80), (120, 95), (980, 70)):
        hut(ctx, x, 800, s, a, lit=0.6)
    for x, s in ((-650, 170), (-150, 150), (430, 190), (1250, 160), (2700, 150), (3050, 130)):
        tree(ctx, x, 800, s, a, t)

def scale_note(ctx, x, y, a):
    if a <= 0: return
    font(ctx, 20, "Bold"); text(ctx, "one glass = about 250 g of milk", x, y, A_(MUTED, a), align="center")

def milk_column(ctx, x, base, w, hmax, frac, a=1.0, t=0.0):
    """a tall glass cylinder; milk fills it to frac of hmax"""
    if a <= 0: return
    h = hmax * clamp(frac, 0, 1.2)
    ctx.new_path(); rrect(ctx, x - w / 2, base - hmax - 10, w, hmax + 10, 24); ctx.set_source_rgba(0.75, 0.85, 1, 0.05 * a); ctx.fill()
    if h > 1:
        ctx.save(); ctx.new_path(); rrect(ctx, x - w / 2, base - hmax - 10, w, hmax + 10, 24); ctx.clip()
        milk_body(ctx, x - w / 2, x + w / 2, base - h, base, t, a, amp=3, k1=0.04); ctx.restore()
    ctx.new_path(); rrect(ctx, x - w / 2, base - hmax - 10, w, hmax + 10, 24); ctx.set_source_rgba(0.85, 0.92, 1.0, 0.45 * a); ctx.set_line_width(3); ctx.stroke()

def grass(ctx, cx, base, s, a=1.0, t=0.0):
    """a bundle of green fodder"""
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        ang = -1.2 + k * 0.3; sw = 0.04 * math.sin(t * 2 + k)
        ctx.set_source_rgba(*mixc(hexc("4FB062"), hexc("8EDB7C"), (k % 3) / 2)[:3], a); ctx.set_line_width(0.07 * s)
        ctx.new_path(); ctx.move_to(cx, base); ctx.curve_to(cx + math.sin(ang) * 0.2 * s, base - 0.5 * s, cx + math.sin(ang + sw) * 0.5 * s, base - 0.8 * s, cx + math.sin(ang + sw) * 0.62 * s, base - 0.95 * s); ctx.stroke()
    ctx.set_source_rgba(*hexc("C9A15A")[:3], a); ctx.new_path(); rrect(ctx, cx - 0.16 * s, base - 0.25 * s, 0.32 * s, 0.1 * s, 4); ctx.fill()

def field_patch(ctx, cx, base, s, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base); ctx.scale(1, 0.45)
    ctx.set_source_rgba(*hexc("6B4A2E")[:3], a); ctx.new_path(); ctx.rectangle(-s, -2 * s, 2 * s, 2 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("4FB062")[:3], a); ctx.set_line_width(s * 0.08)
    for k in range(5):
        ctx.new_path(); ctx.move_to(-s * 0.85, -s * 0.2 - k * s * 0.38); ctx.line_to(s * 0.85, -s * 0.2 - k * s * 0.38); ctx.stroke()
    ctx.restore()

def homestead(ctx, x, base, s, n, a=1.0, t=0.0, can=False):
    """a farmer with one or two buffaloes"""
    if a <= 0: return
    for k in range(n):
        bovine(ctx, x + 0.9 * s + k * 1.35 * s, base, 1.6 * s, a, t + k, "buffalo", face=1 if k == 0 else -1)
    farmer(ctx, x, base, 0.62 * s, a, t, can=can)

def sun_moon(ctx, x, y, s, a=1.0):
    if a <= 0: return
    glow(ctx, x - s, y, s * 1.2, AMBER, 0.3 * a)
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.new_path(); ctx.arc(x - s, y, s * 0.5, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("DCE6F5")[:3], a); ctx.new_path(); ctx.arc(x + s, y, s * 0.5, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("13233F")[:3], a); ctx.new_path(); ctx.arc(x + s + s * 0.22, y - s * 0.12, s * 0.42, 0, 6.283); ctx.fill()

def week_strip(ctx, x0, y, t, t0, a=1.0):
    """seven day cards; each one gets a can of milk and a payment"""
    days = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")
    for k, d in enumerate(days):
        q = P(t, t0 + k * 0.22, t0 + 0.35 + k * 0.22, eback)
        if q <= 0: continue
        x = x0 + k * 190
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 80, y - 120, 160, 230, a, r=18)
        font(ctx, 22, "Black"); text(ctx, d, x, y - 84, A_(AMBER2, a), align="center", spacing=2)
        milk_can(ctx, x - 26, y + 60, 90, a)
        cq = P(t, t0 + 0.3 + k * 0.22, t0 + 0.6 + k * 0.22, eback)
        coin_stack(ctx, x + 40, y + 60 - (1 - clamp(cq, 0, 1)) * 60, 2, 20, a * clamp(cq * 2))
        ctx.restore()

# =========================================================== A  hook (0-4)
def scene_hook(ctx, t):
    t0, t1, t2, t3, t4 = L(0), L(1), L(2), L(3), L(4)
    ctx.save(); cam(ctx, t, [(0, 1.12, 900, 560), (W_(0, "hundred"), 1.04, 940, 540), (t1, 1.0, 960, 540), (t2, 1.04, 1040, 530), (t3, 1.0, 960, 540),
                             (t4, 1.02, 960, 560), (LE(4) + 0.5, 1.08, 960, 600)], wob=0.4)
    room(ctx)
    # line 0: one glass, 107 g
    ga = P(t, 0.2, 0.8) * (1 - P(t, t3 - 0.4, t3))
    if ga > 0:
        mv = P(t, t1 - 0.4, t1 + 0.4, eio)
        gx = mix(700, 330, mv); gh = mix(460, 300, mv)
        lvl = (107 / GLASS_G) * P(t, W_(0, "hundred") - 0.3, W_(0, "grams") + 0.3, eio)
        milk_glass(ctx, gx, 860, gh, lvl, ga, t, glow_a=1 - mv)
        if lvl > 0 and t < W_(0, "grams") + 0.3:
            milk_stream(ctx, gx + 60, 200, gx, 860 - gh * lvl, 26, ga, t, P(t, W_(0, "hundred") - 0.5, W_(0, "hundred") - 0.2), bend=0.1)
        scale_note(ctx, gx, 905, ga * (1 - mv) * P(t, W_(0, "glass") - 0.3, W_(0, "glass")))
        ba = ga * (1 - mv)
        if ba > 0:
            chip(ctx, "1970", 1260, 330, ba * P(t, 0.4, 0.8), col=AMBER, size=30, fill=0.2)
            odo(ctx, "107 G", 1260, 560, 170, WHITE, P(t, W_(0, "hundred") - 0.2, W_(0, "hundred") + 0.9), ba)
            label(ctx, "OF MILK A DAY, FOR EACH PERSON", 1260, 640, ba * P(t, W_(0, "day") - 0.3, W_(0, "day")), 30, AMBER2, 2)
            label(ctx, "LESS THAN ONE SMALL GLASS", 1260, 720, ba * P(t, W_(0, "less") - 0.3, W_(0, "less")), 30, CORAL, 2)
        else:
            label(ctx, "107 G A DAY, 1970", gx, 380 + (460 - gh) * 1.0, ga * mv * (1 - P(t, t2 - 0.3, t2)), 26, MUTED, 2)
    # line 1-2: the world's milk jug, India a quarter of it
    ja = P(t, t1 - 0.3, t1 + 0.3) * (1 - P(t, t3 - 0.4, t3))
    if ja > 0:
        fill = P(t, t1 - 0.2, t1 + 1.6, eio)
        lit = P(t, W_(1, "fourth") - 0.3, W_(1, "fourth") + 0.4)
        world_jug(ctx, 1080, 880, 560, fill, 0.25, ja, t, lit)
        label(ctx, "ALL THE MILK IN THE WORLD", 1080, 270, ja * P(t, W_(1, "world") - 0.3, W_(1, "world")), 30, WHITE, 3)
        if lit > 0:
            flag_circle(ctx, "in", 1490, 800, 34, ja * lit)
            label(ctx, "INDIA", 1540, 790, ja * lit, 40, SAFF, 3, align="left")
            label(ctx, "ABOUT ONE FOURTH", 1540, 836, ja * lit, 26, WHITE, 2, align="left")
            arrow(ctx, 1460, 810, 1330, 830, lit * ja, SAFF, 5, 14)
        # line 2: a No. 1 medal
        mq = P(t, t2 - 0.2, t2 + 0.3, eback)
        if mq > 0:
            mx, my = 1530, mix(160, 480, clamp(mq, 0, 1.1))
            ctx.set_source_rgba(*CORAL[:3], ja); ctx.new_path(); ctx.move_to(mx - 40, my - 150); ctx.line_to(mx - 10, my - 40); ctx.line_to(mx + 10, my - 40); ctx.line_to(mx - 20, my - 150); ctx.close_path(); ctx.fill()
            ctx.set_source_rgba(*BLUE[:3], ja); ctx.new_path(); ctx.move_to(mx + 40, my - 150); ctx.line_to(mx + 10, my - 40); ctx.line_to(mx - 10, my - 40); ctx.line_to(mx + 20, my - 150); ctx.close_path(); ctx.fill()
            glow(ctx, mx, my, 160, AMBER, 0.3 * ja)
            ctx.set_source_rgba(*AMBER[:3], ja); ctx.new_path(); ctx.arc(mx, my, 80, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*AMBER2[:3], ja); ctx.set_line_width(6); ctx.new_path(); ctx.arc(mx, my, 66, 0, 6.283); ctx.stroke()
            font(ctx, 50, "Black"); text(ctx, "No. 1", mx, my + 18, A_(INK, ja), align="center")
            label(ctx, "BIGGEST MILK MAKER", mx, my + 130, ja * P(t, t2 + 0.1, t2 + 0.5), 26, AMBER2, 2)
    # line 3: families with a few animals each
    fa = P(t, t3 - 0.3, t3 + 0.3) * (1 - P(t, t4 - 0.3, t4 + 0.2) * 0.65)
    if fa > 0:
        for k in range(3):
            q = P(t, t3 + 0.15 * k, t3 + 0.5 + 0.15 * k, eback)
            if q <= 0: continue
            x = 420 + k * 560
            ctx.save(); ctx.translate(x, 860); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -860)
            hut(ctx, x - 30, 800, 105, fa, lit=0.6)
            homestead(ctx, x - 150, 880, 115, 1 + (k % 2), fa, t + k, can=True)
            ctx.restore()
        fl = fa * (1 - P(t, t4 - 0.4, t4))
        label(ctx, "MOST OF IT COMES FROM FAMILIES", 960, 330, fl * P(t, W_(3, "families") - 0.3, W_(3, "families")), 40, WHITE, 3)
        label(ctx, "WITH JUST A FEW ANIMALS EACH", 960, 390, fl * P(t, W_(3, "animals") - 0.3, W_(3, "animals")), 40, AMBER2, 3)
    ctx.restore()
    src_tag(ctx, SRC_H, P(t, 0.6, 1.0) * (1 - P(t, t1 - 0.3, t1)))
    src_tag(ctx, SRC_W, P(t, t1, t1 + 0.4) * (1 - P(t, t3 - 0.3, t3)))
    qa = P(t, W_(4, "short") - 0.5, W_(4, "short") - 0.2) * (1 - P(t, LE(4) + 0.3, LE(4) + 0.6))
    if qa > 0:
        bubble(ctx, 300, 170, 1320, 110, qa)
        qchips(ctx, t, [("SHORT OF MILK", W_(4, "short")), ("No. 1 ON EARTH", W_(4, "biggest")), ("WHAT HOLDS IT BACK?", W_(4, "holding"))], 225, qa)
ev(0.3, "whoosh", 0.3); ev(W_(0, "hundred") - 0.5, "milkpour", 0.45); ev(W_(0, "less") - 0.3, "pop", 0.35)
ev(L(1) - 0.2, "milkpour", 0.4); ev(W_(1, "fourth") - 0.3, "chime", 0.4)
ev(L(2) - 0.2, "whoosh", 0.3); ev(L(2) + 0.05, "impact", 0.4)
for _k in range(3): ev(L(3) + 0.15 * _k, "pop", 0.3)
ev(L(3) + 0.4, "moo", 0.35)
for _w in ("short", "biggest", "holding"): ev(W_(4, _w) - 0.1, "pop", 0.4)
SHAKE.append((L(2) + 0.08, 0.4))

# =========================================================== B  the village lane (5-10)
def farmer_x(t):
    return mix(-260, 520, P(t, L(5) - 0.3, LE(6), LIN))

def scene_lane(ctx, t):
    t5, t6, t7, t8, t9, t10 = L(5), L(6), L(7), L(8), L(9), L(10)
    sun = P(t, t5 - 0.6, LE(5) + 1.0, eo3)
    dawn_sky(ctx, 1.0, sun, 700)
    fx_ = farmer_x(t)
    trav = W_(9, "travel")
    tk_x = 2600 + 1300 * P(t, trav - 0.3, LE(9) + 0.6, eio)
    ctx.save(); cam(ctx, t, [(t5 - 0.6, 1.05, 360, 600), (t6, 1.3, 200, 660), (W_(6, "small"), 1.9, 540, 740), (LE(6), 1.9, 600, 740),
                             (t7 + 0.2, 0.42, 2250, 430), (t8 - 0.2, 0.42, 2250, 430), (W_(8, "collection"), 1.0, 1750, 560),
                             (W_(8, "tank"), 1.05, 1900, 560), (t9, 0.95, 2150, 560), (trav, 0.85, 2400, 560), (LE(9), 0.6, 3000, 540),
                             (t10 + 0.3, 0.42, 2250, 430), (LE(10) + 0.6, 0.42, 2250, 430)], wob=0.4)
    lane_world(ctx, t)
    mist(ctx, -1200, 4800, 790, 1 - P(t, t7, t8), t)
    city(ctx, 3550, 4500, 800, 1.0, t, lit=0.7)
    # the farmer and his two buffaloes walk along the lane
    wk = 1 - P(t, LE(6) - 0.3, LE(6) + 0.3)
    bovine(ctx, fx_ - 330, GY, 230, 1.0, t, "buffalo", walk=wk)
    bovine(ctx, fx_ - 610, GY + 12, 215, 1.0, t + 1.3, "buffalo", walk=wk)
    farmer(ctx, fx_, GY + 6, 74, 1.0, t, walk=wk, can=True)
    if P(t, W_(6, "small") - 0.3, W_(6, "small")) > 0 and t < L(7) + 0.5:
        glow(ctx, fx_ + 46, GY - 20, 60, AMBER, 0.5 * P(t, W_(6, "small") - 0.3, W_(6, "small")) * (1 - P(t, L(7), L(7) + 0.5)))
    # the long road to the city: a dotted line
    ra = P(t, t7 + 0.2, t7 + 0.9) * (1 - P(t, t8 - 0.3, t8))
    if ra > 0:
        ctx.set_source_rgba(*AMBER2[:3], 0.8 * ra); ctx.set_line_width(10); ctx.set_dash([30, 26])
        ctx.new_path(); ctx.move_to(700, 900); ctx.line_to(mix(700, 3500, P(t, t7 + 0.2, t7 + 1.4)), 900); ctx.stroke(); ctx.set_dash([])
    # the milk spoils on the way: a can rides the road and turns sour
    sa = P(t, W_(7, "spoil") - 1.4, W_(7, "spoil") - 1.0) * (1 - P(t, t8 - 0.4, t8))
    if sa > 0:
        u = P(t, W_(7, "spoil") - 1.4, W_(7, "spoil") + 0.4, LIN)
        sx = mix(800, 2600, u)
        milk_can(ctx, sx, 880, 200, sa, warm=clamp(u * 1.4), tip=0.05 * math.sin(t * 9))
        for k in range(3):
            ph = (t * 1.2 + k / 3) % 1
            ctx.set_source_rgba(*CORAL[:3], sa * u * (1 - ph)); ctx.set_line_width(8); ctx.new_path()
            for j in range(8): (ctx.move_to if j == 0 else ctx.line_to)(sx - 40 + k * 40 + 10 * math.sin(j + t * 8), 650 - ph * 120 - j * 14)
            ctx.stroke()
        cross_mark(ctx, 2600, 620, 160, P(t, W_(7, "spoil"), W_(7, "spoil") + 0.4) * sa)
    # the collection centre and its big tank
    cen_a = P(t, t8 - 0.6, t8)
    centre(ctx, 1750, 800, 130, cen_a)
    fill = 0.08 + 0.82 * P(t, W_(8, "poured") - 0.6, LE(8) + 0.4, LIN) - 0.75 * P(t, W_(9, "fill") - 0.2, trav - 0.2, LIN)
    chill_tank(ctx, 2150, 850, 260, 440, fill, cen_a, t, cold=P(t, W_(8, "cold") - 0.3, W_(8, "cold")), label=None)
    # a queue of farmers with their small cans
    qa = P(t, t8 - 0.6, t8)
    if qa > 0:
        for k in range(6):
            x = 1080 + k * 95
            farmer(ctx, x, GY, 42, qa, t + k * 0.7, can=True, col=mixc(WHITE, MUTED, (k % 3) * 0.25))
        # cans arc from the queue into the hatch of the tank
        t0c = W_(8, "hundreds") - 0.3
        for k in range(14):
            st = t0c + k * 0.32
            u = lin(t, st, st + 0.9)
            if u <= 0 or u >= 1: continue
            x = mix(1500 - (k % 5) * 60, 2120, u); y = mix(790, 380, u) - 260 * math.sin(math.pi * u)
            ctx.save(); ctx.translate(x, y); ctx.rotate(-2.0 * u); milk_can(ctx, 0, 30, 64, 1.0, lid=0); ctx.restore()
            if u > 0.8: milk_stream(ctx, 2125, 390, 2150, 450, 14, (1 - u) * 5, t, 1.0, bend=0.1)
    # the tanker: filled from the tank, then away to the city
    ta = P(t, t9 - 0.5, t9)
    if ta > 0:
        pa = P(t, W_(9, "fill") - 0.4, W_(9, "fill")) * (1 - P(t, trav - 0.5, trav - 0.2))
        if pa > 0: pipe_flow(ctx, [(2280, 780), (2400, 780), (2400, 690), (2470, 690)], pa, t, 1.0, 20)
        milk_tanker(ctx, tk_x, GY + 20, 520, ta, t, label="MILK", spin=-(tk_x - 2600) / 40)
    ctx.restore()
    # ---- screen-space labels
    ea = P(t, t6 - 0.2, t6 + 0.3) * (1 - P(t, LE(6), LE(6) + 0.4))
    example_tag(ctx, ea)
    chip(ctx, "A SMALL STEEL CAN, ABOUT 5 LITRES", 960, 300, P(t, W_(6, "small") - 0.3, W_(6, "small")) * ea, col=WHITE, size=34, fill=0.9, tcol=INK)
    chip(ctx, "TWO BUFFALOES", 960, 380, P(t, W_(6, "buffaloes") - 0.3, W_(6, "buffaloes")) * ea * (1 - P(t, W_(6, "small") - 0.3, W_(6, "small"))), col=AMBER, size=32, fill=0.2)
    la = P(t, t7 + 0.3, t7 + 0.7) * (1 - P(t, t8 - 0.4, t8))
    label(ctx, "TOO SMALL TO SELL IN A CITY FAR AWAY", 960, 300, la, 40, WHITE, 3)
    label(ctx, "A CITY", 1680, 460, la, 30, AMBER2, 3)
    label(ctx, "MILK SPOILS ON THE WAY", 960, 360, la * P(t, W_(7, "spoil") - 0.3, W_(7, "spoil")), 36, CORAL, 3)
    ca = P(t, W_(8, "collection") - 0.3, W_(8, "collection") + 0.2) * (1 - P(t, t9 - 0.3, t9))
    chip(ctx, "HUNDREDS OF SMALL CANS", 640, 300, ca * P(t, W_(8, "hundreds") - 0.3, W_(8, "hundreds")), col=WHITE, size=34, fill=0.9, tcol=INK)
    chip(ctx, "ONE BIG COLD TANK", 1330, 300, ca * P(t, W_(8, "tank") - 0.3, W_(8, "tank")), col=COLD, size=34, fill=0.9, tcol=INK)
    tla = P(t, t9, t9 + 0.4) * (1 - P(t, t10 - 0.3, t10))
    chip(ctx, "ENOUGH MILK TO FILL A TANKER", 960, 300, tla, col=WHITE, size=34, fill=0.9, tcol=INK)
    chip(ctx, "TO THE CITY", 1500, 380, tla * P(t, trav - 0.3, trav), col=AMBER, size=32, fill=0.2)
    ha = P(t, t10 - 0.2, t10 + 0.3)
    if ha > 0:
        bubble(ctx, 360, 215, 1200, 120, ha * 0.9)
        headline(ctx, "Many small cans, one big tank", 300, t, t10 - 0.1, 64, WHITE, hi={2, 5, 6}, a=ha)

ev(L(5) - 0.3, "dawnbirds", 0.5); ev(L(5) + 0.6, "cowbell", 0.35); ev(L(6) - 0.1, "walk", 0.3); ev(W_(6, "buffaloes") - 0.2, "moo", 0.45)
ev(W_(6, "small") - 0.2, "canclank", 0.45); ev(L(7) + 0.2, "whoosh", 0.3); ev(L(7) + 0.4, "draw", 0.3)
ev(W_(7, "spoil") - 1.4, "truck", 0.25); ev(W_(7, "spoil"), "error", 0.35)
ev(W_(8, "collection") - 0.3, "whoosh", 0.3)
for _k in range(0, 14, 2): ev(W_(8, "hundreds") - 0.3 + _k * 0.32 + 0.7, "glug", 0.22)
ev(W_(8, "tank") - 0.2, "chill", 0.4)
ev(W_(9, "fill") - 0.3, "milkpour", 0.35); ev(W_(9, "travel") - 0.3, "truck", 0.45); ev(W_(9, "travel") + 0.6, "horn", 0.2)
ev(L(10) - 0.1, "riser", 0.3); ev(W_(10, "tank") - 0.2, "chime", 0.35)

# =========================================================== C  three questions (11-12)
def scene_q(ctx, t):
    t11 = L(11)
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.04, 960, 540), (L(13), 1.0, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Three questions", 280, t, t11 - 0.35, 60, WHITE, hi={0})
    items = (("WHY WAS INDIA SHORT OF MILK?", W_(12, "why")), ("HOW DID THE SMALL CANS FILL THE BIG TANK?", W_(12, "how")), ("WHAT IS STILL HOLDING DAIRY BACK?", W_(12, "what")))
    for k, (lab, ts) in enumerate(items):
        q = P(t, ts - 0.3, ts + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 630
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            milk_glass(ctx, x, y + 80, 230, 0.43, 1.0, t)
        elif k == 1:
            for j in range(3): milk_can(ctx, x - 150 + j * 55, y + 80, 70, 1.0)
            chill_tank(ctx, x + 90, y + 90, 130, 250, 0.7, 1.0, t, label=None)
        else:
            bovine(ctx, x - 40, y + 80, 190, 1.0, t, "desi")
            bucket(ctx, x + 140, y + 80, 80, 0.35, 1.0, t)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 140, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("why", "how", "what"): ev(W_(12, _w) - 0.3, "pop", 0.45)

# =========================================================== D  why India was short of milk (13-20)
def scene_short(ctx, t):
    t13, t14, t15, t16, t17, t18, t19, t20 = (L(i) for i in range(13, 21))
    ctx.save(); cam(ctx, t, [(t13 - 0.4, 1.0, 960, 540), (t14, 1.0, 960, 540), (t16, 1.03, 900, 560), (t17, 1.04, 1080, 540), (t18, 1.0, 960, 540),
                             (W_(18, "millions"), 1.0, 960, 560), (t19, 1.0, 960, 540), (t20, 1.03, 1000, 540), (LE(20) + 0.4, 1.05, 1000, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t13, t14 + 0.1, 1, "Why India was short of milk")
    # A (14-17): 17 million tonnes, 124 g, imports, 107 g
    aa = P(t, t14 - 0.2, t14 + 0.3) * (1 - P(t, t18 - 0.4, t18))
    if aa > 0:
        group(ctx)
        yr = "1950-51" if t < t17 - 0.2 else "1970"
        chip(ctx, "1950-51", 520, 300, P(t, t14 - 0.1, t14 + 0.3), col=AMBER, size=30, fill=0.2)
        odo(ctx, "17", 520, 500, 190, WHITE, P(t, W_(14, "seventeen") - 0.2, W_(14, "seventeen") + 0.9))
        label(ctx, "MILLION TONNES OF MILK A YEAR", 520, 570, P(t, W_(14, "million") - 0.3, W_(14, "million")), 28, AMBER2, 2)
        # imports by sea, and slow growth
        ia = P(t, t16 - 0.3, t16 + 0.2)
        if ia > 0:
            waves(ctx, 800, t, ia, hexc("123A66"))
            sx = mix(-560, 140, P(t, t16 - 0.3, W_(16, "imports") + 0.4, eo3))
            tanker(ctx, sx, 805, 0.7, ia, label="IMPORTS", t=t)
            meter(ctx, 230, 650, 580, mix(0.07, 0.15, P(t, W_(16, "production"), LE(16), LIN)), ia, col=AMBER, label="PRODUCTION GREW ONLY SLOWLY")
        # the glass for each person
        lvl = mix(124, 107, P(t, W_(17, "hundred") - 0.3, W_(17, "hundred") + 0.6, eio)) / GLASS_G * P(t, t15 - 0.4, W_(15, "twenty") + 0.2, eio)
        milk_glass(ctx, 1220, 860, 420, lvl, P(t, t15 - 0.6, t15 - 0.2), t)
        scale_note(ctx, 1220, 905, P(t, t15, t15 + 0.4))
        b1 = P(t, W_(15, "hundred") - 0.2, W_(15, "hundred") + 0.9) * (1 - P(t, t17 - 0.3, t17))
        odo(ctx, "124 G", 1620, 520, 110, WHITE, b1, b1 if b1 < 1 else 1)
        b2 = P(t, W_(17, "hundred") - 0.2, W_(17, "hundred") + 0.9)
        odo(ctx, "107 G", 1620, 520, 110, CORAL, b2)
        label(ctx, "A DAY, FOR EACH PERSON", 1620, 580, P(t, t15, t15 + 0.4), 24, MUTED, 2)
        chip(ctx, yr, 1620, 380, P(t, t15, t15 + 0.4), col=CORAL if yr == "1970" else AMBER, size=30, fill=0.2)
        if b2 > 0: arrow(ctx, 1395, 420, 1395, 560, b2, CORAL, 6, 18)
        ungroup(ctx, aa)
    # B (18-20): millions of farmers with one or two animals
    ba = P(t, t18 - 0.3, t18 + 0.2) * (1 - P(t, t19 - 0.4, t19))
    if ba > 0:
        group(ctx)
        chip(ctx, "NOT A LACK OF COWS OR BUFFALOES", 960, 300, P(t, t18, t18 + 0.4), col=WHITE, size=30, fill=0.9, tcol=INK)
        for r in range(3):
            for c in range(6):
                k = r * 6 + c
                q = P(t, W_(18, "millions") - 0.4 + k * 0.05, W_(18, "millions") + k * 0.05, eback)
                if q <= 0: continue
                x = 230 + c * 290; y = 590 + r * 160
                ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                homestead(ctx, x - 50, y, 64, 1 + ((k * 7) % 3 == 0), 1.0, t + k)
                ctx.restore()
        label(ctx, "MILLIONS OF FARMERS, ONE OR TWO ANIMALS EACH", 960, 400, P(t, W_(18, "millions") - 0.2, W_(18, "millions") + 0.2), 34, AMBER2, 2)
        ungroup(ctx, ba)
    ca = P(t, t19 - 0.3, t19 + 0.2)
    if ca > 0:
        group(ctx)
        ground(ctx, 860, 1.0, hexc("1A2C4A"))
        bovine(ctx, 260, 860, 230, 1.0, t, "buffalo")
        farmer(ctx, 470, 860, 88, 1.0, t, can=True)
        city(ctx, 1560, 1840, 860, 1.0, t, 0.6)
        label(ctx, "BUYERS IN TOWNS", 1700, 900, P(t, W_(19, "buyers") - 0.3, W_(19, "buyers")), 26, AMBER2, 2)
        arrow(ctx, 620, 690, 1520, 690, P(t, W_(19, "getting") - 0.2, W_(19, "buyers") + 0.2), AMBER2, 6, 20, dash=True)
        ob = (("NO COLD STORAGE", W_(19, "cold"), 760), ("NO TRUCK", W_(19, "truck"), 1040), ("NO POWER TO BARGAIN", W_(19, "power"), 1320))
        da = 1 - P(t, t20 - 0.3, t20)
        for k, (lab, ts, x) in enumerate(ob):
            q = P(t, ts - 0.3, ts + 0.1, eback) * da
            if q <= 0: continue
            ctx.save(); ctx.translate(x, 470); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -470)
            panel(ctx, x - 110, 370, 220, 200, 1.0, r=20)
            if k == 0: snowflake(ctx, x, 470, 60, 1.0, t)
            elif k == 1: milk_tanker(ctx, x, 520, 170, 1.0, t, label=None)
            else: icon(ctx, "rules", x, 470, 110, WHITE, 1.0)
            ctx.restore()
            cross_mark(ctx, x + 70, 400, 70, P(t, ts, ts + 0.3) * da)
            label(ctx, lab, x, 610, q, 22, CORAL, 1)
        # traders paid very little
        tra = P(t, t20 - 0.3, t20 + 0.2)
        if tra > 0:
            farmer(ctx, 1060, 860, 88, tra, t, can=False, col=hexc("B8C4D8"), cap="trader")
            u = P(t, t20 + 0.2, t20 + 1.2, eio)
            milk_can(ctx, mix(530, 1000, u), 840, 66, tra)
            coin_stack(ctx, mix(1000, 560, P(t, W_(20, "paid") - 0.4, W_(20, "paid") + 0.4, eio)), 720, 2, 20, tra * P(t, W_(20, "paid") - 0.5, W_(20, "paid") - 0.3))
            label(ctx, "TRADER", 1060, 640, tra, 24, MUTED, 3)
            chip(ctx, "PAID VERY LITTLE", 800, 380, P(t, W_(20, "little") - 0.3, W_(20, "little")), col=CORAL, size=36, fill=0.9, tcol=INK)
        ungroup(ctx, ca)
    ctx.restore()
    src_tag(ctx, SRC_H, P(t, t14 - 0.3, t14) * (1 - P(t, t18 - 0.4, t18)))
ev(L(14) - 0.2, "whoosh", 0.3); ev(W_(14, "seventeen") - 0.2, "tick", 0.4); ev(L(15) - 0.4, "milkpour", 0.35)
ev(L(16) - 0.2, "waves", 0.35); ev(W_(16, "imports") - 0.4, "shiphorn", 0.35); ev(W_(17, "hundred") - 0.3, "drain", 0.35); ev(W_(17, "hundred") - 0.1, "error", 0.25)
ev(L(18) - 0.2, "whoosh", 0.3); ev(L(18) + 0.1, "pop", 0.3)
for _k in range(0, 18, 3): ev(W_(18, "millions") - 0.4 + _k * 0.05, "pop", 0.25)
ev(W_(18, "millions") + 0.3, "moo", 0.3)
ev(L(19) - 0.2, "slide", 0.3); ev(W_(19, "getting") - 0.2, "draw", 0.3)
for _w in ("cold", "truck", "power"): ev(W_(19, _w) - 0.3, "pop", 0.35); ev(W_(19, _w), "error", 0.25)
ev(L(20) - 0.2, "walk", 0.3); ev(W_(20, "paid") - 0.4, "coins", 0.35); ev(W_(20, "little") - 0.3, "stamp", 0.35)

# =========================================================== E  the cooperative and its three levels (21-27)
LADDER = ((150, 780, 790, "VILLAGE DAIRY SOCIETY", 25), (690, 1320, 600, "DISTRICT UNION", 26), (1230, 1860, 420, "STATE FEDERATION", 27))

def scene_coop(ctx, t):
    t21, t22, t23, t24, t25, t26, t27 = (L(i) for i in range(21, 28))
    ctx.save(); cam(ctx, t, [(t21 - 0.4, 1.0, 960, 540), (t22, 1.0, 960, 540), (W_(22, "Kaira"), 1.1, 820, 560), (t23, 1.0, 960, 540),
                             (t24, 0.86, 1000, 620), (t25, 1.25, 520, 660), (LE(25), 1.25, 550, 660), (t26, 1.12, 980, 540), (LE(26), 1.12, 990, 540),
                             (t27, 0.96, 1110, 500), (W_(27, "beyond"), 0.94, 1090, 510), (LE(27) + 0.5, 0.86, 1000, 620)], wob=0.4)
    room(ctx, floor=False)
    q_heading(ctx, t, t21, t22 + 0.1, 2, "How the small cans filled the big tank")
    # A (22-23): Kaira in Gujarat, a cooperative owned by its suppliers
    aa = P(t, t22 - 0.2, t22 + 0.3) * (1 - P(t, t24 - 0.4, t24))
    if aa > 0:
        group(ctx)
        ma = 1 - P(t, t23 - 0.4, t23)
        if ma > 0:
            from fx3 import country_shape
            country_shape(ctx, "356", 600, 600, 560, LAND, ma)
            f = india_frame(600, 600, 560)
            kx, ky = f(72.7, 22.75)
            callout(ctx, t, W_(22, "Kaira") - 0.3, kx, ky, kx + 180, 330, "KAIRA, GUJARAT", AMBER, 28, t1=t23)
        cq = P(t, W_(22, "cooperative") - 0.4, W_(22, "cooperative"), eback)
        if cq > 0:
            cxx = mix(1350, 960, P(t, t23 - 0.4, t23 + 0.2, eio)); cbase = mix(740, 640, P(t, t23 - 0.4, t23 + 0.2, eio))
            ctx.save(); ctx.translate(cxx, cbase); SCy(ctx, clamp(cq, 0, 1.1)); ctx.translate(-cxx, -cbase)
            centre(ctx, cxx, cbase, 150, 1.0, label="DAIRY COOPERATIVE")
            ctx.restore()
            chip(ctx, "LATER KNOWN AS AMUL", cxx, cbase + 70, P(t, W_(22, "Amul") - 0.3, W_(22, "Amul")) * (1 - P(t, t23 - 0.4, t23)), col=AMBER, size=30, fill=0.9, tcol=INK)
        oa = P(t, t23 - 0.3, t23 + 0.3)
        if oa > 0:
            for k in range(9):
                x = 380 + k * 145; q = P(t, t23 + k * 0.06, t23 + 0.4 + k * 0.06, eback)
                if q <= 0: continue
                farmer(ctx, x, 900, 52, oa, t + k, can=True, female=(k % 3 == 1))
                tq = P(t, W_(23, "owned") - 0.2 + k * 0.05, W_(23, "owned") + 0.2 + k * 0.05, eback)
                if tq > 0:
                    chip(ctx, "OWNER", x, 760 - 10 * clamp(tq, 0, 1.1), tq, col=AMBER, size=18, fill=0.9, tcol=INK)
                cu = ((t - t23) * 0.6 + k * 0.11) % 1
                if t > t23 + 0.5:
                    milk_can(ctx, mix(x, 960, cu), mix(830, 640, cu) - 120 * math.sin(math.pi * cu), 34, oa * (1 - abs(cu - 0.5) * 2) ** 0.4)
            label(ctx, "A BUSINESS OWNED BY THE PEOPLE WHO SUPPLY IT", 960, 330, P(t, W_(23, "owned") - 0.3, W_(23, "owned")), 34, WHITE, 2)
        ungroup(ctx, aa)
    # B (24-27): the three-level design as three steps
    la = P(t, t24 - 0.3, t24 + 0.3)
    if la > 0:
        group(ctx)
        for k, (x0, x1, top, name, ln) in enumerate(LADDER):
            q = P(t, t24 + k * 0.25, t24 + 0.45 + k * 0.25, eback)
            if q <= 0: continue
            lit = P(t, L(ln) - 0.3, L(ln) + 0.2)
            ctx.save(); ctx.translate(0, (1 - clamp(q, 0, 1)) * 200)
            step_block(ctx, x0, x1, top, 1250, 1.0, mixc(hexc("22324F"), hexc("2E4470"), lit))
            font(ctx, 30, "Black"); text(ctx, f"{k + 1}  {name}", (x0 + x1) / 2, top + 62, A_(mixc(MUTED, AMBER2, lit), 1), align="center", spacing=2)
            ctx.restore()
        # level 1: the village society
        a1 = P(t, t24 - 0.1, t24 + 0.4)
        centre(ctx, 520, 790, 100, a1, label="SOCIETY")
        chill_tank(ctx, 720, 790, 80, 150, 0.3 + 0.5 * P(t, t25, LE(27), LIN), a1, t, label=None)
        for k in range(3):
            farmer(ctx, 230 + k * 70, 790, 34, a1, t + k * 0.8, can=True, female=(k == 1))
        l1 = P(t, t25 - 0.3, t25 + 0.3)
        if l1 > 0:
            sun_moon(ctx, 330, 560, 40, P(t, W_(25, "twice") - 0.3, W_(25, "twice")))
            label(ctx, "TWICE A DAY", 330, 640, P(t, W_(25, "twice") - 0.3, W_(25, "twice")), 24, WHITE, 2)
            fq = P(t, W_(25, "fat") - 0.4, W_(25, "fat"), eback)
            if fq > 0:
                fat_tube(ctx, 620, 560, 170 * clamp(fq, 0.01, 1.1), 1.0, P(t, W_(25, "fat"), W_(25, "fat") + 0.8), t)
                chip(ctx, "FAT TEST", 620, 680, fq, col=CREAM, size=22, fill=0.9, tcol=INK)
            pq = P(t, W_(25, "pays") - 0.4, W_(25, "pays") + 0.2)
            coin_stack(ctx, mix(470, 165, P(t, W_(25, "pays") - 0.3, W_(25, "pays") + 0.4, eio)), 730, 3, 18, pq)
            label(ctx, "PAID", 165, 770, P(t, W_(25, "pays"), W_(25, "pays") + 0.3), 22, AMBER2, 2)
        # level 2: the district union
        a2 = P(t, t24 + 0.15, t24 + 0.6)
        dairy_plant(ctx, 1010, 600, 140, a2, t)
        l2 = P(t, t26 - 0.3, t26 + 0.3)
        if l2 > 0:
            for k, (lab, w_) in enumerate((("CHILLS", "chills"), ("PROCESSES", "processes"), ("PACKS", "packs"))):
                ts = W_(26, w_); q = P(t, ts - 0.3, ts + 0.1, eback)
                if q <= 0: continue
                x = 790 + k * 210; y = 300
                ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                panel(ctx, x - 90, y - 70, 180, 150, 1.0, r=18)
                if k == 0: snowflake(ctx, x, y - 10, 38, 1.0, t)
                elif k == 1: icon(ctx, "tools", x, y - 10, 80, STEEL, 1.0)
                else:
                    pouch(ctx, x - 22, y - 8, 52, 1.0, -0.1); pouch(ctx, x + 22, y - 4, 52, 1.0, 0.12)
                font(ctx, 20, "Black"); text(ctx, lab, x, y + 60, A_(AMBER2, 1), align="center", spacing=2)
                ctx.restore()
        # level 3: the state federation
        a3 = P(t, t24 + 0.4, t24 + 0.85)
        federation(ctx, 1520, 420, 90, a3, t)
        l3 = P(t, t27 - 0.3, t27 + 0.3)
        if l3 > 0:
            for k in range(3):
                u = ((t - t27) * 0.35 + k / 3) % 1
                milk_tanker(ctx, mix(1640, 1980, u), 420, 160, l3 * (1 - u) ** 0.5, t, label=None, spin=-u * 40)
            arrow(ctx, 1640, 300, 1830, 230, P(t, W_(27, "sells") - 0.2, W_(27, "sells") + 0.4), AMBER2, 6, 18, curve=-0.2)
            chip(ctx, "SELLS ACROSS THE STATE AND BEYOND", 1500, 250, P(t, W_(27, "sells") - 0.3, W_(27, "sells")) * (1 - P(t, LE(27), LE(27) + 0.3)), col=WHITE, size=26, fill=0.9, tcol=INK)
        # pipes: milk climbs the three steps
        pipe_flow(ctx, [(790, 770), (870, 770), (870, 560), (940, 560)], P(t, t26 - 0.4, t26), t, P(t, t26 - 0.2, t26 + 0.3), 18)
        pipe_flow(ctx, [(1130, 580), (1290, 580), (1290, 400), (1400, 400)], P(t, t27 - 0.4, t27), t, P(t, t27 - 0.2, t27 + 0.3), 18)
        ungroup(ctx, la)
    ctx.restore()
    src_tag(ctx, SRC_C, P(t, t22 - 0.3, t22) * (1 - P(t, t23 - 0.3, t23)))
ev(L(22) - 0.2, "whoosh", 0.3); ev(W_(22, "Kaira") - 0.3, "pop", 0.4); ev(W_(22, "cooperative") - 0.3, "build", 0.35); ev(W_(22, "Amul") - 0.3, "chime", 0.35)
ev(L(23) - 0.2, "walk", 0.3); ev(W_(23, "owned") - 0.2, "pop", 0.4); ev(L(23) + 0.6, "glug", 0.25)
for _k in range(3): ev(L(24) + _k * 0.25, "stack", 0.35)
ev(L(25) - 0.2, "whoosh", 0.25); ev(W_(25, "twice") - 0.3, "cowbell", 0.3); ev(W_(25, "fat") - 0.3, "bubbles", 0.35); ev(W_(25, "pays") - 0.3, "coins", 0.35)
ev(L(26) - 0.3, "milkpour", 0.3); ev(W_(26, "chills") - 0.3, "chill", 0.35); ev(W_(26, "processes") - 0.3, "gear", 0.3); ev(W_(26, "packs") - 0.3, "pop", 0.35)
ev(L(27) - 0.3, "milkpour", 0.25); ev(W_(27, "sells") - 0.3, "truck", 0.35); ev(W_(27, "beyond") - 0.2, "swish", 0.3)

# =========================================================== F  NDDB and Operation Flood (28-31)
def yr_x(y): return mix(220, 1700, (y - 1960) / 40.0)
CITIES = ((77.2, 28.6), (72.9, 19.1), (88.4, 22.6), (80.3, 13.1))

def scene_flood(ctx, t):
    t28, t29, t30, t31 = L(28), L(29), L(30), L(31)
    ctx.save(); cam(ctx, t, [(t28 - 0.4, 1.02, 960, 540), (t29, 1.0, 960, 540), (t30, 1.05, 1000, 600), (t31, 1.0, 960, 560), (LE(31) + 0.5, 1.04, 960, 580)], wob=0.4)
    room(ctx, floor=False)
    # the timeline
    ta = P(t, t28 - 0.3, t28 + 0.3)
    ctx.set_source_rgba(1, 1, 1, 0.25 * ta); ctx.new_path(); rrect(ctx, 200, 316, 1520, 8, 4); ctx.fill()
    for y in (1960, 1970, 1980, 1990, 2000):
        font(ctx, 20, "Bold"); text(ctx, str(y), yr_x(y), 360, A_(MUTED, ta), align="center")
    nq = P(t, W_(28, "sixty") - 0.3, W_(28, "sixty") + 0.2, eback)
    if nq > 0:
        ctx.set_source_rgba(*GOVB2[:3], nq); ctx.new_path(); ctx.arc(yr_x(1965), 320, 14 * clamp(nq, 0, 1.2), 0, 6.283); ctx.fill()
        chip(ctx, "1965  NDDB", yr_x(1965), 276, nq, col=GOVB2, size=24, fill=0.9, tcol=INK)
    fq = P(t, W_(29, "Operation") - 0.3, W_(29, "ninety") + 0.3, eio)
    if fq > 0:
        x0 = yr_x(1970); x1 = mix(x0, yr_x(1996), fq)
        ctx.set_source_rgba(*AMBER[:3], 1); ctx.new_path(); rrect(ctx, x0, 306, max(12, x1 - x0), 28, 14); ctx.fill()
        font(ctx, 20, "Black"); text(ctx, "OPERATION FLOOD", (x0 + max(x0 + 200, x1)) / 2, 327, A_(INK, P(t, W_(29, "Operation"), W_(29, "Operation") + 0.4)), align="center", spacing=2)
        font(ctx, 20, "Bold"); text(ctx, "1970", x0, 290, A_(AMBER2, 1), align="center")
        text(ctx, "1996", yr_x(1996), 290, A_(AMBER2, P(t, W_(29, "ninety") - 0.2, W_(29, "ninety") + 0.2)), align="center")
    # NDDB copies the model: a small three-step icon
    na = P(t, W_(28, "National") - 0.3, W_(28, "National") + 0.2) * (1 - P(t, t29 + 0.5, t29 + 1.0))
    if na > 0:
        label(ctx, "NATIONAL DAIRY DEVELOPMENT BOARD", 480, 470, na, 30, GOVB2, 2)
        label(ctx, "TO COPY THE MODEL ACROSS INDIA", 480, 520, na * P(t, W_(28, "copy") - 0.3, W_(28, "copy")), 28, WHITE, 2)
    # India with spreading dots
    ma = P(t, W_(28, "copy") - 0.3, W_(28, "copy") + 0.3)
    if ma > 0:
        from fx3 import country_shape
        mcx, mcy, ms = 1180, 680, 520
        country_shape(ctx, "356", mcx, mcy, ms, LAND, ma)
        f = india_frame(mcx, mcy, ms)
        dots = india_dots()
        nshow = int(len(dots) * P(t, W_(29, "Operation") - 0.2, W_(31, "cooperatives") + 0.3, LIN) ** 1.3) if t > W_(29, "Operation") - 0.2 else 0
        cpts = [f(lo, la_) for lo, la_ in CITIES]
        # links from dots to cities, with tankers moving
        lk = P(t, W_(30, "linked") - 0.3, W_(30, "linked") + 0.6)
        if lk > 0:
            for k in range(0, min(nshow, len(dots)), 9):
                x, y = f(dots[k][0], dots[k][1])
                cx_, cy_ = min(cpts, key=lambda c: (c[0] - x) ** 2 + (c[1] - y) ** 2)
                ctx.set_source_rgba(*MILK[:3], 0.18 * lk * ma); ctx.set_line_width(1.5); ctx.new_path(); ctx.move_to(x, y); ctx.line_to(cx_, cy_); ctx.stroke()
                u = ((t - W_(30, "linked")) * 0.5 + k * 0.137) % 1
                ctx.set_source_rgba(*AMBER2[:3], 0.8 * lk * ma); ctx.new_path(); ctx.arc(mix(x, cx_, u), mix(y, cy_, u), 3, 0, 6.283); ctx.fill()
        for k in range(min(nshow, len(dots))):
            x, y = f(dots[k][0], dots[k][1])
            age = clamp((nshow - k) / 30.0)
            ctx.set_source_rgba(*mixc(WHITE, MILK, age)[:3], ma * (0.5 + 0.5 * age)); ctx.new_path(); ctx.arc(x, y, 3.2 + 2.5 * (1 - age), 0, 6.283); ctx.fill()
        if lk > 0:
            for (cx_, cy_) in cpts:
                glow(ctx, cx_, cy_, 40, AMBER, 0.5 * lk * ma)
                ctx.set_source_rgba(*AMBER[:3], lk * ma); ctx.new_path(); ctx.arc(cx_, cy_, 10, 0, 6.283); ctx.fill()
            font(ctx, 20, "Bold"); text(ctx, "CITIES", cpts[0][0] + 20, cpts[0][1] - 14, A_(AMBER2, lk * ma))
        # anand dot
        ax, ay = f(72.95, 22.55)
        glow(ctx, ax, ay, 30, AMBER, 0.6 * ma)
    # what Operation Flood built (30)
    for k, (lab, w_) in enumerate((("LINKED VILLAGES TO CITIES", "linked"), ("CHILLING CENTRES", "chilling"), ("DAIRIES", "dairies"), ("ROADS FOR TANKERS", "roads"))):
        q = P(t, W_(30, w_) - 0.3, W_(30, w_) + 0.1, eback) * (1 - P(t, t31 - 0.3, t31))
        if q <= 0: continue
        y = 470 + k * 110
        ctx.save(); ctx.translate(200, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-200, -y)
        panel(ctx, 160, y - 42, 520, 84, 1.0, r=20, accent=AMBER)
        if k == 1: snowflake(ctx, 220, y, 22, 1.0, t)
        elif k == 2: dairy_plant(ctx, 232, y + 26, 28, 1.0, t)
        elif k == 3: milk_tanker(ctx, 222, y + 24, 80, 1.0, t, label=None)
        else: milk_can(ctx, 220, y + 28, 56, 1.0)
        font(ctx, 26, "Black"); text(ctx, lab, 280, y + 10, A_(WHITE, 1))
        ctx.restore()
    # 73,000 (31)
    ca = P(t, t31 - 0.2, t31 + 0.3)
    if ca > 0:
        odo(ctx, "73,000+", 450, 600, 120, AMBER2, P(t, W_(31, "seventy") - 0.2, W_(31, "seventy") + 0.9), ca)
        label(ctx, "VILLAGE DAIRY COOPERATIVES", 450, 670, P(t, W_(31, "cooperatives") - 0.3, W_(31, "cooperatives")), 28, WHITE, 2)
        font(ctx, 20, "Bold"); text(ctx, "one dot = 100 cooperatives, placed as an example", 450, 712, A_(MUTED, ca), align="center")
    ctx.restore()
    src_tag(ctx, SRC_C, P(t, t28 - 0.3, t28) * (1 - P(t, t29 - 0.3, t29)))
    src_tag(ctx, SRC_F, P(t, t29, t29 + 0.3))
ev(L(28) - 0.2, "draw", 0.3); ev(W_(28, "sixty") - 0.3, "pop", 0.4); ev(W_(28, "copy") - 0.3, "whoosh", 0.3)
ev(W_(29, "Operation") - 0.3, "riser", 0.35); ev(W_(29, "Operation"), "milkpour", 0.3); ev(W_(29, "ninety") - 0.2, "clack", 0.35)
for _k in range(10): ev(W_(29, "Operation") + 0.3 + _k * 0.7, "plink", 0.18)
for _w in ("linked", "chilling", "dairies", "roads"): ev(W_(30, _w) - 0.3, "pop", 0.35)
ev(W_(30, "roads") - 0.1, "truck", 0.25); ev(W_(31, "seventy") - 0.2, "tick", 0.4); ev(W_(31, "cooperatives") - 0.2, "chime", 0.4)

# =========================================================== G  the result (32-38)
COLS = (("1950-51", 17.0, 480), ("2013-14", 253.81 / 1.84, 960), ("2025-26", 253.81, 1440))

def scene_growth(ctx, t):
    t32, t33, t34, t35, t36, t37, t38 = (L(i) for i in range(32, 39))
    ctx.save(); cam(ctx, t, [(t32 - 0.4, 1.0, 960, 560), (t33, 1.0, 960, 540), (W_(33, "two"), 1.04, 1100, 520), (t34, 1.0, 960, 540), (t35, 1.0, 960, 540),
                             (t36, 1.0, 960, 540), (t38, 1.0, 960, 540), (LE(38) + 0.4, 1.04, 960, 540)], wob=0.4)
    room(ctx)
    # A (32-34): three columns of milk
    aa = P(t, t32 - 0.2, t32 + 0.3) * (1 - P(t, t35 - 0.4, t35))
    if aa > 0:
        group(ctx)
        base = 860; hmax = 520
        font(ctx, 26, "Bold"); text(ctx, "MILK MADE IN INDIA, MILLION TONNES A YEAR", 200, 300, A_(WHITE, 1))
        starts = (t32 - 0.1, W_(34, "eighty") - 0.5, W_(33, "two") - 0.4)
        for k, (yr, v, x) in enumerate(COLS):
            fr = v / 253.81 * P(t, starts[k], starts[k] + 1.4, eio)
            milk_column(ctx, x, base, 220, hmax, fr, P(t, starts[k] - 0.4, starts[k]), t)
            label(ctx, yr, x, base + 44, P(t, starts[k] - 0.4, starts[k]), 26, MUTED, 2)
        odo(ctx, "17", 480, base - 17 / 253.81 * hmax - 40, 64, WHITE, P(t, t32, t32 + 0.6))
        odo(ctx, "254", 1440, base - hmax - 50, 80, AMBER2, P(t, W_(33, "two") - 0.2, W_(33, "two") + 0.9))
        chip(ctx, "ESTIMATE", 1440, base - hmax - 130, P(t, W_(33, "two") + 0.4, W_(33, "two") + 0.8), col=AMBER, size=22, fill=0.2)
        sq = P(t, W_(34, "fifteen") - 0.3, W_(34, "fifteen"))
        if sq > 0:
            arrow(ctx, 600, 760, 1300, 360, sq, AMBER, 8, 22, curve=-0.25)
            stamp(ctx, "15x", 760, 470, t, W_(34, "fifteen") - 0.1, 90, AMBER, -0.1)
        bq = P(t, W_(34, "eighty") - 0.2, W_(34, "eighty") + 0.4)
        if bq > 0:
            y0 = base - COLS[1][1] / 253.81 * hmax; y1 = base - hmax
            ctx.set_source_rgba(*GREEN[:3], bq); ctx.set_line_width(4); ctx.new_path()
            ctx.move_to(1090, y0); ctx.line_to(1190, y0); ctx.line_to(1190, y1); ctx.line_to(1300, y1); ctx.stroke()
            chip(ctx, "+84% SINCE 2013-14", 1190, (y0 + y1) / 2, bq, col=GREEN, size=26, fill=0.9, tcol=INK)
        ungroup(ctx, aa)
    # B (35): 485 g a day, nearly two glasses
    ba = P(t, t35 - 0.3, t35 + 0.2) * (1 - P(t, t36 - 0.4, t36))
    if ba > 0:
        group(ctx)
        milk_glass(ctx, 360, 860, 260, 107 / GLASS_G, 0.5, t)
        label(ctx, "1970: 107 G", 360, 540, 0.8, 28, MUTED, 2)
        fill = 485 / GLASS_G * P(t, W_(35, "rose") - 0.3, W_(35, "four", 0) + 1.0, eio)
        milk_glass(ctx, 820, 860, 420, clamp(fill), 1.0, t, glow_a=1.0)
        milk_glass(ctx, 1160, 860, 420, clamp(fill - 1), P(t, W_(35, "rose") - 0.3, W_(35, "rose")), t, glow_a=1.0)
        if 0 < fill < 1.94 and t < W_(35, "four", 0) + 1.0:
            gx = 820 if fill < 1 else 1160
            milk_stream(ctx, gx + 80, 230, gx, 860 - 420 * (fill % 1), 30, 1.0, t, 1.0, bend=0.1)
        odo(ctx, "485 G", 1560, 560, 120, AMBER2, P(t, W_(35, "four", 0) - 0.2, W_(35, "four", 0) + 0.9))
        label(ctx, "A DAY, FOR EACH PERSON", 1560, 630, 1.0, 26, WHITE, 2)
        chip(ctx, "2024-25", 1560, 420, 1.0, col=AMBER, size=28, fill=0.2)
        scale_note(ctx, 990, 905, 1.0)
        ungroup(ctx, ba)
    # C (36-37): members, and women
    ca = P(t, t36 - 0.3, t36 + 0.2) * (1 - P(t, t38 - 0.4, t38))
    if ca > 0:
        group(ctx)
        odo(ctx, "1.72 CRORE", 520, 400, 90, WHITE, P(t, W_(36, "crore") - 0.4, W_(36, "crore") + 0.7))
        for k in range(40):
            r, c = divmod(k, 10)
            q = P(t, t36 + 0.3 + k * 0.03, t36 + 0.6 + k * 0.03, eback)
            if q > 0: figure(ctx, 250 + c * 60, 560 + r * 90, 26 * clamp(q, 0, 1.1), mixc(MUTED, WHITE, 0.6), 1.0, female=(k % 2 == 0))
        label(ctx, "DAIRY FARMERS IN COOPERATIVES", 520, 920 - 40, P(t, W_(36, "members") - 0.3, W_(36, "members")), 26, AMBER2, 2)
        wa = P(t, t37 - 0.3, t37 + 0.2)
        if wa > 0:
            panel(ctx, 1000, 300, 760, 620, wa, r=26)
            odo(ctx, "70%", 1380, 450, 120, AMBER2, P(t, W_(37, "seventy") - 0.2, W_(37, "seventy") + 0.8), wa)
            for k in range(10):
                lit = P(t, W_(37, "seventy") + 0.1 + k * 0.08, W_(37, "seventy") + 0.4 + k * 0.08) if k < 7 else 0
                c = mixc(SLATE, AMBER, lit)
                if lit > 0: glow(ctx, 1110 + k * 60, 690, 50, AMBER, 0.2 * lit * wa)
                figure(ctx, 1110 + k * 60, 760, 32, c, wa, female=True)
            label(ctx, "OF THE WORK IN DAIRYING", 1380, 830, wa, 28, WHITE, 2)
            label(ctx, "IS DONE BY WOMEN", 1380, 872, wa * P(t, W_(37, "women") - 0.2, W_(37, "women") + 0.2), 28, AMBER2, 2)
        ungroup(ctx, ca)
    # D (38): a payment for milk, every day
    da = P(t, t38 - 0.3, t38 + 0.2)
    if da > 0:
        group(ctx)
        label(ctx, "A PAYMENT FOR MILK, EVERY DAY", 960, 330, 1.0, 40, WHITE, 3)
        week_strip(ctx, 390, 590, t, t38 + 0.2)
        chip(ctx, "THE MOST REGULAR INCOME FOR MANY SMALL FARMERS", 960, 820, P(t, W_(38, "regular") - 0.3, W_(38, "regular")), col=AMBER, size=30, fill=0.9, tcol=INK)
        ungroup(ctx, da)
    ctx.restore()
    src_tag(ctx, SRC_W, P(t, t33 - 0.3, t33) * (1 - P(t, t35 - 0.3, t35)))
    src_tag(ctx, SRC_B, P(t, t35 - 0.1, t35 + 0.2) * (1 - P(t, t36 - 0.3, t36)))
    src_tag(ctx, SRC_C, P(t, t36, t36 + 0.3) * (1 - P(t, t38 - 0.3, t38)))
ev(L(32) - 0.2, "milkpour", 0.3); ev(W_(33, "two") - 0.4, "milkfill", 0.45); ev(W_(33, "two") - 0.2, "tick", 0.4)
ev(W_(34, "fifteen") - 0.1, "stamp", 0.5); ev(W_(34, "eighty") - 0.5, "milkfill", 0.3); ev(W_(34, "eighty") - 0.2, "pop", 0.35)
ev(L(35) - 0.3, "whoosh", 0.3); ev(W_(35, "rose") - 0.3, "milkpour", 0.4); ev(W_(35, "four", 0) - 0.2, "tick", 0.4); ev(W_(35, "four", 0) + 0.8, "chime", 0.35)
ev(L(36) - 0.3, "whoosh", 0.3); ev(W_(36, "crore") - 0.4, "tick", 0.4)
for _k in range(0, 40, 6): ev(L(36) + 0.3 + _k * 0.03, "pop", 0.2)
ev(L(37) - 0.3, "slide", 0.3); ev(W_(37, "seventy") - 0.2, "tick", 0.35); ev(W_(37, "seventy") + 0.2, "chime", 0.3)
ev(L(38) - 0.3, "whoosh", 0.3)
for _k in range(7): ev(L(38) + 0.5 + _k * 0.22, "coins", 0.15)
ev(W_(38, "regular") - 0.3, "pop", 0.4)
SHAKE.append((W_(34, "fifteen") + 0.05, 0.4))

# =========================================================== H  what is holding dairy back (39-45)
def scene_back(ctx, t):
    t39, t40, t41, t42, t43, t44, t45 = (L(i) for i in range(39, 46))
    ctx.save(); cam(ctx, t, [(t39 - 0.4, 1.0, 960, 540), (t40, 1.0, 960, 540), (W_(40, "each"), 1.06, 960, 560), (t41, 1.0, 960, 540),
                             (t42, 1.02, 1060, 540), (t43, 1.02, 900, 550), (t44, 1.0, 960, 540), (t45, 1.0, 960, 540), (LE(45) + 0.4, 1.03, 960, 540)], wob=0.4)
    room(ctx)
    q_heading(ctx, t, t39, t40 + 0.1, 3, "What is still holding dairy back")
    # A (40): a very large herd, a little from each
    aa = P(t, t40 - 0.3, t40 + 0.2) * (1 - P(t, t41 - 0.4, t41))
    if aa > 0:
        group(ctx)
        for r in range(3):
            for c in range(6):
                k = r * 6 + c
                q = P(t, t40 - 0.2 + k * 0.05, t40 + 0.2 + k * 0.05, eback)
                if q <= 0: continue
                x = 250 + c * 290 + (r % 2) * 60; y = 560 + r * 140
                ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                bovine(ctx, x, y, 150, 1.0, t + k, ("desi", "buffalo", "cross")[k % 3])
                bucket(ctx, x + 120, y, 44, 0.3, P(t, W_(40, "each") - 0.3 + k * 0.03, W_(40, "each") + k * 0.03), t)
                ctx.restore()
        label(ctx, "A VERY LARGE NUMBER OF ANIMALS", 960, 330, P(t, W_(40, "large") - 0.3, W_(40, "large")), 38, WHITE, 3)
        label(ctx, "NOT A LOT OF MILK FROM EACH", 960, 390, P(t, W_(40, "each") - 0.3, W_(40, "each")), 34, CORAL, 3)
        ungroup(ctx, aa)
    # B (41-45): two buckets
    ba = P(t, t41 - 0.3, t41 + 0.2)
    if ba > 0:
        group(ctx)
        chip(ctx, "2024-25, MILK PER COW PER DAY", 960, 300, (1 - P(t, t44 - 0.4, t44)), col=AMBER, size=28, fill=0.2)
        # Indian breed
        bovine(ctx, 400, 820, 280, 1.0, t, "desi")
        up = P(t, W_(44, "raise") - 0.3, W_(44, "raise") + 1.0, eio)
        f1 = (3.86 / 10) * P(t, W_(41, "three") - 0.5, W_(41, "nine") + 0.4, eio) + 0.22 * up
        bucket(ctx, 720, 860, 260, f1, 1.0, t)
        odo(ctx, "3.9 KG", 720, 500, 76, WHITE, P(t, W_(41, "three") - 0.2, W_(41, "three") + 0.8))
        label(ctx, "TYPICAL INDIAN BREED", 560, 900, P(t, W_(41, "Indian") - 0.3, W_(41, "Indian")), 26, DESI2, 2)
        # crossbred
        cq = P(t, t42 - 0.3, t42 + 0.2) * (1 - P(t, t44 - 0.4, t44))
        if cq > 0:
            bovine(ctx, 1220, 820, 280, cq, t, "cross")
            f2 = (9.05 / 10) * P(t, W_(42, "nine") - 0.6, W_(42, "nine") + 0.5, eio)
            bucket(ctx, 1560, 860, 260, f2, cq, t)
            odo(ctx, "9 KG", 1560, 500, 76, AMBER2, P(t, W_(42, "nine") - 0.2, W_(42, "nine") + 0.8), cq)
            label(ctx, "CROSSBRED OR FOREIGN BREED", 1380, 900, cq, 26, WHITE, 2)
        # line 43: less than in advanced dairy countries
        lq = P(t, W_(43, "advanced") - 0.4, W_(43, "advanced")) * (1 - P(t, t44 - 0.4, t44))
        if lq > 0:
            bucket(ctx, 720, 860, 330, 0.0, lq, t, ghost=True, col=GREEN)
            chip(ctx, "LESS THAN COWS IN ADVANCED DAIRY COUNTRIES", 720, 375, lq, col=GREEN, size=24, fill=0.9, tcol=INK)
        # line 44: feed, health care, breeding raise the milk from each animal
        for k, (lab, w_) in enumerate((("FEED", "feed"), ("HEALTH CARE", "health"), ("BREEDING", "breeding"))):
            q = P(t, W_(44, w_) - 0.3, W_(44, w_) + 0.1, eback) * (1 - P(t, t45 - 0.4, t45))
            if q <= 0: continue
            x = 1180 + k * 230; y = 560
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 100, y - 110, 200, 220, 1.0, r=20, accent=GREEN)
            if k == 0: grass(ctx, x, y + 50, 120, 1.0, t)
            elif k == 1: icon(ctx, "health", x, y - 10, 80, GREEN, 1.0)
            else:
                bovine(ctx, x - 20, y + 40, 90, 1.0, t, "desi"); bovine(ctx, x + 30, y + 50, 60, 1.0, t, "desi")
            font(ctx, 22, "Black"); text(ctx, lab, x, y + 92, A_(WHITE, 1), align="center", spacing=2)
            ctx.restore()
        ex = P(t, W_(44, "raise") - 0.3, W_(44, "raise")) * (1 - P(t, t45 - 0.4, t45))
        if ex > 0:
            arrow(ctx, 1080, 560, 880, 620, ex, GREEN, 6, 18, curve=0.2)
            chip(ctx, "MORE MILK FROM EACH ANIMAL", 960, 300, ex, col=GREEN, size=30, fill=0.9, tcol=INK)
            label(ctx, "NO NEED FOR MORE ANIMALS", 1400, 760, P(t, W_(44, "without") - 0.3, W_(44, "without")) * ex, 26, GREEN, 2)
        ungroup(ctx, ba)
    # line 45: land, water, fodder are limited
    la = P(t, t45 - 0.3, t45 + 0.2)
    if la > 0:
        for k, (lab, w_) in enumerate((("LAND", "land"), ("WATER", "water"), ("FODDER", "fodder"))):
            q = P(t, W_(45, w_) - 0.3, W_(45, w_) + 0.1, eback)
            if q <= 0: continue
            x = 1180 + k * 230; y = 560
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 100, y - 110, 200, 220, la, r=20, accent=CORAL)
            if k == 0: field_patch(ctx, x, y + 40, 70, la)
            elif k == 1: water_drop(ctx, x, y - 10, 90, la)
            else: grass(ctx, x, y + 50, 120, la, t)
            font(ctx, 22, "Black"); text(ctx, lab, x, y + 92, A_(WHITE, la), align="center", spacing=2)
            ctx.restore()
        stamp(ctx, "LIMITED", 1410, 760, t, W_(45, "limited") - 0.1, 64, CORAL, -0.06)
    ctx.restore()
    example_tag(ctx, P(t, W_(44, "raise") - 0.3, W_(44, "raise")) * (1 - P(t, t45 - 0.4, t45)), y=240)
    src_tag(ctx, SRC_B, P(t, t41 - 0.3, t41) * (1 - P(t, t43 - 0.3, t43)))
    src_tag(ctx, SRC_Y, P(t, t43, t43 + 0.3) * (1 - P(t, t44 - 0.3, t44)))
ev(L(40) - 0.2, "whoosh", 0.3)
for _k in range(0, 18, 3): ev(L(40) - 0.2 + _k * 0.05, "pop", 0.22)
ev(W_(40, "large"), "moo", 0.4); ev(W_(40, "each") - 0.3, "glug", 0.3); ev(W_(40, "each"), "error", 0.25)
ev(L(41) - 0.3, "whoosh", 0.3); ev(W_(41, "three") - 0.5, "milkfill", 0.35); ev(W_(41, "three") - 0.2, "tick", 0.35)
ev(L(42) - 0.3, "moo", 0.3); ev(W_(42, "nine") - 0.6, "milkfill", 0.4); ev(W_(42, "nine") - 0.2, "tick", 0.35)
ev(W_(43, "advanced") - 0.4, "pop", 0.35)
for _w in ("feed", "health", "breeding"): ev(W_(44, _w) - 0.3, "pop", 0.35)
ev(W_(44, "raise") - 0.3, "milkfill", 0.35); ev(W_(44, "raise"), "chime", 0.3)
for _w in ("land", "water", "fodder"): ev(W_(45, _w) - 0.3, "pop", 0.35)
ev(W_(45, "limited") - 0.1, "stamp", 0.5)

# =========================================================== I  recap (46-49)
def scene_recap(ctx, t):
    t46, t47 = L(46), L(47)
    ctx.save(); cam(ctx, t, [(t46 - 0.4, 1.04, 960, 560), (t47, 1.0, 960, 540), (LE(49) + 0.6, 1.02, 960, 540)], wob=0.3)
    room(ctx, floor=False)
    headline(ctx, "Let us put it together", 300, t, t46 - 0.2, 60, WHITE, hi={4}, a=1 - P(t, t47 - 0.3, t47))
    cards = (("SHORT OF MILK", "Small farmers could not reach the market", 47),
             ("SMALL CANS, ONE BIG TANK", "Cooperatives and Operation Flood linked villages to cities", 48),
             ("ABOUT A QUARTER OF THE WORLD'S MILK", "But each animal still gives less", 49))
    for k, (big, small, ln) in enumerate(cards):
        q = P(t, L(ln) - 0.3, L(ln) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 570
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 250, y - 290, 500, 590, 1.0, r=26, accent=AMBER)
        if k == 0:
            milk_glass(ctx, x, y + 80, 260, 107 / GLASS_G, 1.0, t)
        elif k == 1:
            for j in range(3): milk_can(ctx, x - 160 + j * 60, y + 80, 76, 1.0)
            chill_tank(ctx, x + 100, y + 90, 140, 280, 0.8, 1.0, t, label=None)
        else:
            world_jug(ctx, x - 70, y + 80, 300, 1.0, 0.25, 1.0, t)
            bucket(ctx, x + 150, y + 80, 90, 0.39, 1.0, t)
        font(ctx, 28, "Black"); lines_in(ctx, big, x, y + 150, 440, 34, A_(AMBER2, 1))
        font(ctx, 24, "Bold"); lines_in(ctx, small, x, y + 222, 420, 30, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
ev(L(46) - 0.3, "riser", 0.35)
for _l in (47, 48, 49): ev(L(_l) - 0.3, "pop", 0.5)

# =========================================================== J  take-away (50-51)
def scene_take(ctx, t):
    t50, t51 = L(50), L(51)
    ha = P(t, t50 - 0.1, t50 + 0.3) * (1 - P(t, t51 - 0.4, t51))
    if ha > 0:
        ctx.save(); cam(ctx, t, [(t50 - 0.5, 1.0, 960, 540), (t51, 1.02, 960, 540)], wob=0.4)
        room(ctx, floor=False)
        headline(ctx, "One thing to take with you", 540, t, t50, 84, WHITE, hi={1}, a=ha); ctx.restore()
    pa = P(t, t51 - 0.2, t51 + 0.4)
    if pa > 0:
        group(ctx)
        dawn_sky(ctx, 1.0, 1.0, 700)
        ctx.save(); cam(ctx, t, [(t51 - 0.2, 1.1, 900, 600), (W_(51, "joined"), 0.95, 960, 560), (W_(51, "next"), 1.0, 1100, 560), (LE(51) + 1.0, 1.04, 1150, 560)], wob=0.3)
        lane_world(ctx, t, 1.0, -800, 2800)
        # giants: a tall silo outline
        gq = P(t, W_(51, "giants") - 0.3, W_(51, "giants") + 0.2) * (1 - P(t, W_(51, "next") - 0.6, W_(51, "next")))
        if gq > 0:
            ctx.set_source_rgba(1, 1, 1, 0.8 * gq); ctx.set_line_width(4); ctx.set_dash([16, 12])
            ctx.new_path(); rrect(ctx, 1080, 330, 220, 520, 60); ctx.stroke(); ctx.set_dash([])
            label(ctx, "GIANTS", 1190, 310, gq, 30, WHITE, 3)
        jq = P(t, W_(51, "joined") - 0.6, W_(51, "joined") + 0.4, eio)
        th = mix(300, 520, jq)
        chill_tank(ctx, 820, GY, mix(180, 240, jq), th, 0.4 + 0.5 * jq, 1.0, t, label=None)
        for k in range(7):
            x = 160 + k * 70
            farmer(ctx, x, GY, 40, 1.0, t + k, can=True, female=(k % 3 == 1))
            u = ((t - t51) * 0.7 + k / 7) % 1
            if t > t51 + 0.2:
                milk_can(ctx, mix(x + 20, 820, u), mix(800, GY - th - 10, u) - 140 * math.sin(math.pi * u), 34, 1 - abs(u - 0.5) * 1.2)
        nq = P(t, W_(51, "next") - 0.3, W_(51, "next") + 0.3)
        if nq > 0:
            bovine(ctx, 1560, GY, 230, nq, t, "desi")
            bucket(ctx, 1800, GY, 180, 0.39 + 0.35 * P(t, W_(51, "productive") - 0.6, LE(51) + 0.6, eio), nq, t)
        ctx.restore()
        chip(ctx, "MANY SMALL PRODUCERS, JOINED TOGETHER", 700, 235, P(t, W_(51, "joined") - 0.3, W_(51, "joined")), col=AMBER, size=34, fill=0.9, tcol=INK)
        chip(ctx, "NEXT: MORE MILK FROM EACH ONE", 1300, 370, P(t, W_(51, "next") - 0.3, W_(51, "next")), col=WHITE, size=34, fill=0.9, tcol=INK)
        ungroup(ctx, pa)
ev(L(50) - 0.3, "riser", 0.4); ev(L(51) - 0.1, "dawnbirds", 0.4); ev(W_(51, "giants") - 0.3, "draw", 0.3); ev(W_(51, "joined") - 0.3, "chime", 0.45)
ev(W_(51, "joined") + 0.2, "glug", 0.3); ev(W_(51, "next") - 0.3, "pop", 0.4); ev(W_(51, "productive") - 0.5, "milkfill", 0.35)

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
    font(ctx, 24, "Medium"); text(ctx, "Data: PIB (2022 to 2026) and DAHD Basic Animal Husbandry Statistics 2025. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(51) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(51) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(5) - 0.6, scene_lane, "milk", 1.1), (L(11) - 0.3, scene_q, "cut", 0.18), (L(13) - 0.6, scene_short, "milk", 1.1),
    (L(21) - 0.6, scene_coop, "milk", 1.1), (L(28) - 0.4, scene_flood, "focus", 0.6), (L(32) - 0.4, scene_growth, "wipe", 0.55),
    (L(39) - 0.6, scene_back, "milk", 1.1), (L(46) - 0.4, scene_recap, "zoom", 0.6), (L(50) - 0.5, scene_take, "dip", 0.7),
    (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(5), "A village lane"), (L(11), "Three questions"), (L(13), "Why India was short of milk"),
            (L(21), "How the cans filled the tank"), (L(28), "Operation Flood"), (L(32), "The result"),
            (L(39), "What is holding dairy back"), (L(46), "Recap"), (L(50), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(51) + 0.5, DUR + 1)]
QSPAN = [(L(13), L(21)), (L(21), L(39)), (L(39), L(46))]
QLAB = ("SHORTAGE", "COOPERATIVES", "HOLDING BACK")
TRACK_END = L(46)
TRACK_HIDE = [(L(13) - 0.6, L(14) + 0.2), (L(21) - 0.6, L(22) + 0.1), (L(39) - 0.6, L(40) + 0.1)]
LEAKS = [L(5) - 0.6, L(21) - 0.6, L(32) - 0.4, L(46) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(5) - 0.4, L(5))) + 0.5 * P(t, L(46), L(46) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "hundred"), W_(14, "seventeen"), W_(31, "seventy"), W_(33, "two"), W_(35, "four", 0), W_(36, "crore"), W_(41, "three")]
AUD = dict(drops=[L(2) - 0.4, W_(9, "travel") - 0.5, W_(31, "seventy") - 0.5, W_(33, "two") - 0.5, W_(35, "four", 0) - 0.5, W_(42, "nine") - 0.5],
           progB=[(L(13), L(21)), (L(39), L(46))], progC=L(46), intro=L(5),
           beat=[(L(8), L(11) - 0.4), (L(22), L(28) - 0.4), (L(32) + 0.3, L(39) - 0.4), (L(47), L(50) - 0.4)],
           bass0=L(5) + 0.4, take=L(50),
           arp=[(L(5) + 0.4, L(8) - 0.4), (L(28), L(32) - 0.4), (LE(51) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(47) + 0.2], outro=LE(51) + 0.9)
