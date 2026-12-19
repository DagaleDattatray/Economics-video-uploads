# video 20: the poverty line as a high-jump bar
import math, cairo
from common import *
from fx import *
from fx3 import *

MAT = hexc("2F6FD0"); MAT2 = hexc("1F4E9A"); POLE = hexc("D9DEE7"); BAR1 = hexc("F4F6FA"); BAR2 = hexc("E8584F")
GRASS = hexc("1C3A2E"); TRACK = hexc("B4563C"); KID = [hexc("DCE4F0"), hexc("FFCF6B"), hexc("8FD3C1"), hexc("F2A7A0"), hexc("A9C4F5")]

def SCs(ctx, sx, sy):
    ctx.scale(max(1e-4, sx), max(1e-4, sy))

def _rr(ctx, x, y, w, h, r):
    rrect(ctx, x, y, w, h, min(r, w / 2, h / 2))

# ------------------------------------------------------------------ high jump kit
def upright(ctx, x, base, h, a=1.0, marks=0, labels=None, lab_side=1):
    """one jump stand: pole of height h with tick marks"""
    if a <= 0: return
    ctx.set_source_rgba(*SLATE[:3], a); _rr(ctx, x - 34, base - 14, 68, 18, 6); ctx.fill()
    g = cairo.LinearGradient(x - 9, 0, x + 9, 0)
    g.add_color_stop_rgba(0, *mixc(POLE, INK, 0.25)[:3], a); g.add_color_stop_rgba(0.5, *POLE[:3], a); g.add_color_stop_rgba(1, *mixc(POLE, INK, 0.35)[:3], a)
    ctx.set_source(g); _rr(ctx, x - 9, base - h, 18, h, 6); ctx.fill()
    for k in range(1, marks + 1):
        y = base - h * k / (marks + 1)
        ctx.set_source_rgba(*INK[:3], 0.8 * a); ctx.rectangle(x - 9, y - 2, 18, 4); ctx.fill()
    if labels:
        font(ctx, 22, "Bold")
        for y, s in labels:
            text(ctx, s, x + 30 * lab_side, y + 8, A_(MUTED, a), align="left" if lab_side > 0 else "right", spacing=1)

def crossbar(ctx, x0, x1, y, a=1.0, rot=0.0, sag=0.0, glow=0.0, col2=BAR2):
    """striped bar resting on pegs; rot tips it (knocked)"""
    if a <= 0: return
    cx = (x0 + x1) / 2; L = x1 - x0
    ctx.save(); ctx.translate(cx, y); ctx.rotate(rot)
    if glow > 0:
        ctx.set_source_rgba(*AMBER[:3], 0.25 * glow * a); _rr(ctx, -L / 2 - 20, -22, L + 40, 44, 22); ctx.fill()
    n = 10
    for k in range(n):
        xa = -L / 2 + L * k / n; xb = -L / 2 + L * (k + 1) / n
        ya = sag * math.sin(math.pi * k / n); yb = sag * math.sin(math.pi * (k + 1) / n)
        ctx.set_source_rgba(*(BAR1 if k % 2 == 0 else col2)[:3], a)
        ctx.move_to(xa, ya - 8); ctx.line_to(xb, yb - 8); ctx.line_to(xb, yb + 8); ctx.line_to(xa, ya + 8); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(2); ctx.move_to(-L / 2, -5); ctx.line_to(L / 2, -5); ctx.stroke()
    ctx.restore()

def peg(ctx, x, y, side, a=1.0):
    ctx.set_source_rgba(*mixc(POLE, INK, 0.4)[:3], a); ctx.rectangle(x - (0 if side > 0 else 26), y + 6, 26, 8); ctx.fill()

def mat(ctx, cx, base, w, h=90, a=1.0, squash=0.0):
    if a <= 0: return
    hh = h * (1 - 0.25 * squash)
    ctx.set_source_rgba(*MAT2[:3], a); _rr(ctx, cx - w / 2, base - hh, w, hh, 18); ctx.fill()
    ctx.set_source_rgba(*MAT[:3], a); _rr(ctx, cx - w / 2, base - hh, w, hh * 0.55, 18); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.set_line_width(3)
    for k in range(1, 4):
        x = cx - w / 2 + w * k / 4; ctx.move_to(x, base - hh + 8); ctx.line_to(x, base - 8); ctx.stroke()

def jump_rig(ctx, cx, base, half, h, bar_y, a=1.0, rot=0.0, glow=0.0, marks=0, labels=None, matw=None):
    """two uprights, pegs at bar_y, bar, mat behind"""
    mat(ctx, cx, base, matw or (2 * half - 40), 80, a)
    upright(ctx, cx - half, base, h, a, marks, labels, -1)
    upright(ctx, cx + half, base, h, a, marks)
    peg(ctx, cx - half + 9, bar_y, 1, a); peg(ctx, cx + half - 9, bar_y, -1, a)
    crossbar(ctx, cx - half + 4, cx + half - 4, bar_y, a, rot=rot, glow=glow)

def kid_run(ctx, x, base, s, t, col, a=1.0, face=1):
    """running child pictogram (legs swing)"""
    if a <= 0: return
    ph = t * 9
    ctx.save(); ctx.translate(x, base)
    if face < 0: ctx.scale(-1, 1)
    ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); ctx.arc(0.18 * s, -1.78 * s, 0.25 * s, 0, 6.283); ctx.fill()
    ctx.save(); ctx.translate(0, -1.05 * s); ctx.rotate(0.18); _rr(ctx, -0.26 * s, -0.5 * s, 0.52 * s, 0.82 * s, 0.12 * s); ctx.fill(); ctx.restore()
    ctx.set_line_width(0.17 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sgn in (1, -1):
        sw = math.sin(ph) * sgn
        hx, hy = 0.0, -0.72 * s
        kx, ky = hx + 0.42 * s * sw, hy + 0.36 * s
        fx_, fy = kx + 0.16 * s * (1 if sw > 0 else -1) - 0.1 * s, -0.02 * s - max(0, sw) * 0.15 * s
        ctx.move_to(hx, hy); ctx.line_to(kx, ky); ctx.line_to(fx_, fy); ctx.stroke()
        ax = 0.4 * s * -sw
        ctx.move_to(0.05 * s, -1.42 * s); ctx.line_to(ax, -1.0 * s); ctx.stroke()
    ctx.restore()

def kid_fly(ctx, x, y, s, rot, col, a=1.0):
    """child arched over a bar, back down (Fosbury)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(0.3 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, 0.5 * s, 0.75 * s, math.pi * 1.15, math.pi * 1.85); ctx.stroke()
    ctx.new_path(); ctx.arc(-0.78 * s, 0.42 * s, 0.24 * s, 0, 6.283); ctx.fill()
    ctx.set_line_width(0.15 * s)
    ctx.move_to(0.6 * s, 0.05 * s); ctx.line_to(0.95 * s, 0.45 * s); ctx.line_to(1.25 * s, 0.6 * s); ctx.stroke()
    ctx.restore()

def jump_path(u, x0, x1, base, peak):
    """position along a jump: run-up, take-off, arc over the bar, land"""
    x = mix(x0, x1, u)
    y = base - 4 * peak * u * (1 - u)
    return x, y

# ------------------------------------------------------------------ spending line-up
def q_curve(pts, k):
    """piecewise-linear through (k, h) points"""
    for (k0, h0), (k1, h1) in zip(pts, pts[1:]):
        if k <= k1:
            return mix(h0, h1, (k - k0) / max(1e-6, k1 - k0))
    return pts[-1][1]

def lineup(ctx, x0, x1, base, hs, bar_h, a=1.0, p=1.0, scale=1.0, lit=1.0, col_lo=CORAL, col_hi=hexc("6FA8DC")):
    """100 thin columns (people lined up by daily spending); below the bar in col_lo"""
    n = len(hs); w = (x1 - x0) / n
    for k, h in enumerate(hs):
        q = clamp(p * n - k)
        if q <= 0: break
        hh = h * scale * q
        below = h < bar_h
        c = mixc(col_hi, col_lo, lit) if below else col_hi
        ctx.set_source_rgba(*c[:3], a)
        ctx.rectangle(x0 + k * w + 1.5, base - hh, w - 3, hh); ctx.fill()
        ctx.new_path(); ctx.arc(x0 + k * w + w / 2, base - hh - w * 0.55, w * 0.38, 0, 6.283); ctx.fill()

def count_below(hs, bar_h): return sum(1 for h in hs if h < bar_h)

# ------------------------------------------------------------------ misc objects
def sticks23(ctx, x0, x1, base, p, a=1.0, hi_p=0.0):
    """23 measuring sticks of different heights, sorted; the middle one turns amber"""
    hs = [70 + 9 * k + 18 * math.sin(k * 1.7) * 0.4 for k in range(23)]
    hs.sort()
    w = (x1 - x0) / 23
    for k, h in enumerate(hs):
        q = clamp(p * 23 - k)
        if q <= 0: break
        c = mixc(SLATE, AMBER, hi_p) if k == 11 else SLATE
        ctx.set_source_rgba(*c[:3], a * (1 - 0.5 * hi_p * (k != 11)))
        _rr(ctx, x0 + k * w + 6, base - h * 2.2 * q, w - 12, h * 2.2 * q, 6); ctx.fill()
    return x0 + 11.5 * w, base - hs[11] * 2.2

def price_tag(ctx, x, y, w, h, s, a=1.0, col=AMBER, tcol=INK, rot=0.0, size=34, money=True):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-w / 2 + h / 2, -h / 2); ctx.line_to(w / 2, -h / 2); ctx.line_to(w / 2, h / 2); ctx.line_to(-w / 2 + h / 2, h / 2); ctx.line_to(-w / 2, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.7 * a); ctx.new_path(); ctx.arc(-w / 2 + h * 0.45, 0, h * 0.1, 0, 6.283); ctx.fill()
    font(ctx, size, "Black"); (rtext if money else text)(ctx, s, h * 0.25, size * 0.36, A_(tcol, a), align="center")
    ctx.restore()

def scissors(ctx, x, y, s, a=1.0, col=WHITE, open_=0.3):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(0.1 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (1, -1):
        ctx.save(); ctx.rotate(sg * open_)
        ctx.move_to(0, 0); ctx.line_to(0.9 * s, 0); ctx.stroke()
        ctx.new_path(); ctx.arc(-0.35 * s, 0.18 * s * sg, 0.17 * s, 0, 6.283); ctx.stroke()
        ctx.restore()
    ctx.restore()

def plate(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("E9EDF3")[:3], a)
    ctx.save(); ctx.translate(x, y); SCs(ctx, 1, 0.45); ctx.new_path(); ctx.arc(0, 0, s, 0, 6.283); ctx.restore(); ctx.fill()
    for k, c in enumerate((hexc("F2C14E"), hexc("7BC67E"), hexc("E8584F"))):
        ctx.set_source_rgba(*c[:3], a)
        ctx.save(); ctx.translate(x - 0.4 * s + k * 0.4 * s, y - 0.06 * s); SCs(ctx, 1, 0.55); ctx.new_path(); ctx.arc(0, 0, 0.26 * s, 0, 6.283); ctx.restore(); ctx.fill()

def home(ctx, cx, base, s, a=1.0, col=hexc("C9D3E0"), roof=CORAL, lit=0.0):
    """small house, door and window"""
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(cx - s, base - 1.3 * s, 2 * s, 1.3 * s); ctx.fill()
    ctx.set_source_rgba(*roof[:3], a); ctx.move_to(cx - 1.2 * s, base - 1.25 * s); ctx.line_to(cx, base - 2.2 * s); ctx.line_to(cx + 1.2 * s, base - 1.25 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("6B4A33")[:3], a); ctx.rectangle(cx - 0.25 * s, base - 0.75 * s, 0.5 * s, 0.75 * s); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("2A3D5E"), AMBER2, lit)[:3], a); ctx.rectangle(cx + 0.4 * s, base - 1.0 * s, 0.4 * s, 0.35 * s); ctx.fill()
    ctx.rectangle(cx - 0.8 * s, base - 1.0 * s, 0.4 * s, 0.35 * s); ctx.fill()

def coin_stack(ctx, cx, base, n, r, a=1.0, col=AMBER, frac=1.0):
    for k in range(int(n * frac + 0.999)):
        y = base - 4 - k * (r * 0.42)
        ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a)
        ctx.save(); ctx.translate(cx, y + 3); SCs(ctx, 1, 0.32); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); ctx.fill()
        ctx.set_source_rgba(*col[:3], a)
        ctx.save(); ctx.translate(cx, y); SCs(ctx, 1, 0.32); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); ctx.fill()

def plank(ctx, x0, x1, y, a=1.0, crack=0.0, t=0.0):
    """thin wooden plank; crack 0..1 splits it in the middle and drops the halves"""
    if a <= 0: return
    cx = (x0 + x1) / 2
    for side in (-1, 1):
        ctx.save()
        px = cx; ctx.translate(px, y + 120 * crack * crack); ctx.rotate(side * 0.5 * crack)
        xa, xb = (x0 - px, 0) if side < 0 else (0, x1 - px)
        ctx.set_source_rgba(*hexc("A0703F")[:3], a); ctx.rectangle(xa, -10, xb - xa, 20); ctx.fill()
        ctx.set_source_rgba(*hexc("6B4A2A")[:3], a); ctx.set_line_width(2)
        for k in range(3): ctx.move_to(xa + 10, -5 + k * 5); ctx.line_to(xb - 10, -5 + k * 5)
        ctx.stroke(); ctx.restore()
    if 0 < crack < 0.3:
        ctx.set_source_rgba(1, 1, 1, a * (1 - crack / 0.3)); ctx.set_line_width(3)
        ctx.move_to(cx, y - 14); ctx.line_to(cx - 8, y - 2); ctx.line_to(cx + 6, y + 4); ctx.line_to(cx - 4, y + 14); ctx.stroke()

def need_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """simple line icons: water, toilet, school, health, power, cooking"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(0.09 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == "water":
        ctx.move_to(0, -0.45 * s); ctx.curve_to(0.35 * s, -0.05 * s, 0.32 * s, 0.4 * s, 0, 0.4 * s); ctx.curve_to(-0.32 * s, 0.4 * s, -0.35 * s, -0.05 * s, 0, -0.45 * s); ctx.fill()
    elif kind == "toilet":
        _rr(ctx, -0.3 * s, -0.45 * s, 0.25 * s, 0.4 * s, 0.05 * s); ctx.stroke()
        ctx.move_to(-0.35 * s, -0.02 * s); ctx.line_to(0.38 * s, -0.02 * s); ctx.curve_to(0.38 * s, 0.3 * s, 0.1 * s, 0.38 * s, -0.05 * s, 0.38 * s); ctx.line_to(-0.2 * s, 0.38 * s); ctx.close_path(); ctx.stroke()
    elif kind == "school":
        ctx.move_to(-0.42 * s, -0.25 * s); ctx.line_to(0.42 * s, -0.25 * s); ctx.line_to(0.42 * s, 0.35 * s); ctx.line_to(-0.42 * s, 0.35 * s); ctx.close_path(); ctx.stroke()
        ctx.move_to(0, -0.25 * s); ctx.line_to(0, 0.35 * s); ctx.stroke()
        ctx.move_to(-0.3 * s, -0.08 * s); ctx.line_to(-0.1 * s, -0.08 * s); ctx.move_to(0.1 * s, -0.08 * s); ctx.line_to(0.3 * s, -0.08 * s); ctx.stroke()
    elif kind == "health":
        ctx.rectangle(-0.12 * s, -0.4 * s, 0.24 * s, 0.8 * s); ctx.rectangle(-0.4 * s, -0.12 * s, 0.8 * s, 0.24 * s); ctx.fill()
    elif kind == "power":
        ctx.move_to(0.08 * s, -0.48 * s); ctx.line_to(-0.25 * s, 0.05 * s); ctx.line_to(0.02 * s, 0.05 * s); ctx.line_to(-0.08 * s, 0.48 * s); ctx.line_to(0.26 * s, -0.08 * s); ctx.line_to(0, -0.08 * s); ctx.close_path(); ctx.fill()
    elif kind == "cooking":
        ctx.new_path(); ctx.arc(0, 0.05 * s, 0.32 * s, 0, math.pi); ctx.close_path(); ctx.fill()
        for k in (-1, 0, 1):
            ctx.move_to(k * 0.15 * s, -0.12 * s); ctx.curve_to(k * 0.15 * s + 0.08 * s, -0.22 * s, k * 0.15 * s - 0.08 * s, -0.3 * s, k * 0.15 * s, -0.42 * s)
        ctx.stroke()
    elif kind == "job":
        _rr(ctx, -0.4 * s, -0.2 * s, 0.8 * s, 0.55 * s, 0.06 * s); ctx.fill()
        ctx.move_to(-0.15 * s, -0.2 * s); ctx.line_to(-0.15 * s, -0.35 * s); ctx.line_to(0.15 * s, -0.35 * s); ctx.line_to(0.15 * s, -0.2 * s); ctx.stroke()
    elif kind == "harvest":
        for k in (-1, 0, 1):
            ctx.move_to(k * 0.2 * s, 0.45 * s); ctx.line_to(k * 0.2 * s, -0.1 * s); ctx.stroke()
            for j in range(3):
                yy = -0.15 * s - j * 0.12 * s
                ctx.new_path(); ctx.save(); ctx.translate(k * 0.2 * s, yy); SCs(ctx, 0.45, 1); ctx.arc(0, 0, 0.1 * s, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ transition: the bar is raised
def highbar_cover(ctx, old, new, p):
    """a high-jump bar sweeps up the screen; below it the new scene, above it the old"""
    q = eio(clamp(p))
    y = mix(H + 40, -40, q)
    ctx.set_source(old); ctx.paint()
    ctx.save(); ctx.rectangle(0, y, W, H - y + 50); ctx.clip(); ctx.set_source(new); ctx.paint(); ctx.restore()
    # soft shadow under the bar
    g = cairo.LinearGradient(0, y, 0, y + 120)
    g.add_color_stop_rgba(0, 0.02, 0.04, 0.09, 0.5); g.add_color_stop_rgba(1, 0.02, 0.04, 0.09, 0)
    ctx.set_source(g); ctx.rectangle(0, y, W, 120); ctx.fill()
    for x in (60, W - 60):
        ctx.set_source_rgba(*POLE[:3], 1); _rr(ctx, x - 12, -20, 24, H + 40, 8); ctx.fill()
        ctx.set_source_rgba(*mixc(POLE, INK, 0.4)[:3], 1); ctx.rectangle(x - 30 if x > W / 2 else x + 12, y + 8, 18, 10); ctx.fill()
    ctx.save(); ctx.translate(0, 0); crossbar(ctx, 60, W - 60, y, 1.0, sag=6 * math.sin(math.pi * q)); ctx.restore()
    if 0.88 < p < 1.0:
        ctx.set_source_rgba(1, 1, 1, 0.18 * (1 - (p - 0.88) / 0.12)); ctx.paint()
