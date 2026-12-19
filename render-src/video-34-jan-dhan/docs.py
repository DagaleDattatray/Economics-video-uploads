# Writes script.md and chapters.txt from the aligned timeline and a docspec.py in the source dir.
# usage: python3 docs.py <srcdir> <outdir>
import sys, os, importlib
src, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, src); os.chdir(src)
from timeline import L, LE, DUR
D = importlib.import_module("docspec")
SPOKEN = [l.strip() for l in open("spoken.txt") if l.strip()]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = [f"# {D.TITLE}", "", f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(D.SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(D.CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
desc = D.DESC.replace("{CHAPTERS}", "\n".join(chapters))
open(f"{out}/description.txt", "w").write(desc)
print("\n".join(chapters)); print("length", mmss(DUR), "words", words, "desc chars", len(desc))
