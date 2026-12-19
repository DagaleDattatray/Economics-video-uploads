# video 22 objects: gas stove vs solar cooker (solar power), and the "dusk" transition
import math, cairo
from common import *
from fx import *

STEEL = hexc("AEB9CC"); STEEL2 = hexc("7D8AA3"); CYL = hexc("C8423C"); DISH = hexc("D9E2EE")
PANEL = hexc("244C8F"); PANEL2 = hexc("3D6FC2"); COAL = hexc("2A2E36"); COAL2 = hexc("4A505C")
SUNC = hexc("FFB938"); SKYN = hexc("0A1226")

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(max(sx, 1e-3), max(sy, 1e-3))

def flame(ctx, cx, base, s, a=1.0, t=0.0):
    if a <= 0: return
    for k in range(7):
        x = cx + (k - 3) * 0.13 * s
        h = s * (0.22 + 0.06 * math.sin(t * 13 + k * 1.7))
        g = cairo.LinearGradient(x, base, x, base - h)
        g.add_color_stop_rgba(0, 0.25, 0.45, 1.0, a); g.add_color_stop_rgba(0.6, 0.45, 0.7, 1.0, 0.8 * a); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        ctx.set_source(g); ctx.move_to(x - 0.05 * s, base); ctx.curve_to(x - 0.04 * s, base - h * 0.5, x, base - h * 0.8, x, base - h)
        ctx.curve_to(x, base - h * 0.8, x + 0.04 * s, base - h * 0.5, x + 0.05 * s, base); ctx.close_path(); ctx.fill()

def gas_stove(ctx, cx, base, s, a=1.0, fire=1.0, t=0.0, potc=STEEL):
    """two-burner table stove with a pot on the left burner; s ~ width"""
    if a <= 0: return
    w, h = s, 0.2 * s
    ctx.set_source_rgba(*hexc("1E2430")[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 0.03 * s); ctx.fill()
    ctx.set_source_rgba(*STEEL[:3], a); rrect(ctx, cx - w / 2, base - h, w, 0.05 * s, 0.02 * s); ctx.fill()
    for k in (-1, 1):
        kx = cx + k * 0.3 * s
        ctx.set_source_rgba(*STEEL2[:3], a); ctx.arc(kx, base - 0.08 * s, 0.035 * s, 0, 6.283); ctx.fill()
    for k in (-1, 1):
        bx = cx + k * 0.24 * s; by = base - h
        ctx.set_source_rgba(*hexc("3A4150")[:3], a); ctx.rectangle(bx - 0.12 * s, by - 0.02 * s, 0.24 * s, 0.02 * s); ctx.fill()
        if fire > 0: flame(ctx, bx, by - 0.02 * s, 0.6 * s, a * fire * (1 if k < 0 else 0.0), t)
    # pot
    px = cx - 0.24 * s; py = base - h - 0.07 * s
    ctx.set_source_rgba(*potc[:3], a); rrect(ctx, px - 0.17 * s, py - 0.2 * s, 0.34 * s, 0.2 * s, 0.03 * s); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.rectangle(px - 0.2 * s, py - 0.21 * s, 0.4 * s, 0.025 * s); ctx.fill()

def cylinder(ctx, cx, base, s, a=1.0, col=CYL, label=None):
    """LPG cylinder; s ~ height"""
    if a <= 0: return
    w = 0.52 * s
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - w / 2, base - 0.86 * s, w, 0.86 * s, 0.2 * s); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); rrect(ctx, cx - w / 2 + 0.06 * s, base - 0.78 * s, 0.07 * s, 0.6 * s, 0.03 * s); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); rrect(ctx, cx - 0.14 * s, base - s, 0.28 * s, 0.16 * s, 0.04 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("8E2D28")[:3], a); ctx.rectangle(cx - w / 2, base - 0.5 * s, w, 0.05 * s); ctx.fill()
    if label:
        font(ctx, max(10, 0.16 * s), "Black"); rtext(ctx, label, cx, base - 0.25 * s, A_(WHITE, a), align="center")

def sun(ctx, cx, cy, r, a=1.0, t=0.0, rays=1.0):
    if a <= 0: return
    glow(ctx, cx, cy, r * 3.2, SUNC, 0.35 * a)
    if rays > 0:
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * 0.25)
        ctx.set_source_rgba(*SUNC[:3], 0.8 * a * rays); ctx.set_line_width(r * 0.14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(12):
            ang = k * math.pi / 6
            ctx.move_to(math.cos(ang) * r * 1.3, math.sin(ang) * r * 1.3); ctx.line_to(math.cos(ang) * r * 1.62, math.sin(ang) * r * 1.62); ctx.stroke()
        ctx.restore()
    g = cairo.RadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r)
    g.add_color_stop_rgba(0, 1, 0.92, 0.6, a); g.add_color_stop_rgba(1, *SUNC[:3], a)
    ctx.set_source(g); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()

def moon(ctx, cx, cy, r, a=1.0, col=hexc("DCE4F0")):
    if a <= 0: return
    glow(ctx, cx, cy, r * 2.5, col, 0.15 * a)
    ctx.push_group()
    ctx.set_source_rgba(*col[:3], 1); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.arc(cx + r * 0.45, cy - r * 0.25, r * 0.9, 0, 6.283); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

def solar_cooker(ctx, cx, base, s, a=1.0, sun_a=1.0, t=0.0, steam=1.0):
    """parabolic dish cooker on a stand with a pot at the focus; s ~ width"""
    if a <= 0: return
    # stand
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(0.025 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx - 0.28 * s, base); ctx.line_to(cx, base - 0.36 * s); ctx.line_to(cx + 0.28 * s, base); ctx.stroke()
    ctx.move_to(cx, base - 0.36 * s); ctx.line_to(cx, base - 0.48 * s); ctx.stroke()
    # dish (tilted bowl)
    ctx.save(); ctx.translate(cx, base - 0.52 * s); ctx.rotate(-0.25)
    ctx.set_source_rgba(*hexc("8C98AD")[:3], a)
    ctx.move_to(-0.5 * s, -0.12 * s); ctx.curve_to(-0.3 * s, 0.22 * s, 0.3 * s, 0.22 * s, 0.5 * s, -0.12 * s); ctx.close_path(); ctx.fill()
    g = cairo.LinearGradient(-0.5 * s, 0, 0.5 * s, 0)
    g.add_color_stop_rgba(0, *DISH[:3], a); g.add_color_stop_rgba(0.5, 1, 1, 1, a); g.add_color_stop_rgba(1, *hexc("B7C3D4")[:3], a)
    ctx.set_source(g); ctx.save(); ctx.scale(1, 0.24); ctx.arc(0, -0.5 * s, 0.5 * s, 0, 6.283); ctx.restore(); ctx.fill()
    # mirror segments
    ctx.set_source_rgba(0.55, 0.65, 0.8, 0.4 * a); ctx.set_line_width(2)
    for k in range(1, 6):
        ctx.save(); ctx.scale(1, 0.24); ctx.arc(0, -0.5 * s, 0.5 * s * k / 6, 0, 6.283); ctx.restore(); ctx.stroke()
    # focus arm and pot
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(0.018 * s)
    ctx.move_to(-0.42 * s, -0.12 * s); ctx.line_to(0, -0.5 * s); ctx.line_to(0.42 * s, -0.12 * s); ctx.stroke()
    ctx.set_source_rgba(*hexc("2B2F38")[:3], a); rrect(ctx, -0.1 * s, -0.62 * s, 0.2 * s, 0.13 * s, 0.03 * s); ctx.fill()
    if sun_a > 0:
        ctx.set_source_rgba(1, 0.85, 0.4, 0.28 * a * sun_a)
        ctx.move_to(-0.45 * s, -0.12 * s); ctx.line_to(0, -0.52 * s); ctx.line_to(0.45 * s, -0.12 * s); ctx.close_path(); ctx.fill()
        glow(ctx, 0, -0.55 * s, 0.25 * s, SUNC, 0.6 * a * sun_a)
        if steam > 0:
            for k in range(3):
                ph = (t * 0.6 + k / 3) % 1
                ctx.set_source_rgba(1, 1, 1, 0.35 * a * sun_a * steam * (1 - ph)); ctx.set_line_width(0.012 * s)
                x0 = (k - 1) * 0.05 * s
                ctx.move_to(x0, -0.64 * s - ph * 0.25 * s)
                ctx.curve_to(x0 + 0.03 * s, -0.7 * s - ph * 0.25 * s, x0 - 0.03 * s, -0.76 * s - ph * 0.25 * s, x0, -0.82 * s - ph * 0.25 * s); ctx.stroke()
    ctx.restore()

def solar_panel(ctx, cx, base, w, a=1.0, glint=0.0, legs=True, tilt=0.42):
    """ground-mounted panel seen from the front-side, tilted"""
    if a <= 0: return
    h = w * tilt
    if legs:
        ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(max(1.5, w * 0.03))
        ctx.move_to(cx - w * 0.3, base); ctx.line_to(cx - w * 0.3, base - h * 0.55); ctx.stroke()
        ctx.move_to(cx + w * 0.3, base); ctx.line_to(cx + w * 0.3, base - h * 0.95); ctx.stroke()
    y0 = base - h * 0.5 - h * 0.62; y1 = base - h * 0.5
    ctx.set_source_rgba(*PANEL[:3], a)
    ctx.move_to(cx - w / 2, y1); ctx.line_to(cx - w / 2 + w * 0.08, y0); ctx.line_to(cx + w / 2 + w * 0.08, y0 - h * 0.25); ctx.line_to(cx + w / 2, y1 - h * 0.25); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*PANEL2[:3], 0.8 * a); ctx.set_line_width(max(1, w * 0.012))
    for k in range(1, 4):
        f = k / 4
        ctx.move_to(cx - w / 2 + w * f, y1 - h * 0.25 * f); ctx.line_to(cx - w / 2 + w * 0.08 + w * f, y0 - h * 0.25 * f); ctx.stroke()
    ym = (y0 + y1) / 2
    ctx.move_to(cx - w / 2 + w * 0.04, ym); ctx.line_to(cx + w / 2 + w * 0.04, ym - h * 0.25); ctx.stroke()
    if glint > 0:
        ctx.set_source_rgba(1, 1, 1, 0.5 * a * glint)
        gx = cx - w / 2 + w * glint
        ctx.move_to(gx, y1 - h * 0.25 * glint); ctx.line_to(gx + w * 0.08, y0 - h * 0.25 * glint); ctx.line_to(gx + w * 0.16, y0 - h * 0.25 * glint - 2); ctx.line_to(gx + w * 0.08, y1 - h * 0.25 * glint); ctx.close_path(); ctx.fill()

def panel_field(ctx, x0, x1, y_back, y_front, rows, cols, p, a=1.0, t=0.0, t0=0.0):
    """rows of panels receding; p = share of panels shown (fills front row first, left to right)"""
    if a <= 0: return
    n = rows * cols; shown = p * n
    for r in range(rows - 1, -1, -1):
        f = r / max(1, rows - 1)
        base = mix(y_front, y_back, f); sc = mix(1.0, 0.55, f)
        xm = (x0 + x1) / 2; half = (x1 - x0) / 2 * sc
        w = 2 * half / cols * 0.9
        for c in range(cols):
            k = r * cols + c
            q = clamp(shown - k)
            if q <= 0: continue
            x = xm - half + (c + 0.5) * 2 * half / cols
            gl = clamp(1 - abs(((t * 0.4 + c * 0.05 + r * 0.1) % 2.4) - 1.2) * 3)
            solar_panel(ctx, x, base, w * mix(0.6, 1.0, eback(q)), a * clamp(q * 2), glint=gl * 0.0 if gl < 0.05 else gl)

def bulb(ctx, cx, cy, s, a=1.0, on=1.0):
    if a <= 0: return
    if on > 0: glow(ctx, cx, cy, s * 1.4, hexc("FFE08A"), 0.45 * a * on)
    c = mixc(hexc("3A4A6A"), hexc("FFE08A"), on)
    ctx.set_source_rgba(*c[:3], a); ctx.arc(cx, cy, s * 0.36, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a); rrect(ctx, cx - s * 0.17, cy + s * 0.28, s * 0.34, s * 0.26, s * 0.05); ctx.fill()

def coal_lump(ctx, cx, cy, s, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    pts = [(-0.5, 0.1), (-0.32, -0.38), (0.1, -0.5), (0.48, -0.2), (0.42, 0.3), (0.0, 0.48), (-0.38, 0.38)]
    ctx.set_source_rgba(*COAL[:3], a); ctx.move_to(pts[0][0] * s, pts[0][1] * s)
    for x, y in pts[1:]: ctx.line_to(x * s, y * s)
    ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*COAL2[:3], a); ctx.move_to(-0.32 * s, -0.38 * s); ctx.line_to(0.1 * s, -0.5 * s); ctx.line_to(0.05 * s, -0.05 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.move_to(0.1 * s, -0.5 * s); ctx.line_to(0.48 * s, -0.2 * s); ctx.line_to(0.05 * s, -0.05 * s); ctx.close_path(); ctx.fill()
    ctx.restore()

def coal_plant(ctx, cx, base, s, a=1.0, t=0.0, smoke=1.0):
    """cooling tower + chimney + block; s ~ width"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("5A6478")[:3], a)
    tx = cx - 0.22 * s
    ctx.move_to(tx - 0.2 * s, base); ctx.curve_to(tx - 0.1 * s, base - 0.35 * s, tx - 0.1 * s, base - 0.45 * s, tx - 0.14 * s, base - 0.6 * s)
    ctx.line_to(tx + 0.14 * s, base - 0.6 * s); ctx.curve_to(tx + 0.1 * s, base - 0.45 * s, tx + 0.1 * s, base - 0.35 * s, tx + 0.2 * s, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("434C5E")[:3], a); ctx.rectangle(cx + 0.02 * s, base - 0.32 * s, 0.4 * s, 0.32 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("6B7489")[:3], a); ctx.rectangle(cx + 0.26 * s, base - 0.8 * s, 0.07 * s, 0.5 * s); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(cx + 0.26 * s, base - 0.76 * s, 0.07 * s, 0.03 * s); ctx.fill(); ctx.rectangle(cx + 0.26 * s, base - 0.66 * s, 0.07 * s, 0.03 * s); ctx.fill()
    for k in range(5):
        wy = base - 0.24 * s + (k // 5) * 0.1 * s
        ctx.set_source_rgba(*hexc("FFD27A")[:3], 0.7 * a); ctx.rectangle(cx + 0.06 * s + k * 0.07 * s, wy, 0.04 * s, 0.05 * s); ctx.fill()
    if smoke > 0:
        for k in range(6):
            ph = (t * 0.25 + k / 6) % 1
            for (sx, sy0, sz) in ((tx, base - 0.6 * s, 0.11), (cx + 0.295 * s, base - 0.8 * s, 0.06)):
                r = s * sz * (0.6 + ph * 1.4)
                ctx.set_source_rgba(0.75, 0.78, 0.85, 0.22 * a * smoke * (1 - ph)); ctx.arc(sx + ph * 0.25 * s, sy0 - ph * 0.5 * s, r, 0, 6.283); ctx.fill()

def wind_turbine(ctx, cx, base, h, a=1.0, t=0.0, col=hexc("DCE4F0")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.move_to(cx - h * 0.025, base); ctx.line_to(cx - h * 0.01, base - h); ctx.line_to(cx + h * 0.01, base - h); ctx.line_to(cx + h * 0.025, base); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(cx, base - h); ctx.rotate(t * 2.2)
    for k in range(3):
        ctx.rotate(2 * math.pi / 3)
        ctx.move_to(0, -h * 0.02); ctx.curve_to(h * 0.08, -h * 0.05, h * 0.3, -h * 0.03, h * 0.45, 0); ctx.curve_to(h * 0.3, h * 0.02, h * 0.08, h * 0.03, 0, h * 0.02); ctx.close_path(); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.arc(cx, base - h, h * 0.03, 0, 6.283); ctx.fill()

def water_drop(ctx, cx, cy, s, a=1.0, col=hexc("5AA9E6")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.move_to(cx, cy - s * 0.6); ctx.curve_to(cx + s * 0.1, cy - s * 0.3, cx + s * 0.4, cy, cx + s * 0.4, cy + s * 0.15)
    ctx.arc(cx, cy + s * 0.15, s * 0.4, 0, math.pi); ctx.curve_to(cx - s * 0.4, cy, cx - s * 0.1, cy - s * 0.3, cx, cy - s * 0.6); ctx.close_path(); ctx.fill()

def atom(ctx, cx, cy, s, a=1.0, t=0.0, col=hexc("B39DDB")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.06)
    for k in range(3):
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(k * math.pi / 3 + t * 0.3); ctx.scale(1, 0.38); ctx.arc(0, 0, s * 0.5, 0, 6.283); ctx.restore(); ctx.stroke()
    ctx.arc(cx, cy, s * 0.09, 0, 6.283); ctx.fill()

def rooftop(ctx, cx, base, s, a=1.0, pp=1.0, lit=0.0):
    """a simple home with solar panels on the roof; pp = panels shown"""
    if a <= 0: return
    w = s; h = 0.55 * s
    ctx.set_source_rgba(*hexc("C9D3E0")[:3], a); ctx.rectangle(cx - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*hexc("8C5A3C")[:3], a); ctx.rectangle(cx - 0.1 * s, base - 0.3 * s, 0.2 * s, 0.3 * s); ctx.fill()
    wc = mixc(hexc("5B6E8C"), hexc("FFE08A"), lit)
    ctx.set_source_rgba(*wc[:3], a); ctx.rectangle(cx - 0.38 * s, base - 0.4 * s, 0.18 * s, 0.14 * s); ctx.fill(); ctx.rectangle(cx + 0.2 * s, base - 0.4 * s, 0.18 * s, 0.14 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("D9534F")[:3], a); ctx.move_to(cx - w / 2 - 0.06 * s, base - h); ctx.line_to(cx, base - h - 0.38 * s); ctx.line_to(cx + w / 2 + 0.06 * s, base - h); ctx.close_path(); ctx.fill()
    if pp > 0:
        ax, ay = cx, base - h - 0.38 * s; ex, ey = cx + w / 2 + 0.06 * s, base - h
        def Pt(u, d): return (ax + (ex - ax) * u, ay + (ey - ay) * u + d)
        dd = 0.17 * s
        for k in range(3):
            q = clamp(pp * 3 - k)
            if q <= 0: continue
            u0 = 0.12 + k * 0.28; u1 = u0 + 0.25
            pts = [Pt(u0, 0.03 * s), Pt(u1, 0.03 * s), Pt(u1, 0.03 * s + dd), Pt(u0, 0.03 * s + dd)]
            ctx.set_source_rgba(*PANEL2[:3], a * q); ctx.move_to(*pts[0])
            for p_ in pts[1:]: ctx.line_to(*p_)
            ctx.close_path(); ctx.fill_preserve()
            ctx.set_source_rgba(0.85, 0.92, 1.0, 0.8 * a * q); ctx.set_line_width(max(1, s * 0.012)); ctx.stroke()
            m0 = Pt((u0 + u1) / 2, 0.03 * s); ctx.move_to(*m0); ctx.line_to(m0[0], m0[1] + dd); ctx.stroke()
            ctx.move_to(*Pt(u0, 0.03 * s + dd / 2)); ctx.line_to(*Pt(u1, 0.03 * s + dd / 2)); ctx.stroke()

def pylon(ctx, cx, base, h, a=1.0, col=hexc("8C9AB3")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(1.5, h * 0.02))
    ctx.move_to(cx - h * 0.18, base); ctx.line_to(cx, base - h); ctx.line_to(cx + h * 0.18, base); ctx.stroke()
    for f in (0.3, 0.55, 0.78):
        ww = h * 0.18 * (1 - f)
        ctx.move_to(cx - ww, base - h * f); ctx.line_to(cx + ww, base - h * f); ctx.stroke()
    ctx.move_to(cx - h * 0.22, base - h * 0.82); ctx.line_to(cx + h * 0.22, base - h * 0.82); ctx.stroke()

def battery(ctx, cx, cy, w, h, a=1.0, level=0.5, col=GREEN):
    if a <= 0: return
    ctx.set_source_rgba(*STEEL[:3], a); ctx.set_line_width(w * 0.06); rrect(ctx, cx - w / 2, cy - h / 2, w, h, w * 0.12); ctx.stroke()
    ctx.set_source_rgba(*STEEL[:3], a); rrect(ctx, cx - w * 0.18, cy - h / 2 - w * 0.12, w * 0.36, w * 0.12, w * 0.03); ctx.fill()
    lv = clamp(level); ih = (h - w * 0.2) * lv
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - w / 2 + w * 0.1, cy + h / 2 - w * 0.1 - ih, w * 0.8, ih, w * 0.05); ctx.fill()

def tanks_hill(ctx, x0, x1, base, a=1.0, top=0.5, t=0.0, flow=0):
    """pumped storage as two tanks: one up a hill, one below, joined by a pipe; flow +1 pumping up, -1 running down"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2E4A3A")[:3], a)
    ctx.move_to(x0, base); ctx.curve_to(x0 + (x1 - x0) * 0.3, base - 20, x0 + (x1 - x0) * 0.55, base - 300, x1, base - 330); ctx.line_to(x1, base); ctx.close_path(); ctx.fill()
    def tank(cx, by, lv):
        ctx.set_source_rgba(*STEEL[:3], a); ctx.set_line_width(5); ctx.rectangle(cx - 70, by - 110, 140, 110); ctx.stroke()
        ctx.set_source_rgba(*hexc("5AA9E6")[:3], 0.85 * a); ctx.rectangle(cx - 66, by - 106 * lv, 132, 106 * lv - 4); ctx.fill()
    tx_hi = x1 - 90; tx_lo = x0 + 110
    tank(tx_hi, base - 330, top); tank(tx_lo, base, 1 - top)
    ctx.set_source_rgba(*STEEL2[:3], a); ctx.set_line_width(12)
    ctx.move_to(tx_lo + 70, base - 30); ctx.curve_to(tx_lo + 250, base - 40, tx_hi - 250, base - 300, tx_hi - 70, base - 350); ctx.stroke()
    if flow != 0:
        for k in range(6):
            u = ((t * 0.6 * flow) + k / 6) % 1
            if flow < 0: u = 1 - ((t * 0.6 + k / 6) % 1)
            bx = (1 - u) ** 3 * (tx_lo + 70) + 3 * (1 - u) ** 2 * u * (tx_lo + 250) + 3 * (1 - u) * u ** 2 * (tx_hi - 250) + u ** 3 * (tx_hi - 70)
            by = (1 - u) ** 3 * (base - 30) + 3 * (1 - u) ** 2 * u * (base - 40) + 3 * (1 - u) * u ** 2 * (base - 300) + u ** 3 * (base - 350)
            ctx.set_source_rgba(*hexc("9FD3FF")[:3], a); ctx.arc(bx, by, 5, 0, 6.283); ctx.fill()
    # turbine at the bottom
    ctx.save(); ctx.translate(tx_lo + 150, base - 34); ctx.rotate(t * 3 * (1 if flow < 0 else 0.0))
    ctx.set_source_rgba(*AMBER[:3], a)
    for k in range(4):
        ctx.rotate(math.pi / 2); ctx.rectangle(-3, 0, 6, 22); ctx.fill()
    ctx.restore()

def puzzle_piece(ctx, cx, cy, s, a=1.0, col=AMBER, label=None, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    h = s / 2; k = s * 0.14
    ctx.move_to(-h, -h); ctx.line_to(-k, -h); ctx.arc(0, -h, k, math.pi, 0); ctx.line_to(h, -h); ctx.line_to(h, -k)
    ctx.arc(h, 0, k, -math.pi / 2, math.pi / 2); ctx.line_to(h, h); ctx.line_to(-h, h); ctx.close_path()
    ctx.set_source_rgba(*col[:3], a); ctx.fill()
    if label:
        font(ctx, max(10, s * 0.16), "Black"); text(ctx, label, 0, s * 0.06, A_(INK, a), align="center", spacing=1)
    ctx.restore()

def sky_wash(ctx, day, a=1.0):
    """day 0..1: night navy to warm dawn tint over the scene"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, 0.25 * day, 0.35 * day, 0.6 * day, 0.25 * a * day)
    g.add_color_stop_rgba(1, 1.0, 0.7, 0.35, 0.12 * a * day)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()

def dusk_cover(ctx, old, new, p):
    """the sun sets on the old scene (it darkens to night), then rises on the new one"""
    hz = H * 0.92
    if p < 0.5:
        q = eio(p / 0.5)
        ctx.set_source(old); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgba(0, *SKYN[:3], q); g.add_color_stop_rgba(0.7, 0.35, 0.12, 0.08, 0.7 * q); g.add_color_stop_rgba(1, 0.9, 0.45, 0.15, 0.6 * q)
        ctx.set_source(g); ctx.paint()
        ctx.set_source_rgba(*SKYN[:3], clamp(q * 1.3 - 0.3)); ctx.paint()
        sy = mix(H * 0.25, hz + 130, q)
        ctx.save(); ctx.rectangle(0, 0, W, hz); ctx.clip()
        sun(ctx, W * 0.62, sy, 110, 1.0 - 0.3 * q, rays=1 - q)
        ctx.restore()
    else:
        q = eio((p - 0.5) / 0.5)
        ctx.set_source(new); ctx.paint()
        ctx.set_source_rgba(*SKYN[:3], 1 - q); ctx.paint()
        g = cairo.LinearGradient(0, H, 0, 0)
        g.add_color_stop_rgba(0, 1.0, 0.6, 0.2, 0.5 * (1 - q)); g.add_color_stop_rgba(0.5, 1.0, 0.8, 0.5, 0.15 * (1 - q)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.paint()
        sy = mix(hz + 130, H * 0.12, q)
        ctx.save(); ctx.rectangle(0, 0, W, hz); ctx.clip()
        sun(ctx, W * 0.38, sy, 110, 1 - q, rays=q)
        ctx.restore()
    # horizon line
    ha = 1 - abs(p - 0.5) * 2
    ctx.set_source_rgba(1, 0.75, 0.4, 0.6 * ha); ctx.rectangle(0, hz, W, 3); ctx.fill()

def day_curve(ctx, x0, x1, base, hmax, p, a=1.0, coal=1.0, sol=1.0, demand=0.0):
    """24 hours across; solar bell curve (6 am to 6 pm), coal flat line, optional evening demand line"""
    if a <= 0: return
    w = x1 - x0
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.set_line_width(2); ctx.move_to(x0, base); ctx.line_to(x1, base); ctx.stroke()
    for hr in (0, 6, 12, 18, 24):
        x = x0 + w * hr / 24
        font(ctx, 22, "Bold"); text(ctx, ("12 AM", "6 AM", "NOON", "6 PM", "12 AM")[hr // 6], x, base + 36, A_(MUTED, a), align="center")
    n = int(200 * clamp(p))
    if sol > 0 and n > 1:
        ctx.move_to(x0, base)
        for i in range(n + 1):
            hr = 24 * i / 200
            v = max(0.0, math.sin(math.pi * (hr - 6) / 12)) ** 1.4 if 6 <= hr <= 18 else 0.0
            ctx.line_to(x0 + w * hr / 24, base - hmax * v)
        ctx.line_to(x0 + w * (24 * n / 200) / 24, base); ctx.close_path()
        ctx.set_source_rgba(*SUNC[:3], 0.35 * a * sol); ctx.fill_preserve(); ctx.set_source_rgba(*SUNC[:3], a * sol); ctx.set_line_width(4); ctx.stroke()
    if coal > 0 and n > 1:
        yy = base - hmax * 0.62
        ctx.set_source_rgba(*hexc("9AA4B5")[:3], a * coal); ctx.set_line_width(6)
        ctx.move_to(x0, yy); ctx.line_to(x0 + w * n / 200, yy); ctx.stroke()
    if demand > 0:
        ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(5); ctx.set_dash([14, 10])
        m = int(200 * clamp(demand))
        for i in range(m + 1):
            hr = 24 * i / 200
            v = 0.55 + 0.12 * math.sin(math.pi * (hr - 8) / 12) + 0.28 * math.exp(-((hr - 20.0) / 1.8) ** 2)
            (ctx.move_to if i == 0 else ctx.line_to)(x0 + w * hr / 24, base - hmax * v)
        ctx.stroke(); ctx.set_dash([])
