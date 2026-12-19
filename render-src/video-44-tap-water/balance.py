# usage: python3 balance.py <srcdir> : run every scene at a few times on a small surface, check save/restore balance and errors
import sys, os, traceback
sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1])
import cairo, scenes as S
bad = 0
for i, (t0, fn, kind, dur) in enumerate(S.TABLE):
    t1 = S.TABLE[i + 1][0] if i + 1 < len(S.TABLE) else S.DUR
    for tt in sorted({t0 + 0.5, (t0 + t1) / 2, t1 - 0.2, t0 + 3, t0 + 8}):
        if tt > t1 + 1: continue
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 192, 108); ctx = cairo.Context(surf); ctx.scale(0.1, 0.1)
        m0 = ctx.get_matrix()
        try:
            fn(ctx, tt)
            if tuple(ctx.get_matrix()) != tuple(m0): print("UNBALANCED", fn.__name__, round(tt, 2)); bad += 1
        except Exception:
            print("ERR", fn.__name__, round(tt, 2)); traceback.print_exc(limit=3); bad += 1
print("ok" if not bad else f"{bad} problems")
