import math, cairo
from common import *
from fx import *
from fx3 import *
from objects import *
from icons import icon
from timeline import L, LE, wt, LINES, DUR

def SC(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

EV = []          # (time, kind, gain) sound events
SHAKE = []       # (time, strength)
def ev(t, kind, g=1.0): EV.append((t, kind, g))
def boom_at(t, s=1.0, g=1.0): ev(t, "impact", g); SHAKE.append((t, s))
def src_tag(ctx, s, a):
    if a <= 0: return
    font(ctx, 21, "Medium"); text(ctx, s, W - 80, 66, A_(MUTED, 0.9 * a), align="right")

def example_tag(ctx, a, x=W - 80, y=66):
    if a <= 0: return
    font(ctx, 20, "Bold"); w = text_w(ctx, "EXAMPLE", 3) + 36
    ctx.set_source_rgba(*AMBER[:3], 0.16 * a); rrect(ctx, x - w, y - 30, w, 42, 21); ctx.fill()
    text(ctx, "EXAMPLE", x - w + 18, y - 1, A_(AMBER2, a), spacing=3)

def chip(ctx, s, x, y, a, col=AMBER, size=26, fill=0.16, align="center", tcol=None):
    if a <= 0: return 0
    font(ctx, size, "Bold"); w = rw(ctx, s) + size * 1.4; h = size * 1.75
    if align == "center": x -= w / 2
    ctx.set_source_rgba(*col[:3], fill * a); rrect(ctx, x, y - h / 2, w, h, h / 2); ctx.fill()
    ctx.set_source_rgba(*col[:3], 0.5 * a); ctx.set_line_width(1.5); rrect(ctx, x, y - h / 2, w, h, h / 2); ctx.stroke()
    rtext(ctx, s, x + size * 0.7, y + size * 0.36, A_(tcol or AMBER2, a))
    return w

def doc_card(ctx, x, y, p, title, sub, lines=6, a=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y + (1 - p) * 120); ctx.rotate(0.03 * (1 - p))
    panel(ctx, 0, 0, 520, 640, p * a, r=16)
    ctx.set_source_rgba(1, 1, 1, 0.92 * p * a); rrect(ctx, 24, 24, 472, 592, 10); ctx.fill()
    font(ctx, 20, "Bold"); text(ctx, "REPORT", 56, 76, A_(hexc("5C6B86"), p * a), spacing=4)
    font(ctx, 30, "ExtraBold")
    yy = 120
    for ln in title: text(ctx, ln, 56, yy, A_(INK, p * a)); yy += 38
    font(ctx, 20, "Medium"); text(ctx, sub, 56, yy + 6, A_(hexc("5C6B86"), p * a))
    ctx.set_source_rgba(*hexc("C9D1DE")[:3], p * a)
    for k in range(lines):
        rrect(ctx, 56, yy + 50 + k * 34, 400 - (k % 3) * 70, 12, 6); ctx.fill()
    ctx.restore()

def bignum(ctx, s, x, y, size, col, p, align="center"):
    if p <= 0: return
    font(ctx, size, "Black")
    ctx.save(); sc = mix(1.25, 1.0, eo5(clamp(p)))
    ctx.translate(x, y); SC(ctx, sc, sc); ctx.translate(-x, -y)
    rtext(ctx, s, x, y, A_(col, clamp(p * 2)), align=align, shadow=1); ctx.restore()


def title_card(ctx, t, t0, num, line1, line2, a=1.0):
    """big numbered warning-sign title"""
    p = P(t, t0 - 0.1, t0 + 0.5, eback)
    if p <= 0: return
    warn_tri(ctx, W / 2, 330, 190 * clamp(p, 0, 1.1), AMBER, a, fillc=AMBER)
    font(ctx, 30, "Bold"); text(ctx, f"WARNING SIGN {num}", W / 2, 520, A_(AMBER2, a * clamp(p)), align="center", spacing=8)
    kwords(ctx, line1, W / 2, 640, t, t0 + 0.25, 92, WHITE, weight="Black", alpha=a)
    if line2: kwords(ctx, line2, W / 2, 750, t, t0 + 0.45, 92, AMBER2, weight="Black", alpha=a)

def label_pair(ctx, big, small, x, y, a, col=WHITE, size=64):
    if a <= 0: return
    font(ctx, size, "Black"); rtext(ctx, big, x, y, A_(col, a), align="center", shadow=a)
    font(ctx, 24, "Bold"); text(ctx, small, x, y + 40, A_(MUTED, a), align="center", spacing=2)

from obj4 import *

IND = hexc("FF9933"); CHN = hexc("DE2910"); SKY0 = hexc("0C1A33")

# ---------------------------------------------------------------- four-gear machine helpers
GR = 150; GTEETH = 12
def gear_layout(cx, cy, r=GR, n=4, dy=0.55):
    depth = max(10, r * 0.16); d = 2 * r - depth * 0.95
    h = d * dy; w = math.sqrt(d * d - h * h)
    x0 = cx - w * (n - 1) / 2
    return [(x0 + k * w, cy + (h / 2 if k % 2 else -h / 2)) for k in range(n)], r

GLAB = ["PEOPLE", "OPENING UP", "ROADS, POWER, PORTS", "WORLD MARKET"]
GCOL = [GREEN, BLUE, TEAL, AMBER]
def gears4(ctx, t, cx, cy, r, theta, lit, a=1.0, labels=True, nums=True, only=None, glows=None):
    """theta: rotation of gear 0 in radians. lit[k] 0..1 colour level per gear"""
    pos, r = gear_layout(cx, cy, r)
    for k, (x, y) in enumerate(pos):
        if only is not None and k not in only: continue
        rot = theta * (1 if k % 2 == 0 else -1) + (math.pi / GTEETH if k % 2 else 0)
        gear(ctx, x, y, r, GTEETH, rot, GCOL[k], a, label=GLAB[k] if labels else None, glowa=(glows[k] if glows else 0.3 * lit[k]),
             num=(k + 1) if nums else None, lit=lit[k], above=(k % 2 == 0))
    return pos

def gear_card(ctx, t, t0, t1, k):
    """big intro card for one gear: number, colour and name"""
    a = P(t, t0 - 0.2, t0 + 0.2) * (1 - P(t, t1 - 0.3, t1))
    if a <= 0: return
    ctx.save(); ctx.set_source_rgba(0.02, 0.04, 0.09, 0.5 * a); ctx.paint()
    p = P(t, t0 - 0.2, t0 + 0.6, eback)
    rot = (t - t0) * 1.6 + (1 - clamp(p)) * -3
    cx = mix(-200, 480, clamp(p, 0, 1.05)); cy = 540
    glow(ctx, cx, cy, 420, GCOL[k], 0.25 * a)
    gear(ctx, cx, cy, 250, 14, rot, GCOL[k], a, num=k + 1, lit=1.0)
    font(ctx, 34, "Bold"); text(ctx, f"GEAR {k + 1} OF 4", 820, 470, A_(GCOL[k], a * P(t, t0, t0 + 0.4)), spacing=8)
    kwords(ctx, GLAB[k].title() if k != 2 else "Roads, power and ports", 820, 600, t, t0 + 0.15, 88, WHITE, weight="Black", align="left", alpha=a)
    ctx.restore()

def card_mix(ctx, t, t0, t1, k, body):
    """gear card until t1, then the scene body fades up"""
    if t < t1:
        gear_card(ctx, t, t0, t1, k)
    q = P(t, t1 - 0.35, t1 + 0.1)
    if q > 0:
        ctx.push_group(); body(ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(q)

# =========================================================== A  hook: two balloons (0-3)
PXD = 0.05     # world pixels per dollar of income: one scale for both balloons, so heights stay honest
GROUND = 1000
def alt(v): return GROUND - 140 - v * PXD     # balloon centre for an income level
_cl = np.random.default_rng(9).random((14, 4))
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    if t < t3 - 0.25:
        keys = [(0, 1.6, 970, 800), (t1 - 0.2, 1.6, 970, 800), (t1 + 2.6, 1.0, 960, 540, eio), (t2, 1.0, 960, 560), (t2 + 0.7, 1.12, 1060, 700, eo5), (t3, 1.14, 1060, 700)]
        ctx.save(); cam(ctx, t, keys)
        # parallax clouds at fixed world heights
        for x, y, s, sp in _cl:
            cloud(ctx, (x * 2400 + t * 14 * (0.5 + sp)) % 2400 - 240, 80 + y * 760, 60 + 90 * s, 0.9)
        # altitude ruler in world units
        rp = P(t, t1, t1 + 1.5)
        for v in range(0, 14001, 2000):
            y = alt(v) + 140
            ctx.set_source_rgba(1, 1, 1, 0.18 * (0.4 + 0.6 * rp)); ctx.rectangle(150, y, 40 if v % 4000 == 0 else 24, 2); ctx.fill()
            font(ctx, 20, "Bold"); text(ctx, f"${v:,}", 200, y + 7, A_(MUTED, 0.85 * rp))
        ctx.set_source_rgba(1, 1, 1, 0.14); ctx.rectangle(150, alt(14500) + 140, 2, (14500) * PXD); ctx.fill()
        # ground
        ctx.set_source_rgba(*hexc("13233F")[:3], 1); ctx.rectangle(-600, GROUND, W + 1200, 400); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.rectangle(-600, GROUND, W + 1200, 3); ctx.fill()
        # factories appear on the ground (line 2)
        for k, (fx_, fy_, sc) in enumerate(((1120, GROUND, 95), (1420, GROUND, 80), (1660, GROUND, 66))):
            q = P(t, wt(2, "factories") - 0.35 + 0.12 * k, wt(2, "factories") + 0.2 + 0.12 * k, eback)
            if q > 0:
                ctx.save(); ctx.translate(fx_, fy_); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-fx_, -fy_)
                factory(ctx, fx_, fy_, sc, clamp(q), t, smoke=clamp(q), lit=0.6, col=hexc("5A3B47") if k else hexc("6B3A3A")); ctx.restore()
        # incomes: 1990 then 2025
        rise = P(t, t1 + 0.1, t1 + 2.6, eio)
        vi = mix(371.09, 2702.48, rise); vc = mix(318.50, 13861.97, rise)
        burn = clamp(math.sin(math.pi * rise) * 1.4) * (0.8 + 0.2 * math.sin(t * 40))
        ia = P(t, 0.2, 0.9)
        balloon(ctx, 640, alt(vi), 70, [IND, WHITE, hexc("138808"), WHITE], ia, t, "in", burner=0.5 * burn)
        balloon(ctx, 1300, alt(vc), 70, [CHN, hexc("FFDE00")], P(t, 0.5, 1.2), t, "cn", burner=burn)
        z = mix(2.2, 1.0, rise)
        size = 64 / z * 1.1
        odometer(ctx, "$" + f"{int(vi + 0.5):,}", 640 - 95, alt(vi) - 6, size, WHITE, 1.0 if rise > 0 else P(t, 0.4, 1.4), align="right", spins=0 if rise > 0 else 1)
        odometer(ctx, "$" + f"{int(vc + 0.5):,}", 1300 + 95, alt(vc) - 6, size, AMBER2, 1.0 if rise > 0 else P(t, 0.8, 1.8), align="left", spins=0 if rise > 0 else 1)
        bp = P(t, wt(1, "five") - 0.2, wt(1, "five") + 0.5, eo5)
        if bp > 0:
            x = 1000; y0, y1 = alt(vi), alt(vc)
            ctx.set_source_rgba(*AMBER[:3], bp); ctx.set_line_width(4)
            ctx.move_to(x - 16, y0); ctx.line_to(x, y0); ctx.line_to(x, mix(y0, y1, bp)); ctx.line_to(x - 16, mix(y0, y1, bp)); ctx.stroke()
            slam(ctx, "ABOUT 5x", x + 30 + 130, (y0 + y1) / 2 + 20, t, wt(1, "five") - 0.05, 60, AMBER2)
        ctx.restore()
        yr = "1990" if t < t1 + 0.4 else "2025"
        chip(ctx, "INCOME PER PERSON, US DOLLARS, " + yr, 640, 130, P(t, 0.6, 1.1) * (1 - P(t, t2 - 0.2, t2 + 0.2)), size=26)
        chip(ctx, "A BIG PART OF THE GAP: FACTORIES", 640, 130, P(t, wt(2, "built") - 0.2, wt(2, "built") + 0.2), size=26)
        src_tag(ctx, "Source: World Bank WDI via FRED (Jul 2026), current US$", P(t, 1.0, 1.6))
    tp = P(t, t3 - 0.3, t3 + 0.15, eio)
    if tp > 0:
        ctx.save(); ctx.set_source_rgba(0.02, 0.04, 0.09, 0.94 * tp); ctx.paint(); ctx.restore()
        ctx.save(); cam(ctx, t, [(t3 - 0.3, 1.12, W / 2, H / 2), (LE(3) + 1, 1.0, W / 2, H / 2, eo3)])
        gear(ctx, W / 2, 470, 380, 16, t * 0.35, SLATE, 0.22 * tp, hole=False, lit=0.4)
        glow(ctx, W / 2, 470, 560, AMBER, 0.12 * tp)
        kwords(ctx, "How did China become", W / 2, 400, t, t3 + 0.05, 104, WHITE, weight="Black", stagger=0.07)
        kwords(ctx, "the world's factory?", W / 2, 530, t, wt(3, "the") - 0.05, 120, AMBER2, weight="Black", stagger=0.08)
        x0, tot = kwords(ctx, "And can India catch up?", W / 2, 700, t, wt(3, "can") - 0.05, 66, WHITE, weight="ExtraBold", hi={2}, hicol=IND)
        font(ctx, 104, "Black"); fx0 = W / 2 - rw(ctx, "How did China become") / 2
        flag_circle(ctx, "cn", fx0 - 80, 365, 40, P(t, t3, t3 + 0.4))
        flag_circle(ctx, "in", x0 - 70, 678, 34, P(t, wt(3, "india") - 0.1, wt(3, "india") + 0.3))
        marker(ctx, x0, 722, tot, 8, P(t, wt(3, "catch"), wt(3, "up") + 0.4, eo3), IND, 0.7)
        ctx.restore()
ev(0.3, "wind", 0.5); ev(L(1) + 0.1, "burner", 1.0); ev(L(1) + 1.3, "burner", 0.6); ev(wt(1, "five") - 0.05, "hit", 0.7)
for k in range(3): ev(wt(2, "factories") - 0.3 + 0.12 * k, "pop", 0.5)
ev(L(3) - 0.9, "riser", 0.6); boom_at(L(3) + 0.1, 0.7, 0.9); ev(L(3) + 0.1, "gear", 0.6)

# =========================================================== B  labels on a clothes rack (4-9)
NSHIRT = 20
def shirt(ctx, cx, top, s, col, a=1.0, swing=0.0):
    ctx.save(); ctx.translate(cx, top); ctx.rotate(swing)
    ctx.set_source_rgba(0.85, 0.85, 0.9, 0.8 * a); ctx.set_line_width(3)
    ctx.arc(0, -10, 10, math.pi, 0); ctx.stroke(); ctx.move_to(0, 0); ctx.line_to(-s * 0.5, s * 0.18); ctx.line_to(s * 0.5, s * 0.18); ctx.close_path(); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a)
    ctx.move_to(-s * 0.18, s * 0.08); ctx.line_to(-s * 0.55, s * 0.22); ctx.line_to(-s * 0.7, s * 0.55); ctx.line_to(-s * 0.48, s * 0.62); ctx.line_to(-s * 0.42, s * 0.5)
    ctx.line_to(-s * 0.42, s * 1.45); ctx.line_to(s * 0.42, s * 1.45); ctx.line_to(s * 0.42, s * 0.5); ctx.line_to(s * 0.48, s * 0.62); ctx.line_to(s * 0.7, s * 0.55)
    ctx.line_to(s * 0.55, s * 0.22); ctx.line_to(s * 0.18, s * 0.08); ctx.curve_to(s * 0.1, s * 0.22, -s * 0.1, s * 0.22, -s * 0.18, s * 0.08); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.rectangle(-2, s * 0.25, 4, s * 1.2); ctx.fill()
    ctx.restore()

def scene_labels(ctx, t):
    t4, t5, t6, t7, t8, t9 = [L(i) for i in range(4, 10)]
    keys = [(t4 - 0.3, 1.25, 960, 520), (t5, 1.0, 960, 540), (wt(5, "made") - 0.1, 1.0, 960, 540), (wt(5, "made") + 0.4, 1.7, 1010, 520, eo5),
            (t6 - 0.1, 1.7, 1010, 520), (t6 + 0.5, 1.0, 960, 540, eio)]
    ctx.save(); cam(ctx, t, keys)
    rail_y = 330; x0 = 330; dx = 66
    rp = P(t, t4 - 0.3, t4 + 0.6, eo5)
    ctx.set_source_rgba(*hexc("AEB8C9")[:3], rp); ctx.set_line_width(10); ctx.move_to(x0 - 60, rail_y); ctx.line_to(x0 - 60 + (NSHIRT * dx + 60) * rp, rail_y); ctx.stroke()
    for px in (x0 - 60, x0 + NSHIRT * dx):
        ctx.set_line_width(12); ctx.move_to(px, rail_y); ctx.line_to(px, rail_y + 500 * rp); ctx.stroke()
    # share of the world's factory value added, one shirt = 5%
    cs = 1995 if (t9 - 0.2 <= t < LE(9) + 0.6) else 2023
    china = (P(t, wt(7, "thirty") - 0.2, wt(7, "china") + 0.3) * 32) if cs == 2023 else 5
    india = P(t, wt(8, "three") - 0.2, wt(8, "three") + 0.3) * 3.2 if cs == 2023 else 1.5 * P(t, t9, t9 + 0.4)
    for k in range(NSHIRT):
        x = x0 + k * dx
        p = P(t, t4 - 0.2 + k * 0.03, t4 + 0.4 + k * 0.03, eback)
        if p <= 0: continue
        sw = 0.08 * math.sin(t * 2.5 + k) * math.exp(-max(0, t - t4) * 0.8) + 0.03 * math.sin(t * 1.3 + k * 0.7)
        cfill = clamp(china / 5 - k); ifill = clamp(india / 5 - (NSHIRT - 1 - k))
        col = mixc(mixc(SLATE, CHN, cfill), IND, ifill)
        ctx.save(); ctx.translate(x, rail_y); SC(ctx, 1, 2.0); ctx.translate(-x, -rail_y); shirt(ctx, x, rail_y + 6 - (1 - clamp(p)) * 40, 56, col, clamp(p), sw); ctx.restore()
        tc = mixc(hexc("E9EDF4"), mixc(hexc("FFD9D2"), hexc("FFE3C2"), ifill), max(cfill, ifill))
        tag(ctx, x + 16, rail_y + 130, 30, 44, sw * 1.5 + 0.15, tc, clamp(p), string=40)
    # close-up tag (line 5)
    zp = P(t, wt(5, "made") - 0.1, wt(5, "made") + 0.3) * (1 - P(t, t6, t6 + 0.3))
    if zp > 0:
        tag(ctx, 1010, 400, 150, 210, 0.05 * math.sin(t * 2), hexc("F4F1EA"), zp, string=6)
        font(ctx, 22, "Black"); text(ctx, "MADE IN", 1010, 520, A_(INK, zp), align="center", spacing=3)
        font(ctx, 34, "Black"); text(ctx, "?", 1010, 570, A_(CORAL, zp), align="center")
    for k, (lab, w_) in enumerate((("CHARGER", "charger"), ("TOY", "toy"), ("SHIRT", "shirt"))):
        q = P(t, wt(5, w_) - 0.15, wt(5, w_) + 0.25, eback) * (1 - P(t, wt(5, "made") - 0.2, wt(5, "made")))
        icon_name = ("plug", "star", "box")[k]
        chip(ctx, lab, 640 + k * 320, 900, clamp(q), size=34, col=AMBER)
    # report card (line 6)
    dp = P(t, t6 - 0.1, t6 + 0.5, eo5) * (1 - P(t, t7 - 0.2, t7 + 0.2))
    doc_card(ctx, 1300, 230, dp, ["Key Sectors to", "Position India as a", "Global Manufacturing", "Hub"], "NITI Aayog, August 2026", 7)
    # shares
    sp = P(t, wt(7, "thirty") - 0.2, wt(7, "thirty") + 0.3)
    if sp > 0:
        flag_circle(ctx, "cn", x0 + 40, 740, 36, sp)
        odometer(ctx, f"{china:.0f}%", x0 + 100, 765, 84, AMBER2, 1.0 if t > wt(7, "thirty") + 0.3 else sp, align="left", spins=0)
        font(ctx, 24, "Bold"); text(ctx, "CHINA, " + str(cs), x0 + 100, 805, A_(MUTED, sp), spacing=2)
    ip = P(t, wt(8, "three") - 0.2, wt(8, "three") + 0.3)
    if ip > 0:
        xr = x0 + NSHIRT * dx - 40
        flag_circle(ctx, "in", xr, 740, 36, ip)
        odometer(ctx, f"{india:.0f}%" if cs == 2023 else "1.5%", xr - 60, 765, 84, IND, 1.0, align="right", spins=0)
        font(ctx, 24, "Bold"); text(ctx, "INDIA, " + str(cs), xr - 60, 805, A_(MUTED, ip), align="right", spacing=2)
    chip(ctx, "SHARE OF ALL VALUE ADDED BY THE WORLD'S FACTORIES  ·  ONE SHIRT = 5%", W / 2, 140, P(t, t7 - 0.1, t7 + 0.4), size=24)
    ctx.restore()
    rw_ = P(t, t9 - 0.35, t9 - 0.05) * (1 - P(t, t9 - 0.05, t9 + 0.25))
    if rw_ > 0: rewind_fx(ctx, rw_, 1.0)
    if t9 - 0.2 <= t < LE(9) + 0.6:
        stamp(ctx, "1995", 1500, 620, t, t9 + 0.05, size=90, col=AMBER, rot=-0.06)
    src_tag(ctx, "Source: NITI Aayog (Aug 2026), citing UNIDO and Deutsche Bank", P(t, t6, t6 + 0.5))
ev(L(4) - 0.2, "rack", 0.8); ev(L(4) + 0.1, "hangers", 0.7)
for w_ in ("charger", "toy", "shirt"): ev(wt(5, w_) - 0.1, "pop", 0.5)
ev(wt(5, "made") - 0.1, "whoosh", 0.4); ev(L(6) - 0.1, "paper", 0.8)
ev(wt(7, "thirty") - 0.2, "roll", 0.6); boom_at(wt(7, "china") + 0.05, 0.5, 0.7); ev(wt(8, "three") - 0.2, "pop", 0.6)
ev(L(9) - 0.35, "rewind", 0.8); ev(L(9) + 0.05, "stamp", 0.8)

# =========================================================== C  sweet shop: value added (10-12)
def scene_sweet(ctx, t):
    t10, t11, t12 = L(10), L(11), L(12)
    keys = [(t10 - 0.3, 1.1, 960, 520), (t11, 1.0, 960, 560), (wt(11, "sells") - 0.2, 1.0, 960, 560), (wt(11, "sells") + 0.4, 1.12, 1180, 600, eo5), (t12, 1.12, 1180, 600), (t12 + 0.6, 1.0, 960, 560, eio)]
    kwords(ctx, "Value added = what a factory adds", W / 2, 200, t, t10, 62, WHITE, weight="Black", hi={0, 1}, hicol=AMBER2)
    kwords(ctx, "on top of what it buys", W / 2, 280, t, wt(10, "on") - 0.05, 62, MUTED, weight="Black")
    ctx.save(); cam(ctx, t, keys)
    base = 820
    # counter of the shop
    cp = P(t, t11 - 0.2, t11 + 0.4, eo5)
    ctx.set_source_rgba(*hexc("6B4A2E")[:3], cp); rrect(ctx, 760, base, 520, 40, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("8A5A2B")[:3], cp); ctx.rectangle(780, base + 40, 480, 120); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], cp); ctx.move_to(760, 470); ctx.line_to(1280, 470); ctx.line_to(1240, 420); ctx.line_to(800, 420); ctx.close_path(); ctx.fill()
    for k in range(7):
        ctx.set_source_rgba(*(WHITE if k % 2 else CORAL)[:3], cp); ctx.rectangle(780 + k * 70, 470, 70, 30); ctx.fill()
    font(ctx, 28, "Black"); text(ctx, "SWEET SHOP", 1020, 456, A_(WHITE, cp), align="center", spacing=4)
    mp = P(t, wt(11, "milk") - 0.2, wt(11, "milk") + 0.3, eback); sp = P(t, wt(11, "sugar") - 0.2, wt(11, "sugar") + 0.3, eback)
    mv = P(t, wt(11, "three") + 0.3, wt(11, "sells") - 0.1, eio)
    milk_can(ctx, mix(380, 900, mv), base, 90 * clamp(mp, 0, 1.1), clamp(mp) * (1 - 0.7 * P(t, wt(11, "sells") - 0.2, wt(11, "sells"))))
    sack(ctx, mix(560, 1000, mv), base, 90 * clamp(sp, 0, 1.1), clamp(sp) * (1 - 0.7 * P(t, wt(11, "sells") - 0.2, wt(11, "sells"))))
    q = P(t, wt(11, "three") - 0.2, wt(11, "three") + 0.3)
    chip(ctx, "BUYS FOR ₹300", 470, 900, q * (1 - mv * 0.0), col=SLATE, size=34, tcol=WHITE)
    bp = P(t, wt(11, "box") - 0.2, wt(11, "box") + 0.4, eback)
    if bp > 0:
        bx = mix(1020, 1520, P(t, wt(11, "five") - 0.2, wt(11, "five") + 0.5, eio))
        sweet_box(ctx, bx, base, 120 * clamp(bp, 0, 1.08), clamp(bp), lid=P(t, wt(11, "pedas") - 0.1, wt(11, "pedas") + 0.4, eback))
        chip(ctx, "SELLS FOR ₹500", 1520, 900, P(t, wt(11, "five") - 0.1, wt(11, "five") + 0.3), col=GREEN, size=34, tcol=WHITE)
    ap = P(t, t12 - 0.1, t12 + 0.6, eo5)
    if ap > 0:
        ctx.set_source_rgba(*AMBER[:3], ap); ctx.set_line_width(5)
        ctx.move_to(470, 960); ctx.line_to(470, 990); ctx.line_to(mix(470, 1520, ap), 990); ctx.stroke()
        if ap > 0.95: ctx.move_to(1520, 990); ctx.line_to(1520, 960); ctx.stroke()
        slam(ctx, "VALUE ADDED: ₹200", 995, 590, t, wt(12, "two") - 0.05, 78, AMBER2)
    ctx.restore()
    example_tag(ctx, P(t, t11 - 0.2, t11 + 0.3))
ev(L(10) - 0.1, "type", 0.5); ev(wt(11, "milk") - 0.2, "clank", 0.4); ev(wt(11, "sugar") - 0.2, "thud", 0.5)
ev(wt(11, "three") + 0.3, "slide", 0.5); ev(wt(11, "box") - 0.2, "pop", 0.6); ev(wt(11, "pedas") - 0.1, "lid", 0.7)
ev(wt(11, "five") - 0.1, "coins", 0.6); boom_at(wt(12, "two") - 0.05, 0.4, 0.6); ev(L(12) - 0.1, "draw", 0.5)

# =========================================================== D  the four-gear machine (13-15)
def gear_theta(t, segs):
    """integrate speed over time: segs = [(t0, speed), ...] speed in rad/s, linear ramps between"""
    th = 0.0; tp, sp = segs[0][0], segs[0][1]
    if t <= tp: return 0.0
    for (ta, sa), (tb, sb) in zip(segs, segs[1:]):
        if t <= ta: break
        u = min(t, tb) - ta
        if u > 0: th += sa * u + (sb - sa) * u * u / (2 * (tb - ta))
    if t > segs[-1][0]: th += segs[-1][1] * (t - segs[-1][0])
    return th

def scene_machine(ctx, t):
    t13, t14, t15 = L(13), L(14), L(15)
    if t < t14 - 0.2:
        kwords(ctx, "China did not get there", W / 2, 470, t, t13, 96, WHITE, weight="Black")
        kwords(ctx, "by luck.", W / 2, 600, t, wt(13, "by") - 0.05, 120, AMBER2, weight="Black")
        stamp(ctx, "NOT LUCK", 1500, 330, t, wt(13, "luck") + 0.1, size=60, col=CORAL, rot=0.08)
        return
    ws = wt(15, "when")
    keys = [(t14 - 0.2, 1.25, 960, 560), (t14 + 1.4, 1.0, 960, 560, eo3), (wt(15, "one") - 0.1, 1.0, 960, 560), (wt(15, "one") + 0.4, 1.45, gear_layout(960, 560)[0][0][0], 520, eo5),
            (ws - 0.1, 1.45, gear_layout(960, 560)[0][0][0], 520), (ws + 0.5, 1.0, 960, 560, eio), (LE(15) + 0.5, 1.06, 960, 560)]
    ctx.save(); cam(ctx, t, keys)
    th = gear_theta(t, [(wt(15, "one"), 0.0), (wt(15, "one") + 0.3, 0.6), (ws - 0.1, 0.6), (ws + 0.6, 4.5)])
    th1 = th
    lit = [1.0 if (t > wt(15, "one") - 0.1) else P(t, t14 + 0.2, t14 + 0.6) * 0.4] + [mix(0.25, 1.0, P(t, ws, ws + 0.5))] * 3
    pos, r = gear_layout(960, 560)
    for k, (x, y) in enumerate(pos):
        q = P(t, t14 - 0.1 + 0.15 * k, t14 + 0.5 + 0.15 * k, eback)
        if q <= 0: continue
        alone = t < ws
        rot = (th1 if (k == 0 or not alone) else 0.0) * (1 if k % 2 == 0 else -1) + (math.pi / GTEETH if k % 2 else 0)
        if alone and k > 0: rot = (math.pi / GTEETH if k % 2 else 0)
        ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -y)
        gear(ctx, x, y, r, GTEETH, rot, GCOL[k], clamp(q), label=GLAB[k] if t > ws + 0.3 else None, num=k + 1, lit=lit[k], glowa=0.35 * P(t, ws, ws + 0.4), above=(k % 2 == 0))
        ctx.restore()
    # gear 1 alone spinning free: a little gap so it does not drive the others
    if wt(15, "one") < t < ws:
        chip(ctx, "ALONE: VERY LITTLE", pos[0][0], pos[0][1] - 230, P(t, wt(15, "little") - 0.3, wt(15, "little")), col=SLATE, size=26, tcol=WHITE)
    ctx.restore()
    sw = P(t, ws + 0.3, ws + 1.3)
    light_sweep(ctx, sw, AMBER, 0.3)
    if t > ws: slam(ctx, "ALL FOUR TOGETHER: FAST", W / 2, 160, t, wt(15, "fast") - 0.1, 54, AMBER2)
ev(L(13) - 0.1, "whoosh", 0.4); ev(wt(13, "luck") + 0.1, "stamp", 0.7)
for k in range(4): ev(L(14) - 0.1 + 0.15 * k, "clunk", 0.6)
ev(wt(15, "one"), "gear", 0.5); ev(wt(15, "when"), "gearfast", 1.0); ev(wt(15, "fast") - 0.1, "hit", 0.6)

# =========================================================== E  gear 1: people from fields to factories (16-19)
FIELD = (150, 420, 620, 420); RZ = (1150, 470, 640, 360)
def farm_slot(i):
    c, r = i % 10, i // 10
    return FIELD[0] + 40 + c * 58, FIELD[1] + 70 + r * 62
def other_slot(j):
    c, r = j % 10, j // 10
    return RZ[0] + 50 + c * 60, RZ[1] + 70 + r * 40
def scene_people(ctx, t):
    card_mix(ctx, t, L(16), LE(16) + 0.35, 0, _people)
def _people(ctx, t):
    t17, t18, t19 = L(17), L(18), L(19)
    keys = [(LE(16), 1.12, 960, 600), (t17 + 0.8, 1.0, 960, 580, eo3), (t19 - 0.2, 1.0, 960, 580), (t19 + 0.6, 1.04, 1080, 560, eio), (LE(19) + 0.5, 1.05, 1080, 560)]
    ctx.save(); cam(ctx, t, keys)
    field(ctx, *FIELD, t, P(t, LE(16), LE(16) + 0.5))
    factory(ctx, 1470, 450, 90, P(t, LE(16) + 0.1, LE(16) + 0.6), t, 1.0, lit=P(t, t19, t19 + 0.6), col=hexc("4A6491"))
    font(ctx, 26, "Bold")
    text(ctx, "CHINA: WORKING ON FARMS", FIELD[0] + FIELD[2] / 2, FIELD[1] - 30, A_(GREEN, P(t, t17, t17 + 0.5)), align="center", spacing=3)
    text(ctx, "ALL OTHER JOBS, INCLUDING FACTORIES", RZ[0] + RZ[2] / 2, RZ[1] + RZ[3] + 70, A_(MUTED, P(t, t17, t17 + 0.5)), align="center", spacing=2)
    m0 = wt(18, "by") - 0.1; m1 = wt(18, "two") + 0.6
    moved = 0
    for i in range(100):
        ap = P(t, t17 + 0.01 * i, t17 + 0.3 + 0.01 * i)
        if ap <= 0: continue
        if i < 60:
            fx_, fy_ = farm_slot(i)
            if i >= 22:
                j = 40 + (i - 22)
                tx, ty = other_slot(j)
                ts = m0 + (i - 22) * (m1 - m0) / 38 * 0.75
                u = P(t, ts, ts + 0.9, eio)
                if u > 0.5: moved += 1
                x = mix(fx_, tx, u); y = mix(fy_, ty, u) - 120 * math.sin(math.pi * u)
                if 0 < u < 1:
                    xb = mix(fx_, tx, max(0, u - 0.08)); yb = mix(fy_, ty, max(0, u - 0.08)) - 120 * math.sin(math.pi * max(0, u - 0.08))
                    motion_trail(ctx, lambda X, Y, A: worker_dot(ctx, X, Y, 12, mixc(GREEN, AMBER2, u), A), xb, yb, x, y, 4, ap)
                else:
                    worker_dot(ctx, x, y, 12, mixc(GREEN, AMBER2, u), ap)
            else:
                worker_dot(ctx, fx_, fy_, 12, GREEN, ap)
        else:
            x, y = other_slot(i - 60); worker_dot(ctx, x, y, 12, mixc(SLATE, MUTED, 0.3), ap)
    nfarm = 60 - moved
    yr = "1991" if t < m0 else "2025"
    op = P(t, wt(17, "sixty") - 0.2, wt(17, "sixty") + 0.4)
    if op > 0:
        odometer(ctx, f"{nfarm}", FIELD[0] + FIELD[2] / 2 - 40, FIELD[1] + FIELD[3] + 110, 110, GREEN, 1.0 if t > m0 else op, align="right", spins=0 if t > m0 else 1)
        font(ctx, 34, "Black"); text(ctx, "OF EVERY 100 WORKERS, " + yr, FIELD[0] + FIELD[2] / 2 - 20, FIELD[1] + FIELD[3] + 100, A_(WHITE, op))
    cp = P(t, t19 + 0.2, t19 + 0.7, eback)
    if cp > 0:
        chip(ctx, "FACTORY JOBS PAID MORE", 960, 300, clamp(cp), col=GREEN, size=30, tcol=WHITE)
    ctx.restore()
    src_tag(ctx, "Source: ILO modelled estimates, published by the World Bank (via Our World in Data)", P(t, t18, t18 + 0.5))
ev(L(16) - 0.2, "gearin", 0.9); ev(L(17), "steps", 0.5); ev(wt(17, "sixty") - 0.2, "roll", 0.5)
for k in range(8): ev(wt(18, "by") - 0.1 + k * 0.35, "pop", 0.25)
ev(wt(18, "by"), "runsteps", 0.6); ev(L(19) + 0.2, "ding", 0.4)

# =========================================================== F  gear 2: opening up, Shenzhen (20-24)
def scene_open(ctx, t):
    card_mix(ctx, t, L(20), LE(20) + 0.35, 1, _open)
def _open(ctx, t):
    t21, t22, t23, t24 = L(21), L(22), L(23), L(24)
    if t < t22 - 0.25:
        ctx.save(); cam(ctx, t, [(LE(20), 1.15, 960, 520), (t21 + 1.5, 1.0, 960, 540, eo3)])
        kp = P(t, t21 - 0.1, t21 + 0.6, eo5); turn = P(t, wt(21, "open") - 0.5, wt(21, "open") - 0.1, eio)
        op = P(t, wt(21, "open") - 0.1, wt(21, "open") + 0.4, eback)
        glow(ctx, 960, 560, 500, BLUE, 0.2 * clamp(op))
        padlock(ctx, 960, 520, 260, clamp(op), 1.0, col=BLUE)
        key(ctx, mix(1500, 1090, kp), 590, 120, turn * 1.57, kp * (1 - P(t, wt(21, "open"), wt(21, "open") + 0.4)))
        if op > 0:
            for k in range(12):
                an = k / 12 * 6.283; L_ = 380 * eo3(clamp(op)); a = 1 - clamp(op * 0.8)
                ctx.set_source_rgba(*AMBER2[:3], 0.6 * a); ctx.set_line_width(6)
                ctx.move_to(960 + 280 * math.cos(an), 560 + 280 * math.sin(an)); ctx.line_to(960 + (280 + L_) * math.cos(an), 560 + (280 + L_) * math.sin(an)); ctx.stroke()
        stamp(ctx, "1978", 960, 250, t, wt(21, "seventy") - 0.1, size=86, col=AMBER, rot=-0.04)
        chip(ctx, "OPENING TO THE WORLD", 960, 900, P(t, wt(21, "world") - 0.2, wt(21, "world") + 0.2), size=32)
        ctx.restore(); return
    # Shenzhen: a small town grows into a city, day turns to night
    gp = P(t, wt(24, "by") - 0.3, wt(24, "three") + 0.4, eio)
    keys = [(t22 - 0.25, 1.3, 960, 760), (wt(22, "special") + 0.2, 1.1, 960, 720, eo3), (t24 - 0.3, 1.1, 960, 720), (wt(24, "three") + 0.6, 1.0, 960, 540, eio), (LE(24) + 0.6, 1.03, 960, 540)]
    ctx.save(); cam(ctx, t, keys)
    sky = cairo.LinearGradient(0, 0, 0, 900)
    sky.add_color_stop_rgba(0, *mixc(hexc("2B4C7E"), NAVY0, gp)[:3], 0.9); sky.add_color_stop_rgba(1, *mixc(hexc("C98A5A"), hexc("1A2440"), gp)[:3], 0.6)
    ctx.set_source(sky); ctx.rectangle(-300, -300, W + 600, 1200); ctx.fill()
    skyline(ctx, 260, 900, 1400, gp, 1.0, t)
    ctx.set_source_rgba(*hexc("13233F")[:3], 1); ctx.rectangle(-300, 900, W + 600, 400); ctx.fill()
    ctx.set_source_rgba(*hexc("1F5F8B")[:3], 0.8); ctx.rectangle(-300, 960, W + 600, 300); ctx.fill()
    for k in range(3):
        fp = P(t, wt(23, "foreign") - 0.2 + 0.25 * k, wt(23, "foreign") + 0.3 + 0.25 * k, eback) * (1 - P(t, t24 - 0.3, t24))
        if fp > 0:
            x = 520 + k * 420
            ctx.save(); ctx.translate(x, 900); SC(ctx, clamp(fp, 0, 1.1)); ctx.translate(-x, -900)
            factory(ctx, x, 900, 70, clamp(fp), t, 1.0, lit=0.4, col=[hexc("3E6FB8"), hexc("2FA894"), hexc("7C68C9")][k]); ctx.restore()
    pin(ctx, 960, 600 - 30 * (1 - P(t, t22, t22 + 0.4, eback)), P(t, t22, t22 + 0.3))
    ctx.restore()
    lower_third(ctx, t, wt(22, "shenzhen") - 0.2, t24 - 0.2, "SHENZHEN, AUGUST 1980", "From a small border town to China's first special economic zone")
    stamp(ctx, "SPECIAL ECONOMIC ZONE", 1360, 330, t, wt(22, "special") - 0.05, size=52, col=AMBER, rot=-0.05, sub="CHINA'S FIRST") if t < t24 - 0.2 else None
    chip(ctx, "SIMPLER RULES FOR FOREIGN FACTORIES", W / 2, 200, P(t, wt(23, "simpler") - 0.2, wt(23, "simpler") + 0.2) * (1 - P(t, t24 - 0.3, t24)), size=28)
    yr = int(mix(1980, 2023, gp))
    if t > t24 - 0.3:
        a = P(t, t24 - 0.3, t24 + 0.1)
        font(ctx, 120, "Black"); text(ctx, str(yr), W - 100, 880, A_(WHITE, 0.3 * a), align="right")
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.6 * a); rrect(ctx, W / 2 - 560, 190, 1120, 240, 30); ctx.fill()
        op = P(t, wt(24, "three") - 0.2, wt(24, "yuan") + 0.3)
        odometer(ctx, "3.46", W / 2 - 40, 330, 150, AMBER2, op, align="right")
        font(ctx, 64, "Black"); text(ctx, "trillion yuan", W / 2 - 10, 330, A_(WHITE, P(t, wt(24, "trillion") - 0.1, wt(24, "trillion") + 0.3)))
        font(ctx, 28, "Bold"); text(ctx, "SHENZHEN'S OUTPUT OF GOODS AND SERVICES IN 2023", W / 2, 400, A_(WHITE, P(t, wt(24, "goods") - 0.2, wt(24, "goods") + 0.3)), align="center", spacing=2)
        src_tag(ctx, "Source: Shenzhen Municipal Government profile", a)
ev(L(20) - 0.2, "gearin", 0.9); ev(L(21) - 0.1, "whoosh", 0.4); ev(wt(21, "open") - 0.5, "keyturn", 1.0); ev(wt(21, "open") - 0.1, "unlock", 1.0)
SHAKE.append((wt(21, "open"), 0.3)); ev(wt(21, "seventy") - 0.1, "stamp", 0.7)
ev(L(22), "pin", 0.6); ev(wt(22, "special") - 0.05, "stamp", 0.8)
for k in range(3): ev(wt(23, "foreign") - 0.2 + 0.25 * k, "clunk", 0.5)
ev(wt(24, "by") - 0.3, "build", 1.0); ev(wt(24, "three") - 0.2, "roll", 0.6)

# =========================================================== G  gear 3: roads, power and ports (25-30)
def scene_ports(ctx, t):
    card_mix(ctx, t, L(25), LE(25) + 0.35, 2, _ports)
def _ports(ctx, t):
    t26, t27, t28, t29, t30 = [L(i) for i in range(26, 31)]
    if t < t27 - 0.2:
        ctx.save(); cam(ctx, t, [(LE(25), 1.2, 600, 640), (LE(26) + 0.2, 1.0, 960, 600, eio)])
        factory(ctx, 300, 760, 110, 1.0, t, 1.0, lit=0.5)
        ctx.set_source_rgba(*hexc("2A3550")[:3], 1); ctx.rectangle(-200, 760, W + 400, 110); ctx.fill()
        for k in range(30):
            x = (k * 140 - t * 600) % (W + 400) - 200
            ctx.set_source_rgba(*AMBER2[:3], 0.8); ctx.rectangle(x, 812, 70, 6); ctx.fill()
        for k in range(3):
            x = (500 + k * 520 + t * 420) % (W + 600) - 300
            motion_trail(ctx, lambda X, Y, A: truck(ctx, X, Y, 95, A, CCOLS4[k % len(CCOLS4)]), x - 110, 810, x, 810, 5, 1.0)
        # a crane-free port: stacked boxes at the far right
        for r in range(4):
            for c in range(3):
                box(ctx, 1640 + c * 70, 740 - r * 36, 66, 32, CCOLS4[(r + c) % 6], 1.0)
        kwords(ctx, "A factory is only as fast", W / 2, 300, t, t26, 76, WHITE, weight="Black")
        kwords(ctx, "as the road that leaves it", W / 2, 400, t, wt(26, "as", 1) - 0.05, 76, AMBER2, weight="Black")
        ctx.restore(); return
    if t < t30 - 0.25:
        keys = [(t27 - 0.2, 1.1, 960, 560), (t28, 1.0, 960, 540), (t28 + 0.2, 1.0, 960, 540), (t28 + 0.7, 1.15, 900, 560, eo5), (t29, 1.15, 900, 560), (t29 + 0.5, 1.0, 960, 540, eio)]
        ctx.save(); cam(ctx, t, keys)
        sp = P(t, t27 - 0.2, t27 + 0.5, eback)
        hand = max(0, t - t28) % 1.0 if t > t28 else 0
        ctx.save(); ctx.translate(700, 560); SC(ctx, clamp(sp, 0, 1.06)); ctx.translate(-700, -560)
        stopwatch(ctx, 700, 560, 230, hand, clamp(sp), TEAL); ctx.restore()
        # boxes drop on to a pile, two every second
        if t > t28 - 0.1:
            n = int((t - t28) * 2) + 1
            for k in range(min(n, 24)):
                td = t28 + k * 0.5; u = P(t, td, td + 0.35, lambda x: x * x)
                c, r = k % 4, k // 4
                x = 1180 + c * 120; y = mix(-60, 860 - r * 52, u)
                box(ctx, x, y, 112, 48, CCOLS4[k % 6], 1.0)
            chip(ctx, "NEARLY 2 EVERY SECOND", 1360, 330, P(t, t28, t28 + 0.4), col=TEAL, size=30, tcol=WHITE)
        op = P(t, wt(27, "fifty") - 0.2, wt(27, "million") + 0.4)
        if op > 0 and t < t28 + 0.2:
            odometer(ctx, "55,000,000+", 1400, 520, 96, AMBER2, op)
            font(ctx, 28, "Bold"); text(ctx, "CONTAINERS AT SHANGHAI, 2025", 1400, 580, A_(WHITE, op), align="center", spacing=2)
        ctx.restore()
        if t > t29 - 0.2:
            a = P(t, t29 - 0.2, t29 + 0.2)
            ctx.set_source_rgba(0.02, 0.04, 0.09, 0.93 * a); ctx.paint()
            font(ctx, 30, "Bold"); text(ctx, "BUSIEST CONTAINER PORT IN THE WORLD, YEAR AFTER YEAR", W / 2, 360, A_(WHITE, a), align="center", spacing=3)
            for k in range(16):
                q = P(t, wt(29, "sixteen") - 0.4 + k * 0.05, wt(29, "sixteen") - 0.1 + k * 0.05, eback)
                x = W / 2 - 7.5 * 104 + k * 104; y = 520
                ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
                ctx.set_source_rgba(*TEAL[:3], 0.2 * clamp(q)); rrect(ctx, x - 44, y - 50, 88, 100, 12); ctx.fill()
                tick_mark(ctx, x, y, 54, clamp(q), TEAL); ctx.restore()
            slam(ctx, "16 YEARS IN A ROW", W / 2, 700, t, wt(29, "row") - 0.1, 84, AMBER2)
        src_tag(ctx, "Source: Shanghai Municipal Government, 7 Jan 2026", P(t, t27, t27 + 0.4))
        return
    # Shanghai vs Jawaharlal Nehru Port: one box = 1 million containers
    ctx.save(); cam(ctx, t, [(t30 - 0.25, 1.1, 960, 560), (t30 + 1.0, 1.0, 960, 540, eo3), (wt(30, "seven") - 0.2, 1.0, 960, 540), (wt(30, "seven") + 0.5, 1.08, 1100, 600, eo5), (LE(30) + 0.5, 1.08, 1100, 600)])
    base = 900
    for col_i, (cx, val, code, lab, t0) in enumerate(((640, 55.0, "cn", "SHANGHAI, 2025", t30 - 0.2), (1300, 7.3, "in", "JAWAHARLAL NEHRU PORT, 2024-25", wt(30, "seven") - 0.3))):
        n = val; fulls = int(n); frac = n - fulls
        for k in range(fulls + 1):
            w_ = 1.0 if k < fulls else frac
            if w_ <= 0: continue
            c, r = k % 5, k // 5
            q = P(t, t0 + k * 0.025, t0 + 0.3 + k * 0.025, eo3)
            if q <= 0: continue
            x = cx - 2 * 74 + c * 74; y = base - 22 - r * 40 - (1 - q) * 300
            box(ctx, x - (1 - w_) * 33, y, 70 * w_, 36, CCOLS4[(k + col_i) % 6] if col_i == 0 else IND, clamp(q * 2))
        top = base - 40 * math.ceil(n / 5) - 50
        flag_circle(ctx, code, cx, top - 50, 34, P(t, t0 + 0.2, t0 + 0.6))
        odometer(ctx, ("55" if col_i == 0 else "7.3") + " MILLION", cx, top - 110, 54, WHITE, P(t, t0 + 0.2, t0 + 1.2))
        font(ctx, 24, "Bold"); text(ctx, lab, cx, base + 50, A_(MUTED, P(t, t0, t0 + 0.4)), align="center", spacing=2)
    ctx.restore()
    chip(ctx, "ONE BOX = 1 MILLION CONTAINERS", W / 2, 150, P(t, t30, t30 + 0.4), size=26)
    src_tag(ctx, "Source: Shanghai govt (Jan 2026); JNPA Administration Report 2024-25", P(t, t30, t30 + 0.4))
ev(L(25) - 0.2, "gearin", 0.9); ev(LE(25), "truck", 0.9); ev(L(26) + 0.5, "truck", 0.6)
ev(L(27) - 0.2, "whoosh", 0.5); ev(wt(27, "fifty") - 0.2, "roll", 0.6)
for k in range(int((L(29) - L(28)) * 2) + 1): ev(L(28) + k * 0.5 + 0.3, "boxdrop", 0.45)
for k in range(int((L(29) - L(28)))): ev(L(28) + k, "swatch", 0.5)
ev(L(29) - 0.2, "whoosh", 0.4); ev(wt(29, "sixteen") - 0.4, "cascade", 0.6); boom_at(wt(29, "row") - 0.1, 0.4, 0.6)
ev(L(30) - 0.2, "boxes", 0.9); ev(wt(30, "seven") - 0.3, "boxes", 0.5)

# =========================================================== H  gear 4: the world market (31-34)
def scene_market(ctx, t):
    card_mix(ctx, t, L(31), LE(31) + 0.35, 3, _market)
def _market(ctx, t):
    t32, t33, t34 = L(32), L(33), L(34)
    if t < t34 - 0.25:
        ctx.save(); cam(ctx, t, [(LE(31), 1.15, 960, 520), (t32 + 1.2, 1.0, 960, 540, eo3), (t33 - 0.2, 1.0, 960, 540), (LE(33) + 0.3, 0.92, 960, 540, eio)])
        sp = P(t, wt(32, "eleventh") - 0.3, wt(32, "eleventh") + 0.15)
        seal(ctx, 960, 470, 230, sp, "WORLD TRADE ORGANIZATION", "MEMBER", "SINCE 11 DEC 2001")
        flag_circle(ctx, "cn", 960, 760, 46, P(t, wt(32, "china") - 0.2, wt(32, "china") + 0.2))
        dp = P(t, wt(32, "group") - 0.2, wt(32, "group") + 0.3)
        if dp > 0:
            font(ctx, 34, "Bold"); text(ctx, "The group that sets the rules of trade between its members", W / 2, 880, A_(WHITE, dp), align="center")
        # arrows fan out to the world (line 33)
        ap = P(t, t33 - 0.1, t33 + 1.0)
        for k in range(10):
            an = -math.pi + k * math.pi / 9 + 0.0
            q = P(t, t33 - 0.1 + k * 0.05, t33 + 0.6 + k * 0.05, eo3)
            ex, ey = 960 + 820 * math.cos(an), 470 + 520 * math.sin(an) * 0.9
            arrow(ctx, 960 + 260 * math.cos(an), 470 + 260 * math.sin(an), ex, ey, q, A_(AMBER2, 0.9), lw=5, head=20, curve=0.08)
        chip(ctx, "EASIER AND MORE CERTAIN", W / 2, 980, P(t, wt(33, "easier") - 0.2, wt(33, "easier") + 0.2), size=30)
        ctx.restore(); return
    # exports: more than four times between 2000 and 2007
    ctx.save(); cam(ctx, t, [(t34 - 0.25, 1.1, 960, 560), (LE(34) + 0.6, 1.0, 960, 540, eo3)])
    base = 860
    b1 = P(t, wt(34, "two") - 0.2, wt(34, "two") + 0.3, eback)
    b2 = P(t, wt(34, "seven") - 0.2, wt(34, "seven") + 0.7, eback)
    for x, h, p, lab in ((760, 110, b1, "2000"), (1160, 470, b2, "2007")):
        if p <= 0: continue
        hh = h * clamp(p, 0, 1.05)
        g = cairo.LinearGradient(0, base - hh, 0, base); g.add_color_stop_rgba(0, *AMBER2[:3], 1); g.add_color_stop_rgba(1, *AMBER[:3], 0.8)
        rrect(ctx, x - 90, base - hh, 180, hh, 10); ctx.set_source(g); ctx.fill()
        font(ctx, 34, "Black"); text(ctx, lab, x, base + 56, A_(WHITE, clamp(p)), align="center")
    if b2 > 0.5:
        arrow(ctx, 860, base - 140, 1060, base - 470, P(t, wt(34, "seven"), wt(34, "seven") + 0.6), A_(WHITE, 0.9), lw=6, curve=-0.25)
        slam(ctx, "MORE THAN 4x", 1460, 420, t, wt(34, "seven") + 0.3, 80, AMBER2)
    font(ctx, 30, "Bold"); text(ctx, "CHINA'S EXPORTS", W / 2, 250, A_(WHITE, P(t, t34, t34 + 0.4)), align="center", spacing=4)
    ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(560, base, 800, 3); ctx.fill()
    ctx.restore()
    src_tag(ctx, "Source: NITI Aayog (Aug 2026)", P(t, t34, t34 + 0.4))
ev(L(31) - 0.2, "gearin", 0.9); ev(wt(32, "eleventh") - 0.05, "seal", 1.0); SHAKE.append((wt(32, "eleventh") + 0.05, 0.5))
ev(wt(32, "group") - 0.2, "type", 0.4); ev(L(33) - 0.1, "whooshup", 0.7)
ev(wt(34, "two") - 0.2, "pop", 0.5); ev(wt(34, "seven") - 0.2, "rise", 0.7); boom_at(wt(34, "seven") + 0.3, 0.4, 0.6)

# =========================================================== I  all four gears, then the split-flap board (35-39)
BOARD = [("1", "cn", "CHINA", "14.4%", 14.4, 36, "china"), ("2", "us", "USA", " 8.3%", 8.3, 37, "united"), ("3", "de", "GERMANY", " 6.7%", 6.7, 37, "germany"),
         ("18", "vn", "VIETNAM", " 1.8%", 1.8, 38, "vietnam"), ("19", "in", "INDIA", " 1.7%", 1.7, 39, "india")]
def scene_board(ctx, t):
    t35, t36 = L(35), L(36)
    if t < t36 - 0.25:
        ctx.save(); cam(ctx, t, [(t35 - 0.3, 1.2, 960, 560), (LE(35) + 0.3, 1.0, 960, 560, eo3)])
        th = gear_theta(t, [(t35 - 0.2, 0.3), (t35 + 0.6, 5.0)])
        gears4(ctx, t, 960, 580, 150, th, [1, 1, 1, 1], 1.0, labels=True, glows=[0.4] * 4)
        ctx.restore()
        light_sweep(ctx, P(t, t35 + 0.2, t35 + 1.1), AMBER, 0.3)
        return
    ctx.save(); cam(ctx, t, [(t36 - 0.25, 1.1, 960, 520), (t36 + 1.0, 1.0, 960, 540, eo3), (L(38) - 0.2, 1.0, 960, 540), (L(39) + 0.4, 1.04, 960, 600, eio), (LE(39) + 0.5, 1.05, 960, 600)])
    x0 = 330; cw, ch, gap = 46, 70, 6
    rp = P(t, t36 - 0.25, t36 + 0.3, eo5)
    ctx.set_source_rgba(0.03, 0.05, 0.1, 0.95 * rp); rrect(ctx, x0 - 50, 170, 1340, 800, 26); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.08 * rp); ctx.set_line_width(2); rrect(ctx, x0 - 50, 170, 1340, 800, 26); ctx.stroke()
    flap_text(ctx, "TOP SELLERS OF GOODS 2025", x0, 210, 36, 54, 5, t, t36 - 0.1, rp, AMBER2, per=0.025, cycles=5, seed=3)
    for k, (rk, code, name, pct, v, li, w_) in enumerate(BOARD):
        y = 330 + k * 120 + (40 if k >= 3 else 0)
        t0 = wt(li, w_) - 0.25
        if k >= 3 and t > t0 - 0.6:
            font(ctx, 40, "Black"); text(ctx, ". . .", x0 + 60, 590, A_(MUTED, P(t, wt(38, "vietnam") - 0.8, wt(38, "vietnam") - 0.4)))
        if t < t0: continue
        a = P(t, t0, t0 + 0.2)
        flap_text(ctx, rk.rjust(2), x0, y, cw, ch, gap, t, t0, a, MUTED, seed=k)
        flag(ctx, code, x0 + 130, y + 10, 66, a)
        flap_text(ctx, name.ljust(8), x0 + 230, y, cw, ch, gap, t, t0 + 0.05, a, WHITE, seed=k + 9)
        end = flap_text(ctx, pct, x0 + 680, y, cw, ch, gap, t, t0 + 0.15, a, AMBER2 if k != 4 else IND, seed=k + 20)
        bp = P(t, end - 0.1, end + 0.6, eo3)
        ctx.set_source_rgba(*(IND if code == "in" else AMBER)[:3], 0.85 * a); rrect(ctx, x0 + 980, y + 18, max(6, 22 * v * bp), 34, 8); ctx.fill()
    hp = P(t, LE(39) - 0.1, LE(39) + 0.3)
    if hp > 0:
        ctx.set_source_rgba(*IND[:3], 0.9 * hp); ctx.set_line_width(4); rrect(ctx, x0 - 20, 330 + 4 * 120 + 40 - 12, 1290, ch + 24, 14); ctx.stroke()
    ctx.restore()
    src_tag(ctx, "Source: WTO Global Trade Outlook, Oct 2026 (merchandise exports)", P(t, t36, t36 + 0.4))
ev(L(35) - 0.2, "gearfast", 1.0); ev(L(35) + 0.6, "riser", 0.5)
ev(L(36) - 0.2, "flap", 0.8)
for rk, code, name, pct, v, li, w_ in BOARD: ev(wt(li, w_) - 0.25, "flap", 0.9)
ev(LE(39), "ding", 0.4)

# =========================================================== J  poverty: close to 800 million (40-41)
_pp = np.random.default_rng(21).random((48, 3))
def scene_poverty(ctx, t):
    t40, t41 = L(40), L(41)
    ctx.save(); cam(ctx, t, [(t40 - 0.3, 1.1, 960, 600), (wt(40, "eight") + 0.6, 1.0, 960, 540, eo3), (LE(41) + 0.6, 1.04, 960, 540)])
    ly = 760
    ctx.set_source_rgba(*CORAL[:3], 0.12); ctx.rectangle(-200, ly, W + 400, 400); ctx.fill()
    ctx.set_source_rgba(*CORAL[:3], 0.8); ctx.set_line_width(4); ctx.set_dash([20, 14]); ctx.move_to(-200, ly); ctx.line_to(W + 200, ly); ctx.stroke(); ctx.set_dash([])
    font(ctx, 24, "Bold"); text(ctx, "EXTREME POVERTY LINE", 120, ly + 40, A_(CORAL, P(t, t40, t40 + 0.5)), spacing=3)
    rp = P(t, wt(40, "fell") - 0.3, wt(40, "million") + 0.6)
    for k, (x, d, s) in enumerate(_pp):
        u = P(t, mix(wt(40, "fell") - 0.3, wt(40, "million"), x * 0.9) , mix(wt(40, "fell") - 0.3, wt(40, "million"), x * 0.9) + 0.9, eio)
        px = 140 + (k % 24) * 70 + 18 * math.sin(k)
        py = mix(ly + 90 + (k // 24) * 80, ly - 160 - (k // 24) * 80 - 60 * d, u)
        person(ctx, px, py, 22, mixc(hexc("9E5A5E"), AMBER2, u), P(t, t40 - 0.2 + k * 0.01, t40 + 0.3 + k * 0.01))
    op = P(t, wt(40, "eight") - 0.3, wt(40, "million") + 0.4)
    if op > 0:
        odometer(ctx, "800", 820, 300, 180, AMBER2, op, align="right")
        font(ctx, 84, "Black"); text(ctx, "million", 860, 300, A_(WHITE, P(t, wt(40, "million") - 0.1, wt(40, "million") + 0.3)))
        font(ctx, 30, "Bold"); text(ctx, "FEWER PEOPLE IN EXTREME POVERTY IN CHINA, OVER 40 YEARS (CLOSE TO)", W / 2, 380, A_(WHITE, op), align="center", spacing=2)
    for k, (lab, w_) in enumerate((("INDUSTRY", "industry"), ("MOVE TO CITIES", "cities"))):
        chip(ctx, lab, 760 + k * 400, 900, P(t, wt(41, w_) - 0.2, wt(41, w_) + 0.2), col=GREEN, size=34, tcol=WHITE)
    ctx.restore()
    flag_circle(ctx, "cn", W - 120, 140, 26, P(t, t40, t40 + 0.4))
    src_tag(ctx, "Source: World Bank press release, 1 Apr 2022", P(t, t40, t40 + 0.5))
ev(L(40) - 0.3, "whoosh", 0.5); ev(wt(40, "fell") - 0.3, "rise", 0.8); ev(wt(40, "eight") - 0.3, "roll", 0.7)
boom_at(wt(40, "million") + 0.1, 0.4, 0.6); ev(wt(41, "industry") - 0.2, "pop", 0.5); ev(wt(41, "cities") - 0.2, "pop", 0.5)

# =========================================================== K  India: the treadmill (42-48)
CH = (1020, 300, 760, 520)     # chart x, y, w, h  (0 to 35 percent)
def chx(yr): return CH[0] + (yr - 1990) / 35 * CH[2]
def chy(v): return CH[1] + CH[3] - v / 35 * CH[3]
IN_MAN = [(1990, 16.60), (2000, 15.93), (2010, 17.03), (2015, 15.58), (2020, 14.12), (2025, 13.47)]
def scene_india(ctx, t):
    t42, t43, t44, t45, t46, t47, t48 = [L(i) for i in range(42, 49)]
    if t < t44 - 0.25:
        ctx.save(); cam(ctx, t, [(t42 - 0.3, 1.15, 960, 540), (t43 + 1.2, 1.0, 960, 540, eo3)])
        ip = P(t, t42 - 0.2, t42 + 0.5, eback)
        country_shape(ctx, "356", 620, 560, 560, IND, 0.9 * clamp(ip))
        flag_circle(ctx, "in", 620, 900, 40, clamp(ip))
        kwords(ctx, "Where does India stand?", 1340, 330, t, t42, 66, WHITE, weight="Black")
        op = P(t, wt(43, "opened") - 0.3, wt(43, "opened") + 0.3, eback)
        padlock(ctx, 1340, 560, 180, clamp(P(t, wt(43, "economy") - 0.2, wt(43, "economy") + 0.3, eback)), clamp(op), col=IND)
        stamp(ctx, "1991", 1340, 860, t, wt(43, "nineteen") - 0.1, size=80, col=AMBER, rot=-0.05)
        ctx.restore(); return
    keys = [(t44 - 0.25, 1.15, 560, 620), (t45 - 0.2, 1.0, 960, 560, eio), (t47 - 0.2, 1.0, 960, 560), (t47 + 0.5, 1.25, 560, 640, eo5), (LE(47) - 0.4, 1.25, 560, 640), (t48 + 0.2, 1.0, 960, 560, eio)]
    ctx.save(); cam(ctx, t, keys)
    base = 860
    treadmill(ctx, 520, base, 640, t, 520, 1.0)
    runner(ctx, 470, base - 12, 1.25, t * 11, WHITE, 1.0, lean=0.3)
    tag(ctx, 470, base - 330, 230, 64, 0.04 * math.sin(t * 3), IND, 1.0, txt=None, string=0)
    font(ctx, 24, "Black"); text(ctx, "INDIA'S FACTORIES", 470, base - 280, A_(INK, 1.0), align="center")
    # speed lines behind the runner, but the runner does not move forward
    for k in range(5):
        y = base - 220 + k * 36; x = 340 - ((t * 700 + k * 90) % 220)
        ctx.set_source_rgba(1, 1, 1, 0.16); ctx.set_line_width(3); ctx.move_to(x, y); ctx.line_to(x - 70, y); ctx.stroke()
    sp = P(t, wt(47, "same") - 0.2, wt(47, "place") + 0.2)
    chip(ctx, "SAME PLACE", 520, base + 110, sp, col=CORAL, size=34, tcol=WHITE)
    # chart
    cp = P(t, t45 - 0.2, t45 + 0.4)
    cfade = 1 - P(t, t47, t47 + 0.5) * (1 - P(t, LE(47) - 0.4, t48 + 0.2))
    if cp > 0:
        ctx.push_group()
        ctx.set_source_rgba(1, 1, 1, 0.12 * cp); ctx.set_line_width(2)
        for v in (0, 10, 20, 30):
            ctx.move_to(CH[0], chy(v)); ctx.line_to(CH[0] + CH[2], chy(v)); ctx.stroke()
            font(ctx, 20, "Bold"); text(ctx, f"{v}%", CH[0] - 16, chy(v) + 7, A_(MUTED, cp), align="right")
        for yr in (1990, 2000, 2010, 2025):
            text(ctx, str(yr), chx(yr), CH[1] + CH[3] + 36, A_(MUTED, cp), align="center")
        font(ctx, 24, "Bold"); text(ctx, "MANUFACTURING, % OF GDP", CH[0], CH[1] - 30, A_(WHITE, cp), spacing=2)
        dp = P(t, wt(45, "seventeen") - 0.2, wt(46, "thirteen") + 0.3, lambda x: x)
        pts = [(chx(y), chy(v)) for y, v in IN_MAN]
        nseg = dp * (len(pts) - 1)
        ctx.set_source_rgba(*IND[:3], 1); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(*pts[0])
        for k in range(1, len(pts)):
            f = clamp(nseg - (k - 1))
            if f <= 0: break
            ctx.line_to(mix(pts[k - 1][0], pts[k][0], f), mix(pts[k - 1][1], pts[k][1], f))
        ctx.stroke()
        for k, (x, y) in enumerate(pts):
            if nseg >= k - 0.01:
                ctx.set_source_rgba(*IND[:3], 1); ctx.arc(x, y, 9, 0, 6.283); ctx.fill()
        odometer(ctx, "16.6%", pts[0][0] + 10, pts[0][1] - 30, 44, WHITE, P(t, wt(45, "seventeen") - 0.2, wt(45, "seventeen") + 0.5), align="left")
        odometer(ctx, "13.5%", pts[-1][0], pts[-1][1] + 60, 44, IND, P(t, wt(46, "thirteen") - 0.2, wt(46, "thirteen") + 0.5))
        hp = P(t, wt(48, "twenty") - 0.3, wt(48, "twenty") + 0.4)
        if hp > 0:
            ctx.set_source_rgba(*CHN[:3], hp); ctx.set_line_width(5); ctx.set_dash([16, 10])
            ctx.move_to(chx(2004), chy(24.73)); ctx.line_to(mix(chx(2004), chx(2025), hp), chy(24.73)); ctx.stroke(); ctx.set_dash([])
            flag_circle(ctx, "cn", chx(2025) + 40, chy(24.73), 22, hp)
            odometer(ctx, "24.7%", chx(2025) - 10, chy(24.73) - 26, 44, WHITE, hp, align="right")
            font(ctx, 20, "Bold"); text(ctx, "CHINA, 2025", chx(2004), chy(24.73) - 20, A_(MUTED, hp))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(cfade)
    ctx.restore()
    src_tag(ctx, "Source: World Bank WDI, manufacturing value added (via Our World in Data, Jul 2026)", P(t, t45, t45 + 0.4))
ev(L(42) - 0.2, "whoosh", 0.5); ev(wt(43, "opened") - 0.3, "keyturn", 0.6); ev(wt(43, "economy") - 0.2, "unlock", 0.8); ev(wt(43, "nineteen") - 0.1, "stamp", 0.7)
ev(L(44) - 0.25, "tread", 1.0); ev(L(45) - 0.2, "draw", 0.5); ev(wt(46, "thirteen") - 0.2, "drop", 0.6)
ev(L(47), "tread", 0.8); ev(wt(47, "same") - 0.2, "hit", 0.6); ev(wt(48, "twenty") - 0.3, "draw", 0.5)

# =========================================================== L  jobs: an abacus of 100 workers (49-50)
def scene_jobs(ctx, t):
    t49, t50 = L(49), L(50)
    ctx.save(); cam(ctx, t, [(t49 - 0.3, 1.15, 860, 540), (t50 + 0.6, 1.0, 960, 540, eo3), (LE(50) + 0.4, 1.04, 960, 540)])
    ap = P(t, t49 - 0.2, t49 + 0.5, eo5)
    g1 = P(t, wt(50, "forty") - 0.2, wt(50, "agriculture") + 0.2, eio); g2 = P(t, wt(50, "twelve") - 0.2, wt(50, "manufacturing") + 0.2, eio)
    abacus(ctx, 300, 200, 880, 700, [(43, g1), (12, g2)], ap)
    kwords(ctx, "Jobs tell a similar story", 1520, 280, t, t49, 46, WHITE, weight="Black")
    for k, (num, lab, col, p, w_) in enumerate(((43, "IN AGRICULTURE", GREEN, g1, "forty"), (12, "IN MANUFACTURING", AMBER, g2, "twelve"), (45, "IN ALL OTHER WORK", SLATE, g2, "manufacturing"))):
        q = P(t, wt(50, w_) - 0.1, wt(50, w_) + 0.4)
        if q <= 0: continue
        y = 430 + k * 150
        odometer(ctx, str(num), 1320, y, 100, col if k < 2 else MUTED, q, align="left")
        font(ctx, 28, "Bold"); text(ctx, lab, 1470, y - 10, A_(WHITE, q), spacing=2)
        text(ctx, "OF EVERY 100", 1470, y + 26, A_(MUTED, q), spacing=2)
    ctx.restore()
    flag_circle(ctx, "in", W - 120, 140, 26, P(t, t50, t50 + 0.4))
    src_tag(ctx, "Source: MoSPI, PLFS Annual Report 2025 (Mar 2026)", P(t, t50, t50 + 0.4))
ev(L(49) - 0.2, "whoosh", 0.5)
for k in range(9): ev(wt(50, "forty") - 0.2 + k * 0.12, "bead", 0.5)
for k in range(5): ev(wt(50, "twelve") - 0.2 + k * 0.12, "bead", 0.5)

# =========================================================== M  phones: one gear turning faster (51-57)
def phone_icon(ctx, cx, cy, s, col, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - s * 0.5, cy - s, s, s * 2, s * 0.18); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.85 * a); rrect(ctx, cx - s * 0.4, cy - s * 0.85, s * 0.8, s * 1.6, s * 0.08); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12 * a); rrect(ctx, cx - s * 0.4, cy - s * 0.85, s * 0.35, s * 1.6, s * 0.08); ctx.fill()

def scene_phones(ctx, t):
    t51, t52, t53, t54, t55, t56, t57 = [L(i) for i in range(51, 58)]
    if t < t53 - 0.25:
        ctx.save(); cam(ctx, t, [(t51 - 0.3, 1.2, 960, 540), (t52, 1.0, 960, 540, eo3), (LE(52) + 0.3, 1.05, 960, 540)])
        th = gear_theta(t, [(t51, 0.2), (wt(51, "faster") - 0.2, 0.4), (wt(51, "faster") + 0.4, 5.0)])
        glow(ctx, 760, 540, 420, IND, 0.25 * P(t, wt(51, "faster") - 0.2, wt(51, "faster") + 0.3))
        gear(ctx, 760, 540, 230, 14, th, IND, P(t, t51 - 0.2, t51 + 0.3), lit=1.0)
        for k in range(6):
            an = th * 0 + k * 1.05 + t * 3
            q = P(t, wt(51, "faster"), wt(51, "faster") + 0.3)
            ctx.set_source_rgba(1, 1, 1, 0.25 * q); ctx.set_line_width(5); ctx.arc(760, 540, 290 + k * 6, an, an + 0.6); ctx.stroke()
        pp = P(t, t52 - 0.1, t52 + 0.4, eback)
        if pp > 0:
            ctx.save(); ctx.translate(1340, 540); ctx.rotate(0.12 * (1 - clamp(pp))); SC(ctx, clamp(pp, 0, 1.1)); ctx.translate(-1340, -540)
            phone_icon(ctx, 1340, 540, 160, hexc("D9E1EE"), clamp(pp)); ctx.restore()
            kwords(ctx, "Mobile phones", 1340, 900, t, t52 + 0.1, 64, WHITE, weight="Black")
        ctx.restore(); return
    if t < t55 - 0.25:
        keys = [(t53 - 0.25, 1.4, 560, 760), (wt(53, "eighteen") + 0.5, 1.4, 560, 760), (t54 + 0.3, 1.0, 960, 540, eio), (wt(54, "exported") - 0.3, 1.0, 960, 540), (wt(54, "exported") + 0.4, 1.08, 1200, 560, eo5), (LE(54) + 0.3, 1.08, 1200, 560)]
        ctx.save(); cam(ctx, t, keys)
        base = 900
        p1 = P(t, wt(53, "eighteen") - 0.2, wt(53, "eighteen") + 0.4, eback)
        phone_icon(ctx, 560, base - 40, 34 * clamp(p1, 0, 1.1), hexc("D9E1EE"), clamp(p1))
        font(ctx, 26, "Bold"); text(ctx, "2014-15", 560, base + 50, A_(MUTED, clamp(p1)), align="center", spacing=2)
        chip(ctx, "₹18,000 CRORE", 560, base - 140, clamp(p1), size=28, col=SLATE, tcol=WHITE)
        n = 30.3; ex = 11.1      # one phone = ₹18,000 crore of production
        gp = P(t, wt(54, "five") - 0.3, wt(54, "five") + 1.0)
        shown = n * gp
        for k in range(31):
            f = clamp(shown - k)
            if f <= 0: break
            c, r = k % 5, k // 5
            x = 1060 + c * 80; y = base - 40 - r * 92
            col = AMBER if k < ex * P(t, wt(54, "exported") - 0.2, wt(54, "exported") + 0.6) and k < 11 else hexc("D9E1EE")
            if k == 11: col = mixc(hexc("D9E1EE"), AMBER, 0.1 * P(t, wt(54, "exported"), wt(54, "exported") + 0.5))
            ctx.save(); ctx.translate(x, y); SC(ctx, f if k == 30 else eback(f) if f < 1 else 1.0); ctx.translate(-x, -y)
            phone_icon(ctx, x, y, 34, col, clamp(f * 2)); ctx.restore()
        if gp > 0:
            odometer(ctx, "₹5.45 LAKH CRORE", 1220, 310, 60, WHITE, gp)
            font(ctx, 26, "Bold"); text(ctx, "2024-25", 1220, base + 50, A_(MUTED, gp), align="center", spacing=2)
        xp = P(t, wt(54, "exported") - 0.1, wt(54, "exported") + 0.4)
        chip(ctx, "EXPORTED: ABOUT ₹2 LAKH CRORE", 1700, 620, xp, size=26)
        ctx.restore()
        chip(ctx, "ONE PHONE ICON = ₹18,000 CRORE OF PHONES MADE", W / 2, 150, P(t, wt(54, "five") - 0.3, wt(54, "five") + 0.2), size=24)
        src_tag(ctx, "Source: Ministry of Electronics and IT, via PIB (1 Apr 2026)", P(t, t53, t53 + 0.4))
        return
    # PLI: 14 sectors
    ctx.save(); cam(ctx, t, [(t55 - 0.25, 1.1, 960, 540), (t56 + 0.3, 1.0, 960, 540, eo3), (t57, 1.0, 960, 540), (LE(57) + 0.4, 1.05, 960, 500)])
    kwords(ctx, "Production Linked Incentive schemes", W / 2, 200, t, wt(55, "production") - 0.1, 56, WHITE, weight="Black", hi={0, 1, 2}, hicol=AMBER2)
    for k in range(14):
        q = P(t, wt(55, "fourteen") - 0.4 + k * 0.04, wt(55, "fourteen") - 0.1 + k * 0.04, eback)
        c, r = k % 7, k // 7
        x = 420 + c * 180; y = 400 + r * 170
        ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.1)); ctx.translate(-x, -y)
        lit = P(t, wt(56, "pay") - 0.1 + k * 0.05, wt(56, "pay") + 0.2 + k * 0.05)
        ctx.set_source_rgba(*mixc(SLATE, IND, lit)[:3], 0.3 + 0.5 * clamp(q)); rrect(ctx, x - 70, y - 60, 140, 120, 18); ctx.fill()
        icon(ctx, "factory", x, y - 10, 46, WHITE, clamp(q))
        font(ctx, 20, "Black"); text(ctx, f"SECTOR {k + 1}", x, y + 46, A_(WHITE, clamp(q)), align="center")
        ctx.restore()
        if t > wt(56, "pay") - 0.3:
            u = P(t, wt(56, "pay") - 0.3 + k * 0.05, wt(56, "pay") + 0.4 + k * 0.05, eio)
            if 0 < u < 1:
                rtext(ctx, "₹", mix(W / 2, x, u), mix(1000, y - 40, u), A_(AMBER2, 1 - u * 0.3), align="center")
    chip(ctx, "SINCE 2020  ·  14 SECTORS", W / 2, 290, P(t, wt(55, "since") - 0.1, wt(55, "since") + 0.3), size=28)
    chip(ctx, "EXTRA PAY FOR MAKING MORE IN INDIA", W / 2, 790, P(t, wt(56, "pay") - 0.1, wt(56, "pay") + 0.3), col=IND, size=30, tcol=WHITE)
    vp = P(t, wt(57, "two") - 0.3, wt(57, "investment") + 0.2)
    if vp > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.85 * P(t, t57 - 0.1, t57 + 0.3)); ctx.paint()
        odometer(ctx, "₹2.58", W / 2 - 30, 520, 170, AMBER2, vp, align="right")
        font(ctx, 72, "Black"); text(ctx, "lakh crore", W / 2, 520, A_(WHITE, P(t, wt(57, "lakh") - 0.1, wt(57, "lakh") + 0.3)))
        font(ctx, 30, "Bold"); text(ctx, "OF INVESTMENT UNDER THE SCHEMES, BY 30 JUNE 2026", W / 2, 610, A_(WHITE, P(t, wt(57, "investment") - 0.2, wt(57, "investment") + 0.3)), align="center", spacing=2)
        font(ctx, 26, "Medium"); text(ctx, "Government figure", W / 2, 660, A_(MUTED, vp), align="center")
    ctx.restore()
    src_tag(ctx, "Source: PIB Backgrounder on PLI, 13 Nov 2026", P(t, t55, t55 + 0.4))
ev(L(51) - 0.2, "gearin", 0.7); ev(wt(51, "faster") - 0.2, "gearfast", 1.0); ev(L(52) - 0.1, "pop", 0.6)
ev(wt(53, "eighteen") - 0.2, "pop", 0.6); ev(L(54), "whoosh", 0.5); ev(wt(54, "five") - 0.3, "phones", 1.0); ev(wt(54, "exported") - 0.1, "ding", 0.5)
ev(wt(55, "production") - 0.1, "type", 0.4); ev(wt(55, "fourteen") - 0.4, "cascade", 0.6); ev(wt(56, "pay") - 0.3, "coins", 0.7)
ev(L(57) - 0.1, "hit", 0.5); ev(wt(57, "two") - 0.3, "roll", 0.7)

# =========================================================== N  callback: the value inside a phone (58-62)
LAYERS = [("GLASS", hexc("9FC3F0")), ("DISPLAY", hexc("5B8DEF")), ("CHIPS AND BOARD", hexc("2FA894")), ("BATTERY", hexc("D9B24A")), ("CAMERA", hexc("7C68C9")), ("BODY", hexc("8A97AD"))]
def scene_value(ctx, t):
    t58, t59, t60, t61, t62 = [L(i) for i in range(58, 63)]
    if t < t60 - 0.25:
        ctx.save(); cam(ctx, t, [(t58 - 0.3, 1.15, 960, 600), (t59 + 0.6, 1.0, 960, 560, eo3)])
        bp = P(t, t58 - 0.2, t58 + 0.4, eback)
        sweet_box(ctx, 960, 760, 150 * clamp(bp, 0, 1.08), clamp(bp), lid=P(t, t58 + 0.3, t58 + 0.8, eback))
        example_tag(ctx, clamp(bp), 1180, 560)
        chip(ctx, "BOUGHT FOR ₹300", 640, 860, P(t, t58 + 0.4, t58 + 0.8), col=SLATE, size=30, tcol=WHITE)
        chip(ctx, "VALUE ADDED ₹200", 1280, 860, P(t, t58 + 0.6, t58 + 1.0), size=30)
        kwords(ctx, "What counts is the value a country adds", W / 2, 260, t, t59, 60, WHITE, weight="Black", hi={4}, hicol=AMBER2)
        kwords(ctx, "not only the finished box", W / 2, 350, t, wt(59, "not") - 0.05, 60, MUTED, weight="Black")
        ctx.restore(); return
    keys = [(t60 - 0.25, 1.1, 760, 540), (t60 + 1.2, 1.0, 960, 540, eo3), (t62 - 0.2, 1.0, 960, 540), (LE(62) + 0.4, 1.04, 960, 540)]
    ctx.save(); cam(ctx, t, keys)
    ex = P(t, t60 - 0.2, t60 + 1.2, eio)
    cx, cy = 680, 690
    for k in range(len(LAYERS) - 1, -1, -1):
        nm, col = LAYERS[k]
        y = cy - (len(LAYERS) - 1 - k) * mix(14, 74, ex)
        imp = P(t, t61 - 0.1 + k * 0.06, t61 + 0.3 + k * 0.06)
        cc = mixc(col, mixc(SLATE, hexc("5C6B86"), 0.4), 0.55 * imp)
        iso_slab(ctx, cx, y, 300, 160, 12, cc, 1.0)
        if ex > 0.6:
            font(ctx, 22, "Bold"); text(ctx, nm, cx + 210, y - 40, A_(WHITE, P(t, t60 + 0.6 + k * 0.08, t60 + 0.9 + k * 0.08)), spacing=2)
    # value meter: 100% of value; 18-20% added in India
    mx, my, mw, mh = 1180, 300, 120, 560
    mp = P(t, wt(60, "eighteen") - 0.3, wt(60, "eighteen") + 0.4)
    if mp > 0:
        ctx.set_source_rgba(*SLATE[:3], 0.7 * mp); rrect(ctx, mx, my, mw, mh, 16); ctx.fill()
        hh = mh * 0.19 * eo3(mp)
        ctx.set_source_rgba(*IND[:3], mp); rrect(ctx, mx, my + mh - hh, mw, hh, 16); ctx.fill()
        ctx.set_source_rgba(*AMBER2[:3], 0.8 * mp); ctx.set_line_width(2); ctx.set_dash([8, 6])
        for f in (0.18, 0.20):
            ctx.move_to(mx - 14, my + mh * (1 - f)); ctx.line_to(mx + mw + 14, my + mh * (1 - f)); ctx.stroke()
        ctx.set_dash([])
        odometer(ctx, "18-20%", mx + mw + 40, my + mh - 40, 76, IND, mp, align="left")
        font(ctx, 26, "Bold"); text(ctx, "ADDED IN INDIA", mx + mw + 40, my + mh + 4, A_(WHITE, mp), spacing=2)
        font(ctx, 24, "Bold"); text(ctx, "VALUE OF ELECTRONICS MADE IN INDIA", mx, my - 30, A_(MUTED, mp), spacing=2)
    rp = P(t, t61 - 0.1, t61 + 0.4)
    if rp > 0:
        font(ctx, 26, "Bold"); text(ctx, "MUCH OF THE REST:", mx + mw + 40, my + 120, A_(WHITE, rp), spacing=2)
        font(ctx, 40, "Black"); text(ctx, "IMPORTED PARTS", mx + mw + 40, my + 170, A_(MUTED, rp))
        for k in range(4):
            u = P(t, t61 + k * 0.15, t61 + 0.7 + k * 0.15, eio)
            if 0 < u < 1: box(ctx, mix(W + 80, cx + 120, u), mix(200 + k * 60, 380 + k * 40, u), 60, 30, CCOLS4[k], 1 - u * 0.5, rot=0.3 * (1 - u))
    gp = P(t, t62 - 0.1, t62 + 0.4)
    chip(ctx, "PUT TOGETHER IN INDIA: FAR MORE THAN BEFORE", 680, 200, gp, col=IND, size=28, tcol=WHITE)
    chip(ctx, "MANY PARTS STILL BOUGHT FROM ABROAD", 680, 900, P(t, wt(62, "buys") - 0.2, wt(62, "buys") + 0.2), col=SLATE, size=28, tcol=WHITE)
    ctx.restore()
    src_tag(ctx, "Source: Ministry of Electronics and IT, via PIB (1 Apr 2026)", P(t, t60, t60 + 0.4))
ev(L(58) - 0.2, "rewind", 0.5); ev(L(58) + 0.3, "lid", 0.6); ev(L(59), "type", 0.4)
ev(L(60) - 0.2, "explode", 0.8)
for k in range(6): ev(L(60) + 0.1 + k * 0.15, "clack", 0.35)
ev(wt(60, "eighteen") - 0.3, "fill", 0.6); ev(L(61), "whoosh", 0.5); ev(L(62) - 0.1, "pop", 0.5)

# =========================================================== O  can India catch up? the same four gears (63-69)
CHECK = ["More workers from farms into better-paid jobs", "Cheaper and faster roads and ports", "Simple, steady rules for companies", "Making more of the parts, not only the final product"]
def scene_catch(ctx, t):
    t63, t64, t65 = L(63), L(64), L(65)
    if t < t65 - 0.25:
        ctx.save(); cam(ctx, t, [(t63 - 0.3, 1.15, 960, 520), (LE(64) + 0.3, 1.0, 960, 540, eo3)])
        kwords(ctx, "Can India catch up?", W / 2, 420, t, t63 + 0.1, 120, WHITE, weight="Black", hi={1}, hicol=IND)
        q = P(t, wt(64, "nobody") - 0.1, wt(64, "nobody") + 0.4)
        if q > 0:
            for k in range(5):
                x = 560 + k * 200; y = 640 + 20 * math.sin(t * 2 + k)
                font(ctx, 110, "Black"); text(ctx, "?", x, y + 40, A_(MUTED, 0.6 * q), align="center")
        stamp(ctx, "NO GUESSES HERE", W / 2, 700, t, wt(64, "guess") - 0.05, size=64, col=CORAL, rot=-0.04)
        ctx.restore(); return
    ctx.save(); cam(ctx, t, [(t65 - 0.25, 1.15, 760, 540), (L(66) - 0.1, 1.0, 960, 540, eo3), (LE(69) + 0.5, 1.03, 960, 540)])
    th = gear_theta(t, [(t65, 0.4), (LE(69), 1.8)])
    lit = [P(t, L(66 + k) - 0.1, L(66 + k) + 0.3) for k in range(4)]
    # gears stacked in a column on the left
    for k in range(4):
        x = 380 + (60 if k % 2 else 0); y = 280 + k * 190
        q = P(t, t65 + 0.2 + 0.1 * k, t65 + 0.7 + 0.1 * k, eback)
        if q <= 0: continue
        rot = th * (1 if k % 2 == 0 else -1) + (math.pi / GTEETH if k % 2 else 0)
        ctx.save(); ctx.translate(x, y); SC(ctx, clamp(q, 0, 1.08)); ctx.translate(-x, -y)
        gear(ctx, x, y, 104, GTEETH, rot, GCOL[k], clamp(q), num=k + 1, lit=0.3 + 0.7 * lit[k], glowa=0.3 * lit[k]); ctx.restore()
        p = P(t, L(66 + k) - 0.1, L(66 + k) + 0.4, eo5)
        if p > 0:
            ctx.set_source_rgba(0.04, 0.07, 0.15, 0.85 * p); rrect(ctx, 600 - (1 - p) * 60, y - 54, 1160, 108, 20); ctx.fill()
            ctx.set_source_rgba(*GCOL[k][:3], p); rrect(ctx, 600 - (1 - p) * 60, y - 54, 10, 108, 4); ctx.fill()
            font(ctx, 42, "ExtraBold"); text(ctx, CHECK[k], 640 - (1 - p) * 60, y + 15, A_(WHITE, p))
    ctx.restore()
    chip(ctx, "WHAT CATCHING UP WOULD TAKE", 1180, 150, P(t, t65, t65 + 0.4), size=28)
ev(L(63) - 0.1, "whoosh", 0.5); ev(wt(64, "nobody") - 0.1, "pop", 0.4); ev(wt(64, "guess") - 0.05, "stamp", 0.8)
ev(L(65) + 0.2, "gearin", 0.8)
for k in range(4): ev(L(66 + k) - 0.1, "clunk", 0.6); ev(L(66 + k), "type", 0.5)

# =========================================================== P  the world changed: China's share falling (70-71)
CN_MAN = [(2010, 31.07), (2015, 28.39), (2020, 25.58), (2025, 24.73)]
def scene_changed(ctx, t):
    t70, t71 = L(70), L(71)
    ctx.save(); cam(ctx, t, [(t70 - 0.3, 1.1, 960, 540), (t71 + 0.6, 1.0, 960, 540, eo3), (LE(71) + 0.4, 1.04, 960, 540)])
    kwords(ctx, "The world has also changed", W / 2, 220, t, t70, 66, WHITE, weight="Black")
    chip(ctx, "SINCE 2001", W / 2, 300, P(t, wt(70, "since") - 0.1, wt(70, "since") + 0.3), size=28)
    x0, y0, w, h = 460, 380, 1000, 480
    def X(yr): return x0 + (yr - 2010) / 15 * w
    def Y(v): return y0 + h - (v - 15) / 20 * h
    cp = P(t, t71 - 0.1, t71 + 0.4)
    if cp > 0:
        ctx.set_source_rgba(1, 1, 1, 0.12 * cp); ctx.set_line_width(2)
        for v in (15, 20, 25, 30, 35):
            ctx.move_to(x0, Y(v)); ctx.line_to(x0 + w, Y(v)); ctx.stroke()
            font(ctx, 20, "Bold"); text(ctx, f"{v}%", x0 - 16, Y(v) + 7, A_(MUTED, cp), align="right")
        for yr, _ in CN_MAN: text(ctx, str(yr), X(yr), y0 + h + 36, A_(MUTED, cp), align="center")
        dp = P(t, wt(71, "thirty") - 0.2, wt(71, "five", 1) + 0.6 if False else wt(71, "data") - 0.2, lambda x: x)
        pts = [(X(y), Y(v)) for y, v in CN_MAN]; nseg = dp * (len(pts) - 1)
        ctx.set_source_rgba(*CHN[:3], 1); ctx.set_line_width(7); ctx.move_to(*pts[0])
        for k in range(1, len(pts)):
            f = clamp(nseg - (k - 1))
            if f <= 0: break
            ctx.line_to(mix(pts[k - 1][0], pts[k][0], f), mix(pts[k - 1][1], pts[k][1], f))
        ctx.stroke()
        for k, (x, y) in enumerate(pts):
            if nseg >= k - 0.01: ctx.set_source_rgba(*CHN[:3], 1); ctx.arc(x, y, 9, 0, 6.283); ctx.fill()
        odometer(ctx, "31.1%", pts[0][0] + 10, pts[0][1] - 30, 48, WHITE, P(t, wt(71, "thirty") - 0.2, wt(71, "thirty") + 0.4), align="left")
        odometer(ctx, "24.7%", pts[-1][0], pts[-1][1] - 30, 48, WHITE, P(t, wt(71, "data") - 0.6, wt(71, "data")), align="center")
        font(ctx, 24, "Bold"); text(ctx, "CHINA: MANUFACTURING, % OF GDP", x0, y0 - 24, A_(WHITE, cp), spacing=2)
        flag_circle(ctx, "cn", x0 + w + 60, Y(24.73), 26, P(t, wt(71, "data") - 0.4, wt(71, "data")))
    ctx.restore()
    src_tag(ctx, "Source: World Bank WDI (via Our World in Data, Jul 2026)", P(t, t71, t71 + 0.4))
ev(L(70) - 0.2, "whoosh", 0.5); ev(wt(71, "thirty") - 0.2, "draw", 0.6); ev(wt(71, "data") - 0.4, "drop", 0.5)

# =========================================================== Q  takeaway: two questions on a label (72-75)
def scene_takeaway(ctx, t):
    t72, t73, t74, t75 = L(72), L(73), L(74), L(75)
    ctx.save(); cam(ctx, t, [(t72 - 0.3, 1.1, 960, 540), (t73, 1.0, 960, 540), (t74, 1.0, 960, 540), (t74 + 0.6, 1.08, 960, 520, eo5), (LE(75) + 0.6, 1.0, 960, 540)], wob=0.6)
    chip(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 140, P(t, t72, t72 + 0.4), size=28)
    lp = P(t, t73 - 0.2, t73 + 0.6, eback)
    flipu = P(t, t74 - 0.2, t74 + 0.3, eio)
    sx = abs(math.cos(math.pi * flipu))
    swing = 0.05 * math.sin(t * 1.8) * math.exp(-max(0, t - t73) * 0.3)
    if lp > 0:
        ctx.save(); ctx.translate(960, 230); ctx.rotate(swing)
        ctx.set_source_rgba(0.85, 0.85, 0.9, 0.7); ctx.set_line_width(3); ctx.move_to(0, 0); ctx.line_to(0, 70); ctx.stroke()
        ctx.translate(0, 70); SC(ctx, max(0.02, sx) * clamp(lp, 0, 1.06), clamp(lp, 0, 1.06))
        w, h = 960, 420
        ctx.new_path(); ctx.move_to(-w * 0.32, 0); ctx.line_to(w * 0.32, 0); ctx.line_to(w / 2, h * 0.16); ctx.line_to(w / 2, h); ctx.line_to(-w / 2, h); ctx.line_to(-w / 2, h * 0.16); ctx.close_path()
        ctx.set_source_rgba(*hexc("F4F1EA")[:3], 1); ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(2); ctx.stroke()
        ctx.set_source_rgba(*INK[:3], 0.8); ctx.arc(0, 40, 14, 0, 6.283); ctx.fill()
        if flipu < 0.5:
            font(ctx, 110, "Black"); text(ctx, "MADE IN", 0, 250, A_(INK, 1), align="center", spacing=6)
            font(ctx, 40, "Bold"); text(ctx, "................", 0, 340, A_(hexc("8A97AD"), 1), align="center")
        else:
            font(ctx, 82, "Black"); text(ctx, "MADE HERE?", 0, 210, A_(INK, P(t, wt(74, "made") - 0.1, wt(74, "made") + 0.2)), align="center")
            font(ctx, 36, "Bold"); text(ctx, "OR", 0, 270, A_(hexc("8A97AD"), P(t, wt(74, "or") - 0.1, wt(74, "or") + 0.2)), align="center")
            font(ctx, 54, "Black"); text(ctx, "ONLY PUT TOGETHER HERE?", 0, 350, A_(CORAL, P(t, wt(74, "only") - 0.1, wt(74, "only") + 0.2)), align="center")
        ctx.restore()
    if t < t74 - 0.2:
        chip(ctx, "ASK A SECOND QUESTION", W / 2, 860, P(t, wt(73, "second") - 0.2, wt(73, "second") + 0.2), size=34)
    if t > t75 - 0.2:
        kwords(ctx, "How much of the factory", W / 2, 860, t, wt(75, "how") - 0.05, 60, WHITE, weight="Black")
        kwords(ctx, "really lives in that country", W / 2, 950, t, wt(75, "really") - 0.05, 60, AMBER2, weight="Black")
    ctx.restore()
ev(L(72) - 0.4, "riser", 0.5); boom_at(L(72), 0.3, 0.5); ev(L(73) - 0.2, "hangers", 0.7); ev(wt(73, "second") - 0.2, "pop", 0.5)
ev(L(74) - 0.2, "flip", 1.0); ev(wt(74, "only") - 0.1, "hit", 0.5); ev(wt(75, "how") - 0.1, "draw", 0.4)

def scene_outro(ctx, t):
    t0 = LE(75) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    gear(ctx, W / 2, 440, 260, 14, lt * 0.4, SLATE, 0.18 * p, hole=False, lit=0.5)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: World Bank, WTO, NITI Aayog, MoSPI, Ministry of Electronics (PIB), port authorities. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(75) + 0.8, "chime", 0.5)
