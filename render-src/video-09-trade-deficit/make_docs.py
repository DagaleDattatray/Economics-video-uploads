# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys, os
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open(os.path.dirname(os.path.abspath(__file__)) + "/spoken.txt") if l.strip()]
SECTIONS = [
    ("The hook", 0, 2, "A big red counter: 333 BILLION DOLLARS, MORE GOODS BOUGHT THAN SOLD (Ministry of Commerce, year to March 2026) · made-up newspaper headlines pile up around it · Is buying more than you sell always bad?"),
    ("Three questions", 3, 4, "Focus-pull transition · a small scale and three question chips: WHAT IS COUNTED, WHO FILLS THE GAP, WHEN IT HURTS"),
    ("The weighing scale", 5, 13, "Tip transition · a giant brass scale at India's border (EXAMPLE picture) · SOLD pan fills with crates: engineering goods, medicines, rice, fuels, phones (442 BILLION $) · BOUGHT pan: crude oil, gold, electronics, machines, fertilisers, cooking oil (775 BILLION $) · the scale tips: 333 BILLION $ GAP"),
    ("Services", 14, 19, "Glass boxes for things you cannot drop on your foot: software, call centres, design, consulting · services sold about 418, bought about 204 (estimates) · SURPLUS about 214 · the scale rises: goods and services gap about 119 BILLION $"),
    ("Who fills the gap", 20, 28, "Wipe transition · envelopes of money sent home land on the selling pan · interest and profits leave from the other side · THE CURRENT ACCOUNT · a bar for the whole Indian economy in one year with the 25 billion $ gap as a thin red slice (RBI) · FOREIGN INVESTMENT and loans walk in to fill the rest"),
    ("Two families", 29, 35, "Iris transition · QUESTION 3 card · two families (EXAMPLE) both spend more than they earn: one buys a sewing machine and sells shirts next year, the other throws a party and keeps only the bill · MACHINES AND NEW FACTORIES, CAN HELP PAY FOR ITSELF LATER vs THINGS THAT GET USED UP, HARDER TO PAY BACK"),
    ("2013", 36, 42, "Dip transition · current account gap as a share of the economy: 4.8% in 2012-13 vs 0.6% in 2025-26 (RBI) · oil barrels and gold bars · SUMMER 2013 rain · SMALL AND STEADY, USUALLY MANAGEABLE vs LARGE, HOT MONEY, WHAT WORRIES ECONOMISTS"),
    ("China and the US", 43, 46, "Hard cut · newspaper: TRADE DEFICIT WITH CHINA · bars: -112 billion $ with China, +34 billion $ with the US (year to March 2026) · Should we worry about each country separately?"),
    ("Your grocer", 47, 51, "Doors transition · YOU, a GROCER and an EMPLOYER (EXAMPLE): coins flow to the grocer, more coins flow from the employer · One gap with one country is not, by itself, trouble"),
    ("One supplier", 52, 54, "Whip transition · Why watch the China gap? · a chain of parts between factories in China and India: ELECTRONIC PARTS, MEDICINE INGREDIENTS · the chain breaks · Depending on one supplier, not the size of the deficit"),
    ("Recap", 55, 59, "Tip transition · four cards: goods gap about 333 billion $ · services and money sent home fill most of it · when a gap matters · one country tells you less than the total"),
    ("One thing to take", 60, 63, "WHEN YOU HEAR \"the trade deficit hit a record\" · ASK 1: Only goods, or goods and services? · ASK 2: How is the gap paid for?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 09: India's trade deficit, explained with a weighing scale", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("$333 billion: the trade gap", 0), ("Three questions", 3), ("The weighing scale: goods", 5), ("Services fill part of the gap", 14),
      ("Who fills the rest", 20), ("Two families: when a gap is a problem", 29), ("What happened in 2013", 36), ("China and the US", 43),
      ("Your grocer", 47), ("Depending on one supplier", 52), ("Recap", 55), ("One thing to take with you", 60)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
