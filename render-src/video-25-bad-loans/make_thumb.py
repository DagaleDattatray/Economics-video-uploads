import cairo, math, sys
from common import *
from fx import *
from obj25 import mango_crate
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 380, 420, AMBER, 0.22)
c.save(); c.translate(560, 40); c.scale(0.62, 0.62)
rotten = (3, 14, 27, 41, 58, 66, 72, 85, 90, 97, 38)
mango_crate(c, 640, 580, 900, 700, 1.0, rot=lambda k: 1.0 if k in rotten else 0.0)
c.restore()
gl = cairo.LinearGradient(0, 0, 640, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 640, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Bad loans per 100 lent", 148, 110, MUTED, shadow=1)
font(c, 150, "Black"); text(c, "11", 60, 290, WHITE, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(14); c.move_to(48, 262); c.line_to(250, 218); c.stroke()
font(c, 60, "ExtraBold"); text(c, "to", 280, 280, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 340, 520, 140, 16); c.fill()
font(c, 100, "Black"); text(c, "UNDER 2", 70, 446, INK)
font(c, 56, "ExtraBold"); text(c, "How?", 60, 590, WHITE, shadow=1)
s.write_to_png(out)
