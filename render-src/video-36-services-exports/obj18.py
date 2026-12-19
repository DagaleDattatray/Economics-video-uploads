import math, cairo
from common import *
from fx import *

TRACK = hexc("2B3448"); CONC = hexc("8A93A6"); CONC_D = hexc("5E677B"); EDGE = hexc("F2C94C")
ROOF = hexc("3A4A6A"); ROOF_D = hexc("26324A"); WOOD = hexc("9A6A3C"); WOOD_D = hexc("6B4426")
TEA = hexc("C9822F"); CUP = hexc("F4EEE2"); STEAM = hexc("DCE4F0")
JIO = hexc("2E6BE6"); AIRTEL = hexc("E0453A"); VI = hexc("E8B931"); BSNL = hexc("3BB3A8")
INDIGO = hexc("3D4FB0"); AIRINDIA = hexc("D9534F"); AKASA = hexc("F08A3C"); OTHERC = hexc("7F8DA8")
STALL_COLS = [hexc("E07B53"), hexc("5B8DEF"), hexc("6FB36B"), hexc("E6B84A"), hexc("9C6ADE"), hexc("3BB3A8")]

def SCy(ctx, s):
    s = max(abs(s), 1e-4); ctx.scale(s, s)

def _r(k, s=0):
    v = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)

# ------------------------------------------------------------------ the platform
def platform(ctx, x0, x1, y, a=1.0, roof=True, pillars=7, t=0.0, track=True):
    """a long railway platform seen from the front: track below, platform slab with yellow edge, roof on pillars.
    y = top surface of the platform (where people stand)."""
    if a <= 0: return
    w = x1 - x0
    if track:
        ctx.set_source_rgba(*TRACK[:3], a); ctx.rectangle(x0 - 40, y + 70, w + 80, 60); ctx.fill()
        ctx.set_source_rgba(*hexc("6E7A90")[:3], a); ctx.rectangle(x0 - 40, y + 88, w + 80, 6); ctx.fill(); ctx.rectangle(x0 - 40, y + 112, w + 80, 6); ctx.fill()
        ctx.set_source_rgba(*hexc("3A4459")[:3], a)
        n = int((w + 80) / 34)
        for k in range(n): ctx.rectangle(x0 - 40 + k * 34, y + 84, 12, 40); ctx.fill()
    ctx.set_source_rgba(*CONC[:3], a); ctx.rectangle(x0, y, w, 70); ctx.fill()
    ctx.set_source_rgba(*CONC_D[:3], a); ctx.rectangle(x0, y + 54, w, 16); ctx.fill()
    ctx.set_source_rgba(*EDGE[:3], a); ctx.rectangle(x0, y + 40, w, 9); ctx.fill()
    if roof:
        ry = y - 330
        ctx.set_source_rgba(*ROOF_D[:3], a)
        for k in range(pillars):
            px = x0 + 40 + k * (w - 80) / max(1, pillars - 1)
            ctx.rectangle(px - 7, ry + 30, 14, 300); ctx.fill()
        ctx.set_source_rgba(*ROOF[:3], a)
        ctx.move_to(x0 - 30, ry + 36); ctx.line_to(x0 + 20, ry); ctx.line_to(x1 - 20, ry); ctx.line_to(x1 + 30, ry + 36); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*ROOF_D[:3], a); ctx.rectangle(x0 - 30, ry + 36, w + 60, 10); ctx.fill()

def platform_sign(ctx, cx, cy, s, a=1.0, sub=None):
    if a <= 0: return
    font(ctx, 26, "Black"); w = max(text_w(ctx, s), text_w(ctx, sub or "") * 0.8) + 50
    ctx.set_source_rgba(*hexc("F2C94C")[:3], a); rrect(ctx, cx - w / 2, cy - 30, w, 60 + (26 if sub else 0), 8); ctx.fill()
    ctx.set_source_rgba(0.1, 0.1, 0.12, a); ctx.set_line_width(3); ctx.move_to(cx - w / 2 + 20, cy - 30); ctx.line_to(cx - w / 2 + 20, cy - 70); ctx.move_to(cx + w / 2 - 20, cy - 30); ctx.line_to(cx + w / 2 - 20, cy - 70); ctx.stroke()
    text(ctx, s, cx, cy + 9, (0.1, 0.1, 0.12, a), align="center", spacing=2)
    if sub: font(ctx, 18, "Bold"); text(ctx, sub, cx, cy + 40, (0.1, 0.1, 0.12, a), align="center", spacing=1)

# ------------------------------------------------------------------ cups and kettles
def cup(ctx, x, y, s, a=1.0, steam=0.0, t=0.0):
    """small glass of chai, bottom-centre at (x, y)"""
    if a <= 0: return
    ctx.set_source_rgba(*CUP[:3], 0.9 * a)
    ctx.move_to(x - s * 0.5, y - s * 1.2); ctx.line_to(x + s * 0.5, y - s * 1.2); ctx.line_to(x + s * 0.4, y); ctx.line_to(x - s * 0.4, y); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*TEA[:3], a)
    ctx.move_to(x - s * 0.46, y - s * 0.95); ctx.line_to(x + s * 0.46, y - s * 0.95); ctx.line_to(x + s * 0.38, y - s * 0.08); ctx.line_to(x - s * 0.38, y - s * 0.08); ctx.close_path(); ctx.fill()
    if steam > 0:
        ctx.set_line_width(max(1.5, s * 0.12)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(2):
            ph = (t * 0.8 + k * 0.5) % 1.0
            ctx.set_source_rgba(*STEAM[:3], steam * a * 0.6 * math.sin(ph * math.pi))
            bx = x - s * 0.15 + k * s * 0.3; by = y - s * 1.3 - ph * s * 1.2
            ctx.move_to(bx, by + s * 0.6); ctx.curve_to(bx - s * 0.25, by + s * 0.3, bx + s * 0.25, by, bx, by - s * 0.3); ctx.stroke()

def kettle(ctx, cx, base, s, a=1.0, col=hexc("B8C2D3"), t=0.0, steam=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(cx - s, base); ctx.curve_to(cx - s * 1.1, base - s * 1.2, cx + s * 1.1, base - s * 1.2, cx + s, base); ctx.close_path(); ctx.fill()
    ctx.move_to(cx + s * 0.8, base - s * 0.5); ctx.line_to(cx + s * 1.6, base - s * 1.1); ctx.line_to(cx + s * 1.5, base - s * 1.2); ctx.line_to(cx + s * 0.7, base - s * 0.8); ctx.close_path(); ctx.fill()
    ctx.set_line_width(s * 0.15); ctx.new_path(); ctx.arc(cx, base - s * 0.9, s * 0.55, math.pi, 2 * math.pi); ctx.stroke()
    if steam > 0:
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1.0
            ctx.set_source_rgba(*STEAM[:3], steam * a * 0.45 * math.sin(ph * math.pi))
            ctx.new_path(); ctx.arc(cx + s * 1.6 + ph * s * 0.6, base - s * 1.3 - ph * s * 1.8, s * (0.18 + 0.3 * ph), 0, 6.283); ctx.fill()

def price_board(ctx, cx, cy, s, price, a=1.0, col=WHITE, strike=0.0, rot=0.0):
    """small chalk board with a price, centre (cx, cy), width ~ 2*s"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*WOOD_D[:3], a); rrect(ctx, -s, -s * 0.6, 2 * s, 1.2 * s, s * 0.12); ctx.fill()
    ctx.set_source_rgba(*hexc("243329")[:3], a); rrect(ctx, -s * 0.88, -s * 0.5, 1.76 * s, s, s * 0.08); ctx.fill()
    font(ctx, s * 0.62, "Black"); rtext(ctx, price, 0, s * 0.22, A_(col, a), align="center") if "₹" in price else text(ctx, price, 0, s * 0.22, A_(col, a), align="center")
    if strike > 0:
        ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(s * 0.12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-s * 0.8, s * 0.3); ctx.line_to(-s * 0.8 + 1.6 * s * strike, -s * 0.3); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ a tea stall
def tea_stall(ctx, cx, base, w, col, a=1.0, t=0.0, label=None, sub=None, shut=0.0, steam=1.0, lit=0.0, h=None, cups=3, k=0, lab_size=26):
    """wooden tea stall with a striped awning, counter, kettle and glasses. base = platform surface.
    w = width (stall share can be drawn as width). shut 0..1 rolls a shutter down."""
    if a <= 0 or w < 4: return
    h = h or min(300, 150 + w * 0.35)
    x0 = cx - w / 2; top = base - h
    if lit > 0: glow(ctx, cx, base - h * 0.5, w * 0.7 + 60, col, 0.25 * lit * a)
    # back wall
    ctx.set_source_rgba(*WOOD_D[:3], a); ctx.rectangle(x0 + 6, top + 30, w - 12, h - 30); ctx.fill()
    # shelves with jars
    ctx.set_source_rgba(*WOOD[:3], a); ctx.rectangle(x0 + 14, top + h * 0.38, w - 28, 6); ctx.fill()
    if w > 70:
        for j in range(max(1, int((w - 40) // 40))):
            jx = x0 + 30 + j * 40
            ctx.set_source_rgba(*mixc(hexc("E8D7B0"), col, 0.3)[:3], 0.8 * a); rrect(ctx, jx, top + h * 0.38 - 26, 18, 26, 4); ctx.fill()
    # counter
    ch = h * 0.34
    ctx.set_source_rgba(*WOOD[:3], a); ctx.rectangle(x0, base - ch, w, ch); ctx.fill()
    ctx.set_source_rgba(*WOOD_D[:3], a); ctx.rectangle(x0, base - ch, w, 8); ctx.fill()
    ctx.set_source_rgba(*mixc(WOOD, col, 0.55)[:3], a); ctx.rectangle(x0 + 10, base - ch + 18, w - 20, ch - 30); ctx.fill()
    # kettle and cups on the counter
    if w > 60:
        kettle(ctx, x0 + min(46, w * 0.25), base - ch, min(22, w * 0.12), a, t=t + k, steam=steam * (1 - shut))
        n = min(cups, int((w - 90) // 34)) if w > 120 else 0
        for j in range(max(0, n)):
            cup(ctx, x0 + 100 + j * 34, base - ch, 13, a, steam=steam * (1 - shut) * 0.8, t=t + j * 0.3 + k)
    # shutter
    if shut > 0:
        sh = (h - 30 - ch) * clamp(shut) + (ch if shut > 1 else 0)
        ctx.set_source_rgba(*hexc("8E98AA")[:3], a); ctx.rectangle(x0 + 6, top + 30, w - 12, (h - 30) * clamp(shut)); ctx.fill()
        ctx.set_source_rgba(*hexc("6E7790")[:3], a); ctx.set_line_width(2)
        yy = top + 40
        while yy < top + 30 + (h - 30) * clamp(shut):
            ctx.move_to(x0 + 6, yy); ctx.line_to(x0 + w - 6, yy); yy += 14
        ctx.stroke()
    # awning (stripes) and posts
    ctx.set_source_rgba(*WOOD_D[:3], a); ctx.rectangle(x0, top, 8, h); ctx.fill(); ctx.rectangle(x0 + w - 8, top, 8, h); ctx.fill()
    nst = max(3, int(w // 36))
    sw = (w + 20) / nst
    for j in range(nst):
        ctx.set_source_rgba(*(col if j % 2 == 0 else hexc("F4F6FA"))[:3], a)
        ctx.move_to(x0 - 10 + j * sw, top); ctx.line_to(x0 - 10 + (j + 1) * sw, top); ctx.line_to(x0 - 10 + (j + 1) * sw, top + 34)
        ctx.curve_to(x0 - 10 + (j + 0.75) * sw, top + 46, x0 - 10 + (j + 0.25) * sw, top + 46, x0 - 10 + j * sw, top + 34); ctx.close_path(); ctx.fill()
    if label:
        font(ctx, lab_size, "Black"); text(ctx, label, cx, top - 18, A_(WHITE, a), align="center", spacing=2)
    if sub:
        font(ctx, lab_size * 1.4, "Black"); text(ctx, sub, cx, base + 50 + lab_size, A_(col, a), align="center")

def crowd(ctx, x0, x1, base, n, a=1.0, t=0.0, seed=0, col=None, s=12):
    """little heads-and-shoulders people standing in front of a stall"""
    if a <= 0 or n <= 0: return
    for k in range(n):
        rx = _r(k, seed); ry = _r(k, seed + 7)
        x = x0 + (x1 - x0) * ((k + 0.5) / n) + (rx - 0.5) * 10
        y = base + 10 + ry * 26
        c = col or [hexc("C9D3E6"), hexc("A9B6CF"), hexc("E2C9A6"), hexc("B7C8B0")][k % 4]
        bob = math.sin(t * 3 + k) * 1.5
        ctx.set_source_rgba(*c[:3], a)
        ctx.new_path(); ctx.arc(x, y - s * 2.4 + bob, s * 0.6, 0, 6.283); ctx.fill()
        ctx.move_to(x - s * 0.9, y + bob); ctx.curve_to(x - s * 0.9, y - s * 1.8 + bob, x + s * 0.9, y - s * 1.8 + bob, x + s * 0.9, y + bob); ctx.close_path(); ctx.fill()

def walker(ctx, x, base, s, a=1.0, t=0.0, col=WHITE, carry=False, face=1):
    """a simple walking person (legs swing) with an optional glass"""
    if a <= 0: return
    ph = math.sin(t * 8) * 0.45
    ctx.save(); ctx.translate(x, base); ctx.scale(face, 1)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.28); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    hip = -s * 1.0
    for sg in (1, -1):
        ctx.move_to(0, hip); ctx.line_to(math.sin(ph * sg) * s * 0.6, 0); ctx.stroke()
    ctx.move_to(0, hip); ctx.line_to(s * 0.05, -s * 2.0); ctx.stroke()
    for sg in (1, -1):
        ctx.move_to(s * 0.05, -s * 1.8); ctx.line_to(math.sin(-ph * sg) * s * 0.5 + (s * 0.3 if carry and sg > 0 else 0), -s * 1.15); ctx.stroke()
    ctx.new_path(); ctx.arc(s * 0.08, -s * 2.4, s * 0.36, 0, 6.283); ctx.fill()
    ctx.restore()
    if carry: cup(ctx, x + face * s * 0.45, base - s * 1.05, s * 0.28, a)

# ------------------------------------------------------------------ a train
def train(ctx, x, y, s, a=1.0, cars=4, col=hexc("3D6FB8"), t=0.0, lights=1.0):
    """locomotive nose at x (facing right), carriages trailing to the left. y = rail level. s ~ car height"""
    if a <= 0: return
    cw = s * 2.6; g = s * 0.12
    for c in range(cars + 1):
        xr = x - c * (cw + g)
        x0 = xr - cw
        ctx.set_source_rgba(*(col if c else mixc(col, hexc("1F3D73"), 0.4))[:3], a)
        if c == 0:
            ctx.move_to(x0, y - s * 0.15); ctx.line_to(x0, y - s * 1.05); ctx.line_to(xr - s * 0.6, y - s * 1.05)
            ctx.curve_to(xr - s * 0.1, y - s * 1.0, xr, y - s * 0.5, xr, y - s * 0.15); ctx.close_path(); ctx.fill()
            ctx.set_source_rgba(*hexc("BFD7F5")[:3], a); ctx.move_to(xr - s * 0.62, y - s * 0.95); ctx.line_to(xr - s * 0.22, y - s * 0.9); ctx.line_to(xr - s * 0.1, y - s * 0.62); ctx.line_to(xr - s * 0.62, y - s * 0.62); ctx.close_path(); ctx.fill()
            if lights > 0:
                glow(ctx, xr - s * 0.08, y - s * 0.32, s * 0.6, AMBER2, 0.5 * lights * a)
                ctx.set_source_rgba(*AMBER2[:3], a); ctx.new_path(); ctx.arc(xr - s * 0.1, y - s * 0.32, s * 0.06, 0, 6.283); ctx.fill()
        else:
            rrect(ctx, x0, y - s * 1.05, cw, s * 0.9, s * 0.1); ctx.fill()
        ctx.set_source_rgba(*hexc("F2C94C")[:3], a); ctx.rectangle(x0, y - s * 0.45, cw if c else cw - s * 0.4, s * 0.06); ctx.fill()
        ctx.set_source_rgba(*hexc("BFD7F5")[:3], 0.9 * a)
        nw = 4 if c else 2
        for k in range(nw):
            wx = x0 + s * 0.25 + k * (cw - s * (1.3 if not c else 0.5)) / nw
            rrect(ctx, wx, y - s * 0.92, s * 0.38, s * 0.32, s * 0.05); ctx.fill()
        ctx.set_source_rgba(0.08, 0.1, 0.14, a)
        for wx in (x0 + s * 0.45, xr - s * 0.45):
            ctx.new_path(); ctx.arc(wx, y - s * 0.12, s * 0.13, 0, 6.283); ctx.fill()

def train_cover(ctx, old, new, p):
    """transition: a train rushes across from left to right; the new scene is revealed behind its tail"""
    s = 300; cw = s * 2.6 + s * 0.12; L_ = cw * 5
    xn = -200 + (W + L_ + 400) * eio(p)       # nose position
    tail = xn - L_
    ctx.set_source(new); ctx.paint()
    ctx.save(); ctx.rectangle(max(0, tail), 0, W, H); ctx.clip(); ctx.set_source(old); ctx.paint(); ctx.restore()
    if -100 < xn and tail < W + 100:
        # motion streaks and a soft shadow band
        ctx.set_source_rgba(0.02, 0.03, 0.07, 0.55); ctx.rectangle(max(-10, tail), 300, min(W + 10, xn) - max(-10, tail) + 20, 520); ctx.fill()
        train(ctx, xn, 760, s, 1.0, cars=4, t=p)
        ctx.set_source_rgba(1, 1, 1, 0.12)
        for k in range(10):
            yy = 360 + k * 40; ln = 160 + 80 * _r(k, 3)
            ctx.rectangle(tail - ln - 30 * k % 90, yy, ln, 4); ctx.fill()

# ------------------------------------------------------------------ other objects
def mobile_tower(ctx, cx, base, h, a=1.0, t=0.0, col=hexc("AEB9CC"), waves=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(h * 0.025); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    w = h * 0.22
    ctx.move_to(cx - w, base); ctx.line_to(cx, base - h); ctx.line_to(cx + w, base); ctx.stroke()
    for k in range(1, 5):
        yy = base - h * k / 5; ww = w * (1 - k / 5)
        ctx.move_to(cx - ww, yy); ctx.line_to(cx + ww, yy); ctx.stroke()
        ctx.move_to(cx - ww, yy); ctx.line_to(cx + w * (1 - (k - 1) / 5), base - h * (k - 1) / 5); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(cx, base - h, h * 0.04, 0, 6.283); ctx.fill()
    if waves > 0:
        ctx.set_line_width(h * 0.02)
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1.0
            ctx.set_source_rgba(*AMBER2[:3], waves * a * (1 - ph))
            for sg in (-1, 1):
                ctx.new_path(); ctx.arc(cx, base - h, h * (0.1 + 0.25 * ph), (-0.6 if sg > 0 else math.pi - 0.6), (0.6 if sg > 0 else math.pi + 0.6)); ctx.stroke()

def cable_reel(ctx, cx, cy, r, a=1.0, col=hexc("9A6A3C")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("2A3346")[:3], a); ctx.new_path(); ctx.arc(cx, cy, r * 0.72, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("E07B53")[:3], a); ctx.set_line_width(r * 0.08)
    for k in range(5): ctx.new_path(); ctx.arc(cx, cy, r * (0.35 + k * 0.07), 0, 6.283); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(cx, cy, r * 0.2, 0, 6.283); ctx.fill()

def dep_board(ctx, x, y, w, rows, a=1.0, t=0.0, flip_t=None):
    """station departure board; rows = [(time, place, status, status_col)]; flip_t[i] = time the row flips"""
    if a <= 0: return
    rh = 62
    ctx.set_source_rgba(0.03, 0.04, 0.07, 0.95 * a); rrect(ctx, x, y, w, 70 + rh * len(rows), 12); ctx.fill()
    font(ctx, 22, "Bold"); text(ctx, "DEPARTURES", x + 26, y + 44, A_(AMBER2, a), spacing=4)
    for i, (tm, place, st, sc) in enumerate(rows):
        yy = y + 70 + i * rh
        ctx.set_source_rgba(1, 1, 1, 0.05 * a); ctx.rectangle(x + 16, yy + 4, w - 32, rh - 8); ctx.fill()
        font(ctx, 28, "Bold"); text(ctx, tm, x + 30, yy + 42, A_(WHITE, a))
        text(ctx, place, x + 160, yy + 42, A_(WHITE, a))
        f = 1.0 if flip_t is None else P(t, flip_t[i], flip_t[i] + 0.25)
        sq = abs(math.cos(f * math.pi)) if 0 < f < 1 else 1
        ctx.save(); ctx.translate(x + w - 30, yy + 32); ctx.scale(1, max(0.05, sq)); ctx.translate(-(x + w - 30), -(yy + 32))
        s_, c_ = (st, sc) if f >= 0.5 else ("ON TIME", hexc("6FB36B"))
        font(ctx, 26, "Black"); text(ctx, s_, x + w - 30, yy + 42, A_(c_, a), align="right")
        ctx.restore()

def watchman(ctx, x, base, s, a=1.0, t=0.0, col=hexc("DCE4F0"), lamp=1.0, look=0.0):
    """station master with a cap, holding up a lantern; look -1..1 turns the lantern sweep"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, base)
    ctx.set_source_rgba(*hexc("2B3F6B")[:3], a)
    ctx.move_to(-s * 0.55, 0); ctx.line_to(-s * 0.45, -s * 1.9); ctx.line_to(s * 0.45, -s * 1.9); ctx.line_to(s * 0.55, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("E2C9A6")[:3], a); ctx.new_path(); ctx.arc(0, -s * 2.25, s * 0.34, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("1E2D4F")[:3], a); rrect(ctx, -s * 0.42, -s * 2.68, s * 0.84, s * 0.26, s * 0.08); ctx.fill()
    ctx.rectangle(-s * 0.5, -s * 2.46, s * 1.0, s * 0.07); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.rectangle(-s * 0.12, -s * 2.62, s * 0.24, s * 0.12); ctx.fill()
    # arm up with lantern
    ax, ay = s * 0.4, -s * 1.7; lx, ly = s * (0.9 + 0.2 * look), -s * 2.6
    ctx.set_source_rgba(*hexc("2B3F6B")[:3], a); ctx.set_line_width(s * 0.22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ax, ay); ctx.line_to(lx, ly + s * 0.2); ctx.stroke()
    if lamp > 0:
        glow(ctx, lx, ly + s * 0.45, s * 1.3, AMBER2, 0.35 * lamp * a)
        ctx.set_source_rgba(*AMBER2[:3], 0.12 * lamp * a)
        ang = -0.2 + 0.5 * look
        ctx.move_to(lx, ly + s * 0.45); ctx.line_to(lx + math.cos(ang - 0.35) * s * 6, ly + s * 0.45 + math.sin(ang - 0.35) * s * 6 + s * 2)
        ctx.line_to(lx + math.cos(ang + 0.35) * s * 6, ly + s * 0.45 + math.sin(ang + 0.35) * s * 6 + s * 2.5); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("3A3F4A")[:3], a); rrect(ctx, lx - s * 0.2, ly + s * 0.22, s * 0.4, s * 0.48, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a * (0.4 + 0.6 * lamp)); rrect(ctx, lx - s * 0.13, ly + s * 0.3, s * 0.26, s * 0.32, s * 0.04); ctx.fill()
    ctx.restore()

def coin_stack_cost(ctx, cx, base, n, a=1.0, col=AMBER, r=26):
    for k in range(n):
        ctx.set_source_rgba(*mixc(col, hexc("8C5A12"), 0.3)[:3], a); ctx.save(); ctx.translate(cx, base - k * r * 0.34); ctx.scale(1, 0.32)
        ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.fill(); ctx.restore()
        ctx.set_source_rgba(*col[:3], a); ctx.save(); ctx.translate(cx, base - k * r * 0.34 - 4); ctx.scale(1, 0.32)
        ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.fill(); ctx.restore()
