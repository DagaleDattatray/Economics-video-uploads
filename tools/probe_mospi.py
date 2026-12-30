import json, pathlib, sys
sys.path.insert(0, "tools")
from mospi import MoSPI
OUT = pathlib.Path("probe"); OUT.mkdir(exist_ok=True)
m = MoSPI()
def save(name, fn):
    try: r = fn()
    except Exception as e: r = {"ERROR": str(e)}
    (OUT / f"{name}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False)[:150000])
save("data_CPI_2024", lambda: m.tool("get_data", dataset="CPI", filters={"base_year": "2024", "series": "Current", "year": "2025,2026", "state_code": "1", "sector_code": "3", "division_code": "0", "limit": "100"}))
save("meta_CPI_2012", lambda: m.tool("get_metadata", dataset="CPI", base_year="2012", level="Group"))
save("meta_NAS_22", lambda: m.tool("get_metadata", dataset="NAS", indicator_code=22, base_year="2022-23"))
save("meta_RBI_47", lambda: m.tool("get_metadata", dataset="RBI", indicator_code=47))
save("meta_PLFS_3m", lambda: m.tool("get_metadata", dataset="PLFS", indicator_code=3, frequency_code=3))
