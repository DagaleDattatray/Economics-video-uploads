"""Pull official figures for each indicator from the World Bank API.

No API key, no AI model, standard library only. For each indicator it writes
data/<id>.json. If a pull fails or looks wrong, the old file is kept and the
run reports it, so a bad week never blanks a page.
"""
import json
import pathlib
import sys
import time
import urllib.request
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.worldbank.org/v2"


def get_json(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "india-in-numbers/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # network hiccup: wait and try again
            last = e
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"could not read {url}: {last}")


def pull(ind):
    url = (f"{API}/country/IND/indicator/{ind['wb_code']}"
           f"?format=json&per_page=200&date={ind['from_year']}:2100")
    body = get_json(url)
    if not isinstance(body, list) or len(body) < 2 or not body[1]:
        raise RuntimeError(f"unexpected reply for {ind['wb_code']}: {str(body)[:200]}")
    meta, rows = body[0], body[1]
    points = []
    for row in rows:
        if row.get("countryiso3code") != "IND" or row["indicator"]["id"] != ind["wb_code"]:
            raise RuntimeError(f"reply is not India / {ind['wb_code']}")
        if row.get("value") is None:
            continue
        points.append({"year": int(row["date"]), "value": float(row["value"])})
    points.sort(key=lambda p: p["year"])
    info = get_json(f"{API}/indicator/{ind['wb_code']}?format=json")
    note = {}
    if isinstance(info, list) and len(info) > 1 and info[1]:
        i0 = info[1][0]
        note = {"name": i0.get("name"), "source_note": i0.get("sourceNote"),
                "source_org": i0.get("sourceOrganization")}
    return {
        "id": ind["id"],
        "wb_code": ind["wb_code"],
        "source_last_updated": meta.get("lastupdated"),
        "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "points": points,
        "definition": note,
        "api_url": url,
    }


def sane(ind, new, old):
    pts = new["points"]
    if len(pts) < 3:
        return "fewer than 3 data points"
    if old and len(pts) < len(old.get("points", [])) - 1:
        return "lost data points compared with last week"
    for p in pts:
        v = p["value"]
        if ind["unit"] == "percent" and not -50 < v < 100:
            return f"odd value {v} in {p['year']}"
        if ind["unit"] == "usd_billion" and not 0 < v < 1e14:
            return f"odd value {v} in {p['year']}"
    return None


def main():
    cfg = json.loads((ROOT / "indicators.json").read_text())
    problems, changed = [], []
    for ind in cfg["indicators"]:
        path = ROOT / "data" / f"{ind['id']}.json"
        old = json.loads(path.read_text()) if path.exists() else None
        try:
            new = pull(ind)
        except Exception as e:
            problems.append(f"{ind['id']}: {e}")
            continue
        why = sane(ind, new, old)
        if why:
            problems.append(f"{ind['id']}: kept last week's data ({why})")
            continue
        if not old or old["points"] != new["points"]:
            changed.append(ind["id"])
        path.write_text(json.dumps(new, indent=1) + "\n")
        last = new["points"][-1]
        print(f"{ind['id']}: {len(new['points'])} points, latest {last['year']} = {last['value']:.4g}")
    print("changed:", ", ".join(changed) or "none")
    for p in problems:
        print("PROBLEM:", p)
    # Fail the run (so GitHub emails him) only if every indicator failed.
    if len(problems) == len(cfg["indicators"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
