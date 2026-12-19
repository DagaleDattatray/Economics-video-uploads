import cairo, math, sys
from common import *
from fx import *
from obj24 import stove, kadhai, oil_can, oil_stream, HOME, ABROAD
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 930, 470, 420, AMBER, 0.20)
c.save(); c.translate(560, 90); c.scale(0.62, 0.62)
stove(c, 640, 905, 520, 1.0, 1.0, 0.3)
kadhai(c, 640, 650, 470, 1.0, 0.75, 0.3, hot=1.0)
sp = oil_can(c, 330, 755, 170, 220, 1.0, 0.5, label="HOME", col=HOME, tip=0.8)
oil_stream(c, sp[0], sp[1], 560, 660, 14, 1.0, 0.3)
sp2 = oil_can(c, 905, 700, 260, 340, 1.0, 0.9, label="ABROAD", col=ABROAD, tip=0.75, mirror=True)
oil_stream(c, sp2[0], sp2[1], 730, 660, 24, 1.0, 0.7)
c.restore()
gl = cairo.LinearGradient(0, 0, 640, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 640, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Cooking oil, 2023-24", 148, 110, MUTED, shadow=1)
font(c, 112, "Black"); text(c, "56 of 100", 54, 262, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "litres come from", 60, 340, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 370, 470, 130, 16); c.fill()
font(c, 92, "Black"); text(c, "ABROAD", 70, 468, INK)
font(c, 50, "ExtraBold"); text(c, "Why so much?", 58, 600, WHITE, shadow=1)
s.write_to_png(out)
