"""video 21 objects: a photographer's camera, polaroid photos, three albums, neighbours, the one hour rule"""
import math, cairo
from common import *
from fx import *

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

CAMC = hexc("2B3A55"); LENS = hexc("0B1222")
ALB = [hexc("3FA37A"), hexc("E39A2D"), hexc("6E7FA8")]      # worked, looking, neither
ALB_T = ["WORKED", "LOOKING FOR WORK", "NEITHER"]
ALB_S = ["IN THE LAST 7 DAYS", "OR READY TO WORK", "STUDENTS, HOME, RETIRED"]

def camera(ctx, cx, cy, s, a=1.0, flash=0.0, tilt=0.0):
    """an old box camera, s ~ width"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(tilt)
    w, h = s, s * 0.62
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, 0.1 * s); ctx.fill()
    ctx.set_source_rgba(*CAMC[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 0.1 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("1D2840")[:3], a); ctx.rectangle(-w / 2, -h * 0.12, w, h * 0.3); ctx.fill()
    # top: flash unit and button
    ctx.set_source_rgba(*CAMC[:3], a); rrect(ctx, -w * 0.36, -h / 2 - 0.16 * s, 0.3 * s, 0.18 * s, 0.03 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("E8EEF8")[:3], a * (0.7 + 0.3 * flash)); rrect(ctx, -w * 0.33, -h / 2 - 0.13 * s, 0.24 * s, 0.1 * s, 0.02 * s); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, w * 0.22, -h / 2 - 0.07 * s, 0.14 * s, 0.08 * s, 0.02 * s); ctx.fill()
    # lens
    for r, c in ((0.27, hexc("8FA0BC")), (0.22, hexc("1A2335")), (0.15, LENS)):
        ctx.set_source_rgba(*c[:3], a); ctx.arc(0, 0.02 * s, r * s, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.45 * a); ctx.arc(-0.05 * s, -0.04 * s, 0.045 * s, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(w * 0.38, -h * 0.3, 0.035 * s, 0, 6.283); ctx.fill()
    ctx.restore()
    if flash > 0:
        glow(ctx, cx - s * 0.21, cy - s * 0.42, s * 2.2, WHITE, 0.55 * flash * a)
        glow(ctx, cx - s * 0.21, cy - s * 0.42, s * 0.8, WHITE, 0.8 * flash * a)

def tripod(ctx, cx, top, h, a=1.0, col=hexc("8C9AB3")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-0.36, 0.0, 0.36):
        ctx.move_to(cx, top); ctx.line_to(cx + dx * h, top + h); ctx.stroke()

def polaroid(ctx, cx, cy, w, rot=0.0, a=1.0, dev=1.0, draw=None, label=None, col=None):
    """instant photo. draw(ctx, w) paints content centred at 0,0 in a w*0.86 square. dev 0..1 develops it."""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    hh = w * 1.18
    ctx.set_source_rgba(0, 0, 0, 0.32 * a); rrect(ctx, -w / 2 + 6, -hh / 2 + 10, w, hh, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("F4F1EA")[:3], a); rrect(ctx, -w / 2, -hh / 2, w, hh, 6); ctx.fill()
    iw = w * 0.86; ix, iy = -iw / 2, -hh / 2 + w * 0.07
    ctx.set_source_rgba(*mixc(hexc("2B2F38"), col or hexc("BCC8DA"), dev)[:3], a); ctx.rectangle(ix, iy, iw, iw); ctx.fill()
    if draw and dev > 0:
        ctx.save(); ctx.rectangle(ix, iy, iw, iw); ctx.clip(); ctx.translate(0, iy + iw / 2)
        ctx.push_group(); draw(ctx, iw); ctx.pop_group_to_source(); ctx.paint_with_alpha(a * dev)
        ctx.restore()
    if label:
        font(ctx, max(10, int(w * 0.1)), "Black"); text(ctx, label, 0, hh / 2 - w * 0.07, A_(INK, a), align="center", spacing=1)
    ctx.restore()

def album(ctx, cx, cy, w, h, a=1.0, col=AMBER, title="", sub=None, n=0, open_=0.0, lit=0.0, dim_=0.0, num=None):
    """a photo album standing up. n photos peek from the top. lit glows it."""
    if a <= 0: return
    c = mixc(col, hexc("3A4560"), dim_)
    if lit > 0: glow(ctx, cx, cy, w * 1.1, col, 0.35 * lit * a)
    # photos peeking out
    for k in range(min(n, 7)):
        px = cx - w * 0.3 + (k % 4) * w * 0.18 + (k // 4) * w * 0.08
        ctx.save(); ctx.translate(px, cy - h / 2 + 6); ctx.rotate(-0.12 + 0.08 * ((k * 37) % 5))
        ctx.set_source_rgba(*hexc("F4F1EA")[:3], a); ctx.rectangle(-w * 0.1, -w * 0.18, w * 0.2, w * 0.22); ctx.fill()
        ctx.set_source_rgba(*mixc(hexc("BCC8DA"), c, 0.5)[:3], a); ctx.rectangle(-w * 0.085, -w * 0.165, w * 0.17, w * 0.15); ctx.fill()
        ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, cx - w / 2 + 10, cy - h / 2 + 14, w, h, 18); ctx.fill()
    ctx.set_source_rgba(*c[:3], a); rrect(ctx, cx - w / 2, cy - h / 2, w, h, 18); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.22 * a); ctx.rectangle(cx - w / 2 + 14, cy - h / 2, w * 0.08, h); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.16 * a); rrect(ctx, cx - w / 2 + w * 0.2, cy - h / 2 + h * 0.1, w * 0.68, h * 0.36, 10); ctx.fill()
    if num is not None:
        font(ctx, int(w * 0.2), "Black"); text(ctx, str(num), cx + w * 0.04, cy - h / 2 + h * 0.36, A_(WHITE, a), align="center")
    if title:
        fs = int(w * 0.095); font(ctx, fs, "Black")
        words = title.split(" "); lines = []; cur = ""
        for wd in words:
            if rw(ctx, (cur + " " + wd).strip()) > w * 0.78: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): rtext(ctx, ln, cx + w * 0.04, cy + h * 0.12 + j * fs * 1.15, A_(WHITE, a), align="center")
        if sub:
            font(ctx, int(w * 0.062), "Bold"); text(ctx, sub, cx + w * 0.04, cy + h * 0.12 + len(lines) * fs * 1.15 + 8, A_(WHITE, 0.75 * a), align="center")

def scooter(ctx, cx, base, s, a=1.0, col=hexc("D9534F"), t=0.0, rider=True, rcol=WHITE, parcel_=True):
    """a delivery scooter facing right, wheels on base; s ~ length"""
    if a <= 0: return
    r = 0.15 * s
    for wx in (cx - 0.34 * s, cx + 0.34 * s):
        ctx.set_source_rgba(*hexc("1A2234")[:3], a); ctx.arc(wx, base - r, r, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); ctx.arc(wx, base - r, r * 0.45, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("1A2234")[:3], a); ctx.set_line_width(3)
        ang = t * 9
        ctx.move_to(wx + math.cos(ang) * r * 0.45, base - r + math.sin(ang) * r * 0.45); ctx.line_to(wx - math.cos(ang) * r * 0.45, base - r - math.sin(ang) * r * 0.45); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(cx - 0.45 * s, base - 0.32 * s); ctx.line_to(cx + 0.1 * s, base - 0.32 * s); ctx.line_to(cx + 0.28 * s, base - 0.62 * s)
    ctx.line_to(cx + 0.36 * s, base - 0.62 * s); ctx.line_to(cx + 0.46 * s, base - 0.28 * s); ctx.line_to(cx + 0.2 * s, base - 0.2 * s)
    ctx.line_to(cx - 0.5 * s, base - 0.2 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("1A2234")[:3], a); rrect(ctx, cx - 0.42 * s, base - 0.42 * s, 0.36 * s, 0.1 * s, 0.04 * s); ctx.fill()
    ctx.set_line_width(0.04 * s); ctx.move_to(cx + 0.3 * s, base - 0.62 * s); ctx.line_to(cx + 0.24 * s, base - 0.76 * s); ctx.stroke()
    if parcel_:
        ctx.set_source_rgba(*hexc("C98B4E")[:3], a); rrect(ctx, cx - 0.62 * s, base - 0.66 * s, 0.32 * s, 0.26 * s, 0.03 * s); ctx.fill()
        ctx.set_source_rgba(*hexc("8A5A2E")[:3], a); ctx.rectangle(cx - 0.62 * s, base - 0.55 * s, 0.32 * s, 0.03 * s); ctx.fill()
    if rider:
        ctx.set_source_rgba(*rcol[:3], a); ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(cx - 0.22 * s, base - 0.44 * s); ctx.line_to(cx - 0.12 * s, base - 0.82 * s); ctx.stroke()
        ctx.move_to(cx - 0.14 * s, base - 0.76 * s); ctx.line_to(cx + 0.22 * s, base - 0.72 * s); ctx.stroke()
        ctx.move_to(cx - 0.2 * s, base - 0.44 * s); ctx.line_to(cx + 0.06 * s, base - 0.42 * s); ctx.line_to(cx + 0.08 * s, base - 0.24 * s); ctx.stroke()
        ctx.set_source_rgba(*hexc("E39A2D")[:3], a); ctx.arc(cx - 0.1 * s, base - 0.94 * s, 0.1 * s, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("1A2234")[:3], a); ctx.rectangle(cx - 0.04 * s, base - 0.97 * s, 0.07 * s, 0.04 * s); ctx.fill()

def laptop(ctx, cx, base, s, a=1.0, glow_=0.0, lines=3):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); rrect(ctx, cx - 0.55 * s, base - 0.06 * s, 1.1 * s, 0.06 * s, 0.02 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("2B3A55")[:3], a); rrect(ctx, cx - 0.45 * s, base - 0.72 * s, 0.9 * s, 0.64 * s, 0.04 * s); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("1A2840"), hexc("3B6FB8"), 0.6 + 0.4 * glow_)[:3], a); ctx.rectangle(cx - 0.4 * s, base - 0.67 * s, 0.8 * s, 0.54 * s); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.75 * a)
    for k in range(lines):
        ctx.rectangle(cx - 0.32 * s, base - 0.58 * s + k * 0.13 * s, (0.6 - 0.12 * (k % 2)) * s, 0.05 * s); ctx.fill()

def hourglass(ctx, cx, cy, s, a=1.0, p=0.5, col=AMBER, rot=0.0):
    """sand glass, p = share of sand fallen"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    h = s; w = 0.62 * s
    ctx.set_source_rgba(*hexc("8A5A2E")[:3], a)
    rrect(ctx, -w * 0.62, -h / 2 - 0.07 * s, w * 1.24, 0.08 * s, 0.03 * s); ctx.fill()
    rrect(ctx, -w * 0.62, h / 2 - 0.01 * s, w * 1.24, 0.08 * s, 0.03 * s); ctx.fill()
    def bulb():
        ctx.move_to(-w / 2, -h / 2); ctx.line_to(w / 2, -h / 2); ctx.curve_to(w / 2, -h * 0.12, w * 0.06, -h * 0.06, w * 0.05, 0)
        ctx.curve_to(w * 0.06, h * 0.06, w / 2, h * 0.12, w / 2, h / 2); ctx.line_to(-w / 2, h / 2)
        ctx.curve_to(-w / 2, h * 0.12, -w * 0.06, h * 0.06, -w * 0.05, 0); ctx.curve_to(-w * 0.06, -h * 0.06, -w / 2, -h * 0.12, -w / 2, -h / 2); ctx.close_path()
    bulb(); ctx.set_source_rgba(0.8, 0.9, 1.0, 0.12 * a); ctx.fill_preserve(); ctx.set_source_rgba(0.85, 0.92, 1.0, 0.5 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); bulb(); ctx.clip()
    ctx.set_source_rgba(*col[:3], a)
    top = (1 - p) * h * 0.38
    if top > 1: ctx.rectangle(-w, -top - 0.02 * h, 2 * w, top); ctx.fill()
    bot = p * h * 0.38
    if bot > 1:
        ctx.move_to(-w, h / 2); ctx.line_to(w, h / 2); ctx.line_to(w, h / 2 - bot * 0.7); ctx.line_to(0, h / 2 - bot * 1.25); ctx.line_to(-w, h / 2 - bot * 0.7); ctx.close_path(); ctx.fill()
    if 0.02 < p < 0.98: ctx.rectangle(-2, -0.02 * h, 4, h / 2); ctx.fill()
    ctx.restore(); ctx.restore()

def week_grid(ctx, x, y, cw, ch, a=1.0, lit=(), pop=1.0, col=AMBER, days=("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"), lab_a=1.0):
    """7 columns x 24 hour cells; lit = list of (day, hour) cells; cells pop with pop 0..1"""
    if a <= 0: return
    for d in range(7):
        font(ctx, 20, "Black"); text(ctx, days[d], x + d * (cw + 14) + cw / 2, y - 16, A_(MUTED, a * lab_a), align="center", spacing=2)
        for hr in range(24):
            k = d * 24 + hr; q = clamp(pop * 1.6 - k / 168 * 0.6)
            if q <= 0: continue
            on = (d, hr) in lit
            c = col if on else hexc("26324D")
            ctx.set_source_rgba(*c[:3], a * q); rrect(ctx, x + d * (cw + 14), y + hr * (ch + 3), cw, ch, 3); ctx.fill()
            if on: glow(ctx, x + d * (cw + 14) + cw / 2, y + hr * (ch + 3) + ch / 2, 60, col, 0.5 * a)

def auto_rickshaw(ctx, cx, base, s, a=1.0, t=0.0, col=hexc("2E9E6A"), roof=hexc("F2C94C")):
    if a <= 0: return
    r = 0.12 * s
    for wx in (cx - 0.3 * s, cx + 0.38 * s):
        ctx.set_source_rgba(*hexc("1A2234")[:3], a); ctx.arc(wx, base - r, r, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); ctx.arc(wx, base - r, r * 0.45, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*roof[:3], a)
    ctx.move_to(cx - 0.48 * s, base - 0.3 * s); ctx.line_to(cx - 0.48 * s, base - 0.72 * s); ctx.curve_to(cx - 0.3 * s, base - 0.88 * s, cx + 0.2 * s, base - 0.88 * s, cx + 0.32 * s, base - 0.74 * s)
    ctx.line_to(cx + 0.32 * s, base - 0.66 * s); ctx.line_to(cx - 0.4 * s, base - 0.66 * s); ctx.line_to(cx - 0.4 * s, base - 0.3 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(cx - 0.48 * s, base - 0.3 * s); ctx.line_to(cx - 0.48 * s, base - 0.16 * s); ctx.line_to(cx + 0.5 * s, base - 0.16 * s)
    ctx.line_to(cx + 0.52 * s, base - 0.42 * s); ctx.line_to(cx + 0.32 * s, base - 0.68 * s); ctx.line_to(cx + 0.24 * s, base - 0.68 * s)
    ctx.line_to(cx + 0.24 * s, base - 0.3 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(0.75, 0.85, 1.0, 0.45 * a); ctx.move_to(cx + 0.28 * s, base - 0.64 * s); ctx.line_to(cx + 0.46 * s, base - 0.42 * s); ctx.line_to(cx + 0.28 * s, base - 0.42 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("FFE08A")[:3], a); ctx.arc(cx + 0.5 * s, base - 0.32 * s, 0.03 * s, 0, 6.283); ctx.fill()

def sewing_machine(ctx, cx, base, s, a=1.0, t=0.0, run=0.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("7A4E2D")[:3], a); rrect(ctx, cx - 0.6 * s, base - 0.1 * s, 1.2 * s, 0.1 * s, 0.02 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("1F2433")[:3], a)
    ctx.move_to(cx - 0.45 * s, base - 0.1 * s); ctx.line_to(cx - 0.45 * s, base - 0.62 * s); ctx.curve_to(cx - 0.45 * s, base - 0.72 * s, cx - 0.35 * s, base - 0.72 * s, cx - 0.3 * s, base - 0.72 * s)
    ctx.line_to(cx + 0.38 * s, base - 0.72 * s); ctx.line_to(cx + 0.38 * s, base - 0.38 * s); ctx.line_to(cx + 0.24 * s, base - 0.38 * s)
    ctx.line_to(cx + 0.24 * s, base - 0.56 * s); ctx.line_to(cx - 0.28 * s, base - 0.56 * s); ctx.line_to(cx - 0.28 * s, base - 0.1 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.rectangle(cx - 0.4 * s, base - 0.68 * s, 0.6 * s, 0.03 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); ctx.arc(cx - 0.5 * s, base - 0.45 * s, 0.13 * s, 0, 6.283); ctx.fill()
    ny = base - 0.38 * s + 0.05 * s * abs(math.sin(t * 25 * run))
    ctx.set_source_rgba(*hexc("DCE4F0")[:3], a); ctx.rectangle(cx + 0.3 * s, ny, 0.02 * s, 0.22 * s); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(cx + 0.05 * s, base - 0.16 * s, 0.5 * s, 0.05 * s); ctx.fill()

def magnifier(ctx, cx, cy, r, a=1.0, rot=0.6, col=hexc("DCE4F0")):
    if a <= 0: return
    ctx.set_source_rgba(0.7, 0.85, 1.0, 0.15 * a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(r * 0.18); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()
    ctx.set_line_width(r * 0.26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx + math.cos(rot) * r * 1.08, cy + math.sin(rot) * r * 1.08); ctx.line_to(cx + math.cos(rot) * r * 1.9, cy + math.sin(rot) * r * 1.9); ctx.stroke()

def degree(ctx, cx, cy, s, a=1.0, rot=-0.2):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*hexc("F4E9CF")[:3], a); rrect(ctx, -s / 2, -0.12 * s, s, 0.24 * s, 0.1 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("D9C59A")[:3], a); ctx.arc(-s / 2, 0, 0.12 * s, 0, 6.283); ctx.fill(); ctx.arc(s / 2, 0, 0.12 * s, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(-0.06 * s, -0.12 * s, 0.12 * s, 0.24 * s); ctx.fill()
    ctx.restore()

def film_strip(ctx, x, y, n, fw, a=1.0, p=1.0, col=AMBER, lit=-1, label=None, fh=None):
    """horizontal film strip of n frames from x; frames appear with p"""
    if a <= 0: return
    fh = fh or fw * 0.78; w = n * (fw + 10) + 10
    ctx.set_source_rgba(*hexc("10141D")[:3], a); rrect(ctx, x, y - fh / 2 - 22, w * clamp(p * 1.2), fh + 44, 8); ctx.fill()
    for k in range(int(w * clamp(p * 1.2) / 26)):
        ctx.set_source_rgba(1, 1, 1, 0.5 * a); rrect(ctx, x + 8 + k * 26, y - fh / 2 - 16, 12, 9, 2); ctx.fill(); rrect(ctx, x + 8 + k * 26, y + fh / 2 + 7, 12, 9, 2); ctx.fill()
    for k in range(n):
        q = clamp(p * n * 1.1 - k)
        if q <= 0: continue
        c = col if k == lit or lit == -2 else hexc("3A4A6A")
        ctx.set_source_rgba(*c[:3], a * q); rrect(ctx, x + 10 + k * (fw + 10), y - fh / 2, fw, fh, 4); ctx.fill()
    if label:
        font(ctx, 24, "Black"); text(ctx, label, x - 24, y + 9, A_(WHITE, a), align="right", spacing=2)

def polaroid_cover(ctx, old, new, p):
    """the old scene is snapped like a photo: flash, it shrinks into an instant photo and drops away"""
    ctx.set_source(new); ctx.paint()
    if p < 0.88:
        k = eio(clamp(p / 0.4)); q = clamp((p - 0.38) / 0.5) ** 2
        sc = mix(1.0, 0.42, k)
        cx, cy = W / 2 + q * 260, H / 2 + q * (H * 0.95)
        rot = mix(0, -0.07, k) + q * 0.5
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(sc, sc)
        bw = 60 * k
        ctx.set_source_rgba(0, 0, 0, 0.35 * k); rrect(ctx, -W / 2 - bw + 20, -H / 2 - bw + 30, W + 2 * bw, H + bw + bw * 3.2, 10); ctx.fill()
        ctx.set_source_rgba(*hexc("F4F1EA")[:3], k); rrect(ctx, -W / 2 - bw, -H / 2 - bw, W + 2 * bw, H + bw + bw * 3.2, 10); ctx.fill()
        ctx.translate(-W / 2, -H / 2); ctx.rectangle(0, 0, W, H); ctx.clip()
        ctx.set_source(old); ctx.paint()
        ctx.restore()
    fl = clamp(1 - p / 0.16)
    if fl > 0: ctx.set_source_rgba(1, 1, 1, 0.85 * fl); ctx.paint()
