# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open("/home/user/v3/spoken.txt") if l.strip()]
SECTIONS = [
    ("Japan and Sri Lanka", 0, 4, "Two towers of files: Japan 206%, Sri Lanka 128% · Sri Lanka's tower cracks · stamp: STOPPED PAYING, foreign loans, 2022 · title: When does debt become a problem?"),
    ("Why governments borrow", 5, 8, "Taxes column against roads, schools, salaries, defence · the gap is marked DEFICIT · BORROWED blocks drop into the gap"),
    ("The home loan", 9, 11, "EXAMPLE tag · a family and a house drawn line by line · PAY IN CASH? crossed out · HOME LOAN · a twenty-year strip fills"),
    ("Bonds", 12, 14, "Government hands out a cream promise note · interest coupons tear off and fly to YOU, THE LENDER · money back on a fixed date"),
    ("Three reasons", 15, 21, "Tabs: build, protect, spread the cost · train on a long bridge · storm and rain, India 75% (2019) to 88% (2020), an umbrella opens · the cost split across years · Borrowing itself is normal"),
    ("Measuring debt", 22, 24, "DEBT over GDP flips to LOAN over YEARLY INCOME · same ₹10 lakh loan: HEAVY at ₹5 lakh a year, LIGHT at ₹50 lakh a year"),
    ("Who owes most", 25, 32, "Towers of files with flags and rolling numbers: Germany 63, India 84, China 99, US 124, Italy 137, Japan 207 · callout: centre + states together · stamp: NOT THE WHOLE STORY"),
    ("Sign 1: interest", 33, 40, "Warning sign 1 · a thali with bowls for food, rent, school and interest · interest bowl fills to about ₹40 of every ₹100 of revenue · hospitals and roads crossed · LESS ROOM ON THE PLATE"),
    ("Sign 2: growth", 41, 46, "Warning sign 2 · a snowball (interest) and a runner (growth) on a hill · rewind · the snowball catches up"),
    ("Sign 3: who is owed", 47, 50, "Warning sign 3 · grids of 100 lenders: Japan 13% foreign, India 95% at home"),
    ("Sri Lanka", 51, 60, "Sri Lanka's own press prints rupees but not dollars · dominoes: 2019 tax cut, no tourists, reserves fall ($7.6bn to $1.9bn), stops paying (slow motion), prices soar · IMF block props the last one, about $3bn, March 2023 · towers again: own currency vs money it could not make"),
    ("The whole world", 61, 64, "Water rises up steps: world government debt 82% (2019) to 94% (2025), 100% line by 2029 (IMF projection) · $9.4 trillion owed by developing countries to foreign lenders, 2025 · RECORD"),
    ("Where India stands", 65, 69, "India: mostly in rupees, mostly owed at home, lower risk · but the interest bowl is large · gauge: central debt about 56% (2026-27 budget), goal about 50% by March 2031"),
    ("Three questions", 70, 74, "Three questions tick in · Debt is a tool, like a home loan · it can build a house, or take one away"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 03: Why do countries borrow, and when does debt become a problem?", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("Japan and Sri Lanka", 0), ("Why governments borrow", 5), ("Three reasons", 15), ("Measuring debt", 22), ("Who owes the most", 25),
      ("Warning sign 1: interest", 33), ("Warning sign 2: growth", 41), ("Warning sign 3: who is owed", 47), ("What happened in Sri Lanka", 51),
      ("The whole world", 61), ("Where India stands", 65), ("Three questions to ask", 70)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
