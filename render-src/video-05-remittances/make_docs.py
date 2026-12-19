# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open("/home/user/v5/spoken.txt") if l.strip()]
SECTIONS = [
    ("The number one", 0, 2, "Spinning globe with flight paths carrying envelopes into India · rolling-digit counter: $135 BILLION (2024-25) · three question chips: WHERE FROM? WHERE TO? WHY IT MATTERS?"),
    ("What is a remittance", 3, 7, "Dictionary card with the word and its meaning · door-split transition · EXAMPLE: Dubai towers at night, a taxi, an envelope flies across the sea to a Kerala house with palms and two parents · REMITTANCE stamp"),
    ("The kite", 8, 10, "A kite in another sky, its string tied to home · envelopes slide down the string"),
    ("How big it got", 11, 17, "Hundreds of kites tied to India's map · 6.6M to 18.5M (1990 to 2024) · 100 people icons, 6 lit: 6 in every 100 migrants · envelope stacks: $56bn, $119bn, $135bn"),
    ("India is number one", 18, 22, "Bar race, World Bank 2024: India $129.4bn, Mexico $68bn, China $48bn, Philippines $40bn, Pakistan $33bn · #1 every year since 2008"),
    ("Where it comes from", 23, 30, "Question tracker appears top right · airport baggage belt, one suitcase per country: US 28%, UAE 19%, UK 11%, Saudi 7%, Singapore 7% (2023-24) · rewind to 2016-17: UAE biggest · MORE THAN HALF stamp: 51% from richer countries"),
    ("Where it lands", 31, 36, "Five post boxes fill with letters: Maharashtra 20.5%, Kerala 19.7%, Tamil Nadu 10.4%, Telangana 8.1%, Karnataka 7.7% · ABOUT TWO THIRDS stamp"),
    ("Share of income", 37, 44, "Honest scale: a big amber square shrinks beside India's whole yearly income · six glass jars fill with sand: India 3.8%, Bangladesh 7.4%, Philippines 8.5%, Pakistan 9.9%, Tajikistan 57.7%, China under 1% (2025)"),
    ("Reason 1: steady", 45, 50, "Reason card · a boat with heavy ballast stays upright in a storm · 2020-21: -3.6% · bars marked ILLUSTRATION, NOT TO SCALE: usually larger than new foreign investment since about 2000"),
    ("Reason 2: the gap", 51, 58, "Reason card · goods bought vs sold, gap $337bn (2025-26) · a bridge with a missing piece: services $217bn, family money (with other flows), $25bn LEFT · since 2010 about 2 in every 5 dollars of the goods gap"),
    ("The cost of sending", 59, 67, "A $200 strip and scissors labelled FEE and EXCHANGE RATE · four strips cut: world 6.65% ($13.30), to India 5.02% ($10.04), online 4% ($8), UN target 3% ($6) · EVERY 1% = $2 · phones: about 3 in 4 sent digitally"),
    ("Recap", 68, 70, "Globe returns · three cards: number one, keeps the boat steady, helps fill the trade gap"),
    ("One thing to take", 71, 73, "THE FEE + THE EXCHANGE RATE = THE TOTAL COST · EXAMPLE: $500 a month, 2% cheaper = $10 a month, $120 a year"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 05: Why is India the world's number one for money sent home?", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("India is number one for money sent home", 0), ("What a remittance is", 3), ("How big it got", 11), ("India's lead in the world", 18),
      ("Where the money comes from", 23), ("Where the money lands", 31), ("Huge, but how big for India?", 37), ("Reason 1: it is steady", 45),
      ("Reason 2: it fills the trade gap", 51), ("The cost of sending money", 59), ("Recap", 68), ("One thing to take with you", 71)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
