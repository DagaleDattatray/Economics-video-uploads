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
from obj7 import light_leak, figure, day_ring
from obj18 import SCy
from obj23 import *
from obj20 import price_tag
from obj11 import truck
from fx3 import country_shape

SRC_PM = "Source: Prime Minister's Office, PMGKAY (pmindia.gov.in)"
SRC_PRS = "Source: PRS Legislative Research, budget analysis 2026-27 (secondary)"
SRC_MSP = "Source: All India Radio News, Cabinet MSP decision, 2026-27"
SRC_NFSA = "Source: National Food Security Act, 2013"
GREY = hexc("9AA4B5"); WALL = hexc("3A2A22"); EARTH = hexc("2B2119")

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
def unit_grid(ctx, x, y, cell, n_hi, p, col_lo, col_hi, a=1.0, gap=6):
    """10 x 10 squares (rupees or units, not people); n_hi squares coloured, filling in order"""
    if a <= 0: return
    for k in range(100):
        r, c = divmod(k, 10)
        q = clamp((p * 120 - k) / 20)
        if q <= 0: continue
        col = col_hi if k < n_hi else col_lo
        sz = cell * mix(0.4, 1.0, eo3(q))
        cx_ = x + c * (cell + gap) + cell / 2; cy_ = y + r * (cell + gap) + cell / 2
        ctx.set_source_rgba(*col[:3], a * q); rrect(ctx, cx_ - sz / 2, cy_ - sz / 2, sz, sz, cell * 0.18); ctx.fill()
def people_grid(ctx, x0, y0, cols, rows, gap_x, gap_y, s, n_lit, p_lit, a=1.0, col_on=AMBER, col_off=SLATE, p_in=1.0):
    """rows of little people; the first n_lit light up as p_lit goes 0..1"""
    n = cols * rows
    for k in range(n):
        r_, c_ = divmod(k, cols)
        q = clamp(p_in * n * 1.2 - k)
        if q <= 0: continue
        lit = clamp(p_lit * n_lit * 1.3 - k) if k < n_lit else 0.0
        figure(ctx, x0 + c_ * gap_x, y0 + r_ * gap_y, s, mixc(col_off, col_on, lit), a * q)
def courtyard(ctx, a=1.0):
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgba(0, *mixc(WALL, NAVY0, 0.5)[:3], a); g.add_color_stop_rgba(1, *WALL[:3], a)
    ctx.set_source(g); ctx.rectangle(-300, 120, W + 600, 790); ctx.fill()
    ctx.set_source_rgba(*mixc(WALL, WHITE, 0.08)[:3], a); ctx.set_line_width(2)
    for y in range(190, 900, 70):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y + 6); ctx.stroke()
    ground(ctx, 905, a, EARTH)
def icon_drought(ctx, cx, cy, s, a):
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(cx, cy - s * 0.25, s * 0.22, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("8A6A45")[:3], a); ctx.rectangle(cx - s * 0.5, cy + s * 0.15, s, s * 0.22); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.set_line_width(3)
    ctx.move_to(cx - s * 0.3, cy + s * 0.15); ctx.line_to(cx - s * 0.2, cy + s * 0.27); ctx.line_to(cx - s * 0.28, cy + s * 0.37); ctx.stroke()
    ctx.move_to(cx + s * 0.2, cy + s * 0.15); ctx.line_to(cx + s * 0.28, cy + s * 0.25); ctx.line_to(cx + s * 0.18, cy + s * 0.37); ctx.stroke()
def icon_flood(ctx, cx, cy, s, a, t=0.0):
    ctx.set_source_rgba(*BLUE[:3], a); ctx.set_line_width(s * 0.07)
    for k in range(3):
        y = cy + k * s * 0.17
        ctx.move_to(cx - s * 0.48, y)
        for j in range(1, 9): ctx.line_to(cx - s * 0.48 + j * s * 0.12, y + s * 0.05 * math.sin(j * 1.6 + t * 4))
        ctx.stroke()
    ctx.set_source_rgba(*GREY[:3], a); ctx.arc(cx, cy - s * 0.3, s * 0.22, 0, 6.283); ctx.fill()
    ctx.arc(cx - s * 0.2, cy - s * 0.24, s * 0.16, 0, 6.283); ctx.fill(); ctx.arc(cx + s * 0.2, cy - s * 0.24, s * 0.16, 0, 6.283); ctx.fill()
def icon_virus(ctx, cx, cy, s, a, t=0.0):
    ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(s * 0.05)
    for k in range(10):
        an = k * 0.628 + t * 0.4
        ctx.move_to(cx + math.cos(an) * s * 0.25, cy + math.sin(an) * s * 0.25); ctx.line_to(cx + math.cos(an) * s * 0.42, cy + math.sin(an) * s * 0.42); ctx.stroke()
        ctx.arc(cx + math.cos(an) * s * 0.44, cy + math.sin(an) * s * 0.44, s * 0.05, 0, 6.283); ctx.fill()
    ctx.arc(cx, cy, s * 0.27, 0, 6.283); ctx.fill()
def shield(ctx, cx, cy, s, a, col=GREEN):
    if a <= 0: return
    ctx.move_to(cx, cy - s * 0.6); ctx.curve_to(cx + s * 0.35, cy - s * 0.45, cx + s * 0.5, cy - s * 0.5, cx + s * 0.5, cy - s * 0.5)
    ctx.curve_to(cx + s * 0.5, cy + s * 0.1, cx + s * 0.3, cy + s * 0.45, cx, cy + s * 0.62)
    ctx.curve_to(cx - s * 0.3, cy + s * 0.45, cx - s * 0.5, cy + s * 0.1, cx - s * 0.5, cy - s * 0.5)
    ctx.curve_to(cx - s * 0.5, cy - s * 0.5, cx - s * 0.35, cy - s * 0.45, cx, cy - s * 0.6); ctx.close_path()
    ctx.set_source_rgba(*col[:3], 0.18 * a); ctx.fill_preserve(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(8); ctx.stroke()
def rupee_big(ctx, s, x, y, size, col, a=1.0, align="center"):
    font(ctx, size, "Black"); rtext(ctx, s, x, y, A_(col, a), align=align)

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 600), (t1, 1.0, 960, 560), (t2, 1.0, 960, 540), (t2 + 1.4, 1.04, 960, 520), (t3, 1.0, 960, 540)], wob=0.4)
    a = 1 - P(t, t2 - 0.4, t2)
    if a > 0:
        group(ctx)
        # stream of grain into a row of open sacks
        for k in range(5):
            x = 360 + k * 300
            q = P(t, 0.3 + k * 0.12, 0.8 + k * 0.12, eback)
            jute_sack(ctx, x, 940, 210 * clamp(q, 0, 1.1), clamp(q * 2) * (1 - 0.7 * P(t, t1 - 0.3, t1 + 0.3)), label="5 KG" if q > 0.5 else None, lsize=34)
            grain_stream(ctx, x, 560, 760, 26, P(t, 0.5 + k * 0.12, 0.9 + k * 0.12) * (1 - P(t, t1 - 0.6, t1)), t + k, GRAIN, seed=40 + k)
        fo = 1 - P(t, t1 - 0.4, t1)
        odo(ctx, "81", 960, 400, 200, AMBER2, P(t, W_(0, "eighty") - 0.4, W_(0, "eighty") + 0.5), fo)
        label(ctx, "CRORE PEOPLE", 960, 470, P(t, W_(0, "crore") - 0.3, W_(0, "crore")) * fo, 36, WHITE, 4)
        chip(ctx, "FREE GRAIN, EVERY MONTH", 960, 240, P(t, W_(0, "free") - 0.3, W_(0, "free") + 0.2) * fo, size=28)
        # two out of three
        pa = P(t, t1 - 0.3, t1 + 0.3)
        if pa > 0:
            dim(ctx, pa * 0.9)
            for k in range(3):
                lit = P(t, W_(1, "two") + k * 0.2 - 0.2, W_(1, "two") + k * 0.2 + 0.2) if k < 2 else 0
                figure(ctx, 700 + k * 260, 880, 150, mixc(SLATE, AMBER, lit), pa)
            label(ctx, "ABOUT 2 OUT OF EVERY 3 INDIANS", 960, 380, pa * P(t, W_(1, "three") - 0.3, W_(1, "three")), 44, WHITE, 2)
        ungroup(ctx, a)
    # budget
    ba = P(t, t2 - 0.3, t2 + 0.3)
    if ba > 0:
        ground(ctx, 880, ba)
        for j in range(4):
            for k in range(6 - j):
                q = P(t, t2 + 0.1 + (j * 6 + k) * 0.06, t2 + 0.4 + (j * 6 + k) * 0.06, eback)
                jute_sack(ctx, 640 + k * 130 + j * 65, 880 - j * 120, 120 * clamp(q, 0, 1.1), ba * clamp(q * 2), label="₹" if q > 0.6 else None, lsize=44)
        chip(ctx, "2026-27 BUDGET, ONE SCHEME", 960, 200, ba, size=28)
        font(ctx, 150, "Black")
        rp = P(t, W_(2, "two") - 0.4, W_(2, "thousand") + 0.4)
        if rp > 0:
            rupee_big(ctx, "₹", 640, 380, 150, AMBER2, ba * clamp(rp * 3))
            odo(ctx, "2.27", 980, 380, 150, AMBER2, rp, ba)
            label(ctx, "LAKH CRORE", 1440, 360, ba * P(t, W_(2, "lakh") - 0.2, W_(2, "lakh") + 0.2), 44, WHITE, 2)
            label(ctx, "RUPEES", 1440, 410, ba * P(t, W_(2, "rupees") - 0.3, W_(2, "rupees")), 30, MUTED, 4)
    ctx.restore()
    if t > t3 - 0.3:
        b = P(t, t3 - 0.3, t3)
        dim(ctx, b); bubble(ctx, 110, 470, 1700, 150, b)
        headline(ctx, "So where does all this grain come from, and who pays for it?", 555, t, t3 - 0.1, 48, WHITE, hi={7, 11}, a=b)
    src_tag(ctx, SRC_PM, P(t, 0.4, 1.0) * (1 - P(t, t2 - 0.4, t2)))
    src_tag(ctx, SRC_PRS, P(t, t2, t2 + 0.4) * (1 - P(t, t3 - 0.4, t3)))
ev(0.1, "riser", 0.3)
for _k in range(5): ev(0.35 + _k * 0.12, "sackdrop", 0.25)
ev(0.5, "pour", 0.35); ev(W_(0, "eighty") - 0.4, "tick", 0.4); ev(L(1) - 0.2, "whoosh", 0.35)
ev(W_(1, "two") - 0.2, "pop", 0.4); ev(W_(1, "two"), "pop", 0.4); ev(L(2) - 0.2, "whoosh", 0.4); ev(L(2) + 0.2, "stack", 0.4)
ev(W_(2, "two") - 0.4, "tick", 0.4); ev(W_(2, "lakh") - 0.2, "impact", 0.6); SHAKE.append((W_(2, "lakh") - 0.15, 0.5)); ev(L(3) - 0.3, "swish", 0.4)

# =========================================================== B  the clay kothi (4-7)
def scene_kothi(ctx, t):
    t4, t5, t6, t7 = L(4), L(5), L(6), L(7)
    zoom_out = P(t, t7 - 0.2, t7 + 1.2, eio)
    ctx.save(); cam(ctx, t, [(t4 - 0.5, 1.12, 860, 520), (t5, 1.05, 860, 520), (t6, 1.08, 980, 640), (t7 - 0.2, 1.05, 940, 560), (t7 + 1.2, 0.92, 960, 560)], wob=0.4)
    courtyard(ctx, 1.0)
    kx, kb, kw, kh = 820, 905, 330, 580
    # fill: rises during the pour, then drains a little through the year
    fill = mix(0.12, 0.88, P(t, t5 + 0.2, LE(5), eio)) - 0.25 * P(t, W_(6, "let") , LE(6) + 0.5)
    plug = P(t, W_(6, "let") - 0.3, W_(6, "let") + 0.2) * (1 - P(t, t7 + 1.0, t7 + 1.4))
    # pouring sack above
    sa = P(t, t5 - 0.4, t5) * (1 - P(t, LE(5) - 0.2, LE(5) + 0.3))
    if sa > 0:
        jute_sack(ctx, kx - 40, kb - kh - 90, 200, sa, label="GRAIN", tip=mix(0, 2.2, P(t, t5 - 0.4, t5 + 0.3, eio)))
        grain_stream(ctx, kx, kb - kh - 140, kb - kh - 10, 34, sa * P(t, t5, t5 + 0.3), t, GRAIN, seed=8)
    mouth = kothi(ctx, kx, kb, kw, kh, 1.0, fill, t, cut=1.0, plug=plug, label=None, glow_a=zoom_out)
    # trickle into a bowl through the year
    ta = plug * P(t, W_(6, "let"), W_(6, "let") + 0.3)
    if ta > 0:
        grain_stream(ctx, mouth[0] + 14, mouth[1] + 6, kb + 6, 12, ta, t, GRAIN, seed=9)
    bowl(ctx, mouth[0] + 18, kb + 10, 120, P(t, W_(6, "let") - 0.4, W_(6, "let")), P(t, W_(6, "let"), LE(6)))
    # labels
    label(ctx, "A CLAY KOTHI", 1420, 300, P(t, W_(4, "kothi") - 0.3, W_(4, "kothi")) * (1 - P(t, t7 - 0.3, t7)), 36, AMBER2, 4)
    label(ctx, "AFTER THE HARVEST: IN FROM THE TOP", 1420, 380, win(t, W_(5, "poured"), t6, 0.3, 0.3), 28, WHITE, 2)
    da = P(t, W_(6, "little") - 0.3, W_(6, "little"))
    if da > 0:
        day_ring(ctx, 1460, 560, 110, P(t, W_(6, "little"), LE(6) + 0.3), AMBER, da * (1 - P(t, t7 - 0.3, t7)), lw=30, label=None, hand=True)
        label(ctx, "A LITTLE AT A TIME, ALL YEAR", 1460, 760, da * (1 - P(t, t7 - 0.3, t7)), 28, WHITE, 2)
    # India's food system
    ia = P(t, t7 - 0.2, t7 + 0.4)
    if ia > 0:
        label(ctx, "INDIA'S FOOD SYSTEM", kx, kb - kh - 70, ia, 40, AMBER2, 4)
        arrow(ctx, 300, 470, kx - 60, kb - kh + 10, P(t, t7 + 0.3, t7 + 0.9), AMBER, lw=8, head=22, curve=-0.25)
        label(ctx, "IN: GRAIN FROM FARMERS", 160, 530, P(t, t7 + 0.5, t7 + 0.9), 28, WHITE, 2, align="left")
        arrow(ctx, mouth[0] + 40, mouth[1], 1400, 880, P(t, t7 + 0.6, t7 + 1.2), GREEN, lw=8, head=22, curve=0.2)
        label(ctx, "OUT: GRAIN TO FAMILIES", 1420, 830, P(t, t7 + 0.8, t7 + 1.2), 28, WHITE, 2, align="left")
    ctx.restore()
    example_tag(ctx, P(t, t4, t4 + 0.4) * (1 - P(t, t7 - 0.3, t7)))
ev(L(4) - 0.1, "clay", 0.5); ev(L(5) - 0.3, "sackdrop", 0.3); ev(L(5), "pour", 0.55); ev(L(5) + 1.4, "pour", 0.4)
ev(W_(6, "let") - 0.3, "pop", 0.4); ev(W_(6, "let"), "sand", 0.35); ev(W_(6, "little"), "clocktick", 0.3)
ev(L(7) - 0.2, "riser", 0.35); ev(L(7) + 0.3, "whoosh", 0.3); ev(L(7) + 0.6, "whoosh", 0.3)

# =========================================================== C  three questions (8-9)
def scene_q(ctx, t):
    t8, t9, t10 = L(8), L(9), L(10)
    ctx.save(); cam(ctx, t, [(t8 - 0.3, 1.04, 960, 540), (t10, 1.0, 960, 540)], wob=0.3)
    headline(ctx, "Three questions", 250, t, t8 - 0.35, 60, WHITE, hi={0})
    for k, (lab, w_) in enumerate((("HOW DOES GRAIN GO IN?", "in"), ("HOW DOES IT COME OUT?", "out"), ("WHAT DOES IT COST TO KEEP IT FULL?", "cost"))):
        q = P(t, W_(9, w_) - 0.3, W_(9, w_) + 0.3, eback)
        if q <= 0: continue
        x = 400 + k * 560; y = 610
        ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 240, y - 250, 480, 480, 1.0, r=26, accent=AMBER)
        font(ctx, 22, "Black"); text(ctx, f"{k + 1}", x - 200, y - 200, A_(AMBER2, 1))
        if k == 0:
            kothi(ctx, x, y + 90, 120, 230, 1.0, 0.5, t, cut=1.0)
            grain_stream(ctx, x, y - 220, y - 140, 18, 1.0, t, GRAIN, seed=12)
        elif k == 1:
            m = kothi(ctx, x - 40, y + 90, 120, 230, 1.0, 0.5, t, cut=1.0, plug=1.0)
            grain_stream(ctx, m[0] + 10, m[1], y + 92, 10, 1.0, t, GRAIN, seed=13)
            bowl(ctx, m[0] + 14, y + 96, 80, 1.0, 0.8)
        else:
            kothi(ctx, x - 60, y + 90, 120, 230, 1.0, 1.0, t, cut=1.0)
            for j in range(6):
                ctx.set_source_rgba(*AMBER[:3], 1.0); ctx.save(); ctx.translate(x + 90, y + 80 - j * 16); ctx.scale(1, 0.35)
                ctx.arc(0, 0, 44, 0, 6.283); ctx.restore(); ctx.fill()
                ctx.set_source_rgba(*mixc(AMBER, INK, 0.3)[:3], 1.0); ctx.rectangle(x + 46, y + 80 - j * 16, 88, 6); ctx.fill()
            rupee_big(ctx, "₹", x + 90, y - 30, 60, AMBER2)
        font(ctx, 26, "Black"); lines_in(ctx, lab, x, y + 160, 420, 34, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _w in ("in", "out", "cost"): ev(W_(9, _w) - 0.3, "pop", 0.5)

# =========================================================== D  grain goes in: MSP (10-15)
def scene_msp(ctx, t):
    t10, t11, t12, t13, t14, t15, t16 = (L(i) for i in range(10, 17))
    ctx.save(); cam(ctx, t, [(t10 - 0.4, 1.0, 960, 540), (t11, 1.18, 960, 620), (t13, 1.2, 1040, 610), (t14 - 0.4, 1.2, 1040, 610), (t14, 1.0, 960, 560), (t15, 1.0, 960, 540)], wob=0.4)
    q_heading(ctx, t, t10, t11 - 0.1, 1, "How grain goes in")
    a1 = P(t, t11 - 0.3, t11 + 0.3) * (1 - P(t, t14 - 0.4, t14))
    if a1 > 0:
        group(ctx)
        ground(ctx, 880, 1.0)
        # farmer with a sack walks to a government counter
        wx = mix(260, 560, P(t, t11, t11 + 1.6, eio))
        figure(ctx, wx, 880, 95, hexc("6FA8DC"), 1.0, bob=4 * abs(math.sin(t * 6)) * (1 - P(t, t11 + 1.6, t11 + 1.8)))
        jute_sack(ctx, wx + 90, 880, 120, 1.0, label="WHEAT", lsize=22)
        jute_sack(ctx, wx + 190, 880, 120, P(t, t11 + 0.4, t11 + 0.8), label="RICE", lsize=22)
        ctx.set_source_rgba(*hexc("2F8F5B")[:3], 1.0); rrect(ctx, 1040, 560, 560, 70, 10); ctx.fill()
        font(ctx, 26, "Black"); text(ctx, "GOVERNMENT PURCHASE CENTRE", 1320, 606, A_(WHITE, 1), align="center", spacing=2)
        ctx.set_source_rgba(*WOOD[:3], 1.0); ctx.rectangle(1060, 760, 520, 120); ctx.fill()
        # price board
        bp_ = P(t, W_(11, "fixed") - 0.3, W_(11, "fixed") + 0.3, eback)
        if bp_ > 0:
            bx, by = 1320, 430
            ctx.save(); ctx.translate(bx, by - 200); ctx.rotate(0.04 * math.sin(t * 1.5)); ctx.translate(-bx, -(by - 200))
            ctx.set_source_rgba(*GREY[:3], 1.0); ctx.set_line_width(4); ctx.move_to(bx - 140, by - 200); ctx.line_to(bx - 100, by - 110); ctx.stroke(); ctx.move_to(bx + 140, by - 200); ctx.line_to(bx + 100, by - 110); ctx.stroke()
            ctx.translate(bx, by); SCy(ctx, clamp(bp_, 0, 1.1)); ctx.translate(-bx, -by)
            ctx.set_source_rgba(*hexc("10241A")[:3], 1.0); rrect(ctx, bx - 260, by - 120, 520, 240, 16); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], 1.0); ctx.set_line_width(5); rrect(ctx, bx - 260, by - 120, 520, 240, 16); ctx.stroke()
            font(ctx, 24, "Black"); text(ctx, "MINIMUM SUPPORT PRICE", bx, by - 72, A_(AMBER2, P(t, W_(11, "minimum") - 0.3, W_(11, "minimum"))), align="center", spacing=3)
            mp = P(t, W_(13, "two") - 0.4, W_(13, "one") + 0.3)
            if mp > 0:
                rupee_big(ctx, "₹", bx - 160, by + 34, 92, WHITE, clamp(mp * 3))
                odo(ctx, "2,461", bx + 30, by + 34, 92, WHITE, mp)
                font(ctx, 22, "Bold"); text(ctx, "PER QUINTAL  ·  PADDY (GRADE A), 2026-27", bx, by + 90, A_(MUTED, P(t, W_(13, "quintal") - 0.3, W_(13, "quintal"))), align="center", spacing=1)
            else:
                font(ctx, 56, "Black"); text(ctx, "FIXED PRICE", bx, by + 40, A_(WHITE, 1), align="center", spacing=2)
            ctx.restore()
        # announced before sowing
        sw = win(t, W_(12, "before"), t13 - 0.1, 0.3, 0.3)
        if sw > 0:
            chip(ctx, "ANNOUNCED BEFORE SOWING", 560, 500, sw, size=28)
            for k in range(5):
                x = 1120 + k * 100; g_ = P(t, W_(12, "sowing") + k * 0.1, W_(12, "sowing") + 0.4 + k * 0.1)
                ctx.set_source_rgba(*GREEN[:3], sw * g_); ctx.set_line_width(5)
                ctx.move_to(x, 878); ctx.line_to(x, 878 - 40 * g_); ctx.stroke()
                ctx.save(); ctx.translate(x, 878 - 30 * g_); ctx.scale(1, 0.5); ctx.arc(10, 0, 12 * g_, 0, 6.283); ctx.restore(); ctx.fill()
        # quintal sack
        qa = P(t, W_(13, "hundred", 1) - 0.3, W_(13, "hundred", 1) + 0.2) * (1 - P(t, t14 - 0.3, t14))
        if qa > 0:
            jute_sack(ctx, 760, 880, 200, qa, label="100 KG", sub="1 QUINTAL")
        ungroup(ctx, a1)
    # floor
    fa = P(t, t14 - 0.3, t14 + 0.3) * (1 - P(t, t15 - 0.4, t15))
    if fa > 0:
        ax0, ax1, base = 360, 1560, 780
        ctx.set_source_rgba(*SLATE[:3], fa); ctx.rectangle(ax0, base, ax1 - ax0, 4); ctx.fill()
        fy = 600
        ctx.set_source_rgba(*GREEN[:3], 0.25 * fa); ctx.rectangle(ax0, fy, ax1 - ax0, base - fy); ctx.fill()
        ctx.set_source_rgba(*GREEN[:3], fa); ctx.rectangle(ax0, fy - 6, ax1 - ax0, 12); ctx.fill()
        label(ctx, "THE FLOOR: ₹2,461", ax0 + 10, fy + 50, fa, 30, GREEN, 2, align="left")
        # a price that wanders but bounces up off the floor
        pts = []
        for k in range(61):
            u = k / 60; x = mix(ax0, ax1, u)
            y = fy - 120 + 110 * math.sin(u * 9.0) + 40 * math.sin(u * 23)
            pts.append((x, min(y, fy - 8)))
        n = int(61 * P(t, t14 + 0.2, LE(14) - 0.2))
        if n > 1:
            ctx.set_source_rgba(*AMBER2[:3], fa); ctx.set_line_width(6); ctx.move_to(*pts[0])
            for p_ in pts[1:n]: ctx.line_to(*p_)
            ctx.stroke()
            ctx.arc(*pts[n - 1], 12, 0, 6.283); ctx.fill()
        label(ctx, "PRICE A FARMER GETS", ax0 + 10, 330, fa, 26, AMBER2, 2, align="left")
        label(ctx, "FARMERS DO NOT HAVE TO SELL BELOW THE FLOOR", 960, 900, fa * P(t, W_(14, "floor") - 0.3, W_(14, "floor")), 32, WHITE, 2)
        example_tag(ctx, fa)
    # a few states
    ma = P(t, t15 - 0.3, t15 + 0.3)
    if ma > 0:
        country_shape(ctx, "356", 760, 600, 620, hexc("22324F"), ma)
        f = india_frame(760, 600, 620)
        for k, (lon, lat) in enumerate(((75.4, 30.8), (76.2, 29.4), (78.2, 23.6), (81.8, 21.4), (79.2, 18.0), (80.8, 16.3), (84.3, 20.4))):
            x, y = f(lon, lat); g_ = ma * P(t, t15 + 0.3 + k * 0.12, t15 + 0.6 + k * 0.12, eback)
            glow(ctx, x, y, 50, AMBER, 0.4 * g_)
            ctx.set_source_rgba(*AMBER[:3], g_); ctx.arc(x, y, 14 * clamp(g_, 0, 1.2), 0, 6.283); ctx.fill()
        font(ctx, 40, "Black"); lines_in(ctx, "MOST BUYING HAPPENS IN A FEW STATES", 1440, 470, 620, 52, A_(WHITE, ma * P(t, W_(15, "few") - 0.3, W_(15, "few"))))
        font(ctx, 28, "Bold"); lines_in(ctx, "NOT EVERY FARMER SELLS AT THIS PRICE", 1440, 650, 620, 38, A_(AMBER2, ma * P(t, W_(15, "not") - 0.3, W_(15, "not"))))
        chip(ctx, "ILLUSTRATION: DOTS SHOW THE IDEA", 1440, 800, ma, size=20, col=SLATE, tcol=MUTED)
    ctx.restore()
    src_tag(ctx, SRC_MSP, P(t, W_(13, "two") - 0.4, W_(13, "two")) * (1 - P(t, t14 - 0.3, t14)))
ev(L(11) + 0.1, "steps", 0.3); ev(L(11) + 0.5, "sackdrop", 0.35); ev(W_(11, "fixed") - 0.3, "pop", 0.5)
ev(W_(12, "sowing"), "rise", 0.3); ev(W_(13, "two") - 0.4, "tick", 0.45); ev(W_(13, "hundred", 1) - 0.3, "sackdrop", 0.4)
ev(L(14) - 0.2, "whoosh", 0.35); ev(L(14) + 0.3, "draw", 0.35); ev(W_(14, "floor") - 0.2, "thud", 0.4)
ev(L(15) - 0.2, "whoosh", 0.35)
for _k in range(7): ev(L(15) + 0.3 + _k * 0.12, "ping", 0.18)

# =========================================================== E  the central pool (16-18)
def scene_pool(ctx, t):
    t16, t17, t18, t19 = L(16), L(17), L(18), L(19)
    ctx.save(); cam(ctx, t, [(t16 - 0.4, 1.0, 960, 560), (t17 - 0.2, 1.0, 960, 560), (t17 + 0.8, 1.05, 960, 540), (t18, 1.0, 960, 540)], wob=0.4)
    a1 = 1 - P(t, t17 - 0.2, t17 + 0.4)
    if a1 > 0:
        group(ctx)
        ground(ctx, 860, 1.0)
        # road with trucks carrying sacks to godowns
        ctx.set_source_rgba(*hexc("1E2A44")[:3], 1.0); ctx.rectangle(-300, 860, W + 600, 70); ctx.fill()
        for k in range(3):
            x = -200 + ((t - t16) * 260 + k * 520) % 1500
            truck(ctx, x, 920, 120, 1.0, AMBER)
            for j in range(3): jute_sack(ctx, x - 120 + j * 58, 920 - 110, 58, 1.0)
        for k in range(3):
            godown(ctx, 1260 + k * 0 if False else 1000 + k * 300, 860, 260, P(t, t16 + k * 0.2, t16 + 0.4 + k * 0.2), label=None, fill=P(t, t16 + 0.5, t17))
        font(ctx, 30, "Black"); lines_in(ctx, "FOOD CORPORATION OF INDIA AND STATE AGENCIES", 960, 330, 1200, 42, A_(WHITE, P(t, W_(16, "food") - 0.3, W_(16, "food"))))
        label(ctx, "STORED IN GODOWNS ACROSS THE COUNTRY", 960, 440, P(t, W_(16, "godowns") - 0.3, W_(16, "godowns")), 30, AMBER2, 2)
        ungroup(ctx, a1)
    # central pool: one giant kothi
    pa = P(t, t17 - 0.2, t17 + 0.5)
    if pa > 0:
        ground(ctx, 900, pa)
        if t < t18 - 0.2:
            sc = P(t, t17 - 0.2, t17 + 0.7, eback)
            kothi(ctx, 960, 900, 420 * clamp(sc, 0, 1.1), 620 * clamp(sc, 0, 1.1), pa, 0.85, t, cut=1.0, glow_a=1.0)
            label(ctx, "THE CENTRAL POOL", 960, 220, pa * P(t, W_(17, "central") - 0.3, W_(17, "central")), 48, AMBER2, 5)
        else:
            sp = P(t, t18 - 0.2, t18 + 0.5, eio)
            ra = pa
            kothi(ctx, mix(960, 640, sp), 900, mix(420, 340, sp), mix(620, 560, sp), ra, mix(0.85, 0.95, sp), t, cut=1.0, col=RICE, seed=21)
            kothi(ctx, mix(960, 1280, sp), 900, mix(420, 340, sp), mix(620, 560, sp), ra * sp, 0.29 * P(t, W_(18, "wheat") - 0.6, W_(18, "wheat") + 0.4), t, cut=1.0, col=WHEAT, seed=22)
            rp = P(t, W_(18, "three") - 0.4, W_(18, "rice") + 0.2)
            odo(ctx, "382", 640, 230, 96, WHITE, rp, ra)
            label(ctx, "LAKH TONNES OF RICE", 640, 280, ra * rp, 26, MUTED, 2)
            wp = P(t, W_(18, "one") - 0.4, W_(18, "wheat") + 0.2)
            odo(ctx, "118", 1280, 230, 96, WHITE, wp, ra)
            label(ctx, "LAKH TONNES OF WHEAT", 1280, 280, ra * wp, 26, MUTED, 2)
            chip(ctx, "CENTRAL POOL, 1 APRIL 2025", 960, 140, ra * sp, size=24)
    ctx.restore()
    src_tag(ctx, SRC_PRS, P(t, t18 - 0.2, t18 + 0.3) * (1 - P(t, t19 - 0.4, t19)))
ev(L(16) - 0.2, "truck", 0.4); ev(L(16) + 0.3, "shutter", 0.3); ev(L(17) - 0.2, "riser", 0.35); ev(L(17) + 0.2, "clay", 0.6)
SHAKE.append((L(17) + 0.25, 0.4)); ev(L(18) - 0.1, "whoosh", 0.35); ev(W_(18, "three") - 0.4, "tick", 0.4); ev(W_(18, "wheat") - 0.4, "tick", 0.4)
ev(W_(18, "rice") - 0.3, "pour", 0.3)

# =========================================================== F  grain comes out: the law (19-24)
def scene_law(ctx, t):
    t19, t20, t21, t22, t23, t24, t25 = (L(i) for i in range(19, 26))
    ctx.save(); cam(ctx, t, [(t19 - 0.4, 1.0, 960, 540), (t20, 1.0, 960, 560), (t21, 1.02, 960, 540), (t23, 1.0, 960, 560), (t24, 1.03, 980, 560)], wob=0.4)
    q_heading(ctx, t, t19, t20 - 0.1, 2, "How grain comes out")
    pa = P(t, t20 - 0.3, t20 + 0.3) * (1 - P(t, t21 - 0.3, t21))
    if pa > 0:
        people_grid(ctx, 480, 440, 10, 3, 108, 190, 48, 20, P(t, W_(20, "two") - 0.3, W_(20, "three") + 0.3), pa, p_in=P(t, t20 - 0.2, t20 + 0.8))
        label(ctx, "NATIONAL FOOD SECURITY ACT", 960, 220, pa, 40, AMBER2, 3)
        label(ctx, "COVERS UP TO ABOUT 2 OUT OF EVERY 3 PEOPLE", 960, 890, pa * P(t, W_(20, "two") - 0.3, W_(20, "two")), 32, WHITE, 2)
    fa = P(t, t21 - 0.3, t21 + 0.3) * (1 - P(t, t23 - 0.3, t23))
    if fa > 0:
        group(ctx)
        ground(ctx, 860, 1.0)
        jute_sack(ctx, 560, 860, 420, 1.0, label="GRAIN" if t < W_(21, "free") - 0.15 else None, lsize=64)
        tg = 1 - P(t, W_(21, "free") - 0.2, W_(21, "free"))
        if tg > 0: price_tag(ctx, 800, 480, 260, 96, "₹ PRICE", tg, AMBER, INK, 0.15, 40)
        stamp(ctx, "FREE", 560, 620, t, W_(21, "free") - 0.15, 110, GREEN, -0.12)
        chip(ctx, "SINCE JANUARY 2024", 1340, 360, P(t, W_(21, "january") - 0.3, W_(21, "january")), size=30)
        font(ctx, 26, "Bold"); lines_in(ctx, "PRADHAN MANTRI GARIB KALYAN ANNA YOJANA", 1340, 450, 640, 36, A_(WHITE, P(t, W_(21, "pradhan") - 0.3, W_(21, "pradhan"))))
        # five-year bar
        ya = P(t, t22 - 0.3, t22 + 0.3)
        if ya > 0:
            x0, x1, y = 1040, 1660, 720
            ctx.set_source_rgba(*SLATE[:3], ya); rrect(ctx, x0, y - 12, x1 - x0, 24, 12); ctx.fill()
            pp = P(t, t22, LE(22), eio)
            ctx.set_source_rgba(*GREEN[:3], ya); rrect(ctx, x0, y - 12, (x1 - x0) * pp, 24, 12); ctx.fill()
            for k, yr in enumerate(("2024", "2025", "2026", "2027", "2028")):
                x = mix(x0, x1, k / 4); label(ctx, yr, x, y + 56, ya * P(t, t22 + k * 0.25, t22 + 0.3 + k * 0.25), 24, WHITE, 1)
            label(ctx, "DECIDED FOR 5 YEARS, TO DECEMBER 2028", 1350, y - 50, ya * P(t, W_(22, "five") - 0.3, W_(22, "five")), 26, GREEN, 2)
        ungroup(ctx, fa)
    # how much
    ka = P(t, t23 - 0.3, t23 + 0.3)
    if ka > 0:
        ground(ctx, 860, ka)
        # most families: 5 kg per person
        figure(ctx, 480, 860, 120, hexc("6FA8DC"), ka)
        jute_sack(ctx, 700, 860, 230, ka * P(t, W_(23, "five") - 0.3, W_(23, "five")), label="5 KG", lsize=40)
        label(ctx, "MOST FAMILIES", 600, 360, ka, 30, MUTED, 3)
        label(ctx, "5 KG PER PERSON, EVERY MONTH", 600, 420, ka * P(t, W_(23, "person") - 0.3, W_(23, "person")), 30, WHITE, 1)
        # poorest families: 35 kg per family
        ba = ka * P(t, t24 - 0.3, t24 + 0.3)
        if ba > 0:
            for k in range(4): figure(ctx, 1080 + k * 95, 860, 80 + (k < 2) * 28, mixc(SLATE, AMBER, 0.6), ba)
            jute_sack(ctx, 1580, 860, 330, ba * P(t, W_(24, "thirty") - 0.3, W_(24, "thirty")), label="35 KG", lsize=56)
            label(ctx, "POOREST FAMILIES (ANTYODAYA)", 1360, 360, ba, 30, MUTED, 2)
            label(ctx, "35 KG PER FAMILY, EVERY MONTH", 1360, 420, ba * P(t, W_(24, "family") - 0.3, W_(24, "family")), 30, WHITE, 1)
    ctx.restore()
    src_tag(ctx, SRC_NFSA, win(t, t20, t21, 0.3, 0.3)); src_tag(ctx, SRC_PM, win(t, t21, t25, 0.3, 0.4))
ev(L(20) - 0.2, "whoosh", 0.3)
for _k in range(6): ev(L(20) + _k * 0.15, "pop", 0.15)
ev(L(21) - 0.2, "whoosh", 0.35); ev(W_(21, "free") - 0.15, "stamp", 0.7); SHAKE.append((W_(21, "free") - 0.1, 0.4)); ev(W_(21, "january") - 0.3, "pop", 0.35)
ev(L(22), "draw", 0.35); ev(L(23) - 0.2, "whoosh", 0.35); ev(W_(23, "five") - 0.3, "sackdrop", 0.45); ev(L(24) - 0.1, "steps", 0.3); ev(W_(24, "thirty") - 0.3, "sackdrop", 0.55)

# =========================================================== G  the ration shop (25-27)
def scene_shop(ctx, t):
    t25, t26, t27, t28 = L(25), L(26), L(27), L(28)
    ctx.save(); cam(ctx, t, [(t25 - 0.4, 1.08, 960, 600), (t26, 1.0, 960, 560), (t27 - 0.2, 1.0, 960, 560), (t27 + 0.6, 1.0, 960, 540)], wob=0.4)
    a1 = 1 - P(t, t27 - 0.3, t27 + 0.3)
    if a1 > 0:
        group(ctx)
        ground(ctx, 880, 1.0)
        ration_shop(ctx, 1260, 880, 620, 1.0, open_=P(t, t25 - 0.3, t25 + 0.6), t=t)
        ca = P(t, W_(25, "ration", 1) - 0.3, W_(25, "ration", 1) + 0.2) * (1 - P(t, t26 - 0.3, t26))
        ration_card(ctx, 520, 520, 300, ca, rot=-0.08, glow_a=1.0)
        label(ctx, "ALSO CALLED A FAIR PRICE SHOP", 1260, 260, P(t, W_(25, "fair") - 0.3, W_(25, "fair")) * (1 - P(t, t26 - 0.3, t26)), 28, AMBER2, 2)
        # family of four walks to the shop and back
        fa = P(t, t26 - 0.2, t26 + 0.3)
        if fa > 0:
            u = P(t, t26, t26 + 2.2, eio)
            back = P(t, W_(26, "home") - 0.6, W_(26, "home") + 1.2, eio)
            x = mix(mix(160, 560, u), 300, back)
            face = -1 if back > 0 else 1
            for k in range(4):
                figure(ctx, x + k * 90 * face, 880, 95 if k < 2 else 64, hexc("6FA8DC") if k < 2 else AMBER2, fa, female=(k == 1), bob=4 * abs(math.sin(t * 6 + k)) * (u < 1 or 0 < back < 1))
            sk = P(t, W_(26, "twenty") - 0.4, W_(26, "twenty"))
            jute_sack(ctx, x - 120 * face, 880, 190, fa * sk, label="20 KG", lsize=34)
            label(ctx, "4 PEOPLE x 5 KG = 20 KG", 760, 330, fa * P(t, W_(26, "twenty") - 0.3, W_(26, "twenty")), 34, WHITE, 2)
            pt = P(t, W_(26, "paying") - 0.4, W_(26, "paying"), eback)
            if pt > 0:
                ctx.save(); ctx.translate(760, 450); SCy(ctx, clamp(pt, 0, 1.1)); ctx.translate(-760, -450)
                price_tag(ctx, 760, 450, 220, 90, "₹0", fa, GREEN, INK, -0.1, 52)
                ctx.restore()
            example_tag(ctx, fa)
        ungroup(ctx, a1)
    # one card, anywhere
    ma = P(t, t27 - 0.2, t27 + 0.4)
    if ma > 0:
        country_shape(ctx, "356", 760, 600, 640, hexc("22324F"), ma)
        f = india_frame(760, 600, 640)
        xa, ya = f(85.1, 25.6); xb, yb = f(72.9, 19.1)
        for (x, y) in ((xa, ya), (xb, yb)):
            ctx.set_source_rgba(*hexc("2F8F5B")[:3], ma); rrect(ctx, x - 22, y - 16, 44, 32, 6); ctx.fill()
        u = P(t, W_(27, "worker") - 0.2, W_(27, "state") + 0.3, eio)
        cx = mix(xa, xb, u); cy = mix(ya, yb, u) - 120 * math.sin(math.pi * u)
        arrow(ctx, xa, ya - 30, xb, yb - 30, u, AMBER, lw=5, head=18, curve=-0.4, dash=True)
        ration_card(ctx, cx, cy - 60, 140, ma, rot=-0.1 + 0.2 * u, glow_a=1.0)
        font(ctx, 38, "Black"); lines_in(ctx, "ONE RATION CARD, ANY RATION SHOP IN INDIA", 1450, 470, 640, 50, A_(WHITE, ma * P(t, W_(27, "across") - 0.3, W_(27, "across"))))
        font(ctx, 26, "Bold"); lines_in(ctx, "A WORKER WHO MOVES CAN COLLECT GRAIN THERE", 1450, 650, 640, 36, A_(AMBER2, ma * P(t, W_(27, "worker") - 0.3, W_(27, "worker"))))
    ctx.restore()
ev(L(25) - 0.3, "shutter", 0.4); ev(W_(25, "ration", 1) - 0.3, "paper", 0.4); ev(L(26), "steps", 0.4); ev(W_(26, "twenty") - 0.4, "scoop", 0.5)
ev(W_(26, "paying") - 0.4, "ding", 0.45); ev(W_(26, "home") - 0.5, "steps", 0.3); ev(L(27) - 0.2, "whoosh", 0.35); ev(W_(27, "worker") - 0.2, "whoosh", 0.3); ev(W_(27, "state") + 0.2, "pop", 0.4)

# =========================================================== H  what it costs (28-33)
def scene_cost(ctx, t):
    t28, t29, t30, t31, t32, t33, t34 = (L(i) for i in range(28, 35))
    ctx.save(); cam(ctx, t, [(t28 - 0.4, 1.0, 960, 540), (t29, 1.0, 960, 560), (t30, 1.02, 960, 540), (t31, 1.0, 960, 560), (t32, 1.0, 960, 540), (t33, 1.03, 960, 540)], wob=0.4)
    q_heading(ctx, t, t28, t29 - 0.1, 3, "What it costs")
    # buy, move, store
    ba = P(t, t29 - 0.3, t29 + 0.3) * (1 - P(t, t30 - 0.3, t30))
    if ba > 0:
        for k, (lab, w_) in enumerate((("BUY", "buying"), ("MOVE", "moving"), ("STORE", "storing"))):
            q = P(t, W_(29, w_) - 0.3, W_(29, w_) + 0.2, eback)
            if q <= 0: continue
            x = 480 + k * 480; y = 600
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            panel(ctx, x - 200, y - 230, 400, 460, ba, r=24, accent=AMBER)
            if k == 0: jute_sack(ctx, x, y + 80, 200, ba, label="GRAIN", lsize=36)
            elif k == 1:
                truck(ctx, x + 20, y + 60, 110, ba, AMBER)
                for j in range(3): jute_sack(ctx, x - 90 + j * 50, y - 40, 50, ba)
            else: godown(ctx, x, y + 80, 300, ba, label=None, fill=0.9)
            label(ctx, lab, x, y + 180, ba, 40, WHITE, 6)
            rupee_big(ctx, "₹", x + 150, y - 160, 50, AMBER2, ba)
            ctx.restore()
        label(ctx, "EXPENSIVE", 960, 905, ba * P(t, W_(29, "expensive") - 0.3, W_(29, "expensive")), 36, CORAL, 6)
    # cost per kg
    ca = P(t, t30 - 0.3, t30 + 0.3) * (1 - P(t, t31 - 0.3, t31))
    if ca > 0:
        ground(ctx, 860, ca)
        jute_sack(ctx, 600, 860, 260, ca, label="RICE")
        jute_sack(ctx, 1320, 860, 260, ca * P(t, W_(30, "wheat") - 0.4, W_(30, "wheat")), label="WHEAT")
        rp = P(t, W_(30, "forty") - 0.4, W_(30, "forty") + 0.2, eback)
        if rp > 0: price_tag(ctx, 820, 470, 300, 100, "₹40 / KG", ca * clamp(rp * 2), AMBER, INK, -0.1, 44)
        wp = P(t, W_(30, "twenty", 3) - 0.4, W_(30, "twenty", 3) + 0.2, eback)
        if wp > 0: price_tag(ctx, 1540, 470, 330, 100, "₹28.50 / KG", ca * clamp(wp * 2), AMBER, INK, -0.1, 42)
        font(ctx, 28, "Bold"); lines_in(ctx, "FOOD CORPORATION'S COST, 2024-25 (REVISED ESTIMATE)", 960, 260, 1400, 38, A_(WHITE, ca * P(t, t30 + 0.2, t30 + 0.8)))
    # who pays
    wa = P(t, t31 - 0.3, t31 + 0.3) * (1 - P(t, t32 - 0.3, t32))
    if wa > 0:
        x0, x1, y = 300, 1620, 560
        ctx.set_source_rgba(*SLATE[:3], wa); rrect(ctx, x0, y - 50, x1 - x0, 100, 50); ctx.fill()
        pp = P(t, W_(31, "government") - 0.3, W_(31, "cost") + 0.3, eio)
        ctx.set_source_rgba(*AMBER[:3], wa); rrect(ctx, x0, y - 50, (x1 - x0) * pp, 100, 50); ctx.fill()
        label(ctx, "FAMILY PAYS: ₹0", x0, y - 100, wa * P(t, W_(31, "nothing") - 0.3, W_(31, "nothing")), 34, GREEN, 2, align="left")
        label(ctx, "GOVERNMENT PAYS ALMOST ALL OF THE COST", 960, y + 130, wa * pp, 34, AMBER2, 2)
    # budget and 97 of 100
    ga = P(t, t32 - 0.3, t32 + 0.3)
    if ga > 0:
        sh = P(t, t33 - 0.3, t33 + 0.5, eio)
        x = mix(960, 560, sh)
        rp = P(t, W_(32, "two") - 0.4, W_(32, "thousand") + 0.4)
        rupee_big(ctx, "₹", x - 300, 520, mix(150, 110, sh), AMBER2, ga * clamp(rp * 3))
        odo(ctx, "2.27", x + 20, 520, mix(150, 110, sh), AMBER2, rp, ga)
        label(ctx, "LAKH CRORE, 2026-27", x, 600, ga * rp, 34, WHITE, 2)
        label(ctx, "BUDGET FOR FREE GRAIN", x, 380, ga, 30, MUTED, 3)
        if sh > 0:
            unit_grid(ctx, 1080, 300, 44, 97, P(t, t33, W_(33, "hundred") + 0.6), SLATE, AMBER, sh, gap=6)
            label(ctx, "ABOUT 97 OF EVERY ₹100", 1330, 860, sh * P(t, W_(33, "ninety") - 0.3, W_(33, "ninety")), 32, WHITE, 2)
            label(ctx, "IN THE FOOD DEPARTMENT'S BUDGET", 1330, 908, sh * P(t, W_(33, "food") - 0.3, W_(33, "food")), 26, MUTED, 2)
            label(ctx, "EACH SQUARE = ₹1 OF EVERY ₹100", 1330, 280, sh, 20, MUTED, 2)
    ctx.restore()
    src_tag(ctx, SRC_PRS, P(t, t30 - 0.3, t30 + 0.3) * (1 - P(t, t31 - 0.3, t31)) + P(t, t32 - 0.3, t32 + 0.3))
for _w in ("buying", "moving", "storing"): ev(W_(29, _w) - 0.3, "pop", 0.45)
ev(W_(29, "moving") - 0.1, "truck", 0.25); ev(W_(29, "expensive") - 0.2, "impact", 0.5); ev(L(30) - 0.2, "whoosh", 0.35)
ev(W_(30, "forty") - 0.4, "ding", 0.4); ev(W_(30, "twenty", 3) - 0.4, "ding", 0.4); ev(L(31) - 0.2, "whoosh", 0.35); ev(W_(31, "government") - 0.3, "fill", 0.35)
ev(L(32) - 0.2, "whoosh", 0.35); ev(W_(32, "two") - 0.4, "tick", 0.45); ev(W_(32, "lakh") - 0.1, "impact", 0.55); SHAKE.append((W_(32, "lakh"), 0.4)); ev(L(33), "build", 0.3)

# =========================================================== I  the bin is very full (34-39)
def scene_full(ctx, t):
    t34, t35, t36, t37, t38, t39, t40 = (L(i) for i in range(34, 41))
    ctx.save(); cam(ctx, t, [(t34 - 0.4, 1.06, 960, 560), (t35, 1.0, 960, 540), (t36, 1.0, 960, 560), (t37, 1.02, 960, 540), (t38, 1.0, 960, 540), (t39, 1.0, 960, 540)], wob=0.4)
    # overflowing kothi
    ka = 1 - P(t, t35 - 0.3, t35 + 0.2)
    if ka > 0:
        ground(ctx, 900, ka)
        kothi(ctx, 960, 900, 400, 600, ka, mix(0.9, 1.18, P(t, t34, LE(34), eio)), t, cut=1.0, glow_a=0.6)
        bin_pour(ctx, 960, 290, ka * (1 - P(t, LE(34), LE(34) + 0.4)), t, 200)
        grain_heap(ctx, 1240, 905, 260, 60 * P(t, t34 + 0.5, LE(34)), ka)
        label(ctx, "THE BIN IS VERY FULL", 440, 520, ka * P(t, W_(34, "full") - 0.3, W_(34, "full")), 44, AMBER2, 4)
    # stocks vs the level the government aims to keep
    sa = P(t, t35 - 0.3, t35 + 0.3) * (1 - P(t, t36 - 0.3, t36))
    if sa > 0:
        base, unit = 860, 120
        ctx.set_source_rgba(*SLATE[:3], sa); ctx.rectangle(360, base, 1200, 4); ctx.fill()
        for k, (nm, mult, w_, col, sd) in enumerate((("WHEAT", 2, "wheat", WHEAT, 31), ("RICE", 4, "rice", RICE, 32))):
            x = 700 + k * 520
            hp_ = unit * mult * P(t, W_(35, w_) - 0.2, W_(35, w_) + 0.9, eio)
            if hp_ > 1:
                ctx.save(); rrect(ctx, x - 110, base - hp_, 220, hp_, 14); ctx.clip()
                grain_fill(ctx, x - 110, base - hp_, x + 110, base, sa, col, sd, 0.004); ctx.restore()
            # target line
            ctx.set_source_rgba(*WHITE[:3], sa); ctx.set_line_width(4); ctx.set_dash([14, 10])
            ctx.move_to(x - 150, base - unit); ctx.line_to(x + 150, base - unit); ctx.stroke(); ctx.set_dash([])
            label(ctx, nm, x, base + 50, sa, 30, WHITE, 4)
            mp = P(t, W_(35, "two" if k == 0 else "four") - 0.2, W_(35, "two" if k == 0 else "four") + 0.3, eback)
            if mp > 0:
                ctx.save(); ctx.translate(x, base - unit * mult - 50); SCy(ctx, clamp(mp, 0, 1.1)); ctx.translate(-x, -(base - unit * mult - 50))
                label(ctx, f"ABOUT {mult} TIMES", x, base - unit * mult - 40, sa, 34, AMBER2, 2); ctx.restore()
        lv = sa * P(t, W_(35, "level") - 0.3, W_(35, "level"))
        label(ctx, "- - -  LEVEL THE GOVERNMENT", 1400, 860 - 120 - 4, lv, 22, WHITE, 2, align="left")
        label(ctx, "AIMS TO KEEP", 1468, 860 - 120 + 26, lv, 22, WHITE, 2, align="left")
        chip(ctx, "STOCKS, JANUARY 2026", 960, 200, sa, size=26)
    # storing costs, spoilage
    pa = P(t, t36 - 0.3, t36 + 0.3) * (1 - P(t, t37 - 0.3, t37))
    if pa > 0:
        ground(ctx, 860, pa)
        godown(ctx, 760, 860, 560, pa, label=None, fill=1.0)
        for k in range(3): jute_sack(ctx, 1180 + k * 150, 860, 190, pa, label="GRAIN", lsize=30)
        mould(ctx, 1300, 790, 120, pa * P(t, W_(36, "spoil") - 0.3, W_(36, "spoil") + 0.5))
        rat(ctx, mix(1700, 1520, P(t, W_(36, "spoil"), W_(36, "spoil") + 1.0)), 860, 90, pa * P(t, W_(36, "spoil") - 0.2, W_(36, "spoil")), t, face=-1)
        label(ctx, "STORING COSTS MONEY", 760, 330, pa * P(t, W_(36, "costs") - 0.3, W_(36, "costs")), 34, WHITE, 2)
        label(ctx, "GRAIN KEPT TOO LONG CAN SPOIL", 1320, 450, pa * P(t, W_(36, "spoil") - 0.3, W_(36, "spoil")), 30, CORAL, 2)
        rupee_big(ctx, "₹ ₹ ₹", 760, 420, 50, AMBER2, pa * P(t, W_(36, "money") - 0.3, W_(36, "money")))
    # protection
    ra = P(t, t37 - 0.3, t37 + 0.3) * (1 - P(t, t39 - 0.3, t39))
    if ra > 0:
        ground(ctx, 900, ra)
        kothi(ctx, 960, 900, 300, 470, ra, 0.9, t, cut=1.0)
        shield(ctx, 960, 640, 620 * P(t, W_(37, "protects") - 0.3, W_(37, "protects") + 0.3, eback), ra)
        for k, (fn, w_) in enumerate(((icon_drought, "drought"), (icon_flood, "flood"), (icon_virus, "pandemic"))):
            q = ra * P(t, W_(37, w_) - 0.3, W_(37, w_) + 0.1)
            x = 360 + k * 600 if k != 1 else 1560; x = (360, 1560, 360)[k]; y = (420, 420, 760)[k]
            if k == 2: x = 1560
            if q > 0:
                panel(ctx, x - 130, y - 110, 260, 220, q, r=22, accent=CORAL)
                if fn is icon_drought: fn(ctx, x, y - 10, 140, q)
                else: fn(ctx, x, y - 10, 140, q, t)
                label(ctx, ("DROUGHT", "FLOOD", "PANDEMIC")[k], x, y + 90, q, 22, WHITE, 3)
        # 2020
        ya = ra * P(t, t38 - 0.3, t38 + 0.3)
        if ya > 0:
            ctx.set_source_rgba(*INK[:3], 0.7 * ya); rrect(ctx, 210, 640, 340, 200, 20); ctx.fill()
            odo(ctx, "2020", 380, 750, 80, AMBER2, P(t, t38 - 0.3, t38 + 0.4), ya)
            label(ctx, "FREE GRAIN WITHIN WEEKS", 380, 810, ya * P(t, W_(38, "weeks") - 0.3, W_(38, "weeks")), 22, WHITE, 2)
    # market price vs ration
    la = P(t, t39 - 0.3, t39 + 0.3)
    if la > 0:
        x0, x1, base = 360, 1560, 820
        ctx.set_source_rgba(*SLATE[:3], la); ctx.rectangle(x0, base, x1 - x0, 4); ctx.fill()
        n = int(60 * P(t, t39, LE(39) - 0.3))
        pts = [(mix(x0, x1, k / 59), base - 200 - (250 * clamp((k - 30) / 8) if k > 30 else 0) - 20 * math.sin(k * 0.7)) for k in range(60)]
        if n > 1:
            ctx.set_source_rgba(*CORAL[:3], la); ctx.set_line_width(7); ctx.move_to(*pts[0])
            for p_ in pts[1:n]: ctx.line_to(*p_)
            ctx.stroke(); ctx.arc(*pts[n - 1], 12, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*GREEN[:3], la); ctx.move_to(x0, base - 8); ctx.line_to(mix(x0, x1, (n - 1) / 59), base - 8); ctx.stroke()
        label(ctx, "FOOD PRICES IN THE MARKET", x1, 300, la * P(t, W_(39, "prices") - 0.3, W_(39, "prices")), 28, CORAL, 2, align="right")
        label(ctx, "GRAIN ON A RATION CARD: STILL ₹0", x0, base - 30, la * P(t, W_(39, "ration") - 0.3, W_(39, "ration")), 28, GREEN, 2, align="left")
        chip(ctx, "ILLUSTRATION", 960, 200, la, size=20, col=SLATE, tcol=MUTED)
    ctx.restore()
    src_tag(ctx, SRC_PRS, win(t, t35, t36, 0.3, 0.3))
ev(L(34) - 0.2, "pour", 0.5); ev(W_(34, "full") - 0.2, "clay", 0.5); ev(L(35) - 0.2, "whoosh", 0.35)
ev(W_(35, "wheat") - 0.2, "fill", 0.35); ev(W_(35, "rice") - 0.2, "fill", 0.35); ev(W_(35, "four") - 0.2, "impact", 0.55); SHAKE.append((W_(35, "four") - 0.15, 0.4))
ev(L(36) - 0.2, "whoosh", 0.35); ev(W_(36, "spoil") - 0.2, "squeak", 0.4); ev(W_(36, "spoil") + 0.3, "squeak", 0.3)
ev(L(37) - 0.2, "whoosh", 0.35); ev(W_(37, "protects") - 0.2, "chime", 0.45)
for _w in ("drought", "flood", "pandemic"): ev(W_(37, _w) - 0.3, "pop", 0.4)
ev(L(38) - 0.3, "tick", 0.4); ev(W_(38, "weeks") - 0.2, "ding", 0.35); ev(L(39) - 0.2, "whoosh", 0.35); ev(W_(39, "jump"), "rise", 0.4)

# =========================================================== J  recap (40-44)
def scene_recap(ctx, t):
    t40 = L(40)
    RC = [("A GIANT GRAIN BIN", L(41)), ("IN: BOUGHT FROM FARMERS AT THE MINIMUM SUPPORT PRICE", L(42)),
          ("OUT: FREE, THROUGH RATION SHOPS, TO UP TO ABOUT 81 CRORE", L(43)), ("COST: ABOUT ₹2.27 LAKH CRORE A YEAR", L(44))]
    ctx.save(); cam(ctx, t, [(t40 - 0.3, 1.0, 960, 540), (L(44), 1.0, 960, 540), (L(45), 1.02, 960, 540)], wob=0.3)
    font(ctx, 26, "Bold"); text(ctx, "LET US PUT IT TOGETHER", W / 2, 260, A_(AMBER2, P(t, t40 - 0.2, t40 + 0.3)), align="center", spacing=6)
    for i, (big, tk) in enumerate(RC):
        q = P(t, tk - 0.2, tk + 0.4, eback)
        if q <= 0: continue
        x = 960 + (i - 1.5) * 420; y = 600
        ctx.save(); ctx.translate(x, y + (1 - clamp(q)) * 80); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        panel(ctx, x - 190, y - 230, 380, 460, 1.0, r=24, accent=AMBER)
        if i == 0: kothi(ctx, x, y + 40, 130, 240, 1.0, 0.8, t, cut=1.0)
        elif i == 1:
            jute_sack(ctx, x - 50, y + 40, 150, 1.0, label="MSP", lsize=30); arrow(ctx, x + 40, y - 60, x + 140, y + 20, 1.0, AMBER, lw=7, head=18)
        elif i == 2:
            ration_card(ctx, x, y - 80, 200, 1.0, rot=-0.08); price_tag(ctx, x + 40, y + 10, 140, 60, "₹0", 1.0, GREEN, INK, 0.1, 34)
        else:
            for j in range(6):
                ctx.set_source_rgba(*AMBER[:3], 1.0); ctx.save(); ctx.translate(x, y + 30 - j * 18); ctx.scale(1, 0.35)
                ctx.arc(0, 0, 70, 0, 6.283); ctx.restore(); ctx.fill()
                ctx.set_source_rgba(*mixc(AMBER, INK, 0.3)[:3], 1.0); ctx.rectangle(x - 70, y + 30 - j * 18, 140, 7); ctx.fill()
            rupee_big(ctx, "₹", x, y - 110, 70, AMBER2)
        font(ctx, 24, "Black"); lines_in(ctx, big, x, y + 100, 330, 32, A_(WHITE, 1))
        ctx.restore()
    ctx.restore()
for _t in (L(41), L(42), L(43), L(44)): ev(_t - 0.2, "pop", 0.55)

# =========================================================== K  take-away (45-46)
def scene_take(ctx, t):
    t45, t46 = L(45), L(46)
    ctx.save(); cam(ctx, t, [(t45 - 0.5, 1.0, 960, 540), (t46, 1.0, 960, 560), (LE(46) + 1, 1.05, 960, 560)], wob=0.4)
    ha = P(t, t45 - 0.1, t45 + 0.3) * (1 - P(t, t46 - 0.4, t46))
    if ha > 0: headline(ctx, "One thing to take with you", 540, t, t45, 84, WHITE, hi={1}, a=ha)
    pa = P(t, t46 - 0.2, t46 + 0.4)
    if pa > 0:
        font(ctx, 26, "Bold"); text(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 200, A_(AMBER2, pa), align="center", spacing=6)
        font(ctx, 46, "Black"); text(ctx, "FREE FOR THE FAMILY,", 960, 290, A_(WHITE, pa), align="center", spacing=2)
        font(ctx, 46, "Black"); text(ctx, "NOT FOR THE COUNTRY", 960, 350, A_(AMBER2, pa * P(t, W_(46, "not") - 0.3, W_(46, "not"))), align="center", spacing=2)
        ground(ctx, 820, pa)
        jute_sack(ctx, 960, 820, 340, pa, label="1 KG", lsize=72)
        for k, (s, w_) in enumerate((("BOUGHT", "bought"), ("MOVED", "moved"), ("STORED", "stored"))):
            q = P(t, W_(46, w_) - 0.3, W_(46, w_) + 0.2, eback)
            if q <= 0: continue
            x = (480, 1440, 1440)[k]; y = (640, 560, 760)[k]
            if k == 0: y = 660
            ctx.save(); ctx.translate(x, y); SCy(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
            chip(ctx, s, x, y, pa, size=36)
            ctx.restore()
        label(ctx, "EVERY KILOGRAM IS", 960, 425, pa * P(t, W_(46, "bought") - 0.5, W_(46, "bought") - 0.2), 30, MUTED, 4)
        label(ctx, "WITH PUBLIC MONEY", 960, 900, pa * P(t, W_(46, "public") - 0.3, W_(46, "public")), 40, AMBER2, 4)
    ctx.restore()
ev(L(45) - 0.3, "riser", 0.4); ev(L(46) - 0.1, "whoosh", 0.3)
for _w in ("bought", "moved", "stored"): ev(W_(46, _w) - 0.3, "pop", 0.45)
ev(W_(46, "public") - 0.2, "chime", 0.4)

# =========================================================== outro
def scene_outro(ctx, t):
    t0 = LE(46) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Prime Minister's Office, All India Radio News, and PRS budget analysis. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(46) + 0.8, "chime", 0.5)

# =========================================================== edit plan
OUT_T = LE(46) + 0.7
TABLE = [
    (0.0, scene_hook, None, 0),
    (L(4) - 0.6, scene_kothi, "grain", 1.2), (L(8) - 0.3, scene_q, "cut", 0.18), (L(10) - 0.6, scene_msp, "grain", 1.2),
    (L(16) - 0.4, scene_pool, "wipe", 0.55), (L(19) - 0.4, scene_law, "whip", 0.4), (L(25) - 0.4, scene_shop, "wipe", 0.55),
    (L(28) - 0.6, scene_cost, "grain", 1.2), (L(34) - 0.4, scene_full, "zoom", 0.6),
    (L(40) - 0.4, scene_recap, "wipe", 0.55), (L(45) - 0.5, scene_take, "dip", 0.7), (OUT_T - 0.2, scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(4), "The clay grain bin"), (L(8), "Three questions"), (L(10), "How grain goes in"),
            (L(19), "How grain comes out"), (L(28), "What it costs"), (L(40), "Recap"), (L(45), "One thing to take"), (OUT_T, "")]
HIDE = [(LE(46) + 0.5, DUR + 1)]
QSPAN = [(L(10), L(19)), (L(19), L(28)), (L(28), L(40))]
QLAB = ("GOES IN", "COMES OUT", "COSTS")
TRACK_END = L(40)
TRACK_HIDE = [(L(18) - 0.4, L(19) - 0.3), (L(10) - 0.6, L(11) + 0.2), (L(19) - 0.4, L(20) + 0.2), (L(28) - 0.6, L(29) + 0.2), (L(34) - 0.4, L(35) - 0.2), (L(37) - 0.4, L(39) + 0.1)]
LEAKS = [L(4) - 0.6, L(16) - 0.4, L(28) - 0.6, L(40) - 0.4]
def bokeh_amt(t): return 0.5 * (1 - P(t, L(4) - 0.4, L(4))) + 0.5 * P(t, L(40), L(40) + 0.5)
def overlay(ctx, t):
    for t0 in LEAKS: light_leak(ctx, t, t0, 1.6)

_tk = [W_(0, "eighty"), W_(2, "two"), W_(13, "two"), W_(18, "three"), W_(18, "one"), W_(32, "two")]
AUD = dict(drops=[L(2) - 0.4, L(3) - 0.4, W_(17, "central") - 0.5, W_(32, "two") - 0.5, W_(35, "four") - 0.5],
           progB=[(L(19), L(28))], progC=L(40), intro=L(4),
           beat=[(L(10) + 0.4, L(14) - 0.4), (L(19) + 0.4, L(25) - 0.4), (L(28) + 0.4, L(31) - 0.4), (L(41), L(45) - 0.4)],
           bass0=L(4) + 0.4, take=L(45),
           arp=[(L(4) + 0.4, L(7) - 0.4), (L(25), L(27) - 0.4), (LE(46) + 0.5, DUR - 0.5)],
           ticks=_tk, chimes=[L(41) + 0.2], outro=LE(46) + 0.9)
