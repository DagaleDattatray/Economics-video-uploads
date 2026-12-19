# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys, os
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open(os.path.dirname(os.path.abspath(__file__)) + "/spoken.txt") if l.strip()]
SECTIONS = [
    ("The hook", 0, 2, "Two reservoirs side by side with rolling-digit counters: about 700 BILLION DOLLARS in 2026 and just over 1 in June 1991 (NOT COUNTING GOLD) · archive look on the 1991 side · WHY SAVE IN OTHER COUNTRIES' MONEY?"),
    ("The name", 3, 5, "Focus-pull transition · dictionary card: foreign exchange reserves · RESERVE BANK OF INDIA, not GOVERNMENT BUDGET · three question chips: WHAT IS INSIDE, WHY SO MUCH, WHAT IT COSTS"),
    ("Paying for imports", 6, 10, "Ships of oil, gas, machines and electronics · a SELLER who wants dollars OR ANOTHER MAJOR CURRENCY · three pipes fill A STEADY SUPPLY OF DOLLARS: EXPORTS, MONEY SENT HOME, FOREIGN INVESTORS"),
    ("The dam", 11, 15, "Flood transition (EXAMPLE metaphor) · a river of dollars that floods and nearly dries · a dam is built: GOOD MONTHS: FILL UP, BAD MONTHS: FIELDS STILL WATERED · The reserves are India's dam"),
    ("What is inside", 16, 24, "Zoom into the dam: layers by size (RBI, week ended 27 Nov 2026) · about 585 billion $ FOREIGN CURRENCY ASSETS (bonds and deposits) · about 91 billion $ gold bars · about 23 billion $ with the IMF (special drawing rights) · CASH IN A VAULT struck through, QUICK TO TURN INTO DOLLARS"),
    ("Reason 1: imports", 25, 28, "Calendar pages flip MONTH 1 to MONTH 10 while the gates stay open · EVEN IF NEW DOLLARS STOP · source: RBI Governor, 5 Dec 2026"),
    ("1991", 29, 34, "Dip to an archive look · OIL PRICES UP, LENDERS PULL BACK · the dam nearly empty in JUNE 1991, about 1.2 billion $ · week pages: ONLY A FEW WEEKS OF IMPORTS · GOLD PLEDGED, JULY 1991, TO BORROW MONEY"),
    ("Filling the dam", 35, 38, "Flood transition · the dam refills with year markers: 2000 about 38, 2010 about 275, 2026 600+ BILLION $, NOT COUNTING GOLD (IMF via FRED)"),
    ("Reason 2: the rupee", 39, 44, "Iris transition · a VALUE OF THE RUPEE gauge drops when MANY SELL RUPEES AT ONCE · IMPORTS COST MORE OVERNIGHT · the RBI opens the gates: SELLS DOLLARS, BUYS RUPEES · SWINGS SLOWED, NOT STOPPED"),
    ("2022", 45, 48, "Line chart, reserves not counting gold: AUG 2021 to SEP 2022, MORE THAN 100 BILLION $ LESS · two causes: SELLING DOLLARS and VALUE CHANGES (no split given)"),
    ("Reason 3: trust", 49, 51, "Shutter transition · lenders look at a full dam and FEEL SAFER · CHEAPER TO BORROW FROM ABROAD"),
    ("The cost", 52, 57, "Doors transition · Is a bigger dam always better? NOT ALWAYS · WATER HELD BACK, FIELDS WAITING TODAY · SAFE BOND, LOW INTEREST vs INVESTED ELSEWHERE, COULD EARN MORE · SAFETY vs COST balance"),
    ("Other countries", 58, 59, "Three dams on the same scale (IMF via FRED, 2026, not counting gold): China 3.5 TRILLION $, Japan 1.1, India 0.6 · IN 1991: ABOUT 1 BILLION $"),
    ("Recap", 60, 64, "Four cards: savings in other countries' money · about 700 billion $, mostly safe bonds · imports, the rupee, trust · safe savings earn little"),
    ("One thing to take", 65, 67, "WHEN YOU HEAR \"India's forex reserves went up or down\" · ASK 1: How many months of imports? · ASK 2: Did the Reserve Bank open the gates?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 08: India's foreign exchange reserves, explained as a dam", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("$700 billion vs $1 billion", 0), ("What forex reserves are", 3), ("Why India needs dollars", 6), ("The dam", 11),
      ("What is inside the reserves", 16), ("Reason 1: paying for imports", 25), ("The 1991 crisis", 29), ("Filling the dam again", 35),
      ("Reason 2: calming the rupee", 39), ("What happened in 2022", 45), ("Reason 3: trust", 49), ("The cost of a big dam", 52),
      ("China, Japan and India", 58), ("Recap", 60), ("One thing to take with you", 65)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
