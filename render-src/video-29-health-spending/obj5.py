# New objects for video 05 (remittances): envelope, kite, taxi, palm, house with family, suitcase, baggage belt,
# pillar post box, sand jar, boat with ballast, bridge, scissors, money strip, globe flight arcs.
import math, cairo
import numpy as np
from common import *
from fx import rtext, rw

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

# ---------- envelope ----------
def envelope(ctx, cx, cy, s, a=1.0, rot=0.0, col=hexc("F4EEDF"), seal=AMBER, open_=0.0):
    if a <= 0: return
    w, h = 1.0 * s, 0.64 * s
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); rrect(ctx, -w / 2 + 4, -h / 2 + 6, w, h, s * 0.05); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, s * 0.05); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.14 * a); ctx.set_line_width(max(1, s * 0.02))
    ctx.move_to(-w / 2, h / 2); ctx.line_to(0, h * 0.02); ctx.line_to(w / 2, h / 2); ctx.stroke()
    fy = mix(h * 0.08, -h * 0.95, open_)
    ctx.move_to(-w / 2, -h / 2); ctx.line_to(0, fy); ctx.line_to(w / 2, -h / 2); ctx.close_path()
    ctx.set_source_rgba(*mixc(col, (0.8, 0.76, 0.66, 1), 0.5)[:3], a); ctx.fill()
    if open_ < 0.3:
        ctx.set_source_rgba(*seal[:3], a); ctx.arc(0, h * 0.02, s * 0.09, 0, 6.283); ctx.fill()
    ctx.restore()

# ---------- kite ----------
def kite(ctx, cx, cy, s, a=1.0, rot=0.0, col=AMBER, col2=CORAL, t=0.0, tail=True):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot + 0.06 * math.sin(t * 2.3))
    pts = [(0, -s), (s * 0.72, 0), (0, s * 0.85), (-s * 0.72, 0)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*col[:3], a); ctx.fill()
    ctx.move_to(0, -s); ctx.line_to(s * 0.72, 0); ctx.line_to(0, 0); ctx.close_path(); ctx.set_source_rgba(*col2[:3], a); ctx.fill()
    ctx.move_to(0, s * 0.85); ctx.line_to(-s * 0.72, 0); ctx.line_to(0, 0); ctx.close_path(); ctx.set_source_rgba(*col2[:3], 0.8 * a); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(max(1, s * 0.03))
    ctx.move_to(0, -s); ctx.line_to(0, s * 0.85); ctx.move_to(-s * 0.72, 0); ctx.line_to(s * 0.72, 0); ctx.stroke()
    if tail:
        ctx.set_source_rgba(*col2[:3], 0.9 * a); ctx.set_line_width(max(1, s * 0.035)); ctx.move_to(0, s * 0.85)
        for k in range(1, 9):
            ctx.line_to(math.sin(t * 4 + k * 0.9) * s * 0.18, s * 0.85 + k * s * 0.16)
        ctx.stroke()
        for k in (3, 6):
            bx = math.sin(t * 4 + k * 0.9) * s * 0.18; by = s * 0.85 + k * s * 0.16
            ctx.move_to(bx - s * 0.12, by - s * 0.06); ctx.line_to(bx + s * 0.12, by + s * 0.06); ctx.line_to(bx + s * 0.12, by - s * 0.06); ctx.line_to(bx - s * 0.12, by + s * 0.06); ctx.close_path(); ctx.fill()
    ctx.restore()

def string_pts(x0, y0, x1, y1, sag=0.12, n=60):
    """a hanging string from the kite (x0, y0) to the hand (x1, y1)"""
    out = []
    for k in range(n + 1):
        u = k / n; x = mix(x0, x1, u); y = mix(y0, y1, u) + sag * abs(x1 - x0) * math.sin(math.pi * u)
        out.append((x, y))
    return out

def draw_string(ctx, pts, a, col=(0.9, 0.9, 0.95, 1), lw=2.0, p=1.0):
    if a <= 0 or p <= 0: return
    n = max(2, int(len(pts) * p))
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(lw); ctx.move_to(*pts[0])
    for q in pts[1:n]: ctx.line_to(*q)
    ctx.stroke()

def along(pts, u):
    u = clamp(u) * (len(pts) - 1); i = min(int(u), len(pts) - 2); f = u - i
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    return mix(x0, x1, f), mix(y0, y1, f), math.atan2(y1 - y0, x1 - x0)

# ---------- scenery ----------
def palm(ctx, x, base, s, a=1.0, t=0.0, col=hexc("2FA36B")):
    if a <= 0: return
    ctx.save(); ctx.set_source_rgba(*hexc("8B6A45")[:3], a); ctx.set_line_width(s * 0.07); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    sw = 0.04 * math.sin(t * 1.1)
    tx, ty = x + s * 0.18, base - s
    ctx.move_to(x, base); ctx.curve_to(x + s * 0.02, base - s * 0.5, tx - s * 0.05, ty + s * 0.3, tx, ty); ctx.stroke()
    for k in range(7):
        ang = -math.pi + k * math.pi / 6 + sw
        ex, ey = tx + math.cos(ang) * s * 0.55, ty + math.sin(ang) * s * 0.3 + s * 0.12
        ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.06)
        ctx.move_to(tx, ty); ctx.curve_to(tx + math.cos(ang) * s * 0.3, ty - s * 0.12, ex, ey - s * 0.1, ex, ey); ctx.stroke()
    ctx.restore()

def tower(ctx, x, base, w, h, a=1.0, col=hexc("2A3D63"), lit=0.6, t=0.0, spire=False):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    if spire:
        ctx.move_to(x, base); ctx.line_to(x + w * 0.2, base - h * 0.75); ctx.line_to(x + w * 0.42, base - h); ctx.line_to(x + w * 0.5, base - h * 1.18)
        ctx.line_to(x + w * 0.58, base - h); ctx.line_to(x + w * 0.8, base - h * 0.75); ctx.line_to(x + w, base); ctx.close_path(); ctx.fill()
    else:
        rrect(ctx, x, base - h, w, h, 4); ctx.fill()
    rng_ = np.random.default_rng(int(x * 7 + h))
    for wy in range(int(base - h + 18), int(base - 10), 22):
        for wx in range(int(x + 8), int(x + w - 10), 16):
            if spire and abs(wx - (x + w / 2)) > w * 0.5 * (base - wy) / h * 0.9 + 4: continue
            if rng_.random() < lit:
                ctx.set_source_rgba(*AMBER2[:3], a * (0.5 + 0.4 * rng_.random())); ctx.rectangle(wx, wy, 6, 9); ctx.fill()

def taxi(ctx, cx, base, s, a=1.0, spin=0.0, col=hexc("F2C94C")):
    if a <= 0: return
    w, h = 2.4 * s, 0.6 * s
    ctx.save(); ctx.translate(cx, base)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.save(); ctx.scale(1, 0.16); ctx.arc(0, 0, w * 0.55, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h - s * 0.25, w, h, s * 0.18); ctx.fill()
    ctx.move_to(-w * 0.3, -h - s * 0.2); ctx.line_to(-w * 0.18, -h - s * 0.62); ctx.line_to(w * 0.2, -h - s * 0.62); ctx.line_to(w * 0.34, -h - s * 0.2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("9FC3F0")[:3], 0.85 * a)
    ctx.move_to(-w * 0.26, -h - s * 0.24); ctx.line_to(-w * 0.16, -h - s * 0.56); ctx.line_to(-w * 0.01, -h - s * 0.56); ctx.line_to(-w * 0.01, -h - s * 0.24); ctx.close_path(); ctx.fill()
    ctx.move_to(w * 0.03, -h - s * 0.24); ctx.line_to(w * 0.03, -h - s * 0.56); ctx.line_to(w * 0.18, -h - s * 0.56); ctx.line_to(w * 0.29, -h - s * 0.24); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); rrect(ctx, -s * 0.28, -h - s * 0.82, s * 0.56, s * 0.2, s * 0.05); ctx.fill()
    font(ctx, s * 0.15, "Black"); text(ctx, "TAXI", 0, -h - s * 0.67, A_(AMBER2, a), align="center")
    for wx in (-w * 0.3, w * 0.3):
        ctx.set_source_rgba(*INK[:3], a); ctx.arc(wx, -s * 0.22, s * 0.24, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(0.7, 0.72, 0.78, a); ctx.arc(wx, -s * 0.22, s * 0.1, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); ctx.set_line_width(2)
        ctx.move_to(wx, -s * 0.22); ctx.line_to(wx + math.cos(spin) * s * 0.1, -s * 0.22 + math.sin(spin) * s * 0.1); ctx.stroke()
    ctx.set_source_rgba(1, 0.95, 0.7, 0.9 * a); ctx.arc(w / 2 - s * 0.05, -h * 0.75, s * 0.07, 0, 6.283); ctx.fill()
    ctx.restore()

def cottage(ctx, cx, base, s, a=1.0, lit=0.0, col=hexc("E8D7B9"), roof=hexc("B5523B")):
    """a Kerala-style house with a sloping tiled roof"""
    if a <= 0: return
    w, h = 2.0 * s, 1.0 * s
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*roof[:3], a)
    ctx.move_to(cx - w * 0.62, base - h + s * 0.06); ctx.line_to(cx - w * 0.3, base - h - s * 0.62); ctx.line_to(cx + w * 0.3, base - h - s * 0.62)
    ctx.line_to(cx + w * 0.62, base - h + s * 0.06); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.15 * a); ctx.set_line_width(2)
    for k in range(1, 5):
        yy = base - h - s * 0.62 + k * s * 0.14; ctx.move_to(cx - w * (0.3 + k * 0.064), yy); ctx.line_to(cx + w * (0.3 + k * 0.064), yy)
    ctx.stroke()
    ctx.set_source_rgba(*hexc("6B4A2E")[:3], a); rrect(ctx, cx - s * 0.18, base - s * 0.62, s * 0.36, s * 0.62, 4); ctx.fill()
    for wx in (cx - w * 0.33, cx + w * 0.33):
        ctx.set_source_rgba(*mixc(hexc("3A4A66"), AMBER2, lit)[:3], a); ctx.rectangle(wx - s * 0.16, base - h * 0.72, s * 0.32, s * 0.3); ctx.fill()
        if lit > 0: glow(ctx, wx, base - h * 0.58, s * 0.5, AMBER, 0.3 * lit * a)

def person(ctx, x, base, s, col, a=1.0, wave=0.0, t=0.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.arc(x, base - s * 1.62, s * 0.2, 0, 6.283); ctx.fill()
    rrect(ctx, x - s * 0.24, base - s * 1.36, s * 0.48, s * 0.8, s * 0.14); ctx.fill()
    ctx.set_line_width(s * 0.13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(x - s * 0.1, base - s * 0.6); ctx.line_to(x - s * 0.12, base); ctx.move_to(x + s * 0.1, base - s * 0.6); ctx.line_to(x + s * 0.12, base); ctx.stroke()
    ang = -2.4 + 0.5 * math.sin(t * 8) * wave if wave > 0 else 0.3
    ctx.move_to(x + s * 0.2, base - s * 1.25); ctx.line_to(x + s * 0.2 + math.sin(ang + 1.57) * s * 0.55 * (1 if wave else 0.0) + (0 if wave else s * 0.08), base - s * 1.25 - (math.cos(ang + 1.57) * s * 0.55 if wave else -s * 0.55)); ctx.stroke()
    ctx.move_to(x - s * 0.2, base - s * 1.25); ctx.line_to(x - s * 0.28, base - s * 0.7); ctx.stroke()

# ---------- suitcase and belt ----------
def suitcase(ctx, cx, base, w, h, col, a=1.0, label=None, sub=None, rot=0.0, glow_=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base); ctx.rotate(rot)
    if glow_ > 0: glow(ctx, 0, -h / 2, max(w, h) * 0.9, AMBER, 0.35 * glow_ * a)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 6, -h + 8, w, h, min(w, h) * 0.12); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h, w, h, min(w, h) * 0.12); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); rrect(ctx, -w / 2 + 6, -h + 6, w - 12, h * 0.18, 6); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.22 * a); ctx.set_line_width(3)
    for k in (-1, 1):
        ctx.move_to(k * w * 0.28, -h + 8); ctx.line_to(k * w * 0.28, -8)
    ctx.stroke()
    hw = min(w * 0.4, 70); ctx.set_line_width(7); ctx.set_source_rgba(*mixc(col, INK, 0.5)[:3], a)
    ctx.move_to(-hw / 2, -h); ctx.line_to(-hw / 2, -h - 18); ctx.line_to(hw / 2, -h - 18); ctx.line_to(hw / 2, -h); ctx.stroke()
    if label:
        size = clamp(w * 0.2, 20, 46)
        font(ctx, size, "Black"); text(ctx, label, 0, -h / 2 + size * 0.15, A_(WHITE, a), align="center", shadow=a)
        if sub:
            font(ctx, size * 0.5, "Bold"); text(ctx, sub, 0, -h / 2 + size * 0.85, A_(WHITE, 0.85 * a), align="center")
    ctx.restore()

def belt(ctx, x0, x1, y, depth, t, a=1.0, speed=60):
    """a flat oval baggage belt seen from the front: top surface plus slats"""
    if a <= 0: return
    r = depth / 2
    ctx.set_source_rgba(*hexc("1A2641")[:3], a); rrect(ctx, x0 - r, y - r, x1 - x0 + 2 * r, depth, r); ctx.fill()
    ctx.set_source_rgba(*hexc("2B3A5C")[:3], a); rrect(ctx, x0 - r + 14, y - r + 12, x1 - x0 + 2 * r - 28, depth - 24, r - 12); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.07 * a); ctx.set_line_width(3)
    off = (t * speed) % 44
    for xx in np.arange(x0 - r + off, x1 + r, 44):
        ctx.move_to(xx, y - r + 14); ctx.line_to(xx - 10, y + r - 14)
    ctx.stroke()
    ctx.set_source_rgba(*hexc("0E1628")[:3], a); ctx.rectangle(x0 - r - 20, y + r - 2, x1 - x0 + 2 * r + 40, 36); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 0.5 * a); ctx.rectangle(x0 - r - 20, y + r - 2, x1 - x0 + 2 * r + 40, 4); ctx.fill()

# ---------- pillar post box ----------
def post_box(ctx, cx, base, w, h, fill, a=1.0, label="", pct="", t=0.0, glow_=0.0):
    """red pillar post box with a glass window that fills with letters"""
    if a <= 0: return
    red = hexc("C8323A")
    if glow_ > 0: glow(ctx, cx, base - h / 2, w * 1.4, AMBER, 0.3 * glow_ * a)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.save(); ctx.translate(cx, base); ctx.scale(1, 0.2); ctx.arc(0, 0, w * 0.7, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*mixc(red, INK, 0.25)[:3], a); rrect(ctx, cx - w * 0.6, base - 26, w * 1.2, 26, 6); ctx.fill()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *mixc(red, INK, 0.35)[:3], a); g.add_color_stop_rgba(0.35, *mixc(red, WHITE, 0.12)[:3], a); g.add_color_stop_rgba(1, *mixc(red, INK, 0.45)[:3], a)
    ctx.set_source(g); ctx.rectangle(cx - w / 2, base - h, w, h - 24); ctx.fill()
    ctx.save(); ctx.translate(cx, base - h); ctx.scale(1, 0.55); ctx.arc(0, 0, w * 0.56, math.pi, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*mixc(red, WHITE, 0.08)[:3], a); ctx.fill()
    ctx.set_source_rgba(*mixc(red, INK, 0.4)[:3], a); rrect(ctx, cx - w * 0.58, base - h - 6, w * 1.16, 16, 6); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); rrect(ctx, cx - w * 0.3, base - h + 30, w * 0.6, 12, 6); ctx.fill()
    # window
    wx, wy, ww, wh = cx - w * 0.34, base - h + 70, w * 0.68, h - 140
    ctx.set_source_rgba(0.04, 0.07, 0.14, 0.95 * a); rrect(ctx, wx, wy, ww, wh, 10); ctx.fill()
    fh = wh * clamp(fill)
    ctx.save(); rrect(ctx, wx, wy, ww, wh, 10); ctx.clip()
    rng_ = np.random.default_rng(int(cx))
    ny = int(fh / 12) + 1
    for k in range(ny):
        yy = wy + wh - (k + 1) * 12
        if yy < wy + wh - fh - 2: break
        for j in range(3):
            ctx.set_source_rgba(*mixc(hexc("F4EEDF"), AMBER2, rng_.random() * 0.4)[:3], a)
            ctx.save(); ctx.translate(wx + 8 + j * ww / 3 + rng_.random() * 6, yy); ctx.rotate((rng_.random() - 0.5) * 0.3); ctx.rectangle(0, 0, ww / 3 - 6, 10); ctx.fill(); ctx.restore()
    ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.2 * a); ctx.set_line_width(2); rrect(ctx, wx, wy, ww, wh, 10); ctx.stroke()
    if pct:
        font(ctx, 40, "Black"); text(ctx, pct, cx, base + 60, A_(WHITE, a), align="center", shadow=a)
    if label:
        font(ctx, 22, "Bold"); text(ctx, label, cx, base + 96, A_(MUTED, a), align="center", spacing=2)

# ---------- sand jar ----------
def jar(ctx, cx, base, w, h, frac, a=1.0, sand=hexc("E3B862"), pour=0.0, t=0.0, label=None, pct=None, hi=0.0):
    if a <= 0: return
    if hi > 0: glow(ctx, cx, base - h / 2, w * 1.3, AMBER, 0.28 * hi * a)
    nk = w * 0.32
    def outline():
        ctx.new_path()
        ctx.move_to(cx - nk, base - h); ctx.line_to(cx - nk, base - h + 26)
        ctx.curve_to(cx - w / 2, base - h + 40, cx - w / 2, base - h + 60, cx - w / 2, base - h + 90)
        ctx.line_to(cx - w / 2, base - 18); ctx.curve_to(cx - w / 2, base, cx - w / 2 + 18, base, cx - w / 2 + 30, base)
        ctx.line_to(cx + w / 2 - 30, base); ctx.curve_to(cx + w / 2 - 18, base, cx + w / 2, base, cx + w / 2, base - 18)
        ctx.line_to(cx + w / 2, base - h + 90); ctx.curve_to(cx + w / 2, base - h + 60, cx + w / 2, base - h + 40, cx + nk, base - h + 26)
        ctx.line_to(cx + nk, base - h); ctx.close_path()
    outline(); ctx.set_source_rgba(0.5, 0.7, 1.0, 0.07 * a); ctx.fill()
    inner_top = base - h + 90; inner_h = h - 90
    sh = inner_h * clamp(frac)
    ctx.save(); outline(); ctx.clip()
    if sh > 0.5:
        ys = base - sh
        ctx.move_to(cx - w / 2, base); ctx.line_to(cx - w / 2, ys + 3)
        for k in range(21):
            xx = cx - w / 2 + k * w / 20; ctx.line_to(xx, ys + 3 * math.sin(k * 1.3) - (6 * pour) * math.exp(-((xx - cx) / (w * 0.15)) ** 2))
        ctx.line_to(cx + w / 2, base); ctx.close_path()
        g = cairo.LinearGradient(0, ys, 0, base); g.add_color_stop_rgba(0, *mixc(sand, WHITE, 0.15)[:3], a); g.add_color_stop_rgba(1, *mixc(sand, INK, 0.25)[:3], a)
        ctx.set_source(g); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.12 * a); ctx.set_line_width(2)
        for k in range(1, int(sh / 26) + 1):
            yy = base - k * 26; ctx.move_to(cx - w / 2, yy); ctx.curve_to(cx - w / 6, yy - 4, cx + w / 6, yy + 4, cx + w / 2, yy)
        ctx.stroke()
    ctx.restore()
    if pour > 0:
        ys = base - sh
        rng_ = np.random.default_rng(int(t * 60) + int(cx))
        ctx.set_source_rgba(*sand[:3], a * pour); ctx.rectangle(cx - 3, base - h - 40, 6, max(0, ys - (base - h - 40))); ctx.fill()
        for _ in range(16):
            ctx.arc(cx + (rng_.random() - 0.5) * 14, base - h - 40 + rng_.random() * max(1, ys - (base - h - 40)), 1.8, 0, 6.283); ctx.fill()
    outline(); ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.16 * a); rrect(ctx, cx - w / 2 + 12, inner_top + 10, 10, inner_h - 40, 5); ctx.fill()
    ctx.set_source_rgba(*hexc("8B6A45")[:3], a); rrect(ctx, cx - nk - 6, base - h - 14, 2 * nk + 12, 18, 5); ctx.fill()
    if pct:
        font(ctx, 46, "Black"); text(ctx, pct, cx, base + 62, A_(AMBER2 if hi else WHITE, a), align="center", shadow=a)
    if label:
        font(ctx, 22, "Bold"); text(ctx, label, cx, base + 98, A_(MUTED, a), align="center", spacing=2)

# ---------- sea and boat ----------
def sea_y(x, t, amp=14, rough=0.0):
    return amp * (1 + 2.2 * rough) * (math.sin(x * 0.006 + t * 1.6) * 0.6 + math.sin(x * 0.013 - t * 2.3) * 0.4)

def sea(ctx, y0, t, a=1.0, rough=0.0, col=hexc("123A66")):
    for layer in range(3):
        yy = y0 + layer * 50
        ctx.move_to(0, H)
        for x in range(0, W + 40, 40): ctx.line_to(x, yy + sea_y(x + layer * 200, t + layer, 12 + 6 * layer, rough))
        ctx.line_to(W, H); ctx.close_path()
        ctx.set_source_rgba(*mixc(col, NAVY0, layer * 0.3)[:3], (0.85 + 0.05 * layer) * a); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, (0.18 + 0.3 * rough) * a); ctx.set_line_width(2)
    for x in range(0, W, 40):
        yy = y0 + sea_y(x, t, 12, rough)
        if math.sin(x * 0.05 + t * 3) > 0.6 - 0.5 * rough: ctx.move_to(x, yy); ctx.line_to(x + 18, yy - 2)
    ctx.stroke()

def boat(ctx, cx, wl, s, tilt, a=1.0, ballast=1.0, label="MONEY FROM ABROAD", hull=True):
    """a small boat with a heavy weight hanging below its keel (ballast)"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, wl); ctx.rotate(tilt)
    if ballast > 0:
        ctx.set_source_rgba(0.75, 0.78, 0.85, a * ballast); ctx.set_line_width(5); ctx.move_to(0, s * 0.3); ctx.line_to(0, s * 0.3 + s * 0.55 * ballast); ctx.stroke()
        bw = s * 1.3; by = s * 0.3 + s * 0.55 * ballast
        ctx.set_source_rgba(*AMBER[:3], a * ballast); rrect(ctx, -bw / 2, by, bw, s * 0.4, 12); ctx.fill()
        if label:
            font(ctx, s * 0.14, "Black"); text(ctx, label, 0, by + s * 0.25, A_(INK, a * ballast), align="center")
    if not hull:
        ctx.restore(); return
    ctx.move_to(-s * 1.1, -s * 0.05); ctx.line_to(s * 1.15, -s * 0.05); ctx.curve_to(s * 0.95, s * 0.32, s * 0.6, s * 0.36, 0, s * 0.36)
    ctx.curve_to(-s * 0.6, s * 0.36, -s * 0.9, s * 0.3, -s * 1.1, -s * 0.05); ctx.close_path()
    ctx.set_source_rgba(*hexc("E8EDF5")[:3], a); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(-s * 1.0, s * 0.03, s * 2.06, s * 0.07); ctx.fill()
    ctx.set_source_rgba(*hexc("5B6E8F")[:3], a); rrect(ctx, -s * 0.4, -s * 0.42, s * 0.8, s * 0.37, 8); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], 0.8 * a)
    for k in range(3): ctx.rectangle(-s * 0.32 + k * s * 0.24, -s * 0.34, s * 0.14, s * 0.12)
    ctx.fill()
    ctx.set_source_rgba(0.85, 0.88, 0.94, a); ctx.set_line_width(4); ctx.move_to(s * 0.1, -s * 0.42); ctx.line_to(s * 0.1, -s * 0.85); ctx.stroke()
    ctx.set_source_rgba(*IND_[:3], a); ctx.move_to(s * 0.1, -s * 0.85); ctx.line_to(s * 0.36, -s * 0.78); ctx.line_to(s * 0.1, -s * 0.7); ctx.close_path(); ctx.fill()
    ctx.restore()
IND_ = hexc("FF9933")

# ---------- bridge ----------
def bridge_deck(ctx, x0, x1, y, th, a=1.0, col=hexc("4A5F86")):
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(x0, y, x1 - x0, th); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.rectangle(x0, y, x1 - x0, 4); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], 0.5 * a); ctx.set_dash([24, 20]); ctx.set_line_width(3); ctx.move_to(x0, y + th / 2); ctx.line_to(x1, y + th / 2); ctx.stroke(); ctx.set_dash([])

def pillar(ctx, x, top, w, bottom, a=1.0, col=hexc("34496F")):
    ctx.set_source_rgba(*col[:3], a); ctx.move_to(x - w / 2, top); ctx.line_to(x + w / 2, top); ctx.line_to(x + w * 0.7, bottom); ctx.line_to(x - w * 0.7, bottom); ctx.close_path(); ctx.fill()

def block(ctx, x, y, w, h, col, a=1.0, label=None, sub=None, size=30):
    if a <= 0: return
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, x + 5, y + 7, w, h, 8); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, w, h, 8); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.16 * a); rrect(ctx, x + 4, y + 4, w - 8, h * 0.25, 6); ctx.fill()
    if label:
        font(ctx, size, "Black"); text(ctx, label, x + w / 2, y + h / 2 + (size * 0.1 if sub else size * 0.36), A_(INK, a), align="center")
        if sub: font(ctx, size * 0.6, "Bold"); text(ctx, sub, x + w / 2, y + h / 2 + size * 0.85, A_(INK, 0.85 * a), align="center")

# ---------- scissors and money strip ----------
def money_strip(ctx, x, y, w, h, a=1.0, label="$200", cut=0.0, cut_off=0.0, gap=0.0):
    """a long green note. cut: fraction of width at the right that is snipped off; cut_off: how far it has fallen"""
    if a <= 0: return
    keep = w * (1 - cut)
    def note_rect(x0, ww, alpha, dy=0, rot=0.0):
        ctx.save(); ctx.translate(x0 + ww / 2, y + h / 2 + dy); ctx.rotate(rot)
        ctx.set_source_rgba(*hexc("2E8B57")[:3], alpha); rrect(ctx, -ww / 2, -h / 2, ww, h, 8); ctx.fill()
        ctx.set_source_rgba(*hexc("9BE3B5")[:3], 0.5 * alpha); ctx.set_line_width(3); rrect(ctx, -ww / 2 + 10, -h / 2 + 10, ww - 20, h - 20, 6); ctx.stroke()
        ctx.restore()
    note_rect(x, keep, a)
    font(ctx, h * 0.42, "Black"); text(ctx, label, x + 40, y + h * 0.64, A_(WHITE, a))
    if cut > 0:
        note_rect(x + keep + gap, w - keep, a * (1 - 0.6 * cut_off), dy=cut_off * 260, rot=cut_off * 0.5)

def scissors(ctx, cx, cy, s, open_, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    for sgn in (-1, 1):
        ctx.save(); ctx.rotate(sgn * open_ * 0.35)
        ctx.set_source_rgba(0.82, 0.86, 0.92, a)
        ctx.move_to(0, sgn * 4); ctx.line_to(s * 1.1, sgn * s * 0.02); ctx.line_to(s * 1.1, sgn * s * 0.06); ctx.line_to(0, sgn * s * 0.12); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(s * 0.08)
        ctx.arc(-s * 0.42, sgn * s * 0.2, s * 0.2, 0, 6.283); ctx.stroke()
        ctx.move_to(0, sgn * 6); ctx.line_to(-s * 0.26, sgn * s * 0.12); ctx.stroke()
        ctx.restore()
    ctx.set_source_rgba(0.5, 0.55, 0.62, a); ctx.arc(0, 0, s * 0.05, 0, 6.283); ctx.fill()
    ctx.restore()

# ---------- globe flight arcs ----------
def slerp_pts(lon0, lat0, lon1, lat1, n=50):
    a = np.radians([lon0, lat0]); b = np.radians([lon1, lat1])
    def v(lon, lat): return np.array([math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)])
    p, q = v(*a), v(*b); om = math.acos(clamp(float(p @ q), -1, 1))
    out = []
    for k in range(n + 1):
        u = k / n
        if om < 1e-6: r = p
        else: r = (math.sin((1 - u) * om) * p + math.sin(u * om) * q) / math.sin(om)
        out.append((math.degrees(math.atan2(r[1], r[0])), math.degrees(math.asin(clamp(r[2], -1, 1)))))
    return out

def flight_arc(ctx, cx, cy, R, lon0d, lat0d, src, dst, p, a=1.0, col=AMBER, lift=0.12, lw=3.0, head=True, t=0.0):
    """great-circle path from src to dst drawn up to p, lifted off the surface; returns head position"""
    if p <= 0 or a <= 0: return None
    pts = slerp_pts(src[0], src[1], dst[0], dst[1])
    n = len(pts) - 1; m = p * n
    xy = []
    for k, (lo, la) in enumerate(pts):
        if k > m + 1: break
        u = k / n; hgt = 1 + lift * math.sin(math.pi * u)
        x, y, c = globe_point(cx, cy, R, lo, la, lon0d, lat0d)
        xy.append((cx + (x - cx) * hgt, cy + (y - cy) * hgt, c))
    if len(xy) < 2: return None
    # trim last point to fractional position
    f = m - int(m)
    if int(m) + 1 < len(xy):
        (x0, y0, c0), (x1, y1, c1) = xy[int(m)], xy[int(m) + 1]
        xy = xy[: int(m) + 1] + [(mix(x0, x1, f), mix(y0, y1, f), mix(c0, c1, f))]
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (x0, y0, c0), (x1, y1, c1) in zip(xy, xy[1:]):
        vis = 1.0 if min(c0, c1) > -0.05 else 0.25
        ctx.set_source_rgba(*col[:3], 0.85 * a * vis); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    hx, hy, hc = xy[-1]
    if head and p < 1:
        glow(ctx, hx, hy, 26, col, 0.6 * a)
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(hx, hy, 4.5, 0, 6.283); ctx.fill()
    return hx, hy, hc

def door_split(ctx, old, new, p, bg):
    """eighth transition kind: the old frame splits into two doors that slide apart; light spills through the gap"""
    q = eio(p); off = q * (W / 2 + 60)
    bg(ctx); ctx.set_source(new); ctx.paint_with_alpha(clamp(p * 2.5))
    g = cairo.LinearGradient(W / 2 - off, 0, W / 2 + off, 0)
    g.add_color_stop_rgba(0, *AMBER[:3], 0); g.add_color_stop_rgba(0.5, *AMBER2[:3], 0.35 * math.sin(math.pi * p)); g.add_color_stop_rgba(1, *AMBER[:3], 0)
    ctx.set_source(g); ctx.rectangle(W / 2 - off, 0, 2 * off, H); ctx.fill()
    for sgn in (-1, 1):
        ctx.save()
        if sgn < 0: ctx.rectangle(0, 0, W / 2, H)
        else: ctx.rectangle(W / 2, 0, W / 2, H)
        ctx.translate(sgn * off, 0); ctx.clip()
        ctx.set_source(old); ctx.paint()
        ctx.restore()
        ex = W / 2 + sgn * off
        ctx.set_source_rgba(*AMBER[:3], 0.9 * (1 - q)); ctx.rectangle(ex - (8 if sgn > 0 else 0), 0, 8, H); ctx.fill()
