"""objects for video 47 (generic medicines): a masala tin with a timed lock (the patent), a recipe card,
small kitchens, seller tins, vaccine vials, a 20-year patent bar, research flasks, a law book, two routes
to the same pill, spice sacks, a supply pipe with a valve-like gate, a funnel of trials,
and the capsule transition (a giant capsule rolls in over the old scene and splits open on the new one)"""
import math, random, cairo
from common import *
from fx import rtext, rw
from obj29 import capsule_path, pill, ORANGE, ORANGE2

TIN = hexc("B8C3D3"); TIN2 = hexc("E6ECF4"); TIN3 = hexc("7D8BA3")
SPICE = hexc("C8552E"); SPICE2 = hexc("E9894F")
CAPA = hexc("F5A524"); CAPB = hexc("F4F6FA")


def SCx(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)


def _r(k, s=0):
    return (math.sin(k * 12.9898 + s * 78.233) * 43758.5453) % 1.0


def lock_dial(ctx, cx, cy, s, open_=0.0, timer=None, a=1.0, col=AMBER):
    """a padlock with a ring timer around it; timer = fraction of time left (None = no ring)"""
    if a <= 0: return
    if timer is not None:
        r = s * 0.95
        ctx.new_path(); ctx.set_line_width(s * 0.1); ctx.set_source_rgba(*INK[:3], 0.55 * a); ctx.arc(cx, cy + s * 0.15, r, 0, 6.283); ctx.stroke()
        if timer > 0:
            ctx.new_path(); ctx.set_source_rgba(*mixc(GREEN, col, clamp(1 - timer))[:3], a)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.arc(cx, cy + s * 0.15, r, -math.pi / 2, -math.pi / 2 + 6.283 * timer); ctx.stroke()
            ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        for k in range(12):
            an = k / 12 * 6.283
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(2)
            ctx.move_to(cx + math.cos(an) * r * 1.12, cy + s * 0.15 + math.sin(an) * r * 1.12)
            ctx.line_to(cx + math.cos(an) * r * 1.2, cy + s * 0.15 + math.sin(an) * r * 1.2); ctx.stroke()
    lift = open_ * s * 0.35; rot = open_ * 0.5
    ctx.save(); ctx.translate(cx + s * 0.32, cy - s * 0.15 - lift); ctx.rotate(-rot); ctx.translate(-s * 0.32, 0)
    ctx.new_path(); ctx.set_source_rgba(*hexc("AEB8C9")[:3], a); ctx.set_line_width(s * 0.14)
    ctx.arc(0, -s * 0.1, s * 0.32, math.pi, 0); ctx.stroke()
    ctx.move_to(-s * 0.32, -s * 0.1); ctx.line_to(-s * 0.32, s * 0.12 - (s * 0.12 if open_ > 0.5 else 0)); ctx.stroke()
    ctx.move_to(s * 0.32, -s * 0.1); ctx.line_to(s * 0.32, s * 0.15); ctx.stroke()
    ctx.restore()
    g = cairo.LinearGradient(cx - s * 0.6, cy, cx + s * 0.6, cy + s)
    g.add_color_stop_rgba(0, *AMBER2[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.3)[:3], a)
    ctx.new_path(); rrect(ctx, cx - s * 0.6, cy - s * 0.15, s * 1.2, s * 0.95, s * 0.14); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.85 * a); ctx.new_path(); ctx.arc(cx, cy + s * 0.2, s * 0.1, 0, 6.283); ctx.fill()
    ctx.rectangle(cx - s * 0.04, cy + s * 0.22, s * 0.08, s * 0.25); ctx.fill()


def masala_tin(ctx, cx, base, s, a=1.0, label="MASALA", col=SPICE, lid=0.0, lock=None, timer=None, glow_=0.0, sub=None):
    """a round steel spice tin, front view; s = height. lid 0..1 lifts the lid; lock = open amount or None"""
    if a <= 0 or s <= 2: return
    w = s * 0.9; h = s
    if glow_ > 0:
        g = cairo.RadialGradient(cx, base - h / 2, 10, cx, base - h / 2, s * 1.2)
        g.add_color_stop_rgba(0, *AMBER[:3], 0.35 * glow_ * a); g.add_color_stop_rgba(1, *AMBER[:3], 0)
        ctx.new_path(); ctx.set_source(g); ctx.rectangle(cx - s * 1.3, base - h - s * 0.8, s * 2.6, s * 2.4); ctx.fill()
    # shadow
    ctx.new_path(); ctx.save(); ctx.translate(cx, base); SCx(ctx, 1, 0.18); ctx.arc(0, 0, w * 0.6, 0, 6.283); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.fill()
    # body
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *TIN3[:3], a); g.add_color_stop_rgba(0.35, *TIN2[:3], a); g.add_color_stop_rgba(0.7, *TIN[:3], a); g.add_color_stop_rgba(1, *TIN3[:3], a)
    ctx.new_path(); ctx.move_to(cx - w / 2, base - h * 0.86); ctx.line_to(cx - w / 2, base - w * 0.08)
    ctx.save(); ctx.translate(cx, base - w * 0.08); SCx(ctx, 1, 0.16); ctx.arc_negative(0, 0, w / 2, math.pi, 0); ctx.restore()
    ctx.line_to(cx + w / 2, base - h * 0.86); ctx.close_path(); ctx.set_source(g); ctx.fill()
    # label band
    by = base - h * 0.62; bh = h * 0.34
    ctx.new_path(); ctx.set_source_rgba(*col[:3], a); ctx.rectangle(cx - w / 2, by, w, bh); ctx.fill()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.4)[:3], a); ctx.rectangle(cx - w / 2, by + 3, w, 3); ctx.rectangle(cx - w / 2, by + bh - 6, w, 3); ctx.fill()
    if label:
        fs = min(h * 0.13, w * 1.5 / max(4, len(label)))
        font(ctx, fs, "Black"); rtext(ctx, label, cx, by + bh * 0.5 + fs * 0.35 - (fs * 0.35 if sub else 0), A_(WHITE, a), align="center")
        if sub: font(ctx, fs * 0.55, "Bold"); rtext(ctx, sub, cx, by + bh * 0.5 + fs * 0.75, A_(hexc("FFE3C2"), a), align="center")
    # lid
    ly = base - h * 0.86 - lid * h * 0.5; lr = lid * 0.25
    ctx.save(); ctx.translate(cx, ly); ctx.rotate(-lr)
    ctx.new_path(); ctx.set_source_rgba(*TIN3[:3], a); ctx.rectangle(-w * 0.53, -h * 0.1, w * 1.06, h * 0.1); ctx.fill()
    ctx.new_path(); SCx(ctx, 1, 0.2); ctx.arc(0, -h * 0.5, w * 0.53, 0, 6.283)
    ctx.set_source_rgba(*TIN2[:3], a); ctx.fill()
    ctx.new_path(); ctx.arc(0, -h * 0.5, w * 0.36, 0, 6.283); ctx.set_source_rgba(*TIN[:3], a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # lock across lid and body
    if lock is not None:
        lock_dial(ctx, cx, base - h * 0.88, s * 0.24, open_=lock, timer=timer, a=a)


def recipe_card(ctx, cx, cy, w, h, a=1.0, rot=0.0, title="RECIPE"):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("FFF6E6")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 8); ctx.fill()
    font(ctx, h * 0.14, "Black"); rtext(ctx, title, 0, -h / 2 + h * 0.22, A_(SPICE, a), align="center")
    for k in range(4):
        ctx.set_source_rgba(*hexc("C9BFAE")[:3], a); ctx.rectangle(-w * 0.38, -h / 2 + h * (0.38 + 0.13 * k), w * (0.76 - 0.12 * (k % 2)), h * 0.04); ctx.fill()
    ctx.restore()


def kitchen(ctx, cx, base, s, a=1.0, lit=0.0, t=0.0):
    """a small house front with a kitchen window and a pan on a flame; lit 0..1 lights it up"""
    if a <= 0: return
    w = s; h = s * 0.8
    ctx.new_path(); ctx.set_source_rgba(*mixc(hexc("2A3B5E"), hexc("3A5182"), lit)[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 6); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("1C2944"), SPICE, 0.5 * lit)[:3], a)
    ctx.move_to(cx - w * 0.6, base - h + 2); ctx.line_to(cx, base - h - s * 0.4); ctx.line_to(cx + w * 0.6, base - h + 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("111B30"), AMBER2, lit)[:3], a); rrect(ctx, cx - w * 0.3, base - h * 0.75, w * 0.6, h * 0.42, 4); ctx.fill()
    if lit > 0.3:
        q = clamp((lit - 0.3) / 0.7)
        ctx.set_source_rgba(*INK[:3], 0.8 * q * a); ctx.rectangle(cx - w * 0.2, base - h * 0.47, w * 0.4, h * 0.06); ctx.fill()
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.35 * q * a * (1 - ph))
            ctx.arc(cx + (k - 1) * w * 0.1 + 4 * math.sin(t * 2 + k), base - h * 0.5 - ph * h * 0.8, s * 0.05 + ph * s * 0.06, 0, 6.283); ctx.fill()


def vial(ctx, cx, base, s, a=1.0, col=BLUE, fill=1.0, lit=0.0):
    """a small vaccine vial with a coloured cap; s = height"""
    if a <= 0: return
    w = s * 0.42
    ctx.new_path(); ctx.set_source_rgba(*mixc(hexc("2B3A58"), WHITE, 0.15 + 0.5 * lit)[:3], 0.9 * a); rrect(ctx, cx - w / 2, base - s * 0.78, w, s * 0.78, w * 0.18); ctx.fill()
    if fill > 0:
        fh = s * 0.6 * fill
        ctx.set_source_rgba(*mixc(MUTED, col, lit)[:3], 0.85 * a); rrect(ctx, cx - w / 2 + 3, base - 3 - fh, w - 6, fh, w * 0.14); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("4A5A78"), col, 0.4 + 0.6 * lit)[:3], a); rrect(ctx, cx - w * 0.36, base - s, w * 0.72, s * 0.2, 4); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.rectangle(cx - w / 2 + w * 0.15, base - s * 0.7, w * 0.08, s * 0.5); ctx.fill()


def flask(ctx, cx, base, s, a=1.0, col=TEAL, level=0.6, fail=0.0):
    """a conical lab flask; fail 0..1 draws a red cross over it"""
    if a <= 0: return
    ctx.new_path(); ctx.move_to(cx - s * 0.12, base - s); ctx.line_to(cx - s * 0.12, base - s * 0.62); ctx.line_to(cx - s * 0.42, base)
    ctx.line_to(cx + s * 0.42, base); ctx.line_to(cx + s * 0.12, base - s * 0.62); ctx.line_to(cx + s * 0.12, base - s); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(3); ctx.stroke()
    lv = s * 0.62 * level
    ctx.new_path(); ctx.move_to(cx - s * 0.42 * 0.98, base - 2)
    ctx.line_to(cx - s * 0.42 + lv * 0.3 / 0.62 * 0.98, base - lv); ctx.line_to(cx + s * 0.42 - lv * 0.3 / 0.62 * 0.98, base - lv); ctx.line_to(cx + s * 0.42 * 0.98, base - 2); ctx.close_path()
    ctx.set_source_rgba(*col[:3], 0.75 * a); ctx.fill()
    if fail > 0:
        q = clamp(fail); ctx.new_path(); ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(s * 0.09); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        d = s * 0.32
        ctx.move_to(cx - d, base - s * 0.5 - d); ctx.line_to(cx - d + 2 * d * min(1, q * 2), base - s * 0.5 - d + 2 * d * min(1, q * 2)); ctx.stroke()
        if q > 0.5:
            u = (q - 0.5) * 2
            ctx.move_to(cx + d, base - s * 0.5 - d); ctx.line_to(cx + d - 2 * d * u, base - s * 0.5 - d + 2 * d * u); ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def law_book(ctx, cx, cy, s, a=1.0, title="PATENTS ACT", year="1970", col=hexc("7A3B2E")):
    """a thick law book, cover facing; s = height"""
    if a <= 0: return
    w = s * 0.74
    ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, cx - w / 2 + 10, cy - s / 2 + 12, w, s, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("E8DFC9")[:3], a); rrect(ctx, cx - w / 2 + 8, cy - s / 2 + 6, w, s - 4, 6); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - w / 2, cy - s / 2, w, s, 8); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], 0.9 * a); ctx.set_line_width(3); rrect(ctx, cx - w / 2 + 14, cy - s / 2 + 14, w - 28, s - 28, 6); ctx.stroke()
    font(ctx, s * 0.085, "Black"); rtext(ctx, title, cx, cy - s * 0.08, A_(AMBER2, a), align="center")
    font(ctx, s * 0.16, "Black"); rtext(ctx, year, cx, cy + s * 0.16, A_(AMBER2, a), align="center")


def patent_bar(ctx, x, y, w, p, a=1.0, done=0.0, years=20):
    """a 20-year bar that fills with p; done 0..1 turns it green when the patent ends"""
    if a <= 0: return
    h = 34
    ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.08 * a); rrect(ctx, x, y - h / 2, w, h, h / 2); ctx.fill()
    if p > 0:
        ctx.set_source_rgba(*mixc(AMBER, GREEN, done)[:3], 0.9 * a); rrect(ctx, x, y - h / 2, max(h, w * p), h, h / 2); ctx.fill()
    for k in range(years + 1):
        xx = x + w * k / years
        ctx.new_path(); ctx.set_source_rgba(1, 1, 1, (0.5 if k % 5 == 0 else 0.22) * a); ctx.set_line_width(2)
        ctx.move_to(xx, y + h / 2 + 6); ctx.line_to(xx, y + h / 2 + (20 if k % 5 == 0 else 12)); ctx.stroke()
        if k % 5 == 0:
            font(ctx, 22, "Bold"); text(ctx, f"{k}", xx, y + h / 2 + 46, A_(MUTED, a), align="center")


def big_pill(ctx, cx, cy, w, col=CAPA, a=1.0, ang=-0.4, label=None, tag_col=None):
    pill(ctx, cx, cy, w, w * 0.42, col, a, ang)
    if label:
        font(ctx, 24, "Black"); rtext(ctx, label, cx, cy + w * 0.42 + 40, A_(tag_col or WHITE, a), align="center")


def route(ctx, pts, p, col, a=1.0, lw=6, dash=False):
    """a winding path drawn progressively through pts"""
    if p <= 0 or a <= 0: return
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = [math.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b in segs]; tot = sum(L); want = tot * clamp(p)
    ctx.new_path(); ctx.move_to(*pts[0]); acc = 0
    for (p0, p1), l in zip(segs, L):
        if acc + l >= want:
            u = (want - acc) / l if l else 0
            ctx.line_to(p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u); break
        ctx.line_to(*p1); acc += l
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if dash: ctx.set_dash([14, 12])
    ctx.stroke(); ctx.set_dash([]); ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def spice_sack(ctx, cx, base, s, a=1.0, col=hexc("D9C7A0"), spice=SPICE, label=None):
    """a jute sack open at the top with a heap of red spice"""
    if a <= 0: return
    w = s * 0.8; h = s
    ctx.new_path(); ctx.move_to(cx - w * 0.42, base - h * 0.8)
    ctx.curve_to(cx - w * 0.62, base - h * 0.3, cx - w * 0.6, base, cx - w * 0.3, base)
    ctx.line_to(cx + w * 0.3, base); ctx.curve_to(cx + w * 0.6, base, cx + w * 0.62, base - h * 0.3, cx + w * 0.42, base - h * 0.8)
    ctx.close_path(); ctx.set_source_rgba(*col[:3], a); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(cx, base - h * 0.8); SCx(ctx, 1, 0.3); ctx.arc(0, 0, w * 0.42, 0, 6.283); ctx.restore()
    ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(cx, base - h * 0.82); SCx(ctx, 1, 0.55); ctx.arc(0, 0, w * 0.36, math.pi, 0); ctx.restore()
    ctx.set_source_rgba(*spice[:3], a); ctx.fill()
    for k in range(5):
        ctx.set_source_rgba(*mixc(col, INK, 0.2)[:3], 0.5 * a); ctx.rectangle(cx - w * 0.4, base - h * (0.65 - 0.12 * k), w * 0.8, 2); ctx.fill()
    if label:
        fs = s * 0.14; font(ctx, fs, "Black"); tw = rw(ctx, label)
        if tw > w * 0.8: fs *= w * 0.8 / tw; font(ctx, fs, "Black")
        rtext(ctx, label, cx, base - h * 0.3, A_(INK, 0.8 * a), align="center")


def funnel(ctx, cx, top, w, h, a=1.0):
    """an open funnel, wide at the top"""
    if a <= 0: return
    ctx.new_path(); ctx.move_to(cx - w / 2, top); ctx.line_to(cx + w / 2, top); ctx.line_to(cx + w * 0.08, top + h * 0.75)
    ctx.line_to(cx + w * 0.08, top + h); ctx.line_to(cx - w * 0.08, top + h); ctx.line_to(cx - w * 0.08, top + h * 0.75); ctx.close_path()
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgba(0, *hexc("2A3B5E")[:3], a); g.add_color_stop_rgba(0.5, *hexc("4A6491")[:3], a); g.add_color_stop_rgba(1, *hexc("2A3B5E")[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.save(); ctx.translate(cx, top); SCx(ctx, 1, 0.12); ctx.arc(0, 0, w / 2, 0, 6.283); ctx.restore()
    ctx.set_source_rgba(*hexc("6F89B8")[:3], a); ctx.set_line_width(4); ctx.stroke()


def gate_pipe(ctx, x0, x1, y, closed, a=1.0, flow_t=0.0, col=SPICE):
    """a supply chute from a supplier to a kitchen; closed 0..1 drops a shutter and stops the flow"""
    if a <= 0: return
    ctx.new_path(); ctx.set_source_rgba(*hexc("3A4E74")[:3], a); rrect(ctx, x0, y - 22, x1 - x0, 44, 22); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.rectangle(x0 + 20, y - 16, x1 - x0 - 40, 5); ctx.fill()
    gx = (x0 + x1) / 2
    run = 1 - closed
    for k in range(14):
        ph = (flow_t * 0.5 + k / 14) % 1
        xx = x0 + 20 + ph * (x1 - x0 - 40)
        if closed > 0.05 and xx > gx: continue
        ctx.new_path(); ctx.set_source_rgba(*col[:3], a * (0.9 if run > 0.05 or xx < gx else 0)); ctx.arc(xx, y + 6 * math.sin(k * 2.1), 7, 0, 6.283); ctx.fill()
    if closed > 0:
        sh = 80 * eo3(clamp(closed))
        ctx.new_path(); ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, gx - 12, y - 40 - (80 - sh) * 0 - 20, 24, sh, 5); ctx.fill()


# ------------------------------------------------------------------ transition
def capsule_cover(ctx, old, new, p):
    """a capsule rolls in from the right over the old scene, grows until it fills the frame, clicks,
    then its two halves pull apart to the sides and shrink away, showing the next scene"""
    ctx.set_source(old if p < 0.5 else new); ctx.paint()
    bw, bh = 900, 380; ang = -0.18
    if p < 0.3:
        q = eo3(clamp(p / 0.3))
        cx = W / 2 + (1 - q) * W; rot = ang - (1 - q) * 2.2
        _capsule(ctx, cx, H / 2, bw, bh, rot, 0.0, 1.0)
    elif p < 0.5:
        q = eio(clamp((p - 0.3) / 0.18))
        k = mix(1.0, 4.6, q)
        _capsule(ctx, W / 2, H / 2, bw * k, bh * k, ang, 0.0, 1.0)
        if p > 0.46:
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.45 * clamp((p - 0.46) / 0.04)); ctx.paint()
    else:
        q = clamp((p - 0.5) / 0.5)
        k = mix(4.6, 1.3, eo3(q))
        d = eo3(q) * W * 0.5 + 6
        _capsule(ctx, W / 2, H / 2, bw * k, bh * k, ang, d, 1.0 - clamp((q - 0.8) / 0.2))
        if q < 0.12:
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.45 * (1 - q / 0.12)); ctx.paint()


def _capsule(ctx, cx, cy, w, h, ang, split, a):
    """draw the two halves; split = how far each half has moved apart along its own axis"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    for side, col in ((-1, CAPA), (1, CAPB)):
        ctx.save()
        ctx.translate(side * split, 0)
        capsule_path(ctx, 0, 0, w, h)
        ctx.save(); ctx.clip()
        x0 = -w / 2 if side < 0 else 0
        ctx.new_path(); ctx.rectangle(x0 - 4, -h, w / 2 + 8, 2 * h); ctx.clip()
        ctx.new_path(); ctx.rectangle(x0 - 4, -h, w / 2 + 8, 2 * h)
        g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
        c1 = mixc(col, WHITE, 0.35); c2 = mixc(col, INK, 0.25)
        g.add_color_stop_rgba(0, *c2[:3], a); g.add_color_stop_rgba(0.25, *c1[:3], a); g.add_color_stop_rgba(0.6, *col[:3], a); g.add_color_stop_rgba(1, *c2[:3], a)
        ctx.set_source(g); ctx.fill()
        ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.35 * a); rrect(ctx, -w * 0.4, -h * 0.34, w * 0.8, h * 0.07, h * 0.035); ctx.fill()
        ctx.restore()
        # seam ring
        ctx.new_path(); ctx.set_source_rgba(*mixc(col, INK, 0.4)[:3], 0.6 * a); ctx.set_line_width(10); ctx.move_to(0, -h / 2); ctx.line_to(0, h / 2); ctx.stroke()
        ctx.restore()
    ctx.restore()
