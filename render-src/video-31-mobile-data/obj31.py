"""objects for video 31 (mobile data): a city bus on its morning route (cream and amber livery, folding front door,
riders in the windows, spinning wheels, LED route board), heavy fixed-cost weights on its roof rack, a seat with a price tag,
a telecom tower with signal waves, a phone handset with a screen you can draw into, signal bars, a data cup,
5G mast dots scattered inside the map of India, small use icons (pay, farm video, class, video call),
and two transitions: 'signal' (giant signal bars rise over the old scene, light up one by one, then drop away on the new one)
and 'busdoor' (the old frame folds open like the glass doors of a bus)"""
import math, random, cairo
from common import *
from fx import rtext, rw

BUS = hexc("F2A23A"); BUS2 = hexc("D9852A"); BUSCREAM = hexc("F3E9D6"); GLASS = hexc("13233F"); GLASS2 = hexc("27406B")
TYRE = hexc("1A1D24"); HUB = hexc("AEB7C6")
DATA = hexc("4FC3F7"); DATA2 = hexc("9BE3FF")
STEEL = hexc("9AA7BD"); STEEL2 = hexc("5E6B82")
SKIN = (hexc("E0A57A"), hexc("C68858"), hexc("A86E45"), hexc("8C5A38"), hexc("D9966A"))
HAIR = hexc("1E1A1C")


def _sc(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)


def road(ctx, y, a=1.0, t=0.0, speed=0.0):
    """a single clean road line with moving lane dashes (no street scene)"""
    if a <= 0: return
    g = cairo.LinearGradient(0, y, 0, y + 160)
    g.add_color_stop_rgba(0, *hexc("1C2B47")[:3], 0.9 * a); g.add_color_stop_rgba(1, *hexc("1C2B47")[:3], 0)
    ctx.set_source(g); ctx.rectangle(-600, y, W + 1200, 160); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.22 * a); ctx.rectangle(-600, y, W + 1200, 3); ctx.fill()
    off = (t * speed) % 160
    ctx.set_source_rgba(*AMBER2[:3], 0.35 * a)
    for x in range(-640, W + 700, 160):
        rrect(ctx, x - off, y + 46, 80, 6, 3); ctx.fill()


# ------------------------------------------------------------------ the bus
_RIDER_ORDER = list(range(28)); random.Random(31).shuffle(_RIDER_ORDER)


def _head(ctx, x, y, r, k, a, dark=0.0):
    sk = mixc(SKIN[k % len(SKIN)], GLASS, dark)
    ctx.set_source_rgba(*mixc(hexc("3D5A88"), GLASS, dark)[:3], a)
    ctx.new_path(); ctx.arc(x, y + 2.2 * r, 1.45 * r, math.pi, 2 * math.pi); ctx.fill()     # shoulders
    ctx.set_source_rgba(*sk[:3], a); ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*mixc(HAIR, GLASS, dark)[:3], a); ctx.new_path(); ctx.arc(x, y - 0.15 * r, r * 1.02, math.pi * 1.05, math.pi * 1.95); ctx.fill()


def bus(ctx, x, base, L, a=1.0, riders=0.0, door=0.0, wheel=0.0, board="DATA", lights=0.0, t=0.0, roof=True, glow_win=0.0):
    """side view of a city bus facing right; x centre, base = ground line, L = length.
    riders 0..1 fills the 28 rider places (two rows in 7 windows); door 0..1 folds the front door open"""
    if a <= 0: return
    u = L / 100.0
    ctx.save(); ctx.translate(x, base)
    # shadow
    ctx.save(); ctx.scale(1, 0.12); g = cairo.RadialGradient(0, 0, 10 * u, 0, 0, 58 * u)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.45 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.set_source(g); ctx.arc(0, 0, 58 * u, 0, 6.283); ctx.fill(); ctx.restore()
    # roof rack
    if roof:
        ctx.set_source_rgba(*STEEL2[:3], a)
        rrect(ctx, -44 * u, -39.2 * u, 80 * u, 1.2 * u, 0.6 * u); ctx.fill()
        for k in range(6):
            ctx.rectangle(-42 * u + k * 15.4 * u, -39 * u, 1.0 * u, 2.4 * u); ctx.fill()
    # body: cream top, amber bottom
    ctx.save(); rrect(ctx, -50 * u, -37 * u, 100 * u, 32 * u, 3.4 * u); ctx.clip()
    ctx.set_source_rgba(*BUSCREAM[:3], a); ctx.paint()
    g = cairo.LinearGradient(0, -20 * u, 0, -5 * u)
    g.add_color_stop_rgba(0, *BUS[:3], a); g.add_color_stop_rgba(1, *BUS2[:3], a)
    ctx.set_source(g); ctx.rectangle(-50 * u, -19.5 * u, 100 * u, 15 * u); ctx.fill()
    ctx.set_source_rgba(*hexc("1D3557")[:3], a); ctx.rectangle(-50 * u, -20.2 * u, 100 * u, 1.0 * u); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.rectangle(-50 * u, -36.2 * u, 100 * u, 0.8 * u); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.rectangle(-50 * u, -7 * u, 100 * u, 2 * u); ctx.fill()
    ctx.restore()
    # side windows with riders
    wx0, ww, gap = -46 * u, 9.6 * u, 1.3 * u
    for i in range(7):
        x0 = wx0 + i * (ww + gap)
        ctx.save(); rrect(ctx, x0, -32 * u, ww, 11 * u, 1.2 * u); ctx.clip()
        ctx.set_source_rgba(*GLASS[:3], a); ctx.paint()
        if glow_win > 0:
            ctx.set_source_rgba(*AMBER2[:3], 0.25 * glow_win * a); ctx.paint()
        for row in (0, 1):
            for col in (0, 1):
                slot = i * 4 + row * 2 + col
                rank = _RIDER_ORDER.index(slot)
                q = clamp(riders * 28 - rank)
                if q <= 0: continue
                hx = x0 + (0.3 + 0.42 * col + 0.12 * row) * ww
                hy = -24.5 * u + (1 - eback(q)) * 6 * u - row * 1.6 * u
                _head(ctx, hx, hy, (1.55 - 0.25 * row) * u, slot, a, dark=0.45 * row)
        ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.move_to(x0 + 2 * u, -32 * u); ctx.line_to(x0 + 5 * u, -32 * u); ctx.line_to(x0 + 1 * u, -21 * u); ctx.line_to(x0 - 2 * u, -21 * u); ctx.close_path(); ctx.fill()
        ctx.restore()
    # front door (folding glass panels)
    dx0, dw = 31 * u, 8.5 * u
    ctx.set_source_rgba(*hexc("0A1224")[:3], a); rrect(ctx, dx0, -32 * u, dw, 26.5 * u, 1 * u); ctx.fill()
    pw = dw / 2 * (1 - 0.8 * clamp(door))
    for k, (px, dirn) in enumerate(((dx0, 1), (dx0 + dw, -1))):
        x1 = px + dirn * pw
        xa, xb = min(px, x1), max(px, x1)
        ctx.set_source_rgba(*mixc(GLASS2, GLASS, 0.4 * door)[:3], a); ctx.rectangle(xa, -31.5 * u, xb - xa, 25.5 * u); ctx.fill()
        ctx.set_source_rgba(*STEEL[:3], a); ctx.set_line_width(0.5 * u); ctx.rectangle(xa, -31.5 * u, xb - xa, 25.5 * u); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.14 * a); ctx.rectangle(xa + 0.3 * (xb - xa), -31 * u, 0.15 * (xb - xa), 24 * u); ctx.fill()
    # windscreen
    ctx.save(); ctx.move_to(41 * u, -32.5 * u); ctx.line_to(48.6 * u, -32.5 * u); ctx.curve_to(49.8 * u, -26 * u, 49.8 * u, -21 * u, 49.6 * u, -17 * u); ctx.line_to(41 * u, -17 * u); ctx.close_path()
    ctx.set_source_rgba(*GLASS2[:3], a); ctx.fill_preserve(); ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.move_to(43 * u, -32 * u); ctx.line_to(46 * u, -32 * u); ctx.line_to(43 * u, -17 * u); ctx.line_to(40 * u, -17 * u); ctx.close_path(); ctx.fill()
    _head(ctx, 44 * u, -22.5 * u, 1.5 * u, 3, a)    # the driver
    ctx.restore()
    # route board above the windows
    ctx.set_source_rgba(*hexc("0B0F18")[:3], a); rrect(ctx, -30 * u, -35.8 * u, 40 * u, 3.2 * u, 0.6 * u); ctx.fill()
    if board:
        font(ctx, 2.3 * u, "Black"); fl = 0.85 + 0.15 * math.sin(t * 9)
        text(ctx, board, -10 * u, -33.3 * u, A_(AMBER2, a * fl), align="center", spacing=0.4 * u)
    # lights
    ctx.set_source_rgba(*hexc("FFF3C4")[:3], a); rrect(ctx, 48 * u, -11 * u, 2 * u, 2.6 * u, 0.8 * u); ctx.fill()
    if lights > 0:
        g = cairo.RadialGradient(50 * u, -9.7 * u, 0, 50 * u, -9.7 * u, 22 * u)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.35 * lights * a); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
        ctx.set_source(g); ctx.move_to(50 * u, -10 * u); ctx.line_to(80 * u, -18 * u); ctx.line_to(80 * u, -1 * u); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, -50 * u, -12 * u, 1.4 * u, 3.2 * u, 0.6 * u); ctx.fill()
    ctx.set_source_rgba(*hexc("2B2F3A")[:3], a); rrect(ctx, 47 * u, -6.5 * u, 4 * u, 2 * u, 0.8 * u); ctx.fill()   # bumper
    ctx.set_source_rgba(*hexc("2B2F3A")[:3], a); rrect(ctx, -51 * u, -6.5 * u, 4 * u, 2 * u, 0.8 * u); ctx.fill()
    ctx.set_source_rgba(*hexc("2B2F3A")[:3], a); ctx.set_line_width(0.6 * u); ctx.move_to(49.5 * u, -30 * u); ctx.line_to(52.5 * u, -30 * u); ctx.line_to(52.5 * u, -25 * u); ctx.stroke()
    rrect(ctx, 51.6 * u, -26 * u, 1.8 * u, 4 * u, 0.6 * u); ctx.fill()
    # wheels
    for wxp in (-32 * u, 33 * u):
        ctx.set_source_rgba(*hexc("0A1020")[:3], a); ctx.new_path(); ctx.arc(wxp, -6.5 * u, 8.2 * u, math.pi, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(*TYRE[:3], a); ctx.new_path(); ctx.arc(wxp, -6.5 * u, 6.5 * u, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*HUB[:3], a); ctx.new_path(); ctx.arc(wxp, -6.5 * u, 3.3 * u, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(0.6 * u)
        for k in range(5):
            an = wheel + k * 1.2566
            ctx.new_path(); ctx.move_to(wxp, -6.5 * u); ctx.line_to(wxp + 3 * u * math.cos(an), -6.5 * u + 3 * u * math.sin(an)); ctx.stroke()
        ctx.set_source_rgba(*TYRE[:3], a); ctx.new_path(); ctx.arc(wxp, -6.5 * u, 1.1 * u, 0, 6.283); ctx.fill()
    ctx.restore()


def mini_bus(ctx, x, base, L, a=1.0, riders=0.0, t=0.0, board=""):
    bus(ctx, x, base, L, a, riders=riders, board=board, t=t, roof=False)


# ------------------------------------------------------------------ fixed cost weights
def weight(ctx, cx, base, w, h, label, col, a=1.0, sub=None, tcol=INK, size=None):
    """a heavy trapezoid weight with a handle, sitting on base"""
    if a <= 0: return
    ctx.save()
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.save(); ctx.translate(cx, base + 3); ctx.scale(1, 0.15); ctx.new_path(); ctx.arc(0, 0, w * 0.55, 0, 6.283); ctx.restore(); ctx.fill()
    # handle
    ctx.set_source_rgba(*mixc(col, INK, 0.45)[:3], a); ctx.set_line_width(max(3, h * 0.11))
    ctx.new_path(); ctx.arc(cx, base - h, w * 0.18, math.pi, 2 * math.pi); ctx.stroke()
    ctx.move_to(cx - w * 0.38, base - h); ctx.line_to(cx + w * 0.38, base - h); ctx.line_to(cx + w * 0.5, base); ctx.line_to(cx - w * 0.5, base); ctx.close_path()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.18)[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.25)[:3], a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.set_line_width(2); ctx.stroke()
    size = size or min(h * 0.34, w * 0.16)
    font(ctx, size, "Black")
    while rw(ctx, label) > w * 0.8 and size > 8:
        size -= 1; font(ctx, size, "Black")
    yy = base - h * (0.42 if sub else 0.36)
    rtext(ctx, label, cx, yy + size * 0.36, A_(tcol, a), align="center")
    if sub:
        font(ctx, size * 0.62, "Bold"); rtext(ctx, sub, cx, yy + size * 1.25, A_(tcol, 0.75 * a), align="center")
    ctx.restore()


def seat(ctx, cx, base, s, a=1.0, col=hexc("3D7BD9"), filled=0.0, k=0):
    """a bus seat, side-on, with an optional rider"""
    if a <= 0: return
    ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); rrect(ctx, cx - 0.42 * s, base - 0.18 * s, 0.1 * s, 0.18 * s, 0.03 * s); ctx.fill()
    rrect(ctx, cx + 0.32 * s, base - 0.18 * s, 0.1 * s, 0.18 * s, 0.03 * s); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - 0.5 * s, base - 0.36 * s, 1.0 * s, 0.2 * s, 0.07 * s); ctx.fill()
    rrect(ctx, cx - 0.52 * s, base - 1.0 * s, 0.22 * s, 0.7 * s, 0.08 * s); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); rrect(ctx, cx - 0.48 * s, base - 0.95 * s, 0.07 * s, 0.6 * s, 0.03 * s); ctx.fill()
    if filled > 0:
        q = clamp(filled)
        _head(ctx, cx - 0.05 * s, base - 0.9 * s - (1 - eback(q)) * 0.3 * s, 0.18 * s, k, a * q)


def seat_grid(ctx, x, y, cols, rows, cell, n_fill, a=1.0, col=hexc("3D5A88"), colf=AMBER, t=0.0, order=None):
    """top view of seats: rounded squares, the first n_fill light up (fractional n lights the next one part way)"""
    if a <= 0: return
    n = cols * rows
    for k in range(n):
        r, c = divmod(k, cols)
        cx_ = x + c * cell * 1.18; cy_ = y + r * cell * 1.18 + (cell * 0.5 if c >= cols // 2 else 0)
        q = clamp(n_fill - (order[k] if order else k))
        cc = mixc(col, colf, q)
        ctx.set_source_rgba(*cc[:3], a); rrect(ctx, cx_, cy_, cell, cell, cell * 0.22); ctx.fill()
        ctx.set_source_rgba(*mixc(cc, INK, 0.3)[:3], a); rrect(ctx, cx_, cy_ + cell * 0.72, cell, cell * 0.28, cell * 0.12); ctx.fill()
        if q > 0:
            ctx.set_source_rgba(*INK[:3], 0.55 * a * q); ctx.new_path(); ctx.arc(cx_ + cell / 2, cy_ + cell * 0.38, cell * 0.2 * eback(q), 0, 6.283); ctx.fill()


# ------------------------------------------------------------------ tower
def tower(ctx, x, base, h, a=1.0, t=0.0, waves=0.0, col=STEEL, tag=None, beam=1.0):
    """a lattice telecom mast with three antenna panels, a blinking light and signal arcs"""
    if a <= 0: return
    w0, w1 = h * 0.2, h * 0.05
    top = base - h
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, h * 0.016))
    ctx.move_to(x - w0 / 2, base); ctx.line_to(x - w1 / 2, top + h * 0.12); ctx.stroke()
    ctx.move_to(x + w0 / 2, base); ctx.line_to(x + w1 / 2, top + h * 0.12); ctx.stroke()
    ctx.set_line_width(max(1, h * 0.007))
    n = 7
    for k in range(n):
        f0, f1 = k / n, (k + 1) / n
        y0, y1 = base - f0 * h * 0.88, base - f1 * h * 0.88
        hw0, hw1 = mix(w0, w1, f0) / 2, mix(w0, w1, f1) / 2
        ctx.move_to(x - hw0, y0); ctx.line_to(x + hw1, y1); ctx.move_to(x + hw0, y0); ctx.line_to(x - hw1, y1)
        ctx.move_to(x - hw1, y1); ctx.line_to(x + hw1, y1)
    ctx.stroke()
    ctx.set_line_width(max(2, h * 0.012)); ctx.move_to(x, top + h * 0.12); ctx.line_to(x, top - h * 0.04); ctx.stroke()
    # antenna panels
    for dx in (-1, 0, 1):
        ctx.set_source_rgba(*WHITE[:3], a); rrect(ctx, x + dx * h * 0.07 - h * 0.022, top + h * 0.02, h * 0.044, h * 0.13, h * 0.01); ctx.fill()
    # blinking light
    bl = 0.5 + 0.5 * math.sin(t * 5)
    glow(ctx, x, top - h * 0.05, h * 0.08, CORAL, 0.5 * bl * a)
    ctx.set_source_rgba(*CORAL[:3], a); ctx.new_path(); ctx.arc(x, top - h * 0.05, h * 0.014, 0, 6.283); ctx.fill()
    if waves > 0:
        for k in range(3):
            ph = ((t * 0.7 + k / 3) % 1)
            r = h * (0.12 + 0.35 * ph) * beam
            al = waves * a * (1 - ph) * 0.8
            ctx.set_source_rgba(*DATA[:3], al); ctx.set_line_width(max(2, h * 0.012))
            for sg in (-1, 1):
                ctx.new_path(); ctx.arc(x, top + h * 0.08, r, (0 if sg > 0 else math.pi) - 0.55, (0 if sg > 0 else math.pi) + 0.55); ctx.stroke()
    if tag:
        font(ctx, max(14, h * 0.07), "Black"); text(ctx, tag, x, base + h * 0.12, A_(WHITE, a), align="center", spacing=2)
    ctx.restore()


def mast_dot(ctx, x, y, s, q, a=1.0, col=DATA):
    """a 5G site popping up on the map: a dot with a ring that pings out"""
    if q <= 0 or a <= 0: return
    e = clamp(q * 3)
    ctx.set_source_rgba(*col[:3], a * e); ctx.new_path(); ctx.arc(x, y, s * eback(clamp(q * 2.5), 2.2), 0, 6.283); ctx.fill()
    if q < 1:
        ctx.set_source_rgba(*col[:3], a * (1 - q) * 0.8); ctx.set_line_width(1.5); ctx.new_path(); ctx.arc(x, y, s + 14 * q, 0, 6.283); ctx.stroke()


# ------------------------------------------------------------------ phone and signal
def handset(ctx, cx, cy, h, a=1.0, rot=0.0, content=None, frame=hexc("2A3550")):
    """a phone standing upright; content(ctx, x, y, w, h) draws the screen (clipped)"""
    if a <= 0: return
    w = h * 0.5
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, w * 0.16); ctx.fill()
    ctx.set_source_rgba(*frame[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.16); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.22 * a); ctx.set_line_width(2); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.16); ctx.stroke()
    sx, sy, sw, sh = -w / 2 + w * 0.06, -h / 2 + w * 0.06, w * 0.88, h - w * 0.12
    ctx.save(); rrect(ctx, sx, sy, sw, sh, w * 0.11); ctx.clip()
    g = cairo.LinearGradient(0, sy, 0, sy + sh)
    g.add_color_stop_rgba(0, *hexc("0D1A33")[:3], a); g.add_color_stop_rgba(1, *hexc("08101F")[:3], a)
    ctx.set_source(g); ctx.paint()
    if content: content(ctx, sx, sy, sw, sh)
    ctx.restore()
    ctx.set_source_rgba(*INK[:3], a); rrect(ctx, -w * 0.14, sy + w * 0.03, w * 0.28, w * 0.07, w * 0.035); ctx.fill()
    ctx.restore()


def sig_bars(ctx, x, base, s, level, a=1.0, col=DATA, off=SLATE):
    """four signal bars, level 0..4 (fractional fills the next bar)"""
    if a <= 0: return
    bw = s * 0.2; gap = s * 0.07
    for k in range(4):
        hh = s * (0.3 + 0.233 * k)
        q = clamp(level - k)
        bx = x + k * (bw + gap)
        ctx.set_source_rgba(*off[:3], 0.6 * a); rrect(ctx, bx, base - hh, bw, hh, bw * 0.25); ctx.fill()
        if q > 0:
            ctx.set_source_rgba(*col[:3], a); rrect(ctx, bx, base - hh * q, bw, hh * q, bw * 0.25); ctx.fill()


def data_cup(ctx, cx, base, s, fill, a=1.0, label="1 GB", t=0.0, col=DATA, lsize=None):
    """a glass tumbler filled with glowing data"""
    if a <= 0: return
    tw, bw, hh = s * 0.62, s * 0.46, s
    ctx.save()
    def outline():
        ctx.new_path(); ctx.move_to(cx - tw / 2, base - hh); ctx.line_to(cx + tw / 2, base - hh); ctx.line_to(cx + bw / 2, base); ctx.line_to(cx - bw / 2, base); ctx.close_path()
    outline(); ctx.set_source_rgba(1, 1, 1, 0.06 * a); ctx.fill_preserve(); ctx.save(); ctx.clip()
    lv = base - hh * 0.92 * clamp(fill)
    g = cairo.LinearGradient(0, lv, 0, base)
    g.add_color_stop_rgba(0, *DATA2[:3], 0.95 * a); g.add_color_stop_rgba(1, *col[:3], 0.8 * a)
    ctx.set_source(g); ctx.move_to(cx - tw, base + 2)
    for k in range(13):
        xx = cx - tw / 2 + k * tw / 12
        ctx.line_to(xx, lv + s * 0.015 * math.sin(k * 1.4 + t * 5))
    ctx.line_to(cx + tw, base + 2); ctx.close_path(); ctx.fill()
    rnd = random.Random(int(s))
    for k in range(6):
        ph = (t * 0.6 + rnd.random()) % 1
        bx = cx + (rnd.random() - 0.5) * bw * 0.8; by = mix(base - 4, lv + 6, ph)
        if by > lv:
            ctx.set_source_rgba(1, 1, 1, 0.5 * a * (1 - ph)); ctx.new_path(); ctx.arc(bx, by, s * 0.018, 0, 6.283); ctx.fill()
    ctx.restore()
    outline(); ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.set_line_width(max(1.5, s * 0.02)); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.22 * a); ctx.rectangle(cx - tw * 0.36, base - hh * 0.9, s * 0.04, hh * 0.75); ctx.fill()
    if label:
        sz = lsize or s * 0.2
        font(ctx, sz, "Black"); text(ctx, label, cx, base - hh * 0.42 + sz * 0.36, A_(INK, a), align="center")
    ctx.restore()


# ------------------------------------------------------------------ India with 5G sites
def india_points(n, cx, cy, size, seed=5):
    """n random points inside India's outline as drawn by fx3.country_shape(ctx, '356', cx, cy, size)"""
    from fx3 import country_shape
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4); c = cairo.Context(surf)
    import fx3
    pts = []
    for fid, rings in fx3.FLAT:
        if fid != "356": continue
        import numpy as np
        allp = np.concatenate(rings)
        lon0, lon1 = allp[:, 0].min(), allp[:, 0].max(); lat0, lat1 = allp[:, 1].min(), allp[:, 1].max()
        k = math.cos(math.radians((lat0 + lat1) / 2)); sc = size / max((lon1 - lon0) * k, lat1 - lat0)
        mx, my = (lon0 + lon1) / 2, (lat0 + lat1) / 2
        for r in rings:
            xs = cx + (r[:, 0] - mx) * k * sc; ys = cy - (r[:, 1] - my) * sc
            c.move_to(xs[0], ys[0])
            for x, y in zip(xs[1:], ys[1:]): c.line_to(x, y)
            c.close_path()
        rnd = random.Random(seed)
        x0, x1 = cx - (lon1 - lon0) * k * sc / 2, cx + (lon1 - lon0) * k * sc / 2
        y0, y1 = cy - (lat1 - lat0) * sc / 2, cy + (lat1 - lat0) * sc / 2
        tries = 0
        while len(pts) < n and tries < n * 50:
            tries += 1
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
            if c.in_fill(x, y): pts.append((x, y, rnd.random()))
    return pts


# ------------------------------------------------------------------ small use icons
def use_icon(ctx, kind, cx, cy, s, a=1.0, t=0.0):
    """pay (QR code), farm (video of a crop), class (board), call (two faces)"""
    if a <= 0: return
    ctx.save()
    ctx.set_source_rgba(*hexc("162644")[:3], 0.95 * a); rrect(ctx, cx - s / 2, cy - s / 2, s, s, s * 0.16); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.set_line_width(2); rrect(ctx, cx - s / 2, cy - s / 2, s, s, s * 0.16); ctx.stroke()
    if kind == "pay":
        rnd = random.Random(7); n = 11; c = s * 0.6 / n
        x0, y0 = cx - s * 0.3, cy - s * 0.3
        ctx.set_source_rgba(1, 1, 1, a); rrect(ctx, x0 - c * 0.8, y0 - c * 0.8, s * 0.6 + c * 1.6, s * 0.6 + c * 1.6, c * 0.6); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a)
        for i in range(n):
            for j in range(n):
                if (i < 4 and j < 4) or (i < 4 and j > n - 5) or (i > n - 5 and j < 4): continue
                if rnd.random() < 0.5: ctx.rectangle(x0 + j * c, y0 + i * c, c + 0.5, c + 0.5)
        ctx.fill()
        for fi, fj in ((0, 0), (0, n - 3), (n - 3, 0)):
            fx_, fy_ = x0 + fj * c, y0 + fi * c
            ctx.set_line_width(c * 0.75); ctx.rectangle(fx_ + c * 0.37, fy_ + c * 0.37, 3 * c - c * 0.75, 3 * c - c * 0.75); ctx.stroke()
            ctx.rectangle(fx_ + c * 0.95, fy_ + c * 0.95, c * 1.1, c * 1.1); ctx.fill()
    elif kind == "farm":
        ctx.set_source_rgba(*hexc("2E6B3F")[:3], a); rrect(ctx, cx - s * 0.36, cy - s * 0.3, s * 0.72, s * 0.5, s * 0.06); ctx.fill()
        for k in range(5):
            bx = cx - s * 0.28 + k * s * 0.14
            ctx.set_source_rgba(*hexc("8EDB7C")[:3], a); ctx.set_line_width(s * 0.025)
            ctx.new_path(); ctx.move_to(bx, cy + s * 0.15); ctx.curve_to(bx, cy, bx + s * 0.04 * math.sin(t * 2 + k), cy - s * 0.1, bx + s * 0.03, cy - s * 0.16); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.new_path(); ctx.move_to(cx - s * 0.07, cy - s * 0.15); ctx.line_to(cx + s * 0.1, cy - s * 0.05); ctx.line_to(cx - s * 0.07, cy + s * 0.05); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*SLATE[:3], a); rrect(ctx, cx - s * 0.36, cy + s * 0.27, s * 0.72, s * 0.05, s * 0.025); ctx.fill()
        ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, cx - s * 0.36, cy + s * 0.27, s * 0.72 * (0.3 + 0.2 * math.sin(t)), s * 0.05, s * 0.025); ctx.fill()
    elif kind == "class":
        ctx.set_source_rgba(*hexc("27553F")[:3], a); rrect(ctx, cx - s * 0.36, cy - s * 0.3, s * 0.72, s * 0.46, s * 0.04); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.85 * a); ctx.set_line_width(s * 0.02)
        ctx.new_path(); ctx.move_to(cx - s * 0.26, cy - s * 0.15); ctx.line_to(cx - s * 0.02, cy - s * 0.15); ctx.stroke()
        ctx.new_path(); ctx.move_to(cx - s * 0.26, cy - s * 0.04); ctx.line_to(cx + s * 0.1, cy - s * 0.04); ctx.stroke()
        font(ctx, s * 0.13, "Black"); text(ctx, "a+b", cx + s * 0.17, cy - s * 0.11, A_(WHITE, 0.9 * a), align="center")
        for k in range(3):
            ctx.set_source_rgba(*SKIN[k][:3], a); ctx.new_path(); ctx.arc(cx - s * 0.2 + k * s * 0.2, cy + s * 0.3, s * 0.06, 0, 6.283); ctx.fill()
    elif kind == "call":
        for k, (dx, sk) in enumerate(((-0.17, 1), (0.17, 4))):
            ctx.set_source_rgba(*hexc("27406B")[:3], a); rrect(ctx, cx + dx * s - s * 0.15, cy - s * 0.3, s * 0.3, s * 0.5, s * 0.05); ctx.fill()
            _head(ctx, cx + dx * s, cy - s * 0.08, s * 0.07, sk, a)
        ctx.set_source_rgba(*CORAL[:3], a); ctx.new_path(); ctx.arc(cx, cy + s * 0.31, s * 0.06, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*GREEN[:3], a); ctx.new_path(); ctx.arc(cx + s * 0.16, cy + s * 0.31, s * 0.045, 0, 6.283); ctx.fill()
    ctx.restore()


def pawn(ctx, x, base, s, col, a=1.0):
    """a small person icon (head + body), feet at base, height ~ s"""
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); ctx.arc(x, base - 0.8 * s, 0.17 * s, 0, 6.283); ctx.fill()
    ctx.move_to(x - 0.3 * s, base); ctx.curve_to(x - 0.3 * s, base - 0.62 * s, x + 0.3 * s, base - 0.62 * s, x + 0.3 * s, base); ctx.close_path(); ctx.fill()


def mini_phone(ctx, x, y, s, a=1.0, col=DATA):
    """a tiny phone icon, centre x, y, height s"""
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - s * 0.27, y - s / 2, s * 0.54, s, s * 0.1); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.7 * a); rrect(ctx, x - s * 0.2, y - s * 0.4, s * 0.4, s * 0.72, s * 0.05); ctx.fill()


# ------------------------------------------------------------------ transition: giant signal bars
_NB = 5
def _bar_top(k, q):
    return H + 60 - (H + 140) * q


def signal_cover(ctx, old, new, p):
    """p 0..0.5: five tall signal bars rise from the bottom over the old scene (right ones first, like a signal icon),
    and light up one by one from the left; p 0.5..1: the new scene, and the bars drop back down left to right"""
    bw = W / _NB
    if p < 0.5:
        ctx.set_source(old); ctx.paint()
        ph = p / 0.5
        for k in range(_NB):
            q = eio(clamp(ph * 1.5 - (_NB - 1 - k) * 0.11))
            top = _bar_top(k, q)
            lit = clamp((ph - 0.52 - k * 0.12) / 0.08)
            _draw_bar(ctx, k * bw, top, bw, lit, 1.0)
    else:
        ph = (p - 0.5) / 0.5
        ctx.save(); ctx.translate(W / 2, H / 2); s = mix(1.04, 1.0, eo3(ph)); ctx.scale(s, s); ctx.translate(-W / 2, -H / 2)
        ctx.set_source(new); ctx.paint(); ctx.restore()
        for k in range(_NB):
            q = 1 - eio(clamp(ph * 1.5 - k * 0.11))
            top = _bar_top(k, q) if q < 1 else -80
            _draw_bar(ctx, k * bw, top, bw, 1.0 - 0.6 * clamp(ph * 2), 1.0)


def _draw_bar(ctx, x, top, bw, lit, a):
    if top >= H + 40: return
    g = cairo.LinearGradient(0, top, 0, H)
    base = hexc("0E1A33"); hot = mixc(hexc("123B5E"), DATA, 0.55)
    c0 = mixc(base, hot, lit)
    g.add_color_stop_rgba(0, *c0[:3], a); g.add_color_stop_rgba(1, *mixc(base, INK, 0.3)[:3], a)
    ctx.set_source(g); rrect(ctx, x - 1, top, bw + 2, H - top + 200, 26); ctx.fill()
    ctx.set_source_rgba(*DATA[:3], (0.35 + 0.65 * lit) * a); rrect(ctx, x + 10, top + 8, bw - 20, 14, 7); ctx.fill()
    if lit > 0: glow(ctx, x + bw / 2, top + 15, 160, DATA, 0.35 * lit * a)
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.rectangle(x + bw - 3, top + 30, 4, H - top); ctx.fill()


# ------------------------------------------------------------------ transition: bus door folds open
def busdoor_cover(ctx, old, new, p):
    """the old frame is a glass folding door: a hiss, then each half folds into two panels towards the edges,
    showing the new scene behind"""
    q = eio(clamp((p - 0.12) / 0.8))
    jig = 4 * math.sin(p * 90) * (1 - clamp(p / 0.15)) if p < 0.15 else 0
    ctx.save(); ctx.translate(W / 2, H / 2); s = mix(1.05, 1.0, q); ctx.scale(s, s); ctx.translate(-W / 2, -H / 2)
    ctx.set_source(new); ctx.paint(); ctx.restore()
    half = W / 2; wl = half * (1 - q)
    pw = wl / 2
    if pw < 1: return
    sx = pw / (half / 2)
    for side in (0, 1):
        for k in range(2):
            src_x0 = (k * half / 2) if side == 0 else (half + (1 - k) * half / 2)
            dst_x0 = (k * pw) if side == 0 else (W - (2 - k) * pw)
            ctx.save()
            ctx.rectangle(dst_x0, 0, pw, H); ctx.clip()
            ctx.translate(dst_x0 + (jig if side == 0 else -jig), 0); ctx.scale(sx, 1); ctx.translate(-src_x0, 0)
            ctx.set_source(old); ctx.paint()
            ctx.restore()
            # shading: alternate panels face away from the light, deeper as they fold
            fold = q
            dark = (0.55 if (k == (0 if side == 0 else 1)) else 0.15) * fold
            g = cairo.LinearGradient(dst_x0, 0, dst_x0 + pw, 0)
            if (k == 0) == (side == 0):
                g.add_color_stop_rgba(0, 0, 0, 0, dark * 0.6); g.add_color_stop_rgba(1, 0, 0, 0, dark)
            else:
                g.add_color_stop_rgba(0, 0, 0, 0, dark); g.add_color_stop_rgba(1, 0, 0, 0, dark * 0.4)
            ctx.set_source(g); ctx.rectangle(dst_x0, 0, pw, H); ctx.fill()
            # glass sheen
            ctx.save(); ctx.rectangle(dst_x0, 0, pw, H); ctx.clip()
            ctx.set_source_rgba(1, 1, 1, 0.07 + 0.08 * fold)
            gx = dst_x0 + pw * 0.3
            ctx.move_to(gx, 0); ctx.line_to(gx + pw * 0.18, 0); ctx.line_to(gx - pw * 0.1, H); ctx.line_to(gx - pw * 0.28, H); ctx.close_path(); ctx.fill()
            ctx.restore()
            # rubber and steel edges
            ctx.set_source_rgba(*hexc("0B0F18")[:3], 0.95); ctx.rectangle(dst_x0 - 5, 0, 10, H); ctx.fill()
            ctx.set_source_rgba(*STEEL[:3], 0.8); ctx.rectangle(dst_x0 - 1.5, 0, 3, H); ctx.fill()
    # the meeting edge in the middle of each half door
    for ex in (wl, W - wl):
        ctx.set_source_rgba(*hexc("0B0F18")[:3], 0.95); ctx.rectangle(ex - 7, 0, 14, H); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], 0.9); ctx.rectangle(ex - 2, 0, 4, H); ctx.fill()
    # grab handles
    for ex, sg in ((wl, -1), (W - wl, 1)):
        ctx.set_source_rgba(*STEEL[:3], 0.9); rrect(ctx, ex + sg * 26 - 6, H * 0.35, 12, H * 0.3, 6); ctx.fill()
