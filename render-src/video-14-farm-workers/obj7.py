# objects new in video 7: top-down rowing boat, 24-hour day ring, pictogram people, two-pillar house, tightrope, focus blur
import math, cairo
from common import *
from fx import rtext, rw

WATER = hexc("0F2A4A"); WATER2 = hexc("17406B")
MANC = hexc("9FC2FF"); WOMC = AMBER2

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

# ---------- pictogram people ----------
def figure(ctx, x, base, s, col, a=1.0, female=False, bob=0.0, prop=None):
    """standing pictogram, feet at base, height ~ 2.1*s. prop: 'case','glass','book','cane','home'"""
    if a <= 0: return
    y = base - bob
    ctx.set_source_rgba(*col[:3], a)
    ctx.arc(x, y - 1.82 * s, 0.26 * s, 0, 6.283); ctx.fill()
    if female:
        ctx.move_to(x - 0.22 * s, y - 1.48 * s); ctx.line_to(x + 0.22 * s, y - 1.48 * s)
        ctx.line_to(x + 0.46 * s, y - 0.62 * s); ctx.line_to(x - 0.46 * s, y - 0.62 * s); ctx.close_path(); ctx.fill()
        ctx.rectangle(x - 0.2 * s, y - 0.64 * s, 0.13 * s, 0.64 * s); ctx.rectangle(x + 0.07 * s, y - 0.64 * s, 0.13 * s, 0.64 * s); ctx.fill()
    else:
        rrect(ctx, x - 0.3 * s, y - 1.5 * s, 0.6 * s, 0.86 * s, 0.12 * s); ctx.fill()
        ctx.rectangle(x - 0.27 * s, y - 0.7 * s, 0.24 * s, 0.7 * s); ctx.rectangle(x + 0.03 * s, y - 0.7 * s, 0.24 * s, 0.7 * s); ctx.fill()
    ctx.set_line_width(0.13 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - 0.36 * s, y - 1.4 * s); ctx.line_to(x - 0.46 * s, y - 0.82 * s)
    ctx.move_to(x + 0.36 * s, y - 1.4 * s); ctx.line_to(x + 0.46 * s, y - 0.82 * s); ctx.stroke()
    if prop == "case":
        ctx.set_source_rgba(*hexc("7A4E2D")[:3], a); rrect(ctx, x + 0.3 * s, y - 0.84 * s, 0.5 * s, 0.38 * s, 0.06 * s); ctx.fill()
        ctx.set_line_width(0.06 * s); ctx.arc(x + 0.55 * s, y - 0.84 * s, 0.1 * s, math.pi, 0); ctx.stroke()
    elif prop == "glass":
        ctx.set_source_rgba(*WHITE[:3], a); ctx.set_line_width(0.08 * s)
        ctx.arc(x + 0.66 * s, y - 1.0 * s, 0.2 * s, 0, 6.283); ctx.stroke()
        ctx.move_to(x + 0.8 * s, y - 0.86 * s); ctx.line_to(x + 1.0 * s, y - 0.62 * s); ctx.stroke()
    elif prop == "book":
        ctx.set_source_rgba(*TEAL[:3], a); rrect(ctx, x - 0.25 * s, y - 1.3 * s, 0.5 * s, 0.4 * s, 0.05 * s); ctx.fill()
    elif prop == "cane":
        ctx.set_source_rgba(*hexc("C9A27A")[:3], a); ctx.set_line_width(0.08 * s)
        ctx.move_to(x + 0.5 * s, y - 0.9 * s); ctx.line_to(x + 0.62 * s, y); ctx.stroke()
        ctx.arc(x + 0.42 * s, y - 0.9 * s, 0.09 * s, math.pi, 0); ctx.stroke()
    elif prop == "home":
        ctx.set_source_rgba(*CORAL[:3], a)
        hx, hy = x + 0.7 * s, y - 1.0 * s
        ctx.move_to(hx - 0.25 * s, hy); ctx.line_to(hx, hy - 0.24 * s); ctx.line_to(hx + 0.25 * s, hy); ctx.close_path(); ctx.fill()
        ctx.rectangle(hx - 0.18 * s, hy, 0.36 * s, 0.26 * s); ctx.fill()

def figure_row(ctx, x0, base, n, gap, s, t, t0, lit_n, col_on, col_off, a=1.0, female=False, stagger=0.08, lit_t=None):
    """a row of n figures popping in from t0; the first lit_n light up at lit_t"""
    for k in range(n):
        p = P(t, t0 + k * stagger, t0 + k * stagger + 0.35, eback)
        if p <= 0: continue
        x = x0 + k * gap
        lp = P(t, lit_t + k * 0.07, lit_t + k * 0.07 + 0.3) if (lit_t is not None and k < lit_n) else 0.0
        c = mixc(col_off, col_on, lp)
        if lp > 0: glow(ctx, x, base - s, s * 1.5, col_on, 0.25 * lp * a)
        ctx.save(); ctx.translate(x, base); SCs(ctx, clamp(p, 0, 1.2)); ctx.translate(-x, -base)
        figure(ctx, x, base, s, c, a, female=female, bob=6 * lp * abs(math.sin(t * 3 + k)) * 0)
        ctx.restore()

# ---------- top-down rowing boat ----------
def water_plane(ctx, x0, y0, w, h, t, speed, a=1.0):
    if a <= 0: return
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgba(0, *WATER2[:3], a); g.add_color_stop_rgba(1, *WATER[:3], a)
    ctx.set_source(g); rrect(ctx, x0, y0, w, h, 30); ctx.fill()
    ctx.save(); rrect(ctx, x0, y0, w, h, 30); ctx.clip()
    # drifting ripple dashes move left with the boat's speed
    off = (t * (40 + 260 * speed))
    for r in range(14):
        yy = y0 + 30 + r * (h - 60) / 13
        for c in range(9):
            xx = x0 + ((c * 260 + r * 97 - off) % (w + 300)) - 150
            ln = 60 + 40 * ((r + c) % 3)
            ctx.set_source_rgba(1, 1, 1, 0.07 * a); ctx.set_line_width(3)
            ctx.move_to(xx, yy); ctx.curve_to(xx + ln * 0.3, yy - 5, xx + ln * 0.7, yy + 5, xx + ln, yy); ctx.stroke()
    ctx.restore()

def hull_path(ctx, cx, cy, Lh, Wd):
    ctx.move_to(cx + Lh / 2, cy)
    ctx.curve_to(cx + Lh * 0.32, cy - Wd * 0.62, cx - Lh * 0.32, cy - Wd * 0.55, cx - Lh / 2, cy - Wd * 0.28)
    ctx.line_to(cx - Lh / 2, cy + Wd * 0.28)
    ctx.curve_to(cx - Lh * 0.32, cy + Wd * 0.55, cx + Lh * 0.32, cy + Wd * 0.62, cx + Lh / 2, cy)
    ctx.close_path()

def oar(ctx, px, py, ang, length, col, a, blade=True):
    ex, ey = px + math.cos(ang) * length, py + math.sin(ang) * length
    ctx.set_source_rgba(*hexc("D9C3A0")[:3], a); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(px - math.cos(ang) * length * 0.25, py - math.sin(ang) * length * 0.25); ctx.line_to(ex, ey); ctx.stroke()
    if blade:
        ctx.save(); ctx.translate(ex, ey); ctx.rotate(ang)
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, -length * 0.26, -13, length * 0.32, 26, 12); ctx.fill(); ctx.restore()
    return ex, ey

def rowboat_top(ctx, cx, cy, Lh, n, t, top_in, bot_in, a=1.0, speed=1.0, top_col=MANC, bot_col=WOMC, lift=None, seat_p=1.0, label=True):
    """boat seen from above, bow to the right. n seats per side. top_in/bot_in: how many oars are in the water on each side
    (rowers 0..k-1 from the stern). lift: optional dict side->list of 0..1 for oars being lifted in"""
    if a <= 0: return
    Wd = Lh * 0.2
    # wake behind the stern
    for k in range(3):
        sp = (t * 1.2 + k / 3) % 1.0
        ctx.set_source_rgba(1, 1, 1, 0.18 * (1 - sp) * a * min(1, speed + 0.15)); ctx.set_line_width(4)
        xs = cx - Lh / 2 - sp * 240 * (0.4 + speed)
        ctx.move_to(cx - Lh / 2, cy - Wd * 0.25); ctx.line_to(xs, cy - Wd * 0.3 - sp * 120 * (0.3 + speed)); ctx.stroke()
        ctx.move_to(cx - Lh / 2, cy + Wd * 0.25); ctx.line_to(xs, cy + Wd * 0.3 + sp * 120 * (0.3 + speed)); ctx.stroke()
    # bow wave
    ctx.set_source_rgba(1, 1, 1, 0.25 * a * min(1, speed + 0.1)); ctx.set_line_width(5)
    ctx.move_to(cx + Lh / 2 + 6, cy); ctx.curve_to(cx + Lh * 0.4, cy - Wd * 0.7, cx + Lh * 0.3, cy - Wd * 0.85, cx + Lh * 0.2, cy - Wd * 0.9); ctx.stroke()
    ctx.move_to(cx + Lh / 2 + 6, cy); ctx.curve_to(cx + Lh * 0.4, cy + Wd * 0.7, cx + Lh * 0.3, cy + Wd * 0.85, cx + Lh * 0.2, cy + Wd * 0.9); ctx.stroke()
    # shadow + hull
    ctx.save(); ctx.translate(10, 16); hull_path(ctx, cx, cy, Lh, Wd); ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.fill(); ctx.restore()
    hull_path(ctx, cx, cy, Lh, Wd)
    g = cairo.LinearGradient(0, cy - Wd / 2, 0, cy + Wd / 2)
    g.add_color_stop_rgba(0, *hexc("9C6A3E")[:3], a); g.add_color_stop_rgba(0.5, *hexc("C48A52")[:3], a); g.add_color_stop_rgba(1, *hexc("8A5A33")[:3], a)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("5C3A1F")[:3], a); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.translate(cx, cy); SCs(ctx, 0.9, 0.78); ctx.translate(-cx, -cy); hull_path(ctx, cx, cy, Lh, Wd)
    ctx.set_source_rgba(*hexc("6E4628")[:3], a); ctx.fill(); ctx.restore()
    ph_base = t * (2.2 + 1.6 * speed)
    xs = [cx - Lh * 0.36 + k * (Lh * 0.68 / max(1, n - 1)) for k in range(n)]
    # seats
    for k, x in enumerate(xs):
        sp = P(seat_p, k / n * 0.6, k / n * 0.6 + 0.4)
        ctx.set_source_rgba(*hexc("E6CFA8")[:3], a * sp); rrect(ctx, x - 12, cy - Wd * 0.36, 24, Wd * 0.72, 6); ctx.fill()
    for side, nin, col in ((-1, top_in, top_col), (1, bot_in, bot_col)):
        for k, x in enumerate(xs):
            py = cy + side * Wd * 0.44
            infrac = clamp(nin - k)          # allows a fractional oar going in
            if lift and side in lift and k < len(lift[side]): infrac = max(infrac, lift[side][k])
            ph = ph_base + k * 0.0
            sweep = math.sin(ph) * 0.42
            ang_in = side * (math.pi / 2) + (-sweep if side < 0 else sweep) * 1.0
            ang_rest = math.pi + side * 0.13          # lying back along the hull
            ang = mix(ang_rest, ang_in, eio(infrac)) if True else ang_in
            ln = mix(Lh * 0.09, Lh * 0.155, infrac)
            ex, ey = oar(ctx, x, py, ang, ln, col if infrac > 0.5 else mixc(col, SLATE, 0.55), a, True)
            if infrac > 0.9:
                c = (ph % 6.283)
                if c < 0.9:
                    sp_ = c / 0.9
                    ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - sp_) * a); ctx.set_line_width(3)
                    ctx.arc(ex, ey, 10 + 34 * sp_, 0, 6.283); ctx.stroke()
            # rower (top view: shoulders + head)
            rx = x + 22; ry = cy + side * Wd * 0.2
            lean = (math.cos(ph) * 8) if infrac > 0.5 else 0
            ctx.set_source_rgba(*mixc(col, SLATE, 0.0 if infrac > 0.5 else 0.35)[:3], a)
            ctx.save(); ctx.translate(rx + lean, ry); rrect(ctx, -14, -24, 28, 48, 13); ctx.fill()
            ctx.set_source_rgba(*mixc(col, WHITE, 0.25)[:3], a); ctx.arc(4, 0, 12, 0, 6.283); ctx.fill(); ctx.restore()

# ---------- 24-hour day ring ----------
def day_ring(ctx, cx, cy, r, frac, col, a=1.0, lw=46, label=None, hand=True):
    if a <= 0: return
    ctx.new_path(); ctx.set_line_width(lw); ctx.set_source_rgba(*SLATE[:3], 0.45 * a); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()
    if frac > 0:
        g0 = -math.pi / 2; g1 = g0 + frac * 6.283
        ctx.set_source_rgba(*col[:3], a); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.new_path(); ctx.arc(cx, cy, r, g0, g1); ctx.stroke()
        glow(ctx, cx + r * math.cos(g1), cy + r * math.sin(g1), lw * 1.4, col, 0.45 * a)
    for h in range(24):
        an = -math.pi / 2 + h / 24 * 6.283; big = h % 6 == 0
        ctx.set_source_rgba(1, 1, 1, (0.75 if big else 0.3) * a); ctx.set_line_width(4 if big else 2)
        r0 = r - lw / 2 - 8; r1 = r0 - (22 if big else 10)
        ctx.move_to(cx + r0 * math.cos(an), cy + r0 * math.sin(an)); ctx.line_to(cx + r1 * math.cos(an), cy + r1 * math.sin(an)); ctx.stroke()
        if big:
            font(ctx, 22, "Bold"); r2 = r1 - 26
            text(ctx, str(h if h else 24), cx + r2 * math.cos(an), cy + r2 * math.sin(an) + 8, A_(MUTED, a), align="center")
    if hand:
        an = -math.pi / 2 + frac * 6.283
        ctx.set_source_rgba(*WHITE[:3], a); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(cx, cy); ctx.line_to(cx + (r - lw) * 0.82 * math.cos(an), cy + (r - lw) * 0.82 * math.sin(an)); ctx.stroke()
        ctx.arc(cx, cy, 9, 0, 6.283); ctx.fill()

# ---------- house held up by two pillars (two incomes) ----------
def two_pillar_house(ctx, cx, base, s, a=1.0, out=0.0, crack=0.0, labels=("INCOME 1", "INCOME 2"), cols=(MANC, WOMC), wob=0.0, t=0.0):
    """roof slab on two pillars. out: 0..1 the left pillar is knocked away (falls and fades); the house tilts a little"""
    if a <= 0: return
    tilt = 0.035 * eo3(out) + wob * 0.01 * math.sin(t * 20) * (1 - out)
    ph = s * 1.6; pw = s * 0.34; gap = s * 1.5
    ctx.save(); ctx.translate(cx, base - ph); ctx.rotate(-tilt)
    # house
    ctx.set_source_rgba(*hexc("E8D7B9")[:3], a); ctx.rectangle(-s * 1.15, -s * 1.0 - 24, s * 2.3, s * 1.0); ctx.fill()
    ctx.set_source_rgba(*hexc("B5523B")[:3], a)
    ctx.move_to(-s * 1.4, -s * 1.0 - 20); ctx.line_to(0, -s * 1.85 - 20); ctx.line_to(s * 1.4, -s * 1.0 - 20); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("6B4A2E")[:3], a); rrect(ctx, -s * 0.18, -s * 0.62 - 24, s * 0.36, s * 0.62, 4); ctx.fill()
    for wx in (-s * 0.7, s * 0.7):
        ctx.set_source_rgba(*AMBER2[:3], a); ctx.rectangle(wx - s * 0.16, -s * 0.78 - 24, s * 0.32, s * 0.3); ctx.fill()
    ctx.set_source_rgba(*hexc("5D6E8E")[:3], a); rrect(ctx, -s * 1.5, -24, s * 3.0, 24, 6); ctx.fill()
    ctx.restore()
    for k, (sx, lab, col) in enumerate(zip((-gap / 2, gap / 2), labels, cols)):
        x = cx + sx
        if k == 0 and out > 0:
            ctx.save(); ctx.translate(x - out * s * 1.2, base + out * out * s * 2.2); ctx.rotate(-out * 1.3)
            ctx.set_source_rgba(*col[:3], a * (1 - out)); rrect(ctx, -pw / 2, -ph, pw, ph, 8); ctx.fill(); ctx.restore()
            continue
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - pw / 2, base - ph + (2 if k == 1 else 0), pw, ph, 8); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.15 * a); ctx.rectangle(x + pw * 0.18, base - ph, pw * 0.2, ph); ctx.fill()
        if k == 0 and crack > 0:
            ctx.set_source_rgba(*INK[:3], a); ctx.set_line_width(4)
            ctx.move_to(x - pw / 2, base - ph * 0.55); ctx.line_to(x - pw * 0.1, base - ph * 0.5); ctx.line_to(x + pw * 0.05, base - ph * (0.5 - 0.15 * crack)); ctx.line_to(x + pw / 2, base - ph * (0.42 - 0.1 * crack)); ctx.stroke()
        font(ctx, 22, "Bold"); text(ctx, lab, x, base + 40, A_(col, a), align="center", spacing=2)
    ctx.set_source_rgba(*SLATE[:3], a); rrect(ctx, cx - s * 2.4, base, s * 4.8, 10, 5); ctx.fill()

# ---------- small icons for unpaid work ----------
def pot(ctx, cx, cy, s, a, t=0.0):
    ctx.set_source_rgba(*hexc("AEB8C9")[:3], a); rrect(ctx, cx - s * 0.6, cy - s * 0.3, s * 1.2, s * 0.7, s * 0.2); ctx.fill()
    ctx.rectangle(cx - s * 0.75, cy - s * 0.38, s * 1.5, s * 0.12); ctx.fill()
    ctx.set_line_width(s * 0.08); ctx.set_source_rgba(1, 1, 1, 0.5 * a)
    for k in range(3):
        x = cx - s * 0.3 + k * s * 0.3; ph = t * 2 + k
        ctx.move_to(x, cy - s * 0.5); ctx.curve_to(x + s * 0.1 * math.sin(ph), cy - s * 0.7, x - s * 0.1 * math.sin(ph), cy - s * 0.85, x, cy - s * 1.0); ctx.stroke()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(cx - s * 0.5, cy + s * 0.5, s * 1.0, s * 0.12); ctx.fill()

def broom(ctx, cx, cy, s, a, t=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.35 + 0.15 * math.sin(t * 4))
    ctx.set_source_rgba(*hexc("C9A27A")[:3], a); ctx.set_line_width(s * 0.1); ctx.move_to(0, -s * 0.9); ctx.line_to(0, s * 0.3); ctx.stroke()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.move_to(-s * 0.12, s * 0.3); ctx.line_to(s * 0.12, s * 0.3); ctx.line_to(s * 0.38, s * 0.9); ctx.line_to(-s * 0.38, s * 0.9); ctx.close_path(); ctx.fill()
    ctx.restore()

def child_elder(ctx, cx, cy, s, a, which="child"):
    if which == "child":
        figure(ctx, cx - s * 0.35, cy + s * 0.9, s * 0.55, WOMC, a, female=True)
        figure(ctx, cx + s * 0.35, cy + s * 0.9, s * 0.3, WHITE, a)
    else:
        figure(ctx, cx - s * 0.35, cy + s * 0.9, s * 0.5, WOMC, a, female=True)
        figure(ctx, cx + s * 0.35, cy + s * 0.9, s * 0.46, hexc("C8CFDB"), a, prop="cane")

def bus(ctx, x, base, s, a=1.0, spin=0.0):
    w, h = s * 2.6, s * 1.1
    ctx.set_source_rgba(*hexc("D9534F")[:3], a); rrect(ctx, x - w / 2, base - h - s * 0.2, w, h, s * 0.14); ctx.fill()
    ctx.set_source_rgba(*hexc("BFE3FF")[:3], a)
    for k in range(5): rrect(ctx, x - w / 2 + s * 0.15 + k * s * 0.46, base - h - s * 0.05, s * 0.36, s * 0.36, 4); ctx.fill()
    for wx in (x - w * 0.3, x + w * 0.3):
        ctx.set_source_rgba(*INK[:3], a); ctx.arc(wx, base - s * 0.18, s * 0.2, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("AEB8C9")[:3], a); ctx.set_line_width(3); ctx.move_to(wx, base - s * 0.18); ctx.line_to(wx + s * 0.16 * math.cos(spin), base - s * 0.18 + s * 0.16 * math.sin(spin)); ctx.stroke()

# ---------- focus blur of a whole layer (tenth transition kind: focus pull) ----------
def paint_blur(ctx, pat, radius, alpha=1.0, n=10):
    if radius < 0.6:
        ctx.set_source(pat); ctx.paint_with_alpha(alpha); return
    ctx.push_group()
    for k in range(n):
        an = k / n * 6.283; rr = radius * (0.5 + 0.5 * (k % 2))
        ctx.save(); ctx.translate(rr * math.cos(an), rr * math.sin(an)); ctx.set_source(pat); ctx.paint_with_alpha(1.0 / (k + 1)); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

# ---------- warm light leak overlay ----------
def light_leak(ctx, t, t0, dur=1.6, a=1.0):
    p = lin(t, t0, t0 + dur)
    if p <= 0 or p >= 1: return
    k = math.sin(math.pi * p)
    for cx, cy, r, col, w in ((mix(-200, W * 0.6, p), H * 0.2, 700, AMBER, 0.22), (mix(W + 200, W * 0.3, p), H * 0.9, 600, CORAL, 0.14)):
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, r); g.add_color_stop_rgba(0, *col[:3], w * k * a); g.add_color_stop_rgba(1, *col[:3], 0)
        ctx.set_source(g); ctx.set_operator(cairo.OPERATOR_ADD); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
