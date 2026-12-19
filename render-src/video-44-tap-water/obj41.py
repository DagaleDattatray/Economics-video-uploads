import math, cairo
from common import *
from fx import *

# video 41: public capital spending, explained with a village well
SOIL = hexc("6B4A2E"); SOIL_D = hexc("4A321F"); SOIL_L = hexc("8C6844")
DRY = hexc("B98A56"); DRY_D = hexc("8F6538")
STONE = hexc("9AA3B2"); STONE_D = hexc("6E7787"); STONE_L = hexc("C3CAD6")
WATER = hexc("4FA3E0"); WATER_D = hexc("2C6FA8")
WOODC = hexc("8A5A34"); WOODC_D = hexc("5E3B20")
BRICK = hexc("C2633F"); BRICK_D = hexc("8E4329"); MORTAR = hexc("D9C7AE")
LEAFG = hexc("5FBF62"); LEAFG2 = hexc("3E9446")
PAPER = hexc("F2ECDD")
ROADC = hexc("2C3446")


def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-4 else 1e-4, sy if abs(sy) > 1e-4 else 1e-4)


def _r(k, s=0):
    v = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)


# ------------------------------------------------------------------ the dry village
def village_land(ctx, t, a=1.0, horizon=560, green=0.0, heat=1.0, sun=(1500, 200)):
    """hot day over a dry village: pale sky, sun haze, cracked brown earth; green 0..1 turns the fields green"""
    if a <= 0: return
    g = cairo.LinearGradient(0, -200, 0, horizon)
    g.add_color_stop_rgba(0, *hexc("1D3A66")[:3], a); g.add_color_stop_rgba(1, *mixc(hexc("C99A62"), hexc("7FA6C9"), green)[:3], a)
    ctx.new_path(); ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, horizon + 400); ctx.fill()
    glow(ctx, sun[0], sun[1], 420, hexc("FFD98A"), 0.35 * a * heat)
    ctx.set_source_rgba(*hexc("FFE3A3")[:3], 0.9 * a); ctx.new_path(); ctx.arc(sun[0], sun[1], 60, 0, 6.283); ctx.fill()
    # far hills
    ctx.set_source_rgba(*mixc(hexc("7A5A3C"), hexc("3F6E48"), green)[:3], a); ctx.new_path(); ctx.move_to(-400, horizon + 4)
    for x in range(-400, W + 420, 30):
        ctx.line_to(x, horizon - 50 * (0.5 + 0.5 * math.sin(x * 0.0042 + 1.1)) * (0.6 + 0.4 * math.sin(x * 0.0017)))
    ctx.line_to(W + 420, horizon + 4); ctx.close_path(); ctx.fill()
    g2 = cairo.LinearGradient(0, horizon, 0, H + 200)
    g2.add_color_stop_rgba(0, *mixc(DRY, hexc("5E9A4E"), green)[:3], a); g2.add_color_stop_rgba(1, *mixc(DRY_D, hexc("2F5E33"), green)[:3], a)
    ctx.set_source(g2); ctx.rectangle(-400, horizon, W + 800, H - horizon + 400); ctx.fill()
    # cracks in the dry soil, fading as it greens
    ca = (1 - green) * a
    if ca > 0.01:
        ctx.set_source_rgba(*hexc("5E4024")[:3], 0.55 * ca); ctx.set_line_width(2)
        for k in range(26):
            x = _r(k, 1) * (W + 400) - 200; y = horizon + 40 + _r(k, 2) * (H - horizon)
            ctx.new_path(); ctx.move_to(x, y)
            for j in range(4):
                x += (_r(k * 7 + j, 3) - 0.5) * 70; y += (_r(k * 5 + j, 4) - 0.3) * 18; ctx.line_to(x, y)
            ctx.stroke()
    # heat shimmer lines
    if heat * (1 - green) > 0.05:
        ctx.set_source_rgba(1, 0.9, 0.7, 0.12 * heat * (1 - green) * a); ctx.set_line_width(2)
        for k in range(5):
            y = horizon - 20 - k * 12; ctx.new_path(); ctx.move_to(-100, y)
            for x in range(-100, W + 120, 40): ctx.line_to(x, y + 3 * math.sin(x * 0.03 + t * 4 + k))
            ctx.stroke()


def hut(ctx, cx, base, s, a=1.0, lit=0.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*hexc("C9A577")[:3], a); ctx.rectangle(cx - s, base - s * 1.1, s * 2, s * 1.1); ctx.fill()
    ctx.set_source_rgba(*hexc("7A4E2C")[:3], a)
    ctx.move_to(cx - s * 1.3, base - s * 1.05); ctx.line_to(cx, base - s * 2.0); ctx.line_to(cx + s * 1.3, base - s * 1.05); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("4A2E1A")[:3], a); ctx.rectangle(cx - s * 0.25, base - s * 0.7, s * 0.5, s * 0.7); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("4A2E1A"), hexc("FFD98A"), lit)[:3], a); ctx.rectangle(cx + s * 0.45, base - s * 0.85, s * 0.35, s * 0.3); ctx.fill()


def tree(ctx, x, base, s, a=1.0, green=1.0, t=0.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*WOODC_D[:3], a); ctx.rectangle(x - s * 0.08, base - s, s * 0.16, s); ctx.fill()
    col = mixc(hexc("8C7A4A"), LEAFG2, green); sw = math.sin(t * 1.2 + x) * s * 0.02
    for dx, dy, r in ((0, -1.15, 0.45), (-0.3, -0.95, 0.34), (0.32, -0.95, 0.34), (0, -1.45, 0.3)):
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.arc(x + dx * s + sw, base + dy * s, r * s * (0.7 + 0.3 * green), 0, 6.283); ctx.fill()


def crops(ctx, x0, x1, base, h, grow, a=1.0, t=0.0, rows=3):
    """rows of young crops that grow tall and green with grow 0..1"""
    if a <= 0 or grow <= 0.01: return
    for r_ in range(rows):
        y = base + r_ * 26
        n = int((x1 - x0) / 34)
        for k in range(n):
            x = x0 + k * 34 + (r_ % 2) * 17
            hh = h * grow * (0.7 + 0.3 * _r(k, r_)) * (0.8 + r_ * 0.1)
            sw = math.sin(t * 1.6 + k * 0.7) * 3 * grow
            ctx.set_source_rgba(*mixc(hexc("A68B4A"), LEAFG, grow)[:3], a); ctx.set_line_width(3); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x, y - hh * 0.5, x + sw, y - hh * 0.8, x + sw, y - hh); ctx.stroke()
            for side in (-1, 1):
                ctx.new_path(); ctx.move_to(x + sw * 0.5, y - hh * 0.55); ctx.curve_to(x + side * hh * 0.2, y - hh * 0.65, x + side * hh * 0.3, y - hh * 0.6, x + side * hh * 0.34 + sw, y - hh * 0.5)
                ctx.stroke()


# ------------------------------------------------------------------ the well
def well(ctx, cx, base, s, a=1.0, built=1.0, water=0.0, t=0.0, bucket=0.0, cut=0.0, depth=None, dry=False):
    """stone well. built 0..1 raises the stone ring; water 0..1 fills the shaft; bucket 0 = at the top, 1 = down at the water;
    cut 0..1 shows the shaft in cross-section below the ground (depth px)."""
    if a <= 0: return
    rx = s; ry = s * 0.32; depth = depth or s * 3.2
    ctx.save()
    if cut > 0:
        # cross-section of the ground, the shaft and the water table
        ca = cut * a
        ctx.new_path(); ctx.set_source_rgba(*SOIL_D[:3], 0.9 * ca); ctx.rectangle(cx - rx * 2.6, base, rx * 5.2, depth + s * 0.4); ctx.fill()
        for k in range(5):
            y = base + (k + 0.5) * (depth + s * 0.4) / 5
            ctx.set_source_rgba(*SOIL_L[:3], 0.25 * ca); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(cx - rx * 2.6, y)
            for x in range(int(cx - rx * 2.6), int(cx + rx * 2.6) + 20, 20): ctx.line_to(x, y + 4 * math.sin(x * 0.05 + k))
            ctx.stroke()
        wt_y = base + depth * 0.82
        ctx.set_source_rgba(*WATER_D[:3], (0.25 if dry else 0.5) * ca); ctx.new_path(); ctx.rectangle(cx - rx * 2.6, wt_y, rx * 5.2, depth + s * 0.4 - (wt_y - base)); ctx.fill()
        if not dry:
            font(ctx, int(s * 0.2), "Bold")
            for j, wd in enumerate(("GROUND", "WATER")): text(ctx, wd, cx + rx * 1.75, wt_y + s * 0.36 + j * s * 0.26, A_(hexc("BFE0FF"), 0.85 * ca), align="center", spacing=2)
        # the shaft
        dd = depth * built
        ctx.set_source_rgba(*hexc("1B130C")[:3], ca); ctx.new_path(); ctx.rectangle(cx - rx * 0.8, base, rx * 1.6, dd); ctx.fill()
        for side in (-1, 1):
            for k in range(int(dd / (s * 0.28))):
                y = base + k * s * 0.28
                ctx.set_source_rgba(*(STONE if k % 2 else STONE_D)[:3], ca); ctx.new_path()
                ctx.rectangle(cx + side * rx * 0.8 - (s * 0.16 if side > 0 else 0), y + 2, s * 0.16, s * 0.24); ctx.fill()
        if water > 0 and not dry:
            wl = base + depth * (0.82 - 0.3 * water)
            hh = base + dd - wl
            if hh > 0:
                ctx.set_source_rgba(*WATER[:3], 0.9 * ca * water); ctx.new_path(); ctx.rectangle(cx - rx * 0.64, wl, rx * 1.28, hh); ctx.fill()
                ctx.set_source_rgba(1, 1, 1, 0.4 * ca * water); ctx.set_line_width(2); ctx.new_path()
                ctx.move_to(cx - rx * 0.64, wl)
                for x in range(int(cx - rx * 0.64), int(cx + rx * 0.64) + 6, 6): ctx.line_to(x, wl + 2 * math.sin(x * 0.2 + t * 5))
                ctx.stroke()
    # stone ring above ground, rising with built
    hb = s * 0.9 * clamp(built * 1.4)
    if hb > 1:
        ctx.new_path(); ctx.rectangle(cx - rx, base - hb, rx * 2, hb); ctx.clip_preserve()
        ctx.set_source_rgba(*STONE_D[:3], a); ctx.fill()
        rows = 3
        for r_ in range(rows):
            y0 = base - (r_ + 1) * s * 0.3
            for k in range(7):
                x = cx - rx + (k + (0.5 if r_ % 2 else 0)) * rx * 2 / 6 - rx / 6
                ctx.set_source_rgba(*mixc(STONE, STONE_L, _r(k, r_))[:3], a); rrect(ctx, x + 3, y0 + 3, rx * 2 / 6 - 6, s * 0.3 - 6, 5); ctx.fill()
        sh = cairo.LinearGradient(cx - rx, 0, cx + rx, 0)
        sh.add_color_stop_rgba(0, 0, 0, 0, 0.35 * a); sh.add_color_stop_rgba(0.4, 0, 0, 0, 0); sh.add_color_stop_rgba(1, 0, 0, 0, 0.4 * a)
        ctx.set_source(sh); ctx.rectangle(cx - rx, base - hb, rx * 2, hb); ctx.fill()
        ctx.reset_clip()
        # rim ellipse
        top = base - hb
        ctx.save(); ctx.translate(cx, top); SCs(ctx, 1, 0.32); ctx.new_path(); ctx.arc(0, 0, rx, 0, 6.283); ctx.restore()
        ctx.set_source_rgba(*STONE_L[:3], a); ctx.fill()
        ctx.save(); ctx.translate(cx, top + 4); SCs(ctx, 1, 0.32); ctx.new_path(); ctx.arc(0, 0, rx * 0.82, 0, 6.283); ctx.restore()
        ctx.set_source_rgba(*(WATER_D if (water > 0.3 and not dry) else hexc("140E08"))[:3], a); ctx.fill()
        if water > 0.3 and not dry:
            ctx.save(); ctx.translate(cx, top + 4); SCs(ctx, 1, 0.32); ctx.new_path(); ctx.arc(0, 0, rx * 0.5 * (0.6 + 0.4 * math.sin(t * 3)), 0, 6.283); ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 0.25 * a * water); ctx.set_line_width(2); ctx.stroke()
        # wooden frame with a pulley, once the ring is up
        fa = a * P(built, 0.75, 1.0)
        if fa > 0:
            ctx.set_source_rgba(*WOODC[:3], fa); ctx.set_line_width(s * 0.09); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for side in (-1, 1):
                ctx.new_path(); ctx.move_to(cx + side * rx * 0.95, top + 6); ctx.line_to(cx + side * rx * 0.75, top - s * 1.25); ctx.stroke()
            ctx.new_path(); ctx.move_to(cx - rx * 0.85, top - s * 1.22); ctx.line_to(cx + rx * 0.85, top - s * 1.22); ctx.stroke()
            ctx.set_source_rgba(*WOODC_D[:3], fa); ctx.new_path(); ctx.arc(cx, top - s * 1.12, s * 0.14, 0, 6.283); ctx.fill()
            # rope and bucket
            by = mix(top - s * 0.55, top + (s * 2.2 if cut > 0.5 else s * 0.1), bucket)
            ctx.set_source_rgba(*hexc("D9C4A0")[:3], fa); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(cx, top - s * 1.0); ctx.line_to(cx, by - s * 0.14); ctx.stroke()
            ctx.set_source_rgba(*hexc("A9B3C2")[:3], fa); ctx.new_path()
            ctx.move_to(cx - s * 0.18, by - s * 0.14); ctx.line_to(cx + s * 0.18, by - s * 0.14); ctx.line_to(cx + s * 0.14, by + s * 0.14); ctx.line_to(cx - s * 0.14, by + s * 0.14); ctx.close_path(); ctx.fill()
    ctx.restore()


def digger(ctx, x, base, s, t, a=1.0, ph=0.0, col=hexc("E8C35A")):
    """a worker swinging a pick-axe"""
    if a <= 0: return
    sw = math.sin(t * 5 + ph)
    ctx.save(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(s * 0.16)
    ctx.new_path(); ctx.arc(x, base - s * 1.75, s * 0.24, 0, 6.283); ctx.fill()
    ctx.new_path(); ctx.move_to(x, base - s * 1.5); ctx.line_to(x + s * 0.1 * sw, base - s * 0.8); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + s * 0.1 * sw, base - s * 0.8); ctx.line_to(x - s * 0.3, base); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + s * 0.1 * sw, base - s * 0.8); ctx.line_to(x + s * 0.35, base); ctx.stroke()
    # arms and pick
    hx = x + s * (0.4 + 0.3 * sw); hy = base - s * (1.2 + 0.4 * sw)
    ctx.new_path(); ctx.move_to(x, base - s * 1.35); ctx.line_to(hx, hy); ctx.stroke()
    ctx.set_source_rgba(*WOODC[:3], a); ctx.set_line_width(s * 0.08)
    ang = -0.9 + 0.9 * sw
    ex = hx + math.cos(ang) * s * 0.9; ey = hy + math.sin(ang) * s * 0.9
    ctx.new_path(); ctx.move_to(hx, hy); ctx.line_to(ex, ey); ctx.stroke()
    ctx.set_source_rgba(*STONE_L[:3], a); ctx.set_line_width(s * 0.1)
    px, py = -math.sin(ang), math.cos(ang)
    ctx.new_path(); ctx.move_to(ex - px * s * 0.3, ey - py * s * 0.3); ctx.line_to(ex + px * s * 0.3, ey + py * s * 0.3); ctx.stroke()
    ctx.restore()


def bucket_icon(ctx, x, y, s, a=1.0, water=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*hexc("A9B3C2")[:3], a)
    ctx.move_to(x - s * 0.5, y - s * 0.4); ctx.line_to(x + s * 0.5, y - s * 0.4); ctx.line_to(x + s * 0.38, y + s * 0.4); ctx.line_to(x - s * 0.38, y + s * 0.4); ctx.close_path(); ctx.fill()
    if water > 0:
        ctx.save(); ctx.translate(x, y - s * 0.4); SCs(ctx, 1, 0.3); ctx.new_path(); ctx.arc(0, 0, s * 0.45, 0, 6.283); ctx.restore()
        ctx.set_source_rgba(*WATER[:3], a * water); ctx.fill()
    ctx.set_source_rgba(*hexc("A9B3C2")[:3], a); ctx.set_line_width(3); ctx.new_path(); ctx.arc(x, y - s * 0.4, s * 0.5, math.pi, 2 * math.pi); ctx.stroke()


# ------------------------------------------------------------------ monthly bills
def bill(ctx, x, y, s, label, a=1.0, burn=0.0, rot=0.0, col=None, seed=0):
    """a paper bill with a label; burn 0..1 eats it from the bottom up and scatters ash"""
    if a <= 0 or burn >= 1: return
    col = col or PAPER
    w, h = s * 1.5, s * 1.0
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    top = -h / 2; bot = h / 2 - burn * h
    ctx.new_path(); ctx.move_to(-w / 2, top)
    ctx.line_to(w / 2, top); ctx.line_to(w / 2, bot)
    for k in range(9, -1, -1):
        ctx.line_to(-w / 2 + w * k / 9, bot + (6 * math.sin(k * 2.3 + seed) if burn > 0 else 0))
    ctx.close_path(); ctx.clip_preserve()
    ctx.set_source_rgba(*col[:3], a); ctx.fill()
    ctx.set_source_rgba(0.2, 0.2, 0.25, 0.35 * a); ctx.set_line_width(3)
    for k in range(3):
        ctx.new_path(); ctx.move_to(-w * 0.36, -h * 0.05 + k * h * 0.17); ctx.line_to(w * (0.36 - 0.12 * (k % 2)), -h * 0.05 + k * h * 0.17); ctx.stroke()
    font(ctx, int(s * 0.26), "Black"); text(ctx, label, 0, -h * 0.2, A_(INK, a), align="center", spacing=1)
    ctx.reset_clip()
    if burn > 0:
        ctx.new_path(); ctx.set_source_rgba(1, 0.55, 0.15, 0.85 * a * (1 - burn * 0.3)); ctx.set_line_width(4)
        ctx.move_to(-w / 2, bot)
        for k in range(1, 10): ctx.line_to(-w / 2 + w * k / 9, bot + 6 * math.sin(k * 2.3 + seed))
        ctx.stroke()
        for k in range(10):
            u = (burn * 2 + _r(k, seed)) % 1.0
            ctx.set_source_rgba(0.25, 0.22, 0.2, 0.7 * a * (1 - u)); ctx.new_path()
            ctx.arc(-w / 2 + _r(k, seed + 1) * w, bot - u * s * 1.2, 3 + _r(k, 4) * 3, 0, 6.283); ctx.fill()
    ctx.restore()


def calendar_page(ctx, x, y, s, month, a=1.0, flip=0.0):
    """a wall-calendar page; flip 0..1 tears it off upwards"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.new_path(); ctx.set_source_rgba(*hexc("D9534F")[:3], a); rrect(ctx, -s * 0.6, -s * 0.7, s * 1.2, s * 0.34, 8); ctx.fill()
    font(ctx, int(s * 0.2), "Black"); text(ctx, "MONTH", 0, -s * 0.47, A_(WHITE, a), align="center", spacing=3)
    if flip < 1:
        ctx.save(); ctx.translate(0, -s * 0.36); ctx.rotate(-0.6 * flip); ctx.translate(-flip * s * 0.4, -flip * s * 0.8)
        ctx.new_path(); ctx.set_source_rgba(*PAPER[:3], a * (1 - flip)); rrect(ctx, -s * 0.6, 0, s * 1.2, s * 1.0, 8); ctx.fill()
        font(ctx, int(s * 0.5), "Black"); text(ctx, str(month), 0, s * 0.68, A_(INK, a * (1 - flip)), align="center")
        ctx.restore()
    ctx.restore()


# ------------------------------------------------------------------ bricks, roads, rails
def brick_column(ctx, cx, base, n, a=1.0, bw=150, bh=34, p=1.0, col=BRICK, t=0.0, t0=0.0, dt=0.06):
    """a column of n brick rows (fractional top row), each row of two bricks; p reveals rows bottom-up with a drop"""
    if a <= 0: return
    full = int(n); frac = n - full
    rows = full + (1 if frac > 0.01 else 0)
    shown = p * rows
    for r_ in range(rows):
        q = clamp(shown - r_)
        if q <= 0: break
        y = base - (r_ + 1) * bh
        drop = (1 - eo3(q)) * 120
        wfrac = frac if (r_ == full and frac > 0.01) else 1.0
        ctx.save(); ctx.translate(0, -drop)
        ctx.new_path(); ctx.rectangle(cx - bw / 2, y, bw * wfrac, bh); ctx.clip()
        off = (bw / 4) if r_ % 2 else 0
        for k in range(-1, 3):
            x = cx - bw / 2 - off + k * bw / 2
            ctx.new_path(); ctx.set_source_rgba(*mixc(col, BRICK_D, 0.25 * _r(k, r_))[:3], a * clamp(q * 2)); rrect(ctx, x + 2, y + 2, bw / 2 - 4, bh - 4, 3); ctx.fill()
        ctx.restore()
        ctx.reset_clip()


def infra_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """road, rail, bridge, port, power, school"""
    if a <= 0: return
    ctx.save(); ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "road":
        ctx.move_to(x - s * 0.25, y - s * 0.6); ctx.line_to(x - s * 0.65, y + s * 0.6); ctx.line_to(x + s * 0.65, y + s * 0.6); ctx.line_to(x + s * 0.25, y - s * 0.6); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a)
        for k in range(3): ctx.new_path(); ctx.rectangle(x - s * 0.04, y - s * 0.45 + k * s * 0.38, s * 0.08, s * 0.22); ctx.fill()
    elif kind == "rail":
        for side in (-1, 1): ctx.new_path(); ctx.move_to(x + side * s * 0.2, y - s * 0.6); ctx.line_to(x + side * s * 0.55, y + s * 0.6); ctx.stroke()
        for k in range(5):
            u = k / 4; yy = y - s * 0.5 + u * s * 1.0; hw = s * (0.32 + 0.32 * u)
            ctx.new_path(); ctx.move_to(x - hw, yy); ctx.line_to(x + hw, yy); ctx.stroke()
    elif kind == "bridge":
        ctx.new_path(); ctx.move_to(x - s * 0.75, y); ctx.line_to(x + s * 0.75, y); ctx.stroke()
        ctx.new_path(); ctx.arc(x, y + s * 0.6, s * 0.6, math.pi * 1.05, math.pi * 1.95); ctx.stroke()
        for dx in (-0.45, 0, 0.45): ctx.new_path(); ctx.move_to(x + dx * s, y); ctx.line_to(x + dx * s, y + s * 0.5); ctx.stroke()
    elif kind == "port":
        ctx.new_path(); ctx.move_to(x - s * 0.7, y + s * 0.1); ctx.line_to(x + s * 0.7, y + s * 0.1); ctx.line_to(x + s * 0.5, y + s * 0.45); ctx.line_to(x - s * 0.55, y + s * 0.45); ctx.close_path(); ctx.fill()
        for k in range(3): ctx.new_path(); ctx.rectangle(x - s * 0.5 + k * s * 0.34, y - s * 0.2, s * 0.28, s * 0.26); ctx.fill()
        ctx.new_path(); ctx.move_to(x + s * 0.55, y - s * 0.1); ctx.line_to(x + s * 0.55, y - s * 0.7); ctx.line_to(x - s * 0.1, y - s * 0.7); ctx.stroke()
    elif kind == "power":
        ctx.new_path(); ctx.move_to(x - s * 0.4, y + s * 0.6); ctx.line_to(x, y - s * 0.65); ctx.line_to(x + s * 0.4, y + s * 0.6); ctx.stroke()
        for yy, hw in ((-0.35, 0.5), (-0.05, 0.4)): ctx.new_path(); ctx.move_to(x - hw * s, y + yy * s); ctx.line_to(x + hw * s, y + yy * s); ctx.stroke()
    elif kind == "school":
        ctx.new_path(); ctx.rectangle(x - s * 0.6, y - s * 0.1, s * 1.2, s * 0.7); ctx.fill()
        ctx.move_to(x - s * 0.72, y - s * 0.08); ctx.line_to(x, y - s * 0.55); ctx.line_to(x + s * 0.72, y - s * 0.08); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.rectangle(x - s * 0.12, y + s * 0.2, s * 0.24, s * 0.4); ctx.fill()
    ctx.restore()


def spend_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """day-to-day items: salary (banknote), pension (walking stick), interest (% sign), subsidy (sack)"""
    if a <= 0: return
    ctx.save(); ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "salary":
        rrect(ctx, x - s * 0.7, y - s * 0.38, s * 1.4, s * 0.76, s * 0.1); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.arc(x, y, s * 0.2, 0, 6.283); ctx.fill()
    elif kind == "pension":
        ctx.arc(x - s * 0.1, y - s * 0.55, s * 0.18, 0, 6.283); ctx.fill()
        ctx.new_path(); ctx.move_to(x - s * 0.1, y - s * 0.35); ctx.curve_to(x - s * 0.05, y - s * 0.1, x - s * 0.15, y + s * 0.1, x - s * 0.1, y + s * 0.6); ctx.stroke()
        ctx.new_path(); ctx.move_to(x - s * 0.08, y - s * 0.15); ctx.line_to(x + s * 0.3, y + s * 0.05); ctx.stroke()
        ctx.new_path(); ctx.move_to(x + s * 0.32, y - s * 0.05); ctx.line_to(x + s * 0.36, y + s * 0.62); ctx.stroke()
    elif kind == "interest":
        ctx.arc(x - s * 0.3, y - s * 0.3, s * 0.17, 0, 6.283); ctx.stroke()
        ctx.new_path(); ctx.arc(x + s * 0.3, y + s * 0.3, s * 0.17, 0, 6.283); ctx.stroke()
        ctx.new_path(); ctx.move_to(x + s * 0.45, y - s * 0.55); ctx.line_to(x - s * 0.45, y + s * 0.55); ctx.stroke()
    else:
        ctx.move_to(x - s * 0.45, y - s * 0.4); ctx.curve_to(x - s * 0.7, y + s * 0.6, x + s * 0.7, y + s * 0.6, x + s * 0.45, y - s * 0.4); ctx.close_path(); ctx.fill()
        ctx.new_path(); ctx.move_to(x - s * 0.35, y - s * 0.45); ctx.line_to(x + s * 0.35, y - s * 0.45); ctx.stroke()
    ctx.restore()


def build_road(ctx, x0, x1, y, h, built, a=1.0, t=0.0, traffic=0.0, cracks=0.0, weeds=0.0):
    """a highway strip laid from x0 towards x1; built 0..1; a paver at the end; traffic 0..1 adds trucks"""
    if a <= 0: return
    xe = mix(x0, x1, clamp(built))
    ctx.new_path(); ctx.set_source_rgba(*SOIL_L[:3], 0.5 * a); ctx.rectangle(x0, y - 4, x1 - x0, h + 8); ctx.fill()
    if xe > x0 + 1:
        ctx.set_source_rgba(*ROADC[:3], a); ctx.new_path(); ctx.rectangle(x0, y, xe - x0, h); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.8 * a)
        for k in range(int((xe - x0) / 70) + 1):
            xx = x0 + 15 + k * 70
            if xx + 34 < xe: ctx.new_path(); ctx.rectangle(xx, y + h / 2 - 3, 34, 6); ctx.fill()
        ctx.set_source_rgba(*AMBER2[:3], 0.8 * a); ctx.new_path(); ctx.rectangle(x0, y + 4, xe - x0, 3); ctx.fill(); ctx.rectangle(x0, y + h - 7, xe - x0, 3); ctx.fill()
        if cracks > 0:
            ctx.set_source_rgba(0.05, 0.05, 0.05, 0.8 * a * cracks)
            for k in range(6):
                cx = x0 + (k + 0.5) * (xe - x0) / 6; ctx.new_path(); ctx.save(); ctx.translate(cx, y + h * (0.3 + 0.4 * _r(k, 2))); SCs(ctx, 1, 0.45)
                ctx.arc(0, 0, 18 + 10 * _r(k, 3), 0, 6.283); ctx.restore(); ctx.fill()
        if weeds > 0:
            ctx.set_source_rgba(*LEAFG2[:3], a * weeds); ctx.set_line_width(3)
            for k in range(14):
                cx = x0 + _r(k, 5) * (xe - x0); cy = y + 6 + _r(k, 6) * (h - 12)
                for d in (-5, 0, 5): ctx.new_path(); ctx.move_to(cx + d, cy); ctx.line_to(cx + d * 1.8, cy - 12 * weeds); ctx.stroke()
    if 0.001 < built < 0.999:
        # paver machine at the front edge
        px = xe
        ctx.set_source_rgba(*AMBER[:3], a); ctx.new_path(); rrect(ctx, px - 20, y - 40, 120, 60, 8); ctx.fill()
        ctx.set_source_rgba(*hexc("3F6FB5")[:3], a); ctx.new_path(); rrect(ctx, px + 30, y - 78, 56, 42, 6); ctx.fill()
        ctx.set_source_rgba(0.08, 0.08, 0.1, a)
        for wx in (px + 5, px + 75): ctx.new_path(); ctx.arc(wx, y + 20, 16, 0, 6.283); ctx.fill()
        for k in range(4):
            u = (t * 1.3 + k / 4) % 1.0
            ctx.set_source_rgba(0.8, 0.8, 0.85, 0.25 * a * (1 - u)); ctx.new_path(); ctx.arc(px + 60 + u * 30, y - 90 - u * 90, 10 + u * 22, 0, 6.283); ctx.fill()


def rail_track(ctx, x0, x1, y, built, a=1.0):
    if a <= 0: return
    xe = mix(x0, x1, clamp(built))
    if xe <= x0 + 1: return
    ctx.set_source_rgba(*WOODC[:3], a)
    for k in range(int((xe - x0) / 34)):
        ctx.new_path(); ctx.rectangle(x0 + k * 34, y - 6, 18, 22); ctx.fill()
    ctx.set_source_rgba(*STONE_L[:3], a)
    ctx.new_path(); ctx.rectangle(x0, y - 2, xe - x0, 5); ctx.fill(); ctx.rectangle(x0, y + 9, xe - x0, 5); ctx.fill()


def cement_bag(ctx, x, base, s, a=1.0, label="CEMENT"):
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*hexc("C9C2B4")[:3], a)
    ctx.move_to(x - s * 0.55, base); ctx.curve_to(x - s * 0.7, base - s * 0.6, x - s * 0.5, base - s * 1.2, x - s * 0.45, base - s * 1.25)
    ctx.line_to(x + s * 0.45, base - s * 1.25); ctx.curve_to(x + s * 0.5, base - s * 1.2, x + s * 0.7, base - s * 0.6, x + s * 0.55, base); ctx.close_path(); ctx.fill()
    font(ctx, int(s * 0.24), "Black"); text(ctx, label, x, base - s * 0.55, A_(INK, a), align="center")


def steel_bundle(ctx, x, base, s, a=1.0):
    if a <= 0: return
    for r_ in range(3):
        for k in range(4 - r_):
            cx = x - s * 0.45 + k * s * 0.3 + r_ * s * 0.15; cy = base - s * 0.15 - r_ * s * 0.26
            ctx.new_path(); ctx.set_source_rgba(*hexc("8C9AB3")[:3], a); ctx.arc(cx, cy, s * 0.14, 0, 6.283); ctx.fill()
            ctx.new_path(); ctx.set_source_rgba(*hexc("4F5B70")[:3], a); ctx.arc(cx, cy, s * 0.06, 0, 6.283); ctx.fill()


def hardhat(ctx, x, base, s, a=1.0, col=hexc("E8C35A"), t=0.0, ph=0.0):
    """a builder: figure with a yellow hard hat"""
    if a <= 0: return
    bob = abs(math.sin(t * 3 + ph)) * s * 0.06
    ctx.save(); ctx.new_path(); ctx.set_source_rgba(*hexc("5B8DEF")[:3], a); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(s * 0.22)
    ctx.move_to(x, base - s * 1.45 - bob); ctx.line_to(x, base - s * 0.75 - bob); ctx.stroke()
    ctx.set_line_width(s * 0.16)
    for d in (-1, 1): ctx.new_path(); ctx.move_to(x, base - s * 0.75 - bob); ctx.line_to(x + d * s * 0.25, base); ctx.stroke()
    for d in (-1, 1): ctx.new_path(); ctx.move_to(x, base - s * 1.35 - bob); ctx.line_to(x + d * s * 0.4, base - s * 0.95 - bob); ctx.stroke()
    ctx.new_path(); ctx.set_source_rgba(*hexc("E3B98F")[:3], a); ctx.arc(x, base - s * 1.75 - bob, s * 0.22, 0, 6.283); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.arc(x, base - s * 1.82 - bob, s * 0.26, math.pi, 2 * math.pi); ctx.fill()
    ctx.rectangle(x - s * 0.34, base - s * 1.84 - bob, s * 0.68, s * 0.07); ctx.fill()
    ctx.restore()


def ledger(ctx, cx, cy, w, h, a=1.0, hi=0.0, t=0.0):
    """an open budget book: left page = monthly bills, right page = wells (things that last)"""
    if a <= 0: return
    ctx.save()
    ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, cx - w / 2 + 10, cy - h / 2 + 16, w, h, 16); ctx.fill()
    for side in (-1, 1):
        x0 = cx if side > 0 else cx - w / 2
        ctx.new_path(); ctx.set_source_rgba(*PAPER[:3], a); rrect(ctx, x0, cy - h / 2, w / 2, h, 12); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.new_path(); ctx.rectangle(cx - 4, cy - h / 2, 8, h); ctx.fill()
    font(ctx, 26, "Black")
    text(ctx, "BUDGET", cx - w / 4, cy - h / 2 + 50, A_(INK, a), align="center", spacing=4)
    text(ctx, "BUDGET", cx + w / 4, cy - h / 2 + 50, A_(INK, a), align="center", spacing=4)
    left = ("Salaries", "Pensions", "Interest", "Subsidies")
    right = ("Highways", "Railway lines", "Ports", "Power lines")
    font(ctx, 26, "Bold")
    for k, s in enumerate(left):
        y = cy - h / 2 + 120 + k * 64
        text(ctx, s, cx - w / 2 + 50, y, A_(hexc("4A4F5C"), a * (1 - 0.5 * hi)))
        ctx.set_source_rgba(0.3, 0.3, 0.35, 0.25 * a); ctx.new_path(); ctx.rectangle(cx - w / 2 + 50, y + 14, w / 2 - 100, 2); ctx.fill()
    for k, s in enumerate(right):
        y = cy - h / 2 + 120 + k * 64
        if hi > 0:
            ctx.set_source_rgba(*AMBER2[:3], 0.55 * hi * a); ctx.new_path(); ctx.rectangle(cx + 40, y - 26, (w / 2 - 90) * clamp(hi * 4 - k * 0.6), 38); ctx.fill()
        text(ctx, s, cx + 50, y, A_(INK, a))
        ctx.set_source_rgba(0.3, 0.3, 0.35, 0.25 * a); ctx.new_path(); ctx.rectangle(cx + 50, y + 14, w / 2 - 100, 2); ctx.fill()
    ctx.restore()


def magnifier(ctx, x, y, r, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("2A3550")[:3], a); ctx.set_line_width(r * 0.16); ctx.arc(x, y, r, 0, 6.283); ctx.stroke()
    ctx.set_line_width(r * 0.24); ctx.new_path(); ctx.move_to(x + r * 0.72, y + r * 0.72); ctx.line_to(x + r * 1.5, y + r * 1.5); ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ transitions
def well_cover(ctx, old, new, p, bg):
    """looking down a stone well: the ring closes over the old scene, then opens on the new one"""
    if p < 0.5:
        q = eio(p * 2); src = old
    else:
        q = 1 - eio((p - 0.5) * 2); src = new
    bg(ctx); ctx.set_source(src); ctx.paint()
    R = math.hypot(W, H) * 0.62
    r_in = R * (1 - q) + 2
    cx, cy = W / 2, H / 2
    ctx.save()
    ctx.new_path(); ctx.rectangle(-50, -50, W + 100, H + 100); ctx.arc_negative(cx, cy, r_in, 6.283, 0); ctx.clip()
    ctx.set_source_rgba(*hexc("0E0A06")[:3], 1.0); ctx.paint()
    # stone courses as rings, each a band of blocks
    band = 70
    k0 = 0
    rr = r_in
    while rr < R + band and k0 < 40:
        for j in range(int(2 * math.pi * rr / 120) + 1):
            a0 = j * 120 / rr + (0.5 * 120 / rr if k0 % 2 else 0); a1 = a0 + 112 / rr
            ctx.new_path(); ctx.arc(cx, cy, rr + band - 6, a0, a1); ctx.arc_negative(cx, cy, rr + 4, a1, a0); ctx.close_path()
            sh = clamp(0.25 + 0.6 * (rr - r_in) / (R * 0.8))
            c = mixc(hexc("2A2622"), STONE, sh * (0.7 + 0.3 * _r(j, k0)))
            ctx.set_source_rgba(*c[:3], 1.0); ctx.fill()
        rr += band; k0 += 1
    ctx.restore()
    # a dark vignette on the rim, a glint of water at the centre near the bottom of the dip
    ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.5 * clamp(1 - abs(p - 0.5) * 6)); ctx.set_line_width(4); ctx.arc(cx, cy, max(2, r_in), 0, 6.283); ctx.stroke()
    g = cairo.RadialGradient(cx, cy, r_in, cx, cy, r_in + 60)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.7); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.new_path(); ctx.arc(cx, cy, r_in + 60, 0, 6.283); ctx.fill()


def brick_cover(ctx, old, new, p, bg, bw=160, bh=54):
    """bricks are laid row by row over the old scene; then the wall drops away brick by brick to show the new one"""
    rows = int(H / bh) + 1; cols = int(W / bw) + 2
    if p < 0.5:
        bg(ctx); ctx.set_source(old); ctx.paint(); q = p * 2; build = True
    else:
        bg(ctx); ctx.set_source(new); ctx.paint(); q = (p - 0.5) * 2; build = False
    for r_ in range(rows):
        y = H - (r_ + 1) * bh
        for c in range(cols):
            off = bw / 2 if r_ % 2 else 0
            x = c * bw - off
            order = (r_ * cols + c) / (rows * cols)
            if build:
                u = clamp((q * 1.25 - order) * 6)
                if u <= 0: continue
                dy = (1 - eo3(u)) * -260; al = clamp(u * 3)
            else:
                order2 = 1 - (r_ + _r(c, r_) * 0.8) / (rows + 1)
                u = clamp((q * 1.4 - order2 * 0.9) * 3)
                if u >= 1: continue
                dy = u * u * 900; al = 1.0
            ctx.save(); ctx.translate(x + bw / 2, y + bh / 2 + dy)
            if not build: ctx.rotate((_r(c, r_ + 3) - 0.5) * 1.2 * u)
            ctx.new_path(); ctx.set_source_rgba(*MORTAR[:3], al * 0.9); ctx.rectangle(-bw / 2, -bh / 2, bw, bh); ctx.fill()
            ctx.new_path(); ctx.set_source_rgba(*mixc(BRICK, BRICK_D, 0.35 * _r(c, r_))[:3], al); rrect(ctx, -bw / 2 + 4, -bh / 2 + 4, bw - 8, bh - 8, 4); ctx.fill()
            ctx.restore()
