"""video 15 objects: a flour sieve (income tax), flour falling, big pieces left on top, return forms with ZERO,
products with tax inside the price, sift transition."""
import math, cairo
from common import *

FLOUR = hexc("F4EEDF"); FLOUR_D = hexc("D9CFB8"); RIMW = hexc("B98A52"); RIMW_D = hexc("8A6236"); MESH = hexc("C9CED8")
BRAN = hexc("C79A5A"); BRAN_D = hexc("9A7138"); STEEL = hexc("AAB4C3"); STEEL_D = hexc("7E8898")
SHIRTS = (hexc("5B8DEF"), hexc("F0656A"), hexc("3CC8B4"), hexc("D9B24A"), hexc("9B7BE0"), hexc("E07FB0"))

def SCx(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

def _rand(k, s=0):
    v = math.sin(k * 12.9898 + s * 78.233 + 0.5) * 43758.5453
    return v - math.floor(v)

def sieve(ctx, cx, cy, r, a=1.0, t=0.0, shake=0.0, holes=None, lumps=0, lump_t=0.0, tilt=0.32, hole_hi=-1, hole_lab_a=0.0):
    """round sieve seen from above at an angle. holes: list of labels drawn on big highlighted holes.
    lumps: number of big pieces sitting on top. returns the mesh centre (with shake)"""
    if a <= 0: return cx, cy
    dx = shake * 18 * math.sin(t * 28); dy = shake * 4 * math.sin(t * 28 + 1.3)
    cx += dx; cy += dy
    # rim: back half
    ctx.save(); ctx.translate(cx, cy); SCx(ctx, 1, tilt)
    ctx.set_source_rgba(*RIMW_D[:3], a); ctx.arc(0, 0, r * 1.06, 0, 6.283); ctx.fill()
    # mesh
    ctx.set_source_rgba(*hexc("2A3346")[:3], a); ctx.arc(0, 0, r * 0.96, 0, 6.283); ctx.fill()
    ctx.save(); ctx.arc(0, 0, r * 0.96, 0, 6.283); ctx.clip()
    ctx.set_source_rgba(*MESH[:3], 0.55 * a); ctx.set_line_width(2.2)
    step = r / 16
    x = -r
    while x <= r:
        ctx.move_to(x, -r); ctx.line_to(x, r); ctx.move_to(-r, x); ctx.line_to(r, x); x += step
    ctx.stroke()
    ctx.set_source_rgba(*FLOUR[:3], 0.25 * a); ctx.arc(0, 0, r * 0.75, 0, 6.283); ctx.fill()
    ctx.restore()
    # big labelled holes
    if holes:
        n = len(holes)
        for k, lab in enumerate(holes):
            an = -math.pi / 2 + (k - (n - 1) / 2) * 1.0
            hx, hy = r * 0.5 * math.cos(an + math.pi / 2), r * 0.5 * math.sin(an + math.pi / 2) - r * 0.1
            hx = (k - (n - 1) / 2) * r * 0.55; hy = r * 0.1 * (k % 2)
            hr = r * (0.2 if k == 0 else 0.15)
            q = 1.0 if hole_hi < 0 or k <= hole_hi else 0.0
            if q <= 0: continue
            ctx.set_source_rgba(*INK[:3], a); ctx.arc(hx, hy, hr, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(5 / tilt * 0.4 + 3); ctx.arc(hx, hy, hr, 0, 6.283); ctx.stroke()
    ctx.restore()
    # front rim band
    ctx.save(); ctx.translate(cx, cy); SCx(ctx, 1, tilt)
    ctx.set_source_rgba(*RIMW[:3], a); ctx.set_line_width(r * 0.1); ctx.arc(0, 0, r * 1.0, 0, 6.283); ctx.stroke()
    ctx.restore()
    g = cairo.LinearGradient(cx - r, 0, cx + r, 0)
    g.add_color_stop_rgba(0, *RIMW_D[:3], a); g.add_color_stop_rgba(0.4, *hexc("D9A86A")[:3], a); g.add_color_stop_rgba(1, *RIMW_D[:3], a)
    ctx.save(); ctx.translate(cx, cy); SCx(ctx, 1, tilt); ctx.arc(0, 0, r * 1.05, 0, math.pi); ctx.restore()
    ctx.line_to(cx - r * 1.05, cy + r * 0.12)
    ctx.save(); ctx.translate(cx, cy + r * 0.12); SCx(ctx, 1, tilt); ctx.arc_negative(0, 0, r * 1.05, math.pi, 0); ctx.restore()
    ctx.close_path(); ctx.set_source(g); ctx.fill()
    # lumps on top
    for k in range(lumps):
        q = P(t, lump_t + 0.05 * k, lump_t + 0.05 * k + 0.4, eback)
        if q <= 0: continue
        lx = cx + (_rand(k, 3) - 0.5) * r * 1.1; ly = cy + (_rand(k, 5) - 0.5) * r * 1.1 * tilt - 6
        rr = (10 + 10 * _rand(k, 7)) * clamp(q, 0, 1.2)
        ctx.set_source_rgba(*BRAN_D[:3], a); ctx.arc(lx + 2, ly + 3, rr, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*BRAN[:3], a); ctx.arc(lx, ly, rr, 0, 6.283); ctx.fill()
    return cx, cy

def flour_fall(ctx, cx, top, w, bottom, t, a=1.0, dens=1.0, n=90):
    """flour dust falling from under a sieve"""
    if a <= 0 or dens <= 0: return
    for k in range(int(n * dens)):
        u = (t * (0.8 + 0.5 * _rand(k, 1)) + _rand(k, 2)) % 1
        x = cx + (_rand(k, 4) - 0.5) * w * (0.9 + 0.2 * u)
        y = top + u * (bottom - top)
        ctx.set_source_rgba(*FLOUR[:3], a * 0.9 * (1 - u * 0.5)); ctx.arc(x, y, 2.2 + 2.5 * _rand(k, 6), 0, 6.283); ctx.fill()

def pour_stream(ctx, x0, y0, x1, y1, t, a=1.0, w=26):
    if a <= 0: return
    ctx.set_source_rgba(*FLOUR[:3], 0.85 * a); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.curve_to(x0 + 30, y0 + 40, x1, (y0 + y1) / 2, x1, y1); ctx.stroke()
    for k in range(18):
        u = (t * 1.4 + k / 18) % 1
        ctx.set_source_rgba(*FLOUR[:3], a * 0.8); ctx.arc(x1 + (_rand(k) - 0.5) * 40, y0 + u * (y1 - y0) + 10, 3, 0, 6.283); ctx.fill()

def bowl(ctx, cx, base, w, a=1.0, fill=0.0, col=STEEL):
    """steel bowl seen from the side; fill 0..1 shows a heap of flour"""
    if a <= 0: return
    h = w * 0.36
    if fill > 0:
        hh = h * 0.95 * fill + 6
        ctx.set_source_rgba(*FLOUR[:3], a)
        ctx.move_to(cx - w * 0.46, base - h + 6); ctx.curve_to(cx - w * 0.3, base - h - hh, cx + w * 0.3, base - h - hh, cx + w * 0.46, base - h + 6); ctx.close_path(); ctx.fill()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *STEEL_D[:3], a); g.add_color_stop_rgba(0.35, *hexc("E3E8EF")[:3], a); g.add_color_stop_rgba(1, *STEEL_D[:3], a)
    ctx.move_to(cx - w / 2, base - h); ctx.curve_to(cx - w * 0.45, base, cx + w * 0.45, base, cx + w / 2, base - h); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(cx, base - h); SCx(ctx, 1, 0.16); ctx.set_source_rgba(*hexc("E8ECF2")[:3], a); ctx.set_line_width(6); ctx.arc(0, 0, w / 2, 0, 6.283); ctx.restore(); ctx.stroke()

def return_form(ctx, x, y, s, a=1.0, zero=0.0, t=0.0, t0=0.0, tax_col=None):
    """an income tax return sheet; zero>0 stamps ZERO TAX on it"""
    if a <= 0: return
    w, h = s * 0.78, s
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); rrect(ctx, x - w / 2 + 6, y - h / 2 + 8, w, h, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*hexc("F4F6FA")[:3], a); rrect(ctx, x - w / 2, y - h / 2, w, h, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*SLATE[:3], a); ctx.rectangle(x - w / 2, y - h / 2, w, s * 0.16); ctx.fill()
    font(ctx, s * 0.11, "Black"); text(ctx, "ITR", x, y - h / 2 + s * 0.115, A_(WHITE, a), align="center")
    ctx.set_source_rgba(*MUTED[:3], 0.8 * a)
    for k in range(6):
        ctx.rectangle(x - w * 0.38, y - h / 2 + s * 0.26 + k * s * 0.1, w * (0.76 if k % 2 == 0 else 0.5), s * 0.035)
    ctx.fill()
    if zero > 0:
        ctx.save(); ctx.translate(x, y + s * 0.12); ctx.rotate(-0.22); SCx(ctx, mix(1.6, 1.0, eo3(clamp(zero))))
        ctx.set_source_rgba(*CORAL[:3], a * clamp(zero)); ctx.set_line_width(s * 0.03); rrect(ctx, -w * 0.42, -s * 0.11, w * 0.84, s * 0.2, s * 0.03); ctx.stroke()
        font(ctx, s * 0.11, "Black"); text(ctx, "ZERO TAX", 0, s * 0.04, A_(CORAL, a * clamp(zero)), align="center")
        ctx.restore()

def product(ctx, kind, x, base, s, a=1.0, inside=0.0):
    """soap bar, phone or bus ticket, with a 'tax inside' band"""
    if a <= 0: return
    if kind == "soap":
        ctx.set_source_rgba(*hexc("8FD3C7")[:3], a); rrect(ctx, x - s * 0.6, base - s * 0.5, s * 1.2, s * 0.5, s * 0.2); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5 * a); rrect(ctx, x - s * 0.4, base - s * 0.42, s * 0.5, s * 0.1, s * 0.05); ctx.fill()
        for k in range(4):
            ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.arc(x - s * 0.3 + k * s * 0.22, base - s * 0.6 - (k % 2) * s * 0.1, s * (0.06 + 0.02 * k), 0, 6.283); ctx.stroke()
        top = base - s * 0.5
    elif kind == "phone":
        ctx.set_source_rgba(*hexc("2A3346")[:3], a); rrect(ctx, x - s * 0.32, base - s * 1.2, s * 0.64, s * 1.2, s * 0.1); ctx.fill()
        ctx.set_source_rgba(*hexc("5B8DEF")[:3], a); rrect(ctx, x - s * 0.27, base - s * 1.12, s * 0.54, s * 0.98, s * 0.06); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.move_to(x - s * 0.27, base - s * 0.6); ctx.line_to(x + s * 0.1, base - s * 1.12); ctx.line_to(x + s * 0.27, base - s * 1.12); ctx.line_to(x - s * 0.27, base - s * 0.3); ctx.close_path(); ctx.fill()
        top = base - s * 1.2
    else:  # bus ticket
        ctx.set_source_rgba(*hexc("F3D27A")[:3], a); ctx.move_to(x - s * 0.7, base - s * 0.5); ctx.line_to(x + s * 0.7, base - s * 0.5); ctx.line_to(x + s * 0.7, base - s * 0.32)
        ctx.arc_negative(x + s * 0.7, base - s * 0.25, s * 0.07, -math.pi / 2, math.pi / 2); ctx.line_to(x + s * 0.7, base); ctx.line_to(x - s * 0.7, base); ctx.line_to(x - s * 0.7, base - s * 0.18)
        ctx.arc_negative(x - s * 0.7, base - s * 0.25, s * 0.07, math.pi / 2, -math.pi / 2); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*hexc("9A7B2A")[:3], a); ctx.set_line_width(2); ctx.set_dash([5, 4]); ctx.move_to(x + s * 0.4, base - s * 0.5); ctx.line_to(x + s * 0.4, base); ctx.stroke(); ctx.set_dash([])
        font(ctx, s * 0.16, "Black"); text(ctx, "BUS", x - s * 0.15, base - s * 0.18, A_(hexc("6B5418"), a), align="center")
        top = base - s * 0.5
    if inside > 0:
        q = eback(clamp(inside))
        ctx.save(); ctx.translate(x, top - s * 0.32); SCx(ctx, clamp(q, 0, 1.2))
        font(ctx, s * 0.17, "Black"); w = text_w(ctx, "TAX INSIDE") + s * 0.3
        ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, -w / 2, -s * 0.15, w, s * 0.27, s * 0.12); ctx.fill()
        text(ctx, "TAX INSIDE", 0, s * 0.055, A_(INK, a), align="center")
        ctx.restore()

def house_icon(ctx, x, y, s, a=1.0, col=None):
    if a <= 0: return
    col = col or hexc("5B8DEF")
    ctx.set_source_rgba(*col[:3], a); ctx.move_to(x - s * 0.6, y - s * 0.1); ctx.line_to(x, y - s * 0.6); ctx.line_to(x + s * 0.6, y - s * 0.1); ctx.close_path(); ctx.fill()
    ctx.rectangle(x - s * 0.45, y - s * 0.12, s * 0.9, s * 0.6); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.rectangle(x - s * 0.1, y + s * 0.1, s * 0.2, s * 0.38); ctx.fill()

def passport_icon(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("27467A")[:3], a); rrect(ctx, x - s * 0.38, y - s * 0.5, s * 0.76, s, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(s * 0.04); ctx.arc(x, y - s * 0.08, s * 0.18, 0, 6.283); ctx.stroke()
    ctx.move_to(x - s * 0.18, y - s * 0.08); ctx.line_to(x + s * 0.18, y - s * 0.08); ctx.stroke()
    font(ctx, s * 0.12, "Black"); text(ctx, "VISA", x, y + s * 0.32, A_(AMBER2, a), align="center")

def sift_cover(ctx, old, new, p):
    """eighteenth kind: the old frame turns to flour that drains down through a mesh, the new scene shows behind"""
    background(ctx, 0); ctx.set_source(new); ctx.paint()
    if p >= 1: return
    cell = 48
    cols, rows = W // cell + 1, H // cell + 1
    for i in range(cols):
        for j in range(rows):
            k = i * 131 + j * 71
            start = 0.08 + 0.55 * _rand(k, 9) * (1 - j / rows * 0.4)
            u = clamp((p - start) / 0.35)
            if u >= 1: continue
            x, y = i * cell, j * cell
            ctx.save()
            ctx.rectangle(x, y, cell, cell); ctx.clip()
            ctx.translate(0, eo3(u) * 0 + u * u * 260)
            ctx.set_source(old); ctx.paint_with_alpha(1 - u)
            ctx.restore()
            if u > 0:
                ctx.set_source_rgba(*FLOUR[:3], 0.6 * (1 - u)); ctx.arc(x + cell / 2, y + cell / 2 + u * u * 260, cell * 0.2 * (1 - u), 0, 6.283); ctx.fill()
    # the mesh lines sweep over at the start
    m = clamp(p * 3) * clamp((1 - p) * 2.5)
    if m > 0:
        ctx.set_source_rgba(*MESH[:3], 0.25 * m); ctx.set_line_width(2)
        for x in range(0, W, cell): ctx.move_to(x, 0); ctx.line_to(x, H)
        for y in range(0, H, cell): ctx.move_to(0, y); ctx.line_to(W, y)
        ctx.stroke()
