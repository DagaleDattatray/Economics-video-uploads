import math, cairo
from common import *
from fx import rtext, rw

def SCx(ctx, sx, sy):
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

RICEW = hexc("F4EFE2"); RICES = hexc("D8CFB8"); STEEL = hexc("B9C3D3"); STEEL_D = hexc("6E7B92"); STEEL_L = hexc("E3E9F2")
WOODC = hexc("7A4E2D"); WOODL = hexc("A06A3E"); PADDY = hexc("6DBA4E"); PADDY_D = hexc("3E8A3A"); HUSK = hexc("D9B25A")
SOOP = hexc("C9A15A"); SOOP_D = hexc("8C6A32"); WATER_C = hexc("5AA9E6")

def _r(k, s=0):
    x = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return x - math.floor(x)


def rice_heap(ctx, cx, base, w, h, a=1.0, col=RICEW, seed=1, n=None):
    """a mound of cooked/raw rice: a soft dome with grain flecks"""
    if a <= 0 or h <= 0.5: return
    ctx.new_path(); ctx.move_to(cx - w / 2, base)
    ctx.curve_to(cx - w * 0.42, base - h * 0.9, cx - w * 0.15, base - h, cx, base - h)
    ctx.curve_to(cx + w * 0.15, base - h, cx + w * 0.42, base - h * 0.9, cx + w / 2, base); ctx.close_path()
    ctx.set_source_rgba(*col[:3], a); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.set_source_rgba(*RICES[:3], 0.8 * a); ctx.set_line_width(max(1, w * 0.012))
    for k in range(n or int(w * 0.5)):
        x = cx + (_r(k, seed) - 0.5) * w; y = base - _r(k, seed + 1) * h
        ang = _r(k, seed + 2) * 3.14; l = max(2, w * 0.025)
        ctx.new_path(); ctx.move_to(x - math.cos(ang) * l, y - math.sin(ang) * l * 0.4); ctx.line_to(x + math.cos(ang) * l, y + math.sin(ang) * l * 0.4); ctx.stroke()
    ctx.restore()


def plate(ctx, cx, cy, r, a=1.0, rice=0.0, tilt=0.32):
    """a steel thali seen at an angle; rice 0..1 heap on it"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); SCx(ctx, 1, tilt)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283)
    g = cairo.RadialGradient(-r * 0.3, -r * 0.4, r * 0.1, 0, 0, r)
    g.add_color_stop_rgba(0, *STEEL_L[:3], a); g.add_color_stop_rgba(1, *STEEL_D[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, r * 0.8, 0, 6.283); ctx.set_source_rgba(*STEEL[:3], a); ctx.fill()
    ctx.restore()
    if rice > 0:
        rice_heap(ctx, cx, cy + r * tilt * 0.3, r * 1.1 * min(1, 0.5 + rice * 0.6), r * 0.55 * rice, a, seed=int(cx) % 7)


def rice_pot(ctx, cx, base, s, a=1.0, t=0.0, lid=0.0, label=None, fill=0.9, steam_a=1.0, col=None, lsize=None, flag=None):
    """a big steel cooking pot (degchi) with a lid; lid 0 = open (lid off, hanging aside), 1 = shut"""
    if a <= 0: return
    w = s; h = s * 1.05; top = base - h
    body = col or STEEL
    # body
    ctx.new_path(); ctx.move_to(cx - w * 0.92, top + h * 0.08)
    ctx.line_to(cx - w * 0.98, base - h * 0.12); ctx.curve_to(cx - w * 0.98, base, cx - w * 0.85, base, cx - w * 0.7, base)
    ctx.line_to(cx + w * 0.7, base); ctx.curve_to(cx + w * 0.85, base, cx + w * 0.98, base, cx + w * 0.98, base - h * 0.12)
    ctx.line_to(cx + w * 0.92, top + h * 0.08); ctx.close_path()
    g = cairo.LinearGradient(cx - w, 0, cx + w, 0)
    g.add_color_stop_rgba(0, *mixc(body, NAVY0, 0.45)[:3], a); g.add_color_stop_rgba(0.3, *mixc(body, WHITE, 0.35)[:3], a)
    g.add_color_stop_rgba(0.62, *body[:3], a); g.add_color_stop_rgba(1, *mixc(body, NAVY0, 0.5)[:3], a)
    ctx.set_source(g); ctx.fill()
    # handles
    ctx.set_source_rgba(*mixc(body, NAVY0, 0.35)[:3], a); ctx.set_line_width(s * 0.06)
    for sd in (-1, 1):
        ctx.new_path(); ctx.arc(cx + sd * w * 1.0, top + h * 0.3, s * 0.1, -1.4 if sd > 0 else 1.74, 1.4 if sd > 0 else 4.54); ctx.stroke()
    # mouth with rice
    ctx.save(); ctx.translate(cx, top + h * 0.08); SCx(ctx, 1, 0.2)
    ctx.new_path(); ctx.arc(0, 0, w * 0.94, 0, 6.283); ctx.set_source_rgba(*mixc(body, NAVY0, 0.25)[:3], a); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, w * 0.84, 0, 6.283); ctx.set_source_rgba(*mixc(hexc("2A2418"), RICEW, clamp(fill))[:3], a); ctx.fill()
    ctx.restore()
    # steam (fades as the lid shuts)
    if steam_a * (1 - lid) > 0.01:
        for k in range(4):
            ph = (t * 0.35 + k / 4) % 1
            x = cx - w * 0.45 + k * w * 0.3 + math.sin(t * 2 + k) * 10
            y = top - ph * s * 1.0
            ctx.new_path(); ctx.arc(x, y, s * (0.1 + 0.12 * ph), 0, 6.283)
            ctx.set_source_rgba(1, 1, 1, 0.16 * (1 - ph) * a * steam_a * (1 - lid)); ctx.fill()
    # label band
    if label:
        sz = lsize or max(18, int(s * 0.22))
        font(ctx, sz, "Black"); tw = rw(ctx, label) + sz
        ctx.set_source_rgba(*NAVY0[:3], 0.55 * a); rrect(ctx, cx - tw / 2, base - h * 0.56 - sz * 0.8, tw, sz * 1.35, sz * 0.3); ctx.fill()
        rtext(ctx, label, cx, base - h * 0.56 + sz * 0.25, A_(WHITE, a), align="center")
    if flag:
        flag43(ctx, flag, cx, base - h * 0.22, s * 0.14, a)
    # lid: comes down from above and seats on the rim
    if lid > 0:
        ly = top + h * 0.08 - (1 - lid) * s * 0.9
        la = a * clamp(lid * 3)
        ctx.save(); ctx.translate(cx, ly); SCx(ctx, 1, 0.28)
        ctx.new_path(); ctx.arc(0, 0, w * 0.98, 3.1416, 6.283); ctx.line_to(w * 0.98, 0); ctx.close_path()
        ctx.restore()
        ctx.new_path(); ctx.save(); ctx.translate(cx, ly); SCx(ctx, 1, 0.42); ctx.arc(0, 0, w * 0.98, 3.1416, 6.283); ctx.restore()
        ctx.line_to(cx + w * 0.98, ly)
        ctx.save(); ctx.translate(cx, ly); SCx(ctx, 1, 0.16); ctx.arc(0, 0, w * 0.98, 0, 3.1416); ctx.restore(); ctx.close_path()
        lg = cairo.LinearGradient(cx - w, 0, cx + w, 0)
        lg.add_color_stop_rgba(0, *STEEL_D[:3], la); lg.add_color_stop_rgba(0.35, *STEEL_L[:3], la); lg.add_color_stop_rgba(1, *STEEL_D[:3], la)
        ctx.set_source(lg); ctx.fill()
        ctx.set_source_rgba(*STEEL_D[:3], la); ctx.new_path(); rrect(ctx, cx - s * 0.16, ly - w * 0.42 - s * 0.1, s * 0.32, s * 0.14, s * 0.06); ctx.fill()


def ladle(ctx, x, y, s, a=1.0, ang=0.0, full=0.0):
    """a serving ladle; (x, y) is the bowl centre"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.set_source_rgba(*STEEL_D[:3], a); ctx.set_line_width(s * 0.09); ctx.new_path(); ctx.move_to(s * 0.3, -s * 0.15); ctx.line_to(s * 1.4, -s * 1.1); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, s * 0.42, 0, 3.1416); ctx.close_path(); ctx.set_source_rgba(*STEEL[:3], a); ctx.fill()
    if full > 0:
        rice_heap(ctx, 0, 0, s * 0.8, s * 0.38 * full, a, seed=3, n=12)
    ctx.restore()


def counter_top(ctx, x0, x1, top, a=1.0, depth=130):
    """long serving counter: a wooden top with a steel front"""
    if a <= 0: return
    ctx.new_path(); ctx.rectangle(x0, top, x1 - x0, 26)
    g = cairo.LinearGradient(0, top, 0, top + 26); g.add_color_stop_rgba(0, *WOODL[:3], a); g.add_color_stop_rgba(1, *WOODC[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.rectangle(x0 + 10, top + 26, x1 - x0 - 20, depth)
    g = cairo.LinearGradient(0, top + 26, 0, top + 26 + depth); g.add_color_stop_rgba(0, *hexc("33476B")[:3], a); g.add_color_stop_rgba(1, *hexc("1C2A45")[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.06 * a)
    for k in range(int((x1 - x0) / 160)):
        ctx.new_path(); ctx.rectangle(x0 + 40 + k * 160, top + 40, 2, depth - 30); ctx.fill()


def diner(ctx, x, base, s, col, a=1.0, plate_rice=0.0, t=0.0, ph=0.0, flag=None, wait=0.0):
    """a person in a queue holding a plate out in front"""
    if a <= 0: return
    bob = math.sin(t * 2.2 + ph) * 2 * (1 - wait) + math.sin(t * 6 + ph) * 3 * wait
    y = base + bob * 0
    # legs/body
    ctx.set_source_rgba(*mixc(col, NAVY0, 0.4)[:3], a); ctx.new_path(); rrect(ctx, x - s * 0.22, y - s * 0.9, s * 0.44, s * 0.9, s * 0.1); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); rrect(ctx, x - s * 0.32, y - s * 1.75, s * 0.64, s * 0.95, s * 0.22); ctx.fill()
    ctx.set_source_rgba(*hexc("C99A72")[:3], a); ctx.new_path(); ctx.arc(x, y - s * 2.05 + bob * 0.3, s * 0.27, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("2A1E16")[:3], a); ctx.new_path(); ctx.arc(x, y - s * 2.13 + bob * 0.3, s * 0.27, 3.3, 6.12); ctx.fill()
    # arms out holding plate
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(x + s * 0.15, y - s * 1.5); ctx.line_to(x + s * 0.55, y - s * 1.18); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    plate(ctx, x + s * 0.62, y - s * 1.2, s * 0.36, a, plate_rice)
    if flag:
        flag43(ctx, flag, x, y - s * 1.3, s * 0.16, a)


def sack(ctx, cx, base, s, a=1.0, col=hexc("E8DDC2"), label=None, lcol=INK, flag=None, sub=None):
    """a stitched rice sack"""
    if a <= 0: return
    w = s * 0.8; h = s * 1.1
    ctx.new_path(); ctx.move_to(cx - w * 0.5, base); ctx.curve_to(cx - w * 0.62, base - h * 0.5, cx - w * 0.55, base - h * 0.9, cx - w * 0.42, base - h)
    ctx.line_to(cx + w * 0.42, base - h); ctx.curve_to(cx + w * 0.55, base - h * 0.9, cx + w * 0.62, base - h * 0.5, cx + w * 0.5, base); ctx.close_path()
    g = cairo.LinearGradient(cx - w, 0, cx + w, 0); g.add_color_stop_rgba(0, *mixc(col, NAVY0, 0.3)[:3], a); g.add_color_stop_rgba(0.4, *col[:3], a); g.add_color_stop_rgba(1, *mixc(col, NAVY0, 0.35)[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*mixc(col, NAVY0, 0.5)[:3], a); ctx.set_line_width(max(1.5, s * 0.02)); ctx.set_dash([s * 0.05, s * 0.04])
    ctx.new_path(); ctx.move_to(cx - w * 0.42, base - h * 0.9); ctx.line_to(cx + w * 0.42, base - h * 0.9); ctx.stroke(); ctx.set_dash([])
    if flag: flag43(ctx, flag, cx, base - h * 0.48, s * 0.2, a)
    if label:
        font(ctx, max(14, int(s * 0.2)), "Black"); text(ctx, label, cx, base - h * (0.18 if flag else 0.42), A_(lcol, a), align="center")
    if sub:
        font(ctx, max(12, int(s * 0.12)), "Bold"); text(ctx, sub, cx, base - h * 0.12, A_(lcol, a), align="center")


def grain(ctx, x, y, l, w, ang, a=1.0, col=RICEW):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); SCx(ctx, 1, w / l)
    ctx.new_path(); ctx.arc(0, 0, l / 2, 0, 6.283)
    g = cairo.RadialGradient(-l * 0.15, -l * 0.15, 1, 0, 0, l / 2)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, *mixc(col, RICES, 0.6)[:3], a)
    ctx.set_source(g); ctx.fill(); ctx.restore()


def paddy(ctx, x, base, s, a=1.0, t=0.0, ripe=0.0, water=0.0):
    """a clump of rice plants; ripe 0..1 turns them gold and droops the heads"""
    if a <= 0: return
    col = mixc(PADDY, HUSK, ripe)
    for k in range(7):
        ang = (k - 3) * 0.12 + math.sin(t * 1.3 + x * 0.01 + k) * 0.04
        L = s * (0.85 + 0.15 * _r(k, x))
        ex = x + math.sin(ang) * L; ey = base - math.cos(ang) * L
        ctx.set_source_rgba(*mixc(col, PADDY_D, 0.3)[:3], a); ctx.set_line_width(max(1.5, s * 0.035))
        ctx.new_path(); ctx.move_to(x + (k - 3) * s * 0.02, base); ctx.curve_to(x, base - L * 0.5, ex, ey + L * 0.2, ex, ey); ctx.stroke()
        if ripe > 0.2:
            ctx.set_source_rgba(*HUSK[:3], a * ripe); ctx.set_line_width(max(2, s * 0.05))
            ctx.new_path(); ctx.move_to(ex, ey); ctx.curve_to(ex + s * 0.12 * ripe, ey - s * 0.05, ex + s * 0.2 * ripe, ey + s * 0.12, ex + s * 0.22 * ripe, ey + s * 0.25 * ripe); ctx.stroke()
    if water > 0:
        ctx.set_source_rgba(*WATER_C[:3], 0.35 * water * a); ctx.new_path(); ctx.save(); ctx.translate(x, base); SCx(ctx, 1, 0.2); ctx.arc(0, 0, s * 0.45, 0, 6.283); ctx.restore(); ctx.fill()


def paddy_field(ctx, x0, x1, base, s, a=1.0, t=0.0, ripe=0.0, water=0.0, rows=3, grow=1.0):
    if a <= 0 or grow <= 0: return
    for r in range(rows):
        y = base - r * s * 0.35; sc = 1 - r * 0.18
        n = int((x1 - x0) / (s * 0.45 * sc))
        for k in range(n):
            x = x0 + (k + 0.5 * (r % 2)) * s * 0.45 * sc
            paddy(ctx, x, y, s * sc * grow, a * (1 - r * 0.15), t, ripe, water)


def water_drop(ctx, cx, cy, r, a=1.0, col=WATER_C):
    if a <= 0: return
    ctx.new_path(); ctx.move_to(cx, cy - r * 1.6)
    ctx.curve_to(cx + r * 0.3, cy - r * 0.9, cx + r, cy - r * 0.4, cx + r, cy + r * 0.1)
    ctx.arc(cx, cy + r * 0.1, r, 0, 3.1416)
    ctx.curve_to(cx - r, cy - r * 0.4, cx - r * 0.3, cy - r * 0.9, cx, cy - r * 1.6); ctx.close_path()
    ctx.set_source_rgba(*col[:3], a); ctx.fill()
    ctx.new_path(); ctx.arc(cx - r * 0.35, cy - r * 0.05, r * 0.22, 0, 6.283); ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.fill()


def soop(ctx, cx, cy, s, a=1.0, rot=0.0):
    """a winnowing basket (soop): a flat woven scoop, open at the front"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(-s, -s * 0.2); ctx.curve_to(-s * 0.9, s * 0.55, s * 0.9, s * 0.55, s, -s * 0.2)
    ctx.line_to(s * 0.85, -s * 0.38); ctx.curve_to(s * 0.3, -s * 0.2, -s * 0.3, -s * 0.2, -s * 0.85, -s * 0.38); ctx.close_path()
    ctx.set_source_rgba(*SOOP[:3], a); ctx.fill_preserve(); ctx.save(); ctx.clip()
    ctx.set_source_rgba(*SOOP_D[:3], 0.5 * a); ctx.set_line_width(max(1, s * 0.025))
    for k in range(-12, 13):
        ctx.new_path(); ctx.move_to(k * s * 0.09, -s); ctx.line_to(k * s * 0.09 + s * 0.2, s); ctx.stroke()
        ctx.new_path(); ctx.move_to(k * s * 0.09, -s); ctx.line_to(k * s * 0.09 - s * 0.2, s); ctx.stroke()
    ctx.restore()
    ctx.set_source_rgba(*SOOP_D[:3], a); ctx.set_line_width(max(2, s * 0.06)); ctx.new_path(); ctx.move_to(-s, -s * 0.2); ctx.curve_to(-s * 0.9, s * 0.55, s * 0.9, s * 0.55, s, -s * 0.2); ctx.stroke()
    ctx.restore()


def price_line(ctx, x0, y0, w, h, pts, p, a=1.0, col=CORAL, lw=6):
    """a simple rising price line over [0,1] x [0,1] points, drawn to progress p"""
    if a <= 0 or p <= 0: return
    n = len(pts); upto = p * (n - 1)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path()
    for k in range(n):
        if k > upto + 1: break
        u = min(1.0, upto - (k - 1)) if k > 0 else 1.0
        fx, fy = pts[k]
        if k > 0 and u < 1:
            px_, py_ = pts[k - 1]; fx = px_ + (fx - px_) * u; fy = py_ + (fy - py_) * u
        X = x0 + fx * w; Y = y0 + h - fy * h
        if k == 0: ctx.move_to(X, Y)
        else: ctx.line_to(X, Y)
        last = (X, Y)
    ctx.stroke()
    ctx.new_path(); ctx.arc(last[0], last[1], lw * 1.6, 0, 6.283); ctx.fill()
    return last


def tubewell(ctx, x, base, s, a=1.0, t=0.0, flow=1.0, depth=260, level=0.6):
    """a borewell pump drawing water up from under the ground; level is the water table (0 deep .. 1 shallow)"""
    if a <= 0: return
    # ground cut-away
    ctx.new_path(); ctx.rectangle(x - s * 2.4, base, s * 4.8, depth)
    g = cairo.LinearGradient(0, base, 0, base + depth); g.add_color_stop_rgba(0, *hexc("5A3E26")[:3], a); g.add_color_stop_rgba(1, *hexc("2E2016")[:3], a)
    ctx.set_source(g); ctx.fill()
    wy = base + depth * (1 - level * 0.85)
    ctx.new_path(); ctx.rectangle(x - s * 2.4, wy, s * 4.8, base + depth - wy); ctx.set_source_rgba(*WATER_C[:3], 0.55 * a); ctx.fill()
    for k in range(5):
        xx = x - s * 2.2 + ((t * 30 + k * s) % (s * 4.4))
        ctx.new_path(); ctx.arc(xx, wy + 8, 3, 0, 6.283); ctx.set_source_rgba(1, 1, 1, 0.4 * a); ctx.fill()
    # pipe
    ctx.set_source_rgba(*STEEL_D[:3], a); ctx.new_path(); ctx.rectangle(x - s * 0.08, base - s * 0.6, s * 0.16, base + depth - 10 - (base - s * 0.6)); ctx.fill()
    # pump head + outlet
    ctx.set_source_rgba(*hexc("3D7CC9")[:3], a); ctx.new_path(); rrect(ctx, x - s * 0.35, base - s * 0.9, s * 0.7, s * 0.5, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*STEEL_D[:3], a); ctx.new_path(); ctx.rectangle(x + s * 0.3, base - s * 0.8, s * 0.6, s * 0.14); ctx.fill()
    if flow > 0:
        for k in range(10):
            ph = (t * 1.8 + k / 10) % 1
            ctx.new_path(); ctx.arc(x + s * 0.92 + ph * s * 0.25, base - s * 0.72 + ph * ph * s * 0.7, s * 0.05, 0, 6.283)
            ctx.set_source_rgba(*WATER_C[:3], 0.8 * a * flow * (1 - ph * 0.5)); ctx.fill()
        # bubbles rising in the pipe
        for k in range(6):
            ph = (t * 1.2 + k / 6) % 1
            yy = base + depth - 20 - ph * (depth + s * 0.4)
            ctx.new_path(); ctx.arc(x, yy, s * 0.035, 0, 6.283); ctx.set_source_rgba(*WATER_C[:3], 0.9 * a * flow); ctx.fill()


# ------------------------------------------------------------ transitions
def lid_cover(ctx, old, new, p, bg):
    """a huge steel pot lid swings down over the old scene with a clank, then lifts away off the new one"""
    bg(ctx)
    if p < 0.5:
        ctx.set_source(old); ctx.paint()
        q = eio(clamp(p / 0.5))
    else:
        ctx.set_source(new); ctx.paint()
        q = 1 - eio(clamp((p - 0.5) / 0.5))
    R = 1500
    cy = mix(-R - 80, H / 2, q) if p < 0.5 else mix(H / 2, -R - 200, 1 - q)
    cx = W / 2 + (1 - q) * (260 if p < 0.5 else -260)
    rot = (1 - q) * (0.25 if p < 0.5 else -0.25)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.new_path(); ctx.arc(0, 0, R, 0, 6.283)
    g = cairo.RadialGradient(-R * 0.3, -R * 0.35, R * 0.05, 0, 0, R)
    g.add_color_stop_rgba(0, *STEEL_L[:3], 1); g.add_color_stop_rgba(0.55, *STEEL[:3], 1); g.add_color_stop_rgba(1, *STEEL_D[:3], 1)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(10)
    for rr in (R * 0.96, R * 0.62, R * 0.3):
        ctx.new_path(); ctx.arc(0, 0, rr, 0, 6.283); ctx.stroke()
    ctx.set_source_rgba(*STEEL_D[:3], 1); ctx.new_path(); ctx.arc(0, 0, 110, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*STEEL_L[:3], 1); ctx.new_path(); ctx.arc(-20, -20, 60, 0, 6.283); ctx.fill()
    ctx.restore()
    # steam puff where it seats
    if 0.38 < p < 0.75:
        k = 1 - abs(p - 0.55) / 0.2
        for j in range(16):
            x = _r(j, 1) * W; y = H * 0.5 + (_r(j, 2) - 0.5) * H
            ctx.new_path(); ctx.arc(x, y, 80 + 160 * _r(j, 3), 0, 6.283); ctx.set_source_rgba(1, 1, 1, 0.1 * clamp(k)); ctx.fill()


def winnow_cover(ctx, old, new, p, bg):
    """a winnowing basket sweeps across; a sheet of tossed grain blows the old scene away and the new one is left"""
    e = eio(p)
    edge = W + 300 - e * (W + 900)
    bg(ctx)
    ctx.save(); ctx.rectangle(-10, -10, max(0, edge + 10), H + 20); ctx.clip(); ctx.set_source(old); ctx.paint(); ctx.restore()
    ctx.save(); ctx.rectangle(edge, -10, W + 900, H + 20); ctx.clip(); ctx.set_source(new); ctx.paint(); ctx.restore()
    g = cairo.LinearGradient(edge - 260, 0, edge + 380, 0)
    g.add_color_stop_rgba(0, *HUSK[:3], 0.0); g.add_color_stop_rgba(0.45, *HUSK[:3], 0.35); g.add_color_stop_rgba(0.7, *RICEW[:3], 0.45); g.add_color_stop_rgba(1, *RICEW[:3], 0.0)
    ctx.set_source(g); ctx.rectangle(edge - 260, 0, 640, H); ctx.fill()
    for k in range(260):
        x = edge - 300 + _r(k, 1) * 700 + math.sin(p * 7 + k) * 20
        y = _r(k, 2) * (H + 100) - 50 - (p * 200 * _r(k, 4))
        col = RICEW if k % 3 else HUSK
        grain(ctx, x, y, 14 + 10 * _r(k, 3), 6, p * 10 * _r(k, 5) + k, 0.95, col)
    soop(ctx, edge + 250, H * 0.5 + math.sin(p * 9) * 40, 320, 1.0, rot=-0.3 + 0.25 * math.sin(p * 12))


def th_flag(ctx, cx, cy, r, a=1.0):
    """Thailand: red, white, blue (double), white, red stripes in a circle"""
    if a <= 0: return
    ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.clip()
    bands = ((1, hexc("A51931")), (1, hexc("F4F5F8")), (2, hexc("2D2A4A")), (1, hexc("F4F5F8")), (1, hexc("A51931")))
    y = cy - r
    for n, c in bands:
        hh = 2 * r * n / 6; ctx.set_source_rgba(*c[:3], a); ctx.rectangle(cx - r, y, 2 * r, hh + 0.5); ctx.fill(); y += hh
    ctx.restore()
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.283); ctx.set_source_rgba(*AMBER[:3], 0.9 * a); ctx.set_line_width(max(1.5, r * 0.08)); ctx.stroke()


def flag43(ctx, code, cx, cy, r, a=1.0):
    if a <= 0: return
    if code == "th": th_flag(ctx, cx, cy, r, a)
    else: flag_circle(ctx, code, cx, cy, r, a)
