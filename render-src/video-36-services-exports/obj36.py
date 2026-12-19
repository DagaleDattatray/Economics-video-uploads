"""objects for video 36 (services exports): a cross-section of the ocean with container ships on the surface and
glowing undersea cables on the sea bed. Pulses of light travel along the cables, each carrying a small icon of work
(code brackets, a design, an account ledger, a headset). Also: a cargo ship of my own, goods icons, light blocks
(services) beside crates (goods), a cable cut open as a pie, office towers that light up, a robot arm, a pit in the
sea bed for the goods gap, a 100-cell value grid, and the sonar transition (a ping races along a cable and the new
scene opens behind it in sonar rings)"""
import math, random, cairo
from common import *
from fx import rtext, rw

SEA0 = hexc("123A63"); SEA1 = hexc("0A2547"); SEA2 = hexc("05142B")
BED = hexc("2A2B33"); BED2 = hexc("3A3A42"); SAND = hexc("4A4650")
CAB = hexc("1B2230"); CABL = hexc("2F3A4F")
GLOW = hexc("57E3FF"); GLOW2 = hexc("B8F4FF")      # cable light (cyan)
GOODS = hexc("E0913A")                              # goods / crates
SVC = hexc("57E3FF")                                # services
SKY0 = hexc("0A1428"); SKY1 = hexc("1F3A60")
WORK_KINDS = ("code", "design", "ledger", "headset")


def _s(ctx, s):
    s = s if abs(s) > 1e-3 else 1e-3
    ctx.scale(s, s)


# ------------------------------------------------------------------ the ocean cross-section
def ocean(ctx, t, wl, bed, a=1.0, rays=1.0, x0=-500, x1=W + 500, sky=True):
    """sky above wl, water from wl to bed, sea bed below bed"""
    if a <= 0: return
    if sky:
        g = cairo.LinearGradient(0, wl - 700, 0, wl)
        g.add_color_stop_rgba(0, *SKY0[:3], a); g.add_color_stop_rgba(1, *SKY1[:3], a)
        ctx.set_source(g); ctx.rectangle(x0, wl - 1400, x1 - x0, 1400); ctx.fill()
        # low moon glow on the horizon
        sp = cairo.RadialGradient(W * 0.72, wl, 10, W * 0.72, wl, 600)
        sp.add_color_stop_rgba(0, *AMBER[:3], 0.16 * a); sp.add_color_stop_rgba(1, *AMBER[:3], 0)
        ctx.set_source(sp); ctx.rectangle(x0, wl - 700, x1 - x0, 700); ctx.fill()
    g = cairo.LinearGradient(0, wl, 0, bed)
    g.add_color_stop_rgba(0, *SEA0[:3], a); g.add_color_stop_rgba(0.45, *SEA1[:3], a); g.add_color_stop_rgba(1, *SEA2[:3], a)
    ctx.set_source(g)
    ctx.new_path(); ctx.move_to(x0, bed + 200); ctx.line_to(x0, wl)
    for x in range(int(x0), int(x1) + 20, 20):
        ctx.line_to(x, wl + 5 * math.sin(x * 0.012 + t * 1.3) + 3 * math.sin(x * 0.033 - t * 1.9))
    ctx.line_to(x1, bed + 200); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.32 * a); ctx.set_line_width(3); ctx.new_path()
    for i, x in enumerate(range(int(x0), int(x1) + 20, 20)):
        y = wl + 5 * math.sin(x * 0.012 + t * 1.3) + 3 * math.sin(x * 0.033 - t * 1.9)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.stroke()
    if rays > 0:
        for k in range(7):
            xr = x0 + 300 + k * 330 + 40 * math.sin(t * 0.35 + k)
            gr = cairo.LinearGradient(0, wl, 0, wl + 700)
            gr.add_color_stop_rgba(0, 0.7, 0.9, 1, 0.06 * a * rays); gr.add_color_stop_rgba(1, 0.7, 0.9, 1, 0)
            ctx.set_source(gr); ctx.new_path(); ctx.move_to(xr, wl); ctx.line_to(xr + 80, wl); ctx.line_to(xr + 240, wl + 700); ctx.line_to(xr + 70, wl + 700); ctx.close_path(); ctx.fill()
    rnd = random.Random(36)
    for k in range(46):
        x = (rnd.random() * (x1 - x0) + t * 7 * (0.4 + rnd.random())) % (x1 - x0) + x0
        y = wl + 40 + rnd.random() * max(50, bed - wl - 60) - (t * 6 * rnd.random()) % 40
        ctx.set_source_rgba(1, 1, 1, 0.10 * a * rnd.random()); ctx.new_path(); ctx.arc(x, y, 1.5 + rnd.random() * 2.2, 0, 6.283); ctx.fill()
    sea_bed(ctx, bed, a, x0, x1)


def sea_bed(ctx, y, a=1.0, x0=-500, x1=W + 500):
    g = cairo.LinearGradient(0, y, 0, y + 400)
    g.add_color_stop_rgba(0, *SAND[:3], a); g.add_color_stop_rgba(0.25, *BED2[:3], a); g.add_color_stop_rgba(1, *BED[:3], a)
    ctx.set_source(g); ctx.new_path(); ctx.move_to(x0, y + 900); ctx.line_to(x0, y)
    for x in range(int(x0), int(x1) + 40, 40): ctx.line_to(x, y + 8 * math.sin(x * 0.008) + 4 * math.sin(x * 0.031))
    ctx.line_to(x1, y + 900); ctx.close_path(); ctx.fill()
    rnd = random.Random(7)
    for k in range(40):   # pebbles and rocks
        x = x0 + rnd.random() * (x1 - x0); yy = y + 20 + rnd.random() * 220; r = 3 + rnd.random() * 9
        ctx.set_source_rgba(1, 1, 1, 0.05 * a); ctx.new_path(); ctx.save(); ctx.translate(x, yy); ctx.scale(1, 0.55); ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); ctx.fill()
    for k in range(9):    # sea grass tufts
        x = x0 + 120 + k * (x1 - x0 - 240) / 8 + 30 * math.sin(k * 7)
        ctx.set_source_rgba(*hexc("2E6B5A")[:3], 0.55 * a); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(3):
            ctx.new_path(); ctx.move_to(x + j * 9, y + 6); ctx.curve_to(x + j * 9 - 10, y - 20, x + j * 9 + 12, y - 40, x + j * 9 + 2, y - 60 - j * 8); ctx.stroke()


SHELF = 300   # how far the continental shelf runs out from the coast before it reaches the sea bed


def _bez(p0, p1, p2, p3, n=16):
    out = []
    for k in range(n + 1):
        u = k / n
        out.append(((1 - u) ** 3 * p0[0] + 3 * (1 - u) ** 2 * u * p1[0] + 3 * (1 - u) * u * u * p2[0] + u ** 3 * p3[0],
                    (1 - u) ** 3 * p0[1] + 3 * (1 - u) ** 2 * u * p1[1] + 3 * (1 - u) * u * u * p2[1] + u ** 3 * p3[1]))
    return out


def coast_profile(x, wl, bed):
    """the surface of the land and the shelf, from the landing station down to the sea bed (left-hand coast)"""
    d = bed - wl
    pts = [(x - 220, wl - 50), (x - 40, wl - 50)]
    pts += _bez((x - 40, wl - 50), (x + 30, wl - 46), (x + 40, wl + 0.08 * d), (x + 80, wl + 0.22 * d))[1:]
    pts += _bez((x + 80, wl + 0.22 * d), (x + 140, wl + 0.45 * d), (x + 180, bed - 30), (x + SHELF, bed + 4))[1:]
    return pts


def coast(ctx, x, wl, bed, a=1.0, side="left", label="INDIA", flagcode="in", station=True):
    """the continental shelf rising from the sea bed to land, with a small landing station"""
    if a <= 0: return
    sgn = 1 if side == "left" else -1
    ctx.save()
    if side != "left": ctx.translate(x, 0); ctx.scale(-1, 1); ctx.translate(-x, 0)
    y0, y1 = wl - 60, bed + 400; ob = (bed - y0) / (y1 - y0)
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *hexc("3A4B3A")[:3], a); g.add_color_stop_rgba(0.06 * ob, *hexc("45484C")[:3], a)
    g.add_color_stop_rgba(ob, *SAND[:3], a); g.add_color_stop_rgba(ob + 0.25 * (1 - ob), *BED2[:3], a); g.add_color_stop_rgba(1, *BED[:3], a)
    ctx.set_source(g); ctx.new_path()
    ctx.move_to(x - 1200, bed + 600); ctx.line_to(x - 1200, wl - 50)
    for px, py in coast_profile(x, wl, bed): ctx.line_to(px, py)
    ctx.line_to(x + SHELF + 60, bed + 8); ctx.line_to(x + SHELF + 60, bed + 600); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.10 * a); ctx.set_line_width(3); ctx.new_path()
    for k, (px, py) in enumerate(coast_profile(x, wl, bed)[1:]): (ctx.move_to if k == 0 else ctx.line_to)(px, py)
    ctx.stroke()
    ctx.set_source_rgba(*hexc("4E8A55")[:3], a); ctx.rectangle(x - 1200, wl - 56, 1160, 10); ctx.fill()
    # landing station building
    bx = x - 230 if station else -9999
    ctx.set_source_rgba(*hexc("D8DEE9")[:3], a); rrect(ctx, bx, wl - 140, 150, 90, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("0D1830")[:3], a)
    for k in range(3): ctx.rectangle(bx + 16 + k * 44, wl - 120, 26, 20); ctx.fill()
    ctx.set_source_rgba(*GLOW[:3], a); ctx.rectangle(bx + 60, wl - 76, 30, 26); ctx.fill()
    ctx.restore()
    if label:
        lx = x - 110 if side == "left" else x + 60
        font(ctx, 30, "Black"); text(ctx, label, lx, wl + 70, A_(WHITE, 0.92 * a), align="center", spacing=4, shadow=a)
        codes = flagcode if isinstance(flagcode, (list, tuple)) else ([flagcode] if flagcode else [])
        for k, fc in enumerate(codes):
            flag_circle(ctx, fc, lx + (k - (len(codes) - 1) / 2) * 54, wl + 130, 22, a)


def bed_path(x0, x1, y, amp=10, n=60, seed=0.0):
    return [(mix(x0, x1, k / n), y + amp * math.sin(k * 0.45 + seed) + amp * 0.5 * math.sin(k * 0.17 + seed * 2)) for k in range(n + 1)]


def shore_path(xc, wl, bed, x1, seed=0.0, y=None):
    """from the landing station, down the shelf, then along the sea bed to x1"""
    y = bed - 6 if y is None else y
    prof = coast_profile(xc, wl, bed)
    pts = [(xc - 155, wl - 52)] + [(px + 4, py - 2 + (y - bed) * clamp((py - wl) / (bed - wl)) ** 2) for px, py in prof[1:]]
    pts += bed_path(xc + SHELF + 40, x1, y, 6, 40, seed)[1:]
    return pts


class Cable:
    """a polyline with arc-length lookup"""
    def __init__(self, pts):
        self.pts = pts; self.cum = [0.0]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]): self.cum.append(self.cum[-1] + math.hypot(bx - ax, by - ay))
        self.len = self.cum[-1]

    def at(self, u):
        d = clamp(u) * self.len
        for k in range(1, len(self.cum)):
            if self.cum[k] >= d:
                f = (d - self.cum[k - 1]) / max(1e-6, self.cum[k] - self.cum[k - 1])
                (ax, ay), (bx, by) = self.pts[k - 1], self.pts[k]
                return mix(ax, bx, f), mix(ay, by, f)
        return self.pts[-1]

    def trace(self, ctx, u0=0.0, u1=1.0):
        ctx.new_path(); n = 120
        for k in range(n + 1):
            x, y = self.at(mix(u0, u1, k / n))
            (ctx.move_to if k == 0 else ctx.line_to)(x, y)

    def draw(self, ctx, a=1.0, lit=1.0, lw=14, t=0.0, u1=1.0, col=GLOW):
        if a <= 0 or u1 <= 0: return
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        self.trace(ctx, 0, u1); ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.set_line_width(lw + 8); ctx.stroke()
        self.trace(ctx, 0, u1); ctx.set_source_rgba(*CAB[:3], a); ctx.set_line_width(lw); ctx.stroke()
        self.trace(ctx, 0, u1); ctx.set_source_rgba(*CABL[:3], a); ctx.set_line_width(lw * 0.35); ctx.stroke()
        if lit > 0:
            for w_, al in ((lw * 1.6, 0.10), (lw * 0.7, 0.25), (lw * 0.22, 0.9)):
                self.trace(ctx, 0, u1); ctx.set_source_rgba(*col[:3], al * a * lit); ctx.set_line_width(w_); ctx.stroke()
            # running sparkle
            for k in range(6):
                u = ((t * 0.07 + k / 6) % 1) * u1
                x, y = self.at(u)
                ctx.set_source_rgba(*GLOW2[:3], 0.5 * a * lit); ctx.new_path(); ctx.arc(x, y, lw * 0.22, 0, 6.283); ctx.fill()


def work_icon(ctx, kind, cx, cy, s, col, a=1.0, lw=None):
    """icons of work, drawn in a box of about 2s"""
    if a <= 0: return
    lw = lw or s * 0.16
    ctx.save(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.new_path()
    if kind == "code":
        ctx.move_to(cx - 0.35 * s, cy - 0.55 * s); ctx.line_to(cx - 0.9 * s, cy); ctx.line_to(cx - 0.35 * s, cy + 0.55 * s)
        ctx.move_to(cx + 0.35 * s, cy - 0.55 * s); ctx.line_to(cx + 0.9 * s, cy); ctx.line_to(cx + 0.35 * s, cy + 0.55 * s)
        ctx.move_to(cx + 0.18 * s, cy - 0.7 * s); ctx.line_to(cx - 0.18 * s, cy + 0.7 * s); ctx.stroke()
    elif kind == "design":   # a ruler-square, a circle and a pen nib
        ctx.rectangle(cx - 0.85 * s, cy - 0.15 * s, 0.75 * s, 0.75 * s); ctx.stroke()
        ctx.new_path(); ctx.arc(cx - 0.2 * s, cy - 0.25 * s, 0.42 * s, 0, 6.283); ctx.stroke()
        ctx.new_path(); ctx.move_to(cx + 0.35 * s, cy + 0.75 * s); ctx.line_to(cx + 0.95 * s, cy - 0.35 * s); ctx.line_to(cx + 0.75 * s, cy - 0.75 * s)
        ctx.line_to(cx + 0.45 * s, cy - 0.55 * s); ctx.close_path(); ctx.stroke()
    elif kind == "ledger":   # an account book with rows and a tick
        ctx.rectangle(cx - 0.8 * s, cy - 0.75 * s, 1.6 * s, 1.5 * s); ctx.stroke()
        ctx.new_path(); ctx.move_to(cx - 0.2 * s, cy - 0.75 * s); ctx.line_to(cx - 0.2 * s, cy + 0.75 * s); ctx.stroke()
        ctx.set_line_width(lw * 0.6)
        for k in range(3):
            yy = cy - 0.35 * s + k * 0.35 * s
            ctx.new_path(); ctx.move_to(cx - 0.65 * s, yy); ctx.line_to(cx - 0.35 * s, yy); ctx.stroke()
        ctx.set_line_width(lw)
        ctx.new_path(); ctx.move_to(cx + 0.02 * s, cy + 0.05 * s); ctx.line_to(cx + 0.25 * s, cy + 0.3 * s); ctx.line_to(cx + 0.62 * s, cy - 0.3 * s); ctx.stroke()
    elif kind == "headset":
        ctx.arc(cx, cy + 0.05 * s, 0.75 * s, math.pi * 1.05, math.pi * 1.95); ctx.stroke()
        for sx in (-1, 1):
            rrect(ctx, cx + sx * 0.75 * s - 0.2 * s, cy - 0.05 * s, 0.4 * s, 0.6 * s, 0.12 * s); ctx.fill()
        ctx.new_path(); ctx.move_to(cx + 0.72 * s, cy + 0.55 * s); ctx.curve_to(cx + 0.7 * s, cy + 0.9 * s, cx + 0.3 * s, cy + 0.9 * s, cx + 0.05 * s, cy + 0.85 * s); ctx.stroke()
        ctx.new_path(); ctx.arc(cx, cy + 0.85 * s, 0.1 * s, 0, 6.283); ctx.fill()
    elif kind == "advice":   # speech bubble with three dots
        rrect(ctx, cx - 0.85 * s, cy - 0.65 * s, 1.7 * s, 1.1 * s, 0.3 * s); ctx.stroke()
        ctx.new_path(); ctx.move_to(cx - 0.4 * s, cy + 0.45 * s); ctx.line_to(cx - 0.55 * s, cy + 0.85 * s); ctx.line_to(cx - 0.05 * s, cy + 0.45 * s); ctx.stroke()
        for k in (-1, 0, 1): ctx.new_path(); ctx.arc(cx + k * 0.38 * s, cy - 0.1 * s, 0.11 * s, 0, 6.283); ctx.fill()
    elif kind == "money":    # a dollar sign in a ring
        ctx.arc(cx, cy, 0.85 * s, 0, 6.283); ctx.stroke()
        font(ctx, 1.25 * s, "Black"); tw = text_w(ctx, "$")
        ctx.move_to(cx - tw / 2, cy + 0.45 * s); ctx.show_text("$")
    elif kind == "plane":
        ctx.move_to(cx - 0.9 * s, cy + 0.1 * s); ctx.line_to(cx + 0.9 * s, cy - 0.1 * s); ctx.stroke()
        ctx.new_path(); ctx.move_to(cx + 0.1 * s, cy); ctx.line_to(cx - 0.3 * s, cy - 0.75 * s); ctx.move_to(cx + 0.1 * s, cy); ctx.line_to(cx - 0.3 * s, cy + 0.75 * s)
        ctx.move_to(cx - 0.75 * s, cy + 0.06 * s); ctx.line_to(cx - 0.9 * s, cy - 0.4 * s); ctx.stroke()
    elif kind == "bed":      # hotel stay
        ctx.move_to(cx - 0.9 * s, cy - 0.6 * s); ctx.line_to(cx - 0.9 * s, cy + 0.7 * s); ctx.move_to(cx - 0.9 * s, cy + 0.3 * s); ctx.line_to(cx + 0.9 * s, cy + 0.3 * s)
        ctx.line_to(cx + 0.9 * s, cy + 0.7 * s); ctx.stroke()
        rrect(ctx, cx - 0.4 * s, cy - 0.15 * s, 1.3 * s, 0.4 * s, 0.12 * s); ctx.fill()
        ctx.new_path(); ctx.arc(cx - 0.6 * s, cy - 0.05 * s, 0.2 * s, 0, 6.283); ctx.fill()
    elif kind == "cap":      # graduation cap
        ctx.move_to(cx, cy - 0.6 * s); ctx.line_to(cx + s, cy - 0.15 * s); ctx.line_to(cx, cy + 0.3 * s); ctx.line_to(cx - s, cy - 0.15 * s); ctx.close_path(); ctx.fill()
        ctx.new_path(); ctx.move_to(cx - 0.55 * s, cy + 0.05 * s); ctx.line_to(cx - 0.55 * s, cy + 0.55 * s); ctx.curve_to(cx - 0.2 * s, cy + 0.8 * s, cx + 0.2 * s, cy + 0.8 * s, cx + 0.55 * s, cy + 0.55 * s)
        ctx.line_to(cx + 0.55 * s, cy + 0.05 * s); ctx.fill()
        ctx.new_path(); ctx.move_to(cx + 0.8 * s, cy - 0.08 * s); ctx.line_to(cx + 0.8 * s, cy + 0.6 * s); ctx.stroke()
    ctx.restore()


def pulse(ctx, x, y, s, kind, a=1.0, t=0.0, col=GLOW, trail=0.0, dirx=1.0):
    """a capsule of light that carries one work icon along a cable"""
    if a <= 0: return
    if trail > 0:
        g = cairo.LinearGradient(x - dirx * s * 6 * trail, y, x, y)
        g.add_color_stop_rgba(0, *col[:3], 0); g.add_color_stop_rgba(1, *col[:3], 0.55 * a)
        ctx.set_source(g); ctx.new_path(); ctx.move_to(x - dirx * s * 6 * trail, y); ctx.line_to(x, y - s * 0.5); ctx.line_to(x, y + s * 0.5); ctx.close_path(); ctx.fill()
    glow(ctx, x, y, s * 2.6, col, 0.45 * a)
    k = 1 + 0.05 * math.sin(t * 9 + x * 0.01)
    ctx.set_source_rgba(*col[:3], 0.92 * a); ctx.new_path(); ctx.arc(x, y, s * k, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.set_line_width(s * 0.08); ctx.new_path(); ctx.arc(x, y, s * 1.12 * k, 0, 6.283); ctx.stroke()
    work_icon(ctx, kind, x, y, s * 0.5, INK, a)


def flow_pulses(ctx, cab, t, t0, kinds, a=1.0, speed=0.11, s=30, rev=False, col=GLOW, gap=None, stop=None):
    """pulses that enter the cable one after another from t0 and travel along it (rev = from the far end)"""
    if a <= 0 or t < t0: return
    n = len(kinds); gap = gap or (1.0 / n)
    for k, kd in enumerate(kinds):
        u = (t - t0) * speed - k * gap
        if stop is not None and t > stop: u = min(u, (stop - t0) * speed - k * gap)
        if u < 0: continue
        u = u % 1.0 if stop is None else u
        if u > 1: continue
        uu = 1 - u if rev else u
        x, y = cab.at(uu); x2, _ = cab.at(clamp(uu + (0.01 if not rev else -0.01)))
        fade = clamp(u * 12) * clamp((1 - u) * 12)
        pulse(ctx, x, y - s * 0.15, s, kd, a * fade, t, col, trail=0.8, dirx=1 if x2 >= x else -1)


# ------------------------------------------------------------------ goods: a cargo ship and goods icons
def goods_icon(ctx, kind, cx, cy, s, a=1.0, col=WHITE):
    if a <= 0: return
    ctx.save(); ctx.set_source_rgba(*col[:3], a); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.new_path()
    if kind == "steel":     # an I-beam end
        ctx.rectangle(cx - 0.8 * s, cy - 0.8 * s, 1.6 * s, 0.32 * s); ctx.rectangle(cx - 0.8 * s, cy + 0.48 * s, 1.6 * s, 0.32 * s)
        ctx.rectangle(cx - 0.17 * s, cy - 0.6 * s, 0.34 * s, 1.2 * s); ctx.fill()
    elif kind == "phone":
        rrect(ctx, cx - 0.48 * s, cy - 0.85 * s, 0.96 * s, 1.7 * s, 0.18 * s); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); rrect(ctx, cx - 0.38 * s, cy - 0.68 * s, 0.76 * s, 1.25 * s, 0.06 * s); ctx.fill()
        ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(cx, cy + 0.72 * s, 0.07 * s, 0, 6.283); ctx.fill()
    elif kind == "rice":    # a tied sack
        ctx.move_to(cx - 0.6 * s, cy - 0.55 * s); ctx.curve_to(cx - 0.9 * s, cy + 0.2 * s, cx - 0.85 * s, cy + 0.85 * s, cx, cy + 0.85 * s)
        ctx.curve_to(cx + 0.85 * s, cy + 0.85 * s, cx + 0.9 * s, cy + 0.2 * s, cx + 0.6 * s, cy - 0.55 * s); ctx.close_path(); ctx.fill()
        ctx.new_path(); ctx.move_to(cx - 0.35 * s, cy - 0.85 * s); ctx.line_to(cx, cy - 0.6 * s); ctx.line_to(cx + 0.35 * s, cy - 0.85 * s); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*INK[:3], 0.6 * a)
        for k in range(3): ctx.new_path(); ctx.arc(cx - 0.25 * s + k * 0.25 * s, cy + 0.2 * s + (k % 2) * 0.15 * s, 0.07 * s, 0, 6.283); ctx.fill()
    elif kind == "medicine":  # a capsule
        ctx.translate(cx, cy); ctx.rotate(-0.7)
        rrect(ctx, -0.85 * s, -0.36 * s, 1.7 * s, 0.72 * s, 0.36 * s); ctx.fill()
        ctx.set_source_rgba(*CORAL[:3], a); ctx.new_path(); ctx.move_to(0, -0.36 * s); ctx.line_to(0.85 * s - 0.36 * s, -0.36 * s)
        ctx.arc(0.85 * s - 0.36 * s, 0, 0.36 * s, -math.pi / 2, math.pi / 2); ctx.line_to(0, 0.36 * s); ctx.close_path(); ctx.fill()
    elif kind == "car":
        rrect(ctx, cx - 0.95 * s, cy - 0.1 * s, 1.9 * s, 0.55 * s, 0.15 * s); ctx.fill()
        ctx.new_path(); ctx.move_to(cx - 0.55 * s, cy - 0.1 * s); ctx.line_to(cx - 0.35 * s, cy - 0.55 * s); ctx.line_to(cx + 0.4 * s, cy - 0.55 * s); ctx.line_to(cx + 0.65 * s, cy - 0.1 * s); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a)
        for sx in (-0.55, 0.55): ctx.new_path(); ctx.arc(cx + sx * s, cy + 0.45 * s, 0.24 * s, 0, 6.283); ctx.fill()
    elif kind == "box":
        ctx.rectangle(cx - 0.8 * s, cy - 0.6 * s, 1.6 * s, 1.3 * s); ctx.fill()
        ctx.set_source_rgba(*INK[:3], 0.35 * a); ctx.rectangle(cx - 0.12 * s, cy - 0.6 * s, 0.24 * s, 1.3 * s); ctx.fill()
    ctx.restore()


CRATE_COLS = [hexc("E0913A"), hexc("C9545A"), hexc("3E6FB8"), hexc("2FA894"), hexc("D9B24A"), hexc("7C68C9")]


def crate(ctx, x, y, w, h, col, a=1.0, icon=None):
    """a shipping crate (top-left x, y)"""
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, w, h, 3); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.22 * a); ctx.set_line_width(2)
    n = max(3, int(w / 14))
    for k in range(1, n):
        xx = x + w * k / n; ctx.new_path(); ctx.move_to(xx, y + 4); ctx.line_to(xx, y + h - 4); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.2 * a); ctx.rectangle(x, y, w, 3); ctx.fill()
    if icon:
        ctx.set_source_rgba(0, 0, 0, 0.28 * a); rrect(ctx, x + w / 2 - h * 0.42, y + h * 0.08, h * 0.84, h * 0.84, 6); ctx.fill()
        goods_icon(ctx, icon, x + w / 2, y + h / 2, h * 0.32, a)


def cargo_ship(ctx, x, wl, s, t=0.0, a=1.0, icons=("steel", "phone", "rice", "medicine"), cargo=1.0):
    """a cargo ship sailing right; x = centre, wl = waterline, s = scale (1 => ~760 px long)"""
    if a <= 0: return
    bob = 4 * math.sin(t * 1.6 + x * 0.01); rock = 0.012 * math.sin(t * 1.3 + 1)
    ctx.save(); ctx.translate(x, wl + bob * s); ctx.rotate(rock); _s(ctx, s)
    # hull
    ctx.set_source_rgba(*hexc("243552")[:3], a); ctx.new_path()
    ctx.move_to(-380, -70); ctx.line_to(330, -70); ctx.curve_to(380, -70, 410, -60, 420, -78); ctx.line_to(380, 40); ctx.line_to(-340, 40); ctx.line_to(-380, -70); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("B4463F")[:3], a); ctx.new_path()
    ctx.move_to(-362, -8); ctx.line_to(396, -8); ctx.line_to(380, 40); ctx.line_to(-340, 40); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.rectangle(-370, -16, 765, 4); ctx.fill()
    # bridge at the stern
    ctx.set_source_rgba(*hexc("E3E8F0")[:3], a); rrect(ctx, -360, -190, 110, 120, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("0D1830")[:3], a)
    for k in range(3): ctx.rectangle(-348 + k * 34, -176, 22, 14); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a * (0.6 + 0.4 * math.sin(t * 3))); ctx.rectangle(-348, -150, 86, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("E3E8F0")[:3], a); ctx.rectangle(-322, -235, 16, 46); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); ctx.rectangle(-322, -235, 16, 10); ctx.fill()
    # cargo: four bays, each a stack of crates with a goods icon on the front
    for k, ic in enumerate(icons):
        q = clamp(cargo * len(icons) - k)
        if q <= 0: continue
        bx = -220 + k * 150
        for j in range(2):
            crate(ctx, bx, -70 - (j + 1) * 62 - (1 - q) * 120, 140, 58, CRATE_COLS[(k * 2 + j) % 6], a * q, icon=ic if j == 1 else None)
    ctx.restore()
    # bow wave
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(3)
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        ctx.new_path(); ctx.move_to(x + 400 * s + ph * 40 * s, wl + 4); ctx.line_to(x + 440 * s + ph * 80 * s, wl + 6); ctx.stroke()


# ------------------------------------------------------------------ data objects
def light_block(ctx, x, y, w, h, a=1.0, col=SVC, t=0.0, k=0, icon=None):
    """a glass block filled with light (top-left x, y)"""
    if a <= 0: return
    g = cairo.LinearGradient(x, y, x + w, y + h)
    g.add_color_stop_rgba(0, *GLOW2[:3], 0.62 * a); g.add_color_stop_rgba(0.5, *col[:3], 0.42 * a); g.add_color_stop_rgba(1, *col[:3], 0.2 * a)
    ctx.set_source(g); rrect(ctx, x, y, w, h, 6); ctx.fill()
    sh = 0.5 + 0.5 * math.sin(t * 2.4 + k * 0.9)
    ctx.set_source_rgba(*GLOW2[:3], (0.45 + 0.35 * sh) * a); ctx.set_line_width(2); rrect(ctx, x + 1, y + 1, w - 2, h - 2, 6); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.rectangle(x + 6, y + 4, w * 0.4, 3); ctx.fill()
    if icon: work_icon(ctx, icon, x + w / 2, y + h / 2, h * 0.28, GLOW2, a * 0.95)


def stack_blocks(ctx, x, base, n, w, h, a=1.0, kind="light", t=0.0, icons=None, gap=4, drop_p=None):
    """a column of n blocks (fractional allowed) centred on x, sitting on base"""
    if a <= 0 or n <= 0: return
    full = int(math.ceil(n))
    if kind == "light":
        hh = n * (h + gap)
        g = cairo.RadialGradient(x, base - hh / 2, 10, x, base - hh / 2, max(w, hh) * 0.75)
        g.add_color_stop_rgba(0, *SVC[:3], 0.16 * a); g.add_color_stop_rgba(1, *SVC[:3], 0)
        ctx.set_source(g); ctx.rectangle(x - w * 1.5, base - hh * 1.3, w * 3, hh * 1.6); ctx.fill()
    for k in range(full):
        fr = clamp(n - k)
        y = base - (k + 1) * (h + gap)
        if drop_p is not None:
            q = clamp(drop_p * full - k)
            if q <= 0: continue
            y -= (1 - eo3(q)) * 200
            al = a * clamp(q * 3)
        else:
            al = a
        if fr < 1:
            ctx.save(); ctx.rectangle(x - w / 2 - 4, y + h * (1 - fr), w + 8, h * fr + 2); ctx.clip()
        if kind == "light":
            light_block(ctx, x - w / 2, y, w, h, al, t=t, k=k, icon=(icons[k % len(icons)] if icons else None))
        else:
            crate(ctx, x - w / 2, y, w, h, CRATE_COLS[k % 6], al, icon=(icons[k % len(icons)] if icons else None))
        if fr < 1: ctx.restore()


def cable_pie(ctx, cx, cy, r, fracs, cols, p, a=1.0, t=0.0, labels=None):
    """an undersea cable cut open: an outer sheath, armour wires, then the core as a pie of shares"""
    if a <= 0: return
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.new_path(); ctx.arc(cx + 8, cy + 14, r * 1.32, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*CAB[:3], a); ctx.new_path(); ctx.arc(cx, cy, r * 1.3, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*CABL[:3], a); ctx.set_line_width(r * 0.03); ctx.new_path(); ctx.arc(cx, cy, r * 1.27, 0, 6.283); ctx.stroke()
    n = 36
    for k in range(n):   # armour wires
        an = k / n * 6.283 + t * 0.05
        ctx.set_source_rgba(*hexc("8D99AE")[:3], a); ctx.new_path(); ctx.arc(cx + math.cos(an) * r * 1.14, cy + math.sin(an) * r * 1.14, r * 0.085, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.new_path(); ctx.arc(cx + math.cos(an) * r * 1.14 - r * 0.02, cy + math.sin(an) * r * 1.14 - r * 0.02, r * 0.03, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("10151F")[:3], a); ctx.new_path(); ctx.arc(cx, cy, r * 1.04, 0, 6.283); ctx.fill()
    a0 = -math.pi / 2
    tot = 0.0
    for k, (f, col) in enumerate(zip(fracs, cols)):
        q = clamp(p[k]) if isinstance(p, (list, tuple)) else clamp(p * 1.6 - tot)
        sweep = f * 6.283 * eo3(q)
        if sweep > 0.001:
            ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, a0, a0 + sweep); ctx.close_path(); ctx.fill()
            ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a0) * r, cy + math.sin(a0) * r); ctx.stroke()
        a0 += f * 6.283; tot += f
    # glass fibres in the centre
    ctx.set_source_rgba(*hexc("10151F")[:3], a); ctx.new_path(); ctx.arc(cx, cy, r * 0.2, 0, 6.283); ctx.fill()
    for k in range(7):
        an = k / 7 * 6.283
        rr = 0 if k == 0 else r * 0.1
        ctx.set_source_rgba(*GLOW2[:3], a * (0.6 + 0.4 * math.sin(t * 5 + k))); ctx.new_path(); ctx.arc(cx + math.cos(an) * rr, cy + math.sin(an) * rr, r * 0.035, 0, 6.283); ctx.fill()


def tower(ctx, x, base, w, h, lit, t=0.0, a=1.0, seed=0, col=hexc("1C2B47")):
    """an office tower; lit 0..1 lights its windows from the bottom up"""
    if a <= 0: return
    g = cairo.LinearGradient(x, 0, x + w, 0)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.08)[:3], a); g.add_color_stop_rgba(1, *col[:3], a)
    ctx.set_source(g); ctx.rectangle(x, base - h, w, h); ctx.fill()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.15)[:3], a); ctx.rectangle(x - 4, base - h - 8, w + 8, 10); ctx.fill()
    rnd = random.Random(seed)
    cols = max(2, int(w / 26)); rows = max(3, int((h - 30) / 30))
    cw = (w - 16) / cols
    for r in range(rows):
        for c in range(cols):
            on = (r / rows) < lit * 1.05 - rnd.random() * 0.15
            wx = x + 8 + c * cw + 3; wy = base - 18 - (r + 1) * 30 + 8
            if on:
                ctx.set_source_rgba(*mixc(AMBER2, GLOW2, rnd.random() * 0.6)[:3], (0.75 + 0.25 * math.sin(t * 2 + r + c)) * a)
            else:
                ctx.set_source_rgba(1, 1, 1, 0.06 * a)
            ctx.rectangle(wx, wy, cw - 6, 18); ctx.fill()


def robot_arm(ctx, bx, by, a1, a2, s, a=1.0, grip=0.0, col=hexc("C9D2DE"), ceiling=False):
    """an industrial robot arm on a base at (bx, by); a1, a2 joint angles (radians from up), s = scale"""
    if a <= 0: return
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if ceiling:
        ctx.set_source_rgba(*hexc("3D4A63")[:3], a); ctx.rectangle(bx - 0.18 * s, -400, 0.36 * s, by - 0.25 * s + 400); ctx.fill()
        rrect(ctx, bx - 0.7 * s, by - 0.55 * s, 1.4 * s, 0.3 * s, 0.08 * s); ctx.fill()
    else:
        ctx.set_source_rgba(*hexc("3D4A63")[:3], a); rrect(ctx, bx - 0.7 * s, by - 0.25 * s, 1.4 * s, 0.3 * s, 0.08 * s); ctx.fill()
    x1 = bx + math.sin(a1) * 1.6 * s; y1 = by - 0.25 * s - math.cos(a1) * 1.6 * s
    x2 = x1 + math.sin(a1 + a2) * 1.3 * s; y2 = y1 - math.cos(a1 + a2) * 1.3 * s
    for (xa, ya, xb, yb, wd) in ((bx, by - 0.25 * s, x1, y1, 0.34 * s), (x1, y1, x2, y2, 0.26 * s)):
        ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(wd); ctx.new_path(); ctx.move_to(xa, ya); ctx.line_to(xb, yb); ctx.stroke()
        ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(wd * 0.25); ctx.new_path(); ctx.move_to(mix(xa, xb, 0.2), mix(ya, yb, 0.2)); ctx.line_to(mix(xa, xb, 0.8), mix(ya, yb, 0.8)); ctx.stroke()
    for (xx, yy) in ((bx, by - 0.25 * s), (x1, y1)):
        ctx.set_source_rgba(*hexc("5B6B88")[:3], a); ctx.new_path(); ctx.arc(xx, yy, 0.24 * s, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*AMBER2[:3], a); ctx.new_path(); ctx.arc(xx, yy, 0.08 * s, 0, 6.283); ctx.fill()
    # gripper
    ang = a1 + a2
    ctx.translate(x2, y2); ctx.rotate(ang)
    ctx.set_source_rgba(*hexc("5B6B88")[:3], a); rrect(ctx, -0.32 * s, -0.16 * s, 0.64 * s, 0.22 * s, 0.05 * s); ctx.fill()
    op = 0.22 * s * (1 - grip) + 0.08 * s
    ctx.set_source_rgba(*col[:3], a)
    for sx in (-1, 1):
        rrect(ctx, sx * op - 0.05 * s, -0.48 * s, 0.1 * s, 0.34 * s, 0.03 * s); ctx.fill()
    ctx.restore()
    return x2 - math.sin(ang) * 0.4 * s, y2 + -math.cos(ang) * 0.4 * s


def arm_tip(bx, by, a1, a2, s):
    x1 = bx + math.sin(a1) * 1.6 * s; y1 = by - 0.25 * s - math.cos(a1) * 1.6 * s
    x2 = x1 + math.sin(a1 + a2) * 1.3 * s; y2 = y1 - math.cos(a1 + a2) * 1.3 * s
    return x2 + math.sin(a1 + a2) * 0.35 * s, y2 - math.cos(a1 + a2) * 0.35 * s


def pit(ctx, cx, y, w, depth, a=1.0, fill=0.0, t=0.0):
    """a hole dug into the sea bed (goods gap); fill 0..1 is how much of it is filled with light blocks from the bottom"""
    if a <= 0: return
    ctx.save()
    ctx.new_path(); ctx.move_to(cx - w / 2 - 40, y); ctx.curve_to(cx - w / 2, y + 10, cx - w / 2 + 10, y + depth, cx - w / 2 + 40, y + depth)
    ctx.line_to(cx + w / 2 - 40, y + depth); ctx.curve_to(cx + w / 2 - 10, y + depth, cx + w / 2, y + 10, cx + w / 2 + 40, y); ctx.close_path()
    ctx.set_source_rgba(*hexc("07090F")[:3], 0.95 * a); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def value_grid(ctx, x, y, cell, n_hi, p, col_hi, col_lo, a=1.0, gap=6, t=0.0):
    """10x10 grid of 'rupees of value'; the first n_hi light up as p grows"""
    if a <= 0: return
    for k in range(100):
        r, c = divmod(k, 10)
        q = clamp((p * 130 - k) / 25)
        lit = k < n_hi
        col = col_hi if lit else col_lo
        cx_ = x + c * (cell + gap); cy_ = y + r * (cell + gap)
        ctx.set_source_rgba(*col[:3], a * (0.25 + 0.75 * q) if lit else a * 0.6); rrect(ctx, cx_, cy_, cell, cell, cell * 0.2); ctx.fill()
        if lit and q > 0.5:
            ctx.set_source_rgba(1, 1, 1, 0.2 * a * q); ctx.rectangle(cx_ + 3, cy_ + 3, cell * 0.45, 2); ctx.fill()


def shop(ctx, cx, base, s, a=1.0, col=hexc("E0874A")):
    """a small shop front (no street)"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2A3550")[:3], a); ctx.rectangle(cx - 1.1 * s, base - 1.6 * s, 2.2 * s, 1.6 * s); ctx.fill()
    for k in range(6):
        ctx.set_source_rgba(*(col if k % 2 == 0 else WHITE)[:3], a)
        ctx.new_path(); ctx.move_to(cx - 1.25 * s + k * 2.5 * s / 6, base - 1.65 * s); ctx.line_to(cx - 1.25 * s + (k + 1) * 2.5 * s / 6, base - 1.65 * s)
        ctx.line_to(cx - 1.25 * s + (k + 1) * 2.5 * s / 6, base - 1.35 * s); ctx.line_to(cx - 1.25 * s + k * 2.5 * s / 6, base - 1.35 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("0D1830")[:3], a); ctx.rectangle(cx - 0.9 * s, base - 1.2 * s, 1.8 * s, 0.9 * s); ctx.fill()
    for k in range(5):
        ctx.set_source_rgba(*CRATE_COLS[k % 6][:3], a); ctx.rectangle(cx - 0.8 * s + k * 0.33 * s, base - 0.7 * s, 0.25 * s, 0.35 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("6B4A2E")[:3], a); ctx.rectangle(cx - 1.0 * s, base - 0.3 * s, 2.0 * s, 0.3 * s); ctx.fill()


def field(ctx, cx, base, w, a=1.0, t=0.0):
    """a strip of farm field with crops"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("5A4630")[:3], a); ctx.rectangle(cx - w / 2, base - 14, w, 22); ctx.fill()
    for k in range(int(w / 26)):
        x = cx - w / 2 + 13 + k * 26
        sw = 4 * math.sin(t * 1.5 + k * 0.7)
        ctx.set_source_rgba(*hexc("8EDB7C")[:3], a); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(x, base - 12); ctx.curve_to(x, base - 40, x + sw, base - 55, x + sw * 1.5, base - 70); ctx.stroke()
        ctx.set_source_rgba(*hexc("D9B24A")[:3], a); ctx.new_path(); ctx.save(); ctx.translate(x + sw * 1.5, base - 74); ctx.rotate(0.2); ctx.scale(0.45, 1); ctx.arc(0, 0, 10, 0, 6.283); ctx.restore(); ctx.fill()


# ------------------------------------------------------------------ the sonar transition
def sonar_cover(ctx, old, new, p, cy=760):
    """a light pulse races along a cable across the frame; behind it the new scene opens in sonar rings"""
    q = eio(clamp(p * 1.08))
    px = mix(-80, W + 260, q)
    ox = -380
    r = max(1.0, px - ox)
    ctx.set_source(old); ctx.paint()
    ctx.set_source_rgba(0.01, 0.03, 0.08, 0.35 * math.sin(math.pi * clamp(p))); ctx.paint()
    # new scene inside the ping circle
    ctx.save(); ctx.new_path(); ctx.arc(ox, cy, r, 0, 6.283); ctx.clip()
    background(ctx, 0); ctx.set_source(new); ctx.paint()
    ctx.set_source_rgba(*GLOW[:3], 0.12 * (1 - q)); ctx.paint()
    ctx.restore()
    # echo rings
    for k, (dr, al, lw) in enumerate(((0, 0.95, 7), (-46, 0.45, 4), (-110, 0.25, 3), (-190, 0.12, 2))):
        rr = r + dr
        if rr <= 4: continue
        ctx.set_source_rgba(*GLOW[:3], al * (1 - 0.6 * q)); ctx.set_line_width(lw); ctx.new_path(); ctx.arc(ox, cy, rr, 0, 6.283); ctx.stroke()
    # the cable across the frame and its racing pulse
    fade = 1 - clamp((p - 0.82) / 0.18)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*CAB[:3], 0.9 * fade); ctx.set_line_width(16); ctx.new_path(); ctx.move_to(-40, cy); ctx.line_to(W + 40, cy); ctx.stroke()
    g = cairo.LinearGradient(px - 900, 0, px, 0)
    g.add_color_stop_rgba(0, *GLOW[:3], 0); g.add_color_stop_rgba(1, *GLOW2[:3], 0.95 * fade)
    ctx.set_source(g); ctx.set_line_width(6); ctx.new_path(); ctx.move_to(max(-40, px - 900), cy); ctx.line_to(min(W + 40, px), cy); ctx.stroke()
    glow(ctx, px, cy, 160, GLOW, 0.7 * fade)
    ctx.set_source_rgba(1, 1, 1, 0.95 * fade); ctx.new_path(); ctx.arc(px, cy, 14, 0, 6.283); ctx.fill()
    if 0.1 < p < 0.4:
        ctx.set_source_rgba(*GLOW2[:3], 0.12 * math.sin(math.pi * (p - 0.1) / 0.3)); ctx.paint()
