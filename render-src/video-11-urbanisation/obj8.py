# objects new in video 8: dam cross-section with reservoir layers, dollar river, gold bars, calendar pages,
# plane, archive film look, flood transition edge
import math, cairo
from common import *
from fx import rtext, rw
from obj7 import SCs, figure, light_leak, paint_blur
from obj4 import field

CONC = hexc("8C97AB"); CONC2 = hexc("5E6B82"); RES = hexc("1E5C8E"); RES2 = hexc("123A66")
FCA_C = hexc("4F86C6"); GOLD_C = hexc("E8B33A"); IMF_C = hexc("3CC8B4")
EARTH = hexc("1A2740"); EARTH2 = hexc("223354")

def wave_y(x, t, amp=6.0, k=0.018, sp=2.2):
    return amp * math.sin(x * k + t * sp) + amp * 0.5 * math.sin(x * k * 2.3 - t * sp * 1.4)

# ---------- dollar droplets ----------
def dollar_drop(ctx, x, y, s, a=1.0, col=None):
    if a <= 0: return
    col = col or hexc("9FD3FF")
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(x, y - s); ctx.curve_to(x + s * 0.7, y - s * 0.1, x + s * 0.7, y + s * 0.6, x, y + s * 0.6)
    ctx.curve_to(x - s * 0.7, y + s * 0.6, x - s * 0.7, y - s * 0.1, x, y - s); ctx.fill()
    font(ctx, s * 0.9, "Black"); text(ctx, "$", x, y + s * 0.42, A_(INK, a * 0.9), align="center")

# ---------- the dam, side cross-section ----------
def hills(ctx, x0, x1, base, Hh, a=1.0):
    """two layers of distant hills and a few pines, behind a valley scene"""
    if a <= 0: return
    for col, amp, yoff, ph, fr in ((hexc("111D36"), 80, 0.72, 0.4, 0.0032), (hexc("16264A"), 55, 0.42, 2.1, 0.0047)):
        ctx.set_source_rgba(*col[:3], a); ctx.move_to(x0, base)
        for x in range(int(x0), int(x1) + 30, 24):
            y = base - Hh * yoff - amp * (0.55 + 0.45 * math.sin(x * fr + ph)) - 0.35 * amp * math.sin(x * fr * 2.7 + ph * 3)
            ctx.line_to(x, y)
        ctx.line_to(x1 + 30, base); ctx.close_path(); ctx.fill()
    for k in range(18):
        x = x0 + 120 + k * (x1 - x0 - 240) / 17 + 30 * math.sin(k * 7.1)
        y = base - Hh * 0.42 - 55 * (0.55 + 0.45 * math.sin(x * 0.0047 + 2.1)) - 0.35 * 55 * math.sin(x * 0.0047 * 2.7 + 6.3) + 8
        h = 34 + 14 * ((k * 37) % 5) / 4
        ctx.set_source_rgba(*hexc("1E3A3A")[:3], 0.9 * a)
        ctx.move_to(x, y - h); ctx.line_to(x + h * 0.32, y); ctx.line_to(x - h * 0.32, y); ctx.close_path(); ctx.fill()

def dam(ctx, cx, base, Hh, level, t, a=1.0, built=1.0, gate=0.0, inflow=0.6, layers=None, x_left=100, x_right=1820,
        fields=True, dry=0.0, gauge=None, drops=True, crack=0.0, flood=0.0):
    """Reservoir on the left of a concrete dam at cx, downstream river and fields on the right.
    level: 0..1 of Hh. layers: [(frac_of_level, col, label)] stacked from the bottom.
    gate: 0..1 sluice flow. inflow: 0..1 river into the reservoir. dry: fields turn yellow. flood: water over fields."""
    if a <= 0: return
    top = base - Hh
    hills(ctx, x_left - 400, x_right + 400, base, Hh, a)
    # ground
    ctx.set_source_rgba(*EARTH[:3], a); ctx.rectangle(x_left - 400, base, x_right - x_left + 800, 400); ctx.fill()
    # reservoir basin (left bank slope)
    bank_x = x_left + 140
    ctx.set_source_rgba(*EARTH2[:3], a)
    ctx.move_to(x_left - 400, top - 30); ctx.line_to(x_left, top - 30); ctx.line_to(bank_x, base); ctx.line_to(x_left - 400, base); ctx.close_path(); ctx.fill()
    wall_up = cx - 20
    lv = clamp(level) * built
    ys = base - lv * Hh
    def basin_clip():
        ctx.move_to(x_left + (ys - (top - 30)) / (base - (top - 30)) * 140 - 4, ys - 30)
        ctx.line_to(wall_up, ys - 30); ctx.line_to(wall_up, base); ctx.line_to(bank_x, base); ctx.close_path()
    if lv > 0.002:
        ctx.save()
        basin_clip(); ctx.clip()
        # wavy surface clip
        ctx.move_to(x_left - 10, base + 2)
        for x in range(int(x_left) - 10, int(wall_up) + 12, 12): ctx.line_to(x, ys + wave_y(x, t, 4 + 4 * inflow))
        ctx.line_to(wall_up + 12, base + 2); ctx.close_path(); ctx.clip()
        if layers:
            y = base
            for frac, col, lab in layers:
                h = frac * lv * Hh
                g = cairo.LinearGradient(0, y - h - 20, 0, y)
                g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.12)[:3], 0.95 * a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.25)[:3], 0.95 * a)
                ctx.set_source(g); ctx.rectangle(x_left - 20, y - h - (30 if frac == layers[-1][0] else 0), wall_up - x_left + 40, h + (30 if frac == layers[-1][0] else 0)); ctx.fill()
                ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.rectangle(x_left - 20, y - h - 1, wall_up - x_left + 40, 2); ctx.fill()
                y -= h
        else:
            g = cairo.LinearGradient(0, ys - 20, 0, base)
            g.add_color_stop_rgba(0, *RES[:3], 0.95 * a); g.add_color_stop_rgba(1, *RES2[:3], 0.95 * a)
            ctx.set_source(g); ctx.rectangle(x_left - 20, ys - 30, wall_up - x_left + 40, base - ys + 40); ctx.fill()
        # light streaks under the surface
        for k in range(7):
            xx = x_left + 160 + ((k * 211 + t * 30) % max(1, wall_up - x_left - 200))
            ctx.set_source_rgba(1, 1, 1, 0.07 * a); ctx.rectangle(xx, ys + 14 + (k % 3) * 18, 70, 3); ctx.fill()
        ctx.restore()
        # surface highlight
        ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(2.5)
        x0s = x_left + (ys - (top - 30)) / (base - (top - 30)) * 140
        ctx.move_to(x0s, ys + wave_y(x0s, t, 4 + 4 * inflow))
        for x in range(int(x0s), int(wall_up), 12): ctx.line_to(x, ys + wave_y(x, t, 4 + 4 * inflow))
        ctx.stroke()
    # dry lake bed cracks
    if crack > 0:
        ctx.set_source_rgba(*hexc("3A4A68")[:3], a * crack); ctx.set_line_width(2)
        for k in range(14):
            x = bank_x + 20 + k * (wall_up - bank_x - 40) / 14
            ctx.move_to(x, base - 4); ctx.line_to(x + 16, base - 14); ctx.line_to(x + 34, base - 6); ctx.stroke()
    # inflow river from the top left (a falling stream with dollar drops)
    if inflow > 0.01:
        sx = x_left + 60; w_ = 10 + 46 * inflow
        g = cairo.LinearGradient(0, top - 120, 0, ys)
        g.add_color_stop_rgba(0, *hexc("3E7CC0")[:3], 0.0); g.add_color_stop_rgba(0.3, *hexc("3E7CC0")[:3], 0.8 * a); g.add_color_stop_rgba(1, *hexc("5B9BE0")[:3], 0.8 * a)
        ctx.set_source(g)
        ctx.move_to(sx - w_ / 2, top - 160); ctx.curve_to(sx - w_ / 2 + 40, top - 40, sx - w_ / 2 + 70, ys - 60, sx + 80 - w_ / 2, ys)
        ctx.line_to(sx + 80 + w_ / 2, ys); ctx.curve_to(sx + 70 + w_ / 2, ys - 60, sx + 40 + w_ / 2, top - 40, sx + w_ / 2, top - 160); ctx.close_path(); ctx.fill()
        if drops:
            n = int(2 + inflow * 7)
            for k in range(n):
                u = ((t * 0.45 + k / n) % 1.0)
                bx = mix(sx, sx + 80, u * u); by = mix(top - 140, ys - 10, u)
                dollar_drop(ctx, bx + math.sin(k * 3.1) * w_ * 0.2, by, 14, a * min(1, inflow * 2) * (1 - P(u, 0.85, 1.0)))
        # splash rings where it meets the water
        for k in range(3):
            ph = (t * 1.4 + k / 3) % 1.0
            ctx.set_source_rgba(1, 1, 1, 0.4 * (1 - ph) * a * inflow); ctx.set_line_width(2)
            ctx.save(); ctx.translate(sx + 80, ys + 2); SCs(ctx, 1, 0.25); ctx.arc(0, 0, 10 + 60 * ph, 0, 6.283); ctx.restore(); ctx.stroke()
    # downstream river bed and flow
    rx0 = cx + 140
    ctx.set_source_rgba(*hexc("173053")[:3], a); ctx.rectangle(rx0 - 10, base - 18 - 30 * flood, x_right + 400 - rx0, 18 + 30 * flood); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a)
    for k in range(8):
        xx = rx0 + ((k * 173 + t * (60 + 260 * gate)) % (x_right + 300 - rx0)); ctx.rectangle(xx, base - 10, 40, 2); ctx.fill()
    # fields downstream
    if fields:
        fx0 = cx + 300; fw = x_right - fx0 + 200
        field(ctx, fx0, base - 120, fw, 102, t, a)
        if dry > 0:
            ctx.set_source_rgba(*hexc("C9A24A")[:3], 0.65 * dry * a); ctx.rectangle(fx0 - 4, base - 122, fw + 8, 106); ctx.fill()
    # the wall
    if built > 0:
        wh = (Hh + 40) * built
        ctx.set_source_rgba(0, 0, 0, 0.35 * a)
        ctx.move_to(cx - 20 + 18, base - wh + 10); ctx.line_to(cx + 60 + 18, base - wh + 10); ctx.line_to(cx + 160 + 18, base + 4); ctx.line_to(cx - 20 + 18, base + 4); ctx.close_path(); ctx.fill()
        g = cairo.LinearGradient(cx - 20, 0, cx + 160, 0)
        g.add_color_stop_rgba(0, *CONC[:3], a); g.add_color_stop_rgba(1, *CONC2[:3], a)
        ctx.set_source(g)
        ctx.move_to(cx - 20, base - wh); ctx.line_to(cx + 60, base - wh); ctx.line_to(cx + 160, base + 4); ctx.line_to(cx - 20, base + 4); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.set_line_width(2)
        for k in range(1, 7):
            y = base - wh * k / 7; xr = cx + 60 + (y - (base - wh)) / (wh + 4) * 100
            ctx.move_to(cx - 20, y); ctx.line_to(xr, y); ctx.stroke()
        ctx.set_source_rgba(*hexc("B7C0D0")[:3], a); ctx.rectangle(cx - 30, base - wh - 10, 100, 12); ctx.fill()
        # level gauge on the upstream face
        if gauge:
            for k, lab in gauge:
                y = base - k * Hh
                ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.rectangle(cx - 20, y - 1.5, 26, 3); ctx.fill()
                font(ctx, 18, "Bold"); text(ctx, lab, cx + 12, y + 6, A_(WHITE, 0.85 * a))
        # sluice gates near the bottom
        for j in range(2):
            gx = cx + 108 + j * 28; gy = base - 36 - j * 30
            ctx.set_source_rgba(*hexc("39465C")[:3], a); rrect(ctx, gx - 12, gy - 18, 24, 26, 4); ctx.fill()
            if gate > 0.01:
                ctx.set_source_rgba(*hexc("8FC6FF")[:3], 0.85 * a); ctx.set_line_width(8 + 10 * gate); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                L_ = 60 + 220 * gate
                ctx.move_to(gx + 10, gy - 6); ctx.curve_to(gx + L_ * 0.4, gy - 20 * gate, gx + L_ * 0.8, gy + 4, gx + L_, base - 14); ctx.stroke()
                for k in range(6):
                    ph = (t * 2.2 + k / 6 + j * 0.3) % 1.0
                    ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph) * gate * a); ctx.arc(gx + L_ + ph * 40 * math.cos(k), base - 18 - ph * 40 * abs(math.sin(k * 1.7)), 3 + 3 * ph, 0, 6.283); ctx.fill()

def river_flow(ctx, x0, x1, y, w, t, flow, a=1.0):
    """a river seen from the side (a channel) whose depth follows flow 0..1"""
    if a <= 0: return
    d = 10 + 110 * flow
    ctx.set_source_rgba(*EARTH[:3], a); ctx.rectangle(x0 - 200, y, x1 - x0 + 400, 400); ctx.fill()
    ctx.set_source_rgba(*hexc("0E1A30")[:3], a); ctx.rectangle(x0 - 200, y - 130, x1 - x0 + 400, 130); ctx.fill()
    ctx.set_source_rgba(*hexc("2E5A3A")[:3], a); ctx.rectangle(x0 - 200, y - 136, x1 - x0 + 400, 8); ctx.fill()
    g = cairo.LinearGradient(0, y - d, 0, y)
    g.add_color_stop_rgba(0, *hexc("3E7CC0")[:3], 0.95 * a); g.add_color_stop_rgba(1, *RES2[:3], 0.95 * a)
    ctx.set_source(g); ctx.move_to(x0 - 200, y)
    for x in range(int(x0) - 200, int(x1) + 220, 14): ctx.line_to(x, y - d + wave_y(x, t, 2 + 6 * flow, sp=3.5))
    ctx.line_to(x1 + 220, y); ctx.close_path(); ctx.fill()
    n = int(3 + 10 * flow)
    for k in range(n):
        u = ((t * (0.08 + 0.25 * flow) + k / n) % 1.0)
        dollar_drop(ctx, mix(x0 - 100, x1 + 100, u), y - d * 0.5 + math.sin(k * 2.3) * d * 0.2, 9 + 7 * flow, a * min(1, flow * 3))

# ---------- money objects ----------
def gold_bar(ctx, cx, cy, s, a=1.0, label=True):
    if a <= 0: return
    w, h, d = s * 1.6, s * 0.5, s * 0.35
    ctx.set_source_rgba(*hexc("B8861B")[:3], a)
    ctx.move_to(cx - w / 2, cy); ctx.line_to(cx + w / 2, cy); ctx.line_to(cx + w / 2 - d, cy - h); ctx.line_to(cx - w / 2 + d, cy - h); ctx.close_path(); ctx.fill()
    g = cairo.LinearGradient(0, cy - h, 0, cy - h - s * 0.05)
    ctx.set_source_rgba(*hexc("F7CF5A")[:3], a)
    ctx.rectangle(cx - w / 2 + d, cy - h - s * 0.06, w - 2 * d, s * 0.08); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.rectangle(cx - w / 2 + d + 6, cy - h + 4, w * 0.3, 3); ctx.fill()

def gold_stack(ctx, cx, base, s, n, a=1.0):
    k = 0; row = 0
    while k < n:
        per = max(1, 4 - row)
        for j in range(per):
            if k >= n: break
            gold_bar(ctx, cx + (j - (per - 1) / 2) * s * 1.35, base - row * s * 0.55, s, a); k += 1
        row += 1

def bond(ctx, cx, cy, w, h, a=1.0, rot=0.0, label="GOVT BOND", col=hexc("EAF0FA")):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -w / 2 + 6, -h / 2 + 8, w, h, 8); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 8); ctx.fill()
    ctx.set_source_rgba(*FCA_C[:3], a); ctx.set_line_width(3); rrect(ctx, -w / 2 + 8, -h / 2 + 8, w - 16, h - 16, 5); ctx.stroke()
    font(ctx, h * 0.17, "Black"); text(ctx, label, 0, -h * 0.12, A_(INK, a), align="center", spacing=2)
    ctx.set_source_rgba(*SLATE[:3], 0.6 * a)
    for r in range(2): rrect(ctx, -w * 0.32, h * 0.06 + r * h * 0.14, w * 0.64 - r * w * 0.2, h * 0.06, 3); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(w * 0.33, h * 0.22, h * 0.13, 0, 6.283); ctx.fill()
    ctx.restore()

def calendar_page(ctx, cx, cy, s, label, a=1.0, lit=1.0, flip=0.0):
    """a wall calendar page; flip 0..1 tears it upwards"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy - s * 0.6)
    if flip > 0: ctx.rotate(-flip * 0.6); ctx.translate(0, -flip * s * 1.6)
    a2 = a * (1 - flip)
    col = mixc(SLATE, WHITE, lit)
    ctx.set_source_rgba(*col[:3], a2); rrect(ctx, -s / 2, 0, s, s * 1.15, 8); ctx.fill()
    ctx.set_source_rgba(*mixc(SLATE, CORAL, lit)[:3], a2); rrect(ctx, -s / 2, 0, s, s * 0.3, 8); ctx.fill(); ctx.rectangle(-s / 2, s * 0.15, s, s * 0.15); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.5 * a2)
    for i in range(4):
        for j in range(3): ctx.rectangle(-s * 0.36 + i * s * 0.2, s * 0.45 + j * s * 0.2, s * 0.12, s * 0.1)
    ctx.fill()
    font(ctx, s * 0.17, "Black"); text(ctx, label, 0, s * 0.22, A_(WHITE, a2), align="center")
    ctx.restore()

def plane(ctx, cx, cy, s, a=1.0, rot=0.0, col=hexc("DCE4F0")):
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*col[:3], a)
    rrect(ctx, -s, -s * 0.12, s * 2, s * 0.24, s * 0.12); ctx.fill()
    ctx.move_to(-s * 0.1, 0); ctx.line_to(s * 0.35, -s * 0.75); ctx.line_to(s * 0.55, -s * 0.75); ctx.line_to(s * 0.35, 0); ctx.close_path(); ctx.fill()
    ctx.move_to(-s * 0.1, 0); ctx.line_to(s * 0.35, s * 0.75); ctx.line_to(s * 0.55, s * 0.75); ctx.line_to(s * 0.35, 0); ctx.close_path(); ctx.fill()
    ctx.move_to(-s * 0.85, 0); ctx.line_to(-s * 0.7, -s * 0.38); ctx.line_to(-s * 0.58, -s * 0.38); ctx.line_to(-s * 0.62, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*SLATE[:3], a)
    for k in range(6): ctx.arc(s * (0.55 - k * 0.2), -s * 0.02, s * 0.035, 0, 6.283); ctx.fill()
    ctx.restore()

def oil_drum(ctx, cx, base, s, a=1.0, col=hexc("3F6FB5")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - s * 0.4, base - s, s * 0.8, s, s * 0.08); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25 * a)
    for k in (0.3, 0.65): ctx.rectangle(cx - s * 0.4, base - s * k, s * 0.8, s * 0.05)
    ctx.fill()
    font(ctx, s * 0.22, "Black"); text(ctx, "OIL", cx, base - s * 0.42, A_(WHITE, 0.9 * a), align="center")

def handshake(ctx, cx, cy, s, p, a=1.0, c1=hexc("9FC2FF"), c2=AMBER2):
    """two hands meeting; p 0..1"""
    if a <= 0: return
    off = (1 - p) * s * 1.2
    for side, col in ((-1, c1), (1, c2)):
        ctx.save(); ctx.translate(cx + side * off, cy)
        ctx.set_source_rgba(*col[:3], a)
        rrect(ctx, side * s * 0.25 - (s * 1.1 if side > 0 else 0) + (0 if side > 0 else -s * 0.0), -s * 0.18 + side * s * 0.05, s * 1.1, s * 0.34, s * 0.12)
        ctx.fill()
        ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); rrect(ctx, side * s * 1.1 - (s * 0.5 if side > 0 else 0), -s * 0.3, s * 0.5, s * 0.6, s * 0.1); ctx.fill()
        ctx.restore()

def archive_look(ctx, a, t):
    """old-film grade: warm wash, vignette and flicker"""
    if a <= 0: return
    fl = 0.04 * math.sin(t * 37) + 0.03 * math.sin(t * 13.7)
    ctx.set_source_rgba(0.55, 0.42, 0.22, (0.16 + fl) * a); ctx.paint()
    g = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.6 * a)
    ctx.set_source(g); ctx.paint()
    # vertical scratches
    for k in range(3):
        x = (k * 613 + int(t * 24) * 97) % W
        ctx.set_source_rgba(1, 1, 1, 0.08 * a); ctx.rectangle(x, 0, 2, H); ctx.fill()

def flood_edge(p, t):
    """y of the rising water line for the flood transition"""
    return H + 60 - p * (H + 160)
