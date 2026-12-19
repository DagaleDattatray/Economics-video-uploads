import math, cairo
from common import *
from fx import rtext, rw

PAPER = hexc("EEE8D8"); PAPER_D = hexc("C9C0A8"); PAPER_S = hexc("A9B6C8")
WATER = hexc("2D5F8F"); WATER_D = hexc("173A60"); WATER_L = hexc("7FB2DE")
STONE = hexc("6E7684"); STONE_D = hexc("464C57")
KERB = hexc("3A465C"); ROAD = hexc("222C3E")


def _r(k, s=0):
    x = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return x - math.floor(x)


def SCx(ctx, sx, sy):
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)


def wave_y(x, t, y, amp=6.0):
    return y + amp * math.sin(x * 0.012 + t * 2.4) + amp * 0.5 * math.sin(x * 0.031 - t * 3.1)


def stream(ctx, t, x0, x1, y, h, a=1.0, flow=1.0, rain_=0.0):
    """a rain-fed stream running left to right: wavy top edge at y, depth h, moving streaks and rain rings"""
    if a <= 0: return
    ctx.new_path(); ctx.move_to(x0, y + h)
    n = 40
    for k in range(n + 1):
        x = mix(x0, x1, k / n); ctx.line_to(x, wave_y(x, t, y))
    ctx.line_to(x1, y + h); ctx.close_path()
    g = cairo.LinearGradient(0, y - 10, 0, y + h)
    g.add_color_stop_rgba(0, *WATER[:3], 0.95 * a); g.add_color_stop_rgba(1, *WATER_D[:3], 0.95 * a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(3)
    for k in range(46):
        yy = y + 10 + _r(k, 1) * (h - 16); ln = 40 + 80 * _r(k, 2)
        xx = x0 + ((_r(k, 3) * (x1 - x0) + t * 140 * flow * (0.6 + 0.8 * _r(k, 4))) % (x1 - x0 + 200)) - 100
        ctx.set_source_rgba(*WATER_L[:3], 0.22 * a); ctx.new_path(); ctx.move_to(xx, yy); ctx.line_to(xx + ln, yy); ctx.stroke()
    if rain_ > 0:
        ctx.set_line_width(2)
        for k in range(30):
            ph = (t * 1.3 + _r(k, 5)) % 1.0
            xx = mix(x0, x1, _r(k, 6)); yy = y + 12 + _r(k, 7) * (h - 24)
            ctx.set_source_rgba(*WATER_L[:3], 0.4 * (1 - ph) * a * rain_); ctx.new_path(); ctx.save(); ctx.translate(xx, yy); SCx(ctx, 1, 0.35)
            ctx.arc(0, 0, 4 + 30 * ph, 0, 6.283); ctx.restore(); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.set_source_rgba(*WATER_L[:3], 0.55 * a); ctx.set_line_width(3)
    for k in range(n + 1):
        x = mix(x0, x1, k / n)
        if k == 0: ctx.move_to(x, wave_y(x, t, y))
        else: ctx.line_to(x, wave_y(x, t, y))
    ctx.stroke()


def kerb(ctx, x0, x1, y, a=1.0):
    """road above, kerb stones along the stream bank"""
    if a <= 0: return
    ctx.set_source_rgba(*ROAD[:3], a); ctx.new_path(); ctx.rectangle(x0, y - 140, x1 - x0, 120); ctx.fill()
    ctx.set_source_rgba(*KERB[:3], a)
    for k in range(int((x1 - x0) / 90) + 1):
        ctx.new_path(); rrect(ctx, x0 + k * 90, y - 26, 84, 26, 4); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.set_line_width(4); ctx.set_dash([40, 40])
    ctx.new_path(); ctx.move_to(x0, y - 80); ctx.line_to(x1, y - 80); ctx.stroke(); ctx.set_dash([])


def stone(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.new_path(); ctx.move_to(x - s, y + s * 0.2)
    ctx.curve_to(x - s * 0.9, y - s * 0.6, x - s * 0.2, y - s * 0.8, x + s * 0.3, y - s * 0.65)
    ctx.curve_to(x + s * 0.9, y - s * 0.5, x + s, y - s * 0.1, x + s, y + s * 0.2); ctx.close_path()
    g = cairo.LinearGradient(0, y - s, 0, y + s * 0.2)
    g.add_color_stop_rgba(0, *STONE[:3], a); g.add_color_stop_rgba(1, *STONE_D[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.new_path(); ctx.arc(x - s * 0.3, y - s * 0.45, s * 0.18, 0, 6.283); ctx.fill()


def paper_boat(ctx, x, y, s, a=1.0, sink=0.0, tilt=0.0, soak=0.0, col=None, glow_=0.0, mark=None):
    """a folded paper boat sitting on the water line y (x = centre). sink 0..1 drowns it, soak greys it.
    The part below the water line is clipped, so call it after the stream."""
    if a <= 0 or s <= 1: return
    col = col or PAPER
    c = mixc(col, PAPER_S, 0.7 * soak); cd = mixc(PAPER_D, hexc("6F7E93"), 0.7 * soak)
    if glow_ > 0:
        g = cairo.RadialGradient(x, y - s * 0.4, 2, x, y - s * 0.4, s * 1.6)
        g.add_color_stop_rgba(0, *AMBER[:3], 0.35 * glow_ * a); g.add_color_stop_rgba(1, *AMBER[:3], 0)
        ctx.set_source(g); ctx.new_path(); ctx.arc(x, y - s * 0.4, s * 1.6, 0, 6.283); ctx.fill()
    ctx.save()
    ctx.new_path(); ctx.rectangle(x - s * 3, y - s * 3, s * 6, s * 3 + s * 0.12); ctx.clip()
    ctx.translate(x, y + sink * s * 1.1); ctx.rotate(tilt + sink * 0.35)
    # hull
    ctx.new_path(); ctx.move_to(-s, -s * 0.32); ctx.line_to(s, -s * 0.32); ctx.line_to(s * 0.62, s * 0.12); ctx.line_to(-s * 0.62, s * 0.12); ctx.close_path()
    ctx.set_source_rgba(*cd[:3], a); ctx.fill()
    # sail (big centre triangle) and side flaps
    ctx.new_path(); ctx.move_to(-s * 0.55, -s * 0.32); ctx.line_to(0, -s * 1.05); ctx.line_to(s * 0.55, -s * 0.32); ctx.close_path()
    ctx.set_source_rgba(*c[:3], a); ctx.fill()
    ctx.new_path(); ctx.move_to(-s, -s * 0.32); ctx.line_to(-s * 0.55, -s * 0.32); ctx.line_to(-s * 0.28, -s * 0.7); ctx.close_path()
    ctx.set_source_rgba(*mixc(c, cd, 0.4)[:3], a); ctx.fill()
    ctx.new_path(); ctx.move_to(s, -s * 0.32); ctx.line_to(s * 0.55, -s * 0.32); ctx.line_to(s * 0.28, -s * 0.7); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(cd, INK, 0.3)[:3], 0.5 * a); ctx.set_line_width(max(1, s * 0.04))
    ctx.new_path(); ctx.move_to(0, -s * 1.05); ctx.line_to(0, -s * 0.32); ctx.stroke()
    if mark:
        font(ctx, s * 0.32, "Black"); text(ctx, mark, 0, -s * 0.4, A_(INK, a), align="center")
    ctx.restore()
    if sink > 0.05 and sink < 0.95:
        ctx.set_source_rgba(*WATER_L[:3], 0.6 * a * math.sin(sink * math.pi)); ctx.set_line_width(2)
        for k in range(3):
            ctx.new_path(); ctx.save(); ctx.translate(x, y + 2); SCx(ctx, 1, 0.3); ctx.arc(0, 0, s * (0.6 + 0.5 * k) * sink + 4, 0, 6.283); ctx.restore(); ctx.stroke()


def flat_paper(ctx, x, y, s, a=1.0, fold=0.0, rot=0.0):
    """a square sheet that folds up into a boat: fold 0 = flat sheet, 1 = boat outline"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    f = clamp(fold)
    w = mix(s * 1.3, s * 2.0, f); top = mix(-s * 1.3, -s * 1.05, f); mid = mix(-s * 0.0, -s * 0.32, f)
    ctx.new_path(); ctx.move_to(-w / 2, mid); ctx.line_to(-w / 2 * mix(1, 0.55, f), mix(top, -s * 0.32, f)); ctx.line_to(0, top)
    ctx.line_to(w / 2 * mix(1, 0.55, f), mix(top, -s * 0.32, f)); ctx.line_to(w / 2, mid)
    ctx.line_to(w / 2 * mix(1, 0.62, f), mix(s * 0.0, s * 0.12, f) + (1 - f) * s * 0.0); ctx.line_to(-w / 2 * mix(1, 0.62, f), mix(0, s * 0.12, f))
    ctx.close_path(); ctx.set_source_rgba(*PAPER[:3], a); ctx.fill()
    ctx.set_source_rgba(*PAPER_D[:3], 0.8 * a); ctx.set_line_width(2)
    ctx.new_path(); ctx.move_to(0, top); ctx.line_to(0, mid); ctx.stroke()
    ctx.restore()


def boat_strip(ctx, x0, y0, n, per_row, gap, s, p, a=1.0, hi_from=10**9, t=0.0):
    """rows of small boats that pop in left to right; boats with index >= hi_from glow amber"""
    if a <= 0: return
    for k in range(n):
        q = clamp((p * (n + 8) - k) / 6)
        if q <= 0: continue
        r, c = divmod(k, per_row)
        x = x0 + c * gap; y = y0 + r * gap * 0.9 + 3 * math.sin(t * 2 + k)
        hi = k >= hi_from
        paper_boat(ctx, x, y, s * mix(0.3, 1.0, eo3(q)), a * q, col=AMBER2 if hi else PAPER, glow_=1.0 if hi else 0.0)


def cert(ctx, cx, cy, w, h, a=1.0, rows=(), stamp_p=0.0, title="RECOGNISED STARTUP"):
    """a certificate card: title band, rows of (text, tick progress), and a round stamp"""
    if a <= 0: return
    x0, y0 = cx - w / 2, cy - h / 2
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.new_path(); rrect(ctx, x0 + 10, y0 + 14, w, h, 18); ctx.fill()
    ctx.set_source_rgba(*hexc("F4EFE2")[:3], a); ctx.new_path(); rrect(ctx, x0, y0, w, h, 18); ctx.fill()
    ctx.set_source_rgba(*hexc("C9A24A")[:3], a); ctx.set_line_width(4); ctx.new_path(); rrect(ctx, x0 + 14, y0 + 14, w - 28, h - 28, 12); ctx.stroke()
    font(ctx, 22, "Bold"); text(ctx, "GOVERNMENT TEST", cx, y0 + 62, A_(hexc("7A6A45"), a), align="center", spacing=6)
    font(ctx, 38, "Black"); text(ctx, title, cx, y0 + 112, A_(INK, a), align="center", spacing=2)
    for k, (s, p) in enumerate(rows):
        yy = y0 + 180 + k * 78
        ctx.set_source_rgba(*hexc("D8D0BC")[:3], a); ctx.new_path(); rrect(ctx, x0 + 40, yy - 30, 52, 52, 10); ctx.fill()
        if p > 0:
            from fx import tick_mark
            tick_mark(ctx, x0 + 66, yy - 4, 40, p, col=hexc("2E9B57"))
        font(ctx, 28, "Bold"); text(ctx, s, x0 + 116, yy + 6, A_(INK, a * (0.45 + 0.55 * clamp(p * 3))))
    if stamp_p > 0:
        sp = clamp(stamp_p); sc = mix(1.8, 1.0, eo3(sp))
        ctx.save(); ctx.translate(x0 + w - 110, y0 + h - 88); ctx.rotate(-0.2); SCx(ctx, sc, sc)
        col = hexc("C0392B")
        ctx.set_source_rgba(*col[:3], 0.85 * a * sp); ctx.set_line_width(6); ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.283); ctx.stroke()
        ctx.set_line_width(2); ctx.new_path(); ctx.arc(0, 0, 58, 0, 6.283); ctx.stroke()
        font(ctx, 22, "Black"); text(ctx, "DPIIT", 0, -6, A_(col, 0.9 * a * sp), align="center", spacing=3)
        font(ctx, 15, "Bold"); text(ctx, "RECOGNISED", 0, 20, A_(col, 0.9 * a * sp), align="center", spacing=2)
        ctx.restore()


def growth_lines(ctx, x, y, w, h, pa, ps, a=1.0):
    """two lines over time: a startup that hopes to grow very fast (amber, pa) and a corner shop that grows steadily (slate, ps)"""
    if a <= 0: return
    ctx.set_source_rgba(*MUTED[:3], 0.6 * a); ctx.set_line_width(3)
    ctx.new_path(); ctx.move_to(x, y - h); ctx.line_to(x, y); ctx.line_to(x + w, y); ctx.stroke()
    n = 50
    ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if ps > 0:
        ctx.set_source_rgba(*SLATE[:3], a); ctx.new_path()
        for k in range(int(n * clamp(ps)) + 1):
            u = k / n; ctx.line_to(x + u * w, y - 30 - 50 * u)
        ctx.stroke()
    if pa > 0:
        ctx.set_source_rgba(*AMBER[:3], a); ctx.new_path()
        for k in range(int(n * clamp(pa)) + 1):
            u = k / n; ctx.line_to(x + u * w, y - 20 - (h - 40) * (u ** 3.2))
        ctx.stroke()


def paperfold_cover(ctx, old, new, p, bg):
    """transition: the old frame shrinks into a sheet of paper, its corners fold down into a paper boat,
    the boat sails off on a line of water, and the new frame unfolds from a small sheet at the centre"""
    bg(ctx)
    cx, cy = W / 2, H / 2
    def sheet(src, sc, rot, a, fold=0.0):
        if a <= 0 or sc <= 0.01: return
        w, h = W * sc, H * sc
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
        ctx.push_group()
        # paper edge and shadow
        ctx.set_source_rgba(0, 0, 0, 0.35); rrect(ctx, -w / 2 + 10, -h / 2 + 16, w, h, 6); ctx.fill()
        ctx.set_source_rgba(*PAPER[:3], 1); rrect(ctx, -w / 2 - 12, -h / 2 - 12, w + 24, h + 24, 8); ctx.fill()
        ctx.save(); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.clip()
        ctx.translate(-w / 2, -h / 2); ctx.scale(sc, sc); ctx.set_source(src); ctx.paint(); ctx.restore()
        if fold > 0:
            # top corners fold down to the centre line, showing the paper back
            fy = h * 0.62 * fold
            for side in (-1, 1):
                xe = side * (w / 2 + 12)
                ctx.new_path(); ctx.move_to(xe, -h / 2 - 12); ctx.line_to(0, -h / 2 - 12); ctx.line_to(xe, -h / 2 - 12 + fy); ctx.close_path()
                ctx.set_source_rgba(*hexc("0B1222")[:3], 1); ctx.fill()
                T = -h / 2 - 12; dx, dy = xe, fy; vv = dx * dx + dy * dy
                k_ = (xe * dx) / vv if vv > 0 else 0
                rx, ry = 2 * k_ * dx - xe, T + 2 * k_ * dy
                ctx.new_path(); ctx.move_to(0, T); ctx.line_to(xe, T + fy); ctx.line_to(rx, ry); ctx.close_path()
                g = cairo.LinearGradient(0, T, rx, ry)
                g.add_color_stop_rgba(0, *PAPER[:3], 1); g.add_color_stop_rgba(1, *PAPER_D[:3], 1)
                ctx.set_source(g); ctx.fill_preserve()
                ctx.set_source_rgba(*hexc("8D8470")[:3], 0.8); ctx.set_line_width(2); ctx.stroke()
            # bottom strip folds up
            bh = h * 0.3 * fold
            ctx.new_path(); ctx.rectangle(-w / 2 - 12, h / 2 + 12 - bh, w + 24, bh)
            ctx.set_source_rgba(*PAPER_S[:3], 1); ctx.fill()
            ctx.set_source_rgba(*hexc("8D8470")[:3], 0.7); ctx.set_line_width(2)
            ctx.new_path(); ctx.move_to(-w / 2 - 12, h / 2 + 12 - bh); ctx.line_to(w / 2 + 12, h / 2 + 12 - bh); ctx.stroke()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        ctx.restore()
    # 1: old frame shrinks to a sheet (0 - 0.3), 2: folds (0.25 - 0.45), 3: becomes a boat that sails off (0.42 - 0.7)
    sh = eio(clamp(p / 0.3)); fo = eio(clamp((p - 0.25) / 0.2)); bt = clamp((p - 0.42) / 0.06)
    sheet(old, mix(1.0, 0.42, sh), -0.04 * sh, 1 - bt, fo)
    if p > 0.4:
        wa = clamp((p - 0.4) / 0.08) * (1 - clamp((p - 0.72) / 0.08))
        ctx.set_source_rgba(*WATER[:3], 0.9 * wa); ctx.set_line_width(5)
        ctx.new_path()
        for k in range(0, W + 20, 20):
            y = cy + 150 + 8 * math.sin(k * 0.02 + p * 30)
            (ctx.move_to if k == 0 else ctx.line_to)(k, y)
        ctx.stroke()
        sail = eio(clamp((p - 0.5) / 0.22))
        bx = mix(cx, W + 400, sail)
        paper_boat(ctx, bx, cy + 150 + 8 * math.sin(bx * 0.02 + p * 30), 230, bt, tilt=0.06 * math.sin(p * 40), glow_=0.3)
    # 4: the new frame unfolds from a small sheet
    nu = eio(clamp((p - 0.62) / 0.38))
    if nu > 0:
        sheet(new, mix(0.3, 1.0, nu), 0.03 * (1 - nu), clamp(nu * 3))
