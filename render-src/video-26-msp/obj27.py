"""Video 27 objects: five measuring cups next to a fuel pump (four of petrol from crude oil,
one of ethanol from a sugar mill and a grain field), sugarcane, maize, an oil barrel, a
fermentation flask with yeast bubbles, a bowl of rising dough, a fuel tank gauge, an
odometer-style distance bar, and the fuel-gauge transition."""
import math, cairo
from common import *
from fx import *

PETROL = hexc("E8A33D"); PETROL2 = hexc("B8731F"); ETH = hexc("B8E07A"); ETH2 = hexc("7FB04A")
GLASSC = hexc("CFE3F2"); PUMP = hexc("D9473F"); PUMP2 = hexc("A8302B"); CANE = hexc("8DBF4E"); CANE2 = hexc("5E8F33")
CRUDE = hexc("2B2B33"); MAIZE = hexc("F2C94C")

def _sc(ctx, s):
    s = max(abs(s), 1e-4); ctx.scale(s, s)

def measuring_cup(ctx, cx, base, s, fill=1.0, col=PETROL, a=1.0, label=None, lsize=None, marks=True, wob=0.0, tag=None):
    """glass measuring cup with a spout and handle; s = height. fill 0..1, liquid colour col"""
    if a <= 0: return
    w = s * 0.72; top = base - s
    # liquid
    if fill > 0:
        lt = base - 12 - (s - 26) * clamp(fill)
        g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
        g.add_color_stop_rgba(0, *mixc(col, INK, 0.25)[:3], 0.95 * a); g.add_color_stop_rgba(0.45, *col[:3], 0.95 * a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.3)[:3], 0.95 * a)
        ctx.set_source(g)
        ctx.move_to(cx - w / 2 + 6, lt + wob * 4)
        ctx.curve_to(cx - w / 6, lt - wob * 6, cx + w / 6, lt + wob * 6, cx + w / 2 - 6, lt - wob * 4)
        ctx.line_to(cx + w / 2 - 6, base - 18); ctx.curve_to(cx + w / 2 - 6, base - 6, cx + w / 2 - 16, base - 6, cx + w / 2 - 22, base - 6)
        ctx.line_to(cx - w / 2 + 22, base - 6); ctx.curve_to(cx - w / 2 + 16, base - 6, cx - w / 2 + 6, base - 6, cx - w / 2 + 6, base - 18); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.rectangle(cx - w / 2 + 8, lt - 2 + wob * 3, w - 16, 4); ctx.fill()
    # glass
    ctx.set_source_rgba(*GLASSC[:3], 0.16 * a); rrect(ctx, cx - w / 2, top, w, s, 18); ctx.fill()
    ctx.set_source_rgba(*GLASSC[:3], 0.85 * a); ctx.set_line_width(max(3, s * 0.018))
    ctx.move_to(cx - w / 2 - 14, top - 6); ctx.line_to(cx - w / 2, top + 14)
    ctx.line_to(cx - w / 2, base - 18); ctx.curve_to(cx - w / 2, base, cx - w / 2 + 18, base, cx - w / 2 + 22, base)
    ctx.line_to(cx + w / 2 - 22, base); ctx.curve_to(cx + w / 2 - 18, base, cx + w / 2, base, cx + w / 2, base - 18)
    ctx.line_to(cx + w / 2, top); ctx.stroke()
    # handle
    ctx.move_to(cx + w / 2, top + s * 0.18); ctx.curve_to(cx + w / 2 + s * 0.28, top + s * 0.18, cx + w / 2 + s * 0.28, top + s * 0.62, cx + w / 2, top + s * 0.62); ctx.stroke()
    # shine
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.rectangle(cx - w / 2 + 10, top + 20, max(4, s * 0.03), s * 0.6); ctx.fill()
    if marks:
        ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(2)
        for k in range(1, 5):
            y = base - 12 - (s - 26) * k / 5
            ctx.move_to(cx - w / 2 + 6, y); ctx.line_to(cx - w / 2 + (22 if k % 2 == 0 else 14), y); ctx.stroke()
    if label:
        font(ctx, lsize or s * 0.13, "Black"); text(ctx, label, cx, base + (lsize or s * 0.13) + 14, A_(WHITE, a), align="center", spacing=2)
    if tag:
        tag_fn, tag_a = tag
        tag_fn(ctx, cx, top - s * 0.22, s * 0.22, a * tag_a)

def oil_barrel(ctx, cx, base, s, a=1.0, label=None):
    """steel barrel of crude oil; s = height"""
    if a <= 0: return
    w = s * 0.66
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *hexc("1D2230")[:3], a); g.add_color_stop_rgba(0.4, *hexc("4A5468")[:3], a); g.add_color_stop_rgba(1, *hexc("1D2230")[:3], a)
    ctx.set_source(g); rrect(ctx, cx - w / 2, base - s, w, s, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*hexc("6B778E")[:3], a); ctx.set_line_width(max(2, s * 0.03))
    for f in (0.2, 0.8):
        ctx.move_to(cx - w / 2, base - s * f); ctx.line_to(cx + w / 2, base - s * f); ctx.stroke()
    ctx.set_source_rgba(*CRUDE[:3], a)
    ctx.move_to(cx, base - s * 0.62); ctx.curve_to(cx + s * 0.12, base - s * 0.48, cx + s * 0.1, base - s * 0.36, cx, base - s * 0.36)
    ctx.curve_to(cx - s * 0.1, base - s * 0.36, cx - s * 0.12, base - s * 0.48, cx, base - s * 0.62); ctx.fill()
    if label:
        font(ctx, s * 0.13, "Black"); text(ctx, label, cx, base - s * 0.06, A_(WHITE, a), align="center")

def sugarcane(ctx, x, base, s, a=1.0, sway=0.0, col=CANE):
    """one sugarcane stalk with joints and two long leaves; s = height"""
    if a <= 0: return
    n = 6; seg = s * 0.8 / n; w = max(6, s * 0.06)
    for k in range(n):
        y0 = base - k * seg; dx = sway * 10 * (k / n) ** 2
        ctx.set_source_rgba(*mixc(col, hexc("C9B86A"), 0.25 + 0.1 * (k % 2))[:3], a)
        rrect(ctx, x + dx - w / 2, y0 - seg + 2, w, seg - 2, w * 0.3); ctx.fill()
        ctx.set_source_rgba(*CANE2[:3], a); ctx.rectangle(x + dx - w / 2 - 1, y0 - 3, w + 2, 4); ctx.fill()
    tx = x + sway * 10; ty = base - s * 0.8
    for ang, ln in ((-2.3, 0.45), (-0.8, 0.5), (-1.7, 0.35), (-1.3, 0.42)):
        ctx.set_source_rgba(*CANE2[:3], a); ctx.set_line_width(max(3, s * 0.025))
        ex = tx + math.cos(ang + sway * 0.1) * s * ln; ey = ty + math.sin(ang) * s * ln
        ctx.move_to(tx, ty); ctx.curve_to(tx + (ex - tx) * 0.4, ty - s * 0.12, ex, ey - s * 0.05, ex, ey + s * 0.08); ctx.stroke()

def maize(ctx, cx, cy, s, a=1.0, rot=0.0):
    """maize cob with husk; s = length"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*CANE[:3], a)
    ctx.move_to(0, s * 0.5); ctx.curve_to(-s * 0.35, s * 0.1, -s * 0.3, -s * 0.3, -s * 0.1, -s * 0.45); ctx.line_to(-s * 0.05, s * 0.4); ctx.fill()
    ctx.move_to(0, s * 0.5); ctx.curve_to(s * 0.35, s * 0.1, s * 0.3, -s * 0.3, s * 0.12, -s * 0.42); ctx.line_to(s * 0.05, s * 0.4); ctx.fill()
    ctx.set_source_rgba(*MAIZE[:3], a)
    ctx.save(); ctx.scale(1, 2.3); ctx.arc(0, -s * 0.02, s * 0.17, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*hexc("D9A92F")[:3], a)
    for r_ in range(7):
        for c_ in range(-1, 2):
            ctx.arc(c_ * s * 0.08, -s * 0.3 + r_ * s * 0.09, s * 0.025, 0, 6.283); ctx.fill()
    ctx.restore()

def flask(ctx, cx, base, s, a=1.0, t=0.0, bub=1.0, col=ETH):
    """fermentation flask with yeast bubbles rising; s = height"""
    if a <= 0: return
    w = s * 0.8; nk = s * 0.2
    path = lambda: (ctx.move_to(cx - nk / 2, base - s), ctx.line_to(cx - nk / 2, base - s * 0.62), ctx.line_to(cx - w / 2, base - s * 0.08),
                    ctx.curve_to(cx - w / 2, base, cx - w / 2 + 10, base, cx - w / 2 + 18, base), ctx.line_to(cx + w / 2 - 18, base),
                    ctx.curve_to(cx + w / 2 - 10, base, cx + w / 2, base, cx + w / 2, base - s * 0.08), ctx.line_to(cx + nk / 2, base - s * 0.62),
                    ctx.line_to(cx + nk / 2, base - s), ctx.close_path())
    ctx.save(); path(); ctx.clip()
    ctx.set_source_rgba(*col[:3], 0.7 * a); ctx.rectangle(cx - w, base - s * 0.45, 2 * w, s); ctx.fill()
    for k in range(14):
        u = (t * 0.6 + k * 0.137) % 1
        bx = cx + math.sin(k * 2.7 + t) * w * 0.3 * (1 - u * 0.6); by = base - 10 - u * s * 0.42
        ctx.set_source_rgba(1, 1, 1, 0.6 * a * bub * (1 - u)); ctx.arc(bx, by, 3 + (k % 3) * 2, 0, 6.283); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*GLASSC[:3], 0.9 * a); ctx.set_line_width(max(3, s * 0.02)); path(); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.rectangle(cx - w * 0.28, base - s * 0.3, 6, s * 0.2); ctx.fill()

def dough_bowl(ctx, cx, base, s, rise, a=1.0):
    """bowl of dough that rises; s = bowl width"""
    if a <= 0: return
    h = s * (0.12 + 0.22 * rise)
    ctx.set_source_rgba(*hexc("F1E3C4")[:3], a)
    ctx.move_to(cx - s * 0.42, base - s * 0.3); ctx.curve_to(cx - s * 0.42, base - s * 0.3 - h, cx + s * 0.42, base - s * 0.3 - h, cx + s * 0.42, base - s * 0.3); ctx.fill()
    ctx.set_source_rgba(*hexc("B4693E")[:3], a)
    ctx.move_to(cx - s * 0.5, base - s * 0.32); ctx.line_to(cx + s * 0.5, base - s * 0.32); ctx.curve_to(cx + s * 0.45, base, cx - s * 0.45, base, cx - s * 0.5, base - s * 0.32); ctx.fill()

def fuel_pump(ctx, cx, base, s, a=1.0, digits="", t=0.0, hose=1.0, nozzle_to=None):
    """fuel dispenser with a lit display, hose and nozzle; s = height.
    nozzle_to=(x,y) moves the nozzle tip there (pouring)"""
    if a <= 0: return
    w = s * 0.46
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.save(); ctx.translate(cx, base); ctx.scale(1, 0.18); ctx.arc(0, 0, w * 0.75, 0, 6.283); ctx.restore(); ctx.fill()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *PUMP2[:3], a); g.add_color_stop_rgba(0.5, *PUMP[:3], a); g.add_color_stop_rgba(1, *PUMP2[:3], a)
    ctx.set_source(g); rrect(ctx, cx - w / 2, base - s, w, s, w * 0.12); ctx.fill()
    ctx.set_source_rgba(*hexc("F4F6FA")[:3], a); rrect(ctx, cx - w / 2, base - s, w, s * 0.14, w * 0.12); ctx.fill()
    font(ctx, s * 0.06, "Black"); text(ctx, "FUEL", cx, base - s + s * 0.095, A_(PUMP2, a), align="center", spacing=4)
    ctx.set_source_rgba(0.05, 0.07, 0.1, a); rrect(ctx, cx - w * 0.38, base - s * 0.8, w * 0.76, s * 0.2, 10); ctx.fill()
    if digits:
        font(ctx, s * 0.085, "Black"); text(ctx, digits, cx, base - s * 0.66, A_(hexc("7CFF9A"), a), align="center")
    ctx.set_source_rgba(*hexc("2A2F3A")[:3], a); rrect(ctx, cx - w * 0.3, base - s * 0.5, w * 0.6, s * 0.3, 8); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.15 * a)
    for k in range(3): ctx.rectangle(cx - w * 0.22, base - s * 0.45 + k * s * 0.08, w * 0.44, s * 0.03); ctx.fill()
    # holster and nozzle
    hx, hy = cx + w / 2, base - s * 0.55
    nx, ny = nozzle_to if nozzle_to else (hx + s * 0.06, hy + s * 0.05)
    ctx.set_source_rgba(0.08, 0.08, 0.1, a); ctx.set_line_width(max(5, s * 0.03))
    ctx.move_to(hx - 4, base - s * 0.25); ctx.curve_to(hx + s * 0.25, base - s * 0.05, nx + s * 0.05, ny + s * 0.4, nx - s * 0.1, ny - s * 0.05); ctx.stroke()
    ctx.save(); ctx.translate(nx, ny); ctx.rotate(0.6 if nozzle_to else -0.2)
    ctx.set_source_rgba(*hexc("2F3542")[:3], a); rrect(ctx, -s * 0.13, -s * 0.05, s * 0.13, s * 0.08, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("9AA4B5")[:3], a); ctx.rectangle(0, -s * 0.03, s * 0.07, s * 0.025); ctx.fill()
    ctx.restore()

def pour_stream(ctx, x0, y0, x1, y1, a, col, t, w=10):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], 0.9 * a); ctx.set_line_width(w)
    ctx.move_to(x0, y0); ctx.curve_to(x0 + (x1 - x0) * 0.3, y0, x1, y0 + (y1 - y0) * 0.4, x1, y1); ctx.stroke()
    for k in range(4):
        u = (t * 2.2 + k / 4) % 1
        ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.arc(x1 + math.sin(k * 3 + t * 9) * 4, y0 + (y1 - y0) * (0.5 + u * 0.5), 2.5, 0, 6.283); ctx.fill()

def sugar_mill(ctx, cx, base, s, a=1.0, t=0.0):
    """small sugar mill: shed with a chimney and a cane heap; s = width"""
    if a <= 0: return
    w, h = s, s * 0.4
    ctx.set_source_rgba(*hexc("C9B79A")[:3], a); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*hexc("8E7B5E")[:3], a); ctx.move_to(cx - w / 2 - 10, base - h); ctx.line_to(cx, base - h - s * 0.16); ctx.line_to(cx + w / 2 + 10, base - h); ctx.fill()
    ctx.set_source_rgba(*hexc("7A6A55")[:3], a); ctx.rectangle(cx + w * 0.28, base - h - s * 0.4, s * 0.08, s * 0.4); ctx.fill()
    for k in range(4):
        u = (t * 0.3 + k / 4) % 1
        ctx.set_source_rgba(0.85, 0.88, 0.92, 0.35 * a * (1 - u)); ctx.arc(cx + w * 0.32 + u * s * 0.15, base - h - s * 0.42 - u * s * 0.3, s * (0.04 + 0.05 * u), 0, 6.283); ctx.fill()
    ctx.set_source_rgba(0.1, 0.1, 0.14, a); ctx.rectangle(cx - w * 0.12, base - h * 0.6, w * 0.24, h * 0.6); ctx.fill()
    for k in range(9):
        ctx.set_source_rgba(*mixc(CANE, hexc("C9B86A"), 0.3 * (k % 3))[:3], a); ctx.set_line_width(max(3, s * 0.02))
        ctx.move_to(cx - w * 0.48 + k * 6, base - 2); ctx.line_to(cx - w * 0.3 + k * 5, base - s * 0.12 - (k % 3) * 6); ctx.stroke()
    font(ctx, max(14, s * 0.07), "Black"); text(ctx, "SUGAR MILL", cx, base - h + s * 0.1, A_(hexc("4A3B28"), a), align="center", spacing=2)

def energy_bar(ctx, x, y, w, h, frac, col, a=1.0, label=None):
    if a <= 0: return
    ctx.set_source_rgba(1, 1, 1, 0.1 * a); rrect(ctx, x, y, w, h, h / 2); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, max(h, w * frac), h, h / 2); ctx.fill()
    if label:
        font(ctx, h * 0.6, "Black"); text(ctx, label, x - 20, y + h * 0.75, A_(WHITE, a), align="right", spacing=2)

def mini_ship(ctx, cx, cy, s, a=1.0):
    """tiny tanker icon (for 'came across the sea')"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("C94F4F")[:3], a)
    ctx.move_to(cx - s, cy); ctx.line_to(cx + s, cy); ctx.line_to(cx + s * 0.75, cy + s * 0.4); ctx.line_to(cx - s * 0.8, cy + s * 0.4); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("E8ECF2")[:3], a); ctx.rectangle(cx + s * 0.35, cy - s * 0.45, s * 0.35, s * 0.45); ctx.fill()
    ctx.set_source_rgba(*hexc("5AA9E6")[:3], a); ctx.set_line_width(max(2, s * 0.1))
    ctx.move_to(cx - s * 1.2, cy + s * 0.55); ctx.curve_to(cx - s * 0.6, cy + s * 0.4, cx, cy + s * 0.7, cx + s * 1.2, cy + s * 0.5); ctx.stroke()

def mini_field(ctx, cx, cy, s, a=1.0):
    """tiny field icon: three cane stalks over soil"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B4B2E")[:3], a); rrect(ctx, cx - s, cy + s * 0.25, 2 * s, s * 0.3, s * 0.1); ctx.fill()
    for k in range(3): sugarcane(ctx, cx - s * 0.6 + k * s * 0.6, cy + s * 0.28, s * 1.1, a)

def fuel_gauge(ctx, cx, cy, r, val, a=1.0, lab_e="E", lab_f="F"):
    """car fuel gauge, val 0..1 from E to F"""
    if a <= 0: return
    ctx.set_source_rgba(0.04, 0.06, 0.1, 0.9 * a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(r * 0.06); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()
    a0, a1 = math.pi * 0.8, math.pi * 2.2
    ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.set_line_width(r * 0.03)
    for k in range(9):
        an = mix(a0, a1, k / 8); r1 = r * (0.72 if k % 4 else 0.62)
        ctx.move_to(cx + math.cos(an) * r1, cy + math.sin(an) * r1); ctx.line_to(cx + math.cos(an) * r * 0.85, cy + math.sin(an) * r * 0.85); ctx.stroke()
    font(ctx, r * 0.22, "Black")
    text(ctx, lab_e, cx + math.cos(a0) * r * 0.45, cy + math.sin(a0) * r * 0.45 + r * 0.08, A_(CORAL, a), align="center")
    text(ctx, lab_f, cx + math.cos(a1) * r * 0.45, cy + math.sin(a1) * r * 0.45 + r * 0.08, A_(WHITE, a), align="center")
    an = mix(a0, a1, clamp(val))
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(r * 0.05)
    ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(an) * r * 0.8, cy + math.sin(an) * r * 0.8); ctx.stroke()
    ctx.arc(cx, cy, r * 0.08, 0, 6.283); ctx.fill()

def gauge_cover(ctx, old, new, p):
    """the fuel-gauge transition: a giant gauge needle sweeps from E to F across the screen,
    the new scene is uncovered in the sector it has swept"""
    e = p * p * (3 - 2 * p)
    cx, cy = W / 2, H + 260
    a0, a1 = math.pi * 1.0, math.pi * 2.0
    an = mix(a0 - 0.15, a1 + 0.15, e)
    ctx.set_source(old); ctx.paint()
    ctx.save(); ctx.move_to(cx, cy)
    R = 4000
    for k in range(13):
        b = mix(a0 - 0.4, an, k / 12); ctx.line_to(cx + math.cos(b) * R, cy + math.sin(b) * R)
    ctx.close_path(); ctx.clip(); ctx.set_source(new); ctx.paint(); ctx.restore()
    # dial ring and ticks
    ctx.set_source_rgba(*AMBER[:3], 0.55); ctx.set_line_width(10); ctx.arc(cx, cy, 1080, a0, a1); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6)
    for k in range(9):
        b = mix(a0, a1, k / 8); r1 = 1000 if k % 4 else 940
        ctx.move_to(cx + math.cos(b) * r1, cy + math.sin(b) * r1); ctx.line_to(cx + math.cos(b) * 1080, cy + math.sin(b) * 1080); ctx.stroke()
    font(ctx, 90, "Black")
    text(ctx, "E", cx - 900, cy - 140, A_(CORAL, 0.9 * (1 - e)), align="center")
    text(ctx, "F", cx + 900, cy - 140, A_(WHITE, 0.9 * e), align="center")
    for k in range(5):
        b = an - 0.02 * (k + 1)
        ctx.set_source_rgba(*AMBER2[:3], 0.12 * (5 - k)); ctx.set_line_width(26)
        ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(b) * 1200, cy + math.sin(b) * 1200); ctx.stroke()
    ctx.set_source_rgba(*AMBER2[:3], 1); ctx.set_line_width(24)
    ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(an) * 1250, cy + math.sin(an) * 1250); ctx.stroke()
    ctx.set_source_rgba(*INK[:3], 1); ctx.arc(cx, cy, 300, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 1); ctx.arc(cx, cy, 300, 0, 6.283); ctx.set_line_width(12); ctx.stroke()
