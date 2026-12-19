import math, cairo
from common import *
from fx import *
from fx3 import any_flag

PLASTIC = hexc("EEF1F6"); PLASTIC_D = hexc("C3CAD6"); PLASTIC_DD = hexc("8E98AA")
PIN = hexc("D9B45A"); PIN_D = hexc("9C7B2E")
USD = hexc("5FAE6E"); EUR = hexc("4C7BD9"); CNY = hexc("E05A4F"); JPY = hexc("E6E9EF"); GBP = hexc("9C6ADE")
OTHER = hexc("7F8DA8"); CAD = hexc("D94848"); AUDC = hexc("3BB3A8"); INR = hexc("F5A524"); BRL = hexc("2FA66A")

def SCx(ctx, s):
    s = max(abs(s), 1e-4); ctx.scale(s, s)

def _rand(k, s=0):
    v = math.sin(k * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)

# ------------------------------------------------------------------ small flags drawn in code
def eu_flag(ctx, cx, cy, r, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2A4FB8")[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("FFD84A")[:3], a)
    for k in range(12):
        an = k / 12 * 6.283
        ctx.arc(cx + math.cos(an) * r * 0.6, cy + math.sin(an) * r * 0.6, r * 0.075, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

def ca_flag(ctx, cx, cy, r, a=1.0):
    if a <= 0: return
    ctx.save(); ctx.arc(cx, cy, r, 0, 6.283); ctx.clip()
    ctx.set_source_rgba(*hexc("D52B1E")[:3], a); ctx.rectangle(cx - r, cy - r, 2 * r, 2 * r); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.rectangle(cx - r * 0.5, cy - r, r, 2 * r); ctx.fill()
    ctx.set_source_rgba(*hexc("D52B1E")[:3], a)
    s = r * 0.32
    ctx.move_to(cx, cy - s * 1.2); ctx.line_to(cx + s * 0.35, cy - s * 0.5); ctx.line_to(cx + s, cy - s * 0.7); ctx.line_to(cx + s * 0.7, cy + s * 0.1)
    ctx.line_to(cx + s * 0.15, cy + s * 0.5); ctx.line_to(cx + s * 0.1, cy + s * 1.1); ctx.line_to(cx - s * 0.1, cy + s * 1.1); ctx.line_to(cx - s * 0.15, cy + s * 0.5)
    ctx.line_to(cx - s * 0.7, cy + s * 0.1); ctx.line_to(cx - s, cy - s * 0.7); ctx.line_to(cx - s * 0.35, cy - s * 0.5); ctx.close_path(); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

def au_flag(ctx, cx, cy, r, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("1F2E7A")[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a)
    for (dx, dy, rr) in ((0.35, 0.35, 0.11), (0.5, -0.2, 0.08), (0.2, -0.45, 0.08), (0.65, 0.1, 0.06), (-0.4, 0.45, 0.13)):
        ctx.arc(cx + dx * r, cy + dy * r, rr * r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("C8102E")[:3], a); ctx.rectangle(cx - r * 0.75, cy - r * 0.35, r * 0.75, r * 0.12); ctx.fill()
    ctx.rectangle(cx - r * 0.43, cy - r * 0.7, r * 0.12, r * 0.75); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(2); ctx.arc(cx, cy, r, 0, 6.283); ctx.stroke()

def cflag(ctx, code, cx, cy, r, a=1.0):
    if code == "eu": eu_flag(ctx, cx, cy, r, a)
    elif code == "ca": ca_flag(ctx, cx, cy, r, a)
    elif code == "au": au_flag(ctx, cx, cy, r, a)
    else: any_flag(ctx, code, cx, cy, r, a)

# ------------------------------------------------------------------ pins and holes for each plug type
# shapes are in a unit box centred on 0, about -0.5..0.5
PINS = {
    "IN": [("round", -0.22, 0.2, 0.09), ("round", 0.22, 0.2, 0.09), ("round", 0.0, -0.22, 0.12)],
    "UK": [("rect", 0.0, -0.24, 0.09, 0.22), ("rect", -0.24, 0.18, 0.2, 0.09), ("rect", 0.24, 0.18, 0.2, 0.09)],
    "US": [("rect", -0.17, 0.0, 0.07, 0.3), ("rect", 0.17, 0.0, 0.07, 0.3)],
    "JP": [("rect", -0.17, 0.0, 0.07, 0.3), ("rect", 0.17, 0.0, 0.07, 0.3)],
    "BR": [("round", -0.22, 0.05, 0.07), ("round", 0.22, 0.05, 0.07), ("round", 0.0, -0.18, 0.07)],
    "EU": [("round", -0.18, 0.0, 0.08), ("round", 0.18, 0.0, 0.08)],
}

def holes(ctx, cx, cy, s, kind, a, col=INK):
    ctx.set_source_rgba(*col[:3], a)
    for sh in PINS[kind]:
        if sh[0] == "round": ctx.new_path(); ctx.arc(cx + sh[1] * s, cy + sh[2] * s, sh[3] * s, 0, 6.283); ctx.fill()
        else: rrect(ctx, cx + (sh[1] - sh[3] / 2) * s, cy + (sh[2] - sh[4] / 2) * s, sh[3] * s, sh[4] * s, sh[3] * s * 0.3); ctx.fill()

def socket(ctx, cx, cy, s, kind, a=1.0, glow_=0.0, label=None):
    """a wall socket plate, s = plate size"""
    if a <= 0: return
    if glow_ > 0: glow(ctx, cx, cy, s * 1.1, AMBER, 0.35 * glow_ * a)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, cx - s / 2 + 6, cy - s / 2 + 8, s, s, s * 0.14); ctx.fill()
    ctx.set_source_rgba(*PLASTIC[:3], a); rrect(ctx, cx - s / 2, cy - s / 2, s, s, s * 0.14); ctx.fill()
    ctx.set_source_rgba(*PLASTIC_D[:3], a); ctx.set_line_width(3); rrect(ctx, cx - s * 0.38, cy - s * 0.38, s * 0.76, s * 0.76, s * 0.1); ctx.stroke()
    holes(ctx, cx, cy, s * 0.7, kind, a, col=hexc("2A3346"))
    if label:
        font(ctx, max(14, int(s * 0.16)), "Black"); text(ctx, label, cx, cy + s / 2 + s * 0.24, A_(WHITE, a), align="center", spacing=2)

def pins_up(ctx, cx, top, s, kind, a, ext=1.0):
    """pins sticking up out of a body whose top edge is at y=top; ext 0..1"""
    if ext <= 0 or a <= 0: return
    L = s * 0.32 * ext
    for sh in PINS[kind]:
        x = cx + sh[1] * s * 0.9
        if sh[0] == "round":
            w = sh[3] * 2 * s * 0.9
            ctx.set_source_rgba(*PIN[:3], a); rrect(ctx, x - w / 2, top - L, w, L, w / 2); ctx.fill()
            ctx.set_source_rgba(*PIN_D[:3], a); ctx.rectangle(x - w / 2, top - L * 0.25, w, L * 0.25); ctx.fill()
        else:
            w = max(sh[3], sh[4] * 0.45) * s * 0.9
            ctx.set_source_rgba(*PIN[:3], a); rrect(ctx, x - w / 2, top - L, w, L, 3); ctx.fill()
            ctx.set_source_rgba(*PIN_D[:3], a); ctx.rectangle(x - w / 2, top - L * 0.25, w, L * 0.25); ctx.fill()

def plug(ctx, cx, cy, s, kind, a=1.0, rot=0.0, col=None, cable=True, label=None):
    """a country plug, pins pointing up; (cx, cy) is the body centre"""
    if a <= 0: return
    col = col or PLASTIC
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    if cable:
        ctx.set_source_rgba(*PLASTIC_DD[:3], a); ctx.set_line_width(s * 0.12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(0, s * 0.4); ctx.curve_to(0, s * 0.9, s * 0.4, s * 1.0, s * 0.3, s * 1.5); ctx.stroke()
    pins_up(ctx, 0, -s * 0.38, s, kind, a)
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, -s * 0.42, -s * 0.4, s * 0.84, s * 0.8, s * 0.16); ctx.fill()
    ctx.set_source_rgba(*mixc(col, INK, 0.25)[:3], a); rrect(ctx, -s * 0.42, s * 0.18, s * 0.84, s * 0.22, s * 0.1); ctx.fill()
    if label:
        font(ctx, int(s * 0.26), "Black"); rtext(ctx, label, 0, s * 0.02, A_(INK, a), align="center")
    ctx.restore()

def adapter(ctx, cx, cy, s, a=1.0, t=0.0, kind="IN", ext=1.0, label="$", glow_=0.0, rot=0.0, lab_col=None):
    """the universal travel adapter: front face with a socket, pins up top of the chosen kind"""
    if a <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    if glow_ > 0: glow(ctx, 0, 0, s * 1.4, USD, 0.35 * glow_ * a)
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, -s * 0.6 + 10, -s * 0.5 + 14, s * 1.2, s, s * 0.16); ctx.fill()
    pins_up(ctx, 0, -s * 0.5, s, kind, a, ext)
    # top face (slight perspective)
    ctx.set_source_rgba(*mixc(PLASTIC, WHITE, 0.4)[:3], a)
    ctx.move_to(-s * 0.6, -s * 0.38); ctx.line_to(-s * 0.48, -s * 0.52); ctx.line_to(s * 0.48, -s * 0.52); ctx.line_to(s * 0.6, -s * 0.38); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*PLASTIC[:3], a); rrect(ctx, -s * 0.6, -s * 0.42, s * 1.2, s * 0.92, s * 0.14); ctx.fill()
    ctx.set_source_rgba(*PLASTIC_D[:3], a); rrect(ctx, -s * 0.6, s * 0.3, s * 1.2, s * 0.2, s * 0.1); ctx.fill()
    # slider on the side that picks the pins
    ctx.set_source_rgba(*hexc("2A3346")[:3], a); rrect(ctx, -s * 0.56, -s * 0.3, s * 0.06, s * 0.5, s * 0.03); ctx.fill()
    sy = -s * 0.25 + (["IN", "UK", "US", "EU", "BR", "JP"].index(kind) % 4) * s * 0.12
    ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, -s * 0.585, sy, s * 0.12, s * 0.07, s * 0.02); ctx.fill()
    # universal socket face
    ctx.set_source_rgba(*mixc(PLASTIC, PLASTIC_D, 0.4)[:3], a); rrect(ctx, -s * 0.36, -s * 0.3, s * 0.72, s * 0.56, s * 0.1); ctx.fill()
    ctx.set_source_rgba(*hexc("2A3346")[:3], a)
    for (x, y, w, h) in ((-0.2, -0.16, 0.06, 0.22), (0.14, -0.16, 0.06, 0.22), (-0.04, -0.24, 0.08, 0.12)):
        rrect(ctx, x * s, y * s, w * s, h * s, 0.02 * s); ctx.fill()
    for (x, y) in ((-0.17, 0.1), (0.17, 0.1)):
        ctx.new_path(); ctx.arc(x * s, y * s, 0.045 * s, 0, 6.283); ctx.fill()
    if label:
        lc = lab_col or USD
        ctx.set_source_rgba(*lc[:3], a); ctx.new_path(); ctx.arc(s * 0.42, s * 0.36, s * 0.17, 0, 6.283); ctx.fill()
        font(ctx, int(s * 0.2), "Black"); rtext(ctx, label, s * 0.42, s * 0.43, A_(WHITE, a), align="center")
    # small LED
    on = 0.6 + 0.4 * math.sin(t * 4)
    ctx.set_source_rgba(*USD[:3], a * on); ctx.new_path(); ctx.arc(-s * 0.42, s * 0.38, s * 0.03, 0, 6.283); ctx.fill()
    ctx.restore()

def spark(ctx, x, y, s, p, a=1.0, col=AMBER2):
    """little electric spark burst, p 0..1"""
    if p <= 0 or p >= 1 or a <= 0: return
    ctx.set_source_rgba(*col[:3], a * (1 - p)); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(8):
        an = k / 8 * 6.283 + 0.3
        r0 = s * (0.2 + 0.6 * p); r1 = r0 + s * 0.35 * (1 - p)
        ctx.move_to(x + math.cos(an) * r0, y + math.sin(an) * r0)
        ctx.line_to(x + math.cos(an + 0.15) * (r0 + r1) / 2, y + math.sin(an + 0.15) * (r0 + r1) / 2)
        ctx.line_to(x + math.cos(an) * r1, y + math.sin(an) * r1); ctx.stroke()
    glow(ctx, x, y, s, col, 0.4 * a * (1 - p))

def cur_coin(ctx, x, y, r, sym, col, a=1.0, tcol=None):
    if a <= 0: return
    ctx.set_source_rgba(0, 0, 0, 0.25 * a); ctx.new_path(); ctx.arc(x + 3, y + 4, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); ctx.new_path(); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(max(1.5, r * 0.08)); ctx.new_path(); ctx.arc(x, y, r * 0.8, 0, 6.283); ctx.stroke()
    font(ctx, int(r * (0.95 if len(sym) == 1 else 0.62)), "Black"); rtext(ctx, sym, x, y + r * 0.34, A_(tcol or WHITE, a), align="center")

def trade_tile(ctx, x, y, w, c1, c2, a=1.0, split=1.0):
    """one trade = two currencies; drawn as a square cut on the diagonal"""
    if a <= 0: return
    ctx.set_source_rgba(*c1[:3], a); ctx.move_to(x, y); ctx.line_to(x + w, y); ctx.line_to(x, y + w); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*c2[:3], a); ctx.move_to(x + w + 3 * split, y + 3 * split); ctx.line_to(x + w + 3 * split, y + w + 3 * split); ctx.line_to(x + 3 * split, y + w + 3 * split); ctx.close_path(); ctx.fill()

def note_bundle(ctx, x, y, w, h, col, a=1.0, sym=None):
    if a <= 0: return
    ctx.set_source_rgba(*mixc(col, INK, 0.3)[:3], a); rrect(ctx, x, y + 3, w, h, 6); ctx.fill()
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x, y, w, h - 3, 6); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.75 * a); ctx.rectangle(x + w * 0.44, y, w * 0.12, h - 3); ctx.fill()
    if sym and h > 26:
        font(ctx, int(min(h * 0.6, 34)), "Black"); rtext(ctx, sym, x + w * 0.2, y + h * 0.5 + min(h * 0.6, 34) * 0.35, A_(WHITE, a * 0.9), align="center")

def travel_case(ctx, cx, base, w, h, a=1.0, open_=0.0, bands=(), fill=1.0, label=None, t=0.0):
    """a hard-shell suitcase seen from the front; open_ lifts the lid up and shows bands of note bundles.
    bands = [(frac, col, sym)] from bottom; fill 0..1 grows them"""
    if a <= 0: return
    x0 = cx - w / 2; top = base - h
    ctx.set_source_rgba(0, 0, 0, 0.3 * a); rrect(ctx, x0 + 10, top + 14, w, h, 26); ctx.fill()
    # inside (visible when open)
    if open_ > 0:
        ctx.set_source_rgba(*hexc("3D5A88")[:3], a); rrect(ctx, x0, top, w, h, 26); ctx.fill()
        ctx.set_source_rgba(*hexc("1B2742")[:3], a); rrect(ctx, x0 + 12, top + 12, w - 24, h - 24, 18); ctx.fill()
        iy = base - 30; ih = h - 60
        for k, (fr, col, sym) in enumerate(bands):
            hh = ih * fr * fill
            if hh < 0.5: continue
            iy -= hh
            for j in range(max(1, int(hh // 34))):
                bh = hh / max(1, int(hh // 34))
                note_bundle(ctx, x0 + 30, iy + j * bh, w - 60, bh - 2, col, a * open_, sym if j == 0 else None)
        # lid tipped back on two hinges, seen edge-on just above the case
        lift = 26 * open_
        ctx.set_source_rgba(*hexc("2A3346")[:3], a); ctx.set_line_width(6)
        for hx in (x0 + w * 0.2, x0 + w * 0.8):
            ctx.move_to(hx, top + 4); ctx.line_to(hx, top - lift); ctx.stroke()
        ctx.set_source_rgba(*hexc("4E6DA0")[:3], a); rrect(ctx, x0 - 6, top - lift - 22, w + 12, 22, 9); ctx.fill()
    else:
        ctx.set_source_rgba(*hexc("3D5A88")[:3], a); rrect(ctx, x0, top, w, h, 26); ctx.fill()
        ctx.set_source_rgba(*hexc("4E6DA0")[:3], a)
        for k in range(4): rrect(ctx, x0 + w * (0.14 + 0.2 * k), top + 20, w * 0.08, h - 40, 10); ctx.fill()
        ctx.set_source_rgba(*hexc("2A3346")[:3], a); ctx.set_line_width(8)
        rrect(ctx, cx - w * 0.16, top - 46, w * 0.32, 56, 18); ctx.stroke()
        ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, cx - 26, top + h * 0.45, 52, 30, 6); ctx.fill()
    if label:
        font(ctx, 24, "Black"); text(ctx, label, cx, base + 46, A_(WHITE, a), align="center", spacing=3)

def speech(ctx, x, y, s, txt, a=1.0, col=WHITE, tcol=None, tail=1):
    if a <= 0: return
    font(ctx, int(s), "Black"); w = text_w(ctx, txt) + s * 1.2; h = s * 1.8
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2); ctx.fill()
    ctx.move_to(x - tail * w * 0.15, y + h / 2 - 2); ctx.line_to(x - tail * w * 0.3, y + h / 2 + s * 0.7); ctx.line_to(x - tail * w * 0.02, y + h / 2 - 2); ctx.close_path(); ctx.fill()
    text(ctx, txt, x, y + s * 0.36, A_(tcol or INK, a), align="center")

def gavel(ctx, x, y, s, a=1.0, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*hexc("8A5A33")[:3], a); rrect(ctx, -s * 0.06, -s * 0.1, s * 0.12, s * 0.9, s * 0.05); ctx.fill()
    ctx.set_source_rgba(*hexc("6B4426")[:3], a); rrect(ctx, -s * 0.4, -s * 0.34, s * 0.8, s * 0.3, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*hexc("C99A5A")[:3], a); ctx.rectangle(-s * 0.3, -s * 0.34, s * 0.06, s * 0.3); ctx.fill(); ctx.rectangle(s * 0.24, -s * 0.34, s * 0.06, s * 0.3); ctx.fill()
    ctx.restore()

def open_gate(ctx, cx, base, s, o, a=1.0):
    """two gate leaves that swing open (o 0..1)"""
    if a <= 0: return
    ctx.set_source_rgba(*hexc("AEB8C9")[:3], a)
    for sg in (-1, 1):
        px = cx + sg * s * 0.6
        ctx.rectangle(px - 6, base - s * 1.1, 12, s * 1.1); ctx.fill()
        w = s * 0.55 * (1 - 0.8 * o)
        ctx.set_line_width(5)
        for k in range(5):
            xx = px - sg * w * (k + 0.5) / 5
            ctx.move_to(xx, base - 10); ctx.line_to(xx, base - s * 0.85); ctx.stroke()
        ctx.move_to(px, base - s * 0.2); ctx.line_to(px - sg * w, base - s * 0.2); ctx.stroke()
        ctx.move_to(px, base - s * 0.8); ctx.line_to(px - sg * w, base - s * 0.8); ctx.stroke()

def snail(ctx, x, base, s, a=1.0, t=0.0):
    if a <= 0: return
    b = math.sin(t * 3) * s * 0.03
    ctx.set_source_rgba(*hexc("C9D1DE")[:3], a)
    ctx.move_to(x - s * 0.9, base); ctx.curve_to(x - s * 0.9, base - s * 0.25, x + s * 0.6, base - s * 0.28, x + s * 0.9, base - s * 0.15 + b)
    ctx.curve_to(x + s * 1.05, base - s * 0.5, x + s * 1.25, base - s * 0.5, x + s * 1.2, base - s * 0.05); ctx.line_to(x - s * 0.9, base); ctx.close_path(); ctx.fill()
    ctx.set_line_width(s * 0.04); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (0.05, 0.18):
        ctx.move_to(x + s * 1.1, base - s * 0.35); ctx.line_to(x + s * (1.1 + dx), base - s * 0.62); ctx.stroke()
    ctx.set_source_rgba(*AMBER[:3], a); ctx.new_path(); ctx.arc(x - s * 0.05, base - s * 0.48, s * 0.42, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("B87A12")[:3], a); ctx.set_line_width(s * 0.06)
    ctx.new_path()
    for k in range(60):
        u = k / 59; an = u * 4.2 * math.pi; r = s * 0.36 * (1 - u * 0.85)
        px, py = x - s * 0.05 + math.cos(an) * r, base - s * 0.48 + math.sin(an) * r
        (ctx.move_to if k == 0 else ctx.line_to)(px, py)
    ctx.stroke()

def oil_barrel(ctx, cx, base, s, a=1.0, tag="$"):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("2F3A52")[:3], a); rrect(ctx, cx - s * 0.36, base - s, s * 0.72, s, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*hexc("49587A")[:3], a)
    for k in (0.22, 0.52, 0.82): ctx.rectangle(cx - s * 0.36, base - s * k, s * 0.72, s * 0.05); ctx.fill()
    ctx.set_source_rgba(*hexc("1C2333")[:3], a); ctx.new_path(); ctx.arc(cx, base - s * 0.62, s * 0.1, 0, 6.283); ctx.fill()
    if tag:
        tx, ty = cx + s * 0.38, base - s * 0.75
        ctx.set_source_rgba(*WHITE[:3], 0.7 * a); ctx.set_line_width(2); ctx.move_to(cx + s * 0.2, base - s * 0.98); ctx.line_to(tx, ty - 6); ctx.stroke()
        ctx.set_source_rgba(*USD[:3], a); rrect(ctx, tx - 6, ty - 22, s * 0.36, 44, 8); ctx.fill()
        font(ctx, 28, "Black"); text(ctx, tag, tx + s * 0.18 - 6, ty + 10, A_(WHITE, a), align="center")

def bank_vault_ring(ctx, cx, cy, r, a=1.0):
    pass

def plug_mask_path(ctx, cx, cy, s):
    """outline of the adapter's face: a rounded square, used as a growing window"""
    rrect(ctx, cx - s / 2, cy - s / 2, s, s, s * 0.18)

def plug_cover(ctx, old, new, p):
    """transition: an adapter face plugs in; the new scene opens through its socket window"""
    ctx.set_source(old); ctx.paint()
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.55 * clamp(p * 2)); ctx.paint()
    # phase 1: the adapter flies in and sits in the middle
    q = clamp(p / 0.45); r = clamp((p - 0.45) / 0.55)
    cx, cy = W / 2, H / 2
    s0 = 320
    if r <= 0:
        x = mix(W + 400, cx, eo3(q))
        adapter(ctx, x, cy, s0, 1.0, p * 6, kind="IN", label="$", rot=(1 - q) * 0.4)
        if q > 0.85: spark(ctx, cx, cy - s0 * 0.6, 200, (q - 0.85) / 0.15)
    else:
        sz = mix(s0 * 0.7, W * 2.4, eio(r))
        ctx.save(); plug_mask_path(ctx, cx, cy, sz); ctx.clip()
        ctx.set_source(new); ctx.paint(); ctx.restore()
        ctx.set_source_rgba(*AMBER[:3], 1 - r); ctx.set_line_width(14); plug_mask_path(ctx, cx, cy, sz); ctx.stroke()
        if r < 0.3:
            ctx.save(); ctx.translate(cx, cy); SCx(ctx, 1 + r * 3); ctx.translate(-cx, -cy)
            adapter(ctx, cx, cy, s0, 1 - r / 0.3, p * 6, kind="IN", label="$")
            ctx.restore()
