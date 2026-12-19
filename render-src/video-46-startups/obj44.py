import math, cairo
from common import *
from fx import rtext, rw

def SCx(ctx, sx, sy):
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

CLAY = hexc("B5653A"); CLAY_D = hexc("7A3C20"); CLAY_L = hexc("DE915F")
BRASS = hexc("D4A64A"); BRASS_D = hexc("8C6A22"); STEEL4 = hexc("AEB8C8"); STEEL4_D = hexc("6B778D")
WATER4 = hexc("5AA9E6"); WATER4_L = hexc("B4DDF7"); WALL = hexc("D9C7A6"); WALL_D = hexc("A28C68")
SARI = hexc("D9506A"); SARI2 = hexc("F0A33C"); SKIN = hexc("A9754F"); HAIR = hexc("1E1611")

def _r(k, s=0):
    x = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return x - math.floor(x)


def matka(ctx, cx, cy, s, a=1.0, water=0.0, rot=0.0):
    """a round clay water pot; cy is the centre of its belly, s its radius"""
    if a <= 0 or s <= 0.5: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    g = cairo.RadialGradient(-s * 0.35, -s * 0.4, s * 0.08, 0, 0, s * 1.05)
    g.add_color_stop_rgba(0, *CLAY_L[:3], a); g.add_color_stop_rgba(0.6, *CLAY[:3], a); g.add_color_stop_rgba(1, *CLAY_D[:3], a)
    ctx.new_path(); ctx.move_to(-s * 0.36, -s * 0.9)
    ctx.curve_to(-s * 1.25, -s * 0.7, -s * 1.1, s * 0.85, 0, s * 0.95)
    ctx.curve_to(s * 1.1, s * 0.85, s * 1.25, -s * 0.7, s * 0.36, -s * 0.9); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    # neck and rim
    ctx.set_source_rgba(*CLAY_D[:3], a); ctx.new_path(); ctx.rectangle(-s * 0.34, -s * 1.12, s * 0.68, s * 0.26); ctx.fill()
    ctx.save(); ctx.translate(0, -s * 1.12); SCx(ctx, 1, 0.28)
    ctx.new_path(); ctx.arc(0, 0, s * 0.46, 0, 6.283); ctx.set_source_rgba(*CLAY_L[:3], a); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, s * 0.32, 0, 6.283); ctx.set_source_rgba(*mixc(CLAY_D, WATER4, water)[:3], a); ctx.fill()
    ctx.restore()
    # painted band
    ctx.set_source_rgba(1, 1, 1, 0.35 * a)
    for k in range(9):
        ang = -2.5 + k * 0.62
        ctx.new_path(); ctx.arc(math.cos(ang) * s * 0.78 * 0 + (k - 4) * s * 0.2, -s * 0.28 + abs(k - 4) * s * 0.03, s * 0.05, 0, 6.283); ctx.fill()
    ctx.set_line_width(max(1, s * 0.04)); ctx.new_path(); ctx.move_to(-s * 0.92, -s * 0.12); ctx.curve_to(-s * 0.4, 0.02 * s, s * 0.4, 0.02 * s, s * 0.92, -s * 0.12); ctx.stroke()
    ctx.restore()


def woman(ctx, x, base, s, a=1.0, t=0.0, walk=0.0, pots=2, face=1, col=SARI, water=1.0, ph=0.0, load=1.0):
    """a village woman in a sari; walk 0..1 swings the legs; pots stacked on her head (load bends her slightly)"""
    if a <= 0: return
    sw = math.sin(t * 7 + ph) * walk
    bob = abs(math.sin(t * 7 + ph)) * walk * s * 0.05
    y = base - bob
    ctx.save(); ctx.translate(x, 0)
    if face < 0: ctx.scale(-1, 1)
    # legs
    ctx.set_source_rgba(*SKIN[:3], a); ctx.set_line_width(s * 0.12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(d * s * 0.08, y - s * 0.75); ctx.line_to(d * s * 0.08 + sw * d * s * 0.28, y - s * 0.04); ctx.stroke()
    # sari skirt
    ctx.set_source_rgba(*col[:3], a); ctx.new_path()
    ctx.move_to(-s * 0.22, y - s * 1.45); ctx.line_to(s * 0.22, y - s * 1.45); ctx.line_to(s * 0.42, y - s * 0.32); ctx.line_to(-s * 0.4, y - s * 0.32); ctx.close_path(); ctx.fill()
    # pallu across the shoulder
    ctx.set_source_rgba(*SARI2[:3], a); ctx.new_path()
    ctx.move_to(-s * 0.24, y - s * 1.55); ctx.line_to(s * 0.06, y - s * 1.6); ctx.line_to(s * 0.3, y - s * 0.95); ctx.line_to(s * 0.12, y - s * 0.9); ctx.close_path(); ctx.fill()
    # torso
    ctx.set_source_rgba(*mixc(col, INK, 0.25)[:3], a); ctx.new_path(); rrect(ctx, -s * 0.2, y - s * 1.75, s * 0.4, s * 0.42, s * 0.1); ctx.fill()
    # head
    hy = y - s * 1.98
    ctx.set_source_rgba(*SKIN[:3], a); ctx.new_path(); ctx.arc(0, hy, s * 0.2, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*HAIR[:3], a); ctx.new_path(); ctx.arc(0, hy - s * 0.04, s * 0.2, 3.3, 6.2); ctx.fill()
    ctx.new_path(); ctx.arc(-s * 0.18, hy - s * 0.02, s * 0.09, 0, 6.283); ctx.fill()
    # arm up to the pots (or down when none)
    ctx.set_source_rgba(*SKIN[:3], a); ctx.set_line_width(s * 0.1)
    if pots > 0:
        ctx.new_path(); ctx.move_to(s * 0.16, y - s * 1.68); ctx.line_to(s * 0.36, y - s * 1.98); ctx.line_to(s * 0.22, y - s * 2.3); ctx.stroke()
    else:
        ctx.new_path(); ctx.move_to(s * 0.16, y - s * 1.68); ctx.line_to(s * 0.26 + sw * s * 0.1, y - s * 1.05); ctx.stroke()
    ctx.new_path(); ctx.move_to(-s * 0.16, y - s * 1.68); ctx.line_to(-s * 0.26 - sw * s * 0.1, y - s * 1.05); ctx.stroke()
    # cloth ring and pots
    if pots > 0:
        ctx.set_source_rgba(*SARI2[:3], a); ctx.new_path(); ctx.save(); ctx.translate(0, hy - s * 0.2); SCx(ctx, 1, 0.3); ctx.arc(0, 0, s * 0.2, 0, 6.283); ctx.restore(); ctx.fill()
        matka(ctx, 0, hy - s * 0.48, s * 0.3, a, water)
        if pots > 1: matka(ctx, 0, hy - s * 0.98, s * 0.22, a, water)
    ctx.restore()


def path_dots(ctx, x0, x1, y, p, a=1.0, col=WHITE, erase=0.0):
    """dotted footpath from x0 to x1; p how much is drawn, erase removes it from the x0 end"""
    if a <= 0 or p <= 0: return
    n = int(abs(x1 - x0) / 34)
    for k in range(n):
        f = k / max(1, n - 1)
        if f > p or f < erase: continue
        ctx.new_path(); ctx.arc(mix(x0, x1, f), y + math.sin(f * 9) * 4, 5, 0, 6.283); ctx.set_source_rgba(*col[:3], 0.45 * a); ctx.fill()


def tap(ctx, x, y, s, a=1.0, flow=0.0, t=0.0, base=None, stream_to=None, turn=0.0, col=None):
    """a standpost tap: pipe up from base, spout at (x, y) pointing down-right; flow 0..1 water stream"""
    if a <= 0: return
    c = col or STEEL4
    base = base if base is not None else y + s * 2.0
    ctx.set_source_rgba(*mixc(c, INK, 0.35)[:3], a); ctx.new_path(); rrect(ctx, x - s * 0.13, y - s * 0.2, s * 0.26, base - y + s * 0.2, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*c[:3], a); ctx.new_path(); rrect(ctx, x - s * 0.1, y - s * 0.18, s * 0.2, base - y + s * 0.16, s * 0.05); ctx.fill()
    # body and spout
    ctx.new_path(); rrect(ctx, x - s * 0.22, y - s * 0.3, s * 0.5, s * 0.34, s * 0.1); ctx.fill()
    ctx.new_path(); ctx.move_to(x + s * 0.2, y - s * 0.22); ctx.line_to(x + s * 0.62, y - s * 0.2); ctx.curve_to(x + s * 0.74, y - s * 0.19, x + s * 0.78, y - s * 0.1, x + s * 0.78, y + s * 0.06)
    ctx.line_to(x + s * 0.62, y + s * 0.06); ctx.line_to(x + s * 0.6, y - s * 0.06); ctx.line_to(x + s * 0.2, y - s * 0.04); ctx.close_path(); ctx.fill()
    # handle (turns)
    ctx.save(); ctx.translate(x + s * 0.02, y - s * 0.38); ctx.rotate(turn * 1.4)
    ctx.set_source_rgba(*BRASS[:3], a); ctx.set_line_width(s * 0.09); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(-s * 0.22, 0); ctx.line_to(s * 0.22, 0); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, s * 0.07, 0, 6.283); ctx.fill()
    ctx.restore()
    # water
    if flow > 0:
        sx = x + s * 0.7; top = y + s * 0.06; bot = stream_to if stream_to is not None else base
        w = s * 0.1 * (0.4 + 0.6 * flow)
        ctx.new_path(); ctx.move_to(sx - w, top)
        for k in range(9):
            yy = mix(top, bot, k / 8); ctx.line_to(sx - w * (1 + 0.15 * math.sin(t * 30 + k)), yy)
        for k in range(8, -1, -1):
            yy = mix(top, bot, k / 8); ctx.line_to(sx + w * (1 + 0.15 * math.sin(t * 27 + k * 1.3)), yy)
        ctx.close_path()
        g = cairo.LinearGradient(sx - w, 0, sx + w, 0)
        g.add_color_stop_rgba(0, *WATER4[:3], 0.8 * a * flow); g.add_color_stop_rgba(0.5, *WATER4_L[:3], 0.95 * a * flow); g.add_color_stop_rgba(1, *WATER4[:3], 0.8 * a * flow)
        ctx.set_source(g); ctx.fill()
        for k in range(6):
            ang = -2.6 + k * 0.45 + 0.3 * math.sin(t * 11 + k)
            r_ = s * (0.15 + 0.1 * ((t * 3 + k * 0.37) % 1))
            ctx.new_path(); ctx.arc(sx + math.cos(ang) * r_, bot + math.sin(ang) * r_ * 0.5, s * 0.03, 0, 6.283)
            ctx.set_source_rgba(*WATER4_L[:3], 0.7 * a * flow); ctx.fill()


def home_front(ctx, cx, base, s, a=1.0, t=0.0, tap_a=0.0, flow=0.0, night=0.0, door=1.0):
    """a village home seen from the courtyard: mud wall, tiled roof, door; an optional tap in front"""
    if a <= 0: return
    w = s * 3.2; h = s * 1.8
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.new_path(); ctx.save(); ctx.translate(cx, base); SCx(ctx, 1, 0.12); ctx.arc(0, 0, w * 0.6, 0, 6.283); ctx.restore(); ctx.fill()
    g = cairo.LinearGradient(0, base - h, 0, base); g.add_color_stop_rgba(0, *WALL[:3], a); g.add_color_stop_rgba(1, *WALL_D[:3], a)
    ctx.new_path(); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.set_source(g); ctx.fill()
    # roof
    ctx.set_source_rgba(*hexc("9A4A2C")[:3], a); ctx.new_path()
    ctx.move_to(cx - w / 2 - s * 0.3, base - h + s * 0.05); ctx.line_to(cx - w / 2 + s * 0.3, base - h - s * 0.75); ctx.line_to(cx + w / 2 - s * 0.3, base - h - s * 0.75); ctx.line_to(cx + w / 2 + s * 0.3, base - h + s * 0.05); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("6E321C")[:3], a); ctx.set_line_width(max(1, s * 0.03))
    for k in range(1, 12):
        xx = cx - w / 2 - s * 0.3 + k * (w + s * 0.6) / 12
        ctx.new_path(); ctx.move_to(xx, base - h + s * 0.05); ctx.line_to(mix(xx, cx, 0.18), base - h - s * 0.75); ctx.stroke()
    # door and window
    ctx.set_source_rgba(*hexc("5A3A22")[:3], a); ctx.new_path(); rrect(ctx, cx - s * 0.35, base - s * 1.2, s * 0.7, s * 1.2, s * 0.08); ctx.fill()
    lit = mixc(hexc("3A2A1A"), AMBER2, night)
    ctx.set_source_rgba(*lit[:3], a); ctx.new_path(); rrect(ctx, cx + s * 0.75, base - s * 1.3, s * 0.55, s * 0.45, s * 0.05); ctx.fill()
    ctx.new_path(); rrect(ctx, cx - s * 1.3, base - s * 1.3, s * 0.55, s * 0.45, s * 0.05); ctx.fill()
    if tap_a > 0:
        tap(ctx, cx - w / 2 - s * 0.55, base - s * 0.95, s * 0.6, tap_a, flow, t, base=base, stream_to=base - s * 0.3)


def home_icon(ctx, x, y, s, a=1.0, lit=0.0, pop=1.0):
    """small house icon; lit adds a blue tap drop and a warm window"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); SCx(ctx, pop, pop)
    col = mixc(hexc("3D4F72"), hexc("E8EDF5"), lit)
    ctx.set_source_rgba(*col[:3], a); ctx.new_path()
    ctx.move_to(-s * 0.55, -s * 0.05); ctx.line_to(0, -s * 0.55); ctx.line_to(s * 0.55, -s * 0.05); ctx.line_to(s * 0.42, -s * 0.05)
    ctx.line_to(s * 0.42, s * 0.45); ctx.line_to(-s * 0.42, s * 0.45); ctx.line_to(-s * 0.42, -s * 0.05); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("26344F"), hexc("5A3A22"), lit)[:3], a); ctx.new_path(); ctx.rectangle(-s * 0.12, s * 0.12, s * 0.24, s * 0.33); ctx.fill()
    if lit > 0:
        ctx.new_path(); ctx.move_to(s * 0.62, s * 0.02); ctx.curve_to(s * 0.5, s * 0.2, s * 0.5, s * 0.3, s * 0.62, s * 0.3)
        ctx.curve_to(s * 0.74, s * 0.3, s * 0.74, s * 0.2, s * 0.62, s * 0.02); ctx.close_path(); ctx.set_source_rgba(*WATER4[:3], a * lit); ctx.fill()
    ctx.restore()


def day_clock(ctx, cx, cy, r, a=1.0, segs=(), hour=None, label=None, sub=None, ring=None):
    """a 24-hour clock face: segs = [(h0, h1, col, p)] drawn as arcs (0 h at top); hour draws a hand"""
    if a <= 0: return
    ring = ring or r * 0.22
    ctx.save(); ctx.set_line_width(ring)
    ctx.set_source_rgba(*hexc("1C2A47")[:3], 0.95 * a); ctx.new_path(); ctx.arc(cx, cy, r + ring * 0.9, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*SLATE[:3], 0.5 * a); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()
    for h0, h1, col, p in segs:
        if p <= 0: continue
        a0 = -math.pi / 2 + h0 / 24 * 6.283; a1 = a0 + (h1 - h0) / 24 * 6.283 * clamp(p)
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(cx, cy, r, a0, a1); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2)
    for k in range(24):
        ang = -math.pi / 2 + k / 24 * 6.283; l = ring * (0.6 if k % 6 == 0 else 0.3)
        ctx.new_path(); ctx.move_to(cx + math.cos(ang) * (r - ring / 2 - 4), cy + math.sin(ang) * (r - ring / 2 - 4))
        ctx.line_to(cx + math.cos(ang) * (r - ring / 2 - 4 - l), cy + math.sin(ang) * (r - ring / 2 - 4 - l)); ctx.stroke()
    font(ctx, int(r * 0.17), "Bold")
    for k, s_ in ((0, "12AM"), (6, "6AM"), (12, "NOON"), (18, "6PM")):
        ang = -math.pi / 2 + k / 24 * 6.283
        text(ctx, s_, cx + math.cos(ang) * r * 0.62, cy + math.sin(ang) * r * 0.62 + r * 0.06, A_(MUTED, a), align="center")
    if hour is not None:
        ang = -math.pi / 2 + hour / 24 * 6.283
        ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(max(3, r * 0.05)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(ang) * r * 0.72, cy + math.sin(ang) * r * 0.72); ctx.stroke()
        ctx.new_path(); ctx.arc(cx, cy, r * 0.07, 0, 6.283); ctx.fill()
    if label:
        font(ctx, int(r * 0.2), "Black"); text(ctx, label, cx, cy + r * 1.55 + ring, A_(WHITE, a), align="center", spacing=3)
    if sub:
        font(ctx, int(r * 0.15), "Bold"); text(ctx, sub, cx, cy + r * 1.8 + ring, A_(MUTED, a), align="center", spacing=2)
    ctx.restore()


def glass(ctx, cx, base, s, a=1.0, water=0.8, germs=0.0, t=0.0, tint=None):
    """a tumbler of drinking water; germs 0..1 shows wriggling bacteria"""
    if a <= 0: return
    w0, w1, h = s * 0.42, s * 0.34, s * 1.1
    ctx.new_path(); ctx.move_to(cx - w0, base - h); ctx.line_to(cx + w0, base - h); ctx.line_to(cx + w1, base); ctx.line_to(cx - w1, base); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(max(2, s * 0.03)); ctx.stroke()
    if water > 0:
        wy = base - h * water * 0.92; ww = mix(w1, w0, water * 0.92)
        col = tint or WATER4
        ctx.new_path(); ctx.move_to(cx - ww + 3, wy); ctx.line_to(cx + ww - 3, wy); ctx.line_to(cx + w1 - 4, base - 4); ctx.line_to(cx - w1 + 4, base - 4); ctx.close_path()
        ctx.set_source_rgba(*col[:3], 0.55 * a); ctx.fill()
        if germs > 0:
            for k in range(9):
                gx = cx + (_r(k, 3) - 0.5) * w1 * 1.4 + math.sin(t * 3 + k) * 4; gy = mix(wy + 10, base - 12, _r(k, 4))
                ctx.save(); ctx.translate(gx, gy); ctx.rotate(t * 2 + k)
                ctx.new_path(); ctx.save(); SCx(ctx, 1, 0.5); ctx.arc(0, 0, s * 0.06, 0, 6.283); ctx.restore()
                ctx.set_source_rgba(*hexc("7DCB5A")[:3], germs * a); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.new_path(); ctx.rectangle(cx - w0 + s * 0.08, base - h + s * 0.1, s * 0.05, h * 0.7); ctx.fill()


def payslip(ctx, cx, cy, w, h, a=1.0, ghost=0.0, t=0.0):
    """a paper payslip; ghost adds a dashed amber line that is not printed: the hidden gain"""
    if a <= 0: return
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.new_path(); rrect(ctx, cx - w / 2 + 10, cy - h / 2 + 14, w, h, 14); ctx.fill()
    ctx.set_source_rgba(*hexc("F4F1E8")[:3], a); ctx.new_path(); rrect(ctx, cx - w / 2, cy - h / 2, w, h, 14); ctx.fill()
    font(ctx, int(h * 0.075), "Black"); text(ctx, "PAYSLIP", cx - w / 2 + w * 0.08, cy - h / 2 + h * 0.13, A_(INK, a), spacing=4)
    ctx.set_source_rgba(*hexc("C9C2B0")[:3], a)
    for k, ww in enumerate((0.6, 0.45, 0.7, 0.5)):
        ctx.new_path(); rrect(ctx, cx - w / 2 + w * 0.08, cy - h / 2 + h * (0.26 + k * 0.12), w * 0.84 * ww, h * 0.04, h * 0.02); ctx.fill()
        ctx.new_path(); rrect(ctx, cx + w / 2 - w * 0.22, cy - h / 2 + h * (0.26 + k * 0.12), w * 0.14, h * 0.04, h * 0.02); ctx.fill()
    if ghost > 0:
        yy = cy - h / 2 + h * 0.8
        ctx.set_source_rgba(*AMBER[:3], ghost * a); ctx.set_line_width(4); ctx.set_dash([14, 10], (t * 30) % 24)
        ctx.new_path(); rrect(ctx, cx - w / 2 + w * 0.05, yy - h * 0.08, w * 0.9, h * 0.15, 10); ctx.stroke(); ctx.set_dash([])
        font(ctx, int(h * 0.06), "Black"); text(ctx, "+ HOURS AND HEALTH", cx, yy + h * 0.02, A_(hexc("B8780E"), ghost * a), align="center", spacing=2)


def life_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """what freed hours can become: work, shop, rest, study"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.08); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == "work":
        ctx.new_path(); rrect(ctx, -s * 0.5, -s * 0.25, s, s * 0.65, s * 0.08); ctx.fill()
        ctx.new_path(); ctx.move_to(-s * 0.18, -s * 0.25); ctx.line_to(-s * 0.18, -s * 0.42); ctx.line_to(s * 0.18, -s * 0.42); ctx.line_to(s * 0.18, -s * 0.25); ctx.stroke()
    elif kind == "shop":
        ctx.new_path(); ctx.rectangle(-s * 0.45, -s * 0.05, s * 0.9, s * 0.5); ctx.fill()
        for k in range(5):
            ctx.set_source_rgba(*(AMBER if k % 2 else col)[:3], a); ctx.new_path(); ctx.move_to(-s * 0.55 + k * s * 0.22, -s * 0.45); ctx.line_to(-s * 0.33 + k * s * 0.22, -s * 0.45)
            ctx.line_to(-s * 0.33 + k * s * 0.22, -s * 0.15); ctx.arc(-s * 0.44 + k * s * 0.22, -s * 0.15, s * 0.11, 0, math.pi); ctx.close_path(); ctx.fill()
    elif kind == "rest":
        ctx.new_path(); ctx.arc(0, 0, s * 0.42, 0.6, 5.7); ctx.arc_negative(s * 0.2, -s * 0.08, s * 0.34, 4.9, 1.4); ctx.close_path(); ctx.fill()
        font(ctx, int(s * 0.3), "Black"); text(ctx, "z", s * 0.38, -s * 0.3, A_(col, a))
    elif kind == "study":
        ctx.new_path(); ctx.move_to(0, -s * 0.25); ctx.line_to(-s * 0.55, -s * 0.38); ctx.line_to(-s * 0.55, s * 0.32); ctx.line_to(0, s * 0.45); ctx.close_path(); ctx.fill()
        ctx.new_path(); ctx.move_to(0, -s * 0.25); ctx.line_to(s * 0.55, -s * 0.38); ctx.line_to(s * 0.55, s * 0.32); ctx.line_to(0, s * 0.45); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*INK[:3], 0.5 * a); ctx.set_line_width(s * 0.03); ctx.new_path(); ctx.move_to(0, -s * 0.25); ctx.line_to(0, s * 0.45); ctx.stroke()
    ctx.restore()


def groundwater(ctx, x0, x1, top, depth, level, a=1.0, t=0.0, rain_in=0.0):
    """a cut through the ground with a water layer at the bottom; level 0..1; rain_in shows seeping drops"""
    if a <= 0: return
    g = cairo.LinearGradient(0, top, 0, top + depth); g.add_color_stop_rgba(0, *hexc("5A3E26")[:3], a); g.add_color_stop_rgba(1, *hexc("2E2016")[:3], a)
    ctx.new_path(); ctx.rectangle(x0, top, x1 - x0, depth); ctx.set_source(g); ctx.fill()
    wy = top + depth * (1 - level * 0.8)
    ctx.new_path(); ctx.move_to(x0, wy)
    for k in range(41): ctx.line_to(mix(x0, x1, k / 40), wy + 4 * math.sin(k * 0.8 + t * 2))
    ctx.line_to(x1, top + depth); ctx.line_to(x0, top + depth); ctx.close_path(); ctx.set_source_rgba(*WATER4[:3], 0.6 * a); ctx.fill()
    if rain_in > 0:
        for k in range(26):
            ph = (t * 0.5 + _r(k, 7)) % 1
            xx = mix(x0 + 30, x1 - 30, _r(k, 8)); yy = mix(top + 10, wy, ph)
            ctx.new_path(); ctx.arc(xx, yy, 4, 0, 6.283); ctx.set_source_rgba(*WATER4_L[:3], 0.7 * a * rain_in * (1 - ph * 0.5)); ctx.fill()


def tapflow_cover(ctx, old, new, p, bg):
    """a gush of tap water falls from the top, widens to fill the frame, then drains down off the new scene"""
    bg(ctx)
    if p < 0.5:
        ctx.set_source(old); ctx.paint()
        q = eio(clamp(p / 0.5)); w = mix(30, W + 400, q * q); top = -20; bot = mix(H * 0.3, H + 40, min(1, q * 2.2))
    else:
        ctx.set_source(new); ctx.paint()
        q = eio(clamp((p - 0.5) / 0.5)); w = W + 400; top = mix(-20, H + 80, q); bot = H + 400
    if bot <= top: return
    cx = W / 2
    ctx.new_path(); ctx.move_to(cx - w / 2, top)
    for k in range(25):
        yy = mix(top, bot, k / 24); ctx.line_to(cx - w / 2 - 14 * math.sin(k * 1.7 + p * 30), yy)
    for k in range(24, -1, -1):
        yy = mix(top, bot, k / 24); ctx.line_to(cx + w / 2 + 14 * math.sin(k * 1.3 + p * 26), yy)
    ctx.close_path()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    deep = hexc("1F5C99"); mid = hexc("3F8FD2")
    for k in range(9):
        u = k / 8; c = deep if k % 2 == 0 else mid
        g.add_color_stop_rgba(u, *c[:3], 0.96)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*WATER4_L[:3], 0.5); ctx.set_line_width(6)
    for k in range(22):
        xx = cx + (_r(k, 9) - 0.5) * w * 0.9; y0 = top + ((p * 2600 + _r(k, 10) * H) % max(1, (bot - top)))
        ctx.new_path(); ctx.move_to(xx, y0); ctx.line_to(xx, min(bot, y0 + 120)); ctx.stroke()
    if p < 0.5 and bot < H:
        for k in range(10):
            ang = -math.pi + k / 9 * math.pi
            ctx.new_path(); ctx.arc(cx + math.cos(ang) * w * 0.7, bot + math.sin(ang) * 40, 8, 0, 6.283); ctx.set_source_rgba(*WATER4_L[:3], 0.8); ctx.fill()


def cal44(ctx, x, y, s, month, year, a=1.0, flip=0.0):
    """wall calendar: red strip with the year, white page with the month; flip 0..1 tears the page off upwards"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.new_path(); ctx.set_source_rgba(*hexc("D9534F")[:3], a); rrect(ctx, -s * 0.6, -s * 0.7, s * 1.2, s * 0.34, 8); ctx.fill()
    font(ctx, int(s * 0.2), "Black"); text(ctx, str(year), 0, -s * 0.47, A_(WHITE, a), align="center", spacing=3)
    for k in (-1, 1):
        ctx.new_path(); ctx.set_source_rgba(*hexc("2B2B2B")[:3], a); ctx.arc(k * s * 0.3, -s * 0.7, s * 0.05, 0, 6.283); ctx.fill()
    if flip < 1:
        ctx.save(); ctx.translate(0, -s * 0.36); ctx.rotate(-0.6 * flip); ctx.translate(-flip * s * 0.4, -flip * s * 0.8)
        ctx.new_path(); ctx.set_source_rgba(*hexc("F2ECDD")[:3], a * (1 - flip)); rrect(ctx, -s * 0.6, 0, s * 1.2, s * 1.0, 8); ctx.fill()
        font(ctx, int(s * 0.46), "Black"); text(ctx, str(month), 0, s * 0.66, A_(INK, a * (1 - flip)), align="center")
        ctx.restore()
    ctx.restore()
