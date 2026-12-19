# usage: python3 sheet.py <dir> <outprefix> ; 4x5 contact sheets with time labels
import sys, glob, os, cairo
fs = sorted(glob.glob(os.path.join(sys.argv[1], "f_*.png"))); pre = sys.argv[2]
cw, ch = 480, 270
for s in range(0, len(fs), 20):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, cw * 4, ch * 5); ctx = cairo.Context(surf)
    for k, f in enumerate(fs[s:s + 20]):
        im = cairo.ImageSurface.create_from_png(f); x, y = (k % 4) * cw, (k // 4) * ch
        ctx.save(); ctx.translate(x, y); ctx.scale(cw / im.get_width(), ch / im.get_height()); ctx.set_source_surface(im); ctx.paint(); ctx.restore()
        ctx.set_source_rgb(1, 1, 0); ctx.select_font_face("Sans"); ctx.set_font_size(18); ctx.move_to(x + 6, y + 20); ctx.show_text(os.path.basename(f)[2:-4])
    surf.write_to_png(f"{pre}_{s // 20 + 1}.png"); print(f"{pre}_{s // 20 + 1}.png")
