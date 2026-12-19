# Editing layer for video 02: rupee glyph, camera moves, lower thirds, callouts, kinetic type, stamps.
import math, cairo
from common import *

# ---------- rupee sign (Inter has no glyph for it) ----------
def rupee(ctx, x, y, s, col):
    lw = s * 0.085; top = y - s * 0.70
    ctx.save(); ctx.set_source_rgba(*col); ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    x0 = x + s * 0.03; x1 = x + s * 0.55
    ctx.move_to(x0, top + lw / 2); ctx.line_to(x1, top + lw / 2); ctx.stroke()
    ctx.move_to(x0, top + s * 0.23); ctx.line_to(x1, top + s * 0.23); ctx.stroke()
    ctx.move_to(x0 + s * 0.08, top + lw / 2)
    ctx.curve_to(x0 + s * 0.50, top + lw / 2, x0 + s * 0.50, top + s * 0.42, x0 + s * 0.02, top + s * 0.42); ctx.stroke()
    ctx.move_to(x0 + s * 0.02, top + s * 0.42); ctx.line_to(x0 + s * 0.42, y); ctx.stroke()
    ctx.restore()
    return s * 0.62

def rw(ctx, s):
    size = ctx.get_font_matrix().xx
    parts = s.split("₹"); w = sum(text_w(ctx, p) for p in parts) + (len(parts) - 1) * size * 0.62
    return w

def rtext(ctx, s, x, y, col, align="left", shadow=0.0):
    size = ctx.get_font_matrix().xx; w = rw(ctx, s)
    if align == "center": x -= w / 2
    elif align == "right": x -= w
    parts = s.split("₹")
    for k, p in enumerate(parts):
        if p: x += text(ctx, p, x, y, col, shadow=shadow)
        if k < len(parts) - 1:
            if shadow > 0: rupee(ctx, x, y + 3, size, (0, 0, 0, 0.35 * shadow * col[3]))
            x += rupee(ctx, x, y, size, col)
    return w

def inr(v):   # Indian digit grouping
    v = int(round(v)); s = str(v)
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    out = []
    while len(head) > 2: out.insert(0, head[-2:]); head = head[:-2]
    if head: out.insert(0, head)
    return ",".join(out) + "," + tail

# ---------- camera ----------
def camkeys(t, keys):
    if t <= keys[0][0]: return keys[0][1:4]
    for a, b in zip(keys, keys[1:]):
        if t < b[0]:
            e = b[4] if len(b) > 4 else eio
            p = e(lin(t, a[0], b[0]))
            return tuple(mix(x, y, p) for x, y in zip(a[1:4], b[1:4]))
    return keys[-1][1:4]

def cam(ctx, t, keys, wob=1.0):
    z, fx, fy = camkeys(t, keys)
    wx = wob * (2.6 * math.sin(t * 0.83) + 1.2 * math.sin(t * 2.1 + 1))
    wy = wob * (2.0 * math.cos(t * 0.71) + 1.0 * math.sin(t * 1.7 + 2))
    rot = wob * 0.0018 * math.sin(t * 0.53)
    ctx.translate(W / 2 + wx, H / 2 + wy); ctx.rotate(rot); ctx.scale(z, z); ctx.translate(-fx, -fy)

def punch(t0, t1, z, fx, fy, base=(1.0, W / 2, H / 2), dur=0.45, back=0.6):
    """keys: hold base, punch in at t0, hold, ease back at t1 (None = stay)"""
    k = [(t0 - 0.01, *base), (t0 + dur, z, fx, fy, eo5)]
    if t1 is not None: k += [(t1, z, fx, fy), (t1 + back, *base)]
    return k

# ---------- type ----------
def slam(ctx, s, x, y, t, t0, size, col, weight="Black", align="center", dur=0.32, shadow=1.0):
    p = lin(t, t0, t0 + dur)
    if p <= 0: return 0
    font(ctx, size, weight); w = rw(ctx, s)
    sc = mix(1.7, 1.0, eo5(p)); a = clamp(p * 2.5) * col[3]
    cx = x if align == "center" else (x + w / 2 if align == "left" else x - w / 2)
    if p < 1:   # motion trail
        for k, ga in ((3, 0.12), (2, 0.18), (1, 0.25)):
            s2 = sc + 0.08 * k * (1 - p)
            ctx.save(); ctx.translate(cx, y); ctx.scale(s2, s2); ctx.translate(-cx, -y)
            rtext(ctx, s, cx, y, (col[0], col[1], col[2], a * ga), align="center"); ctx.restore()
    ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc); ctx.translate(-cx, -y)
    rtext(ctx, s, cx, y, (col[0], col[1], col[2], a), align="center", shadow=shadow * a)
    ctx.restore(); return w

def kwords(ctx, s, x, y, t, t0, size, col, weight="ExtraBold", align="center", stagger=0.06, dur=0.5, hi=None, hicol=AMBER2, alpha=1.0):
    """word-by-word rise through a mask. hi: set of word indices drawn in hicol"""
    words = s.split(); font(ctx, size, weight); sp = size * 0.28
    ws = [rw(ctx, w) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    x0 = x - tot / 2 if align == "center" else (x if align == "left" else x - tot)
    xx = x0
    for k, (w, ww) in enumerate(zip(words, ws)):
        p = P(t, t0 + stagger * k, t0 + stagger * k + dur, eo5)
        if p > 0:
            c = hicol if hi and k in hi else col
            ctx.save(); ctx.rectangle(xx - 20, y - size * 1.1, ww + 40, size * 1.45); ctx.clip()
            ctx.translate(0, (1 - p) * size * 0.9)
            rtext(ctx, w, xx, y, (c[0], c[1], c[2], c[3] * p * alpha), shadow=p * alpha); ctx.restore()
        xx += ww + sp
    return x0, tot

def marker(ctx, x, y, w, h, p, col=AMBER, a=0.9):
    if p <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, w * p, h, h * 0.18); ctx.fill()

def strike(ctx, x0, x1, y, p, col=CORAL, lw=10):
    if p <= 0: return
    ctx.save(); ctx.set_source_rgba(*col); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y + 6); ctx.line_to(mix(x0, x1, p), y - 6 * p); ctx.stroke(); ctx.restore()

def tick_mark(ctx, cx, cy, s, p, col=GREEN):
    if p <= 0: return
    ctx.save(); ctx.set_source_rgba(*col); ctx.set_line_width(s * 0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(cx - s * 0.4, cy), (cx - s * 0.1, cy + s * 0.3), (cx + s * 0.45, cy - s * 0.35)]
    seg1 = clamp(p * 2); seg2 = clamp(p * 2 - 1)
    ctx.move_to(*pts[0]); ctx.line_to(mix(pts[0][0], pts[1][0], seg1), mix(pts[0][1], pts[1][1], seg1))
    if seg2 > 0: ctx.line_to(mix(pts[1][0], pts[2][0], seg2), mix(pts[1][1], pts[2][1], seg2))
    ctx.stroke(); ctx.restore()

def cross_mark(ctx, cx, cy, s, p, col=CORAL):
    if p <= 0: return
    ctx.save(); ctx.set_source_rgba(*col); ctx.set_line_width(s * 0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a = clamp(p * 2); b = clamp(p * 2 - 1); r = s * 0.38
    ctx.move_to(cx - r, cy - r); ctx.line_to(cx - r + 2 * r * a, cy - r + 2 * r * a); ctx.stroke()
    if b > 0: ctx.move_to(cx + r, cy - r); ctx.line_to(cx + r - 2 * r * b, cy - r + 2 * r * b); ctx.stroke()
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, p, col, lw=6, head=18, curve=0.0, dash=False):
    """draws a (curved) arrow progressively, p 0..1"""
    if p <= 0: return
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    nx, ny = -(y1 - y0), (x1 - x0)
    cx, cy = mx + nx * curve, my + ny * curve
    def q(u): return ((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1)
    ctx.save(); ctx.set_source_rgba(*col); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash: ctx.set_dash([lw * 2, lw * 1.6])
    n = 40; ctx.move_to(*q(0))
    for k in range(1, int(n * p) + 1): ctx.line_to(*q(k / n * 1.0))
    ctx.line_to(*q(p)); ctx.stroke(); ctx.set_dash([])
    if p > 0.85:
        ex, ey = q(p); bx, by = q(max(0, p - 0.05)); ang = math.atan2(ey - by, ex - bx)
        ha = clamp((p - 0.85) / 0.15)
        ctx.translate(ex, ey); ctx.rotate(ang); ctx.scale(ha, ha)
        ctx.move_to(4, 0); ctx.line_to(-head, -head * 0.6); ctx.line_to(-head * 0.6, 0); ctx.line_to(-head, head * 0.6); ctx.close_path(); ctx.fill()
    ctx.restore()

# ---------- lower third / callout / stamp ----------
def lower_third(ctx, t, t0, t1, title, sub="", x=80, y=860, col=AMBER):
    p = P(t, t0, t0 + 0.55, eo5) * (1 - P(t, t1 - 0.35, t1, eio))
    if p <= 0: return
    font(ctx, 30, "ExtraBold"); w1 = rw(ctx, title); font(ctx, 22, "Medium"); w2 = rw(ctx, sub)
    w = max(w1, w2) + 70
    ctx.save(); ctx.rectangle(x, y - 70, w * p + 12, 130); ctx.clip()
    ctx.set_source_rgba(0.03, 0.06, 0.13, 0.86 * p); rrect(ctx, x, y - 58, w, sub and 100 or 70, 12); ctx.fill()
    ctx.set_source_rgba(*col[:3], p); rrect(ctx, x, y - 58, 8, sub and 100 or 70, 3); ctx.fill()
    tp = P(t, t0 + 0.15, t0 + 0.6, eo5)
    font(ctx, 30, "ExtraBold"); rtext(ctx, title, x + 32 + (1 - tp) * -30, y - 14, A_(WHITE, tp))
    if sub: font(ctx, 22, "Medium"); rtext(ctx, sub, x + 32 + (1 - tp) * -30, y + 22, A_(MUTED, tp))
    ctx.restore()

def callout(ctx, t, t0, px, py, lx, ly, label, col=AMBER, size=28, t1=None):
    p = P(t, t0, t0 + 0.6, eo5)
    if t1 is not None: p *= 1 - P(t, t1 - 0.3, t1)
    if p <= 0: return
    pulse = 0.5 + 0.5 * math.sin((t - t0) * 6)
    glow(ctx, px, py, 34, col, 0.4 * p)
    ctx.set_source_rgba(*col[:3], p); ctx.arc(px, py, 8, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], 0.5 * p * (1 - pulse)); ctx.set_line_width(2); ctx.arc(px, py, 10 + 18 * pulse, 0, 6.283); ctx.stroke()
    ex = mix(px, lx, P(t, t0 + 0.1, t0 + 0.5, eo3)); ey = mix(py, ly, P(t, t0 + 0.1, t0 + 0.5, eo3))
    ctx.set_source_rgba(*col[:3], 0.9 * p); ctx.set_line_width(2.5)
    ctx.move_to(px, py); ctx.line_to(ex, ey); ctx.stroke()
    lp = P(t, t0 + 0.35, t0 + 0.8, eo5)
    if lp > 0:
        font(ctx, size, "Bold"); w = rw(ctx, label) + 40; h = size * 1.9
        left = lx >= px
        bx = lx if left else lx - w
        ctx.save(); ctx.rectangle(bx if left else bx + w * (1 - lp), ly - h / 2 - 4, w * lp, h + 8); ctx.clip()
        ctx.set_source_rgba(0.04, 0.07, 0.15, 0.9 * p); rrect(ctx, bx, ly - h / 2, w, h, 10); ctx.fill()
        ctx.set_source_rgba(*col[:3], 0.8 * p); ctx.set_line_width(2); rrect(ctx, bx, ly - h / 2, w, h, 10); ctx.stroke()
        rtext(ctx, label, bx + 20, ly + size * 0.36, A_(WHITE, p)); ctx.restore()

def stamp(ctx, s, x, y, t, t0, size=64, col=CORAL, rot=-0.08, sub=None):
    p = lin(t, t0, t0 + 0.22)
    if p <= 0: return
    sc = mix(2.4, 1.0, eo3(p)); a = clamp(p * 3)
    font(ctx, size, "Black"); w = rw(ctx, s) + size * 0.9; h = size * 1.5 + (size * 0.55 if sub else 0)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.set_source_rgba(*col[:3], 0.16 * a); rrect(ctx, -w / 2, -h / 2, w, h, 14); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(6); rrect(ctx, -w / 2, -h / 2, w, h, 14); ctx.stroke()
    ctx.set_line_width(2); rrect(ctx, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 9); ctx.stroke()
    yy = size * 0.36 - (size * 0.28 if sub else 0)
    rtext(ctx, s, 0, yy, A_(col, a), align="center")
    if sub: font(ctx, size * 0.38, "Bold"); rtext(ctx, sub, 0, yy + size * 0.7, A_(col, a), align="center")
    ctx.restore()

def counter_text(v, kind):
    if kind == "pct1": return f"{v:.1f}%"
    if kind == "pct": return f"{v:.0f}%"
    if kind == "inr": return "₹" + inr(v)
    return f"{v:,.0f}"

def meter(ctx, x, y, w, frac, a, col=AMBER, label=None):
    if a <= 0: return
    ctx.set_source_rgba(1, 1, 1, 0.1 * a); rrect(ctx, x, y, w, 14, 7); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, max(14, w * clamp(frac)), 14, 7); ctx.fill()
    if label: font(ctx, 20, "Bold"); text(ctx, label, x + w / 2, y - 12, A_(WHITE, a), align="center")

def light_sweep(ctx, p, col=AMBER, a=0.35):
    if p <= 0 or p >= 1: return
    x = mix(-600, W + 600, p)
    g = cairo.LinearGradient(x - 300, 0, x + 300, 0)
    g.add_color_stop_rgba(0, *col[:3], 0); g.add_color_stop_rgba(0.5, *col[:3], a); g.add_color_stop_rgba(1, *col[:3], 0)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source(g); ctx.paint(); ctx.restore()
