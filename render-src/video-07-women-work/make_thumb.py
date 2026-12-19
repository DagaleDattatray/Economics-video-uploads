import cairo, math, sys
from common import *
from obj7 import rowboat_top, water_plane
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v7/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
# water on the right half, with the rowing boat seen from above: men's oars in the water, most women's oars resting
c.save(); c.rectangle(600, 0, 680, 720); c.clip()
water_plane(c, 600, 0, 680, 720, 0.7, 0.6, 1.0)
c.restore()
glow(c, 960, 380, 380, AMBER, 0.12)
c.save(); c.translate(960, 380); c.rotate(-0.12); c.translate(-960, -380)
rowboat_top(c, 960, 380, 640, 5, 0.7, 5, 2, 1.0, 0.8, label=False)
c.restore()
font(c, 26, "Black"); text(c, "MEN: 8 IN 10", 1010, 120, A_(WHITE, 0.95), align="center", spacing=2, shadow=1)
font(c, 26, "Black"); text(c, "WOMEN: 4 IN 10", 1010, 660, A_(AMBER2, 1.0), align="center", spacing=2, shadow=1)
# headline
flag_circle(c, "in", 92, 112, 40, 1.0)
font(c, 104, "Black"); text(c, "ONLY", 150, 150, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 184, 520, 140, 16); c.fill()
font(c, 112, "Black"); text(c, "4 IN 10", 74, 296, INK)
font(c, 92, "Black"); text(c, "WOMEN", 58, 432, WHITE, shadow=1)
font(c, 34, "Bold"); text(c, "in India's workforce", 62, 482, MUTED, shadow=1)
font(c, 52, "ExtraBold"); text(c, "Cities ahead?", 62, 590, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 572); c.line_to(400, 566); c.stroke()
font(c, 40, "Bold"); text(c, "Villages lead", 62, 650, WHITE, shadow=1)
s.write_to_png(out)
