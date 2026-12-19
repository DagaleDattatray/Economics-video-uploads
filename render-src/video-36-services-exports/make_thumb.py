import cairo, math, sys
from common import *
from fx import *
from obj36 import ocean, cargo_ship, Cable, bed_path, pulse, GLOW, GLOW2
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
WLt, BED = 265, 612
c.save(); c.rectangle(0, 0, W2, H2); c.clip()
ocean(c, 0.6, WLt, BED, 1.0, rays=0.7, x0=-50, x1=W2 + 50)
cargo_ship(c, 960, WLt, 0.78, 0.6, 1.0)
cb = Cable(bed_path(-60, W2 + 60, BED + 10, 8, 50, 0.3))
glow(c, 960, BED + 10, 420, GLOW, 0.22)
cb.draw(c, 1.0, 1.0, 22, 0.6)
for k, (u, kind) in enumerate(((0.58, "code"), (0.72, "headset"), (0.86, "ledger"))):
    x, y = cb.at(u)[:2]
    pulse(c, x, y, 40, kind, 1.0, 0.6, GLOW, trail=1.0)
c.restore()
gl = cairo.LinearGradient(0, 0, 700, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.82); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 700, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 52, "Bold"); text(c, "India sold", 148, 114, MUTED, shadow=1)
font(c, 150, "Black"); text(c, "$421 bn", 48, 300, WHITE, shadow=1)
font(c, 96, "Black"); tw = text_w(c, "OF WORK")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 348, tw + 48, 140, 16); c.fill()
text(c, "OF WORK", 70, 454, INK)
font(c, 50, "ExtraBold"); text(c, "Not a single box shipped", 52, 584, WHITE, shadow=1)
s.write_to_png(out)
