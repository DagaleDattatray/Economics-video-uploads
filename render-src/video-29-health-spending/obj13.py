"""video 13 objects: a wedding feast. Big brass cooking pot (GDP), a line of seated guests (population),
banana-leaf plates (GDP per person), string lights, steam transition."""
import math, cairo
from common import *

LEAF = hexc("3E9B4F"); LEAF_D = hexc("2C7A3C"); BRASS = hexc("C8963E"); BRASS_D = hexc("8E6427")
RICE = hexc("F3EBD6"); DAL = hexc("E8B13A"); SABZI = hexc("6FAF4A"); CURRY = hexc("D9652E")
SKIN = hexc("C99A72"); SHIRT = (hexc("5B8DEF"), hexc("F0656A"), hexc("3CC8B4"), hexc("D9B24A"), hexc("9B7BE0"), hexc("E07FB0"))

def SCx(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

def steam(ctx, cx, top, w, t, a=1.0, n=5, rise=160):
    """soft curling steam above a pot"""
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        x = cx - w / 2 + w * (k + 0.5) / n
        for j in range(3):
            u = ((t * 0.6 + k * 0.27 + j / 3) % 1)
            yy = top - u * rise; xx = x + 18 * math.sin(u * 6 + k + t)
            ctx.set_source_rgba(1, 1, 1, 0.22 * a * math.sin(math.pi * u))
            ctx.arc(xx, yy, 10 + 26 * u, 0, 6.283); ctx.fill()

def handi(ctx, cx, base, s, a=1.0, t=0.0, fill=0.8, label=None, sub=None, glow_=0.0, steam_a=1.0, ladle=True):
    """big brass cooking pot, base at bottom. s ~ half width. fill 0..1 shows food level at the mouth"""
    if a <= 0: return
    w = s; h = s * 1.25; top = base - h
    if glow_ > 0: glow(ctx, cx, base - h * 0.5, s * 1.8, AMBER, 0.35 * glow_ * a)
    # stove flames
    for k in range(5):
        fx = cx - s * 0.6 + k * s * 0.3; fh = s * (0.16 + 0.06 * math.sin(t * 13 + k * 2))
        ctx.set_source_rgba(*AMBER[:3], 0.8 * a); ctx.move_to(fx - s * 0.07, base + s * 0.08)
        ctx.curve_to(fx - s * 0.05, base - fh * 0.3, fx, base - fh * 0.6, fx, base - fh * 0.2 + s * 0.08)
        ctx.curve_to(fx, base - fh * 0.6, fx + s * 0.05, base - fh * 0.3, fx + s * 0.07, base + s * 0.08); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("2A3550")[:3], a); rrect(ctx, cx - s * 0.95, base + s * 0.06, s * 1.9, s * 0.14, s * 0.05); ctx.fill()
    # body
    ctx.save()
    ctx.move_to(cx - w * 0.62, top + h * 0.12)
    ctx.curve_to(cx - w * 1.15, top + h * 0.35, cx - w * 1.05, base - h * 0.05, cx - w * 0.55, base)
    ctx.line_to(cx + w * 0.55, base)
    ctx.curve_to(cx + w * 1.05, base - h * 0.05, cx + w * 1.15, top + h * 0.35, cx + w * 0.62, top + h * 0.12)
    ctx.close_path()
    g = cairo.LinearGradient(cx - w, 0, cx + w, 0)
    g.add_color_stop_rgba(0, *BRASS_D[:3], a); g.add_color_stop_rgba(0.35, *hexc("E9BE6A")[:3], a); g.add_color_stop_rgba(0.6, *BRASS[:3], a); g.add_color_stop_rgba(1, *BRASS_D[:3], a)
    ctx.set_source(g); ctx.fill_preserve(); ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.rectangle(cx - w * 0.55, top, w * 0.12, h); ctx.fill()
    ctx.set_source_rgba(*BRASS_D[:3], 0.7 * a); ctx.set_line_width(s * 0.03)
    for yy in (0.42, 0.47):
        ctx.move_to(cx - w * 1.2, top + h * yy); ctx.line_to(cx + w * 1.2, top + h * yy); ctx.stroke()
    ctx.restore()
    # rim and food
    ctx.save(); ctx.translate(cx, top + h * 0.1); SCx(ctx, 1, 0.22)
    ctx.set_source_rgba(*BRASS_D[:3], a); ctx.arc(0, 0, w * 0.72, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("3B2A14"), DAL, clamp(fill))[:3], a); ctx.arc(0, 0, w * 0.6, 0, 6.283); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*hexc("F0CE84")[:3], a); ctx.set_line_width(s * 0.05)
    ctx.save(); ctx.translate(cx, top + h * 0.1); SCx(ctx, 1, 0.22); ctx.arc(0, 0, w * 0.72, 0, 6.283); ctx.restore(); ctx.stroke()
    if ladle:
        ang = -0.5 + 0.12 * math.sin(t * 2.2)
        ctx.save(); ctx.translate(cx + w * 0.25, top + h * 0.08); ctx.rotate(ang)
        ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); ctx.set_line_width(s * 0.045); ctx.move_to(0, 0); ctx.line_to(0, -s * 0.85); ctx.stroke()
        ctx.restore()
    steam(ctx, cx, top + h * 0.02, w * 1.0, t, a * steam_a, n=4, rise=s * 1.1)
    if label:
        font(ctx, max(18, int(s * 0.2)), "Black"); text(ctx, label, cx, base - h * 0.42, A_(INK, a), align="center")
    if sub:
        font(ctx, max(14, int(s * 0.11)), "Bold"); text(ctx, sub, cx, base - h * 0.24, A_(hexc("4A3410"), a), align="center", spacing=1)

def leaf_plate(ctx, cx, cy, s, a=1.0, food=1.0, rot=0.0, heap=0.0, heap_col=None):
    """banana leaf seen at an angle, with small heaps of food; heap > 0 draws one tall pile (used as a bar)"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.save(); SCx(ctx, 1, 0.42)
    ctx.move_to(-s, 0); ctx.curve_to(-s * 0.7, -s * 0.62, s * 0.7, -s * 0.62, s * 1.05, -s * 0.08)
    ctx.curve_to(s * 0.7, s * 0.6, -s * 0.7, s * 0.62, -s, 0); ctx.close_path()
    g = cairo.LinearGradient(0, -s * 0.6, 0, s * 0.6); g.add_color_stop_rgba(0, *hexc("58B864")[:3], a); g.add_color_stop_rgba(1, *LEAF_D[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*hexc("BFE3A8")[:3], 0.7 * a); ctx.set_line_width(s * 0.03); ctx.move_to(-s * 0.95, 0); ctx.line_to(s * 0.98, -s * 0.06); ctx.stroke()
    ctx.set_source_rgba(*hexc("2C7A3C")[:3], 0.6 * a); ctx.set_line_width(s * 0.012)
    for k in range(-7, 8):
        x = k * s * 0.12; ctx.move_to(x, -s * 0.02); ctx.line_to(x + s * 0.12, -s * 0.5 * (1 - abs(k) / 9)); ctx.move_to(x, s * 0.0); ctx.line_to(x + s * 0.12, s * 0.5 * (1 - abs(k) / 9))
    ctx.stroke()
    ctx.restore()
    if food > 0:
        for (dx, dy, r, c) in ((-0.45, -0.02, 0.2, RICE), (0.05, -0.08, 0.13, DAL), (0.38, 0.02, 0.12, SABZI), (0.15, 0.12, 0.1, CURRY)):
            rr = s * r * clamp(food)
            ctx.set_source_rgba(*c[:3], a); ctx.save(); ctx.translate(dx * s, dy * s); SCx(ctx, 1, 0.62); ctx.arc(0, 0, rr, math.pi, 0); ctx.close_path(); ctx.fill(); ctx.restore()
    if heap > 0:
        hc = heap_col or AMBER2
        hw = s * 0.55
        ctx.set_source_rgba(*hc[:3], a)
        ctx.move_to(-hw, 0); ctx.curve_to(-hw * 0.9, -heap * 0.7, -hw * 0.4, -heap, 0, -heap)
        ctx.curve_to(hw * 0.4, -heap, hw * 0.9, -heap * 0.7, hw, 0); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.22 * a); ctx.move_to(-hw * 0.5, -heap * 0.15); ctx.curve_to(-hw * 0.45, -heap * 0.6, -hw * 0.25, -heap * 0.85, -hw * 0.05, -heap * 0.92); ctx.set_line_width(s * 0.05); ctx.stroke()
    ctx.restore()

def seated(ctx, x, base, s, col, a=1.0, t=0.0, eat=0.0, ph=0.0):
    """a guest sitting cross-legged on the floor, front view; base is the floor line"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("1C2945")[:3], a)
    ctx.save(); ctx.translate(x, base - s * 0.18); SCx(ctx, 1, 0.38); ctx.arc(0, 0, s * 0.62, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - s * 0.32, base - s * 1.15, s * 0.64, s * 0.8, s * 0.2); ctx.fill()
    hy = base - s * 1.38 - s * 0.03 * math.sin(t * 3 + ph) * eat
    ctx.set_source_rgba(*SKIN[:3], a); ctx.arc(x, hy, s * 0.24, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("2B2018")[:3], a); ctx.arc(x, hy - s * 0.06, s * 0.245, math.pi, 0); ctx.fill()
    # arm reaching to the plate
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rr = 0.5 + 0.5 * math.sin(t * 2.4 + ph) if eat > 0 else 0.0
    ctx.move_to(x + s * 0.26, base - s * 1.0); ctx.line_to(x + s * 0.42, base - s * mix(0.55, 0.95, rr * eat)); ctx.stroke()
    ctx.move_to(x - s * 0.26, base - s * 1.0); ctx.line_to(x - s * 0.38, base - s * 0.5); ctx.stroke()

def guest_line(ctx, x0, y0, x1, y1, n, s0, s1, t, a=1.0, p=1.0, food=1.0, eat=1.0, plate=True, cols=SHIRT, seed=0, back_first=True):
    """n guests along a line from (x0,y0) [near] to (x1,y1) [far]; each with a leaf plate in front"""
    items = []
    for k in range(n):
        u = k / max(1, n - 1)
        q = clamp(p * n - k) if p < 1 else 1.0
        if q <= 0: continue
        x = mix(x0, x1, u); y = mix(y0, y1, u); s = mix(s0, s1, u)
        items.append((k, x, y, s, q))
    for k, x, y, s, q in (reversed(items) if back_first else items):
        seated(ctx, x, y, s, cols[(k + seed) % len(cols)], a * q, t, eat, ph=k * 1.3)
        if plate: leaf_plate(ctx, x + s * 0.05, y + s * 0.18, s * 0.62, a * q, food)

def string_lights(ctx, x0, x1, y, sag, t, a=1.0, n=26, seed=0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("5A6A88")[:3], 0.8 * a); ctx.set_line_width(2)
    pts = []
    for k in range(n + 1):
        u = k / n; x = mix(x0, x1, u); yy = y + sag * 4 * u * (1 - u); pts.append((x, yy))
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.stroke()
    cols = (AMBER2, hexc("FF8A65"), hexc("FFE082"), hexc("80DEEA"))
    for k, (x, yy) in enumerate(pts[1:-1]):
        tw = 0.6 + 0.4 * math.sin(t * 4 + k * 1.7 + seed)
        c = cols[(k + seed) % len(cols)]
        glow(ctx, x, yy + 10, 26, c, 0.35 * tw * a)
        ctx.set_source_rgba(*c[:3], a * (0.6 + 0.4 * tw)); ctx.arc(x, yy + 10, 6, 0, 6.283); ctx.fill()

def marigold(ctx, x0, x1, y, a=1.0, n=18):
    """a hanging marigold garland swag"""
    if a <= 0: return
    for k in range(n * 3):
        u = k / (n * 3 - 1); x = mix(x0, x1, u); yy = y + 40 * math.sin(math.pi * ((u * n) % 1))
        c = hexc("F5A524") if k % 2 else hexc("F07A1A")
        ctx.set_source_rgba(*c[:3], a); ctx.arc(x, yy, 9, 0, 6.283); ctx.fill()

def cook(ctx, x, base, s, a=1.0, t=0.0, stir=True):
    """a cook in an apron with a long ladle"""
    if a <= 0: return
    ctx.set_source_rgba(*WHITE[:3], a); rrect(ctx, x - s * 0.34, base - s * 1.55, s * 0.68, s * 0.95, s * 0.16); ctx.fill()
    ctx.set_source_rgba(*hexc("2A3550")[:3], a); ctx.rectangle(x - s * 0.27, base - s * 0.62, s * 0.22, s * 0.62); ctx.rectangle(x + s * 0.05, base - s * 0.62, s * 0.22, s * 0.62); ctx.fill()
    ctx.set_source_rgba(*SKIN[:3], a); ctx.arc(x, base - s * 1.8, s * 0.25, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); rrect(ctx, x - s * 0.24, base - s * 2.28, s * 0.48, s * 0.3, s * 0.12); ctx.fill()
    ctx.arc(x, base - s * 2.28, s * 0.22, math.pi, 0); ctx.fill()

def coin_stack(ctx, cx, base, w, h, a=1.0, col=AMBER2, n=None):
    """stack of coins of a given height (used as a bar of plate value)"""
    if a <= 0 or h <= 0: return
    ctx.new_path()
    ch = w * 0.16; n = n or max(1, int(h / ch))
    for k in range(n):
        y = base - k * ch
        ctx.set_source_rgba(*mixc(BRASS_D, col, 0.6 + 0.4 * (k % 2))[:3], a)
        ctx.save(); ctx.translate(cx, y); SCx(ctx, 1, 0.3); ctx.arc(0, 0, w / 2, 0, math.pi); ctx.restore(); ctx.fill()
        ctx.rectangle(cx - w / 2, y - ch, w, ch); ctx.fill()
        ctx.set_source_rgba(*col[:3], a); ctx.save(); ctx.translate(cx, y - ch); SCx(ctx, 1, 0.3); ctx.arc(0, 0, w / 2, 0, 6.283); ctx.restore(); ctx.fill()

def steam_cover(ctx, old, new, p):
    """sixteenth kind: a cloud of steam billows up over the old scene and thins out on the new one"""
    q = clamp(p * 2) if p < 0.5 else clamp((1 - p) * 2)
    ctx.set_source(old if p < 0.5 else new); ctx.paint()
    dens = eio(q)
    ctx.set_source_rgba(0.85, 0.88, 0.94, 0.55 * dens); ctx.paint()
    for k in range(42):
        bx = (k * 173 + 60) % (W + 200) - 100
        by = H + 120 - ((k * 97) % 700) - dens * 900 * (0.7 + 0.3 * ((k * 31) % 10) / 10)
        r = 180 + (k * 53) % 200
        g = cairo.RadialGradient(bx, by, 0, bx, by, r)
        g.add_color_stop_rgba(0, 0.95, 0.96, 0.99, 0.7 * dens); g.add_color_stop_rgba(1, 0.95, 0.96, 0.99, 0)
        ctx.set_source(g); ctx.arc(bx, by, r, 0, 6.283); ctx.fill()
