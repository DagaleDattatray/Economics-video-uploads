import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj39 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.background(c, 0)
land(c, 3.0, 1.0, 380)
pts = [(1640, 380), (1760, 520), (1600, 640), (1720, 760), (1840, 880), (1880, 960), (1900, 1180)]
river(c, 3.0, 1.0, 150, 1.0, pts=pts, items=22, speed=0.05)
glow(c, 1330, 840, 380, AMBER, 0.14)
pond(c, 1330, 880, 270, 115, 3.0, 1.0, 1.0)
S.note_pile(c, 1330, 790, 3.0, 1.0, 1.0, cols=3, rows=3, s=66)
c.restore()
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.75, *NAVY0[:3], 0.88); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "Cash vs UPI", 148, 114, MUTED, shadow=1)
font(c, 116, "Black"); text(c, "Cash up 12%", 46, 285, WHITE, shadow=1)
font(c, 74, "Black"); tw = text_w(c, "UPI MOVED 7.6×") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 340, tw + 30, 124, 16); c.fill()
text(c, "UPI MOVED 7.6×", 66, 428, INK)
font(c, 50, "ExtraBold"); text(c, "So why do both grow?", 50, 575, WHITE, shadow=1)
s.write_to_png(out)
