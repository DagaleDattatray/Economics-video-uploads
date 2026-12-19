import math, cairo
from common import *
from fx import *
from objects import *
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

# =========================================================== A  hook (0-3)
def scene_hook(ctx, t):
    t1, t2, t3 = L(1), L(2), L(3)
    keys = [(0, 1.0, W / 2, H / 2), (t1 - 0.1, 1.07, W / 2, H / 2 - 20, eio)] + punch(t2 + 0.1, None, 1.14, W / 2 + 120, H / 2 - 10, base=(1.07, W / 2, H / 2 - 20))
    if t < t3 - 0.3:
        ctx.save(); cam(ctx, t, keys)
        out1 = P(t, wt(1, "United") - 0.1, wt(1, "United") + 0.5, eio)
        ctx.save(); ctx.translate(-out1 * 300, -out1 * 60); s = mix(1, 0.62, out1)
        ctx.translate(W / 2, 470); SC(ctx, s, s); ctx.translate(-W / 2, -470)
        chip(ctx, "WHAT MANY PEOPLE THINK", W / 2, 300, P(t, 0.1, 0.5) * (1 - out1), col=SLATE, tcol=MUTED)
        kwords(ctx, "A tariff is a tax", W / 2, 470, t, wt(0, "tariff") - 0.15, 104, WHITE, weight="Black")
        x0, tot = kwords(ctx, "a foreign country pays", W / 2, 600, t, wt(0, "foreign") - 0.1, 104, AMBER2, weight="Black")
        strike(ctx, x0 - 10, x0 + tot + 10, 568, P(t, wt(1, "different") - 0.05, wt(1, "different") + 0.35, eo3), CORAL, 14)
        ctx.restore()
        dp = P(t, wt(1, "United"), wt(1, "United") + 0.7, eo5)
        doc_card(ctx, 1180, 220, dp, ["Economic impact of", "tariffs on US", "industries"], "US trade commission, 2023", 7)
        if dp > 0:
            flag_circle(ctx, "us", 1660, 250, 44, dp)
            chip(ctx, "TARIFFS FROM 2018", 1440, 900, P(t, wt(1, "twenty"), wt(1, "twenty") + 0.4), size=26)
        stamp(ctx, "IMPORTERS PAID", 1440, 600, t, wt(2, "importers"), size=60, col=CORAL, sub="NEARLY THE FULL COST")
        ctx.restore()
    tp = P(t, t3 - 0.3, t3 + 0.2, eio)
    if tp > 0:
        ctx.save(); ctx.set_source_rgba(0.02, 0.04, 0.09, 0.92 * tp); ctx.paint(); ctx.restore()
        ctx.save(); cam(ctx, t, [(t3 - 0.3, 1.12, W / 2, H / 2), (LE(3) + 1, 1.0, W / 2, H / 2, eo3)])
        lt = t - t3
        # container drops in behind title
        dy = mix(-500, 0, P(lt, 0.0, 0.45, lambda x: 1 - (1 - x) ** 4))
        glow(ctx, W / 2, 560, 520, AMBER, 0.12 * tp)
        container(ctx, W / 2 - 330, 640 + dy, 660, 150, CCOLS[0], 0.95 * tp)
        font(ctx, 54, "Black"); text(ctx, "TARIFF", W / 2, 740 + dy, (1, 1, 1, 0.9 * tp), align="center", spacing=18)
        kwords(ctx, "Who really pays", W / 2, 420, t, t3 + 0.05, 118, WHITE, weight="Black", stagger=0.08)
        kwords(ctx, "for a tariff?", W / 2, 560, t, wt(3, "for") - 0.05, 118, AMBER2, weight="Black", stagger=0.08)
        ctx.restore()
ev(wt(0, "tariff") - 0.2, "swish", 0.5); ev(wt(0, "foreign") - 0.1, "swish", 0.6)
ev(wt(1, "different"), "scratch", 0.7); ev(wt(1, "United"), "slide", 0.7)
boom_at(wt(2, "importers"), 1.0, 0.9); ev(wt(2, "importers"), "stamp", 0.9)
ev(L(3) - 0.9, "riser", 0.6); boom_at(L(3) + 0.38, 0.8, 1.0)

# =========================================================== B  port (4-6)
def scene_port(ctx, t):
    t4, t5, t6 = L(4), L(5), L(6)
    keys = [(t4 - 0.6, 1.18, 760, 560), (t5 - 0.2, 1.0, W / 2, H / 2), (t5 + 0.6, 1.22, 1050, 560, eo5),
            (t6 - 0.1, 1.22, 1050, 560), (t6 + 0.9, 1.08, 1300, 600, eio)]
    ctx.save(); cam(ctx, t, keys)
    sea = 760
    water(ctx, sea, t)
    ctx.set_source_rgba(*hexc("1A2744")[:3], 1); ctx.rectangle(1100, sea - 10, 1400, 420); ctx.fill()
    ctx.set_source_rgba(*hexc("3D5A88")[:3], 1); ctx.rectangle(1100, sea - 14, 1400, 8); ctx.fill()
    sx = mix(-900, 260, P(t, t4 - 0.6, t4 + 2.4, eo3)); bob = 4 * math.sin(t * 1.6)
    lift = P(t, t5 + 0.2, t5 + 2.0, eio)
    stack = [(i, j) for i in range(8) for j in range(3) if not (i == 7 and j == 2)]
    ship(ctx, sx, sea + bob, 1.05, 1.0, stack)
    # crane moves the top container from ship (i=7,j=2) to dock
    cx0 = sx + (40 + 7 * 64 + 30) * 1.05; cy0 = sea + bob - (60 + 3 * 34) * 1.05
    tx = mix(cx0, 1320, eio(clamp(lift * 1.4 - 0.2)))
    up = math.sin(math.pi * clamp(lift)) * 160
    ty = mix(cy0, sea - 46, clamp(lift * 1.2 - 0.1)) - up
    craneh = 420
    crane(ctx, 1380, sea - 10, craneh, tx, max(10, ty - (sea - 10 - craneh) - 24))
    container(ctx, tx - 33, ty, 66, 36, CCOLS[(7 * 3 + 2 * 5) % 6], 1.0)
    # importer + money flow to government
    ip = P(t, t6, t6 + 0.5, eback)
    if ip > 0:
        ctx.save(); ctx.translate(1520, sea - 20); SC(ctx, clamp(ip, 0, 1.1), clamp(ip, 0, 1.1))
        person(ctx, 0, 0, 60, WHITE); ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "IMPORTER", 1520, sea + 40, A_(AMBER2, clamp(ip)), align="center", spacing=3)
        gp = P(t, wt(6, "government") - 0.4, wt(6, "government"), eback)
        ctx.save(); ctx.translate(1840, sea - 10); SC(ctx, clamp(gp, 0, 1.1), clamp(gp, 0, 1.1)); govt(ctx, 0, 0, 0.9, 1); ctx.restore()
        font(ctx, 24, "Bold"); text(ctx, "ITS OWN GOVERNMENT", 1840, sea + 40, A_(WHITE, clamp(gp)), align="center", spacing=2)
        fp = P(t, wt(6, "government") - 0.2, wt(6, "government") + 1.6)
        for k in range(4):
            q = clamp(fp * 1.6 - k * 0.2)
            if 0 < q < 1:
                xx = mix(1560, 1790, q); yy = sea - 120 - 90 * math.sin(math.pi * q)
                ctx.set_source_rgba(*AMBER[:3], 1); ctx.arc(xx, yy, 18, 0, 6.283); ctx.fill()
                font(ctx, 20, "Black"); rtext(ctx, "₹", xx, yy + 7, INK, align="center")
    ctx.restore()
    # overlays (screen space)
    kwords(ctx, "A tariff is a tax on imported goods", W / 2, 190, t, t4 + 0.05, 66, WHITE, hi={5, 6}, alpha=1 - P(t, t5 - 0.2, t5 + 0.2))
    callout(ctx, t, wt(5, "collected"), 1000, 420, 620, 260, "Collected when goods arrive", t1=t6 + 0.2)
    lower_third(ctx, t, t6 + 0.1, LE(6) + 0.6, "Paid by the importer", "the business bringing the goods in")
ev(L(4) - 0.4, "horn", 0.45); ev(L(5) + 0.3, "crane", 0.6); ev(L(5) + 1.9, "clank", 0.7)
ev(wt(5, "collected"), "pop", 0.5); ev(L(6), "pop", 0.5); ev(wt(6, "government"), "coins", 0.6)

# =========================================================== C  parcel (7-8)
def scene_parcel(ctx, t):
    t7, t8 = L(7), L(8)
    keys = [(t7 - 0.2, 1.0, W / 2, H / 2), (wt(7, "customs") - 0.1, 1.0, W / 2, H / 2), (wt(7, "customs") + 0.35, 1.1, 1000, 560, eo5),
            (t8 - 0.1, 1.1, 1000, 560), (t8 + 0.6, 1.0, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    # seller abroad (left) as small globe
    globe(ctx, 300, 520, 150, mix(30, -10, lin(t, t7, t8 + 3)), 20, {}, alpha=P(t, t7 - 0.2, t7 + 0.3))
    font(ctx, 26, "Bold"); text(ctx, "SHOP ABROAD", 300, 730, A_(MUTED, P(t, t7, t7 + 0.4)), align="center", spacing=3)
    door(ctx, 1450, 780, 1.0, open_=P(t, t8 + 0.3, t8 + 1.0), a=P(t, t7, t7 + 0.4))
    ctx.set_source_rgba(1, 1, 1, 0.08); ctx.rectangle(0, 780, W, 4); ctx.fill()
    fp = P(t, t7 + 0.1, wt(7, "customs") - 0.1, eio)
    px = mix(300, 1200, fp); py = mix(420, 700, fp) - 260 * math.sin(math.pi * fp)
    if fp > 0:
        if fp < 1:
            for k in range(1, 6):
                q = max(0, fp - k * 0.03); qx = mix(300, 1200, q); qy = mix(420, 700, q) - 260 * math.sin(math.pi * q)
                ctx.set_source_rgba(*AMBER[:3], 0.12 * (6 - k) / 6); ctx.arc(qx, qy, 30 - 3 * k, 0, 6.283); ctx.fill()
        parcel(ctx, px, py, 0.9, 1.0, rot=(1 - fp) * -0.6)
    stamp(ctx, "CUSTOMS CHARGE", 1200, 590, t, wt(7, "customs"), size=36, col=CORAL, rot=-0.12)
    sp = P(t, t8, t8 + 0.4)
    if sp > 0:
        panel(ctx, 120, 820, 520, 130, sp, accent=CORAL)
        font(ctx, 30, "Bold"); text(ctx, "Seller pays the charge", 170, 897, A_(WHITE, sp)); cross_mark(ctx, 590, 885, 60, P(t, wt(8, "not"), wt(8, "not") + 0.4))
        rp = P(t, wt(8, "person"), wt(8, "person") + 0.4)
        panel(ctx, 1260, 820, 560, 130, rp, accent=GREEN)
        font(ctx, 30, "Bold"); text(ctx, "Receiver pays the charge", 1310, 897, A_(WHITE, rp)); tick_mark(ctx, 1770, 885, 60, P(t, wt(8, "does", 1), wt(8, "does", 1) + 0.4))
    ctx.restore()
ev(L(7) + 0.1, "whooshup", 0.5); ev(wt(7, "customs"), "stamp", 0.8); SHAKE.append((wt(7, "customs"), 0.5))
ev(wt(8, "not"), "error", 0.4); ev(wt(8, "does", 1), "ding", 0.45); ev(L(8) + 0.3, "doorbell", 0.35)

# =========================================================== D  cycle shop (9-12)
def scene_cycle(ctx, t):
    t9, t10, t11, t12 = L(9), L(10), L(11), L(12)
    keys = [(t9 - 0.2, 1.06, W / 2, H / 2), (t10, 1.0, W / 2, H / 2), (t11 - 0.1, 1.0, W / 2, H / 2), (t11 + 0.4, 1.08, 1000, 500, eo5),
            (t12 - 0.1, 1.08, 1000, 500), (t12 + 0.35, 1.15, 1050, 500, eo5), (LE(12) + 0.4, 1.1, 1000, 520)]
    ctx.save(); cam(ctx, t, keys)
    hp = P(t, t9, t9 + 0.4)
    chip(ctx, "MADE-UP NUMBERS", W / 2, 140, hp * (1 - P(t, t10, t10 + 0.3)), col=AMBER)
    kwords(ctx, "A simple example", W / 2, 520, t, t9 + 0.05, 96, WHITE, weight="Black", alpha=1 - P(t, t10 - 0.2, t10 + 0.1))
    bp = P(t, t10, t10 + 1.6, eo3)
    if bp > 0:
        bicycle(ctx, 640, 500, 1.35, bp, 1.0, spin=t * 2)
        font(ctx, 30, "Bold"); text(ctx, "IMPORTED BICYCLE", 640, 760, A_(MUTED, P(t, t10 + 1.0, t10 + 1.5)), align="center", spacing=4)
    tp = P(t, wt(10, "ten") - 0.2, wt(10, "ten") + 0.3, eback)
    if tp > 0:
        ctx.save(); ctx.translate(1060, 360); s = clamp(tp, 0, 1.1); SC(ctx, s, s)
        price_tag(ctx, 0, 0, 610, 200, 1.0, AMBER, rot=-0.04)
        v = 10000 + 2000 * P(t, wt(12, "two") - 0.05, wt(12, "two") + 0.9, eo3)
        font(ctx, 98, "Black"); rtext(ctx, "₹" + inr(v), 40, 136, INK)
        ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "COST PER BICYCLE", 1080, 610, A_(MUTED, clamp(tp)), spacing=4)
    stamp(ctx, "+20% TARIFF", 1420, 250, t, wt(11, "twenty") - 0.05, size=52, col=CORAL, rot=0.1)
    pp = P(t, wt(12, "two"), wt(12, "two") + 0.4, eback)
    if pp > 0:
        ctx.save(); ctx.translate(1330, 700); s = clamp(pp, 0, 1.1); SC(ctx, s, s)
        chip(ctx, "+₹2,000 before a single sale", 0, 0, 1, col=CORAL, size=34, tcol=WHITE, fill=0.3); ctx.restore()
    ctx.restore()
    lower_third(ctx, t, t10 + 0.3, L(11) + 0.3, "A cycle shop in Pune", "example, made-up numbers")
    example_tag(ctx, hp)
ev(L(10), "draw", 0.5); ev(wt(10, "ten") - 0.2, "pop", 0.55); ev(wt(11, "twenty") - 0.05, "stamp", 0.8); SHAKE.append((wt(11, "twenty"), 0.4))
ev(wt(12, "two"), "roll", 0.6); ev(wt(12, "two") + 0.95, "ding", 0.4)

# =========================================================== E  three choices (13-19)
PADS = [(420, "CUSTOMER", "person", BLUE), (960, "SHOP", "business", TEAL), (1500, "FOREIGN MAKER", "factory", CORAL)]
def pad_icon(ctx, kind, x, y, s, col, a):
    if kind == "person": person(ctx, x, y + s * 0.55, s * 0.55, col, a)
    else:
        from icons import icon
        icon(ctx, kind, x, y, s, col, a)

def scene_choices(ctx, t):
    t13, t14, t15, t16, t17, t18, t19 = [L(i) for i in range(13, 20)]
    keys = [(t13 - 0.2, 1.0, W / 2, H / 2), (t15 - 0.1, 1.0, W / 2, H / 2), (t15 + 0.4, 1.16, 420, 600, eo5), (t16 - 0.2, 1.16, 420, 600),
            (t16 + 0.35, 1.16, 960, 600, eo5), (t17 - 0.2, 1.16, 960, 600), (t17 + 0.35, 1.16, 1500, 600, eo5), (t18 - 0.2, 1.16, 1500, 600),
            (t18 + 0.5, 1.0, W / 2, H / 2), (t19, 1.0, W / 2, H / 2), (LE(19) + 0.5, 1.06, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    dim19 = 1 - 0.75 * P(t, t19, t19 + 0.4)
    # falling block
    fall = P(t, t13 - 0.1, t13 + 0.9, lambda x: 1 - abs(math.cos(x * math.pi * 1.5)) * (1 - x) if x < 1 else 1)
    split = P(t, t18 + 0.1, t18 + 1.0, eio)
    by = mix(-200, 330, fall)
    if split <= 0:
        ctx.save(); ctx.translate(W / 2, by)
        glow(ctx, 0, 0, 200, AMBER, 0.35)
        ctx.set_source_rgba(*AMBER[:3], 1); rrect(ctx, -170, -70, 340, 140, 24); ctx.fill()
        font(ctx, 72, "Black"); rtext(ctx, "₹2,000", 0, 26, INK, align="center"); ctx.restore()
    else:
        for k, (px, _, _, col) in enumerate(PADS):
            x = mix(W / 2 + (k - 1) * 120, px, split); y = mix(330, 530, split) - 140 * math.sin(math.pi * split)
            ctx.set_source_rgba(*AMBER[:3], dim19); rrect(ctx, x - 70, y - 50, 140, 100, 18); ctx.fill()
            font(ctx, 40, "Black"); rtext(ctx, "₹", x, y + 14, A_(INK, dim19), align="center")
    font(ctx, 30, "Bold"); text(ctx, "HAS TO LAND SOMEWHERE", W / 2, 190, A_(MUTED, P(t, wt(13, "land"), wt(13, "land") + 0.4) * (1 - P(t, t14, t14 + 0.3))), align="center", spacing=4)
    picks = [t15, t16, t17]
    for k, (px, lab, ic, col) in enumerate(PADS):
        p = P(t, t14 + 0.1 + 0.12 * k, t14 + 0.6 + 0.12 * k, eback)
        if p <= 0: continue
        on = P(t, picks[k], picks[k] + 0.3)
        a = clamp(p) * dim19
        ctx.save(); ctx.translate(px, 720); s = clamp(p, 0, 1.1) * (1 + 0.06 * on); SC(ctx, s, s)
        panel(ctx, -230, -150, 460, 300, a, accent=col if on > 0 else None)
        glow(ctx, 0, -40, 120, col, 0.3 * on * a)
        pad_icon(ctx, ic, 0, -40, 120, mixc(MUTED, col, on), a)
        font(ctx, 30, "ExtraBold"); text(ctx, lab, 0, 80, A_(WHITE, a), align="center", spacing=2)
        ctx.restore()
        if on > 0:
            sub = ["raise the price", "earn less", "ask for a discount"][k]
            chip(ctx, sub, px, 930, on * dim19, col=col, size=26, tcol=WHITE)
    ctx.restore()
    sp = P(t, wt(18, "shared"), wt(18, "shared") + 0.4)
    kwords(ctx, "Usually shared by all three", W / 2, 180, t, wt(18, "shared") - 0.2, 58, WHITE, alpha=1 - P(t, t19 - 0.2, t19))
    if t >= t19 - 0.1:
        kwords(ctx, "How it is shared depends on one thing", W / 2, 400, t, t19, 54, MUTED, weight="Bold")
        bp = P(t, wt(19, "who") - 0.05, wt(19, "who") + 0.35, eback)
        if bp > 0:
            ctx.save(); ctx.translate(W / 2, 560); SC(ctx, clamp(bp, 0, 1.1), clamp(bp, 0, 1.1))
            glow(ctx, 0, -30, 420, AMBER, 0.2)
            ctx.set_source_rgba(*AMBER[:3], 0.97); rrect(ctx, -500, -95, 1000, 160, 80); ctx.fill()
            font(ctx, 100, "Black"); text(ctx, "Who has a choice?", 0, 18, INK, align="center"); ctx.restore()
ev(L(13) - 0.1, "fall", 0.6); boom_at(L(13) + 0.35, 0.5, 0.6)
for i in (14,): ev(L(i) + 0.1, "pop", 0.4); ev(L(i) + 0.22, "pop", 0.4); ev(L(i) + 0.34, "pop", 0.4)
for i in (15, 16, 17): ev(L(i) - 0.05, "swish", 0.45); ev(L(i) + 0.3, "ding", 0.3)
ev(L(18) + 0.1, "split", 0.6); ev(wt(19, "who") - 0.05, "hit", 0.8); SHAKE.append((wt(19, "who"), 0.4))

# =========================================================== F  palanquin (20-25)
def scene_palanquin(ctx, t):
    t20, t21, t22, t23, t24, t25 = [L(i) for i in range(20, 26)]
    keys = [(t20 - 0.3, 1.2, W / 2, 620), (t21, 1.0, W / 2, H / 2), (t23, 1.0, W / 2, H / 2), (t24 - 0.1, 1.0, W / 2, H / 2),
            (t24 + 0.4, 1.08, 760, 560, eo5), (t25 - 0.1, 1.08, 760, 560), (t25 + 0.4, 1.08, 1160, 560, eo5), (LE(25) + 0.5, 1.0, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    ground = 900
    ctx.set_source_rgba(1, 1, 1, 0.07); ctx.rectangle(-300, ground, W + 600, 3); ctx.fill()
    for k in range(14):   # passing ground marks for walking feel
        xx = (k * 170 - t * 60) % (W + 400) - 200
        ctx.set_source_rgba(1, 1, 1, 0.05); rrect(ctx, xx, ground + 22, 60, 5, 2.5); ctx.fill()
    step = P(t, wt(21, "steps") - 0.1, wt(21, "steps") + 0.9, eio)
    relabel = P(t, t22, t22 + 0.5)
    # share of weight: 4 bearers, then 3 after step-away; later customer and maker lighten
    sh = [0.25, 0.25, 0.25, 0.25]
    if step > 0: sh = [mix(0.25, 1 / 3, step)] * 3 + [mix(0.25, 0, step)]
    c_esc = P(t, wt(24, "easily"), wt(24, "easily") + 0.8); m_esc = P(t, wt(25, "many"), wt(25, "many") + 0.8)
    if c_esc > 0 or m_esc > 0:
        cs = mix(1 / 3, 0.18, c_esc); ms = mix(1 / 3, 0.12, m_esc); ss = 1 - cs - ms
        sh = [cs, ss, ms, 0]
    xs = [560, 800, 1120, 1360]
    poles = []
    for k in range(4):
        x = xs[k]; a = 1.0
        if k == 3: x += 400 * step; a = 1 - step
        bend = clamp((sh[k] - 0.2) * 4.0)
        col = WHITE if relabel <= 0 or k == 3 else mixc(WHITE, [BLUE, TEAL, CORAL][k], relabel)
        if a > 0.01:
            px, py = bearer(ctx, x, ground, 1.2, bend, t * 5.5 + k * 1.3, col, a)
            poles.append(py)
    py = min(poles) if poles else 600
    bob = 4 * math.sin(t * 11)
    palanquin(ctx, (xs[0] + xs[2]) / 2 + 20, py + bob + 6, 0.9, 1.0)
    for k in range(3 if step > 0.5 else 4):
        a = P(t, t20 + 0.4, t20 + 0.9) * (1 if k < 3 else 1 - step)
        meter(ctx, xs[k] - 80, 300, 160, sh[k] * 2.2, a, col=AMBER if relabel <= 0 or k == 3 else [BLUE, TEAL, CORAL][k],
              label=f"{round(sh[k] * 100)}% of the weight" if a > 0 else None)
    if relabel > 0:
        for k, lab in enumerate(["CUSTOMER", "SHOP", "FOREIGN MAKER"]):
            font(ctx, 26, "ExtraBold"); text(ctx, lab, xs[k], ground + 60, A_([BLUE, TEAL, CORAL][k], relabel), align="center", spacing=2)
    if c_esc > 0:   # customer options
        for j, (dx, dy) in enumerate(((-190, -150), (-210, 10))):
            arrow(ctx, xs[0] - 40, 560, xs[0] + dx + 60, 560 + dy, P(t, wt(24, "else") - 0.3 + 0.1 * j, wt(24, "else") + 0.2 + 0.1 * j), A_(BLUE, 0.9), lw=5, curve=0.2)
            chip(ctx, "other choice", xs[0] + dx - 20, 560 + dy, P(t, wt(24, "else") + 0.1 * j, wt(24, "else") + 0.3 + 0.1 * j), col=BLUE, size=20, tcol=WHITE)
    if m_esc > 0:
        gp = P(t, wt(25, "buyers") - 0.2, wt(25, "buyers") + 0.4, eback)
        if gp > 0:
            ctx.save(); ctx.translate(1560, 450); SC(ctx, clamp(gp, 0, 1.1), clamp(gp, 0, 1.1))
            globe(ctx, 0, 0, 110, t * 25, 15, {}, 1.0)
            for j in range(6):
                ang = j * 1.05 + t * 0.5
                pin(ctx, 80 * math.cos(ang), 50 * math.sin(ang * 1.3), 1.0)
            ctx.restore()
            font(ctx, 24, "Bold"); text(ctx, "MANY OTHER BUYERS", 1560, 610, A_(CORAL, clamp(gp)), align="center", spacing=3)
    ctx.restore()
    if t >= t22 - 0.1:
        a = 1 - P(t, t23 - 0.3, t23)
        kwords(ctx, "A tariff works the same way", W / 2, 170, t, t22, 64, WHITE, alpha=a, hi={1})
    if t >= t23 - 0.1:
        a = 1 - P(t, t24 - 0.3, t24)
        x0, _ = kwords(ctx, "Most choices: escapes the cost", W / 2, 140, t, t23, 52, GREEN, alpha=a, hi={0, 1}, hicol=WHITE)
        kwords(ctx, "Fewest choices: carries it", W / 2, 215, t, wt(23, "fewest") - 0.1, 52, CORAL, alpha=a, hi={0, 1}, hicol=WHITE)
    lower_third(ctx, t, t20 + 0.3, t21 + 0.2, "Picture a palanquin", "four bearers share the weight")
ev(L(20), "swish", 0.4); ev(wt(21, "steps"), "slide", 0.6); ev(wt(21, "steps") + 0.6, "creak", 0.5)
ev(L(22), "pop", 0.45); ev(L(23), "ding", 0.35); ev(wt(23, "fewest"), "thud", 0.6)
ev(wt(24, "else"), "swish", 0.45); ev(wt(25, "buyers") - 0.2, "pop", 0.5)

# =========================================================== G  evidence (26-31)
def scene_evidence(ctx, t):
    t26, t27, t28, t29, t30, t31 = [L(i) for i in range(26, 32)]
    if t < t27 - 0.05:   # quick title shot
        ctx.save(); cam(ctx, t, [(t26 - 0.5, 1.25, W / 2, H / 2), (t27, 1.0, W / 2, H / 2, eo3)])
        kwords(ctx, "So what happens", W / 2, 480, t, t26 - 0.1, 110, WHITE, weight="Black")
        kwords(ctx, "in real life?", W / 2, 620, t, wt(26, "real") - 0.15, 110, AMBER2, weight="Black")
        ctx.restore(); return
    keys = [(t27, 1.08, 700, 540), (t28 - 0.3, 1.0, W / 2, H / 2), (t28 + 0.2, 1.0, W / 2, H / 2), (wt(28, "every") + 0.3, 1.14, 1250, 520, eo5),
            (t29, 1.14, 1250, 520), (t29 + 0.5, 1.0, W / 2, H / 2), (t31, 1.0, W / 2, H / 2), (LE(31) + 0.5, 1.05, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    dp = P(t, t27, t27 + 0.6, eo5); dout = P(t, t28 - 0.3, t28 + 0.2, eio)
    ctx.save(); ctx.translate(-dout * 500, 0); s = mix(1, 0.7, dout); ctx.translate(380, 540); SC(ctx, s, s); ctx.translate(-380, -540)
    doc_card(ctx, 120, 220, dp * (1 - dout), ["Economic impact of", "Section 232 and 301", "tariffs on US industries"], "Publication 5405, March 2023", 7)
    for k, (lab, tk) in enumerate([("Steel", "steel"), ("Aluminium", "aluminium"), ("Chinese goods", "chinese")]):
        chip(ctx, lab, 900 + k * 260, 520, P(t, wt(27, tk), wt(27, tk) + 0.3) * (1 - dout), col=AMBER, size=30, tcol=WHITE)
    chip(ctx, "2018 to 2021", 1160, 640, P(t, wt(27, "twenty", 2), wt(27, "twenty", 2) + 0.3) * (1 - dout), col=SLATE, size=26, tcol=WHITE)
    ctx.restore()
    # chart: tariff vs price
    cp = P(t, t28 - 0.1, t28 + 0.5, eo5) * (1 - 0.9 * P(t, t29, t29 + 0.5))
    if cp > 0:
        X0, Y0, S = 820, 880, 640
        ctx.set_source_rgba(1, 1, 1, 0.25 * cp); ctx.set_line_width(3)
        ctx.move_to(X0, Y0 - S * cp); ctx.line_to(X0, Y0); ctx.line_to(X0 + S * cp, Y0); ctx.stroke()
        font(ctx, 24, "Bold"); text(ctx, "TARIFF ADDED", X0 + S, Y0 + 44, A_(MUTED, cp), align="right", spacing=3)
        ctx.save(); ctx.translate(X0 - 70, Y0 - S); ctx.rotate(-math.pi / 2); text(ctx, "IMPORT PRICE RISE", 0, 0, A_(MUTED, cp), align="right", spacing=3); ctx.restore()
        for k in range(1, 5):
            ctx.set_source_rgba(1, 1, 1, 0.06 * cp); ctx.move_to(X0, Y0 - k * S / 4); ctx.line_to(X0 + S, Y0 - k * S / 4); ctx.stroke()
            font(ctx, 22, "Medium"); text(ctx, f"{k * 5}%", X0 + k * S / 4, Y0 + 30, A_(MUTED, cp), align="center"); text(ctx, f"{k * 5}%", X0 - 14, Y0 - k * S / 4 + 8, A_(MUTED, cp), align="right")
        lp = P(t, wt(28, "one") - 0.1, wt(28, "every") + 0.5, eio)
        ctx.set_source_rgba(*AMBER[:3], cp); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(X0, Y0); ctx.line_to(X0 + S * 0.95 * lp, Y0 - S * 0.95 * lp); ctx.stroke()
        if lp > 0:
            glow(ctx, X0 + S * 0.95 * lp, Y0 - S * 0.95 * lp, 50, AMBER, 0.6 * cp)
        callout(ctx, t, wt(28, "every") + 0.1, X0 + S * 0.5, Y0 - S * 0.5, X0 + S * 0.62, Y0 - S * 0.18, "1% tariff, about 1% higher price", size=26, t1=t29 + 0.3)
    # split bar: who paid
    bp = P(t, t29, t29 + 0.5, eo5)
    if bp > 0:
        x, y, w, h = 220, 230, 1480, 110
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.8 * bp); rrect(ctx, x - 40, y - 90, w + 80, h + 210, 24); ctx.fill()
        font(ctx, 28, "Bold"); text(ctx, "WHO PAID THE TARIFF, 2018 TO 2021", x, y - 30, A_(MUTED, bp), spacing=3)
        ctx.set_source_rgba(1, 1, 1, 0.08 * bp); rrect(ctx, x, y, w, h, 18); ctx.fill()
        fill = P(t, t30 - 0.1, t30 + 1.0, eo3)
        ctx.set_source_rgba(*AMBER[:3], bp); rrect(ctx, x, y, max(36, w * 0.97 * fill), h, 18); ctx.fill()
        font(ctx, 40, "Black")
        if fill > 0.3: text(ctx, "US IMPORTERS: NEARLY ALL", x + 30, y + 70, A_(INK, clamp(fill * 2 - 0.6)))
        font(ctx, 26, "Bold"); text(ctx, "Foreign sellers: little to none", x + w, y + h + 50, A_(CORAL, P(t, wt(29, "foreign"), wt(29, "foreign") + 0.4)), align="right")
    ctx.restore()
    if t >= t31 - 0.1:
        a = P(t, t31 - 0.1, t31 + 0.3)
        ctx.save(); ctx.set_source_rgba(0.02, 0.04, 0.09, 0.9 * a); ctx.paint(); ctx.restore()
        kwords(ctx, "In effect, a tax on", W / 2, 560, t, t31, 76, WHITE, weight="ExtraBold")
        kwords(ctx, "American buyers", W / 2, 670, t, wt(31, "american") - 0.1, 96, AMBER2, weight="Black")
    lower_third(ctx, t, t27 + 0.4, t28 + 0.1, "US International Trade Commission", "government agency, study published 2023")
    src_tag(ctx, "Source: USITC, Publication 5405 (2023)", P(t, t28, t28 + 0.5) * (1 - P(t, t31 - 0.3, t31)))
ev(L(26) - 0.3, "hit", 0.6); ev(L(27), "paper", 0.6)
for w_ in ("steel", "aluminium", "chinese"): ev(wt(27, w_), "pop", 0.4)
ev(L(28) - 0.1, "swish", 0.4); ev(wt(28, "one") - 0.1, "rise", 0.5); ev(wt(28, "every") + 0.1, "ding", 0.4)
ev(L(29), "slide", 0.5); ev(L(30) - 0.1, "fill", 0.6); boom_at(L(31) + 0.1, 0.5, 0.6)

# =========================================================== H  steel (32-35)
def scene_steel(ctx, t):
    t32, t33, t34, t35 = [L(i) for i in range(32, 36)]
    keys = [(t32 - 0.3, 1.1, W / 2, H / 2), (t33, 1.0, W / 2, H / 2), (t34, 1.0, W / 2, H / 2), (t34 + 0.4, 0.86, 960, 640, eo5),
            (t35 - 0.2, 0.86, 960, 640), (t35 + 0.5, 1.0, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    if t < t33 - 0.1:
        kwords(ctx, "The cost did not stop", W / 2, 470, t, t32 - 0.05, 96, WHITE, weight="Black")
        kwords(ctx, "at imports", W / 2, 590, t, wt(32, "imports") - 0.2, 96, AMBER2, weight="Black")
        ctx.restore(); return
    for k, (cx, lab, col, tk) in enumerate([(560, "IMPORTED STEEL", CORAL, "foreign"), (1360, "STEEL MADE AT HOME", BLUE, "home")]):
        p = P(t, wt(33, tk) - 0.2 if k == 0 else wt(33, tk) - 0.1, (wt(33, tk) + 0.4) if k == 0 else wt(33, tk) + 0.5, eo5)
        if p <= 0: continue
        for j in range(5):
            q = P(t, wt(33, tk) - 0.2 + 0.06 * j, wt(33, tk) + 0.2 + 0.06 * j, lambda x: 1 - (1 - x) ** 3)
            ibeam(ctx, cx - 220, mix(-200, 640 - j * 56, q), 440, clamp(q * 2))
        font(ctx, 28, "ExtraBold"); text(ctx, lab, cx, 780, A_(WHITE, p), align="center", spacing=3)
        tp = P(t, wt(33, "more") + (0 if k == 0 else 0.25), wt(33, "more") + 0.5 + (0 if k == 0 else 0.25), eback)
        if tp > 0:
            ctx.save(); ctx.translate(cx + 90, 300); s = clamp(tp, 0, 1.1); SC(ctx, s, s)
            price_tag(ctx, -120, -50, 260, 100, 1, col, rot=-0.06)
            font(ctx, 58, "Black"); text(ctx, "↑", -60, 22, INK, align="center"); ctx.restore()
    for k, (lab, v, tk, x) in enumerate([("Steel prices", 2.4, "two", 560), ("Aluminium prices", 1.6, "one", 1360)]):
        cp = P(t, wt(34, tk) - 0.1, wt(34, tk) + 0.8, eo3)
        if cp <= 0: continue
        panel(ctx, x - 260, 860, 520, 130, clamp(cp * 3), accent=AMBER)
        font(ctx, 26, "Bold"); text(ctx, lab.upper(), x - 210, 908, A_(MUTED, clamp(cp * 3)), spacing=3)
        font(ctx, 54, "Black"); text(ctx, f"+{v * cp:.1f}%", x - 210, 968, A_(AMBER2, clamp(cp * 3)))
    gp = P(t, t35, t35 + 0.4, eo5)
    if gp > 0:
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.94 * gp); ctx.paint()
        X, Y = 640, 800
        hb = 380 * P(t, wt(35, "rose") - 0.1, wt(35, "rose") + 0.9, eo3)
        ctx.set_source_rgba(*SLATE[:3], gp); rrect(ctx, X, Y - 300, 220, 300, 10); ctx.fill()
        ctx.set_source_rgba(*GREEN[:3], gp); rrect(ctx, X + 300, Y - 300 - hb * 0.06, 220, 300 + hb * 0.06, 10); ctx.fill()
        font(ctx, 24, "Bold"); text(ctx, "BEFORE", X + 110, Y + 40, A_(MUTED, gp), align="center", spacing=3); text(ctx, "WITH TARIFF", X + 410, Y + 40, A_(MUTED, gp), align="center", spacing=3)
        font(ctx, 30, "ExtraBold"); text(ctx, "US STEEL PRODUCTION", X + 260, 340, A_(WHITE, gp), align="center", spacing=3)
        np_ = P(t, wt(35, "one"), wt(35, "one") + 0.7, eo3)
        bignum(ctx, f"+{1.9 * np_:.1f}%", 1400, 560, 120, GREEN, np_)
        mp = P(t, wt(35, "worth"), wt(35, "worth") + 0.5, eback)
        chip(ctx, "about $1.3 billion in 2021", 1400, 680, clamp(mp), col=GREEN, size=32, tcol=WHITE)
        chip(ctx, "STEEL MAKERS GAINED", 1400, 420, P(t, t35, t35 + 0.4), col=GREEN, size=26, tcol=WHITE)
    ctx.restore()
    src_tag(ctx, "Source: USITC, Publication 5405 (2023)", P(t, t34, t34 + 0.5))
ev(L(32) - 0.1, "hit", 0.6); ev(wt(33, "foreign") - 0.2, "clank", 0.6); ev(wt(33, "home") - 0.1, "clank", 0.6)
ev(wt(33, "more"), "pop", 0.5); ev(wt(34, "two") - 0.1, "roll", 0.5); ev(wt(34, "one") - 0.1, "roll", 0.5)
ev(L(35), "swish", 0.5); ev(wt(35, "rose") - 0.1, "rise", 0.5); ev(wt(35, "worth"), "ding", 0.4)

# =========================================================== I  downstream (36-39)
def scene_users(ctx, t):
    t36, t37, t38, t39 = [L(i) for i in range(36, 40)]
    keys = [(t36 - 0.2, 1.04, W / 2, H / 2), (t37, 1.0, W / 2, H / 2), (t38 - 0.2, 1.0, W / 2, H / 2), (t38 + 0.4, 1.0, W / 2, H / 2),
            (t39, 1.0, W / 2, H / 2), (t39 + 0.4, 1.06, 860, 600, eo5)]
    ctx.save(); cam(ctx, t, keys)
    from icons import icon
    gout = P(t, t38 - 0.3, t38 + 0.2, eio)
    if gout < 1:
        ctx.save(); ctx.translate(0, -gout * 80)
        a0 = 1 - gout
        for k in range(3):
            p = P(t, t36 + 0.1 * k, t36 + 0.4 + 0.1 * k, eback)
            if p > 0:
                ctx.save(); ctx.translate(260, 380 + k * 170); SC(ctx, clamp(p, 0, 1.1), clamp(p, 0, 1.1)); icon(ctx, "factory", 0, 0, 120, AMBER, a0); ctx.restore()
        font(ctx, 26, "ExtraBold"); text(ctx, "MAKE STEEL", 260, 300, A_(AMBER2, a0 * P(t, t36, t36 + 0.4)), align="center", spacing=3)
        font(ctx, 26, "ExtraBold"); text(ctx, "USE STEEL", 1220, 230, A_(BLUE, a0 * P(t, wt(36, "use"), wt(36, "use") + 0.4)), align="center", spacing=3)
        for k in range(30):
            r, c = divmod(k, 6)
            p = P(t, wt(36, "use") - 0.1 + 0.025 * k, wt(36, "use") + 0.3 + 0.025 * k, eback)
            if p <= 0: continue
            x = 760 + c * 185; y = 320 + r * 118
            hot = P(t, t37 + 0.3 + 0.03 * k, t37 + 0.6 + 0.03 * k)
            ctx.save(); ctx.translate(x, y); SC(ctx, clamp(p, 0, 1.1) * 0.62, clamp(p, 0, 1.1) * 0.62)
            icon(ctx, ["factory", "car", "chip", "business", "factory", "car"][k % 6], 0, 0, 120, mixc(BLUE, CORAL, hot), a0); ctx.restore()
        for j in range(3):
            arrow(ctx, 360, 380 + j * 170, 700, 340 + j * 200, P(t, t37 + 0.1 * j, t37 + 0.7 + 0.1 * j), A_(CORAL, 0.8 * a0), lw=5, curve=-0.1)
        chip(ctx, "paid more for their metal", 1220, 1000 - 60, P(t, wt(37, "paid"), wt(37, "paid") + 0.4) * a0, col=CORAL, size=28, tcol=WHITE)
        ctx.restore()
    if gout > 0:
        X = W / 2; Y = 560; S = 140
        font(ctx, 30, "ExtraBold"); text(ctx, "CHANGE IN US PRODUCTION, 2021", X, 230, A_(WHITE, gout), align="center", spacing=3)
        ctx.set_source_rgba(1, 1, 1, 0.35 * gout); ctx.set_line_width(3); ctx.move_to(X, 300); ctx.line_to(X, 820); ctx.stroke()
        gp = P(t, t38 - 0.1, t38 + 0.7, eo3)
        ctx.set_source_rgba(*GREEN[:3], gout); rrect(ctx, X, 380, 1.3 * S * gp, 120, 10); ctx.fill()
        font(ctx, 26, "Bold"); text(ctx, "Steel makers", X - 30, 432, A_(WHITE, gout), align="right")
        font(ctx, 40, "Black"); text(ctx, "+$1.3 billion", X + 1.3 * S * gp + 24, 456, A_(GREEN, gp))
        dp = P(t, wt(38, "three") - 0.1, wt(38, "three") + 0.9, eo3)
        ctx.set_source_rgba(*CORAL[:3], gout); rrect(ctx, X - 3.5 * S * dp, 600, 3.5 * S * dp, 120, 10); ctx.fill()
        font(ctx, 26, "Bold"); text(ctx, "Steel users", X + 30, 652, A_(WHITE, gout))
        font(ctx, 40, "Black"); text(ctx, "−$3.5 billion", X - 3.5 * S * dp - 24, 676, A_(CORAL, dp), align="right")
        font(ctx, 26, "Medium"); text(ctx, "−0.6% production", X - 3.5 * S * dp - 24, 716, A_(MUTED, dp), align="right")
        font(ctx, 26, "Medium"); text(ctx, "+1.9% production", X + 1.3 * S * gp + 24, 496, A_(MUTED, gp))
        bp = P(t, wt(39, "bigger") - 0.1, wt(39, "bigger") + 0.4, eback)
        chip(ctx, "The fall was bigger than the gain", X, 900, clamp(bp), col=CORAL, size=34, tcol=WHITE, fill=0.3)
    ctx.restore()
    src_tag(ctx, "Source: USITC, Publication 5405 (2023)", P(t, t38, t38 + 0.5))
ev(L(36), "pop", 0.4); ev(wt(36, "use"), "cascade", 0.6); ev(L(37) + 0.1, "swish", 0.5)
ev(L(38) - 0.2, "whoosh", 0.5); ev(L(38), "rise", 0.4); ev(wt(38, "three") - 0.1, "drop", 0.7); ev(wt(39, "bigger"), "hit", 0.6); SHAKE.append((wt(39, "bigger"), 0.3))

# =========================================================== J  boomerang (40-44)
PARTNERS = {"124": "Canada", "484": "Mexico", "156": "China", "356": "India", "792": "Turkey"}
EU = ["040", "056", "100", "191", "196", "203", "208", "233", "246", "250", "276", "300", "348", "372", "380", "428", "440", "442", "470", "528", "616", "620", "642", "703", "705", "724", "752", "826"]
PLL = [("Canada", -100, 58), ("Mexico", -102, 23), ("European Union", 10, 50), ("Turkey", 35, 39), ("India", 79, 22), ("China", 104, 35)]
def scene_boomerang(ctx, t):
    t40, t41, t42, t43, t44 = [L(i) for i in range(40, 45)]
    keys = [(t40 - 0.3, 1.25, 500, 420), (t41, 1.25, 500, 420), (t41 + 0.8, 1.0, W / 2, H / 2), (t43 - 0.2, 1.0, W / 2, H / 2),
            (t43 + 0.5, 1.1, 500, 450, eo5), (t44, 1.1, 500, 450), (t44 + 0.6, 1.0, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    ux, uy = proj(-98, 39)
    hi = {"840": P(t, t40 - 0.2, t40 + 0.4) * 0.9}
    lit = []
    for k, (nm, lo, la) in enumerate(PLL):
        tt = wt(42, "six") + 0.18 * k
        lit.append(P(t, tt, tt + 0.4))
    for cid, nm in PARTNERS.items():
        k = [p[0] for p in PLL].index(nm); hi[cid] = (0.85 * lit[k], CORAL)
    for cid in EU: hi[cid] = (0.85 * lit[2], CORAL)
    world_map(ctx, hi, P(t, t40 - 0.4, t40))
    # boomerang throw
    bp = lin(t, wt(40, "boomerang") - 0.2, wt(40, "boomerang") + 2.2)
    if 0 < bp < 1:
        ang = bp * 2 * math.pi
        bx = ux + 520 * math.sin(ang) * 1.0; by = uy - 230 * math.sin(ang / 2) ** 1 * math.sin(ang) - 140 * math.sin(ang / 2)
        for k in range(1, 12):
            q = max(0, bp - k * 0.012); a2 = q * 2 * math.pi
            qx = ux + 520 * math.sin(a2); qy = uy - 230 * math.sin(a2 / 2) * math.sin(a2) - 140 * math.sin(a2 / 2)
            ctx.set_source_rgba(*AMBER[:3], 0.25 * (12 - k) / 12); ctx.arc(qx, qy, 26 - k, 0, 6.283); ctx.fill()
        boomerang(ctx, bx, by, 0.9, t * 18)
    # tariff arrows out and back
    op = P(t, t41, t41 + 0.9, eo3)
    for k, (nm, lo, la) in enumerate(PLL):
        px, py = proj(lo, la)
        arrow(ctx, ux + 20, uy - 10, px, py, clamp(op * 1.3 - k * 0.06), A_(AMBER, 0.75 * (1 - P(t, t42 + 1.5, t42 + 2.2))), lw=4, curve=0.25 if px > ux else -0.25, dash=True)
        if lit[k] > 0:
            rb = P(t, wt(42, "reply") - 0.2 + 0.08 * k, wt(42, "reply") + 0.6 + 0.08 * k, eo3)
            arrow(ctx, px, py, ux + 10, uy + 10, rb, A_(CORAL, 0.95), lw=6, curve=0.18 if px > ux else -0.18)
            pin(ctx, px, py, lit[k], col=CORAL)
            font(ctx, 24, "ExtraBold"); text(ctx, nm.upper(), px, py - 26, A_(WHITE, lit[k]), align="center", spacing=2)
    if lit[4] > 0:
        flag_circle(ctx, "in", proj(79, 22)[0] + 70, proj(79, 22)[1] + 20, 26, lit[4], ring=CORAL)
    ctx.restore()
    cp = P(t, wt(43, "more") - 0.1, wt(43, "more") + 1.2, eo3) * (1 - P(t, t44 - 0.3, t44 + 0.1))
    if cp > 0:
        panel(ctx, 1160, 640, 680, 260, clamp(cp * 3), accent=CORAL)
        font(ctx, 24, "Bold"); text(ctx, "US FARM EXPORTS LOST", 1210, 700, A_(MUTED, clamp(cp * 3)), spacing=3)
        font(ctx, 96, "Black"); text(ctx, f"${27 * cp:.0f} billion+", 1210, 806, A_(CORAL, clamp(cp * 3)), shadow=1)
        font(ctx, 24, "Medium"); text(ctx, "mid 2018 to end of 2019", 1210, 852, A_(MUTED, clamp(cp * 3)))
    fp = P(t, t44, t44 + 0.4, eback)
    if fp > 0:
        from icons import icon
        ctx.save(); ctx.translate(380, 760); SC(ctx, clamp(fp, 0, 1.1), clamp(fp, 0, 1.1)); glow(ctx, 0, 0, 130, GREEN, 0.3); icon(ctx, "farm", 0, 0, 130, GREEN); ctx.restore()
        kwords(ctx, "Farmers who never imported", 540, 760, t, t44 + 0.1, 44, WHITE, align="left")
        kwords(ctx, "paid for a tariff", 540, 820, t, wt(44, "paying") - 0.1, 44, CORAL, align="left")
    lower_third(ctx, t, t43 + 0.2, LE(43) + 0.4, "US Department of Agriculture", "Economic Research Service, March 2022")
    src_tag(ctx, "Source: USDA ERS (2022)", P(t, t42, t42 + 0.5))
ev(wt(40, "boomerang") - 0.2, "boomer", 0.8); ev(L(41), "swish", 0.5)
for k in range(6): ev(wt(42, "six") + 0.18 * k, "pop", 0.4)
ev(wt(42, "reply") - 0.2, "whoosh", 0.6); boom_at(wt(42, "reply") + 0.6, 0.4, 0.5)
ev(wt(43, "more") - 0.1, "roll", 0.6); ev(L(44), "pop", 0.5)

# =========================================================== K  India tariffs (45-50)
def scene_india(ctx, t):
    t45, t46, t47, t48, t49, t50 = [L(i) for i in range(45, 51)]
    if t < t46 - 0.05:
        ctx.save(); cam(ctx, t, [(t45 - 0.5, 0.9, W / 2, H / 2), (t46, 1.15, W / 2, 560)])
        lon0 = mix(-60, 79, P(t, t45 - 0.5, t45 + 1.2, eio)); lat0 = mix(30, 22, P(t, t45 - 0.5, t45 + 1.2, eio))
        hiI = P(t, wt(45, "india") - 0.1, wt(45, "india") + 0.4)
        globe(ctx, W / 2, 560, 360, lon0, lat0, {"356": hiI})
        px, py, c = globe_point(W / 2, 560, 360, 79, 22, lon0, lat0); pin(ctx, px, py, clamp(c * 4) * hiI)
        ctx.restore()
        kwords(ctx, "What about India?", W / 2, 170, t, t45, 84, WHITE, weight="Black", hi={2}, hicol=AMBER2)
        return
    keys = [(t46, 1.12, 700, 520), (t47 - 0.2, 1.0, W / 2, H / 2), (t48, 1.0, W / 2, H / 2), (t50 - 0.2, 1.0, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    flag(ctx, "in", 120, 180, 72, P(t, t46, t46 + 0.4))
    font(ctx, 34, "ExtraBold"); text(ctx, "INDIA'S TARIFFS, 2025", 220, 226, A_(WHITE, P(t, t46, t46 + 0.4)), spacing=3)
    np_ = P(t, wt(46, "sixteen") - 0.3, wt(46, "sixteen") + 0.5, eo3)
    big_a = 1 - P(t, t48 - 0.4, t48)
    if big_a > 0:
        bignum(ctx, f"{16 * np_:.0f}%", 560, 560, 260, AMBER2, np_ * big_a)
        font(ctx, 32, "Bold"); text(ctx, "SIMPLE AVERAGE TARIFF", 560, 650, A_(MUTED, np_ * big_a), align="center", spacing=4)
        # tiles: every product counts the same
        for k in range(24):
            r, c = divmod(k, 6)
            p = P(t, t47 + 0.03 * k, t47 + 0.3 + 0.03 * k, eback)
            if p <= 0: continue
            x = 1080 + c * 120; y = 330 + r * 120; s = clamp(p, 0, 1.1)
            vol = [1, 0.2, 0.6, 0.1, 0.9, 0.3][(k * 5) % 6]
            ctx.save(); ctx.translate(x, y); SC(ctx, s, s)
            ctx.set_source_rgba(*mixc(SLATE, TEAL, vol)[:3], big_a); rrect(ctx, -48, -48, 96, 96, 14); ctx.fill()
            font(ctx, 22, "Bold"); text(ctx, "1", 0, 8, A_(WHITE, big_a), align="center"); ctx.restore()
        chip(ctx, "each product counts once", 1380, 850, P(t, wt(47, "same"), wt(47, "same") + 0.4) * big_a, col=TEAL, size=28, tcol=WHITE)
    if t >= t48 - 0.3:
        X0 = 560; S = 30
        rows = [("in", "India, farm goods", 36.4, wt(48, "farm"), AMBER), ("in", "India, other goods", 12.8, wt(48, "other"), AMBER2), ("cn", "China, all goods", 7.5, wt(50, "china"), CORAL)]
        for k, (code, lab, v, ts, col) in enumerate(rows):
            p = P(t, ts - 0.1, ts + 0.8, eo3)
            if p <= 0: continue
            y = 330 + k * 180
            flag(ctx, code, 120, y - 10, 70, clamp(p * 3))
            font(ctx, 30, "Bold"); text(ctx, lab, 220, y + 24, A_(WHITE, clamp(p * 3)))
            ctx.set_source_rgba(1, 1, 1, 0.07); rrect(ctx, X0 + 120, y - 20, 36.4 * S * 0.95, 80, 12); ctx.fill()
            ctx.set_source_rgba(*col[:3], 1); rrect(ctx, X0 + 120, y - 20, max(24, v * S * 0.95 * p), 80, 12); ctx.fill()
            font(ctx, 48, "Black"); text(ctx, f"{v * p:.1f}%", X0 + 140 + v * S * 0.95 * p, y + 38, A_(col, clamp(p * 3)))
        fp = P(t, t49, t49 + 0.4, eback)
        if fp > 0:
            from icons import icon
            ctx.save(); ctx.translate(760, 420); SC(ctx, clamp(fp, 0, 1.1) * 0.4, clamp(fp, 0, 1.1) * 0.4); icon(ctx, "farm", 0, 0, 120, GREEN); ctx.restore()
            chip(ctx, "meant to protect farm incomes", 980, 420, clamp(fp), col=GREEN, size=24, tcol=WHITE)
    ctx.restore()
    lower_third(ctx, t, t46 + 0.2, t47 + 0.2, "World Trade Organization", "World Tariff Profiles, 2025 data")
    src_tag(ctx, "Source: WTO tariff profiles (2025 data)", P(t, t47, t47 + 0.5))
ev(L(45) - 0.4, "whoosh", 0.5); ev(wt(45, "india"), "pop", 0.5); ev(wt(46, "sixteen") - 0.3, "roll", 0.6); boom_at(wt(46, "sixteen") + 0.2, 0.4, 0.5)
ev(L(47), "cascade", 0.5); ev(wt(48, "farm") - 0.1, "rise", 0.5); ev(wt(48, "other") - 0.1, "rise", 0.4); ev(L(49), "pop", 0.4); ev(wt(50, "china") - 0.1, "rise", 0.4)

# =========================================================== L  bound rate / MRP (51-54)
def scene_bound(ctx, t):
    t51, t52, t53, t54 = [L(i) for i in range(51, 55)]
    keys = [(t51 - 0.2, 1.05, W / 2, H / 2), (t52 - 0.2, 1.0, W / 2, H / 2), (t52 + 0.4, 1.06, 1150, 560, eo5), (t53 + 1.0, 1.06, 1150, 560),
            (t54 - 0.1, 1.0, W / 2, H / 2), (t54 + 0.4, 1.08, 620, 560, eo5)]
    ctx.save(); cam(ctx, t, keys)
    X, Y0, Hh = 520, 900, 620
    gp = P(t, t51, t51 + 0.5, eo5)
    def yv(v): return Y0 - Hh * v / 60
    if gp > 0:
        ctx.set_source_rgba(1, 1, 1, 0.07 * gp); rrect(ctx, X - 90, Y0 - Hh, 180, Hh, 20); ctx.fill()
        fill = P(t, t51 + 0.2, t51 + 1.0, eo3)
        ctx.set_source_rgba(*AMBER[:3], gp); rrect(ctx, X - 90, yv(16 * fill), 180, Y0 - yv(16 * fill), 20); ctx.fill()
        font(ctx, 40, "Black"); text(ctx, "16%", X, yv(16) + 60, A_(INK, fill), align="center")
        font(ctx, 24, "Bold"); text(ctx, "APPLIED", X, Y0 + 40, A_(MUTED, gp), align="center", spacing=3)
        cp = P(t, wt(51, "bound") - 0.1, wt(51, "bound") + 0.6, eo5)
        if cp > 0:
            yy = mix(Y0, yv(50.8), cp)
            ctx.set_source_rgba(*CORAL[:3], 1); ctx.set_line_width(6); ctx.set_dash([18, 10]); ctx.move_to(X - 160, yy); ctx.line_to(X + 160, yy); ctx.stroke(); ctx.set_dash([])
            font(ctx, 30, "ExtraBold"); text(ctx, "CEILING: about 51%", X + 180, yy + 10, A_(CORAL, cp))
            font(ctx, 22, "Medium"); text(ctx, "bound rate promised to the WTO", X + 180, yy + 44, A_(MUTED, cp))
        rp = P(t, wt(54, "room") - 0.2, wt(54, "room") + 0.6, eo5)
        if rp > 0:
            ctx.set_source_rgba(*GREEN[:3], rp); ctx.set_line_width(5)
            x2 = X - 150; ctx.move_to(x2, yv(16) - 6); ctx.line_to(x2, mix(yv(16) - 6, yv(50.8) + 6, rp)); ctx.stroke()
            for yy in (yv(16) - 6, yv(50.8) + 6): ctx.move_to(x2 - 14, yy); ctx.line_to(x2 + 14, yy); ctx.stroke()
            font(ctx, 30, "ExtraBold"); text(ctx, "ROOM TO RAISE", x2 - 30, (yv(16) + yv(50.8)) / 2 + 10, A_(GREEN, rp), align="right")
    pp = P(t, t52, t52 + 0.5, eback)
    fo = 1 - P(t, t54 - 0.1, t54 + 0.4)
    if pp > 0 and fo > 0:
        ctx.push_group()
        ctx.save(); ctx.translate(1380, 560); s = clamp(pp, 0, 1.1); SC(ctx, s, s); ctx.rotate(0.05 * math.sin(t * 1.3))
        packet(ctx, 0, 0, 0.95)
        lp = P(t, wt(52, "maximum"), wt(52, "maximum") + 0.4, eback)
        if lp > 0:
            ctx.save(); ctx.translate(0, 120); SC(ctx, clamp(lp, 0, 1.1), clamp(lp, 0, 1.1))
            ctx.set_source_rgba(1, 1, 1, 0.95); rrect(ctx, -155, -46, 310, 92, 10); ctx.fill()
            font(ctx, 26, "Black"); text(ctx, "MRP", -125, -6, INK); font(ctx, 40, "Black"); rtext(ctx, "₹120", 135, 18, INK, align="right")
            font(ctx, 15, "Bold"); text(ctx, "incl. of all taxes", -125, 26, A_(hexc("5C6B86"), 1))
            ctx.restore()
        ctx.restore()
        a3 = P(t, t53, t53 + 0.4)
        if a3 > 0:
            panel(ctx, 1640, 340, 240, 110, a3, accent=GREEN); font(ctx, 28, "Bold"); rtext(ctx, "₹100", 1690, 410, A_(WHITE, a3)); tick_mark(ctx, 1830, 395, 50, P(t, wt(53, "less"), wt(53, "less") + 0.4))
            b3 = P(t, wt(53, "never"), wt(53, "never") + 0.4)
            panel(ctx, 1640, 690, 240, 110, b3, accent=CORAL); font(ctx, 28, "Bold"); rtext(ctx, "₹140", 1690, 760, A_(WHITE, b3)); cross_mark(ctx, 1830, 745, 50, b3)
        font(ctx, 22, "Bold"); text(ctx, "EXAMPLE", 1380, 900, A_(MUTED, clamp(pp)), align="center", spacing=4)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(fo)
    ctx.restore()
    src_tag(ctx, "Source: WTO tariff profiles", gp * (1 - P(t, t52 - 0.3, t52)))
ev(L(51) + 0.2, "fill", 0.5); ev(wt(51, "bound") - 0.1, "slide", 0.6); ev(L(52), "pop", 0.5); ev(wt(52, "maximum"), "stamp", 0.5)
ev(wt(53, "less"), "ding", 0.4); ev(wt(53, "never"), "error", 0.4); ev(wt(54, "room") - 0.2, "rise", 0.5)

# =========================================================== M  why tariffs + revenue (55-58)
def scene_why(ctx, t):
    t55, t56, t57, t58 = [L(i) for i in range(55, 59)]
    keys = [(t55 - 0.2, 1.08, W / 2, H / 2), (t56, 1.0, W / 2, H / 2), (t57 - 0.2, 1.0, W / 2, H / 2), (t57 + 0.4, 1.12, 700, 520, eo5),
            (t58 - 0.1, 1.12, 700, 520), (t58 + 0.6, 1.0, W / 2, H / 2, eio)]
    ctx.save(); cam(ctx, t, keys)
    from icons import icon
    if t < t57 - 0.2:
        kwords(ctx, "Governments use tariffs for real reasons", W / 2, 260, t, t55, 62, WHITE, hi={5}, hicol=AMBER2)
        cards = [("farm", "Protect farmers", GREEN, wt(56, "farmers")), ("factory", "Protect young industries", BLUE, wt(56, "young")), ("savings", "Raise money", AMBER, wt(56, "raise"))]
        for k, (ic, lab, col, ts) in enumerate(cards):
            p = P(t, ts - 0.15, ts + 0.35, eback)
            if p <= 0: continue
            x = 360 + k * 600
            ctx.save(); ctx.translate(x, 620); s = clamp(p, 0, 1.1); SC(ctx, s, s)
            panel(ctx, -250, -200, 500, 400, clamp(p)); glow(ctx, 0, -40, 150, col, 0.3); icon(ctx, ic, 0, -40, 140, col)
            font(ctx, 34, "ExtraBold"); text(ctx, lab, 0, 130, WHITE, align="center"); ctx.restore()
    else:
        cp = P(t, wt(57, "two") - 0.1, wt(57, "two") + 1.4, eo3)
        a = P(t, t57 - 0.2, t57 + 0.3)
        font(ctx, 28, "Bold"); text(ctx, "CUSTOMS DUTY COLLECTED, 2024-25", 700, 360, A_(MUTED, a), align="center", spacing=3)
        bignum(ctx, "₹" + inr(233201 * cp), 700, 520, 128, AMBER2, max(cp, 0.001) if a > 0 else 0)
        font(ctx, 40, "ExtraBold"); text(ctx, "crore", 700, 600, A_(WHITE, clamp(cp * 3)), align="center")
        chip(ctx, "about 2.33 lakh crore", 700, 690, P(t, wt(57, "crore"), wt(57, "crore") + 0.4), col=AMBER, size=28, tcol=WHITE)
        dp = P(t, t58 - 0.1, t58 + 1.2, eo3)
        if dp > 0:
            donut(ctx, 1400, 540, 230, 0.0614, dp)
            font(ctx, 84, "Black"); text(ctx, f"{6.1 * clamp(dp * 1.2 - 0.2):.0f}%", 1400, 560, A_(AMBER2, dp), align="center")
            font(ctx, 22, "Bold"); text(ctx, "OF GROSS TAX REVENUE", 1400, 600, A_(MUTED, dp), align="center", spacing=2)
            font(ctx, 22, "Medium"); text(ctx, "Central government, 2024-25", 1400, 830, A_(MUTED, dp), align="center")
    ctx.restore()
    lower_third(ctx, t, t57 + 0.3, LE(58) + 0.3, "Union Budget 2026-27", "Budget at a Glance, actuals for 2024-25")
ev(L(55), "swish", 0.4)
for w_ in ("farmers", "young", "raise"): ev(wt(56, w_) - 0.15, "pop", 0.5)
ev(L(57) - 0.2, "whoosh", 0.5); ev(wt(57, "two") - 0.1, "roll", 0.6); ev(L(58) - 0.1, "rise", 0.5)

# =========================================================== N  India pays too (59-62)
def scene_indiapays(ctx, t):
    t59, t60, t61, t62 = [L(i) for i in range(59, 63)]
    keys = [(t59 - 0.2, 1.1, W / 2, H / 2), (t60, 1.0, W / 2, H / 2), (t61 - 0.2, 1.0, W / 2, H / 2), (t61 + 0.5, 1.1, 1100, 540, eo5),
            (t62 - 0.2, 1.1, 1100, 540), (t62 + 0.5, 1.0, W / 2, H / 2)]
    ctx.save(); cam(ctx, t, keys)
    if t < t60 - 0.1:
        kwords(ctx, "The same rules apply here", W / 2, 540, t, t59, 92, WHITE, weight="Black", hi={4}, hicol=AMBER2)
        flag(ctx, "in", W / 2 - 60, 640, 120, P(t, wt(59, "here") - 0.1, wt(59, "here") + 0.3))
        ctx.restore(); return
    out60 = P(t, t61 - 0.3, t61 + 0.1)
    if out60 < 1:
        for k, (lab, col, ts) in enumerate([("Indian buyers", BLUE, wt(60, "buyers")), ("Indian firms using imported parts", TEAL, wt(60, "firms"))]):
            p = P(t, ts - 0.2, ts + 0.3, eback)
            if p <= 0: continue
            y = 420 + k * 260
            ctx.save(); ctx.translate(0, (1 - clamp(p)) * 40)
            panel(ctx, 260, y - 90, 1400, 180, clamp(p) * (1 - out60), accent=col)
            person(ctx, 360, y + 44, 56, A_(col, 1 - out60)) if k == 0 else None
            if k == 1:
                from icons import icon; icon(ctx, "factory", 360, y, 110, col, 1 - out60)
            font(ctx, 40, "ExtraBold"); text(ctx, lab, 460, y + 14, A_(WHITE, clamp(p) * (1 - out60)))
            meter(ctx, 1260, y - 6, 340, P(t, wt(60, "carry") - 0.2, wt(60, "carry") + 0.8) * 0.75, clamp(p) * (1 - out60), col=CORAL)
            ctx.restore()
        font(ctx, 26, "Bold"); text(ctx, "SHARE OF THE COST", 1430, 330, A_(MUTED, P(t, wt(60, "carry") - 0.2, wt(60, "carry") + 0.3) * (1 - out60)), align="center", spacing=3)
    if t >= t61 - 0.2:
        e = P(t, wt(61, "imported") - 0.3, wt(61, "imported") + 0.6, eio) * (1 - P(t, wt(61, "raise") - 0.2, wt(61, "raise") + 0.4, eio))
        a = P(t, t61 - 0.2, t61 + 0.3)
        phone(ctx, 900, 540, 1.1 * a + 1e-3, a, explode=e, t=t)
        gl = P(t, wt(61, "imported") - 0.1, wt(61, "imported") + 0.5)
        for k, (lab, x, y) in enumerate([("chip", 1250, 300), ("battery", 1300, 560), ("camera", 520, 320)]):
            callout(ctx, t, wt(61, "imported") + 0.1 * k, x - 260 if k < 2 else x + 220, y + 40, x, y, f"imported {lab}", col=CORAL, size=24, t1=wt(61, "raise") + 0.4)
        stamp(ctx, "+ TARIFF", 1350, 800, t, wt(61, "tariff") - 0.05, size=40, col=CORAL, rot=-0.06)
        tp = P(t, wt(61, "price") - 0.1, wt(61, "price") + 0.4, eback)
        if tp > 0:
            ctx.save(); ctx.translate(1500, 420); SC(ctx, clamp(tp, 0, 1.1), clamp(tp, 0, 1.1))
            price_tag(ctx, -130, -55, 300, 110, 1, AMBER, rot=-0.05); font(ctx, 40, "Black"); text(ctx, "PRICE ↑", -100, 14, INK); ctx.restore()
    ctx.restore()
    if t >= t62 - 0.1:
        a = P(t, t62 - 0.1, t62 + 0.3)
        ctx.save(); ctx.set_source_rgba(0.02, 0.04, 0.09, 0.6 * a); ctx.paint(); ctx.restore()
        kwords(ctx, "Is it worth it?", W / 2, 450, t, t62, 96, WHITE, weight="Black")
        kwords(ctx, "That depends on what the tariff protects", W / 2, 570, t, wt(62, "depends") - 0.1, 52, AMBER2, weight="Bold")
ev(L(59), "hit", 0.5); ev(wt(60, "buyers") - 0.2, "pop", 0.45); ev(wt(60, "firms") - 0.2, "pop", 0.45); ev(wt(60, "carry") - 0.2, "fill", 0.5)
ev(L(61) - 0.2, "whoosh", 0.5); ev(wt(61, "imported") - 0.3, "explode", 0.6); ev(wt(61, "tariff") - 0.05, "stamp", 0.7); ev(wt(61, "price") - 0.1, "pop", 0.5); ev(L(62), "swish", 0.4)

# =========================================================== O  takeaway (63-67) + outro
def scene_takeaway(ctx, t):
    t63, t64, t65, t66, t67 = [L(i) for i in range(63, 68)]
    ctx.save(); cam(ctx, t, [(t63 - 0.3, 1.1, W / 2, H / 2), (t64 + 0.5, 1.0, W / 2, H / 2), (t66 - 0.3, 1.0, W / 2, H / 2), (LE(67) + 0.6, 1.06, W / 2, H / 2)], wob=0.6)
    chip(ctx, "ONE IDEA TO KEEP", W / 2, 180, P(t, t63, t63 + 0.5), size=26)
    f1 = 1 - P(t, t66 - 0.3, t66 + 0.1)
    if f1 > 0:
        ctx.push_group()
        kwords(ctx, "A tariff is collected at the border,", W / 2, 380, t, t64, 64, WHITE)
        kwords(ctx, "but paid by whoever has", W / 2, 490, t, wt(64, "but") - 0.05, 72, WHITE, weight="Black")
        x0, tot = kwords(ctx, "the fewest choices.", W / 2, 600, t, wt(64, "fewest") - 0.2, 92, AMBER2, weight="Black")
        mp = P(t, wt(64, "choices"), wt(64, "choices") + 0.5, eo3)
        marker(ctx, x0 - 10, 620, tot + 20, 12, mp, AMBER)
        kwords(ctx, "Most often: people at home", W / 2, 790, t, t65, 48, MUTED, weight="Bold", hi={2, 3, 4}, hicol=WHITE)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(f1)
    if t >= t66 - 0.1:
        kwords(ctx, "When you hear a tariff will make", W / 2, 400, t, t66, 50, MUTED, weight="Bold")
        kwords(ctx, "another country pay, ask:", W / 2, 470, t, wt(66, "another") - 0.1, 50, MUTED, weight="Bold")
        p2 = P(t, t67, t67 + 0.5, eback)
        if p2 > 0:
            ctx.save(); ctx.translate(W / 2, 640); s = max(1e-3, clamp(p2, 0, 1.08)); SC(ctx, s, s)
            font(ctx, 60, "Black"); s1 = "Who here buys this, and can they"; s2 = "buy it somewhere else?"
            w = max(text_w(ctx, s1), text_w(ctx, s2)) + 120
            glow(ctx, 0, 0, 600, AMBER, 0.15)
            ctx.set_source_rgba(*AMBER[:3], 0.97); rrect(ctx, -w / 2, -110, w, 220, 40); ctx.fill()
            text(ctx, s1, 0, -18, INK, align="center"); text(ctx, s2, 0, 66, INK, align="center"); ctx.restore()
    ctx.restore()
ev(L(63) - 0.6, "riser", 0.5); boom_at(L(63), 0.4, 0.7); ev(wt(64, "fewest") - 0.2, "hit", 0.6); ev(L(67), "chime", 0.5)

def scene_outro(ctx, t):
    t0 = LE(67) + 0.7; lt = t - t0
    p = P(lt, 0, 0.8, eo5)
    glow(ctx, W / 2, 470, 500, AMBER, 0.18 * p)
    for i, hgt in enumerate([60, 100, 140]):
        g = P(lt, 0.1 + 0.1 * i, 0.6 + 0.1 * i, eback)
        ctx.set_source_rgba(*AMBER[:3], clamp(g)); rrect(ctx, W / 2 - 60 + i * 44, 520 - hgt * clamp(g, 0, 1.1), 32, hgt * clamp(g, 0, 1.1), 8); ctx.fill()
    font(ctx, 76, "ExtraBold"); text(ctx, "Economics in plain words", W / 2, 640, A_(WHITE, p), align="center", shadow=p)
    font(ctx, 30, "Medium"); text(ctx, "Economics By Dattatray  ·  Subscribe for the next one", W / 2, 700, A_(MUTED, P(lt, 0.4, 1.0)), align="center")
    font(ctx, 24, "Medium"); text(ctx, "Data: USITC, USDA, WTO, Union Budget. Sources in the description. For learning only, not financial advice.", W / 2, 960, A_(MUTED, P(lt, 0.6, 1.2)), align="center")
ev(LE(67) + 0.8, "chime", 0.5)
