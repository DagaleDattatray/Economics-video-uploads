import cairo, math, sys
from common import *
from fx import *
from obj22 import solar_cooker, gas_stove, sun, cylinder
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
sun(c, 1110, 150, 70, 1.0, 0.3)
solar_cooker(c, 920, 640, 360, 1.0, 1.0, 0.3)
gas_stove(c, 1160, 690, 200, 0.9, 1.0, 0.3)
gl = cairo.LinearGradient(0, 0, 660, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.82, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 660, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Solar power, 2014 to 2026", 148, 110, MUTED, shadow=1)
font(c, 104, "Black"); text(c, "3 to 175 GW", 54, 258, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "but coal makes", 60, 340, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 370, 545, 130, 16); c.fill()
font(c, 92, "Black"); text(c, "70+ of 100", 66, 468, INK)
font(c, 50, "ExtraBold"); text(c, "units. Why?", 58, 600, WHITE, shadow=1)
s.write_to_png(out)
