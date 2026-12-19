# video 23 objects: the clay grain bin (kothi) for free grain / food security, and the "grain" transition
import math, cairo, random
from common import *
from fx import *

CLAY = hexc("B9693C"); CLAY2 = hexc("8A4626"); CLAYL = hexc("D9925E"); LIME = hexc("F3EBDD")
GRAIN = hexc("E7C36A"); GRAIN2 = hexc("C99A3E"); RICE = hexc("F2EEE3"); WHEAT = hexc("D8A240")
WOOD = hexc("8C5A33"); JUTE = hexc("D9C394"); JUTE2 = hexc("A88D58")

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(max(sx, 1e-3), max(sy, 1e-3))

def _rng(seed): return random.Random(seed)

# ------------------------------------------------------------------ grain texture
def grain_fill(ctx, x0, y0, x1, y1, a=1.0, col=GRAIN, seed=1, dens=0.0016, top_wave=0.0, t=0.0):
    """fill a box with grain: a base gradient plus small oval grains. top edge may wave a little"""
    if a <= 0 or y1 <= y0 + 1: return
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.15)[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.25)[:3], a)
    ctx.set_source(g)
    if top_wave > 0:
        ctx.move_to(x0, y1); ctx.line_to(x0, y0)
        n = 12
        for k in range(1, n + 1):
            x = x0 + (x1 - x0) * k / n
            ctx.line_to(x, y0 + top_wave * math.sin(k * 1.9 + t * 2))
        ctx.line_to(x1, y1); ctx.close_path(); ctx.fill()
    else:
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.fill()
    r = _rng(seed); n = int(min(260, (x1 - x0) * (y1 - y0) * dens))
    for k in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0 + 3, y1)
        ang = r.uniform(0, 3.14); s = r.uniform(4, 7)
        c = mixc(col, WHITE if k % 3 == 0 else INK, 0.35 if k % 3 == 0 else 0.25)
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(1, 0.55)
        ctx.set_source_rgba(*c[:3], 0.8 * a); ctx.arc(0, 0, s, 0, 6.283); ctx.fill(); ctx.restore()

def grain_stream(ctx, x, y0, y1, w, a=1.0, t=0.0, col=GRAIN, seed=3):
    """a falling stream of grain from y0 to y1"""
    if a <= 0 or y1 <= y0: return
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0)
    g.add_color_stop_rgba(0, *col[:3], 0.0); g.add_color_stop_rgba(0.5, *col[:3], 0.85 * a); g.add_color_stop_rgba(1, *col[:3], 0.0)
    ctx.set_source(g); ctx.rectangle(x - w / 2, y0, w, y1 - y0); ctx.fill()
    r = _rng(seed)
    for k in range(26):
        ph = (r.random() + t * r.uniform(1.4, 2.2)) % 1.0
        y = y0 + ph * (y1 - y0); xx = x + r.uniform(-w * 0.7, w * 0.7) * (0.4 + ph)
        ctx.set_source_rgba(*mixc(col, WHITE, 0.3)[:3], 0.9 * a); ctx.save(); ctx.translate(xx, y); ctx.scale(1, 1.6)
        ctx.arc(0, 0, 3.2, 0, 6.283); ctx.fill(); ctx.restore()

def grain_heap(ctx, cx, base, w, h, a=1.0, col=GRAIN, seed=5):
    if a <= 0 or h <= 1: return
    ctx.save()
    ctx.move_to(cx - w / 2, base); ctx.curve_to(cx - w * 0.25, base - h * 0.9, cx - w * 0.1, base - h, cx, base - h)
    ctx.curve_to(cx + w * 0.1, base - h, cx + w * 0.25, base - h * 0.9, cx + w / 2, base); ctx.close_path()
    ctx.clip(); grain_fill(ctx, cx - w / 2, base - h, cx + w / 2, base, a, col, seed, 0.004)
    ctx.restore()

# ------------------------------------------------------------------ kothi
def kothi_path(ctx, cx, base, w, h):
    """tall clay bin: slightly bulging body, narrower neck at top, short feet"""
    r = w / 2; top = base - h
    ctx.move_to(cx - r * 0.82, base)
    ctx.curve_to(cx - r * 1.04, base - h * 0.35, cx - r * 1.04, base - h * 0.75, cx - r * 0.78, top + h * 0.06)
    ctx.line_to(cx - r * 0.62, top); ctx.line_to(cx + r * 0.62, top); ctx.line_to(cx + r * 0.78, top + h * 0.06)
    ctx.curve_to(cx + r * 1.04, base - h * 0.75, cx + r * 1.04, base - h * 0.35, cx + r * 0.82, base)
    ctx.close_path()

def kothi(ctx, cx, base, w, h, a=1.0, fill=0.6, t=0.0, cut=1.0, plug=0.0, col=GRAIN, label=None, glow_a=0.0, seed=7, crack=0.0):
    """clay kothi with a cutaway window that shows the grain level (fill 0..1, may exceed 1 a little: heap on top).
    plug: 0 = closed, 1 = open (spout at the bottom). cut: how much the cutaway window is shown."""
    if a <= 0: return
    top = base - h
    if glow_a > 0: glow(ctx, cx, base - h * 0.5, w * 0.9, AMBER, 0.2 * glow_a * a)
    # feet
    ctx.set_source_rgba(*CLAY2[:3], a)
    for k in (-1, 1): rrect(ctx, cx + k * w * 0.3 - w * 0.08, base - 4, w * 0.16, 22, 6); ctx.fill()
    # body
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *CLAY2[:3], a); g.add_color_stop_rgba(0.35, *CLAYL[:3], a); g.add_color_stop_rgba(1, *CLAY2[:3], a)
    kothi_path(ctx, cx, base, w, h); ctx.set_source(g); ctx.fill()
    # lime-wash pattern bands
    ctx.save(); kothi_path(ctx, cx, base, w, h); ctx.clip()
    for yy in (top + h * 0.12, base - h * 0.14):
        ctx.set_source_rgba(*LIME[:3], 0.85 * a); ctx.rectangle(cx - w, yy - 3, 2 * w, 6); ctx.fill()
        for k in range(-6, 7):
            x = cx + k * w * 0.11
            ctx.move_to(x - 10, yy + 6); ctx.line_to(x, yy + 22); ctx.line_to(x + 10, yy + 6); ctx.close_path(); ctx.fill()
            ctx.arc(x, yy - 14, 4, 0, 6.283); ctx.fill()
    # cutaway window with grain
    if cut > 0:
        wx0, wx1 = cx - w * 0.3, cx + w * 0.3; wy0, wy1 = top + h * 0.2, base - h * 0.2
        ctx.set_source_rgba(0.05, 0.03, 0.02, 0.85 * a * cut); rrect(ctx, wx0, wy0, wx1 - wx0, wy1 - wy0, 14); ctx.fill()
        lvl = wy1 - (wy1 - wy0) * clamp(fill)
        ctx.save(); rrect(ctx, wx0, wy0, wx1 - wx0, wy1 - wy0, 14); ctx.clip()
        grain_fill(ctx, wx0, lvl, wx1, wy1, a * cut, col, seed, 0.003, top_wave=4 if fill < 0.98 else 0, t=t)
        ctx.restore()
        ctx.set_source_rgba(*CLAY2[:3], a * cut); ctx.set_line_width(6); rrect(ctx, wx0, wy0, wx1 - wx0, wy1 - wy0, 14); ctx.stroke()
    if crack > 0:
        ctx.set_source_rgba(*INK[:3], 0.8 * a); ctx.set_line_width(3)
        ctx.move_to(cx + w * 0.38, top + h * 0.3); ctx.line_to(cx + w * 0.33, top + h * (0.3 + 0.12 * crack)); ctx.line_to(cx + w * 0.4, top + h * (0.3 + 0.24 * crack)); ctx.stroke()
    ctx.restore()
    # outline + rim
    kothi_path(ctx, cx, base, w, h); ctx.set_source_rgba(*CLAY2[:3], a); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source_rgba(*CLAYL[:3], a); rrect(ctx, cx - w * 0.34, top - 14, w * 0.68, 20, 8); ctx.fill()
    ctx.set_source_rgba(*CLAY2[:3], a); ctx.set_line_width(3); rrect(ctx, cx - w * 0.34, top - 14, w * 0.68, 20, 8); ctx.stroke()
    # grain heap above the rim when overfull
    if fill > 1.0:
        grain_heap(ctx, cx, top - 12, w * 0.6, min(h * 0.25, (fill - 1.0) * h * 1.4), a, col, seed + 3)
    # spout at the bottom with a wooden plug
    sx, sy = cx + w * 0.36, base - h * 0.1
    ctx.set_source_rgba(*CLAY2[:3], a); rrect(ctx, sx - 6, sy - 18, 44, 36, 10); ctx.fill()
    ctx.set_source_rgba(0.06, 0.04, 0.03, a); ctx.arc(sx + 36, sy, 13, 0, 6.283); ctx.fill()
    px = sx + 40 + 40 * plug; py = sy + 30 * plug
    ctx.save(); ctx.translate(px, py); ctx.rotate(0.6 * plug)
    ctx.set_source_rgba(*WOOD[:3], a); rrect(ctx, -6, -11, 26, 22, 6); ctx.fill(); ctx.restore()
    if label:
        font(ctx, max(20, w * 0.09), "Black"); text(ctx, label, cx, top - 40, A_(WHITE, a), align="center", spacing=3, shadow=0.6)
    return (sx + 36, sy)   # spout mouth

def bin_pour(ctx, cx, top, a, t, h=180, col=GRAIN):
    """grain pouring into the top of a kothi from above"""
    grain_stream(ctx, cx, top - h, top, 30, a, t, col)

# ------------------------------------------------------------------ jute sack
def jute_sack(ctx, cx, base, s, a=1.0, label=None, tip=0.0, col=JUTE, sub=None, lsize=None):
    """standing sack, s ~ height. tip rotates it about its base (for pouring)."""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base); ctx.rotate(-tip)
    w = s * 0.72
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-w * 0.5, 0); ctx.curve_to(-w * 0.62, -s * 0.5, -w * 0.5, -s * 0.85, -w * 0.38, -s)
    ctx.line_to(w * 0.38, -s); ctx.curve_to(w * 0.5, -s * 0.85, w * 0.62, -s * 0.5, w * 0.5, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*JUTE2[:3], a); ctx.set_line_width(3)
    for k in range(1, 6):
        y = -s * k / 6; ctx.move_to(-w * 0.48, y); ctx.line_to(w * 0.48, y + 2); ctx.stroke()
    ctx.set_source_rgba(*mixc(col, INK, 0.25)[:3], a); ctx.rectangle(-w * 0.4, -s - 10, w * 0.8, 14); ctx.fill()
    if label:
        font(ctx, lsize or s * 0.2, "Black"); text(ctx, label, 0, -s * 0.42, A_(hexc("5A4320"), a), align="center")
    if sub:
        font(ctx, s * 0.1, "Black"); text(ctx, sub, 0, -s * 0.2, A_(hexc("5A4320"), a), align="center")
    ctx.restore()

# ------------------------------------------------------------------ godown (warehouse)
def godown(ctx, cx, base, s, a=1.0, label="GODOWN", fill=0.7, door=1.0):
    """long warehouse with a curved roof; s ~ width"""
    if a <= 0: return
    w, h = s, s * 0.42
    ctx.set_source_rgba(*hexc("C9CFD9")[:3], a); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*hexc("8E99AD")[:3], a)
    ctx.move_to(cx - w / 2 - 12, base - h); ctx.curve_to(cx - w * 0.3, base - h - s * 0.2, cx + w * 0.3, base - h - s * 0.2, cx + w / 2 + 12, base - h); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("6E7A90")[:3], a); ctx.set_line_width(2)
    for k in range(1, 8):
        x = cx - w / 2 + w * k / 8; ctx.move_to(x, base - h); ctx.line_to(x, base); ctx.stroke()
    dw, dh = w * 0.32, h * 0.72
    ctx.set_source_rgba(0.08, 0.1, 0.14, a); ctx.rectangle(cx - dw / 2, base - dh, dw, dh); ctx.fill()
    # stacked sacks inside the door
    rows = int(round(4 * clamp(fill)))
    for r_ in range(rows):
        for k in range(3):
            ctx.set_source_rgba(*mixc(JUTE, INK, 0.1 * (r_ % 2))[:3], a)
            rrect(ctx, cx - dw / 2 + 6 + k * (dw - 12) / 3, base - (r_ + 1) * dh / 4.4, (dw - 12) / 3 - 4, dh / 4.4 - 4, 6); ctx.fill()
    # rolling door
    ctx.set_source_rgba(*hexc("9AA4B5")[:3], a); ctx.rectangle(cx - dw / 2, base - dh, dw, dh * (1 - door)); ctx.fill()
    if label:
        font(ctx, max(16, s * 0.06), "Black"); text(ctx, label, cx, base - h - s * 0.05, A_(INK, a), align="center", spacing=2)

# ------------------------------------------------------------------ ration shop and card
def ration_shop(ctx, cx, base, s, a=1.0, open_=1.0, t=0.0):
    """small fair price shop with a counter, weighing scale and sacks; s ~ width"""
    if a <= 0: return
    w, h = s, s * 0.62
    ctx.set_source_rgba(*hexc("E8D9B8")[:3], a); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*hexc("2F8F5B")[:3], a); ctx.rectangle(cx - w / 2 - 10, base - h - 70, w + 20, 70); ctx.fill()
    font(ctx, s * 0.075, "Black"); text(ctx, "FAIR PRICE SHOP", cx, base - h - 24, A_(WHITE, a), align="center", spacing=2)
    # awning stripes
    for k in range(10):
        ctx.set_source_rgba(*(AMBER if k % 2 else WHITE)[:3], a)
        x = cx - w / 2 + k * w / 10
        ctx.move_to(x, base - h); ctx.line_to(x + w / 10, base - h); ctx.line_to(x + w / 20, base - h + 34); ctx.close_path(); ctx.fill()
    # inside
    ctx.set_source_rgba(0.12, 0.1, 0.09, a); ctx.rectangle(cx - w * 0.42, base - h + 40, w * 0.84, h - 90); ctx.fill()
    for k in range(4):
        jute_sack(ctx, cx - w * 0.3 + k * w * 0.2, base - 70, s * 0.18, a, label=("WHEAT" if k % 2 else "RICE"), lsize=s * 0.03)
    # counter
    ctx.set_source_rgba(*WOOD[:3], a); ctx.rectangle(cx - w / 2, base - 70, w, 70); ctx.fill()
    ctx.set_source_rgba(*mixc(WOOD, WHITE, 0.2)[:3], a); ctx.rectangle(cx - w / 2, base - 74, w, 10); ctx.fill()
    # shutter
    if open_ < 1:
        ctx.set_source_rgba(*hexc("9AA4B5")[:3], a); ctx.rectangle(cx - w * 0.42, base - h + 40, w * 0.84, (h - 90) * (1 - open_)); ctx.fill()

def ration_card(ctx, cx, cy, w, a=1.0, rot=0.0, glow_a=0.0, name="RATION CARD"):
    if a <= 0: return
    h = w * 0.62
    if glow_a > 0: glow(ctx, cx, cy, w * 0.9, AMBER, 0.3 * glow_a * a)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, w * 0.06); ctx.fill()
    ctx.set_source_rgba(*hexc("F4EBD0")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.06); ctx.fill()
    ctx.set_source_rgba(*hexc("2F8F5B")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h * 0.26, w * 0.06); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2 + h * 0.13, w, h * 0.13); ctx.fill()
    font(ctx, w * 0.085, "Black"); text(ctx, name, 0, -h / 2 + h * 0.18, A_(WHITE, a), align="center", spacing=2)
    ctx.set_source_rgba(*hexc("C7B98F")[:3], a); ctx.rectangle(-w * 0.42, -h * 0.12, w * 0.22, h * 0.36); ctx.fill()
    for k in range(4):
        ctx.set_source_rgba(*hexc("8A7C5A")[:3], 0.8 * a); ctx.rectangle(-w * 0.12, -h * 0.1 + k * h * 0.1, w * (0.5 - 0.08 * k), h * 0.04); ctx.fill()
    ctx.restore()

def bowl(ctx, cx, base, w, a=1.0, fill=0.0, col=GRAIN):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("AEB9CC")[:3], a)
    ctx.move_to(cx - w / 2, base - w * 0.32); ctx.curve_to(cx - w / 2, base, cx + w / 2, base, cx + w / 2, base - w * 0.32); ctx.close_path(); ctx.fill()
    if fill > 0: grain_heap(ctx, cx, base - w * 0.3, w * 0.9, w * 0.25 * fill, a, col, 11)

def market_tag(ctx, x, y, s, a=1.0):
    pass

def godown_row(ctx, x0, x1, base, n, s, a=1.0, p=1.0):
    for k in range(n):
        q = clamp(p * n - k)
        if q <= 0: continue
        godown(ctx, x0 + (x1 - x0) * (k + 0.5) / n, base, s, a * q, label=None, fill=0.8)

def mould(ctx, cx, cy, r, a=1.0, seed=2):
    """green-grey spots of spoilage"""
    if a <= 0: return
    rr = _rng(seed)
    for k in range(9):
        x = cx + rr.uniform(-r, r); y = cy + rr.uniform(-r * 0.6, r * 0.6); s = rr.uniform(6, 16)
        ctx.set_source_rgba(0.45, 0.6, 0.35, 0.7 * a); ctx.arc(x, y, s, 0, 6.283); ctx.fill()

def rat(ctx, x, base, s, a=1.0, t=0.0, face=1):
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.scale(face, 1)
    ctx.set_source_rgba(*hexc("6B6F7A")[:3], a)
    ctx.save(); ctx.scale(1, 0.55); ctx.arc(0, -s * 0.55, s * 0.5, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.arc(s * 0.48, -s * 0.34, s * 0.2, 0, 6.283); ctx.fill()
    ctx.arc(s * 0.42, -s * 0.52, s * 0.1, 0, 6.283); ctx.fill()
    ctx.set_line_width(3); ctx.set_source_rgba(*hexc("6B6F7A")[:3], a)
    ctx.move_to(-s * 0.48, -s * 0.3); ctx.curve_to(-s * 0.9, -s * 0.2 + 6 * math.sin(t * 6), -s * 1.0, -s * 0.6, -s * 1.2, -s * 0.5); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ India outline helpers
def india_frame(cx, cy, size):
    """returns a function (lon, lat) -> (x, y) matching fx3.country_shape(ctx, '356', cx, cy, size)"""
    import numpy as np
    from fx3 import FLAT
    for fid, rings in FLAT:
        if fid != "356": continue
        allp = np.concatenate(rings)
        lon0, lon1 = allp[:, 0].min(), allp[:, 0].max(); lat0, lat1 = allp[:, 1].min(), allp[:, 1].max()
        k = math.cos(math.radians((lat0 + lat1) / 2))
        sc = size / max((lon1 - lon0) * k, lat1 - lat0)
        mx, my = (lon0 + lon1) / 2, (lat0 + lat1) / 2
        return lambda lon, lat: (cx + (lon - mx) * k * sc, cy - (lat - my) * sc)
    return lambda lon, lat: (cx, cy)

# ------------------------------------------------------------------ transition: grain pours over the old scene, then drains away
def grain_cover(ctx, old, new, p):
    """p 0..0.5: grain rises from the bottom (with streams from the top) over the old scene;
    p 0.5..1: the grain drains out downward, uncovering the new scene from the top."""
    if p < 0.5:
        ctx.set_source(old); ctx.paint()
        q = eio(p / 0.5)
        lvl = H - (H + 80) * q
        for k in range(5):
            x = 180 + k * 390 + 40 * math.sin(k * 2.3)
            grain_stream(ctx, x, -20, max(lvl, -20) + 30, 40 + 10 * (k % 2), 1.0, p * 6 + k, GRAIN, seed=20 + k)
        grain_fill(ctx, -10, lvl, W + 10, H + 10, 1.0, GRAIN, 31, 0.0006, top_wave=14, t=p * 8)
    else:
        ctx.set_source(new); ctx.paint()
        q = eio((p - 0.5) / 0.5)
        lvl = -80 + (H + 120) * q
        grain_fill(ctx, -10, lvl, W + 10, H + 10, 1.0, GRAIN, 31, 0.0006, top_wave=14, t=p * 8)
