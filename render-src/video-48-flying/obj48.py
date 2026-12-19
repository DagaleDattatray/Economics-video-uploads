# video 48 objects: hawai chappal with wings, a small regional plane, India with airport dots, seats,
# a cost gap, a hill road, a small airport (ready or not), a ladder and a crutch, and the plane-window transition
import math, random, cairo
import numpy as np
from common import *
from fx import rtext, rw
from fx3 import FLAT

CHAP = hexc("2F6FD6")      # chappal strap blue
SOLE = hexc("F2F4F8")
SKY = hexc("8EC5FF")
TAR = hexc("2B3445")
ORANGE = hexc("F08A3C")


def SCx(ctx, sx, sy):
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)


def _r(k, s=0):
    return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1.0


# ------------------------------------------------------------------ India and its airports
def _india_rings():
    for fid, rings in FLAT:
        if fid == "356": return rings
    return []
_IR = _india_rings()
_ALL = np.concatenate(_IR)
_LON0, _LON1 = _ALL[:, 0].min(), _ALL[:, 0].max(); _LAT0, _LAT1 = _ALL[:, 1].min(), _ALL[:, 1].max()
_K = math.cos(math.radians((_LAT0 + _LAT1) / 2))


def india_proj(cx, cy, size):
    """the same fit as fx3.country_shape: returns f(lon, lat) -> (x, y)"""
    sc = size / max((_LON1 - _LON0) * _K, _LAT1 - _LAT0)
    mx, my = (_LON0 + _LON1) / 2, (_LAT0 + _LAT1) / 2
    return lambda lon, lat: (cx + (lon - mx) * _K * sc, cy - (lat - my) * sc)


def india_path(ctx, cx, cy, size):
    f = india_proj(cx, cy, size)
    for r in _IR:
        x, y = f(r[0, 0], r[0, 1]); ctx.move_to(x, y)
        for lon, lat in r[1:]:
            x, y = f(lon, lat); ctx.line_to(x, y)
        ctx.close_path()


def india(ctx, cx, cy, size, a=1.0, col=hexc("22324F"), stroke=hexc("4A6491")):
    if a <= 0: return
    ctx.new_path(); india_path(ctx, cx, cy, size)
    ctx.set_source_rgba(*col[:3], a); ctx.fill_preserve()
    ctx.set_source_rgba(*stroke[:3], a); ctx.set_line_width(2); ctx.stroke()


def _dots():
    """166 points inside India (lon, lat), spread out; the first 74 lean to the big cities"""
    s = cairo.ImageSurface(cairo.FORMAT_A8, 10, 10); c = cairo.Context(s)
    india_path(c, 500, 500, 800); f = india_proj(500, 500, 800)
    big = [(77.2, 28.6), (72.9, 19.1), (88.4, 22.6), (80.3, 13.1), (77.6, 13.0), (78.5, 17.4), (72.6, 23.0), (73.9, 18.5),
           (75.8, 26.9), (80.9, 26.8), (85.8, 20.3), (76.3, 10.0), (91.7, 26.1), (74.8, 31.6), (77.4, 23.3), (85.1, 25.6)]
    pts = list(big); k = 0
    while len(pts) < 166 and k < 20000:
        lon = _LON0 + _r(k, 1) * (_LON1 - _LON0); lat = _LAT0 + _r(k, 2) * (_LAT1 - _LAT0); k += 1
        if not c.in_fill(*f(lon, lat)): continue
        if lon > 92.5 and lat < 15: continue          # leave out the far islands
        if min(((lon - p[0]) * _K) ** 2 + (lat - p[1]) ** 2 for p in pts) < 0.85: continue
        pts.append((lon, lat))
    return pts
DOTS = _dots()


def airport_dots(ctx, cx, cy, size, n_old, n_new, p_new, a=1.0, t=0.0):
    """n_old amber dots always on; n_new more pop in with p_new (0..1); new ones glow"""
    if a <= 0: return
    f = india_proj(cx, cy, size)
    for k, (lon, lat) in enumerate(DOTS[:n_old + n_new]):
        x, y = f(lon, lat)
        if k < n_old:
            ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(x, y, 6, 0, 6.283); ctx.fill()
        else:
            q = clamp(p_new * n_new - (k - n_old))
            if q <= 0: continue
            r = 6 * (1 + 0.6 * (1 - q))
            ctx.new_path(); ctx.set_source_rgba(*SKY[:3], 0.25 * a * q); ctx.arc(x, y, r * 2.2, 0, 6.283); ctx.fill()
            ctx.new_path(); ctx.set_source_rgba(*SKY[:3], a * q); ctx.arc(x, y, r, 0, 6.283); ctx.fill()


# ------------------------------------------------------------------ the hawai chappal
def _sole_path(ctx, s):
    """a flat rubber sole seen from above, toe at the top, about s tall"""
    w = s * 0.38
    ctx.move_to(0, -s * 0.5)
    ctx.curve_to(w * 0.75, -s * 0.5, w * 0.62, -s * 0.18, w * 0.42, 0)
    ctx.curve_to(w * 0.3, s * 0.14, w * 0.58, s * 0.3, w * 0.5, s * 0.42)
    ctx.curve_to(w * 0.4, s * 0.54, -w * 0.4, s * 0.54, -w * 0.5, s * 0.42)
    ctx.curve_to(-w * 0.58, s * 0.3, -w * 0.3, s * 0.14, -w * 0.42, 0)
    ctx.curve_to(-w * 0.62, -s * 0.18, -w * 0.75, -s * 0.5, 0, -s * 0.5)
    ctx.close_path()


def chappal(ctx, cx, cy, s, a=1.0, rot=0.0, wing=0.0, t=0.0, strap=CHAP, flip=False):
    """a hawai chappal from above; wing 0..1 grows amber wings that flap with t"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    if flip: ctx.scale(-1, 1)
    if wing > 0:
        fl = math.sin(t * 9) * 0.25
        for side in (-1, 1):
            ctx.save(); ctx.translate(side * s * 0.16, -s * 0.02); ctx.scale(side, 1); ctx.rotate(-0.25 + fl)
            for j in range(4):
                L_ = s * (0.62 - j * 0.1) * wing
                ctx.new_path(); ctx.move_to(0, j * s * 0.07)
                ctx.curve_to(L_ * 0.4, -s * 0.22 + j * s * 0.05, L_ * 0.85, -s * 0.18 + j * s * 0.08, L_, -s * 0.05 + j * s * 0.1)
                ctx.curve_to(L_ * 0.7, j * s * 0.1 + s * 0.04, L_ * 0.3, j * s * 0.1 + s * 0.06, 0, j * s * 0.07 + s * 0.06)
                ctx.close_path()
                c = mixc(AMBER2, WHITE, 0.15 * j)
                ctx.set_source_rgba(*c[:3], a * 0.95); ctx.fill()
            ctx.restore()
    # shadow, sole edge, sole top
    ctx.save(); ctx.translate(s * 0.03, s * 0.05); _sole_path(ctx, s); ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.fill(); ctx.restore()
    _sole_path(ctx, s); ctx.set_source_rgba(*strap[:3], a); ctx.fill()
    ctx.save(); ctx.scale(0.9, 0.93); _sole_path(ctx, s)
    g = cairo.LinearGradient(0, -s / 2, 0, s / 2)
    g.add_color_stop_rgba(0, *SOLE[:3], a); g.add_color_stop_rgba(1, *mixc(SOLE, SKY, 0.25)[:3], a)
    ctx.set_source(g); ctx.fill(); ctx.restore()
    # heel and toe wear marks
    for yy, rr in ((-s * 0.34, s * 0.08), (s * 0.32, s * 0.1)):
        ctx.new_path(); ctx.set_source_rgba(*mixc(SOLE, INK, 0.12)[:3], 0.6 * a); ctx.save(); ctx.translate(0, yy); SCx(ctx, 1, 0.7); ctx.arc(0, 0, rr, 0, 6.283); ctx.restore(); ctx.fill()
    # V strap from the toe post to both sides
    ctx.new_path(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(s * 0.085)
    ctx.set_source_rgba(*strap[:3], a)
    ctx.move_to(-s * 0.16, s * 0.04); ctx.curve_to(-s * 0.1, -s * 0.16, -s * 0.03, -s * 0.28, 0, -s * 0.33)
    ctx.curve_to(s * 0.03, -s * 0.28, s * 0.1, -s * 0.16, s * 0.16, s * 0.04); ctx.stroke()
    ctx.set_line_width(s * 0.03); ctx.set_source_rgba(1, 1, 1, 0.35 * a)
    ctx.move_to(-s * 0.13, s * 0.0); ctx.curve_to(-s * 0.08, -s * 0.16, -s * 0.03, -s * 0.26, 0, -s * 0.31); ctx.stroke()
    ctx.new_path(); ctx.set_source_rgba(*mixc(strap, INK, 0.3)[:3], a); ctx.arc(0, -s * 0.33, s * 0.04, 0, 6.283); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ctx.restore()


# ------------------------------------------------------------------ a small regional plane (side view)
def turboprop(ctx, cx, cy, s, a=1.0, rot=0.0, t=0.0, livery=AMBER, gear=0.0, label=None):
    """a high-wing turboprop seen from the side, nose to the right; s = half length"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    h = s * 0.26
    body = hexc("EEF2F8")
    # tail fin
    ctx.new_path(); ctx.move_to(-s * 0.72, -h * 0.4); ctx.line_to(-s * 1.0, -h * 2.1); ctx.line_to(-s * 0.84, -h * 2.1)
    ctx.line_to(-s * 0.5, -h * 0.4); ctx.close_path(); ctx.set_source_rgba(*livery[:3], a); ctx.fill()
    # body
    ctx.new_path(); ctx.move_to(-s * 1.0, -h * 0.35)
    ctx.curve_to(-s * 0.8, -h * 0.55, -s * 0.5, -h * 0.55, -s * 0.2, -h * 0.55)
    ctx.line_to(s * 0.72, -h * 0.55); ctx.curve_to(s * 0.92, -h * 0.55, s * 1.02, -h * 0.1, s * 1.0, h * 0.12)
    ctx.curve_to(s * 0.98, h * 0.45, s * 0.85, h * 0.5, s * 0.7, h * 0.5)
    ctx.line_to(-s * 0.4, h * 0.5); ctx.curve_to(-s * 0.7, h * 0.5, -s * 0.9, h * 0.1, -s * 1.0, -h * 0.35); ctx.close_path()
    g = cairo.LinearGradient(0, -h * 0.55, 0, h * 0.5)
    g.add_color_stop_rgba(0, *body[:3], a); g.add_color_stop_rgba(0.7, *body[:3], a); g.add_color_stop_rgba(1, *mixc(body, SLATE, 0.45)[:3], a)
    ctx.set_source(g); ctx.fill()
    # cheat line and cockpit
    ctx.new_path(); ctx.set_source_rgba(*livery[:3], a); ctx.rectangle(-s * 0.95, h * 0.18, s * 1.75, h * 0.12); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("26354F")[:3], a)
    ctx.move_to(s * 0.8, -h * 0.4); ctx.line_to(s * 0.93, -h * 0.4); ctx.line_to(s * 0.97, -h * 0.12); ctx.line_to(s * 0.84, -h * 0.12); ctx.close_path(); ctx.fill()
    # windows and door
    ctx.set_source_rgba(*hexc("3B5378")[:3], a)
    for k in range(9):
        x = -s * 0.6 + k * s * 0.15
        ctx.new_path(); rrect(ctx, x, -h * 0.28, s * 0.07, h * 0.3, s * 0.03); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*mixc(body, SLATE, 0.4)[:3], a); ctx.set_line_width(2); rrect(ctx, s * 0.62, -h * 0.4, s * 0.1, h * 0.75, 4); ctx.stroke()
    # high wing (seen edge-on) with engine and propeller
    ctx.new_path(); ctx.set_source_rgba(*hexc("7F93B4")[:3], a); rrect(ctx, -s * 0.2, -h * 0.78, s * 0.75, h * 0.24, h * 0.12); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("A9B8CF")[:3], a); rrect(ctx, s * 0.1, -h * 0.7, s * 0.36, h * 0.42, h * 0.2); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("6E82A3")[:3], a); ctx.set_line_width(2); rrect(ctx, s * 0.1, -h * 0.7, s * 0.36, h * 0.42, h * 0.2); ctx.stroke()
    ctx.new_path(); ctx.set_source_rgba(*livery[:3], a); ctx.arc(s * 0.46, -h * 0.48, h * 0.1, 0, 6.283); ctx.fill()
    ph = (t * 40) % 6.283
    ctx.new_path(); ctx.save(); ctx.translate(s * 0.47, -h * 0.48); SCx(ctx, 0.16, 1.0)
    ctx.arc(0, 0, h * 0.9, 0, 6.283); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*INK[:3], 0.7 * a); ctx.set_line_width(3)
    ctx.move_to(s * 0.47, -h * 0.48 - h * 0.9 * math.cos(ph)); ctx.line_to(s * 0.47, -h * 0.48 + h * 0.9 * math.cos(ph)); ctx.stroke()
    # landing gear
    if gear > 0:
        ctx.set_source_rgba(*hexc("9BA9C2")[:3], a)
        for gx in (-s * 0.1, s * 0.78):
            ctx.new_path(); ctx.rectangle(gx - 2, h * 0.5, 4, h * 0.35 * gear); ctx.fill()
            ctx.new_path(); ctx.arc(gx, h * 0.5 + h * 0.4 * gear, h * 0.13 * gear, 0, 6.283); ctx.fill()
    if label:
        font(ctx, h * 0.32, "Black"); rtext(ctx, label, -s * 0.15, h * 0.13, A_(livery, a), align="center")
    ctx.restore()


# ------------------------------------------------------------------ seats in a cabin (from above)
def seat(ctx, x, y, w, col, a=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, y - w / 2, w, w * 0.9, w * 0.2); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); rrect(ctx, x - w / 2, y + w * 0.25, w, w * 0.2, w * 0.08); ctx.fill()


def cabin(ctx, cx, cy, rows, cell, p, a=1.0, n_cap=0, lit=0.0, filled=None):
    """a plane cabin seen from above: rows x 4 seats with an aisle; the first n_cap seats glow amber (capped fare)"""
    if a <= 0: return
    wcab = cell * 5.4; hcab = rows * cell * 1.15 + cell * 1.4
    ctx.new_path(); ctx.set_source_rgba(*hexc("1B2A47")[:3], 0.9 * a); rrect(ctx, cx - wcab / 2, cy - hcab / 2, wcab, hcab, wcab * 0.45); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("4A6491")[:3], a); ctx.set_line_width(3); rrect(ctx, cx - wcab / 2, cy - hcab / 2, wcab, hcab, wcab * 0.45); ctx.stroke()
    k = 0
    for r in range(rows):
        for c in range(4):
            q = clamp(p * rows * 4 - k)
            x = cx + (c - 1.5) * cell * 1.1 + (cell * 0.5 if c >= 2 else -cell * 0.5) * 0.6
            y = cy - hcab / 2 + cell * 1.1 + r * cell * 1.15
            col = mixc(SLATE, AMBER, lit) if k < n_cap else SLATE
            if filled is not None and not filled[k]: col = mixc(col, hexc("1B2A47"), 0.55)
            seat(ctx, x, y, cell * 0.82, col, a * q)
            k += 1


# ------------------------------------------------------------------ cost against tickets
def gap_bars(ctx, x, base, cost_h, tick_h, gap_fill, a=1.0, w=180, labels=True):
    """two bars: the cost of one trip, and what tickets bring; the gap above the ticket bar fills amber"""
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*SLATE[:3], a); rrect(ctx, x - w - 20, base - cost_h, w, cost_h, 12); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("7BD389")[:3], a); rrect(ctx, x + 20, base - tick_h, w, tick_h, 12); ctx.fill()
    gh = (cost_h - tick_h)
    ctx.new_path(); ctx.set_dash([12, 8]); ctx.set_line_width(3); ctx.set_source_rgba(*AMBER[:3], 0.8 * a)
    rrect(ctx, x + 20, base - cost_h, w, gh, 12); ctx.stroke(); ctx.set_dash([])
    if gap_fill > 0:
        hh = gh * gap_fill
        ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, x + 20, base - tick_h - hh, w, hh, 12); ctx.fill()
    if labels:
        font(ctx, 24, "Black")
        rtext(ctx, "COST OF", x - w / 2 - 20, base + 40, A_(MUTED, a), align="center")
        rtext(ctx, "THE TRIP", x - w / 2 - 20, base + 70, A_(MUTED, a), align="center")
        rtext(ctx, "TICKETS", x + w / 2 + 20, base + 40, A_(MUTED, a), align="center")
        rtext(ctx, "BRING IN", x + w / 2 + 20, base + 70, A_(MUTED, a), align="center")


# ------------------------------------------------------------------ hill road against a flight
def hill_road(ctx, x0, y0, x1, y1, p, a=1.0, col=TAR):
    """a road that winds back and forth between two points; returns the point at progress p"""
    if a <= 0: return (x0, y0)
    pts = []
    n = 120
    for k in range(n + 1):
        u = k / n
        x = mix(x0, x1, u) + 110 * math.sin(u * math.pi * 7) * math.sin(u * math.pi)
        y = mix(y0, y1, u) + 30 * math.sin(u * math.pi * 3)
        pts.append((x, y))
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(22); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.stroke()
    ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.set_dash([10, 12])
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.stroke(); ctx.set_dash([])
    k = int(clamp(p) * n)
    return pts[k]


def hills(ctx, y, a=1.0, t=0.0):
    """three layers of soft hills"""
    if a <= 0: return
    for j, (col, amp, off) in enumerate(((hexc("1A2B48"), 140, 0.0), (hexc("203457"), 110, 1.3), (hexc("27406A"), 80, 2.1))):
        ctx.new_path(); ctx.move_to(-200, H + 200)
        for x in range(-200, W + 240, 40):
            ctx.line_to(x, y + j * 70 - amp * (0.6 + 0.4 * math.sin(x / 260 + off)) * (0.7 + 0.3 * math.sin(x / 97 + off * 2)))
        ctx.line_to(W + 240, H + 200); ctx.close_path()
        ctx.set_source_rgba(*col[:3], a); ctx.fill()


# ------------------------------------------------------------------ a small airport
def small_airport(ctx, cx, base, s, a=1.0, ready=1.0, t=0.0, name=None):
    """a small terminal with a control tower and a windsock; ready < 1 adds cones and a striped barrier"""
    if a <= 0: return
    w = s * 2.2; h = s * 0.55
    ctx.new_path(); ctx.set_source_rgba(*hexc("2E4670")[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 8); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("8EC5FF")[:3], 0.55 * a); ctx.rectangle(cx - w / 2 + 14, base - h + 14, w - 28, h * 0.35); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("3E5C8F")[:3], a); ctx.rectangle(cx - w / 2 - 10, base - h - 10, w + 20, 14); ctx.fill()
    # tower
    tx = cx + w * 0.32
    ctx.new_path(); ctx.set_source_rgba(*hexc("3E5C8F")[:3], a); ctx.rectangle(tx - s * 0.08, base - h - s * 0.7, s * 0.16, s * 0.7); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("2E4670")[:3], a); ctx.move_to(tx - s * 0.2, base - h - s * 0.7); ctx.line_to(tx + s * 0.2, base - h - s * 0.7)
    ctx.line_to(tx + s * 0.16, base - h - s * 0.92); ctx.line_to(tx - s * 0.16, base - h - s * 0.92); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*SKY[:3], 0.8 * a); ctx.rectangle(tx - s * 0.15, base - h - s * 0.88, s * 0.3, s * 0.12); ctx.fill()
    blink = 0.5 + 0.5 * math.sin(t * 5)
    ctx.new_path(); ctx.set_source_rgba(*CORAL[:3], a * (0.4 + 0.6 * blink)); ctx.arc(tx, base - h - s * 0.96, s * 0.03, 0, 6.283); ctx.fill()
    # windsock
    wx = cx - w * 0.62
    ctx.new_path(); ctx.set_source_rgba(*MUTED[:3], a); ctx.rectangle(wx - 2, base - s * 0.8, 4, s * 0.8); ctx.fill()
    wv = math.sin(t * 3) * 0.08
    for k in range(4):
        ctx.new_path(); ctx.set_source_rgba(*(ORANGE if k % 2 == 0 else WHITE)[:3], a)
        x0 = wx + k * s * 0.09
        ctx.move_to(x0, base - s * 0.8 + k * 2 + wv * k * 10); ctx.line_to(x0 + s * 0.09, base - s * 0.8 + (k + 1) * 2 + wv * (k + 1) * 10)
        ctx.line_to(x0 + s * 0.09, base - s * 0.8 + s * 0.11 - (k + 1) * 3 + wv * (k + 1) * 10); ctx.line_to(x0, base - s * 0.8 + s * 0.11 - k * 3 + wv * k * 10)
        ctx.close_path(); ctx.fill()
    if name:
        font(ctx, s * 0.12, "Black"); rtext(ctx, name, cx - w * 0.1, base - h * 0.3, A_(WHITE, 0.9 * a), align="center")
    nr = 1 - ready
    if nr > 0:
        for k in range(3):
            x = cx - w * 0.35 + k * w * 0.3
            ctx.new_path(); ctx.set_source_rgba(*ORANGE[:3], a * nr); ctx.move_to(x - s * 0.08, base); ctx.line_to(x, base - s * 0.24); ctx.line_to(x + s * 0.08, base); ctx.close_path(); ctx.fill()
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, a * nr); ctx.rectangle(x - s * 0.05, base - s * 0.12, s * 0.1, s * 0.03); ctx.fill()
        ctx.save(); ctx.new_path(); ctx.rectangle(cx - w * 0.55, base - s * 0.36, w * 1.1, s * 0.09); ctx.clip()
        for k in range(30):
            ctx.new_path(); ctx.set_source_rgba(*((hexc("F5C542") if k % 2 == 0 else INK))[:3], a * nr)
            x = cx - w * 0.55 + k * s * 0.12
            ctx.move_to(x, base - s * 0.27); ctx.line_to(x + s * 0.06, base - s * 0.36); ctx.line_to(x + s * 0.12, base - s * 0.36); ctx.line_to(x + s * 0.06, base - s * 0.27); ctx.close_path(); ctx.fill()
        ctx.restore()


def runway(ctx, x0, x1, y, a=1.0, t=0.0, lights=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*TAR[:3], a); ctx.rectangle(x0, y - 22, x1 - x0, 44); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.7 * a)
    x = x0 + 30
    while x < x1 - 60: ctx.new_path(); ctx.rectangle(x, y - 3, 40, 6); ctx.fill(); x += 80
    if lights > 0:
        for k, xx in enumerate(range(int(x0) + 10, int(x1), 60)):
            b = 0.5 + 0.5 * math.sin(t * 6 - k * 0.5)
            for yy in (y - 28, y + 28):
                ctx.new_path(); ctx.set_source_rgba(*AMBER2[:3], a * lights * (0.4 + 0.6 * b)); ctx.arc(xx, yy, 4, 0, 6.283); ctx.fill()


# ------------------------------------------------------------------ ladder and crutch
def ladder(ctx, x, base, h, a=1.0, col=hexc("C9A46A"), w=110):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - w / 2, base); ctx.line_to(x - w / 2 + 14, base - h); ctx.move_to(x + w / 2, base); ctx.line_to(x + w / 2 - 14, base - h); ctx.stroke()
    ctx.set_line_width(8)
    n = max(3, int(h / 70))
    for k in range(1, n):
        yy = base - h * k / n; dx = 14 * k / n
        ctx.move_to(x - w / 2 + dx, yy); ctx.line_to(x + w / 2 - dx, yy)
    ctx.stroke(); ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def crutch(ctx, x, base, h, a=1.0, col=hexc("9BA9C2"), rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.rotate(rot)
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.line_to(0, -h * 0.35)
    ctx.move_to(0, -h * 0.35); ctx.line_to(-26, -h * 0.9); ctx.move_to(0, -h * 0.35); ctx.line_to(26, -h * 0.9); ctx.stroke()
    ctx.set_line_width(9); ctx.move_to(-22, -h * 0.62); ctx.line_to(22, -h * 0.62); ctx.stroke()
    ctx.new_path(); ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); rrect(ctx, -46, -h - 8, 92, 22, 11); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*INK[:3], a); rrect(ctx, -8, -6, 16, 14, 4); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ctx.restore()


# ------------------------------------------------------------------ transition: an airplane window with a pull-down shade
def _win_path(ctx, cx, cy, w, h):
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, w * 0.46)


def window_cover(ctx, old, new, p):
    """the frame becomes a plane window seen from the cabin: the cabin wall closes in, the shade comes down;
    then the shade goes up on the next scene and the window opens out to fill the frame"""
    cx, cy = W / 2, H / 2; w0, h0 = 460, 640
    if p < 0.5:
        q = clamp(p / 0.5); src = old
        k = mix(4.4, 1.0, eio(clamp(q / 0.62)))
        shade = eo3(clamp((q - 0.66) / 0.34))
    else:
        q = clamp((p - 0.5) / 0.5); src = new
        k = mix(1.0, 4.4, eio(clamp((q - 0.38) / 0.62)))
        shade = 1 - eo3(clamp(q / 0.34))
    ctx.set_source(src); ctx.paint()
    w, h = w0 * k, h0 * k
    # shade inside the window
    if shade > 0:
        ctx.save(); ctx.new_path(); _win_path(ctx, cx, cy, w, h); ctx.clip()
        sh = h * shade
        g = cairo.LinearGradient(0, cy - h / 2, 0, cy - h / 2 + sh)
        g.add_color_stop_rgba(0, *hexc("E9E4DA")[:3], 1); g.add_color_stop_rgba(1, *hexc("D3CCBE")[:3], 1)
        ctx.new_path(); ctx.rectangle(cx - w, cy - h / 2 - 4, 2 * w, sh + 4); ctx.set_source(g); ctx.fill()
        for j in range(1, 12):
            yy = cy - h / 2 + sh * j / 12
            ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.05); ctx.rectangle(cx - w, yy, 2 * w, 2); ctx.fill()
        ctx.new_path(); ctx.set_source_rgba(*hexc("BDB5A6")[:3], 1); rrect(ctx, cx - w * 0.14, cy - h / 2 + sh - 22, w * 0.28, 16, 8); ctx.fill()
        ctx.restore()
    # cabin wall with the window hole
    ctx.save(); ctx.new_path(); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    ctx.rectangle(-50, -50, W + 100, H + 100); _win_path(ctx, cx, cy, w * 1.22, h * 1.16)
    g = cairo.RadialGradient(cx, cy, w * 0.4, cx, cy, max(W, w * 1.4))
    g.add_color_stop_rgba(0, *hexc("E8E6E1")[:3], 1); g.add_color_stop_rgba(1, *hexc("A9A49A")[:3], 1)
    ctx.set_source(g); ctx.fill(); ctx.restore()
    # bezel: a soft frame between the wall and the glass
    ctx.save(); ctx.new_path(); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    _win_path(ctx, cx, cy, w * 1.22, h * 1.16); _win_path(ctx, cx, cy, w, h)
    g = cairo.LinearGradient(cx - w * 0.6, cy - h * 0.6, cx + w * 0.6, cy + h * 0.6)
    g.add_color_stop_rgba(0, *hexc("F6F4EF")[:3], 1); g.add_color_stop_rgba(1, *hexc("BFB9AD")[:3], 1)
    ctx.set_source(g); ctx.fill(); ctx.restore()
    ctx.new_path(); _win_path(ctx, cx, cy, w, h); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(6); ctx.stroke()
    # glass glint
    ctx.save(); ctx.new_path(); _win_path(ctx, cx, cy, w, h); ctx.clip()
    gl = cairo.LinearGradient(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    gl.add_color_stop_rgba(0.0, 1, 1, 1, 0.0); gl.add_color_stop_rgba(0.42, 1, 1, 1, 0.10); gl.add_color_stop_rgba(0.5, 1, 1, 1, 0.0)
    ctx.set_source(gl); ctx.paint(); ctx.restore()
