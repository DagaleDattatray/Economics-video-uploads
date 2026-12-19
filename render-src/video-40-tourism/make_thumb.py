import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj40 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.background(c, 0)
glow(c, 1490, 560, 520, AMBER, 0.14)
c.save(); c.translate(1490, 560); c.rotate(-0.05); c.translate(-1490, -560)
passport(c, 1490, 560, 360, 620, 1.0, 3, 24, labels=1.0, cap_in=11, cap_out=24, sin=110, sout=108)
c.restore()
c.restore()
gl = cairo.LinearGradient(0, 0, 700, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 700, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "India's tourism", 148, 114, MUTED, shadow=1)
font(c, 104, "Black"); text(c, "91 lakh in", 46, 280, S.GOOD, shadow=1)
font(c, 74, "Black"); tw = text_w(c, "3.28 CRORE OUT") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 330, tw + 30, 124, 16); c.fill()
text(c, "3.28 CRORE OUT", 66, 418, INK)
font(c, 58, "ExtraBold"); text(c, "Does it matter?", 50, 570, WHITE, shadow=1)
s.write_to_png(out)
