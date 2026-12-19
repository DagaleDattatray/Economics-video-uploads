import cairo, math, sys
from common import *
from fx import *
from obj12 import revolving_door, walker
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v12/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 980, 420, 420, AMBER, 0.22)
# floor
c.set_source_rgba(*hexc("1A2A4A")[:3], 1); c.rectangle(560, 600, 720, 120); c.fill()
revolving_door(c, 980, 600, 150, 400, 0.5, 1.0, label="INDIA", glow_=0.5)
blue = hexc("7FB2F0"); red = hexc("F06A6A"); green = hexc("6FD08C")
for k, x in enumerate((650, 740)): walker(c, x, 600, 90, blue, 1.0, t=k * 0.4)
for k, x in enumerate((1160, 1230)): walker(c, x, 600, 90, red, 1.0, t=k * 0.5 + 0.2, flip=True)
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 720, 720); c.fill()
flag_circle(c, "in", 92, 100, 38, 1.0)
font(c, 40, "Bold"); text(c, "Foreign investment", 148, 114, MUTED, shadow=1)
font(c, 40, "Black"); text(c, "CAME IN", 58, 210, WHITE, shadow=1)
font(c, 112, "Black"); text(c, "$95 BN", 54, 318, hexc("8FC0FF"), shadow=1)
font(c, 40, "Black"); text(c, "STAYED", 58, 404, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 420, 360, 140, 16); c.fill()
font(c, 112, "Black"); text(c, "$7 BN", 70, 532, INK)
font(c, 46, "ExtraBold"); text(c, "Where did the rest go?", 58, 640, WHITE, shadow=1)
s.write_to_png(out)
