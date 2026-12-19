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

from obj6 import *

# ---------- data (UN World Population Prospects, via Our World in Data; 2024 and later are projections) ----------
DEP = {
 "in": [(1950, 69.6), (1960, 75.5), (1970, 81.9), (1980, 77.5), (1990, 74.2), (2000, 66.6), (2010, 56.9), (2020, 48.7), (2025, 46.1), (2030, 44.8), (2034, 44.5), (2040, 45.2), (2050, 48.1), (2060, 54.3)],
 "jp": [(1950, 67.0), (1970, 43.5), (1992, 42.9), (2000, 46.7), (2010, 57.3), (2020, 69.7), (2025, 70.0), (2030, 70.8), (2040, 84.0), (2050, 94.3), (2060, 92.7)],
 "cn": [(1950, 66.2), (1970, 80.2), (1990, 51.8), (2000, 46.1), (2010, 37.2), (2020, 44.1), (2025, 43.5), (2030, 43.8), (2040, 56.2), (2050, 69.1), (2060, 85.0)],
 "kr": [(1950, 83.8), (1970, 83.5), (1990, 44.3), (2000, 39.0), (2010, 37.7), (2016, 36.5), (2020, 38.8), (2025, 43.9), (2030, 50.3), (2040, 70.9), (2050, 90.1), (2060, 103.4)],
}
JPC, CNC, KRC = hexc("E8EEF8"), CORAL, BLUE
def src_un(ctx, a, proj=True):
    src_tag(ctx, "Source: UN World Population Prospects" + (" (2024 on: projection)" if proj else ""), a)

def worker_crowd(ctx, cx, base, n, s, t, a, col=WORK, seed=0, walk=0.0, spread=60):
    for k in range(n):
        x = cx + (k - (n - 1) / 2) * spread + 10 * math.sin(k * 7.3 + seed)
        y = base + (k % 2) * 16
        bob = abs(math.sin(t * 6 + k)) * 6 * walk
        person(ctx, x, y - bob, s * (0.92 + 0.08 * ((k * 3) % 2)), col, a)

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

# =========================================================== A  hook: two porters, India and Japan (lines 0-2)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    ctx.save(); cam(ctx, t, [(0, 1.12, 600, 560), (t1 - 0.3, 1.12, 600, 560), (t1 + 0.4, 1.0, 960, 540, eio), (t2, 1.0, 960, 540), (t3, 1.05, 960, 560)], wob=0.7)
    # split screen divider slides in on line 1
    d = P(t, t1 - 0.3, t1 + 0.3, eio)
    ctx.set_source_rgba(*SLATE[:3], 0.6 * d); ctx.rectangle(W / 2 - 2, 260, 4, 560 * d); ctx.fill()
    ground = 820
    ctx.set_source_rgba(*hexc("1A2A47")[:3], 1); rrect(ctx, 120, ground, 1680, 10, 5); ctx.fill()
    # India porter
    xi = mix(560, 480, d)
    flag_circle(ctx, "in", xi - 250, 330, 44, P(t, 0.2, 0.6))
    porter(ctx, xi, ground, 150, 4.6 * P(t, 0.4, 1.6, eo5), 1.0, t, walk=0.8)
    font(ctx, 26, "Bold"); text(ctx, "INDIA", xi - 190, 340, A_(WHITE, P(t, 0.2, 0.6)), spacing=4)
    tn = wt(0, "forty") - 0.2
    odometer(ctx, "46", xi + 250, 520, 170, A_(AMBER2, 1), P(t, tn, tn + 1.0))
    font(ctx, 24, "Bold"); text(ctx, "DEPENDENTS", xi + 250, 580, A_(MUTED, P(t, tn + 0.5, tn + 0.9)), align="center", spacing=2)
    text(ctx, "PER 100 WORKERS", xi + 250, 614, A_(MUTED, P(t, tn + 0.5, tn + 0.9)), align="center", spacing=2)
    # Japan porter
    if t > t1 - 0.3:
        xj = 1400
        ja = P(t, t1 - 0.2, t1 + 0.3)
        flag_circle(ctx, "jp", xj - 250, 330, 44, ja)
        font(ctx, 26, "Bold"); text(ctx, "JAPAN", xj - 190, 340, A_(WHITE, ja), spacing=4)
        porter(ctx, xj, ground, 150, 7.0 * P(t, t1, t1 + 1.4, eo5), ja, t + 0.7, walk=0.6)
        tj = wt(1, "seventy") - 0.2
        odometer(ctx, "70", xj + 270, 520, 170, A_(CORAL, ja), P(t, tj, tj + 1.0))
        font(ctx, 24, "Bold"); text(ctx, "DEPENDENTS", xj + 270, 580, A_(MUTED, ja * P(t, tj + 0.5, tj + 0.9)), align="center", spacing=2)
        text(ctx, "PER 100 WORKERS", xj + 270, 614, A_(MUTED, ja * P(t, tj + 0.5, tj + 0.9)), align="center", spacing=2)
    ctx.restore()
    a0 = 1 - P(t, t2 - 0.4, t2 - 0.1)
    if a0 > 0:
        kwords(ctx, "Who carries the load?", W / 2, 150, t, 0.25, 66, WHITE, weight="Black", alpha=a0)
    src_un(ctx, P(t, 1.0, 1.5) * (1 - P(t, t3 - 0.5, t3 - 0.2)), proj=False)
    if t > t2 - 0.3:
        a2 = 1 - P(t, t3 - 0.4, t3 - 0.1)
        kwords(ctx, "A bonus for India", W / 2, 150, t, t2 - 0.1, 66, AMBER2, weight="Black", alpha=a2)
        hp = P(t, wt(2, "deadline") - 0.3, wt(2, "deadline") + 0.3, eback)
        hourglass(ctx, W / 2, 245, 105 * clamp(hp, 0, 1.1), 1 - 0.3 * P(t, wt(2, "deadline"), t3 + 1), a2, t)
        chip(ctx, "WITH A DEADLINE", W / 2, 345, a2 * P(t, wt(2, "deadline"), wt(2, "deadline") + 0.3), col=CORAL, tcol=CORAL, size=28)
ev(0.4, "bag", 0.5); ev(0.9, "bag", 0.4); ev(1.3, "bag", 0.4); ev(wt(0, "forty") - 0.2, "roll", 0.6)
ev(L(1) - 0.3, "whoosh", 0.5); ev(L(1) + 0.2, "bag", 0.5); ev(L(1) + 0.7, "bag", 0.5); ev(wt(1, "seventy") - 0.2, "roll", 0.6); boom_at(wt(1, "seventy") + 0.8, 0.35, 0.5)
ev(wt(2, "bonus") - 0.1, "chime", 0.5); ev(wt(2, "deadline") - 0.3, "pop", 0.7); ev(wt(2, "deadline"), "sand", 0.6)

# =========================================================== B  the name and three questions (lines 3-4)
def scene_word(ctx, t):
    t3, t4 = L(3), L(4)
    ctx.save(); cam(ctx, t, [(t3 - 0.3, 1.12, 960, 520), (t4, 1.0, 960, 540, eo5), (LE(4) + 0.5, 1.04, 960, 540)], wob=0.6)
    p = P(t, t3 - 0.1, t3 + 0.6, eback)
    ctx.save(); ctx.translate(W / 2, 450); ctx.rotate(-0.02 * (1 - clamp(p))); SC(ctx, clamp(p, 0, 1.05))
    panel(ctx, -700, -220, 1400, 400, 1.0, r=24, accent=AMBER)
    font(ctx, 26, "Bold"); text(ctx, "WHAT ECONOMISTS CALL IT", -620, -145, A_(AMBER2, 1), spacing=6)
    ctx.restore()
    if p > 0.6:
        tw = wt(3, "demographic") - 0.15
        kwords(ctx, "the demographic", W / 2 - 620, 420, t, tw, 104, WHITE, weight="Black", align="left")
        kwords(ctx, "dividend", W / 2 - 620, 540, t, wt(3, "dividend") - 0.15, 104, AMBER2, weight="Black", align="left")
        marker(ctx, W / 2 - 628, 552, 470, 14, P(t, wt(3, "dividend") + 0.3, wt(3, "dividend") + 0.8))
    voucher(ctx, W / 2 + 520, 470, 330, 170, P(t, wt(3, "dividend"), wt(3, "dividend") + 0.4), rot=0.08 + 0.02 * math.sin(t * 2))
    ctx.restore()
    if t > t4 - 0.3:
        qchips(ctx, t, [("WHAT IS IT?", wt(4, "what") - 0.1), ("WHEN DOES IT END?", wt(4, "when") - 0.1), ("WHAT DECIDES IT?", wt(4, "decides") - 0.1)], 800, 1.0)
ev(L(3) - 0.1, "flip", 0.7); ev(wt(3, "dividend") - 0.1, "hit", 0.6); ev(wt(3, "dividend") + 0.3, "draw", 0.4); ev(wt(3, "dividend"), "paper", 0.5)
for w_ in ("what", "when", "decides"): ev(wt(4, w_) - 0.1, "pop", 0.6)

# =========================================================== C  one family (lines 5-8)
def scene_family(ctx, t):
    t5, t6, t7, t8, t9 = L(5), L(6), L(7), L(8), L(9)
    ctx.save(); cam(ctx, t, [(t5 - 0.3, 1.15, 960, 520), (t6, 1.0, 960, 540, eio), (t7 - 0.2, 1.0, 960, 540), (t7 + 0.6, 1.08, 900, 560, eio), (t8, 1.0, 960, 540, eio), (t9, 1.04, 1000, 520)], wob=0.6)
    hx = 620
    house(ctx, hx, 560, 1.35, P(t, t5 - 0.1, t5 + 1.2), WHITE, 1.0, fillc=AMBER, lw=7)
    grown = P(t, wt(7, "grown") - 0.2, wt(7, "grown") + 0.8, eio)
    # five people: 0 parent earner, 1 parent, 2-3 children, 4 grandparent
    for k in range(5):
        q = P(t, t6 - 0.1 + 0.12 * k, t6 + 0.3 + 0.12 * k, eback)
        if q <= 0: continue
        child = k in (2, 3)
        s = (36 if child else 50) * (1 + 0.38 * grown * child)
        earner = k == 0 or (child and grown > 0.5)
        col = mixc(KID if child else (OLD if k == 4 else hexc("9FB2D3")), WORK, 1.0 if k == 0 else (grown if child else 0))
        x = hx - 400 + k * 200
        person(ctx, x, 880, s * clamp(q, 0, 1.15), col, 1.0)
        if earner:
            icon(ctx, "business", x, 880 - s * 2.6, 26, WORK, clamp(q) * (1 if k == 0 else clamp(grown * 2 - 1)))
    if t > t6 - 0.2 and t < t7 + 0.4:
        font(ctx, 30, "Black"); a = P(t, wt(6, "only") - 0.1, wt(6, "only") + 0.3) * (1 - P(t, t7 - 0.1, t7 + 0.3))
        chip(ctx, "1 EARNS", hx - 200, 640, a, size=28)
        chip(ctx, "4 DEPEND", hx + 200, 640, a, col=SLATE, tcol=WHITE, size=28)
    if t > t7 - 0.2:
        chip(ctx, "SOME YEARS LATER", hx, 230, P(t, t7 - 0.1, t7 + 0.3) * (1 - P(t, t8 - 0.2, t8 + 0.2)), size=28)
        a = P(t, wt(7, "three") - 0.1, wt(7, "three") + 0.3)
        chip(ctx, "3 EARN", hx - 200, 640, a, size=28); chip(ctx, "2 DEPEND", hx + 200, 640, a, col=SLATE, tcol=WHITE, size=28)
    # right: money for each person
    pa = P(t, wt(6, "income") - 0.3, wt(6, "income") + 0.3)
    if pa > 0:
        panel(ctx, 1240, 300, 560, 520, pa, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, "MONEY FOR EACH PERSON", 1290, 360, A_(MUTED, pa), spacing=2)
        f = mix(0.2, 0.6, P(t, wt(8, "suddenly") - 0.2, wt(8, "suddenly") + 0.8, eio))
        meter(ctx, 1290, 410, 460, f, pa, AMBER)
        font(ctx, 24, "Bold"); text(ctx, "LEFT OVER TO SAVE", 1290, 520, A_(MUTED, pa), spacing=2)
        sv = P(t, wt(8, "save") - 0.3, wt(8, "save") + 1.0, eo5)
        for j in range(int(1 + 6 * sv)):
            ctx.set_source_rgba(*AMBER2[:3], pa); rrect(ctx, 1300 + j * 64, 560 - 0, 54, 54, 27); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], pa); ctx.set_line_width(3); ctx.arc(1327 + j * 64, 587, 19, 0, 6.283); ctx.stroke()
        icon(ctx, "savings", 1520, 720, 50, AMBER2, pa * clamp(sv * 2))
    if t > t8 - 0.3:
        b = P(t, t8 - 0.2, t8 + 0.3) * (1 - P(t, t9 - 0.4, t9 - 0.1))
        chip(ctx, "NOT A LOTTERY WIN", 1520, 250, b, col=CORAL, tcol=CORAL, size=26)
    example_tag(ctx, P(t, t5, t5 + 0.5) * (1 - P(t, t9 - 0.4, t9 - 0.1)))
    ctx.restore()
ev(L(5) - 0.1, "draw", 0.5)
for k in range(5): ev(L(6) - 0.1 + 0.12 * k, "pop", 0.4)
ev(L(7) - 0.1, "flip", 0.6); ev(wt(7, "grown") - 0.2, "riser", 0.4); ev(wt(7, "three"), "ding", 0.5)
ev(wt(8, "suddenly") - 0.2, "coins", 0.6); ev(wt(8, "save") - 0.2, "coins", 0.5); ev(L(8), "stamp", 0.4)

# =========================================================== D  what it means, the age ruler, the ratio (lines 9-12)
def scene_define(ctx, t):
    t9, t10, t11, t12, t13 = L(9), L(10), L(11), L(12), L(13)
    ctx.save(); cam(ctx, t, [(t9 - 0.3, 1.05, 960, 540), (t10, 1.0, 960, 540, eio), (t12 - 0.2, 1.0, 960, 540), (t12 + 0.6, 1.06, 960, 560, eio), (t13, 1.06, 960, 560)], wob=0.5)
    a9 = 1 - P(t, t10 - 0.4, t10 - 0.1)
    if a9 > 0:
        kwords(ctx, "A bonus that comes when a country has", W / 2, 300, t, t9 + 0.4, 50, WHITE, weight="Bold", alpha=a9)
        kwords(ctx, "MANY workers", 520, 470, t, wt(9, "many") - 0.1, 80, WORK, weight="Black", alpha=a9)
        kwords(ctx, "FEWER dependents", 1380, 470, t, wt(9, "fewer") - 0.1, 80, CORAL, weight="Black", alpha=a9)
        q = P(t, wt(9, "fewer"), wt(9, "fewer") + 0.6)
        worker_crowd(ctx, 520, 760, 6, 40, t, a9 * q, WORK, spread=95)
        worker_crowd(ctx, 1380, 760, 3, 30, t, a9 * q, KID, spread=110)
    if t > t10 - 0.3:
        b = P(t, t10 - 0.2, t10 + 0.2) * (1 - P(t, t12 - 0.4, t12 - 0.1))
        lit = (P(t, wt(11, "children") - 0.2, wt(11, "children") + 0.2), 1.0, P(t, wt(11, "adults") - 0.2, wt(11, "adults") + 0.2))
        ctx.save(); ctx.translate(0, 0)
        age_ruler(ctx, 260, 1660, 480, P(t, t10 - 0.1, t10 + 1.4), b, lit)
        ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "AGE IN YEARS", W / 2, 630, A_(MUTED, b), align="center", spacing=4)
        for k, (x, lab, tw) in enumerate(((470, "DEPEND", wt(11, "children")), (1440, "DEPEND", wt(11, "adults")))):
            q = P(t, tw - 0.1, tw + 0.3, eback)
            chip(ctx, lab, x, 740, b * clamp(q), col=CORAL, tcol=CORAL, size=26)
        chip(ctx, "WORKING AGE", 960, 740, b * P(t, t10, t10 + 0.4), size=26)
    if t > t12 - 0.3:
        c = P(t, t12 - 0.2, t12 + 0.3)
        font(ctx, 28, "Bold"); text(ctx, "THE NUMBER TO WATCH", W / 2, 260, A_(AMBER2, c), align="center", spacing=6)
        kwords(ctx, "dependency ratio", W / 2, 370, t, wt(12, "dependency") - 0.1, 96, WHITE, weight="Black")
        q = P(t, wt(12, "many") - 0.2, wt(12, "many") + 0.5, eo5)
        panel(ctx, 460, 450, 1000, 360, c * q, accent=AMBER)
        font(ctx, 40, "Black")
        text(ctx, "children + people 65 and above", W / 2, 560, A_(CORAL, c * q), align="center")
        ctx.set_source_rgba(*WHITE[:3], c * q); rrect(ctx, 560, 600, 800 * P(t, wt(12, "every") - 0.2, wt(12, "every") + 0.4), 6, 3); ctx.fill()
        text(ctx, "100 people aged 15 to 64", W / 2, 690, A_(WORK, c * P(t, wt(12, "hundred") - 0.1, wt(12, "hundred") + 0.3)), align="center")
        font(ctx, 26, "Bold"); text(ctx, "dependents for every hundred people of working age", W / 2, 770, A_(MUTED, c * P(t, wt(12, "working") - 0.1, wt(12, "working") + 0.4)), align="center")
    ctx.restore()
ev(wt(9, "many") - 0.1, "hit", 0.5); ev(wt(9, "fewer") - 0.1, "hit", 0.5); ev(wt(9, "fewer"), "pop", 0.4)
ev(L(10) - 0.1, "draw", 0.6); ev(L(10) + 0.4, "pop", 0.4); ev(L(10) + 0.9, "pop", 0.4)
ev(wt(11, "children") - 0.1, "pop", 0.6); ev(wt(11, "adults") - 0.1, "pop", 0.6)
ev(L(12) - 0.2, "whoosh", 0.4); ev(wt(12, "dependency") - 0.1, "hit", 0.6); ev(wt(12, "every") - 0.2, "draw", 0.5)

# =========================================================== E  a line of porters: 74 bags in 1990, 46 in 2025 (lines 13-16)
def scene_porters(ctx, t):
    t13, t14, t15, t16, t17 = L(13), L(14), L(15), L(16), L(17)
    ctx.save(); cam(ctx, t, [(t13 - 0.3, 1.25, 500, 640), (t13 + 1.6, 1.0, 960, 560, eio), (t15 - 0.2, 1.0, 960, 560), (t15 + 0.8, 1.08, 960, 600, eio), (t16 + 0.6, 1.0, 960, 560, eio), (t17, 1.02, 960, 560)], wob=0.6)
    ground = 900
    ctx.set_source_rgba(*hexc("1A2A47")[:3], 1); rrect(ctx, 80, ground, 1760, 10, 5); ctx.fill()
    tot = mix(0.0, 74.0, P(t, t13 + 0.6, t14 + 0.8, eo5))
    tot = mix(tot, 46.0, P(t, wt(15, "carry") - 0.4, wt(15, "carry") + 0.8, eio))
    porter_line(ctx, 220, 1700, ground, 10, 88, tot, P(t, t13 - 0.2, t13 + 0.5), t, walk=0.7)
    ctx.restore()
    # labels
    a = P(t, wt(13, "hundred") - 0.1, wt(13, "hundred") + 0.4) * (1 - P(t, t14 - 0.3, t14))
    if a > 0:
        kwords(ctx, "100 porters, every child or older person is one bag", W / 2, 270, t, t13 + 0.2, 44, WHITE, weight="Bold", alpha=a)
        chip(ctx, "1 PORTER = 10 WORKERS", W / 2 - 230, 340, a, size=24)
        chip(ctx, "BAGS ARE SHARED", W / 2 + 230, 340, a, size=24)
    if t > t14 - 0.3:
        b = P(t, t14 - 0.2, t14 + 0.3)
        yr = "1990" if t < wt(15, "twenty") - 0.2 else "2025"
        flap_text(ctx, yr, W / 2 - 420, 230, 76, 110, 8, t, t14 - 0.1 if yr == "1990" else wt(15, "twenty") - 0.2, b)
        font(ctx, 30, "Bold"); text(ctx, "BAGS PER 100 WORKERS", W / 2 + 40, 250, A_(MUTED, b), spacing=2)
        odometer(ctx, str(int(round(tot))), W / 2 + 40, 370, 110, A_(CORAL if tot > 60 else AMBER2, b), 1.0)
        src_un(ctx, b * (1 - P(t, t17 - 0.4, t17 - 0.1)), proj=False)
    if t > t16 - 0.3:
        c = P(t, t16 - 0.2, t16 + 0.3) * (1 - P(t, t17 - 0.3, t17))
        chip(ctx, "EACH INCOME STRETCHES FURTHER", W / 2 + 560, 300, c * P(t, wt(16, "stretch") - 0.2, wt(16, "stretch") + 0.2), size=26)
        chip(ctx, "MORE SAVED AND INVESTED", W / 2 + 560, 370, c * P(t, wt(16, "saved") - 0.2, wt(16, "saved") + 0.2), col=GREEN, tcol=GREEN, size=26)
for k in range(8): ev(L(13) + 0.6 + k * (L(14) + 0.8 - L(13) - 0.6) / 8, "bag", 0.35)
ev(L(14) - 0.1, "flap", 0.6); ev(wt(15, "twenty") - 0.2, "flap", 0.6); ev(wt(15, "carry") - 0.4, "lift", 0.6)
ev(wt(16, "stretch") - 0.2, "pop", 0.5); ev(wt(16, "saved") - 0.2, "coins", 0.5)

# =========================================================== F  the valley road: the load falls, bottoms out, rises (lines 17-20)
VAL = [(0, 82), (1, 74), (2, 60), (3, 50), (4, 45), (5, 46), (6, 55), (7, 70), (8, 86)]
VALD = dense(VAL, 0.05)
def val_xy(u):
    pts = series_xy(VALD, 200, 1720, 900, 420, 0, 8, 30, 100)
    k = clamp(u) * (len(pts) - 1); i = min(int(k), len(pts) - 2); f = k - i
    return pts, mix(pts[i][0], pts[i + 1][0], f), mix(pts[i][1], pts[i + 1][1], f), mix(VALD[i][1], VALD[i + 1][1], f)
def scene_valley(ctx, t):
    t17, t18, t19, t20, t21 = L(17), L(18), L(19), L(20), L(21)
    u = mix(0.12, 0.5, P(t, t17, t18 + 1.0, eio))
    u = mix(u, 0.84, P(t, wt(19, "starts") - 1.2, wt(19, "again") + 0.6, eio))
    pts, px, py, v = val_xy(u)
    ctx.save(); cam(ctx, t, [(t17 - 0.3, 1.3, px, py - 120), (t19 - 0.4, 1.3, mix(px, 960, 0.3), py - 120, eio), (wt(19, "starts"), 1.0, 960, 560, eio), (t20, 1.0, 960, 560), (t21, 1.0, 960, 560)], wob=0.6)
    # the road
    ctx.set_source_rgba(*hexc("1A2A47")[:3], 1)
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.line_to(pts[-1][0], 1000); ctx.line_to(pts[0][0], 1000); ctx.close_path(); ctx.fill()
    draw_series(ctx, pts, 1.0, SLATE, 1.0, lw=10)
    # window band at the bottom of the valley
    wa = P(t, t20 - 0.2, t20 + 0.6)
    if wa > 0:
        x0 = series_xy([(3.3, 0)], 200, 1720, 900, 420, 0, 8, 30, 100)[0][0]; x1 = series_xy([(5.6, 0)], 200, 1720, 900, 420, 0, 8, 30, 100)[0][0]
        ctx.set_source_rgba(*AMBER[:3], 0.16 * wa); ctx.rectangle(x0, 380, (x1 - x0) * wa, 600); ctx.fill()
        font(ctx, 34, "Black"); text(ctx, "THE WINDOW FOR THE BONUS", (x0 + x1) / 2, 360, A_(AMBER2, wa), align="center")
    draw_series(ctx, pts[: max(2, int(len(pts) * u))], 1.0, AMBER, 1.0, lw=10)
    # lowest point marker
    lo = P(t, wt(19, "lowest") - 0.2, wt(19, "lowest") + 0.3, eback)
    if lo > 0:
        mx, my = series_xy([(4.4, 44.6)], 200, 1720, 900, 420, 0, 8, 30, 100)[0]
        ctx.set_source_rgba(*AMBER2[:3], 1); ctx.arc(mx, my, 14 * clamp(lo, 0, 1.2), 0, 6.283); ctx.fill()
        callout(ctx, t, wt(19, "lowest"), mx, my, mx, my + 160, "LOWEST POINT", col=AMBER)
    porter(ctx, px, py, 84, v / 10, 1.0, t, walk=1.0)
    ctx.restore()
    # line 18 why
    a18 = P(t, t18 - 0.2, t18 + 0.3) * (1 - P(t, t19 - 0.3, t19))
    if a18 > 0:
        chip(ctx, "FEWER BABIES", 520, 250, a18 * P(t, wt(18, "fewer") - 0.1, wt(18, "fewer") + 0.2), col=KID, tcol=KID, size=28)
        chip(ctx, "LONGER LIVES", 900, 250, a18 * P(t, wt(18, "longer") - 0.1, wt(18, "longer") + 0.2), col=OLD, tcol=OLD, size=28)
        chip(ctx, "CHILDREN GROW UP, WORKERS GROW OLD", 1380, 250, a18 * P(t, wt(18, "grow") - 0.1, wt(18, "grow") + 0.2), size=24)
    a17 = P(t, t17, t17 + 0.4) * (1 - P(t, t18 - 0.3, t18))
    if a17 > 0: kwords(ctx, "But the load does not keep falling", W / 2, 250, t, t17 + 0.1, 56, WHITE, weight="Black", alpha=a17)
    example_tag(ctx, P(t, t17, t17 + 0.4) * (1 - P(t, t21 - 0.4, t21 - 0.1)))
    font(ctx, 20, "Bold"); text(ctx, "SHAPE ONLY", W - 80, 112, A_(MUTED, P(t, t17, t17 + 0.4) * (1 - P(t, t21 - 0.4, t21 - 0.1))), align="right", spacing=2)
ev(L(17) - 0.1, "whoosh", 0.4)
for w_ in ("fewer", "longer", "grow"): ev(wt(18, w_) - 0.1, "pop", 0.5)
ev(wt(19, "lowest") - 0.2, "ding", 0.6); ev(wt(19, "starts") - 0.4, "bag", 0.5); ev(wt(19, "again"), "bag", 0.5); ev(L(20) - 0.1, "chime", 0.5)

# =========================================================== G  three windows close, then the heavy loads (lines 21-27)
WIN = [("jp", "JAPAN", "1992", "43", 22), ("cn", "CHINA", "2010", "37", 23), ("kr", "SOUTH KOREA", "2016", "36", 24)]
def scene_windows(ctx, t):
    t21, t25, t26, t27, t28 = L(21), L(25), L(26), L(27), L(28)
    ctx.save(); cam(ctx, t, [(t21 - 0.3, 1.0, 960, 560), (L(22) - 0.2, 1.0, 960, 560), (L(22) + 0.5, 1.12, 460, 560, eio), (L(23) + 0.3, 1.12, 960, 560, eio), (L(24) + 0.3, 1.12, 1460, 560, eio),
                          (t25 - 0.1, 1.0, 960, 540, eio), (t26 - 0.2, 1.0, 960, 540)], wob=0.6)
    wa = 1 - P(t, t26 - 0.4, t26 - 0.1)
    if wa > 0:
        for k, (code, nm, yr, val, li) in enumerate(WIN):
            cx = 460 + k * 500; q = P(t, t21 - 0.1 + 0.2 * k, t21 + 0.5 + 0.2 * k, eback)
            shut = P(t, wt(li, "lowest") + 0.3, wt(li, "lowest") + 1.4, eio) * 0.82
            if t > t25 - 0.2: shut = mix(shut, 1.0, P(t, t25, t25 + 0.6, eio))
            ctx.save(); ctx.translate(cx, 560); SC(ctx, clamp(q, 0, 1.08)); ctx.translate(-cx, -560)
            window_frame(ctx, cx, 520, 340, 400, shut, wa, light=1 - 0.6 * shut, t=t)
            flag_circle(ctx, code, cx, 520, 60, wa * (1 - shut * 0.9))
            font(ctx, 34, "Black"); text(ctx, nm, cx, 800, A_(WHITE, wa), align="center")
            ctx.restore()
            r = P(t, wt(li, "lowest") - 0.1, wt(li, "lowest") + 0.3)
            if r > 0:
                font(ctx, 24, "Bold"); text(ctx, "LOWEST IN " + yr, cx, 850, A_(MUTED, wa * r), align="center", spacing=2)
                odometer(ctx, val, cx, 940, 70, A_(AMBER2, wa * r), P(t, wt(li, "lowest") + 0.2, wt(li, "lowest") + 1.0))
        if t > t25 - 0.3: stamp(ctx, "WINDOWS CLOSED", W / 2, 230, t, t25 + 0.5, size=56, col=CORAL)
        src_un(ctx, wa * P(t, L(22), L(22) + 0.4), proj=False)
    if t > t26 - 0.3:
        b = P(t, t26 - 0.2, t26 + 0.3)
        ground = 900
        ctx.set_source_rgba(*hexc("1A2A47")[:3], b); rrect(ctx, 120, ground, 1680, 10, 5); ctx.fill()
        jb = mix(7.0, 9.4, P(t, wt(26, "projects") - 0.2, wt(26, "projects") + 1.4, eio))
        porter(ctx, 620, ground, 110, jb * P(t, t26, t26 + 0.8, eo5), b, t, walk=0.4)
        flag_circle(ctx, "jp", 320, 330, 44, b); font(ctx, 26, "Bold"); text(ctx, "JAPAN", 380, 340, A_(WHITE, b), spacing=4)
        yj = "2025" if t < wt(26, "projects") else "2050"
        font(ctx, 26, "Bold"); text(ctx, yj + (" (PROJECTED)" if yj == "2050" else " (NOW)"), 380, 420, A_(MUTED, b), spacing=2)
        odometer(ctx, str(int(round(jb * 10))), 330, 540, 110, A_(CORAL, b), 1.0, align="left")
        kb = P(t, t27 - 0.2, t27 + 0.3)
        if kb > 0:
            kv = mix(4.4, 10.3, P(t, wt(27, "more") - 0.3, wt(27, "more") + 1.4, eio))
            porter(ctx, 1460, ground, 110, kv * P(t, t27, t27 + 0.6, eo5), b * kb, t + 0.5, walk=0.3)
            flag_circle(ctx, "kr", 1120, 330, 44, b * kb); font(ctx, 26, "Bold"); text(ctx, "SOUTH KOREA", 1180, 340, A_(WHITE, b * kb), spacing=4)
            font(ctx, 26, "Bold"); text(ctx, "2060 (PROJECTED)", 1180, 420, A_(MUTED, b * kb), spacing=2)
            odometer(ctx, str(int(round(kv * 10))), 1130, 540, 110, A_(CORAL, b * kb), 1.0, align="left")
            if kv > 10: stamp(ctx, "MORE BAGS THAN PORTERS", 1460, 240, t, wt(27, "more") + 1.1, size=40, col=CORAL)
        font(ctx, 24, "Bold"); text(ctx, "BAGS PER 100 WORKERS", W / 2, 250, A_(MUTED, b), align="center", spacing=3)
        src_un(ctx, b * (1 - P(t, t28 - 0.4, t28 - 0.1)))
    ctx.restore()
    if t < L(22): kwords(ctx, "Three countries in Asia", W / 2, 236, t, t21, 52, WHITE, weight="Black", alpha=1 - P(t, L(22) - 0.3, L(22)))
for k in range(3): ev(L(21) - 0.1 + 0.2 * k, "pop", 0.4)
for _, _, _, _, li in WIN: ev(wt(li, "lowest") + 0.3, "shutter", 0.6); ev(wt(li, "lowest") + 0.2, "roll", 0.4)
ev(L(25), "shutter", 0.7); boom_at(L(25) + 0.5, 0.5, 0.7)
ev(L(26) - 0.2, "whoosh", 0.4); ev(wt(26, "projects") - 0.2, "lift", 0.5); ev(wt(27, "more") - 0.3, "lift", 0.6); boom_at(wt(27, "more") + 1.1, 0.4, 0.6)

# =========================================================== H  India's window is open (lines 28-30)
def scene_india(ctx, t):
    t28, t29, t30, t31 = L(28), L(29), L(30), L(31)
    X0, X1, Y0, Y1 = 260, 1660, 880, 330
    pts = series_xy(dense(DEP["in"], 0.25), X0, X1, Y0, Y1, 1950, 2060, 30, 90)
    split = next(i for i, (yr, _) in enumerate(dense(DEP["in"], 0.25)) if yr >= 2024)
    ctx.save(); cam(ctx, t, [(t28 - 0.3, 1.0, 960, 540), (t29, 1.0, 960, 540), (wt(29, "lowest"), 1.15, 1220, 680, eio), (wt(29, "fifty", 1) - 0.4, 1.15, 1300, 660, eio), (t30, 1.0, 960, 540, eio)], wob=0.6)
    a = P(t, t28 - 0.2, t28 + 0.3)
    # window behind the chart
    window_frame(ctx, 420, 360, 220, 220, 0.0, a * 0.9 * (1 - P(t, t29 - 0.3, t29)), light=1.0, t=t)
    flag_circle(ctx, "in", 420, 360, 52, a * (1 - P(t, t29 - 0.3, t29)))
    if a > 0 and t < t29:
        kwords(ctx, "India's window is still open", W / 2 + 160, 380, t, t28, 70, AMBER2, weight="Black", alpha=1 - P(t, t29 - 0.4, t29 - 0.1))
    c = P(t, t29 - 0.3, t29 + 0.2)
    if c > 0:
        ctx.set_source_rgba(*SLATE[:3], 0.5 * c); ctx.set_line_width(2)
        font(ctx, 20, "Bold")
        for v in (40, 50, 60, 70, 80):
            y = Y0 - (v - 30) / 60 * (Y0 - Y1)
            ctx.move_to(X0, y); ctx.line_to(X1, y); ctx.stroke(); text(ctx, str(v), X0 - 20, y + 7, A_(MUTED, c), align="right")
        for yr in (1950, 1980, 2000, 2025, 2050):
            x = X0 + (yr - 1950) / 110 * (X1 - X0); text(ctx, str(yr), x, Y0 + 40, A_(MUTED, c), align="center")
        # 50 line
        y50 = Y0 - 20 / 60 * (Y0 - Y1)
        ctx.set_source_rgba(*CORAL[:3], 0.7 * c * P(t, wt(29, "below") - 0.2, wt(29, "below") + 0.3)); ctx.set_line_width(3); ctx.set_dash([12, 10]); ctx.move_to(X0, y50); ctx.line_to(X1, y50); ctx.stroke(); ctx.set_dash([])
        lp = 0.764 * P(t, t29 - 0.1, wt(29, "lowest") - 0.1, eio) + 0.236 * P(t, wt(29, "lowest"), wt(29, "fifty", 1) - 0.1, eio)
        draw_series(ctx, pts, lp, AMBER, c, lw=7, dash_from=split)
        x24 = X0 + 74 / 110 * (X1 - X0)
        chip(ctx, "PROJECTION", x24 + 170, Y0 - 40, c * P(t, wt(29, "projects") - 0.1, wt(29, "projects") + 0.3), col=SLATE, tcol=WHITE, size=22)
        q = P(t, wt(29, "lowest") - 0.1, wt(29, "lowest") + 0.4, eback)
        mx, my = series_xy([(2034, 44.5)], X0, X1, Y0, Y1, 1950, 2060, 30, 90)[0]
        if q > 0:
            ctx.set_source_rgba(*AMBER2[:3], c); ctx.arc(mx, my, 12 * clamp(q, 0, 1.2), 0, 6.283); ctx.fill()
            callout(ctx, t, wt(29, "thirty"), mx, my, mx - 200, my + 70, "2034: ABOUT 44", col=AMBER)
        q2 = P(t, wt(29, "fifty", 1) - 0.1, wt(29, "fifty", 1) + 0.4)
        nx, ny = series_xy([(2050, 48.1)], X0, X1, Y0, Y1, 1950, 2060, 30, 90)[0]
        if q2 > 0:
            ctx.set_source_rgba(*WHITE[:3], c); ctx.arc(nx, ny, 10 * q2, 0, 6.283); ctx.fill()
            callout(ctx, t, wt(29, "fifty", 1), nx, ny, nx + 30, ny - 150, "2050: STILL BELOW 50", col=AMBER)
        zt = 1 - P(t, wt(29, "lowest") - 0.9, wt(29, "lowest") - 0.3) * (1 - P(t, t30 - 0.7, t30))
        font(ctx, 24, "Bold"); text(ctx, "INDIA: DEPENDENTS PER 100 WORKERS", X0, Y1 - 60, A_(MUTED, c * zt), spacing=2)
        src_un(ctx, c)
    if t > t30 - 0.3:
        d = P(t, t30 - 0.2, t30 + 0.4)
        panel(ctx, 1240, 210, 560, 150, d * 0.95, accent=AMBER)
        font(ctx, 30, "Black"); text(ctx, "PROJECTIONS,", 1290, 272, A_(WHITE, d)); text(ctx, "NOT PROMISES", 1290, 320, A_(AMBER2, d))
        hourglass(ctx, 1700, 286, 110, 1 - P(t, t30, t31 + 1.5), d, t)
    ctx.restore()
ev(L(28) - 0.2, "window", 0.6); ev(L(28) + 0.2, "chime", 0.5); ev(L(29) - 0.1, "draw", 0.6); ev(wt(29, "lowest") - 0.1, "ding", 0.6)
ev(wt(29, "fifty", 1) - 0.1, "pop", 0.6); ev(L(30) - 0.2, "sand", 0.6); ev(wt(30, "clock") - 0.1, "tick", 0.6)

# =========================================================== I  a bonus is only a chance (lines 31-32)
def scene_chance(ctx, t):
    t31, t32, t33 = L(31), L(32), L(33)
    ctx.save(); cam(ctx, t, [(t31 - 0.3, 1.15, 960, 540), (t32, 1.0, 960, 540, eo5), (t33, 1.04, 960, 540)], wob=0.5)
    light_sweep(ctx, P(t, t31, t31 + 1.0), AMBER, 0.25)
    a = 1 - P(t, t32 - 0.3, t32)
    if a > 0: kwords(ctx, "Here is the important part", W / 2, 540, t, t31, 84, WHITE, weight="Black", alpha=a)
    if t > t32 - 0.3:
        b = P(t, t32 - 0.2, t32 + 0.5, eback)
        voucher(ctx, W / 2, 520, 820 * clamp(b, 0, 1.05), 400 * clamp(b, 0, 1.05), clamp(b), rot=-0.03, glow_=P(t, wt(32, "chance") - 0.2, wt(32, "chance") + 0.3))
        kwords(ctx, "A chance", 560, 860, t, wt(32, "chance") - 0.2, 64, AMBER2, weight="Black")
        q = P(t, wt(32, "money") - 0.2, wt(32, "money") + 0.3)
        font(ctx, 64, "Black"); text(ctx, "Money in the bank", 1300, 880, A_(WHITE, q * 0.7), align="center")
        strike(ctx, 1010, 1590, 860, P(t, wt(32, "bank") - 0.1, wt(32, "bank") + 0.3))
    ctx.restore()
ev(L(31) - 0.2, "riser", 0.5); ev(L(32) - 0.2, "paper", 0.7); ev(wt(32, "chance") - 0.2, "chime", 0.6); ev(wt(32, "bank") - 0.1, "snip", 0.6)

# =========================================================== J  South Korea and China climb the stairs (lines 33-37)
KR_INC = [(1970, 282), (1980, 1746), (1990, 6813), (2000, 12710), (2010, 24071), (2016, 30832)]
CN_INC = [(1990, 319), (2000, 969), (2010, 4629)]
def scene_stairs(ctx, t):
    t33, t34, t35, t36, t37, t38 = L(33), L(34), L(35), L(36), L(37), L(38)
    base = 860
    ctx.save(); cam(ctx, t, [(t33 - 0.3, 1.08, 760, 600), (t34 + 0.8, 1.08, 760, 610), (t35, 1.0, 960, 540, eio), (t36 - 0.2, 1.0, 960, 540), (t36 + 0.6, 1.06, 1200, 560, eio), (t37, 1.0, 960, 540, eio)], wob=0.6)
    a = P(t, t33 - 0.2, t33 + 0.4) * (1 - P(t, t37 + 1.0, t38 - 0.2) * 0.6)
    flag_circle(ctx, "kr", 260, 270, 44, a); font(ctx, 30, "Black"); text(ctx, "SOUTH KOREA", 320, 282, A_(WHITE, a))
    font(ctx, 22, "Bold"); text(ctx, "AVERAGE INCOME PER PERSON, US DOLLARS A YEAR", 320, 320, A_(MUTED, a), spacing=1)
    p = mix(1 / 6 * P(t, wt(34, "two") - 0.3, wt(34, "two") + 0.3), 1.0, P(t, t35 - 0.2, wt(35, "thirty") + 0.6, eio))
    tops = stair_bars(ctx, 220, base, 170, [v for _, v in KR_INC], [str(y) for y, _ in KR_INC], 31000, 520, p, a, AMBER, t)
    # climber
    k = clamp(p * 6 - 0.5, 0, 5)
    i = int(k); f = k - i
    if tops and a > 0:
        x0, y0, _ = tops[i]; x1, y1, _ = tops[min(i + 1, 5)]
        hop = math.sin(math.pi * f) * 40
        runner(ctx, mix(x0, x1, f), min(y0, mix(y0, y1, f)) - hop, 0.42, t * 9, WHITE, a, lean=0.2)
    if t > wt(34, "two") - 0.3:
        b = P(t, wt(34, "two") - 0.3, wt(34, "two") + 0.3) * a
        font(ctx, 52, "Black"); text(ctx, "$280", tops[0][0], tops[0][1] - 30, A_(WHITE, b), align="center")
    if t > wt(35, "thirty") - 0.3:
        b = P(t, wt(35, "thirty") - 0.3, wt(35, "thirty") + 0.3) * a
        font(ctx, 52, "Black"); text(ctx, "$31,000", tops[5][0], tops[5][1] - 30, A_(AMBER2, b), align="center")
        chip(ctx, "LOWEST LOAD YEAR", tops[5][0], tops[5][1] - 110, b * P(t, wt(35, "lowest") - 0.1, wt(35, "lowest") + 0.3), size=22)
    src_tag(ctx, "Source: World Bank data (via FRED), current US dollars", P(t, t34, t34 + 0.4) * (1 - P(t, t37 + 1.0, t38 - 0.2)))
    if t > t36 - 0.3:
        c = P(t, t36 - 0.2, t36 + 0.3) * (1 - P(t, t37 + 1.0, t38 - 0.2) * 0.6)
        flag_circle(ctx, "cn", 1300, 460, 36, c); font(ctx, 28, "Black"); text(ctx, "CHINA", 1350, 470, A_(WHITE, c))
        q = P(t, wt(36, "three") - 0.3, wt(36, "four") + 0.6, eio)
        ct = stair_bars(ctx, 1330, base, 150, [v for _, v in CN_INC], [str(y) for y, _ in CN_INC], 31000, 520, q, c, CORAL, t)
        font(ctx, 40, "Black"); text(ctx, "$320", ct[0][0], ct[0][1] - 26, A_(WHITE, c * clamp(q * 3)), align="center")
        text(ctx, "$4,600", ct[2][0], ct[2][1] - 26, A_(AMBER2, c * clamp(q * 3 - 2)), align="center")
    if t > t37 - 0.3:
        d = P(t, t37 - 0.2, t37 + 0.4)
        panel(ctx, 520, 360, 880, 300, d, accent=AMBER)
        font(ctx, 30, "Bold"); text(ctx, "WHAT DROVE THE GROWTH", W / 2, 420, A_(MUTED, d), align="center", spacing=3)
        for j in range(5):
            x = 610 + j * 150; q = P(t, t37 + 0.1 * j, t37 + 0.4 + 0.1 * j, eback)
            hl = j == 2 and t > wt(37, "large") - 0.2
            ctx.set_source_rgba(*(AMBER if hl else SLATE)[:3], d * clamp(q)); rrect(ctx, x, 470, 130, 130, 18); ctx.fill()
            if hl:
                worker_crowd(ctx, x + 65, 580, 3, 11, t, d, INK, spread=32)
            else:
                font(ctx, 60, "Black"); text(ctx, "?", x + 65, 560, A_(MUTED, d * clamp(q)), align="center")
        chip(ctx, "ONE OF MANY REASONS", W / 2, 710, d * P(t, wt(37, "one") - 0.1, wt(37, "one") + 0.3), size=28)
    ctx.restore()
ev(L(33) - 0.1, "whoosh", 0.4); ev(wt(34, "two") - 0.3, "step", 0.6)
for k in range(5): ev(L(35) - 0.2 + k * (wt(35, "thirty") + 0.6 - L(35) + 0.2) / 5, "step", 0.5)
ev(wt(35, "thirty") - 0.2, "ding", 0.6)
for k in range(3): ev(wt(36, "three") - 0.3 + k * 0.5, "step", 0.4)
for j in range(5): ev(L(37) + 0.1 * j, "pop", 0.35)
ev(wt(37, "large") - 0.2, "ding", 0.5)

# =========================================================== K  the condition: the voucher needs a JOBS stamp (lines 38-41)
def scene_condition(ctx, t):
    t38, t39, t40, t41, t42 = L(38), L(39), L(40), L(41), L(42)
    ctx.save(); cam(ctx, t, [(t38 - 0.3, 1.1, 960, 480), (t39, 1.0, 960, 540, eio), (t40 - 0.2, 1.0, 960, 540), (wt(40, "jobs") - 0.2, 1.15, 1100, 420, eio), (t41, 1.0, 960, 540, eio), (t42, 1.03, 960, 540)], wob=0.6)
    a = P(t, t38 - 0.2, t38 + 0.4)
    va = a * (1 - P(t, t41 - 0.3, t41) * 0.0)
    vy = mix(420, 300, P(t, t41 - 0.3, t41 + 0.3, eio)); vs = mix(1.0, 0.7, P(t, t41 - 0.3, t41 + 0.3, eio))
    ctx.save(); ctx.translate(W / 2, vy); SC(ctx, vs); ctx.translate(-W / 2, -vy)
    voucher(ctx, W / 2, vy, 720, 340, va, rot=-0.02, stamp_p=P(t, wt(40, "jobs") - 0.1, wt(40, "jobs") + 0.25), glow_=P(t, wt(40, "jobs"), wt(40, "jobs") + 0.6) * (1 - P(t, t41, t41 + 0.5)))
    ctx.restore()
    if t < t39 + 0.2:
        chip(ctx, "BUT THERE WAS A CONDITION", W / 2, 700, a * (1 - P(t, t39 - 0.2, t39 + 0.2)), col=CORAL, tcol=CORAL, size=30)
    # extra workers walk in from the left
    if t > t39 - 0.3:
        w = P(t, t39 - 0.2, t39 + 1.6, eio)
        for k in range(9):
            x = mix(-200 - k * 70, 420 + k * 130, w)
            if t > t41 - 0.2 and k >= 6:
                col = mixc(WORK, CORAL, P(t, wt(41, "crowd", 1) - 0.4, wt(41, "crowd", 1) + 0.3))
            else:
                col = mixc(WORK, GREEN, P(t, wt(40, "jobs") + 0.2, wt(40, "jobs") + 0.7))
            yb = 880 + (k % 2) * 18; bob = abs(math.sin(t * 7 + k)) * 6 * (1 - w)
            person(ctx, x, yb - bob, 42, col, 1.0)
            if t > wt(40, "jobs") + 0.2 and not (t > t41 - 0.2 and k >= 6):
                icon(ctx, "business", x, yb - 120, 20, GREEN, P(t, wt(40, "jobs") + 0.3 + k * 0.05, wt(40, "jobs") + 0.6 + k * 0.05))
            if t > t41 - 0.2 and k >= 6:
                q = P(t, wt(41, "looking") - 0.2, wt(41, "looking") + 0.3, eback)
                font(ctx, 52, "Black"); text(ctx, "?", x, yb - 104, A_(CORAL, clamp(q)), align="center")
    if t > t41 - 0.2:
        b = P(t, t41, t41 + 0.4)
        chip(ctx, "FIND JOBS", 760, 620, b, col=GREEN, tcol=GREEN, size=26)
        chip(ctx, "LOOKING FOR WORK", 1600, 620, b * P(t, wt(41, "looking") - 0.2, wt(41, "looking") + 0.2), col=CORAL, tcol=CORAL, size=26)
    ctx.restore()
ev(L(38) - 0.2, "paper", 0.6); ev(L(39) - 0.2, "steps", 0.6); ev(wt(40, "jobs") - 0.15, "stamp", 0.9); boom_at(wt(40, "jobs"), 0.4, 0.5); ev(wt(40, "jobs") + 0.3, "chime", 0.5)
ev(wt(41, "looking") - 0.2, "buzz", 0.5)

# =========================================================== L  where India stands (lines 42-44)
def scene_stand(ctx, t):
    t42, t43, t44, t45 = L(42), L(43), L(44), L(45)
    ctx.save(); cam(ctx, t, [(t42 - 0.3, 1.1, 960, 520), (t43, 1.0, 960, 540, eio), (t44 - 0.2, 1.0, 960, 540), (t44 + 0.6, 1.1, 1380, 600, eio), (t45, 1.1, 1380, 600)], wob=0.5)
    a = P(t, t42 - 0.2, t42 + 0.3)
    flag_circle(ctx, "in", W / 2 - 420, 290, 40, a * (1 - P(t, t43 - 0.3, t43)))
    if t < t43: kwords(ctx, "Where does India stand?", W / 2 + 40, 304, t, t42, 60, WHITE, weight="Black", alpha=1 - P(t, t43 - 0.3, t43))
    if t > t43 - 0.3:
        b = P(t, t43 - 0.2, t43 + 0.3)
        panel(ctx, 140, 260, 780, 660, b, accent=AMBER)
        font(ctx, 24, "Bold"); text(ctx, "INDIANS AGED 15 AND ABOVE, 2025", 190, 320, A_(MUTED, b), spacing=2)
        waffle(ctx, 200, 370, 36, 59, P(t, wt(43, "fifty") - 0.4, wt(43, "fifty") + 1.0), SLATE, AMBER, b, order_from_end=False)
        font(ctx, 72, "Black"); text(ctx, "59", 880, 520, A_(AMBER2, b * P(t, wt(43, "fifty"), wt(43, "fifty") + 0.3)), align="right")
        font(ctx, 22, "Bold"); text(ctx, "OF EVERY 100", 880, 556, A_(MUTED, b), align="right", spacing=1)
        text(ctx, "WORKING OR", 880, 640, A_(WHITE, b), align="right", spacing=1); text(ctx, "LOOKING FOR WORK", 880, 670, A_(WHITE, b), align="right", spacing=1)
        src_tag(ctx, "Source: Ministry of Statistics, labour force survey 2025", b)
    if t > t44 - 0.3:
        c = P(t, t44 - 0.2, t44 + 0.3)
        panel(ctx, 1000, 260, 780, 660, c, accent=CORAL)
        font(ctx, 24, "Bold"); text(ctx, "YOUNG PEOPLE 15 TO 29 WHO WANT WORK", 1050, 320, A_(MUTED, c), spacing=1)
        waffle(ctx, 1060, 370, 36, 10, P(t, wt(44, "ten") - 0.6, wt(44, "ten") + 0.4), GREEN, CORAL, c, order_from_end=True)
        font(ctx, 72, "Black"); text(ctx, "10", 1740, 520, A_(CORAL, c * P(t, wt(44, "ten"), wt(44, "ten") + 0.3)), align="right")
        font(ctx, 22, "Bold"); text(ctx, "OF EVERY 100", 1740, 556, A_(MUTED, c), align="right", spacing=1)
        text(ctx, "COULD NOT", 1740, 640, A_(WHITE, c), align="right", spacing=1); text(ctx, "FIND IT", 1740, 670, A_(WHITE, c), align="right", spacing=1)
    ctx.restore()
ev(L(42) - 0.2, "whoosh", 0.4); ev(wt(43, "fifty") - 0.4, "beads", 0.6); ev(wt(43, "fifty"), "ding", 0.4)
ev(wt(44, "ten") - 0.6, "beads", 0.5); ev(wt(44, "ten"), "buzz", 0.4)

# =========================================================== M  musical chairs (lines 45-48)
CH_N = 10
def chair_pos(k, n, cx=960, cy=600, rx=560, ry=210):
    an = -math.pi / 2 + k / n * 6.283
    return cx + rx * math.cos(an), cy + ry * math.sin(an), an
def scene_chairs(ctx, t):
    t45, t46, t47, t48, t49 = L(45), L(46), L(47), L(48), L(49)
    ctx.save(); cam(ctx, t, [(t45 - 0.3, 1.2, 960, 560), (t46, 1.0, 960, 560, eio), (t47 - 0.2, 1.0, 960, 560), (t47 + 0.4, 1.0, 960, 560), (t48, 1.06, 960, 600, eio), (t49, 1.0, 960, 560)], wob=0.6)
    a = P(t, t45 - 0.2, t45 + 0.4)
    joined = 6 + int(4 * P(t, wt(45, "new") - 0.2, wt(45, "every") + 0.8))
    chairs_in = 4 + 6 * P(t, wt(46, "new") - 0.3, wt(46, "arriving") + 0.8, eio)
    ca = a * (1 - 0.75 * P(t, t47 - 0.3, t47) * (1 - P(t, t48 - 0.3, t48)))
    lab_on = P(t, t48 - 0.1, t48 + 1.6)
    labels = ["FACTORY", "BUILDING", "SHOP", "OFFICE", "SERVICES"]
    # chairs
    for k in range(CH_N):
        x, y, an = chair_pos([0, 5, 3, 8, 1, 6, 4, 9, 2, 7][k], CH_N, rx=460, ry=170)
        q = clamp(chairs_in - k)
        if q <= 0: continue
        drop = (1 - eback(q)) * 400 if k >= 4 else 0
        chair(ctx, x, y + 70 - drop, 84, ca * clamp(q * 2), AMBER if k < 4 else AMBER2, label=None)
        if lab_on > 0 and k < 5:
            chip(ctx, labels[k], x, y + 130, ca * clamp(lab_on * 5 - k), size=18)
    # players walking around the circle
    for k in range(joined):
        u = (t * 0.06 + k / joined) % 1
        x, y, _ = chair_pos(u * CH_N, CH_N, rx=600, ry=230)
        q = 1.0 if k < 6 else P(t, wt(45, "new") - 0.2 + (k - 6) * 0.4, wt(45, "new") + 0.2 + (k - 6) * 0.4, eback)
        person(ctx, x, y + 90 - abs(math.sin(t * 7 + k)) * 6, 32 * clamp(q, 0, 1.1), BLUE if k >= 6 else WHITE, ca)
    if t < t46 + 0.2:
        chip(ctx, "NEW PLAYERS JOIN EVERY YEAR", W / 2, 250, a * P(t, wt(45, "new") - 0.2, wt(45, "new") + 0.2) * (1 - P(t, t46 - 0.2, t46 + 0.2)), col=BLUE, tcol=WHITE, size=28)
    if t > t46 - 0.2 and t < t47 + 0.2:
        chip(ctx, "NEW CHAIRS HAVE TO ARRIVE TOO", W / 2, 250, P(t, t46 - 0.1, t46 + 0.3) * (1 - P(t, t47 - 0.2, t47 + 0.2)), size=28)
    # line 47: the number
    if t > t47 - 0.3:
        b = P(t, t47 - 0.2, t47 + 0.3) * (1 - P(t, t48 - 0.3, t48))
        if b > 0:
            panel(ctx, 380, 300, 1160, 520, b, accent=AMBER)
            font(ctx, 26, "Bold"); text(ctx, "INDIA NEEDS NEARLY", W / 2, 380, A_(MUTED, b), align="center", spacing=4)
            tn = wt(47, "seventy") - 0.2
            odometer(ctx, "78.5 LAKH", W / 2, 540, 140, A_(AMBER2, b), P(t, tn, tn + 1.4))
            font(ctx, 40, "Black"); text(ctx, "new jobs outside farming", W / 2, 630, A_(WHITE, b * P(t, wt(47, "outside") - 0.2, wt(47, "outside") + 0.2)), align="center")
            text(ctx, "every year until 2030", W / 2, 690, A_(WHITE, b * P(t, wt(47, "every") - 0.2, wt(47, "every") + 0.2)), align="center")
            font(ctx, 24, "Bold"); text(ctx, "7.85 MILLION A YEAR", W / 2, 760, A_(MUTED, b * P(t, wt(47, "until"), wt(47, "until") + 0.4)), align="center", spacing=3)
            src_tag(ctx, "Source: Finance Ministry, Economic Survey 2023-24 (PIB, July 2024)", b)
    ctx.restore()
ev(L(45) - 0.2, "whoosh", 0.4)
for k in range(4): ev(wt(45, "new") - 0.2 + k * 0.4, "pop", 0.4)
for k in range(6): ev(wt(46, "new") - 0.3 + (k + 0.5) * (wt(46, "arriving") + 1.1 - wt(46, "new")) / 6, "chair", 0.5)
ev(L(47) - 0.2, "paper", 0.5); ev(wt(47, "seventy") - 0.2, "roll", 0.7); boom_at(wt(47, "seventy") + 1.3, 0.35, 0.5)
for k in range(5): ev(L(48) + k * 0.32, "pop", 0.4)

# =========================================================== N  skills and health (lines 49-51)
def scene_skills(ctx, t):
    t49, t50, t51, t52 = L(49), L(50), L(51), L(52)
    ctx.save(); cam(ctx, t, [(t49 - 0.3, 1.25, 700, 640), (t50, 1.0, 960, 560, eio), (t51 - 0.2, 1.0, 960, 560), (t51 + 0.7, 1.05, 960, 520, eio), (t52, 1.05, 960, 520)], wob=0.6)
    a = P(t, t49 - 0.2, t49 + 0.4)
    sh = 1 - P(t, t51 - 0.3, t51)
    chair(ctx, 700, 840, 200, a * sh, AMBER)
    sitter(ctx, 688, 840 - 122, 92, WHITE, a * sh * P(t, t49 + 0.6, t49 + 1.0))
    if t < t50 + 0.2:
        chip(ctx, "A CHAIR IS NOT ENOUGH", 700, 440, a * (1 - P(t, t50 - 0.2, t50 + 0.2)), col=CORAL, tcol=CORAL, size=28)
    if t > t50 - 0.3:
        b = P(t, t50 - 0.2, t50 + 0.3) * sh
        for k, (kind, lab, tw, col) in enumerate((("skills", "SKILLS", wt(50, "skills"), AMBER2), ("health", "GOOD HEALTH", wt(50, "health"), GREEN))):
            q = P(t, tw - 0.2, tw + 0.3, eback)
            x, y = 1200 + k * 360, 470
            panel(ctx, x - 150, y - 150, 300, 300, b * clamp(q), accent=col)
            ctx.save(); ctx.translate(x, y - 20); SC(ctx, 1.6 * clamp(q, 0, 1.1)); ctx.translate(-x, -(y - 20))
            icon(ctx, kind, x, y - 20, 50, col, b * clamp(q)); ctx.restore()
            font(ctx, 28, "Black"); text(ctx, lab, x, y + 110, A_(WHITE, b * clamp(q)), align="center")
            if q > 0.5: arrow(ctx, x - 160 - k * 40, y + 40, 820, 640 - k * 20, P(t, tw + 0.2, tw + 0.7), col, lw=4, curve=0.2)
        chip(ctx, "WORK THAT PAYS WELL", 1380, 760, b * P(t, wt(50, "pays") - 0.2, wt(50, "pays") + 0.2), size=26)
    if t > t51 - 0.3:
        c = P(t, t51 - 0.2, t51 + 0.3)
        voucher(ctx, W / 2, 500, 760, 340, c, rot=0.02, stamp_p=1.0, slot="NEEDS: JOBS, SKILLS, HEALTH")
        for k, (kind, lab, tw, col) in enumerate((("skills", "SCHOOLS", wt(51, "schools"), AMBER2), ("tools", "TRAINING", wt(51, "training"), AMBER2), ("health", "HEALTH", wt(51, "health"), GREEN))):
            q = P(t, tw - 0.2, tw + 0.3, eback)
            x = 620 + k * 340
            if q > 0.02: icon(ctx, kind, x, 790, 36 * clamp(q, 0, 1.1), col, c)
            font(ctx, 26, "Black"); text(ctx, lab, x, 870, A_(WHITE, c * clamp(q)), align="center")
        chip(ctx, "PART OF COLLECTING THE DIVIDEND", W / 2, 250, c * P(t, wt(51, "part") - 0.2, wt(51, "part") + 0.2), size=28)
    ctx.restore()
ev(L(49) - 0.2, "chair", 0.6); ev(wt(50, "skills") - 0.2, "pop", 0.6); ev(wt(50, "health") - 0.2, "pop", 0.6)
ev(L(51) - 0.2, "paper", 0.6)
for w_ in ("schools", "training", "health"): ev(wt(51, w_) - 0.2, "pop", 0.5)
ev(wt(51, "part") - 0.2, "ding", 0.5)

# =========================================================== O  recap (lines 52-56)
def scene_recap(ctx, t):
    t52, t53, t54, t55, t56, t57 = L(52), L(53), L(54), L(55), L(56), L(57)
    ctx.save(); cam(ctx, t, [(t52 - 0.3, 1.0, 960, 540), (t56 + 1.0, 1.04, 960, 540)], wob=0.5)
    if t < t53: kwords(ctx, "Let us put it together", W / 2, 540, t, t52, 84, WHITE, weight="Black", alpha=1 - P(t, t53 - 0.3, t53))
    cards = [(t53, "MANY WORKERS,", "FEWER DEPENDENTS"), (t54, "JAPAN, CHINA, KOREA:", "PAST THEIR LOWEST"), (t55, "INDIA'S LOWEST:", "THE 2030s"), (t56, "BONUS BECOMES INCOME", "ONLY WITH GOOD JOBS")]
    for k, (tc, l1, l2) in enumerate(cards):
        q = P(t, tc - 0.2, tc + 0.4, eback)
        if q <= 0: continue
        x = 120 + k * 430; y = 330
        ctx.save(); ctx.translate(x + 195, y + 230); SC(ctx, clamp(q, 0, 1.08)); ctx.translate(-(x + 195), -(y + 230))
        hot = tc <= t < (cards[k + 1][0] if k < 3 else t57)
        panel(ctx, x, y, 390, 460, 1.0, accent=AMBER if hot else SLATE)
        cx = x + 195
        if k == 0:
            porter(ctx, cx, y + 300, 80, 3.2, 1.0, t, walk=0.5)
        elif k == 1:
            for j, code in enumerate(("jp", "cn", "kr")):
                window_frame(ctx, x + 75 + j * 120, y + 160, 90, 110, 1.0, 1.0)
                flag_circle(ctx, code, x + 75 + j * 120, y + 250, 20, 1.0)
        elif k == 2:
            window_frame(ctx, cx, y + 170, 170, 170, 0.0, 1.0, light=1.0, t=t)
            flag_circle(ctx, "in", cx, y + 170, 40, 1.0)
        else:
            voucher(ctx, cx, y + 190, 320, 160, 1.0, stamp_p=1.0, rot=-0.04)
        font(ctx, 26, "Black"); text(ctx, l1, cx, y + 380, A_(WHITE, 1.0), align="center"); text(ctx, l2, cx, y + 416, A_(AMBER2, 1.0), align="center")
        ctx.restore()
        if k == 1: tick_mark(ctx, x + 350, y + 40, 40, P(t, tc + 0.4, tc + 0.8), CORAL)
    ctx.restore()
ev(L(52) - 0.2, "whoosh", 0.4)
for i in (53, 54, 55, 56): ev(L(i) - 0.2, "pop", 0.6)
ev(L(54) + 0.3, "shutter", 0.4); ev(L(56) + 0.2, "stamp", 0.5)

# =========================================================== P  takeaway (lines 57-60)
def scene_takeaway(ctx, t):
    t57, t58, t59, t60 = L(57), L(58), L(59), L(60)
    ctx.save(); cam(ctx, t, [(t57 - 0.3, 1.1, 960, 540), (t58, 1.0, 960, 540), (t59, 1.0, 960, 540), (t59 + 0.6, 1.06, 960, 520, eo5), (LE(60) + 0.6, 1.0, 960, 540)], wob=0.6)
    chip(ctx, "ONE THING TO TAKE WITH YOU", W / 2, 140, P(t, t57, t57 + 0.4), size=28)
    if t < t58 - 0.1:
        kwords(ctx, "One useful thing", W / 2, 520, t, t57 - 0.05, 110, WHITE, weight="Black", alpha=1 - P(t, t58 - 0.4, t58 - 0.1))
        kwords(ctx, "to take with you", W / 2, 640, t, wt(57, "take") - 0.1, 80, AMBER2, weight="Black", alpha=1 - P(t, t58 - 0.4, t58 - 0.1))
    if t > t58 - 0.3 and t < t60:
        a = P(t, t58 - 0.2, t58 + 0.3) * (1 - P(t, t60 - 0.3, t60))
        font(ctx, 30, "Bold"); text(ctx, "WHEN YOU HEAR", W / 2, 280, A_(MUTED, a), align="center", spacing=6)
        kwords(ctx, "\"India is a young country\"", W / 2, 370, t, wt(58, "india") - 0.1, 64, WHITE, weight="Black", alpha=a)
        q = P(t, t59 - 0.2, t59 + 0.4, eback)
        ctx.save(); ctx.translate(W / 2, 610); SC(ctx, clamp(q, 0, 1.06)); ctx.translate(-W / 2, -610)
        panel(ctx, 300, 460, 1320, 300, a * clamp(q), accent=AMBER)
        font(ctx, 28, "Bold"); text(ctx, "ASK ONE MORE QUESTION", 360, 520, A_(AMBER2, a), spacing=4)
        ctx.restore()
        if q > 0.5:
            kwords(ctx, "Are enough new jobs being created", 360, 610, t, t59, 54, WHITE, weight="Black", align="left", alpha=a)
            kwords(ctx, "for the young people who join each year?", 360, 690, t, wt(59, "young") - 0.1, 46, AMBER2, weight="Bold", align="left", alpha=a)
    if t > t60 - 0.3:
        b = P(t, t60 - 0.2, t60 + 0.3)
        voucher(ctx, W / 2, 470, 760, 340, b, rot=-0.03, stamp_p=P(t, wt(60, "jobs") - 0.1, wt(60, "jobs") + 0.25), glow_=P(t, wt(60, "income") - 0.2, wt(60, "income") + 0.4))
        kwords(ctx, "A young country is a chance.", W / 2, 760, t, t60, 52, WHITE, weight="Black")
        kwords(ctx, "Jobs turn that chance into income.", W / 2, 840, t, wt(60, "jobs") - 0.1, 52, AMBER2, weight="Black")
    ctx.restore()
ev(L(57) - 0.4, "riser", 0.5); boom_at(L(57), 0.3, 0.5); ev(wt(58, "india") - 0.1, "hit", 0.5)
ev(L(59) - 0.2, "paper", 0.6); ev(L(60) - 0.2, "paper", 0.5); ev(wt(60, "jobs") - 0.15, "stamp", 0.8); ev(wt(60, "income") - 0.1, "chime", 0.5)

def scene_outro(ctx, t):
    t0 = LE(60) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    porter(ctx, W / 2 + 330, 520, 70, 2.0, 0.5 * p, t, walk=0.6)
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: United Nations, World Bank, Ministry of Statistics, Finance Ministry. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(60) + 0.8, "chime", 0.5)
