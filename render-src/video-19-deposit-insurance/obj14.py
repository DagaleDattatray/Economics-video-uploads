"""video 14 objects: a grain cart pushed up a slope (too many hands), plots split by inheritance,
football ground for scale, tools a small farm cannot afford, village-to-town road, furrow transition."""
import math, cairo
from common import *

SOIL = hexc("6B4A2E"); SOIL_D = hexc("4A3220"); CROP = hexc("5FAE4E"); CROP_D = hexc("3F8A3A"); WHEAT = hexc("E3C066")
WOOD = hexc("9A6A3C"); WOOD_D = hexc("6E4A28"); SACK = hexc("D9C39A"); SACK_D = hexc("B49C70")
SKIN = hexc("C99A72"); SHIRTS = (hexc("5B8DEF"), hexc("F0656A"), hexc("3CC8B4"), hexc("D9B24A"), hexc("9B7BE0"), hexc("E07FB0"))

def SCx(ctx, sx, sy=None):
    sy = sx if sy is None else sy
    ctx.scale(sx if abs(sx) > 1e-3 else 1e-3, sy if abs(sy) > 1e-3 else 1e-3)

def slope(ctx, x0, y0, x1, y1, a=1.0, col=None):
    """ground: a slope from (x0,y0) up to (x1,y1), filled down to the bottom of the frame"""
    if a <= 0: return
    col = col or hexc("33452F")
    ctx.move_to(x0 - 400, y0); ctx.line_to(x0, y0); ctx.line_to(x1, y1); ctx.line_to(x1 + 600, y1); ctx.line_to(x1 + 600, H + 300); ctx.line_to(x0 - 400, H + 300); ctx.close_path()
    g = cairo.LinearGradient(0, y1, 0, H); g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *mixc(col, INK, 0.5)[:3], a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*hexc("6E8B4E")[:3], a); ctx.set_line_width(5)
    ctx.move_to(x0 - 400, y0); ctx.line_to(x0, y0); ctx.line_to(x1, y1); ctx.line_to(x1 + 600, y1); ctx.stroke()

def cart(ctx, x, y, s, ang, a=1.0, roll=0.0, load=1.0):
    """two-wheeled grain cart. (x,y) is the ground point under the axle; ang = slope angle (radians, up to the right)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-ang)
    r = s * 0.42
    # bed and sacks
    ctx.set_source_rgba(*WOOD[:3], a); rrect(ctx, -s * 1.1, -r - s * 0.62, s * 2.2, s * 0.34, s * 0.05); ctx.fill()
    ctx.set_source_rgba(*WOOD_D[:3], a); ctx.rectangle(-s * 1.1, -r - s * 0.32, s * 2.2, s * 0.06); ctx.fill()
    for k in range(5):
        if k >= int(5 * load + 0.5): break
        sx = -s * 0.85 + k * s * 0.42; sy = -r - s * 0.62
        ctx.set_source_rgba(*SACK[:3], a); rrect(ctx, sx - s * 0.2, sy - s * 0.42, s * 0.4, s * 0.44, s * 0.12); ctx.fill()
        ctx.set_source_rgba(*SACK_D[:3], a); ctx.set_line_width(s * 0.025); ctx.move_to(sx - s * 0.12, sy - s * 0.34); ctx.line_to(sx + s * 0.12, sy - s * 0.34); ctx.stroke()
    for k in range(2):
        sx = -s * 0.64 + k * s * 0.42; sy = -r - s * 1.02
        if load > 0.8:
            ctx.set_source_rgba(*mixc(SACK, WHITE, 0.08)[:3], a); rrect(ctx, sx - s * 0.2, sy - s * 0.38, s * 0.4, s * 0.4, s * 0.12); ctx.fill()
    # pole to the front (left, downhill end is where the pushers are: right side is uphill)
    ctx.set_source_rgba(*WOOD_D[:3], a); ctx.set_line_width(s * 0.07)
    ctx.move_to(s * 1.05, -r - s * 0.45); ctx.line_to(s * 1.75, -r * 0.4); ctx.stroke()
    # wheel
    ctx.save(); ctx.translate(0, -r)
    ctx.set_source_rgba(*WOOD_D[:3], a); ctx.set_line_width(s * 0.09); ctx.arc(0, 0, r, 0, 6.283); ctx.stroke()
    ctx.set_line_width(s * 0.04)
    for k in range(8):
        an = roll + k * math.pi / 4
        ctx.move_to(0, 0); ctx.line_to(r * math.cos(an), r * math.sin(an)); ctx.stroke()
    ctx.set_source_rgba(*WOOD[:3], a); ctx.arc(0, 0, s * 0.07, 0, 6.283); ctx.fill()
    ctx.restore()
    ctx.restore()

def pusher(ctx, x, y, s, col, a=1.0, t=0.0, effort=1.0, ph=0.0, lean=0.55, idle=False):
    """a person leaning forward to push (to the right). feet at (x,y). effort 0..1 animates the legs"""
    if a <= 0: return
    st = math.sin(t * 6 + ph) * effort
    ln = lean if not idle else 0.15
    hipx, hipy = x, y - s * 0.95
    shx = hipx + math.sin(ln) * s * 0.85; shy = hipy - math.cos(ln) * s * 0.85
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # legs
    ctx.set_source_rgba(*mixc(col, INK, 0.35)[:3], a); ctx.set_line_width(s * 0.2)
    for sg in (1, -1):
        fx = x + sg * s * 0.3 * st - s * 0.15
        ctx.move_to(hipx, hipy); ctx.line_to((hipx + fx) / 2 + s * 0.1, (hipy + y) / 2); ctx.line_to(fx, y); ctx.stroke()
    # torso
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(s * 0.34)
    ctx.move_to(hipx, hipy); ctx.line_to(shx, shy); ctx.stroke()
    # arms forward
    ctx.set_source_rgba(*SKIN[:3], a); ctx.set_line_width(s * 0.13)
    hx = shx + s * (0.55 if not idle else 0.15); hy = shy + s * (0.12 if not idle else 0.55)
    ctx.move_to(shx, shy); ctx.line_to(hx, hy); ctx.stroke()
    # head
    hdx = shx + math.sin(ln) * s * 0.3; hdy = shy - math.cos(ln) * s * 0.3
    ctx.arc(hdx, hdy, s * 0.2, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("2B2B2B")[:3], a); ctx.arc(hdx, hdy - s * 0.04, s * 0.2, math.pi * 1.05, math.pi * 1.95); ctx.fill()
    if effort > 0.6 and not idle:   # sweat drop
        u = (t * 1.3 + ph) % 1
        ctx.set_source_rgba(0.7, 0.85, 1, a * math.sin(math.pi * u) * 0.9); ctx.arc(hdx - s * 0.28, hdy - s * 0.1 + u * s * 0.4, s * 0.05, 0, 6.283); ctx.fill()

def crop_rows(ctx, x, y, w, h, a=1.0, col=CROP, n=None, t=0.0, sway=1.0):
    if a <= 0: return
    n = n or max(3, int(h / 18))
    for k in range(n):
        yy = y + (k + 0.5) * h / n
        ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(max(2, h / n * 0.45)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x + 8, yy)
        for j in range(1, 9):
            xx = x + 8 + (w - 16) * j / 8
            ctx.line_to(xx, yy + 1.5 * math.sin(t * 2 + j + k) * sway)
        ctx.stroke()

def plot(ctx, x, y, w, h, a=1.0, t=0.0, col=None, bund=True, crop=True):
    """one farm plot seen from above: soil, crop rows, earth bund at the edge"""
    if a <= 0 or w < 2 or h < 2: return
    ctx.set_source_rgba(*SOIL[:3], a); ctx.rectangle(x, y, w, h); ctx.fill()
    if crop: crop_rows(ctx, x, y, w, h, a, col or CROP, t=t)
    if bund:
        ctx.set_source_rgba(*hexc("A07A4E")[:3], a); ctx.set_line_width(5); ctx.rectangle(x, y, w, h); ctx.stroke()

def split_field(ctx, x, y, w, h, t, p1, p2, a=1.0, cols=None):
    """a field split among 3 sons (p1) and then each share among their children (p2).
    returns the list of final plot rectangles"""
    cols = cols or (CROP, hexc("8BC34A"), WHEAT)
    rects = []
    gap1 = 14 * eo3(clamp(p1)); gap2 = 10 * eo3(clamp(p2))
    n1 = 3 if p1 > 0 else 1
    w1 = (w - gap1 * (n1 - 1)) / n1
    for i in range(n1):
        x1 = x + i * (w1 + gap1)
        n2 = (2, 3, 2)[i] if p2 > 0 and n1 == 3 else 1
        h2 = (h - gap2 * (n2 - 1)) / n2
        for j in range(n2):
            y2 = y + j * (h2 + gap2)
            c = cols[(i + j) % len(cols)] if n1 > 1 else cols[0]
            plot(ctx, x1, y2, w1, h2, a, t, c)
            rects.append((x1, y2, w1, h2))
    return rects

def football(ctx, x, y, w, h, a=1.0):
    """football ground from above"""
    if a <= 0: return
    for k in range(8):
        ctx.set_source_rgba(*mixc(hexc("3C8F45"), hexc("4FA556"), k % 2)[:3], a); ctx.rectangle(x + k * w / 8, y, w / 8, h); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.85 * a); ctx.set_line_width(3)
    ctx.rectangle(x, y, w, h); ctx.stroke(); ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.stroke()
    ctx.arc(x + w / 2, y + h / 2, h * 0.14, 0, 6.283); ctx.stroke()
    for sx in (0, 1):
        bx = x if sx == 0 else x + w - w * 0.16
        ctx.rectangle(bx, y + h * 0.22, w * 0.16, h * 0.56); ctx.stroke()

def tractor(ctx, x, base, s, a=1.0, col=None):
    if a <= 0: return
    col = col or hexc("D64545")
    ctx.set_source_rgba(*col[:3], a); rrect(ctx, x - s * 0.9, base - s * 0.95, s * 1.2, s * 0.45, s * 0.06); ctx.fill()
    rrect(ctx, x - s * 0.1, base - s * 1.5, s * 0.6, s * 0.95, s * 0.06); ctx.fill()
    ctx.set_source_rgba(*hexc("9FD3F0")[:3], a * 0.9); ctx.rectangle(x, base - s * 1.4, s * 0.4, s * 0.35); ctx.fill()
    ctx.set_source_rgba(*hexc("222831")[:3], a); ctx.arc(x + s * 0.15, base - s * 0.48, s * 0.48, 0, 6.283); ctx.fill(); ctx.arc(x - s * 0.7, base - s * 0.26, s * 0.26, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*AMBER2[:3], a); ctx.arc(x + s * 0.15, base - s * 0.48, s * 0.2, 0, 6.283); ctx.fill(); ctx.arc(x - s * 0.7, base - s * 0.26, s * 0.1, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("555E6E")[:3], a); ctx.rectangle(x - s * 0.62, base - s * 1.3, s * 0.08, s * 0.35); ctx.fill()

def pump(ctx, x, base, s, a=1.0, t=0.0, water=0.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("3D7CC9")[:3], a); rrect(ctx, x - s * 0.5, base - s * 0.7, s * 0.9, s * 0.7, s * 0.08); ctx.fill()
    ctx.set_source_rgba(*hexc("2B5C99")[:3], a); ctx.arc(x - s * 0.05, base - s * 0.35, s * 0.24, 0, 6.283); ctx.fill()
    ctx.set_source_rgba(*hexc("8A96A8")[:3], a); ctx.rectangle(x + s * 0.4, base - s * 0.5, s * 0.6, s * 0.14); ctx.fill()
    if water > 0:
        for k in range(6):
            u = ((t * 1.6 + k / 6) % 1)
            ctx.set_source_rgba(0.5, 0.8, 1.0, a * water * (1 - u)); ctx.arc(x + s * 1.0 + u * s * 0.5, base - s * 0.43 + u * u * s * 0.6, s * 0.06, 0, 6.283); ctx.fill()

def cold_store(ctx, x, base, s, a=1.0):
    if a <= 0: return
    ctx.set_source_rgba(*hexc("DCE6F2")[:3], a); ctx.rectangle(x - s * 0.8, base - s, s * 1.6, s); ctx.fill()
    ctx.set_source_rgba(*hexc("9DB3CC")[:3], a); ctx.move_to(x - s * 0.9, base - s); ctx.line_to(x, base - s * 1.35); ctx.line_to(x + s * 0.9, base - s); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("5B8DEF")[:3], a); ctx.rectangle(x - s * 0.25, base - s * 0.6, s * 0.5, s * 0.6); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(s * 0.04)
    cx, cy, r = x + s * 0.5, base - s * 0.7, s * 0.14   # snowflake
    for k in range(3):
        an = k * math.pi / 3; ctx.move_to(cx - r * math.cos(an), cy - r * math.sin(an)); ctx.line_to(cx + r * math.cos(an), cy + r * math.sin(an))
    ctx.stroke()

def padlock_price(ctx, x, y, s, a=1.0):
    """small padlock: 'out of reach'"""
    if a <= 0: return
    ctx.set_source_rgba(*CORAL[:3], a); rrect(ctx, x - s * 0.5, y - s * 0.2, s, s * 0.8, s * 0.12); ctx.fill()
    ctx.set_line_width(s * 0.14); ctx.new_path(); ctx.arc(x, y - s * 0.2, s * 0.3, math.pi, 0); ctx.stroke()

def town(ctx, x, base, s, a=1.0, t=0.0, lit=0.0):
    """small town: workshop, shop, food-processing unit with a chimney"""
    if a <= 0: return
    bl = [(-1.6, 0.9, 0.8, hexc("4A6491")), (-0.6, 1.3, 0.9, hexc("5C7AA8")), (0.45, 1.0, 1.1, hexc("3E5683")), (1.6, 0.7, 0.7, hexc("6A84B0"))]
    for dx, hh, ww, c in bl:
        ctx.set_source_rgba(*c[:3], a); ctx.rectangle(x + dx * s, base - hh * s, ww * s, hh * s); ctx.fill()
        for r in range(int(hh * 3)):
            for q in range(int(ww * 3)):
                ctx.set_source_rgba(*mixc(hexc("1B2A47"), AMBER2, lit * (0.5 + 0.5 * ((r + q) % 2)))[:3], a)
                ctx.rectangle(x + dx * s + 0.08 * s + q * 0.3 * s, base - hh * s + 0.1 * s + r * 0.3 * s, 0.16 * s, 0.14 * s); ctx.fill()
    ctx.set_source_rgba(*hexc("3E5683")[:3], a); ctx.rectangle(x + 1.25 * s, base - 1.7 * s, 0.16 * s, 0.7 * s); ctx.fill()
    for k in range(4):
        u = ((t * 0.4 + k / 4) % 1)
        ctx.set_source_rgba(1, 1, 1, 0.2 * a * math.sin(math.pi * u)); ctx.arc(x + 1.33 * s + u * 30, base - 1.75 * s - u * 90, 10 + 20 * u, 0, 6.283); ctx.fill()

def village(ctx, x, base, s, a=1.0):
    """three huts with thatched roofs"""
    if a <= 0: return
    for k, dx in enumerate((-1.0, 0, 1.0)):
        hx = x + dx * s; hs = s * (0.55 if k != 1 else 0.7)
        ctx.set_source_rgba(*hexc("C9A27A")[:3], a); ctx.rectangle(hx - hs * 0.5, base - hs * 0.6, hs, hs * 0.6); ctx.fill()
        ctx.set_source_rgba(*hexc("B88A3E")[:3], a); ctx.move_to(hx - hs * 0.65, base - hs * 0.58); ctx.line_to(hx, base - hs * 1.1); ctx.line_to(hx + hs * 0.65, base - hs * 0.58); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*hexc("5A3A22")[:3], a); ctx.rectangle(hx - hs * 0.1, base - hs * 0.32, hs * 0.2, hs * 0.32); ctx.fill()

def road(ctx, x0, y0, x1, y1, a=1.0, w=40):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hexc("2E3A52")[:3], a); ctx.set_line_width(w); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ctx.set_source_rgba(*AMBER2[:3], 0.7 * a); ctx.set_line_width(4); ctx.set_dash([24, 20]); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke(); ctx.set_dash([])

def furrow_cover(ctx, old, new, p):
    """seventeenth kind: a plough drags across the frame; behind it the furrows open on the new scene"""
    q = eio(p); xb = mix(-200, W + 260, q)
    ctx.set_source(old); ctx.paint()
    n = 9; band = H / n
    for k in range(n):
        lag = (k % 2) * 90 + (k * 37) % 60
        xr = xb - lag
        if xr <= 0: continue
        ctx.save(); ctx.rectangle(0, k * band, xr, band + 1); ctx.clip()
        background(ctx, 0); ctx.set_source(new); ctx.paint(); ctx.restore()
        # the turned soil at the edge of each furrow
        g = cairo.LinearGradient(xr - 90, 0, xr + 10, 0)
        g.add_color_stop_rgba(0, *SOIL_D[:3], 0); g.add_color_stop_rgba(0.7, *SOIL[:3], 0.85); g.add_color_stop_rgba(1, *hexc("8A6440")[:3], 0.95)
        ctx.set_source(g); ctx.rectangle(xr - 90, k * band + 4, 100, band - 8); ctx.fill()
        for j in range(5):
            cx = xr - 10 - ((j * 29 + k * 13) % 70); cy = k * band + band * (0.2 + 0.15 * j)
            ctx.set_source_rgba(*hexc("8A6440")[:3], 0.9); ctx.arc(cx, cy, 5 + (j * 7 + k) % 6, 0, 6.283); ctx.fill()
    # the plough blade
    ctx.set_source_rgba(*hexc("B8C2CF")[:3], 0.95); ctx.set_line_width(14); ctx.move_to(xb + 20, -20); ctx.line_to(xb - 40, H + 20); ctx.stroke()
