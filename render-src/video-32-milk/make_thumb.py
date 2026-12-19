import cairo, math, sys
from common import *
from fx import *
from obj32 import dawn_sky, hills, milk_can, MILK
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
# the picture is drawn on a 1920x1080 canvas, scaled down
c.save(); c.scale(W2 / 1920.0, H2 / 1080.0)
dawn_sky(c, 1.0, 1.0, 760)
hills(c, -100, 2100, 760, 1.0, amp=70, seed=3)
c.set_source_rgba(*hexc("2A2230")[:3], 1); c.rectangle(0, 760, 1920, 320); c.fill()
glow(c, 1450, 620, 420, AMBER, 0.28)
# one strong object: a big steel milk can pouring into a full glass
milk_can(c, 1430, 1000, 640, 1.0, lid=1.0)
glow(c, 1430, 560, 300, MILK, 0.12)
c.restore()
# left side: dark panel for the text, never over the can
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 100, 38, 1.0)
font(c, 46, "Bold"); text(c, "107 g a day in 1970", 148, 116, MUTED, shadow=1)
font(c, 150, "Black"); text(c, "Now it's", 50, 300, WHITE, shadow=1)
font(c, 96, "Black"); tw = text_w(c, "No. 1 IN MILK")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 350, tw + 48, 140, 16); c.fill()
text(c, "No. 1 IN MILK", 68, 456, INK)
s.write_to_png(out)
