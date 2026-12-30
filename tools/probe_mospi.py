"""One-off probe: can a plain script read MoSPI's eSankhyiki MCP server?"""
import json, pathlib, urllib.request
OUT = pathlib.Path("probe"); OUT.mkdir(exist_ok=True)
log = []
def rpc(url, method, params, sid=None, rid=1):
    body = {"jsonrpc": "2.0", "method": method, "params": params}
    if rid is not None: body["id"] = rid
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "User-Agent": "india-in-numbers/1.0", "MCP-Protocol-Version": "2025-06-18"}
    if sid: h["Mcp-Session-Id"] = sid
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=h, method="POST")
    with urllib.request.urlopen(req, timeout=90) as r:
        raw = r.read().decode("utf-8", "replace")
        sid2 = r.headers.get("Mcp-Session-Id") or sid
        ctype = r.headers.get("Content-Type", "")
    if "event-stream" in ctype:
        datas = [l[5:].strip() for l in raw.splitlines() if l.startswith("data:")]
        raw = datas[-1] if datas else raw
    try: return json.loads(raw), sid2
    except Exception: return {"raw": raw[:3000]}, sid2
for url in ["https://mcp.mospi.gov.in/mcp", "https://mcp.mospi.gov.in/", "https://mcp.mospi.gov.in/sse"]:
    try:
        init, sid = rpc(url, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                         "clientInfo": {"name": "india-in-numbers", "version": "1.0"}})
        log.append({"url": url, "init": init, "sid": bool(sid)})
        if "result" not in init: continue
        try: rpc(url, "notifications/initialized", {}, sid, rid=None)
        except Exception as e: log.append({"notif_err": str(e)})
        tools, _ = rpc(url, "tools/list", {}, sid, 2)
        (OUT / "tools.json").write_text(json.dumps(tools, indent=1)[:60000])
        ds, _ = rpc(url, "tools/call", {"name": "list_datasets", "arguments": {}}, sid, 3)
        (OUT / "datasets.json").write_text(json.dumps(ds, indent=1)[:80000])
        break
    except Exception as e:
        log.append({"url": url, "error": str(e)[:500]})
(OUT / "log.json").write_text(json.dumps(log, indent=1)[:20000])
print(json.dumps(log, indent=1)[:3000])
