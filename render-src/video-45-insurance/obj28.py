"""Video 28 objects: a big round cake baked from tax jars, cut into slices (centre and states),
a Finance Commission recipe card, plates of different slice sizes, a knife, a mixing bowl,
service icons (school, hospital, police, road, tap), a tiffin (grants), a first-aid kit (disaster funds),
a gift box tied with strings (schemes with rules), cupcakes kept aside (cesses), and the knife-cut transition."""
import math, cairo
from common import *
from fx import *

SPONGE = hexc("E7BE84"); SPONGE2 = hexc("C99558"); CREAM = hexc("FFF4DE"); ICING = hexc("F3E3C3")
CHOC = hexc("6B3E24"); BERRY = hexc("E0475B"); PLATEC = hexc("E9EEF5"); PLATE2 = hexc("B9C3D3")
CARDC = hexc("FBF4E2"); CARDL = hexc("9DB7D9"); CARDR = hexc("E07A6A"); INKP = hexc("2A3550")
STEEL = hexc("D6DEE8"); STEEL2 = hexc("8E9AAE"); WOODH = hexc("5A3A22")
CENTREC = hexc("5B8DEF"); STATEC = AMBER

def _sc(ctx, s):
    s = max(abs(s), 1e-4); ctx.scale(s, s)

def _h(k):
    x = math.sin(k * 127.1 + 311.7) * 43758.5453
    return x - math.floor(x)

# ------------------------------------------------------------------ cake
def _ang(f):
    return -math.pi / 2 + 2 * math.pi * f

def cake(ctx, cx, cy, r, h, wedges=None, a=1.0, ry=0.42, sprinkles=True, plate=True, rise=1.0, lines=0, line_a=1.0):
    """3/4-view round cake. cy = centre of the top ellipse. wedges: list of (f0, f1, topcol, pull[, lift])
    fractions clockwise from the back-centre; pull moves a wedge outward along its middle angle.
    lines: number of equal cut lines drawn on an uncut top (for 100 slices)."""
    if a <= 0 or r <= 0: return
    h = h * clamp(rise)
    if wedges is None: wedges = [(0.0, 1.0, ICING, 0.0)]
    if plate:
        ctx.set_source_rgba(0, 0, 0, 0.28 * a); ctx.save(); ctx.translate(cx, cy + h + 26); ctx.scale(1, ry); ctx.arc(0, 0, r * 1.32, 0, 6.283); ctx.restore(); ctx.fill()
        g = cairo.LinearGradient(cx - r * 1.25, 0, cx + r * 1.25, 0)
        g.add_color_stop_rgba(0, *PLATE2[:3], a); g.add_color_stop_rgba(0.5, *PLATEC[:3], a); g.add_color_stop_rgba(1, *PLATE2[:3], a)
        ctx.set_source(g); ctx.save(); ctx.translate(cx, cy + h + 10); ctx.scale(1, ry); ctx.arc(0, 0, r * 1.25, 0, 6.283); ctx.restore(); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.save(); ctx.translate(cx, cy + h + 10); ctx.scale(1, ry); ctx.arc(0, 0, r * 1.05, 0, 6.283); ctx.restore(); ctx.stroke()
    def rim(c0x, c0y, ang, dy=0.0):
        return c0x + math.cos(ang) * r, c0y + math.sin(ang) * r * ry + dy
    order = sorted(range(len(wedges)), key=lambda i: math.sin(_ang((wedges[i][0] + wedges[i][1]) / 2)))
    for i in order:
        wd = wedges[i]
        f0, f1, col, pull = wd[0], wd[1], wd[2], wd[3]
        lift = wd[4] if len(wd) > 4 else 0.0
        wa = wd[5] if len(wd) > 5 else 1.0
        if f1 - f0 <= 1e-4 or wa <= 0: continue
        al = a * wa
        a0, a1 = _ang(f0), _ang(f1); am = (a0 + a1) / 2
        full = (f1 - f0) > 0.999
        ox = cx + (0 if full else math.cos(am) * pull); oy = cy + (0 if full else math.sin(am) * pull * ry) - lift
        # radial cut faces (only when not full)
        if not full:
            for ang in (a0, a1):
                # face visible when it points toward the viewer
                px, py = rim(ox, oy, ang)
                ctx.set_source_rgba(*SPONGE2[:3], al)
                ctx.move_to(ox, oy); ctx.line_to(px, py); ctx.line_to(px, py + h); ctx.line_to(ox, oy + h); ctx.close_path(); ctx.fill()
                # cream layer and jam
                for fr, cc, th in ((0.36, CREAM, 0.1), (0.66, BERRY, 0.06)):
                    ctx.set_source_rgba(*cc[:3], al)
                    y0 = h * fr
                    ctx.move_to(ox, oy + y0); ctx.line_to(px, py + y0); ctx.line_to(px, py + y0 + h * th); ctx.line_to(ox, oy + y0 + h * th); ctx.close_path(); ctx.fill()
        # outer side band (front part only)
        n = 40
        ctx.new_path()
        b0, b1 = max(a0, -0.02), min(a1, math.pi + 0.02)
        if b1 <= b0: b0 = b1 = None
        pts = [rim(ox, oy, mix(b0, b1, k / n)) for k in range(n + 1)] if b0 is not None else []
        if pts:
          g = cairo.LinearGradient(cx - r, 0, cx + r, 0)
          g.add_color_stop_rgba(0, *mixc(SPONGE, INK, 0.25)[:3], al); g.add_color_stop_rgba(0.45, *SPONGE[:3], al); g.add_color_stop_rgba(1, *mixc(SPONGE, INK, 0.35)[:3], al)
          ctx.set_source(g)
          ctx.move_to(*pts[0])
          for p_ in pts[1:]: ctx.line_to(*p_)
          for p_ in reversed(pts): ctx.line_to(p_[0], p_[1] + h)
          ctx.close_path(); ctx.fill()
          # cream stripe on the side
          ctx.set_source_rgba(*CREAM[:3], 0.9 * al); ctx.set_line_width(max(2, h * 0.06))
          ctx.move_to(pts[0][0], pts[0][1] + h * 0.41)
          for p_ in pts[1:]: ctx.line_to(p_[0], p_[1] + h * 0.41)
          ctx.stroke()
          # icing drips along the top edge
          ctx.set_source_rgba(*col[:3], al)
          ctx.move_to(*pts[0])
          for k, p_ in enumerate(pts): ctx.line_to(p_[0], p_[1] + h * (0.12 + 0.08 * math.sin(k * 1.9 + f0 * 40)))
          for p_ in reversed(pts): ctx.line_to(*p_)
          ctx.close_path(); ctx.fill()
        # top
        ctx.new_path()
        if not full: ctx.move_to(ox, oy)
        ctx.save(); ctx.translate(ox, oy); ctx.scale(1, ry); ctx.arc(0, 0, r, a0, a1); ctx.restore()
        ctx.close_path()
        gt = cairo.RadialGradient(ox - r * 0.3, oy - r * ry * 0.5, r * 0.1, ox, oy, r * 1.1)
        gt.add_color_stop_rgba(0, *mixc(col, WHITE, 0.25)[:3], al); gt.add_color_stop_rgba(1, *col[:3], al)
        ctx.set_source(gt); ctx.fill()
        if sprinkles:
            for k in range(70):
                fa = _h(k * 3.1 + 1); fr = math.sqrt(_h(k * 7.7 + 2)) * 0.88
                if not (f0 < fa < f1): continue
                ang = _ang(fa); sx = ox + math.cos(ang) * r * fr; sy = oy + math.sin(ang) * r * fr * ry
                cc = (BERRY, hexc("5BB8E6"), hexc("7BD389"), AMBER2, WHITE)[k % 5]
                ctx.save(); ctx.translate(sx, sy); ctx.rotate(k); ctx.set_source_rgba(*cc[:3], al); rrect(ctx, -r * 0.03, -r * 0.008, r * 0.06, r * 0.016, r * 0.008); ctx.fill(); ctx.restore()
    if lines > 0 and line_a > 0:
        ctx.set_source_rgba(*INK[:3], 0.3 * a * line_a); ctx.set_line_width(1.4)
        for k in range(lines):
            ang = _ang(k / lines)
            ctx.move_to(cx + math.cos(ang) * r * 0.35, cy + math.sin(ang) * r * ry * 0.35); ctx.line_to(cx + math.cos(ang) * r, cy + math.sin(ang) * r * ry); ctx.stroke()

def wedge_centroid(cx, cy, r, f0, f1, pull=0.0, ry=0.42, k=0.62):
    am = _ang((f0 + f1) / 2)
    return cx + math.cos(am) * (pull + r * k), cy + math.sin(am) * (pull + r * k) * ry

# ------------------------------------------------------------------ knife
def knife(ctx, x, y, L, rot=0.0, a=1.0, glint=0.0):
    """kitchen knife; (x, y) is the tip, the blade lies along angle rot back toward the handle"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    bl = L * 0.62; bw = L * 0.11
    g = cairo.LinearGradient(0, -bw, 0, bw * 0.3)
    g.add_color_stop_rgba(0, *STEEL[:3], a); g.add_color_stop_rgba(0.6, *WHITE[:3], a); g.add_color_stop_rgba(1, *STEEL2[:3], a)
    ctx.set_source(g)
    ctx.move_to(0, 0); ctx.curve_to(bl * 0.3, -bw * 0.9, bl * 0.7, -bw, bl, -bw); ctx.line_to(bl, bw * 0.15); ctx.line_to(0, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(2); ctx.move_to(bl * 0.08, -bw * 0.15); ctx.line_to(bl * 0.95, -bw * 0.65); ctx.stroke()
    if glint > 0:
        gx = bl * clamp(glint)
        rg = cairo.RadialGradient(gx, -bw * 0.5, 1, gx, -bw * 0.5, bw * 1.6)
        rg.add_color_stop_rgba(0, 1, 1, 1, 0.9 * a); rg.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.set_source(rg); ctx.arc(gx, -bw * 0.5, bw * 1.6, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); rrect(ctx, bl - 4, -bw * 1.1, 14, bw * 1.4, 4); ctx.fill()
    ctx.set_source_rgba(*WOODH[:3], a); rrect(ctx, bl + 8, -bw * 0.8, L * 0.36, bw * 0.95, bw * 0.4); ctx.fill()
    ctx.set_source_rgba(*STEEL[:3], a)
    for k in range(3): ctx.arc(bl + 8 + L * 0.36 * (0.22 + k * 0.28), -bw * 0.33, bw * 0.1, 0, 6.283); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ jars and bowl
def tax_jar(ctx, cx, base, w, h, label, col, a=1.0, tilt=0.0, fill=0.8, lsize=None):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base); ctx.rotate(tilt)
    x0 = -w / 2; top = -h
    # glass
    ctx.set_source_rgba(*hexc("CFE3F2")[:3], 0.22 * a); rrect(ctx, x0, top + h * 0.12, w, h * 0.88, w * 0.16); ctx.fill()
    # contents
    if fill > 0:
        fh = h * 0.82 * clamp(fill)
        g = cairo.LinearGradient(x0, 0, x0 + w, 0)
        g.add_color_stop_rgba(0, *mixc(col, INK, 0.3)[:3], a); g.add_color_stop_rgba(0.5, *col[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.35)[:3], a)
        ctx.set_source(g); rrect(ctx, x0 + 6, -fh - 6, w - 12, fh, w * 0.12); ctx.fill()
        for k in range(10):
            ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.arc(x0 + 14 + _h(k + w) * (w - 28), -10 - _h(k * 3 + 1) * fh * 0.9, 3, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.set_line_width(3); rrect(ctx, x0, top + h * 0.12, w, h * 0.88, w * 0.16); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); rrect(ctx, x0 + 10, top + h * 0.2, 8, h * 0.6, 4); ctx.fill()
    # lid
    ctx.set_source_rgba(*mixc(col, INK, 0.5)[:3], a); rrect(ctx, x0 - 6, top, w + 12, h * 0.13, 8); ctx.fill()
    # label
    lw_ = w * 0.86; lh = h * 0.3
    ctx.set_source_rgba(*CARDC[:3], a); rrect(ctx, -lw_ / 2, -h * 0.58, lw_, lh, 6); ctx.fill()
    sz = lsize or max(14, int(w * 0.13))
    font(ctx, sz, "Black")
    parts = label.split("\n")
    for j, ln in enumerate(parts):
        text(ctx, ln, 0, -h * 0.58 + lh / 2 + (j - (len(parts) - 1) / 2) * sz * 1.1 + sz * 0.36, A_(INKP, a), align="center")
    ctx.restore()

def mixing_bowl(ctx, cx, base, w, a=1.0, fill=0.5, t=0.0, swirl=1.0, col=hexc("EBC98F")):
    if a <= 0: return
    h = w * 0.45; top = base - h
    # batter
    if fill > 0:
        ctx.save(); ctx.translate(cx, top + 6); ctx.scale(1, 0.22); ctx.set_source_rgba(*col[:3], a); ctx.arc(0, 0, w / 2 * 0.94, 0, 6.283); ctx.restore(); ctx.fill()
        if swirl > 0:
            ctx.set_source_rgba(*mixc(col, WHITE, 0.4)[:3], 0.8 * a * swirl); ctx.set_line_width(3)
            for k in range(3):
                rr = w * (0.1 + k * 0.1)
                ctx.save(); ctx.translate(cx, top + 6); ctx.scale(1, 0.22); ctx.arc(0, 0, rr, t * 2 + k, t * 2 + k + 3.6); ctx.restore(); ctx.stroke()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *hexc("6F8FB8")[:3], a); g.add_color_stop_rgba(0.45, *hexc("C9DAF0")[:3], a); g.add_color_stop_rgba(1, *hexc("53709A")[:3], a)
    ctx.set_source(g)
    ctx.move_to(cx - w / 2, top); ctx.curve_to(cx - w / 2, base, cx - w * 0.2, base, cx, base)
    ctx.curve_to(cx + w * 0.2, base, cx + w / 2, base, cx + w / 2, top)
    ctx.save(); ctx.translate(cx, top); ctx.scale(1, 0.22); ctx.arc(0, 0, w / 2, 0, math.pi); ctx.restore(); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("DCE6F5")[:3], a); ctx.set_line_width(6)
    ctx.save(); ctx.translate(cx, top); ctx.scale(1, 0.22); ctx.arc(0, 0, w / 2, 0, 6.283); ctx.restore(); ctx.stroke()

def pour_line(ctx, x0, y0, x1, y1, a, col, t, w=12):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], 0.95 * a); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.curve_to(x0 + (x1 - x0) * 0.2, y0 - 30, x1, y0 + (y1 - y0) * 0.3, x1, y1); ctx.stroke()
    for k in range(4):
        u = (t * 1.6 + k / 4) % 1
        ctx.set_source_rgba(1, 1, 1, 0.5 * a * (1 - u)); ctx.arc(x1 + math.sin(k * 3 + t * 9) * 4, y0 + (y1 - y0) * (0.3 + 0.7 * u), 3, 0, 6.283); ctx.fill()

# ------------------------------------------------------------------ recipe card
def recipe_card(ctx, cx, cy, w, h, a=1.0, rot=0.0, title="RECIPE", sub=None, rows=(), p=None, hi=-1, tick=None, rsize=None):
    """lined index card; rows = list of strings; p = how many rows are shown (float); tick[k] 0..1 for check marks"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    x0, y0 = -w / 2, -h / 2
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, x0 + 10, y0 + 16, w, h, 14); ctx.fill()
    ctx.set_source_rgba(*CARDC[:3], a); rrect(ctx, x0, y0, w, h, 14); ctx.fill()
    ctx.set_source_rgba(*CARDR[:3], 0.9 * a); ctx.rectangle(x0, y0 + h * 0.2, w, 3); ctx.fill()
    ctx.set_source_rgba(*CARDL[:3], 0.55 * a)
    lg = h * 0.13
    y = y0 + h * 0.2 + lg
    while y < y0 + h - 10:
        ctx.rectangle(x0 + 16, y, w - 32, 2); ctx.fill(); y += lg
    ctx.set_source_rgba(*CARDR[:3], 0.4 * a); ctx.rectangle(x0 + w * 0.09, y0 + 8, 2, h - 16); ctx.fill()
    # clip pin
    ctx.set_source_rgba(*STEEL2[:3], a); rrect(ctx, -30, y0 - 18, 60, 36, 8); ctx.fill()
    ctx.set_source_rgba(*STEEL[:3], a); rrect(ctx, -22, y0 - 12, 44, 20, 6); ctx.fill()
    font(ctx, int(h * 0.075), "Black"); text(ctx, title, x0 + w * 0.13, y0 + h * 0.15, A_(INKP, a), spacing=2)
    if sub:
        font(ctx, int(h * 0.042), "Bold"); text(ctx, sub, x0 + w - 24, y0 + h * 0.15, A_(CARDR, a), align="right", spacing=1)
    n = len(rows)
    pp = n if p is None else p
    rs = rsize or int(lg * 0.5)
    for k, s in enumerate(rows):
        q = clamp(pp - k)
        if q <= 0: continue
        yy = y0 + h * 0.2 + lg * (k + 1) - lg * 0.22
        if k == hi:
            ctx.set_source_rgba(*AMBER[:3], 0.3 * a * q); rrect(ctx, x0 + w * 0.1, yy - lg * 0.72, w * 0.86, lg * 0.86, 8); ctx.fill()
        font(ctx, rs, "Bold"); text(ctx, s, x0 + w * 0.13 + (1 - eo3(q)) * 30, yy, A_(INKP, a * q))
        if tick is not None and k < len(tick) and tick[k] > 0:
            tk = clamp(tick[k]); bx = x0 + w * 0.045; by = yy - rs * 0.35
            ctx.set_source_rgba(*hexc("2E9E6A")[:3], a); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(bx - 10, by)
            if tk < 0.4: ctx.line_to(bx - 10 + 8 * tk / 0.4, by + 9 * tk / 0.4)
            else:
                ctx.line_to(bx - 2, by + 9); ctx.line_to(bx - 2 + 18 * (tk - 0.4) / 0.6, by + 9 - 22 * (tk - 0.4) / 0.6)
            ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ plates, cupcakes, boxes
def slice_plate(ctx, cx, cy, r, frac, a=1.0, col=ICING, label=None, sub=None, val=None, lsize=30, rise=1.0):
    """a plate holding one slice of the same cake; the slice angle = frac of the whole cake"""
    if a <= 0: return
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.save(); ctx.translate(cx, cy + 34); ctx.scale(1, 0.4); ctx.arc(0, 0, r * 1.15, 0, 6.283); ctx.restore(); ctx.fill()
    g = cairo.LinearGradient(cx - r, 0, cx + r, 0)
    g.add_color_stop_rgba(0, *PLATE2[:3], a); g.add_color_stop_rgba(0.5, *PLATEC[:3], a); g.add_color_stop_rgba(1, *PLATE2[:3], a)
    ctx.set_source(g); ctx.save(); ctx.translate(cx, cy + 20); ctx.scale(1, 0.4); ctx.arc(0, 0, r * 1.1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.save(); ctx.translate(cx, cy + 20); ctx.scale(1, 0.4); ctx.arc(0, 0, r * 0.88, 0, 6.283); ctx.restore(); ctx.stroke()
    if frac > 0:
        f = clamp(frac)
        # slice pointing to the viewer: centred on the front (0.5)
        cake(ctx, cx, cy - r * 0.1 + r * 0.42 * 0.35, r * 0.9, r * 0.38, [(0.5 - f / 2, 0.5 + f / 2, col, 0.0)], a, plate=False, rise=rise, sprinkles=True)
    if label:
        font(ctx, lsize, "Black"); text(ctx, label, cx, cy + r * 0.85 + lsize, A_(WHITE, a), align="center", spacing=1)
    if sub:
        font(ctx, int(lsize * 0.8), "Bold"); rtext(ctx, sub, cx, cy + r * 0.85 + lsize * 2.1, A_(AMBER2, a), align="center")

def cupcake(ctx, cx, base, s, a=1.0, col=hexc("F2A7C3")):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("5B8DEF")[:3], a)
    ctx.move_to(cx - s * 0.42, base - s * 0.5); ctx.line_to(cx + s * 0.42, base - s * 0.5); ctx.line_to(cx + s * 0.32, base); ctx.line_to(cx - s * 0.32, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.set_line_width(2)
    for k in range(5):
        x = cx - s * 0.3 + k * s * 0.15; ctx.move_to(x, base - s * 0.48); ctx.line_to(x * 0.92 + cx * 0.08, base - 2); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a)
    for k, (dx, dy, rr) in enumerate(((-0.25, -0.58, 0.22), (0.25, -0.58, 0.22), (0, -0.66, 0.27), (0, -0.85, 0.18))):
        ctx.arc(cx + dx * s, base + dy * s, rr * s, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*BERRY[:3], a); ctx.arc(cx, base - s * 1.02, s * 0.08, 0, 6.283); ctx.fill()

def tiffin(ctx, cx, base, s, a=1.0, col=STEEL, tiers=3):
    """stacked steel tiffin carrier"""
    if a <= 0: return
    w = s * 0.7; th = s * 0.26
    for k in range(tiers):
        y = base - (k + 1) * th
        g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
        g.add_color_stop_rgba(0, *STEEL2[:3], a); g.add_color_stop_rgba(0.45, *col[:3], a); g.add_color_stop_rgba(1, *STEEL2[:3], a)
        ctx.set_source(g); rrect(ctx, cx - w / 2, y + 2, w, th - 4, 10); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.rectangle(cx - w / 2 + 6, y + th * 0.25, w - 12, 2); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(6)
    for sx in (-1, 1):
        ctx.move_to(cx + sx * (w / 2 + 6), base - 8); ctx.line_to(cx + sx * (w / 2 + 6), base - tiers * th - s * 0.12); ctx.stroke()
    ctx.move_to(cx - w / 2 - 6, base - tiers * th - s * 0.12); ctx.curve_to(cx - w / 2, base - tiers * th - s * 0.4, cx + w / 2, base - tiers * th - s * 0.4, cx + w / 2 + 6, base - tiers * th - s * 0.12); ctx.stroke()

def aid_kit(ctx, cx, base, s, a=1.0):
    if a <= 0: return
    w, h = s * 0.9, s * 0.6
    ctx.set_source_rgba(*hexc("D9473F")[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 14); ctx.fill()
    ctx.set_source_rgba(*hexc("A8302B")[:3], a); rrect(ctx, cx - w * 0.2, base - h - s * 0.12, w * 0.4, s * 0.14, 8); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); c = s * 0.1
    rrect(ctx, cx - c * 0.5, base - h / 2 - c * 1.5, c, c * 3, 3); ctx.fill(); rrect(ctx, cx - c * 1.5, base - h / 2 - c * 0.5, c * 3, c, 3); ctx.fill()

def gift_box(ctx, cx, base, s, a=1.0, strings=0.0, t=0.0, col=hexc("8B6FD6")):
    """a box with strings tied to it (rules attached); strings 0..1 grows the strings up to tags"""
    if a <= 0: return
    w, h = s * 0.8, s * 0.6
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 8); ctx.fill()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.2)[:3], a); rrect(ctx, cx - w / 2 - 8, base - h - s * 0.12, w + 16, s * 0.14, 6); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.rectangle(cx - s * 0.05, base - h - s * 0.12, s * 0.1, h + s * 0.12); ctx.fill()
    if strings > 0:
        ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.85 * a)
        for k in range(4):
            sx = cx - w / 2 + w * (0.15 + k * 0.23); sy = base - h - s * 0.1
            tx = sx + (k - 1.5) * s * 0.28; ty = sy - s * 0.9 * clamp(strings * 1.3 - k * 0.1)
            if ty >= sy: continue
            ctx.move_to(sx, sy); ctx.curve_to(sx, sy - 40, tx + math.sin(t * 2 + k) * 6, ty + 40, tx, ty); ctx.stroke()
            # small tag
            ctx.save(); ctx.translate(tx, ty); ctx.rotate(math.sin(t * 2 + k) * 0.1)
            ctx.set_source_rgba(*CARDC[:3], a); rrect(ctx, -s * 0.09, -s * 0.14, s * 0.18, s * 0.14, 4); ctx.fill()
            ctx.set_source_rgba(*INKP[:3], 0.6 * a)
            for j in range(2): ctx.rectangle(-s * 0.06, -s * 0.11 + j * s * 0.045, s * 0.12, 3); ctx.fill()
            ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.85 * a)

# ------------------------------------------------------------------ service icons
def svc(ctx, kind, cx, cy, s, a=1.0, col=WHITE):
    if a <= 0: return
    s = max(s, 0.01); ctx.save(); ctx.translate(cx, cy); ctx.scale(s / 100, s / 100)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == "school":
        ctx.move_to(-50, -10); ctx.line_to(0, -45); ctx.line_to(50, -10); ctx.close_path(); ctx.fill()
        ctx.rectangle(-42, -10, 84, 52); ctx.stroke()
        rrect(ctx, -10, 14, 20, 28, 3); ctx.fill()
        ctx.move_to(0, -45); ctx.line_to(0, -66); ctx.stroke(); ctx.move_to(0, -66); ctx.line_to(20, -60); ctx.line_to(0, -54); ctx.fill()
    elif kind == "hospital":
        rrect(ctx, -44, -40, 88, 82, 10); ctx.stroke()
        ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, -8, -26, 16, 52, 3); ctx.fill(); rrect(ctx, -26, -8, 52, 16, 3); ctx.fill()
    elif kind == "police":
        ctx.move_to(0, -48); ctx.curve_to(20, -38, 36, -38, 44, -40); ctx.curve_to(44, 10, 24, 36, 0, 48)
        ctx.curve_to(-24, 36, -44, 10, -44, -40); ctx.curve_to(-36, -38, -20, -38, 0, -48); ctx.close_path(); ctx.stroke()
        for k in range(5):
            ang = -math.pi / 2 + k * 2 * math.pi / 5
            ang2 = ang + math.pi / 5
            if k == 0: ctx.move_to(math.cos(ang) * 22, math.sin(ang) * 22)
            else: ctx.line_to(math.cos(ang) * 22, math.sin(ang) * 22)
            ctx.line_to(math.cos(ang2) * 9, math.sin(ang2) * 9)
        ctx.close_path(); ctx.fill()
    elif kind == "road":
        ctx.move_to(-24, 46); ctx.line_to(-8, -46); ctx.stroke(); ctx.move_to(24, 46); ctx.line_to(8, -46); ctx.stroke()
        for y in (-30, -6, 20): ctx.move_to(0, y); ctx.line_to(0, y + 12); ctx.stroke()
    elif kind == "tap":
        rrect(ctx, -44, -36, 60, 18, 6); ctx.fill(); rrect(ctx, -6, -36, 18, 40, 6); ctx.fill()
        rrect(ctx, -26, -50, 22, 14, 4); ctx.fill()
        ctx.set_source_rgba(*hexc("5BB8E6")[:3], a)
        for k in range(3): ctx.arc(3, 18 + k * 14, 5 - k, 0, 6.283); ctx.fill()
    elif kind == "people":
        for k, dx in enumerate((-30, 0, 30)):
            ctx.arc(dx, -18 - (6 if k == 1 else 0), 13, 0, 6.283); ctx.fill()
            rrect(ctx, dx - 15, 0 - (6 if k == 1 else 0), 30, 40, 12); ctx.fill()
    elif kind == "tree":
        rrect(ctx, -6, 0, 12, 46, 3); ctx.fill()
        for dx, dy, rr in ((-18, -8, 22), (18, -8, 22), (0, -30, 26)): ctx.arc(dx, dy, rr, 0, 6.283); ctx.fill()
    elif kind == "area":
        ctx.set_dash([10, 8]); rrect(ctx, -46, -36, 92, 72, 8); ctx.stroke(); ctx.set_dash([])
        ctx.move_to(-30, 20); ctx.line_to(-6, -12); ctx.line_to(10, 8); ctx.line_to(20, -4); ctx.line_to(34, 20); ctx.close_path(); ctx.fill()
    elif kind == "stairs":
        for k in range(4): ctx.rectangle(-44 + k * 22, 40 - (k + 1) * 20, 22, (k + 1) * 20); ctx.fill()
    elif kind == "gdp":
        ctx.move_to(-46, 44); ctx.line_to(-46, -10); ctx.line_to(-20, 6); ctx.line_to(-20, -10); ctx.line_to(6, 6); ctx.line_to(6, -10); ctx.line_to(46, 10); ctx.line_to(46, 44); ctx.close_path(); ctx.fill()
        rrect(ctx, 22, -46, 12, 44, 3); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ transition: a knife cuts the old scene along a diagonal
def knife_cover(ctx, old, new, p):
    """a knife sweeps across the frame on a diagonal; the old scene splits along the cut and
    the two halves slide apart, uncovering the new scene"""
    e = eio(clamp(p))
    ctx.set_source(new); ctx.paint()
    # cut line through the centre at an angle
    ang = -0.42
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    cut = clamp(p / 0.45)
    sep = eio(clamp((p - 0.35) / 0.65)) * 1300
    for side in (-1, 1):
        ctx.save()
        ox, oy = nx * side * sep * 0.5 + dx * side * sep * 0.15, ny * side * sep * 0.5 + dy * side * sep * 0.15
        ctx.translate(ox, oy)
        # half-plane clip
        cx0, cy0 = W / 2, H / 2
        R = 4000
        ctx.move_to(cx0 - dx * R, cy0 - dy * R); ctx.line_to(cx0 + dx * R, cy0 + dy * R)
        ctx.line_to(cx0 + dx * R + nx * side * R, cy0 + dy * R + ny * side * R)
        ctx.line_to(cx0 - dx * R + nx * side * R, cy0 - dy * R + ny * side * R); ctx.close_path()
        ctx.clip(); ctx.set_source(old); ctx.paint()
        if sep > 1:
            ctx.set_source_rgba(0, 0, 0, 0.45); ctx.set_line_width(18)
            ctx.move_to(cx0 - dx * R, cy0 - dy * R); ctx.line_to(cx0 + dx * R, cy0 + dy * R); ctx.stroke()
        ctx.restore()
    # bright cut line drawing across
    if cut > 0 and sep < 900:
        la = 1 - clamp(sep / 900)
        x0, y0 = W / 2 - dx * 1200, H / 2 - dy * 1200
        x1, y1 = x0 + dx * 2400 * cut, y0 + dy * 2400 * cut
        ctx.set_source_rgba(*AMBER2[:3], 0.9 * la); ctx.set_line_width(5); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
        rg = cairo.RadialGradient(x1, y1, 2, x1, y1, 120)
        rg.add_color_stop_rgba(0, 1, 1, 1, 0.9 * la); rg.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.set_source(rg); ctx.arc(x1, y1, 120, 0, 6.283); ctx.fill()
        if p < 0.55:
            knife(ctx, x1, y1, 620, ang + math.pi, la, glint=cut)
