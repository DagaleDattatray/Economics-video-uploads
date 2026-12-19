"""video 12 objects: revolving door, walkers, tree with roots, birds, listing bell, waterfall bars,
transit parcel, and the fifteenth transition (a revolving-door turn with perspective)"""
import math, cairo
from common import *
from fx import rtext, rw
from obj7 import figure

GLASS = hexc("9FC9E8"); FRAME = hexc("B9C4D6"); BRASS = hexc("D9A441")
IN_C = hexc("8FC1FF"); OUT_C = CORAL; ABROAD_C = AMBER2; STAY_C = GREEN
FDI_C = hexc("8FC1FF"); PORT_C = hexc("C792EA")

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

# ------------------------------------------------------------------ revolving door (front view)
def revolving_door(ctx, cx, base, R, Hh, ang, a=1.0, label=None, sub=None, glow_=0.0, col=GLASS, sign_col=AMBER):
    """front view of a revolving door: glass drum radius R, height Hh, four wings at ang (radians, top view)"""
    if a <= 0: return
    top = base - Hh
    if glow_ > 0: glow(ctx, cx, base - Hh / 2, R * 2.2, AMBER, 0.18 * glow_ * a)
    # floor disc
    ctx.save(); ctx.translate(cx, base); ctx.scale(1, 0.18)
    ctx.set_source_rgba(*hexc("2A3D63")[:3], 0.9 * a); ctx.arc(0, 0, R * 1.08, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*BRASS[:3], 0.7 * a); ctx.set_line_width(6); ctx.arc(0, 0, R * 1.08, 0, 6.283); ctx.stroke()
    ctx.restore()
    # back half of the drum
    ctx.set_source_rgba(*col[:3], 0.07 * a); ctx.rectangle(cx - R, top, 2 * R, Hh); ctx.fill()
    wings = []
    for k in range(4):
        th = ang + k * math.pi / 2
        wings.append((math.cos(th), math.sin(th)))   # (depth: +front, x offset)
    def wing(dz, dx):
        x1 = cx + dx * R
        shade = 0.5 + 0.5 * dz
        ctx.set_source_rgba(*col[:3], (0.16 + 0.22 * shade) * a)
        ctx.rectangle(min(cx, x1), top + 10, abs(x1 - cx), Hh - 20); ctx.fill()
        ctx.set_source_rgba(*FRAME[:3], (0.45 + 0.5 * shade) * a); ctx.set_line_width(4 + 3 * shade)
        ctx.move_to(x1, top + 10); ctx.line_to(x1, base - 8); ctx.stroke()
        ctx.set_line_width(3); ctx.move_to(cx, base - 60); ctx.line_to(x1, base - 60); ctx.stroke()
        # push bar
        ctx.set_source_rgba(*BRASS[:3], (0.4 + 0.6 * shade) * a); ctx.set_line_width(5)
        ctx.move_to(cx + (x1 - cx) * 0.2, top + Hh * 0.55); ctx.line_to(cx + (x1 - cx) * 0.8, top + Hh * 0.55); ctx.stroke()
    for dz, dx in sorted(wings):
        if dz < 0: wing(dz, dx)
    # central post
    ctx.set_source_rgba(*FRAME[:3], a); rrect(ctx, cx - 7, top, 14, Hh, 5); ctx.fill()
    for dz, dx in sorted(wings):
        if dz >= 0: wing(dz, dx)
    # front glass of the drum: two curved side panes
    ctx.set_source_rgba(*col[:3], 0.08 * a); ctx.rectangle(cx - R, top, 2 * R, Hh); ctx.fill()
    ctx.set_source_rgba(*FRAME[:3], 0.9 * a); ctx.set_line_width(6)
    ctx.move_to(cx - R, top); ctx.line_to(cx - R, base); ctx.move_to(cx + R, top); ctx.line_to(cx + R, base); ctx.stroke()
    # glare
    ctx.set_source_rgba(1, 1, 1, 0.08 * a)
    ctx.move_to(cx - R * 0.8, top + 10); ctx.line_to(cx - R * 0.55, top + 10); ctx.line_to(cx - R * 0.9, base - 10); ctx.line_to(cx - R * 0.98, base - 10); ctx.close_path(); ctx.fill()
    # canopy
    ctx.set_source_rgba(*hexc("1B2A47")[:3], a); rrect(ctx, cx - R - 30, top - 74, 2 * R + 60, 80, 14); ctx.fill()
    ctx.set_source_rgba(*BRASS[:3], a); ctx.set_line_width(4); rrect(ctx, cx - R - 30, top - 74, 2 * R + 60, 80, 14); ctx.stroke()
    if label:
        font(ctx, 30 if len(label) < 14 else 24, "Black"); text(ctx, label, cx, top - 24, A_(sign_col, a), align="center", spacing=3)
    if sub:
        font(ctx, 20, "Bold"); text(ctx, sub, cx, base + 50, A_(MUTED, a), align="center", spacing=2)

def walker(ctx, x, base, s, col, a=1.0, t=0.0, prop="case", female=False, flip=False):
    """a walking pictogram: bobs and its legs swing"""
    if a <= 0: return
    bob = abs(math.sin(t * 7.5)) * 0.06 * s
    ctx.save()
    if flip: ctx.translate(x, 0); ctx.scale(-1, 1); ctx.translate(-x, 0)
    figure(ctx, x, base, s, col, a, female=female, bob=bob, prop=prop)
    ctx.restore()

def lane(ctx, t, x0, x1, base, s, col, n, speed, a=1.0, prop="case", gap=None, t0=0.0, fade_edges=True, seed=0, clip=None):
    """a steady line of walkers moving from x0 to x1 (either direction)"""
    if a <= 0: return
    span = abs(x1 - x0); d = 1 if x1 > x0 else -1
    gap = gap or span / n
    for k in range(n + 2):
        u = ((t - t0) * speed + k * gap + seed * 37) % (span + gap)
        x = x0 + d * u
        if (d > 0 and x > x1) or (d < 0 and x < x1): continue
        e = 1.0
        if fade_edges: e = clamp(min(u, span - u) / 80)
        if clip and not (clip[0] <= x <= clip[1]): continue
        walker(ctx, x, base, s, col, a * e, t + k * 0.37, prop=prop, female=(k + seed) % 3 == 1, flip=d < 0)

# ------------------------------------------------------------------ tree with roots, birds
def tree(ctx, cx, base, s, a=1.0, roots=1.0, t=0.0, col=hexc("2FA36B"), label=None):
    if a <= 0: return
    # roots below ground
    if roots > 0:
        ctx.set_source_rgba(*hexc("8B6A45")[:3], 0.9 * a); ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k, (ang, ln) in enumerate(((-2.3, 1.1), (-1.9, 1.4), (-1.57, 1.6), (-1.25, 1.4), (-0.85, 1.1), (-2.7, 0.8), (-0.45, 0.8))):
            L_ = ln * s * clamp(roots * 1.4 - k * 0.06)
            if L_ <= 2: continue
            ex = cx + math.cos(ang) * L_ * 0.9; ey = base - math.sin(ang) * L_ * 0.55
            ctx.move_to(cx, base); ctx.curve_to(cx + (ex - cx) * 0.2, base + 0.25 * s, ex - (ex - cx) * 0.3, ey - 0.1 * s, ex, ey); ctx.stroke()
    # trunk
    ctx.set_source_rgba(*hexc("7A5534")[:3], a)
    ctx.move_to(cx - 0.12 * s, base); ctx.line_to(cx - 0.07 * s, base - 1.1 * s); ctx.line_to(cx + 0.07 * s, base - 1.1 * s); ctx.line_to(cx + 0.12 * s, base); ctx.close_path(); ctx.fill()
    sw = 0.02 * s * math.sin(t * 1.3)
    for dx, dy, r, sh in ((-0.45, -1.35, 0.55, 0.85), (0.45, -1.35, 0.55, 0.9), (0, -1.75, 0.7, 1.0), (-0.2, -1.1, 0.45, 0.8), (0.3, -1.05, 0.45, 0.75)):
        ctx.set_source_rgba(*(mixc(col, WHITE, 0.08 * sh))[:3], a); ctx.arc(cx + dx * s + sw, base + dy * s, r * s, 0, 6.283); ctx.fill()
    if label:
        font(ctx, 24, "Black"); text(ctx, label, cx, base - 2.6 * s, A_(WHITE, a), align="center", spacing=2)

def bird(ctx, x, y, s, flap, a=1.0, col=PORT_C):
    if a <= 0: return
    w = math.sin(flap)
    ctx.set_source_rgba(*col[:3], a)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.8)
    ctx.arc(0, 0, 0.35 * s, 0, 6.283); ctx.fill(); ctx.restore()
    ctx.set_line_width(0.16 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(x - 0.9 * s, y - 0.6 * s * w); ctx.curve_to(x - 0.5 * s, y - 0.8 * s * w, x - 0.2 * s, y - 0.2 * s, x, y)
    ctx.curve_to(x + 0.2 * s, y - 0.2 * s, x + 0.5 * s, y - 0.8 * s * w, x + 0.9 * s, y - 0.6 * s * w); ctx.stroke()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.move_to(x + 0.32 * s, y - 0.05 * s); ctx.line_to(x + 0.55 * s, y + 0.02 * s); ctx.line_to(x + 0.32 * s, y + 0.1 * s); ctx.close_path(); ctx.fill()

def flock(ctx, t, t0, pts, dx, dy, a=1.0, s=26, col=PORT_C, dur=2.2):
    """birds sitting at pts take off at t0 and fly towards (dx, dy)"""
    for k, (x, y) in enumerate(pts):
        u = clamp((t - t0 - k * 0.05) / dur)
        e = u * u
        xx = x + dx * e + 30 * math.sin(k * 2.1) * e; yy = y + dy * e + 40 * math.sin(k * 1.3 + u * 6) * e
        flap = (t * 16 + k) if u > 0 else 0.4
        bird(ctx, xx, yy, s, flap, a * (1 - clamp((u - 0.75) * 4)), col)

def stock_screen(ctx, cx, cy, w, h, t, a=1.0, label="STOCK MARKET", red=0.0):
    if a <= 0: return
    panel(ctx, cx - w / 2, cy - h / 2, w, h, a, r=16)
    font(ctx, 20, "Bold"); text(ctx, label, cx - w / 2 + 24, cy - h / 2 + 38, A_(MUTED, a), spacing=3)
    ctx.set_line_width(4); pts = []
    for k in range(40):
        x = cx - w / 2 + 24 + k * (w - 48) / 39
        v = math.sin(k * 0.7 + t * 2.0) * 0.3 + math.sin(k * 0.23 + t) * 0.4 - red * k / 39 * 0.9
        pts.append((x, cy + 20 - v * h * 0.25))
    ctx.set_source_rgba(*mixc(GREEN, CORAL, red)[:3], a)
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

# ------------------------------------------------------------------ bell, parcel sticker, waterfall
def bell(ctx, cx, cy, s, swing, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(swing)
    ctx.set_source_rgba(*BRASS[:3], a)
    ctx.move_to(-0.7 * s, 1.0 * s); ctx.curve_to(-0.6 * s, 0.2 * s, -0.55 * s, -0.6 * s, 0, -0.65 * s)
    ctx.curve_to(0.55 * s, -0.6 * s, 0.6 * s, 0.2 * s, 0.7 * s, 1.0 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(BRASS, WHITE, 0.4)[:3], a); ctx.set_line_width(0.06 * s)
    ctx.move_to(-0.35 * s, -0.3 * s); ctx.curve_to(-0.4 * s, 0.1 * s, -0.42 * s, 0.5 * s, -0.48 * s, 0.85 * s); ctx.stroke()
    ctx.set_source_rgba(*hexc("8A6A2A")[:3], a); ctx.arc(0, 1.08 * s, 0.14 * s, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*FRAME[:3], a); ctx.arc(0, -0.75 * s, 0.14 * s, 0, 6.283); ctx.set_line_width(0.06 * s); ctx.stroke()
    ctx.restore()

def sticker(ctx, x, y, s, a=1.0, rot=-0.12, col=AMBER, txt1="VIA", txt2="SINGAPORE"):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -110 * s, -42 * s, 220 * s, 84 * s, 10 * s); ctx.fill()
    font(ctx, 18 * s, "Bold"); text(ctx, txt1, 0, -10 * s, A_(INK, a), align="center", spacing=3)
    font(ctx, 28 * s, "Black"); text(ctx, txt2, 0, 26 * s, A_(INK, a), align="center")
    ctx.restore()

def waterfall(ctx, x0, base, items, scale, bw, gap, p_list, a=1.0, t=0.0):
    """items: (label, value, kind) kind: 'in' starts at 0, 'out' hangs from the running total, 'net' total.
    p_list: grow progress per bar"""
    run = 0.0; geo = []
    for i, ((lab, v, kd), p) in enumerate(zip(items, p_list)):
        x = x0 + i * (bw + gap)
        if kd == "in": y0, y1 = 0, v; run = v; col = IN_C
        elif kd == "out": y0, y1 = run - v, run; run -= v; col = OUT_C if lab != "ABROAD" else ABROAD_C
        else: y0, y1 = 0, run; col = STAY_C
        geo.append((x, y0, y1, col))
        if p <= 0: continue
        top = base - y1 * scale; bot = base - y0 * scale
        if kd == "out":   # drops down from the top
            hh = (bot - top) * clamp(p)
            ctx.set_source_rgba(*col[:3], 0.92 * a); rrect(ctx, x, top, bw, max(hh, 2), 8); ctx.fill()
        else:
            hh = (bot - top) * clamp(p)
            ctx.set_source_rgba(*col[:3], 0.92 * a); rrect(ctx, x, bot - hh, bw, max(hh, 2), 8); ctx.fill()
        if i > 0 and p > 0:
            px, py0, py1, _ = geo[i - 1]
            ref = base - (py1 if items[i - 1][2] != "out" else py0) * scale
            ctx.set_source_rgba(*MUTED[:3], 0.6 * a * clamp(p * 3)); ctx.set_line_width(2); ctx.set_dash([8, 6])
            ctx.move_to(px + bw, ref); ctx.line_to(x, ref); ctx.stroke(); ctx.set_dash([])
    return geo

# ------------------------------------------------------------------ profit loop (reinvested earnings)
def plant_factory(ctx, cx, base, s, a=1.0, t=0.0, lit=1.0):
    """a flat front-view factory with saw-tooth roof and a chimney"""
    if a <= 0: return
    c = hexc("4A6491"); c2 = hexc("3A5078")
    ctx.set_source_rgba(*c2[:3], a); ctx.rectangle(cx + 0.9 * s, base - 2.6 * s, 0.35 * s, 1.4 * s); ctx.fill()
    ctx.set_source_rgba(*c[:3], a)
    ctx.move_to(cx - 1.6 * s, base); ctx.line_to(cx - 1.6 * s, base - 1.1 * s)
    for k in range(4):
        x = cx - 1.6 * s + k * 0.8 * s
        ctx.line_to(x + 0.8 * s, base - 1.6 * s); ctx.line_to(x + 0.8 * s, base - 1.1 * s)
    ctx.line_to(cx + 1.6 * s, base); ctx.close_path(); ctx.fill()
    for k in range(4):
        ctx.set_source_rgba(*AMBER2[:3], (0.25 + 0.6 * lit * (0.6 + 0.4 * math.sin(t * 2 + k))) * a)
        rrect(ctx, cx - 1.4 * s + k * 0.76 * s, base - 0.8 * s, 0.46 * s, 0.36 * s, 0.04 * s); ctx.fill()
    for k in range(3):
        u = (t * 0.4 + k / 3) % 1
        ctx.set_source_rgba(0.8, 0.85, 0.95, 0.25 * (1 - u) * a); ctx.arc(cx + 1.07 * s + u * 0.5 * s, base - 2.7 * s - u * 1.0 * s, (0.15 + 0.3 * u) * s, 0, 6.283); ctx.fill()

# ------------------------------------------------------------------ fifteenth transition: the frame turns like a door wing
def revolve_cover(ctx, old, new, p, strips=32):
    """the whole frame swings round a vertical post in the middle, with perspective; the new scene is on its back"""
    ctx.set_source_rgb(*NAVY0[:3]); ctx.paint()
    th = math.pi * eio(clamp(p))
    src = old if th < math.pi / 2 else new
    ang = th if th < math.pi / 2 else th - math.pi
    c, s_ = math.cos(ang), math.sin(ang)
    cx = W / 2; f = 2600.0
    order = []
    for i in range(strips):
        u0 = -1 + 2 * i / strips; u1 = -1 + 2 * (i + 1) / strips
        um = (u0 + u1) / 2
        z = um * s_ * W / 2
        order.append((z, i, u0, u1))
    for z, i, u0, u1 in sorted(order, key=lambda r: -r[0]):
        def px(u):
            zz = u * s_ * W / 2; k = f / (f + zz)
            return cx + u * c * W / 2 * k, k
        xa, ka = px(u0); xb, kb = px(u1)
        if abs(xb - xa) < 0.3: continue
        k = (ka + kb) / 2
        sx0 = cx + u0 * W / 2; sx1 = cx + u1 * W / 2
        ctx.save()
        x_lo, x_hi = min(xa, xb), max(xa, xb)
        ctx.rectangle(x_lo - 0.5, H / 2 - H / 2 * k - 1, x_hi - x_lo + 1, H * k + 2); ctx.clip()
        ctx.translate(xa, H / 2); ctx.scale((xb - xa) / (sx1 - sx0), k); ctx.translate(-sx0, -H / 2)
        ctx.set_source(src); ctx.paint()
        dark = 0.55 * abs(s_) * (0.5 + 0.5 * (z / (W / 2) if s_ else 0))
        ctx.set_source_rgba(0, 0, 0, clamp(dark, 0, 0.6)); ctx.paint()
        ctx.restore()
    # metal edges and the post
    for u in (-1, 1):
        zz = u * s_ * W / 2; k = f / (f + zz); x = cx + u * c * W / 2 * k
        ctx.set_source_rgba(*FRAME[:3], 0.9); ctx.set_line_width(8)
        ctx.move_to(x, H / 2 - H / 2 * k); ctx.line_to(x, H / 2 + H / 2 * k); ctx.stroke()
    ctx.set_source_rgba(*FRAME[:3], 1); rrect(ctx, cx - 8, -10, 16, H + 20, 6); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.05 * math.sin(math.pi * p)); ctx.paint()
