import math, cairo
from common import *
from fx import *
from fx3 import any_flag
from obj17 import cflag, cur_coin

PAGE = hexc("EFE6D0"); PAGE_D = hexc("D8CCB0"); PAGE_L = hexc("F7F1E2")
COVER = hexc("1B2F5E"); COVER_D = hexc("12224A")
INK_IN = hexc("2E9E6B")    # entry stamps, green
INK_OUT = hexc("D9534F")   # exit stamps, red
INK_BLUE = hexc("3B6FC9")
WOOD = hexc("8A5A34"); WOOD_D = hexc("5E3B20")


def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-4 else 1e-4, sy if abs(sy) > 1e-4 else 1e-4)


def _r(k, s=0):
    v = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)


# ------------------------------------------------------------------ small flags drawn in code
def _clip_circle(ctx, cx, cy, r):
    ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.clip()


def _ring(ctx, cx, cy, r, a):
    ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()


def ae_flag(ctx, cx, cy, r, a=1.0):
    _clip_circle(ctx, cx, cy, r)
    for k, c in enumerate(("00843D", "FFFFFF", "000000")):
        ctx.set_source_rgba(*hexc(c)[:3], a); ctx.rectangle(cx - r, cy - r + k * 2 * r / 3, 2 * r, 2 * r / 3 + 1); ctx.fill()
    ctx.set_source_rgba(*hexc("EF3340")[:3], a); ctx.rectangle(cx - r, cy - r, r * 0.55, 2 * r); ctx.fill()
    ctx.restore(); _ring(ctx, cx, cy, r, a)


def sa_flag(ctx, cx, cy, r, a=1.0):
    _clip_circle(ctx, cx, cy, r)
    ctx.set_source_rgba(*hexc("006C35")[:3], a); ctx.rectangle(cx - r, cy - r, 2 * r, 2 * r); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(max(1.5, r * 0.09))
    ctx.move_to(cx - r * 0.5, cy - r * 0.2)
    for k in range(9): ctx.line_to(cx - r * 0.5 + k * r * 0.125, cy - r * 0.2 + (0.08 if k % 2 else -0.08) * r)
    ctx.stroke()
    ctx.move_to(cx - r * 0.55, cy + r * 0.22); ctx.line_to(cx + r * 0.5, cy + r * 0.22); ctx.stroke()
    ctx.restore(); _ring(ctx, cx, cy, r, a)


def th_flag(ctx, cx, cy, r, a=1.0):
    _clip_circle(ctx, cx, cy, r)
    for (y0, y1, c) in ((0, 1, "A51931"), (1, 2, "F4F5F8"), (2, 4, "2D2A4A"), (4, 5, "F4F5F8"), (5, 6, "A51931")):
        ctx.set_source_rgba(*hexc(c)[:3], a); ctx.rectangle(cx - r, cy - r + y0 * r / 3, 2 * r, (y1 - y0) * r / 3 + 1); ctx.fill()
    ctx.restore(); _ring(ctx, cx, cy, r, a)


def sg_flag(ctx, cx, cy, r, a=1.0):
    _clip_circle(ctx, cx, cy, r)
    ctx.set_source_rgba(*hexc("EF3340")[:3], a); ctx.rectangle(cx - r, cy - r, 2 * r, r); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.rectangle(cx - r, cy, 2 * r, r); ctx.fill()
    ctx.arc(cx - r * 0.42, cy - r * 0.48, r * 0.3, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("EF3340")[:3], a); ctx.arc(cx - r * 0.32, cy - r * 0.48, r * 0.28, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a)
    for k in range(5):
        an = -math.pi / 2 + k * 6.283 / 5
        ctx.arc(cx - r * 0.05 + math.cos(an) * r * 0.17, cy - r * 0.48 + math.sin(an) * r * 0.17, r * 0.045, 0, 6.283); ctx.fill()
    ctx.restore(); _ring(ctx, cx, cy, r, a)


def flag40(ctx, code, cx, cy, r, a=1.0):
    if a <= 0: return
    {"ae": ae_flag, "sa": sa_flag, "th": th_flag, "sg": sg_flag}.get(code, lambda c, x, y, rr, aa: cflag(c, code, x, y, rr, aa))(ctx, cx, cy, r, a)


# ------------------------------------------------------------------ stamps
def plane_glyph(ctx, x, y, s, rot, col, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); rrect(ctx, -s, -s * 0.13, 2 * s, s * 0.26, s * 0.13); ctx.fill()
    ctx.move_to(-s * 0.05, 0); ctx.line_to(s * 0.3, -s * 0.8); ctx.line_to(s * 0.52, -s * 0.8); ctx.line_to(s * 0.38, 0); ctx.close_path(); ctx.fill()
    ctx.move_to(-s * 0.05, 0); ctx.line_to(s * 0.3, s * 0.8); ctx.line_to(s * 0.52, s * 0.8); ctx.line_to(s * 0.38, 0); ctx.close_path(); ctx.fill()
    ctx.move_to(-s * 0.85, 0); ctx.line_to(-s * 0.72, -s * 0.42); ctx.line_to(-s * 0.58, -s * 0.42); ctx.line_to(-s * 0.6, 0); ctx.close_path(); ctx.fill()
    ctx.restore()


def stamp_mark(ctx, x, y, s, a=1.0, rot=0.0, kind="in", shape=0, txt=None, sub=None, pop=1.0):
    """an inked passport stamp. kind 'in' (green, plane landing) or 'out' (red, plane taking off).
    shape 0 rounded rectangle, 1 circle, 2 oval. pop: 0..1 slam-in (big and faint to settled)."""
    if a <= 0 or pop <= 0: return
    col = INK_IN if kind == "in" else INK_OUT
    sc = mix(1.6, 1.0, eo3(clamp(pop))); aa = a * clamp(pop * 2.5) * 0.92
    txt = txt or ("ARRIVED" if kind == "in" else "DEPARTED")
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); SCs(ctx, sc)
    ctx.new_path(); ctx.set_source_rgba(*col[:3], aa)
    if shape == 1:
        ctx.set_line_width(s * 0.07); ctx.arc(0, 0, s * 0.62, 0, 6.283); ctx.stroke()
        ctx.set_line_width(s * 0.025); ctx.arc(0, 0, s * 0.5, 0, 6.283); ctx.stroke()
        plane_glyph(ctx, 0, -s * 0.18, s * 0.2, 0.5 if kind == "in" else -0.5, col, aa)
        font(ctx, s * 0.15, "Black"); text(ctx, txt, 0, s * 0.14, A_(col, aa), align="center")
        font(ctx, s * 0.1, "Bold"); text(ctx, sub or "INDIA", 0, s * 0.32, A_(col, aa), align="center")
    else:
        w, h = (s * 1.35, s * 0.82) if shape == 0 else (s * 1.4, s * 0.9)
        ctx.set_line_width(s * 0.06)
        if shape == 0: rrect(ctx, -w / 2, -h / 2, w, h, s * 0.12)
        else: ctx.save(); SCs(ctx, w / 2, h / 2); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
        ctx.stroke(); ctx.set_line_width(s * 0.02)
        if shape == 0: rrect(ctx, -w / 2 + s * 0.08, -h / 2 + s * 0.08, w - s * 0.16, h - s * 0.16, s * 0.07)
        else: ctx.save(); SCs(ctx, w / 2 - s * 0.08, h / 2 - s * 0.08); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
        ctx.stroke()
        plane_glyph(ctx, -w * 0.28, -h * 0.05, s * 0.16, 0.5 if kind == "in" else -0.5, col, aa)
        font(ctx, s * 0.16, "Black"); text(ctx, txt, w * 0.08, -h * 0.02, A_(col, aa), align="center")
        font(ctx, s * 0.1, "Bold"); text(ctx, sub or ("IMMIGRATION" if kind == "in" else "EMIGRATION"), w * 0.08, h * 0.24, A_(col, aa), align="center")
    # worn ink: a few page-coloured specks
    ctx.set_source_rgba(*PAGE[:3], 0.55 * aa)
    for k in range(7):
        ctx.new_path(); ctx.arc((_r(k, x) - 0.5) * s * 1.1, (_r(k, y) - 0.5) * s * 0.7, s * 0.03 * (0.5 + _r(k, 3)), 0, 6.283); ctx.fill()
    ctx.restore()


def ghost_stamp(ctx, x, y, s, a, rot=0.0):
    """dashed outline where a stamp used to be (an empty place)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.new_path()
    ctx.set_source_rgba(*INK_IN[:3], 0.55 * a); ctx.set_line_width(s * 0.035); ctx.set_dash([s * 0.08, s * 0.06])
    rrect(ctx, -s * 0.675, -s * 0.41, s * 1.35, s * 0.82, s * 0.12); ctx.stroke(); ctx.set_dash([])
    ctx.restore()


def page_texture(ctx, x, y, w, h, a, seed=0):
    g = cairo.LinearGradient(x, y, x + w, y + h)
    g.add_color_stop_rgba(0, *PAGE_L[:3], a); g.add_color_stop_rgba(1, *PAGE[:3], a)
    ctx.new_path(); ctx.set_source(g); ctx.rectangle(x, y, w, h); ctx.fill()
    ctx.set_source_rgba(*PAGE_D[:3], 0.35 * a); ctx.set_line_width(1.2)
    for k in range(0, int(h), 22):
        ctx.new_path(); ctx.move_to(x + 10, y + k)
        for j in range(0, int(w) - 10, 20):
            ctx.line_to(x + 10 + j, y + k + 5 * math.sin((j + seed * 40) / 34 + k / 50))
        ctx.stroke()
    # faint emblem ring
    ctx.set_source_rgba(*PAGE_D[:3], 0.4 * a); ctx.set_line_width(3)
    ctx.new_path(); ctx.arc(x + w / 2, y + h / 2, min(w, h) * 0.28, 0, 6.283); ctx.stroke()
    ctx.new_path(); ctx.arc(x + w / 2, y + h / 2, min(w, h) * 0.2, 0, 6.283); ctx.stroke()


def stamp_slots(n, w, h, seed):
    """deterministic stamp positions inside a page (relative to page centre)"""
    cols = 3 if n > 6 else 2
    out = []
    for k in range(n):
        r, c = divmod(k % 12, cols)
        layer = k // 12
        px = (c + 0.5) / cols - 0.5 + (_r(k, seed) - 0.5) * 0.18 + layer * 0.05
        py = (r + 0.5) / max(1, math.ceil(min(n, 12) / cols)) - 0.5 + (_r(k, seed + 1) - 0.5) * 0.12 + layer * 0.04
        out.append((px * w * 0.9, py * h * 0.88, (_r(k, seed + 2) - 0.5) * 0.5, k % 3))
    return out


def passport(ctx, cx, cy, pw, ph, a=1.0, n_in=0.0, n_out=0.0, open_=1.0, labels=0.0, hi_in=0.0, hi_out=0.0, sin=None, sout=None, cap_in=None, cap_out=None, ghost_in=0, ghost_a=0.0):
    """open passport, two pages each pw x ph, centred at (cx, cy).
    n_in / n_out: number of stamps (fractional part animates the newest stamp)."""
    if a <= 0: return
    sin = sin or pw * 0.28; sout = sout or pw * 0.28
    ctx.save()
    # shadow and cover
    ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, cx - pw - 22 + 14, cy - ph / 2 - 20 + 20, 2 * pw + 44, ph + 40, 22); ctx.fill()
    ctx.set_source_rgba(*COVER[:3], a); rrect(ctx, cx - pw - 22, cy - ph / 2 - 20, 2 * pw + 44, ph + 40, 22); ctx.fill()
    ctx.set_source_rgba(*hexc("C9A44A")[:3], 0.6 * a); ctx.set_line_width(2); rrect(ctx, cx - pw - 12, cy - ph / 2 - 10, 2 * pw + 24, ph + 20, 16); ctx.stroke()
    for side, (n, kind, seed, hi, ss, cap) in enumerate(((n_in, "in", 3, hi_in, sin, cap_in), (n_out, "out", 7, hi_out, sout, cap_out))):
        x0 = cx - pw if side == 0 else cx
        page_texture(ctx, x0, cy - ph / 2, pw, ph, a, seed)
        if hi > 0:
            ctx.new_path(); ctx.set_source_rgba(*(INK_IN if side == 0 else INK_OUT)[:3], 0.12 * hi * a); ctx.rectangle(x0, cy - ph / 2, pw, ph); ctx.fill()
        if labels > 0:
            font(ctx, max(10, pw * 0.05), "Black")
            text(ctx, "COMING IN" if side == 0 else "GOING OUT", x0 + pw / 2, cy - ph / 2 + pw * 0.08, A_(INK_IN if side == 0 else INK_OUT, labels * a), align="center", spacing=3)
        ctx.save(); ctx.new_path(); ctx.rectangle(x0 + 4, cy - ph / 2 + 2, pw - 8, ph - 4); ctx.clip()
        nn = int(math.ceil(n - 1e-6)) if n > 0 else 0
        slots = stamp_slots(max(cap or nn, nn, 1, ghost_in if side == 0 else 0), pw, ph * 0.86, seed)
        if side == 0 and ghost_a > 0:
            for k in range(nn, ghost_in):
                px, py, rot, shp = slots[k]
                ghost_stamp(ctx, x0 + pw / 2 + px, cy + ph * 0.05 + py, ss, ghost_a * a, rot)
        for k in range(nn):
            px, py, rot, shp = slots[k]
            pop = clamp(n - k) if k == nn - 1 else 1.0
            stamp_mark(ctx, x0 + pw / 2 + px, cy + ph * 0.05 + py, ss, a, rot, kind, shp, pop=pop)
        ctx.restore()
    # spine
    g = cairo.LinearGradient(cx - 40, 0, cx + 40, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0, 0, 0, 0.28 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.new_path(); ctx.set_source(g); ctx.rectangle(cx - 40, cy - ph / 2, 80, ph); ctx.fill()
    ctx.restore()


def closed_passport(ctx, cx, cy, w, h, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, -w / 2 + 10, -h / 2 + 14, w, h, w * 0.06); ctx.fill()
    ctx.set_source_rgba(*COVER[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.06); ctx.fill()
    gold = hexc("D8B860")
    ctx.set_source_rgba(*gold[:3], a); ctx.set_line_width(w * 0.02)
    ctx.new_path(); ctx.arc(0, -h * 0.05, w * 0.2, 0, 6.283); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -h * 0.05, w * 0.12, 0, 6.283); ctx.stroke()
    font(ctx, w * 0.13, "Black"); text(ctx, "PASSPORT", 0, -h * 0.3, A_(gold, a), align="center", spacing=4)
    rrect(ctx, -w * 0.12, h * 0.3, w * 0.24, h * 0.1, 4); ctx.set_line_width(w * 0.012); ctx.stroke()
    ctx.restore()


def rubber_stamp(ctx, x, base, s, a=1.0, lift=0.0, ink=INK_IN):
    """hand stamp: rubber face sits on base when lift=0"""
    if a <= 0: return
    y = base - lift * s * 1.2
    ctx.save(); ctx.new_path()
    ctx.set_source_rgba(0, 0, 0, 0.25 * a * (1 - lift)); ctx.save(); ctx.translate(x, base + 6); SCs(ctx, s * 0.7, s * 0.12); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*ink[:3], a); rrect(ctx, x - s * 0.55, y - s * 0.12, s * 1.1, s * 0.12, s * 0.03); ctx.fill()
    g = cairo.LinearGradient(x - s * 0.6, 0, x + s * 0.6, 0)
    g.add_color_stop_rgba(0, *WOOD_D[:3], a); g.add_color_stop_rgba(0.5, *WOOD[:3], a); g.add_color_stop_rgba(1, *WOOD_D[:3], a)
    ctx.set_source(g); rrect(ctx, x - s * 0.6, y - s * 0.4, s * 1.2, s * 0.3, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*WOOD_D[:3], a); rrect(ctx, x - s * 0.12, y - s * 0.85, s * 0.24, s * 0.5, s * 0.08); ctx.fill()
    g2 = cairo.RadialGradient(x - s * 0.1, y - s * 1.05, s * 0.05, x, y - s * 0.95, s * 0.35)
    g2.add_color_stop_rgba(0, *hexc("B57A48")[:3], a); g2.add_color_stop_rgba(1, *WOOD_D[:3], a)
    ctx.set_source(g2); ctx.save(); ctx.translate(x, y - s * 0.98); SCs(ctx, s * 0.32, s * 0.24); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ transition: a passport page turns
def page_turn_cover(ctx, old, new, p, bg):
    q = eio(clamp(p))
    fold = W * 1.02 - q * W * 1.55          # fold line moves right to left
    bg(ctx); ctx.set_source(old); ctx.paint()
    fx_ = max(fold, -10)
    ctx.save(); ctx.new_path(); ctx.rectangle(fx_, 0, W - fx_ + 20, H); ctx.clip(); ctx.set_source(new); ctx.paint()
    # shadow cast on the new page, right of the fold
    sg = cairo.LinearGradient(fx_, 0, fx_ + 160, 0)
    sg.add_color_stop_rgba(0, 0, 0, 0, 0.45); sg.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(sg); ctx.rectangle(fx_, 0, 160, H); ctx.fill()
    ctx.restore()
    # the back of the turning page: a strip left of the fold, narrower as the page lies flat
    fw = min(W * 0.42, (W - fold) * 0.55) * (1 - 0.6 * max(0, q - 0.6) / 0.4)
    if fw > 2:
        x0 = fold - fw
        ctx.save(); ctx.new_path(); ctx.rectangle(x0, -20, fw, H + 40); ctx.clip()
        page_texture(ctx, x0 - 20, -20, fw + 40, H + 40, 1.0, 5)
        cg = cairo.LinearGradient(x0, 0, fold, 0)
        cg.add_color_stop_rgba(0, 0, 0, 0, 0.0); cg.add_color_stop_rgba(0.75, 0, 0, 0, 0.12); cg.add_color_stop_rgba(1, 0, 0, 0, 0.42)
        ctx.set_source(cg); ctx.rectangle(x0, -20, fw, H + 40); ctx.fill()
        ctx.restore()
        lg = cairo.LinearGradient(x0 - 60, 0, x0, 0)
        lg.add_color_stop_rgba(0, 0, 0, 0, 0); lg.add_color_stop_rgba(1, 0, 0, 0, 0.3)
        ctx.new_path(); ctx.set_source(lg); ctx.rectangle(x0 - 60, 0, 60, H); ctx.fill()


# ------------------------------------------------------------------ places and people
def pink_hotel(ctx, x, base, s, a=1.0, lit=1.0):
    """a pink-stone heritage hotel with arched windows and small domes (generic, not a real building)"""
    if a <= 0: return
    pink = hexc("D98A7A"); pink_d = hexc("B06A5C")
    w, h = s * 4.2, s * 2.4
    ctx.save(); ctx.new_path()
    ctx.set_source_rgba(*pink[:3], a); ctx.rectangle(x - w / 2, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*pink_d[:3], a); ctx.rectangle(x - w / 2, base - h, w, s * 0.18); ctx.fill()
    for k in (-1, 0, 1):
        dx = x + k * w * 0.36
        ctx.set_source_rgba(*pink[:3], a); ctx.rectangle(dx - s * 0.35, base - h - s * 0.4, s * 0.7, s * 0.4); ctx.fill()
        ctx.new_path(); ctx.arc(dx, base - h - s * 0.4, s * 0.35, math.pi, 0); ctx.fill()
        ctx.set_source_rgba(*hexc("E8B75A")[:3], a); ctx.rectangle(dx - s * 0.03, base - h - s * 0.95, s * 0.06, s * 0.2); ctx.fill()
    for r in range(2):
        for c in range(7):
            wx = x - w / 2 + s * 0.35 + c * (w - s * 0.7) / 6; wy = base - h + s * 0.45 + r * s * 0.9
            ctx.set_source_rgba(*pink_d[:3], a); ctx.new_path(); ctx.rectangle(wx - s * 0.18, wy, s * 0.36, s * 0.45); ctx.arc(wx, wy, s * 0.18, math.pi, 0); ctx.fill()
            ctx.set_source_rgba(*hexc("FFD98A")[:3], a * lit * (0.5 + 0.5 * _r(r * 7 + c))); ctx.new_path(); ctx.rectangle(wx - s * 0.12, wy + 2, s * 0.24, s * 0.4); ctx.arc(wx, wy + 2, s * 0.12, math.pi, 0); ctx.fill()
    ctx.set_source_rgba(*hexc("6B3B2E")[:3], a); ctx.new_path(); ctx.rectangle(x - s * 0.3, base - s * 0.7, s * 0.6, s * 0.7); ctx.arc(x, base - s * 0.7, s * 0.3, math.pi, 0); ctx.fill()
    font(ctx, s * 0.26, "Black"); text(ctx, "HOTEL", x, base - h + s * 0.14 - s * 0.02, A_(WHITE, 0.0 * a), align="center")
    ctx.restore()


def houseboat(ctx, x, wl, s, a=1.0, t=0.0):
    """a Kerala-style houseboat with an arched thatch roof"""
    if a <= 0: return
    bob = math.sin(t * 1.6) * s * 0.04
    ctx.save(); ctx.translate(0, bob); ctx.new_path()
    ctx.set_source_rgba(*hexc("5A3A22")[:3], a)
    ctx.move_to(x - s * 2.2, wl - s * 0.35); ctx.curve_to(x - s * 1.6, wl + s * 0.25, x + s * 1.6, wl + s * 0.25, x + s * 2.3, wl - s * 0.45)
    ctx.line_to(x + s * 2.0, wl - s * 0.2); ctx.line_to(x - s * 1.9, wl - s * 0.15); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("C9A15E")[:3], a)
    ctx.move_to(x - s * 1.6, wl - s * 0.2); ctx.curve_to(x - s * 1.5, wl - s * 1.25, x + s * 1.4, wl - s * 1.25, x + s * 1.5, wl - s * 0.2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("8E6A35")[:3], a); ctx.set_line_width(max(1, s * 0.04))
    for k in range(9):
        xx = x - s * 1.35 + k * s * 0.33
        ctx.new_path(); ctx.move_to(xx, wl - s * 0.25); ctx.line_to(xx + s * 0.05, wl - s * 0.95 + abs(k - 4) * s * 0.06); ctx.stroke()
    ctx.set_source_rgba(*hexc("FFD98A")[:3], 0.8 * a)
    for k in range(4): ctx.new_path(); ctx.rectangle(x - s * 1.0 + k * s * 0.55, wl - s * 0.62, s * 0.3, s * 0.25); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.set_line_width(2)
    for k in range(3):
        ctx.new_path(); ctx.move_to(x - s * 2.4 - k * 30, wl + 8 + k * 10); ctx.line_to(x + s * 2.4 + k * 30, wl + 8 + k * 10); ctx.stroke()


def money_coin(ctx, x, y, r, sym, a=1.0):
    col = {"$": hexc("5FAE6E"), "£": hexc("9C6ADE"), "€": hexc("4C7BD9"), "₹": hexc("F5A524"), "D": hexc("2FA3A0")}.get(sym, SLATE)
    cur_coin(ctx, x, y, r, "AED" if sym == "D" else sym, col, a)


def exchange_board(ctx, x, y, s, a=1.0, t=0.0, rev=False):
    """a money-changer counter: foreign coins on one side, rupees on the other"""
    if a <= 0: return
    w, h = s * 6, s * 2.2
    ctx.save(); ctx.new_path()
    ctx.set_source_rgba(*hexc("13213D")[:3], 0.96 * a); rrect(ctx, x - w / 2, y - h / 2, w, h, s * 0.25); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 0.6 * a); ctx.set_line_width(2); rrect(ctx, x - w / 2, y - h / 2, w, h, s * 0.25); ctx.stroke()
    font(ctx, s * 0.3, "Black"); text(ctx, "MONEY EXCHANGE", x, y - h / 2 + s * 0.45, A_(AMBER2, a), align="center", spacing=3)
    left = ["₹"] if rev else ["$", "£", "€"]
    right = ["D"] if rev else ["₹"]
    for k, sym in enumerate(left):
        money_coin(ctx, x - w * 0.3 + (k - (len(left) - 1) / 2) * s * 0.9, y + s * 0.25, s * 0.38, sym, a)
    arrow(ctx, x - s * 0.6, y + s * 0.25, x + s * 0.6, y + s * 0.25, a, WHITE, max(3, s * 0.08))
    for k, sym in enumerate(right):
        money_coin(ctx, x + w * 0.3, y + s * 0.25, s * 0.5, sym, a)
    ctx.restore()


def export_crate(ctx, x, base, s, a=1.0, label="EXPORT"):
    if a <= 0: return
    ctx.save(); ctx.new_path()
    ctx.set_source_rgba(*hexc("A8743F")[:3], a); rrect(ctx, x - s, base - s * 1.3, s * 2, s * 1.3, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*hexc("7A5129")[:3], a); ctx.set_line_width(s * 0.08)
    for k in range(1, 4): ctx.new_path(); ctx.move_to(x - s, base - k * s * 0.325); ctx.line_to(x + s, base - k * s * 0.325); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - s, base - s * 1.3); ctx.line_to(x + s, base); ctx.stroke()
    font(ctx, s * 0.36, "Black"); w = text_w(ctx, label, 2) + s * 0.4
    ctx.set_source_rgba(*INK_OUT[:3], 0.92 * a); rrect(ctx, x - w / 2, base - s * 0.9, w, s * 0.52, s * 0.1); ctx.fill()
    text(ctx, label, x, base - s * 0.52, A_(WHITE, a), align="center", spacing=2)
    ctx.restore()


def job_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """driver (wheel), cook (hat), guide (flag), hotel staff (key)"""
    if a <= 0: return
    ctx.save(); ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.1)
    if kind == "driver":
        ctx.arc(x, y, s * 0.6, 0, 6.283); ctx.stroke(); ctx.new_path(); ctx.arc(x, y, s * 0.14, 0, 6.283); ctx.fill()
        for an in (math.pi / 2, math.pi * 7 / 6, -math.pi / 6):
            ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + math.cos(an) * s * 0.58, y + math.sin(an) * s * 0.58); ctx.stroke()
    elif kind == "cook":
        for dx in (-0.3, 0, 0.3): ctx.new_path(); ctx.arc(x + dx * s, y - s * 0.25, s * 0.3, 0, 6.283); ctx.fill()
        rrect(ctx, x - s * 0.42, y - s * 0.2, s * 0.84, s * 0.65, s * 0.06); ctx.fill()
    elif kind == "guide":
        ctx.new_path(); ctx.move_to(x - s * 0.35, y + s * 0.65); ctx.line_to(x - s * 0.35, y - s * 0.65); ctx.stroke()
        ctx.new_path(); ctx.move_to(x - s * 0.33, y - s * 0.65); ctx.line_to(x + s * 0.5, y - s * 0.42); ctx.line_to(x - s * 0.33, y - s * 0.18); ctx.close_path(); ctx.fill()
    else:
        ctx.arc(x - s * 0.25, y, s * 0.28, 0, 6.283); ctx.stroke()
        ctx.new_path(); ctx.move_to(x + 0.03 * s, y); ctx.line_to(x + s * 0.62, y); ctx.stroke()
        ctx.new_path(); ctx.move_to(x + s * 0.45, y); ctx.line_to(x + s * 0.45, y + s * 0.2); ctx.stroke()
    ctx.restore()


def trip_icon(ctx, kind, x, y, s, a=1.0, col=WHITE):
    """work (briefcase), study (cap), business (chart), pilgrimage (temple bell), holiday (sun)"""
    if a <= 0: return
    ctx.save(); ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.1)
    if kind == "work":
        rrect(ctx, x - s * 0.6, y - s * 0.3, s * 1.2, s * 0.8, s * 0.1); ctx.fill()
        ctx.new_path(); rrect(ctx, x - s * 0.22, y - s * 0.55, s * 0.44, s * 0.3, s * 0.08); ctx.stroke()
    elif kind == "study":
        ctx.move_to(x - s * 0.7, y - s * 0.1); ctx.line_to(x, y - s * 0.45); ctx.line_to(x + s * 0.7, y - s * 0.1); ctx.line_to(x, y + s * 0.25); ctx.close_path(); ctx.fill()
        ctx.new_path(); ctx.move_to(x - s * 0.4, y + s * 0.05); ctx.line_to(x - s * 0.4, y + s * 0.45); ctx.line_to(x + s * 0.4, y + s * 0.45); ctx.line_to(x + s * 0.4, y + s * 0.05); ctx.stroke()
    elif kind == "business":
        for k, hh in enumerate((0.4, 0.7, 1.0)): ctx.new_path(); ctx.rectangle(x - s * 0.6 + k * s * 0.45, y + s * 0.5 - hh * s, s * 0.32, hh * s); ctx.fill()
    elif kind == "pilgrim":
        ctx.move_to(x - s * 0.5, y + s * 0.5); ctx.line_to(x - s * 0.5, y - s * 0.05); ctx.line_to(x, y - s * 0.6); ctx.line_to(x + s * 0.5, y - s * 0.05); ctx.line_to(x + s * 0.5, y + s * 0.5); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); rrect(ctx, x - s * 0.15, y + s * 0.1, s * 0.3, s * 0.4, s * 0.12); ctx.fill()
    else:
        ctx.arc(x, y, s * 0.3, 0, 6.283); ctx.fill()
        for k in range(8):
            an = k * 6.283 / 8; ctx.new_path(); ctx.move_to(x + math.cos(an) * s * 0.42, y + math.sin(an) * s * 0.42); ctx.line_to(x + math.cos(an) * s * 0.62, y + math.sin(an) * s * 0.62); ctx.stroke()
    ctx.restore()


def runway_scene(ctx, t, a=1.0, horizon=640):
    """night airport: sky, distant terminal lights, runway lights"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, horizon)
    g.add_color_stop_rgba(0, *hexc("070D1A")[:3], a); g.add_color_stop_rgba(1, *hexc("1B2C52")[:3], a)
    ctx.new_path(); ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, horizon + 400); ctx.fill()
    g2 = cairo.LinearGradient(0, horizon, 0, H)
    g2.add_color_stop_rgba(0, *hexc("16213A")[:3], a); g2.add_color_stop_rgba(1, *hexc("0B1222")[:3], a)
    ctx.set_source(g2); ctx.rectangle(-400, horizon, W + 800, H - horizon + 400); ctx.fill()
    for k in range(40):  # stars
        ctx.set_source_rgba(1, 1, 1, (0.2 + 0.5 * _r(k, 9)) * a * (0.7 + 0.3 * math.sin(t * 2 + k)))
        ctx.new_path(); ctx.arc(_r(k, 1) * W, _r(k, 2) * horizon * 0.8, 1.2 + _r(k, 3) * 1.5, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("22324F")[:3], a)  # terminal
    ctx.new_path(); ctx.rectangle(260, horizon - 70, 600, 70); ctx.fill(); ctx.rectangle(1180, horizon - 50, 480, 50); ctx.fill()
    ctx.rectangle(940, horizon - 170, 34, 170); ctx.fill(); ctx.rectangle(900, horizon - 210, 114, 50); ctx.fill()
    ctx.set_source_rgba(*hexc("FFD98A")[:3], 0.7 * a)
    for k in range(24): ctx.new_path(); ctx.rectangle(280 + k * 24, horizon - 48, 12, 8); ctx.fill()
    for k in range(18): ctx.new_path(); ctx.rectangle(1200 + k * 25, horizon - 32, 12, 7); ctx.fill()
    # runway in perspective
    ctx.set_source_rgba(*hexc("1E2A44")[:3], a)
    ctx.new_path(); ctx.move_to(860, horizon + 10); ctx.line_to(1060, horizon + 10); ctx.line_to(1500, H + 20); ctx.line_to(420, H + 20); ctx.close_path(); ctx.fill()
    for k in range(10):
        u = (k / 10 + t * 0.4) % 1.0; uu = u * u
        y = horizon + 14 + uu * (H - horizon); hw = 8 + uu * 30
        ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.new_path(); ctx.rectangle(960 - hw / 2 * 0.3, y, hw * 0.3, 4 + uu * 30); ctx.fill()
    for side in (-1, 1):
        for k in range(12):
            u = k / 12; y = horizon + 12 + u * u * (H - horizon)
            x = 960 + side * (100 + u * u * 500)
            ctx.set_source_rgba(*(INK_OUT if side > 0 else hexc("FFD98A"))[:3], 0.8 * a)
            ctx.new_path(); ctx.arc(x, y, 2 + u * 5, 0, 6.283); ctx.fill()
