# Video 11 objects: the UN grid map, a highway village that grows into a town, town halls, signboards, a network of people.
import math, cairo, random
from common import *
from fx import *
from obj7 import figure, SCs
from obj10 import shopfront

CITY_C = AMBER; TOWN_C = TEAL; RURAL_C = hexc("4E9A5E"); FIELD_C = hexc("3E7D4A"); FIELD2 = hexc("5C9A4E")
ROAD_C = hexc("2A3346"); BOARD_C = hexc("1F7A4D")

# ---------------------------------------------------------- grid map (illustration of the UN 1 km square method)
GCOLS, GROWS = 24, 13
_BLOBS = [(6.0, 5.0, 2.3, 9500), (18.0, 8.5, 1.7, 6800), (12.5, 2.2, 0.9, 1900), (3.0, 10.5, 0.8, 1500),
          (21.5, 2.5, 0.8, 1700), (13.0, 10.8, 0.9, 1600), (9.5, 8.6, 0.7, 1300), (16.0, 4.6, 0.7, 1200)]
def density(i, j):
    d = 110 + 70 * math.sin(i * 1.7 + j * 0.9) ** 2
    for bx, by, s, amp in _BLOBS:
        d += amp * math.exp(-((i - bx) ** 2 + (j - by) ** 2) / (2 * s * s))
    return d
def klass(d):
    return 2 if d >= 1500 else (1 if d >= 300 else 0)
KCOL = (RURAL_C, TOWN_C, CITY_C)
def grid_map(ctx, x0, y0, cell, t, p_cells, p_nums, p_class, a=1.0, only=None, pulse=None):
    """p_cells: squares appear; p_nums: people counts appear; p_class: squares take their colour.
    only: set of classes to keep lit (others dim). pulse: class to glow."""
    if a <= 0: return
    n = GCOLS * GROWS
    for j in range(GROWS):
        for i in range(GCOLS):
            k = i + j * GCOLS
            q = clamp((p_cells * (n + 60) - (i + j * 1.6) * 4.0) / 60)
            if q <= 0: continue
            d = density(i, j); kc = klass(d)
            x = x0 + i * cell; y = y0 + j * cell
            qc = clamp((p_class * (n + 80) - (i * 1.3 + j * 2.2) * 5) / 80)
            base = mixc(hexc("1A2640"), hexc("22324F"), min(1, d / 3000))
            col = mixc(base, KCOL[kc], qc * (0.85 if kc else 0.75))
            dim = 1.0 if (only is None or kc in only) else 0.25
            s = (cell - 4) * eback(q)
            ctx.set_source_rgba(*col[:3], a * dim); rrect(ctx, x + cell / 2 - s / 2, y + cell / 2 - s / 2, s, s, 4); ctx.fill()
            if pulse is not None and kc == pulse:
                glow(ctx, x + cell / 2, y + cell / 2, cell * 0.8, KCOL[kc], 0.08 * a)
            qn = clamp((p_nums * (n + 60) - (i + j * GCOLS) * 0.9) / 30)
            if qn > 0 and p_nums < 1.5:
                v = int(round(d, -1 if d < 1000 else -2))
                font(ctx, 15 if v < 10000 else 13, "Bold")
                text(ctx, f"{v:,}", x + cell / 2, y + cell / 2 + 6, A_(WHITE if qc < 0.5 else INK, a * qn * dim * 0.9), align="center")
    ctx.set_source_rgba(*MUTED[:3], 0.35 * a * clamp(p_cells)); ctx.set_line_width(2)
    ctx.rectangle(x0 - 4, y0 - 4, GCOLS * cell + 8, GROWS * cell + 8); ctx.stroke()

def grid_counts():
    c = [0, 0, 0]
    for j in range(GROWS):
        for i in range(GCOLS): c[klass(density(i, j))] += 1
    return c

# ---------------------------------------------------------- buildings
def town_hall(ctx, cx, base, s, a=1.0, label="MUNICIPALITY", col=hexc("E8E1D3"), dome=True):
    """a municipal building with columns and a dome"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("B9B1A1")[:3], a); ctx.rectangle(cx - 1.25 * s, base - 0.14 * s, 2.5 * s, 0.14 * s); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(cx - 1.1 * s, base - 1.1 * s, 2.2 * s, 0.96 * s); ctx.fill()
    ctx.move_to(cx - 1.25 * s, base - 1.1 * s); ctx.line_to(cx, base - 1.55 * s); ctx.line_to(cx + 1.25 * s, base - 1.1 * s); ctx.close_path(); ctx.fill()
    if dome:
        ctx.arc(cx, base - 1.55 * s, 0.32 * s, math.pi, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(*hexc("8C7A5B")[:3], a); ctx.set_line_width(3); ctx.move_to(cx, base - 1.87 * s); ctx.line_to(cx, base - 2.2 * s); ctx.stroke()
        ctx.set_source_rgba(*AMBER[:3], a); ctx.move_to(cx, base - 2.2 * s); ctx.line_to(cx + 0.28 * s, base - 2.12 * s); ctx.line_to(cx, base - 2.04 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("C9C0AE")[:3], a)
    for k in range(6):
        x = cx - 0.95 * s + k * 0.38 * s; ctx.rectangle(x, base - 1.02 * s, 0.12 * s, 0.86 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("6B5A42")[:3], a); rrect(ctx, cx - 0.18 * s, base - 0.6 * s, 0.36 * s, 0.46 * s, 4); ctx.fill()
    if label:
        font(ctx, int(0.2 * s), "Black"); text(ctx, label, cx, base - 1.2 * s, A_(INK, a), align="center", spacing=2)

def panchayat(ctx, cx, base, s, a=1.0, label="GRAM PANCHAYAT"):
    """a small one-storey village council office"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("E9D9B8")[:3], a); ctx.rectangle(cx - 0.9 * s, base - 0.8 * s, 1.8 * s, 0.8 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("B5523B")[:3], a)
    ctx.move_to(cx - 1.05 * s, base - 0.8 * s); ctx.line_to(cx + 1.05 * s, base - 0.8 * s); ctx.line_to(cx + 0.8 * s, base - 1.1 * s); ctx.line_to(cx - 0.8 * s, base - 1.1 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("6B4E2E")[:3], a); ctx.rectangle(cx - 0.15 * s, base - 0.5 * s, 0.3 * s, 0.5 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("7FB6D9")[:3], a)
    for sx in (-1, 1): ctx.rectangle(cx + sx * 0.55 * s - 0.14 * s, base - 0.6 * s, 0.28 * s, 0.22 * s); ctx.fill()
    if label:
        ctx.set_source_rgba(*BOARD_C[:3], a); rrect(ctx, cx - 0.8 * s, base - 0.98 * s, 1.6 * s, 0.17 * s, 3); ctx.fill()
        font(ctx, int(0.11 * s), "Black"); text(ctx, label, cx, base - 0.855 * s, A_(WHITE, a), align="center", spacing=1)

def signboard(ctx, x, base, s, line1, line2=None, a=1.0, col=BOARD_C, rot=0.0, shake=0.0, t=0.0):
    """roadside board on two posts"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.rotate(rot + shake * 0.03 * math.sin(t * 30))
    ctx.set_source_rgba(*hexc("9AA4B5")[:3], a)
    for sx in (-1, 1): ctx.rectangle(sx * 0.7 * s - 0.04 * s, -1.6 * s, 0.08 * s, 1.6 * s); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -1.0 * s, -2.3 * s, 2.0 * s, 0.9 * s, 0.08 * s); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.set_line_width(3); rrect(ctx, -0.93 * s, -2.23 * s, 1.86 * s, 0.76 * s, 0.06 * s); ctx.stroke()
    font(ctx, int(0.3 * s), "Black"); text(ctx, line1, 0, -1.78 * s if line2 else -1.72 * s, A_(WHITE, a), align="center", spacing=3)
    if line2:
        font(ctx, int(0.14 * s), "Bold"); text(ctx, line2, 0, -1.56 * s, A_(WHITE, 0.85 * a), align="center", spacing=2)
    ctx.restore()

def hut(ctx, cx, base, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("D8C39A")[:3], a); ctx.rectangle(cx - 0.5 * s, base - 0.6 * s, s, 0.6 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("8A6A3E")[:3], a); ctx.move_to(cx - 0.65 * s, base - 0.58 * s); ctx.line_to(cx, base - 1.05 * s); ctx.line_to(cx + 0.65 * s, base - 0.58 * s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("5A4630")[:3], a); ctx.rectangle(cx - 0.1 * s, base - 0.36 * s, 0.2 * s, 0.36 * s); ctx.fill()

def workshop(ctx, cx, base, s, a=1.0, t=0.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("5A6B86")[:3], a); ctx.rectangle(cx - 0.8 * s, base - 0.9 * s, 1.6 * s, 0.9 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("8D9AB0")[:3], a)
    for k in range(4):
        ctx.move_to(cx - 0.8 * s + k * 0.4 * s, base - 0.9 * s); ctx.line_to(cx - 0.6 * s + k * 0.4 * s, base - 1.15 * s); ctx.line_to(cx - 0.4 * s + k * 0.4 * s, base - 0.9 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("2A3346")[:3], a); ctx.rectangle(cx - 0.55 * s, base - 0.62 * s, 0.7 * s, 0.62 * s); ctx.fill()
    # sparks from welding
    for k in range(5):
        ph = (t * 2.3 + k * 0.21) % 1
        ctx.set_source_rgba(1, 0.8, 0.3, a * (1 - ph)); ctx.arc(cx - 0.2 * s + math.cos(k * 1.3) * ph * 0.3 * s, base - 0.3 * s - math.sin(k * 1.1 + 0.4) * ph * 0.3 * s, 2.5, 0, 6.283); ctx.fill()
    font(ctx, int(0.16 * s), "Black"); text(ctx, "WORKS", cx + 0.45 * s, base - 0.45 * s, A_(WHITE, 0.8 * a), align="center")

def rooms(ctx, cx, base, s, a=1.0, lit=0.6, floors=2, col=hexc("C98B6B")):
    """a narrow two or three storey house with rented rooms and laundry"""
    if a <= 0: return
    h = 0.55 * s * floors
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(cx - 0.55 * s, base - h, 1.1 * s, h); ctx.fill()
    for f in range(floors):
        for k in range(2):
            ctx.set_source_rgba(*(hexc("FFE3A0") if (f + k) % 2 == 0 else hexc("4A5A78"))[:3], a * (0.6 + 0.4 * lit))
            ctx.rectangle(cx - 0.38 * s + k * 0.48 * s, base - h + 0.12 * s + f * 0.55 * s, 0.28 * s, 0.24 * s); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(1.5); ctx.move_to(cx - 0.55 * s, base - h - 0.05 * s); ctx.line_to(cx + 0.55 * s, base - h - 0.05 * s); ctx.stroke()
    for k, c in enumerate((CORAL, BLUE, AMBER2)):
        ctx.set_source_rgba(*c[:3], a); ctx.rectangle(cx - 0.4 * s + k * 0.3 * s, base - h - 0.05 * s, 0.16 * s, 0.2 * s); ctx.fill()

def field(ctx, x, base, w, a=1.0, t=0.0, col=FIELD_C):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); ctx.rectangle(x, base - 26, w, 26); ctx.fill()
    ctx.set_source_rgba(*FIELD2[:3], a); ctx.set_line_width(3)
    for k in range(int(w / 14)):
        xx = x + 7 + k * 14; sw = 3 * math.sin(t * 2 + k * 0.7)
        ctx.move_to(xx, base - 24); ctx.line_to(xx + sw, base - 46); ctx.stroke()

def truck(ctx, x, base, s, a=1.0, col=hexc("E0A33A"), flip=False):
    if a <= 0: return
    ctx.save(); ctx.translate(x, base)
    if flip: ctx.scale(-1, 1)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -1.2 * s, -0.9 * s, 1.6 * s, 0.7 * s, 4); ctx.fill()
    ctx.set_source_rgba(*hexc("3F6FB5")[:3], a); rrect(ctx, 0.45 * s, -0.75 * s, 0.6 * s, 0.55 * s, 5); ctx.fill()
    ctx.set_source_rgba(*hexc("BFE0FF")[:3], a); ctx.rectangle(0.7 * s, -0.68 * s, 0.28 * s, 0.2 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("111111")[:3], a)
    for wx in (-0.85, -0.2, 0.75): ctx.arc(wx * s, -0.16 * s, 0.17 * s, 0, 6.283); ctx.fill()
    ctx.restore()

def car(ctx, x, base, s, col, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - 0.8 * s, base - 0.5 * s, 1.6 * s, 0.36 * s, 0.12 * s); ctx.fill()
    ctx.move_to(x - 0.45 * s, base - 0.5 * s); ctx.line_to(x - 0.25 * s, base - 0.78 * s); ctx.line_to(x + 0.35 * s, base - 0.78 * s); ctx.line_to(x + 0.55 * s, base - 0.5 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("BFE0FF")[:3], a * 0.8); ctx.rectangle(x - 0.2 * s, base - 0.72 * s, 0.5 * s, 0.18 * s); ctx.fill()
    ctx.set_source_rgba(0.07, 0.07, 0.07, a)
    for wx in (-0.5, 0.5): ctx.arc(x + wx * s, base - 0.14 * s, 0.15 * s, 0, 6.283); ctx.fill()

def highway(ctx, x0, x1, y, h, t, a=1.0, speed=240, traffic=3, flip_lane=True):
    """road band with dashes and trucks"""
    if a <= 0: return
    ctx.set_source_rgba(*ROAD_C[:3], a); ctx.rectangle(x0, y, x1 - x0, h); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); off = (t * speed) % 80
    for k in range(int((x1 - x0) / 80) + 2):
        ctx.rectangle(x0 + k * 80 - off, y + h / 2 - 2, 40, 4); ctx.fill()
    for k in range(traffic):
        x = x0 + ((t * speed * (0.7 + 0.12 * k) + k * 610) % (x1 - x0 + 400)) - 200
        truck(ctx, x, y + h * 0.48, 34, a, col=[hexc("E0A33A"), hexc("C94F4F"), hexc("5CA0D9")][k % 3])
        if flip_lane:
            x2 = x1 - ((t * speed * (0.6 + 0.1 * k) + k * 450) % (x1 - x0 + 400)) + 200
            car(ctx, x2, y + h * 0.98, 30, [WHITE, AMBER2, hexc("7FB6D9")][k % 3], a)

# A strip of 14 lots along the highway; each lot goes from field to a building as grow passes its threshold
LOT_W = 104
_LOT_KIND = ["shop", "rooms", "field", "workshop", "shop", "rooms", "shop", "workshop", "rooms", "shop", "rooms", "field", "shop", "rooms"]
_LOT_T = [0.12, 0.22, 2.0, 0.35, 0.18, 0.5, 0.42, 0.62, 0.3, 0.72, 0.8, 2.0, 0.55, 0.9]
def growing_village(ctx, x0, base, grow, t, a=1.0, people=True):
    """grow 0..1: fields turn into shops, workshops and rented rooms"""
    if a <= 0: return 0
    built = 0
    for k, (kd, th) in enumerate(zip(_LOT_KIND, _LOT_T)):
        x = x0 + k * LOT_W; cx = x + LOT_W / 2
        q = clamp((grow - th) / 0.08)
        if q < 1: field(ctx, x + 2, base, LOT_W - 4, a * (1 - q), t)
        if k in (2, 11): hut(ctx, cx, base, 60, a)
        if q <= 0: continue
        built += 1
        ctx.save(); ctx.translate(cx, base); SCs(ctx, 1, clamp(eback(q), 0, 1.15)); ctx.translate(-cx, -base)
        if kd == "shop": shopfront(ctx, cx, base, 88, 96, hexc("3A3D63"), a, kind=k)
        elif kd == "workshop": workshop(ctx, cx, base, 58, a, t)
        else: rooms(ctx, cx, base, 82, a, floors=2 + (k % 2), col=[hexc("C98B6B"), hexc("B59B7A"), hexc("9F7E9C")][k % 3])
        ctx.restore()
    if people:
        n = int(4 + 22 * grow)
        for j in range(n):
            ph = (t * 0.05 * (1 + j % 3) + j * 0.137) % 1
            x = x0 + 20 + ph * (len(_LOT_KIND) * LOT_W - 40)
            figure(ctx, x, base + 20 + (j % 3) * 6, 11, [WHITE, AMBER2, hexc("9FC2FF"), CORAL][j % 4], a * 0.9)
    return built

# ---------------------------------------------------------- people network (agglomeration)
def scatter_pts(n, seed, x0, y0, w, h):
    r = random.Random(seed); return [(x0 + r.random() * w, y0 + r.random() * h) for _ in range(n)]
def cluster_pts(n, seed, cx, cy, rad):
    r = random.Random(seed); out = []
    for k in range(n):
        ang = r.random() * 6.283; d = rad * math.sqrt(r.random())
        out.append((cx + math.cos(ang) * d, cy + math.sin(ang) * d))
    return out
def network(ctx, pts, reach, a=1.0, col=AMBER2, t=0.0, kinds=None, pulse=True):
    """dots; lines between any two closer than reach. returns number of links"""
    links = 0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx = pts[i][0] - pts[j][0]; dy = pts[i][1] - pts[j][1]; d = math.hypot(dx, dy)
            if d < reach:
                links += 1
                ctx.set_source_rgba(*col[:3], a * 0.35 * (1 - d / reach) + 0.05 * a); ctx.set_line_width(1.6)
                ctx.move_to(*pts[i]); ctx.line_to(*pts[j]); ctx.stroke()
                if pulse and (i * 7 + j) % 5 == 0:
                    u = (t * 0.6 + (i * 13 + j * 7) % 17 / 17) % 1
                    ctx.set_source_rgba(1, 1, 1, 0.7 * a); ctx.arc(mix(pts[i][0], pts[j][0], u), mix(pts[i][1], pts[j][1], u), 2.6, 0, 6.283); ctx.fill()
    for k, (x, y) in enumerate(pts):
        c = (kinds[k] if kinds else [WHITE, TEAL, AMBER2][k % 3])
        ctx.set_source_rgba(*c[:3], a); ctx.arc(x, y, 7, 0, 6.283); ctx.fill()
    return links

# ---------------------------------------------------------- service icons
def service(ctx, cx, cy, s, kind, a=1.0, col=WHITE, missing=0.0):
    if a <= 0: return
    aa = a * (1 - 0.6 * missing)
    ctx.set_source_rgba(*col[:3], aa); ctx.set_line_width(0.09 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "road":
        ctx.move_to(cx - 0.3 * s, cy + 0.5 * s); ctx.line_to(cx - 0.12 * s, cy - 0.5 * s); ctx.stroke()
        ctx.move_to(cx + 0.3 * s, cy + 0.5 * s); ctx.line_to(cx + 0.12 * s, cy - 0.5 * s); ctx.stroke()
        for k in range(3): ctx.move_to(cx, cy - 0.35 * s + k * 0.32 * s); ctx.line_to(cx, cy - 0.2 * s + k * 0.32 * s); ctx.stroke()
    elif kind == "drain":
        rrect(ctx, cx - 0.45 * s, cy - 0.3 * s, 0.9 * s, 0.6 * s, 0.08 * s); ctx.stroke()
        for k in range(4): ctx.move_to(cx - 0.3 * s + k * 0.2 * s, cy - 0.2 * s); ctx.line_to(cx - 0.3 * s + k * 0.2 * s, cy + 0.2 * s); ctx.stroke()
    elif kind == "water":
        ctx.move_to(cx - 0.45 * s, cy - 0.3 * s); ctx.line_to(cx + 0.15 * s, cy - 0.3 * s); ctx.curve_to(cx + 0.35 * s, cy - 0.3 * s, cx + 0.35 * s, cy - 0.1 * s, cx + 0.35 * s, cy); ctx.stroke()
        ctx.set_source_rgba(*BLUE[:3], aa); ctx.move_to(cx + 0.35 * s, cy + 0.12 * s); ctx.curve_to(cx + 0.47 * s, cy + 0.32 * s, cx + 0.23 * s, cy + 0.32 * s, cx + 0.35 * s, cy + 0.12 * s); ctx.fill()
    elif kind == "waste":
        ctx.move_to(cx - 0.3 * s, cy - 0.25 * s); ctx.line_to(cx - 0.22 * s, cy + 0.45 * s); ctx.line_to(cx + 0.22 * s, cy + 0.45 * s); ctx.line_to(cx + 0.3 * s, cy - 0.25 * s); ctx.stroke()
        ctx.move_to(cx - 0.4 * s, cy - 0.3 * s); ctx.line_to(cx + 0.4 * s, cy - 0.3 * s); ctx.stroke()
        ctx.move_to(cx - 0.1 * s, cy - 0.42 * s); ctx.line_to(cx + 0.1 * s, cy - 0.42 * s); ctx.stroke()
    elif kind == "bus":
        rrect(ctx, cx - 0.45 * s, cy - 0.4 * s, 0.9 * s, 0.7 * s, 0.12 * s); ctx.stroke()
        ctx.move_to(cx - 0.45 * s, cy - 0.05 * s); ctx.line_to(cx + 0.45 * s, cy - 0.05 * s); ctx.stroke()
        for sx in (-1, 1): ctx.arc(cx + sx * 0.25 * s, cy + 0.38 * s, 0.07 * s, 0, 6.283); ctx.fill()
    if missing > 0:
        ctx.set_source_rgba(*CORAL[:3], a * missing); ctx.set_line_width(0.08 * s)
        ctx.arc(cx, cy, 0.62 * s, 0, 6.283); ctx.stroke()
        ctx.move_to(cx - 0.44 * s, cy + 0.44 * s); ctx.line_to(cx + 0.44 * s, cy - 0.44 * s); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)

def smog(ctx, x0, x1, y, t, a=1.0):
    if a <= 0: return
    for k in range(9):
        x = x0 + ((k * 230 + t * 18) % (x1 - x0)); r = 140 + 40 * math.sin(k)
        g = cairo.RadialGradient(x, y + 30 * math.sin(k * 2.1), 0, x, y, r)
        g.add_color_stop_rgba(0, 0.6, 0.58, 0.5, 0.22 * a); g.add_color_stop_rgba(1, 0.6, 0.58, 0.5, 0)
        ctx.set_source(g); ctx.arc(x, y, r, 0, 6.283); ctx.fill()

def ruler(ctx, x, y, w, a, label, col=AMBER, mark=0.5, p=1.0):
    """a measuring ruler with a label and a mark"""
    if a <= 0: return
    ww = w * p
    ctx.set_source_rgba(*col[:3], 0.9 * a); rrect(ctx, x, y, ww, 70, 8); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.set_line_width(2)
    for k in range(int(ww / 20) + 1):
        hh = 26 if k % 5 == 0 else 14
        ctx.move_to(x + k * 20, y); ctx.line_to(x + k * 20, y + hh); ctx.stroke()
    font(ctx, 24, "Black"); text(ctx, label, x + 16, y + 58, A_(INK, a * clamp(p * 2 - 1)), spacing=2)

def tiles_cover(ctx, old, new, p, cell=120):
    """fourteenth transition: the frame splits into squares that flip over one by one"""
    cols, rows = int(W / cell) + 1, int(H / cell) + 1
    ctx.set_source_rgb(*NAVY0[:3]); ctx.paint()
    for j in range(rows):
        for i in range(cols):
            d = (i + j * 1.4) / (cols + rows * 1.4)
            q = clamp((p * 1.5 - d * 0.9) / 0.6)
            x, y = i * cell, j * cell; cx = x + cell / 2
            if q < 0.5:
                sx = 1 - 2 * q; src = old
            else:
                sx = 2 * q - 1; src = new
            sx = max(sx, 0.002)
            ctx.save(); ctx.rectangle(x, y, cell, cell); ctx.clip()
            ctx.translate(cx, 0); ctx.scale(sx, 1); ctx.translate(-cx, 0)
            ctx.set_source(src); ctx.paint()
            if 0.02 < q < 0.98:
                ctx.set_source_rgba(*AMBER[:3], 0.5 * (1 - abs(q - 0.5) * 2)); ctx.set_line_width(3); ctx.rectangle(x + 2, y + 2, cell - 4, cell - 4); ctx.stroke()
            ctx.restore()
