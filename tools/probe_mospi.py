import json, pathlib, sys
sys.path.insert(0, "tools")
from mospi import MoSPI
OUT = pathlib.Path("probe"); OUT.mkdir(exist_ok=True)
m = MoSPI()
def save(name, fn):
    try: r = fn()
    except Exception as e: r = {"ERROR": str(e)}
    (OUT / f"{name}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False)[:120000])
save("ind_NAS", lambda: m.tool("get_indicators", dataset="NAS"))
save("ind_PLFS", lambda: m.tool("get_indicators", dataset="PLFS"))
save("ind_RBI", lambda: m.tool("get_indicators", dataset="RBI"))
save("ind_CPI", lambda: m.tool("get_indicators", dataset="CPI"))
save("meta_CPI_2024", lambda: m.tool("get_metadata", dataset="CPI", base_year="2024"))
save("meta_PLFS_3", lambda: m.tool("get_metadata", dataset="PLFS", indicator_code=3))
