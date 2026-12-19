import cairo, math, sys, random
from common import *
from fx import *
from obj35 import bulb, draw_wire, WARM, GLOWC, DARKB, UNPC
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
# night sky
g = cairo.LinearGradient(0, 0, 0, H2)
g.add_color_stop_rgba(0, *hexc("060B18")[:3], 1); g.add_color_stop_rgba(1, *hexc("1A2648")[:3], 1)
c.set_source(g); c.rectangle(0, 0, W2, H2); c.fill()
rnd = random.Random(3)
for k in range(50):
    c.set_source_rgba(1, 1, 1, 0.1 + 0.3 * rnd.random()); c.new_path(); c.arc(rnd.random() * W2, rnd.random() * 300, 1 + rnd.random() * 1.4, 0, 6.283); c.fill()
glow(c, 1000, 400, 420, GLOWC, 0.16)
# the string: 4 rows of 5 bulbs, 3 of 20 dark (15 of 100)
X0, X1, Y0, DY, SAG, SB = 845, 1235, 70, 160, 34, 58
DARK = {(0, 3), (2, 1), (3, 4)}
for r in range(4):
    yy = Y0 + r * DY
    draw_wire(c, X0, X1, yy, SAG, 1.0, lw=5)
    for k in range(5):
        u = (k + 0.5) / 5; x = X0 + (X1 - X0) * u; y = yy + SAG * 4 * u * (1 - u)
        sl = SAG * 4 * (1 - 2 * u) / (X1 - X0)
        d = (r, k) in DARK
        bulb(c, x, y + 2, SB, 0.0 if d else 1.0, WARM, 1.0, "unpaid" if d else None, 1.0 if d else 0.0, sway=math.atan(sl) * 0.4, glow_k=0.6)
# text panel on the left, never over the bulbs
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.92); gl.add_color_stop_rgba(0.85, *NAVY0[:3], 0.7); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 720, 720); c.fill()
flag_circle(c, "in", 96, 120, 44, 1.0)
font(c, 44, "Bold"); text(c, "Power companies", 148, 112, MUTED, shadow=1)
font(c, 92, "Black"); text(c, "15 of 100 units", 52, 310, WHITE, shadow=1)
font(c, 80, "Black"); tw = text_w(c, "NEVER PAID FOR")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 360, tw + 44, 124, 16); c.fill()
text(c, "NEVER PAID FOR", 68, 452, INK)
font(c, 62, "ExtraBold"); text(c, "Still in trouble?", 58, 600, WHITE, shadow=1)
s.write_to_png(out)
font(c, 80, "Black"); print("box right edge", 46 + tw + 44)
font(c, 92, "Black"); print("big right", 52 + text_w(c, "15 of 100 units"))
font(c, 62, "ExtraBold"); print("last right", 58 + text_w(c, "Still in trouble?"))
