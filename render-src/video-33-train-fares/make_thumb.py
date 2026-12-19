import cairo, math, sys
from common import *
from fx import *
from obj33 import ticket, track
import scenes as B
out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/thumb33.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 720); c = cairo.Context(s)
c.scale(1280 / 1920, 720 / 1080)
B.night(c, 1.0, gy=900, t=0.0)
track(c, -100, 2020, 960, 1.0, 0.0, 1.0)
glow(c, 1540, 580, 400, AMBER, 0.20)
ticket(c, 1505, 590, 620, 1.0, perf=1.0, tear=1.0, lab_a=1.0, big_a=0.0, rot=-0.06,
       tear_dx=46, tear_dy=-34, tear_rot=0.16)
# dark fade on the left for the text
gl = cairo.LinearGradient(0, 0, 1080, 0)
gl.add_color_stop_rgba(0, *NAVY0[:3], 0.95); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.75); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 1080, 1080); c.fill()
flag_circle(c, "in", 135, 200, 56, 1.0)
font(c, 64, "Bold"); text(c, "A ₹100 train trip", 222, 222, MUTED, shadow=1)
font(c, 170, "Black"); text(c, "You pay", 76, 500, WHITE, shadow=1)
tw0 = text_w(c, "You pay "); text(c, "₹55", 76 + tw0, 500, AMBER2, shadow=1)
font(c, 112, "Black"); tw = text_w(c, "WHO PAYS ₹45?")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 66, 600, tw + 66, 190, 24); c.fill()
text(c, "WHO PAYS ₹45?", 99, 736, INK)
s.write_to_png(out)
