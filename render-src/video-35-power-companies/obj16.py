# objects for video 16: household savings as a steel almirah
import math, cairo
from common import *
from fx import *
from fx3 import *

STEEL1 = hexc("9AA8BF"); STEEL2 = hexc("6E7D96"); STEEL3 = hexc("C9D3E2"); STEELIN = hexc("18233A")
PASS_B = hexc("2F5FB8"); POLICY = hexc("EEF1F6"); PENSION = hexc("7FCF9B"); DEED = hexc("F2E3BF"); DEED_D = hexc("C9A96A")
GOLD = hexc("F2B632"); GOLD_D = hexc("B9821A"); SLIP = hexc("F26B5B"); SLIP_D = hexc("B8463A"); WOOD = hexc("8A5A36")

def SCx(ctx, s): ctx.scale(s if abs(s) > 1e-3 else 1e-3, s if abs(s) > 1e-3 else 1e-3)

def _rand(k, s=0):
    v = math.sin(k * 12.9898 + s * 78.233 + 0.5) * 43758.5453
    return v - math.floor(v)

def steel_grad(ctx, x0, y0, x1, y1, a, c1=STEEL1, c2=STEEL2):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *c1[:3], a); g.add_color_stop_rgba(0.5, *mixc(c1, STEEL3, 0.35)[:3], a); g.add_color_stop_rgba(1, *c2[:3], a)
    ctx.set_source(g)

# ------------------------------------------------ small things kept in the drawers
def passbook(ctx, x, y, s, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*PASS_B[:3], a); rrect(ctx, -s * 0.36, -s * 0.5, s * 0.72, s, s * 0.06); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.85 * a); rrect(ctx, -s * 0.22, -s * 0.3, s * 0.44, s * 0.12, s * 0.03); ctx.fill()
    ctx.set_source_rgba(*GOLD[:3], a); ctx.arc(0, s * 0.12, s * 0.12, 0, 6.283); ctx.fill()
    ctx.restore()

def policy_paper(ctx, x, y, s, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*POLICY[:3], a); rrect(ctx, -s * 0.38, -s * 0.5, s * 0.76, s, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*hexc("2FA36B")[:3], a)
    ctx.move_to(0, -s * 0.36); ctx.line_to(s * 0.16, -s * 0.3); ctx.line_to(s * 0.14, -s * 0.08); ctx.line_to(0, s * 0.0); ctx.line_to(-s * 0.14, -s * 0.08); ctx.line_to(-s * 0.16, -s * 0.3); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("AEB8C9")[:3], a)
    for k in range(4): rrect(ctx, -s * 0.28, s * 0.1 + k * s * 0.09, s * (0.56 - 0.1 * (k % 2)), s * 0.035, s * 0.02); ctx.fill()
    ctx.restore()

def pension_slip(ctx, x, y, s, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*PENSION[:3], a); rrect(ctx, -s * 0.45, -s * 0.28, s * 0.9, s * 0.56, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.6 * a); ctx.set_line_width(s * 0.03)
    ctx.move_to(-s * 0.3, s * 0.12); ctx.line_to(-s * 0.1, -s * 0.02); ctx.line_to(s * 0.08, s * 0.04); ctx.line_to(s * 0.3, -s * 0.14); ctx.stroke()
    ctx.restore()

def share_cert(ctx, x, y, s, a, rot=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*hexc("DCE6F7")[:3], a); rrect(ctx, -s * 0.45, -s * 0.32, s * 0.9, s * 0.64, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*PASS_B[:3], a); ctx.set_line_width(s * 0.03); rrect(ctx, -s * 0.38, -s * 0.25, s * 0.76, s * 0.5, s * 0.03); ctx.stroke()
    for k, hgt in enumerate((0.1, 0.18, 0.14, 0.26)):
        ctx.rectangle(-s * 0.22 + k * s * 0.12, s * 0.15 - s * hgt, s * 0.08, s * hgt); ctx.fill()
    ctx.restore()

def deed(ctx, x, y, s, a, rot=0.0):
    """property papers: a rolled deed with a tiny house printed on it"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgba(*DEED[:3], a); rrect(ctx, -s * 0.42, -s * 0.5, s * 0.84, s, s * 0.04); ctx.fill()
    ctx.set_source_rgba(*DEED_D[:3], a); ctx.arc(-s * 0.42, -s * 0.5, s * 0.07, 0, 6.283); ctx.fill(); ctx.arc(s * 0.42, -s * 0.5, s * 0.07, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("8A6A35")[:3], a); ctx.set_line_width(s * 0.035)
    ctx.move_to(-s * 0.18, -s * 0.06); ctx.line_to(0, -s * 0.24); ctx.line_to(s * 0.18, -s * 0.06); ctx.line_to(s * 0.18, s * 0.14); ctx.line_to(-s * 0.18, s * 0.14); ctx.close_path(); ctx.stroke()
    for k in range(2): rrect(ctx, -s * 0.28, s * 0.26 + k * s * 0.09, s * 0.56, s * 0.03, s * 0.015); ctx.fill()
    ctx.set_source_rgba(*SLIP[:3], 0.9 * a); ctx.arc(s * 0.26, s * 0.36, s * 0.08, 0, 6.283); ctx.fill()
    ctx.restore()

def bangles(ctx, x, y, s, a, n=3):
    if a <= 0: return
    for k in range(n):
        cx = x + (k - (n - 1) / 2) * s * 0.42
        ctx.set_source_rgba(*GOLD_D[:3], a); ctx.set_line_width(s * 0.13); ctx.arc(cx, y, s * 0.3, 0, 6.283); ctx.stroke()
        ctx.set_source_rgba(*GOLD[:3], a); ctx.set_line_width(s * 0.08); ctx.arc(cx, y - s * 0.015, s * 0.3, 0, 6.283); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.set_line_width(s * 0.03); ctx.arc(cx, y, s * 0.3, -2.4, -1.5); ctx.stroke()

def loan_tag(ctx, x, y, s, a, swing=0.0, label="OWED", amount=None):
    """a paper slip hanging from a string: what the family owes"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(swing)
    ctx.set_source_rgba(*STEEL3[:3], 0.8 * a); ctx.set_line_width(2.5); ctx.move_to(0, 0); ctx.line_to(0, s * 0.35); ctx.stroke()
    ctx.translate(0, s * 0.35)
    ctx.set_source_rgba(*SLIP[:3], a)
    ctx.move_to(-s * 0.18, 0); ctx.line_to(s * 0.18, 0); ctx.line_to(s * 0.4, s * 0.2); ctx.line_to(s * 0.4, s * 1.0); ctx.line_to(-s * 0.4, s * 1.0); ctx.line_to(-s * 0.4, s * 0.2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*SLIP_D[:3], a); ctx.arc(0, s * 0.14, s * 0.06, 0, 6.283); ctx.fill()
    font(ctx, max(8, int(s * 0.17)), "Black"); text(ctx, label, 0, s * 0.5, A_(WHITE, a), align="center", spacing=1)
    if amount: font(ctx, max(8, int(s * 0.2)), "Black"); rtext(ctx, amount, 0, s * 0.82, A_(WHITE, a), align="center")
    else:
        ctx.set_source_rgba(1, 1, 1, 0.6 * a)
        for k in range(2): rrect(ctx, -s * 0.26, s * 0.62 + k * s * 0.13, s * 0.52, s * 0.05, s * 0.02); ctx.fill()
    ctx.restore()

def folded_clothes(ctx, x, y, w, a, cols=(hexc("D9534F"), hexc("5B8DEF"), hexc("E8C35A"))):
    if a <= 0: return
    for k, c in enumerate(cols):
        ctx.set_source_rgba(*c[:3], a); rrect(ctx, x, y - (k + 1) * w * 0.18, w, w * 0.16, w * 0.05); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.18 * a); ctx.rectangle(x + w * 0.1, y - (k + 1) * w * 0.18 + w * 0.03, w * 0.8, w * 0.025); ctx.fill()

# ------------------------------------------------ one drawer (also used alone, sized by share)
def drawer(ctx, x, y, w, h, o, a, label="", col=STEEL1, contents=None, hi=0.0, lab_a=1.0):
    """front at (x, y, w, h). o = how far it is pulled out (0..1). contents(ctx, cx, top, w, a) draws what sits on the tray."""
    if a <= 0: return
    # the dark slot
    ctx.set_source_rgba(*STEELIN[:3], a); rrect(ctx, x - 4, y - 4, w + 8, h + 8, 8); ctx.fill()
    sc = 1 + 0.08 * o; dy = h * 0.55 * o
    fw, fh = w * sc, h * sc
    fx, fy = x + w / 2 - fw / 2, y + dy + h / 2 - fh / 2
    if o > 0.02:
        # tray: from the slot back edge to the front top edge
        ctx.set_source_rgba(*mixc(STEELIN, STEEL2, 0.55)[:3], a)
        ctx.move_to(x + 6, y + 4); ctx.line_to(x + w - 6, y + 4); ctx.line_to(fx + fw - 4, fy); ctx.line_to(fx + 4, fy); ctx.close_path(); ctx.fill()
        if contents: contents(ctx, x + w / 2, fy, w, a * clamp(o * 1.6))
    if hi > 0: glow(ctx, fx + fw / 2, fy + fh / 2, fw * 0.7, AMBER, 0.35 * hi * a)
    steel_grad(ctx, fx, fy, fx, fy + fh, a, col, mixc(col, STEEL2, 0.6))
    rrect(ctx, fx, fy, fw, fh, 8); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25 * a); ctx.set_line_width(2); rrect(ctx, fx + 3, fy + 3, fw - 6, fh - 6, 6); ctx.stroke()
    # handle
    hw = min(140, fw * 0.3)
    ctx.set_source_rgba(*STEELIN[:3], 0.8 * a); rrect(ctx, fx + fw / 2 - hw / 2, fy + fh * 0.62, hw, max(6, fh * 0.12), 4); ctx.fill()
    ctx.set_source_rgba(*STEEL3[:3], a); rrect(ctx, fx + fw / 2 - hw / 2, fy + fh * 0.6, hw, max(4, fh * 0.08), 4); ctx.fill()
    if label and lab_a > 0 and fh > 34:
        font(ctx, int(min(28, fh * 0.26)), "Black"); text(ctx, label, fx + fw / 2, fy + fh * 0.42, A_(INK, a * lab_a), align="center", spacing=2)

def locker(ctx, x, y, w, h, o, a, t=0.0, hi=0.0):
    """the small inner locker: dial on the door, gold inside"""
    if a <= 0: return
    ctx.set_source_rgba(*STEELIN[:3], a); rrect(ctx, x - 4, y - 4, w + 8, h + 8, 8); ctx.fill()
    if hi > 0: glow(ctx, x + w / 2, y + h / 2, w * 0.9, GOLD, 0.4 * hi * a)
    if o > 0:
        ctx.set_source_rgba(*mixc(STEELIN, STEEL2, 0.35)[:3], a); rrect(ctx, x, y, w, h, 6); ctx.fill()
        bangles(ctx, x + w / 2, y + h * 0.58, min(w, h) * 0.55, a * clamp(o * 1.5))
    # the door swings to the left on its hinge
    cw = w * math.cos(o * 1.75)
    xe = x + cw
    steel_grad(ctx, x, y, x + w, y + h, a, STEEL1 if cw > 0 else STEEL2, STEEL2)
    ext = h * 0.1 * math.sin(o * 1.75)
    ctx.move_to(x, y); ctx.line_to(xe, y - ext); ctx.line_to(xe, y + h + ext); ctx.line_to(x, y + h); ctx.close_path(); ctx.fill()
    if cw > w * 0.3:
        cx, cy = x + cw * 0.5, y + h / 2; r = min(cw, h) * 0.22
        ctx.set_source_rgba(*STEELIN[:3], a); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*STEEL3[:3], a); ctx.arc(cx, cy, r * 0.7, 0, 6.283); ctx.fill()
        ang = t * 0.0 + o * 9
        ctx.set_source_rgba(*STEELIN[:3], a); ctx.set_line_width(3); ctx.move_to(cx, cy); ctx.line_to(cx + r * 0.6 * math.cos(ang), cy + r * 0.6 * math.sin(ang)); ctx.stroke()

def almirah(ctx, cx, base, w, h, a, t=0.0, door=0.0, d_money=0.0, d_prop=0.0, lock_o=0.0, slip_a=0.0, slip_sw=0.0,
            hi_money=0.0, hi_prop=0.0, hi_lock=0.0, hi_slip=0.0, labels=1.0, money_items=None, prop_items=None):
    """a two-door steel almirah. door: 0 closed .. 1 wide open."""
    if a <= 0: return
    x0, top = cx - w / 2, base - h
    # shadow and feet
    ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.save(); ctx.translate(cx, base + 14); ctx.scale(w * 0.62, 18); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*STEEL2[:3], a)
    for fx in (x0 + 20, x0 + w - 44): rrect(ctx, fx, base - 4, 24, 16, 4); ctx.fill()
    # body
    steel_grad(ctx, x0, top, x0 + w, top, a)
    rrect(ctx, x0, top, w, h, 14); ctx.fill()
    m = 22
    ix0, iy0, iw, ih = x0 + m, top + m, w - 2 * m, h - 2 * m
    ctx.set_source_rgba(*STEELIN[:3], a); rrect(ctx, ix0, iy0, iw, ih, 8); ctx.fill()
    if door > 0.02:
        # inside: top shelf with locker and clothes, two drawers, bottom shelf
        ctx.set_source_rgba(*STEEL2[:3], a)
        for fy in (0.30, 0.78): ctx.rectangle(ix0, iy0 + ih * fy, iw, 8); ctx.fill()
        folded_clothes(ctx, ix0 + iw * 0.55, iy0 + ih * 0.3, iw * 0.36, a)
        folded_clothes(ctx, ix0 + iw * 0.1, iy0 + ih * 0.78 + 2 + ih * 0.0 + ih * 0.2, iw * 0.34, a, (hexc("8D6CC9"), hexc("2FA36B")))
        folded_clothes(ctx, ix0 + iw * 0.55, iy0 + ih * 0.98, iw * 0.34, a, (hexc("E07B53"), hexc("C9D3E2")))
        locker(ctx, ix0 + iw * 0.08, iy0 + ih * 0.06, iw * 0.38, ih * 0.21, lock_o, a, t, hi_lock)
        dh = ih * 0.17
        # draw the lower drawer first so the upper tray sits over it
        drawer(ctx, ix0 + iw * 0.05, iy0 + ih * 0.56, iw * 0.9, dh, d_prop, a, "HOUSE & LAND", contents=prop_items, hi=hi_prop, lab_a=labels)
        drawer(ctx, ix0 + iw * 0.05, iy0 + ih * 0.35, iw * 0.9, dh, d_money, a, "MONEY", contents=money_items, hi=hi_money, lab_a=labels)
    # doors swing out on their hinges at the two outer edges
    ang = door * 1.95
    for side in (-1, 1):
        hx = x0 if side < 0 else x0 + w
        pw = (w / 2) * math.cos(ang)
        ex = hx - side * pw
        ext = h * 0.07 * math.sin(ang)
        inner = pw < 0
        c1 = STEEL1 if not inner else mixc(STEEL2, STEELIN, 0.3)
        steel_grad(ctx, min(hx, ex), top, max(hx, ex) + 1, top, a, c1, STEEL2)
        ctx.move_to(hx, top); ctx.line_to(ex, top - ext); ctx.line_to(ex, base + ext); ctx.line_to(hx, base); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*STEELIN[:3], 0.5 * a); ctx.set_line_width(2); ctx.move_to(hx, top); ctx.line_to(ex, top - ext); ctx.line_to(ex, base + ext); ctx.line_to(hx, base); ctx.stroke()
        if abs(pw) > w * 0.12 and not inner:
            # vents near the top and a handle by the meeting edge
            ctx.set_source_rgba(*STEELIN[:3], 0.55 * a)
            for k in range(3):
                vy = top + 50 + k * 22
                ctx.move_to(hx - side * abs(pw) * 0.25, vy); ctx.line_to(hx - side * abs(pw) * 0.75, vy + (ext * 0.2)); ctx.set_line_width(6); ctx.stroke()
            hxp = ex + side * 22
            ctx.set_source_rgba(*STEEL3[:3], a); rrect(ctx, hxp - 6, top + h * 0.45, 12, 90, 6); ctx.fill()
            if side > 0:
                ctx.set_source_rgba(*STEELIN[:3], a); ctx.arc(hxp, top + h * 0.45 + 120, 7, 0, 6.283); ctx.fill()
        if side > 0 and slip_a > 0 and inner:
            loan_tag(ctx, (hx + ex) / 2, top + h * 0.28, 110, a * slip_a, swing=slip_sw, label="LOANS")
            if hi_slip > 0: glow(ctx, (hx + ex) / 2, top + h * 0.38, 120, SLIP, 0.4 * hi_slip * a)
    if slip_a > 0 and door < 0.5:
        # tucked in the door gap when it is closed
        loan_tag(ctx, cx + 8, top + h * 0.32, 80, a * slip_a, swing=slip_sw + 0.15, label="LOANS")

# ------------------------------------------------ a grid of 100 one-rupee tokens (out of every 100 rupees)
def hundred(ctx, x, y, cell, a, cols, t=0.0, lift=None, reveal=1.0):
    """cols: function k -> colour or None. lift: function k -> (dx, dy, alpha)"""
    for k in range(100):
        i, j = k % 10, k // 10
        q = clamp((reveal * 130 - k) / 30)
        if q <= 0: continue
        c = cols(k)
        cx = x + i * cell + cell / 2; cy = y + j * cell + cell / 2; al = a
        if lift:
            dx, dy, al2 = lift(k); cx += dx; cy += dy; al *= al2
        if al <= 0: continue
        r = cell * 0.42 * eback(q)
        ctx.set_source_rgba(*c[:3], al); ctx.arc(cx, cy, r, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.22 * al); ctx.set_line_width(2); ctx.arc(cx, cy, r * 0.7, 0, 6.283); ctx.stroke()

# ------------------------------------------------ nineteenth transition: a drawer slides shut on the old scene, the new one is pulled out
def drawer_cover(ctx, old, new, p):
    background(ctx, 0)
    if p < 0.5:
        q = eio(p / 0.5)
        # old scene becomes a drawer front that is pushed back in: it shrinks and slides up into a dark slot
        ctx.set_source_rgba(*STEELIN[:3], 1); ctx.rectangle(0, 0, W, H); ctx.fill()
        s = mix(1.0, 0.82, q); dy = mix(0, -60, q)
        ctx.save(); ctx.translate(W / 2, H / 2 + dy); ctx.scale(s, s); ctx.translate(-W / 2, -H / 2)
        ctx.set_source(old); ctx.paint_with_alpha(1 - 0.5 * q)
        ctx.restore()
        # steel frame closing in from top and bottom
        fh = H * 0.5 * q
        steel_grad(ctx, 0, 0, 0, fh, 1); ctx.rectangle(0, 0, W, fh); ctx.fill()
        steel_grad(ctx, 0, H - fh, 0, H, 1, STEEL2, STEEL1); ctx.rectangle(0, H - fh, W, fh); ctx.fill()
        _handle(ctx, H / 2 - 30 + (1 - q) * -H * 0.5 + q * 0, q)
    else:
        q = eio((p - 0.5) / 0.5)
        ctx.save(); ctx.translate(W / 2, H / 2); s = mix(0.86, 1.0, q); ctx.scale(s, s); ctx.translate(-W / 2, -H / 2 + mix(80, 0, q))
        ctx.set_source(new); ctx.paint(); ctx.restore()
        fh = H * 0.5 * (1 - q)
        steel_grad(ctx, 0, 0, 0, fh, 1); ctx.rectangle(0, 0, W, fh); ctx.fill()
        steel_grad(ctx, 0, H - fh, 0, H, 1, STEEL2, STEEL1); ctx.rectangle(0, H - fh, W, fh); ctx.fill()
        _handle(ctx, H / 2 - 30 - q * H * 0.5, 1 - q)

def _handle(ctx, y, a):
    if a <= 0: return
    ctx.set_source_rgba(*STEELIN[:3], 0.7 * a); rrect(ctx, W / 2 - 160, y + 20, 320, 26, 12); ctx.fill()
    ctx.set_source_rgba(*STEEL3[:3], a); rrect(ctx, W / 2 - 160, y + 14, 320, 20, 10); ctx.fill()

# ------------------------------------------------ money flowing out of the money drawer to the economy
def flow_dots(ctx, pts, t, a, n=10, col=AMBER2, speed=0.45, r=8, seed=0):
    """small rupee tokens moving along a polyline"""
    if a <= 0 or len(pts) < 2: return
    segs = []; tot = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d = math.hypot(x2 - x1, y2 - y1); segs.append((x1, y1, x2, y2, d)); tot += d
    for k in range(n):
        u = (t * speed + k / n + seed * 0.13) % 1
        dist = u * tot
        for x1, y1, x2, y2, d in segs:
            if dist <= d:
                f = dist / d; x, y = mix(x1, x2, f), mix(y1, y2, f); break
            dist -= d
        al = a * clamp(u * 6) * clamp((1 - u) * 6)
        ctx.set_source_rgba(*col[:3], al); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.3 * al); ctx.arc(x, y, r * 0.55, 0, 6.283); ctx.set_line_width(1.5); ctx.stroke()

def road_icon(ctx, x, y, s, a, p=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("3A4660")[:3], a)
    ctx.move_to(x - s * 0.15, y - s * 0.5); ctx.line_to(x + s * 0.15, y - s * 0.5); ctx.line_to(x + s * 0.5, y + s * 0.5); ctx.line_to(x - s * 0.5, y + s * 0.5); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*GOLD[:3], a)
    for k in range(4):
        f = k / 4
        if f > p: break
        yy = y - s * 0.45 + f * s * 0.9; ww = s * (0.02 + 0.05 * f)
        ctx.rectangle(x - ww / 2, yy, ww, s * 0.12); ctx.fill()

def bond_paper(ctx, x, y, s, a, label="BOND", col=hexc("DCE6F7")):
    if a <= 0: return
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - s * 0.5, y - s * 0.32, s, s * 0.64, s * 0.05); ctx.fill()
    ctx.set_source_rgba(*INK[:3], 0.8 * a); ctx.set_line_width(2); ctx.set_dash([6, 5])
    ctx.move_to(x + s * 0.22, y - s * 0.32); ctx.line_to(x + s * 0.22, y + s * 0.32); ctx.stroke(); ctx.set_dash([])
    font(ctx, max(8, int(s * 0.16)), "Black"); text(ctx, label, x - s * 0.12, y + s * 0.06, A_(INK, a), align="center", spacing=1)
