import cairo, math, sys
from common import *
from fx import *
from obj13 import handi, leaf_plate
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/out13/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 330, 420, AMBER, 0.24)
handi(c, 965, 400, 170, 1.0, t=0.4, fill=0.85, ladle=False)
# two plates: India small serving, Britain heaped
leaf_plate(c, 800, 590, 135, 1.0, food=0.0, heap=18, heap_col=AMBER2)
leaf_plate(c, 1130, 590, 135, 1.0, food=0.0, heap=210, heap_col=AMBER2)
flag_circle(c, "in", 800, 668, 30, 1.0)
flag_circle(c, "gb", 1130, 668, 30, 1.0)
gl = cairo.LinearGradient(0, 0, 700, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 700, 720); c.fill()
font(c, 40, "Bold"); text(c, "India and Britain", 58, 110, MUTED, shadow=1)
font(c, 100, "Black"); text(c, "SAME POT", 50, 220, WHITE, shadow=1)
font(c, 56, "Black"); text(c, "but each plate", 58, 310, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 335, 300, 150, 16); c.fill()
font(c, 128, "Black"); text(c, "21x", 70, 458, INK)
font(c, 56, "Black"); text(c, "bigger", 370, 445, WHITE, shadow=1)
font(c, 42, "ExtraBold"); text(c, "in Britain. Why?", 58, 580, WHITE, shadow=1)
s.write_to_png(out)
