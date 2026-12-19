# objects for video 10 (informal economy): circus high wire, safety net, acrobats, shop street, worker cards
import math, cairo
from common import *
from fx import *
from obj7 import figure, SCs

TENT1 = hexc("7A2E3B"); TENT2 = hexc("E9DCC4"); VELVET = hexc("8E1E2E"); VELVET2 = hexc("5C1020")
NET_C = (hexc("F5A524"), hexc("4FB3A9"), hexc("7FA8FF"))       # contract, paid leave, social security
NET_L = ("WRITTEN CONTRACT", "PAID LEAVE", "SOCIAL SECURITY")
REG_C = hexc("7FA8FF"); SELF_C = AMBER; CAS_C = CORAL

def tent_bg(ctx, a=1.0, t=0.0, x0=-200, x1=W + 200, top=-40, base=900):
    """inside of a big top: dark stripes fanning up to the centre pole, rim lights"""
    if a <= 0: return
    cx = (x0 + x1) / 2; n = 14
    for k in range(n):
        u0 = k / n; u1 = (k + 1) / n
        ctx.move_to(cx, top)
        ctx.line_to(mix(x0, x1, u0), base); ctx.line_to(mix(x0, x1, u1), base); ctx.close_path()
        col = TENT1 if k % 2 == 0 else hexc("2B2A3F")
        ctx.set_source_rgba(*col[:3], 0.34 * a); ctx.fill()
    g = cairo.LinearGradient(0, top, 0, base)
    g.add_color_stop_rgba(0, 0.03, 0.05, 0.1, 0.1 * a); g.add_color_stop_rgba(1, 0.03, 0.05, 0.1, 0.75 * a)
    ctx.set_source(g); ctx.rectangle(x0, top, x1 - x0, base - top + 400); ctx.fill()
    # bulbs along a rim
    for k in range(26):
        bx = mix(x0 + 80, x1 - 80, k / 25); by = top + 210 + 60 * math.sin(k / 25 * math.pi)
        on = 0.55 + 0.45 * math.sin(t * 4 + k * 1.3)
        ctx.set_source_rgba(*AMBER2[:3], 0.25 * a * on); ctx.arc(bx, by, 14, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 0.92, 0.7, 0.9 * a * on); ctx.arc(bx, by, 5, 0, 6.283); ctx.fill()

def spotlight(ctx, x_top, y_top, x_bot, y_bot, w, a=1.0, col=(1, 0.95, 0.8)):
    if a <= 0: return
    g = cairo.LinearGradient(x_top, y_top, x_bot, y_bot)
    g.add_color_stop_rgba(0, *col, 0.0); g.add_color_stop_rgba(0.3, *col, 0.10 * a); g.add_color_stop_rgba(1, *col, 0.16 * a)
    ctx.move_to(x_top - 20, y_top); ctx.line_to(x_top + 20, y_top); ctx.line_to(x_bot + w / 2, y_bot); ctx.line_to(x_bot - w / 2, y_bot); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(x_bot, y_bot); ctx.scale(1, 0.18)
    rg = cairo.RadialGradient(0, 0, 0, 0, 0, w / 2 + 40); rg.add_color_stop_rgba(0, *col, 0.22 * a); rg.add_color_stop_rgba(1, *col, 0)
    ctx.set_source(rg); ctx.arc(0, 0, w / 2 + 40, 0, 6.283); ctx.fill(); ctx.restore()

def wire_y(x, x0, x1, y, sag=10.0):
    u = clamp((x - x0) / max(1, x1 - x0)); return y + sag * math.sin(math.pi * u)

def platform(ctx, x, y, floor, a=1.0, side=1):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); ctx.rectangle(x - 7, y, 14, floor - y); ctx.fill()
    for k in range(int((floor - y) / 60)):
        yy = y + 30 + k * 60
        ctx.set_source_rgba(*hexc("6E7C96")[:3], a); ctx.set_line_width(3)
        ctx.move_to(x - 7, yy); ctx.line_to(x - 22, yy + 30); ctx.stroke()
    ctx.set_source_rgba(*hexc("C9D1DE")[:3], a); rrect(ctx, x - (90 if side < 0 else 10), y - 10, 100, 16, 5); ctx.fill()

def wire(ctx, x0, x1, y, a=1.0, sag=10.0, t=0.0, twang=0.0):
    if a <= 0: return
    ctx.set_source_rgba(0.85, 0.88, 0.95, 0.9 * a); ctx.set_line_width(4)
    ctx.move_to(x0, y)
    for k in range(1, 41):
        x = mix(x0, x1, k / 40)
        ctx.line_to(x, wire_y(x, x0, x1, y, sag) + twang * 14 * math.sin(math.pi * k / 40) * math.sin(t * 40))
    ctx.stroke()

def acrobat(ctx, x, foot_y, s, col, a=1.0, t=0.0, wob=0.0, pole=True, fall=0.0, prop=None):
    """balancing figure on the wire; wob tilts the pole; fall 0..1 tumbles (rotation)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, foot_y)
    tilt = 0.12 * math.sin(t * 2.4 + x * 0.01) * (0.4 + wob) + fall * 2.4
    ctx.rotate(tilt * (0.5 if fall <= 0 else 1)); ctx.translate(-x, -foot_y)
    if pole:
        ang = 0.1 * math.sin(t * 2.4 + x * 0.01) * (1 + wob * 2)
        ctx.save(); ctx.translate(x, foot_y - 1.2 * s); ctx.rotate(ang)
        ctx.set_source_rgba(*hexc("D9C7A3")[:3], a); ctx.set_line_width(0.07 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-1.6 * s, 0.18 * s); ctx.curve_to(-0.6 * s, -0.02 * s, 0.6 * s, -0.02 * s, 1.6 * s, 0.18 * s); ctx.stroke()
        ctx.restore()
    figure(ctx, x, foot_y, s, col, a, prop=prop)
    ctx.restore()

def net(ctx, x0, x1, y, depth, a=1.0, strands=(1.0, 1.0, 1.0), holes=0.0, bounce=0.0, t=0.0, labels=False, mesh=1.0):
    """a safety net hung between x0 and x1 at height y. Three coloured bands (contract, leave, social security) appear by strands.
    holes: 0..1 tears in the net. bounce: dip amplitude."""
    if a <= 0: return
    def ny(x, v):        # v 0 top rim .. 1 bottom of the belly
        u = clamp((x - x0) / (x1 - x0))
        belly = math.sin(math.pi * u)
        return y + v * depth * belly * (1 + 0.5 * bounce) + v * 0.0
    # posts
    for px in (x0, x1):
        ctx.set_source_rgba(*hexc("6E7C96")[:3], a); ctx.rectangle(px - 5, y - 8, 10, 260); ctx.fill()
    # mesh
    if mesh > 0:
        ctx.set_line_width(1.6)
        for k in range(0, 31):
            x = mix(x0, x1, k / 30)
            if holes > 0 and (k * 37 % 11) / 11 < holes * 0.8 and 3 < k < 27: continue
            ctx.set_source_rgba(0.85, 0.9, 1.0, 0.35 * a * mesh); ctx.move_to(x, ny(x, 0))
            ctx.line_to(x, ny(x, 1)); ctx.stroke()
        for j in range(0, 7):
            v = j / 6
            ctx.set_source_rgba(0.85, 0.9, 1.0, 0.35 * a * mesh)
            first = True; gap = False
            for k in range(0, 61):
                x = mix(x0, x1, k / 60); yy = ny(x, v)
                cut = holes > 0 and ((k * 13 + j * 7) % 17) / 17 < holes * 0.7 and 6 < k < 54
                if cut: gap = True; continue
                if first or gap: ctx.move_to(x, yy); first = False; gap = False
                else: ctx.line_to(x, yy)
            ctx.stroke()
    # three bands
    for i in range(3):
        sp = strands[i]
        if sp <= 0: continue
        v = (i + 1) / 4
        ctx.set_source_rgba(*NET_C[i][:3], a * min(1, sp * 1.5)); ctx.set_line_width(9)
        xe = mix(x0, x1, eio(clamp(sp)))
        ctx.move_to(x0, ny(x0, v))
        for k in range(1, 61):
            x = mix(x0, x1, k / 60)
            if x > xe: break
            ctx.line_to(x, ny(x, v))
        ctx.stroke()
        if labels and sp > 0.6:
            xm = mix(x0, x1, 0.5 + (i - 1) * 0.0)
            font(ctx, 24, "Black"); tw = rw(ctx, NET_L[i]) + 34
            yy = ny(xm, v)
            ctx.set_source_rgba(0.03, 0.05, 0.1, 0.85 * a * clamp(sp * 2 - 1)); rrect(ctx, xm - tw / 2, yy - 22, tw, 44, 22); ctx.fill()
            rtext(ctx, NET_L[i], xm, yy + 9, A_(NET_C[i], a * clamp(sp * 2 - 1)), align="center")

def doc_icon(ctx, cx, cy, s, a=1.0, col=WHITE, sign=True):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - 0.4 * s, cy - 0.5 * s, 0.8 * s, s, 0.06 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("7D8AA3")[:3], a)
    for k in range(4): rrect(ctx, cx - 0.28 * s, cy - 0.34 * s + k * 0.15 * s, (0.56 - 0.1 * (k % 2)) * s, 0.05 * s, 0.02 * s); ctx.fill()
    if sign:
        ctx.set_source_rgba(*hexc("2F5FB8")[:3], a); ctx.set_line_width(0.04 * s); ctx.move_to(cx - 0.25 * s, cy + 0.32 * s)
        ctx.curve_to(cx - 0.12 * s, cy + 0.18 * s, cx - 0.02 * s, cy + 0.42 * s, cx + 0.1 * s, cy + 0.28 * s)
        ctx.curve_to(cx + 0.16 * s, cy + 0.22 * s, cx + 0.2 * s, cy + 0.34 * s, cx + 0.28 * s, cy + 0.3 * s); ctx.stroke()

def bed_icon(ctx, cx, cy, s, a=1.0, col=WHITE):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    rrect(ctx, cx - 0.6 * s, cy, 1.2 * s, 0.22 * s, 0.05 * s); ctx.fill()
    ctx.rectangle(cx - 0.6 * s, cy - 0.32 * s, 0.08 * s, 0.7 * s); ctx.fill()
    ctx.rectangle(cx + 0.52 * s, cy + 0.1 * s, 0.08 * s, 0.28 * s); ctx.fill()
    ctx.arc(cx - 0.34 * s, cy - 0.12 * s, 0.14 * s, 0, 6.283); ctx.fill()
    rrect(ctx, cx - 0.18 * s, cy - 0.2 * s, 0.68 * s, 0.2 * s, 0.08 * s); ctx.fill()

def shield_icon(ctx, cx, cy, s, a=1.0, col=WHITE, plus=True):
    if a <= 0: return
    ctx.move_to(cx, cy - 0.55 * s); ctx.line_to(cx + 0.45 * s, cy - 0.38 * s); ctx.curve_to(cx + 0.45 * s, cy + 0.1 * s, cx + 0.25 * s, cy + 0.4 * s, cx, cy + 0.55 * s)
    ctx.curve_to(cx - 0.25 * s, cy + 0.4 * s, cx - 0.45 * s, cy + 0.1 * s, cx - 0.45 * s, cy - 0.38 * s); ctx.close_path()
    ctx.set_source_rgba(*col[:3], a); ctx.fill()
    if plus:
        ctx.set_source_rgba(*NAVY0[:3], a); ctx.rectangle(cx - 0.07 * s, cy - 0.25 * s, 0.14 * s, 0.5 * s); ctx.fill(); ctx.rectangle(cx - 0.25 * s, cy - 0.07 * s, 0.5 * s, 0.14 * s); ctx.fill()

def cal_icon(ctx, cx, cy, s, a=1.0, col=WHITE):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - 0.5 * s, cy - 0.42 * s, s, 0.86 * s, 0.08 * s); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, cx - 0.5 * s, cy - 0.42 * s, s, 0.22 * s, 0.08 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("7D8AA3")[:3], a)
    for r in range(3):
        for c in range(4): ctx.rectangle(cx - 0.38 * s + c * 0.2 * s, cy - 0.1 * s + r * 0.16 * s, 0.12 * s, 0.1 * s); ctx.fill()

def shopfront(ctx, cx, base, w, h, col, a=1.0, awn=None, lit=0.6, kind=0):
    """a small street shop with an awning"""
    if a <= 0: return
    awn = awn or (CORAL, TENT2)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 4); ctx.fill()
    ctx.set_source_rgba(1, 0.86, 0.55, 0.35 * lit * a); ctx.rectangle(cx - w * 0.36, base - h * 0.62, w * 0.72, h * 0.62); ctx.fill()
    n = 5; ww = w * 1.1 / n
    for k in range(n):
        ctx.set_source_rgba(*awn[k % 2][:3], a)
        x = cx - w * 0.55 + k * ww
        ctx.move_to(x, base - h - 2); ctx.line_to(x + ww, base - h - 2); ctx.line_to(x + ww, base - h + h * 0.2)
        ctx.arc(x + ww / 2, base - h + h * 0.2, ww / 2, 0, math.pi); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("3A2A20")[:3], a)
    if kind % 3 == 0:     # counter with goods
        for k in range(3): ctx.set_source_rgba(*[AMBER2, GREEN, CORAL][k][:3], a); ctx.arc(cx - w * 0.2 + k * w * 0.2, base - h * 0.28, w * 0.07, 0, 6.283); ctx.fill()
    elif kind % 3 == 1:   # shelves
        ctx.set_source_rgba(*hexc("6B4E2E")[:3], a)
        for k in range(2): ctx.rectangle(cx - w * 0.3, base - h * (0.3 + 0.2 * k), w * 0.6, 3); ctx.fill()
    else:                 # a hanging shirt
        ctx.set_source_rgba(*BLUE[:3], a); ctx.rectangle(cx - w * 0.1, base - h * 0.52, w * 0.2, h * 0.26); ctx.fill()

def street(ctx, x0, x1, base, n, t, t0, a=1.0, per=0.04, h=90, w=None, rows=1, gapy=150, seed=3):
    """n shops popping in along a street (or several rows)"""
    w = w or (x1 - x0) / (n / rows) - 8
    cols = (hexc("2E4268"), hexc("3A3D63"), hexc("2F4B5A"), hexc("4A3A55"))
    awns = ((CORAL, TENT2), (AMBER, TENT2), (TEAL, TENT2), (BLUE, TENT2))
    per_row = int(math.ceil(n / rows))
    for k in range(n):
        r = k // per_row; c = k % per_row
        q = P(t, t0 + k * per, t0 + k * per + 0.3, eback)
        if q <= 0: continue
        cx = x0 + (c + 0.5) * (x1 - x0) / per_row; b = base + r * gapy
        hh = h * (0.85 + 0.3 * ((k * seed * 7) % 10) / 10)
        ctx.save(); ctx.translate(cx, b); SCs(ctx, 1, clamp(q, 0, 1.1)); ctx.translate(-cx, -b)
        shopfront(ctx, cx, b, w, hh, cols[(k * seed) % 4], a, awns[(k * 5 + seed) % 4], kind=k)
        ctx.restore()

def eshram_card(ctx, cx, cy, s, a=1.0, rot=0.0, glow_=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    if glow_ > 0: glow(ctx, 0, 0, 1.2 * s, AMBER, 0.25 * glow_)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -0.95 * s + 8, -0.6 * s + 12, 1.9 * s, 1.2 * s, 0.08 * s); ctx.fill()
    g = cairo.LinearGradient(-s, -0.6 * s, s, 0.6 * s); g.add_color_stop_rgba(0, *hexc("F2F5FA")[:3], a); g.add_color_stop_rgba(1, *hexc("DCE4F0")[:3], a)
    ctx.set_source(g); rrect(ctx, -0.95 * s, -0.6 * s, 1.9 * s, 1.2 * s, 0.08 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("2F5FB8")[:3], a); rrect(ctx, -0.95 * s, -0.6 * s, 1.9 * s, 0.3 * s, 0.08 * s); ctx.fill(); ctx.rectangle(-0.95 * s, -0.4 * s, 1.9 * s, 0.1 * s); ctx.fill()
    font(ctx, int(0.15 * s), "Black"); text(ctx, "e-SHRAM", -0.8 * s, -0.4 * s, A_(WHITE, a), spacing=3)
    font(ctx, int(0.08 * s), "Bold"); text(ctx, "UNORGANISED WORKER CARD", 0.8 * s, -0.42 * s, A_(WHITE, 0.85 * a), align="right")
    ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); rrect(ctx, -0.8 * s, -0.15 * s, 0.5 * s, 0.62 * s, 0.05 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("5C6B86")[:3], a); ctx.arc(-0.55 * s, 0.03 * s, 0.11 * s, 0, 6.283); ctx.fill()
    ctx.arc(-0.55 * s, 0.3 * s, 0.18 * s, math.pi, 0); ctx.fill()
    for k in range(4):
        ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); rrect(ctx, -0.15 * s, -0.1 * s + k * 0.13 * s, (0.9 - 0.15 * (k % 2)) * s, 0.06 * s, 0.03 * s); ctx.fill()
    font(ctx, int(0.1 * s), "Black"); text(ctx, "UAN  XXXX XXXX XXXX", -0.15 * s, 0.48 * s, A_(INK, a))
    ctx.restore()

def money_bag(ctx, cx, cy, s, a=1.0, label="%", col=hexc("6B5A3A")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(cx - 0.18 * s, cy - 0.55 * s); ctx.line_to(cx + 0.18 * s, cy - 0.55 * s); ctx.line_to(cx + 0.1 * s, cy - 0.38 * s)
    ctx.curve_to(cx + 0.6 * s, cy - 0.2 * s, cx + 0.6 * s, cy + 0.5 * s, cx, cy + 0.5 * s)
    ctx.curve_to(cx - 0.6 * s, cy + 0.5 * s, cx - 0.6 * s, cy - 0.2 * s, cx - 0.1 * s, cy - 0.38 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(0.05 * s); ctx.move_to(cx - 0.16 * s, cy - 0.4 * s); ctx.line_to(cx + 0.16 * s, cy - 0.4 * s); ctx.stroke()
    font(ctx, int(0.42 * s), "Black"); rtext(ctx, label, cx, cy + 0.26 * s, A_(AMBER2, a), align="center")

def bank(ctx, cx, base, s, a=1.0, open_=0.0, label="BANK"):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("C9D1DE")[:3], a)
    ctx.move_to(cx - 1.1 * s, base - 1.5 * s); ctx.line_to(cx, base - 2.0 * s); ctx.line_to(cx + 1.1 * s, base - 1.5 * s); ctx.close_path(); ctx.fill()
    ctx.rectangle(cx - 1.0 * s, base - 1.5 * s, 2.0 * s, 0.14 * s); ctx.fill()
    for k in range(4):
        x = cx - 0.82 * s + k * 0.55 * s
        ctx.rectangle(x - 0.08 * s, base - 1.34 * s, 0.16 * s, 1.14 * s); ctx.fill()
    ctx.rectangle(cx - 1.1 * s, base - 0.2 * s, 2.2 * s, 0.2 * s); ctx.fill()
    font(ctx, int(0.22 * s), "Black"); text(ctx, label, cx, base - 1.56 * s, A_(INK, a), align="center", spacing=4)
    ctx.set_source_rgba(*hexc("2E4268")[:3], a); ctx.rectangle(cx - 0.22 * s, base - 0.86 * s, 0.44 * s * (1 - 0.8 * open_), 0.66 * s); ctx.fill()

def ledger(ctx, cx, cy, s, a=1.0, empty=False, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*hexc("2F6B4F")[:3], a); rrect(ctx, -0.55 * s, -0.4 * s, 1.1 * s, 0.8 * s, 0.05 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("F4EEDF")[:3], a); rrect(ctx, -0.5 * s, -0.36 * s, 0.48 * s, 0.72 * s, 0.03 * s); ctx.fill(); rrect(ctx, 0.02 * s, -0.36 * s, 0.48 * s, 0.72 * s, 0.03 * s); ctx.fill()
    if not empty:
        ctx.set_source_rgba(*hexc("7D8AA3")[:3], a)
        for side in (-1, 1):
            for k in range(6): ctx.rectangle(side * 0.26 * s - 0.18 * s, -0.26 * s + k * 0.1 * s, 0.36 * s, 0.025 * s); ctx.fill()
    ctx.restore()

def rupee_note(ctx, cx, cy, s, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*hexc("8FBF8A")[:3], a); rrect(ctx, -0.6 * s, -0.3 * s, 1.2 * s, 0.6 * s, 0.05 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("5E8F5A")[:3], a); ctx.set_line_width(0.03 * s); rrect(ctx, -0.52 * s, -0.22 * s, 1.04 * s, 0.44 * s, 0.04 * s); ctx.stroke()
    ctx.arc(0, 0, 0.14 * s, 0, 6.283); ctx.stroke()
    ctx.restore()

def phone_qr(ctx, cx, cy, s, a=1.0, t=0.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("1C2233")[:3], a); rrect(ctx, cx - 0.35 * s, cy - 0.65 * s, 0.7 * s, 1.3 * s, 0.1 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("EAF0FA")[:3], a); rrect(ctx, cx - 0.3 * s, cy - 0.56 * s, 0.6 * s, 1.08 * s, 0.05 * s); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a)
    for r in range(7):
        for c in range(7):
            if (r * 5 + c * 3 + r * c) % 3 == 0 or (r < 2 and c < 2) or (r < 2 and c > 4) or (r > 4 and c < 2):
                ctx.rectangle(cx - 0.21 * s + c * 0.06 * s, cy - 0.3 * s + r * 0.06 * s, 0.055 * s, 0.055 * s); ctx.fill()
    ctx.set_source_rgba(*GREEN[:3], a); rrect(ctx, cx - 0.2 * s, cy + 0.2 * s, 0.4 * s, 0.12 * s, 0.06 * s); ctx.fill()

def curtain_path(ctx, p, side):
    """one curtain half covering fraction p of its half of the screen"""
    w = W / 2 * p
    if side < 0: ctx.rectangle(0, 0, w, H)
    else: ctx.rectangle(W - w, 0, w, H)

def curtains(ctx, p, t=0.0):
    """velvet circus curtains closing to p (0 open .. 1 closed), with folds and a gold fringe"""
    if p <= 0: return
    for side in (-1, 1):
        w = W / 2 * p + 4
        x0 = 0 if side < 0 else W - w
        g = cairo.LinearGradient(x0, 0, x0 + w, 0)
        n = 9
        for k in range(n + 1):
            u = k / n
            c = VELVET if k % 2 == 0 else VELVET2
            g.add_color_stop_rgba(u, *c[:3], 1)
        ctx.set_source(g); ctx.rectangle(x0, 0, w, H); ctx.fill()
        ex = w if side < 0 else W - w
        ctx.set_source_rgba(*AMBER[:3], 0.9); ctx.rectangle(ex - 6, 0, 12, H); ctx.fill()
    ctx.set_source_rgba(*VELVET2[:3], 1); ctx.rectangle(0, 0, W, 70); ctx.fill()
    for k in range(40):
        ctx.set_source_rgba(*AMBER2[:3], 0.9); ctx.arc(24 + k * 48, 70, 10, 0, math.pi); ctx.fill()
