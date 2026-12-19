"""video 37: phones made in India, told as a jigsaw puzzle of a smartphone"""
import math, random, cairo
from common import *
from fx import *

WOOD = hexc("6B4A2E"); WOOD2 = hexc("8A6440"); FELT = hexc("1F3A35")
CASE = hexc("3E5C8F"); CHIPC = hexc("F5A524"); SCREEN = hexc("5B8DEF"); CAMC = hexc("D8DEE9")
HARD = hexc("F0656A")    # outline for hard pieces made abroad
HOME = hexc("7BD389")    # pieces made in India


def tab_edge(ctx, x0, y0, x1, y1, sgn, k=0.2):
    """edge from (x0,y0) to (x1,y1) with a knob in the middle; sgn +1 out (to the left of travel), -1 in, 0 flat"""
    if sgn == 0:
        ctx.line_to(x1, y1); return
    dx, dy = x1 - x0, y1 - y0; L_ = math.hypot(dx, dy); ux, uy = dx / L_, dy / L_
    nx, ny = uy * sgn, -ux * sgn          # outward normal
    def pt(u, v): return x0 + ux * u * L_ + nx * v * L_, y0 + uy * u * L_ + ny * v * L_
    ctx.line_to(*pt(0.38, 0))
    ctx.curve_to(*pt(0.42, 0.02), *pt(0.36, 0.12), *pt(0.40, 0.17))
    ctx.curve_to(*pt(0.44, 0.24), *pt(0.56, 0.24), *pt(0.60, 0.17))
    ctx.curve_to(*pt(0.64, 0.12), *pt(0.58, 0.02), *pt(0.62, 0))
    ctx.line_to(x1, y1)


class Grid:
    """tab signs for a cols x rows jigsaw"""
    def __init__(self, cols, rows, seed=7):
        r = random.Random(seed); self.c, self.r = cols, rows
        self.h = [[r.choice((-1, 1)) for _ in range(cols)] for _ in range(rows + 1)]   # horizontal edges
        self.v = [[r.choice((-1, 1)) for _ in range(cols + 1)] for _ in range(rows)]   # vertical edges

    def path(self, ctx, i, j, x, y, s):
        """piece at column i, row j, top-left (x,y), cell size s (traced clockwise, knobs point out)"""
        top = 0 if j == 0 else self.h[j][i]
        bot = 0 if j == self.r - 1 else -self.h[j + 1][i]
        lef = 0 if i == 0 else -self.v[j][i]
        rig = 0 if i == self.c - 1 else self.v[j][i + 1]
        ctx.new_path(); ctx.move_to(x, y)
        tab_edge(ctx, x, y, x + s, y, top)            # top: left of travel is up = outward
        tab_edge(ctx, x + s, y, x + s, y + s, rig)
        tab_edge(ctx, x + s, y + s, x, y + s, bot)
        tab_edge(ctx, x, y + s, x, y, lef)
        ctx.close_path()


def phone_pic(ctx, x, y, w, h, a=1.0, t=0.0, lit=1.0):
    """the picture on the puzzle: a smartphone seen from the front with its parts showing"""
    ctx.save()
    g = cairo.LinearGradient(x, y, x + w, y + h)
    g.add_color_stop_rgba(0, *hexc("1A2B4C")[:3], a); g.add_color_stop_rgba(1, *hexc("0E1830")[:3], a)
    ctx.set_source(g); ctx.rectangle(x, y, w, h); ctx.fill()
    # case
    px, py, pw, ph = x + w * 0.16, y + h * 0.06, w * 0.68, h * 0.88
    ctx.set_source_rgba(*CASE[:3], a); rrect(ctx, px, py, pw, ph, pw * 0.14); ctx.fill()
    # screen
    sx, sy, sw, sh = px + pw * 0.07, py + ph * 0.05, pw * 0.86, ph * 0.56
    sg = cairo.LinearGradient(sx, sy, sx + sw, sy + sh)
    sg.add_color_stop_rgba(0, *SCREEN[:3], a * (0.6 + 0.4 * lit)); sg.add_color_stop_rgba(1, *TEAL[:3], a * 0.6)
    ctx.set_source(sg); rrect(ctx, sx, sy, sw, sh, pw * 0.08); ctx.fill()
    for k in range(3):   # app tiles
        for r in range(2):
            ctx.set_source_rgba(1, 1, 1, 0.16 * a); rrect(ctx, sx + sw * (0.12 + k * 0.28), sy + sh * (0.14 + r * 0.24), sw * 0.18, sw * 0.18, 8); ctx.fill()
    # camera
    ctx.set_source_rgba(*hexc("0B1426")[:3], a); ctx.arc(px + pw * 0.5, py + ph * 0.025 + 4, pw * 0.035, 0, 6.283); ctx.fill()
    # chip and board below the screen (drawn as if the back is cut away)
    by = sy + sh + ph * 0.04
    ctx.set_source_rgba(*hexc("1E5A4C")[:3], a); rrect(ctx, sx, by, sw, ph * 0.3, 10); ctx.fill()
    ctx.set_source_rgba(*CHIPC[:3], a); rrect(ctx, sx + sw * 0.08, by + ph * 0.05, sw * 0.34, ph * 0.17, 6); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); font(ctx, max(8, int(sw * 0.09)), "Black"); text(ctx, "CHIP", sx + sw * 0.25, by + ph * 0.155, A_(INK, a), align="center")
    for k in range(5):
        ctx.set_source_rgba(*CHIPC[:3], 0.6 * a); ctx.rectangle(sx + sw * 0.08 + k * sw * 0.07, by + ph * 0.035, sw * 0.03, ph * 0.012); ctx.fill()
    ctx.set_source_rgba(*TEAL[:3], a); rrect(ctx, sx + sw * 0.5, by + ph * 0.04, sw * 0.42, ph * 0.21, 8); ctx.fill()
    font(ctx, max(8, int(sw * 0.075)), "Black"); text(ctx, "BATTERY", sx + sw * 0.71, by + ph * 0.165, A_(INK, a), align="center")
    # camera module on the board
    ctx.set_source_rgba(*CAMC[:3], a); ctx.arc(sx + sw * 0.12, sy + sh * 0.88, sw * 0.07, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.arc(sx + sw * 0.12, sy + sh * 0.88, sw * 0.035, 0, 6.283); ctx.fill()
    ctx.restore()


# which pieces of a 4 x 6 puzzle are "hard" (chips, screen, camera) vs simple (case)
PZ_C, PZ_R = 4, 6
def piece_kind(i, j):
    if j in (1, 2) and i in (1, 2): return "screen"
    if j == 4 and i == 1: return "chip"
    if j == 3 and i == 0: return "camera"
    if j == 4 and i == 2: return "battery"
    return "case"
HARD_KINDS = ("screen", "chip", "camera")
PZ = Grid(PZ_C, PZ_R, 37)


def puzzle(ctx, cx, cy, s, t, place, a=1.0, outline=None, pic_lit=1.0, lift=None, shadow=True):
    """jigsaw of the phone picture; place(i,j) -> (p, dx, dy, rot) placement progress (p<=0 hidden)"""
    W_ = PZ_C * s; H_ = PZ_R * s; x0 = cx - W_ / 2; y0 = cy - H_ / 2
    for j in range(PZ_R):
        for i in range(PZ_C):
            p, dx, dy, rot = place(i, j)
            if p <= 0: continue
            px, py = x0 + i * s, y0 + j * s
            ctx.save()
            ctx.translate(px + s / 2 + dx, py + s / 2 + dy); ctx.rotate(rot); ctx.translate(-(px + s / 2), -(py + s / 2))
            if shadow:
                ctx.save(); ctx.translate(6, 9); PZ.path(ctx, i, j, px, py, s); ctx.set_source_rgba(0, 0, 0, 0.35 * a * clamp(p)); ctx.fill(); ctx.restore()
            PZ.path(ctx, i, j, px, py, s); ctx.save(); ctx.clip()
            phone_pic(ctx, x0 - s * 0.3, y0 - s * 0.3, W_ + s * 0.6, H_ + s * 0.6, a * clamp(p), t, pic_lit)
            # wood grain edge light
            ctx.restore()
            PZ.path(ctx, i, j, px, py, s)
            oc = outline(i, j) if outline else None
            if oc:
                ctx.set_source_rgba(*oc[0][:3], a * clamp(p) * oc[1]); ctx.set_line_width(5); ctx.stroke_preserve()
            ctx.set_source_rgba(1, 1, 1, 0.22 * a * clamp(p)); ctx.set_line_width(1.6); ctx.stroke()
            ctx.restore()
    return x0, y0, W_, H_


def table_top(ctx, a=1.0, y=760):
    """a wooden table seen from slightly above, with a green felt mat"""
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("0A1224")[:3], a); g.add_color_stop_rgba(1, *hexc("101C35")[:3], a)
    ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    lamp = cairo.RadialGradient(W / 2, 380, 40, W / 2, 500, 900)
    lamp.add_color_stop_rgba(0, *AMBER2[:3], 0.16 * a); lamp.add_color_stop_rgba(1, *AMBER2[:3], 0)
    ctx.set_source(lamp); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    wg = cairo.LinearGradient(0, 120, 0, H + 200)
    wg.add_color_stop_rgba(0, *WOOD[:3], a * 0.9); wg.add_color_stop_rgba(1, *mixc(WOOD, INK, 0.5)[:3], a)
    ctx.set_source(wg); ctx.move_to(-300, 160); ctx.line_to(W + 300, 160); ctx.line_to(W + 500, H + 300); ctx.line_to(-500, H + 300); ctx.close_path(); ctx.fill()
    rnd = random.Random(5)
    for k in range(26):
        yy = 170 + k * 38 + rnd.random() * 12
        ctx.set_source_rgba(*WOOD2[:3], 0.18 * a); ctx.set_line_width(2 + rnd.random() * 2); ctx.new_path()
        ctx.move_to(-300, yy)
        for x in range(-300, W + 320, 60): ctx.line_to(x, yy + 5 * math.sin(x * 0.006 + k))
        ctx.stroke()
    ctx.set_source_rgba(*FELT[:3], a * 0.92); rrect(ctx, 260, 210, W - 520, 760, 28); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.07 * a); ctx.set_line_width(3); rrect(ctx, 276, 226, W - 552, 728, 22); ctx.stroke()


def puzzle_box(ctx, x, y, w, h, a=1.0, rot=0.0, label="SMARTPHONE", sub="1000 PIECES", flag_code=None, lid=0.0, t=0.0):
    """the box with the picture of a phone on its lid"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(0, 0, 0, 0.4 * a); rrect(ctx, -w / 2 + 10, -h / 2 + 14, w, h, 14); ctx.fill()
    ctx.set_source_rgba(*hexc("1C2C4D")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 14); ctx.fill()
    ctx.save(); rrect(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h * 0.7, 8); ctx.clip()
    phone_pic(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h * 0.7, a, t)
    ctx.restore()
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, -w / 2 + 12, -h / 2 + 12 + h * 0.72, w - 24, h * 0.24, 8); ctx.fill()
    font(ctx, int(h * 0.09), "Black"); text(ctx, label, 0, h / 2 - h * 0.13, A_(INK, a), align="center", spacing=3)
    font(ctx, int(h * 0.05), "Bold"); text(ctx, sub, 0, h / 2 - h * 0.05, A_(INK, 0.8 * a), align="center", spacing=2)
    if flag_code: flag_circle(ctx, flag_code, w / 2 - 30, -h / 2 + 30, 22, a)
    ctx.restore()


def mini_piece(ctx, x, y, s, col, a=1.0, rot=0.0, edges=(1, -1, 1, -1), lab=None, lw=0):
    """a single loose jigsaw piece with a flat colour"""
    if a <= 0 or s < 1: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); ctx.move_to(-s / 2, -s / 2)
    tab_edge(ctx, -s / 2, -s / 2, s / 2, -s / 2, edges[0]); tab_edge(ctx, s / 2, -s / 2, s / 2, s / 2, edges[1])
    tab_edge(ctx, s / 2, s / 2, -s / 2, s / 2, edges[2]); tab_edge(ctx, -s / 2, s / 2, -s / 2, -s / 2, edges[3]); ctx.close_path()
    ctx.save(); ctx.translate(5, 8); ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.fill(); ctx.restore()
    ctx.move_to(-s / 2, -s / 2)
    tab_edge(ctx, -s / 2, -s / 2, s / 2, -s / 2, edges[0]); tab_edge(ctx, s / 2, -s / 2, s / 2, s / 2, edges[1])
    tab_edge(ctx, s / 2, s / 2, -s / 2, s / 2, edges[2]); tab_edge(ctx, -s / 2, s / 2, -s / 2, -s / 2, edges[3]); ctx.close_path()
    g = cairo.LinearGradient(-s / 2, -s / 2, s / 2, s / 2)
    g.add_color_stop_rgba(0, *mixc(col, WHITE, 0.25)[:3], a); g.add_color_stop_rgba(1, *col[:3], a)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ctx.set_line_width(2); ctx.stroke()
    if lab:
        font(ctx, max(12, int(s * 0.2)), "Black"); text(ctx, lab, 0, s * 0.08, A_(INK, a), align="center")
    ctx.restore()


def part_icon(ctx, kind, x, y, s, a=1.0):
    """little drawings of phone parts"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    if kind == "chip":
        ctx.set_source_rgba(*CHIPC[:3], a); rrect(ctx, -s * 0.5, -s * 0.5, s, s, s * 0.12); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); rrect(ctx, -s * 0.28, -s * 0.28, s * 0.56, s * 0.56, s * 0.06); ctx.fill()
        ctx.set_source_rgba(*CHIPC[:3], a)
        for k in range(4):
            for sd in (-1, 1):
                ctx.rectangle(-s * 0.36 + k * s * 0.22, sd * s * 0.62 - s * 0.06, s * 0.1, s * 0.12); ctx.fill()
                ctx.rectangle(sd * s * 0.62 - s * 0.06, -s * 0.36 + k * s * 0.22, s * 0.12, s * 0.1); ctx.fill()
    elif kind == "screen":
        ctx.set_source_rgba(*SCREEN[:3], a); rrect(ctx, -s * 0.36, -s * 0.6, s * 0.72, s * 1.2, s * 0.1); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.move_to(-s * 0.2, -s * 0.5); ctx.line_to(s * 0.05, -s * 0.5); ctx.line_to(-s * 0.3, s * 0.1); ctx.line_to(-s * 0.3, -s * 0.3); ctx.close_path(); ctx.fill()
    elif kind == "camera":
        ctx.set_source_rgba(*CAMC[:3], a); rrect(ctx, -s * 0.5, -s * 0.5, s, s, s * 0.22); ctx.fill()
        for dx, dy in ((-0.2, -0.2), (0.2, -0.2), (-0.2, 0.2)):
            ctx.set_source_rgba(*INK[:3], a); ctx.arc(dx * s, dy * s, s * 0.15, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(*BLUE[:3], 0.7 * a); ctx.arc(dx * s, dy * s, s * 0.07, 0, 6.283); ctx.fill()
    elif kind == "case":
        ctx.set_source_rgba(*CASE[:3], a); rrect(ctx, -s * 0.36, -s * 0.6, s * 0.72, s * 1.2, s * 0.16); ctx.fill()
        ctx.set_source_rgba(*mixc(CASE, INK, 0.4)[:3], a); rrect(ctx, -s * 0.28, -s * 0.5, s * 0.2, s * 0.3, s * 0.06); ctx.fill()
    elif kind == "charger":
        ctx.set_source_rgba(*WHITE[:3], a); rrect(ctx, -s * 0.35, -s * 0.3, s * 0.7, s * 0.6, s * 0.1); ctx.fill()
        ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); ctx.rectangle(-s * 0.2, -s * 0.55, s * 0.1, s * 0.25); ctx.rectangle(s * 0.1, -s * 0.55, s * 0.1, s * 0.25); ctx.fill()
        ctx.set_source_rgba(*WHITE[:3], a); ctx.set_line_width(s * 0.08); ctx.move_to(0, s * 0.3); ctx.curve_to(0, s * 0.7, s * 0.5, s * 0.5, s * 0.6, s * 0.8); ctx.stroke()
    elif kind == "battery":
        ctx.set_source_rgba(*TEAL[:3], a); rrect(ctx, -s * 0.3, -s * 0.55, s * 0.6, s * 1.1, s * 0.08); ctx.fill()
        ctx.set_source_rgba(*INK[:3], a); ctx.move_to(s * 0.05, -s * 0.3); ctx.line_to(-s * 0.12, s * 0.05); ctx.line_to(s * 0.02, s * 0.05); ctx.line_to(-s * 0.05, s * 0.3); ctx.line_to(s * 0.14, -s * 0.05); ctx.line_to(0, -s * 0.05); ctx.close_path(); ctx.fill()
    ctx.restore()


def phone_box(ctx, x, y, w, h, a=1.0, col=None, made="in"):
    """a small retail phone box (isometric-ish), with a flag dot"""
    if a <= 0: return
    col = col or hexc("2B4270")
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(*mixc(col, WHITE, 0.2)[:3], a); ctx.move_to(-w / 2, -h / 2); ctx.line_to(-w / 2 + w * 0.15, -h / 2 - h * 0.18); ctx.line_to(w / 2 + w * 0.15, -h / 2 - h * 0.18); ctx.line_to(w / 2, -h / 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.4)[:3], a); ctx.move_to(w / 2, -h / 2); ctx.line_to(w / 2 + w * 0.15, -h / 2 - h * 0.18); ctx.line_to(w / 2 + w * 0.15, h / 2 - h * 0.18); ctx.line_to(w / 2, h / 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.7 * a); ctx.set_line_width(max(1.5, w * 0.03)); rrect(ctx, -w * 0.16, -h * 0.34, w * 0.32, h * 0.68, w * 0.06); ctx.stroke()
    ctx.restore()


def bonus_envelope(ctx, x, y, s, a=1.0, open_=0.0, fat=0.0, label="BONUS"):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y)
    w, h = 220 * s, 140 * s
    if fat > 0:   # notes peeking out
        for k in range(int(1 + fat * 4)):
            ctx.set_source_rgba(*mixc(GREEN, WHITE, 0.2)[:3], a); ctx.save(); ctx.rotate(-0.08 + k * 0.05)
            rrect(ctx, -w * 0.38, -h / 2 - h * 0.35 * open_ - k * 6 * s, w * 0.76, h * 0.6, 6 * s); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(*hexc("E9DFC8")[:3], a); rrect(ctx, -w / 2, -h / 2, w, h, 8 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("CFC1A0")[:3], a); ctx.move_to(-w / 2, -h / 2); ctx.line_to(0, -h / 2 + h * mix(0.55, -0.6, open_)); ctx.line_to(w / 2, -h / 2); ctx.close_path(); ctx.fill()
    font(ctx, int(26 * s), "Black"); text(ctx, label, 0, h * 0.32, A_(INK, a), align="center", spacing=3)
    ctx.restore()


def sales_counter(ctx, x, y, s, n, a=1.0, t=0.0):
    """a shop counter with n phone boxes on it and a salesman behind it"""
    if a <= 0: return
    from obj7 import figure
    figure(ctx, x, y - 10 * s, 70 * s, hexc("C7D2E6"), a, bob=4 * s * abs(math.sin(t * 2)))
    ctx.set_source_rgba(*hexc("2C3F63")[:3], a); rrect(ctx, x - 230 * s, y - 120 * s, 460 * s, 130 * s, 10 * s); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.rectangle(x - 230 * s, y - 120 * s, 460 * s, 10 * s); ctx.fill()
    for k in range(min(n, 8)):
        phone_box(ctx, x - 175 * s + k * 50 * s, y - 150 * s, 36 * s, 56 * s, a)


def clean_room(ctx, x, y, s, a=1.0, t=0.0):
    """a chip plant: a long hall with glass walls, people in white suits, yellow light"""
    if a <= 0: return
    from obj7 import figure
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*hexc("D9C66A")[:3], 0.10 * a); ctx.rectangle(-420, -280, 840, 300); ctx.fill()
    ctx.set_source_rgba(*hexc("D9C66A")[:3], 0.55 * a); ctx.set_line_width(4); ctx.rectangle(-420, -280, 840, 300); ctx.stroke()
    for k in range(7):
        ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.rectangle(-420 + k * 120, -280, 3, 300); ctx.fill()
    for k in range(4):   # machines
        ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); rrect(ctx, -360 + k * 200, -150, 120, 150, 10); ctx.fill()
        ctx.set_source_rgba(*hexc("3CC8B4")[:3], 0.7 * a * (0.6 + 0.4 * math.sin(t * 4 + k))); ctx.rectangle(-340 + k * 200, -130, 80, 14); ctx.fill()
    for k in range(3):   # people in white suits
        figure(ctx, -260 + k * 220 + 30 * math.sin(t * 0.7 + k), 20, 46, WHITE, a)
        ctx.set_source_rgba(*BLUE[:3], a); rrect(ctx, -260 + k * 220 + 30 * math.sin(t * 0.7 + k) - 9, 20 - 92, 18, 8, 3); ctx.fill()
    ctx.restore()


def jigsaw_saw(ctx, x, y, s, a=1.0, t=0.0, on=1.0):
    """a small hand jigsaw (power tool) cutting downward at x,y"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    jit = on * 1.5 * math.sin(t * 90)
    ctx.set_source_rgba(*hexc("C9D1DE")[:3], a); ctx.rectangle(-4, 0 + jit, 8, 60); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, -70, -80, 150, 80, 18); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); rrect(ctx, -40, -120, 90, 50, 20); ctx.fill()
    ctx.set_source_rgba(*hexc("9AA7BD")[:3], a); ctx.rectangle(-80, -6, 170, 10); ctx.fill()
    if on > 0:
        rnd = random.Random(int(t * 30))
        for k in range(10):
            ctx.set_source_rgba(*hexc("E9DFC8")[:3], 0.8 * a * on); ctx.arc(rnd.uniform(-30, 30), 60 + rnd.uniform(-10, 30), rnd.uniform(2, 5), 0, 6.283); ctx.fill()
    ctx.restore()


def puzzle_cover(ctx, old, new, p, bg):
    """transition: the old frame breaks into jigsaw pieces that drop away and tumble, showing the new scene"""
    cols, rows = 8, 5; s = W / cols; sy = H / rows
    G = Grid(cols, rows, 3)
    bg(ctx); ctx.set_source(new); ctx.paint()
    if p >= 1: return
    for j in range(rows):
        for i in range(cols):
            d = ((i * 7 + j * 13) % 17) / 17.0 * 0.5 + (rows - 1 - j) * 0.03
            q = clamp((p - d) / 0.45)
            if q >= 1: continue
            fall = q * q * (H + 400); rot = q * (0.8 if (i + j) % 2 else -0.7); dx = (i - cols / 2) * 30 * q
            lift = math.sin(math.pi * clamp(q * 3)) * 18
            cx_, cy_ = i * s + s / 2, j * sy + sy / 2
            ctx.save(); ctx.translate(cx_ + dx, cy_ + fall - lift); ctx.rotate(rot); ctx.translate(-cx_, -cy_)
            ctx.save(); ctx.scale(1, sy / s); G.path(ctx, i, j, i * s, j * s, s); ctx.restore()
            ctx.clip(); ctx.set_source(old); ctx.paint()
            ctx.restore()
            ctx.save(); ctx.translate(cx_ + dx, cy_ + fall - lift); ctx.rotate(rot); ctx.translate(-cx_, -cy_)
            ctx.scale(1, sy / s); G.path(ctx, i, j, i * s, j * s, s); ctx.restore()
            ctx.set_source_rgba(*AMBER2[:3], 0.55 * (1 - q) if q > 0 else 0.35 * clamp(p * 6)); ctx.set_line_width(2.5); ctx.stroke()
