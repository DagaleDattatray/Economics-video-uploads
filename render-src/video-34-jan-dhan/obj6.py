# Objects new in video 06 (demographic dividend)
import math, cairo
from common import *
from fx import rtext, rw

BAG = hexc("C98A4B"); BAG2 = hexc("A86E36"); KID = hexc("7FB3FF"); OLD = hexc("C9A0FF"); WORK = AMBER
DEP_C = CORAL

def SCs(ctx, s):
    s = s if abs(s) > 1e-3 else 1e-3
    ctx.scale(s, s)

# ---------- a porter carrying a stack of bags on the head ----------
def bag(ctx, cx, cy, w, h, a=1.0, col=BAG, rot=0.0, label=None):
    if a <= 0 or w <= 1: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, min(w, h) * 0.3); ctx.fill()
    ctx.set_source_rgba(*BAG2[:3], a); ctx.set_line_width(max(1.5, h * 0.08))
    ctx.move_to(-w * 0.18, -h / 2); ctx.curve_to(-w * 0.18, -h * 0.95, w * 0.18, -h * 0.95, w * 0.18, -h / 2); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.14 * a); rrect(ctx, -w / 2 + 3, -h / 2 + 3, w - 6, h * 0.22, h * 0.1); ctx.fill()
    if label:
        font(ctx, h * 0.42, "Black"); text(ctx, label, 0, h * 0.16, A_(INK, a), align="center")
    ctx.restore()

def porter(ctx, x, base, s, bags, a=1.0, t=0.0, walk=1.0, col=WHITE, bagcol=BAG, strain=None):
    """a walking figure with `bags` (can be fractional) stacked on its head. strain bends it forward."""
    if a <= 0: return
    if strain is None: strain = clamp((bags - 3.5) / 6.0)
    ph = t * 6.0 * walk
    bob = abs(math.sin(ph)) * s * 0.05 * walk
    lean = 0.08 + 0.28 * strain
    ctx.save(); ctx.translate(x, base - bob)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # legs
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.14)
    sw = math.sin(ph) * 0.45 * walk
    hip = (0, -s * 0.62)
    for sg in (1, -1):
        ang = sg * sw
        kx = hip[0] + math.sin(ang) * s * 0.33; ky = hip[1] + math.cos(ang) * s * 0.33
        fx_ = kx + math.sin(ang * 0.4) * s * 0.3; fy = 0
        ctx.move_to(*hip); ctx.line_to(kx, ky); ctx.line_to(fx_, fy); ctx.stroke()
    # body leans forward with the load
    ctx.translate(*hip); ctx.rotate(lean)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -s * 0.2, -s * 0.72, s * 0.4, s * 0.76, s * 0.14); ctx.fill()
    hx, hy = 0, -s * 0.94
    ctx.arc(hx, hy, s * 0.19, 0, 6.283); ctx.fill()
    # arms up holding the stack
    ctx.set_line_width(s * 0.11)
    ctx.move_to(-s * 0.18, -s * 0.62); ctx.line_to(-s * 0.3, -s * 0.98); ctx.line_to(-s * 0.26, -s * 1.17); ctx.stroke()
    ctx.move_to(s * 0.18, -s * 0.62); ctx.line_to(s * 0.3, -s * 0.98); ctx.line_to(s * 0.26, -s * 1.17); ctx.stroke()
    # bags
    bw, bh = s * 0.62, s * 0.26
    y = hy - s * 0.22
    full = int(bags); frac = bags - full
    for k in range(full + (1 if frac > 0.02 else 0)):
        f = 1.0 if k < full else frac
        wob = math.sin(ph * 0.5 + k * 0.9) * 0.04 * walk * (k + 1) * 0.4
        bag(ctx, wob * s * 0.3 * k, y - bh / 2, bw * (0.5 + 0.5 * f), bh * (0.6 + 0.4 * f), a, bagcol if k % 2 == 0 else mixc(bagcol, WHITE, 0.15), rot=wob)
        y -= bh * (0.6 + 0.4 * f) + 2
    ctx.restore()

def porter_line(ctx, x0, x1, base, n, s, total_bags, a, t, walk=1.0, col=WHITE, bagcol=BAG, ghost=0.0):
    """n porters share total_bags evenly (each stands for 100/n people)"""
    per = total_bags / n
    for k in range(n):
        x = mix(x0, x1, k / max(1, n - 1))
        porter(ctx, x, base, s, per, a, t + k * 0.37, walk, col, bagcol)

# ---------- a bonus voucher that needs a JOBS stamp to pay out ----------
def voucher(ctx, cx, cy, w, h, a=1.0, rot=0.0, stamp_p=0.0, glow_=0.0, title="BONUS", sub="DEMOGRAPHIC DIVIDEND", slot="NEEDS: JOBS"):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    if glow_ > 0: glow(ctx, 0, 0, w * 0.8, AMBER, 0.3 * glow_ * a)
    # perforated ticket shape
    ctx.set_source_rgba(*hexc("F7E7C4")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 18); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    for sg in (-1, 1): ctx.arc(sg * w / 2, 0, h * 0.12, 0, 6.283); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(3); rrect(ctx, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 12); ctx.stroke()
    x_cut = w * 0.2
    ctx.set_dash([10, 8]); ctx.set_source_rgba(*hexc("B98B4A")[:3], a); ctx.move_to(x_cut, -h / 2 + 18); ctx.line_to(x_cut, h / 2 - 18); ctx.stroke(); ctx.set_dash([])
    font(ctx, h * 0.1, "Bold"); text(ctx, sub, -w / 2 + 44, -h * 0.2, A_(hexc("8A6A3A"), a), spacing=3)
    font(ctx, h * 0.3, "Black"); text(ctx, title, -w / 2 + 40, h * 0.18, A_(INK, a))
    font(ctx, h * 0.1, "Bold"); text(ctx, slot, -w / 2 + 44, h * 0.34, A_(hexc("8A6A3A"), a), spacing=2)
    # slot for the stamp
    sx = x_cut + (w / 2 - x_cut) / 2
    ctx.new_path(); ctx.set_source_rgba(*hexc("8A6A3A")[:3], 0.5 * a); ctx.set_dash([6, 6]); ctx.arc(sx, 0, h * 0.27, 0, 6.283); ctx.stroke(); ctx.set_dash([])
    if stamp_p > 0:
        q = clamp(stamp_p); sc = mix(1.8, 1.0, eo5(q))
        ctx.new_path(); ctx.save(); ctx.translate(sx, 0); ctx.rotate(-0.25); SCs(ctx, sc)
        ctx.set_source_rgba(*GREEN[:3], 0.9 * a * q); ctx.set_line_width(6); ctx.arc(0, 0, h * 0.26, 0, 6.283); ctx.stroke()
        font(ctx, h * 0.13, "Black"); text(ctx, "JOBS", 0, h * 0.045, A_(GREEN, a * q), align="center", spacing=2)
        ctx.restore()
    ctx.restore()

# ---------- a window with a roller shutter ----------
def window_frame(ctx, cx, cy, w, h, shut, a=1.0, light=1.0, t=0.0, label=None, year=None, sky=None):
    """shut 0 = open (light inside), 1 = shutter fully down"""
    if a <= 0: return
    x, y = cx - w / 2, cy - h / 2
    # light inside
    g = cairo.LinearGradient(0, y, 0, y + h)
    sky = sky or (hexc("FFD27A"), hexc("F5A524"))
    g.add_color_stop_rgba(0, *sky[0][:3], a * (0.35 + 0.65 * light)); g.add_color_stop_rgba(1, *sky[1][:3], a * (0.25 + 0.6 * light))
    ctx.set_source(g); ctx.rectangle(x, y, w, h); ctx.fill()
    if light > 0: glow(ctx, cx, cy, w * 0.9, AMBER, 0.25 * a * light * (1 - shut))
    # cross bars
    ctx.set_source_rgba(*hexc("2A3D63")[:3], a); ctx.set_line_width(10)
    ctx.move_to(cx, y); ctx.line_to(cx, y + h); ctx.move_to(x, cy); ctx.line_to(x + w, cy); ctx.stroke()
    # shutter slats
    sh = h * clamp(shut)
    if sh > 0:
        ctx.save(); ctx.rectangle(x, y, w, sh); ctx.clip()
        ctx.set_source_rgba(*hexc("3B4A66")[:3], a); ctx.rectangle(x, y, w, sh); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.set_line_width(3)
        k = 0; yy = y + sh - 4
        while yy > y:
            ctx.move_to(x, yy); ctx.line_to(x + w, yy); ctx.stroke(); yy -= 22; k += 1
        ctx.restore()
        ctx.set_source_rgba(*hexc("566684")[:3], a); rrect(ctx, x - 4, y + sh - 10, w + 8, 14, 4); ctx.fill()
    # frame and shutter box
    ctx.set_source_rgba(*hexc("6B7FA6")[:3], a); ctx.set_line_width(14); ctx.rectangle(x, y, w, h); ctx.stroke()
    ctx.set_source_rgba(*hexc("2A3D63")[:3], a); rrect(ctx, x - 22, y - 40, w + 44, 40, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("6B7FA6")[:3], a); rrect(ctx, x - 30, y + h, w + 60, 18, 6); ctx.fill()
    if label:
        font(ctx, 30, "Black"); text(ctx, label, cx, y + h + 64, A_(WHITE, a), align="center")
    if year:
        font(ctx, 24, "Bold"); text(ctx, year, cx, y + h + 100, A_(MUTED, a), align="center", spacing=2)

def shutter_cover(ctx, p, w=W, h=H):
    """full-screen roller shutter: p 0 up, 1 down"""
    sh = h * clamp(p)
    if sh <= 0: return
    ctx.save(); ctx.rectangle(0, 0, w, sh); ctx.clip()
    ctx.set_source_rgba(*hexc("27324A")[:3], 1); ctx.paint()
    yy = sh - 6
    while yy > -40:
        ctx.set_source_rgba(1, 1, 1, 0.05); ctx.rectangle(0, yy - 30, w, 6); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(0, yy - 2, w, 4); ctx.fill()
        yy -= 46
    ctx.restore()
    ctx.set_source_rgba(*AMBER[:3], 1); ctx.rectangle(0, sh - 16, w, 16); ctx.fill()
    ctx.set_source_rgba(*hexc("1A2236")[:3], 1); rrect(ctx, w / 2 - 70, sh - 40, 140, 22, 8); ctx.fill()

# ---------- a chair ----------
def chair(ctx, cx, base, s, a=1.0, col=AMBER, rot=0.0, label=None):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.09); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-s * 0.32, 0); ctx.line_to(-s * 0.32, -s * 0.55); ctx.move_to(s * 0.32, 0); ctx.line_to(s * 0.32, -s * 0.55); ctx.stroke()
    rrect(ctx, -s * 0.42, -s * 0.62, s * 0.84, s * 0.12, s * 0.05); ctx.fill()
    ctx.move_to(s * 0.34, -s * 0.6); ctx.line_to(s * 0.38, -s * 1.25); ctx.stroke()
    rrect(ctx, s * 0.22, -s * 1.3, s * 0.24, s * 0.5, s * 0.06); ctx.fill()
    if label:
        font(ctx, s * 0.18, "Bold"); text(ctx, label, 0, s * 0.3, A_(WHITE, a), align="center", spacing=1)
    ctx.restore()

def sitter(ctx, cx, base, s, col, a=1.0):
    """a person sitting on a chair at (cx, base)"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base)
    ctx.set_source_rgba(*col[:3], a)
    ctx.arc(s * 0.1, -s * 1.42, s * 0.19, 0, 6.283); ctx.fill()
    rrect(ctx, -s * 0.05, -s * 1.2, s * 0.38, s * 0.62, s * 0.12); ctx.fill()
    ctx.set_line_width(s * 0.13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -s * 0.66); ctx.line_to(-s * 0.36, -s * 0.66); ctx.line_to(-s * 0.38, 0); ctx.stroke()
    ctx.restore()

# ---------- an age ruler 0 to 100 ----------
def age_ruler(ctx, x0, x1, y, p, a=1.0, lit=(1, 1, 1)):
    w = x1 - x0; h = 54
    segs = [(0, 15, KID, "CHILDREN", "0 to 14"), (15, 65, WORK, "WORKING AGE", "15 to 64"), (65, 100, OLD, "65 AND ABOVE", "older")]
    for k, (a0, a1, c, lab, sub) in enumerate(segs):
        q = clamp(p * 3 - k)
        if q <= 0: continue
        xa = x0 + w * a0 / 100; xb = x0 + w * a1 / 100
        xb2 = mix(xa, xb, eo5(q))
        ctx.set_source_rgba(*c[:3], a * (0.35 + 0.65 * lit[k])); rrect(ctx, xa + 3, y, xb2 - xa - 6, h, 12); ctx.fill()
        font(ctx, 30, "Black"); text(ctx, lab, (xa + xb) / 2, y - 26, A_(c, a * q * (0.4 + 0.6 * lit[k])), align="center", spacing=1)
        font(ctx, 24, "Bold"); text(ctx, sub, (xa + xb) / 2, y + 36, A_(INK, a * q), align="center")
    font(ctx, 20, "Bold")
    for v in (0, 15, 65, 100):
        xx = x0 + w * v / 100
        text(ctx, str(v), xx, y + h + 34, A_(MUTED, a * clamp(p * 2)), align="center")

# ---------- simple time-series chart ----------
def series_xy(data, x0, x1, y0, y1, yr0, yr1, v0, v1):
    pts = []
    for yr, v in data:
        pts.append((x0 + (yr - yr0) / (yr1 - yr0) * (x1 - x0), y0 - (v - v0) / (v1 - v0) * (y0 - y1)))
    return pts

def smooth_path(ctx, pts):
    ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        p0 = pts[i - 2] if i >= 2 else pts[i - 1]; p1 = pts[i - 1]; p2 = pts[i]; p3 = pts[i + 1] if i + 1 < len(pts) else pts[i]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        ctx.curve_to(*c1, *c2, *p2)

def dense(data, step=0.5):
    """catmull-rom resample of (year, value) points"""
    out = []
    for i in range(len(data) - 1):
        p0 = data[i - 1] if i > 0 else data[i]; p1 = data[i]; p2 = data[i + 1]; p3 = data[i + 2] if i + 2 < len(data) else data[i + 1]
        n = max(2, int((p2[0] - p1[0]) / step))
        for k in range(n):
            u = k / n
            def cr(a_, b_, c_, d_):
                return 0.5 * ((2 * b_) + (-a_ + c_) * u + (2 * a_ - 5 * b_ + 4 * c_ - d_) * u * u + (-a_ + 3 * b_ - 3 * c_ + d_) * u ** 3)
            out.append((mix(p1[0], p2[0], u), cr(p0[1], p1[1], p2[1], p3[1])))
    out.append(data[-1])
    return out

def draw_series(ctx, pts, p, col, a=1.0, lw=6, dash_from=None):
    """draw first p (0..1) of polyline pts; pts after index dash_from dashed"""
    n = max(2, int(len(pts) * clamp(p)))
    if p <= 0 or a <= 0: return None
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(lw)
    ctx.set_source_rgba(*col[:3], a)
    split = dash_from if dash_from is not None else n
    ctx.move_to(*pts[0])
    for q in pts[1:min(n, split + 1)]: ctx.line_to(*q)
    ctx.stroke()
    if n > split:
        ctx.set_dash([lw * 2.2, lw * 1.6]); ctx.move_to(*pts[split])
        for q in pts[split + 1:n]: ctx.line_to(*q)
        ctx.stroke(); ctx.set_dash([])
    return pts[n - 1]

# ---------- income staircase ----------
def stair_bars(ctx, x0, base, sw, vals, labels, vmax, hmax, p, a=1.0, col=AMBER, t=0.0):
    """bars as steps; returns top points"""
    tops = []
    for k, v in enumerate(vals):
        q = clamp(p * len(vals) - k)
        h = max(6, hmax * v / vmax) * eo5(q)
        x = x0 + k * sw
        ctx.set_source_rgba(*col[:3], a * (0.55 + 0.45 * (k + 1) / len(vals))); rrect(ctx, x, base - h, sw - 10, h, 8); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.rectangle(x, base - h, sw - 10, 5); ctx.fill()
        if q > 0:
            font(ctx, 22, "Bold"); text(ctx, labels[k], x + (sw - 10) / 2, base + 34, A_(MUTED, a * q), align="center")
        tops.append((x + (sw - 10) / 2, base - h, q))
    return tops

def hourglass(ctx, cx, cy, s, frac, a=1.0, t=0.0, col=AMBER2):
    """frac = share of sand still on top"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy)
    w, h = s * 0.5, s * 0.6
    ctx.set_source_rgba(*hexc("8B6A45")[:3], a); rrect(ctx, -w - 14, -h - 20, 2 * w + 28, 20, 6); ctx.fill(); rrect(ctx, -w - 14, h, 2 * w + 28, 20, 6); ctx.fill()
    def glass():
        ctx.move_to(-w, -h); ctx.line_to(w, -h); ctx.curve_to(w, -h * 0.3, s * 0.06, -s * 0.06, s * 0.06, 0)
        ctx.curve_to(s * 0.06, s * 0.06, w, h * 0.3, w, h); ctx.line_to(-w, h); ctx.curve_to(-w, h * 0.3, -s * 0.06, s * 0.06, -s * 0.06, 0)
        ctx.curve_to(-s * 0.06, -s * 0.06, -w, -h * 0.3, -w, -h); ctx.close_path()
    ctx.save(); glass(); ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.07 * a); ctx.paint()
    ctx.set_source_rgba(*col[:3], a)
    top_h = h * 0.9 * clamp(frac); ctx.rectangle(-w, -top_h * 0.95 - 6, 2 * w, top_h); ctx.fill()
    bot_h = h * 0.9 * (1 - clamp(frac)); ctx.move_to(-w, h); ctx.line_to(w, h); ctx.line_to(w * 0.6, h - bot_h); ctx.line_to(-w * 0.6, h - bot_h); ctx.close_path(); ctx.fill()
    if 0.02 < frac < 0.99:
        ctx.set_line_width(4); ctx.move_to(0, 0); ctx.line_to(0, h - bot_h); ctx.stroke()
    ctx.restore()
    ctx.set_source_rgba(*hexc("B9C6DD")[:3], 0.8 * a); ctx.set_line_width(4); glass(); ctx.stroke()
    ctx.restore()
