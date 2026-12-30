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


def year_text(ind, y):
    return f"{y}-{str(y + 1)[2:]}" if ind["year_label"] == "fiscal" else str(y)


def fmt(ind, v):
    if ind["unit"] == "usd_billion":
        return f"{v / 1e9:,.0f}"
    return f"{v:.1f}"


def with_unit(ind, v):
    if ind["unit"] == "usd_billion":
        return f"{fmt(ind, v)} billion US dollars"
    return f"{fmt(ind, v)}%"


def compare(a, b, unit):
    tol = 0.05 if unit == "percent" else abs(b) * 0.005
    if abs(a - b) <= tol:
        return "about the same as"
    return "higher than" if a > b else "lower than"


def latest_sentence(ind, pts):
    last, prev = pts[-1], pts[-2]
    y, py = year_text(ind, last["year"]), year_text(ind, prev["year"])
    v, pv = last["value"], prev["value"]
    word = compare(v, pv, ind["unit"])
    i = ind["id"]
    if i == "inflation":
        verb = "rose" if v >= 0 else "fell"
        s = (f"In {y}, prices in India {verb} by {fmt(ind, abs(v))}% on average compared with the year before. "
             f"That is {word} the {fmt(ind, pv)}% of {py}.")
    elif i == "gdp-growth":
        verb = "grew" if v >= 0 else "shrank"
        s = (f"In {y}, India's economy {verb} by {fmt(ind, abs(v))}% after taking out price rises. "
             f"That is {word} the {fmt(ind, pv)}% of {py}.")
    elif i == "unemployment":
        s = (f"In {y}, about {fmt(ind, v)} out of every 100 people in India's labour force were looking for work "
             f"but did not have a job. That is {word} the {fmt(ind, pv)} of {py}.")
    elif i == "forex-reserves":
        s = (f"At the end of {y}, India held about {with_unit(ind, v)} in reserves, including gold. "
             f"That is {word} the {fmt(ind, pv)} billion of {py}.")
    else:
        s = f"The latest figure is {with_unit(ind, v)} for {y}."
    return s


def card(ind, pts):
    last = pts[-1]
    big = with_unit(ind, last["value"]).replace(" billion US dollars", " bn US$")
    return (f'<div class="iin-card"><div class="iin-small">{html.escape(ind["value_label"])} '
            f'({year_text(ind, last["year"])})</div><div class="iin-big">{big}</div>'
            f'<p>{html.escape(latest_sentence(ind, pts))}</p></div>')


def svg_chart(ind, pts):
    W, H, L, R, T, B = 680, 320, 56, 16, 22, 44
    vals = [p["value"] / (1e9 if ind["unit"] == "usd_billion" else 1) for p in pts]
    lo, hi = min(0.0, min(vals)), max(vals)
    span = hi - lo or 1
    step = next(s for s in (0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000) if span / s <= 6)
    import math
    lo = math.floor(lo / step) * step
    hi = math.ceil(hi / step) * step
    def yv(v):
        return T + (hi - v) / (hi - lo) * (H - T - B)
    n = len(pts)
    slot = (W - L - R) / n
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(ind["short"])} in India by year">']
    g = lo
    while g <= hi + 1e-9:
        yy = yv(g)
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{"#888" if abs(g) < 1e-9 else "#e5e5e5"}" stroke-width="1"/>')
        lab = f"{g:g}" + ("%" if ind["unit"] == "percent" else "")
        out.append(f'<text x="{L - 8}" y="{yy + 4:.1f}" font-size="12" text-anchor="end" fill="#666">{lab}</text>')
        g += step
    every = 1 if n <= 10 else 2 if n <= 20 else 3
    xs = []
    for k, (p, v) in enumerate(zip(pts, vals)):
        cx = L + slot * (k + 0.5)
        xs.append((cx, yv(v)))
        if (n - 1 - k) % every == 0:
            lab = year_text(ind, p["year"])
            if ind["year_label"] == "fiscal" and n > 10:
                lab = "'" + lab[2:]
            out.append(f'<text x="{cx:.1f}" y="{H - B + 18}" font-size="11.5" text-anchor="middle" fill="#666">{lab}</text>')
    if ind["chart"] == "bar":
        bw = slot * 0.68
        for k, (cx, yy) in enumerate(xs):
            y0 = yv(0)
            top, h = min(yy, y0), abs(y0 - yy)
            col = LATEST if k == n - 1 else ACCENT
            out.append(f'<rect x="{cx - bw / 2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{max(h, 1):.1f}" rx="2" fill="{col}">'
                       f'<title>{year_text(ind, pts[k]["year"])}: {with_unit(ind, pts[k]["value"])}</title></rect>')
    else:
        d = " ".join(f'{"M" if k == 0 else "L"}{cx:.1f},{yy:.1f}' for k, (cx, yy) in enumerate(xs))
        out.append(f'<path d="{d}" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-linejoin="round"/>')
        for k, (cx, yy) in enumerate(xs):
            r, col = (5.5, LATEST) if k == n - 1 else (3.5, ACCENT)
            out.append(f'<circle cx="{cx:.1f}" cy="{yy:.1f}" r="{r}" fill="{col}"><title>{year_text(ind, pts[k]["year"])}: {with_unit(ind, pts[k]["value"])}</title></circle>')
    cx, yy = xs[-1]
    lab = fmt(ind, pts[-1]["value"]) + ("%" if ind["unit"] == "percent" else " bn")
    ty = yy - 8 if pts[-1]["value"] >= 0 else yy + 16
    out.append(f'<text x="{min(cx, W - R - 4):.1f}" y="{ty:.1f}" font-size="13" font-weight="700" text-anchor="end" fill="{LATEST}">{lab}</text>')
    unit = "percent change from the year before" if ind["unit"] == "percent" else "billion US dollars"
    if ind["id"] == "unemployment":
        unit = "percent of the labour force"
    out.append(f'<text x="{L}" y="{H - 6}" font-size="11.5" fill="#888">{unit}</text>')
    out.append("</svg>")
    return "\n".join(out)


def table(ind, pts):
    rows = "".join(f'<tr><td>{year_text(ind, p["year"])}</td><td class="n">{with_unit(ind, p["value"])}</td></tr>'
                   for p in reversed(pts[-12:]))
    head = "Financial year" if ind["year_label"] == "fiscal" else "Year"
    return (f'<details><summary>See the numbers</summary><table><tr><th>{head}</th><th class="n">'
            f'{html.escape(ind["short"])}</th></tr>{rows}</table></details>')


def footer(ind, d):
    return (f'<div class="iin-note"><p><b>Source:</b> {html.escape(ind["source_line"])}. '
            f'The source last updated these figures on {nice_date(d.get("source_last_updated"))}. '
            f'This page checks for new figures every week and was last checked on {nice_date(d.get("checked_at"))}.</p>'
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
        cards.append(f'<a href="{{{{LINK:{ind["id"]}}}}}"><div class="iin-small">{html.escape(ind["short"])} '
                     f'({year_text(ind, last["year"])})</div><div class="iin-big">'
                     f'{with_unit(ind, last["value"]).replace(" billion US dollars", " bn US$")}</div>'
                     f'<div class="iin-small">Read the plain-words guide</div></a>')
    return (f'{CSS}\n<div class="iin">\n<p class="iin-lead">India in Numbers puts the main figures of the Indian economy '
            f'in one place, each with a simple chart and a plain-words guide. Every figure comes from official '
            f'sources, and the pages check for new figures every week.</p>\n<div class="iin-grid">{"".join(cards)}</div>\n'
            f'<div class="iin-note"><p>Figures come from India\'s official statistics (MoSPI and the Reserve Bank), '
            f'as published by the World Bank. For learning only, not financial advice.</p></div>\n</div>')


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
