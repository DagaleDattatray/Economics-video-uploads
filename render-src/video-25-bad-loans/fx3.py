# Editing layer added in video 03: odometer counters, warning-sign tracker, parallax bokeh,
# rain and snow particles, slow-motion helper, rewind effect, and new metaphor objects
# (file towers, house, promise note, umbrella, thali, snowball and runner, waffle grid,
# printing press, dominoes, ghat steps, gauge, country silhouette).
import math, cairo, numpy as np
from common import *
from fx import *
from objects import FLAT

def SC_(ctx, s):
    s = s if abs(s) > 1e-3 else 1e-3; ctx.scale(s, s)

# ---------- odometer: every digit rolls on its own drum ----------
def odometer(ctx, s, x, y, size, col, p, align="center", weight="Black", spins=1):
    """s: final string. each digit rolls upward on its own drum and settles a little after
    the one to its left, like a mechanical counter. other characters fade in. p 0..1"""
    if p <= 0: return 0
    font(ctx, size, weight)
    dw = text_w(ctx, "0") * 1.04
    widths = [dw if c.isdigit() else rw(ctx, c) for c in s]; tot = sum(widths)
    x0 = x - tot / 2 if align == "center" else (x if align == "left" else x - tot)
    a = clamp(p * 3) * col[3]; step = size * 1.08
    xx = x0; k = 0; nd = max(1, sum(c.isdigit() for c in s))
    for c, w in zip(s, widths):
        if c.isdigit():
            lag = 0.18 * (k / nd)
            q = eo3(clamp((p - lag) / (1 - lag)))
            target = int(c) + 10 * spins
            pos = target * q; d0 = math.floor(pos); fr = pos - d0
            ctx.save(); ctx.rectangle(xx - 4, y - size * 0.92, w + 8, size * 1.16); ctx.clip()
            for d, off in ((d0, -fr * step), (d0 + 1, (1 - fr) * step)):
                ds = str(int(d) % 10)
                text(ctx, ds, xx + (w - text_w(ctx, ds)) / 2, y + off, (col[0], col[1], col[2], a), shadow=a)
            ctx.restore(); k += 1
        else:
            rtext(ctx, c, xx, y, (col[0], col[1], col[2], a), shadow=a)
        xx += w
    return tot

def odo_ticks(t0, dur, n=14):
    """times for counter tick sounds"""
    return [t0 + dur * (1 - (1 - k / n) ** 2.2) for k in range(n)]

# ---------- parallax foreground bokeh ----------
_rb = np.random.default_rng(31).random((14, 5))
def bokeh(ctx, t, a=1.0, camx=0.0, col=AMBER):
    if a <= 0: return
    for x, y, s, ph, hue in _rb:
        r = 40 + 110 * s
        px = (x * (W + 400) - 200 - camx * (0.5 + s) * 0.6 + t * 12 * (0.3 + s)) % (W + 400) - 200
        py = y * H + 30 * math.sin(t * 0.4 + ph * 6)
        c = col if hue > 0.45 else hexc("7FA8FF")
        g = cairo.RadialGradient(px, py, 0, px, py, r)
        al = (0.05 + 0.06 * s) * a * (0.7 + 0.3 * math.sin(t * 0.9 + ph * 9))
        g.add_color_stop_rgba(0, *c[:3], al); g.add_color_stop_rgba(0.7, *c[:3], al * 0.8); g.add_color_stop_rgba(1, *c[:3], 0)
        ctx.set_source(g); ctx.arc(px, py, r, 0, 6.283); ctx.fill()

# ---------- weather ----------
_rr = np.random.default_rng(5).random((160, 3))
def rain(ctx, t, a, x0=0, x1=W, y0=0, y1=H, slant=0.18, speed=1500):
    if a <= 0: return
    ctx.save(); ctx.set_line_width(2); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, y, s in _rr:
        ln = 26 + 30 * s; h = y1 - y0
        py = y0 + (y * h + t * speed * (0.7 + 0.5 * s)) % h
        px = x0 + x * (x1 - x0) + (py - y0) * slant
        ctx.set_source_rgba(0.75, 0.85, 1.0, (0.18 + 0.25 * s) * a)
        ctx.move_to(px, py); ctx.line_to(px + ln * slant, py + ln); ctx.stroke()
    ctx.restore()

def snow(ctx, t, a):
    if a <= 0: return
    for x, y, s in _rr[:90]:
        px = (x * W + 30 * math.sin(t * 0.8 + y * 9)) % W; py = (y * H + t * 60 * (0.5 + s)) % H
        ctx.set_source_rgba(1, 1, 1, (0.15 + 0.3 * s) * a); ctx.arc(px, py, 1.5 + 3 * s, 0, 6.283); ctx.fill()

def splash(ctx, x, y, t, t0, a=1.0, col=(0.75, 0.85, 1.0)):
    u = t - t0
    if not (0 <= u < 0.5): return
    for k in range(7):
        ang = math.pi + math.pi * (k + 0.5) / 7
        d = 60 * u * 2; px = x + math.cos(ang) * d; py = y + math.sin(ang) * d * 0.6 + 200 * u * u
        ctx.set_source_rgba(*col, a * (1 - u / 0.5)); ctx.arc(px, py, 3, 0, 6.283); ctx.fill()

# ---------- slow motion and rewind ----------
def slowmo(t, t0, t1, k=0.35):
    """time remap: real time inside [t0,t1] runs at speed k, with smooth ramps"""
    if t <= t0: return t
    d = t1 - t0
    if t >= t1: return t0 + d * k + (t - t1)
    return t0 + (t - t0) * k

def rewind_fx(ctx, p, a=1.0):
    """VHS-style rewind overlay: scan bands, colour split, REW label. p 0..1 across the effect"""
    if p <= 0 or p >= 1: return
    s = math.sin(math.pi * p) * a
    ctx.save()
    for k in range(9):
        y = (k * 137 + p * 2400) % H
        ctx.set_source_rgba(1, 1, 1, 0.07 * s); ctx.rectangle(0, y, W, 6 + 10 * (k % 3)); ctx.fill()
    ctx.set_source_rgba(0.1, 0.2, 0.5, 0.18 * s); ctx.paint()
    font(ctx, 44, "Black"); text(ctx, "REWIND", W - 120, 180, A_(WHITE, 0.9 * s), align="right", spacing=6)
    for k in range(2):
        x = W - 340 - k * 44
        ctx.set_source_rgba(1, 1, 1, 0.9 * s); ctx.move_to(x, 166); ctx.line_to(x - 36, 148); ctx.line_to(x, 130); ctx.close_path(); ctx.fill()
    ctx.restore()

# ---------- iris (circle) mask helper for transitions ----------
def iris_path(ctx, cx, cy, r):
    ctx.new_path(); ctx.arc(cx, cy, max(0.5, r), 0, 6.283)

# ---------- warning-sign tracker (persists from sign 1 to the end of sign 3) ----------
def warn_tri(ctx, cx, cy, s, col, a, fillc=None):
    ctx.save(); ctx.translate(cx, cy); SC_(ctx, s / 100)
    ctx.move_to(0, -48); ctx.line_to(52, 42); ctx.line_to(-52, 42); ctx.close_path()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if fillc: ctx.set_source_rgba(*fillc[:3], a); ctx.fill_preserve()
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(9); ctx.stroke()
    font(ctx, 54, "Black"); text(ctx, "!", 0, 32, A_(col if not fillc else INK, a), align="center")
    ctx.restore()

def tracker(ctx, t, a, states, labels=("INTEREST", "GROWTH", "WHO IS OWED")):
    """states: list of (active_p, done_p) for the 3 signs"""
    if a <= 0: return
    x0, y = W - 80, 150
    font(ctx, 19, "Bold"); ws = [text_w(ctx, l, 2) + 78 for l in labels]
    xx = x0 - sum(ws) - 12 * 2
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.72 * a); rrect(ctx, xx - 16, y - 30, sum(ws) + 24 + 32, 60, 30); ctx.fill()
    for k, (lab, w) in enumerate(zip(labels, ws)):
        act, done = states[k]
        col = mixc(SLATE, AMBER, max(act, done))
        if act > 0 and done < 1:
            ctx.set_source_rgba(*AMBER[:3], 0.18 * act * a); rrect(ctx, xx - 6, y - 24, w, 48, 24); ctx.fill()
        warn_tri(ctx, xx + 20, y + 1, 30, col, a * (0.6 + 0.4 * max(act, done)))
        font(ctx, 19, "Bold"); text(ctx, lab, xx + 44, y + 7, A_(mixc(MUTED, WHITE, max(act, done)), a), spacing=2)
        if done > 0: tick_mark(ctx, xx + w - 18, y, 22, done * a, GREEN)
        xx += w + 12

# ---------- objects ----------
def file_tower(ctx, cx, base, w, h, col, a=1.0, crack=0.0, tilt=0.0, t=0.0):
    """stack of loan files. h = tower height"""
    if h <= 0 or a <= 0: return
    ctx.save(); ctx.translate(cx, base); ctx.rotate(tilt)
    n = max(1, int(h / 26)); hh = h / n
    for k in range(n):
        y = -(k + 1) * hh; jit = 6 * math.sin(k * 2.3);
        c = mixc(col, WHITE, 0.08 * (k % 3))
        ctx.set_source_rgba(*c[:3], a); rrect(ctx, -w / 2 + jit, y + 2, w, hh - 4, 5); ctx.fill()
        ctx.set_source_rgba(*mixc(c, INK, 0.35)[:3], a); ctx.rectangle(-w / 2 + jit + 12, y + hh * 0.55, w * 0.3, 3); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.75 * a); ctx.rectangle(-w / 2 + jit + w * 0.6, y + 2, 14, hh - 4); ctx.fill()
    if crack > 0:
        ctx.set_source_rgba(*INK[:3], a); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_MITER)
        pts = [(-w * 0.1, -h * 0.98), (w * 0.12, -h * 0.8), (-w * 0.08, -h * 0.62), (w * 0.15, -h * 0.45), (-w * 0.05, -h * 0.28), (w * 0.1, -h * 0.1)]
        m = max(1, int(len(pts) * crack))
        ctx.move_to(*pts[0])
        for p in pts[1:m]: ctx.line_to(*p)
        ctx.stroke()
    ctx.restore()

def house(ctx, cx, base, s, p, col=WHITE, a=1.0, fillc=None, lw=8):
    """line-drawn house, p 0..1 draws it"""
    if p <= 0 or a <= 0: return
    ctx.save(); ctx.translate(cx, base); SC_(ctx, s)
    segs = [((-120, 0), (-120, -150)), ((-120, -150), (0, -250)), ((0, -250), (120, -150)), ((120, -150), (120, 0)), ((120, 0), (-120, 0)),
            ((-30, 0), (-30, -90)), ((-30, -90), (30, -90)), ((30, -90), (30, 0)), ((60, -110), (100, -110)), ((100, -110), (100, -70)), ((100, -70), (60, -70)), ((60, -70), (60, -110)),
            ((70, -205), (70, -250)), ((70, -250), (95, -250)), ((95, -250), (95, -184))]
    if fillc and p > 0.6:
        ctx.set_source_rgba(*fillc[:3], 0.25 * a * clamp((p - 0.6) / 0.4))
        ctx.move_to(-120, 0); ctx.line_to(-120, -150); ctx.line_to(0, -250); ctx.line_to(120, -150); ctx.line_to(120, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(lw / max(s, 0.2)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    n = len(segs); q = p * n
    for k, ((x0, y0), (x1, y1)) in enumerate(segs):
        f = clamp(q - k)
        if f <= 0: break
        ctx.move_to(x0, y0); ctx.line_to(mix(x0, x1, f), mix(y0, y1, f)); ctx.stroke()
    ctx.restore()

def bricks_fall(ctx, cx, base, s, u, col=CORAL, a=1.0):
    """house that breaks into bricks; u 0..1 collapse progress"""
    ctx.save(); ctx.translate(cx, base); SC_(ctx, s)
    rr = np.random.default_rng(2).random((36, 3))
    for k, (rx, ry, rs) in enumerate(rr):
        gx = -110 + (k % 6) * 40; gy = -20 - (k // 6) * 26
        if k >= 30: gx = -60 + (k - 30) * 22; gy = -170 - (k - 30) % 3 * 20
        d = clamp(u * 1.4 - ry * 0.4)
        x = gx + (rx - 0.5) * 160 * d; y = gy + (0 - gy) * eo3(d) + 0 * d
        rot = (rs - 0.5) * 2.2 * d
        ctx.save(); ctx.translate(x, min(y, -6)); ctx.rotate(rot)
        ctx.set_source_rgba(*col[:3], a * (1 - 0.4 * d)); rrect(ctx, -17, -10, 34, 20, 3); ctx.fill(); ctx.restore()
    ctx.restore()

def promise_note(ctx, x, y, w, h, p, a=1.0, coupons_off=0.0, t=0.0):
    """cream bond certificate. coupons_off 0..1 tears coupons from the bottom"""
    if p <= 0: return
    ctx.save(); ctx.translate(x + w / 2, y + h / 2 + (1 - p) * 140); ctx.rotate(-0.04 * (1 - p)); ctx.translate(-w / 2, -h / 2)
    ctx.set_source_rgba(0, 0, 0, 0.35 * p * a); rrect(ctx, 10, 18, w, h * 0.72, 14); ctx.fill()
    ctx.set_source_rgba(*hexc("F3EAD3")[:3], p * a); rrect(ctx, 0, 0, w, h * 0.72, 14); ctx.fill()
    ctx.set_source_rgba(*hexc("B8863B")[:3], p * a); ctx.set_line_width(4); rrect(ctx, 16, 16, w - 32, h * 0.72 - 32, 8); ctx.stroke()
    ctx.set_line_width(1.5); rrect(ctx, 26, 26, w - 52, h * 0.72 - 52, 6); ctx.stroke()
    font(ctx, 22, "Bold"); text(ctx, "GOVERNMENT BOND", w / 2, 72, A_(hexc("8A5A1E"), p * a), align="center", spacing=6)
    font(ctx, 40, "Black"); text(ctx, "Promise to repay", w / 2, 132, A_(INK, p * a), align="center")
    font(ctx, 24, "SemiBold")
    text(ctx, "+ interest every year", w / 2, 180, A_(hexc("3A4A63"), p * a), align="center")
    text(ctx, "Money back on a fixed date", w / 2, 220, A_(hexc("3A4A63"), p * a), align="center")
    ctx.set_source_rgba(*hexc("B8863B")[:3], 0.8 * p * a); ctx.arc(w - 90, h * 0.72 - 80, 34, 0, 6.283); ctx.fill()
    font(ctx, 18, "Black"); text(ctx, "SEAL", w - 90, h * 0.72 - 74, A_(hexc("F3EAD3"), p * a), align="center")
    # coupons
    nc = 5; cw = (w - 24) / nc
    for k in range(nc):
        off = clamp(coupons_off * nc - k)
        cx = 12 + k * cw; cy = h * 0.74
        sx, sy = cx + cw / 2, cy + h * 0.12; tx, ty = 940 + (k - 2) * 14, 400 - k * 10
        e = off * off * (3 - 2 * off)
        px = mix(sx, tx, e); py = mix(sy, ty, e) - math.sin(math.pi * e) * 160
        rot = math.sin(math.pi * e) * 0.5 * (1 if k % 2 else -1); sc = 1 - 0.45 * e
        ca = p * a * (1 - clamp((off - 0.85) / 0.15))
        if ca <= 0: continue
        ctx.save(); ctx.translate(px, py); ctx.rotate(rot); SC_(ctx, sc)
        ctx.set_source_rgba(*hexc("F3EAD3")[:3], ca); rrect(ctx, -cw / 2 + 4, -h * 0.11, cw - 8, h * 0.22, 6); ctx.fill()
        ctx.set_source_rgba(*hexc("B8863B")[:3], ca); ctx.set_line_width(2); ctx.set_dash([6, 5]); rrect(ctx, -cw / 2 + 4, -h * 0.11, cw - 8, h * 0.22, 6); ctx.stroke(); ctx.set_dash([])
        font(ctx, 15, "Bold"); text(ctx, "INTEREST", 0, 6, A_(hexc("8A5A1E"), ca), align="center", spacing=1)
        ctx.restore()
    ctx.restore()

def umbrella(ctx, cx, cy, s, open_, a=1.0, col=AMBER):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); SC_(ctx, s)
    ctx.set_source_rgba(*WHITE[:3], a); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -150); ctx.line_to(0, 150); ctx.stroke()
    ctx.arc_negative(-24, 150, 24, 0, math.pi); ctx.stroke()
    o = clamp(open_); span = mix(30, 230, eo5(o)); top = mix(-150, -170, o)
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-span, -150 + mix(160, 20, o)); ctx.curve_to(-span * 0.7, top - 80 * o, span * 0.7, top - 80 * o, span, -150 + mix(160, 20, o))
    n = 5
    for k in range(n, -1, -1):
        x0 = mix(-span, span, k / n); x1 = mix(-span, span, (k - 1) / n) if k > 0 else -span
        if k > 0: ctx.curve_to(mix(x0, x1, 0.3), -150 + mix(160, 20, o) - 26 * o, mix(x0, x1, 0.7), -150 + mix(160, 20, o) - 26 * o, x1, -150 + mix(160, 20, o))
    ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.25)[:3], a); ctx.set_line_width(3)
    for k in range(1, n):
        x = mix(-span, span, k / n); ctx.move_to(0, top - 70 * o); ctx.line_to(x, -150 + mix(160, 20, o) - 10); ctx.stroke()
    ctx.restore()

def thali(ctx, cx, cy, r, a, bowls, t=0.0):
    """bowls: list of (ang, dist, rad, col, label, fill, glow)"""
    if a <= 0: return
    g = cairo.RadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r)
    g.add_color_stop_rgba(0, 0.86, 0.88, 0.92, a); g.add_color_stop_rgba(1, 0.55, 0.6, 0.68, a)
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.arc(cx + 14, cy + 22, r, 0, 6.283); ctx.fill()
    ctx.set_source(g); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(0.42, 0.46, 0.54, a); ctx.set_line_width(5); ctx.arc(cx, cy, r * 0.88, 0, 6.283); ctx.stroke()
    for ang, dist, rad, col, label, fill, gl in bowls:
        bx = cx + math.cos(ang) * dist; by = cy + math.sin(ang) * dist
        if gl > 0: glow(ctx, bx, by, rad * 1.8, AMBER, 0.5 * gl * a)
        ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.arc(bx + 6, by + 10, rad, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(0.7, 0.73, 0.8, a); ctx.arc(bx, by, rad, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(0.5, 0.54, 0.62, a); ctx.set_line_width(3); ctx.arc(bx, by, rad * 0.86, 0, 6.283); ctx.stroke()
        if fill > 0:
            ctx.set_source_rgba(*col[:3], a); ctx.arc(bx, by, rad * 0.8 * clamp(fill), 0, 6.283); ctx.fill()
        if label:
            font(ctx, max(14, int(rad * 0.3)), "Black"); text(ctx, label, bx, by + rad * 0.11, A_(INK if fill > 0.6 else WHITE, a), align="center")

def runner(ctx, x, y, s, ph, col=WHITE, a=1.0, lean=0.25):
    """running figure, y = feet"""
    ctx.save(); ctx.translate(x, y); SC_(ctx, s)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    hip = (0, -100); sh = (40 * lean, -195)
    for side in (1, -1):
        sw = math.sin(ph) * side
        knee = (hip[0] + 30 * sw, hip[1] + 50 - 10 * abs(sw)); foot = (knee[0] - 20 + 20 * sw, 0 - 18 * max(0, sw))
        ctx.move_to(*hip); ctx.line_to(*knee); ctx.line_to(*foot); ctx.stroke()
        el = (sh[0] - 28 * sw, sh[1] + 45); hd = (el[0] + 26, el[1] - 10 - 12 * sw)
        ctx.move_to(*sh); ctx.line_to(*el); ctx.line_to(*hd); ctx.stroke()
    ctx.move_to(*hip); ctx.line_to(*sh); ctx.stroke()
    ctx.arc(sh[0] + 10, sh[1] - 36, 24, 0, 6.283); ctx.fill()
    ctx.restore()

def snowball(ctx, x, y, r, rot, a=1.0):
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, 0.68, 0.76, 0.9, a)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(0.6, 0.68, 0.82, 0.8 * a); ctx.set_line_width(max(2, r * 0.05))
    for k in range(3):
        ang = rot + k * 2.1
        ctx.arc(x + math.cos(ang) * r * 0.45, y + math.sin(ang) * r * 0.45, r * 0.18, 0, 6.283); ctx.stroke()

def waffle(ctx, x, y, cell, n_hi, p, col_lo, col_hi, a=1.0, cols=10, order_from_end=True, gap=6):
    """100 dots in a 10x10 grid; the last n_hi (or first) get col_hi. p reveals dots in order"""
    for k in range(100):
        i, j = k % cols, k // cols
        q = clamp(p * 1.5 * 100 / 100 - k / 100 * 0.5) if p < 1 else 1
        q = clamp((p * 130 - k) / 30)
        if q <= 0: continue
        hi = (k >= 100 - n_hi) if order_from_end else (k < n_hi)
        c = col_hi if hi else col_lo
        cx = x + i * (cell + gap) + cell / 2; cy = y + j * (cell + gap) + cell / 2
        rr = cell / 2 * eback(q)
        ctx.set_source_rgba(*c[:3], a); ctx.arc(cx, cy - cell * 0.1, rr * 0.55, 0, 6.283); ctx.fill()
        rrect(ctx, cx - rr * 0.7, cy + cell * 0.05, rr * 1.4, rr * 0.75, rr * 0.35); ctx.fill()

def printer(ctx, cx, cy, s, a, t, run=1.0, jam=0.0, label="", note_col=GREEN, note_txt=""):
    """printing press that pushes out notes"""
    ctx.save(); ctx.translate(cx, cy); SC_(ctx, s)
    sh = 6 * jam * math.sin(t * 60)
    ctx.translate(sh, 0)
    ctx.set_source_rgba(*hexc("2A3B5E")[:3], a); rrect(ctx, -170, -150, 340, 200, 22); ctx.fill()
    ctx.set_source_rgba(*hexc("3D5A88")[:3], a); rrect(ctx, -150, -130, 300, 60, 12); ctx.fill()
    for k, xx in enumerate((-90, 0, 90)):
        ctx.save(); ctx.translate(xx, 0); ctx.rotate(t * 6 * run)
        ctx.set_source_rgba(*hexc("8A9BB8")[:3], a); ctx.arc(0, 0, 30, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("2A3B5E")[:3], a); ctx.rectangle(-4, -30, 8, 60); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(*INK[:3], a); rrect(ctx, -120, 40, 240, 20, 8); ctx.fill()
    font(ctx, 24, "Black"); text(ctx, label, 0, -92, A_(WHITE, a), align="center", spacing=2)
    # notes sliding out
    if run > 0:
        for k in range(3):
            u = ((t * 0.9 * run + k / 3) % 1.0)
            ny = 60 + u * 220; na = a * (1 - u) * run
            ctx.save(); ctx.translate(0, ny); ctx.rotate(0.15 * math.sin(k + u * 3))
            ctx.set_source_rgba(*note_col[:3], na); rrect(ctx, -90, -24, 180, 48, 6); ctx.fill()
            font(ctx, 26, "Black"); rtext(ctx, note_txt, 0, 10, A_(INK, na), align="center"); ctx.restore()
    if jam > 0:
        for k in range(5):
            u = ((t * 1.3 + k * 0.2) % 1.0)
            ctx.set_source_rgba(0.6, 0.65, 0.75, 0.35 * jam * (1 - u)); ctx.arc(-120 + k * 60 + 20 * math.sin(k + t), -170 - u * 140, 18 + 26 * u, 0, 6.283); ctx.fill()
    ctx.restore()

def domino(ctx, px, py, w, h, ang, col, label, a=1.0, sub=None):
    """domino pivoting on its bottom-right corner (px,py). ang 0 = upright, + = falling right"""
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w + 8, -h + 10, w, h, 12); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w, -h, w, h, 12); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); rrect(ctx, -w, -h, 10, h, 6); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.35 * a); ctx.rectangle(-w + 16, -h / 2 - 2, w - 32, 4); ctx.fill()
    ctx.translate(-w / 2, -h * 0.5); ctx.rotate(-math.pi / 2)
    font(ctx, 27, "Black"); rtext(ctx, label, 0, 10, A_(INK, a), align="center")
    ctx.restore()
    if sub:
        pass

def steps(ctx, x0, y0, n, sw, sh, a=1.0, labels=None):
    """ghat steps rising to the right. returns list of step top y"""
    tops = []
    for k in range(n):
        x = x0 + k * sw; y = y0 - k * sh
        ctx.set_source_rgba(*mixc(hexc("8C6B4A"), hexc("C99B6B"), k / max(1, n - 1))[:3], a)
        ctx.rectangle(x, y, W, sh + 4); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.rectangle(x, y, W, 4); ctx.fill()
        tops.append(y)
        if labels:
            font(ctx, 24, "Bold"); text(ctx, labels[k], x + 22, y + sh * 0.68, A_(INK, 0.8 * a))
    return tops

def water_fill(ctx, y, t, a=1.0, x0=0, x1=W):
    ctx.save(); ctx.rectangle(x0, 0, x1 - x0, H); ctx.clip()
    ctx.move_to(x0, H)
    for xx in range(int(x0), int(x1) + 20, 20):
        ctx.line_to(xx, y + 6 * math.sin(xx * 0.012 + t * 2.2) + 3 * math.sin(xx * 0.031 - t * 3.1))
    ctx.line_to(x1, H); ctx.close_path()
    g = cairo.LinearGradient(0, y, 0, H)
    g.add_color_stop_rgba(0, 0.25, 0.55, 0.85, 0.75 * a); g.add_color_stop_rgba(1, 0.05, 0.15, 0.35, 0.9 * a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.set_line_width(3)
    for xx in range(int(x0), int(x1), 20):
        yy = y + 6 * math.sin(xx * 0.012 + t * 2.2) + 3 * math.sin(xx * 0.031 - t * 3.1)
        if xx == int(x0): ctx.move_to(xx, yy)
        else: ctx.line_to(xx, yy)
    ctx.stroke(); ctx.restore()

def gauge(ctx, cx, cy, r, val, a=1.0, lo=0, hi=100, target=None, tp=0.0, ticks=(0, 25, 50, 75, 100)):
    if a <= 0: return
    a0, a1 = math.pi, 2 * math.pi
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    for k in range(40):
        u0, u1 = k / 40, (k + 0.85) / 40
        c = mixc(GREEN, CORAL, u0) if u0 < 1 else CORAL
        c = mixc(mixc(TEAL, AMBER, clamp(u0 * 2)), CORAL, clamp(u0 * 2 - 1))
        ctx.set_source_rgba(*c[:3], 0.85 * a); ctx.set_line_width(46)
        ctx.new_path(); ctx.arc(cx, cy, r, mix(a0, a1, u0), mix(a0, a1, u1)); ctx.stroke()
    for v in ticks:
        u = (v - lo) / (hi - lo); ang = mix(a0, a1, u)
        font(ctx, 24, "Bold"); text(ctx, f"{v}%", cx + math.cos(ang) * (r + 64), cy + math.sin(ang) * (r + 64) + 8, A_(MUTED, a), align="center")
    if target is not None and tp > 0:
        u = (target - lo) / (hi - lo); ang = mix(a0, a1, u)
        ctx.set_source_rgba(*WHITE[:3], tp * a); ctx.set_line_width(5); ctx.set_dash([10, 8])
        ctx.move_to(cx + math.cos(ang) * (r - 60), cy + math.sin(ang) * (r - 60)); ctx.line_to(cx + math.cos(ang) * (r + 36), cy + math.sin(ang) * (r + 36)); ctx.stroke(); ctx.set_dash([])
    u = (val - lo) / (hi - lo); ang = mix(a0, a1, u)
    ctx.set_source_rgba(*WHITE[:3], a); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(ang) * (r - 30), cy + math.sin(ang) * (r - 30)); ctx.stroke()
    ctx.arc(cx, cy, 22, 0, 6.283); ctx.fill()
    ctx.restore()

def country_shape(ctx, cid, cx, cy, size, col, a=1.0, stroke=None):
    """draws one country's outline from the atlas, fitted into a box of `size` px"""
    for fid, rings in FLAT:
        if fid != cid: continue
        allp = np.concatenate(rings)
        lon0, lon1 = allp[:, 0].min(), allp[:, 0].max(); lat0, lat1 = allp[:, 1].min(), allp[:, 1].max()
        k = math.cos(math.radians((lat0 + lat1) / 2))
        sc = size / max((lon1 - lon0) * k, lat1 - lat0)
        mx, my = (lon0 + lon1) / 2, (lat0 + lat1) / 2
        for r in rings:
            xs = cx + (r[:, 0] - mx) * k * sc; ys = cy - (r[:, 1] - my) * sc
            ctx.move_to(xs[0], ys[0])
            for x, y in zip(xs[1:], ys[1:]): ctx.line_to(x, y)
            ctx.close_path()
        ctx.set_source_rgba(*col[:3], a); ctx.fill_preserve()
        ctx.set_source_rgba(*(stroke or mixc(col, WHITE, 0.4))[:3], a); ctx.set_line_width(2); ctx.stroke()
        return

def italy_flag(ctx, cx, cy, r, a=1.0):
    ctx.save(); ctx.arc(cx, cy, r, 0, 6.283); ctx.clip()
    for k, c in enumerate(("009246", "F1F2F1", "CE2B37")):
        ctx.set_source_rgba(*hexc(c)[:3], a); ctx.rectangle(cx - r + k * 2 * r / 3, cy - r, 2 * r / 3 + 1, 2 * r); ctx.fill()
    ctx.restore()
    ctx.set_line_width(3); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

def lk_flag(ctx, cx, cy, r, a=1.0):
    """simplified Sri Lanka flag colours (maroon field, saffron border, green and orange bands)"""
    ctx.save(); ctx.arc(cx, cy, r, 0, 6.283); ctx.clip()
    ctx.set_source_rgba(*hexc("FFBE29")[:3], a); ctx.paint_with_alpha(a)
    ctx.set_source_rgba(*hexc("00534E")[:3], a); ctx.rectangle(cx - r * 0.9, cy - r * 0.8, r * 0.3, r * 1.6); ctx.fill()
    ctx.set_source_rgba(*hexc("EB7400")[:3], a); ctx.rectangle(cx - r * 0.6, cy - r * 0.8, r * 0.3, r * 1.6); ctx.fill()
    ctx.set_source_rgba(*hexc("8D153A")[:3], a); ctx.rectangle(cx - r * 0.22, cy - r * 0.8, r * 1.1, r * 1.6); ctx.fill()
    ctx.restore()
    ctx.set_line_width(3); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

def any_flag(ctx, code, cx, cy, r, a=1.0):
    if a <= 0: return
    if code == "it": italy_flag(ctx, cx, cy, r, a)
    elif code == "lk": lk_flag(ctx, cx, cy, r, a)
    else: flag_circle(ctx, code, cx, cy, r, a)
