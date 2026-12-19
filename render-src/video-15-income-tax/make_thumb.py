import cairo, math, sys
from common import *
from fx import *
from obj15 import sieve, flour_fall, bowl
W2, H2 = 1280, 720
out = sys.argv[1]
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 330, 380, AMBER, 0.22)
flour_fall(c, 960, 330, 300, 590, 0.37, 1.0, dens=1.6)
bowl(c, 960, 700, 380, 1.0, fill=0.5)
sieve(c, 960, 270, 230, 1.0, t=2.0, lumps=3, lump_t=0.0, tilt=0.34)
gl = cairo.LinearGradient(0, 0, 680, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.82); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 680, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Income tax returns", 148, 110, MUTED, shadow=1)
font(c, 140, "Black"); text(c, "2 in 3", 54, 290, WHITE, shadow=1)
font(c, 44, "Bold"); text(c, "showed", 60, 360, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 390, 520, 130, 16); c.fill()
font(c, 92, "Black"); text(c, "ZERO TAX", 70, 488, INK)
font(c, 50, "ExtraBold"); text(c, "So who pays?", 58, 620, WHITE, shadow=1)
s.write_to_png(out)
