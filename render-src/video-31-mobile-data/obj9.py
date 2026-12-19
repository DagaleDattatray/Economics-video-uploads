"""video 09 objects: a giant weighing scale at the border, goods crates, glass service boxes,
sewing machine, party table, grocer stall, office, supply chain"""
import math, cairo
from common import *
from fx import rtext, rw
from obj7 import SCs, figure, light_leak, paint_blur
from obj8 import hills, dollar_drop, gold_bar, gold_stack, oil_drum, bond, calendar_page, archive_look, plane, handshake

BRASS = hexc("C9A24A"); BRASS2 = hexc("8C6A22"); BRASS_HI = hexc("F2D27A")
SELL_C = hexc("4FB286"); BUY_C = CORAL
GOODS_COLS = [hexc("3F6FB5"), hexc("2BA39A"), hexc("8C7BD6"), hexc("E07A5F"), hexc("D9A441"), hexc("5C8DD6")]

def brass_fill(ctx, x0, y0, x1, y1, a):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *BRASS_HI[:3], a); g.add_color_stop_rgba(0.5, *BRASS[:3], a); g.add_color_stop_rgba(1, *BRASS2[:3], a)
    ctx.set_source(g)

def scale_geom(cx, py, tilt, Lb=520, hang=250):
    """returns pan centres (left, right) as (x, y) of the pan rim"""
    ca, sa = math.cos(tilt), math.sin(tilt)
    lx, ly = cx - Lb * ca, py - Lb * sa
    rx, ry = cx + Lb * ca, py + Lb * sa
    return (lx, ly + hang), (rx, ry + hang)

def balance_scale(ctx, cx, py, tilt, a=1.0, t=0.0, floor=None, Lb=520, hang=250, pan_w=330, left=None, right=None, labels=None, glow_side=None):
    """giant two-pan scale. tilt>0: right pan goes down. left/right(ctx, x, y): draw the load sitting on the pan rim at y"""
    if a <= 0: return
    floor = floor or py + 560
    # post and base
    brass_fill(ctx, cx - 26, 0, cx + 26, 0, a); rrect(ctx, cx - 22, py, 44, floor - py - 30, 8); ctx.fill()
    brass_fill(ctx, cx - 200, 0, cx + 200, 0, a); rrect(ctx, cx - 190, floor - 40, 380, 40, 12); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.rectangle(cx - 190, floor - 8, 380, 8); ctx.fill()
    (lx, ly), (rx, ry) = scale_geom(cx, py, tilt, Lb, hang)
    # strings + pans
    for k, (x, y, load) in enumerate(((lx, ly, left), (rx, ry, right))):
        ex = cx + (-1 if k == 0 else 1) * Lb * math.cos(tilt); ey = py + (-1 if k == 0 else 1) * Lb * math.sin(tilt)
        if glow_side == k: glow(ctx, x, y - 40, 260, SELL_C if k == 0 else BUY_C, 0.35 * a)
        ctx.set_source_rgba(*BRASS_HI[:3], 0.8 * a); ctx.set_line_width(3)
        for dx in (-pan_w * 0.42, 0, pan_w * 0.42):
            ctx.move_to(ex, ey); ctx.line_to(x + dx, y); ctx.stroke()
        if load: load(ctx, x, y)
        # pan dish
        brass_fill(ctx, x - pan_w / 2, y, x + pan_w / 2, y + 40, a)
        ctx.move_to(x - pan_w / 2, y); ctx.curve_to(x - pan_w * 0.35, y + 46, x + pan_w * 0.35, y + 46, x + pan_w / 2, y); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*BRASS_HI[:3], a); ctx.rectangle(x - pan_w / 2 - 6, y - 3, pan_w + 12, 6); ctx.fill()
        if labels:
            font(ctx, 26, "Black"); text(ctx, labels[k], x, y + 84, A_(SELL_C if k == 0 else BUY_C, a), align="center", spacing=3)
    # beam
    ctx.save(); ctx.translate(cx, py); ctx.rotate(tilt)
    brass_fill(ctx, 0, -14, 0, 14, a); rrect(ctx, -Lb - 14, -12, 2 * Lb + 28, 24, 10); ctx.fill()
    for sx in (-1, 1):
        ctx.set_source_rgba(*BRASS2[:3], a); ctx.arc(sx * Lb, 0, 16, 0, 6.283); ctx.fill()
    ctx.restore()
    # pointer + dial
    ctx.set_source_rgba(*BRASS2[:3], a); ctx.arc(cx, py, 30, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*BRASS_HI[:3], a); ctx.arc(cx, py, 14, 0, 6.283); ctx.fill()
    ctx.save(); ctx.translate(cx, py); ctx.rotate(tilt)
    ctx.set_source_rgba(*WHITE[:3], a); ctx.move_to(-6, 0); ctx.line_to(0, -110); ctx.line_to(6, 0); ctx.close_path(); ctx.fill()
    ctx.restore()

def crate_stack(ctx, x, y, n, a=1.0, w=62, h=46, cols=GOODS_COLS, per_row=4, labels=None, t0_list=None, t=0.0):
    """stack of n crates sitting on (x, y), centred. labels: optional list of short words"""
    k = 0
    for i in range(n):
        r = i // per_row; c = i % per_row
        nr = min(per_row, n - r * per_row)
        bx = x - nr * (w + 4) / 2 + c * (w + 4) + (r % 2) * 6
        by = y - (r + 1) * (h + 3)
        aa = a
        drop = 0.0
        if t0_list:
            q = P(t, t0_list[i], t0_list[i] + 0.35, eo5)
            if q <= 0: continue
            drop = (1 - q) * -160; aa = a * clamp(q * 2)
        col = cols[i % len(cols)]
        ctx.set_source_rgba(*col[:3], aa); rrect(ctx, bx, by + drop, w, h, 4); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.22 * aa); ctx.set_line_width(2)
        for j in range(1, 4):
            ctx.move_to(bx + w * j / 4, by + drop + 4); ctx.line_to(bx + w * j / 4, by + drop + h - 4); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.18 * aa); ctx.rectangle(bx, by + drop, w, 4); ctx.fill()
        if labels and i < len(labels) and labels[i]:
            font(ctx, 13, "Black"); text(ctx, labels[i], bx + w / 2, by + drop + h / 2 + 5, A_(WHITE, aa), align="center")

def glass_box(ctx, x, y, s, a=1.0, kind="laptop", t=0.0):
    """a see-through service box (outline cube with a glowing icon), bottom-centre at x, y"""
    if a <= 0: return
    w = s; h = s * 0.82; d = s * 0.22
    ctx.set_source_rgba(*TEAL[:3], 0.16 * a); rrect(ctx, x - w / 2, y - h, w, h, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("7FE3D6")[:3], 0.9 * a); ctx.set_line_width(2.5); rrect(ctx, x - w / 2, y - h, w, h, 6); ctx.stroke()
    ctx.move_to(x - w / 2 + 6, y - h); ctx.line_to(x - w / 2 + 6 + d, y - h - d); ctx.line_to(x + w / 2 + d, y - h - d); ctx.line_to(x + w / 2 + d, y - d); ctx.line_to(x + w / 2, y); ctx.stroke()
    glow(ctx, x, y - h / 2, s * 0.8, TEAL, 0.25 * a * (0.8 + 0.2 * math.sin(t * 3 + x)))
    service_icon(ctx, x, y - h / 2, s * 0.5, kind, a)

def service_icon(ctx, x, y, s, kind, a=1.0, col=None):
    col = col or hexc("BFF4EC")
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, s * 0.08))
    if kind == "laptop":
        rrect(ctx, x - s * 0.42, y - s * 0.34, s * 0.84, s * 0.5, 4); ctx.stroke()
        ctx.move_to(x - s * 0.55, y + s * 0.24); ctx.line_to(x + s * 0.55, y + s * 0.24); ctx.stroke()
        font(ctx, s * 0.26, "Black"); text(ctx, "</>", x, y - s * 0.02, A_(col, a), align="center")
    elif kind == "headset":
        ctx.arc(x, y, s * 0.36, math.pi, 2 * math.pi); ctx.stroke()
        for sx in (-1, 1): rrect(ctx, x + sx * s * 0.36 - s * 0.1, y - s * 0.04, s * 0.2, s * 0.3, 4); ctx.fill()
        ctx.move_to(x + s * 0.36, y + s * 0.24); ctx.curve_to(x + s * 0.3, y + s * 0.44, x + s * 0.1, y + s * 0.44, x, y + s * 0.42); ctx.stroke()
    elif kind == "plan":
        ctx.rectangle(x - s * 0.4, y - s * 0.36, s * 0.8, s * 0.72); ctx.stroke()
        ctx.move_to(x - s * 0.3, y + s * 0.2); ctx.line_to(x - s * 0.05, y - s * 0.12); ctx.line_to(x + s * 0.12, y + s * 0.06); ctx.line_to(x + s * 0.3, y - s * 0.22); ctx.stroke()
    elif kind == "chat":
        rrect(ctx, x - s * 0.42, y - s * 0.32, s * 0.84, s * 0.52, 8); ctx.stroke()
        ctx.move_to(x - s * 0.2, y + s * 0.2); ctx.line_to(x - s * 0.3, y + s * 0.4); ctx.line_to(x - s * 0.02, y + s * 0.2); ctx.stroke()

def glass_row(ctx, x, y, n, s, a, t, t0_list=None, kinds=("laptop", "headset", "plan", "chat"), per=3):
    for i in range(n):
        r = i // per; c = i % per; nr = min(per, n - r * per)
        bx = x - (nr - 1) * (s + 8) / 2 + c * (s + 8)
        by = y - r * (s * 0.82 + 14)
        q = 1.0; dy = 0
        if t0_list:
            q = P(t, t0_list[i], t0_list[i] + 0.4, eo5)
            if q <= 0: continue
            dy = (1 - q) * -140
        glass_box(ctx, bx, by + dy, s, a * clamp(q * 2), kinds[i % len(kinds)], t)

def border_gate(ctx, cx, base, s, a=1.0, t=0.0):
    """two gate posts with an arch and a small flag, centred behind the scale"""
    if a <= 0: return
    for sx in (-1, 1):
        x = cx + sx * 760 * s
        ctx.set_source_rgba(*hexc("22324F")[:3], a); rrect(ctx, x - 30 * s, base - 520 * s, 60 * s, 520 * s, 6); ctx.fill()
        ctx.set_source_rgba(*hexc("2E4268")[:3], a); rrect(ctx, x - 44 * s, base - 540 * s, 88 * s, 30 * s, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("1B2944")[:3], 0.9 * a); ctx.set_line_width(14 * s)
    ctx.move_to(cx - 760 * s, base - 525 * s); ctx.curve_to(cx - 300 * s, base - 640 * s, cx + 300 * s, base - 640 * s, cx + 760 * s, base - 525 * s); ctx.stroke()

def sewing_machine(ctx, cx, base, s, a=1.0, t=0.0, run=0.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B4E2E")[:3], a); rrect(ctx, cx - 1.2 * s, base - 0.18 * s, 2.4 * s, 0.18 * s, 6); ctx.fill()
    body = hexc("2A2F3A")
    ctx.set_source_rgba(*body[:3], a)
    rrect(ctx, cx - 0.9 * s, base - 0.38 * s, 1.6 * s, 0.22 * s, 8); ctx.fill()
    rrect(ctx, cx + 0.38 * s, base - 1.1 * s, 0.32 * s, 0.8 * s, 10); ctx.fill()
    rrect(ctx, cx - 0.85 * s, base - 1.1 * s, 1.55 * s, 0.26 * s, 10); ctx.fill()
    rrect(ctx, cx - 0.85 * s, base - 1.0 * s, 0.24 * s, 0.4 * s, 6); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(3)
    ctx.move_to(cx - 0.6 * s, base - 1.0 * s); ctx.line_to(cx + 0.3 * s, base - 1.0 * s); ctx.stroke()
    # wheel
    ctx.save(); ctx.translate(cx + 0.74 * s, base - 0.82 * s); ctx.rotate(t * 8 * run)
    ctx.set_source_rgba(*hexc("8A9BB8")[:3], a); ctx.arc(0, 0, 0.2 * s, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*body[:3], a); ctx.rectangle(-0.02 * s, -0.2 * s, 0.04 * s, 0.4 * s); ctx.fill()
    ctx.restore()
    # needle bobbing
    ny = 0.06 * s * math.sin(t * 22) * run
    ctx.set_source_rgba(*WHITE[:3], a); ctx.rectangle(cx - 0.75 * s, base - 0.62 * s + ny, 0.04 * s, 0.2 * s); ctx.fill()
    # cloth
    ctx.set_source_rgba(*hexc("D96C8A")[:3], a); ctx.move_to(cx - 1.15 * s, base - 0.38 * s)
    ctx.line_to(cx - 0.3 * s, base - 0.42 * s); ctx.line_to(cx - 0.2 * s, base - 0.38 * s); ctx.line_to(cx - 1.1 * s, base - 0.34 * s); ctx.close_path(); ctx.fill()

def shirt(ctx, cx, cy, s, col, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(cx - 0.25 * s, cy - 0.5 * s); ctx.line_to(cx - 0.6 * s, cy - 0.3 * s); ctx.line_to(cx - 0.48 * s, cy - 0.05 * s)
    ctx.line_to(cx - 0.34 * s, cy - 0.12 * s); ctx.line_to(cx - 0.34 * s, cy + 0.5 * s); ctx.line_to(cx + 0.34 * s, cy + 0.5 * s)
    ctx.line_to(cx + 0.34 * s, cy - 0.12 * s); ctx.line_to(cx + 0.48 * s, cy - 0.05 * s); ctx.line_to(cx + 0.6 * s, cy - 0.3 * s)
    ctx.line_to(cx + 0.25 * s, cy - 0.5 * s); ctx.curve_to(cx + 0.1 * s, cy - 0.38 * s, cx - 0.1 * s, cy - 0.38 * s, cx - 0.25 * s, cy - 0.5 * s); ctx.fill()

def party(ctx, cx, base, s, a=1.0, t=0.0, gone=0.0):
    """table with a cake and balloons; gone 0..1 empties it"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B4E2E")[:3], a); rrect(ctx, cx - 1.3 * s, base - 0.62 * s, 2.6 * s, 0.1 * s, 4); ctx.fill()
    for sx in (-1, 1): ctx.rectangle(cx + sx * 1.1 * s - 0.04 * s, base - 0.55 * s, 0.08 * s, 0.55 * s); ctx.fill()
    k = 1 - gone
    if k > 0:
        ctx.set_source_rgba(*hexc("F4E1C1")[:3], a * k); rrect(ctx, cx - 0.4 * s, base - 0.98 * s, 0.8 * s, 0.36 * s, 8); ctx.fill()
        ctx.set_source_rgba(*hexc("D96C8A")[:3], a * k); rrect(ctx, cx - 0.4 * s, base - 1.0 * s, 0.8 * s, 0.1 * s, 6); ctx.fill()
        for j in range(3):
            x = cx - 0.2 * s + j * 0.2 * s
            ctx.set_source_rgba(*WHITE[:3], a * k); ctx.rectangle(x - 0.015 * s, base - 1.14 * s, 0.03 * s, 0.14 * s); ctx.fill()
            ctx.set_source_rgba(*AMBER2[:3], a * k * (0.7 + 0.3 * math.sin(t * 12 + j))); ctx.arc(x, base - 1.18 * s, 0.04 * s, 0, 6.283); ctx.fill()
        for j, col in enumerate((CORAL, AMBER, TEAL, hexc("8C7BD6"))):
            bx = cx - 1.0 * s + j * 0.66 * s; by = base - 1.9 * s - 0.08 * s * math.sin(t * 2 + j) - gone * 2.5 * s
            ctx.set_source_rgba(*WHITE[:3], 0.5 * a * k); ctx.set_line_width(1.5); ctx.move_to(bx, by + 0.3 * s); ctx.line_to(bx + 0.05 * s, by + 0.9 * s); ctx.stroke()
            ctx.save(); ctx.translate(bx, by); SCs(ctx, 1, 1.2); ctx.set_source_rgba(*col[:3], a * k); ctx.arc(0, 0, 0.25 * s, 0, 6.283); ctx.fill(); ctx.restore()

def bill_paper(ctx, cx, cy, s, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*hexc("EAF0FA")[:3], a); ctx.move_to(-0.4 * s, -0.6 * s); ctx.line_to(0.4 * s, -0.6 * s)
    for j in range(8): ctx.line_to(0.4 * s - j * 0.1 * s, 0.6 * s + (0.05 * s if j % 2 else 0))
    ctx.line_to(-0.4 * s, 0.6 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.5 * a)
    for j in range(4): ctx.rectangle(-0.28 * s, -0.4 * s + j * 0.2 * s, 0.56 * s * (0.6 if j == 3 else 1), 0.05 * s); ctx.fill()
    font(ctx, 0.22 * s, "Black"); text(ctx, "BILL", 0, 0.48 * s, A_(CORAL, a), align="center")
    ctx.restore()

def stall(ctx, cx, base, s, a=1.0, t=0.0):
    """a small grocery stall with a striped awning and produce"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B4E2E")[:3], a); rrect(ctx, cx - s, base - 0.5 * s, 2 * s, 0.5 * s, 6); ctx.fill()
    for sx in (-1, 1): ctx.rectangle(cx + sx * 0.95 * s - 0.04 * s, base - 1.5 * s, 0.08 * s, 1.0 * s); ctx.fill()
    for j in range(6):
        ctx.set_source_rgba(*(CORAL if j % 2 == 0 else WHITE)[:3], a)
        ctx.move_to(cx - 1.1 * s + j * 2.2 * s / 6, base - 1.55 * s); ctx.line_to(cx - 1.1 * s + (j + 1) * 2.2 * s / 6, base - 1.55 * s)
        ctx.line_to(cx - 1.1 * s + (j + 1) * 2.2 * s / 6, base - 1.32 * s); ctx.curve_to(cx - 1.1 * s + (j + 0.8) * 2.2 * s / 6, base - 1.25 * s, cx - 1.1 * s + (j + 0.2) * 2.2 * s / 6, base - 1.25 * s, cx - 1.1 * s + j * 2.2 * s / 6, base - 1.32 * s); ctx.close_path(); ctx.fill()
    for j in range(9):
        col = (GREEN, AMBER, CORAL)[j % 3]
        ctx.set_source_rgba(*col[:3], a); ctx.arc(cx - 0.8 * s + j * 0.2 * s, base - 0.58 * s - 0.05 * s * (j % 2), 0.09 * s, 0, 6.283); ctx.fill()
    font(ctx, 0.2 * s, "Black"); text(ctx, "GROCER", cx, base - 0.2 * s, A_(WHITE, a), align="center", spacing=2)

def office(ctx, cx, base, s, a=1.0, lit=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2E4268")[:3], a); rrect(ctx, cx - 0.7 * s, base - 2.2 * s, 1.4 * s, 2.2 * s, 6); ctx.fill()
    for r in range(7):
        for c in range(4):
            on = ((r * 7 + c * 3) % 5) < 3
            ctx.set_source_rgba(*(AMBER2 if on else hexc("1B2944"))[:3], a * (lit if on else 1)); ctx.rectangle(cx - 0.55 * s + c * 0.3 * s, base - 2.05 * s + r * 0.27 * s, 0.18 * s, 0.16 * s); ctx.fill()
    font(ctx, 0.2 * s, "Black"); text(ctx, "EMPLOYER", cx, base + 0.32 * s, A_(WHITE, a), align="center", spacing=2)

def coin(ctx, x, y, r, a=1.0, col=AMBER2):
    if a <= 0: return
    ctx.set_source_rgba(*BRASS2[:3], a); ctx.arc(x + 2, y + 2, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    font(ctx, r * 1.2, "Black"); text(ctx, "$", x, y + r * 0.42, A_(BRASS2, a), align="center")

def chain_link(ctx, x0, y0, x1, y1, a=1.0, broken=0.0, col=None):
    """a row of chain links from (x0,y0) to (x1,y1); broken opens a gap in the middle"""
    col = col or hexc("8A9BB8")
    n = 9; dx = (x1 - x0) / n; dy = (y1 - y0) / n
    for i in range(n):
        if broken > 0 and i == n // 2:
            continue
        sh = 0
        if broken > 0: sh = (-1 if i < n // 2 else 1) * 26 * broken
        x = x0 + dx * (i + 0.5) + sh; y = y0 + dy * (i + 0.5) + (8 * broken if broken else 0)
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.atan2(dy, dx))
        ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(8)
        rrect(ctx, -dx * 0.55, -16 if i % 2 == 0 else -6, dx * 1.1, 32 if i % 2 == 0 else 12, 12); ctx.stroke()
        ctx.restore()

def pill(ctx, x, y, s, a=1.0, rot=0.3):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*WHITE[:3], a); rrect(ctx, -s, -s * 0.4, s, s * 0.8, s * 0.4); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, 0, -s * 0.4, s, s * 0.8, s * 0.4); ctx.fill()
    ctx.restore()

def chip_part(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("1F2A3A")[:3], a); rrect(ctx, x - s / 2, y - s / 2, s, s, 4); ctx.fill()
    ctx.set_source_rgba(*hexc("C0C8D6")[:3], a); ctx.set_line_width(2)
    for j in range(4):
        for sx in (-1, 1):
            yy = y - s * 0.35 + j * s * 0.23; ctx.move_to(x + sx * s / 2, yy); ctx.line_to(x + sx * s * 0.68, yy); ctx.stroke()
    ctx.set_source_rgba(*TEAL[:3], a); rrect(ctx, x - s * 0.25, y - s * 0.25, s * 0.5, s * 0.5, 3); ctx.fill()

def gdp_bar(ctx, x, y, w, h, frac, a=1.0, col=CORAL):
    """a long bar = the whole economy, with a sliver for the gap"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2E4268")[:3], a); rrect(ctx, x, y, w, h, 10); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x + w - max(6, w * frac), y, max(6, w * frac), h, 4); ctx.fill()
