import cairo, math, sys
from common import *
from fx import *
from obj11 import growing_village, signboard, highway
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v11/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 980, 380, 420, AMBER, 0.20)
c.save(); c.translate(470, -40); c.scale(0.9, 0.9)
growing_village(c, 120, 700, 1.0, 1.0, 1.0)
highway(c, -100, 1400, 720, 90, 1.0, 1.0)

c.restore()
signboard(c, 1010, 470, 150, "VILLAGE?", "OR A TOWN?", 1.0, rot=-0.04)
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 720, 720); c.fill()
flag_circle(c, "in", 92, 112, 40, 1.0)
font(c, 92, "Black"); text(c, "URBAN:", 150, 146, WHITE, shadow=1)
font(c, 104, "Black"); text(c, "36%", 58, 280, WHITE, shadow=1)
font(c, 60, "Black"); text(c, "or", 300, 272, MUTED, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 312, 360, 140, 16); c.fill()
font(c, 112, "Black"); text(c, "83%?", 66, 424, INK)
font(c, 34, "Bold"); text(c, "Who counts as a town", 62, 508, MUTED, shadow=1)
font(c, 52, "ExtraBold"); text(c, "Mostly rural", 62, 600, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 584); c.line_to(392, 578); c.stroke()
font(c, 40, "Bold"); text(c, "Same people, two counts", 62, 660, WHITE, shadow=1)
s.write_to_png(out)
