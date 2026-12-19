import cairo, math, sys
from common import *
from fx import *
from obj18 import platform, tea_stall, crowd
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 930, 420, 420, AMBER, 0.22)
platform(c, 560, 1300, 600, 1.0, roof=False, pillars=0, track=True)
tea_stall(c, 920, 600, 380, AMBER, 1.0, 0.3, label="BIG STALL", h=360, cups=4, lab_size=30)
tea_stall(c, 1200, 600, 130, hexc("5B8DEF"), 1.0, 0.3, h=170, cups=1, k=1)
tea_stall(c, 640, 600, 110, hexc("3CC8B4"), 1.0, 0.3, h=150, cups=1, k=2, shut=1.0)
crowd(c, 760, 1080, 600, 14, 1.0, 0.2, seed=3)
gl = cairo.LinearGradient(0, 0, 660, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.82, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 660, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Domestic flights, Oct 2026", 148, 110, MUTED, shadow=1)
font(c, 112, "Black"); text(c, "1 airline", 54, 262, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "carries", 60, 340, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 370, 470, 130, 16); c.fill()
font(c, 92, "Black"); text(c, "66 of 100", 70, 468, INK)
font(c, 40, "Bold"); text(c, "passengers", 60, 560, WHITE, shadow=1)
font(c, 50, "ExtraBold"); text(c, "Why does it matter?", 58, 650, WHITE, shadow=1)
s.write_to_png(out)
