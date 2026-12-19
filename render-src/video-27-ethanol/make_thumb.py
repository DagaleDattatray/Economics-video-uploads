import cairo, math, sys
from common import *
from fx import *
from obj27 import measuring_cup, sugarcane, maize, PETROL, ETH
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 330, 380, ETH, 0.25)
c.set_source_rgba(*hexc("1E3A2C")[:3], 1); c.rectangle(0, 640, W2, 80); c.fill()
for k in range(6): sugarcane(c, 1110 + k * 34, 690, 330 + 30 * math.sin(k * 1.7), 0.95, sway=math.sin(k))
maize(c, 1215, 540, 120, 1.0, rot=0.35)
sz = 520; cx, base = 900, 680
measuring_cup(c, cx, base, sz, fill=0.0, a=1.0, marks=True)
lt_ = lambda f: base - 12 - (sz - 26) * f
c.save(); rrect(c, cx - sz * 0.36 + 6, base - sz, sz * 0.72 - 12, sz - 6, 16); c.clip()
c.set_source_rgba(*PETROL[:3], 0.97); c.rectangle(cx - 220, lt_(0.95), 440, base - lt_(0.95)); c.fill()
c.set_source_rgba(*ETH[:3], 1); c.rectangle(cx - 220, lt_(0.95), 440, lt_(0.75) - lt_(0.95)); c.fill()
c.restore()
measuring_cup(c, cx, base, sz, fill=0.0, a=1.0, marks=True)
gl = cairo.LinearGradient(0, 0, 640, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.85, *NAVY0[:3], 0.75); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 600, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 44, "Bold"); text(c, "Your petrol", 148, 112, MUTED, shadow=1)
font(c, 150, "Black"); text(c, "1/5", 56, 290, WHITE, shadow=1)
font(c, 80, "Black"); tw = text_w(c, "FROM FARMS")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 330, tw + 44, 130, 16); c.fill()
text(c, "FROM FARMS", 68, 424, INK)
font(c, 54, "ExtraBold"); text(c, "What does it cost?", 60, 570, WHITE, shadow=1)
s.write_to_png(out)
