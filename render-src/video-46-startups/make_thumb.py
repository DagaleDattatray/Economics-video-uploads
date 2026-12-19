import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj46 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.stage(c, 1.0, 0, grid=0.2)
S.rain(c, 3.0, 0.8, 700, 1960, 0, 760)
g = cairo.RadialGradient(1380, 600, 40, 1380, 600, 600); g.add_color_stop_rgba(0, *AMBER[:3], 0.18); g.add_color_stop_rgba(1, *AMBER[:3], 0.0)
c.set_source(g); c.rectangle(0, 0, 1920, 1080); c.fill()
stream(c, 3.0, 700, 1960, 780, 200, 1.0)
kerb(c, 700, 1960, 680, 1.0)
for x, sk, so, ti in [(880, 0.8, 1.0, 0.4), (1040, 0.55, 1.0, -0.3), (1660, 0.7, 1.0, 0.35), (1800, 0.45, 0.9, -0.2)]:
    paper_boat(c, x, wave_y(x, 3.0, 780), 56, 0.95, sink=sk, tilt=ti, soak=so)
paper_boat(c, 1350, wave_y(1350, 3.0, 780) - 6, 150, 1.0, glow_=0.9)
c.restore()
gl = cairo.LinearGradient(0, 0, 780, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.9); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 780, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 50, "Bold"); text(c, "2 lakh+ startups", 148, 112, MUTED, shadow=1)
font(c, 112, "Black"); text(c, "most sink", 44, 270, WHITE, shadow=1)
font(c, 54, "ExtraBold"); text(c, "and that is expected", 50, 345, WHITE, shadow=1)
font(c, 72, "Black"); tw = text_w(c, "WHY LET THEM?") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 400, tw + 30, 120, 16); c.fill()
text(c, "WHY LET THEM?", 66, 488, INK)
s.write_to_png(out)
