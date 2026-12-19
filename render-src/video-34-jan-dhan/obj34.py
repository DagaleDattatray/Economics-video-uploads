# objects new in video 34 (Jan Dhan): village houses with and without a front door, nameplates,
# glowing money envelopes, coins, cobwebs and dust on unused doors, a bank agent with a handheld
# device, a debit card, an insurance shield, people and door grids, and the hinge transition
# (a single front door swings open on its hinge onto the next scene).
import math, random, cairo
from common import *
from fx import rtext, rw, inr

WOOD = hexc("8A5A35"); WOOD2 = hexc("6B4226"); WOOD3 = hexc("A9744A")
BRASS = hexc("E8B04B"); PLATE = hexc("F3E7C9")
WALLS = (hexc("D8C3A0"), hexc("9FB7C9"), hexc("C98F6B"), hexc("E3D3B0"), hexc("A9C3A8"))
ROOFS = (hexc("A4553A"), hexc("8E4A33"), hexc("B5633F"))
GAPC = hexc("070B14")
DUSTC = hexc("8D8A84")
WOMC = hexc("F08CA8")

def SCs(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

def _rnd(seed): return random.Random(seed)

# ---------- small parts ----------
def coin(ctx, x, y, r, a=1.0, rot=0.0, col=AMBER):
    """a plain gold coin with a rupee mark (no denomination); rot squashes it as it spins"""
    if a <= 0: return
    sx = max(0.08, abs(math.cos(rot)))
    ctx.save(); ctx.translate(x, y); SCs(ctx, sx, 1)
    ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a); ctx.new_path(); ctx.arc(0, 2, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.set_line_width(max(1, r * 0.12)); ctx.new_path(); ctx.arc(0, 0, r * 0.78, 0, 6.283); ctx.stroke()
    if r > 9 and sx > 0.4:
        font(ctx, r * 1.05, "Black"); rtext(ctx, "₹", -r * 0.33, r * 0.38, A_(mixc(col, INK, 0.55), a))
    ctx.restore()

def money_env(ctx, cx, cy, s, a=1.0, rot=0.0, glow_a=1.0, label=None, t=0.0, name=None):
    """a glowing envelope of government money"""
    if a <= 0: return
    if glow_a > 0: glow(ctx, cx, cy, s * 1.1, AMBER, 0.35 * glow_a * a * (0.85 + 0.15 * math.sin(t * 5)))
    w, h = s, 0.64 * s
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); rrect(ctx, -w / 2 + 4, -h / 2 + 6, w, h, s * 0.05); ctx.fill()
    ctx.set_source_rgba(*hexc("FFF4D8")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, s * 0.05); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.14 * a); ctx.set_line_width(max(1, s * 0.02))
    ctx.new_path(); ctx.move_to(-w / 2, h / 2); ctx.line_to(0, h * 0.02); ctx.line_to(w / 2, h / 2); ctx.stroke()
    ctx.move_to(-w / 2, -h / 2); ctx.line_to(0, h * 0.08); ctx.line_to(w / 2, -h / 2); ctx.close_path()
    ctx.set_source_rgba(*hexc("F1DDAE")[:3], a); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.new_path(); ctx.arc(0, h * 0.06, s * 0.13, 0, 6.283); ctx.fill()
    font(ctx, s * 0.17, "Black"); rtext(ctx, "₹", -s * 0.055, h * 0.06 + s * 0.065, A_(INK, a))
    if name:
        font(ctx, max(9, s * 0.1), "Bold"); text(ctx, name, 0, h * 0.4, A_(INK, 0.8 * a), align="center")
    ctx.restore()
    if label:
        font(ctx, max(14, s * 0.2), "Black"); w2 = rw(ctx, label) + s * 0.3
        ctx.set_source_rgba(*AMBER[:3], 0.92 * a); rrect(ctx, cx - w2 / 2, cy + h * 0.62, w2, s * 0.32, s * 0.16); ctx.fill()
        rtext(ctx, label, cx, cy + h * 0.62 + s * 0.235, A_(INK, a), align="center")

def nameplate(ctx, cx, cy, w, a=1.0, name="", dust=0.0, col=PLATE):
    if a <= 0: return
    h = w * 0.34
    c = mixc(col, DUSTC, 0.6 * dust)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, cx - w / 2 + 2, cy - h / 2 + 4, w, h, h * 0.18); ctx.fill()
    ctx.set_source_rgba(*mixc(BRASS, DUSTC, 0.6 * dust)[:3], a); rrect(ctx, cx - w / 2, cy - h / 2, w, h, h * 0.18); ctx.fill()
    ctx.set_source_rgba(*c[:3], a); rrect(ctx, cx - w / 2 + h * 0.12, cy - h / 2 + h * 0.12, w - h * 0.24, h * 0.76, h * 0.12); ctx.fill()
    for sx in (-1, 1):
        ctx.set_source_rgba(*mixc(BRASS, INK, 0.3)[:3], a); ctx.new_path(); ctx.arc(cx + sx * (w / 2 - h * 0.28), cy, h * 0.07, 0, 6.283); ctx.fill()
    if name:
        size = h * 0.42
        font(ctx, size, "Black")
        while size > 6 and text_w(ctx, name, size * 0.06) > w - h * 1.0:
            size *= 0.92; font(ctx, size, "Black")
        text(ctx, name, cx, cy + size * 0.36, A_(mixc(INK, DUSTC, 0.5 * dust), a), align="center", spacing=size * 0.06)
    elif w > 30:
        ctx.set_source_rgba(*mixc(INK, c, 0.55)[:3], a); rrect(ctx, cx - w * 0.28, cy - h * 0.07, w * 0.56, h * 0.14, h * 0.07); ctx.fill()

def cobweb(ctx, x, y, r, a=1.0, sx=1, sy=1, t=0.0):
    """a corner cobweb; (x, y) is the corner, sx/sy point into the opening"""
    if a <= 0 or r <= 1: return
    ctx.save(); ctx.translate(x, y); SCs(ctx, sx, sy)
    ctx.set_source_rgba(0.9, 0.92, 0.95, 0.55 * a); ctx.set_line_width(max(0.8, r * 0.012))
    n = 6; angs = [math.pi / 2 * k / (n - 1) for k in range(n)]
    sway = 0.03 * math.sin(t * 1.3)
    for an in angs:
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(r * math.cos(an + sway), r * math.sin(an + sway)); ctx.stroke()
    for k in range(1, 6):
        rr = r * k / 5.5
        ctx.new_path()
        for j, an in enumerate(angs):
            px, py = rr * math.cos(an + sway), rr * math.sin(an + sway)
            if j == 0: ctx.move_to(px, py)
            else:
                pa = angs[j - 1] + sway; mid = (an + pa) / 2 + 0.0
                ctx.curve_to(rr * 0.86 * math.cos(mid) + (px - rr * math.cos(an + sway)) * 0, rr * 0.86 * math.sin(mid), rr * 0.86 * math.cos(mid), rr * 0.86 * math.sin(mid), px, py)
        ctx.stroke()
    ctx.restore()

def dust_specks(ctx, x0, y0, w, h, amt, t=0.0, seed=4):
    if amt <= 0: return
    r = _rnd(seed)
    for k in range(int(40 * amt) + 1):
        px = x0 + r.random() * w; py = y0 + r.random() * h
        ctx.set_source_rgba(0.85, 0.83, 0.78, 0.35 * amt * r.random()); ctx.new_path(); ctx.arc(px, py, 1 + 2.5 * r.random(), 0, 6.283); ctx.fill()
    # floating motes in the light
    for k in range(int(10 * amt)):
        ph = r.random() * 6.28
        px = x0 + (r.random() * w + t * 9 * (0.5 + r.random())) % w
        py = y0 + h * (0.2 + 0.6 * (0.5 + 0.5 * math.sin(t * 0.7 + ph)))
        ctx.set_source_rgba(1, 0.95, 0.85, 0.3 * amt); ctx.new_path(); ctx.arc(px, py, 1.6, 0, 6.283); ctx.fill()

# ---------- the front door ----------
def door_panel(ctx, x, y, w, h, a=1.0, name="", dust=0.0, plate_a=1.0, t=0.0, slot=True, knob=True, lit=0.0):
    """a closed wooden village door in the rectangle (x, y, w, h)"""
    if a <= 0: return
    wc = mixc(mixc(WOOD, AMBER, 0.25 * lit), DUSTC, 0.55 * dust)
    ctx.set_source_rgba(*wc[:3], a); ctx.rectangle(x, y, w, h); ctx.fill()
    g = cairo.LinearGradient(x, 0, x + w, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.25 * a); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.04 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0.2 * a)
    ctx.set_source(g); ctx.rectangle(x, y, w, h); ctx.fill()
    ctx.set_source_rgba(*mixc(WOOD2, DUSTC, 0.5 * dust)[:3], a); ctx.set_line_width(max(1, w * 0.018))
    for k in range(1, 4):
        ctx.new_path(); ctx.move_to(x + w * k / 4, y + 2); ctx.line_to(x + w * k / 4, y + h - 2); ctx.stroke()
    # two raised panels
    ctx.set_line_width(max(1, w * 0.03))
    for (py, ph) in ((0.08, 0.36), (0.54, 0.38)):
        rrect(ctx, x + w * 0.12, y + h * py, w * 0.76, h * ph, w * 0.03); ctx.stroke()
    if slot:
        ctx.set_source_rgba(*mixc(BRASS, DUSTC, 0.6 * dust)[:3], a); rrect(ctx, x + w * 0.3, y + h * 0.5 - w * 0.05, w * 0.4, w * 0.1, w * 0.03); ctx.fill()
        ctx.set_source_rgba(*GAPC[:3], a); rrect(ctx, x + w * 0.33, y + h * 0.5 - w * 0.022, w * 0.34, w * 0.044, w * 0.02); ctx.fill()
    if knob:
        ctx.set_source_rgba(*mixc(BRASS, DUSTC, 0.6 * dust)[:3], a); ctx.new_path(); ctx.arc(x + w * 0.84, y + h * 0.56, w * 0.055, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5 * a * (1 - dust)); ctx.new_path(); ctx.arc(x + w * 0.83, y + h * 0.55, w * 0.018, 0, 6.283); ctx.fill()
    if plate_a > 0:
        nameplate(ctx, x + w / 2, y + h * 0.27, w * 0.7, a * plate_a, name, dust)
    if dust > 0:
        ctx.set_source_rgba(*DUSTC[:3], 0.25 * dust * a); ctx.rectangle(x, y, w, h); ctx.fill()
        dust_specks(ctx, x, y, w, h, dust, t, seed=int(x) % 97)

def doorway(ctx, x, y, w, h, a=1.0, door=1.0, open_=0.0, name="", dust=0.0, t=0.0, lamp=0.5, plate_a=1.0, inside=None, lit=0.0):
    """a door opening (x, y, w, h). door: 0 = empty gap, 1 = door fitted (it swings shut on its hinge).
    open_ swings a fitted door open again. inside(ctx) draws what is behind the door."""
    if a <= 0: return
    ctx.set_source_rgba(*GAPC[:3], a); ctx.rectangle(x, y, w, h); ctx.fill()
    if lamp > 0:
        g = cairo.RadialGradient(x + w * 0.6, y + h * 0.7, 2, x + w * 0.6, y + h * 0.7, h * 0.7)
        g.add_color_stop_rgba(0, *AMBER2[:3], 0.45 * lamp * a * (0.9 + 0.1 * math.sin(t * 9))); g.add_color_stop_rgba(1, *AMBER[:3], 0)
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); ctx.set_source(g); ctx.paint(); ctx.restore()
    if inside:
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); inside(ctx); ctx.restore()
    # frame
    ctx.set_source_rgba(*mixc(WOOD2, DUSTC, 0.4 * dust)[:3], a); ctx.set_line_width(max(2, w * 0.07))
    ctx.new_path(); ctx.move_to(x, y + h); ctx.line_to(x, y); ctx.line_to(x + w, y); ctx.line_to(x + w, y + h); ctx.stroke()
    sw = clamp(door) * (1 - clamp(open_))
    if sw > 0.01:
        # hinge on the left; the swing reads as a narrower, slightly taller panel
        ang = (1 - sw) * math.pi * 0.48
        pw = w * math.cos(ang); grow = 1 + 0.08 * math.sin(ang)
        ctx.save(); ctx.translate(x, y + h); SCs(ctx, 1, grow); ctx.translate(-x, -(y + h))
        door_panel(ctx, x, y, max(1, pw), h, a, name if sw > 0.85 else "", dust, plate_a * clamp((sw - 0.7) / 0.3), t, lit=lit)
        if sw < 0.98:
            ctx.set_source_rgba(0, 0, 0, 0.35 * (1 - sw) * a); ctx.rectangle(x, y, max(1, pw), h); ctx.fill()
        ctx.restore()
    if dust > 0:
        cobweb(ctx, x + w * 0.04, y + w * 0.04, w * 0.55 * dust, a * dust, 1, 1, t)
        cobweb(ctx, x + w * 0.96, y + h * 0.96, w * 0.35 * dust, a * dust * 0.8, -1, -1, t + 1)

# ---------- village house ----------
def village_house(ctx, cx, base, s, a=1.0, door=0.0, name="", wall=0, roof=0, dust=0.0, t=0.0, lamp=0.5, open_=0.0,
                  plate_a=1.0, win=True, glow_door=0.0, lit=0.0):
    """mud-plaster house with a clay tile roof, ~2.0*s wide, ~1.9*s tall; the door opening is centred"""
    if a <= 0: return
    wc = WALLS[wall % len(WALLS)] if isinstance(wall, int) else wall
    rc = ROOFS[roof % len(ROOFS)]
    hw, wh = s, 1.25 * s
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.save(); ctx.translate(cx, base + 4); SCs(ctx, 1, 0.12); ctx.new_path(); ctx.arc(0, 0, hw * 1.25, 0, 6.283); ctx.restore(); ctx.fill()
    # plinth
    ctx.set_source_rgba(*mixc(wc, INK, 0.45)[:3], a); ctx.rectangle(cx - hw * 1.04, base - s * 0.1, hw * 2.08, s * 0.1); ctx.fill()
    ctx.set_source_rgba(*wc[:3], a); ctx.rectangle(cx - hw, base - wh, hw * 2, wh - s * 0.1); ctx.fill()
    g = cairo.LinearGradient(cx - hw, 0, cx + hw, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.18 * a); g.add_color_stop_rgba(0.6, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.25 * a)
    ctx.set_source(g); ctx.rectangle(cx - hw, base - wh, hw * 2, wh); ctx.fill()
    # painted band at the bottom of the wall
    ctx.set_source_rgba(*mixc(wc, hexc("7A3B2E"), 0.55)[:3], a); ctx.rectangle(cx - hw, base - s * 0.3, hw * 2, s * 0.2); ctx.fill()
    # roof
    ctx.set_source_rgba(*rc[:3], a)
    ctx.new_path(); ctx.move_to(cx - hw * 1.18, base - wh + s * 0.04); ctx.line_to(cx - hw * 0.7, base - wh - s * 0.52)
    ctx.line_to(cx + hw * 0.7, base - wh - s * 0.52); ctx.line_to(cx + hw * 1.18, base - wh + s * 0.04); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(rc, INK, 0.35)[:3], a); ctx.set_line_width(max(1, s * 0.03))
    for k in range(1, 9):
        u = k / 9
        ctx.new_path(); ctx.move_to(cx - hw * 1.18 + u * hw * 2.36, base - wh + s * 0.04); ctx.line_to(cx - hw * 0.7 + u * hw * 1.4, base - wh - s * 0.52); ctx.stroke()
    for k in range(1, 4):
        yy = base - wh + s * 0.04 - k * s * 0.14; f = k * 0.14 / 0.56
        ctx.new_path(); ctx.move_to(cx - hw * (1.18 - 0.48 * f), yy); ctx.line_to(cx + hw * (1.18 - 0.48 * f), yy); ctx.stroke()
    ctx.set_source_rgba(*mixc(rc, INK, 0.5)[:3], a); ctx.rectangle(cx - hw * 0.72, base - wh - s * 0.56, hw * 1.44, s * 0.06); ctx.fill()
    # window
    if win:
        wx, wy, ww, whh = cx + hw * 0.5, base - wh * 0.72, s * 0.34, s * 0.3
        ctx.set_source_rgba(*GAPC[:3], a); ctx.rectangle(wx - ww / 2, wy, ww, whh); ctx.fill()
        if lamp > 0:
            ctx.set_source_rgba(*AMBER2[:3], 0.35 * lamp * a); ctx.rectangle(wx - ww / 2, wy, ww, whh); ctx.fill()
        ctx.set_source_rgba(*mixc(wc, INK, 0.6)[:3], a); ctx.set_line_width(max(1, s * 0.03))
        for k in range(1, 4):
            ctx.new_path(); ctx.move_to(wx - ww / 2 + ww * k / 4, wy); ctx.line_to(wx - ww / 2 + ww * k / 4, wy + whh); ctx.stroke()
        ctx.rectangle(wx - ww / 2, wy, ww, whh); ctx.stroke()
    # door
    dw, dh = s * 0.5, s * 0.86
    dx = cx - hw * 0.35 - dw / 2; dy = base - s * 0.1 - dh
    if glow_door > 0: glow(ctx, dx + dw / 2, dy + dh / 2, dh * 0.9, AMBER, 0.5 * glow_door * a)
    doorway(ctx, dx, dy, dw, dh, a, door, open_, name, dust, t, lamp, plate_a, lit=lit)
    # step
    ctx.set_source_rgba(*mixc(wc, INK, 0.3)[:3], a); ctx.rectangle(dx - s * 0.06, base - s * 0.1, dw + s * 0.12, s * 0.05); ctx.fill()

def door_pos(cx, base, s):
    """centre of the door opening of village_house, and its size"""
    dw, dh = s * 0.5, s * 0.86
    return cx - s * 0.35, base - s * 0.1 - dh / 2, dw, dh

def village_bg(ctx, a=1.0, t=0.0, gy=820, moon=True, stars=True, warm=0.0):
    """dusk over a village: sky, stars, low hills, palms and a dirt ground"""
    if a <= 0: return
    g = cairo.LinearGradient(0, -300, 0, gy)
    g.add_color_stop_rgba(0, *hexc("081226")[:3], a); g.add_color_stop_rgba(0.75, *mixc(hexc("1F2E52"), hexc("3A2E3E"), warm)[:3], a)
    g.add_color_stop_rgba(1, *mixc(hexc("2C3A5E"), hexc("6B4A3E"), warm)[:3], a)
    ctx.set_source(g); ctx.rectangle(-600, -600, W + 1200, gy + 600); ctx.fill()
    if stars:
        r = _rnd(7)
        for k in range(90):
            x = r.random() * (W + 800) - 400; y = r.random() * (gy - 200) - 300
            tw = 0.5 + 0.5 * math.sin(t * (1 + r.random() * 2) + k)
            ctx.set_source_rgba(1, 1, 1, (0.15 + 0.35 * r.random()) * tw * a); ctx.new_path(); ctx.arc(x, y, 0.8 + 1.4 * r.random(), 0, 6.283); ctx.fill()
    if moon:
        glow(ctx, 1560, 170, 220, hexc("DDE7FF"), 0.18 * a)
        ctx.set_source_rgba(*hexc("EEF2FF")[:3], 0.92 * a); ctx.new_path(); ctx.arc(1560, 170, 44, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("0E1A33")[:3], 0.92 * a); ctx.new_path(); ctx.arc(1580, 158, 40, 0, 6.283); ctx.fill()
    # far hills
    for k, (yy, col, amp, fr) in enumerate(((gy - 150, hexc("17233F"), 60, 0.004), (gy - 70, hexc("1B2947"), 40, 0.007))):
        ctx.new_path(); ctx.move_to(-600, gy + 10)
        for x in range(-600, W + 640, 40): ctx.line_to(x, yy - amp * (0.5 + 0.5 * math.sin(x * fr + k * 2)))
        ctx.line_to(W + 640, gy + 10); ctx.close_path(); ctx.set_source_rgba(*col[:3], a); ctx.fill()
    # palms on the horizon
    for px, ph in ((-160, 1.0), (180, 0.8), (1720, 1.1), (2060, 0.9)):
        palm_s(ctx, px, gy - 10, 170 * ph, a, t)
    g = cairo.LinearGradient(0, gy, 0, H + 300)
    g.add_color_stop_rgba(0, *hexc("3A3128")[:3], a); g.add_color_stop_rgba(1, *hexc("1B1714")[:3], a)
    ctx.set_source(g); ctx.rectangle(-600, gy, W + 1200, H - gy + 600); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.08 * a); ctx.rectangle(-600, gy, W + 1200, 2); ctx.fill()

def palm_s(ctx, x, base, h, a=1.0, t=0.0):
    col = hexc("101A2E")
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(h * 0.05); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    tx, ty = x + h * 0.12, base - h
    ctx.new_path(); ctx.move_to(x, base); ctx.curve_to(x + h * 0.02, base - h * 0.5, x + h * 0.1, base - h * 0.8, tx, ty); ctx.stroke()
    ctx.set_line_width(h * 0.035)
    for k in range(7):
        an = -math.pi + k * math.pi / 6 + 0.05 * math.sin(t * 1.2 + k)
        ex, ey = tx + h * 0.42 * math.cos(an), ty + h * 0.42 * math.sin(an) * 0.6 + h * 0.12
        ctx.new_path(); ctx.move_to(tx, ty); ctx.curve_to(tx + (ex - tx) * 0.5, ty - h * 0.12, ex, ey - h * 0.05, ex, ey); ctx.stroke()

# ---------- people ----------
def villager(ctx, x, base, s, col, a=1.0, female=False, walk=0.0, ph=0.0, carry=None, face=1):
    """pictogram person who can walk (legs swing). carry: 'bag' (agent bag), 'device', 'box'"""
    if a <= 0: return
    sw = walk * math.sin(ph) * 0.35
    ctx.save(); ctx.translate(x, base); SCs(ctx, face, 1); ctx.translate(-x, -base)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(0.2 * s)
    hip = base - 0.72 * s
    for k, sg in ((0, 1), (1, -1)):
        ang = sg * sw
        ctx.new_path(); ctx.move_to(x, hip); ctx.line_to(x + 0.72 * s * math.sin(ang), hip + 0.72 * s * math.cos(ang)); ctx.stroke()
    if female:
        ctx.new_path(); ctx.move_to(x - 0.2 * s, base - 1.5 * s); ctx.line_to(x + 0.2 * s, base - 1.5 * s)
        ctx.line_to(x + 0.42 * s, base - 0.55 * s); ctx.line_to(x - 0.42 * s, base - 0.55 * s); ctx.close_path(); ctx.fill()
    else:
        rrect(ctx, x - 0.29 * s, base - 1.52 * s, 0.58 * s, 0.86 * s, 0.12 * s); ctx.fill()
    ctx.new_path(); ctx.arc(x, base - 1.82 * s, 0.25 * s, 0, 6.283); ctx.fill()
    ctx.set_line_width(0.13 * s)
    ctx.new_path(); ctx.move_to(x - 0.32 * s, base - 1.4 * s); ctx.line_to(x - 0.36 * s - 0.25 * s * math.sin(-sw), base - 0.85 * s); ctx.stroke()
    if carry == "device":
        ctx.new_path(); ctx.move_to(x + 0.32 * s, base - 1.4 * s); ctx.line_to(x + 0.62 * s, base - 1.05 * s); ctx.stroke()
        handheld(ctx, x + 0.72 * s, base - 1.12 * s, 0.42 * s, a)
    else:
        ctx.new_path(); ctx.move_to(x + 0.32 * s, base - 1.4 * s); ctx.line_to(x + 0.36 * s + 0.25 * s * math.sin(-sw), base - 0.85 * s); ctx.stroke()
    if carry in ("bag", "device"):
        ctx.set_source_rgba(*hexc("2F6DB5")[:3], a); rrect(ctx, x - 0.52 * s, base - 1.0 * s, 0.4 * s, 0.36 * s, 0.06 * s); ctx.fill()
        ctx.set_source_rgba(*hexc("2F6DB5")[:3], a); ctx.set_line_width(0.05 * s)
        ctx.new_path(); ctx.move_to(x - 0.42 * s, base - 1.0 * s); ctx.line_to(x + 0.18 * s, base - 1.52 * s); ctx.stroke()
    ctx.restore()

def handheld(ctx, cx, cy, s, a=1.0, glow_a=0.0, big=False):
    """a bank agent's handheld device: screen, keypad, fingerprint pad"""
    if a <= 0: return
    w, h = s * 0.62, s
    if glow_a > 0: glow(ctx, cx, cy, s * 1.4, TEAL, 0.35 * glow_a * a)
    ctx.set_source_rgba(*hexc("2A3346")[:3], a); rrect(ctx, cx - w / 2, cy - h / 2, w, h, w * 0.14); ctx.fill()
    ctx.set_source_rgba(*mixc(hexc("1C4F5E"), TEAL, 0.4 + 0.4 * glow_a)[:3], a); rrect(ctx, cx - w * 0.38, cy - h * 0.42, w * 0.76, h * 0.34, w * 0.05); ctx.fill()
    if big:
        font(ctx, s * 0.13, "Black"); rtext(ctx, "₹", cx - s * 0.04, cy - h * 0.2, A_(INK, a))
        ctx.set_source_rgba(*INK[:3], 0.6 * a); rrect(ctx, cx - w * 0.28, cy - h * 0.16, w * 0.56, h * 0.03, 2); ctx.fill()
    ctx.set_source_rgba(*hexc("9AA7BD")[:3], a)
    for r_ in range(3):
        for c_ in range(3):
            ctx.new_path(); rrect(ctx, cx - w * 0.3 + c_ * w * 0.22, cy + h * 0.0 + r_ * h * 0.1, w * 0.16, h * 0.07, 2); ctx.fill()
    ctx.set_source_rgba(*TEAL[:3], (0.5 + 0.5 * glow_a) * a); ctx.new_path(); ctx.arc(cx, cy + h * 0.39, w * 0.11, 0, 6.283); ctx.fill()
    if s > 60:
        ctx.set_source_rgba(*INK[:3], 0.5 * a); ctx.set_line_width(max(1, s * 0.008))
        for k in range(3): ctx.new_path(); ctx.arc(cx, cy + h * 0.41, w * (0.03 + 0.025 * k), math.pi * 1.1, math.pi * 1.9); ctx.stroke()

def debit_card(ctx, cx, cy, w, a=1.0, rot=0.0, glow_a=0.0, col=hexc("1F5FA8")):
    if a <= 0: return
    h = w * 0.63
    if glow_a > 0: glow(ctx, cx, cy, w * 0.8, AMBER, 0.3 * glow_a * a)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 4, -h / 2 + 7, w, h, w * 0.06); ctx.fill()
    g = cairo.LinearGradient(-w / 2, -h / 2, w / 2, h / 2)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.15)[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.3)[:3], a)
    ctx.set_source(g); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.06); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.08 * a); ctx.new_path(); ctx.move_to(-w * 0.1, -h / 2); ctx.line_to(w * 0.25, -h / 2); ctx.line_to(-w * 0.05, h / 2); ctx.line_to(-w * 0.4, h / 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*BRASS[:3], a); rrect(ctx, -w * 0.38, -h * 0.16, w * 0.15, h * 0.22, w * 0.02); ctx.fill()
    ctx.set_source_rgba(*mixc(BRASS, INK, 0.3)[:3], a); ctx.set_line_width(max(1, w * 0.006))
    ctx.new_path(); ctx.move_to(-w * 0.38, -h * 0.05); ctx.line_to(-w * 0.23, -h * 0.05); ctx.move_to(-w * 0.305, -h * 0.16); ctx.line_to(-w * 0.305, h * 0.06); ctx.stroke()
    font(ctx, w * 0.11, "Black"); text(ctx, "RuPay", w * 0.4, h * 0.38, A_(WHITE, a), align="right")
    font(ctx, w * 0.055, "Bold"); text(ctx, "DEBIT", -w * 0.4, -h * 0.28, A_(AMBER2, a), spacing=w * 0.008)
    ctx.set_source_rgba(1, 1, 1, 0.55 * a)
    for k in range(4): rrect(ctx, -w * 0.4 + k * w * 0.15, h * 0.14, w * 0.12, h * 0.05, 2); ctx.fill()
    ctx.restore()

def shield(ctx, cx, cy, s, a=1.0, col=TEAL, mark=True):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy)
    def path(k):
        ctx.new_path(); ctx.move_to(0, -s * k); ctx.curve_to(s * 0.5 * k, -s * 0.85 * k, s * 0.8 * k, -s * 0.8 * k, s * 0.8 * k, -s * 0.8 * k)
        ctx.curve_to(s * 0.8 * k, s * 0.1 * k, s * 0.5 * k, s * 0.7 * k, 0, s * k)
        ctx.curve_to(-s * 0.5 * k, s * 0.7 * k, -s * 0.8 * k, s * 0.1 * k, -s * 0.8 * k, -s * 0.8 * k)
        ctx.curve_to(-s * 0.8 * k, -s * 0.8 * k, -s * 0.5 * k, -s * 0.85 * k, 0, -s * k); ctx.close_path()
    path(1.0); ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); ctx.fill()
    path(0.84); ctx.set_source_rgba(*col[:3], a); ctx.fill()
    if mark:
        ctx.set_source_rgba(*WHITE[:3], a); ctx.set_line_width(s * 0.14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.new_path(); ctx.move_to(-s * 0.32, 0); ctx.line_to(-s * 0.06, s * 0.26); ctx.line_to(s * 0.36, -s * 0.24); ctx.stroke()
    ctx.restore()

def branch(ctx, cx, base, s, a=1.0, lit=0.0):
    """a small town bank branch"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("C9D3E0")[:3], a); ctx.rectangle(cx - s, base - s * 1.2, s * 2, s * 1.2); ctx.fill()
    ctx.set_source_rgba(*hexc("2F6DB5")[:3], a); ctx.rectangle(cx - s * 1.06, base - s * 1.42, s * 2.12, s * 0.28); ctx.fill()
    font(ctx, s * 0.2, "Black"); text(ctx, "BANK", cx, base - s * 1.22, A_(WHITE, a), align="center", spacing=s * 0.04)
    ctx.set_source_rgba(*GAPC[:3], a); ctx.rectangle(cx - s * 0.22, base - s * 0.75, s * 0.44, s * 0.75); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], (0.25 + 0.4 * lit) * a); ctx.rectangle(cx - s * 0.18, base - s * 0.71, s * 0.36, s * 0.71); ctx.fill()
    for sx in (-1, 1):
        ctx.set_source_rgba(*hexc("39557F")[:3], a); ctx.rectangle(cx + sx * s * 0.62 - s * 0.2, base - s * 0.85, s * 0.4, s * 0.34); ctx.fill()

def papers(ctx, cx, base, s, n, a=1.0, t=0.0):
    """a tall pile of forms (blank lines only)"""
    if a <= 0: return
    r = _rnd(11)
    for k in range(n):
        off = (r.random() - 0.5) * s * 0.18; rot = (r.random() - 0.5) * 0.12
        ctx.save(); ctx.translate(cx + off, base - k * s * 0.1 - s * 0.05); ctx.rotate(rot)
        ctx.set_source_rgba(*mixc(hexc("F3F1EA"), hexc("D9D2C2"), k % 2)[:3], a); rrect(ctx, -s * 0.5, -s * 0.06, s, s * 0.1, 2); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.15 * a); ctx.rectangle(-s * 0.5, s * 0.03, s, 2); ctx.fill()
        ctx.restore()

def tin_box(ctx, cx, base, s, a=1.0, open_=0.0, coins_n=4):
    """cash kept at home in a tin box"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6E7B8F")[:3], a); rrect(ctx, cx - s * 0.6, base - s * 0.6, s * 1.2, s * 0.6, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*hexc("8E9BB0")[:3], a); ctx.rectangle(cx - s * 0.6, base - s * 0.36, s * 1.2, s * 0.06); ctx.fill()
    for k in range(coins_n):
        coin(ctx, cx - s * 0.3 + k * s * 0.2, base - s * 0.66 - (k % 2) * s * 0.08, s * 0.13, a * clamp(open_ * 2))
    ctx.save(); ctx.translate(cx - s * 0.6, base - s * 0.6); ctx.rotate(-0.9 * open_)
    ctx.set_source_rgba(*hexc("A3B0C4")[:3], a); rrect(ctx, 0, -s * 0.18, s * 1.2, s * 0.18, s * 0.04); ctx.fill()
    ctx.restore()

def lender(ctx, x, base, s, a=1.0, t=0.0):
    """a moneylender at a low desk with a high-interest tag"""
    if a <= 0: return
    villager(ctx, x, base, s, hexc("C7B9A8"), a)
    ctx.set_source_rgba(*hexc("5A4632")[:3], a); ctx.rectangle(x - s * 0.9, base - s * 0.75, s * 1.8, s * 0.14); ctx.fill()
    ctx.rectangle(x - s * 0.8, base - s * 0.62, s * 0.12, s * 0.62); ctx.rectangle(x + s * 0.68, base - s * 0.62, s * 0.12, s * 0.62); ctx.fill()
    for k in range(3): coin(ctx, x - s * 0.5 + k * s * 0.22, base - s * 0.86, s * 0.12, a)

# ---------- grids ----------
def mini_person(ctx, cx, cy, s, col, a=1.0):
    ctx.set_source_rgba(*col[:3], a)
    ctx.new_path(); ctx.arc(cx, cy - s * 0.32, s * 0.2, 0, 6.283); ctx.fill()
    ctx.new_path(); ctx.move_to(cx - s * 0.36, cy + s * 0.5); ctx.curve_to(cx - s * 0.36, cy - s * 0.12, cx + s * 0.36, cy - s * 0.12, cx + s * 0.36, cy + s * 0.5); ctx.close_path(); ctx.fill()

def people_grid(ctx, x, y, cell, n_hi, p, col_lo, col_hi, a=1.0, lit=1.0, cols=10, gap=8, n=100, hi_from_start=True):
    """100 small people; the first n_hi light up (lit 0..1); p pops them in"""
    if a <= 0: return
    for k in range(n):
        r, c = divmod(k, cols)
        q = clamp((p * 130 - k) / 30)
        if q <= 0: continue
        on = k < n_hi
        col = mixc(col_lo, col_hi, clamp(lit * 1.6 - (k / max(1, n_hi)) * 0.6)) if on else col_lo
        sz = cell * mix(0.3, 1.0, eo3(q))
        mini_person(ctx, x + c * (cell + gap) + cell / 2, y + r * (cell + gap) + cell / 2, sz, col, a * q)

def door_icon(ctx, cx, cy, s, col, a=1.0, dust=0.0, plate=None):
    """a small door icon (s = height)"""
    if a <= 0: return
    w = s * 0.56
    c = mixc(col, DUSTC, 0.7 * dust)
    ctx.set_source_rgba(*mixc(c, INK, 0.45)[:3], a); rrect(ctx, cx - w / 2 - s * 0.05, cy - s / 2 - s * 0.05, w + s * 0.1, s + s * 0.05, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*c[:3], a); rrect(ctx, cx - w / 2, cy - s / 2, w, s, s * 0.03); ctx.fill()
    if plate:
        ctx.set_source_rgba(*mixc(plate, DUSTC, 0.6 * dust)[:3], a); rrect(ctx, cx - w * 0.32, cy - s * 0.3, w * 0.64, s * 0.13, s * 0.03); ctx.fill()
    ctx.set_source_rgba(*mixc(BRASS, DUSTC, dust)[:3], a); ctx.new_path(); ctx.arc(cx + w * 0.3, cy + s * 0.05, s * 0.05, 0, 6.283); ctx.fill()
    if dust > 0.05:
        cobweb(ctx, cx - w / 2, cy - s / 2, w * 0.7 * dust, a * dust, 1, 1)

# ---------- the hinge transition ----------
def _panel_strips(ctx, pat, ang, n=40, f=1700.0, shade=0.0):
    """paint pattern pat as a door hinged at x=0, swung by ang (0 = shut) away from the viewer"""
    xs = []
    for k in range(n + 1):
        u = k / n; X = u * W * math.cos(ang); Z = u * W * math.sin(ang); s = f / (f + Z)
        xs.append((W / 2 + (X - W / 2) * s, s))
    for k in range(n):
        (x0, s0), (x1, s1) = xs[k], xs[k + 1]
        if x1 - x0 < 0.3: continue
        sm = (s0 + s1) / 2; top = H / 2 - H / 2 * sm; hh = H * sm
        ctx.save(); ctx.new_path(); ctx.move_to(x0 - 0.5, H / 2 - H / 2 * s0); ctx.line_to(x1 + 0.5, H / 2 - H / 2 * s1)
        ctx.line_to(x1 + 0.5, H / 2 + H / 2 * s1); ctx.line_to(x0 - 0.5, H / 2 + H / 2 * s0); ctx.close_path(); ctx.clip()
        ctx.translate(x0, H / 2); SCs(ctx, (x1 - x0) / (W / n), sm); ctx.translate(-k * W / n, -H / 2)
        ctx.set_source(pat); ctx.paint(); ctx.restore()
        if shade > 0:
            ctx.new_path(); ctx.move_to(x0 - 0.5, H / 2 - H / 2 * s0); ctx.line_to(x1 + 0.5, H / 2 - H / 2 * s1)
            ctx.line_to(x1 + 0.5, H / 2 + H / 2 * s1); ctx.line_to(x0 - 0.5, H / 2 + H / 2 * s0); ctx.close_path()
            ctx.set_source_rgba(0, 0, 0, shade * (0.25 + 0.5 * k / n)); ctx.fill()
    return xs

def _door_skin(ctx, a):
    """wood frame, hinges, knob and nameplate laid over the old frame so it reads as a front door"""
    if a <= 0: return
    ctx.set_source_rgba(*WOOD2[:3], 0.9 * a); ctx.set_line_width(46); ctx.rectangle(23, 23, W - 46, H - 46); ctx.stroke()
    ctx.set_source_rgba(*WOOD3[:3], 0.5 * a); ctx.set_line_width(6); ctx.rectangle(52, 52, W - 104, H - 104); ctx.stroke()
    for hy in (190, H - 190):
        ctx.set_source_rgba(*BRASS[:3], a); rrect(ctx, 8, hy - 50, 44, 100, 8); ctx.fill()
        ctx.set_source_rgba(*mixc(BRASS, INK, 0.4)[:3], a)
        for k in (-28, 0, 28): ctx.new_path(); ctx.arc(30, hy + k, 5, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*mixc(BRASS, INK, 0.25)[:3], a); rrect(ctx, W - 130, H / 2 - 90, 60, 180, 14); ctx.fill()
    ctx.set_source_rgba(*BRASS[:3], a); ctx.new_path(); ctx.arc(W - 100, H / 2 - 20, 26, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.new_path(); ctx.arc(W - 106, H / 2 - 27, 8, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.new_path(); ctx.arc(W - 100, H / 2 + 40, 7, 0, 6.283); ctx.fill(); ctx.rectangle(W - 103, H / 2 + 40, 6, 18); ctx.fill()

def hinge_cover(ctx, old, new, p):
    """a front door: the old scene becomes the door (frame, hinges, knob), the latch clicks, and it swings
    open on its left hinge into the house; the new scene is behind it in warm light"""
    k1 = 0.22
    if p < k1:
        ctx.set_source(old); ctx.paint()
        q = eo3(clamp(p / k1))
        ctx.set_source_rgba(*WOOD[:3], 0.16 * q); ctx.paint()
        _door_skin(ctx, q)
        # the knob turns
        if p > k1 * 0.6:
            ctx.set_source_rgba(*AMBER2[:3], 0.6 * math.sin(math.pi * clamp((p - k1 * 0.6) / (k1 * 0.4)))); ctx.new_path(); ctx.arc(W - 100, H / 2 - 20, 34, 0, 6.283); ctx.fill()
        return
    u = (p - k1) / (1 - k1)
    ang = eio(clamp(u * 1.12)) * math.radians(104)
    # behind the door: the new scene, dim at first, warm light pouring out
    ctx.set_source(new); ctx.paint()
    lightk = math.sin(math.pi * clamp(u * 1.1))
    ctx.set_source_rgba(0.02, 0.03, 0.06, 0.55 * (1 - eo3(clamp(u * 1.5)))); ctx.paint()
    g = cairo.LinearGradient(0, 0, W * 0.8, 0)
    g.add_color_stop_rgba(0, *AMBER2[:3], 0.0); g.add_color_stop_rgba(0.35, *AMBER2[:3], 0.22 * lightk); g.add_color_stop_rgba(1, *AMBER[:3], 0)
    ctx.set_source(g); ctx.set_operator(cairo.OPERATOR_ADD); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
    if ang < math.radians(100):
        sk = ctx.get_target().create_similar(cairo.CONTENT_COLOR_ALPHA, W, H)
        c2 = cairo.Context(sk); c2.set_source(old); c2.paint(); c2.set_source_rgba(*WOOD[:3], 0.16); c2.paint(); _door_skin(c2, 1.0)
        pat = cairo.SurfacePattern(sk)
        xs = _panel_strips(ctx, pat, ang, shade=0.55 * math.sin(ang))
        # the door's thick edge
        xe, se = xs[-1]
        ctx.set_source_rgba(*WOOD2[:3], 1); ctx.rectangle(xe - 2, H / 2 - H / 2 * se, 14 * math.sin(ang) + 2, H * se); ctx.fill()
        # shadow the door throws on the room
        g2 = cairo.LinearGradient(xe, 0, xe + 160, 0); g2.add_color_stop_rgba(0, 0, 0, 0, 0.35 * math.sin(ang)); g2.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g2); ctx.rectangle(xe, 0, 160, H); ctx.fill()
