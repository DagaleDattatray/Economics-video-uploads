# video 39 objects: a pond (cash, a stock) and a river (UPI, a flow)
import math, cairo
from common import *
from fx import *

WATER = hexc("2F6FA8"); WATER2 = hexc("4C93CF"); WATER_D = hexc("163E68")
GRASS = hexc("1D3A2E"); GRASS2 = hexc("27503B"); EARTH = hexc("4A3A2A"); EARTH2 = hexc("6B5238")
N500 = hexc("A9A99A"); N200 = hexc("E9B949"); N100 = hexc("A99BD6"); N2000 = hexc("D7629A"); N50 = hexc("6FC2C9")
NOTE_COL = {"500": N500, "200": N200, "100": N100, "2000": N2000, "50": N50}


def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)


def land(ctx, t, a=1.0, horizon=430, dusk=0.0):
    """open land: evening sky, soft hills, grass field"""
    if a <= 0: return
    g = cairo.LinearGradient(0, -200, 0, horizon)
    g.add_color_stop_rgba(0, *mixc(hexc("0A1430"), hexc("2A1F3A"), dusk)[:3], a)
    g.add_color_stop_rgba(1, *mixc(hexc("22355E"), hexc("6A4A4A"), dusk)[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, horizon + 400); ctx.fill()
    for k, (c, amp, off, yy) in enumerate(((hexc("1A2A48"), 60, 0.0, horizon - 40), (hexc("17304A"), 40, 1.7, horizon - 10))):
        ctx.set_source_rgba(*c[:3], a); ctx.move_to(-400, horizon + 10)
        for x in range(-400, W + 420, 30):
            ctx.line_to(x, yy - amp * (0.5 + 0.5 * math.sin(x * 0.004 + off)) * (0.6 + 0.4 * math.sin(x * 0.0013 + k)))
        ctx.line_to(W + 420, horizon + 10); ctx.close_path(); ctx.fill()
    g2 = cairo.LinearGradient(0, horizon, 0, H + 200)
    g2.add_color_stop_rgba(0, *GRASS[:3], a); g2.add_color_stop_rgba(1, *hexc("12261D")[:3], a)
    ctx.set_source(g2); ctx.rectangle(-400, horizon, W + 800, H - horizon + 400); ctx.fill()
    # grass tufts
    ctx.set_source_rgba(*GRASS2[:3], 0.7 * a); ctx.set_line_width(2)
    for k in range(70):
        x = (k * 263) % (W + 400) - 200; y = horizon + 30 + (k * 97) % (H - horizon)
        sw = math.sin(t * 1.3 + k) * 2
        for d in (-6, 0, 6):
            ctx.move_to(x + d, y); ctx.line_to(x + d * 1.6 + sw, y - 14 - (k % 3) * 4); ctx.stroke()


def pond(ctx, cx, cy, rx, ry, t, a=1.0, level=1.0, rip=1.0, glow_=0.0):
    """a still pond seen at an angle; level 0..1 scales how full it is"""
    if a <= 0: return
    ctx.save()
    ctx.set_source_rgba(*EARTH[:3], a); ctx.save(); ctx.translate(cx, cy + ry * 0.12); SCs(ctx, rx * 1.1, ry * 1.18); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*EARTH2[:3], a); ctx.save(); ctx.translate(cx, cy); SCs(ctx, rx * 1.05, ry * 1.08); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*hexc("2A2418")[:3], a); ctx.save(); ctx.translate(cx, cy); SCs(ctx, rx, ry); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    lv = clamp(level)
    if lv > 0:
        r2x, r2y = rx * (0.55 + 0.45 * lv), ry * (0.55 + 0.45 * lv)
        g = cairo.RadialGradient(cx - rx * 0.3, cy - ry * 0.4, 5, cx, cy, rx)
        g.add_color_stop_rgba(0, *WATER2[:3], a); g.add_color_stop_rgba(1, *WATER_D[:3], a)
        ctx.set_source(g); ctx.save(); ctx.translate(cx, cy + (1 - lv) * ry * 0.2); SCs(ctx, r2x, r2y); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
        # reflections and slow ripples
        ctx.save(); ctx.save(); ctx.translate(cx, cy + (1 - lv) * ry * 0.2); SCs(ctx, r2x, r2y); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.clip()
        ctx.set_source_rgba(1, 1, 1, 0.08 * a); ctx.set_line_width(3)
        for k in range(5):
            yy = cy - ry * 0.5 + k * ry * 0.25
            ctx.move_to(cx - rx * 0.7 + 40 * math.sin(t * 0.4 + k), yy); ctx.line_to(cx - rx * 0.2 + 40 * math.sin(t * 0.4 + k), yy); ctx.stroke()
        if rip > 0:
            for k in range(3):
                q = (t * 0.25 + k / 3) % 1
                ctx.set_source_rgba(1, 1, 1, 0.22 * (1 - q) * rip * a); ctx.set_line_width(2.5)
                ctx.save(); ctx.translate(cx + rx * 0.15, cy); SCs(ctx, rx * 0.6 * q + 1, ry * 0.6 * q + 1); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.stroke()
        ctx.restore()
    if glow_ > 0: glow(ctx, cx, cy, rx * 1.2, WATER2, 0.25 * glow_ * a)
    ctx.restore()


def river_path(ctx, pts):
    ctx.move_to(*pts[0])
    for k in range(1, len(pts) - 2, 3):
        ctx.curve_to(*pts[k], *pts[k + 1], *pts[k + 2])


def bez(pts, u):
    """point on the multi-segment cubic used by river_path; u in 0..1"""
    nseg = (len(pts) - 1) // 3
    s = min(nseg - 1, int(u * nseg)); v = u * nseg - s
    p0, p1, p2, p3 = pts[3 * s], pts[3 * s + 1], pts[3 * s + 2], pts[3 * s + 3]
    x = (1 - v) ** 3 * p0[0] + 3 * (1 - v) ** 2 * v * p1[0] + 3 * (1 - v) * v * v * p2[0] + v ** 3 * p3[0]
    y = (1 - v) ** 3 * p0[1] + 3 * (1 - v) ** 2 * v * p1[1] + 3 * (1 - v) * v * v * p2[1] + v ** 3 * p3[1]
    return x, y


RIVER_PTS = [(1250, 380), (1350, 520), (1180, 640), (1300, 760), (1420, 880), (1700, 940), (1760, 1180)]


def river(ctx, t, a=1.0, width=110, flow=1.0, pts=None, items=0, item_col=None, speed=0.08, grow=1.0, item_kind="pay"):
    """a flowing river drawn along pts; items float down it"""
    if a <= 0 or grow <= 0: return
    pts = pts or RIVER_PTS
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # banks
    ctx.set_source_rgba(*EARTH[:3], a); ctx.set_line_width(width * 1.35 * grow); river_path(ctx, pts); ctx.stroke()
    ctx.set_source_rgba(*WATER_D[:3], a); ctx.set_line_width(width * grow); river_path(ctx, pts); ctx.stroke()
    ctx.set_source_rgba(*WATER[:3], a); ctx.set_line_width(width * 0.78 * grow); river_path(ctx, pts); ctx.stroke()
    # moving streaks
    ctx.set_source_rgba(1, 1, 1, 0.22 * a * flow); ctx.set_line_width(max(1.5, 3 * grow))
    for k, off in enumerate((-0.25, 0.0, 0.25)):
        ctx.save(); ctx.translate(off * width * grow * 0.6, 0)
        ctx.set_dash([26, 70], -(t * 260 * flow + k * 40)); river_path(ctx, pts); ctx.stroke(); ctx.restore()
    ctx.set_dash([])
    ctx.restore()
    for k in range(items):
        u = ((t * speed * flow + k / max(1, items)) % 1.0)
        x, y = bez(pts, u)
        off = math.sin(k * 2.7) * width * 0.22 * grow
        fa = a * min(1, u * 8) * min(1, (1 - u) * 8)
        if item_kind == "pay": pay_chip(ctx, x + off, y, 0.8 + 0.4 * grow, fa, math.sin(t + k) * 0.2, item_col)
        else: payment_dot(ctx, x + off, y, 7 * grow, fa, item_col)


def pay_chip(ctx, x, y, s, a=1.0, rot=0.0, col=None):
    """a tiny payment slip: a rounded card with a rupee sign and a tick"""
    if a <= 0: return
    col = col or WHITE
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); SCs(ctx, s)
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); rrect(ctx, -20, -11, 44, 26, 7); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -22, -13, 44, 26, 7); ctx.fill()
    ctx.set_source_rgba(*GREEN[:3], a); ctx.arc(10, 0, 7, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(2.2); ctx.move_to(6.5, 0); ctx.line_to(9.5, 3); ctx.line_to(14, -3); ctx.stroke()
    font(ctx, 18, "Black"); rtext(ctx, "₹", -12, 6, A_(INK, a), align="center")
    ctx.restore()


def payment_dot(ctx, x, y, r, a=1.0, col=None):
    if a <= 0: return
    col = col or WHITE
    ctx.set_source_rgba(*col[:3], a); ctx.arc(x, y, r, 0, 6.283); ctx.fill()


def banknote(ctx, cx, cy, s, a=1.0, rot=0.0, denom="500", col=None, fake=False, ghost=0.0):
    """a banknote about 2s wide and s tall with its value"""
    if a <= 0: return
    col = col or NOTE_COL.get(denom, N500)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -s + 4, -s / 2 + 5, 2 * s, s, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -s, -s / 2, 2 * s, s, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a); ctx.set_line_width(max(1, s * 0.03)); rrect(ctx, -s * 0.9, -s * 0.4, 1.8 * s, 0.8 * s, s * 0.05); ctx.stroke()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.35)[:3], 0.8 * a); ctx.new_path(); ctx.arc(s * 0.35, 0, s * 0.28, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.45)[:3], a); ctx.rectangle(-s * 0.08, -s / 2, s * 0.05, s); ctx.fill()
    font(ctx, s * 0.36, "Black"); rtext(ctx, "₹" + denom, -s * 0.82, s * 0.32, A_(mixc(col, INK, 0.6), a))
    font(ctx, s * 0.22, "Black"); text(ctx, denom, s * 0.86, -s * 0.18, A_(mixc(col, INK, 0.6), a), align="right")
    if fake:
        ctx.set_source_rgba(*CORAL[:3], 0.85 * a); ctx.set_line_width(s * 0.06); rrect(ctx, -s, -s / 2, 2 * s, s, s * 0.06); ctx.stroke()
    if ghost > 0:
        ctx.set_source_rgba(*hexc("0B1426")[:3], ghost * a); rrect(ctx, -s, -s / 2, 2 * s, s, s * 0.06); ctx.fill()
    ctx.restore()


def note_stack(ctx, cx, base, n, s, a=1.0, denom="500", p=1.0, lean=0.0):
    """n notes stacked flat (seen edge-on) from base upward; returns top y"""
    k_show = int(math.ceil(n * clamp(p)))
    col = NOTE_COL.get(denom, N500); h = s * 0.12
    for k in range(k_show):
        y = base - k * h
        x = cx + math.sin(k * 1.7) * s * 0.05 + lean * k
        ctx.set_source_rgba(*mixc(col, INK, 0.25 if k % 2 else 0.1)[:3], a); rrect(ctx, x - s, y - h, 2 * s, h, 2); ctx.fill()
    if k_show:
        banknote(ctx, cx + lean * (k_show - 1), base - k_show * h - s * 0.02, s, a, 0.0, denom)
    return base - k_show * h


def wallet(ctx, cx, cy, s, a=1.0, open_=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy)
    if open_ > 0:
        for k in range(3):
            banknote(ctx, -s * 0.2 + k * s * 0.15, -s * 0.38 - k * 6 - open_ * s * 0.25, s * 0.45, a, -0.15 + k * 0.12, ("500", "200", "100")[k])
    ctx.set_source_rgba(*hexc("5A3B26")[:3], a); rrect(ctx, -s * 0.7, -s * 0.45, 1.4 * s, 0.9 * s, s * 0.12); ctx.fill()
    ctx.set_source_rgba(*hexc("7A5236")[:3], a); rrect(ctx, -s * 0.7, -s * 0.45, 1.4 * s, 0.38 * s, s * 0.12); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.arc(s * 0.5, -s * 0.07, s * 0.07, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.set_line_width(2); ctx.set_dash([6, 5]); rrect(ctx, -s * 0.62, -s * 0.37, 1.24 * s, 0.74 * s, s * 0.08); ctx.stroke(); ctx.set_dash([])
    ctx.restore()


def cash_drawer(ctx, cx, base, s, a=1.0, open_=0.0):
    """a shop counter with a cash drawer that slides open to show notes"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B4A2E")[:3], a); ctx.rectangle(cx - s, base - s * 0.9, 2 * s, s * 0.9); ctx.fill()
    ctx.set_source_rgba(*hexc("8A6440")[:3], a); ctx.rectangle(cx - s * 1.08, base - s * 0.98, 2.16 * s, s * 0.12); ctx.fill()
    dy = base - s * 0.62 + open_ * s * 0.18
    ctx.set_source_rgba(*hexc("3A2A1C")[:3], a); ctx.rectangle(cx - s * 0.8, dy - s * 0.02, 1.6 * s, s * 0.32 + open_ * s * 0.1); ctx.fill()
    if open_ > 0:
        for k, d in enumerate(("500", "200", "100", "50")):
            ctx.set_source_rgba(*NOTE_COL[d][:3], a); ctx.rectangle(cx - s * 0.74 + k * s * 0.38, dy + s * 0.02, s * 0.32, s * 0.1 * open_ + 4); ctx.fill()
    ctx.set_source_rgba(*hexc("A07A50")[:3], a); ctx.rectangle(cx - s * 0.8, dy + s * 0.12 + open_ * s * 0.1, 1.6 * s, s * 0.2); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); rrect(ctx, cx - s * 0.15, dy + s * 0.18 + open_ * s * 0.1, s * 0.3, s * 0.06, 3); ctx.fill()


def steel_tin(ctx, cx, base, s, a=1.0, lid=0.0, label=None):
    """a round steel tin kept at home, with cash inside when the lid lifts"""
    if a <= 0: return
    w, h = s * 1.2, s * 0.9
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *hexc("7E8A9C")[:3], a); g.add_color_stop_rgba(0.4, *hexc("D9E0EA")[:3], a); g.add_color_stop_rgba(1, *hexc("6C7789")[:3], a)
    ctx.set_source(g); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.save(); ctx.translate(cx, base); SCs(ctx, w / 2, s * 0.12); ctx.arc(0, 0, 1, 0, math.pi); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*hexc("2A3346")[:3], a); ctx.save(); ctx.translate(cx, base - h); SCs(ctx, w / 2, s * 0.12); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    if lid > 0:
        for k in range(4):
            banknote(ctx, cx - s * 0.25 + k * s * 0.16, base - h - s * 0.06 - k * 4, s * 0.28, a * clamp(lid * 2), -0.3 + k * 0.2, ("500", "500", "200", "100")[k])
    ly = base - h - lid * s * 0.55; lx = cx + lid * s * 0.45
    ctx.save(); ctx.translate(lx, ly); ctx.rotate(lid * 0.5)
    gl = cairo.LinearGradient(-w / 2, 0, w / 2, 0)
    gl.add_color_stop_rgba(0, *hexc("7E8A9C")[:3], a); gl.add_color_stop_rgba(0.4, *hexc("D9E0EA")[:3], a); gl.add_color_stop_rgba(1, *hexc("6C7789")[:3], a)
    ctx.set_source(gl); ctx.save(); SCs(ctx, w / 2 + 4, s * 0.13); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*hexc("9AA6B8")[:3], a); ctx.rectangle(-w / 2 - 4, -s * 0.1, w + 8, s * 0.1); ctx.fill()
    ctx.restore()
    if label:
        font(ctx, s * 0.16, "Black"); text(ctx, label, cx, base - h * 0.45, A_(INK, a), align="center", spacing=2)


def tank(ctx, cx, base, w, h, frac, a=1.0, t=0.0, label=None, col=None):
    """a glass measuring tank filled to frac with water"""
    if a <= 0: return
    col = col or WATER
    ctx.set_source_rgba(1, 1, 1, 0.06 * a); rrect(ctx, cx - w / 2, base - h, w, h, 10); ctx.fill()
    fh = h * clamp(frac)
    if fh > 0:
        ctx.save(); rrect(ctx, cx - w / 2 + 4, base - h, w - 8, h - 4, 8); ctx.clip()
        g = cairo.LinearGradient(0, base - fh, 0, base)
        g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.25)[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.35)[:3], a)
        ctx.set_source(g); ctx.move_to(cx - w / 2, base)
        for x in range(int(cx - w / 2), int(cx + w / 2) + 6, 6): ctx.line_to(x, base - fh + 3 * math.sin(x * 0.08 + t * 3))
        ctx.line_to(cx + w / 2, base); ctx.close_path(); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(3); rrect(ctx, cx - w / 2, base - h, w, h, 10); ctx.stroke()
    ctx.set_line_width(2)
    for k in range(1, 5):
        ctx.move_to(cx - w / 2, base - h * k / 5); ctx.line_to(cx - w / 2 + 14, base - h * k / 5); ctx.stroke()
    if label:
        font(ctx, 22, "Bold"); text(ctx, label, cx, base + 34, A_(WHITE, a), align="center", spacing=2)


def drop_fall(ctx, x, y, r, a=1.0, col=None):
    if a <= 0: return
    col = col or WATER2
    ctx.set_source_rgba(*col[:3], a); ctx.move_to(x, y - r * 1.8)
    ctx.curve_to(x + r * 0.2, y - r, x + r, y - r * 0.3, x + r, y + r * 0.2)
    ctx.arc(x, y + r * 0.2, r, 0, math.pi); ctx.curve_to(x - r, y - r * 0.3, x - r * 0.2, y - r, x, y - r * 1.8); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.arc(x - r * 0.35, y, r * 0.22, 0, 6.283); ctx.fill()


def ripple_cover(ctx, old, new, p, bg):
    """transition: a drop falls, then a wavy ring of water spreads out and reveals the new scene"""
    bg(ctx); ctx.set_source(old); ctx.paint()
    cx, cy = W / 2, H / 2 + 40
    pd = clamp(p / 0.25)
    if p < 0.25:
        drop_fall(ctx, cx, -60 + (cy + 60) * pd * pd, 26, 1.0)
        return
    q = eo3(clamp((p - 0.25) / 0.75))
    R = 40 + q * 1250
    ctx.save(); ctx.new_path()
    n = 90
    for k in range(n + 1):
        ang = k / n * 6.283
        rr = R * (1 + 0.025 * math.sin(ang * 9 + q * 12))
        x = cx + rr * math.cos(ang); y = cy + rr * math.sin(ang) * 0.82
        if k == 0: ctx.move_to(x, y)
        else: ctx.line_to(x, y)
    ctx.close_path(); ctx.clip(); ctx.set_source(new); ctx.paint(); ctx.restore()
    for k in range(4):
        rr = R + 30 + k * 60
        fa = (1 - q) * (1 - k * 0.22)
        if fa <= 0: continue
        ctx.set_source_rgba(*WATER2[:3], 0.7 * fa); ctx.set_line_width(10 - k * 2)
        ctx.save(); ctx.translate(cx, cy); SCs(ctx, rr, rr * 0.82); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.35 * fa); ctx.set_line_width(2)
        ctx.save(); ctx.translate(cx, cy - 4); SCs(ctx, rr - 6, (rr - 6) * 0.82); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.stroke()


def no_icon(ctx, kind, x, y, s, a=1.0, cross=0.0, col=WHITE):
    """small line icons: phone, signal, bank, lock; cross draws a coral strike"""
    if a <= 0: return
    ctx.save(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, s * 0.07)); ctx.new_path()
    if kind == "phone":
        rrect(ctx, x - s * 0.28, y - s * 0.48, s * 0.56, s * 0.96, s * 0.08); ctx.stroke()
        ctx.arc(x, y + s * 0.36, s * 0.04, 0, 6.283); ctx.fill()
    elif kind == "signal":
        for k in range(4):
            hh = s * (0.2 + 0.2 * k); ctx.rectangle(x - s * 0.42 + k * s * 0.24, y + s * 0.4 - hh, s * 0.14, hh); ctx.fill()
    elif kind == "bank":
        ctx.move_to(x - s * 0.5, y - s * 0.15); ctx.line_to(x, y - s * 0.48); ctx.line_to(x + s * 0.5, y - s * 0.15); ctx.close_path(); ctx.fill()
        for k in range(4): ctx.rectangle(x - s * 0.4 + k * s * 0.25, y - s * 0.08, s * 0.08, s * 0.4); ctx.fill()
        ctx.rectangle(x - s * 0.5, y + s * 0.36, s, s * 0.08); ctx.fill()
    elif kind == "lock":
        rrect(ctx, x - s * 0.34, y - s * 0.05, s * 0.68, s * 0.5, s * 0.06); ctx.fill()
        ctx.new_path(); ctx.arc(x, y - s * 0.08, s * 0.22, math.pi, 0); ctx.stroke()
    ctx.new_path()
    if cross > 0:
        c = clamp(cross)
        ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(max(3, s * 0.1)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x - s * 0.55, y - s * 0.55); ctx.line_to(x - s * 0.55 + s * 1.1 * c, y - s * 0.55 + s * 1.1 * c); ctx.stroke()
    ctx.restore()


def tea_glass(ctx, x, base, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.move_to(x - s * 0.3, base - s); ctx.line_to(x + s * 0.3, base - s); ctx.line_to(x + s * 0.22, base); ctx.line_to(x - s * 0.22, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("B9793A")[:3], a); ctx.move_to(x - s * 0.27, base - s * 0.75); ctx.line_to(x + s * 0.27, base - s * 0.75); ctx.line_to(x + s * 0.22, base); ctx.line_to(x - s * 0.22, base); ctx.close_path(); ctx.fill()


def bus_ticket(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("F2E3B6")[:3], a); rrect(ctx, x - s * 0.5, y - s * 0.3, s, s * 0.6, 4); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.5 * a)
    for k in range(3): ctx.rectangle(x - s * 0.36, y - s * 0.15 + k * s * 0.12, s * (0.5 - 0.1 * k), 3); ctx.fill()


def grocery_bag(ctx, x, base, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("C9A46A")[:3], a); ctx.move_to(x - s * 0.4, base - s * 0.8); ctx.line_to(x + s * 0.4, base - s * 0.8); ctx.line_to(x + s * 0.34, base); ctx.line_to(x - s * 0.34, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*GREEN[:3], a); ctx.arc(x - s * 0.12, base - s * 0.86, s * 0.14, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.arc(x + s * 0.12, base - s * 0.9, s * 0.13, 0, 6.283); ctx.fill()
