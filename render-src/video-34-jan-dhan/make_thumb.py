import cairo, math, sys
from common import *
from fx import *
from obj34 import village_bg, village_house, door_pos, money_env, WOMC
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.rectangle(0, 0, W2, H2); c.clip()
c.save(); c.scale(W2 / 1920, H2 / 1080); village_bg(c, 1.0, 0.0, gy=930); c.restore()
HX, HB, HS = 1040, 650, 225
glow(c, HX, HB - 140, 300, AMBER, 0.22)
village_house(c, HX, HB, HS, 1.0, door=1.0, name="SUNITA DEVI", t=0.0, lamp=1.0, glow_door=0.5, plate_a=1.0)
money_env(c, HX - 290, HB - 200, 120, 1.0, rot=0.18, glow_a=1.0)
c.restore()
gl = cairo.LinearGradient(0, 0, 680, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.95); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.78); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 680, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 44, "Bold"); text(c, "Jan Dhan Yojana", 148, 112, MUTED, shadow=1)
font(c, 150, "Black"); text(c, "1.8 crore", 48, 300, WHITE, shadow=1)
font(c, 64, "ExtraBold"); text(c, "accounts in", 58, 400, WHITE, shadow=1)
font(c, 100, "Black"); tw = text_w(c, "ONE WEEK")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 440, tw + 44, 146, 16); c.fill()
text(c, "ONE WEEK", 68, 552, INK)
s.write_to_png(out)
