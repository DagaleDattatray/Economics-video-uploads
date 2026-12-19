import cairo, math, sys
from common import *
from fx import *
from obj14 import cart, pusher, slope
W2, H2 = 1280, 720
out = sys.argv[1]
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 930, 470, 420, AMBER, 0.2)
x0, y0, x1, y1 = 520, 690, 1280, 520
ang = math.atan2(y0 - y1, x1 - x0)
def on(x): return y0 - (x - x0) * (y0 - y1) / (x1 - x0)
c.save(); c.set_source_rgba(*hexc("1E3352")[:3], 1); c.move_to(x0 - 200, on(x0 - 200)); c.line_to(1300, on(1300)); c.line_to(1300, 720); c.line_to(x0 - 200, 720); c.close_path(); c.fill(); c.restore()
cart(c, 1150, on(1110), 120, ang, 1.0)
cols = [hexc("7FB2F0"), hexc("6FD08C"), hexc("F5A524"), hexc("F06A6A"), hexc("C49BF0")]
for k in range(5):
    px = 1150 - 190 - k * 82
    if k >= 3: glow(c, px, on(px) - 70, 70, hexc("F06A6A"), 0.45)
    pusher(c, px, on(px), 80, cols[k], 1.0, 0.3, effort=1.0 if k < 3 else 0.2, ph=k * 1.3, idle=k >= 3)
gl = cairo.LinearGradient(0, 0, 620, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 620, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Indian farming", 148, 110, MUTED, shadow=1)
font(c, 112, "Black"); text(c, "43%", 54, 250, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "of workers", 332, 236, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 290, 278, 140, 16); c.fill()
font(c, 112, "Black"); text(c, "18%", 64, 402, INK)
font(c, 40, "Bold"); text(c, "of income", 344, 382, WHITE, shadow=1)
font(c, 54, "ExtraBold"); text(c, "Why so little?", 58, 540, WHITE, shadow=1)
s.write_to_png(out)
