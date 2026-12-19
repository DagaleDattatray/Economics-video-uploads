import cairo, math, sys
from common import *
from fx import *
from obj19 import cloche, stand, money_stack, bank
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 420, 430, AMBER, 0.22)
bank(c, 1170, 690, 110, 0.35, shut=1.0)
stand(c, 930, 640, 520, 1.0)
money_stack(c, 930, 624, 12, w=200, bh=34, over_y=334, over_col=CORAL)
cloche(c, 930, 624, 470, 290, 1.0, t=1.2, ring=AMBER, glow_a=1.0)
gl = cairo.LinearGradient(0, 0, 660, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 680, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Deposit insurance", 148, 110, MUTED, shadow=1)
font(c, 96, "Black"); text(c, "Bank shuts?", 54, 252, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 290, 520, 140, 16); c.fill()
font(c, 100, "Black"); text(c, "₹5 lakh", 74, 398, INK)
font(c, 66, "ExtraBold"); text(c, "is safe", 58, 520, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "What sticks out?", 60, 640, AMBER2, shadow=1)
s.write_to_png(out)
