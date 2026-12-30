import json, pathlib, sys
sys.path.insert(0, "tools")
from mospi import MoSPI
OUT = pathlib.Path("probe"); OUT.mkdir(exist_ok=True)
m = MoSPI()
def save(name, fn):
    try: r = fn()
    except Exception as e: r = {"ERROR": str(e)}
    (OUT / f"{name}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False)[:150000])
save("data_CPI_2012", lambda: m.tool("get_data", dataset="CPI", filters={"base_year": "2012", "series": "Current", "year": "2023,2024,2025", "state_code": "99", "sector_code": "3", "group_code": "0", "limit": "100"}))
save("data_NAS_22a", lambda: m.tool("get_data", dataset="NAS", filters={"base_year": "2022-23", "series": "Current", "frequency_code": "Annually", "indicator_code": "22", "limit": "100"}))
save("data_NAS_22q", lambda: m.tool("get_data", dataset="NAS", filters={"base_year": "2022-23", "series": "Current", "frequency_code": "Quarterly", "indicator_code": "22", "limit": "100"}))
save("data_RBI_47", lambda: m.tool("get_data", dataset="RBI", filters={"sub_indicator_code": "47", "year": "2024,2025,2026", "limit": "300"}))
save("data_PLFS_m", lambda: m.tool("get_data", dataset="PLFS", filters={"indicator_code": "3", "frequency_code": "3", "year": "all", "age_code": "1", "gender_code": "3", "sector_code": "3", "limit": "100"}))
