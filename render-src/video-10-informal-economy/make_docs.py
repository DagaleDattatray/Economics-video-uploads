# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys, os
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open(os.path.dirname(os.path.abspath(__file__)) + "/spoken.txt") if l.strip()]
SECTIONS = [
    ("The hook", 0, 3, "A crowd of 100 workers · only about 24 light up for a regular wage or salary · more than half of those dim again: NO WRITTEN JOB CONTRACT (PLFS)"),
    ("Three questions", 4, 7, "Focus-pull transition · three question chips: WHAT IS IT, HOW BIG, WHY IT MATTERS"),
    ("The circus net", 8, 14, "Curtain transition (red circus curtains) · inside a big top, two acrobats on high wires · one has a safety net and bounces back after a slip, the other walks the same wire with nothing underneath"),
    ("Three strands", 15, 18, "Zoom transition · the net is woven from three coloured strands: WRITTEN CONTRACT, PAID LEAVE, SOCIAL SECURITY"),
    ("Informal is not illegal", 19, 22, "Hard cut · a tea stall, a tailor, a farm worker and a delivery rider, all honest legal work, outside contracts, records and benefits"),
    ("How big in India", 23, 29, "Wipe transition · the 100 workers split: about 56 self-employed, about 20 casual, about 24 regular wage or salary; 43 of 100 in farming (PLFS 2025)"),
    ("A salary is not a net", 30, 33, "Iris transition · salaried workers 2023-24: 58 in 100 with no written contract, 47 no paid leave, 53 no social security (PLFS 2023-24)"),
    ("Small businesses", 34, 39, "Whip transition · a street of shops, workshops and stalls fills up · about 7.9 crore small unregistered businesses, about 12.8 crore workers (ASUSE 2025) · e-Shram card: more than 31 crore registered"),
    ("The world", 40, 42, "Dip transition · about 58 in 100 workers worldwide are informal (ILO, 2024), with poorer countries far higher than richer ones"),
    ("The worker", 43, 47, "Focus transition · a day-wage worker falls sick: a week of pay lost, no paid leave, no savings, no pension in old age"),
    ("The small business", 48, 51, "Shutter transition · a shop with no records at a bank's closed door · a moneylender's bag with high interest"),
    ("Meena's shop", 52, 56, "Curtain transition · EXAMPLE: Meena's tailoring shop with two helpers, cash sales and no written accounts, a loan refused, the shop stays small"),
    ("The country", 57, 58, "Dip transition · fog hides much of the economy from the records: harder to tax, plan and reach people in a crisis"),
    ("What can help", 59, 61, "Doors transition · paths into the net: simple registration, digital payments that build a record, easier credit, social security that follows the worker"),
    ("Recap", 62, 66, "Whip transition · four recap cards"),
    ("One thing to take", 67, 69, "WHEN YOU HEAR \"India created new jobs\" · ASK: How many of those jobs come with a safety net?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 10: India's informal economy, explained with a circus safety net", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("Only 24 in 100 have a salary", 0), ("Three questions", 4), ("The circus net", 8), ("Three strands of the net", 15),
      ("Informal is not illegal", 19), ("How big is it in India", 23), ("A salary is not a net", 30), ("Small businesses", 34),
      ("The rest of the world", 40), ("Why it matters for workers", 43), ("Why it matters for small firms", 48), ("Meena's shop", 52),
      ("Why it matters for the country", 57), ("What can help", 59), ("Recap", 62), ("One thing to take with you", 67)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
