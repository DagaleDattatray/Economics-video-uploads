# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys, os
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open(os.path.dirname(os.path.abspath(__file__)) + "/spoken.txt") if l.strip()]
SECTIONS = [
    ("The hook", 0, 2, "Coins pour into a glass tank shaped like India up to ~$95 BN, then drain until only ~$7 BN stays · 'Where did the rest go?'"),
    ("What FDI is", 3, 8, "Focus-pull transition · word card: FDI, foreign direct investment · EXAMPLE: a Japanese car maker builds a factory in India · birds fly off a stock-market screen (portfolio money can leave in a day) while a tree puts down roots (FDI usually stays for years)"),
    ("Three questions", 9, 9, "Three question chips: where it comes from, why it goes back out, does what stays matter"),
    ("Where it comes from", 10, 15, "Iris transition · world map with arcs into India: Singapore ~$20 BN, United States ~$11 BN (2x), Mauritius ~$6.6 BN, Japan ~$3.7 BN, Netherlands ~$3.4 BN · ~$59 BN of fresh equity (DPIIT) · a parcel from a global fund gets a VIA SINGAPORE sticker"),
    ("Where it lands", 16, 17, "Whip transition · sectors April to December 2025: software and hardware ~$14 BN, services ~$10 BN · India map: Maharashtra 1, Karnataka 2"),
    ("Profits put back in", 18, 20, "Shutter transition · coins loop back into a foreign company's factory in India: ~$26 BN reinvested · RBI's wider count: fresh shares ~$62 BN + profits put back ~$26 BN + loans from parents ~$7 BN = ~$95 BN"),
    ("Why so much goes back", 21, 22, "Dip transition · question card 2"),
    ("The revolving door", 23, 29, "Revolving-door transition · foreign investors walk in and out of a revolving door into India · counters CAME IN ~$95 BN, TAKEN HOME ~$54 BN · Repatriation defined · EXAMPLE: a start-up's listing bell rings and a fund walks out with its money"),
    ("Indian firms abroad", 30, 32, "A second door on the far side: Indian companies walking out to invest abroad, ~$34 BN"),
    ("What stays", 33, 35, "Hard cut · waterfall chart: ~$95 BN in, -$54 BN taken home, -$34 BN abroad, ~$7 BN NET FDI · a year earlier (2024-25): ~$81 BN in, under $0.5 BN stayed"),
    ("Does it matter", 36, 38, "Zoom transition · question card 3"),
    ("The calm reading", 39, 43, "Four calm cards: big money still comes in · easy to leave, easier to come · 'A sign of a mature market' (RBI governor, June 2025, as reported) · buying abroad can show strength"),
    ("The careful reading", 44, 47, "Wipe transition · two cliffs, WHAT INDIA SELLS and WHAT INDIA BUYS, with a gap to pay for · a small NET FDI plank and a portfolio plank held by birds that fly away · portfolio money 2025-26: -$18 BN"),
    ("What makes more stay", 48, 50, "Revolving-door transition · the room inside the door fills as investors BUILD FACTORIES, HIRE WORKERS, GROW HERE"),
    ("Recap", 51, 56, "Whip transition · four recap cards: FDI, ~$95 BN gross, back out, ~$7 BN net · 'Both numbers are true. They answer different questions.'"),
    ("One thing to take", 57, 58, "WHEN YOU HEAR \"Record foreign investment\" · ASK: CAME IN? or STAYED?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 12: Foreign investment into India, explained with a revolving door", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("$95 billion in, $7 billion stayed", 0), ("What FDI is", 3), ("Three questions", 9), ("Where it comes from", 10),
      ("Why Singapore and Mauritius", 15), ("Where it lands", 16), ("Profits put back in", 18), ("Why so much goes back", 21),
      ("The revolving door", 23), ("Indian firms abroad", 30), ("What stays", 33), ("Does it matter", 36), ("The calm reading", 39),
      ("The careful reading", 44), ("What makes more stay", 48), ("Recap", 51), ("One thing to take with you", 57)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
