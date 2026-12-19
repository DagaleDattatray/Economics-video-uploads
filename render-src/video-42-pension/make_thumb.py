import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj7 import figure
from obj41 import *
from obj42 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
village_land(c, 0, 1.0, 700, green=1.0, heat=0.0, sun=(1760, 180))
mango_tree(c, 1510, 950, 330, 1.0, 1.0, 0, fruit=1.0, shade=1.0, dry=0.0, sway=0.0)
elder(c, 1640, 950, 90, 1.0, OLDC, sit=1.0, bob=0)
c.restore()
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.78, *NAVY0[:3], 0.88); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "India's pensions", 148, 114, MUTED, shadow=1)
font(c, 88, "Black"); text(c, "23 crore", 46, 260, WHITE, shadow=1)
font(c, 58, "ExtraBold"); text(c, "older people by 2036", 50, 340, WHITE, shadow=1)
font(c, 96, "Black"); tw = text_w(c, "WHO PAYS?") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 400, tw + 30, 140, 16); c.fill()
text(c, "WHO PAYS?", 66, 504, INK)
s.write_to_png(out)
