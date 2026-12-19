# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open("/home/user/v6/spoken.txt") if l.strip()]
SECTIONS = [
    ("Who carries the load", 0, 2, "Split screen: an Indian porter carrying 46 bags, a Japanese porter carrying 70 (dependents per 100 workers, UN, 2025) · rolling-digit counters · an hourglass: WITH A DEADLINE"),
    ("The name", 3, 4, "Dictionary card: the demographic dividend · a BONUS voucher · three question chips: WHAT IS IT? WHEN DOES IT END? WHAT DECIDES IT?"),
    ("One family", 5, 8, "Roller-shutter transition · EXAMPLE: a house with five people, 1 earner then 3 earners · money-per-person meter rises, coins drop into savings · NOT A LOTTERY WIN"),
    ("What it means", 9, 12, "MANY workers / FEWER dependents crowds · an age ruler 0-14, 15-64, 65+ · the dependency ratio as a fraction"),
    ("India's load", 13, 16, "A line of porters (1 porter = 10 workers) · split-flap year 1990 to 2025 · bags fall from 74 to 46 · chips: each income stretches further, more saved and invested"),
    ("Why it ends", 17, 20, "SHAPE ONLY: a porter walks along a valley-shaped road · fewer babies, longer lives, children grow up, workers grow old · LOWEST POINT callout · THE WINDOW FOR THE BONUS"),
    ("Three closed windows", 21, 27, "Three windows: Japan lowest 1992 (43), China 2010 (37), South Korea 2016 (36) · roller shutters close one by one · WINDOWS CLOSED stamp · overloaded porters: Japan 70 now, 94 by 2050; South Korea 103 by 2060 (projections)"),
    ("India's window", 28, 30, "An open window with India's flag · India's chart 1950-2060, dashed after 2024 (PROJECTION) · lowest around 2034 at about 44, still below 50 in 2050 · PROJECTIONS, NOT PROMISES with an hourglass"),
    ("Only a chance", 31, 37, "The BONUS voucher: A chance, Money in the bank struck through · South Korea's income staircase $280 (1970) to $31,000 (2016) with a runner · China $320 (1990) to $4,600 (2010) · WHAT DROVE THE GROWTH tiles, one shows workers: ONE OF MANY REASONS"),
    ("The condition", 38, 41, "The voucher gets a JOBS stamp · workers walk in and turn green when they find jobs, coral with a ? when they do not"),
    ("Where India stands", 42, 44, "Waffle charts (MoSPI PLFS 2025): 59 of 100 aged 15+ working or looking for work · 10 of 100 young people who want work could not find it"),
    ("Musical chairs", 45, 48, "Players join the circle every year, new chairs have to arrive too · odometer: 78.5 LAKH new non-farm jobs a year until 2030 (Economic Survey 2023-24) · chairs labelled factory, building, shop, services"),
    ("Skills and health", 49, 51, "A person in a chair · SKILLS and GOOD HEALTH panels point to them · voucher now reads NEEDS: JOBS, SKILLS, HEALTH · schools, training and health icons"),
    ("Recap", 52, 56, "Four cards: many workers fewer dependents · Japan, China, Korea past their lowest · India's lowest in the 2030s · bonus becomes income only with good jobs"),
    ("One thing to take", 57, 60, "WHEN YOU HEAR \"India is a young country\" · ASK ONE MORE QUESTION: are enough new jobs being created for the young people who join each year?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 06: India's demographic dividend, and why it has a deadline", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("India's bonus, with a deadline", 0), ("What a demographic dividend is", 5), ("India's load is falling", 13), ("Why the bonus ends", 17),
      ("Japan, China and South Korea", 21), ("India's window", 28), ("A bonus is only a chance", 31), ("The condition: jobs", 38),
      ("Where India stands today", 42), ("Musical chairs: jobs needed", 45), ("Skills and health", 49), ("Recap", 52), ("One thing to take with you", 57)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
