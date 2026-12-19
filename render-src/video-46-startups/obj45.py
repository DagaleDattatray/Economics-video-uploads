import math, cairo
from common import *
from fx import rtext, rw

def SCx(ctx, sx, sy):
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

BOX = hexc("2F6FB0"); BOX_D = hexc("1C4775"); BOX_L = hexc("6FA6DC")
ROOF = hexc("B8553A"); ROOF_D = hexc("7C3324"); WALL5 = hexc("E6D7B8"); WALL5_D = hexc("B19F7C")
LEAF = hexc("3F8E4A"); LEAF_D = hexc("2A6434"); BARK = hexc("6B4529")
LAV = hexc("B9A6D6")
SAFE = hexc("7BD389")


def _r(k, s=0):
    x = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return x - math.floor(x)


def common_box(ctx, cx, base, w, h, a=1.0, fill=0.0, open_=0.0, t=0.0, label="COMMON BOX", amount=None, shake=0.0, lowcol=None):
    """a blue painted steel collection box with a slot, a padlock and a glass strip that shows the notes inside.
    fill 0..1 = how full; open_ lifts the lid; amount = text on the brass plate"""
    if a <= 0 or w <= 2: return
    ctx.save(); ctx.translate(cx + shake * math.sin(t * 60), base)
    x0 = -w / 2; top = -h
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.new_path(); ctx.save(); ctx.translate(0, 6); SCx(ctx, 1, 0.12); ctx.arc(0, 0, w * 0.62, 0, 6.283); ctx.restore(); ctx.fill()
    g = cairo.LinearGradient(x0, 0, x0 + w, 0)
    g.add_color_stop_rgba(0, *BOX_D[:3], a); g.add_color_stop_rgba(0.25, *BOX[:3], a); g.add_color_stop_rgba(0.75, *BOX[:3], a); g.add_color_stop_rgba(1, *BOX_D[:3], a)
    ctx.set_source(g); ctx.new_path(); rrect(ctx, x0, top, w, h, w * 0.04); ctx.fill()
    # glass strip
    gx, gy, gw, gh = x0 + w * 0.12, top + h * 0.3, w * 0.76, h * 0.46
    ctx.set_source_rgba(0.03, 0.06, 0.12, a); ctx.new_path(); rrect(ctx, gx, gy, gw, gh, 8); ctx.fill()
    f = clamp(fill)
    if f > 0:
        fh = gh * f
        ctx.save(); ctx.new_path(); rrect(ctx, gx, gy, gw, gh, 8); ctx.clip()
        col = lowcol if (lowcol is not None) else LAV
        n = int(14 * f) + 1
        for k in range(n):
            yy = gy + gh - (k + 1) * gh / 14
            if yy < gy + gh - fh - 2: break
            ctx.set_source_rgba(*mixc(col, WHITE, 0.15 * (k % 2))[:3], a); ctx.new_path()
            rrect(ctx, gx + 6 + 8 * _r(k, 3), yy, gw - 12 - 8 * _r(k, 4), gh / 14 - 2, 3); ctx.fill()
        ctx.restore()
    ctx.set_source_rgba(*WHITE[:3], 0.12 * a); ctx.new_path(); ctx.move_to(gx + gw * 0.1, gy); ctx.line_to(gx + gw * 0.3, gy); ctx.line_to(gx + gw * 0.15, gy + gh); ctx.line_to(gx - gw * 0.05 + gw * 0.05, gy + gh); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*BOX_L[:3], 0.8 * a); ctx.set_line_width(3); ctx.new_path(); rrect(ctx, gx, gy, gw, gh, 8); ctx.stroke()
    # label band
    font(ctx, max(8, w * 0.085), "Black"); text(ctx, label, 0, top + h * 0.2, A_(WHITE, a), align="center", spacing=max(1, w * 0.01))
    # brass plate with amount
    if amount:
        ctx.set_source_rgba(*hexc("D4A64A")[:3], a); ctx.new_path(); rrect(ctx, -w * 0.32, top + h * 0.81, w * 0.64, h * 0.13, 6); ctx.fill()
        font(ctx, max(8, h * 0.085), "Black"); rtext(ctx, amount, 0, top + h * 0.905, A_(INK, a), align="center")
    # lid
    ctx.save(); ctx.translate(x0, top); ctx.rotate(-1.1 * eo3(clamp(open_)))
    ctx.set_source_rgba(*BOX_L[:3], a); ctx.new_path(); rrect(ctx, -w * 0.03, -h * 0.09, w * 1.06, h * 0.11, 6); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); rrect(ctx, w * 0.32, -h * 0.055, w * 0.36, h * 0.035, 3); ctx.fill()
    ctx.restore()
    # padlock
    if open_ < 0.2:
        pa = a * (1 - open_ * 5)
        ctx.set_source_rgba(*hexc("C9CFD9")[:3], pa); ctx.set_line_width(max(2, w * 0.018)); ctx.new_path(); ctx.arc(w * 0.38, top + h * 0.06, w * 0.035, math.pi, 0); ctx.stroke()
        ctx.set_source_rgba(*hexc("D4A64A")[:3], pa); ctx.new_path(); rrect(ctx, w * 0.335, top + h * 0.06, w * 0.09, w * 0.07, 3); ctx.fill()
    ctx.restore()


def bungalow(ctx, cx, base, s, a=1.0, lit=0.6, dmg=0.0, col=None, t=0.0, fixed=0.0):
    """a small family house with a tiled roof; dmg 0..1 breaks the roof, fixed 0..1 shows new tiles"""
    if a <= 0 or s <= 1: return
    col = col or WALL5
    ctx.save(); ctx.translate(cx, base)
    w = s * 1.3; hh = s * 0.8
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.rectangle(-w / 2, -hh, w, hh); ctx.fill()
    ctx.set_source_rgba(*WALL5_D[:3], a); ctx.new_path(); ctx.rectangle(-w / 2, -hh * 0.1, w, hh * 0.1); ctx.fill()
    ctx.set_source_rgba(*hexc("5A3A22")[:3], a); ctx.new_path(); rrect(ctx, -s * 0.13, -hh * 0.62, s * 0.26, hh * 0.62, 4); ctx.fill()
    for sx in (-1, 1):
        ctx.set_source_rgba(*mixc(hexc("26344F"), hexc("FFCF6B"), lit)[:3], a); ctx.new_path(); ctx.rectangle(sx * s * 0.42 - s * 0.12, -hh * 0.7, s * 0.24, s * 0.22); ctx.fill()
    # roof
    rh = s * 0.55; ov = s * 0.12
    ctx.set_source_rgba(*ROOF[:3], a); ctx.new_path(); ctx.move_to(-w / 2 - ov, -hh); ctx.line_to(0, -hh - rh); ctx.line_to(w / 2 + ov, -hh); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*ROOF_D[:3], a); ctx.set_line_width(max(1, s * 0.02))
    for k in range(1, 5):
        u = k / 5; y = -hh - rh * (1 - u); xx = (w / 2 + ov) * u
        ctx.new_path(); ctx.move_to(-xx, y); ctx.line_to(xx, y); ctx.stroke()
    d = clamp(dmg) * (1 - clamp(fixed))
    if d > 0:
        ctx.set_source_rgba(0.04, 0.05, 0.08, a * d); ctx.new_path()
        ctx.move_to(s * 0.05, -hh - rh * 0.85); ctx.line_to(s * 0.38, -hh - rh * 0.4); ctx.line_to(s * 0.55, -hh - rh * 0.05)
        ctx.line_to(s * 0.3, -hh - rh * 0.02); ctx.line_to(s * 0.18, -hh - rh * 0.35); ctx.line_to(-s * 0.02, -hh - rh * 0.55); ctx.close_path(); ctx.fill()
        for k in range(6):
            fx_ = s * (0.1 + 0.08 * k); fy = -hh + s * 0.1 * d * (1 + _r(k, 2)) * 3
            ctx.save(); ctx.translate(fx_, min(-4, fy)); ctx.rotate(_r(k, 5) * 2)
            ctx.set_source_rgba(*ROOF[:3], a * d); ctx.new_path(); ctx.rectangle(-s * 0.04, -s * 0.02, s * 0.08, s * 0.04); ctx.fill(); ctx.restore()
    if fixed > 0 and dmg > 0:
        ctx.set_source_rgba(*hexc("E07A55")[:3], a * clamp(fixed)); ctx.new_path()
        ctx.move_to(s * 0.05, -hh - rh * 0.85); ctx.line_to(s * 0.38, -hh - rh * 0.4); ctx.line_to(s * 0.55, -hh - rh * 0.05)
        ctx.line_to(s * 0.3, -hh - rh * 0.02); ctx.line_to(s * 0.18, -hh - rh * 0.35); ctx.line_to(-s * 0.02, -hh - rh * 0.55); ctx.close_path(); ctx.fill()
    ctx.restore()


def big_tree(ctx, x, base, s, a=1.0, ang=0.0, t=0.0, sway=0.0):
    """a tall neem-like tree; ang rotates it about its foot (positive = falls right)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.rotate(ang + sway * 0.02 * math.sin(t * 3))
    ctx.set_source_rgba(*BARK[:3], a); ctx.new_path()
    ctx.move_to(-s * 0.07, 0); ctx.line_to(-s * 0.04, -s * 0.75); ctx.line_to(s * 0.04, -s * 0.75); ctx.line_to(s * 0.07, 0); ctx.close_path(); ctx.fill()
    ctx.set_line_width(s * 0.03); ctx.set_source_rgba(*BARK[:3], a)
    ctx.new_path(); ctx.move_to(0, -s * 0.55); ctx.line_to(-s * 0.18, -s * 0.78); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, -s * 0.6); ctx.line_to(s * 0.2, -s * 0.82); ctx.stroke()
    for k in range(9):
        ang2 = k / 9 * 6.283; r = s * (0.17 + 0.05 * _r(k, 1))
        cxk = math.cos(ang2) * s * 0.2; cyk = -s * 0.86 + math.sin(ang2) * s * 0.13
        ctx.set_source_rgba(*(LEAF if k % 2 else LEAF_D)[:3], a); ctx.new_path(); ctx.arc(cxk, cyk, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*LEAF[:3], a); ctx.new_path(); ctx.arc(0, -s * 0.88, s * 0.2, 0, 6.283); ctx.fill()
    ctx.restore()


def house_dot(ctx, x, y, s, a=1.0, state=0, pop=1.0, paid=0.0):
    """tiny house icon for a grid of 100 families. state 0 normal, 1 hit (red), 2 safe (green)"""
    if a <= 0 or pop <= 0.01: return
    ctx.save(); ctx.translate(x, y); SCx(ctx, pop, pop)
    col = {0: hexc("8FA3C4"), 1: CORAL, 2: SAFE}[state]
    ctx.set_source_rgba(*col[:3], a); ctx.new_path()
    ctx.move_to(-s * 0.5, -s * 0.05); ctx.line_to(0, -s * 0.5); ctx.line_to(s * 0.5, -s * 0.05); ctx.line_to(s * 0.38, -s * 0.05)
    ctx.line_to(s * 0.38, s * 0.42); ctx.line_to(-s * 0.38, s * 0.42); ctx.line_to(-s * 0.38, -s * 0.05); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("1A2640")[:3], a); ctx.new_path(); ctx.rectangle(-s * 0.1, s * 0.12, s * 0.2, s * 0.3); ctx.fill()
    if paid > 0:
        ctx.set_source_rgba(*LAV[:3], a * paid); ctx.new_path(); rrect(ctx, s * 0.18, -s * 0.62, s * 0.5, s * 0.26, 2); ctx.fill()
    ctx.restore()


def people_dots(ctx, x0, y0, cols, rows, gap, r, a=1.0, red=(), red_p=0.0, pop_p=1.0, col=None):
    """a crowd shown as dots; the indexes in red light up coral with red_p"""
    if a <= 0: return
    col = col or hexc("54688F"); n = cols * rows
    for k in range(n):
        q = clamp(pop_p * 1.6 - (k / n) * 0.6)
        if q <= 0: continue
        cx = x0 + (k % cols) * gap; cy = y0 + (k // cols) * gap
        c = mixc(col, CORAL, red_p) if k in red else col
        rr = r * (1 + (0.6 * red_p if k in red else 0))
        ctx.set_source_rgba(*c[:3], a * q); ctx.new_path(); ctx.arc(cx, cy, rr, 0, 6.283); ctx.fill()


def risk_icon(ctx, kind, x, y, s, a=1.0, col=CORAL):
    """fire, crash or illness as small line icons"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, s * 0.08)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path()
    if kind == "fire":
        ctx.move_to(0, s * 0.5); ctx.curve_to(-s * 0.45, s * 0.45, -s * 0.45, -s * 0.05, -s * 0.1, -s * 0.5)
        ctx.curve_to(-s * 0.05, -s * 0.15, s * 0.15, -s * 0.15, s * 0.15, -s * 0.3); ctx.curve_to(s * 0.5, 0, s * 0.45, s * 0.45, 0, s * 0.5); ctx.fill()
    elif kind == "crash":
        rrect(ctx, -s * 0.5, -s * 0.1, s, s * 0.32, s * 0.08); ctx.fill()
        ctx.new_path(); ctx.move_to(-s * 0.3, -s * 0.1); ctx.line_to(-s * 0.15, -s * 0.35); ctx.line_to(s * 0.2, -s * 0.35); ctx.line_to(s * 0.35, -s * 0.1); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a)
        for sx in (-0.28, 0.28): ctx.new_path(); ctx.arc(s * sx, s * 0.24, s * 0.1, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.move_to(s * 0.55, -s * 0.45); ctx.line_to(s * 0.62, -s * 0.2); ctx.stroke()
        ctx.new_path(); ctx.move_to(s * 0.7, -s * 0.35); ctx.line_to(s * 0.58, -s * 0.12); ctx.stroke()
    else:
        rrect(ctx, -s * 0.5, -s * 0.15, s, s * 0.4, s * 0.06); ctx.fill()
        ctx.new_path(); ctx.arc(-s * 0.3, -s * 0.3, s * 0.13, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*WHITE[:3], a); ctx.new_path(); ctx.rectangle(s * 0.12, -s * 0.48, s * 0.08, s * 0.28); ctx.fill()
        ctx.new_path(); ctx.rectangle(s * 0.02, -s * 0.38, s * 0.28, s * 0.08); ctx.fill()
    ctx.restore()


def scheme_card(ctx, cx, cy, w, h, a=1.0, title="", cover="", price="", col=BLUE, icon="life", count=None, old_price=None, strike_p=0.0, rot=0.0):
    """a ticket-like scheme card: name, the cover it gives, and the yearly price on a tear-off stub"""
    if a <= 0 or w <= 2: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    x0 = -w / 2; y0 = -h / 2; stub = w * 0.3
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.new_path(); rrect(ctx, x0 + 6, y0 + 8, w, h, 18); ctx.fill()
    ctx.set_source_rgba(*hexc("142443")[:3], a); ctx.new_path(); rrect(ctx, x0, y0, w, h, 18); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); rrect(ctx, x0, y0, w, h * 0.2, 18); ctx.fill(); ctx.rectangle(x0, y0 + h * 0.1, w, h * 0.1); ctx.fill()
    font(ctx, h * 0.085, "Black"); text(ctx, title, x0 + 26, y0 + h * 0.135, A_(INK, a), spacing=3)
    # perforation
    ctx.set_source_rgba(*MUTED[:3], 0.6 * a)
    for k in range(12):
        yy = y0 + h * 0.24 + k * h * 0.065; ctx.new_path(); ctx.arc(x0 + w - stub, yy, 3, 0, 6.283); ctx.fill()
    # icon
    ix, iy, s = x0 + w * 0.17, y0 + h * 0.58, h * 0.32
    ctx.set_source_rgba(*col[:3], a)
    if icon == "life":
        ctx.new_path(); ctx.arc(ix, iy - s * 0.35, s * 0.18, 0, 6.283); ctx.fill()
        ctx.new_path(); rrect(ctx, ix - s * 0.28, iy - s * 0.12, s * 0.56, s * 0.55, s * 0.2); ctx.fill()
        ctx.set_source_rgba(*col[:3], a * 0.6); ctx.new_path(); ctx.arc(ix + s * 0.42, iy - s * 0.15, s * 0.13, 0, 6.283); ctx.fill()
        ctx.new_path(); rrect(ctx, ix + s * 0.25, iy + s * 0.02, s * 0.36, s * 0.38, s * 0.14); ctx.fill()
    else:
        ctx.set_line_width(s * 0.1); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.new_path()
        ctx.move_to(ix, iy - s * 0.5); ctx.line_to(ix + s * 0.42, iy - s * 0.32); ctx.curve_to(ix + s * 0.42, iy + s * 0.1, ix + s * 0.22, iy + s * 0.38, ix, iy + s * 0.5)
        ctx.curve_to(ix - s * 0.22, iy + s * 0.38, ix - s * 0.42, iy + s * 0.1, ix - s * 0.42, iy - s * 0.32); ctx.close_path(); ctx.stroke()
        ctx.new_path(); ctx.move_to(ix - s * 0.15, iy); ctx.line_to(ix - s * 0.02, iy + s * 0.14); ctx.line_to(ix + s * 0.2, iy - s * 0.14); ctx.stroke()
    font(ctx, h * 0.07, "Bold"); text(ctx, "COVER", x0 + w * 0.33, y0 + h * 0.4, A_(MUTED, a), spacing=3)
    font(ctx, h * 0.13, "Black"); rtext(ctx, cover, x0 + w * 0.33, y0 + h * 0.58, A_(WHITE, a))
    if count:
        font(ctx, h * 0.06, "Bold"); text(ctx, count, x0 + w * 0.06, y0 + h * 0.93, A_(col, a), spacing=2)
    font(ctx, h * 0.065, "Bold"); text(ctx, "PER YEAR", x0 + w - stub / 2, y0 + h * 0.4, A_(MUTED, a), align="center", spacing=3)
    if old_price:
        font(ctx, h * 0.1, "Black"); ow = rw(ctx, old_price)
        rtext(ctx, old_price, x0 + w - stub / 2, y0 + h * 0.56, A_(MUTED, a * (1 - 0.4 * strike_p)), align="center")
        if strike_p > 0:
            ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(5); ctx.new_path()
            ctx.move_to(x0 + w - stub / 2 - ow / 2 - 6, y0 + h * 0.53); ctx.line_to(x0 + w - stub / 2 - ow / 2 - 6 + (ow + 12) * clamp(strike_p), y0 + h * 0.53); ctx.stroke()
        font(ctx, h * 0.15, "Black"); rtext(ctx, price, x0 + w - stub / 2, y0 + h * 0.8, A_(AMBER2, a * clamp(strike_p * 2 - 0.6)), align="center")
    else:
        font(ctx, h * 0.15, "Black"); rtext(ctx, price, x0 + w - stub / 2, y0 + h * 0.66, A_(AMBER2, a), align="center")
    ctx.restore()


def promise_slip(ctx, cx, cy, w, h, a=1.0, fine=0.0, stamp_p=0.0, rot=0.0, t=0.0):
    """an insurance policy page: a big promise line and a block of fine print; stamp_p shows a refused stamp"""
    if a <= 0 or w <= 2: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.new_path(); rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, 10); ctx.fill()
    ctx.set_source_rgba(*hexc("F4EEDC")[:3], a); ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.fill()
    font(ctx, h * 0.06, "Black"); text(ctx, "POLICY", -w / 2 + w * 0.08, -h / 2 + h * 0.11, A_(hexc("2F6FB0"), a), spacing=4)
    font(ctx, h * 0.075, "Black"); text(ctx, "WE WILL PAY", -w / 2 + w * 0.08, -h / 2 + h * 0.23, A_(INK, a))
    ctx.set_source_rgba(*INK[:3], 0.55 * a)
    for k in range(5):
        ctx.new_path(); ctx.rectangle(-w / 2 + w * 0.08, -h / 2 + h * (0.31 + 0.05 * k), w * (0.8 - 0.1 * (k % 2)), h * 0.018); ctx.fill()
    ctx.set_source_rgba(*INK[:3], (0.25 + 0.5 * fine) * a)
    for k in range(14):
        ctx.new_path(); ctx.rectangle(-w / 2 + w * 0.08, -h / 2 + h * (0.6 + 0.024 * k), w * (0.84 - 0.18 * _r(k, 7)), h * 0.008); ctx.fill()
    if fine > 0:
        font(ctx, h * 0.035, "Bold"); text(ctx, "* conditions apply", -w / 2 + w * 0.08, -h / 2 + h * 0.96, A_(CORAL, a * fine))
    if stamp_p > 0:
        q = clamp(stamp_p); sc = mix(1.6, 1.0, eo3(q))
        ctx.save(); ctx.translate(0, -h * 0.02); ctx.rotate(-0.18); SCx(ctx, sc, sc)
        ctx.set_source_rgba(*CORAL[:3], a * q * 0.9); ctx.set_line_width(6); ctx.new_path(); rrect(ctx, -w * 0.36, -h * 0.08, w * 0.72, h * 0.16, 8); ctx.stroke()
        font(ctx, h * 0.1, "Black"); text(ctx, "CLAIM REFUSED", 0, h * 0.035, A_(CORAL, a * q), align="center", spacing=3)
        ctx.restore()
    ctx.restore()


def ring_bar(ctx, x, y, w, h, parts, p=1.0, a=1.0, total=100.0):
    """a horizontal bar of 'total' units; parts = [(value, col)] coloured from the left"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("22324F")[:3], a); ctx.new_path(); rrect(ctx, x, y, w, h, h / 2); ctx.fill()
    ctx.save(); ctx.new_path(); rrect(ctx, x, y, w, h, h / 2); ctx.clip()
    xx = x
    for v, col in parts:
        ww = w * v / total * clamp(p)
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.rectangle(xx, y, ww, h); ctx.fill(); xx += ww
    ctx.restore()


def cal45(ctx, x, y, s, top, big, a=1.0, flip=0.0):
    """wall calendar: red strip with 'top', page with 'big'"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    w, h = s, s * 1.1
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.new_path(); rrect(ctx, -w / 2 + 6, 8, w, h, 12); ctx.fill()
    ctx.set_source_rgba(*hexc("F4F1EA")[:3], a); ctx.new_path(); rrect(ctx, -w / 2, 0, w, h, 12); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.new_path(); rrect(ctx, -w / 2, 0, w, h * 0.26, 12); ctx.fill(); ctx.rectangle(-w / 2, h * 0.14, w, h * 0.12); ctx.fill()
    font(ctx, s * 0.13, "Black"); text(ctx, top, 0, h * 0.18, A_(WHITE, a), align="center", spacing=4)
    if flip < 1:
        ctx.save(); SCx(ctx, 1, 1 - flip)
        font(ctx, s * 0.34, "Black"); text(ctx, big, 0, h * 0.72, A_(INK, a * (1 - flip)), align="center")
        ctx.restore()
    ctx.restore()


def umbrella_cover(ctx, old, new, p, bg):
    """a giant umbrella canopy snaps open from the centre to cover the frame, then folds shut and drops away"""
    bg(ctx)
    ctx.set_source(old if p < 0.5 else new); ctx.paint()
    if p < 0.5:
        q = eo3(clamp(p / 0.5)); R = mix(40, 1500, q); rot = mix(-0.6, 0, q)
    else:
        q = clamp((p - 0.5) / 0.5) ** 3; R = mix(1500, 40, q); rot = mix(0, 0.7, q)
    if R < 30: return
    cx, cy = W / 2, H / 2
    cols = [hexc("2F6FB0"), hexc("F5A524")]
    n = 8
    for k in range(n):
        a0 = rot + k / n * 6.283; a1 = rot + (k + 1) / n * 6.283
        ctx.new_path(); ctx.move_to(cx, cy)
        ctx.line_to(cx + R * math.cos(a0), cy + R * math.sin(a0))
        am = (a0 + a1) / 2; rr = R * 0.86
        ctx.curve_to(cx + rr * math.cos(am - 0.05), cy + rr * math.sin(am - 0.05), cx + rr * math.cos(am + 0.05), cy + rr * math.sin(am + 0.05),
                     cx + R * math.cos(a1), cy + R * math.sin(a1))
        ctx.close_path()
        g = cairo.RadialGradient(cx, cy, 10, cx, cy, R)
        c = cols[k % 2]
        g.add_color_stop_rgba(0, *mixc(c, WHITE, 0.15)[:3], 0.98); g.add_color_stop_rgba(1, *mixc(c, INK, 0.25)[:3], 0.98)
        ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.35); ctx.set_line_width(4)
    for k in range(n):
        a0 = rot + k / n * 6.283
        ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + R * math.cos(a0), cy + R * math.sin(a0)); ctx.stroke()
    ctx.set_source_rgba(*hexc("E6E9EF")[:3], 1); ctx.new_path(); ctx.arc(cx, cy, max(6, R * 0.02), 0, 6.283); ctx.fill()
    # rain beads running off the canopy
    ctx.set_source_rgba(*hexc("B4DDF7")[:3], 0.7)
    for k in range(40):
        ang = _r(k, 3) * 6.283; d = R * (0.3 + 0.7 * ((_r(k, 4) + p * 3) % 1))
        ctx.new_path(); ctx.arc(cx + d * math.cos(ang), cy + d * math.sin(ang), 4, 0, 6.283); ctx.fill()
