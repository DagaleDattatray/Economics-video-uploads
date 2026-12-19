"""Video 26 objects: a cricket-style auction (paddles, player cards, gavel table) used as the
metaphor for the minimum support price, plus wheat ears, crop tiles, a platform scale,
a cost tower, a buying centre with a flag, a private trader's cart, and the paddle transition."""
import math, cairo
from common import *
from fx import *

WHEAT = hexc("E3B45A"); WHEAT2 = hexc("C8913A"); PADDY = hexc("B9C46A"); CARD = hexc("F4EBD0")
PADC = hexc("F4F6FA"); FELT = hexc("1E5A3E"); FELT2 = hexc("17452F"); WOODP = hexc("8A5A33")
GOVT = hexc("5B8DEF"); TEAMS = [hexc("E85D75"), hexc("7C68C9"), hexc("2FA894"), hexc("E0A33A")]

def _sc(ctx, s):
    ctx.scale(s if abs(s) > 1e-3 else 1e-3, s if abs(s) > 1e-3 else 1e-3)

# ------------------------------------------------------------------ auction paddle
def paddle(ctx, x, y, s, a=1.0, rot=0.0, label=None, col=PADC, ring=AMBER, tcol=INK, lsize=None):
    """bidding paddle: round face on a wooden handle; (x, y) is the bottom of the handle, s ~ total height"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    r = s * 0.3
    ctx.set_source_rgba(*WOODP[:3], a); rrect(ctx, -s * 0.045, -s * 0.48, s * 0.09, s * 0.48, s * 0.03); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.arc(s * 0.02, -s * 0.68 + s * 0.02, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*ring[:3], a); ctx.arc(0, -s * 0.68, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.arc(0, -s * 0.68, r * 0.84, 0, 6.283); ctx.fill()
    if label:
        font(ctx, lsize or r * 0.55, "Black"); text(ctx, label, 0, -s * 0.68 + (lsize or r * 0.55) * 0.36, A_(tcol, a), align="center")
    ctx.restore()

# ------------------------------------------------------------------ gavel block and table
def auction_desk(ctx, cx, base, w, a=1.0, label="AUCTION"):
    if a <= 0: return
    h = w * 0.32
    ctx.set_source_rgba(*FELT[:3], a); rrect(ctx, cx - w / 2, base - h, w, h, 10); ctx.fill()
    ctx.set_source_rgba(*FELT2[:3], a); ctx.rectangle(cx - w / 2, base - h * 0.25, w, h * 0.25); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.rectangle(cx - w / 2, base - h, w, 6); ctx.fill()
    font(ctx, w * 0.07, "Black"); text(ctx, label, cx, base - h * 0.45, A_(AMBER2, a), align="center", spacing=4)

def team_table(ctx, cx, base, w, col, a=1.0, label=None, t=0.0, bob=0.0):
    """a team's table with two seated people behind it"""
    if a <= 0: return
    for k in (-1, 1):
        x = cx + k * w * 0.2; y = base - w * 0.32 - bob * 6 * math.sin(t * 3 + k)
        ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a); rrect(ctx, x - w * 0.12, y - w * 0.2, w * 0.24, w * 0.28, w * 0.08); ctx.fill()
        ctx.set_source_rgba(*hexc("D9A982")[:3], a); ctx.arc(x, y - w * 0.27, w * 0.08, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, cx - w / 2, base - w * 0.3, w, w * 0.3, 8); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.15 * a); ctx.rectangle(cx - w / 2, base - w * 0.3, w, 5); ctx.fill()
    if label:
        font(ctx, w * 0.1, "Black"); text(ctx, label, cx, base - w * 0.11, A_(WHITE, a), align="center", spacing=2)

# ------------------------------------------------------------------ wheat ear and paddy
def wheat_ear(ctx, x, base, s, a=1.0, sway=0.0, col=WHEAT):
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.rotate(sway * 0.08)
    ctx.set_source_rgba(*mixc(col, INK, 0.2)[:3], a); ctx.set_line_width(max(1.5, s * 0.03))
    ctx.move_to(0, 0); ctx.curve_to(0, -s * 0.3, s * 0.02, -s * 0.5, 0, -s * 0.6); ctx.stroke()
    for k in range(6):
        y = -s * 0.6 - k * s * 0.07
        for sg in (-1, 1):
            ctx.save(); ctx.translate(sg * s * 0.04, y); ctx.rotate(sg * 0.45)
            ctx.set_source_rgba(*col[:3], a); ctx.scale(1, 1.8); ctx.arc(0, 0, s * 0.04, 0, 6.283); ctx.restore(); ctx.fill()
            ctx.set_source_rgba(*mixc(col, WHITE, 0.3)[:3], 0.7 * a); ctx.set_line_width(max(1, s * 0.008))
            ctx.move_to(sg * s * 0.06, y - s * 0.03); ctx.line_to(sg * s * 0.16, y - s * 0.16); ctx.stroke()
    ctx.set_source_rgba(*col[:3], a); ctx.scale(1, 1.8); ctx.arc(0, -s * 1.03 / 1.8, s * 0.035, 0, 6.283); ctx.fill()
    ctx.restore()

def paddy_stalk(ctx, x, base, s, a=1.0, sway=0.0, col=PADDY):
    if a <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.rotate(sway * 0.08)
    ctx.set_source_rgba(*hexc("6E9A4A")[:3], a); ctx.set_line_width(max(1.5, s * 0.03))
    ctx.move_to(0, 0); ctx.curve_to(0, -s * 0.5, s * 0.1, -s * 0.8, s * 0.3, -s * 0.85); ctx.stroke()
    for k in range(7):
        u = k / 7
        px = s * (0.06 + 0.28 * u); py = -s * (0.72 + 0.13 * math.sin(u * 2.4))
        ctx.set_source_rgba(*col[:3], a); ctx.save(); ctx.translate(px, py + s * 0.06); ctx.rotate(0.6); ctx.scale(1, 1.7)
        ctx.arc(0, 0, s * 0.035, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.restore()

def pulse_pod(ctx, x, y, s, a=1.0, col=hexc("8DB359"), seed_col=hexc("D9C46A")):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -s * 0.5, -s * 0.13, s, s * 0.26, s * 0.13); ctx.fill()
    for k in range(4):
        ctx.set_source_rgba(*seed_col[:3], a); ctx.arc(-s * 0.33 + k * s * 0.22, 0, s * 0.08, 0, 6.283); ctx.fill()
    ctx.restore()

def cotton_boll(ctx, x, y, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("6B4A2B")[:3], a)
    for k in range(5):
        ang = -math.pi / 2 + k * 2 * math.pi / 5
        ctx.move_to(x, y); ctx.line_to(x + math.cos(ang - 0.3) * s * 0.55, y + math.sin(ang - 0.3) * s * 0.55)
        ctx.line_to(x + math.cos(ang + 0.3) * s * 0.55, y + math.sin(ang + 0.3) * s * 0.55); ctx.close_path(); ctx.fill()
    for dx, dy in ((0, -0.18), (-0.2, 0.02), (0.2, 0.02), (-0.1, 0.2), (0.12, 0.2)):
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x + dx * s, y + dy * s, s * 0.2, 0, 6.283); ctx.fill()

def seed_cluster(ctx, x, y, s, col, a=1.0, n=7):
    if a <= 0: return
    for k in range(n):
        ang = k * 2.4; r = s * 0.25 * math.sqrt(k / n)
        ctx.set_source_rgba(*mixc(col, WHITE, 0.15 * (k % 2))[:3], a); ctx.arc(x + math.cos(ang) * r, y + math.sin(ang) * r, s * 0.12, 0, 6.283); ctx.fill()

CROPS22 = [("WHEAT", "wheat"), ("PADDY", "paddy"), ("TUR", "pulse"), ("MOONG", "pulse"), ("URAD", "pulse"), ("GRAM", "pulse"),
           ("LENTIL", "pulse"), ("MUSTARD", "seed"), ("GROUNDNUT", "nut"), ("SOYBEAN", "pulse"), ("SUNFLOWER", "seed"),
           ("SESAME", "seed"), ("NIGERSEED", "seed"), ("SAFFLOWER", "seed"), ("COTTON", "cotton"), ("JUTE", "fibre"),
           ("MAIZE", "grain"), ("JOWAR", "grain"), ("BAJRA", "grain"), ("RAGI", "grain"), ("BARLEY", "wheat"), ("COPRA", "nut")]
SEEDC = {"MUSTARD": hexc("C9A227"), "SUNFLOWER": hexc("3B3B3B"), "SESAME": hexc("EDE3C8"), "NIGERSEED": hexc("2A2A2A"),
         "SAFFLOWER": hexc("F2F2E6"), "MAIZE": hexc("F2C14E"), "JOWAR": hexc("E8D9B8"), "BAJRA": hexc("A7A08F"), "RAGI": hexc("8B4A3A")}

def crop_tile(ctx, cx, cy, s, name, kind, a=1.0, lit=0.0):
    """square tile with a small crop drawing and its name; lit 0..1 glows the border"""
    if a <= 0: return
    ctx.set_source_rgba(*mixc(hexc("1A2744"), AMBER, 0.18 * lit)[:3], 0.95 * a); rrect(ctx, cx - s / 2, cy - s / 2, s, s, s * 0.12); ctx.fill()
    ctx.set_source_rgba(*mixc(SLATE, AMBER, lit)[:3], a * (0.6 + 0.4 * lit)); ctx.set_line_width(2 + 2 * lit); rrect(ctx, cx - s / 2, cy - s / 2, s, s, s * 0.12); ctx.stroke()
    y0 = cy - s * 0.08
    if kind == "wheat": wheat_ear(ctx, cx, y0 + s * 0.3, s * 0.55, a, col=WHEAT if name == "WHEAT" else hexc("D9C27A"))
    elif kind == "paddy": paddy_stalk(ctx, cx - s * 0.1, y0 + s * 0.3, s * 0.6, a)
    elif kind == "pulse": pulse_pod(ctx, cx, y0, s * 0.5, a, seed_col={"TUR": hexc("E3B45A"), "MOONG": hexc("7BB662"), "URAD": hexc("3A3A3A"), "GRAM": hexc("C9A27A"), "LENTIL": hexc("E0865A"), "SOYBEAN": hexc("E8D48F")}.get(name, hexc("D9C46A")))
    elif kind == "seed": seed_cluster(ctx, cx, y0, s * 0.6, SEEDC.get(name, AMBER), a)
    elif kind == "grain": seed_cluster(ctx, cx, y0, s * 0.6, SEEDC.get(name, AMBER), a, n=9)
    elif kind == "nut":
        if name == "COPRA":
            ctx.set_source_rgba(*hexc("6B4A2B")[:3], a); ctx.arc(cx, y0, s * 0.2, 0, 6.283); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, a); ctx.arc(cx, y0, s * 0.14, 0, 6.283); ctx.fill()
        else:
            ctx.set_source_rgba(*hexc("C99A5A")[:3], a); ctx.save(); ctx.translate(cx, y0); ctx.rotate(0.5); ctx.scale(1.7, 1)
            ctx.arc(0, 0, s * 0.11, 0, 6.283); ctx.restore(); ctx.fill()
    elif kind == "cotton": cotton_boll(ctx, cx, y0, s * 0.5, a)
    elif kind == "fibre":
        ctx.set_source_rgba(*hexc("C9A86A")[:3], a); ctx.set_line_width(s * 0.03)
        for k in range(5): ctx.move_to(cx - s * 0.15 + k * s * 0.07, y0 + s * 0.2); ctx.curve_to(cx - s * 0.1 + k * s * 0.07, y0, cx - s * 0.2 + k * s * 0.07, y0 - s * 0.1, cx - s * 0.12 + k * s * 0.07, y0 - s * 0.22); ctx.stroke()
    font(ctx, max(11, s * 0.12), "Black"); text(ctx, name, cx, cy + s * 0.38, A_(mixc(WHITE, AMBER2, lit), a), align="center", spacing=1)

# ------------------------------------------------------------------ player / lot card
def lot_card(ctx, cx, cy, w, a=1.0, kind="player", title="PLAYER", price="BASE PRICE", sub=None, glow_a=0.0, flip=1.0):
    """auction card; kind player (bat and helmet) or wheat (wheat ears and a sack). flip -1..1 squeezes horizontally"""
    if a <= 0: return
    h = w * 1.35
    if glow_a > 0: glow(ctx, cx, cy, w * 1.1, AMBER, 0.35 * glow_a * a)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(0.02, abs(flip)), 1)
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, w * 0.06); ctx.fill()
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
    g.add_color_stop_rgba(0, *hexc("22365E")[:3], a); g.add_color_stop_rgba(1, *hexc("101B33")[:3], a)
    ctx.set_source(g); rrect(ctx, -w / 2, -h / 2, w, h, w * 0.06); ctx.fill()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.set_line_width(4); rrect(ctx, -w / 2 + 8, -h / 2 + 8, w - 16, h - 16, w * 0.05); ctx.stroke()
    if kind == "player":
        # bat
        ctx.save(); ctx.translate(-w * 0.12, -h * 0.05); ctx.rotate(0.45)
        ctx.set_source_rgba(*hexc("E8D0A0")[:3], a); rrect(ctx, -w * 0.06, -h * 0.28, w * 0.12, h * 0.42, w * 0.03); ctx.fill()
        ctx.set_source_rgba(*hexc("3A2A1C")[:3], a); rrect(ctx, -w * 0.025, -h * 0.42, w * 0.05, h * 0.15, w * 0.02); ctx.fill()
        ctx.restore()
        # helmet
        ctx.set_source_rgba(*GOVT[:3] if False else hexc("2D4E8A")[:3], a); ctx.arc(w * 0.12, -h * 0.12, w * 0.17, math.pi, 2 * math.pi); ctx.fill()
        ctx.rectangle(w * 0.12 - w * 0.2, -h * 0.12, w * 0.4, w * 0.04); ctx.fill()
        ctx.set_source_rgba(0.8, 0.85, 0.9, a); ctx.set_line_width(3)
        for k in range(3): ctx.move_to(w * 0.0 + k * w * 0.08, -h * 0.1); ctx.line_to(w * 0.0 + k * w * 0.08, -h * 0.02); ctx.stroke()
        # ball
        ctx.set_source_rgba(*hexc("C8323C")[:3], a); ctx.arc(w * 0.2, h * 0.1, w * 0.06, 0, 6.283); ctx.fill()
    else:
        for k in range(5):
            wheat_ear(ctx, -w * 0.25 + k * w * 0.12, h * 0.12, w * 0.5, a, sway=(k - 2) * 0.6)
    font(ctx, w * 0.1, "Black"); text(ctx, title, 0, h * 0.24, A_(WHITE, a), align="center", spacing=2)
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, -w * 0.4, h * 0.3, w * 0.8, h * 0.12, h * 0.03); ctx.fill()
    font(ctx, w * 0.075, "Black"); text(ctx, price, 0, h * 0.385, A_(INK, a), align="center", spacing=1)
    if sub:
        font(ctx, w * 0.06, "Bold"); text(ctx, sub, 0, h * 0.47, A_(AMBER2, a), align="center")
    ctx.restore()

# ------------------------------------------------------------------ platform scale with a dial
def platform_scale(ctx, cx, base, s, kg, a=1.0, maxkg=120):
    """s ~ platform width; draws the platform and a dial column; kg drives the needle"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("4A5670")[:3], a); rrect(ctx, cx - s / 2, base - s * 0.08, s, s * 0.08, 6); ctx.fill()
    ctx.set_source_rgba(*hexc("6E7A90")[:3], a); ctx.rectangle(cx - s / 2, base - s * 0.1, s, s * 0.025); ctx.fill()
    px = cx + s * 0.6
    ctx.set_source_rgba(*hexc("4A5670")[:3], a); ctx.rectangle(px - 10, base - s * 0.75, 20, s * 0.75); ctx.fill()
    r = s * 0.2; dy = base - s * 0.75 - r
    ctx.set_source_rgba(*hexc("2F3A52")[:3], a); ctx.arc(px, dy, r + 10, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(0.96, 0.96, 0.92, a); ctx.arc(px, dy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*INK[:3], a); ctx.set_line_width(2)
    for k in range(13):
        ang = -math.pi * 1.25 + k * (math.pi * 1.5 / 12)
        ctx.move_to(px + math.cos(ang) * r * 0.82, dy + math.sin(ang) * r * 0.82); ctx.line_to(px + math.cos(ang) * r * 0.94, dy + math.sin(ang) * r * 0.94); ctx.stroke()
    ang = -math.pi * 1.25 + clamp(kg / maxkg) * math.pi * 1.5
    ctx.set_source_rgba(*CORAL[:3], a); ctx.set_line_width(4); ctx.move_to(px, dy); ctx.line_to(px + math.cos(ang) * r * 0.8, dy + math.sin(ang) * r * 0.8); ctx.stroke()
    ctx.set_source_rgba(*INK[:3], a); ctx.arc(px, dy, 6, 0, 6.283); ctx.fill()
    font(ctx, r * 0.3, "Black"); text(ctx, f"{int(round(kg))} kg", px, dy + r * 0.55, A_(INK, a), align="center")

# ------------------------------------------------------------------ cost tower
def cost_tower(ctx, x, base, w, parts, p, a=1.0, unit=1.0, label_side="right"):
    """parts = [(label, height_px, col)]; p 0..1 stacks blocks one by one"""
    if a <= 0: return base
    y = base; n = len(parts)
    for k, (lab, hh, col) in enumerate(parts):
        q = clamp(p * n - k)
        if q <= 0: break
        drop = (1 - eo3(q)) * 140
        ctx.set_source_rgba(*col[:3], a * clamp(q * 2)); rrect(ctx, x - w / 2, y - hh - drop, w, hh - 4, 8); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.15 * a * q); ctx.rectangle(x - w / 2 + 6, y - hh - drop + 4, w - 12, 4); ctx.fill()
        font(ctx, 24, "Black")
        if label_side == "right": text(ctx, lab, x + w / 2 + 24, y - hh / 2 - drop + 9, A_(WHITE, a * clamp(q * 2)), spacing=2)
        else: text(ctx, lab, x, y - hh / 2 - drop + 9, A_(INK, a * clamp(q * 2)), align="center", spacing=1)
        y -= hh
    return y

# ------------------------------------------------------------------ buying centre and trader
def buying_centre(ctx, cx, base, s, a=1.0, open_=1.0, label="BUYING CENTRE", t=0.0):
    """open shed with a weighing scale, stacked sacks and a flag; s ~ width"""
    if a <= 0: return
    w, h = s, s * 0.45
    ctx.set_source_rgba(*hexc("8E99AD")[:3], a)
    ctx.move_to(cx - w / 2 - 20, base - h); ctx.line_to(cx, base - h - s * 0.18); ctx.line_to(cx + w / 2 + 20, base - h); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("6E7A90")[:3], a)
    for k in (-1, 1): ctx.rectangle(cx + k * w * 0.46 - 6, base - h, 12, h); ctx.fill()
    ctx.set_source_rgba(0.1, 0.13, 0.2, 0.6 * a); ctx.rectangle(cx - w * 0.44, base - h, w * 0.88, h); ctx.fill()
    for r_ in range(3):
        for k in range(4 - r_):
            ctx.set_source_rgba(*mixc(hexc("C9A86A"), INK, 0.12 * ((k + r_) % 2))[:3], a)
            rrect(ctx, cx - w * 0.38 + k * w * 0.11 + r_ * w * 0.055, base - (r_ + 1) * h * 0.2, w * 0.1, h * 0.19, 8); ctx.fill()
    # flag
    fx_ = cx + w * 0.42; ctx.set_source_rgba(*WHITE[:3], a); ctx.rectangle(fx_ - 2, base - h - s * 0.5, 4, s * 0.34); ctx.fill()
    wv = math.sin(t * 4) * 6
    for k, c in enumerate((hexc("FF9933"), WHITE, hexc("138808"))):
        ctx.set_source_rgba(*c[:3], a); ctx.move_to(fx_ + 2, base - h - s * 0.5 + k * s * 0.035)
        ctx.curve_to(fx_ + s * 0.05, base - h - s * 0.5 + k * s * 0.035 + wv, fx_ + s * 0.09, base - h - s * 0.5 + k * s * 0.035 - wv, fx_ + s * 0.14, base - h - s * 0.5 + k * s * 0.035)
        ctx.line_to(fx_ + s * 0.14, base - h - s * 0.5 + (k + 1) * s * 0.035); ctx.line_to(fx_ + 2, base - h - s * 0.5 + (k + 1) * s * 0.035); ctx.close_path(); ctx.fill()
    if label:
        font(ctx, max(16, s * 0.06), "Black"); text(ctx, label, cx, base - h - s * 0.03, A_(WHITE, a), align="center", spacing=2)
    if open_ < 1:
        ctx.set_source_rgba(*hexc("9AA4B5")[:3], a); ctx.rectangle(cx - w * 0.44, base - h, w * 0.88, h * (1 - open_)); ctx.fill()

def hand_cart(ctx, cx, base, s, a=1.0, sacks=3, flip=False):
    """a trader's two-wheel hand cart with sacks; s ~ length"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, base)
    if flip: ctx.scale(-1, 1)
    ctx.set_source_rgba(*WOODP[:3], a); rrect(ctx, -s * 0.4, -s * 0.28, s * 0.8, s * 0.07, 4); ctx.fill()
    ctx.set_line_width(s * 0.025); ctx.move_to(s * 0.38, -s * 0.25); ctx.line_to(s * 0.6, -s * 0.18); ctx.stroke()
    for k in range(sacks):
        ctx.set_source_rgba(*mixc(hexc("C9A86A"), INK, 0.1 * (k % 2))[:3], a); rrect(ctx, -s * 0.36 + k * s * 0.24, -s * 0.48, s * 0.22, s * 0.21, 10); ctx.fill()
    for wx in (-s * 0.22, s * 0.2):
        ctx.set_source_rgba(*hexc("2A2F3A")[:3], a); ctx.arc(wx, -s * 0.12, s * 0.12, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*hexc("8E99AD")[:3], a); ctx.arc(wx, -s * 0.12, s * 0.04, 0, 6.283); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ transition: a big bidding paddle sweeps across
def paddle_cover(ctx, old, new, p):
    """the old scene is wiped away by a giant paddle swinging from a pivot below the frame;
    the new scene is uncovered on the side the paddle has passed."""
    e = p * p * (3 - 2 * p)
    th = mix(-1.05, 1.05, e)
    px, py = W / 2, H + 620
    ctx.set_source(old); ctx.paint()
    ctx.save()
    R = 6000
    ctx.move_to(px, py)
    for k in range(9):
        ang = mix(-2.6, th, k / 8)
        ctx.line_to(px + math.sin(ang) * R, py - math.cos(ang) * R)
    ctx.close_path(); ctx.clip()
    ctx.set_source(new); ctx.paint()
    ctx.restore()
    # motion smear on the leading edge
    ctx.save(); ctx.translate(px, py); ctx.rotate(th)
    for k in range(6):
        ctx.set_source_rgba(*AMBER[:3], 0.05 * (6 - k)); ctx.rectangle(-30 - k * 26, -2200, 18, 2200); ctx.fill()
    ctx.restore()
    s = 1500
    paddle(ctx, px, py, s, 1.0, rot=th, label="BID", lsize=150)
