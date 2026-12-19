import math, cairo
from common import *
from fx import *

# video 42: pensions, explained with a mango tree
LEAF = hexc("3F9A4A"); LEAF_D = hexc("2A6E34"); LEAF_L = hexc("6CC36F")
BARK = hexc("6B4A2E"); BARK_D = hexc("4A321F")
MANGO = hexc("F6B73C"); MANGO_R = hexc("E97A3A")
SOILB = hexc("5A3E28")
CANC = hexc("8FA6C8")
OLDC = hexc("C8CFDB")
YOUNGC = hexc("E8C35A")


def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-4 else 1e-4, sy if abs(sy) > 1e-4 else 1e-4)


def _r(k, s=0):
    v = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)


# ------------------------------------------------------------------ the mango tree
_CAN = [(0, -1.0, 0.55), (-0.5, -0.82, 0.42), (0.52, -0.84, 0.42), (-0.25, -1.32, 0.42), (0.3, -1.3, 0.4),
        (-0.78, -0.62, 0.3), (0.8, -0.64, 0.3), (0.02, -1.55, 0.3), (-0.55, -1.12, 0.3), (0.58, -1.1, 0.3)]
_FRUIT = [(-0.62, -0.5), (0.5, -0.46), (-0.2, -0.62), (0.18, -0.58), (0.78, -0.72), (-0.86, -0.78), (-0.4, -0.9),
          (0.36, -0.92), (0.0, -0.78), (-0.1, -1.1), (0.62, -1.02), (-0.68, -1.0)]


def mango_tree(ctx, x, base, s, grow, a=1.0, t=0.0, fruit=0.0, shade=0.0, dry=0.0, sway=1.0):
    """grow 0 = a sapling a hand high, 1 = a full mango tree about 2.2*s tall. fruit 0..1 hangs mangoes, shade 0..1 a pool of shade"""
    if a <= 0: return
    g = clamp(grow)
    ctx.save()
    if shade > 0:
        sg = cairo.RadialGradient(x, base + 6, 4, x, base + 6, s * 1.5)
        sg.add_color_stop_rgba(0, 0, 0, 0, 0.35 * shade * a); sg.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.save(); ctx.translate(x, base + 6); ctx.scale(1, 0.22); ctx.translate(-x, -(base + 6))
        ctx.set_source(sg); ctx.new_path(); ctx.arc(x, base + 6, s * 1.5, 0, 6.283); ctx.fill(); ctx.restore()
    # soil mound
    ctx.new_path(); ctx.set_source_rgba(*SOILB[:3], a); ctx.save(); ctx.translate(x, base); ctx.scale(1, 0.25)
    ctx.arc(0, 0, s * (0.18 + 0.2 * g), math.pi, 2 * math.pi); ctx.restore(); ctx.fill()
    sw = math.sin(t * 1.3 + x * 0.01) * s * 0.025 * sway
    if g < 0.16:
        # a sapling: a thin stem and a few leaves
        q = g / 0.16
        hgt = s * (0.18 + 0.32 * q)
        ctx.new_path(); ctx.set_source_rgba(*mixc(LEAF_D, BARK, q)[:3], a); ctx.set_line_width(max(2, s * 0.025))
        ctx.move_to(x, base); ctx.curve_to(x, base - hgt * 0.4, x + sw, base - hgt * 0.7, x + sw * 1.5, base - hgt); ctx.stroke()
        for k in range(2 + int(4 * q)):
            u = 0.45 + 0.55 * (k / max(1, 1 + int(4 * q)))
            lx = x + sw * 1.5 * u; ly = base - hgt * u; side = 1 if k % 2 else -1
            leaf(ctx, lx, ly, s * (0.1 + 0.05 * q), side * 0.9 + 0.2 * math.sin(t * 2 + k), mixc(LEAF_L, hexc("9C8A52"), dry), a)
        ctx.restore(); return
    q = (g - 0.16) / 0.84
    th = s * (0.5 + 0.75 * q); tw = s * (0.05 + 0.13 * q)
    # trunk
    ctx.new_path(); ctx.set_source_rgba(*BARK[:3], a)
    ctx.move_to(x - tw * 1.3, base); ctx.curve_to(x - tw * 0.8, base - th * 0.4, x - tw * 0.7 + sw * 0.3, base - th * 0.8, x - tw * 0.5 + sw, base - th)
    ctx.line_to(x + tw * 0.5 + sw, base - th); ctx.curve_to(x + tw * 0.7 + sw * 0.3, base - th * 0.8, x + tw * 0.8, base - th * 0.4, x + tw * 1.3, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*BARK_D[:3], 0.6 * a); ctx.set_line_width(max(1.5, tw * 0.12))
    for k in range(3):
        ctx.new_path(); ctx.move_to(x - tw * 0.3 + k * tw * 0.3, base - 4); ctx.line_to(x - tw * 0.25 + k * tw * 0.3 + sw * 0.5, base - th * (0.5 + 0.1 * k)); ctx.stroke()
    # branches
    ctx.set_source_rgba(*BARK[:3], a); ctx.set_line_width(max(2, tw * 0.55))
    for side in (-1, 1):
        ctx.new_path(); ctx.move_to(x + sw, base - th * 0.85); ctx.line_to(x + side * s * 0.45 * q + sw, base - th * (1.05 + 0.1 * q)); ctx.stroke()
    # canopy, grows from a few small clumps to a full crown
    cs = s * (0.35 + 0.65 * q); cy = base - th + s * 0.15 * q
    col_d = mixc(LEAF_D, hexc("6E6438"), dry); col = mixc(LEAF, hexc("9C8A52"), dry); col_l = mixc(LEAF_L, hexc("BBA866"), dry)
    n = 4 + int(6 * q)
    for k, (dx, dy, r) in enumerate(_CAN[:n]):
        ctx.new_path(); ctx.set_source_rgba(*col_d[:3], a); ctx.arc(x + dx * cs + sw * (1 + 0.3 * k), cy + (dy + 0.6) * cs * 0.9, r * cs, 0, 6.283); ctx.fill()
    for k, (dx, dy, r) in enumerate(_CAN[:n]):
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.arc(x + dx * cs + sw * (1 + 0.3 * k) - r * cs * 0.12, cy + (dy + 0.6) * cs * 0.9 - r * cs * 0.12, r * cs * 0.86, 0, 6.283); ctx.fill()
    for k, (dx, dy, r) in enumerate(_CAN[:n]):
        ctx.new_path(); ctx.set_source_rgba(*col_l[:3], 0.55 * a); ctx.arc(x + dx * cs + sw * (1 + 0.3 * k) - r * cs * 0.3, cy + (dy + 0.6) * cs * 0.9 - r * cs * 0.32, r * cs * 0.4, 0, 6.283); ctx.fill()
    # mangoes
    if fruit > 0:
        nf = int(len(_FRUIT) * clamp(fruit) + 0.999)
        for k, (fx_, fy) in enumerate(_FRUIT[:nf]):
            u = clamp(fruit * len(_FRUIT) - k)
            mx = x + fx_ * cs + sw * 1.5; my = cy + (fy + 0.75) * cs * 0.9
            ctx.set_source_rgba(*BARK_D[:3], a * u); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(mx, my - s * 0.07); ctx.line_to(mx + 2, my - s * 0.12); ctx.stroke()
            ctx.save(); ctx.translate(mx, my); ctx.rotate(0.3 + 0.2 * math.sin(k)); SCs(ctx, u)
            gr = cairo.LinearGradient(-s * 0.05, -s * 0.07, s * 0.05, s * 0.07)
            gr.add_color_stop_rgba(0, *MANGO[:3], a); gr.add_color_stop_rgba(1, *MANGO_R[:3], a)
            ctx.set_source(gr); ctx.new_path(); ctx.scale(0.72, 1.0); ctx.arc(0, 0, s * 0.075, 0, 6.283); ctx.fill()
            ctx.restore()
    ctx.restore()


def leaf(ctx, x, y, s, ang, col, a=1.0):
    """one mango leaf, long and pointed, base at (x, y)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(0, 0); ctx.curve_to(s * 0.4, -s * 0.28, s * 1.1, -s * 0.22, s * 1.5, 0); ctx.curve_to(s * 1.1, s * 0.22, s * 0.4, s * 0.28, 0, 0); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.set_line_width(max(1, s * 0.05)); ctx.new_path(); ctx.move_to(s * 0.05, 0); ctx.line_to(s * 1.35, 0); ctx.stroke()
    ctx.restore()


def watering_can(ctx, x, y, s, a=1.0, tilt=0.0, pour=0.0, t=0.0, col=hexc("6FA8DC")):
    """a watering can, body centre (x, y); tilt in radians; pour 0..1 shows drops falling from the spout"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, -s * 0.5, -s * 0.38, s, s * 0.76, s * 0.14); ctx.fill()
    ctx.set_line_width(s * 0.1); ctx.new_path(); ctx.move_to(s * 0.45, s * 0.1); ctx.line_to(s * 1.05, -s * 0.45); ctx.stroke()
    ctx.new_path(); rrect(ctx, s * 0.96, -s * 0.56, s * 0.2, s * 0.14, 4); ctx.fill()
    ctx.set_line_width(s * 0.08); ctx.new_path(); ctx.arc(-s * 0.1, -s * 0.4, s * 0.3, math.pi * 1.05, math.pi * 1.95); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.new_path(); rrect(ctx, -s * 0.4, -s * 0.28, s * 0.18, s * 0.5, s * 0.06); ctx.fill()
    sx, sy = s * 1.12, -s * 0.48
    ctx.restore()
    if pour > 0:
        c, sn = math.cos(tilt), math.sin(tilt)
        px = x + sx * c - sy * sn; py = y + sx * sn + sy * c
        for k in range(9):
            u = ((t * 1.8 + k / 9) % 1.0)
            dx = (k % 3 - 1) * s * 0.06 + u * s * 0.15
            ctx.new_path(); ctx.set_source_rgba(*hexc("8FD0FF")[:3], 0.85 * pour * a * (1 - u * 0.5))
            ctx.arc(px + dx, py + u * s * 1.6, s * 0.035, 0, 6.283); ctx.fill()


def elder(ctx, x, base, s, a=1.0, col=OLDC, sit=0.0, bob=0.0):
    """an older person with a stick; sit 0..1 lowers into a sitting pose on a low stool"""
    if a <= 0: return
    from obj7 import figure
    if sit <= 0.01:
        figure(ctx, x, base, s, col, a, prop="cane", bob=bob); return
    # sitting: head, body, bent legs, a little stool
    y = base
    ctx.set_source_rgba(*hexc("8A5A34")[:3], a); ctx.new_path(); ctx.rectangle(x - s * 0.4, y - s * 0.55, s * 0.8, s * 0.12); ctx.fill()
    ctx.rectangle(x - s * 0.35, y - s * 0.45, s * 0.08, s * 0.45); ctx.rectangle(x + s * 0.27, y - s * 0.45, s * 0.08, s * 0.45); ctx.fill()
    ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); ctx.arc(x, y - s * 1.55 - bob, s * 0.26, 0, 6.283); ctx.fill()
    ctx.new_path(); rrect(ctx, x - s * 0.3, y - s * 1.25 - bob, s * 0.6, s * 0.72, s * 0.12); ctx.fill()
    ctx.new_path(); ctx.rectangle(x, y - s * 0.65, s * 0.6, s * 0.22); ctx.fill()
    ctx.new_path(); ctx.rectangle(x + s * 0.42, y - s * 0.6, s * 0.2, s * 0.6); ctx.fill()
    ctx.set_line_width(s * 0.07); ctx.new_path(); ctx.move_to(x + s * 0.9, y); ctx.line_to(x + s * 0.75, y - s * 1.1); ctx.stroke()


def branch_tree(ctx, x, base, ln, depth, prog, a=1.0, t=0.0, col=BARK, leafcol=LEAF_L, spread=0.42, coins=False):
    """a tree that branches again and again: level i grows when prog passes i; leaves (or coins) at the tips once prog > depth"""
    if a <= 0: return
    def br(x0, y0, ang, L_, lvl, k):
        q = clamp(prog - lvl)
        if q <= 0: return
        x1 = x0 + math.sin(ang) * L_ * eo3(q); y1 = y0 - math.cos(ang) * L_ * eo3(q)
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, 14 * (0.68 ** lvl))); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
        if lvl + 1 < depth:
            sw = 0.04 * math.sin(t * 1.4 + lvl + k)
            br(x1, y1, ang - spread + sw, L_ * 0.74, lvl + 1, k * 2)
            br(x1, y1, ang + spread + sw, L_ * 0.74, lvl + 1, k * 2 + 1)
        else:
            lq = clamp((prog - depth) * 2 - _r(k, lvl) * 0.6)
            if lq > 0:
                if coins:
                    ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a * lq); ctx.arc(x1, y1, 11 * eback(lq), 0, 6.283); ctx.fill()
                else:
                    for j in range(3):
                        leaf(ctx, x1, y1, 16 * eback(lq), ang - 1.6 + j * 1.1 + 0.2 * math.sin(t * 2 + k), leafcol, a * lq)
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    br(x, base, 0.0, ln, 0, 1)
    ctx.restore()


def coin_stack(ctx, x, base, n, r, a=1.0, p=1.0, col=AMBER):
    """n flat coins stacked; p 0..1 drops them in"""
    if a <= 0: return
    m = n * clamp(p)
    for k in range(int(math.ceil(m))):
        u = clamp(m - k)
        y = base - k * r * 0.32 - (1 - eo3(u)) * 120
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32)
        ctx.new_path(); ctx.set_source_rgba(*mixc(col, hexc("6B4A10"), 0.4)[:3], a * clamp(u * 3)); ctx.arc(0, 0.9 * r * 0.32 / 0.32 * 0.0 + 0, r, 0, 6.283); ctx.fill()
        ctx.restore()
        ctx.save(); ctx.translate(x, y - r * 0.12); ctx.scale(1, 0.32)
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a * clamp(u * 3)); ctx.arc(0, 0, r, 0, 6.283); ctx.fill()
        ctx.restore()


def money_pot(ctx, cx, base, s, fill=0.0, a=1.0, label=None):
    """a round clay pot (matka) filling with coins up to fill 0..1"""
    if a <= 0: return
    ctx.save()
    ctx.new_path(); ctx.set_source_rgba(*hexc("B5643A")[:3], a)
    ctx.move_to(cx - s * 0.35, base - s * 1.1); ctx.curve_to(cx - s * 1.1, base - s * 0.95, cx - s * 0.9, base, cx - s * 0.3, base)
    ctx.line_to(cx + s * 0.3, base); ctx.curve_to(cx + s * 0.9, base, cx + s * 1.1, base - s * 0.95, cx + s * 0.35, base - s * 1.1); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.set_source_rgba(*hexc("8E4329")[:3], a); rrect(ctx, cx - s * 0.42, base - s * 1.22, s * 0.84, s * 0.16, 6); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.new_path(); ctx.arc(cx - s * 0.35, base - s * 0.62, s * 0.18, 0, 6.283); ctx.fill()
    # band
    ctx.set_source_rgba(*hexc("E8C35A")[:3], 0.7 * a); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(cx - s * 0.82, base - s * 0.62); ctx.curve_to(cx - s * 0.3, base - s * 0.52, cx + s * 0.3, base - s * 0.52, cx + s * 0.82, base - s * 0.62); ctx.stroke()
    if fill > 0:
        for k in range(int(6 * fill)):
            ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(cx - s * 0.25 + (k % 3) * s * 0.25, base - s * 1.24 - (k // 3) * s * 0.12, s * 0.1, math.pi, 2 * math.pi); ctx.fill()
    if label:
        font(ctx, int(s * 0.2), "Black"); text(ctx, label, cx, base - s * 0.25, A_(hexc("FFF4E0"), a), align="center", spacing=2)
    ctx.restore()


def age_line(ctx, x0, x1, y, lo, hi, a=1.0, marks=(18, 40, 60), band=None, bp=1.0, col=AMBER, label=None, h=26):
    """a ruler of ages lo..hi; band=(a0, a1) highlights a range, bp 0..1 grows it"""
    if a <= 0: return
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    ctx.new_path(); ctx.set_source_rgba(*hexc("22324F")[:3], a); rrect(ctx, x0, y, x1 - x0, h, h / 2); ctx.fill()
    if band and bp > 0:
        xa, xb = X(band[0]), X(band[1])
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a); rrect(ctx, xa, y, (xb - xa) * eo3(clamp(bp)), h, h / 2); ctx.fill()
        if label: label_(ctx, label, (xa + xb) / 2, y - 22, a * clamp(bp * 2 - 1), col)
    font(ctx, 24, "Black")
    for v in marks:
        xx = X(v)
        ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.rectangle(xx - 1.5, y + h, 3, 12); ctx.fill()
        text(ctx, str(v), xx, y + h + 42, A_(WHITE, a), align="center")


def label_(ctx, s, x, y, a, col=WHITE, size=26):
    if a <= 0: return
    font(ctx, size, "Black"); text(ctx, s, x, y, A_(col, a), align="center", spacing=3)


def shop_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """farm, shop or small workshop icon centred on (x, y)"""
    if a <= 0: return
    ctx.save(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.07); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "farm":
        ctx.new_path(); ctx.arc(x + s * 0.25, y - s * 0.25, s * 0.16, 0, 6.283); ctx.fill()
        for k in range(4):
            xx = x - s * 0.4 + k * s * 0.22
            ctx.new_path(); ctx.move_to(xx, y + s * 0.4); ctx.line_to(xx, y); ctx.stroke()
            ctx.new_path(); ctx.move_to(xx, y + s * 0.1); ctx.line_to(xx - s * 0.08, y - s * 0.02); ctx.stroke()
            ctx.new_path(); ctx.move_to(xx, y + s * 0.18); ctx.line_to(xx + s * 0.08, y + s * 0.06); ctx.stroke()
        ctx.new_path(); ctx.move_to(x - s * 0.5, y + s * 0.42); ctx.line_to(x + s * 0.5, y + s * 0.42); ctx.stroke()
    elif kind == "shop":
        ctx.new_path(); rrect(ctx, x - s * 0.45, y - s * 0.1, s * 0.9, s * 0.52, 4); ctx.stroke()
        for k in range(5):
            ctx.new_path(); ctx.set_source_rgba(*(AMBER if k % 2 else col)[:3], a)
            ctx.move_to(x - s * 0.5 + k * s * 0.2, y - s * 0.12); ctx.line_to(x - s * 0.3 + k * s * 0.2, y - s * 0.12); ctx.line_to(x - s * 0.3 + k * s * 0.2, y - s * 0.38); ctx.line_to(x - s * 0.5 + k * s * 0.2, y - s * 0.38); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.rectangle(x - s * 0.12, y + s * 0.12, s * 0.24, s * 0.3); ctx.fill()
    else:   # small workshop: a gear and a hammer
        ctx.new_path()
        for k in range(16):
            ang = k * math.pi / 8; r = s * (0.32 if k % 2 == 0 else 0.24)
            (ctx.move_to if k == 0 else ctx.line_to)(x - s * 0.1 + r * math.cos(ang), y + r * math.sin(ang))
        ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*hexc("0A1224")[:3], a); ctx.new_path(); ctx.arc(x - s * 0.1, y, s * 0.1, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.move_to(x + s * 0.2, y + s * 0.42); ctx.line_to(x + s * 0.5, y - s * 0.15); ctx.stroke()
        ctx.new_path(); rrect(ctx, x + s * 0.36, y - s * 0.32, s * 0.3, s * 0.16, 3); ctx.fill()
    ctx.restore()


def life_bar(ctx, x0, y, wpx, work_y, old_y, a=1.0, ext=0.0, h=60):
    """a life as a bar: working years in amber, old age in blue; ext adds extra years of old age (dashed)"""
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, x0, y, work_y * wpx, h, 12); ctx.fill()
    font(ctx, 26, "Black"); text(ctx, "WORKING YEARS", x0 + work_y * wpx / 2, y + h / 2 + 9, A_(INK, a), align="center", spacing=2)
    xo = x0 + work_y * wpx + 8
    ctx.new_path(); ctx.set_source_rgba(*CANC[:3], a); rrect(ctx, xo, y, old_y * wpx, h, 12); ctx.fill()
    text(ctx, "OLD AGE", xo + old_y * wpx / 2, y + h / 2 + 9, A_(INK, a), align="center", spacing=2)
    if ext > 0:
        xe = xo + old_y * wpx + 8
        ctx.new_path(); ctx.set_source_rgba(*CANC[:3], 0.35 * a); rrect(ctx, xe, y, ext * wpx, h, 12); ctx.fill()
        ctx.set_source_rgba(*CANC[:3], a); ctx.set_line_width(3); ctx.set_dash([10, 7]); ctx.new_path(); rrect(ctx, xe, y, ext * wpx, h, 12); ctx.stroke(); ctx.set_dash([])


# ------------------------------------------------------------------ transition: a gust of mango leaves
def leaf_cover(ctx, old, new, p, bg):
    """a gust of mango leaves blows across the frame from left to right; the new scene is left behind it"""
    e = eio(p)
    edge = -500 + e * (W + 1000)
    bg(ctx)
    ctx.save(); ctx.rectangle(edge, -10, W + 600, H + 20); ctx.clip(); ctx.set_source(old); ctx.paint(); ctx.restore()
    ctx.save(); ctx.rectangle(-10, -10, max(0, edge + 10), H + 20); ctx.clip(); ctx.set_source(new); ctx.paint(); ctx.restore()
    # a green wash along the edge
    g = cairo.LinearGradient(edge - 420, 0, edge + 260, 0)
    g.add_color_stop_rgba(0, *LEAF_D[:3], 0.0); g.add_color_stop_rgba(0.55, *LEAF_D[:3], 0.55); g.add_color_stop_rgba(0.8, *LEAF_D[:3], 0.75); g.add_color_stop_rgba(1, *LEAF_D[:3], 0.0)
    ctx.set_source(g); ctx.rectangle(edge - 420, 0, 680, H); ctx.fill()
    for k in range(150):
        rx = _r(k, 1); ry = _r(k, 2); rs = _r(k, 3)
        x = edge - 520 + rx * 820 + math.sin(p * 9 + k) * 30
        y = ry * (H + 160) - 80 + math.sin(p * 6 + k * 0.7) * 60
        s = 26 + rs * 46
        col = (LEAF, LEAF_L, LEAF_D, hexc("9CCB5A"))[k % 4]
        leaf(ctx, x, y, s, p * 12 * (0.5 + rs) + k, col, 0.95)
    for k in range(10):
        x = edge - 300 + _r(k, 5) * 500; y = _r(k, 6) * H
        ctx.save(); ctx.translate(x, y); ctx.rotate(p * 8 + k); ctx.scale(0.72, 1.0)
        ctx.new_path(); ctx.set_source_rgba(*MANGO[:3], 0.95); ctx.arc(0, 0, 18, 0, 6.283); ctx.fill(); ctx.restore()
