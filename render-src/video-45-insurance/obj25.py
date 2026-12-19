"""video 25 objects: a fruit seller's crate of 100 mangoes (loans), rot spreading, a provision coin box,
a capital cushion, missed-rent calendar, merging bank dots, wooden-slat transition"""
import cairo, math
from common import *
from fx import *

MANGO = hexc("F7B23B"); MANGO2 = hexc("FFD45E"); MANGOG = hexc("8DBF3F")
ROT = hexc("6B4A2B"); ROT2 = hexc("3E2A18")
WOOD = hexc("9A6A3C"); WOOD2 = hexc("C08A52"); WOODD = hexc("5E3E22")
LEAFC = hexc("3E9E5A")
CUSH = hexc("5B8DEF"); CUSH2 = hexc("8FB3FF")

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(max(sx, 1e-4), max(sy, 1e-4))

def _h(k):
    x = math.sin(k * 127.1 + 311.7) * 43758.5453
    return x - math.floor(x)

def mango(ctx, x, y, r, rot=0.0, a=1.0, ang=0.0, seed=0, leaf=True, glow_=0.0):
    """a kidney-shaped mango; rot 0 fresh (yellow-orange with a green shoulder) to 1 rotten (brown, spots, sagging)"""
    if a <= 0 or r <= 0.5: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang + (seed % 5 - 2) * 0.12)
    sag = 1 - 0.12 * rot
    SCs(ctx, 1.0, sag)
    if glow_ > 0:
        glow(ctx, 0, 0, r * 1.6, GREEN, 0.35 * glow_ * a)
    # body: two arcs make a kidney
    ctx.new_path()
    ctx.move_to(-r * 0.95, 0)
    ctx.curve_to(-r * 1.0, -r * 0.85, r * 0.55, -r * 0.95, r * 0.95, -r * 0.2)
    ctx.curve_to(r * 1.15, r * 0.45, r * 0.4, r * 0.95, -r * 0.2, r * 0.82)
    ctx.curve_to(-r * 0.7, r * 0.72, -r * 0.92, r * 0.4, -r * 0.95, 0)
    ctx.close_path()
    c1 = mixc(MANGO2, ROT, clamp(rot * 1.3)); c2 = mixc(MANGO, ROT2, clamp(rot * 1.2)); cg = mixc(MANGOG, ROT, clamp(rot * 1.5))
    g = cairo.RadialGradient(-r * 0.3, -r * 0.35, r * 0.1, 0, 0, r * 1.2)
    g.add_color_stop_rgba(0, *c1[:3], a); g.add_color_stop_rgba(0.6, *c2[:3], a); g.add_color_stop_rgba(1, *mixc(c2, cg, 0.6)[:3], a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.set_line_width(max(1, r * 0.06)); ctx.stroke()
    # shine
    if rot < 0.7:
        ctx.set_source_rgba(1, 1, 1, 0.35 * a * (1 - rot)); ctx.save(); ctx.translate(-r * 0.35, -r * 0.4); SCs(ctx, 1.0, 0.5)
        ctx.arc(0, 0, r * 0.22, 0, 6.283); ctx.restore(); ctx.fill()
    # rot spots
    if rot > 0.05:
        for k in range(6):
            sx = (_h(seed * 7 + k) - 0.5) * r * 1.2; sy = (_h(seed * 13 + k * 3) - 0.5) * r * 0.9
            sr = r * (0.12 + 0.22 * _h(seed + k * 11)) * clamp(rot * 1.6 - k * 0.12)
            if sr <= 0.5: continue
            ctx.set_source_rgba(*ROT2[:3], 0.85 * a); ctx.arc(sx, sy, sr, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*hexc("8A8F6A")[:3], 0.45 * a * clamp(rot * 2 - 1)); ctx.arc(sx + sr * 0.2, sy - sr * 0.2, sr * 0.45, 0, 6.283); ctx.fill()
    # stem and leaf
    ctx.set_source_rgba(*mixc(WOODD, ROT2, rot)[:3], a); ctx.set_line_width(max(1, r * 0.1))
    ctx.move_to(-r * 0.55, -r * 0.62); ctx.line_to(-r * 0.7, -r * 0.88); ctx.stroke()
    if leaf and r > 10:
        lc = mixc(LEAFC, ROT, clamp(rot * 1.4))
        ctx.save(); ctx.translate(-r * 0.7, -r * 0.88); ctx.rotate(-0.5 - 0.6 * rot)
        ctx.move_to(0, 0); ctx.curve_to(r * 0.25, -r * 0.3, r * 0.75, -r * 0.25, r * 0.9, 0)
        ctx.curve_to(r * 0.6, r * 0.15, r * 0.25, r * 0.15, 0, 0); ctx.close_path()
        ctx.set_source_rgba(*lc[:3], a); ctx.fill(); ctx.restore()
    ctx.restore()

def crate(ctx, cx, cy, w, h, a=1.0, inside=True):
    """an open wooden crate seen from slightly above; (cx, cy) is the centre of its floor; returns floor box"""
    if a <= 0: return
    t = w * 0.045; dep = h * 0.12
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    # floor
    ctx.set_source_rgba(*WOODD[:3], a); rrect(ctx, x0, y0, w, h, 8); ctx.fill()
    for k in range(1, 6):
        ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.rectangle(x0, y0 + h * k / 6, w, 2); ctx.fill()
    return (x0 + t, y0 + t, x1 - t, y1 - t)

def crate_walls(ctx, cx, cy, w, h, a=1.0, front=1.0):
    """the four wooden rims drawn after the mangoes, plus a front board"""
    if a <= 0: return
    t = w * 0.045
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    for (rx, ry, rw_, rh_) in ((x0 - t * 0.3, y0 - t, w + t * 0.6, t), (x0 - t * 0.3, y1, w + t * 0.6, t * 1.4),
                               (x0 - t, y0 - t, t, h + t * 2.4), (x1, y0 - t, t, h + t * 2.4)):
        g = cairo.LinearGradient(rx, ry, rx, ry + rh_)
        g.add_color_stop_rgba(0, *WOOD2[:3], a); g.add_color_stop_rgba(1, *WOOD[:3], a)
        ctx.set_source(g); rrect(ctx, rx, ry, rw_, rh_, 5); ctx.fill()
        ctx.set_source_rgba(*WOODD[:3], 0.6 * a); ctx.set_line_width(2); rrect(ctx, rx, ry, rw_, rh_, 5); ctx.stroke()
    # nails
    for (nx, ny) in ((x0 - t / 2, y0 - t / 2), (x1 + t / 2, y0 - t / 2), (x0 - t / 2, y1 + t * 0.7), (x1 + t / 2, y1 + t * 0.7)):
        ctx.set_source_rgba(*hexc("3A2A1C")[:3], a); ctx.arc(nx, ny, t * 0.13, 0, 6.283); ctx.fill()
    if front > 0:
        # front board with stencil
        fy = y1 + t * 1.4
        g = cairo.LinearGradient(0, fy, 0, fy + h * 0.16)
        g.add_color_stop_rgba(0, *WOOD[:3], a * front); g.add_color_stop_rgba(1, *WOODD[:3], a * front)
        ctx.set_source(g); ctx.rectangle(x0 - t, fy, w + 2 * t, h * 0.16); ctx.fill()
        for k in range(3):
            ctx.set_source_rgba(0, 0, 0, 0.15 * a * front); ctx.rectangle(x0 - t, fy + h * 0.16 * (k + 1) / 3 - 1, w + 2 * t, 2); ctx.fill()

def mango_crate(ctx, cx, cy, w, h, a=1.0, rot=None, pop=None, n=100, cols=10, glow_fn=None, hide=None, lifted=None, front=1.0, t=0.0):
    """crate of n mangoes in a grid; rot(k) -> 0..1, pop(k) -> 0..1 scale-in, hide(k) -> True to skip"""
    if a <= 0: return
    box = crate(ctx, cx, cy, w, h, a)
    x0, y0, x1, y1 = box
    rows = int(math.ceil(n / cols))
    cw = (x1 - x0) / cols; ch = (y1 - y0) / rows
    r = min(cw, ch) * 0.52
    for k in range(n):
        if hide and hide(k): continue
        rr, cc = divmod(k, cols)
        px = x0 + cw * (cc + 0.5) + (_h(k) - 0.5) * cw * 0.12
        py = y0 + ch * (rr + 0.5) + (_h(k + 99) - 0.5) * ch * 0.12
        s = pop(k) if pop else 1.0
        if s <= 0: continue
        ro = rot(k) if rot else 0.0
        gl = glow_fn(k) if glow_fn else 0.0
        mango(ctx, px, py, r * clamp(s, 0, 1.2), ro, a * clamp(s * 2), ang=(_h(k + 7) - 0.5) * 0.8, seed=k, leaf=(k % 3 == 0), glow_=gl)
    crate_walls(ctx, cx, cy, w, h, a, front)
    return (x0, y0, cw, ch, r)

def mango_xy(cx, cy, w, h, k, cols=10, n=100):
    t = w * 0.045
    x0, y0, x1, y1 = cx - w / 2 + t, cy - h / 2 + t, cx + w / 2 - t, cy + h / 2 - t
    rows = int(math.ceil(n / cols)); cw = (x1 - x0) / cols; ch = (y1 - y0) / rows
    rr, cc = divmod(k, cols)
    return x0 + cw * (cc + 0.5) + (_h(k) - 0.5) * cw * 0.12, y0 + ch * (rr + 0.5) + (_h(k + 99) - 0.5) * ch * 0.12, min(cw, ch) * 0.52

def coin_box(ctx, cx, base, w, h, fill, a=1.0, label="PROVISION", t=0.0):
    """a steel cash box with a slot and a glass front; coins fill it to 'fill'"""
    if a <= 0: return
    x0 = cx - w / 2; y0 = base - h
    g = cairo.LinearGradient(x0, 0, x0 + w, 0)
    g.add_color_stop_rgba(0, *hexc("3B4A66")[:3], a); g.add_color_stop_rgba(0.5, *hexc("5A6C8E")[:3], a); g.add_color_stop_rgba(1, *hexc("34425C")[:3], a)
    ctx.set_source(g); rrect(ctx, x0, y0, w, h, 16); ctx.fill()
    # glass window
    wx, wy, ww, wh = x0 + w * 0.12, y0 + h * 0.2, w * 0.76, h * 0.68
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85 * a); rrect(ctx, wx, wy, ww, wh, 10); ctx.fill()
    f = clamp(fill)
    if f > 0:
        ctx.save(); rrect(ctx, wx, wy, ww, wh, 10); ctx.clip()
        top = wy + wh * (1 - f)
        # stacked coins as ellipse rows
        rows = int(wh / 16) + 2
        for j in range(rows):
            yy = wy + wh - j * 15
            if yy < top - 8: break
            for i in range(int(ww / 34) + 1):
                xx = wx + 18 + i * 34 + (j % 2) * 17
                ctx.set_source_rgba(*AMBER[:3], a); ctx.save(); ctx.translate(xx, yy); SCs(ctx, 1, 0.38); ctx.arc(0, 0, 17, 0, 6.283); ctx.restore(); ctx.fill()
                ctx.set_source_rgba(*AMBER2[:3], a); ctx.save(); ctx.translate(xx, yy - 3); SCs(ctx, 1, 0.38); ctx.arc(0, 0, 15, 0, 6.283); ctx.restore(); ctx.fill()
        ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.08 * a); rrect(ctx, wx + 8, wy + 8, ww * 0.18, wh - 16, 6); ctx.fill()
    # slot
    ctx.set_source_rgba(0.02, 0.03, 0.06, a); rrect(ctx, cx - w * 0.22, y0 + h * 0.07, w * 0.44, 12, 6); ctx.fill()
    if label:
        font(ctx, max(14, int(w * 0.085)), "Black"); text(ctx, label, cx, base + w * 0.13, A_(AMBER2, a), align="center", spacing=3)

def falling_coin(ctx, x, y, r, a=1.0, spin=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); SCs(ctx, max(0.15, abs(math.cos(spin))), 1)
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(0, 0, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.arc(0, 0, r * 0.75, 0, 6.283); ctx.fill()
    ctx.restore()

def cushion(ctx, cx, cy, w, h, a=1.0, squash=0.0, label=None, col=CUSH):
    """a fat stitched cushion; squash 0..1 flattens it"""
    if a <= 0: return
    hh = h * (1 - 0.35 * squash); ww = w * (1 + 0.06 * squash)
    x0 = cx - ww / 2; y0 = cy - hh / 2
    ctx.new_path()
    ctx.move_to(x0 + hh * 0.5, y0)
    ctx.curve_to(cx - ww * 0.1, y0 - hh * 0.12, cx + ww * 0.1, y0 - hh * 0.12, x0 + ww - hh * 0.5, y0)
    ctx.curve_to(x0 + ww + hh * 0.15, y0, x0 + ww + hh * 0.15, y0 + hh, x0 + ww - hh * 0.5, y0 + hh)
    ctx.curve_to(cx + ww * 0.1, y0 + hh * 1.1, cx - ww * 0.1, y0 + hh * 1.1, x0 + hh * 0.5, y0 + hh)
    ctx.curve_to(x0 - hh * 0.15, y0 + hh, x0 - hh * 0.15, y0, x0 + hh * 0.5, y0)
    ctx.close_path()
    g = cairo.LinearGradient(0, y0, 0, y0 + hh)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.3)[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.35)[:3], a)
    ctx.set_source(g); ctx.fill()
    # stitch line and tufts
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(2.5); ctx.set_dash([10, 8])
    ctx.move_to(x0 + hh * 0.35, cy); ctx.line_to(x0 + ww - hh * 0.35, cy); ctx.stroke(); ctx.set_dash([])
    for k in range(5):
        tx = x0 + ww * (k + 0.5) / 5
        ctx.set_source_rgba(*mixc(col, INK, 0.5)[:3], a); ctx.arc(tx, cy, max(2, hh * 0.05), 0, 6.283); ctx.fill()
    if label:
        font(ctx, max(16, int(hh * 0.22)), "Black"); text(ctx, label, cx, cy + hh * 0.38, A_(WHITE, a), align="center", spacing=3)

def month_sheet(ctx, cx, cy, s, month, state, a=1.0):
    """a wall calendar sheet; state 0 blank, >0 draws a red cross with progress 'state'"""
    if a <= 0: return
    w, h = s, s * 1.1
    x0, y0 = cx - w / 2, cy - h / 2
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, x0 + 6, y0 + 10, w, h, 12); ctx.fill()
    ctx.set_source_rgba(*WHITE[:3], a); rrect(ctx, x0, y0, w, h, 12); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, x0, y0, w, h * 0.26, 12); ctx.fill(); ctx.rectangle(x0, y0 + h * 0.14, w, h * 0.12); ctx.fill()
    font(ctx, int(s * 0.16), "Black"); text(ctx, month, cx, y0 + h * 0.19, A_(WHITE, a), align="center", spacing=2)
    for r in range(4):
        for c in range(5):
            ctx.set_source_rgba(*hexc("C9D1DE")[:3], a); rrect(ctx, x0 + w * 0.1 + c * w * 0.17, y0 + h * 0.34 + r * h * 0.15, w * 0.12, h * 0.1, 3); ctx.fill()
    font(ctx, int(s * 0.1), "Bold"); text(ctx, "EMI DUE", cx, y0 + h * 0.97, A_(INK, 0.7 * a), align="center", spacing=2)
    if state > 0: cross_mark(ctx, cx, cy + h * 0.1, s * 0.34, state)

def project_icon(ctx, kind, cx, base, s, a=1.0, t=0.0, stuck=0.0):
    """big projects banks lent to: power plant, steel mill, road"""
    if a <= 0: return
    grey = mixc(hexc("8C9AB3"), hexc("5A6478"), stuck)
    if kind == "power":
        for k, (dx, hh) in enumerate(((-0.35, 1.0), (0.25, 0.85))):
            x = cx + dx * s; top = base - s * hh; wb = s * 0.42; wt_ = s * 0.28
            ctx.move_to(x - wb / 2, base); ctx.curve_to(x - wt_ / 2, base - s * 0.4 * hh, x - wt_ / 2, top + s * 0.2, x - wt_ * 0.6, top)
            ctx.line_to(x + wt_ * 0.6, top); ctx.curve_to(x + wt_ / 2, top + s * 0.2, x + wt_ / 2, base - s * 0.4 * hh, x + wb / 2, base); ctx.close_path()
            ctx.set_source_rgba(*grey[:3], a); ctx.fill()
            if stuck < 0.5:
                for j in range(3):
                    u = ((t * 0.4 + j / 3) % 1)
                    ctx.set_source_rgba(1, 1, 1, 0.25 * a * (1 - u) * (1 - stuck * 2)); ctx.arc(x + u * s * 0.15, top - u * s * 0.5, s * (0.08 + 0.12 * u), 0, 6.283); ctx.fill()
    elif kind == "steel":
        ctx.set_source_rgba(*grey[:3], a); ctx.rectangle(cx - s * 0.55, base - s * 0.5, s * 1.1, s * 0.5); ctx.fill()
        for k in range(3):
            ctx.move_to(cx - s * 0.55 + k * s * 0.37, base - s * 0.5); ctx.line_to(cx - s * 0.37 + k * s * 0.37, base - s * 0.68); ctx.line_to(cx - s * 0.18 + k * s * 0.37, base - s * 0.5); ctx.fill()
        ctx.rectangle(cx + s * 0.3, base - s * 1.05, s * 0.12, s * 0.6); ctx.fill()
        glo = (1 - stuck)
        ctx.set_source_rgba(*AMBER[:3], 0.8 * a * glo); ctx.rectangle(cx - s * 0.4, base - s * 0.3, s * 0.5, s * 0.12); ctx.fill()
    elif kind == "road":
        ctx.set_source_rgba(*hexc("39435A")[:3], a)
        ctx.move_to(cx - s * 0.7, base); ctx.line_to(cx - s * 0.12, base - s * 0.75); ctx.line_to(cx + s * 0.12, base - s * 0.75); ctx.line_to(cx + s * 0.7, base); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*AMBER2[:3], a)
        for k in range(4):
            u0 = k / 4; u1 = u0 + 0.12
            def pt(u): return cx, base - s * 0.75 * u
            w0 = mix(0.05, 0.012, u0) * s; w1 = mix(0.05, 0.012, u1) * s
            ctx.move_to(cx - w0, base - s * 0.75 * u0); ctx.line_to(cx + w0, base - s * 0.75 * u0); ctx.line_to(cx + w1, base - s * 0.75 * u1); ctx.line_to(cx - w1, base - s * 0.75 * u1); ctx.close_path(); ctx.fill()
        if stuck > 0:   # road ends in a barrier
            yb = base - s * 0.45
            ctx.set_source_rgba(*CORAL[:3], a * stuck); ctx.rectangle(cx - s * 0.3, yb, s * 0.6, s * 0.08); ctx.fill()
            ctx.set_source_rgba(*WHITE[:3], a * stuck)
            for k in range(3): ctx.rectangle(cx - s * 0.24 + k * s * 0.18, yb, s * 0.08, s * 0.08); ctx.fill()

def bank_dot(ctx, x, y, r, a=1.0, col=BLUE):
    """a tiny bank: a dot with a pediment"""
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(x - r, y - r * 0.2); ctx.line_to(x, y - r * 0.9); ctx.line_to(x + r, y - r * 0.2); ctx.close_path(); ctx.fill()
    for k in range(3): ctx.rectangle(x - r * 0.75 + k * r * 0.6, y - r * 0.15, r * 0.3, r * 0.75); ctx.fill()
    ctx.rectangle(x - r, y + r * 0.6, r * 2, r * 0.22); ctx.fill()

def slats_cover(ctx, old, new, p):
    """wooden crate slats slide in from alternate sides over the old scene, then slide out the other way on the new one"""
    n = 6; hh = H / n
    if p < 0.5:
        ctx.set_source(old); ctx.paint()
        q = p / 0.5
    else:
        ctx.set_source(new); ctx.paint()
        q = (1 - p) / 0.5
    for k in range(n):
        d = clamp(q * 1.6 - k * 0.1)
        e = eio(clamp(d))
        if e <= 0: continue
        y = k * hh
        side = -1 if k % 2 == 0 else 1
        x = (1 - e) * W * side
        g = cairo.LinearGradient(0, y, 0, y + hh)
        g.add_color_stop_rgba(0, *WOOD2[:3], 1); g.add_color_stop_rgba(0.85, *WOOD[:3], 1); g.add_color_stop_rgba(1, *WOODD[:3], 1)
        ctx.set_source(g); ctx.rectangle(x - 4, y, W + 8, hh + 1); ctx.fill()
        # grain lines and nails
        ctx.set_source_rgba(*WOODD[:3], 0.35)
        for j in range(4):
            yy = y + hh * (0.2 + j * 0.2) + math.sin(k * 3 + j) * 4
            ctx.rectangle(x, yy, W, 2); ctx.fill()
        for nx in (60, W - 60):
            ctx.set_source_rgba(*hexc("3A2A1C")[:3], 1); ctx.arc(x + nx, y + hh / 2, 8, 0, 6.283); ctx.fill()
        if k == n // 2 - 1 and e > 0.8:
            font(ctx, 64, "Black"); text(ctx, "FRESH  ·  FRUIT  ·  FRESH", x + W / 2, y + hh * 0.72, A_(WOODD, 0.55), align="center", spacing=10)
