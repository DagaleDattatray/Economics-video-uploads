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
from obj5 import *
from obj5 import person as person5

IND = hexc("FF9933"); SKY0 = hexc("0C1A33")
PL = {"in": (78.9, 22.0), "kerala": (76.3, 10.3), "us": (-98, 39), "ae": (54.4, 24.3), "gb": (-1.5, 53), "sa": (45, 24),
      "sg": (103.8, 1.35), "ca": (-100, 56), "au": (134, -25), "mx": (-102, 23), "ph": (122, 12), "pk": (69, 30), "cn": (104, 35)}
SRC7 = ["us", "ae", "gb", "sa", "sg", "ca", "au"]

def lifted(cx, cy, R, lon0, lat0, src, dst, u, lift=0.14):
    pts = slerp_pts(src[0], src[1], dst[0], dst[1], 40)
    k = clamp(u) * (len(pts) - 1); i = min(int(k), len(pts) - 2); f = k - i
    lo = mix(pts[i][0], pts[i + 1][0], f) if abs(pts[i][0] - pts[i + 1][0]) < 180 else pts[i][0]
    la = mix(pts[i][1], pts[i + 1][1], f)
    x, y, c = globe_point(cx, cy, R, lo, la, lon0, lat0); hgt = 1 + lift * math.sin(math.pi * u)
    return cx + (x - cx) * hgt, cy + (y - cy) * hgt, c

def stream(ctx, t, cx, cy, R, lon0, lat0, srcs, t0, a=1.0, rate=0.42, env_s=34, draw=1.6):
    """amber great-circle arcs from each source into India, with envelopes flying along them on a loop"""
    for k, s in enumerate(srcs):
        d = P(t, t0 + 0.18 * k, t0 + 0.18 * k + draw, eio)
        if d <= 0: continue
        flight_arc(ctx, cx, cy, R, lon0, lat0, PL[s], PL["in"], d, a * (0.55 if d >= 1 else 1), AMBER, lift=0.14, lw=2.5, head=d < 1)
        if d >= 1:
            for j in range(2):
                u = ((t - t0) * rate + k * 0.29 + j * 0.5) % 1
                x, y, c = lifted(cx, cy, R, lon0, lat0, PL[s], PL["in"], u)
                if c < -0.05: continue
                x2, y2, _ = lifted(cx, cy, R, lon0, lat0, PL[s], PL["in"], min(1, u + 0.02))
                envelope(ctx, x, y, env_s, a * math.sin(math.pi * u) ** 0.4, rot=math.atan2(y2 - y, x2 - x) * 0.25)

def qchips(ctx, t, items, y, a=1.0):
    """chips that pop in at given times: items = [(text, t0)]"""
    font(ctx, 30, "Bold"); ws = [rw(ctx, s) + 30 * 1.4 for s, _ in items]; gap = 30
    x = W / 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
    for (s, t0), w in zip(items, ws):
        p = P(t, t0 - 0.1, t0 + 0.35, eback)
        if p > 0:
            ctx.save(); ctx.translate(x + w / 2, y); SC(ctx, clamp(p, 0, 1.15)); ctx.translate(-(x + w / 2), -y)
            chip(ctx, s, x, y, a, size=30, fill=0.2, align="left"); ctx.restore()
        x += w + gap

def flag_or_shape(ctx, code, cx, cy, r, a=1.0):
    if code in ("in", "cn", "pk", "bd", "us", "gb", "jp", "kr", "de", "br", "id", "vn", "za", "ng", "gh", "et"):
        flag_circle(ctx, code, cx, cy, r, a)
    else:
        cid = {"mx": "484", "ph": "608", "tj": "762", "ae": "784", "sa": "682", "sg": "702", "ca": "124", "au": "036"}[code]
        ctx.set_source_rgba(0.05, 0.09, 0.17, a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
        country_shape(ctx, cid, cx, cy, r * 1.4, AMBER2, a, stroke=AMBER)
        ctx.set_line_width(3); ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

# =========================================================== A  hook: money flying home (lines 0-2)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    lon0 = mix(30, 72, P(t, 0, t1 + 1.0, eio)); lat0 = 14
    gx = mix(W / 2, 1290, P(t, t1 - 0.4, t1 + 0.6, eio)); gy = mix(690, 560, P(t, t1 - 0.4, t1 + 0.6, eio))
    R = mix(370, 430, P(t, t1 - 0.4, t3))
    ctx.save(); cam(ctx, t, [(0, 1.08, 960, 560), (t1, 1.0, 960, 540, eo5), (t2, 1.0, 960, 540), (t3, 1.06, 960, 560)], wob=0.7)
    globe(ctx, gx, gy, R, lon0, lat0, {"356": 0.9 * P(t, 0.4, 1.4)}, alpha=P(t, 0, 0.6))
    stream(ctx, t, gx, gy, R, lon0, lat0, SRC7, 0.5, a=1.0)
    x, y, c = globe_point(gx, gy, R, *PL["in"], lon0, lat0)
    pin(ctx, x, y, P(t, 0.6, 1.0))
    ctx.restore()
    # line 0 headline
    a0 = 1 - P(t, t1 - 0.4, t1)
    if a0 > 0:
        kwords(ctx, "No country receives more", W / 2, 150, t, 0.25, 70, WHITE, weight="Black", alpha=a0)
        kwords(ctx, "from its people abroad", W / 2, 240, t, wt(0, "people") - 0.1, 70, AMBER2, weight="Black", alpha=a0)
    # line 1: the number
    if t >= t1 - 0.2:
        a1 = 1 - P(t, t3 - 0.5, t3 - 0.2)
        chip(ctx, "2024-25", 120, 330, P(t, wt(1, "twenty") - 0.1, wt(1, "twenty") + 0.3) * a1, align="left", size=28)
        tn = wt(1, "one") - 0.15
        odometer(ctx, "$135", 120, 520, 190, A_(AMBER2, a1), P(t, tn, tn + 1.4), align="left")
        font(ctx, 64, "Black"); text(ctx, "BILLION", 124, 610, A_(WHITE, a1 * P(t, tn + 0.8, tn + 1.2)), shadow=a1)
        font(ctx, 30, "Bold"); text(ctx, "sent home by Indians working abroad", 124, 670, A_(MUTED, a1 * P(t, tn + 1.0, tn + 1.4)))
        src_tag(ctx, "Source: RBI data, FY 2024-25", a1 * P(t, tn, tn + 0.5))
    # line 2: three questions
    if t >= t2 - 0.2:
        qchips(ctx, t, [("WHERE FROM?", wt(2, "come") - 0.1), ("WHERE TO?", wt(2, "go") - 0.1), ("WHY IT MATTERS?", wt(2, "why") - 0.1)], 880, 1 - P(t, t3 - 0.4, t3 - 0.1))
ev(0.3, "plane", 0.6); ev(0.9, "envelope", 0.5); ev(L(1) - 0.3, "whoosh", 0.4); ev(wt(1, "one") - 0.15, "roll", 0.6); boom_at(wt(1, "one") + 1.2, 0.4, 0.6)
for w_ in ("come", "go", "why"): ev(wt(2, w_) - 0.1, "pop", 0.6)

# =========================================================== B  the word (lines 3-4)
def scene_word(ctx, t):
    t3, t4 = L(3), L(4)
    ctx.save(); cam(ctx, t, [(t3 - 0.3, 1.12, 960, 520), (t4, 1.0, 960, 540, eo5), (LE(4) + 0.5, 1.04, 960, 540)], wob=0.6)
    p = P(t, t3 - 0.1, t3 + 0.6, eback)
    # dictionary card
    ctx.save(); ctx.translate(W / 2, 520); ctx.rotate(-0.02 * (1 - clamp(p))); SC(ctx, clamp(p, 0, 1.05))
    panel(ctx, -640, -280, 1280, 520, 1.0, r=24, accent=AMBER)
    font(ctx, 26, "Bold"); text(ctx, "NOUN", -560, -205, A_(AMBER2, 1), spacing=6)
    ctx.restore()
    if p > 0.6:
        kwords(ctx, "remittance", W / 2 - 560, 450, t, wt(3, "remittance") - 0.15, 120, WHITE, weight="Black", align="left")
        font(ctx, 30, "Medium"); text(ctx, "re · mit · tance", W / 2 - 556, 505, A_(MUTED, P(t, wt(3, "remittance"), wt(3, "remittance") + 0.4)))
        marker(ctx, W / 2 - 568, 462, 700, 14, P(t, wt(3, "remittance") + 0.3, wt(3, "remittance") + 0.8))
        q = t4 - 0.1
        kwords(ctx, "money a person working in another place", W / 2 - 560, 610, t, q, 44, WHITE, weight="Bold", align="left", stagger=0.05)
        kwords(ctx, "sends back to their family", W / 2 - 560, 675, t, wt(4, "sends") - 0.1, 44, AMBER2, weight="Bold", align="left", stagger=0.05)
    envelope(ctx, W / 2 + 470, 360, 160 * P(t, t4 + 0.4, t4 + 1.0, eback), 1.0, rot=0.12 + 0.03 * math.sin(t * 2))
    ctx.restore()
ev(L(3) - 0.1, "flip", 0.7); ev(wt(3, "remittance") - 0.1, "hit", 0.6); ev(wt(3, "remittance") + 0.3, "draw", 0.4); ev(L(4) + 0.4, "envelope", 0.6)

# =========================================================== C  taxi in Dubai, parents in Kerala (lines 5-7)
SEAX = (1500, 3300)
def scene_taxi(ctx, t):
    t5, t6, t7, t8 = L(5), L(6), L(7), L(8)
    tsend = wt(6, "sends")
    keys = [(t5 - 0.3, 1.0, 960, 540), (tsend - 0.1, 1.0, 960, 540), (tsend + 2.4, 1.0, 3900, 540, eio), (t8, 1.05, 3900, 560)]
    ctx.save(); cam(ctx, t, keys, wob=0.6)
    # dusk sky band across the whole world
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, *hexc("101D3A")[:3], 1); g.add_color_stop_rgba(1, *hexc("2B2440")[:3], 1)
    ctx.set_source(g); ctx.rectangle(-500, -200, 5400, 1100); ctx.fill()
    glow(ctx, 2400, 640, 600, AMBER, 0.12)
    # Dubai side
    for i, (x, w, h, sp) in enumerate([(120, 120, 380, 0), (270, 90, 300, 0), (400, 150, 560, 1), (600, 110, 420, 0), (740, 130, 520, 0), (900, 100, 340, 0), (1030, 140, 460, 0)]):
        tower(ctx, x, 820, w, h, 1.0, col=mixc(hexc("22345A"), NAVY1, 0.2 * (i % 2)), spire=bool(sp))
    ctx.set_source_rgba(*hexc("1A2540")[:3], 1); ctx.rectangle(-500, 820, 2000, 300); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.15); ctx.set_dash([40, 30]); ctx.set_line_width(4); ctx.move_to(-500, 900); ctx.line_to(1500, 900); ctx.stroke(); ctx.set_dash([])
    tx = mix(-300, 760, P(t, t5 - 0.2, t5 + 1.4, eo3)) + 30 * P(t, t6 + 0.6, tsend, eio)
    taxi(ctx, tx, 910, 70, 1.0, spin=-t * 9 * (1 - P(t, t5 + 1.2, t5 + 1.5)))
    label_a = P(t, t5 + 0.3, t5 + 0.8) * (1 - P(t, tsend + 1.2, tsend + 1.8))
    callout(ctx, t, t5 + 0.4, 475, 175, 720, 230, "DUBAI", t1=tsend + 1.8)
    # sea between
    ctx.save(); ctx.rectangle(SEAX[0], 760, SEAX[1] - SEAX[0], 400); ctx.clip()
    ctx.translate(0, 0)
    for layer in range(3):
        yy = 820 + layer * 40
        ctx.move_to(SEAX[0], 1200)
        for x in range(SEAX[0], SEAX[1] + 40, 40): ctx.line_to(x, yy + sea_y(x + layer * 300, t + layer, 8))
        ctx.line_to(SEAX[1], 1200); ctx.close_path(); ctx.set_source_rgba(*mixc(hexc("123A66"), NAVY0, layer * 0.3)[:3], 1); ctx.fill()
    ctx.restore()
    # Kerala side
    ctx.set_source_rgba(*hexc("173326")[:3], 1); ctx.rectangle(SEAX[1], 820, 2200, 300); ctx.fill()
    for x, s in ((3420, 260), (3560, 300), (4380, 280), (4520, 240)): palm(ctx, x, 830, s, 1.0, t)
    lit = P(t, tsend + 2.2, tsend + 2.6)
    cottage(ctx, 3960, 830, 170, 1.0, lit=lit)
    for k, (dx, col) in enumerate(((-120, hexc("D9C7A8")), (120, hexc("C9B6E0")))):
        person5(ctx, 3960 + dx * 2.2, 840, 70, col, 1.0, wave=P(t, tsend + 2.3, tsend + 2.6), t=t + k)
    callout(ctx, t, tsend + 2.0, 3960, 560, 4280, 470, "KERALA")
    # the envelope flies from the taxi to the house
    u = P(t, tsend - 0.1, tsend + 2.3, eio)
    if 0 < u < 1:
        x0, y0, x1, y1 = tx + 60, 780, 3960, 690
        ex = mix(x0, x1, u); ey = mix(y0, y1, u) - 520 * math.sin(math.pi * u)
        glow(ctx, ex, ey, 70, AMBER, 0.35)
        for k in range(6):
            uu = max(0, u - 0.012 * (k + 1)); ctx.set_source_rgba(*AMBER[:3], 0.25 * (1 - k / 6))
            ctx.arc(mix(x0, x1, uu), mix(y0, y1, uu) - 520 * math.sin(math.pi * uu), 10 - k, 0, 6.283); ctx.fill()
        envelope(ctx, ex, ey, 90, 1.0, rot=0.3 * math.cos(math.pi * u))
    if u >= 1:
        op = P(t, t7 - 0.3, t7 + 0.3)
        envelope(ctx, 3960, 690 - 20 * P(t, t7 - 0.3, t7 + 0.5, eo3), 110, 1.0, open_=op)
        if op > 0.5: stamp(ctx, "REMITTANCE", 3620, 400, t, t7 + 0.15, 58, AMBER, rot=-0.06)
    ctx.restore()
    example_tag(ctx, P(t, t5, t5 + 0.4) * (1 - P(t, t8 - 0.5, t8)))
ev(L(5) - 0.1, "taxi", 0.8); ev(wt(6, "sends") - 0.1, "envelope", 0.7); ev(wt(6, "sends") + 0.1, "plane", 0.7)
ev(wt(6, "sends") + 2.3, "letter", 0.7); ev(wt(6, "sends") + 2.4, "doorbell", 0.4); ev(L(7) + 0.15, "stamp", 0.9)

# =========================================================== D  kite on a string (lines 8-10)
def scene_kite(ctx, t):
    t8, t9, t10, t11 = L(8), L(9), L(10), L(11)
    ctx.save(); cam(ctx, t, [(t8 - 0.3, 1.25, 1380, 300), (t9, 1.0, 960, 540, eio), (t10, 1.0, 960, 540), (t11, 1.08, 760, 600)], wob=0.8)
    for x, y, s, sp in _cl5:
        cloud(ctx, (x * 2600 + t * 18 * (0.5 + sp)) % 2600 - 300, 60 + y * 520, 60 + 80 * s, 0.6)
    kx = 1450 + 30 * math.sin(t * 0.7); ky = 250 + 20 * math.sin(t * 1.1)
    hx, hy = 330, 860
    pts = string_pts(kx, ky + 70, hx + 60, hy - 120, sag=0.06)
    ctx.set_source_rgba(*hexc("173326")[:3], 1); ctx.rectangle(-300, 900, 2600, 400); ctx.fill()
    palm(ctx, 120, 905, 230, 1.0, t)
    cottage(ctx, hx, 905, 120, 1.0, lit=0.6)
    draw_string(ctx, pts, 0.85, lw=2.4, p=P(t, t8 + 0.3, t9 + 0.4, eio))
    kite(ctx, kx, ky, 90, 1.0, rot=-0.25, t=t)
    lab = P(t, wt(9, "another") - 0.1, wt(9, "another") + 0.4)
    if lab > 0: chip(ctx, "ANOTHER SKY", kx, ky - 140, lab, size=28)
    hl = P(t, wt(9, "home") - 0.1, wt(9, "home") + 0.4)
    if hl > 0: chip(ctx, "HOME", hx + 250, hy - 170, hl, size=28)
    # money comes back along the string
    if t > t10 - 0.3:
        for j in range(5):
            u = ((t - t10 + 0.3) * 0.32 - j * 0.2)
            if u <= 0 or u >= 1: continue
            x, y, ang = along(pts, eio(u))
            envelope(ctx, x, y - 22, 46, math.sin(math.pi * u) ** 0.3, rot=ang * 0.6)
    ctx.restore()
_cl5 = np.random.default_rng(15).random((10, 4))
ev(L(8) - 0.2, "kite", 0.8); ev(L(9) + 0.3, "draw", 0.4); ev(wt(9, "another") - 0.1, "pop", 0.5); ev(wt(9, "home") - 0.1, "pop", 0.5)
ev(L(10), "envelope", 0.5); ev(L(10) + 1.2, "envelope", 0.4)

# =========================================================== E  count the strings (lines 11-13)
_kites = np.random.default_rng(21).random((60, 4))
def scene_kites(ctx, t):
    t11, t12, t13, t14 = L(11), L(12), L(13), L(14)
    ctx.save(); cam(ctx, t, [(t11 - 0.3, 1.0, 960, 540), (t13 - 0.3, 1.0, 960, 540), (t13 + 0.5, 1.0, 960, 540)], wob=0.6)
    n_show = int(mix(8, 60, P(t, t11, wt(12, "eighteen") + 0.6)))
    hx, hy = 1290, 860
    country_shape(ctx, "356", hx, hy - 90, 300, mixc(LAND, IND, 0.6), 1.0 * P(t, t11 - 0.2, t11 + 0.4))
    hide = P(t, t13 - 0.3, t13 + 0.2)
    for k in range(n_show):
        x, y, s, ph = _kites[k]
        kx = 140 + x * 1600; ky = 200 + y * 360
        pa = P(t, t11 + k * 0.03, t11 + k * 0.03 + 0.4) * (1 - 0.8 * hide)
        if pa <= 0: continue
        pts = string_pts(kx, ky + 20, hx + (x - 0.5) * 60, hy - 120, sag=0.03, n=20)
        draw_string(ctx, pts, 0.28 * pa, lw=1.2)
        kite(ctx, kx, ky, 18 + 16 * s, pa, rot=-0.3 + 0.4 * ph, col=mixc(AMBER, CORAL, ph), col2=mixc(CORAL, BLUE, s), t=t + ph * 5, tail=False)
    ctx.restore()
    # counters
    a = 1 - P(t, t13 - 0.4, t13 - 0.1)
    if a > 0 and t > t12 - 0.3:
        panel(ctx, 110, 640, 820, 260, a * P(t, t12 - 0.3, t12 + 0.2), accent=AMBER)
        y1 = wt(12, "nineteen"); y2 = wt(12, "twenty", 1)
        font(ctx, 26, "Bold"); text(ctx, "INDIANS LIVING ABROAD", 150, 700, A_(MUTED, a), spacing=3)
        odometer(ctx, "6.6M", 150, 820, 96, A_(WHITE, a), P(t, wt(12, "six") - 0.1, wt(12, "six") + 0.8), align="left")
        font(ctx, 26, "Bold"); text(ctx, "1990", 150, 870, A_(MUTED, a * P(t, y1 - 0.1, y1 + 0.2)))
        arrow(ctx, 420, 790, 520, 790, P(t, wt(12, "eighteen") - 0.3, wt(12, "eighteen")), AMBER, lw=6)
        odometer(ctx, "18.5M", 550, 820, 96, A_(AMBER2, a), P(t, wt(12, "eighteen") - 0.1, wt(12, "eighteen") + 0.9), align="left")
        font(ctx, 26, "Bold"); text(ctx, "2024", 550, 870, A_(MUTED, a * P(t, y2 - 0.1, y2 + 0.2)))
        src_tag(ctx, "Source: RBI Bulletin, March 2025", a)
    if t > t13 - 0.3:
        b = P(t, t13 - 0.3, t13 + 0.3)
        waffle(ctx, 640, 300, 36, 6, P(t, t13 - 0.2, t13 + 1.0), SLATE, AMBER, b, order_from_end=False)
        font(ctx, 54, "Black"); text(ctx, "6 in every 100", 1140, 420, A_(AMBER2, b * P(t, wt(13, "six") - 0.1, wt(13, "six") + 0.3)), shadow=b)
        font(ctx, 32, "Bold"); text(ctx, "migrants in the world", 1140, 475, A_(WHITE, b * P(t, wt(13, "migrants") - 0.1, wt(13, "migrants") + 0.3)))
        text(ctx, "is from India", 1140, 525, A_(WHITE, b * P(t, wt(13, "migrants"), wt(13, "migrants") + 0.4)))
        src_tag(ctx, "Source: RBI Bulletin, March 2025 (2024 figure)", b)
ev(L(11), "kite", 0.6); ev(L(11) + 0.6, "cascade", 0.5); ev(wt(12, "six") - 0.1, "roll", 0.5); ev(wt(12, "eighteen") - 0.1, "roll", 0.6)
boom_at(wt(12, "eighteen") + 0.8, 0.3, 0.4); ev(L(13) - 0.2, "phones", 0.5)

# =========================================================== F  the money grew (lines 14-17): stacks of envelopes
GROW = [("2010-11", 55.6, "$56bn", 15), ("2023-24", 118.7, "$119bn", 16), ("2024-25", 135.5, "$135bn", 17)]
def env_stack(ctx, cx, base, n_px, p, a, col_top=AMBER, t=0.0, label=None):
    """a pile of envelopes whose height is n_px; p grows it"""
    h = n_px * clamp(p); step = 18
    k = 0; y = base
    while y > base - h:
        jit = math.sin(k * 2.3) * 8
        col = mixc(hexc("F4EEDF"), hexc("E2D6BC"), (k % 3) / 2)
        ctx.set_source_rgba(0, 0, 0, 0.25 * a); rrect(ctx, cx - 95 + jit + 3, y - step + 4, 190, step - 2, 4); ctx.fill()
        ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - 95 + jit, y - step, 190, step - 2, 4); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], 0.7 * a); ctx.rectangle(cx - 6 + jit, y - step + 4, 12, step - 10); ctx.fill()
        y -= step; k += 1
    return base - h

def scene_growth(ctx, t):
    t14, t18 = L(14), L(18)
    ctx.save(); cam(ctx, t, [(t14 - 0.3, 1.1, 960, 600), (L(15), 1.0, 960, 540, eo5), (L(17), 1.0, 960, 540), (L(17) + 1.2, 1.05, 1150, 700, eo5), (t18, 1.06, 1150, 700)], wob=0.7)
    font(ctx, 60, "Black"); text(ctx, "And the money grew", W / 2, 150, A_(WHITE, P(t, t14 - 0.1, t14 + 0.4)), align="center", shadow=1)
    base = 860; px_per = 4.4
    ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(200, base, 1520, 3); ctx.fill()
    for k, (yr, v, lab, li) in enumerate(GROW):
        cx = 480 + k * 480
        tw = (L(14) + 0.5) if li == 15 else L(li) + 0.2
        p = P(t, tw, tw + 1.2, eo3)
        top = env_stack(ctx, cx, base, v * px_per, p, 1.0)
        font(ctx, 30, "Bold"); text(ctx, yr, cx, base + 50, A_(MUTED, P(t, L(14), L(14) + 0.5)), align="center", spacing=2)
        if p > 0.3:
            odometer(ctx, lab, cx, top - 30, 64, A_(AMBER2 if k == 2 else WHITE, 1), P(t, tw + 0.1, tw + 1.2))
    ctx.restore()
    src_tag(ctx, "Source: RBI, financial years", P(t, L(15), L(15) + 0.4))
for li in (15, 16, 17): ev(L(li) + 0.2, "paper", 0.6); ev(L(li) + 0.3, "roll", 0.4)
boom_at(L(17) + 1.3, 0.35, 0.5)

# =========================================================== G  ranking (lines 18-22)
RANK = [("in", "India", 129.4), ("mx", "Mexico", 68), ("cn", "China", 48), ("ph", "Philippines", 40), ("pk", "Pakistan", 33)]
RANK_T = [(18, None), (20, "mexico"), (21, "china"), (21, "philippines"), (21, "pakistan")]
def scene_rank(ctx, t):
    t18, t19, t22, t23 = L(18), L(19), L(22), L(23)
    ctx.save(); cam(ctx, t, [(t18 - 0.3, 1.0, 960, 520), (t22 - 0.4, 1.0, 960, 520), (t22 + 0.4, 1.0, 960, 560, eio)], wob=0.5)
    up = P(t, t22 - 0.4, t22 + 0.3, eio)
    font(ctx, 28, "Bold"); text(ctx, "MONEY RECEIVED FROM PEOPLE ABROAD, 2024", 160, 210 - up * 30, A_(MUTED, P(t, t18, t18 + 0.4)), spacing=3)
    for k, (code, name, v) in enumerate(RANK):
        li, w_ = RANK_T[k]
        t0 = (L(18) + 0.7) if k == 0 else wt(li, w_) - 0.1
        y = 300 + k * 120 - up * 50
        p = P(t, t0, t0 + 0.9, eo5)
        if p <= 0: continue
        flag_or_shape(ctx, code, 200, y, 44, clamp(p * 2))
        font(ctx, 36, "Bold"); text(ctx, name, 265, y + 13, A_(WHITE, clamp(p * 2)))
        bw = v / 129.4 * 1060 * p
        col = AMBER if k == 0 else SLATE
        ctx.set_source_rgba(*col[:3], 1); rrect(ctx, 520, y - 34, max(8, bw), 68, 12); ctx.fill()
        if k == 0: light_sweep(ctx, P(t, t0 + 0.8, t0 + 1.8))
        font(ctx, 38, "Black"); text(ctx, f"${v:g}bn", 520 + bw + 20, y + 14, A_(AMBER2 if k == 0 else WHITE, P(t, t0 + 0.4, t0 + 0.8)))
    # streak of years at the top since 2008
    if t > t22 - 0.3:
        a = P(t, t22 - 0.3, t22 + 0.2)
        years = list(range(2008, 2025))
        for j, yv in enumerate(years):
            q = P(t, wt(22, "two") + j * 0.06, wt(22, "two") + j * 0.06 + 0.3, eback)
            x = 165 + j * 95; y = 880
            ctx.save(); ctx.translate(x + 40, y); SC(ctx, clamp(q, 0, 1.2)); ctx.translate(-(x + 40), -y)
            ctx.set_source_rgba(*AMBER[:3], 0.9 * a); rrect(ctx, x, y - 40, 80, 80, 12); ctx.fill()
            font(ctx, 18, "Bold"); text(ctx, str(yv), x + 40, y - 12, A_(INK, a), align="center")
            font(ctx, 30, "Black"); text(ctx, "#1", x + 40, y + 26, A_(INK, a), align="center"); ctx.restore()
    ctx.restore()
    src_tag(ctx, "Source: World Bank figures, 2024 (as reported by All India Radio)", P(t, t18 + 0.2, t18 + 0.6))
ev(L(19) - 0.1, "rise", 0.6); ev(L(19) + 0.8, "ding", 0.5)
for li, w_ in RANK_T[1:]: ev(wt(li, w_) - 0.1, "slide", 0.4)
ev(wt(22, "two"), "cascade", 0.6); boom_at(wt(22, "two") + 1.2, 0.3, 0.4)

# =========================================================== H  baggage belt (lines 23-30)
BAGS = [("us", "USA", 27.7, hexc("3B6FD8"), (26, "united")), ("ae", "UAE", 19.2, hexc("2FA36B"), (27, "united")), ("gb", "UK", 10.8, hexc("8E5BD0"), (27, "kingdom")),
        ("sa", "SAUDI", 6.7, hexc("3CC8B4"), (28, "saudi")), ("sg", "SINGAPORE", 6.6, CORAL, (28, "singapore"))]
def bag_dims(v):
    s = math.sqrt(v / 27.7); return 300 * s + 30, 230 * s + 30
def scene_belt(ctx, t):
    t23, t24, t25, t26, t29, t30, t31 = L(23), L(24), L(25), L(26), L(29), L(30), L(31)
    rw_ = P(t, t29 - 0.1, t29 + 0.9)       # rewind window
    old = P(t, t29 + 0.6, t29 + 1.2) * (1 - P(t, t30 - 0.3, t30 + 0.2))
    ctx.save(); cam(ctx, t, [(t23 - 0.3, 1.0, 960, 540), (t24, 1.0, 960, 540), (t26 - 0.3, 1.0, 960, 540), (t26 + 0.6, 1.06, 960, 560, eo5), (t30, 1.0, 960, 560), (t31, 1.0, 960, 540)], wob=0.6)
    kwords(ctx, "Where does the money come from?", W / 2, 250, t, t23 - 0.1, 58, WHITE, weight="Black", alpha=1 - P(t, t24 + 1.5, t24 + 2.0))
    if t > t24 - 0.2:
        a = P(t, t24 - 0.2, t24 + 0.4)
        # back wall with arrivals sign
        ctx.set_source_rgba(*hexc("0F1A30")[:3], a); ctx.rectangle(0, 240, W, 420); ctx.fill()
        ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, 120, 270, 360, 64, 10); ctx.fill()
        font(ctx, 30, "Black"); text(ctx, "ARRIVALS  BELT 1", 300, 314, A_(INK, a), align="center", spacing=2)
        # curtain hatch where bags come in
        for k in range(10):
            ctx.set_source_rgba(*mixc(SLATE, NAVY0, (k % 2) * 0.4)[:3], a); ctx.rectangle(1600 + k * 24, 420 + 10 * math.sin(t * 3 + k), 22, 240); ctx.fill()
        belt(ctx, 140, 1780, 760, 150, t, a, speed=60 * (1 - P(t, t26 + 4, t26 + 5)))
    # bags ride in from the right and stop in their slots
    xs = [380, 760, 1080, 1320, 1540]
    for k, (code, name, v, col, (li, w_)) in enumerate(BAGS):
        t0 = wt(li, w_) - 0.6
        u = P(t, t0, t0 + 1.4, eo3)
        if u <= 0: continue
        vv = v
        if old > 0 and code in ("us", "ae"):
            vv = mix(v, 22.9 if code == "us" else 26.9, old)
        bw, bh = bag_dims(vv)
        x = mix(1900, xs[k], u)
        rot = 0.05 * math.sin((1 - u) * 14) * (1 - u)
        hi = 0.0
        if code == "ae": hi = old
        if t > t30 and code in ("us", "gb", "sg"): hi = P(t, wt(30, {"us": "united", "gb": "kingdom", "sg": "singapore"}[code]) - 0.1, wt(30, "singapore") + 0.3)
        suitcase(ctx, x, 760, bw, bh, col, 1.0, label=f"{vv:.0f}%", sub=name, rot=rot, glow_=hi)
        flag_or_shape(ctx, code, x + bw / 2 - 10, 760 - bh - 10, 26, 1.0)
    # the survey card
    if t > t25 - 0.3 and t < t26 + 0.6:
        ctx.save(); ctx.translate(1420, 230); ctx.scale(0.62, 0.62)
        doc_card(ctx, 0, 0, P(t, t25 - 0.3, t25 + 0.4, eback) * (1 - P(t, t26 + 0.2, t26 + 0.6)), ["Survey of banks"], "RBI, remittances survey", 4, a=1.0)
        ctx.restore()
    if t > t26 - 0.3:
        chip(ctx, "SURVEY YEAR 2023-24", W / 2, 260, P(t, t26 - 0.2, t26 + 0.3) * (1 - P(t, t29 - 0.3, t29)), size=28)
    if old > 0:
        chip(ctx, "2016-17: UAE BIGGEST", W / 2, 260, old, col=CORAL, size=30, tcol=WHITE)
    if t > t30 + 0.3:
        a3 = P(t, wt(30, "half") - 0.2, wt(30, "half") + 0.2)
        chip(ctx, "+ CANADA, AUSTRALIA", 1300, 260, P(t, wt(30, "canada") - 0.1, wt(30, "canada") + 0.3), size=26)
        stamp(ctx, "MORE THAN HALF", 960, 340, t, wt(30, "half") - 0.1, 64, AMBER, rot=-0.06, sub="51% FROM RICHER COUNTRIES")
    ctx.restore()
    rewind_fx(ctx, rw_)
    src_tag(ctx, "Source: RBI remittances survey, Bulletin March 2025", P(t, t26, t26 + 0.4))
ev(L(23) - 0.1, "whoosh", 0.4); ev(L(24), "belt", 0.8); ev(L(25) - 0.2, "paper", 0.6)
for _c, _n, _v, _col, (li, w_) in BAGS: ev(wt(li, w_) - 0.6, "slide", 0.35); ev(wt(li, w_) + 0.75, "bag", 0.8)
ev(L(29) - 0.1, "rewind", 0.9); ev(L(29) + 0.9, "bag", 0.6); ev(wt(30, "half") - 0.1, "stamp", 1.0); SHAKE.append((wt(30, "half"), 0.4))

# =========================================================== I  post boxes (lines 31-36)
BOXES = [("MAHARASHTRA", 20.5, (33, "maharashtra")), ("KERALA", 19.7, (34, "kerala")), ("TAMIL NADU", 10.4, (35, "tamil")),
         ("TELANGANA", 8.1, (35, "telangana")), ("KARNATAKA", 7.7, (35, "karnataka"))]
def scene_post(ctx, t):
    t31, t32, t36, t37 = L(31), L(32), L(36), L(37)
    ctx.save(); cam(ctx, t, [(t31 - 0.3, 1.0, 960, 540), (t32 + 0.6, 1.0, 960, 540), (t36 - 0.2, 1.0, 960, 540), (t36 + 0.8, 0.92, 960, 520, eo5)], wob=0.6)
    kwords(ctx, "Where does the money land?", W / 2, 250, t, t31 - 0.1, 58, WHITE, weight="Black", alpha=1 - P(t, t32 + 1.2, t32 + 1.6))
    for k, (nm, v, (li, w_)) in enumerate(BOXES):
        cx = 300 + k * 330
        pa = P(t, t32 + 0.1 * k, t32 + 0.1 * k + 0.5, eback)
        if pa <= 0: continue
        t0 = wt(li, w_) - 0.1
        fill = v / 22 * P(t, t0, t0 + 1.2, eo3)
        ctx.save(); ctx.translate(cx, 800); SC(ctx, 1, clamp(pa, 0, 1.08)); ctx.translate(-cx, -800)
        post_box(ctx, cx, 800, 170, 500, fill, 1.0, label=nm, pct=f"{v:g}%" if t > t0 else "", t=t, glow_=P(t, t0, t0 + 0.3) * (1 - P(t, t0 + 1.2, t0 + 1.8)))
        ctx.restore()
        # letters drop into the slot
        for j in range(3):
            u = P(t, t0 + j * 0.25, t0 + j * 0.25 + 0.4, eo3)
            if 0 < u < 1: envelope(ctx, cx, mix(160, 370, u), 50, 1 - u * 0.6, rot=0.2 * (1 - u))
    if t > t36 - 0.3:
        a = P(t, t36 - 0.2, t36 + 0.3)
        ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(5)
        ctx.move_to(200, 915); ctx.line_to(200, 940); ctx.line_to(1720, 940); ctx.line_to(1720, 915); ctx.stroke()
    ctx.restore()
    if t > t36 - 0.3:
        stamp(ctx, "ABOUT TWO THIRDS", W / 2, 215, t, wt(36, "two") - 0.1, 76, AMBER, rot=-0.05, sub="66% IN FIVE STATES")
    src_tag(ctx, "Source: RBI remittances survey, 2023-24", P(t, t32 + 0.5, t32 + 1.0))
ev(L(31) - 0.1, "whoosh", 0.4); ev(L(32), "cascade", 0.5)
for _n, _v, (li, w_) in BOXES: ev(wt(li, w_) - 0.05, "letter", 0.8)
ev(wt(36, "two") - 0.1, "stamp", 1.0); SHAKE.append((wt(36, "two"), 0.35))

# =========================================================== J  honest scale + sand jars (lines 37-44)
JARS = [("in", "INDIA", 3.81, (40, "india")), ("bd", "BANGLADESH", 7.42, (41, "bangladesh")), ("ph", "PHILIPPINES", 8.53, (41, "philippines")),
        ("pk", "PAKISTAN", 9.94, (41, "pakistan")), ("tj", "TAJIKISTAN", 57.66, (42, "tajikistan")), ("cn", "CHINA", 0.15, (44, "china"))]
def scene_scale(ctx, t):
    """honest-scale squares: money from abroad next to India's whole yearly income (about 3.8 percent)"""
    t37 = L(37)
    big = 640; small = big * math.sqrt(0.038)
    keys = [(t37 - 0.3, 6.0, 480 + small / 2, 760 - small / 2), (wt(37, "bigger") - 1.0, 6.0, 480 + small / 2, 760 - small / 2), (wt(37, "bigger") + 0.4, 1.0, 960, 520, eio), (LE(37) + 0.5, 1.0, 960, 520)]
    ctx.save(); cam(ctx, t, keys, wob=0.4)
    x0, base = 480, 760
    bp_ = P(t, wt(37, "economy") - 0.6, wt(37, "economy") + 0.2)
    ctx.set_source_rgba(*SLATE[:3], 0.9 * bp_); rrect(ctx, x0 + small + 30, base - big, big, big, 10); ctx.fill()
    font(ctx, 40, "Black"); text(ctx, "INDIA'S WHOLE", x0 + small + 30 + big / 2, base - big / 2 - 10, A_(WHITE, bp_), align="center")
    text(ctx, "YEARLY INCOME", x0 + small + 30 + big / 2, base - big / 2 + 44, A_(WHITE, bp_), align="center")
    ctx.set_source_rgba(*AMBER[:3], 1); rrect(ctx, x0, base - small, small, small, 4); ctx.fill()
    font(ctx, 9, "Black"); text(ctx, "MONEY FROM", x0 + small / 2, base - small / 2 - 3, A_(INK, 1), align="center")
    text(ctx, "ABROAD", x0 + small / 2, base - small / 2 + 9, A_(INK, 1), align="center")
    ctx.restore()
    font(ctx, 54, "Black")
    text(ctx, "Huge for India...", W / 2, 150, A_(WHITE, P(t, t37 - 0.1, t37 + 0.3)), align="center", shadow=1)
    text(ctx, "...but India's economy is even bigger", W / 2, 230, A_(AMBER2, P(t, wt(37, "bigger") - 0.3, wt(37, "bigger") + 0.2)), align="center", shadow=1)
    chip(ctx, "SAME SCALE: AREA SHOWS SIZE", W / 2, 900, P(t, wt(37, "bigger") + 0.4, wt(37, "bigger") + 0.8), size=26)
ev(L(37) - 0.2, "hit", 0.5); ev(wt(37, "bigger") - 0.6, "whoosh", 0.6); boom_at(wt(37, "bigger") + 0.4, 0.4, 0.5)

def scene_jars(ctx, t):
    t38, t39, t40, t44, t45 = L(38), L(39), L(40), L(44), L(45)
    ctx.save(); cam(ctx, t, [(t38 - 0.3, 1.0, 960, 540), (L(42) - 0.3, 1.0, 960, 540), (L(42) + 0.6, 1.1, 1380, 590, eo5), (L(44) - 0.4, 1.1, 1380, 590), (L(44) + 0.3, 1.0, 960, 540, eio)], wob=0.6)
    for k, (code, nm, v, (li, w_)) in enumerate(JARS):
        cx = 230 + k * 292
        pa = P(t, t38 + 0.12 * k, t38 + 0.12 * k + 0.5, eback)
        if pa <= 0: continue
        t0 = wt(li, w_) - 0.1
        q = P(t, t0, t0 + (2.2 if v > 30 else 1.1), eo3)
        pour = P(t, t0 - 0.05, t0 + 0.1) * (1 - P(t, t0 + (2.1 if v > 30 else 1.0), t0 + (2.3 if v > 30 else 1.2)))
        ctx.save(); ctx.translate(cx, 820); SC(ctx, clamp(pa, 0, 1.06)); ctx.translate(-cx, -820)
        pv = "<1%" if v < 1 else f"{v:.1f}%".replace(".0%", "%")
        jar(ctx, cx, 820, 200, 470, v / 62 * q, 1.0, pour=pour, t=t, label=nm, pct=pv if t > t0 + 0.3 else None, hi=1.0 if code == "in" else 0)
        flag_or_shape(ctx, code, cx, 300, 34, 1.0)
        ctx.restore()
    if t < t40 - 0.2:
        kwords(ctx, "Sand = share of yearly income", W / 2, 180, t, wt(39, "sand") - 0.1, 50, WHITE, weight="Black", alpha=1 - P(t, t40 - 0.6, t40 - 0.2))
        kwords(ctx, "that comes from workers abroad", W / 2, 240, t, wt(39, "people") - 0.1, 40, AMBER2, weight="Bold", alpha=1 - P(t, t40 - 0.6, t40 - 0.2))
    if t > L(43) - 0.3 and t < L(44):
        chip(ctx, "MORE THAN HALF", 1400, 200, P(t, L(43) - 0.2, L(43) + 0.3) * (1 - P(t, L(44) - 0.4, L(44) - 0.1)), col=CORAL, size=30, tcol=WHITE)
    ctx.restore()
    src_tag(ctx, "Source: World Bank estimates, 2025 (via Our World in Data)", P(t, t40 - 0.2, t40 + 0.3))
ev(L(38) - 0.1, "clank", 0.4)
for _c, _n, _v, (li, w_) in JARS: ev(wt(li, w_) - 0.1, "sand", 1.1 if _v > 30 else 0.7)
boom_at(wt(42, "fifty") + 0.2, 0.35, 0.5); ev(wt(44, "china") + 0.5, "pop", 0.5)

# =========================================================== K  reason one: ballast (lines 45-50)
def reason_card(ctx, t, t0, t1, num, line1, line2):
    a = P(t, t0 - 0.2, t0 + 0.2) * (1 - P(t, t1 - 0.3, t1))
    if a <= 0: return
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.6 * a); ctx.paint()
    p = P(t, t0 - 0.1, t0 + 0.6, eback)
    ctx.save(); ctx.translate(520, 540); SC(ctx, clamp(p, 0, 1.1))
    glow(ctx, 0, 0, 300, AMBER, 0.3 * a)
    ctx.set_source_rgba(*AMBER[:3], a); ctx.arc(0, 0, 170, 0, 6.283); ctx.fill()
    font(ctx, 200, "Black"); text(ctx, str(num), 0, 72, A_(INK, a), align="center")
    ctx.restore()
    font(ctx, 34, "Bold"); text(ctx, f"REASON {num} OF 2", 820, 470, A_(AMBER2, a * P(t, t0, t0 + 0.4)), spacing=8)
    kwords(ctx, line1, 820, 600, t, t0 + 0.15, 96, WHITE, weight="Black", align="left", alpha=a)
    if line2: kwords(ctx, line2, 820, 700, t, t0 + 0.35, 56, AMBER2, weight="Black", align="left", alpha=a)

def scene_boat(ctx, t):
    t45, t46, t47, t48, t49, t50, t51 = L(45), L(46), L(47), L(48), L(49), L(50), L(51)
    storm = P(t, t48 - 0.2, t48 + 1.0) * (1 - P(t, t50 - 0.5, t50 + 0.3))
    if t < t46 - 0.1:
        kwords(ctx, "Why does this money", W / 2, 470, t, t45 - 0.1, 76, WHITE, weight="Black")
        kwords(ctx, "matter so much for India?", W / 2, 570, t, wt(45, "matter") - 0.1, 76, AMBER2, weight="Black")
        return
    ctx.save(); cam(ctx, t, [(t47 - 0.3, 1.0, 960, 540), (t48, 1.0, 960, 540), (t48 + 1.0, 1.08, 760, 560, eio), (t50 - 0.4, 1.08, 760, 560), (t50 + 0.3, 1.0, 960, 540, eio)], wob=0.6 + 2.5 * storm)
    if storm > 0:
        ctx.set_source_rgba(0.02, 0.03, 0.06, 0.45 * storm); ctx.rectangle(-200, -200, W + 400, H + 400); ctx.fill()
        if 0.15 < ((t - t48) % 3.1) < 0.22: ctx.set_source_rgba(0.8, 0.85, 1, 0.25 * storm); ctx.paint()
    wl = 600
    bp_ = P(t, t47 - 0.2, t47 + 0.6, eo5)
    rough = storm
    cx = 760
    tilt = (0.05 + 0.22 * rough) * math.sin(t * (1.1 + 0.6 * rough))
    sy = wl + sea_y(cx, t, 12, rough) - 6
    # ballast reveal: water is see-through so the weight below the keel shows
    by = mix(wl - 300, sy, bp_); bl = P(t, wt(47, "heavy") - 0.2, wt(47, "heavy") + 0.5, eo3)
    boat(ctx, cx, by, 190, tilt * bp_, 1.0 * bp_, ballast=0, label="")
    ctx.save(); ctx.push_group(); sea(ctx, wl, t, 1.0, rough); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.78); ctx.restore()
    if bl > 0:
        ctx.push_group(); boat(ctx, cx, by, 190, tilt * bp_, 1.0, ballast=bl, label="FAMILY MONEY", hull=False); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.85 * bp_)
    if rough > 0: rain(ctx, t, 0.6 * rough)
    ctx.restore()
    if t > t47 - 0.2 and t < t48:
        callout(ctx, t, wt(47, "weight") - 0.1, 860, 820, 1180, 760, "HEAVY WEIGHT = STEADY", t1=t48)
    # pandemic year number
    if t > t48 - 0.2:
        a = P(t, t48 - 0.2, t48 + 0.3) * (1 - P(t, t50 - 0.4, t50 - 0.1))
        panel(ctx, 1220, 230, 580, 330, a, accent=CORAL)
        font(ctx, 26, "Bold"); text(ctx, "2020-21, THE PANDEMIC YEAR", 1260, 290, A_(MUTED, a), spacing=2)
        odometer(ctx, "-3.6%", 1260, 420, 110, A_(CORAL, a), P(t, wt(48, "only") - 0.1, wt(48, "only") + 0.9), align="left")
        font(ctx, 28, "Bold"); text(ctx, "fall in money sent home", 1262, 480, A_(WHITE, a * P(t, wt(48, "fell") - 0.1, wt(48, "fell") + 0.3)))
        meter(ctx, 1262, 520, 500, 0.964 * P(t, wt(48, "only"), wt(48, "only") + 0.8), a, AMBER)
        src_tag(ctx, "Source: RBI Bulletin, March 2025", a)
    if t > t49 - 0.2 and t < t50:
        chip(ctx, "FAMILIES KEPT SENDING", 760, 200, P(t, t49 - 0.1, t49 + 0.3) * (1 - P(t, t50 - 0.3, t50)), size=32)
    if t > t50 - 0.2:
        a = P(t, t50 - 0.1, t50 + 0.4)
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.97 * a); ctx.paint()
        bb = 720
        for k, (lab, hgt, col) in enumerate((("MONEY FROM PEOPLE ABROAD", 1.0, AMBER), ("NEW INVESTMENT BY FOREIGN COMPANIES", 0.7, SLATE))):
            x = 560 + k * 520; hh = 380 * hgt * P(t, wt(50, "larger") - 0.4 + 0.2 * k, wt(50, "larger") + 0.4 + 0.2 * k, eo3)
            ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - 130, bb - hh, 260, hh, 12); ctx.fill()
            font(ctx, 24, "Bold")
            for j, part in enumerate(lab.split(" BY ") if k else ["MONEY FROM", "PEOPLE ABROAD"]):
                text(ctx, part if k == 0 or j == 0 else "BY " + part, x, bb + 50 + j * 32, A_(WHITE, a), align="center")
        chip(ctx, "USUALLY LARGER SINCE ABOUT 2000", W / 2, 240, P(t, wt(50, "usually") - 0.1, wt(50, "usually") + 0.3) * a, size=30)
        chip(ctx, "ILLUSTRATION, NOT TO SCALE", W / 2, 900, a * P(t, wt(50, "larger"), wt(50, "larger") + 0.4), col=MUTED, size=22, tcol=MUTED)
        src_tag(ctx, "Source: RBI Bulletin, March 2025", a)
    reason_card(ctx, t, t46, t47 - 0.05, 1, "It is steady", None)
ev(L(46) - 0.1, "gearin", 0.6); ev(L(47), "waves", 0.8); ev(wt(47, "heavy") - 0.1, "thud", 0.7)
ev(L(48) - 0.2, "thunder", 0.9); ev(L(48) + 0.2, "rainloop", 0.7); ev(L(48) + 2.0, "rainloop", 0.6); ev(L(49), "creak", 0.6); ev(L(49) + 1.0, "waves", 0.7)
ev(wt(48, "only") - 0.1, "roll", 0.5); ev(L(50) - 0.1, "whoosh", 0.4); ev(wt(50, "larger") - 0.4, "rise", 0.6)

# =========================================================== L  reason two: the bridge (lines 51-58)
GAP = 337.3; SERV = 216.6; LEFT = 25.2; MID = GAP - SERV - LEFT
def scene_bridge(ctx, t):
    t51, t52, t53, t54, t55, t56, t57, t58, t59 = [L(i) for i in range(51, 60)]
    ctx.save(); cam(ctx, t, [(t52 - 0.3, 1.0, 960, 540), (t54 - 0.2, 1.0, 960, 540), (t54 + 0.5, 1.0, 960, 560, eo5), (t57, 1.0, 960, 560), (t57 + 0.7, 1.1, 1100, 560, eo5), (t58 - 0.2, 1.1, 1100, 560), (t58 + 0.5, 1.0, 960, 560, eio)], wob=0.6)
    if t < t54 - 0.2:
        a = 1 - P(t, t54 - 0.6, t54 - 0.2)
        # two stacks: goods bought vs goods sold
        for k, (lab, hgt, col) in enumerate((("BUYS FROM THE WORLD", 1.0, CORAL), ("SELLS TO THE WORLD", 0.55, TEAL))):
            x = 640 + k * 640; hh = 460 * hgt * P(t, t52 + 0.2 * k, t52 + 0.2 * k + 1.0, eo3)
            for j in range(int(hh / 46)):
                iso_box(ctx, x, 820 - j * 46, 150, 40, col, a) if False else block(ctx, x - 140, 820 - (j + 1) * 46, 280, 42, col, a)
            font(ctx, 28, "Bold"); text(ctx, lab, x, 880, A_(WHITE, a), align="center", spacing=2)
            font(ctx, 24, "Medium"); text(ctx, "GOODS", x, 915, A_(MUTED, a), align="center", spacing=3)
        if t > t53 - 0.2:
            ctx.set_source_rgba(*AMBER[:3], a); ctx.set_dash([14, 10]); ctx.set_line_width(4)
            yt = 820 - 460; ys = 820 - 460 * 0.55
            ctx.move_to(1000, yt); ctx.line_to(1500, yt); ctx.move_to(1000, ys); ctx.line_to(1500, ys); ctx.stroke(); ctx.set_dash([])
            arrow(ctx, 1500, ys, 1500, yt, P(t, t53 - 0.1, t53 + 0.4), AMBER, lw=5)
            odometer(ctx, "$337bn", 1530, (yt + ys) / 2 + 30, 72, A_(AMBER2, a), P(t, wt(53, "three") - 0.1, wt(53, "three") + 1.0), align="left")
            chip(ctx, "GOODS GAP 2025-26", 1650, yt - 50, P(t, t53, t53 + 0.4) * a, size=24)
        ctx.restore()
        src_tag(ctx, "Source: RBI balance of payments, 2025-26", P(t, t53, t53 + 0.4))
        return
    # the bridge with a missing piece the width of the goods gap
    a = P(t, t54 - 0.2, t54 + 0.4)
    x_a, x_b = 360, 1560; deck_y = 500; th = 100
    sc = (x_b - x_a) / GAP
    # river
    ctx.save(); ctx.push_group(); sea(ctx, 800, t, 1.0, 0.0, col=hexc("123A66")); ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    bridge_deck(ctx, -200, x_a, deck_y, th, a); bridge_deck(ctx, x_b, W + 200, deck_y, th, a)
    for px in (120, x_a - 60, x_b + 60, 1800): pillar(ctx, px, deck_y + th, 60, 1000, a)
    font(ctx, 26, "Bold"); text(ctx, "GOODS INDIA BUYS", 60, deck_y - 30, A_(MUTED, a), spacing=2)
    text(ctx, "GOODS INDIA SELLS", W - 60, deck_y - 30, A_(MUTED, a), align="right", spacing=2)
    # gap outline
    gp = P(t, t54 + 0.1, t54 + 0.6)
    ctx.set_source_rgba(*CORAL[:3], 0.8 * gp * a); ctx.set_dash([12, 10]); ctx.set_line_width(3); ctx.rectangle(x_a, deck_y, x_b - x_a, th); ctx.stroke(); ctx.set_dash([])
    font(ctx, 30, "Black"); text(ctx, "$337bn MISSING", (x_a + x_b) / 2, deck_y + th + 60, A_(CORAL, gp * a * (1 - P(t, t55, t55 + 0.4))), align="center")
    # blocks slide in from above
    def drop_block(x0, w_, t0, col, lab, sub):
        u = P(t, t0, t0 + 0.8, eo5)
        if u <= 0: return
        y = mix(deck_y - 520, deck_y, u)
        block(ctx, x0, y, w_, th, col, 1.0, label=lab, sub=None, size=34)
        if sub and u >= 1:
            font(ctx, 28, "Bold"); text(ctx, sub, x0 + w_ / 2, deck_y - 30, A_(WHITE, P(t, t0 + 0.6, t0 + 1.0)), align="center")
    drop_block(x_a, SERV * sc, wt(55, "services") - 0.3, TEAL, "$217bn", "SERVICES, LIKE SOFTWARE")
    drop_block(x_a + SERV * sc, MID * sc, wt(56, "money") - 0.3, AMBER, "FAMILY", None)
    if t > wt(56, "money") + 0.5:
        callout(ctx, t, wt(56, "money") + 0.5, x_a + SERV * sc + MID * sc / 2, deck_y + th, x_a + SERV * sc + MID * sc / 2 - 120, deck_y + 260, "MONEY FROM FAMILIES ABROAD (WITH OTHER FLOWS)", size=26)
    if t > t57 - 0.2:
        lp_ = P(t, t57, t57 + 0.5)
        x0 = x_b - LEFT * sc
        ctx.set_source_rgba(*CORAL[:3], 0.35 * lp_ * (0.6 + 0.4 * math.sin(t * 6))); ctx.rectangle(x0, deck_y, LEFT * sc, th); ctx.fill()
        font(ctx, 40, "Black"); text(ctx, "$25bn LEFT", x0 + LEFT * sc / 2 + 30, deck_y + th + 70, A_(CORAL, lp_), align="center", shadow=lp_)
    if t > t58 - 0.3:
        chip(ctx, "SINCE 2010: ABOUT 2 IN EVERY 5 DOLLARS OF THE GOODS GAP", W / 2, 230, P(t, wt(58, "two") - 0.2, wt(58, "two") + 0.2), size=28)
    ctx.restore()
    reason_card(ctx, t, t51, t52 - 0.05, 2, "It helps", "fill a gap")
    src_tag(ctx, "Source: RBI balance of payments, 2025-26; RBI Bulletin, March 2025", a * (1 - P(t, t51 - 0.2, t51)) if t < t52 else a)
ev(L(51) - 0.1, "gearin", 0.6); ev(L(52) + 0.1, "build", 0.6); ev(wt(53, "three") - 0.1, "roll", 0.5); boom_at(wt(53, "three") + 1.0, 0.3, 0.4)
ev(L(54) - 0.1, "crumble", 0.6); ev(L(54) + 0.3, "creak", 0.5); ev(wt(55, "services") + 0.5, "stone", 0.9); SHAKE.append((wt(55, "services") + 0.5, 0.25))
ev(wt(56, "money") + 0.5, "stone", 0.9); SHAKE.append((wt(56, "money") + 0.5, 0.25)); ev(L(57), "error", 0.4); ev(wt(58, "two") - 0.2, "pop", 0.6)

# =========================================================== M  scissors: the cost of sending (lines 59-67)
COSTS = [("WORLD AVERAGE", 6.65, (62, "six")), ("TO INDIA", 5.02, (63, "five")), ("TO INDIA, ONLINE", 4.0, (64, "four")), ("UN TARGET", 3.0, (65, "three"))]
def scene_cut(ctx, t):
    t59, t60, t61, t62, t66, t67, t68 = L(59), L(60), L(61), L(62), L(66), L(67), L(68)
    if t < t62 - 0.3:
        # one big strip: fee and exchange rate nibble at it, then the scissors arrive
        kwords(ctx, "Sending money is not free", W / 2, 200, t, wt(59, "sending") - 0.1, 64, WHITE, weight="Black")
        ctx.save(); cam(ctx, t, [(t59 - 0.3, 1.0, 960, 540), (t61, 1.0, 960, 540), (t61 + 0.6, 1.1, 1300, 560, eo5)], wob=0.6)
        cutp = P(t, wt(61, "cutting") - 0.1, wt(61, "cutting") + 0.2)
        money_strip(ctx, 360, 420, 1200, 170, 1.0, "$200", cut=0.08 * cutp, cut_off=P(t, wt(61, "cutting") + 0.2, wt(61, "cutting") + 1.0, eo3), gap=12 * cutp)
        chip(ctx, "FEE", 760, 700, P(t, wt(60, "fee") - 0.1, wt(60, "fee") + 0.3), col=CORAL, size=34, tcol=WHITE)
        chip(ctx, "EXCHANGE RATE", 1120, 700, P(t, wt(60, "exchange") - 0.1, wt(60, "exchange") + 0.3), col=CORAL, size=34, tcol=WHITE)
        sp = P(t, t61 - 0.2, t61 + 0.6, eo5)
        op = 0.6 + 0.4 * math.sin(t * 9) if cutp < 1 else 0.05
        scissors(ctx, mix(2100, 1560 - 0.08 * 1200 + 40, sp), 505, 200, op if sp > 0.9 else 0.8, sp, rot=math.pi)
        ctx.restore(); return
    ctx.save(); cam(ctx, t, [(t62 - 0.3, 1.0, 960, 540), (t66 - 0.2, 1.0, 960, 540), (t66 + 0.5, 1.0, 960, 540, eo5), (t67 - 0.4, 1.0, 960, 540), (t67 + 0.3, 1.0, 960, 540, eio)], wob=0.5)
    if t < t67 - 0.2:
        a = 1 - P(t, t67 - 0.5, t67 - 0.2)
        font(ctx, 26, "Bold"); text(ctx, "COST OF SENDING $200, MID-2024", 140, 170, A_(MUTED, a), spacing=3)
        full = 1100
        for k, (lab, pct, (li, w_)) in enumerate(COSTS):
            y = 230 + k * 150; t0 = wt(li, w_) - 0.15
            pa = P(t, t0 - 0.2, t0 + 0.3)
            if pa <= 0: continue
            font(ctx, 28, "Bold"); text(ctx, lab, 140, y + 70, A_(WHITE if k < 3 else AMBER2, pa * a))
            cu = P(t, t0 + 0.2, t0 + 0.45); fall = P(t, t0 + 0.45, t0 + 1.2, eo3)
            frac = pct / 100 * 4      # cut piece drawn 4x wider so it is visible; labelled
            money_strip(ctx, 560, y + 20, full, 90, pa * a, "$200", cut=frac * cu, cut_off=fall * 0.12, gap=14 * cu)
            sx = 560 + full * (1 - frac)
            if cu < 1: scissors(ctx, sx + 20, y + 65, 90, 0.8 * (1 - cu), pa * a * (1 - cu), rot=math.pi / 2)
            font(ctx, 34, "Black"); text(ctx, f"{pct:g}%", sx - 30, y + 80, A_(CORAL if k < 3 else AMBER2, pa * a * cu), align="right")
            text(ctx, f"${2 * pct:.2f}".replace(".00", ""), 560 + full + 30, y + 80, A_(CORAL if k < 3 else AMBER2, pa * a * P(t, t0 + 0.6, t0 + 1.0)))
        chip(ctx, "CUT PIECES DRAWN 4x WIDER", 1500, 170, a * P(t, t62 + 1.0, t62 + 1.4), col=MUTED, size=20, tcol=MUTED)
        if t > t66 - 0.3:
            stamp(ctx, "EVERY 1% = $2", 1300, 880, t, wt(66, "every") - 0.1, 60, AMBER, rot=-0.05, sub="THAT NEVER REACHES THE FAMILY")
    if t > t67 - 0.3:
        b = P(t, t67 - 0.2, t67 + 0.3)
        for k in range(4):
            lit = P(t, wt(67, "three") - 0.2 + 0.15 * k, wt(67, "three") + 0.15 * k) if k < 3 else 0
            x = 570 + k * 260
            phone(ctx, x, 520, 1.0, b * (0.4 + 0.6 * (lit if k < 3 else 0.3)))
            if lit > 0: glow(ctx, x, 520, 160, AMBER, 0.35 * lit); envelope(ctx, x, 520, 60, lit * b)
        font(ctx, 54, "Black"); text(ctx, "About 3 in 4 sent digitally", W / 2, 260, A_(WHITE, b * P(t, wt(67, "three") - 0.1, wt(67, "three") + 0.3)), align="center", shadow=b)
        font(ctx, 26, "Bold"); text(ctx, "MONEY THROUGH TRANSFER COMPANIES, RBI SURVEY", W / 2, 820, A_(MUTED, b), align="center", spacing=2)
    ctx.restore()
    src_tag(ctx, "Source: RBI Bulletin, March 2025 (World Bank cost data); UN SDG 10.c", P(t, t62, t62 + 0.4))
ev(wt(60, "fee") - 0.1, "pop", 0.6); ev(wt(60, "exchange") - 0.1, "pop", 0.6); ev(L(61) - 0.1, "slide", 0.5); ev(wt(61, "cutting") - 0.05, "snip", 1.0); ev(wt(61, "cutting") + 0.3, "fall", 0.4)
for _l, _p, (li, w_) in COSTS: ev(wt(li, w_) + 0.05, "snip", 0.8); ev(wt(li, w_) + 0.5, "paper", 0.4)
ev(wt(66, "every") - 0.1, "stamp", 0.9); SHAKE.append((wt(66, "every"), 0.3))
for k in range(3): ev(wt(67, "three") - 0.2 + 0.15 * k, "ping", 0.6)

# =========================================================== N  recap (lines 68-70)
def scene_recap(ctx, t):
    t68, t69, t70, t71 = L(68), L(69), L(70), L(71)
    lon0 = mix(55, 80, P(t, t68, t71)); gx, gy, R = 960, 650, 350
    ctx.save(); cam(ctx, t, [(t68 - 0.3, 1.0, 960, 540), (t69, 1.0, 960, 540), (t69 + 1.5, 1.15, 960, 520, eio), (t70 - 0.2, 1.15, 960, 520), (t70 + 0.6, 1.0, 960, 540, eio)], wob=0.6)
    ga = 1 - P(t, t70 - 0.2, t70 + 0.3) * 0.75
    globe(ctx, gx, gy, R, lon0, 14, {"356": 0.9}, alpha=ga)
    stream(ctx, t, gx, gy, R, lon0, 14, SRC7 + ["mx", "ph"] if False else SRC7, t68 - 0.2, a=ga, rate=0.6 + 0.4 * P(t, t69, t69 + 1), env_s=26)
    ctx.restore()
    if t < t69 - 0.1:
        kwords(ctx, "The most money from abroad", W / 2, 150, t, t68 - 0.1, 58, WHITE, weight="Black", alpha=1 - P(t, t69 - 0.4, t69 - 0.1))
    elif t < t70 - 0.1:
        kwords(ctx, "Millions of people", W / 2, 150, t, t69 - 0.05, 64, WHITE, weight="Black", alpha=1 - P(t, t70 - 0.4, t70 - 0.1))
        kwords(ctx, "a little of every month's pay", W / 2, 230, t, wt(69, "little") - 0.1, 50, AMBER2, weight="Bold", alpha=1 - P(t, t70 - 0.4, t70 - 0.1))
    if t > t70 - 0.3:
        a = P(t, t70 - 0.2, t70 + 0.3)
        for k, (nm, tw) in enumerate((("KEEPS THE BOAT STEADY", wt(70, "boat")), ("HELPS FILL THE TRADE GAP", wt(70, "fill")))):
            x = 560 + k * 800
            q = P(t, tw - 0.3, tw + 0.3, eback)
            ctx.save(); ctx.translate(x, 560); SC(ctx, clamp(q, 0, 1.1))
            panel(ctx, -330, -230, 660, 420, a, accent=AMBER)
            if k == 0: boat(ctx, 0, -30, 110, 0.08 * math.sin(t * 2), a, ballast=1.0, label="")
            else:
                bridge_deck(ctx, -280, -60, -40, 40, a); bridge_deck(ctx, 60, 280, -40, 40, a); block(ctx, -60, -40, 120, 40, AMBER, a)
            ctx.restore()
            font(ctx, 30, "Black"); text(ctx, nm, x, 730, A_(WHITE, a * clamp(q)), align="center")
            tick_mark(ctx, x + 280, 380, 50, P(t, tw + 0.2, tw + 0.6) * a, GREEN)
ev(L(68) - 0.1, "plane", 0.5); ev(L(69), "envelope", 0.5); ev(wt(70, "boat") - 0.2, "pop", 0.6); ev(wt(70, "fill") - 0.2, "pop", 0.6)
ev(wt(70, "boat") + 0.3, "ding", 0.4); ev(wt(70, "fill") + 0.3, "ding", 0.4)

# =========================================================== O  takeaway (lines 71-73)
def scene_takeaway(ctx, t):
    t71, t72, t73 = L(71), L(72), L(73)
    ctx.save(); cam(ctx, t, [(t71 - 0.3, 1.1, 960, 540), (t72, 1.0, 960, 540), (t73, 1.0, 960, 540), (t73 + 0.6, 1.06, 960, 520, eo5), (LE(73) + 0.6, 1.0, 960, 540)], wob=0.6)
    chip(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 140, P(t, t71, t71 + 0.4), size=28)
    if t < t72 - 0.1:
        kwords(ctx, "One useful thing", W / 2, 520, t, t71 - 0.05, 110, WHITE, weight="Black", alpha=1 - P(t, t72 - 0.4, t72 - 0.1))
        kwords(ctx, "to take with you", W / 2, 640, t, wt(71, "take") - 0.1, 80, AMBER2, weight="Black", alpha=1 - P(t, t72 - 0.4, t72 - 0.1))
    if t > t72 - 0.3:
        a = P(t, t72 - 0.2, t72 + 0.3) * (1 - P(t, t73 - 0.3, t73))
        y = 430
        items = [("THE FEE", wt(72, "fee")), ("+ THE EXCHANGE RATE", wt(72, "exchange")), ("= THE TOTAL COST", wt(72, "total"))]
        for k, (s, tw) in enumerate(items):
            q = P(t, tw - 0.15, tw + 0.35, eo5)
            panel(ctx, 460, y - 70 + k * 140 + (1 - q) * 40, 1000, 110, a * q, accent=AMBER if k == 2 else SLATE)
            font(ctx, 52, "Black"); text(ctx, s, 520, y + 10 + k * 140 + (1 - q) * 40, A_(AMBER2 if k == 2 else WHITE, a * q))
        kwords(ctx, "Compare them together, before you choose", W / 2, 300, t, wt(72, "compare") - 0.1, 44, WHITE, weight="Bold", alpha=a)
    if t > t73 - 0.3:
        b = P(t, t73 - 0.2, t73 + 0.3)
        doc_x = 560
        panel(ctx, doc_x, 300, 800, 460, b, accent=AMBER)
        font(ctx, 30, "Bold"); text(ctx, "$500 SENT EVERY MONTH", doc_x + 60, 380, A_(MUTED, b), spacing=2)
        font(ctx, 46, "Black"); text(ctx, "2% cheaper = $10 a month", doc_x + 60, 480, A_(WHITE, b * P(t, wt(73, "small") - 0.1, wt(73, "small") + 0.3)))
        q = P(t, wt(73, "adds") - 0.2, wt(73, "adds") + 0.8)
        ow = odometer(ctx, "$120", doc_x + 60, 640, 120, A_(AMBER2, b), q, align="left") or 300
        font(ctx, 46, "Black"); text(ctx, "a year", doc_x + 60 + ow + 24, 640, A_(AMBER2, b * q))
        font(ctx, 28, "Bold"); text(ctx, "for the family at home", doc_x + 64, 700, A_(MUTED, b * P(t, wt(73, "family") - 0.1, wt(73, "family") + 0.3)))
        example_tag(ctx, b, x=doc_x + 760, y=360)
    ctx.restore()
ev(L(71) - 0.4, "riser", 0.5); boom_at(L(71), 0.3, 0.5)
for w_ in ("fee", "exchange", "total"): ev(wt(72, w_) - 0.15, "pop", 0.6)
ev(L(73) - 0.2, "paper", 0.6); ev(wt(73, "adds") - 0.2, "coins", 0.7); ev(wt(73, "adds") + 0.6, "ding", 0.5)

def scene_outro(ctx, t):
    t0 = LE(73) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    kite(ctx, W / 2 + 300, 260 + 10 * math.sin(lt), 60, 0.5 * p, rot=-0.2, t=t)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: Reserve Bank of India, World Bank. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(73) + 0.8, "chime", 0.5)
