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


FILEC = hexc("E9DFC6")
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

# =========================================================== A  hook (0-4)
def scene_hook(ctx, t):
    t1, t2, t3, t4 = L(1), L(2), L(3), L(4)
    base = 930
    if t < t3 - 0.25:
        keys = [(0, 1.1, 700, 640), (t1 - 0.3, 1.0, W / 2, H / 2 + 40), (t2 + 0.05, 1.0, W / 2, H / 2 + 40), (t2 + 0.6, 1.1, 1240, 640, eo5), (t3, 1.12, 1240, 640)]
        ctx.save(); cam(ctx, t, keys)
        jp = P(t, 0.15, 1.9, eo3); hj = 440 * jp
        glow(ctx, 640, base - hj / 2, 420, BLUE, 0.12 * jp)
        file_tower(ctx, 640, base, 250, hj, FILEC, 1.0)
        flag_circle(ctx, "jp", 640, base - hj - 62, 44, P(t, 0.6, 1.1))
        odometer(ctx, "206%", 640, base - hj - 128, 80, WHITE, P(t, 0.7, 1.9))
        font(ctx, 26, "Bold"); text(ctx, "JAPAN, 2025", 640, base + 50, A_(MUTED, P(t, 0.9, 1.4)), align="center", spacing=3)
        sp = P(t, t1 - 0.1, t1 + 1.2, eo3); hs = 440 * 128 / 206 * sp
        crack = P(t, wt(2, "stopped") - 0.1, wt(2, "stopped") + 0.4, eo3)
        tilt = 0.06 * P(t, wt(2, "stopped"), wt(2, "stopped") + 0.6, eback)
        file_tower(ctx, 1240, base, 250, hs, FILEC, 1.0, crack=crack, tilt=tilt)
        lk_flag(ctx, 1240 + tilt * 600, base - hs - 62, 44, P(t, t1 + 0.4, t1 + 0.9))
        odometer(ctx, "128%", 1240 + tilt * 600, base - hs - 128, 80, WHITE, P(t, t1 + 0.4, t1 + 1.5))
        font(ctx, 26, "Bold"); text(ctx, "SRI LANKA, 2022", 1240, base + 50, A_(MUTED, P(t, t1 + 0.6, t1 + 1.1)), align="center", spacing=3)
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.rectangle(300, base, 1320, 3); ctx.fill()
        stamp(ctx, "STOPPED PAYING", 1240, 790, t, wt(2, "stopped") + 0.05, size=58, col=CORAL, sub="FOREIGN LOANS, 2022")
        ctx.restore()
        chip(ctx, "GOVERNMENT DEBT, % OF EACH ECONOMY", W / 2, 120, P(t, 0.5, 1.0) * (1 - P(t, t2, t2 + 0.3)), size=26)
        src_tag(ctx, "Source: IMF Fiscal Monitor (Apr 2026); IMF (Mar 2023)", P(t, 1.0, 1.6))
    tp = P(t, t3 - 0.3, t3 + 0.15, eio)
    if tp > 0:
        ctx.save(); ctx.set_source_rgba(0.02, 0.04, 0.09, 0.94 * tp); ctx.paint(); ctx.restore()
        ctx.save(); cam(ctx, t, [(t3 - 0.3, 1.12, W / 2, H / 2), (LE(4) + 1, 1.0, W / 2, H / 2, eo3)])
        glow(ctx, W / 2, 470, 560, AMBER, 0.12 * tp)
        kwords(ctx, "When does debt", W / 2, 420, t, t3 + 0.0, 120, WHITE, weight="Black", stagger=0.08)
        kwords(ctx, "become a problem?", W / 2, 560, t, wt(3, "become") - 0.05, 120, AMBER2, weight="Black", stagger=0.08)
        x0, tot = kwords(ctx, "Not just how much a country owes", W / 2, 720, t, t4, 54, MUTED, weight="Bold", hi={2, 3}, hicol=WHITE)
        marker(ctx, x0 + 0, 742, tot, 8, P(t, wt(4, "how"), wt(4, "owes") + 0.3, eo3), AMBER, 0.7)
        ctx.restore()
ev(0.25, "riser", 0.4); ev(0.4, "stack", 0.7); ev(L(1) - 0.05, "stack", 0.7)
ev(wt(2, "stopped") - 0.15, "crack", 0.9); boom_at(wt(2, "stopped") + 0.05, 1.0, 0.9); ev(wt(2, "stopped") + 0.05, "stamp", 0.9)
ev(L(3) - 0.9, "riser", 0.6); boom_at(L(3) + 0.1, 0.7, 0.9); ev(wt(4, "how"), "draw", 0.5)

# =========================================================== B  budget gap (5-8)
def scene_budget(ctx, t):
    t5, t6, t7, t8 = L(5), L(6), L(7), L(8)
    keys = [(t5 - 0.3, 1.15, W / 2, 470), (t6, 1.0, W / 2, H / 2), (t7 - 0.2, 1.0, W / 2, H / 2), (t7 + 0.5, 1.18, 760, 470, eo5), (t8 + 0.1, 1.18, 760, 470), (t8 + 0.8, 1.05, 860, 520, eio)]
    ctx.save(); cam(ctx, t, keys)
    base = 860
    gp = P(t, t5 - 0.2, t5 + 0.6, eback)
    if gp > 0:
        govt(ctx, W / 2, 400 - 60 * P(t, t6, t6 + 0.6), 0.9 * clamp(gp, 0, 1.1), clamp(gp) * (1 - 0.6 * P(t, t6, t6 + 0.5)))
    chip(ctx, "WHY BORROW AT ALL?", W / 2, 140, P(t, t5, t5 + 0.4) * (1 - P(t, t6, t6 + 0.4)), size=28)
    # money in
    xi, xo, cw = 620, 1300, 300
    ip = P(t, wt(6, "collects"), wt(6, "collects") + 0.8, eo3)
    if P(t, t6, t6 + 0.4) > 0:
        a = P(t, t6, t6 + 0.4)
        ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.rectangle(380, base, 1160, 3); ctx.fill()
        font(ctx, 28, "Bold"); text(ctx, "MONEY IN", xi, base + 50, A_(MUTED, a), align="center", spacing=4); text(ctx, "MONEY OUT", xo, base + 50, A_(MUTED, a), align="center", spacing=4)
    hin = 380 * ip
    if hin > 1:
        ctx.set_source_rgba(*TEAL[:3], 0.95); rrect(ctx, xi - cw / 2, base - hin, cw, hin, 12); ctx.fill()
        if ip > 0.5: font(ctx, 34, "Black"); text(ctx, "TAXES", xi, base - hin / 2 + 12, A_(INK, clamp(ip * 2 - 1)), align="center", spacing=3)
    segs = [("ROADS", "roads"), ("SCHOOLS", "schools"), ("SALARIES", "salaries"), ("DEFENCE", "defence")]
    y = base
    for k, (lab, w_) in enumerate(segs):
        p = P(t, wt(6, w_) - 0.05, wt(6, w_) + 0.4, eback)
        if p <= 0: continue
        h = 130
        ctx.save(); ctx.translate(xo, y - h / 2); SC(ctx, 1, clamp(p, 0, 1.15)); ctx.translate(-xo, -(y - h / 2))
        ctx.set_source_rgba(*mixc(CORAL, AMBER, k / 4)[:3], 0.95); rrect(ctx, xo - cw / 2, y - h + 4, cw, h - 8, 10); ctx.fill()
        font(ctx, 30, "Black"); text(ctx, lab, xo, y - h / 2 + 11, A_(INK, clamp(p)), align="center", spacing=2)
        ctx.restore(); y -= h
    # deficit gap
    dp = P(t, wt(7, "gap") - 0.2, wt(7, "gap") + 0.4, eo3)
    if dp > 0:
        top_out = base - 520; top_in = base - 380
        ctx.set_source_rgba(*CORAL[:3], 0.9 * dp); ctx.set_line_width(4); ctx.set_dash([14, 10])
        rrect(ctx, xi - cw / 2, top_out, cw, (top_in - top_out) * dp, 10); ctx.stroke(); ctx.set_dash([])
        ctx.set_source_rgba(*CORAL[:3], 0.5 * dp); ctx.set_line_width(3)
        ctx.move_to(xi + cw / 2 + 20, top_out); ctx.line_to(xo - cw / 2 - 20, top_out); ctx.stroke()
    slam(ctx, "DEFICIT", xi - cw / 2 - 40, base - 450, t, wt(7, "deficit") - 0.05, 64, CORAL, align="right")
    # borrowed blocks drop in
    for k in range(3):
        t0 = wt(8, "borrows") - 0.2 + k * 0.22
        u = P(t, t0, t0 + 0.4, lambda x: x * x)
        if u <= 0: continue
        yy = mix(-200, base - 380 - (k + 1) * 46.6, u)
        ctx.set_source_rgba(*AMBER[:3], 1); rrect(ctx, xi - cw / 2 + 6, yy + 3, cw - 12, 40, 8); ctx.fill()
        font(ctx, 24, "Black"); text(ctx, "BORROWED", xi, yy + 32, A_(INK, 1), align="center", spacing=3)
    ctx.restore()
    chip(ctx, "BORROWING FILLS THE GAP", W / 2, 150, P(t, wt(8, "borrows") + 0.5, wt(8, "borrows") + 0.9), size=28)
ev(L(5), "whooshup", 0.5); ev(wt(6, "collects"), "coins", 0.6)
for w_ in ("roads", "schools", "salaries", "defence"): ev(wt(6, w_), "pop", 0.45)
ev(wt(7, "gap") - 0.2, "draw", 0.5); boom_at(wt(7, "deficit"), 0.5, 0.6)
for k in range(3): ev(wt(8, "borrows") + 0.2 + k * 0.22, "thud", 0.6)

# =========================================================== C  house and home loan (9-11)
def scene_house(ctx, t):
    t9, t10, t11 = L(9), L(10), L(11)
    keys = [(t9 - 0.3, 1.12, 900, 560), (t10, 1.0, W / 2, H / 2), (t11 - 0.1, 1.0, W / 2, H / 2), (wt(11, "move") + 0.3, 1.12, 1100, 560, eo5), (LE(11) + 0.6, 1.0, W / 2, 540, eio)]
    ctx.save(); cam(ctx, t, keys)
    base = 800
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.rectangle(200, base, 1520, 3); ctx.fill()
    hp_ = P(t, wt(9, "house") - 0.3, wt(9, "house") + 1.0, eio)
    lit = P(t, wt(11, "move") + 0.2, wt(11, "move") + 0.8)
    if lit > 0: glow(ctx, 1250, base - 140, 300, AMBER, 0.3 * lit)
    house(ctx, 1250, base, 1.6, hp_, WHITE, 1.0, fillc=AMBER if lit > 0 else None)
    # family walks in
    mv = P(t, wt(11, "move") - 0.1, wt(11, "move") + 0.9, eio)
    fp = P(t, t9 + 0.1, t9 + 0.6)
    for k, (s, col) in enumerate(((26, WHITE), (22, AMBER2), (16, TEAL))):
        x = mix(440 + k * 130, 1200 + k * 50, mv); bob = abs(math.sin(t * 9 + k)) * 8 * (mv > 0 and mv < 1)
        person(ctx, x, base - bob, s * 3.4, col, fp * (1 - 0.7 * P(t, wt(11, "move") + 0.7, wt(11, "move") + 1.0)))
    # cash?
    cp = P(t, wt(10, "cash") - 0.3, wt(10, "cash") + 0.2, eback) * (1 - P(t, t11 - 0.1, t11 + 0.3))
    if cp > 0:
        ctx.save(); ctx.translate(760, 380); SC(ctx, clamp(cp, 0, 1.1))
        for k in range(4):
            ctx.set_source_rgba(*GREEN[:3], 0.95); rrect(ctx, -90 + k * 6, -30 - k * 14, 180, 52, 6); ctx.fill()
            ctx.set_source_rgba(*INK[:3], 0.5); ctx.arc(k * 6, -4 - k * 14, 14, 0, 6.283); ctx.stroke()
        ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "PAY IN CASH?", 760, 480, A_(WHITE, clamp(cp)), align="center", spacing=3)
        cross_mark(ctx, 760, 340, 160, P(t, wt(10, "cash") + 0.1, wt(10, "cash") + 0.5) * clamp(cp))
    chip(ctx, "HOME LOAN", 700, 330, P(t, wt(11, "home") - 0.1, wt(11, "home") + 0.3), size=34)
    # twenty year strip
    yp = P(t, wt(11, "twenty") - 0.3, wt(11, "twenty") + 1.4, eio)
    if yp > 0:
        for k in range(20):
            q = clamp(yp * 22 - k)
            x = 380 + k * 60; ctx.set_source_rgba(*mixc(SLATE, AMBER, q)[:3], 0.3 + 0.7 * q); rrect(ctx, x, 880, 48, 48, 8); ctx.fill()
        odometer(ctx, f"{max(1, int(round(yp * 20))):02d}", 1630, 922, 56, AMBER2, 1.0, align="left", spins=0)
        font(ctx, 22, "Bold"); text(ctx, "YEARS TO PAY BACK", 380, 862, A_(MUTED, clamp(yp * 4)), spacing=3)
    ctx.restore()
    example_tag(ctx, P(t, t9, t9 + 0.4))
ev(wt(9, "house") - 0.3, "draw", 0.6); ev(wt(10, "cash") - 0.2, "paper", 0.5); ev(wt(10, "cash") + 0.15, "error", 0.4)
ev(wt(11, "home") - 0.1, "pop", 0.5); ev(wt(11, "move"), "steps", 0.5); ev(wt(11, "move") + 0.6, "doorbell", 0.4); ev(wt(11, "twenty") - 0.3, "flip", 0.6)

# =========================================================== D  bond as promise note (12-14)
def scene_bond(ctx, t):
    t12, t13, t14 = L(12), L(13), L(14)
    keys = [(t12 - 0.2, 1.1, 600, 540), (t13, 1.0, W / 2, H / 2), (t14 - 0.1, 1.0, W / 2, H / 2), (wt(14, "interest") - 0.2, 1.08, 1150, 560, eo5), (wt(14, "return") - 0.1, 1.0, W / 2, H / 2, eio)]
    ctx.save(); cam(ctx, t, keys)
    gp = P(t, t12 - 0.1, t12 + 0.5, eback)
    govt(ctx, 330, 720, 1.25 * clamp(gp, 0, 1.1), clamp(gp))
    font(ctx, 26, "Bold"); text(ctx, "GOVERNMENT", 330, 780, A_(MUTED, clamp(gp)), align="center", spacing=4)
    np_ = P(t, wt(13, "bonds") - 0.3, wt(13, "bonds") + 0.4, eo5)
    coupons = P(t, wt(14, "interest") - 0.1, wt(14, "interest") + 1.6, lambda x: x)
    promise_note(ctx, 680, 280, 560, 440, np_, 1.0, coupons_off=coupons, t=t)
    slam(ctx, "BOND", 960, 220, t, wt(13, "bonds") - 0.05, 80, AMBER2)
    yp = P(t, wt(14, "you") - 0.2, wt(14, "you") + 0.3, eback)
    person(ctx, 1620, 760, 70 * clamp(yp, 0, 1.1), WHITE, clamp(yp))
    font(ctx, 26, "Bold"); text(ctx, "YOU, THE LENDER", 1620, 800, A_(MUTED, clamp(yp)), align="center", spacing=3)
    arrow(ctx, 1540, 560, 470, 520, P(t, wt(14, "lend") - 0.1, wt(14, "lend") + 0.6, eio), AMBER, 7, 22, curve=-0.12)
    chip(ctx, "₹ LOAN", 1010, 470 - 60, P(t, wt(14, "lend"), wt(14, "lend") + 0.4) * (1 - P(t, wt(14, "interest") - 0.3, wt(14, "interest"))), size=30)
    rp = P(t, wt(14, "return") - 0.05, wt(14, "return") + 0.7, eio)
    arrow(ctx, 470, 860, 1540, 860, rp, GREEN, 8, 24, curve=0.06)
    chip(ctx, "MONEY BACK ON A FIXED DATE", 1000, 930, P(t, wt(14, "fixed") - 0.1, wt(14, "fixed") + 0.3), col=GREEN, size=28, tcol=WHITE)
    ctx.restore()
ev(L(12), "whoosh", 0.4); ev(wt(13, "bonds") - 0.3, "paper", 0.7); boom_at(wt(13, "bonds"), 0.3, 0.5)
ev(wt(14, "you") - 0.2, "pop", 0.4); ev(wt(14, "lend"), "slide", 0.5); ev(wt(14, "interest"), "tear", 0.6); ev(wt(14, "interest") + 0.4, "coins", 0.5)
ev(wt(14, "return"), "whooshup", 0.4); ev(wt(14, "fixed"), "ding", 0.5)

# =========================================================== E  three reasons (15-21)
def train(ctx, x, y, a):
    for k in range(4):
        cx = x - k * 190
        ctx.set_source_rgba(*(AMBER if k == 0 else hexc("C9D1DE"))[:3], a); rrect(ctx, cx - 180, y - 90, 175, 80, 14); ctx.fill()
        ctx.set_source_rgba(*INK[:3], 0.6 * a)
        for j in range(3): rrect(ctx, cx - 165 + j * 52, y - 76, 38, 28, 5); ctx.fill()
        for wx in (cx - 150, cx - 40): ctx.arc(wx, y - 6, 14, 0, 6.283); ctx.fill()

def scene_reasons(ctx, t):
    t15, t16, t17, t18, t19, t20, t21 = [L(i) for i in range(15, 22)]
    tabs = [("1", "BUILD", t16), ("2", "PROTECT", t17), ("3", "SPREAD THE COST", t20)]
    hp = P(t, t15, t15 + 0.5)
    if t < t21 - 0.2:
        # tabs header: the current reason glows
        for k, (n, lab, ts) in enumerate(tabs):
            x = 520 + k * 440; act = P(t, ts - 0.1, ts + 0.3) * (1 - (P(t, tabs[k + 1][2] - 0.1, tabs[k + 1][2] + 0.3) if k < 2 else 0))
            ap = P(t, wt(15, "three") + k * 0.15, wt(15, "three") + k * 0.15 + 0.4, eback)
            if ap <= 0: continue
            y = 180 if t >= t16 - 0.3 else mix(540, 180, P(t, t16 - 0.5, t16, eio))
            sz = 30 if t >= t16 - 0.5 else 40
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(ap, 0, 1.1)); ctx.translate(-x, -y)
            col = AMBER if act > 0.5 or t < t16 - 0.5 else SLATE
            chip(ctx, f"{n}  {lab}", x, y, 1.0, col=col, size=sz, fill=0.16 + 0.5 * act, tcol=INK if act > 0.5 else WHITE)
            ctx.restore()
        if t < t16 - 0.4:
            kwords(ctx, "Three reasons to borrow", W / 2, 400, t, t15 - 0.05, 80, WHITE, weight="Black")
    # ---- 1 build: train over a bridge
    a1 = P(t, t16 - 0.2, t16 + 0.3) * (1 - P(t, t17 - 0.3, t17))
    if a1 > 0:
        ctx.save(); cam(ctx, t, [(t16 - 0.2, 1.1, W / 2, 600), (t17, 1.0, W / 2, 560)], wob=0.8)
        dy = 620
        ctx.set_source_rgba(*SLATE[:3], a1)
        for k in range(5):
            ctx.new_path(); ctx.arc(300 + k * 330 + 165, dy + 230, 150, math.pi, 2 * math.pi); ctx.set_line_width(14); ctx.stroke()
        ctx.rectangle(140, dy, 1640, 16); ctx.fill()
        for k in range(42): ctx.rectangle(150 + k * 40, dy - 10, 10, 10); ctx.fill()
        tx = mix(-200, 2300, P(t, t16 - 0.1, t17 - 0.2, lambda x: x))
        ctx.save(); ctx.rectangle(140, 0, 1640, H); ctx.clip(); train(ctx, tx, dy, a1); ctx.restore()
        for k, (kind, w_) in enumerate((("road", "railways"), ("port", "ports"), ("power", "power"))):
            p = P(t, wt(16, w_) - 0.05, wt(16, w_) + 0.35, eback)
            if p > 0:
                x = 620 + k * 340
                ctx.set_source_rgba(0.03, 0.06, 0.13, 0.85 * a1); ctx.arc(x, 380, 82 * clamp(p, 0, 1.1), 0, 6.283); ctx.fill()
                icon(ctx, kind, x, 380, 100 * clamp(p, 0, 1.1), AMBER2, a1)
        font(ctx, 28, "Bold"); text(ctx, "THINGS THAT LAST FOR DECADES", W / 2, 520, A_(MUTED, a1 * P(t, wt(16, "decades"), wt(16, "decades") + 0.4)), align="center", spacing=4)
        ctx.restore()
    # ---- 2 protect: storm, India debt jump, umbrella
    a2 = P(t, t17 - 0.2, t17 + 0.3) * (1 - P(t, t20 - 0.3, t20))
    if a2 > 0:
        ctx.save(); cam(ctx, t, [(t17 - 0.2, 1.05, W / 2, 560), (t18 + 0.5, 1.0, W / 2, 540), (t19, 1.0, W / 2, 540), (t19 + 0.7, 1.12, W / 2, 520, eo5), (t20, 1.12, W / 2, 520)], wob=1.3)
        storm = P(t, t17, t17 + 0.8)
        ctx.set_source_rgba(0.05, 0.08, 0.16, 0.5 * storm * a2); ctx.paint()
        if 0 < (t - t17) % 3.7 < 0.12 and t < t19:
            ctx.set_source_rgba(0.8, 0.85, 1, 0.18 * a2); ctx.paint()
        base = 860
        bp = P(t, wt(18, "seventy") - 0.2, wt(18, "seventy") + 0.6, eo3); bq = P(t, wt(18, "eighty") - 0.2, wt(18, "eighty") + 0.8, eo3)
        for k, (yr, v, p) in enumerate((("2019", 75, bp), ("2020", 88, bq))):
            x = 780 + k * 360; h = v * 4.2 * p
            if p <= 0: continue
            ctx.set_source_rgba(*(SLATE if k == 0 else AMBER)[:3], a2); rrect(ctx, x - 100, base - h, 200, h, 12); ctx.fill()
            odometer(ctx, f"{v}%", x, base - h - 30, 60, WHITE, p * a2)
            font(ctx, 26, "Bold"); text(ctx, yr, x, base + 44, A_(MUTED, a2 * p), align="center", spacing=3)
        if bp > 0:
            flag_circle(ctx, "in", 470, 560, 40, a2 * bp)
            font(ctx, 24, "Bold"); text(ctx, "INDIA, GOVT DEBT", 470, 630, A_(MUTED, a2 * bp), align="center", spacing=2); text(ctx, "% OF ECONOMY", 470, 660, A_(MUTED, a2 * bp), align="center", spacing=2)
            chip(ctx, "PANDEMIC", 1460, 420, P(t, wt(18, "pandemic") - 0.1, wt(18, "pandemic") + 0.3) * a2, col=CORAL, size=26, tcol=WHITE)
        op = P(t, wt(19, "umbrella") - 0.2, wt(19, "umbrella") + 0.5, eback)
        uy = mix(-300, 520, P(t, wt(19, "umbrella") - 0.6, wt(19, "umbrella") - 0.1, eo3))
        if t > wt(19, "umbrella") - 0.6: umbrella(ctx, 960, uy, 1.15, op, a2)
        # rain everywhere except under the umbrella
        ctx.save()
        if op > 0.3:
            ctx.rectangle(0, 0, W, H); ctx.new_sub_path(); ctx.move_to(960 - 265 * op, uy - 160); ctx.line_to(960 + 265 * op, uy - 160); ctx.line_to(960 + 300 * op, H); ctx.line_to(960 - 300 * op, H); ctx.close_path()
            ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.clip()
        rain(ctx, t, storm * a2)
        ctx.restore()
        if op > 0.5:
            for k in range(6):
                per = 0.45 + 0.07 * k; b0 = wt(19, "umbrella") + 0.3 + k * 0.11
                t0 = b0 + math.floor((t - b0) / per) * per
                splash(ctx, 960 - 225 + k * 90, uy - 200 + abs(k - 2.5) * 14, t, t0, a2)
        ctx.restore()
        src_tag(ctx, "Source: IMF via FRED (Apr 2025 data)", a2 * bp)
    # ---- 3 spread the cost over years
    a3 = P(t, t20 - 0.2, t20 + 0.3) * (1 - P(t, t21 - 0.3, t21))
    if a3 > 0:
        ctx.save(); cam(ctx, t, [(t20 - 0.2, 1.08, W / 2, 540), (LE(20), 1.0, W / 2, 540)], wob=0.8)
        sp = P(t, wt(20, "spread") - 0.1, wt(20, "years") + 0.4, eio)
        ctx.set_source_rgba(1, 1, 1, 0.15 * a3); ctx.rectangle(220, 760, 1480, 3); ctx.fill()
        for k in range(10):
            x0 = 760 + k * 40; x1 = 240 + k * 148
            x = mix(x0, x1, eo5(clamp(sp * 1.4 - k * 0.04)))
            y = mix(420, 650, eo5(clamp(sp * 1.4 - k * 0.04)))
            ctx.set_source_rgba(*mixc(AMBER, AMBER2, k / 10)[:3], a3); rrect(ctx, x, y, 38 if sp < 0.05 else 130, 100, 10); ctx.fill()
            if sp > 0.6:
                font(ctx, 20, "Bold"); text(ctx, f"YEAR {k * 3 + 1}", x + 65, 800, A_(MUTED, a3 * clamp(sp * 3 - 2)), align="center", spacing=1)
        if sp < 0.5:
            font(ctx, 40, "Black"); text(ctx, "ONE BIG COST", 960, 400, A_(WHITE, a3 * (1 - clamp(sp * 3))), align="center")
        chip(ctx, "PAID BY THE YEARS THAT USE IT", W / 2, 330, a3 * P(t, wt(20, "benefit") - 0.1, wt(20, "benefit") + 0.3), size=28)
        ctx.restore()
    # ---- borrowing is normal
    if t >= t21 - 0.25:
        a = P(t, t21 - 0.25, t21 + 0.2)
        ctx.save(); cam(ctx, t, [(t21 - 0.25, 1.1, W / 2, H / 2), (LE(21) + 0.6, 1.0, W / 2, H / 2)])
        glow(ctx, W / 2, 480, 420, GREEN, 0.12 * a)
        tick_mark(ctx, W / 2, 380, 200, P(t, wt(21, "normal") - 0.2, wt(21, "normal") + 0.3), GREEN)
        kwords(ctx, "Borrowing itself is normal", W / 2, 640, t, t21, 88, WHITE, weight="Black", hi={3}, hicol=GREEN)
        ctx.restore()
ev(L(15), "whooshup", 0.4)
for k in range(3): ev(wt(15, "three") + k * 0.15, "pop", 0.4)
ev(L(16) - 0.1, "train", 0.7)
for w_ in ("railways", "ports", "power"): ev(wt(16, w_), "pop", 0.45)
ev(L(17), "thunder", 0.8); ev(L(17) + 0.2, "rainloop", 1.0); ev(wt(18, "seventy") - 0.2, "rise", 0.5); ev(wt(18, "eighty") - 0.2, "fill", 0.6)
ev(wt(18, "pandemic"), "error", 0.3); ev(wt(19, "umbrella") - 0.15, "umbrella", 0.9)
ev(wt(20, "spread") - 0.1, "cascade", 0.5); ev(L(21) - 0.2, "riser", 0.4); ev(wt(21, "normal") - 0.1, "ding", 0.6)

# =========================================================== F  debt measured against income (22-24)
def bag_person(ctx, x, base, bend, a, col=WHITE, label=""):
    ctx.save(); ctx.translate(x, base); ctx.rotate(0.32 * bend); ctx.translate(-x, -base)
    sq = 1 - 0.12 * bend
    ctx.save(); ctx.translate(x, base); SC(ctx, 1, sq); ctx.translate(-x, -base)
    person(ctx, x, base, 130, col, a)
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, x - 200, base - 250, 140, 190, 24); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.6 * a); ctx.set_line_width(7); ctx.arc(x - 130, base - 250, 32, math.pi, 2 * math.pi); ctx.stroke()
    font(ctx, 32, "Black"); rtext(ctx, "₹10L", x - 130, base - 140, A_(INK, a), align="center")
    ctx.restore(); ctx.restore()

def scene_ratio(ctx, t):
    t22, t23, t24 = L(22), L(23), L(24)
    ctx.save(); cam(ctx, t, [(t22 - 0.25, 1.15, W / 2, H / 2), (t23, 1.0, W / 2, H / 2), (t24, 1.0, W / 2, H / 2), (LE(24) + 0.5, 1.04, W / 2, 560)])
    f1 = 1 - P(t, t24 - 0.3, t24 + 0.1)
    if f1 > 0:
        ctx.push_group()
        sw = P(t, t23 - 0.1, t23 + 0.4, eio)
        top = "DEBT" if sw < 0.5 else "LOAN"; bot = "SIZE OF THE ECONOMY (GDP)" if sw < 0.5 else "YEARLY INCOME"
        flip = abs(math.cos(math.pi * sw))
        ctx.save(); ctx.translate(W / 2, 470); SC(ctx, 1, max(0.02, flip)); ctx.translate(-W / 2, -470)
        kwords(ctx, top, W / 2, 400, t, t22 + 0.1, 110, AMBER2, weight="Black")
        lw = P(t, wt(22, "against") - 0.1, wt(22, "against") + 0.4, eo3)
        ctx.set_source_rgba(*WHITE[:3], 1); rrect(ctx, W / 2 - 420 * lw, 460, 840 * lw, 10, 5); ctx.fill()
        if sw < 0.5: kwords(ctx, bot, W / 2, 580, t, wt(22, "size") - 0.1, 64, WHITE, weight="ExtraBold")
        else: kwords(ctx, bot, W / 2, 580, t, t23 + 0.2, 64, WHITE, weight="ExtraBold")
        ctx.restore()
        if sw < 0.5: slam(ctx, "= DEBT AS % OF GDP", W / 2, 760, t, wt(22, "called") + 0.2, 46, MUTED, weight="Bold")
        ctx.pop_group_to_source(); ctx.paint_with_alpha(f1)
    a = P(t, t24 - 0.1, t24 + 0.4)
    if a > 0:
        base = 760
        ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.rectangle(200, base, 1520, 3); ctx.fill()
        bl = P(t, wt(24, "heavy") - 0.2, wt(24, "heavy") + 0.6, eback)
        br = P(t, wt(24, "light") - 0.2, wt(24, "light") + 0.6, eback)
        bag_person(ctx, 600, base, clamp(bl), a, WHITE)
        bag_person(ctx, 1330, base, 0, a * P(t, wt(24, "light") - 0.6, wt(24, "light") - 0.2), WHITE)
        chip(ctx, "SAME LOAN: ₹10 LAKH", W / 2, 230, a, size=30)
        for x, txt, ww, col, p, lab in ((600, "Earns ₹5 lakh a year", "earns", CORAL, bl, "LOAN = 2x INCOME"), (1330, "Earns ₹50 lakh a year", "fifty", GREEN, br, "LOAN = 0.2x INCOME")):
            q = P(t, wt(24, ww) - 0.1, wt(24, ww) + 0.3)
            if x == 1330: q = P(t, wt(24, "fifty") - 0.1, wt(24, "fifty") + 0.3)
            font(ctx, 38, "Bold"); rtext(ctx, txt, x - 40, base + 70, A_(WHITE, a * q), align="center")
            if p > 0: chip(ctx, lab, x - 40, 330, a * clamp(p), col=col, size=30, tcol=WHITE)
        stamp(ctx, "HEAVY", 600, 420, t, wt(24, "heavy"), size=44, col=CORAL, rot=-0.1)
        stamp(ctx, "LIGHT", 1330, 420, t, wt(24, "light"), size=44, col=GREEN, rot=0.06)
        example_tag(ctx, a)
    ctx.restore()
ev(L(22) + 0.1, "whoosh", 0.4); ev(wt(22, "against") - 0.1, "draw", 0.4); ev(L(23) - 0.1, "flip", 0.6)
ev(L(24), "slide", 0.4); ev(wt(24, "heavy"), "stamp", 0.7); ev(wt(24, "heavy") + 0.1, "creak", 0.5); ev(wt(24, "light"), "stamp", 0.6)

# =========================================================== G  the ranking as file towers (25-32)
RANK = [("de", "GERMANY", 63, 26, "germany"), ("in", "INDIA", 84, 27, "india"), ("cn", "CHINA", 99, 28, "china"),
        ("us", "UNITED STATES", 124, 29, "united"), ("it", "ITALY", 137, 30, "italy"), ("jp", "JAPAN", 207, 31, "japan")]
def scene_rank(ctx, t):
    t25, t31, t32 = L(25), L(31), L(32)
    xs = [280 + k * 272 for k in range(6)]; base = 930; ppu = 2.85
    keys = [(t25 - 0.3, 1.0, W / 2, H / 2), (L(26) - 0.2, 1.45, xs[0] + 100, 760), (L(27), 1.4, xs[1], 720), (L(28), 1.35, xs[2], 700), (L(29), 1.3, xs[3], 660),
            (L(30), 1.25, xs[4], 640), (t31 - 0.05, 1.18, xs[5] - 60, 600), (t31 + 1.2, 1.0, W / 2, 560, eio), (t32 - 0.1, 1.0, W / 2, 560), (t32 + 0.7, 1.15, xs[5] - 120, 560, eo5)]
    ctx.save(); cam(ctx, t, keys)
    hp = P(t, t25, t25 + 0.5) * (1 - P(t, L(26) - 0.3, L(26)))
    ctx.set_source_rgba(1, 1, 1, 0.15 * P(t, t25, t25 + 0.6)); ctx.rectangle(110, base, 1700, 3); ctx.fill()
    for k, (code, name, v, li, w_) in enumerate(RANK):
        t0 = wt(li, w_) - 0.15
        p = P(t, t0, t0 + 1.0, eo3)
        if p <= 0: continue
        h = v * ppu * p; x = xs[k]
        hl = 1.0 if code in ("in", "jp") else 0.0
        if hl: glow(ctx, x, base - h / 2, 260, AMBER, 0.12 * p)
        file_tower(ctx, x, base, 180, h, mixc(FILEC, AMBER2, 0.25 * hl), 1.0)
        any_flag(ctx, code, x, base - h - 64, 38, P(t, t0 + 0.2, t0 + 0.6))
        odometer(ctx, f"{v}%", x, base - h - 128, 62, AMBER2 if hl else WHITE, P(t, t0 + 0.1, t0 + 1.0))
        font(ctx, 22, "Bold"); text(ctx, name, x, base + 42, A_(MUTED, clamp(p * 2)), align="center", spacing=2)
    callout(ctx, t, wt(27, "central") - 0.1, xs[1] + 80, base - 84 * ppu * 0.6, xs[1] + 160, base - 84 * ppu - 160, "Centre + states together", size=24, t1=L(28) + 0.2)
    # size is not the whole story
    q = P(t, wt(32, "whole") - 0.2, wt(32, "whole") + 0.4)
    if q > 0:
        font(ctx, 60, "Black"); text(ctx, "?", xs[5] + 150, base - 207 * ppu + 40, A_(AMBER2, q), align="center")
    stamp(ctx, "NOT THE WHOLE STORY", xs[4] - 40, 780, t, wt(32, "not") - 0.05, size=48, col=CORAL, rot=-0.07)
    ctx.restore()
    chip(ctx, "GOVERNMENT DEBT, % OF EACH ECONOMY, 2025", W / 2, 470, hp, size=34)
    src_tag(ctx, "Source: IMF Fiscal Monitor, April 2026 (general government)", P(t, t25 + 0.2, t25 + 0.8))
ev(L(25), "whoosh", 0.4)
for code, name, v, li, w_ in RANK: ev(wt(li, w_) - 0.15, "stack", 0.6); ev(wt(li, w_) + 0.1, "roll", 0.35)
boom_at(wt(31, "japan") + 0.6, 0.5, 0.6); ev(wt(32, "whole"), "scratch", 0.5); ev(wt(32, "not"), "stamp", 0.8)

# =========================================================== H  warning sign one: the thali (33-40)
def scene_thali(ctx, t):
    t33, t34, t35, t36, t37, t38, t39, t40 = [L(i) for i in range(33, 41)]
    if t < t34 - 0.1:
        ctx.save(); cam(ctx, t, [(t33 - 0.3, 1.1, W / 2, H / 2), (t34, 1.0, W / 2, H / 2)])
        for k in range(3):
            p = P(t, wt(33, "three") + k * 0.18 - 0.1, wt(33, "three") + k * 0.18 + 0.35, eback)
            warn_tri(ctx, 600 + k * 360, 430, 200 * clamp(p, 0, 1.15), AMBER, clamp(p), fillc=AMBER if k == 0 else None)
        kwords(ctx, "Three warning signs", W / 2, 720, t, t33 + 0.1, 84, WHITE, weight="Black", hi={1, 2})
        kwords(ctx, "that matter more than size", W / 2, 820, t, wt(33, "matter") - 0.1, 52, MUTED, weight="Bold")
        ctx.restore(); return
    f1 = 1 - P(t, t35 - 0.3, t35 + 0.1)
    if f1 > 0:
        ctx.push_group(); title_card(ctx, t, t34, 1, "Interest starts", "eating the budget"); ctx.pop_group_to_source(); ctx.paint_with_alpha(f1)
    a = P(t, t35 - 0.2, t35 + 0.4)
    if a <= 0: return
    keys = [(t35 - 0.2, 1.15, 800, 560), (t36, 1.0, W / 2, 540), (t38 - 0.2, 1.0, W / 2, 540), (t38 + 0.6, 1.0, 1020, 540, eio), (t40, 1.0, 1020, 540), (LE(40) + 0.4, 1.04, 960, 540, eio)]
    ctx.save(); cam(ctx, t, keys)
    cx, cy, r = 760, 560, 330
    ip = P(t, wt(37, "bowl") - 0.2, wt(37, "bowl") + 0.4, eback)
    grow = P(t, wt(40, "grows") - 0.2, wt(40, "grows") + 1.2, eio)
    others = 1 - 0.35 * grow
    bowls = []
    for k, (lab, w_, ang, col) in enumerate((("FOOD", "food", -2.3, GREEN), ("RENT", "rent", -0.75, BLUE), ("SCHOOL", "school", 0.8, TEAL))):
        p = P(t, wt(36, w_) - 0.1, wt(36, w_) + 0.4, eback)
        if p > 0: bowls.append((ang, r * mix(0.55, 0.66, grow), 92 * clamp(p, 0, 1.1) * others, col, lab, clamp(p * 1.2), 0))
    if ip > 0:
        fl = P(t, wt(37, "first") - 0.2, wt(37, "first") + 0.5)
        lab = "INTEREST" if t > wt(37, "interest") - 0.1 else ""
        bowls.append((2.4, r * mix(0.55, 0.38, grow), 100 * clamp(ip, 0, 1.1) * (1 + 0.65 * grow), AMBER, lab, fl, 0.6 + 0.4 * math.sin(t * 4)))
    thali(ctx, cx, cy, r * clamp(P(t, t35 - 0.2, t35 + 0.5, eback), 0, 1.06), a, bowls, t)
    rp = P(t, t38 - 0.1, t38 + 1.4, eio)
    if rp > 0:
        donut(ctx, cx, cy, r + 62, 0.397, rp, a, AMBER, SLATE, lw=42)
        font(ctx, 24, "Bold"); rtext(ctx, "THE WHOLE PLATE = ₹100 OF REVENUE", cx, cy - r - 120, A_(MUTED, a * rp), align="center")
        bx = 1360
        odometer(ctx, "40", bx + 60, 470, 160, AMBER2, P(t, wt(38, "forty") - 0.3, wt(38, "forty") + 0.9), align="left")
        font(ctx, 160, "Black"); rupee(ctx, bx - 70, 470, 150, A_(AMBER2, P(t, wt(38, "forty") - 0.3, wt(38, "forty"))))
        font(ctx, 34, "Bold"); rtext(ctx, "out of every ₹100", bx - 60, 540, A_(WHITE, P(t, wt(38, "hundred") - 0.2, wt(38, "hundred") + 0.3)))
        rtext(ctx, "of revenue goes to interest", bx - 60, 590, A_(WHITE, P(t, wt(38, "revenue") - 0.2, wt(38, "revenue") + 0.3)))
    hp = P(t, t39 - 0.1, t39 + 0.4)
    if hp > 0:
        for k, (kind, lab, w_) in enumerate((("health", "HOSPITALS", "hospitals"), ("road", "ROADS", "roads"))):
            x = 1400 + k * 230; y = 790
            q = P(t, wt(39, w_) - 0.2, wt(39, w_) + 0.2, eback) * (1 - P(t, t40 - 0.3, t40))
            if q <= 0: continue
            ctx.set_source_rgba(0.03, 0.06, 0.13, 0.85 * q); ctx.arc(x, y, 70, 0, 6.283); ctx.fill()
            icon(ctx, kind, x, y, 80 * clamp(q, 0, 1.1), MUTED, q)
            cross_mark(ctx, x, y, 120, P(t, wt(39, w_) + 0.1, wt(39, w_) + 0.4) * q)
    ctx.restore()
    chip(ctx, "LESS ROOM ON THE PLATE", 1540, 700, P(t, wt(40, "less") - 0.1, wt(40, "less") + 0.3), col=CORAL, size=30, tcol=WHITE)
    lower_third(ctx, t, wt(38, "central") - 0.2, t39 + 0.2, "India's central government", "Budget 2026-27, as assessed by the Reserve Bank")
    if t < t38: example_tag(ctx, a * (1 - P(t, t38 - 0.4, t38)))
    src_tag(ctx, "Source: Reserve Bank Bulletin, Feb 2026 (2026-27 budget)", P(t, t38, t38 + 0.5) * (1 - P(t, t39 + 0.3, t39 + 0.8)))
for k in range(3): ev(wt(33, "three") + k * 0.18 - 0.05, "pop", 0.5)
ev(L(33) - 0.1, "alarm", 0.4); ev(L(34) - 0.2, "riser", 0.5); boom_at(L(34) + 0.15, 0.6, 0.7)
ev(L(35) - 0.2, "plate", 0.8)
for w_ in ("food", "rent", "school"): ev(wt(36, w_), "ladle", 0.5)
ev(wt(37, "bowl") - 0.1, "plate", 0.5); ev(wt(37, "first"), "fill", 0.6); ev(wt(37, "interest") - 0.1, "ding", 0.5)
ev(L(38) - 0.1, "draw", 0.4); ev(wt(38, "forty") - 0.3, "roll", 0.5)
for w_ in ("hospitals", "roads"): ev(wt(39, w_) + 0.1, "error", 0.35)
ev(wt(40, "grows") - 0.2, "rise", 0.6)

# =========================================================== I  warning sign two: snowball and runner (41-46)
HILL = ((80, 300), (1840, 880))
def hill_y(x): return HILL[0][1] + (x - HILL[0][0]) * (HILL[1][1] - HILL[0][1]) / (HILL[1][0] - HILL[0][0])
def snow_state(t):
    """returns (ball_x, ball_r, runner_x, runner_on, phase) along the hill"""
    t42, t44, t45, t46 = L(42), L(44), L(45), L(46)
    rew0, rew1 = t46 - 0.1, t46 + 0.7
    if t < t45:
        bx = mix(160, 420, P(t, t42, t45, lambda x: x)); rx = 720
        return bx, 40 + (bx - 160) * 0.07, rx, 1, 0
    if t < rew0:
        u = P(t, t45, rew0, eio)
        bx = mix(420, 900, u); rx = mix(720, 1700, u)
        return bx, 40 + (bx - 160) * 0.08, rx, 1, 1
    if t < rew1:      # rewind
        u = P(t, rew0, rew1, eio)
        bx = mix(900, 420, u); rx = mix(1700, 720, u)
        return bx, 40 + (bx - 160) * 0.08, rx, 1, 2
    u = P(t, rew1, LE(46) + 0.3, eio)
    bx = mix(420, 1420, u); rx = mix(720, 1440, u)
    return bx, min(150, 40 + (bx - 160) * 0.07 * (1 + 0.6 * u)), rx, 1, 3

def scene_snowball(ctx, t):
    t41, t42, t43, t44, t45, t46 = [L(i) for i in range(41, 47)]
    f1 = 1 - P(t, t42 - 0.3, t42 + 0.1)
    if f1 > 0:
        ctx.push_group(); title_card(ctx, t, t41, 2, "Debt grows faster", "than the economy"); ctx.pop_group_to_source(); ctx.paint_with_alpha(f1)
    a = P(t, t42 - 0.2, t42 + 0.4)
    if a <= 0: return
    ctx.save(); cam(ctx, t, [(t42 - 0.2, 1.12, 500, 500), (t44, 1.0, W / 2, 560), (t46, 1.0, W / 2, 560), (LE(46), 1.05, 1300, 640)], wob=1.2)
    # sky snow and slope
    snow(ctx, t, a)
    ctx.move_to(HILL[0][0] - 200, hill_y(HILL[0][0] - 200)); ctx.line_to(HILL[1][0] + 300, hill_y(HILL[1][0] + 300)); ctx.line_to(HILL[1][0] + 300, H + 300); ctx.line_to(HILL[0][0] - 200, H + 300); ctx.close_path()
    g = cairo.LinearGradient(0, 300, 0, 1100); g.add_color_stop_rgba(0, 0.88, 0.92, 1, a); g.add_color_stop_rgba(1, 0.55, 0.64, 0.8, a)
    ctx.set_source(g); ctx.fill()
    bx, br, rx, ron, ph = snow_state(t)
    # snow trail
    ctx.set_source_rgba(0.7, 0.78, 0.92, 0.6 * a); ctx.set_line_width(br * 0.5)
    ctx.move_to(160, hill_y(160) + 6); ctx.line_to(bx, hill_y(bx) + 6); ctx.stroke()
    rot = (bx - 160) / max(br, 1)
    snowball(ctx, bx, hill_y(bx) - br, br, rot, a)
    rp = P(t, t44 - 0.2, t44 + 0.4)
    if rp > 0:
        speed = {0: 1.0, 1: 1.6, 2: -1.6, 3: 1.1}[ph]
        runner(ctx, rx, hill_y(rx) + 4, 0.95, t * 11 * speed, WHITE, a * rp, lean=0.35)
    callout(ctx, t, wt(43, "interest") - 0.1, bx, hill_y(bx) - br * 2, bx + 40, 200, "INTEREST RATE = how fast it grows", size=26, t1=t45 - 0.1)
    callout(ctx, t, wt(44, "growth") - 0.1, rx, hill_y(rx) - 220, rx + 40, 380, "ECONOMY'S GROWTH = how fast it runs", size=26, t1=t45 - 0.1)
    # outcome A
    oa = P(t, wt(45, "stays") - 0.2, wt(45, "stays") + 0.3) * (1 - P(t, t46 - 0.2, t46))
    if oa > 0:
        tick_mark(ctx, rx + 100, hill_y(rx) - 300, 80, P(t, wt(45, "shrinks") - 0.1, wt(45, "shrinks") + 0.3) * oa)
    ctx.restore()
    if oa > 0:
        chip(ctx, "Growth faster than interest: debt shrinks compared to income", W / 2, 230, oa, col=GREEN, size=28, tcol=WHITE)
    ob = P(t, wt(46, "catches") - 0.2, wt(46, "catches") + 0.3)
    if ob > 0:
        chip(ctx, "Interest higher than growth: the snowball catches up", W / 2, 230, ob, col=CORAL, size=28, tcol=WHITE)
        chip(ctx, "even with a budget balanced before interest", W / 2, 295, P(t, wt(46, "apart") - 0.1, wt(46, "apart") + 0.3), col=SLATE, size=24, tcol=WHITE)
    rewind_fx(ctx, lin(t, L(46) - 0.1, L(46) + 0.7))
ev(L(41) - 0.2, "riser", 0.5); boom_at(L(41) + 0.15, 0.6, 0.7); ev(L(42) - 0.2, "wind", 0.6); ev(L(42), "rollsnow", 0.9)
ev(wt(43, "interest") - 0.1, "pop", 0.4); ev(L(44) - 0.1, "runsteps", 0.8); ev(wt(44, "growth") - 0.1, "pop", 0.4)
ev(L(45), "runsteps", 0.9); ev(wt(45, "shrinks"), "ding", 0.5)
ev(L(46) - 0.1, "rewind", 0.9); ev(L(46) + 0.7, "rollsnow", 1.0); ev(wt(46, "catches"), "error", 0.4); boom_at(LE(46) + 0.1, 0.6, 0.6)

# =========================================================== J  warning sign three: who you owe (47-50)
def scene_owe(ctx, t):
    t47, t48, t49, t50 = L(47), L(48), L(49), L(50)
    f1 = 1 - P(t, t48 - 0.3, t48 + 0.1)
    if f1 > 0:
        ctx.push_group(); title_card(ctx, t, t47, 3, "Who you owe,", "and in which currency"); ctx.pop_group_to_source(); ctx.paint_with_alpha(f1)
    a = P(t, t48 - 0.2, t48 + 0.4)
    if a <= 0: return
    ctx.save(); cam(ctx, t, [(t48 - 0.2, 1.06, 700, 560), (t49 + 0.3, 1.0, W / 2, 540), (t50 - 0.2, 1.0, W / 2, 540, eio)])
    for side, (code, name, cur, n, li, w_, lab_home, src) in enumerate((("jp", "JAPAN", "¥", 13, 49, "thirteen", "held at home", "Japan Finance Ministry, June 2026"),
                                                                    ("in", "INDIA", "₹", 5, 50, "ninety", "owed at home", "Reserve Bank, 2025-26 budget"))):
        x0 = 300 + side * 900; t0 = L(li - (1 if side == 0 else 0))
        p = P(t, t0 - 0.1, t0 + 0.5) if side == 0 else P(t, t50 - 0.2, t50 + 0.3)
        if p <= 0: continue
        any_flag(ctx, code, x0 - 10, 290, 40, p)
        font(ctx, 40, "Black"); text(ctx, name, x0 + 50, 305, A_(WHITE, p))
        font(ctx, 90, "Black"); rtext(ctx, cur, x0 + 560, 330, A_(AMBER2, p), align="right")
        wp = P(t, wt(li, w_) - 0.6, wt(li, w_) + 1.0, lambda x: x)
        waffle(ctx, x0 - 40, 370, 34, n, wp, AMBER, CORAL, a, gap=6)
        val = f"{n}% FOREIGN" if side == 0 else f"{100 - n}% AT HOME"
        odometer(ctx, val, x0 + 260, 860, 70, CORAL if side == 0 else AMBER2, P(t, wt(li, w_) - 0.2, wt(li, w_) + 0.9), align="center")
        font(ctx, 20, "Medium"); text(ctx, src, x0 + 260, 905, A_(MUTED, wp), align="center")
    chip(ctx, "OWN CURRENCY, MOSTLY BORROWED AT HOME", 560, 215, P(t, wt(48, "own") - 0.1, wt(48, "own") + 0.3) * (1 - P(t, t50 - 0.3, t50)), size=26)
    chip(ctx, "INDIA IS SIMILAR", 1460, 215, P(t, t50, t50 + 0.4), col=GREEN, size=26, tcol=WHITE)
    ctx.restore()
ev(L(47) - 0.2, "riser", 0.5); boom_at(L(47) + 0.15, 0.6, 0.7); ev(L(48), "whoosh", 0.4); ev(wt(48, "yen"), "coins", 0.5)
ev(wt(49, "thirteen") - 0.6, "cascade", 0.5); ev(wt(49, "thirteen"), "roll", 0.4); ev(L(50) - 0.2, "slide", 0.5); ev(wt(50, "ninety") - 0.6, "cascade", 0.5)

# =========================================================== K  Sri Lanka: the printer (51-53)
def scene_lanka(ctx, t):
    t51, t52, t53 = L(51), L(52), L(53)
    ctx.save(); cam(ctx, t, [(t51 - 0.2, 1.1, 500, 540), (t52, 1.0, W / 2, 540), (t53, 1.0, W / 2, 540), (LE(53) + 0.3, 1.0, 1200, 560, eio)])
    sp = P(t, t51 - 0.1, t51 + 0.6, eback)
    glow(ctx, 380, 480, 300, CORAL, 0.15 * clamp(sp))
    ctx.save(); ctx.translate(380, 480); SC(ctx, clamp(sp, 0, 1.1)); ctx.translate(-380, -480)
    country_shape(ctx, "144", 380, 480, 360, CORAL, clamp(sp))
    ctx.restore()
    lk_flag(ctx, 380, 760, 44, clamp(sp)); font(ctx, 34, "Black"); text(ctx, "SRI LANKA", 380, 860, A_(WHITE, clamp(sp)), align="center", spacing=4)
    pp = P(t, t52 - 0.2, t52 + 0.5, eback)
    if pp > 0:
        run = 1 - P(t, wt(52, "cannot") - 0.1, wt(52, "cannot") + 0.4)
        printer(ctx, 1000, 420, 1.15 * clamp(pp, 0, 1.08), clamp(pp), t, run=run, jam=P(t, wt(52, "cannot"), wt(52, "cannot") + 0.3), label="ITS OWN PRESS", note_col=GREEN, note_txt="RUPEES")
        dp = P(t, wt(52, "dollars") - 0.2, wt(52, "dollars") + 0.4, eback)
        if dp > 0:
            ctx.save(); ctx.translate(1520, 430); ctx.rotate(-0.06); SC(ctx, clamp(dp, 0, 1.1))
            ctx.set_source_rgba(*hexc("8FBF8A")[:3], 1); rrect(ctx, -170, -80, 340, 160, 12); ctx.fill()
            ctx.set_source_rgba(*INK[:3], 0.6); ctx.set_line_width(4); rrect(ctx, -150, -62, 300, 124, 8); ctx.stroke()
            font(ctx, 90, "Black"); text(ctx, "$", 0, 32, A_(INK, 0.85), align="center")
            ctx.restore()
            cross_mark(ctx, 1520, 430, 260, P(t, wt(52, "print") - 0.1, wt(52, "print") + 0.4))
            font(ctx, 28, "Bold"); text(ctx, "IT CANNOT PRINT DOLLARS", 1520, 600, A_(CORAL, P(t, wt(52, "print"), wt(52, "print") + 0.4)), align="center", spacing=2)
        chip(ctx, "MUCH OF ITS DEBT: FOREIGN CURRENCY", 1250, 160, P(t, wt(52, "foreign") - 0.1, wt(52, "foreign") + 0.3), col=CORAL, size=28, tcol=WHITE)
    # first domino peeks in
    dp2 = P(t, t53 - 0.1, t53 + 0.6, eback)
    if dp2 > 0:
        for k in range(4):
            domino(ctx, 1150 + k * 170 + 60, 960, 60, 240 * clamp(dp2, 0, 1.1), 0.0, mixc(WHITE, AMBER2, k / 4), "", clamp(dp2))
    ctx.restore()
ev(L(51) - 0.1, "whoosh", 0.5); ev(L(52) - 0.1, "printer", 0.9); ev(wt(52, "dollars") - 0.2, "paper", 0.5)
ev(wt(52, "cannot"), "jam", 0.8); ev(wt(52, "print"), "error", 0.5); ev(L(53), "domino_set", 0.6)

# =========================================================== K2  the dominoes (54-59), slow motion on the stop
DOMS = [("2019 TAX CUT", 54, "cut"), ("TOURISTS STAY AWAY", 55, "tourists"), ("RESERVES FALL", 56, "fell"), ("STOPS PAYING", 57, "stop"), ("PRICES SOAR", 58, "prices")]
DX0, DSP, DH, DWD, DBASE = 360, 420, 400, 92, 900
SLOW = (wt(57, "stop") - 0.25, wt(57, "stop") + 1.6)
def dom_angles(t):
    """each domino tips on its keyword and leans on the next one. the fourth (the stop)
    falls in slow motion. the fifth teeters until the IMF block props it up."""
    full = math.asin((DSP - DWD) / DH)
    raw = []
    for k, (lab, li, w_) in enumerate(DOMS):
        if k == 3:
            tt = slowmo(t, SLOW[0], SLOW[1], 0.35); u = clamp((tt - SLOW[0]) / 0.55)
        else:
            u = clamp((t - (wt(li, w_) - 0.15)) / 0.5)
        tgt = full if k < 4 else 0.42
        a = tgt * u ** 2
        if k == 4 and u >= 1:
            a = tgt + 0.05 * math.sin((t - wt(li, w_)) * 9) * math.exp(-(t - wt(li, w_)) * 1.5) * (1 - P(t, wt(59, "approved") - 0.3, wt(59, "approved")))
        raw.append(a)
    angs = raw[:]
    for k in range(3, -1, -1):          # a leaning domino sinks further as the next one goes down
        if raw[k] >= full - 1e-6:
            angs[k] = full + (1.25 - full) * clamp(angs[k + 1] / full) * 0.55
    return angs, full

def scene_dominoes(ctx, t):
    t54, t59 = L(54), L(59)
    angs, full = dom_angles(t)
    act = 0
    for k, (lab, li, w_) in enumerate(DOMS):
        if t >= wt(li, w_) - 0.6: act = k
    if t >= t59 - 0.4: act = 5
    fx = DX0 + act * DSP - 140
    keys = [(t54 - 0.3, 1.0, 900, 600)]
    for k, (lab, li, w_) in enumerate(DOMS):
        keys.append((wt(li, w_) - 0.5, 1.12 if k != 3 else 1.3, DX0 + k * DSP + 60, 640, eio))
    keys += [(t59 - 0.2, 1.05, DX0 + 4 * DSP + 220, 600, eio), (LE(59), 1.0, DX0 + 4 * DSP + 300, 580)]
    ctx.save(); cam(ctx, t, keys)
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.rectangle(-400, DBASE, 4000, 3); ctx.fill()
    for k, (lab, li, w_) in enumerate(DOMS):
        px = DX0 + k * DSP
        col = CORAL if k == 3 else mixc(WHITE, AMBER2, k / 5)
        domino(ctx, px + DWD, DBASE, DWD, DH, angs[k], col, lab, 1.0)
    # reserves counter
    rp = P(t, wt(56, "seven") - 0.3, wt(56, "one") + 0.5, eio)
    if t > wt(56, "seven") - 0.4:
        v = mix(7.6, 1.9, rp); x = DX0 + 2 * DSP + 50
        a = P(t, wt(56, "seven") - 0.4, wt(56, "seven")) * (1 - P(t, L(58), L(58) + 0.4))
        font(ctx, 72, "Black"); text(ctx, f"${v:.1f}bn", x, 360, A_(mixc(WHITE, CORAL, rp), a), align="center", shadow=a)
        meter(ctx, x - 200, 400, 400, v / 7.6, a, mixc(GREEN, CORAL, rp), None)
        font(ctx, 22, "Bold"); text(ctx, "FOREIGN EXCHANGE RESERVES, 2019 TO END 2022", x, 300, A_(MUTED, a), align="center", spacing=2)
    # slow motion marker and stamp
    if SLOW[0] < t < SLOW[1]:
        q = math.sin(math.pi * lin(t, SLOW[0], SLOW[1]))
        ctx.set_source_rgba(*CORAL[:3], 0.08 * q); ctx.paint()
    stamp(ctx, "APRIL 2022", DX0 + 3 * DSP + 40, 330, t, wt(57, "april") - 0.05 if wt(57, "april") > SLOW[0] else SLOW[0] + 0.9, size=56, col=CORAL)
    chip(ctx, "trouble paying for essential imports", DX0 + 4 * DSP + 60, 215, P(t, wt(58, "essential") - 0.2, wt(58, "essential") + 0.3), col=CORAL, size=26, tcol=WHITE)
    # IMF support
    ip = P(t, wt(59, "approved") - 0.3, wt(59, "approved") + 0.4, eback)
    if ip > 0:
        x = DX0 + 4 * DSP + DWD + math.sin(0.42) * DH - 4
        ctx.save(); ctx.translate(x, DBASE); SC(ctx, 1, clamp(ip, 0, 1.08))
        ctx.set_source_rgba(*TEAL[:3], 1); rrect(ctx, -10, -DH * 0.9, 120, DH * 0.9, 14); ctx.fill()
        ctx.restore()
        font(ctx, 30, "Black"); text(ctx, "IMF LOAN", x + 50, DBASE - DH * 0.9 - 70, A_(TEAL, clamp(ip)), align="center")
        odometer(ctx, "$3bn", x + 50, DBASE - DH * 0.9 - 130, 70, WHITE, P(t, wt(59, "three") - 0.2, wt(59, "three") + 0.7))
        font(ctx, 22, "Bold"); text(ctx, "MARCH 2023", x + 50, DBASE - DH * 0.9 - 30, A_(MUTED, clamp(ip)), align="center", spacing=2)
    ctx.restore()
    src_tag(ctx, "Source: IMF (Mar 2023; working paper Sep 2025)", P(t, L(56), L(56) + 0.5))
    if SLOW[0] < t < SLOW[1]:
        font(ctx, 22, "Bold"); text(ctx, "SLOW MOTION", 80, 160, A_(CORAL, 0.8 * math.sin(math.pi * lin(t, SLOW[0], SLOW[1]))), spacing=4)
for k, (lab, li, w_) in enumerate(DOMS):
    if k != 3: ev(wt(li, w_) - 0.15 + 0.5, "clack", 0.8)
ev(SLOW[0] + 0.1, "slowfall", 0.8); ev(SLOW[0] + 1.55, "slowboom", 1.0); SHAKE.append((SLOW[0] + 1.55, 1.0))
ev(wt(56, "seven") - 0.3, "drain", 0.6); ev(wt(57, "april") if wt(57, "april") > SLOW[0] else SLOW[0] + 0.9, "stamp", 0.7)
ev(wt(59, "approved") - 0.3, "thud", 0.7); ev(wt(59, "approved"), "chime", 0.4)

# =========================================================== K3  callback: two towers, two kinds of money (60)
def scene_callback(ctx, t):
    t60 = L(60); base = 840
    ctx.save(); cam(ctx, t, [(t60 - 0.2, 1.08, W / 2, 580), (LE(60) + 0.5, 1.0, W / 2, 560)])
    p = P(t, t60 - 0.2, t60 + 0.5)
    file_tower(ctx, 640, base, 250, 500 * p, FILEC, 1.0)
    file_tower(ctx, 1240, base, 250, 500 * 128 / 206 * p, FILEC, 1.0, crack=1.0, tilt=0.06)
    flag_circle(ctx, "jp", 640, base - 500 * p - 80, 46, p); lk_flag(ctx, 1240 + 30, base - 311 * p - 80, 46, p)
    q = P(t, wt(60, "owed") - 0.2, wt(60, "owed") + 0.4, eback)
    chip(ctx, "¥  ITS OWN CURRENCY", 640, base + 70, clamp(q), col=GREEN, size=32, tcol=WHITE)
    chip(ctx, "$  MONEY IT COULD NOT MAKE", 1240, base + 70, clamp(P(t, wt(60, "could") - 0.2, wt(60, "could") + 0.3)), col=CORAL, size=32, tcol=WHITE)
    ctx.restore()
ev(L(60), "stack", 0.6); ev(wt(60, "could"), "hit", 0.6)

# =========================================================== L  the whole world: ghat steps and rising water (61-64)
def lvl_y(v): return 900 - (v - 75) * 22
def scene_world(ctx, t):
    t61, t62, t63, t64 = L(61), L(62), L(63), L(64)
    if t < t62 - 0.1:
        ctx.save(); cam(ctx, t, [(t61 - 0.3, 1.4, W / 2, 500), (LE(61) + 0.4, 1.0, W / 2, 520, eo3)])
        p = P(t, t61 - 0.2, t61 + 1.0)
        world_map(ctx, {cid: 0.35 * p * (0.5 + 0.5 * math.sin(hash(cid) % 7)) for cid, _ in FLAT}, p, 60, 170, 1800)
        ctx.restore(); return
    keys = [(t62 - 0.1, 1.15, 760, 600), (wt(62, "nearly") + 0.4, 1.0, W / 2, 540, eo3), (t63, 1.0, W / 2, 540), (t63 + 0.8, 1.1, 1250, 420, eio), (t64 - 0.1, 1.1, 1250, 420), (t64 + 0.6, 1.0, W / 2, 540, eio)]
    ctx.save(); cam(ctx, t, keys)
    vals = [80, 85, 90, 95, 100]
    for k, v in enumerate(vals):
        x = 260 + k * 300; y = lvl_y(v)
        ctx.set_source_rgba(*mixc(hexc("7A5C40"), hexc("C99B6B"), k / 4)[:3], 1); ctx.rectangle(x, y, W, lvl_y(v - 5) - y + 2); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.14); ctx.rectangle(x, y, W, 4); ctx.fill()
        font(ctx, 26, "Black"); text(ctx, f"{v}%", x + 24, y + 48, A_(INK, 0.75))
    ctx.set_source_rgba(*hexc("7A5C40")[:3], 1); ctx.rectangle(0, lvl_y(75), W, 400); ctx.fill()
    # a small temple top on the high step for the ghat feel
    ctx.set_source_rgba(*hexc("D9A86C")[:3], 1); ctx.move_to(1620, lvl_y(100)); ctx.line_to(1700, lvl_y(100) - 160); ctx.line_to(1780, lvl_y(100)); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], 1); ctx.rectangle(1696, lvl_y(100) - 200, 8, 44); ctx.fill()
    rise = P(t, wt(62, "debt") - 0.3, wt(62, "nearly") + 1.2, eio)
    lv = mix(82.1, 93.9, rise)
    water_fill(ctx, lvl_y(lv), t, 1.0)
    font(ctx, 24, "Bold"); text(ctx, "2019: 82%", 90, lvl_y(82.1) - 16, A_(MUTED, P(t, t62, t62 + 0.4) * (1 - rise)))
    if rise > 0.2:
        odometer(ctx, f"{lv:.0f}%", 120, lvl_y(lv) - 40, 76, WHITE, 1.0, align="left", spins=0)
        font(ctx, 24, "Bold"); text(ctx, "WORLD GOVERNMENT DEBT, 2025", 120, lvl_y(lv) - 130, A_(MUTED, clamp(rise * 2)), spacing=2)
    pj = P(t, t63 - 0.1, t63 + 0.8)
    if pj > 0:
        ctx.set_source_rgba(*AMBER2[:3], 0.9 * pj); ctx.set_line_width(5); ctx.set_dash([18, 12])
        ctx.move_to(0, lvl_y(100) + 2); ctx.line_to(W * pj, lvl_y(100) + 2); ctx.stroke(); ctx.set_dash([])
        chip(ctx, "100% BY 2029 (IMF PROJECTION)", 1250, lvl_y(100) - 50, P(t, wt(63, "cross") - 0.1, wt(63, "cross") + 0.4), size=28)
    ctx.restore()
    cp = P(t, t64 - 0.1, t64 + 0.4)
    if cp > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.86 * cp); ctx.paint()
        odometer(ctx, "$9.4", W / 2 - 120, 520, 190, AMBER2, P(t, wt(64, "nine") - 0.3, wt(64, "nine") + 0.9))
        font(ctx, 90, "Black"); text(ctx, "trillion", W / 2 + 140, 520, A_(WHITE, P(t, wt(64, "trillion") - 0.2, wt(64, "trillion") + 0.2)), align="left")
        font(ctx, 32, "Bold"); text(ctx, "owed by developing countries to foreign lenders, 2025", W / 2, 610, A_(WHITE, P(t, wt(64, "foreign") - 0.2, wt(64, "foreign") + 0.3)), align="center")
        stamp(ctx, "RECORD", W / 2, 760, t, wt(64, "record"), size=56, col=CORAL, rot=-0.05)
    src_tag(ctx, "Source: IMF Fiscal Monitor, April 2026", P(t, t62, t62 + 0.5) * (1 - cp))
    src_tag(ctx, "Source: World Bank, International Debt Report (Nov 2026)", cp)
ev(L(61) - 0.2, "whoosh", 0.5); ev(L(62) - 0.1, "water", 1.0); ev(wt(62, "debt") - 0.3, "rise", 0.5)
ev(wt(63, "cross") - 0.1, "draw", 0.5); ev(L(64) - 0.1, "hit", 0.5); ev(wt(64, "nine") - 0.3, "roll", 0.5); ev(wt(64, "record"), "stamp", 0.8)

# =========================================================== M  where India stands (65-69)
def scene_india(ctx, t):
    t65, t66, t67, t68, t69 = [L(i) for i in range(65, 70)]
    ctx.save(); cam(ctx, t, [(t65 - 0.3, 1.15, 560, 540), (t66, 1.0, W / 2, 540), (t68 - 0.2, 1.0, W / 2, 540), (t68 + 0.6, 1.0, 1300, 540, eio), (LE(69) + 0.5, 1.03, 1300, 560)])
    ip = P(t, t65 - 0.2, t65 + 0.6, eback)
    glow(ctx, 520, 500, 340, AMBER, 0.14 * clamp(ip))
    ctx.save(); ctx.translate(520, 500); SC(ctx, clamp(ip, 0, 1.08)); ctx.translate(-520, -500)
    country_shape(ctx, "356", 520, 500, 520, AMBER, clamp(ip) * 0.95 * (1 - 0.6 * P(t, t68, t68 + 0.6)))
    ctx.restore()
    flag_circle(ctx, "in", 520, 830, 40, clamp(ip))
    for k, (lab, w_) in enumerate((("MOSTLY IN RUPEES", "rupees"), ("MOSTLY OWED AT HOME", "home"))):
        q = P(t, wt(66, w_) - 0.2, wt(66, w_) + 0.3, eo5)
        if q <= 0: continue
        y = 360 + k * 110
        tick_mark(ctx, 980, y - 10, 60, q)
        font(ctx, 40, "Black"); text(ctx, lab, 1030 - (1 - q) * 40, y + 4, A_(WHITE, q))
    chip(ctx, "LOWER RISK", 1150, 580, P(t, wt(66, "lowers") - 0.1, wt(66, "lowers") + 0.3), col=GREEN, size=30, tcol=WHITE)
    bp = P(t, t67 - 0.1, t67 + 0.5, eback)
    if bp > 0:
        donut(ctx, 1080, 790, 90 * clamp(bp, 0, 1.1), 0.397, 1.0, clamp(bp), AMBER, SLATE, lw=34)
        font(ctx, 34, "Black"); text(ctx, "BUT THE INTEREST BOWL IS LARGE", 1080, 935, A_(CORAL, clamp(bp)), align="center")
    gp = P(t, t68 + 0.2, t68 + 0.8)
    if gp > 0:
        gx, gy = 1800, 740
        v = mix(56, 50, P(t, wt(69, "aims") - 0.2, wt(69, "thirty") + 0.6, eio)) if t > wt(69, "aims") - 0.2 else mix(30, 56, P(t, wt(69, "fifty") - 0.3, wt(69, "fifty") + 0.8, eback))
        ctx.save(); ctx.translate(gx, gy); SC(ctx, clamp(gp, 0, 1.0)); ctx.translate(-gx, -gy)
        gauge(ctx, gx, gy, 260, v, gp, lo=30, hi=80, target=50, tp=P(t, wt(69, "aims"), wt(69, "aims") + 0.4), ticks=(30, 40, 50, 60, 70, 80))
        ctx.restore()
        odometer(ctx, f"{v:.0f}%", gx, gy + 120, 96, WHITE, gp, spins=0)
        font(ctx, 26, "Bold"); text(ctx, "CENTRAL GOVERNMENT DEBT, % OF GDP", gx, gy + 180, A_(MUTED, gp), align="center", spacing=2)
        chip(ctx, "2026-27 BUDGET: ABOUT 56%", gx, 300, P(t, wt(69, "fifty") - 0.1, wt(69, "fifty") + 0.3), col=SLATE, size=26, tcol=WHITE)
        chip(ctx, "GOAL: ABOUT 50% BY MARCH 2031", gx, 362, P(t, wt(69, "aims") - 0.1, wt(69, "aims") + 0.3), size=26)
    chip(ctx, "A GOAL", 1800, 300, P(t, wt(68, "goal") - 0.1, wt(68, "goal") + 0.3) * (1 - P(t, wt(69, "fifty") - 0.4, wt(69, "fifty"))), size=30)
    ctx.restore()
    src_tag(ctx, "Source: Reserve Bank Bulletin, Feb 2026; Reserve Bank Handbook 2026", P(t, t66, t66 + 0.5))
ev(L(65) - 0.2, "whoosh", 0.5); ev(wt(66, "rupees"), "ding", 0.4); ev(wt(66, "home"), "ding", 0.4); ev(wt(66, "lowers"), "pop", 0.4)
ev(L(67) - 0.1, "plate", 0.5); ev(L(68) + 0.2, "slide", 0.5); ev(wt(69, "fifty") - 0.3, "rise", 0.5); ev(wt(69, "aims") - 0.2, "gauge", 0.6)

# =========================================================== N  three questions + the house (70-74)
def scene_takeaway(ctx, t):
    t70, t71, t72, t73, t74 = [L(i) for i in range(70, 75)]
    ctx.save(); cam(ctx, t, [(t70 - 0.3, 1.1, W / 2, H / 2), (t71, 1.0, W / 2, H / 2), (t74 - 0.3, 1.0, W / 2, H / 2), (LE(74) + 0.6, 1.05, W / 2, H / 2)], wob=0.6)
    f1 = 1 - P(t, t74 - 0.3, t74 + 0.1)
    if f1 > 0:
        ctx.push_group()
        chip(ctx, "NEXT TIME YOU HEAR A COUNTRY HAS A LOT OF DEBT", W / 2, 190, P(t, t70, t70 + 0.5), size=28)
        kwords(ctx, "Ask three questions", W / 2, 320, t, wt(70, "ask") - 0.1, 76, WHITE, weight="Black", hi={1}, hicol=AMBER2)
        for k, (q_, li) in enumerate((("What did the money pay for?", 71), ("Is growth faster than interest?", 72), ("Who is owed, in which currency?", 73))):
            p = P(t, L(li) - 0.1, L(li) + 0.4, eo5)
            if p <= 0: continue
            y = 480 + k * 140
            ctx.set_source_rgba(0.04, 0.07, 0.15, 0.85 * p); rrect(ctx, 400 - (1 - p) * 60, y - 56, 1120, 108, 20); ctx.fill()
            ctx.set_source_rgba(*AMBER[:3], p); rrect(ctx, 430 - (1 - p) * 60, y - 34, 64, 64, 14); ctx.fill()
            font(ctx, 38, "Black"); text(ctx, str(k + 1), 462 - (1 - p) * 60, y + 13, A_(INK, p), align="center")
            font(ctx, 46, "ExtraBold"); text(ctx, q_, 530 - (1 - p) * 60, y + 16, A_(WHITE, p))
            tick_mark(ctx, 1460, y, 54, P(t, LE(li) - 0.2, LE(li) + 0.2), GREEN)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(f1)
    if t >= t74 - 0.2:
        a = P(t, t74 - 0.2, t74 + 0.3)
        kwords(ctx, "Debt is a tool, like a home loan.", W / 2, 260, t, t74, 70, WHITE, weight="Black", hi={3}, hicol=AMBER2)
        hp = P(t, wt(74, "build") - 0.3, wt(74, "build") + 1.0, eio)
        glow(ctx, 600, 680, 300, AMBER, 0.25 * hp)
        house(ctx, 600, 820, 1.5, hp, AMBER, a, fillc=AMBER)
        font(ctx, 36, "Black"); text(ctx, "IT CAN BUILD A HOUSE", 600, 900, A_(AMBER2, P(t, wt(74, "build"), wt(74, "build") + 0.4)), align="center")
        bp = P(t, wt(74, "take") - 0.4, wt(74, "take"), eo3); cu = P(t, wt(74, "away") - 0.2, wt(74, "away") + 1.0, lambda x: x)
        if bp > 0 and cu <= 0: house(ctx, 1320, 820, 1.5, bp, CORAL, a)
        if cu > 0: bricks_fall(ctx, 1320, 820, 1.5, cu, CORAL, a)
        font(ctx, 36, "Black"); text(ctx, "OR TAKE ONE AWAY", 1320, 900, A_(CORAL, P(t, wt(74, "take"), wt(74, "take") + 0.4)), align="center")
    ctx.restore()
ev(L(70) - 0.6, "riser", 0.5); boom_at(L(70), 0.4, 0.6)
for li in (71, 72, 73): ev(L(li) - 0.1, "type", 0.7); ev(LE(li) - 0.1, "ding", 0.35)
ev(wt(74, "build") - 0.3, "draw", 0.5); ev(wt(74, "away") - 0.1, "crumble", 0.9); SHAKE.append((wt(74, "away"), 0.5))

def scene_outro(ctx, t):
    t0 = LE(74) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: IMF, World Bank, Reserve Bank, Union Budget, Japan Finance Ministry. Sources in the description.", W / 2, 940, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
    text(ctx, "For learning only, not financial advice.", W / 2, 980, A_(MUTED, P(lt, 0.7, 1.3)), align="center")
ev(LE(74) + 0.8, "chime", 0.5)
