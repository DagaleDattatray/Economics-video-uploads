# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys, os
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open(os.path.dirname(os.path.abspath(__file__)) + "/spoken.txt") if l.strip()]
SECTIONS = [
    ("Four in ten", 0, 2, "Figures of 10 women, 4 light up; 10 men, 8 light up (PLFS 2025) · rolling-digit counters"),
    ("The jobs count", 3, 9, "Dictionary card: the labour force participation rate · people aged 15+ sorted into IN THE COUNT (working, looking) and OUTSIDE (student, retired, home full time)"),
    ("The rowing boat", 10, 15, "EXAMPLE: the economy as a rowing boat seen from above · men's oars in the water, most women's oars resting · the boat speeds up as oars go in"),
    ("The trend", 16, 21, "Line chart 2017-18 23.3 to 2023-24 41.7 to 2025 40.0 · NEW SURVEY DESIGN warning chip: not strictly comparable"),
    ("Villages and cities", 22, 25, "Village and city panels: rural 46, urban 28 of every 100 women"),
    ("Kind of work", 26, 29, "Stacked bar of working women: self-employed 64, regular salaried 18, casual 18 · family farm and small shop pictures"),
    ("Other countries", 30, 36, "ILO modelled estimates (World Bank, 2025): India 32, Bangladesh 39, US 56, China 59, Vietnam 69 · DIFFERENT METHOD chip"),
    ("Reason 1: time", 37, 45, "A 24-hour day ring · Time Use Survey 2024: 289 minutes vs 88 minutes of unpaid housework · pot, broom, child and elder icons · NOT IN GDP"),
    ("Reason 2: distance", 46, 47, "A bus on a long road to far-away jobs"),
    ("Reason 3: a pattern", 48, 50, "U-shaped curve, SHAPE ONLY: families get richer, some women step back from farm work; with more education and office jobs the share rises again"),
    ("Why it matters", 51, 56, "Back to the boat: more oars, faster boat · a house on two pillars, one income, two incomes, a safety net"),
    ("A real choice", 57, 58, "Work at home is important · a real choice, not closed by time or distance"),
    ("Recap", 59, 63, "Four cards: who is counted · 4 in 10 and 8 in 10 · rise since 2017, mostly villages · time on unpaid work"),
    ("One thing to take", 64, 66, "WHEN YOU HEAR \"India has a huge workforce\" · ASK: how many seats have an oar in the water?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 07: Why do so few women do paid work in India?", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("Only 4 in 10 women", 0), ("What the jobs count measures", 3), ("The rowing boat", 10), ("How the number moved", 16),
      ("Villages and cities", 22), ("What kind of work", 26), ("Other countries", 30), ("Reason 1: time", 37), ("Reason 2: distance", 46),
      ("Reason 3: a pattern", 48), ("Why it matters", 51), ("A real choice", 57), ("Recap", 59), ("One thing to take with you", 64)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
