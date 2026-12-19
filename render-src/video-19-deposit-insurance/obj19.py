# video 19 objects: sweet shop, glass cover (cloche), money bundles, bank, vault, timeline
import math, cairo
from common import *
from fx import rtext, rw

GLASS = hexc("BFE3FF"); SILVER = hexc("C9D3E0"); LADDOO = hexc("F2A33A"); LADDOO2 = hexc("D9822B")
NOTE = hexc("7FB98A"); NOTE2 = hexc("5E9A6B"); BAND = hexc("E9D9A8"); WOOD = hexc("8A5A36"); WOOD2 = hexc("6B4428")
BANKC = hexc("DCE4F0"); PINK = hexc("F2A1B8")

def _rr(k, s=0):
    x = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return x - math.floor(x)

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

# ------------------------------------------------------------------ the glass cover
def dome_path(ctx, cx, base, w, h):
    r = w / 2
    ctx.move_to(cx - r, base)
    ctx.curve_to(cx - r, base - h * 0.62, cx - r * 0.62, base - h, cx, base - h)
    ctx.curve_to(cx + r * 0.62, base - h, cx + r, base - h * 0.62, cx + r, base)
    ctx.close_path()

def cloche(ctx, cx, base, w, h, a=1.0, lift=0.0, t=0.0, frost=0.0, col=GLASS, ring=None, glow_a=0.0):
    """transparent glass dome. Draw the contents first, then this on top."""
    if a <= 0: return
    b = base - lift
    if glow_a > 0: glow(ctx, cx, b - h * 0.5, w * 0.75, col, 0.25 * glow_a * a)
    # body
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], (0.18 + 0.5 * frost) * a)
    g.add_color_stop_rgba(0.35, col[0], col[1], col[2], (0.05 + 0.5 * frost) * a)
    g.add_color_stop_rgba(1, col[0], col[1], col[2], (0.14 + 0.5 * frost) * a)
    dome_path(ctx, cx, b, w, h); ctx.set_source(g); ctx.fill()
    dome_path(ctx, cx, b, w, h); ctx.set_source_rgba(*col[:3], 0.75 * a); ctx.set_line_width(max(2, w * 0.008)); ctx.stroke()
    if ring is not None:
        dome_path(ctx, cx, b, w, h); ctx.set_source_rgba(*ring[:3], 0.9 * a); ctx.set_line_width(max(3, w * 0.012)); ctx.stroke()
    # highlights
    ctx.save(); dome_path(ctx, cx, b, w, h); ctx.clip()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.set_line_width(w * 0.03)
    ctx.new_path(); ctx.arc(cx, b, w * 0.4, math.pi * 1.12, math.pi * 1.38); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.22 * a); ctx.set_line_width(w * 0.012)
    ctx.new_path(); ctx.arc(cx, b, w * 0.43, math.pi * 1.45, math.pi * 1.55); ctx.stroke()
    # moving glint
    gx = cx - w * 0.6 + (w * 1.2) * ((t * 0.25) % 1.6) / 1.6
    lg = cairo.LinearGradient(gx - 60, 0, gx + 60, 0)
    lg.add_color_stop_rgba(0, 1, 1, 1, 0); lg.add_color_stop_rgba(0.5, 1, 1, 1, 0.16 * a); lg.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(lg); ctx.rectangle(cx - w, b - h - 10, 2 * w, h + 20); ctx.fill()
    ctx.restore()
    # rim and knob
    ctx.set_source_rgba(*col[:3], 0.9 * a); ctx.new_path(); ctx.save(); ctx.translate(cx, b); SCs(ctx, 1, 0.12)
    ctx.arc(0, 0, w / 2, 0, 6.283); ctx.restore(); ctx.set_line_width(max(2, w * 0.01)); ctx.stroke()
    kr = max(6, w * 0.045)
    ctx.set_source_rgba(*col[:3], 0.9 * a); ctx.new_path(); ctx.arc(cx, b - h - kr * 0.7, kr, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.new_path(); ctx.arc(cx - kr * 0.3, b - h - kr, kr * 0.35, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], 0.9 * a); ctx.rectangle(cx - kr * 0.35, b - h - kr * 0.2, kr * 0.7, kr * 0.4); ctx.fill()

def stand(ctx, cx, base, w, a=1.0):
    """silver cake stand: plate at `base`, foot below it"""
    if a <= 0: return
    ctx.set_source_rgba(*SILVER[:3], a)
    ctx.save(); ctx.translate(cx, base); SCs(ctx, 1, 0.13); ctx.new_path(); ctx.arc(0, 0, w / 2 + 14, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.rectangle(cx - w * 0.04, base, w * 0.08, w * 0.12); ctx.fill()
    ctx.save(); ctx.translate(cx, base + w * 0.12); SCs(ctx, 1, 0.18); ctx.new_path(); ctx.arc(0, 0, w * 0.18, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.4 * a); ctx.set_line_width(2)
    ctx.save(); ctx.translate(cx, base - 2); SCs(ctx, 1, 0.12); ctx.new_path(); ctx.arc(0, 0, w / 2, math.pi * 1.1, math.pi * 1.6); ctx.restore(); ctx.stroke()

# ------------------------------------------------------------------ sweets
def laddoo(ctx, x, y, r, a=1.0, col=LADDOO):
    if a <= 0: return
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.35)[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.25)[:3], a)
    ctx.set_source(g); ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.4)[:3], 0.6 * a)
    for k in range(7):
        ang = k * 2.4 + x * 0.01; rr = r * 0.55 * _rr(k, x)
        ctx.new_path(); ctx.arc(x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * 0.07, 0, 6.283); ctx.fill()

def laddoo_pile(ctx, cx, base, r, rows=3, a=1.0, col=LADDOO):
    for j in range(rows):
        n = rows - j
        for i in range(n):
            x = cx + (i - (n - 1) / 2) * r * 1.95; y = base - r - j * r * 1.65
            laddoo(ctx, x, y, r, a, col)

def barfi(ctx, x, y, s, a=1.0, col=PINK):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(*mixc(col, INK, 0.2)[:3], a)
    ctx.move_to(-s, 0); ctx.line_to(0, -s * 0.45); ctx.line_to(s, 0); ctx.line_to(0, s * 0.45); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.move_to(-s, -s * 0.25); ctx.line_to(0, -s * 0.7); ctx.line_to(s, -s * 0.25); ctx.line_to(0, s * 0.2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.move_to(-s * 0.5, -s * 0.47); ctx.line_to(0, -s * 0.7); ctx.line_to(s * 0.5, -s * 0.47); ctx.line_to(0, -s * 0.25); ctx.close_path(); ctx.fill()
    ctx.restore()

def sweet_box(ctx, cx, base, w, h, a=1.0, col=hexc("E46A6A"), lit=None):
    """a gift box of sweets with ribbon, bottom at base"""
    if a <= 0: return
    c = lit or col
    ctx.set_source_rgba(*c[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 6); ctx.fill()
    ctx.set_source_rgba(*mixc(c, WHITE, 0.25)[:3], a); ctx.rectangle(cx - w / 2 - 4, base - h, w + 8, h * 0.22); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.rectangle(cx - w * 0.06, base - h, w * 0.12, h); ctx.fill()

def fly(ctx, x, y, s, a=1.0, t=0.0):
    if a <= 0: return
    ctx.set_source_rgba(0.08, 0.09, 0.12, a); ctx.new_path(); ctx.arc(x, y, s * 0.35, 0, 6.283); ctx.fill()
    wf = 0.5 + 0.5 * math.sin(t * 90)
    ctx.set_source_rgba(0.85, 0.92, 1, 0.55 * a)
    for sg in (-1, 1):
        ctx.save(); ctx.translate(x + sg * s * 0.15, y - s * 0.25); ctx.rotate(sg * (0.4 + 0.5 * wf)); SCs(ctx, 0.45, 1)
        ctx.new_path(); ctx.arc(0, -s * 0.4, s * 0.45, 0, 6.283); ctx.restore(); ctx.fill()

def fly_path(t, k, cx, cy, rx, ry):
    ph = t * (1.3 + 0.3 * k) + k * 2.1
    return cx + rx * math.sin(ph) * math.cos(ph * 0.37 + k), cy + ry * math.sin(ph * 1.7 + k * 0.6)

# ------------------------------------------------------------------ the sweet shop
def shop(ctx, x0, x1, base, a=1.0, t=0.0, sign="SWEET SHOP", keeper=True):
    if a <= 0: return
    w = x1 - x0
    # back wall shelves
    ctx.set_source_rgba(*hexc("1A2A47")[:3], a); ctx.rectangle(x0, base - 640, w, 640); ctx.fill()
    for k in range(2):
        y = base - 520 + k * 150
        ctx.set_source_rgba(*WOOD2[:3], a); ctx.rectangle(x0 + 30, y, w - 60, 16); ctx.fill()
        for j in range(int((w - 120) / 110)):
            xx = x0 + 90 + j * 110
            ctx.set_source_rgba(*mixc(hexc("E46A6A"), hexc("5B8DEF"), (j + k) % 3 / 2)[:3], 0.75 * a); rrect(ctx, xx - 36, y - 70, 72, 70, 8); ctx.fill()
            ctx.set_source_rgba(*AMBER2[:3], 0.8 * a); ctx.rectangle(xx - 5, y - 70, 10, 70); ctx.fill()
    # awning
    n = int(w / 90)
    for k in range(n):
        xx = x0 + k * w / n
        ctx.set_source_rgba(*(AMBER if k % 2 == 0 else WHITE)[:3], a)
        ctx.move_to(xx, base - 700); ctx.line_to(xx + w / n, base - 700); ctx.line_to(xx + w / n, base - 640)
        ctx.curve_to(xx + w / n * 0.7, base - 610, xx + w / n * 0.3, base - 610, xx, base - 640); ctx.close_path(); ctx.fill()
    # sign
    ctx.set_source_rgba(*INK[:3], a); rrect(ctx, x0 + w / 2 - 260, base - 800, 520, 90, 14); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(4); rrect(ctx, x0 + w / 2 - 260, base - 800, 520, 90, 14); ctx.stroke()
    font(ctx, 46, "Black"); text(ctx, sign, x0 + w / 2, base - 738, A_(AMBER2, a), align="center", spacing=6)
    if keeper:
        from obj7 import figure
        figure(ctx, x0 + w * 0.94, base - 200, 92, hexc("DCE4F0"), a, bob=math.sin(t * 1.5) * 3)
    # counter
    ctx.set_source_rgba(*WOOD[:3], a); ctx.rectangle(x0 - 20, base - 220, w + 40, 220); ctx.fill()
    ctx.set_source_rgba(*mixc(WOOD, WHITE, 0.2)[:3], a); ctx.rectangle(x0 - 30, base - 236, w + 60, 22); ctx.fill()
    ctx.set_source_rgba(*WOOD2[:3], a)
    for k in range(1, 6): ctx.rectangle(x0 + k * w / 6 - 3, base - 210, 6, 200)
    ctx.fill()

# ------------------------------------------------------------------ money
def note_bundle(ctx, cx, cy, w, h, a=1.0, col=NOTE, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); rrect(ctx, -w / 2, -h / 2 + 4, w, h, 5); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h - 4, 5); ctx.fill()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.35)[:3], 0.7 * a); ctx.new_path(); ctx.arc(-w * 0.28, -2, h * 0.28, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*BAND[:3], a); ctx.rectangle(-w * 0.07, -h / 2 - 1, w * 0.14, h - 2); ctx.fill()
    ctx.restore()

def money_stack(ctx, cx, base, n, w=150, bh=26, a=1.0, col=NOTE, over_y=None, over_col=CORAL, p=1.0, t0_drop=None):
    """n bundles stacked from base upward; bundles whose top is above over_y get over_col"""
    k_show = int(math.ceil(n * clamp(p)))
    for k in range(k_show):
        y = base - bh / 2 - k * bh
        c = over_col if (over_y is not None and y - bh / 2 < over_y - 1) else col
        note_bundle(ctx, cx + (2 if k % 2 else -2), y, w, bh, a, c)
    return base - k_show * bh

# ------------------------------------------------------------------ bank
def bank(ctx, cx, base, s, a=1.0, shut=0.0, label="BANK", col=BANKC, lit=0.0):
    """classical bank facade, width ~ 2.2*s, height ~ 1.6*s; shut lowers a shutter over the door"""
    if a <= 0: return
    c = mixc(col, AMBER2, lit)
    ctx.set_source_rgba(*mixc(c, INK, 0.35)[:3], a)
    for k in range(3): ctx.rectangle(cx - s * (1.12 - k * 0.04), base - s * 0.06 * (k + 1), s * (2.24 - k * 0.08), s * 0.06); ctx.fill()
    ctx.set_source_rgba(*mixc(c, INK, 0.55)[:3], a); ctx.rectangle(cx - s * 0.95, base - s * 1.18, s * 1.9, s * 1.0); ctx.fill()
    ctx.set_source_rgba(*c[:3], a)
    for k in range(4):
        x = cx - s * 0.84 + k * s * 0.56 if k < 2 else cx + s * 0.28 + (k - 2) * s * 0.56
        ctx.rectangle(x - s * 0.07, base - s * 1.12, s * 0.14, s * 0.94); ctx.fill()
    ctx.rectangle(cx - s * 1.05, base - s * 1.26, s * 2.1, s * 0.1); ctx.fill()
    ctx.move_to(cx - s * 1.12, base - s * 1.28); ctx.line_to(cx, base - s * 1.68); ctx.line_to(cx + s * 1.12, base - s * 1.28); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.arc(cx, base - s * 1.44, s * 0.09, 0, 6.283); ctx.fill()
    font(ctx, max(12, s * 0.16), "Black"); text(ctx, label, cx, base - s * 1.155, A_(INK, a), align="center", spacing=s * 0.03)
    # door
    dw, dh = s * 0.4, s * 0.7
    ctx.set_source_rgba(*hexc("0B1426")[:3], a); ctx.rectangle(cx - dw / 2, base - s * 0.18 - dh, dw, dh); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 0.5 * a * (1 - shut)); ctx.rectangle(cx - dw / 2 + 6, base - s * 0.18 - dh + 6, dw - 12, dh - 12); ctx.fill()
    if shut > 0:
        sh = dh * clamp(shut)
        ctx.set_source_rgba(*hexc("8D99AE")[:3], a); ctx.rectangle(cx - dw / 2 - 4, base - s * 0.18 - dh, dw + 8, sh); ctx.fill()
        ctx.set_source_rgba(*hexc("5D6A80")[:3], a)
        for k in range(int(sh / (s * 0.05))): ctx.rectangle(cx - dw / 2 - 4, base - s * 0.18 - dh + k * s * 0.05 + s * 0.04, dw + 8, 2); ctx.fill()

def vault(ctx, cx, cy, r, a=1.0, spin=0.0, open_=0.0, fill=1.0):
    """round vault door seen from the front; open_ swings it to show what is inside"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2A3B5E")[:3], a); ctx.new_path(); ctx.arc(cx, cy, r * 1.08, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    if fill > 0:
        ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r * 0.92, 0, 6.283); ctx.clip()
        n = int(8 * fill)
        for k in range(n):
            note_bundle(ctx, cx - r * 0.25 + (k % 2) * r * 0.5, cy + r * 0.7 - (k // 2) * r * 0.22, r * 0.46, r * 0.18, a)
        ctx.restore()
    sx = 1 - 0.85 * open_
    ctx.save(); ctx.translate(cx - r * (1 - sx), cy); SCs(ctx, sx, 1)
    g = cairo.RadialGradient(-r * 0.3, -r * 0.3, r * 0.1, 0, 0, r)
    g.add_color_stop_rgba(0, *hexc("B9C4D6")[:3], a); g.add_color_stop_rgba(1, *hexc("6B7A93")[:3], a)
    ctx.set_source(g); ctx.new_path(); ctx.arc(0, 0, r * 0.95, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("4A5872")[:3], a); ctx.set_line_width(r * 0.04); ctx.new_path(); ctx.arc(0, 0, r * 0.75, 0, 6.283); ctx.stroke()
    ctx.rotate(spin); ctx.set_line_width(r * 0.06); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        an = k * 2.094; ctx.move_to(0, 0); ctx.line_to(math.cos(an) * r * 0.45, math.sin(an) * r * 0.45)
    ctx.stroke(); ctx.new_path(); ctx.arc(0, 0, r * 0.12, 0, 6.283); ctx.fill()
    ctx.restore()

def ruler(ctx, x, base, h, a=1.0, ticks=5, labels=None, col=AMBER2):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(4)
    ctx.move_to(x, base); ctx.line_to(x, base - h); ctx.stroke()
    for k in range(ticks + 1):
        y = base - h * k / ticks
        ctx.move_to(x - (18 if k % ticks == 0 else 10), y); ctx.line_to(x, y); ctx.stroke()
        if labels and labels[k]:
            font(ctx, 22, "Bold"); rtext(ctx, labels[k], x - 28, y + 8, A_(col, a), align="right")

def card(ctx, x, y, w, h, title, sub, a=1.0, col=BLUE, icon=None, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 18); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); rrect(ctx, -w / 2, -h / 2, w, h * 0.32, 18); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); rrect(ctx, -w / 2 + 26, -h / 2 + 30, 60, 44, 8); ctx.fill()
    font(ctx, 30, "Black"); text(ctx, title, 0, h * 0.14, A_(WHITE, a), align="center", spacing=1)
    font(ctx, 20, "Bold"); text(ctx, sub, 0, h * 0.34, A_(hexc("E6ECF5"), 0.85 * a), align="center", spacing=2)
    ctx.restore()

def day_line(ctx, x0, x1, y, p, a, marks, t=0.0):
    """timeline over 90 days. marks = [(day, label, sub, t_show_alpha)]"""
    if a <= 0: return
    ctx.set_source_rgba(*SLATE[:3], a); rrect(ctx, x0, y - 8, x1 - x0, 16, 8); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, x0, y - 8, (x1 - x0) * clamp(p), 16, 8); ctx.fill()
    for d, lab, sub, q in marks:
        x = x0 + (x1 - x0) * d / 90
        on = p * 90 >= d - 0.01
        ctx.set_source_rgba(*(AMBER if on else SLATE)[:3], a); ctx.new_path(); ctx.arc(x, y, 22, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.arc(x, y, 10, 0, 6.283); ctx.fill()
        font(ctx, 26, "Black"); text(ctx, f"DAY {d}", x, y - 50, A_(AMBER2 if on else MUTED, a), align="center", spacing=2)
        if q > 0:
            font(ctx, 26, "Black"); text(ctx, lab, x, y + 70, A_(WHITE, a * q), align="center", spacing=1)
            font(ctx, 20, "Bold"); text(ctx, sub, x, y + 104, A_(MUTED, a * q), align="center", spacing=1)

# ------------------------------------------------------------------ transition: a glass cover comes down, mists, and lifts off on the new scene
def cloche_cover(ctx, old, new, p):
    cx, base, w, h = W / 2, H + 40, 2700, 1350
    if p < 0.5:
        ctx.set_source(old); ctx.paint()
        q = eio(clamp(p / 0.42)); lift = (1 - q) * (h + 120); fr = clamp((p - 0.3) / 0.2)
    else:
        ctx.set_source(new); ctx.paint()
        q = eio(clamp((p - 0.58) / 0.42)); lift = q * (h + 120); fr = clamp(1 - (p - 0.5) / 0.22)
    if lift < h + 100:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.25 * (1 - lift / (h + 120))); ctx.paint()
        cloche(ctx, cx, base, w, h, 1.0, lift=lift, t=p * 6, frost=0.75 * fr)
        if 0.38 < p < 0.62:
            ctx.set_source_rgba(1, 1, 1, 0.22 * math.sin(math.pi * (p - 0.38) / 0.24)); ctx.paint()
