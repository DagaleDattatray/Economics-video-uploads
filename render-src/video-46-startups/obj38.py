"""video 38 objects: an Indian taxi with a fare meter and a spare tyre, delivery scooter, app phone,
task cards, labour code book, e-Shram card, welfare fund jar, board table, wrench, tyre transition"""
import math, random
import cairo
from common import *
from fx import rtext, rw

TAXI_Y = hexc("F2C230"); TAXI_K = hexc("1B1F2A"); METER_R = hexc("FF4D3D")
RUBBER = hexc("15181F"); RIM = hexc("9AA4B5")


def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(max(sx, 1e-3), max(sy, 1e-3))


def tyre(ctx, cx, cy, r, a=1.0, rot=0.0, side=False, lit=0.0):
    """a car tyre seen from the side: tread blocks, sidewall, rim with five bolts"""
    if a <= 0 or r < 1: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*RUBBER[:3], a); ctx.arc(0, 0, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(0.24, 0.26, 0.31, a)
    n = 22
    for k in range(n):
        an = k * 6.283 / n
        ctx.save(); ctx.rotate(an); ctx.rectangle(r * 0.86, -r * 0.07, r * 0.13, r * 0.14); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(0.13, 0.14, 0.18, a); ctx.arc(0, 0, r * 0.78, 0, 6.283); ctx.fill()
    g = cairo.RadialGradient(-r * 0.15, -r * 0.15, r * 0.05, 0, 0, r * 0.55)
    g.add_color_stop_rgba(0, *mixc(RIM, WHITE, 0.4 + 0.3 * lit)[:3], a); g.add_color_stop_rgba(1, *RIM[:3], a)
    ctx.set_source(g); ctx.arc(0, 0, r * 0.52, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(0.35, 0.38, 0.45, a); ctx.arc(0, 0, r * 0.2, 0, 6.283); ctx.fill()
    for k in range(5):
        an = k * 6.283 / 5 - 1.57
        ctx.set_source_rgba(0.85, 0.87, 0.9, a); ctx.arc(math.cos(an) * r * 0.33, math.sin(an) * r * 0.33, r * 0.055, 0, 6.283); ctx.fill()
    ctx.restore()


def taxi_big(ctx, cx, base, s, a=1.0, spin=0.0, boot=0.0, spare=1.0, passenger=0.0, meter_on=0.0, lights=1.0, hire=1.0, t=0.0):
    """a black-and-yellow Indian taxi, side view, facing right. s = wheel radius. boot 0..1 lid opens;
    spare 0..1 shows the spare tyre in the boot; passenger 0..1 a figure in the back seat; meter_on lights the meter box"""
    if a <= 0: return
    L = s * 9.0; Hb = s * 1.7
    x0 = cx - L / 2
    ctx.save()
    # shadow
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.save(); ctx.translate(cx, base); ctx.scale(1, 0.12); ctx.arc(0, 0, L * 0.55, 0, 6.283); ctx.restore(); ctx.fill()
    yb = base - s * 0.55   # bottom of body
    # lower body (black)
    ctx.set_source_rgba(*TAXI_K[:3], a)
    ctx.move_to(x0, yb); ctx.line_to(x0, yb - Hb * 0.85); ctx.curve_to(x0, yb - Hb, x0 + s * 0.3, yb - Hb, x0 + s * 0.5, yb - Hb)
    ctx.line_to(cx + L / 2 - s * 0.5, yb - Hb); ctx.curve_to(cx + L / 2 - s * 0.1, yb - Hb, cx + L / 2, yb - Hb * 0.9, cx + L / 2, yb - Hb * 0.7)
    ctx.line_to(cx + L / 2, yb); ctx.close_path(); ctx.fill()
    # yellow upper (cabin) and the belt line
    yc = yb - Hb
    ctx.set_source_rgba(*TAXI_Y[:3], a)
    rrect(ctx, x0 + s * 0.05, yc - s * 0.05, L - s * 0.1, s * 0.5, s * 0.2); ctx.fill()
    ctx.move_to(x0 + L * 0.2, yc); ctx.curve_to(x0 + L * 0.26, yc - s * 1.4, x0 + L * 0.3, yc - s * 1.55, x0 + L * 0.36, yc - s * 1.55)
    ctx.line_to(x0 + L * 0.68, yc - s * 1.55); ctx.curve_to(x0 + L * 0.74, yc - s * 1.55, x0 + L * 0.78, yc - s * 1.3, x0 + L * 0.84, yc); ctx.close_path(); ctx.fill()
    # windows
    ctx.set_source_rgba(*hexc("9FC3F0")[:3], 0.8 * a)
    ctx.move_to(x0 + L * 0.25, yc - s * 0.08); ctx.curve_to(x0 + L * 0.29, yc - s * 1.2, x0 + L * 0.32, yc - s * 1.35, x0 + L * 0.37, yc - s * 1.35)
    ctx.line_to(x0 + L * 0.51, yc - s * 1.35); ctx.line_to(x0 + L * 0.51, yc - s * 0.08); ctx.close_path(); ctx.fill()
    ctx.move_to(x0 + L * 0.54, yc - s * 0.08); ctx.line_to(x0 + L * 0.54, yc - s * 1.35); ctx.line_to(x0 + L * 0.67, yc - s * 1.35)
    ctx.curve_to(x0 + L * 0.72, yc - s * 1.35, x0 + L * 0.75, yc - s * 1.1, x0 + L * 0.79, yc - s * 0.08); ctx.close_path(); ctx.fill()
    # driver (front window) and passenger (back window)
    ctx.set_source_rgba(*INK[:3], 0.85 * a); ctx.arc(x0 + L * 0.63, yc - s * 0.8, s * 0.22, 0, 6.283); ctx.fill()
    rrect(ctx, x0 + L * 0.6, yc - s * 0.6, s * 0.5, s * 0.6, s * 0.12); ctx.fill()
    if passenger > 0:
        ctx.set_source_rgba(*AMBER2[:3], passenger * a); ctx.arc(x0 + L * 0.42, yc - s * 0.8, s * 0.22, 0, 6.283); ctx.fill()
        rrect(ctx, x0 + L * 0.38, yc - s * 0.6, s * 0.55, s * 0.6, s * 0.12); ctx.fill()
    # roof sign
    ctx.set_source_rgba(*TAXI_K[:3], a); rrect(ctx, x0 + L * 0.44, yc - s * 1.95, s * 1.1, s * 0.42, s * 0.08); ctx.fill()
    font(ctx, s * 0.28, "Black"); text(ctx, "TAXI", x0 + L * 0.44 + s * 0.55, yc - s * 1.65, A_(mixc(SLATE, AMBER2, hire), a), align="center")
    # door line, handle
    ctx.set_source_rgba(0, 0, 0, 0.4 * a); ctx.set_line_width(2)
    ctx.move_to(x0 + L * 0.525, yc - s * 0.05); ctx.line_to(x0 + L * 0.525, yb - s * 0.2); ctx.stroke()
    ctx.set_source_rgba(*RIM[:3], a); rrect(ctx, x0 + L * 0.45, yc + s * 0.25, s * 0.3, s * 0.08, s * 0.04); rrect(ctx, x0 + L * 0.6, yc + s * 0.25, s * 0.3, s * 0.08, s * 0.04); ctx.fill()
    # lights
    ctx.set_source_rgba(1, 0.95, 0.7, (0.5 + 0.5 * lights) * a); ctx.arc(cx + L / 2 - s * 0.2, yb - Hb * 0.55, s * 0.16, 0, 6.283); ctx.fill()
    if lights > 0:
        g = cairo.RadialGradient(cx + L / 2, yb - Hb * 0.55, 2, cx + L / 2 + s * 3, yb - Hb * 0.4, s * 4)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.25 * lights * a); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.set_source(g); ctx.move_to(cx + L / 2, yb - Hb * 0.55); ctx.line_to(cx + L / 2 + s * 6, yb - Hb * 1.2); ctx.line_to(cx + L / 2 + s * 6, yb + s * 0.4); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], 0.9 * a); rrect(ctx, x0 - s * 0.02, yb - Hb * 0.62, s * 0.14, s * 0.32, s * 0.04); ctx.fill()
    # boot: the lid swings up around its front hinge, a spare tyre inside
    if boot > 0:
        hx, hy = x0 + L * 0.2, yc
        ctx.set_source_rgba(0.05, 0.06, 0.09, a); ctx.rectangle(x0 + s * 0.15, yc - s * 0.05, L * 0.2 - s * 0.15, s * 0.6); ctx.fill()
        if spare > 0:
            tyre(ctx, x0 + L * 0.11, yc - s * 0.25 * spare, s * 0.62, spare * a, rot=t * 0.2)
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(-1.9 * eio(clamp(boot))); ctx.translate(-hx, -hy)
        ctx.set_source_rgba(*TAXI_Y[:3], a); rrect(ctx, x0 + s * 0.05, yc - s * 0.12, L * 0.2 - s * 0.02, s * 0.2, s * 0.08); ctx.fill()
        ctx.restore()
    # wheels with arches
    for wx in (x0 + L * 0.2, x0 + L * 0.8):
        ctx.set_source_rgba(0.04, 0.05, 0.07, a); ctx.arc(wx, base - s, s * 1.15, math.pi, 0); ctx.fill()
        tyre(ctx, wx, base - s, s, a, rot=spin)
    ctx.restore()


def meter_box(ctx, x, y, s, a=1.0, value="", on=1.0, flag=0.0, label="FARE", unit="₹"):
    """a close-up dashboard taxi meter: dark case, red digits; flag 0 = up (for hire), 1 = down (running)"""
    if a <= 0: return
    w, h = s * 4.2, s * 2.0
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(0, 0, 0, 0.4 * a); rrect(ctx, -w / 2 + 10, -h / 2 + 14, w, h, s * 0.25); ctx.fill()
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2); g.add_color_stop_rgba(0, 0.22, 0.24, 0.3, a); g.add_color_stop_rgba(1, 0.1, 0.11, 0.15, a)
    ctx.set_source(g); rrect(ctx, -w / 2, -h / 2, w, h, s * 0.25); ctx.fill()
    ctx.set_source_rgba(0.03, 0.03, 0.05, a); rrect(ctx, -w / 2 + s * 0.25, -h / 2 + s * 0.45, w - s * 0.5, h * 0.52, s * 0.12); ctx.fill()
    font(ctx, s * 0.22, "Bold"); text(ctx, label, -w / 2 + s * 0.3, -h / 2 + s * 0.33, A_(MUTED, a), spacing=3)
    if value:
        glow(ctx, 0, -h / 2 + s * 0.45 + h * 0.26, s * 2.2, METER_R, 0.18 * on * a)
        font(ctx, s * 0.82, "Black"); rtext(ctx, unit + value if unit else value, w / 2 - s * 0.45, -h / 2 + s * 0.45 + h * 0.43, A_(mixc(hexc("3A1414"), METER_R, on), a), align="right")
    # buttons
    for k in range(3):
        ctx.set_source_rgba(0.35, 0.37, 0.44, a); ctx.arc(-w / 2 + s * 0.7 + k * s * 0.8, h / 2 - s * 0.32, s * 0.16, 0, 6.283); ctx.fill()
    # flag arm on top-right
    px, py = w / 2 - s * 0.4, -h / 2
    ctx.save(); ctx.translate(px, py); ctx.rotate(-0.15 - 1.6 * eio(clamp(flag)) + 1.6)
    ctx.set_source_rgba(*RIM[:3], a); ctx.rectangle(-s * 0.06, -s * 1.4, s * 0.12, s * 1.4); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, -s * 0.45, -s * 1.85, s * 0.9, s * 0.5, s * 0.08); ctx.fill()
    font(ctx, s * 0.2, "Black"); text(ctx, "HIRE", 0, -s * 1.53, A_(WHITE, a), align="center")
    ctx.restore()
    ctx.set_source_rgba(0.5, 0.52, 0.6, a); ctx.arc(px, py, s * 0.12, 0, 6.283); ctx.fill()
    ctx.restore()


def scooter(ctx, cx, base, s, a=1.0, spin=0.0, box=True, rider=True, col=None, tilt=0.0, boxcol=None):
    """delivery scooter with rider and a box on the back, facing right; s = wheel radius"""
    if a <= 0: return
    col = col or hexc("3E7BFA"); boxcol = boxcol or AMBER
    ctx.save(); ctx.translate(cx, base); ctx.rotate(tilt)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.save(); ctx.scale(1, 0.12); ctx.arc(0, 0, s * 3.2, 0, 6.283); ctx.restore(); ctx.fill()
    for wx in (-s * 2.0, s * 2.0):
        tyre(ctx, wx, -s, s, a, rot=spin)
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-s * 3.0, -s * 1.3); ctx.curve_to(-s * 3.0, -s * 2.6, -s * 1.0, -s * 2.4, -s * 0.4, -s * 1.6)
    ctx.line_to(s * 1.0, -s * 1.5); ctx.line_to(s * 1.6, -s * 3.2); ctx.line_to(s * 2.1, -s * 3.2); ctx.line_to(s * 2.6, -s * 1.3); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); rrect(ctx, -s * 2.6, -s * 2.5, s * 2.0, s * 0.4, s * 0.15); ctx.fill()
    ctx.set_source_rgba(*RIM[:3], a); ctx.set_line_width(s * 0.18); ctx.move_to(s * 1.85, -s * 3.2); ctx.line_to(s * 1.6, -s * 4.0); ctx.line_to(s * 1.1, -s * 4.1); ctx.stroke()
    ctx.set_source_rgba(1, 0.95, 0.7, a); ctx.arc(s * 2.2, -s * 3.0, s * 0.18, 0, 6.283); ctx.fill()
    if box:
        ctx.set_source_rgba(*boxcol[:3], a); rrect(ctx, -s * 3.3, -s * 4.6, s * 1.9, s * 1.9, s * 0.2); ctx.fill()
        ctx.set_source_rgba(*mixc(boxcol, INK, 0.35)[:3], a); ctx.rectangle(-s * 3.3, -s * 3.9, s * 1.9, s * 0.2); ctx.fill()
    if rider:
        rc = hexc("E7EBF3")
        ctx.set_source_rgba(*rc[:3], a)
        rrect(ctx, -s * 1.5, -s * 4.9, s * 1.1, s * 2.4, s * 0.4); ctx.fill()           # body
        ctx.set_line_width(s * 0.45); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-s * 0.9, -s * 2.6); ctx.line_to(s * 0.2, -s * 2.4); ctx.line_to(s * 0.5, -s * 1.5); ctx.stroke()   # leg
        ctx.move_to(-s * 0.7, -s * 4.4); ctx.line_to(s * 0.6, -s * 4.0); ctx.line_to(s * 1.1, -s * 4.1); ctx.stroke()   # arm
        ctx.set_source_rgba(*boxcol[:3], a); ctx.arc(-s * 0.85, -s * 5.6, s * 0.75, 0, 6.283); ctx.fill()               # helmet
        ctx.set_source_rgba(*INK[:3], 0.8 * a); ctx.arc(-s * 0.6, -s * 5.5, s * 0.5, -0.6, 0.9); ctx.line_to(-s * 0.6, -s * 5.5); ctx.close_path(); ctx.fill()
    ctx.restore()


def app_phone(ctx, x, y, h, a=1.0, t=0.0, ping=0.0, label="NEW ORDER", sub="1 delivery  ·  2.4 km", pins=True):
    """phone showing a map with route pins and an order card that pops up with ping 0..1"""
    if a <= 0: return
    w = h * 0.5
    ctx.save()
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, x - w / 2 + 8, y - h / 2 + 12, w, h, w * 0.14); ctx.fill()
    ctx.set_source_rgba(*hexc("20283A")[:3], a); rrect(ctx, x - w / 2, y - h / 2, w, h, w * 0.14); ctx.fill()
    sx, sy, sw, sh = x - w / 2 + w * 0.06, y - h / 2 + w * 0.1, w * 0.88, h - w * 0.2
    ctx.save(); rrect(ctx, sx, sy, sw, sh, w * 0.08); ctx.clip()
    ctx.set_source_rgba(*hexc("1E3355")[:3], a); ctx.rectangle(sx, sy, sw, sh); ctx.fill()
    ctx.set_source_rgba(*hexc("2C4A78")[:3], a); ctx.set_line_width(w * 0.05)
    for k in range(5):
        ctx.move_to(sx, sy + sh * (0.12 + 0.2 * k)); ctx.line_to(sx + sw, sy + sh * (0.05 + 0.22 * k)); ctx.stroke()
    ctx.move_to(sx + sw * 0.3, sy); ctx.line_to(sx + sw * 0.4, sy + sh); ctx.move_to(sx + sw * 0.75, sy); ctx.line_to(sx + sw * 0.62, sy + sh); ctx.stroke()
    if pins:
        ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(w * 0.035); ctx.set_dash([w * 0.06, w * 0.04])
        ctx.move_to(sx + sw * 0.25, sy + sh * 0.7); ctx.curve_to(sx + sw * 0.4, sy + sh * 0.5, sx + sw * 0.55, sy + sh * 0.55, sx + sw * 0.72, sy + sh * 0.3); ctx.stroke(); ctx.set_dash([])
        for (u, v, c) in ((0.25, 0.7, GREEN), (0.72, 0.3, CORAL)):
            ctx.set_source_rgba(*c[:3], a); ctx.arc(sx + sw * u, sy + sh * v - w * 0.06, w * 0.07, 0, 6.283); ctx.fill()
            ctx.move_to(sx + sw * u - w * 0.05, sy + sh * v - w * 0.04); ctx.line_to(sx + sw * u, sy + sh * v + w * 0.04); ctx.line_to(sx + sw * u + w * 0.05, sy + sh * v - w * 0.04); ctx.fill()
    if ping > 0:
        q = eback(clamp(ping))
        cy_ = sy + sh * 0.82 + (1 - clamp(ping)) * sh * 0.3
        ctx.set_source_rgba(*WHITE[:3], a); rrect(ctx, sx + sw * 0.06, cy_ - sh * 0.11, sw * 0.88, sh * 0.2, w * 0.05); ctx.fill()
        font(ctx, w * 0.085, "Black"); text(ctx, label, sx + sw * 0.12, cy_ - sh * 0.03, A_(INK, a))
        font(ctx, w * 0.06, "Bold"); text(ctx, sub, sx + sw * 0.12, cy_ + sh * 0.04, A_(SLATE, a))
    ctx.restore()
    ctx.restore()


def task_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """simple line icons: parcel, car, broom, pen (design), laptop, writer"""
    if a <= 0: return
    ctx.new_path()
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.08); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "parcel":
        ctx.rectangle(-s * 0.5, -s * 0.4, s, s * 0.8); ctx.stroke(); ctx.move_to(-s * 0.5, -s * 0.1); ctx.line_to(s * 0.5, -s * 0.1); ctx.move_to(0, -s * 0.4); ctx.line_to(0, -s * 0.1); ctx.stroke()
    elif kind == "car":
        ctx.move_to(-s * 0.6, s * 0.15); ctx.line_to(-s * 0.6, -s * 0.1); ctx.line_to(-s * 0.35, -s * 0.15); ctx.line_to(-s * 0.2, -s * 0.4); ctx.line_to(s * 0.25, -s * 0.4); ctx.line_to(s * 0.4, -s * 0.15); ctx.line_to(s * 0.6, -s * 0.1); ctx.line_to(s * 0.6, s * 0.15); ctx.close_path(); ctx.stroke()
        for wx in (-s * 0.32, s * 0.32): ctx.new_sub_path(); ctx.arc(wx, s * 0.2, s * 0.13, 0, 6.283); ctx.stroke()
    elif kind == "broom":
        ctx.move_to(s * 0.4, -s * 0.55); ctx.line_to(-s * 0.05, s * 0.1); ctx.stroke()
        ctx.move_to(-s * 0.05, s * 0.1); ctx.line_to(-s * 0.45, s * 0.25); ctx.line_to(-s * 0.3, s * 0.55); ctx.line_to(s * 0.15, s * 0.3); ctx.close_path(); ctx.stroke()
    elif kind == "pen":
        ctx.move_to(0, -s * 0.55); ctx.line_to(s * 0.35, s * 0.05); ctx.line_to(0, s * 0.5); ctx.line_to(-s * 0.35, s * 0.05); ctx.close_path(); ctx.stroke()
        ctx.new_sub_path(); ctx.arc(0, s * 0.05, s * 0.08, 0, 6.283); ctx.stroke()
    elif kind == "laptop":
        rrect(ctx, -s * 0.45, -s * 0.4, s * 0.9, s * 0.6, s * 0.05); ctx.stroke(); ctx.move_to(-s * 0.6, s * 0.3); ctx.line_to(s * 0.6, s * 0.3); ctx.stroke()
    elif kind == "clock":
        ctx.arc(0, 0, s * 0.5, 0, 6.283); ctx.stroke(); ctx.move_to(0, 0); ctx.line_to(0, -s * 0.3); ctx.move_to(0, 0); ctx.line_to(s * 0.22, s * 0.1); ctx.stroke()
    elif kind == "health":
        ctx.rectangle(-s * 0.13, -s * 0.45, s * 0.26, s * 0.9); ctx.rectangle(-s * 0.45, -s * 0.13, s * 0.9, s * 0.26); ctx.fill()
    elif kind == "accident":
        ctx.move_to(0, -s * 0.5); ctx.line_to(s * 0.5, s * 0.4); ctx.line_to(-s * 0.5, s * 0.4); ctx.close_path(); ctx.stroke()
        ctx.move_to(0, -s * 0.15); ctx.line_to(0, s * 0.12); ctx.stroke(); ctx.arc(0, s * 0.26, s * 0.05, 0, 6.283); ctx.fill()
    elif kind == "oldage":
        ctx.arc(-s * 0.05, -s * 0.38, s * 0.13, 0, 6.283); ctx.fill()
        ctx.move_to(-s * 0.05, -s * 0.22); ctx.line_to(-s * 0.15, s * 0.15); ctx.line_to(-s * 0.3, s * 0.55); ctx.move_to(-s * 0.15, s * 0.15); ctx.line_to(s * 0.05, s * 0.55); ctx.stroke()
        ctx.move_to(-s * 0.08, -s * 0.1); ctx.line_to(s * 0.25, s * 0.0); ctx.line_to(s * 0.32, s * 0.55); ctx.stroke()
    ctx.restore()


def law_book(ctx, x, y, s, a=1.0, title="LABOUR CODES", sub="2025", open_=0.0, col=None):
    """a thick law book standing, cover with title; s = height"""
    if a <= 0: return
    col = col or hexc("8A2E3B")
    w = s * 0.72
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, -w / 2 + 10, -s / 2 + 14, w, s, s * 0.04); ctx.fill()
    ctx.set_source_rgba(0.93, 0.9, 0.82, a); rrect(ctx, -w / 2 + s * 0.06, -s / 2 + s * 0.03, w, s - s * 0.02, s * 0.03); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -s / 2, w, s, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); ctx.rectangle(-w / 2, -s / 2, s * 0.07, s); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(3); rrect(ctx, -w / 2 + s * 0.12, -s / 2 + s * 0.07, w - s * 0.18, s - s * 0.14, s * 0.03); ctx.stroke()
    font(ctx, s * 0.085, "Black");
    for k, wd in enumerate(title.split()):
        text(ctx, wd, s * 0.03, -s * 0.12 + k * s * 0.11, A_(AMBER2, a), align="center", spacing=2)
    font(ctx, s * 0.06, "Bold"); text(ctx, sub, s * 0.03, s * 0.3, A_(mixc(AMBER2, WHITE, 0.4), a), align="center")
    ctx.restore()


def id_card(ctx, x, y, s, a=1.0, title="e-SHRAM", line1="ONE ID", line2="WORKS IN EVERY STATE", col=None, glow_=0.0, rot=0.0):
    """an ID card; s = width"""
    if a <= 0: return
    col = col or hexc("2F6FD6"); h = s * 0.62
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if glow_ > 0: glow(ctx, 0, 0, s * 0.8, AMBER, 0.25 * glow_ * a)
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, -s / 2 + 8, -h / 2 + 12, s, h, s * 0.06); ctx.fill()
    ctx.set_source_rgba(0.96, 0.97, 0.99, a); rrect(ctx, -s / 2, -h / 2, s, h, s * 0.06); ctx.fill()
    ctx.save(); rrect(ctx, -s / 2, -h / 2, s, h, s * 0.06); ctx.clip()
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(-s / 2, -h / 2, s, h * 0.28); ctx.fill(); ctx.restore()
    fs = s * 0.09; font(ctx, fs, "Black"); tw = text_w(ctx, title)
    if tw > s * 0.86: font(ctx, fs * s * 0.86 / tw, "Black")
    text(ctx, title, -s / 2 + s * 0.06, -h / 2 + h * 0.19, A_(WHITE, a), spacing=1)
    ctx.set_source_rgba(*hexc("C9D3E6")[:3], a); rrect(ctx, -s / 2 + s * 0.06, -h / 2 + h * 0.36, s * 0.24, h * 0.5, s * 0.03); ctx.fill()
    ctx.set_source_rgba(*SLATE[:3], a); ctx.arc(-s / 2 + s * 0.18, -h / 2 + h * 0.5, s * 0.05, 0, 6.283); ctx.fill()
    ctx.move_to(-s / 2 + s * 0.09, -h / 2 + h * 0.84); ctx.curve_to(-s / 2 + s * 0.1, -h / 2 + h * 0.6, -s / 2 + s * 0.26, -h / 2 + h * 0.6, -s / 2 + s * 0.27, -h / 2 + h * 0.84); ctx.fill()
    font(ctx, s * 0.075, "Black"); text(ctx, line1, -s / 2 + s * 0.36, -h / 2 + h * 0.5, A_(INK, a))
    fs = s * 0.05; font(ctx, fs, "Bold"); tw = text_w(ctx, line2)
    if tw > s * 0.58: font(ctx, fs * s * 0.58 / tw, "Bold")
    text(ctx, line2, -s / 2 + s * 0.36, -h / 2 + h * 0.64, A_(SLATE, a))
    ctx.set_source_rgba(*hexc("C9D3E6")[:3], a)
    for k in range(2): rrect(ctx, -s / 2 + s * 0.36, -h / 2 + h * (0.72 + k * 0.09), s * (0.5 - 0.15 * k), h * 0.05, 3); ctx.fill()
    ctx.restore()


def fund_jar(ctx, cx, base, w, h, frac, a=1.0, label="WELFARE FUND", t=0.0, coins=0.0):
    """a glass jar filling with coins (gold) to frac"""
    if a <= 0: return
    ctx.save()
    ctx.set_source_rgba(1, 1, 1, 0.06 * a); rrect(ctx, cx - w / 2, base - h, w, h, w * 0.12); ctx.fill()
    fh = (h - 20) * clamp(frac)
    if fh > 1:
        ctx.save(); rrect(ctx, cx - w / 2 + 6, base - h + 6, w - 12, h - 12, w * 0.1); ctx.clip()
        g = cairo.LinearGradient(0, base - fh, 0, base); g.add_color_stop_rgba(0, *AMBER2[:3], a); g.add_color_stop_rgba(1, *AMBER[:3], a)
        ctx.set_source(g); ctx.rectangle(cx - w / 2, base - 6 - fh, w, fh + 6); ctx.fill()
        rnd = random.Random(5)
        ctx.set_source_rgba(*mixc(AMBER, INK, 0.25)[:3], 0.6 * a); ctx.set_line_width(2)
        for k in range(int(fh / 14)):
            yy = base - 10 - k * 14
            for m in range(int(w / 30)):
                ctx.new_sub_path(); ctx.save(); ctx.translate(cx - w / 2 + 18 + m * 30 + rnd.random() * 6, yy); ctx.scale(1, 0.35); ctx.arc(0, 0, 12, 0, 6.283); ctx.restore(); ctx.stroke()
        ctx.restore()
    ctx.set_source_rgba(*hexc("BFD7F2")[:3], 0.55 * a); ctx.set_line_width(5); rrect(ctx, cx - w / 2, base - h, w, h, w * 0.12); ctx.stroke()
    ctx.set_source_rgba(*hexc("5D6E8C")[:3], a); rrect(ctx, cx - w * 0.42, base - h - 30, w * 0.84, 34, 8); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); rrect(ctx, cx - w / 2 + 14, base - h + 20, 12, h - 60, 6); ctx.fill()
    if label:
        font(ctx, 26, "Black"); text(ctx, label, cx, base + 46, A_(WHITE, a), align="center", spacing=3)
    # falling coins
    if 0 < coins < 1:
        for k in range(6):
            q = (coins * 3 + k / 6) % 1
            ctx.set_source_rgba(*AMBER2[:3], a * math.sin(math.pi * q)); ctx.save(); ctx.translate(cx - 30 + k * 12, base - h - 160 + q * (h + 120 - fh)); ctx.scale(1, 0.5); ctx.arc(0, 0, 13, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.restore()


def wrench(ctx, x, y, s, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*RIM[:3], a); rrect(ctx, -s * 0.08, 0, s * 0.16, s, s * 0.05); ctx.fill()
    ctx.arc(0, 0, s * 0.2, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*NAVY0[:3], a); ctx.rectangle(-s * 0.08, -s * 0.24, s * 0.16, s * 0.2); ctx.fill()
    ctx.restore()


def city_night(ctx, a=1.0, t=0.0, base=760, seed=38, x0=-300, x1=2300):
    """a skyline of towers with lit windows behind the street"""
    if a <= 0: return
    rnd = random.Random(seed); x = x0
    while x < x1:
        w = 90 + rnd.random() * 130; h = 180 + rnd.random() * 330
        ctx.set_source_rgba(*hexc("16233F")[:3], a); ctx.rectangle(x, base - h, w, h); ctx.fill()
        for r in range(int(h / 34)):
            for c in range(int(w / 28)):
                if rnd.random() < 0.38:
                    fl = 0.6 + 0.4 * math.sin(t * 0.7 + r * 3 + c * 5 + x)
                    ctx.set_source_rgba(*AMBER2[:3], 0.35 * fl * a); ctx.rectangle(x + 10 + c * 28, base - h + 14 + r * 34, 12, 16); ctx.fill()
        x += w + 8 + rnd.random() * 20


def road(ctx, y, t, speed=0.0, a=1.0, x0=-400, x1=2400):
    """street with kerb and moving lane dashes; speed px/s"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("1E2638")[:3], a); ctx.rectangle(x0, y, x1 - x0, 420); ctx.fill()
    ctx.set_source_rgba(*hexc("3A4560")[:3], a); ctx.rectangle(x0, y, x1 - x0, 12); ctx.fill()
    off = (t * speed) % 180
    ctx.set_source_rgba(*WHITE[:3], 0.35 * a)
    k = x0 - off
    while k < x1:
        ctx.rectangle(k, y + 120, 90, 10); ctx.fill(); k += 180


def tyre_cover(ctx, old, new, p, bg):
    """transition: a big tyre rolls in from the left; the new scene is on the side it has passed, with tread marks"""
    R = 300
    xc = -R + (W + 2 * R) * eio(clamp(p))
    bg(ctx); ctx.set_source(new); ctx.paint()
    if p >= 1: return
    ctx.save(); ctx.rectangle(xc, 0, W + 400, H); ctx.clip(); ctx.set_source(old); ctx.paint(); ctx.restore()
    # tread marks on the new side, fading behind the tyre
    for k in range(int(max(0, xc) / 46) + 1):
        xx = xc - 30 - k * 46
        if xx < -50: break
        fa = clamp(1 - k * 0.06) * (1 - P(p, 0.75, 1.0))
        ctx.set_source_rgba(0.05, 0.06, 0.09, 0.35 * fa)
        for row in range(4):
            ctx.save(); ctx.translate(xx, H / 2 + 120 + row * 48); ctx.rotate(0.6 if row % 2 else -0.6); ctx.rectangle(-16, -6, 32, 12); ctx.fill(); ctx.restore()
    # edge shadow + tyre
    g = cairo.LinearGradient(xc - 60, 0, xc, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    ctx.set_source(g); ctx.rectangle(xc - 60, 0, 60, H); ctx.fill()
    tyre(ctx, xc, H / 2 + 60, R, 1.0, rot=xc / R)
    # dust puffs
    for k in range(6):
        q = (p * 5 + k / 6) % 1
        ctx.set_source_rgba(0.75, 0.72, 0.65, 0.18 * (1 - q)); ctx.arc(xc - 120 - q * 260, H / 2 + 60 + R - 30 - q * 120 + k * 8, 40 + q * 80, 0, 6.283); ctx.fill()
