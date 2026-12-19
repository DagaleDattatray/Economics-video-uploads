import cairo, math, sys
from common import *
from fx import *
from obj21 import camera, tripod, album, polaroid
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 380, 420, AMBER, 0.22)
tripod(c, 1060, 300, 330)
camera(c, 1060, 250, 300, 1.0, flash=0.5)
album(c, 830, 600, 150, 190, 1.0, col=hexc("2E9E6A"), title="WORKED", n=3, num=1)
album(c, 995, 600, 150, 190, 1.0, col=AMBER, title="LOOKING", n=1, num=2, lit=0.6)
album(c, 1160, 600, 150, 190, 1.0, col=hexc("6B7BA8"), title="NEITHER", n=3, num=3)
gl = cairo.LinearGradient(0, 0, 700, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.82, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 700, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Jobs data, Oct 2026", 148, 110, MUTED, shadow=1)
font(c, 150, "Black"); text(c, "4.9", 54, 290, WHITE, shadow=1)
font(c, 44, "Bold"); text(c, "out of 100 jobless", 60, 360, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 400, 620, 130, 16); c.fill()
font(c, 60, "Black"); text(c, "Young women: 25", 66, 486, INK)
font(c, 46, "ExtraBold"); text(c, "in cities. Why?", 58, 610, WHITE, shadow=1)
s.write_to_png(out)
