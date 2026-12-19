import cairo, math, sys
from common import *
from fx import *
from obj20 import jump_rig, kid_fly, kid_run
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 950, 360, 430, AMBER, 0.22)
jump_rig(c, 950, 650, 230, 440, 330, 1.0, glow=1.0, marks=5)
kid_fly(c, 930, 250, 62, -0.2, hexc("6FA8DC"), 1.0)
kid_run(c, 1238, 652, 54, 0.4, CORAL, 1.0, face=-1)
gl = cairo.LinearGradient(0, 0, 660, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 680, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Poverty in India, 2022-23", 148, 110, MUTED, shadow=1)
font(c, 100, "Black"); text(c, "5 or 24?", 54, 256, WHITE, shadow=1)
font(c, 44, "Bold"); text(c, "out of every 100", 60, 326, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 370, 590, 130, 16); c.fill()
font(c, 76, "Black"); text(c, "Move the bar", 70, 462, INK)
font(c, 46, "ExtraBold"); text(c, "and the answer changes", 58, 580, WHITE, shadow=1)
s.write_to_png(out)
