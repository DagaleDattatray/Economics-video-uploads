# Drawn objects for video 02 (all original vector drawings)
import math, json, cairo
import numpy as np
from common import *
from fx import rtext, rw

CCOLS = [hexc("E0913A"), hexc("3E6FB8"), hexc("2FA894"), hexc("C9545A"), hexc("7C68C9"), hexc("D9B24A")]

def container(ctx, x, y, w, h, col, a=1.0, label=None):
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, w, h, 3); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.22 * a); ctx.set_line_width(2)
    n = max(3, int(w / 16))
    for k in range(1, n):
        xx = x + w * k / n; ctx.move_to(xx, y + 4); ctx.line_to(xx, y + h - 4)
    ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.rectangle(x, y, w, 3); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.rectangle(x, y + h - 4, w, 4); ctx.fill()
    if label:
        font(ctx, h * 0.42, "Black"); text(ctx, label, x + w / 2, y + h * 0.66, (1, 1, 1, 0.9 * a), align="center")

def ship(ctx, x, y, s, a=1.0, stack=None):
    """x,y = waterline left; s = scale (1 => 700px long)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_source_rgba(*hexc("1E2E4F")[:3], a)
    ctx.move_to(0, -60); ctx.line_to(700, -60); ctx.line_to(660, 30); ctx.line_to(40, 30); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], 0.85 * a); ctx.move_to(14, -6); ctx.line_to(686, -6); ctx.line_to(672, 22); ctx.line_to(30, 22); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("D8DEE9")[:3], a); rrect(ctx, 560, -150, 90, 92, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("0D1830")[:3], a)
    for k in range(3): ctx.rectangle(572 + k * 26, -136, 16, 12); ctx.fill()
    ctx.set_source_rgba(*hexc("D8DEE9")[:3], a); ctx.rectangle(600, -190, 14, 40); ctx.fill()
    st = stack if stack is not None else [(i, j) for i in range(8) for j in range(3)]
    for (i, j) in st:
        container(ctx, 40 + i * 64, -60 - (j + 1) * 34, 60, 32, CCOLS[(i * 3 + j * 5) % 6], a)
    ctx.restore()

def water(ctx, y, t, a=1.0):
    g = cairo.LinearGradient(0, y, 0, H)
    g.add_color_stop_rgba(0, *hexc("12305A")[:3], 0.9 * a); g.add_color_stop_rgba(1, *hexc("081428")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, y, W + 800, H - y + 400); ctx.fill()
    ctx.set_line_width(2)
    for k in range(7):
        yy = y + 14 + k * 26; ctx.set_source_rgba(1, 1, 1, (0.10 - k * 0.01) * a)
        off = (t * (30 + 8 * k)) % 120
        for xx in range(-400, W + 400, 120):
            ctx.move_to(xx + off, yy); ctx.curve_to(xx + off + 20, yy - 5, xx + off + 40, yy + 5, xx + off + 60, yy)
        ctx.stroke()

def crane(ctx, x, y, h, trolley, drop, a=1.0, col=AMBER):
    """gantry crane: legs at x..x+160, boom to the left over water. trolley = boom x position, drop = cable length"""
    ctx.save(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(10); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(x, y); ctx.line_to(x + 30, y - h); ctx.move_to(x + 160, y); ctx.line_to(x + 130, y - h); ctx.stroke()
    ctx.set_line_width(5)
    for k in range(1, 5):
        yy = y - h * k / 5; ctx.move_to(x + 6 * k / 5 * 5, yy); ctx.line_to(x + 160 - 6 * k, yy)
    ctx.stroke()
    ctx.set_line_width(14); ctx.move_to(x - 420, y - h); ctx.line_to(x + 220, y - h); ctx.stroke()
    ctx.set_line_width(4); ctx.move_to(x + 80, y - h - 110); ctx.line_to(x - 420, y - h); ctx.move_to(x + 80, y - h - 110); ctx.line_to(x + 220, y - h); ctx.stroke()
    ctx.set_line_width(10); ctx.move_to(x + 80, y - h); ctx.line_to(x + 80, y - h - 110); ctx.stroke()
    ctx.restore()
    tx = trolley
    ctx.set_source_rgba(*hexc("D8DEE9")[:3], a); rrect(ctx, tx - 26, y - h + 4, 52, 20, 4); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.7 * a); ctx.set_line_width(2)
    ctx.move_to(tx - 10, y - h + 24); ctx.line_to(tx - 30, y - h + 24 + drop); ctx.move_to(tx + 10, y - h + 24); ctx.line_to(tx + 30, y - h + 24 + drop); ctx.stroke()
    return tx, y - h + 24 + drop

def govt(ctx, cx, by, s, a=1.0, col=WHITE):
    s = max(s, 1e-3); ctx.save(); ctx.translate(cx, by); ctx.scale(max(s, 1e-3), max(s, 1e-3)); ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-110, -150); ctx.line_to(0, -210); ctx.line_to(110, -150); ctx.close_path(); ctx.fill()
    rrect(ctx, -110, -146, 220, 16, 3); ctx.fill()
    for k in range(5): rrect(ctx, -92 + k * 42, -124, 18, 100, 4); ctx.fill()
    rrect(ctx, -124, -22, 248, 22, 4); ctx.fill()
    ctx.restore()

def parcel(ctx, cx, cy, s, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_source_rgba(*hexc("C58B4E")[:3], a); ctx.move_to(-80, -30); ctx.line_to(0, -62); ctx.line_to(80, -30); ctx.line_to(0, 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("A9733E")[:3], a); ctx.move_to(-80, -30); ctx.line_to(0, 2); ctx.line_to(0, 92); ctx.line_to(-80, 60); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("8E5E31")[:3], a); ctx.move_to(80, -30); ctx.line_to(0, 2); ctx.line_to(0, 92); ctx.line_to(80, 60); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("E8C48F")[:3], 0.9 * a); ctx.set_line_width(12)
    ctx.move_to(-40, -46); ctx.line_to(40, -14); ctx.stroke()
    ctx.restore()

def door(ctx, x, y, s, open_=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_source_rgba(*hexc("2A3D63")[:3], a); rrect(ctx, -20, -340, 220, 340, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("0B1426")[:3], a); ctx.rectangle(0, -320, 180, 320); ctx.fill()
    wd = 180 * (1 - 0.6 * open_)
    ctx.set_source_rgba(*hexc("7A4E2D")[:3], a); ctx.rectangle(0, -320, wd, 320); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.set_line_width(4)
    rrect(ctx, 20 * wd / 180, -296, 140 * wd / 180, 120, 6); ctx.stroke(); rrect(ctx, 20 * wd / 180, -160, 140 * wd / 180, 140, 6); ctx.stroke()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.arc(wd - 22, -160, 8, 0, 6.283); ctx.fill()
    ctx.restore()

def bicycle(ctx, cx, cy, s, p=1.0, a=1.0, col=WHITE, spin=0.0):
    """line drawing revealed by p"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    segs = []
    def seg(path): segs.append(path)
    R = 90
    for wx in (-150, 150):
        seg(("arc", wx, 40, R))
    seg(("poly", [(-150, 40), (-40, 40), (60, -70), (-60, -70), (-150, 40)]))
    seg(("poly", [(-40, 40), (-75, -100)]))
    seg(("poly", [(60, -70), (150, 40)]))
    seg(("poly", [(60, -70), (75, -120), (120, -130)]))
    seg(("poly", [(-105, -102), (-45, -102)]))
    n = len(segs)
    for k, sg in enumerate(segs):
        q = clamp(p * n - k)
        if q <= 0: continue
        ctx.set_source_rgba(*(AMBER if k < 2 else col)[:3], a)
        if sg[0] == "arc":
            _, x, y, r = sg; ctx.new_sub_path(); ctx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 6.283 * q); ctx.stroke()
            if q >= 1:
                ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.35 * a)
                for j in range(6):
                    ang = spin + j * math.pi / 3; ctx.move_to(x, y); ctx.line_to(x + r * math.cos(ang), y + r * math.sin(ang))
                ctx.stroke(); ctx.set_line_width(9)
        else:
            pts = sg[1]; L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(L); d = tot * q
            ctx.move_to(*pts[0])
            for i in range(len(pts) - 1):
                if d <= 0: break
                u = min(1, d / L[i]); ctx.line_to(mix(pts[i][0], pts[i + 1][0], u), mix(pts[i][1], pts[i + 1][1], u)); d -= L[i]
            ctx.stroke()
    ctx.restore()

def price_tag(ctx, x, y, w, h, a=1.0, col=AMBER, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(0, 0); ctx.line_to(w - h * 0.45, 0); ctx.line_to(w, h / 2); ctx.line_to(w - h * 0.45, h); ctx.line_to(0, h); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*NAVY0[:3], a); ctx.arc(w - h * 0.42, h / 2, h * 0.09, 0, 6.283); ctx.fill()
    ctx.restore()

def person(ctx, x, y, s, col, a=1.0):
    ctx.set_source_rgba(*col[:3], a)
    ctx.arc(x, y - 1.55 * s, 0.42 * s, 0, 6.283); ctx.fill()
    rrect(ctx, x - 0.55 * s, y - 1.05 * s, 1.1 * s, 1.1 * s, 0.45 * s); ctx.fill()

def bearer(ctx, x, y, s, bend, ph, col, a=1.0):
    """walking figure carrying a pole on the shoulder. y = feet. bend 0..1 squashes under load"""
    ctx.save(); ctx.translate(x, y); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    hip = -100 + 14 * bend; sh = -200 + 34 * bend
    sw = math.sin(ph) * 28
    ctx.move_to(0, hip); ctx.line_to(sw, 0); ctx.move_to(0, hip); ctx.line_to(-sw, 0); ctx.stroke()
    ctx.move_to(0, hip); ctx.line_to(6 * bend, sh); ctx.stroke()
    ctx.move_to(4 * bend, sh + 10); ctx.line_to(28, sh - 12); ctx.stroke()
    ctx.arc(8 * bend + 4, sh - 34, 22, 0, 6.283); ctx.fill()
    ctx.restore()
    return x + 6 * bend * s, y + (sh - 18) * s

def palanquin(ctx, cx, py, s, a=1.0):
    """py = pole height"""
    ctx.save(); ctx.translate(cx, py); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_source_rgba(*hexc("8C5A2B")[:3], a); rrect(ctx, -560, -8, 1120, 16, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("7E2F3B")[:3], a); rrect(ctx, -150, -180, 300, 180, 10); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.move_to(-175, -180); ctx.curve_to(-120, -290, 120, -290, 175, -180); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.arc(0, -282, 14, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("E8C48F")[:3], 0.9 * a)
    for k in range(5):
        ctx.move_to(-130 + k * 65, -160); ctx.curve_to(-115 + k * 65, -90, -145 + k * 65, -60, -130 + k * 65, -20)
    ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(*AMBER2[:3], a); rrect(ctx, -160, -12, 320, 14, 4); ctx.fill()
    ctx.restore()

def ibeam(ctx, x, y, w, a=1.0, col=hexc("9AA7BD")):
    ctx.set_source_rgba(*col[:3], a)
    ctx.rectangle(x, y, w, 12); ctx.fill(); ctx.rectangle(x, y + 38, w, 12); ctx.fill(); ctx.rectangle(x, y + 10, w, 30); ctx.fill()
    ctx.set_source_rgba(*hexc("5C6B86")[:3], a); ctx.rectangle(x, y + 12, w, 26); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.rectangle(x, y, w, 3); ctx.fill()

def phone(ctx, cx, cy, s, a=1.0, explode=0.0, t=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    e = explode
    # back shell
    ctx.set_source_rgba(*hexc("2A3D63")[:3], a); rrect(ctx, -110 - 60 * e, -220 - 20 * e, 220, 440, 34); ctx.fill()
    # battery
    ctx.set_source_rgba(*TEAL[:3], a); rrect(ctx, -70 - 20 * e, -120 + 40 * e, 140, 200, 12); ctx.fill()
    # chip
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, -40 + 80 * e, -190 - 30 * e, 80, 56, 8); ctx.fill()
    # camera
    ctx.set_source_rgba(*hexc("D8DEE9")[:3], a); ctx.arc(-60 - 140 * e, -180 - 40 * e, 18, 0, 6.283); ctx.fill()
    # screen
    ctx.set_source_rgba(*hexc("0B1426")[:3], a * (1 - 0.15 * e)); rrect(ctx, -110 + 120 * e, -220 + 30 * e, 220, 440, 34); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.set_line_width(3); rrect(ctx, -110 + 120 * e, -220 + 30 * e, 220, 440, 34); ctx.stroke()
    g = cairo.LinearGradient(-110 + 120 * e, -220, 110 + 120 * e, 220)
    g.add_color_stop_rgba(0, *BLUE[:3], 0.5 * a); g.add_color_stop_rgba(1, *TEAL[:3], 0.25 * a)
    ctx.set_source(g); rrect(ctx, -96 + 120 * e, -200 + 30 * e, 192, 400, 26); ctx.fill()
    ctx.restore()

def packet(ctx, cx, cy, s, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_source_rgba(*hexc("2FA894")[:3], a)
    ctx.move_to(-150, -230); ctx.line_to(150, -230); ctx.line_to(160, 230); ctx.line_to(-160, 230); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("248C7B")[:3], a); ctx.rectangle(-150, -230, 300, 40); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.2 * a)
    for k in range(12): ctx.rectangle(-150 + k * 25, -230, 12, 40)
    ctx.fill()
    ctx.set_source_rgba(*hexc("F4F6FA")[:3], a); ctx.arc(0, -60, 90, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(0, -60, 70, 0, 6.283); ctx.fill()
    font(ctx, 40, "Black"); text(ctx, "TEA", 0, -46, (1, 1, 1, a), align="center")
    ctx.restore()

def donut(ctx, cx, cy, r, frac, p, a=1.0, col=AMBER, base=SLATE, lw=70):
    ctx.save(); ctx.set_line_width(lw)
    ctx.set_source_rgba(*base[:3], 0.55 * a); ctx.new_path(); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 6.283 * p); ctx.stroke()
    q = clamp(p * 1.2 - 0.2)
    if q > 0:
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 6.283 * frac * q); ctx.stroke()
    ctx.restore()

def boomerang(ctx, cx, cy, s, ang, a=1.0, col=AMBER):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang); ctx.scale(max(s, 1e-3), max(s, 1e-3))
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-60, 30); ctx.curve_to(-30, -10, -10, -40, 0, -46); ctx.curve_to(10, -40, 30, -10, 60, 30)
    ctx.curve_to(50, 40, 40, 38, 32, 28); ctx.curve_to(18, 6, 8, -16, 0, -22); ctx.curve_to(-8, -16, -18, 6, -32, 28); ctx.curve_to(-40, 38, -50, 40, -60, 30); ctx.close_path(); ctx.fill()
    ctx.restore()

# ---------- flat world map ----------
GEO = json.load(open(A + "countries-110m.geo.json"))
FLAT = []
for f in GEO["features"]:
    g = f.get("geometry")
    if not g: continue
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    FLAT.append((str(f.get("id", "")), [np.array(poly[0]) for poly in polys]))

def proj(lon, lat, x0=60, y0=150, w=1800):
    """simple Robinson-like: equirectangular with lat squash"""
    x = x0 + (lon + 180) / 360 * w
    y = y0 + (83 - lat) / 140 * (w * 0.5) * 0.98
    return x, y

def world_map(ctx, hi, a=1.0, x0=60, y0=150, w=1800):
    for cid, rings in FLAT:
        h = hi.get(cid, 0.0); hc = AMBER
        if isinstance(h, tuple): h, hc = h
        for r in rings:
            if r[:, 1].max() < -58: continue
            if r[:, 0].max() - r[:, 0].min() > 300:
                r = r.copy(); r[:, 0] = np.where(r[:, 0] < 0, r[:, 0] + 360, r[:, 0])
            xs = x0 + (r[:, 0] + 180) / 360 * w; ys = y0 + (83 - r[:, 1]) / 140 * (w * 0.5) * 0.98
            ctx.move_to(xs[0], ys[0])
            for xx, yy in zip(xs[1:], ys[1:]): ctx.line_to(xx, yy)
            ctx.close_path()
            ctx.set_source_rgba(*mixc(LAND, hc, h)[:3], a); ctx.fill_preserve()
            ctx.set_source_rgba(*mixc(LANDS, AMBER2, h)[:3], 0.7 * a); ctx.set_line_width(1); ctx.stroke()
