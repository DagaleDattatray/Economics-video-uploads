import cairo, math, sys
from common import *
from fx import *
from obj28 import cake, ICING
out = sys.argv[1]
BLUEC = hexc("5B8DEF")
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 940, 380, 400, AMBER, 0.22)
c.set_source_rgba(*hexc("2A2238")[:3], 1); c.rectangle(0, 600, W2, 120); c.fill()
cake(c, 940, 420, 265, 125, [(0.41, 1, mixc(ICING, BLUEC, 0.75), 0), (0, 0.41, mixc(ICING, AMBER2, 0.9), 55)], 1.0)
gl = cairo.LinearGradient(0, 0, 640, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.85, *NAVY0[:3], 0.75); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 640, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 44, "Bold"); text(c, "Your taxes", 148, 112, MUTED, shadow=1)
font(c, 140, "Black"); text(c, "41 of 100", 56, 280, WHITE, shadow=1)
font(c, 80, "Black"); tw = text_w(c, "TO STATES")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 320, tw + 44, 130, 16); c.fill()
text(c, "TO STATES", 68, 414, INK)
font(c, 58, "ExtraBold"); text(c, "Who decides?", 60, 560, WHITE, shadow=1)
s.write_to_png(out)
