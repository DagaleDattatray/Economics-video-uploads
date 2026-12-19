"""objects for video 29 (who pays for health care): a blister strip of 100 pills coloured by payer,
a chemist shop, a clinic desk, a hospital, a health card, a wallet, a heavy load lifted by one or many,
small medical icons, and the blister transition (pills pop out of a foil sheet to reveal the next scene)"""
import math, random, cairo
from common import *
from fx import rtext

ORANGE = hexc("F28C38"); ORANGE2 = hexc("FFB36B")
GOVB = hexc("5B8DEF"); GOVB2 = hexc("9DB9F5")
INSG = hexc("4FC284"); INSG2 = hexc("8EE0B1")
OTHG = hexc("8A9BB8")
FOIL = hexc("C9D3E0"); FOIL2 = hexc("8F9BB0")
PAYCOL = {"pocket": ORANGE, "govt": GOVB, "ins": INSG, "other": OTHG}

def _sc(ctx, s):
    s = s if abs(s) > 1e-3 else 1e-3
    ctx.scale(s, s)

def capsule_path(ctx, cx, cy, w, h, ang=0.0):
    r = h / 2
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    ctx.new_sub_path()
    ctx.arc(-w / 2 + r, 0, r, math.pi / 2, 3 * math.pi / 2)
    ctx.arc(w / 2 - r, 0, r, -math.pi / 2, math.pi / 2)
    ctx.close_path(); ctx.restore()

def pill(ctx, cx, cy, w, h, col, a=1.0, ang=0.0):
    """two-tone capsule with a highlight"""
    if a <= 0 or w <= 1: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    capsule_path(ctx, 0, 0, w, h)
    ctx.save(); ctx.clip()
    c2 = mixc(col, WHITE, 0.45)
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(-w / 2, -h, w / 2 + 1, 2 * h); ctx.fill()
    ctx.set_source_rgba(*c2[:3], a); ctx.rectangle(0, -h, w / 2, 2 * h); ctx.fill()
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.45 * a); g.add_color_stop_rgba(0.35, 1, 1, 1, 0.0); g.add_color_stop_rgba(1, 0, 0, 0, 0.25 * a)
    ctx.set_source(g); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.set_line_width(1.2); capsule_path(ctx, 0, 0, w, h); ctx.stroke()
    ctx.restore()

def strip_index(k, rows=5):
    """pill k (0..99) -> (col, row); filled column by column so colours read left to right"""
    return k // rows, k % rows

def strip_colors(counts):
    """counts: list of (kind, n) in order; returns a list of 100 colours"""
    out = []
    for kind, n in counts:
        out += [PAYCOL[kind]] * int(n)
    while len(out) < 100: out.append(OTHG)
    return out[:100]

def pill_strip(ctx, x, y, cell, cols_list, a=1.0, show=1.0, popped=None, glow_k=None, glow_a=0.0, rows=5, ncol=20, card=True, sheen=0.0, hi=None, hi_a=0.0):
    """foil blister card with rows x ncol pills. x, y = top-left of the pill grid. show: 0..1 pills appear left to right.
    cols_list: 100 colours (None = empty dome). popped: set of indices popped out (empty torn domes).
    hi: set of indices to highlight with a white ring."""
    if a <= 0: return
    pad = cell * 0.35
    w = ncol * cell + 2 * pad; h = rows * cell + 2 * pad
    if card:
        ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, x - pad + 10, y - pad + 16, w, h, 18); ctx.fill()
        g = cairo.LinearGradient(x, y - pad, x + w, y + h)
        g.add_color_stop_rgba(0, *FOIL[:3], a); g.add_color_stop_rgba(0.5, *mixc(FOIL, WHITE, 0.4)[:3], a); g.add_color_stop_rgba(1, *FOIL2[:3], a)
        ctx.set_source(g); rrect(ctx, x - pad, y - pad, w, h, 18); ctx.fill()
        # perforations every 5 columns
        ctx.set_source_rgba(*FOIL2[:3], 0.8 * a); ctx.set_line_width(2); ctx.set_dash([6, 6])
        for c in range(5, ncol, 5):
            xx = x + c * cell; ctx.move_to(xx, y - pad + 6); ctx.line_to(xx, y + rows * cell + pad - 6); ctx.stroke()
        ctx.set_dash([])
        if sheen > 0:
            sx = x - pad + (w + 400) * sheen - 200
            sg = cairo.LinearGradient(sx - 160, 0, sx + 160, 0)
            sg.add_color_stop_rgba(0, 1, 1, 1, 0); sg.add_color_stop_rgba(0.5, 1, 1, 1, 0.35 * a); sg.add_color_stop_rgba(1, 1, 1, 1, 0)
            ctx.save(); rrect(ctx, x - pad, y - pad, w, h, 18); ctx.clip(); ctx.set_source(sg); ctx.paint(); ctx.restore()
    pw, ph = cell * 0.8, cell * 0.44
    for k in range(rows * ncol):
        c, r = strip_index(k, rows)
        cx = x + c * cell + cell / 2; cy = y + r * cell + cell / 2
        q = clamp((show * (ncol + 4) - c) / 4) if show < 1 else 1.0
        # dome
        ctx.set_source_rgba(1, 1, 1, 0.20 * a); capsule_path(ctx, cx, cy, pw + 10, ph + 10); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.set_line_width(1.5); capsule_path(ctx, cx, cy, pw + 10, ph + 10); ctx.stroke()
        if popped and k in popped:
            ctx.set_source_rgba(*FOIL2[:3], 0.9 * a); capsule_path(ctx, cx, cy, pw, ph); ctx.fill()
            ctx.set_source_rgba(0.2, 0.25, 0.32, 0.7 * a); ctx.set_line_width(2)
            ctx.move_to(cx - pw * 0.3, cy - ph * 0.2); ctx.line_to(cx - pw * 0.05, cy + ph * 0.15); ctx.line_to(cx + pw * 0.25, cy - ph * 0.1); ctx.stroke()
            continue
        col = cols_list[k] if cols_list else None
        if col is None or q <= 0: continue
        s = eback(clamp(q)) if q < 1 else 1.0
        pill(ctx, cx, cy, pw * s, ph * s, col, a)
        if glow_k is not None and k in glow_k and glow_a > 0:
            ctx.set_source_rgba(*col[:3], 0.35 * glow_a); capsule_path(ctx, cx, cy, pw + 18, ph + 18); ctx.fill()
        if hi is not None and k in hi and hi_a > 0:
            ctx.set_source_rgba(1, 1, 1, 0.9 * hi_a); ctx.set_line_width(3); capsule_path(ctx, cx, cy, pw + 12, ph + 12); ctx.stroke()

def strip_size(cell, rows=5, ncol=20):
    pad = cell * 0.35
    return ncol * cell + 2 * pad, rows * cell + 2 * pad

def mix_lists(c0, c1, p, rows=5, spread=0.5):
    """change pill colours from list c0 to list c1, sweeping left to right"""
    out = []
    for k in range(100):
        c, _ = strip_index(k, rows)
        q = clamp((p * (1 + spread) - c / 20 * spread) / 1.0)
        q = clamp((p - (c / 20) * spread) / (1 - spread)) if spread < 1 else p
        out.append(mixc(c0[k], c1[k], eio(q)) if c0[k] is not None and c1[k] is not None else (c1[k] if q > 0.5 else c0[k]))
    return out

# ------------------------------------------------------------------ places
def hospital(ctx, cx, base, s, a=1.0, lit=0.6):
    """a hospital block with a red cross sign; s = height in px"""
    if a <= 0 or s <= 2: return
    w = s * 1.25; h = s * 0.78
    ctx.save()
    ctx.set_source_rgba(*hexc("E9EEF5")[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("C9D3E0")[:3], a); ctx.rectangle(cx - w / 2, base - h, w, h * 0.08); ctx.fill()
    tw = w * 0.4; th = s * 0.3
    ctx.set_source_rgba(*hexc("F4F6FA")[:3], a); rrect(ctx, cx - tw / 2, base - h - th, tw, th + 4, 6); ctx.fill()
    cr = th * 0.36
    ctx.set_source_rgba(*hexc("E0475B")[:3], a)
    ctx.rectangle(cx - cr * 0.33, base - h - th / 2 - cr, cr * 0.66, cr * 2); ctx.fill()
    ctx.rectangle(cx - cr, base - h - th / 2 - cr * 0.33, cr * 2, cr * 0.66); ctx.fill()
    wcol = mixc(hexc("3D5A88"), hexc("FFE2A8"), lit)
    for r in range(3):
        for c in range(6):
            if c in (2, 3) and r == 2: continue
            ctx.set_source_rgba(*wcol[:3], a); rrect(ctx, cx - w / 2 + w * 0.07 + c * w * 0.145, base - h + h * 0.18 + r * h * 0.26, w * 0.09, h * 0.15, 3); ctx.fill()
    ctx.set_source_rgba(*hexc("3D5A88")[:3], a); rrect(ctx, cx - w * 0.08, base - h * 0.26, w * 0.16, h * 0.26, 4); ctx.fill()
    ctx.restore()

def chemist(ctx, cx, base, s, a=1.0, t=0.0):
    """a small chemist shop: green cross sign, shelves with boxes, a counter; s = height"""
    if a <= 0 or s <= 2: return
    w = s * 1.1; h = s
    ctx.set_source_rgba(*hexc("1C2B47")[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 8); ctx.fill()
    # sign
    ctx.set_source_rgba(*hexc("0E3B2A")[:3], a); rrect(ctx, cx - w / 2 - 10, base - h - s * 0.02, w + 20, s * 0.18, 8); ctx.fill()
    cs = s * 0.055; gx = cx - w / 2 + s * 0.12; gy = base - h + s * 0.07
    pulse = 0.75 + 0.25 * math.sin(t * 5)
    ctx.set_source_rgba(*INSG[:3], a * pulse)
    ctx.rectangle(gx - cs / 3, gy - cs, cs * 2 / 3, cs * 2); ctx.fill(); ctx.rectangle(gx - cs, gy - cs / 3, cs * 2, cs * 2 / 3); ctx.fill()
    font(ctx, max(8, s * 0.09), "Black"); text(ctx, "CHEMIST", cx + s * 0.06, gy + s * 0.035, A_(WHITE, a), align="center", spacing=3)
    # shelves
    for r in range(3):
        yy = base - h + s * 0.3 + r * s * 0.16
        ctx.set_source_rgba(*hexc("6E4A2C")[:3], a); ctx.rectangle(cx - w * 0.42, yy, w * 0.84, s * 0.02); ctx.fill()
        for c in range(9):
            bc = (ORANGE, GOVB2, INSG2, hexc("F4F6FA"), CORAL)[(c + r * 2) % 5]
            bh = s * (0.07 + 0.03 * ((c * 7 + r) % 3))
            ctx.set_source_rgba(*bc[:3], 0.9 * a); ctx.rectangle(cx - w * 0.4 + c * w * 0.09, yy - bh, w * 0.07, bh); ctx.fill()
    # counter
    ctx.set_source_rgba(*hexc("D6DEE8")[:3], a); rrect(ctx, cx - w * 0.5, base - s * 0.22, w, s * 0.22, 4); ctx.fill()
    ctx.set_source_rgba(*hexc("8E9AAE")[:3], a); ctx.rectangle(cx - w * 0.5, base - s * 0.22, w, s * 0.025); ctx.fill()

def clinic(ctx, cx, base, s, a=1.0):
    """clinic desk with a doctor's stethoscope sign; s = height"""
    if a <= 0 or s <= 2: return
    w = s * 1.05
    ctx.set_source_rgba(*hexc("E9EEF5")[:3], a); rrect(ctx, cx - w / 2, base - s, w, s, 8); ctx.fill()
    ctx.set_source_rgba(*GOVB[:3], a); rrect(ctx, cx - w / 2 - 8, base - s - s * 0.02, w + 16, s * 0.17, 8); ctx.fill()
    font(ctx, max(8, s * 0.09), "Black"); text(ctx, "CLINIC", cx, base - s + s * 0.1, A_(WHITE, a), align="center", spacing=3)
    # door and window
    ctx.set_source_rgba(*hexc("3D5A88")[:3], a); rrect(ctx, cx - w * 0.35, base - s * 0.5, w * 0.22, s * 0.5, 4); ctx.fill()
    ctx.set_source_rgba(*hexc("FFE2A8")[:3], a); rrect(ctx, cx + w * 0.02, base - s * 0.62, w * 0.36, s * 0.26, 4); ctx.fill()
    stethoscope(ctx, cx + w * 0.2, base - s * 0.5, s * 0.22, a, col=hexc("3D5A88"))

def stethoscope(ctx, cx, cy, s, a=1.0, col=WHITE):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(1, s * 0.08)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(cx - s * 0.35, cy - s * 0.45); ctx.curve_to(cx - s * 0.4, cy + s * 0.1, cx + s * 0.4, cy + s * 0.1, cx + s * 0.35, cy - s * 0.45); ctx.stroke()
    ctx.move_to(cx, cy + s * 0.02); ctx.curve_to(cx, cy + s * 0.4, cx + s * 0.4, cy + s * 0.5, cx + s * 0.45, cy + s * 0.25); ctx.stroke()
    ctx.new_path(); ctx.arc(cx + s * 0.45, cy + s * 0.2, s * 0.12, 0, 6.283); ctx.fill()

def health_card(ctx, cx, cy, w, a=1.0, ang=0.0, title="HEALTH CARD", sub="COVER UP TO ₹5 LAKH"):
    """a green government health card with a cross emblem and a chip"""
    if a <= 0 or w <= 4: return
    h = w * 0.62
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, w * 0.05); ctx.fill()
    g = cairo.LinearGradient(-w / 2, -h / 2, w / 2, h / 2)
    g.add_color_stop_rgba(0, *hexc("1F8A5A")[:3], a); g.add_color_stop_rgba(1, *hexc("0F5A3B")[:3], a)
    ctx.set_source(g); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.05); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.new_path(); ctx.arc(w * 0.38, -h * 0.5, w * 0.4, 0, 6.283); ctx.fill()
    # emblem
    er = w * 0.09; ex, ey = -w * 0.34, -h * 0.22
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.new_path(); ctx.arc(ex, ey, er, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("1F8A5A")[:3], a)
    ctx.rectangle(ex - er * 0.2, ey - er * 0.6, er * 0.4, er * 1.2); ctx.fill(); ctx.rectangle(ex - er * 0.6, ey - er * 0.2, er * 1.2, er * 0.4); ctx.fill()
    font(ctx, max(6, w * 0.07), "Black"); text(ctx, title, -w * 0.2, -h * 0.19, A_(WHITE, a), spacing=2)
    # chip
    ctx.set_source_rgba(*AMBER2[:3], a); rrect(ctx, -w * 0.42, h * 0.0, w * 0.15, h * 0.17, 4); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a)
    for k in range(3): rrect(ctx, -w * 0.2, h * 0.02 + k * h * 0.07, w * (0.5 - 0.1 * k), h * 0.035, 3); ctx.fill()
    if sub:
        font(ctx, max(6, w * 0.06), "Black"); rtext(ctx, sub, -w * 0.42, h * 0.38, A_(AMBER2, a))
    ctx.restore()

def wallet(ctx, cx, cy, s, a=1.0, fill=1.0, open_=0.0):
    """brown wallet; fill 0..1 shows notes sticking out"""
    if a <= 0 or s <= 2: return
    w, h = s, s * 0.62
    if fill > 0:
        for k in range(4):
            if k / 4 >= fill: break
            ctx.set_source_rgba(*hexc("9BD3A6")[:3], a); ctx.save(); ctx.translate(cx - w * 0.3 + k * w * 0.12, cy - h * 0.45); ctx.rotate(-0.15 + k * 0.08)
            rrect(ctx, 0, -h * 0.35, w * 0.32, h * 0.6, 4); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(*hexc("7A4B2A")[:3], a); rrect(ctx, cx - w / 2, cy - h / 2, w, h, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*hexc("5C3820")[:3], a); rrect(ctx, cx - w / 2, cy - h / 2 - open_ * h * 0.2, w, h * 0.42, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.new_path(); ctx.arc(cx + w * 0.36, cy - h * 0.1, s * 0.04, 0, 6.283); ctx.fill()

def lifter(ctx, x, base, s, col, a=1.0, strain=0.0, arms_up=1.0):
    """a person lifting overhead; strain bends the knees and tilts the body"""
    if a <= 0 or s <= 1: return
    knee = strain * s * 0.25
    hy = base - 1.85 * s + knee
    ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); ctx.arc(x, hy, 0.25 * s, 0, 6.283); ctx.fill()
    rrect(ctx, x - 0.25 * s, hy + 0.32 * s, 0.5 * s, 0.75 * s, 0.18 * s); ctx.fill()
    ctx.set_line_width(0.16 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*col[:3], a)
    for sd in (-1, 1):
        ctx.move_to(x + sd * 0.12 * s, hy + 1.05 * s); ctx.line_to(x + sd * (0.2 + strain * 0.15) * s, base - 0.45 * s); ctx.line_to(x + sd * 0.16 * s, base); ctx.stroke()
        ax = x + sd * 0.3 * s; ay = hy + 0.45 * s
        ctx.move_to(x + sd * 0.2 * s, hy + 0.42 * s); ctx.line_to(ax + sd * 0.15 * s * (1 - arms_up), mix(ay + 0.3 * s, hy - 0.5 * s, arms_up)); ctx.stroke()
    return hy - 0.5 * s

def heavy_load(ctx, cx, cy, w, h, a=1.0, label="TREATMENT COST", tilt=0.0):
    """a heavy stone slab with a label"""
    if a <= 0 or w <= 2: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(tilt)
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2); g.add_color_stop_rgba(0, *hexc("8C93A3")[:3], a); g.add_color_stop_rgba(1, *hexc("4E5668")[:3], a)
    ctx.set_source(g); rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.2 * a); ctx.set_line_width(2)
    ctx.move_to(-w * 0.3, -h / 2); ctx.line_to(-w * 0.22, -h * 0.05); ctx.line_to(-w * 0.28, h / 2); ctx.stroke()
    ctx.move_to(w * 0.25, -h / 2); ctx.line_to(w * 0.3, h * 0.1); ctx.stroke()
    if label:
        font(ctx, max(8, h * 0.3), "Black"); text(ctx, label, 0, h * 0.11, A_(WHITE, a), align="center", spacing=2)
    ctx.restore()

def thermometer(ctx, cx, cy, s, a=1.0, level=0.8, ang=0.5):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); rrect(ctx, -s * 0.08, -s * 0.5, s * 0.16, s * 0.85, s * 0.08); ctx.fill()
    ctx.new_path(); ctx.arc(0, s * 0.38, s * 0.14, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.new_path(); ctx.arc(0, s * 0.38, s * 0.09, 0, 6.283); ctx.fill()
    ctx.rectangle(-s * 0.035, s * 0.35 - s * 0.75 * level, s * 0.07, s * 0.75 * level); ctx.fill()
    ctx.restore()

def test_tube(ctx, cx, cy, s, a=1.0, ang=-0.2):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); rrect(ctx, -s * 0.12, -s * 0.5, s * 0.24, s, s * 0.12); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], 0.95 * a); rrect(ctx, -s * 0.12, -s * 0.05, s * 0.24, s * 0.55, s * 0.12); ctx.fill()
    ctx.set_source_rgba(*GOVB[:3], a); rrect(ctx, -s * 0.15, -s * 0.58, s * 0.3, s * 0.14, 4); ctx.fill()
    ctx.restore()

def med_bottle(ctx, cx, base, s, a=1.0, col=ORANGE):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], 0.9 * a); rrect(ctx, cx - s * 0.3, base - s * 0.8, s * 0.6, s * 0.8, s * 0.1); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); rrect(ctx, cx - s * 0.33, base - s, s * 0.66, s * 0.22, s * 0.05); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.85 * a); rrect(ctx, cx - s * 0.24, base - s * 0.55, s * 0.48, s * 0.3, 3); ctx.fill()

def calendar_month(ctx, cx, cy, s, a=1.0, done=0.0):
    """a small month page; done crosses off days"""
    if a <= 0: return
    ctx.set_source_rgba(1, 1, 1, 0.95 * a); rrect(ctx, cx - s / 2, cy - s / 2, s, s, 8); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, cx - s / 2, cy - s / 2, s, s * 0.22, 8); ctx.fill()
    for k in range(28):
        r, c = divmod(k, 7)
        x = cx - s * 0.42 + c * s * 0.12; y = cy - s * 0.18 + r * s * 0.15
        on = k < done * 28
        ctx.set_source_rgba(*(ORANGE if on else hexc("C9D1DE"))[:3], a); ctx.new_path(); ctx.arc(x + s * 0.04, y + s * 0.04, s * 0.035, 0, 6.283); ctx.fill()

# ------------------------------------------------------------------ transition
_RNG = random.Random(29)
_BL = [(c, r, _RNG.random()) for r in range(8) for c in range(11)]
def blister_cover(ctx, old, new, p):
    """a foil sheet of capsule holes: pills pop out one by one and each hole shows the next scene, until it fills the frame"""
    ctx.set_source(old); ctx.paint()
    sh = clamp(p / 0.35)
    if p < 0.6:
        g = cairo.LinearGradient(0, 0, W, H)
        g.add_color_stop_rgba(0, *FOIL[:3], 0.0); g.add_color_stop_rgba(0.5, *FOIL[:3], 0.55 * sh * (1 - clamp((p - 0.35) / 0.25))); g.add_color_stop_rgba(1, *FOIL2[:3], 0.0)
        ctx.set_source(g); ctx.paint()
    cw, chh = W / 10, H / 7
    ctx.new_path()
    for c, r, rnd in _BL:
        cx = c * cw + (cw / 2 if r % 2 else 0); cy = r * chh
        d = math.hypot(cx - W / 2, cy - H / 2) / 1100
        q = clamp((p - 0.12 - 0.35 * d - 0.12 * rnd) / 0.32)
        if q <= 0: continue
        s = eo3(q)
        capsule_path(ctx, cx, cy, cw * 1.9 * s, chh * 1.5 * s, -0.5)
    ctx.set_source(new); ctx.fill()
    # pills flying out of the newest holes
    for c, r, rnd in _BL:
        cx = c * cw + (cw / 2 if r % 2 else 0); cy = r * chh
        d = math.hypot(cx - W / 2, cy - H / 2) / 1100
        q = clamp((p - 0.12 - 0.35 * d - 0.12 * rnd) / 0.32)
        if 0 < q < 0.9:
            col = (ORANGE, GOVB, INSG)[(c + r) % 3]
            lift = q * 260
            pill(ctx, cx + (rnd - 0.5) * 120 * q, cy - lift, 70, 34, col, 1 - q, -0.5 + rnd * q * 3)
