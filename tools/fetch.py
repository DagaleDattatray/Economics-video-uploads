"""Pull official figures for each indicator and save data/<id>.json.

Sources: MoSPI's eSankhyiki data server (CPI, GDP, PLFS) and the World Bank
API (long history, forex reserves). No API key, no AI model, standard library
only. If a pull fails or looks wrong, last week's file is kept and the run
reports it, so a bad week never blanks a page.
"""
import json
import pathlib
import sys
import time
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mospi import MoSPI  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
WB = "https://api.worldbank.org/v2"
MON = ["January", "February", "March", "April", "May", "June", "July", "August",
       "September", "October", "November", "December"]
_mospi = None


def mospi():
    global _mospi
    if _mospi is None:
        _mospi = MoSPI()
    return _mospi


def get_json(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "india-in-numbers/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            last = e
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"could not read {url}: {last}")


def mospi_rows(dataset, filters, tries=4):
    """MoSPI's service sometimes answers a good request with an error, so ask again."""
    last = None
    for i in range(tries):
        try:
            res = mospi().tool("get_data", dataset=dataset, filters=filters)
            if isinstance(res, dict) and isinstance(res.get("data"), list) and res["data"]:
                return res["data"]
            last = f"unexpected MoSPI reply: {str(res)[:300]}"
        except Exception as e:
            last = str(e)
        time.sleep(15 * (i + 1))
    raise RuntimeError(last)


def month_point(year, month_name, value, note=None):
    m = MON.index(month_name.strip().capitalize()) + 1
    p = {"key": f"{int(year)}-{m:02d}", "label": f"{month_name.strip().capitalize()} {int(year)}",
         "value": float(value)}
    if note:
        p["note"] = note
    return p


def worldbank(code, from_year, fiscal=False):
    url = f"{WB}/country/IND/indicator/{code}?format=json&per_page=200&date={from_year}:2100"
    body = get_json(url)
    if not isinstance(body, list) or len(body) < 2 or not body[1]:
        raise RuntimeError(f"unexpected World Bank reply for {code}")
    pts = []
    for row in body[1]:
        if row.get("countryiso3code") != "IND" or row["indicator"]["id"] != code:
            raise RuntimeError("World Bank reply is not India / " + code)
        if row.get("value") is None:
            continue
        y = int(row["date"])
        label = f"{y}-{str(y + 1)[2:]}" if fiscal else str(y)
        pts.append({"key": f"{y}", "label": label, "value": float(row["value"])})
    pts.sort(key=lambda p: p["key"])
    return pts, body[0].get("lastupdated")


def pull_cpi(ind):
    this_year = datetime.now(timezone.utc).year
    old = mospi_rows("CPI", {
        "base_year": "2012", "series": "Current", "year": ",".join(str(y) for y in range(this_year - 3, 2026)),
        "state_code": "99", "sector_code": "3", "group_code": "0", "limit": "100"})
    new = mospi_rows("CPI", {
        "base_year": "2024", "series": "Current", "year": ",".join(str(y) for y in range(2025, this_year + 1)),
        "state_code": "1", "sector_code": "3", "division_code": "0", "limit": "100"})
    pts = {}
    for r in old:
        if r.get("inflation") not in (None, "") and r.get("group") == "General":
            p = month_point(r["year"], r["month"], r["inflation"], "base 2012")
            pts[p["key"]] = p
    for r in new:  # the new series wins wherever both have a month
        if r.get("inflation") not in (None, "") and r.get("division") == "CPI (General)":
            p = month_point(r["year"], r["month"], r["inflation"], "base 2024")
            pts[p["key"]] = p
    return sorted(pts.values(), key=lambda p: p["key"]), "MoSPI"


def pull_plfs(ind):
    rows = mospi_rows("PLFS", {
        "indicator_code": "3", "frequency_code": "3", "year": "all", "age_code": "1",
        "gender_code": "3", "sector_code": "3", "limit": "100"})
    pts = {}
    for r in rows:
        if r.get("value") in (None, ""):
            continue
        if r.get("state") != "All India" or r.get("gender") != "person" or r.get("sector") != "rural + urban":
            continue
        p = month_point(r["year"], r["month"], r["value"])
        pts[p["key"]] = p
    return sorted(pts.values(), key=lambda p: p["key"]), "MoSPI"


def pull_gdp(ind):
    hist, wb_date = worldbank(ind["wb_code"], ind["from_year"], fiscal=True)
    rows = mospi_rows("NAS", {
        "base_year": "2022-23", "series": "Current", "frequency_code": "Annually",
        "indicator_code": "22", "limit": "100"})
    official = {}
    for r in rows:
        if r.get("constant_price") in (None, ""):
            continue
        y = int(r["year"][:4])
        official[str(y)] = {"key": str(y), "label": r["year"], "value": float(r["constant_price"]),
                            "note": f"MoSPI, base 2022-23, {r.get('revision', '')}".strip(", ")}
    if not official:
        raise RuntimeError("MoSPI gave no GDP growth rows")
    pts = {p["key"]: dict(p, note="older series, via World Bank") for p in hist}
    pts.update(official)
    return sorted(pts.values(), key=lambda p: p["key"]), f"MoSPI; World Bank {wb_date}"


def pull_wb(ind):
    pts, d = worldbank(ind["wb_code"], ind["from_year"])
    return pts, f"World Bank {d}"


PULL = {"mospi_cpi": pull_cpi, "mospi_plfs": pull_plfs, "mospi_nas_plus_wb": pull_gdp, "worldbank": pull_wb}


def sane(ind, pts, old):
    if len(pts) < 3:
        return "fewer than 3 data points"
    if old and len(pts) < len(old.get("points", [])) - 1:
        return "lost data points compared with last week"
    if old and old.get("points") and pts[-1]["key"] < old["points"][-1]["key"]:
        return "latest period is older than last week's"
    for p in pts:
        v = p["value"]
        if ind["unit"] == "percent" and not -40 < v < 60:
            return f"odd value {v} for {p['label']}"
        if ind["unit"] == "usd_billion" and not 1e9 < v < 1e14:
            return f"odd value {v} for {p['label']}"
    return None


def main():
    cfg = json.loads((ROOT / "indicators.json").read_text())
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    problems, changed = [], []
    (ROOT / "data").mkdir(exist_ok=True)
    for ind in cfg["indicators"]:
        path = ROOT / "data" / f"{ind['id']}.json"
        old = json.loads(path.read_text()) if path.exists() else None
        try:
            pts, src = PULL[ind["source"]](ind)
        except Exception as e:
            problems.append(f"{ind['id']}: kept last week's data (pull failed: {e})")
            if old:
                old["checked_at"] = today
                old["last_problem"] = str(e)[:300]
                path.write_text(json.dumps(old, indent=1, ensure_ascii=False) + "\n")
            continue
        why = sane(ind, pts, old)
        if why:
            problems.append(f"{ind['id']}: kept last week's data ({why})")
            continue
        if not old or old["points"] != pts:
            changed.append(ind["id"])
        new = {"id": ind["id"], "source": src, "checked_at": today,
               "updated_at": today if (not old or old["points"] != pts) else old.get("updated_at", today),
               "points": pts}
        path.write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n")
        print(f"{ind['id']}: {len(pts)} points, latest {pts[-1]['label']} = {pts[-1]['value']:.4g}")
    print("changed:", ", ".join(changed) or "none")
    for p in problems:
        print("PROBLEM:", p)
    if len(problems) == len(cfg["indicators"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
