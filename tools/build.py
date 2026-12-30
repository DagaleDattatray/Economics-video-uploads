"""Build one Blogger page per indicator, plus a hub page, from data/*.json.

Output: pages/<id>.html (the HTML that goes into the Blogger page) and
pages/preview.html (all pages in one file, to look at in a browser).
Charts are plain inline SVG, so they need no script and load fast on Blogger.
"""
import html
import json
import pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
ACCENT = "#1f6f8b"
LATEST = "#e07a1f"
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

CSS = """<style>
.iin{font-family:inherit;line-height:1.65;color:#222;max-width:760px}
.iin h2{font-size:1.25em;margin:1.6em 0 .5em}
.iin .iin-lead{font-size:1.08em}
.iin .iin-card{border:1px solid #d8e3e8;border-left:5px solid #1f6f8b;border-radius:8px;padding:14px 18px;margin:18px 0;background:#f6fafb}
.iin .iin-big{font-size:2em;font-weight:700;color:#1f6f8b;line-height:1.2}
.iin .iin-small{font-size:.88em;color:#555}
.iin svg{width:100%;height:auto;display:block;margin:8px 0}
.iin table{border-collapse:collapse;width:100%;font-size:.95em}
.iin th,.iin td{border-bottom:1px solid #e3e3e3;padding:6px 8px;text-align:left}
.iin td.n{text-align:right}
.iin .iin-note{font-size:.86em;color:#555;border-top:1px solid #e3e3e3;margin-top:2em;padding-top:1em}
.iin .iin-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.iin .iin-grid a{display:block;text-decoration:none;color:inherit;border:1px solid #d8e3e8;border-radius:8px;padding:14px;background:#f6fafb}
</style>"""


def nice_date(iso):
    if not iso:
        return "not stated"
    y, m, d = (int(x) for x in iso[:10].split("-"))
    return f"{d} {MONTHS[m - 1]} {y}"


def fmt(ind, v):
    if ind["unit"] == "usd_billion":
        return f"{v / 1e9:,.0f}"
    return f"{v:.1f}"


def with_unit(ind, v):
    if ind["unit"] == "usd_billion":
        return f"{fmt(ind, v)} billion US dollars"
    return f"{fmt(ind, v)}%"


def compare(ind, a, b):
    if fmt(ind, a) == fmt(ind, b):
        return "the same as"
    return "higher than" if a > b else "lower than"


def short_label(ind, p):
    if ind["frequency"] == "monthly":
        mon, yr = p["label"].split()
        return f"{mon[:3]} '{yr[2:]}"
    return p["label"]


def year_ago(pts, last):
    y, m = last["key"].split("-")
    want = f"{int(y) - 1}-{m}"
    return next((p for p in pts if p["key"] == want), None)


def latest_sentence(ind, pts):
    last, prev = pts[-1], pts[-2]
    v, pv = last["value"], prev["value"]
    word = compare(ind, v, pv)
    i = ind["id"]
    if i == "inflation":
        y, m = last["key"].split("-")
        same_month = f"{MONTHS[int(m) - 1]} {int(y) - 1}"
        verb = "higher" if v >= 0 else "lower"
        s = (f"In {last['label']}, prices in India were {fmt(ind, abs(v))}% {verb} than in {same_month}. "
             f"That is {word} the {fmt(ind, pv)}% of {prev['label']}.")
    elif i == "gdp-growth":
        verb = "grew" if v >= 0 else "shrank"
        stage = ""
        if "Provisional" in last.get("note", "") or "Advance" in last.get("note", ""):
            stage = " This is MoSPI's early estimate, and it can still be revised."
        s = (f"In {last['label']}, India's economy {verb} by {fmt(ind, abs(v))}% after taking out price rises. "
             f"That is {word} the {fmt(ind, pv)}% of {prev['label']}.{stage}")
    elif i == "unemployment":
        s = (f"In {last['label']}, about {fmt(ind, v)} out of every 100 people aged 15 and above in India's labour force "
             f"were looking for work but did not have a job. That is {word} the {fmt(ind, pv)} of {prev['label']}.")
    elif i == "forex-reserves":
        s = (f"At the end of {last['label']}, India held about {with_unit(ind, v)} in reserves, including gold. "
             f"That is {word} the {fmt(ind, pv)} billion of {prev['label']}.")
    else:
        s = f"The latest figure is {with_unit(ind, v)} for {last['label']}."
    return s


def big_value(ind, p):
    return with_unit(ind, p["value"]).replace(" billion US dollars", " bn US$")


def card(ind, pts):
    last = pts[-1]
    return (f'<div class="iin-card"><div class="iin-small">{html.escape(ind["value_label"])}, '
            f'{html.escape(last["label"])}</div><div class="iin-big">{big_value(ind, last)}</div>'
            f'<p>{html.escape(latest_sentence(ind, pts))}</p></div>')


def svg_chart(ind, allpts):
    import math
    pts = allpts[-ind.get("show_last", 16):]
    W, H, L, R, T, B = 680, 330, 56, 16, 26, 52
    vals = [p["value"] / (1e9 if ind["unit"] == "usd_billion" else 1) for p in pts]
    lo, hi = min(0.0, min(vals)), max(vals)
    span = (hi - lo) or 1
    step = next(s for s in (0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000) if span / s <= 6)
    lo = math.floor(lo / step) * step
    hi = math.ceil(hi / step) * step
    if hi == lo:
        hi = lo + step

    def yv(v):
        return T + (hi - v) / (hi - lo) * (H - T - B)
    n = len(pts)
    slot = (W - L - R) / n
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(ind["short"])} in India, '
           f'{html.escape(pts[0]["label"])} to {html.escape(pts[-1]["label"])}">']
    g = lo
    while g <= hi + 1e-9:
        yy = yv(g)
        col = "#888" if abs(g) < 1e-9 else "#e5e5e5"
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{col}" stroke-width="1"/>')
        lab = f"{g:g}" + ("%" if ind["unit"] == "percent" else "")
        out.append(f'<text x="{L - 8}" y="{yy + 4:.1f}" font-size="12" text-anchor="end" fill="#666">{lab}</text>')
        g += step
    every = 1 if n <= 8 else 2 if n <= 16 else 3
    xs = []
    for k, (p, v) in enumerate(zip(pts, vals)):
        cx = L + slot * (k + 0.5)
        xs.append((cx, yv(v)))
        if (n - 1 - k) % every == 0:
            lab = short_label(ind, p)
            if ind["frequency"] == "fiscal" and n > 9:
                lab = "'" + lab[2:]
            out.append(f'<text x="{cx:.1f}" y="{H - B + 18}" font-size="11.5" text-anchor="middle" fill="#666">{lab}</text>')
    # mark where the official series changes (new base year)
    for k in range(1, n):
        a, b = pts[k - 1].get("note", ""), pts[k].get("note", "")
        if a and b and a.split(",")[0] != b.split(",")[0]:
            x = L + slot * k
            out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{T - 6}" y2="{H - B}" stroke="#999" stroke-dasharray="4 4"/>')
            out.append(f'<text x="{x + 4:.1f}" y="{T + 4}" font-size="11" fill="#777">new series</text>')
    tip = lambda k: f'<title>{html.escape(pts[k]["label"])}: {with_unit(ind, pts[k]["value"])}</title>'
    if ind["chart"] == "bar":
        bw = slot * 0.68
        for k, (cx, yy) in enumerate(xs):
            y0 = yv(0)
            top, h = min(yy, y0), abs(y0 - yy)
            col = LATEST if k == n - 1 else ACCENT
            out.append(f'<rect x="{cx - bw / 2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{max(h, 1):.1f}" rx="2" fill="{col}">{tip(k)}</rect>')
    else:
        d = " ".join(f'{"M" if k == 0 else "L"}{cx:.1f},{yy:.1f}' for k, (cx, yy) in enumerate(xs))
        out.append(f'<path d="{d}" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-linejoin="round"/>')
        for k, (cx, yy) in enumerate(xs):
            r, col = (5.5, LATEST) if k == n - 1 else (3.5, ACCENT)
            out.append(f'<circle cx="{cx:.1f}" cy="{yy:.1f}" r="{r}" fill="{col}">{tip(k)}</circle>')
    cx, yy = xs[-1]
    lab = fmt(ind, pts[-1]["value"]) + ("%" if ind["unit"] == "percent" else " bn")
    ty = yy - 8 if pts[-1]["value"] >= 0 else yy + 16
    out.append(f'<text x="{min(cx + 10, W - R):.1f}" y="{ty:.1f}" font-size="13" font-weight="700" text-anchor="end" fill="{LATEST}">{lab}</text>')
    out.append(f'<text x="{L}" y="{H - 8}" font-size="11.5" fill="#888">{html.escape(ind["axis_note"])}</text>')
    out.append("</svg>")
    return "\n".join(out)


def table(ind, pts):
    rows = "".join(f'<tr><td>{html.escape(p["label"])}</td><td class="n">{with_unit(ind, p["value"])}</td></tr>'
                   for p in reversed(pts[-ind.get("show_last", 16):]))
    head = {"monthly": "Month", "fiscal": "Financial year"}.get(ind["frequency"], "Year")
    return (f'<details><summary>See the numbers</summary><table><tr><th>{head}</th><th class="n">'
            f'{html.escape(ind["short"])}</th></tr>{rows}</table></details>')


def footer(ind, d):
    return (f'<div class="iin-note"><p><b>Source:</b> {html.escape(ind["source_line"])}. '
            f'This page checks for new official figures every week. It was last checked on '
            f'{nice_date(d.get("checked_at"))}, and its figures last changed on {nice_date(d.get("updated_at"))}.</p>'
            f'<p>Part of <b>India in Numbers</b>, a free guide to the Indian economy on Economics in Plain Words. '
            f'For learning only, not financial advice. It explains past figures and makes no forecasts.</p></div>')


def build_indicator(ind, d):
    body = (ROOT / "explainers" / f"{ind['id']}.html").read_text()
    body = body.replace("{{LATEST}}", card(ind, d["points"]))
    body = body.replace("{{CHART}}", svg_chart(ind, d["points"]) + table(ind, d["points"]))
    return f'{CSS}\n<div class="iin">\n{body}\n{footer(ind, d)}\n</div>'


def build_hub(cfg, datas):
    cards = []
    for ind in cfg["indicators"]:
        d = datas.get(ind["id"])
        if not d:
            continue
        last = d["points"][-1]
        cards.append(f'<a href="{{{{LINK:{ind["id"]}}}}}"><div class="iin-small">{html.escape(ind["short"])}, '
                     f'{html.escape(last["label"])}</div><div class="iin-big">{big_value(ind, last)}</div>'
                     f'<div class="iin-small">Read the plain-words guide</div></a>')
    return (f'{CSS}\n<div class="iin">\n<p class="iin-lead">India in Numbers puts the main figures of the Indian economy '
            f'in one place, each with a simple chart and a plain-words guide. Every figure comes from official '
            f'sources, and the pages check for new figures every week.</p>\n<div class="iin-grid">{"".join(cards)}</div>\n'
            f'<div class="iin-note"><p>Figures come from India\'s official statistics: MoSPI\'s data service, and Reserve Bank '
            f'figures as published by the World Bank. For learning only, not financial advice.</p></div>\n</div>')


def main():
    cfg = json.loads((ROOT / "indicators.json").read_text())
    out = ROOT / "pages"
    out.mkdir(exist_ok=True)
    datas, preview = {}, []
    for ind in cfg["indicators"]:
        p = ROOT / "data" / f"{ind['id']}.json"
        if not p.exists():
            print(f"skip {ind['id']}: no data yet")
            continue
        d = json.loads(p.read_text())
        datas[ind["id"]] = d
        page = build_indicator(ind, d)
        (out / f"{ind['id']}.html").write_text(page)
        preview.append(f"<h1>{html.escape(ind['title'])}</h1>\n{page}")
    hub = build_hub(cfg, datas)
    (out / "hub.html").write_text(hub)
    preview.insert(0, f"<h1>{html.escape(cfg['site']['hub_title'])}</h1>\n{hub}")
    doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
           "<title>India in Numbers preview</title><style>body{font-family:Georgia,serif;margin:24px auto;max-width:800px;padding:0 16px}"
           "h1{font-size:1.6em;margin-top:2.4em;border-top:3px solid #1f6f8b;padding-top:.8em}</style></head><body>"
           + "\n".join(preview) + "</body></html>")
    (out / "preview.html").write_text(doc.replace("{{LINK:", "#").replace("}}\"", "\""))
    print("built", ", ".join(datas) or "nothing")


if __name__ == "__main__":
    main()
