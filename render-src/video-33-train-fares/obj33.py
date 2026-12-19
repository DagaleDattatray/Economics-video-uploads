"""objects for video 33 (train fares): a classic cardboard railway ticket that tears at 55,
a long goods train (coal, iron ore, cement, grain, fertiliser, container wagons), a passenger train,
a suburban local with people at the windows, rails with sleepers, km posts, a conductor's ticket punch,
a fare meter, banknote bundles, and two new transitions:
punch (the conductor's punch clips a hole in the old scene, the hole grows to show the new one)
and rip (the old scene tears off along a perforated line like a ticket stub)"""
import math, random, cairo
from common import *
from fx import rtext, rw

CARD = hexc("EAD8A8"); CARD2 = hexc("D9C38C"); CARDE = hexc("F6EBCB")
MAROON = hexc("8C2F39"); MAROON2 = hexc("B24A53")
LOCO = hexc("C8463C"); LOCO2 = hexc("F1D9A0"); LOCOD = hexc("7E2620")
COACH = hexc("2E5FA8"); COACH2 = hexc("BFD3EE"); COACHD = hexc("1E3F73")
EMU = hexc("8C3A6E"); EMU2 = hexc("E9D7A6")
WAGON = hexc("5F6D82"); WAGOND = hexc("3E4859")
COAL = hexc("1C1E24"); COAL2 = hexc("3A3D46"); ORE = hexc("9A4A32"); ORE2 = hexc("C0683F")
CEM = hexc("A9B0BA"); GRAINW = hexc("7A4B34"); FERTW = hexc("4E6B4F")
STEELC = hexc("9AA7BD"); STEELD = hexc("5B667A")
NOTEC = hexc("8FC3A0"); NOTED = hexc("5E9374")
GOODC = AMBER; PASSC = hexc("6FA8DC")


def _sc(ctx, s):
    s = s if abs(s) > 1e-3 else 1e-3
    ctx.scale(s, s)


# ------------------------------------------------------------------ the card ticket
def _edge_pts(h, seed=4, n=26, amp=0.012):
    r = random.Random(seed)
    return [(r.uniform(-amp, amp), k / n * h) for k in range(n + 1)]

def _ticket_art(ctx, w, h, a, price, sub, cls, serial, date, big_a=1.0, holes=()):
    """the printed face of the ticket in local coords (0,0)-(w,h)"""
    g = cairo.LinearGradient(0, 0, w, h)
    g.add_color_stop_rgba(0, *CARDE[:3], a); g.add_color_stop_rgba(0.5, *CARD[:3], a); g.add_color_stop_rgba(1, *CARD2[:3], a)
    ctx.set_source(g); ctx.rectangle(0, 0, w, h); ctx.fill()
    r = random.Random(9)
    for k in range(140):
        ctx.set_source_rgba(0.45, 0.32, 0.15, 0.06 * a)
        x = r.random() * w; y = r.random() * h
        ctx.rectangle(x, y, 2 + r.random() * w * 0.012, 1.2); ctx.fill()
    m = w * 0.035
    ctx.set_source_rgba(*MAROON[:3], 0.9 * a); ctx.set_line_width(max(1.5, w * 0.006)); ctx.rectangle(m, m, w - 2 * m, h - 2 * m); ctx.stroke()
    ctx.set_line_width(max(1, w * 0.0022)); ctx.rectangle(m * 1.5, m * 1.5, w - 3 * m, h - 3 * m); ctx.stroke()
    # band at the top
    ctx.set_source_rgba(*MAROON[:3], 0.92 * a); ctx.rectangle(m * 1.5, m * 1.5, w - 3 * m, h * 0.17); ctx.fill()
    font(ctx, w * 0.052, "Black"); text(ctx, "INDIAN RAILWAYS", w / 2, m * 1.5 + h * 0.125, A_(CARDE, a), align="center", spacing=w * 0.008)
    font(ctx, w * 0.026, "Bold")
    text(ctx, cls, m * 2.6, h * 0.36, A_(MAROON, a), spacing=w * 0.002)
    text(ctx, "ADULT 1", w - m * 2.6, h * 0.36, A_(MAROON, a), align="right", spacing=w * 0.002)
    # route line with dots
    ctx.set_source_rgba(*MAROON[:3], 0.55 * a); ctx.set_line_width(max(1, w * 0.003)); ctx.set_dash([w * 0.012, w * 0.01])
    ctx.move_to(m * 2.6, h * 0.43); ctx.line_to(w - m * 2.6, h * 0.43); ctx.stroke(); ctx.set_dash([])
    for fx_ in (m * 2.6, w - m * 2.6):
        ctx.new_path(); ctx.arc(fx_, h * 0.43, w * 0.008, 0, 6.283); ctx.fill()
    if big_a > 0:
        font(ctx, w * 0.15, "Black"); rtext(ctx, price, w / 2, h * 0.645, A_(INK, a * big_a), align="center")
        font(ctx, w * 0.026, "Bold"); text(ctx, sub, w / 2, h * 0.735, A_(MAROON, a * big_a), align="center", spacing=w * 0.003)
    font(ctx, w * 0.024, "Bold")
    text(ctx, serial, m * 2.6, h - m * 2.4, A_(hexc("3B2A20"), 0.85 * a), spacing=w * 0.002)
    # date stamp box
    ctx.set_source_rgba(*MAROON2[:3], 0.7 * a); ctx.set_line_width(max(1, w * 0.003))
    bw = w * 0.17; ctx.rectangle(w - m * 2.6 - bw, h - m * 2.4 - h * 0.09, bw, h * 0.12); ctx.stroke()
    text(ctx, date, w - m * 2.6 - bw / 2, h - m * 2.4, A_(MAROON2, 0.9 * a), align="center", spacing=w * 0.002)
    for hx, hy in holes:
        _punch_hole(ctx, hx * w, hy * h, w * 0.022, a)

def _punch_hole(ctx, x, y, r, a=1.0):
    punch_path(ctx, x, y, r)
    ctx.set_source_rgba(*NAVY0[:3], a); ctx.fill_preserve()
    ctx.set_source_rgba(*CARDE[:3], 0.8 * a); ctx.set_line_width(max(1, r * 0.18)); ctx.stroke()

def ticket(ctx, cx, cy, w, a=1.0, split=0.55, perf=0.0, tear=0.0, price="₹100", sub="FULL COST OF YOUR JOURNEY",
           cls="SECOND CLASS", serial="No. 0741 3815", date="26 DEC", big_a=1.0, lab_a=0.0, lab_l="₹55", lab_r="₹45",
           sub_l="YOU PAY", sub_r="SOMEONE ELSE PAYS", lab_ra=None, rot=0.0, tear_dx=None, tear_dy=None, tear_rot=None, holes=(), right_a=1.0, shadow=1.0, left_a=1.0):
    """card ticket centred on (cx, cy), width w (height 0.52 w). perf shows the perforation at split,
    tear (0-1) lifts the right piece away. lab_a shows the two part labels."""
    if a <= 0: return
    h = w * 0.52
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.translate(-w / 2, -h / 2)
    xs = split * w; ep = _edge_pts(h)
    def left_path():
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(xs + ep[0][0] * w, 0)
        for dx, y in ep: ctx.line_to(xs + dx * w, y)
        ctx.line_to(0, h); ctx.close_path()
    def right_path():
        ctx.new_path(); ctx.move_to(w, 0); ctx.line_to(xs + ep[0][0] * w, 0)
        for dx, y in ep: ctx.line_to(xs + dx * w, y)
        ctx.line_to(w, h); ctx.close_path()
    te = clamp(tear)
    dx = (w * 0.30 * te + w * 0.5 * te * te) if tear_dx is None else tear_dx
    dy = (-h * 0.25 * te - h * 0.6 * te * te) if tear_dy is None else tear_dy
    rr = (0.35 * te) if tear_rot is None else tear_rot
    def face(lbl, sub_, x_, la):
        _ticket_art(ctx, w, h, 1.0, price, sub, cls, serial, date, big_a, holes)
        if la > 0:
            ctx.set_source_rgba(*CARDE[:3], 0.95 * la); ctx.rectangle(x_ - w * 0.2, h * 0.47, w * 0.4, h * 0.42); ctx.fill()
            font(ctx, w * 0.13, "Black"); rtext(ctx, lbl, x_, h * 0.72, A_(INK if lbl == lab_l else MAROON, la), align="center")
            font(ctx, w * 0.026, "Black"); text(ctx, sub_, x_, h * 0.83, A_(MAROON, la), align="center", spacing=w * 0.003)
    # shadow
    if shadow > 0:
        ctx.set_source_rgba(0, 0, 0, 0.3 * a * shadow); rrect(ctx, 10, 16, xs if te > 0 else w, h, 6); ctx.fill()
    ctx.push_group()
    # left piece
    if left_a > 0:
        ctx.save(); left_path(); ctx.clip(); ctx.push_group(); face(lab_l, sub_l, xs / 2, lab_a); ctx.pop_group_to_source(); ctx.paint_with_alpha(left_a); ctx.restore()
    # right piece
    if right_a > 0:
        ctx.save(); ctx.translate(xs + dx, dy); ctx.rotate(rr); ctx.translate(-xs, 0)
        if te > 0:
            ctx.save(); ctx.translate(10, 16); right_path(); ctx.set_source_rgba(0, 0, 0, 0.25 * right_a); ctx.fill(); ctx.restore()
        ctx.push_group()
        right_path(); ctx.clip(); face(lab_r, sub_r, xs + (w - xs) / 2, lab_a if lab_ra is None else lab_ra)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(right_a)
        if te > 0:
            ctx.new_path(); ctx.move_to(xs + ep[0][0] * w, 0)
            for ddx, y in ep: ctx.line_to(xs + ddx * w + 2, y)
            ctx.set_source_rgba(1, 0.98, 0.9, 0.9 * right_a); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()
    if te > 0 and left_a > 0:
        ctx.new_path(); ctx.move_to(xs + ep[0][0] * w, 0)
        for ddx, y in ep: ctx.line_to(xs + ddx * w - 2, y)
        ctx.set_source_rgba(1, 0.98, 0.9, 0.9 * left_a); ctx.set_line_width(3); ctx.stroke()
    # perforation
    if perf > 0 and te < 0.05:
        ctx.set_source_rgba(*INK[:3], 0.75 * perf)
        n = 22
        for k in range(n):
            if k / n > perf * 1.05: break
            ctx.new_path(); ctx.arc(xs, (k + 0.5) / n * h, w * 0.0055, 0, 6.283); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

def ticket_scale(ctx, x0, y, w, a=1.0, marks=(0, 55, 100), col=WHITE, lit=None):
    """a ruler under the ticket: 0 to 100 with major marks"""
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], 0.5 * a); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(x0, y); ctx.line_to(x0 + w, y); ctx.stroke()
    for k in range(0, 101, 5):
        hh = 22 if k % 25 == 0 else 10
        ctx.new_path(); ctx.move_to(x0 + w * k / 100, y); ctx.line_to(x0 + w * k / 100, y + hh); ctx.stroke()
    font(ctx, 26, "Black")
    for m in marks:
        c = AMBER2 if (lit is not None and m == lit) else WHITE
        text(ctx, f"{m}", x0 + w * m / 100, y + 54, A_(c, a), align="center")


# ------------------------------------------------------------------ rails and posts
def track(ctx, x0, x1, y, a=1.0, off=0.0, s=1.0, ballast=True):
    """side view of a track: rail top at y; sleepers scroll with off"""
    if a <= 0: return
    if ballast:
        g = cairo.LinearGradient(0, y, 0, y + 40 * s)
        g.add_color_stop_rgba(0, *hexc("4A4F5C")[:3], a); g.add_color_stop_rgba(1, *hexc("2A2E38")[:3], 0)
        ctx.set_source(g); ctx.rectangle(x0, y + 4 * s, x1 - x0, 40 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("6B5446")[:3], a)
    gap = 46 * s; o = off % gap
    k = 0
    while True:
        x = x0 - o + k * gap
        if x > x1: break
        if x + 26 * s > x0: ctx.rectangle(max(x0, x), y + 5 * s, 26 * s, 9 * s); ctx.fill()
        k += 1
    ctx.set_source_rgba(*STEELC[:3], a); ctx.rectangle(x0, y - 2 * s, x1 - x0, 7 * s); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.rectangle(x0, y - 2 * s, x1 - x0, 2 * s); ctx.fill()

def km_post(ctx, x, base, s, label, a=1.0, sub=None, lit=0.0):
    """a white kilometre post with a rounded top"""
    if a <= 0: return
    w, h = 0.55 * s, 1.0 * s
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, x - w / 2 + 5, base - h + 6, w, h, w * 0.3); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("EEF1F5"), AMBER2, lit)[:3], a)
    ctx.new_path(); ctx.move_to(x - w / 2, base); ctx.line_to(x - w / 2, base - h + w / 2)
    ctx.arc(x, base - h + w / 2, w / 2, math.pi, 0); ctx.line_to(x + w / 2, base); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a)
    font(ctx, s * 0.26, "Black"); text(ctx, label, x, base - h * 0.48, A_(INK, a), align="center")
    if sub: font(ctx, s * 0.13, "Black"); text(ctx, sub, x, base - h * 0.28, A_(INK, a), align="center")


# ------------------------------------------------------------------ wheels and trains
def wheel(ctx, x, y, r, rot, a=1.0):
    ctx.set_source_rgba(*hexc("22262F")[:3], a); ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*STEELD[:3], a); ctx.new_path(); ctx.arc(x, y, r * 0.72, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*STEELC[:3], a); ctx.set_line_width(max(1, r * 0.14))
    for k in range(3):
        an = rot + k * 2.094
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + r * 0.7 * math.cos(an), y + r * 0.7 * math.sin(an)); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r * 0.18, 0, 6.283); ctx.fill()

def bogie(ctx, x, base, s, rot, a=1.0):
    r = 0.16 * s
    ctx.set_source_rgba(*hexc("2B303B")[:3], a); rrect(ctx, x - 0.34 * s, base - 0.3 * s, 0.68 * s, 0.12 * s, 3); ctx.fill()
    for dx in (-0.2, 0.2): wheel(ctx, x + dx * s, base - r, r, rot, a)

def _heap(ctx, x0, x1, top, hh, c1, c2, a, seed):
    r = random.Random(seed)
    ctx.set_source_rgba(*c1[:3], a); ctx.new_path(); ctx.move_to(x0, top)
    n = 12
    for k in range(n + 1):
        u = k / n; yy = top - hh * math.sin(math.pi * u) ** 0.7 - r.uniform(0, hh * 0.15)
        ctx.line_to(mix(x0, x1, u), yy)
    ctx.line_to(x1, top); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*c2[:3], a)
    for k in range(16):
        u = r.random(); yy = top - hh * math.sin(math.pi * u) ** 0.7 * r.random() * 0.8 - 3
        ctx.new_path(); ctx.arc(mix(x0, x1, u), yy, r.uniform(2, 5) * hh / 30, 0, 6.283); ctx.fill()

WAGON_KINDS = {"steel": "STEEL", "coal": "COAL", "ore": "IRON ORE", "cement": "CEMENT", "grain": "FOOD GRAINS", "fert": "FERTILISER", "box": "CONTAINERS"}

def wagon(ctx, x, base, s, kind, rot=0.0, a=1.0, load=1.0, ccol=None, label_a=0.0, glow_a=0.0):
    """one goods wagon, x = its centre, length 1.7 s"""
    if a <= 0: return
    L_ = 1.7 * s; deck = base - 0.32 * s
    if glow_a > 0: glow(ctx, x, deck - 0.5 * s, 1.2 * s, AMBER, 0.25 * glow_a)
    bogie(ctx, x - 0.55 * s, base, s, rot, a); bogie(ctx, x + 0.55 * s, base, s, rot, a)
    ctx.set_source_rgba(*hexc("262A33")[:3], a); ctx.rectangle(x - L_ / 2, deck - 0.06 * s, L_, 0.08 * s); ctx.fill()
    if kind in ("coal", "ore"):
        hb = 0.62 * s
        col = WAGON if kind == "coal" else hexc("6E5A52")
        ctx.set_source_rgba(*col[:3], a); ctx.rectangle(x - L_ / 2 + 0.04 * s, deck - hb, L_ - 0.08 * s, hb); ctx.fill()
        ctx.set_source_rgba(*WAGOND[:3], a)
        for k in range(7): ctx.rectangle(x - L_ / 2 + 0.1 * s + k * 0.245 * s, deck - hb, 0.04 * s, hb); ctx.fill()
        ctx.rectangle(x - L_ / 2 + 0.04 * s, deck - hb, L_ - 0.08 * s, 0.05 * s); ctx.fill()
        if load > 0:
            c1, c2 = (COAL, COAL2) if kind == "coal" else (ORE, ORE2)
            _heap(ctx, x - L_ / 2 + 0.08 * s, x + L_ / 2 - 0.08 * s, deck - hb + 2, 0.3 * s * load, c1, c2, a, 3 if kind == "coal" else 7)
    elif kind == "cement":
        hb = 0.7 * s
        ctx.set_source_rgba(*CEM[:3], a)
        rrect(ctx, x - L_ / 2 + 0.05 * s, deck - hb, L_ - 0.1 * s, hb, 0.22 * s); ctx.fill()
        ctx.set_source_rgba(*hexc("7E8592")[:3], a)
        for k in range(3): rrect(ctx, x - 0.55 * s + k * 0.55 * s - 0.12 * s, deck - hb - 0.06 * s, 0.24 * s, 0.08 * s, 3); ctx.fill()
        ctx.rectangle(x - L_ / 2 + 0.05 * s, deck - hb * 0.45, L_ - 0.1 * s, 0.04 * s); ctx.fill()
        for k in (-1, 1):
            ctx.new_path(); ctx.move_to(x + k * 0.3 * s - 0.12 * s, deck); ctx.line_to(x + k * 0.3 * s, deck + 0.1 * s); ctx.line_to(x + k * 0.3 * s + 0.12 * s, deck); ctx.close_path(); ctx.fill()
    elif kind in ("grain", "fert"):
        hb = 0.72 * s; col = GRAINW if kind == "grain" else FERTW
        ctx.set_source_rgba(*col[:3], a); ctx.rectangle(x - L_ / 2 + 0.04 * s, deck - hb, L_ - 0.08 * s, hb); ctx.fill()
        ctx.set_source_rgba(*mixc(col, WHITE, 0.15)[:3], a)
        ctx.new_path(); ctx.move_to(x - L_ / 2 + 0.02 * s, deck - hb); ctx.curve_to(x - 0.3 * s, deck - hb - 0.12 * s, x + 0.3 * s, deck - hb - 0.12 * s, x + L_ / 2 - 0.02 * s, deck - hb); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a)
        ctx.rectangle(x - 0.22 * s, deck - hb * 0.85, 0.44 * s, hb * 0.8); ctx.fill()
        ctx.set_source_rgba(*mixc(col, WHITE, 0.3)[:3], a); ctx.set_line_width(max(1, 0.015 * s))
        for k in range(-3, 4):
            if abs(k) == 0: continue
            ctx.new_path(); ctx.move_to(x + k * 0.22 * s, deck - hb); ctx.line_to(x + k * 0.22 * s, deck); ctx.stroke()
    elif kind == "steel":
        ctx.set_source_rgba(*STEELD[:3], a); ctx.rectangle(x - L_ / 2, deck - 0.1 * s, L_, 0.1 * s); ctx.fill()
        for k in range(3):
            cxk = x - 0.5 * s + k * 0.5 * s; rk = 0.2 * s
            ctx.set_source_rgba(*hexc("B9C3D3")[:3], a); ctx.new_path(); ctx.arc(cxk, deck - 0.1 * s - rk, rk, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*hexc("6E7B90")[:3], a); ctx.set_line_width(max(1, 0.015 * s))
            for j in (0.75, 0.5): ctx.new_path(); ctx.arc(cxk, deck - 0.1 * s - rk, rk * j, 0, 6.283); ctx.stroke()
    elif kind == "box":
        ctx.set_source_rgba(*STEELD[:3], a); ctx.rectangle(x - L_ / 2, deck - 0.1 * s, L_, 0.1 * s); ctx.fill()
        c = ccol or hexc("3E6FB8"); hb = 0.68 * s
        if load > 0:
            ctx.set_source_rgba(*c[:3], a); ctx.rectangle(x - L_ / 2 + 0.06 * s, deck - 0.1 * s - hb, L_ - 0.12 * s, hb); ctx.fill()
            ctx.set_source_rgba(*mixc(c, INK, 0.3)[:3], a)
            for k in range(11): ctx.rectangle(x - L_ / 2 + 0.12 * s + k * 0.135 * s, deck - 0.1 * s - hb + 0.05 * s, 0.03 * s, hb - 0.1 * s); ctx.fill()
    if label_a > 0:
        font(ctx, max(12, 0.17 * s), "Black"); text(ctx, WAGON_KINDS.get(kind, kind.upper()), x, base + 0.3 * s, A_(WHITE, label_a * a), align="center", spacing=2)

def loco(ctx, x, base, s, rot=0.0, a=1.0, col=LOCO, face=1, lights=1.0):
    """electric locomotive, x = its centre, length 2.2 s; face=1 cab front to the right"""
    if a <= 0: return
    L_ = 2.2 * s; deck = base - 0.32 * s; hb = 0.95 * s
    ctx.save(); ctx.translate(x, 0); ctx.scale(face, 1); ctx.translate(-x, 0)
    bogie(ctx, x - 0.65 * s, base, s, rot, a); bogie(ctx, x + 0.65 * s, base, s, rot, a)
    ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); ctx.move_to(x - L_ / 2, deck); ctx.line_to(x - L_ / 2, deck - hb + 0.1 * s); ctx.line_to(x - L_ / 2 + 0.12 * s, deck - hb)
    ctx.line_to(x + L_ / 2 - 0.22 * s, deck - hb); ctx.line_to(x + L_ / 2, deck - hb + 0.3 * s); ctx.line_to(x + L_ / 2, deck); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*LOCO2[:3], a); ctx.rectangle(x - L_ / 2, deck - hb * 0.42, L_, 0.09 * s); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.rectangle(x + L_ / 2 - 0.06 * s, deck - hb * 0.6, 0.06 * s, hb * 0.55); ctx.fill()
    ctx.set_source_rgba(*hexc("BFE0FF")[:3], 0.9 * a)
    ctx.new_path(); ctx.move_to(x + L_ / 2 - 0.34 * s, deck - hb + 0.1 * s); ctx.line_to(x + L_ / 2 - 0.2 * s, deck - hb + 0.1 * s); ctx.line_to(x + L_ / 2 - 0.06 * s, deck - hb + 0.34 * s); ctx.line_to(x + L_ / 2 - 0.34 * s, deck - hb + 0.34 * s); ctx.close_path(); ctx.fill()
    for k in range(4):
        ctx.set_source_rgba(*LOCOD[:3], a); rrect(ctx, x - 0.85 * s + k * 0.3 * s, deck - hb + 0.16 * s, 0.18 * s, 0.22 * s, 3); ctx.fill()
    # roof and pantograph
    ctx.set_source_rgba(*STEELD[:3], a); ctx.rectangle(x - 0.7 * s, deck - hb - 0.06 * s, 1.2 * s, 0.06 * s); ctx.fill()
    ctx.set_source_rgba(*STEELC[:3], a); ctx.set_line_width(max(1, 0.025 * s))
    ctx.new_path(); ctx.move_to(x - 0.3 * s, deck - hb - 0.06 * s); ctx.line_to(x - 0.05 * s, deck - hb - 0.32 * s); ctx.line_to(x - 0.32 * s, deck - hb - 0.5 * s); ctx.stroke()
    ctx.new_path(); ctx.move_to(x - 0.5 * s, deck - hb - 0.5 * s); ctx.line_to(x - 0.14 * s, deck - hb - 0.5 * s); ctx.stroke()
    if lights > 0:
        glow(ctx, x + L_ / 2, deck - hb * 0.2, 0.4 * s, AMBER2, 0.5 * lights * a)
        ctx.set_source_rgba(1, 0.95, 0.7, a * lights); ctx.new_path(); ctx.arc(x + L_ / 2 - 0.02 * s, deck - hb * 0.2, 0.05 * s, 0, 6.283); ctx.fill()
    ctx.restore()

def goods_train(ctx, xf, base, s, kinds, t=0.0, a=1.0, spin=0.0, labels=0.0, ccols=None, glow_k=None, glow_a=0.0, loads=None):
    """loco front at xf (facing right), wagons trailing to the left. returns wagon centres"""
    if a <= 0: return []
    rot = spin
    loco(ctx, xf - 1.1 * s, base, s, rot, a)
    xs = []; x = xf - 2.2 * s - 0.08 * s - 0.85 * s
    for k, kd in enumerate(kinds):
        if x < -2 * s - 600: break
        if x < W + 3 * s + 600:
            cc = (ccols or [hexc("3E6FB8"), hexc("C9545A"), hexc("2FA894"), hexc("D9B24A")])[k % 4]
            wagon(ctx, x, base, s, kd, rot, a, load=(1 if loads is None else loads[k]), ccol=cc, label_a=labels if isinstance(labels, float) else labels[k],
                  glow_a=(glow_a if glow_k == k else 0))
        xs.append(x); x -= 1.7 * s + 0.08 * s
    return xs

def coach(ctx, x, base, s, rot=0.0, a=1.0, col=COACH, band=COACH2, people=0.0, seed=0, label=None, lab_a=1.0):
    """passenger coach, x = centre, length 1.9 s"""
    if a <= 0: return
    L_ = 1.9 * s; deck = base - 0.32 * s; hb = 0.82 * s
    bogie(ctx, x - 0.62 * s, base, s, rot, a); bogie(ctx, x + 0.62 * s, base, s, rot, a)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - L_ / 2, deck - hb, L_, hb, 0.08 * s); ctx.fill()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.25)[:3], a); rrect(ctx, x - L_ / 2, deck - hb - 0.04 * s, L_, 0.09 * s, 0.04 * s); ctx.fill()
    ctx.set_source_rgba(*band[:3], a); ctx.rectangle(x - L_ / 2, deck - hb * 0.72, L_, hb * 0.4); ctx.fill()
    r = random.Random(seed)
    for k in range(7):
        wx = x - L_ / 2 + 0.2 * s + k * 0.245 * s
        if k in (0, 6):
            ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); rrect(ctx, wx - 0.05 * s, deck - hb * 0.78, 0.16 * s, hb * 0.74, 3); ctx.fill(); continue
        ctx.set_source_rgba(*hexc("1A2740")[:3], a); rrect(ctx, wx, deck - hb * 0.66, 0.17 * s, hb * 0.28, 3); ctx.fill()
        if people > 0:
            for j in range(2):
                if r.random() < people:
                    ctx.set_source_rgba(*[hexc("E6B48A"), hexc("C98E64"), hexc("A86F4C")][r.randrange(3)][:3], a)
                    ctx.new_path(); ctx.arc(wx + 0.045 * s + j * 0.08 * s, deck - hb * 0.5, 0.045 * s, 0, 6.283); ctx.fill()
                    ctx.rectangle(wx + 0.01 * s + j * 0.08 * s, deck - hb * 0.45, 0.07 * s, hb * 0.08); ctx.fill()
        ctx.set_source_rgba(*band[:3], 0.8 * a); ctx.set_line_width(max(1, 0.012 * s))
        for j in range(2): ctx.new_path(); ctx.move_to(wx, deck - hb * 0.6 + j * hb * 0.18); ctx.line_to(wx + 0.17 * s, deck - hb * 0.6 + j * hb * 0.18); ctx.stroke()
    if label:
        font(ctx, max(12, 0.15 * s), "Black"); text(ctx, label, x, deck - hb * 0.1, A_(WHITE, a * lab_a), align="center", spacing=2)

def passenger_train(ctx, xf, base, s, n=4, t=0.0, a=1.0, spin=0.0, col=COACH, band=COACH2, people=0.0, labels=None, loco_col=None, lab_a=1.0):
    if a <= 0: return []
    loco(ctx, xf - 1.1 * s, base, s, spin, a, col=loco_col or hexc("3D6FB8"))
    xs = []; x = xf - 2.2 * s - 0.08 * s - 0.95 * s
    for k in range(n):
        if -3 * s - 600 < x < W + 3 * s + 600:
            coach(ctx, x, base, s, spin, a, col, band, people, seed=k, label=(labels[k] if labels else None), lab_a=lab_a)
        xs.append(x); x -= 1.9 * s + 0.08 * s
    return xs

def overhead(ctx, x0, x1, y, a=1.0, mast_gap=520, off=0.0, base=None):
    """overhead wire with masts"""
    if a <= 0: return
    ctx.set_source_rgba(*STEELC[:3], 0.55 * a); ctx.set_line_width(2); ctx.new_path(); ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
    if base is None: return
    o = off % mast_gap; k = 0
    while True:
        x = x0 - o + k * mast_gap
        if x > x1 + 40: break
        ctx.set_source_rgba(*STEELD[:3], a); ctx.rectangle(x - 5, y - 40, 10, base - y + 40); ctx.fill()
        ctx.rectangle(x - 5, y - 40, 80, 8); ctx.fill()
        k += 1


# ------------------------------------------------------------------ fare meter and money
def fare_meter(ctx, cx, cy, w, a=1.0, title="PER KILOMETRE"):
    """the empty housing of a fare meter: two windows at cy - 0.13 w and cy + 0.1 w"""
    if a <= 0: return
    h = w * 0.62
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, cx - w / 2 + 8, cy - h / 2 + 14, w, h, 28); ctx.fill()
    g = cairo.LinearGradient(0, cy - h / 2, 0, cy + h / 2)
    g.add_color_stop_rgba(0, *hexc("2A3550")[:3], a); g.add_color_stop_rgba(1, *hexc("161E31")[:3], a)
    ctx.set_source(g); rrect(ctx, cx - w / 2, cy - h / 2, w, h, 28); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.14 * a); ctx.set_line_width(2); rrect(ctx, cx - w / 2, cy - h / 2, w, h, 28); ctx.stroke()
    font(ctx, w * 0.04, "Black"); text(ctx, title, cx, cy - h / 2 + w * 0.075, A_(MUTED, a), align="center", spacing=4)
    for k, yy in enumerate((cy - w * 0.13, cy + w * 0.1)):
        ctx.set_source_rgba(0.02, 0.03, 0.06, 0.95 * a); rrect(ctx, cx - w * 0.02, yy - w * 0.085, w * 0.46, w * 0.17, 14); ctx.fill()
        ctx.set_source_rgba(*(CORAL if k == 0 else AMBER)[:3], 0.35 * a); ctx.set_line_width(2); rrect(ctx, cx - w * 0.02, yy - w * 0.085, w * 0.46, w * 0.17, 14); ctx.stroke()

def bundle(ctx, cx, cy, w, h, a=1.0, col=NOTEC, rot=0.0, band=AMBER):
    """a banknote bundle with a paper band"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a); rrect(ctx, -w / 2, -h / 2 + 4, w, h, 5); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h - 4, 5); ctx.fill()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.4)[:3], 0.7 * a); ctx.new_path(); ctx.arc(-w * 0.3, -2, h * 0.26, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.2)[:3], 0.6 * a); ctx.rectangle(w * 0.18, -h * 0.25, w * 0.22, h * 0.12); ctx.fill()
    ctx.set_source_rgba(*band[:3], a); ctx.rectangle(-w * 0.06, -h / 2 - 1, w * 0.12, h - 2); ctx.fill()
    ctx.restore()

def note(ctx, cx, cy, w, a=1.0, col=NOTEC, rot=0.0, sym="₹"):
    """one banknote seen flat"""
    if a <= 0: return
    h = w * 0.48
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, w * 0.04); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.04); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a); ctx.set_line_width(max(1, w * 0.012)); rrect(ctx, -w / 2 + w * 0.05, -h / 2 + w * 0.05, w * 0.9, h - w * 0.1, w * 0.03); ctx.stroke()
    ctx.set_source_rgba(*mixc(col, WHITE, 0.45)[:3], 0.8 * a); ctx.new_path(); ctx.arc(w * 0.24, 0, h * 0.28, 0, 6.283); ctx.fill()
    font(ctx, w * 0.26, "Black"); rtext(ctx, sym, -w * 0.18, h * 0.16, A_(mixc(col, INK, 0.6), a), align="center")
    ctx.restore()


# ------------------------------------------------------------------ the conductor's punch
def punch_path(ctx, cx, cy, r):
    """the shape the punch cuts: a rounded diamond"""
    ctx.new_path()
    pts = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    k = 0.18
    for i in range(4):
        x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % 4]
        sx, sy = mix(x0, x1, k), mix(y0, y1, k); ex, ey = mix(x0, x1, 1 - k), mix(y0, y1, 1 - k)
        if i == 0: ctx.move_to(cx + sx * r, cy + sy * r)
        else: ctx.line_to(cx + sx * r, cy + sy * r)
        ctx.line_to(cx + ex * r, cy + ey * r)
        x2, y2 = pts[(i + 2) % 4]
        ctx.curve_to(cx + x1 * r, cy + y1 * r, cx + x1 * r, cy + y1 * r, cx + mix(x1, x2, k) * r, cy + mix(y1, y2, k) * r)
    ctx.close_path()

def ticket_punch(ctx, x, y, s, close=0.0, a=1.0, rot=0.0):
    """a conductor's punch: jaw tip at (x, y), handles trailing down-right"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    op = mix(0.32, 0.04, clamp(close))
    for side in (-1, 1):
        ang = side * op
        ctx.save(); ctx.rotate(ang)
        g = cairo.LinearGradient(0, -0.1 * s, 0, 0.1 * s)
        g.add_color_stop_rgba(0, *hexc("D5DCE7")[:3], a); g.add_color_stop_rgba(1, *hexc("7D889B")[:3], a)
        ctx.set_source(g)
        ctx.new_path(); ctx.move_to(-0.05 * s, side * 0.02 * s); ctx.line_to(0.5 * s, side * 0.06 * s); ctx.line_to(0.55 * s, side * 0.12 * s); ctx.line_to(-0.02 * s, side * 0.1 * s); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*hexc("B8362E")[:3], a)
        rrect(ctx, 0.55 * s, side * 0.05 * s - 0.05 * s, 0.9 * s, 0.1 * s, 0.05 * s); ctx.fill()
        ctx.restore()
    ctx.set_source_rgba(*hexc("5B667A")[:3], a); ctx.new_path(); ctx.arc(0.5 * s, 0, 0.06 * s, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("E9EEF5")[:3], a); ctx.new_path(); ctx.arc(0.5 * s, 0, 0.025 * s, 0, 6.283); ctx.fill()
    ctx.restore()

def punch_cover(ctx, old, new, p):
    """the conductor's punch closes on the old scene, clips a diamond hole, and the hole grows to show the new scene"""
    cx, cy = W / 2, H / 2
    hole = clamp((p - 0.3) / 0.7)
    r = 0 if hole <= 0 else mix(34, 1500, eio(hole) ** 1.3)
    ctx.set_source(old); ctx.paint()
    if p < 0.3:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.25 * p / 0.3); ctx.paint()
    if r > 0:
        ctx.save(); punch_path(ctx, cx, cy, r); ctx.clip(); background(ctx, 0); ctx.set_source(new); ctx.paint(); ctx.restore()
        # the cardboard rim of the hole
        ctx.set_source_rgba(*CARDE[:3], 0.95 * (1 - hole) ** 0.5); ctx.set_line_width(10 + 14 * (1 - hole)); punch_path(ctx, cx, cy, r); ctx.stroke()
        ctx.set_source_rgba(*AMBER[:3], 0.8 * (1 - hole)); ctx.set_line_width(3); punch_path(ctx, cx, cy, r + 16); ctx.stroke()
        # the chad falls away
        q = clamp((p - 0.3) / 0.5)
        if q < 1:
            ctx.save(); ctx.translate(cx + 140 * q, cy + 900 * q * q); ctx.rotate(4 * q)
            punch_path(ctx, 0, 0, 34); ctx.set_source_rgba(*CARD[:3], 1 - q); ctx.fill(); ctx.restore()
    # the punch comes in, clicks shut, and leaves
    if p < 0.62:
        if p < 0.26: u = eo3(p / 0.26); px, py = mix(W + 300, cx - 20, u), mix(H + 300, cy - 4, u)
        else:
            u = clamp((p - 0.36) / 0.26); px, py = mix(cx - 20, W + 500, eio(u)), mix(cy - 4, -300, eio(u))
        cl = clamp((p - 0.22) / 0.08) * (1 - clamp((p - 0.36) / 0.08))
        ticket_punch(ctx, px, py, 520, cl, 1.0, rot=0.6)
    if 0.28 < p < 0.38:
        glow(ctx, cx, cy, 220, AMBER2, 0.6 * math.sin(math.pi * (p - 0.28) / 0.1))


# ------------------------------------------------------------------ the rip transition
_RIP = None
def _rip_pts():
    global _RIP
    if _RIP is None:
        r = random.Random(21); pts = []
        n = 40
        for k in range(n + 1):
            y = -40 + k / n * (H + 80); x = W * 0.56 + (y - H / 2) * 0.08 + r.uniform(-14, 14)
            pts.append((x, y))
        _RIP = pts
    return _RIP

def rip_cover(ctx, old, new, p):
    """the old scene tears along a perforated line like a ticket stub; the right part flies off, the left slides away"""
    pts = _rip_pts()
    background(ctx, 0); ctx.set_source(new); ctx.paint()
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.5 * (1 - clamp(p * 1.6 - 0.4))); ctx.paint()
    def half(side):
        ctx.new_path()
        if side < 0: ctx.move_to(-400, -400)
        else: ctx.move_to(W + 400, -400)
        for x, y in pts: ctx.line_to(x, y)
        ctx.line_to(-400 if side < 0 else W + 400, H + 400); ctx.close_path()
    perf = clamp(p / 0.22)
    tr = clamp((p - 0.2) / 0.55); tl = clamp((p - 0.38) / 0.55)
    for side, q in ((-1, tl), (1, tr)):
        if q >= 1: continue
        e = eio(q) if side < 0 else q * q
        ctx.save()
        if side > 0:
            ctx.translate(W * 0.56, 0); ctx.rotate(0.55 * e); ctx.translate(-W * 0.56, 0); ctx.translate(1300 * e, -500 * e)
        else:
            ctx.translate(W * 0.0, H); ctx.rotate(-0.18 * e); ctx.translate(0, -H); ctx.translate(-1300 * e, 120 * e)
        ctx.set_source_rgba(0, 0, 0, 0.35); half(side); ctx.save(); ctx.translate(10 * side, 16); ctx.restore(); ctx.fill()
        half(side); ctx.save(); ctx.clip(); ctx.set_source(old); ctx.paint(); ctx.restore()
        ctx.new_path()
        for k, (x, y) in enumerate(pts):
            (ctx.move_to if k == 0 else ctx.line_to)(x + 3 * side, y)
        ctx.set_source_rgba(*CARDE[:3], 0.95 if p > 0.2 else 0); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    if p < 0.26:
        ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - clamp((p - 0.2) / 0.06)))
        for k, (x, y) in enumerate(pts):
            if k % 2 == 0 and k / len(pts) < perf: ctx.new_path(); ctx.arc(x, y, 6, 0, 6.283); ctx.fill()


# ------------------------------------------------------------------ small things
def person_s(ctx, x, base, s, col, a=1.0, bag=False):
    """a simple commuter figure, height ~ 2 s"""
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); ctx.arc(x, base - 1.78 * s, 0.24 * s, 0, 6.283); ctx.fill()
    rrect(ctx, x - 0.3 * s, base - 1.48 * s, 0.6 * s, 0.84 * s, 0.14 * s); ctx.fill()
    ctx.rectangle(x - 0.26 * s, base - 0.7 * s, 0.22 * s, 0.7 * s); ctx.rectangle(x + 0.04 * s, base - 0.7 * s, 0.22 * s, 0.7 * s); ctx.fill()
    if bag:
        ctx.set_source_rgba(*mixc(col, INK, 0.4)[:3], a); rrect(ctx, x + 0.22 * s, base - 1.4 * s, 0.24 * s, 0.5 * s, 0.06 * s); ctx.fill()

def cloud_puff(ctx, x, y, s, a=1.0, col=hexc("6B7280")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    for dx, dy, rr in ((0, 0, 0.5), (0.45, -0.15, 0.4), (-0.42, -0.08, 0.36), (0.1, -0.38, 0.38)):
        ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, rr * s, 0, 6.283); ctx.fill()
