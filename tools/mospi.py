"""Tiny client for MoSPI's official eSankhyiki data server (mcp.mospi.gov.in).

It is a plain HTTP JSON-RPC call: no AI model, no key. Used by fetch.py.
"""
import json
import time
import urllib.request

URL = "https://mcp.mospi.gov.in/mcp"
QUERY = "India in Numbers weekly update of official indicators"


class MoSPI:
    def __init__(self):
        self.sid = None
        self.n = 0
        self._rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                 "clientInfo": {"name": "india-in-numbers", "version": "1.0"}})
        try:
            self._rpc("notifications/initialized", {}, notify=True)
        except Exception:
            pass

    def _rpc(self, method, params, notify=False):
        body = {"jsonrpc": "2.0", "method": method, "params": params}
        if not notify:
            self.n += 1
            body["id"] = self.n
        h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
             "User-Agent": "india-in-numbers/1.0", "MCP-Protocol-Version": "2025-06-18"}
        if self.sid:
            h["Mcp-Session-Id"] = self.sid
        last = None
        for i in range(3):
            try:
                req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=h, method="POST")
                with urllib.request.urlopen(req, timeout=120) as r:
                    raw = r.read().decode("utf-8", "replace")
                    self.sid = r.headers.get("Mcp-Session-Id") or self.sid
                    ctype = r.headers.get("Content-Type", "")
                break
            except Exception as e:
                last = e
                time.sleep(5 * (i + 1))
        else:
            raise RuntimeError(f"MoSPI server not reachable: {last}")
        if notify:
            return None
        if "event-stream" in ctype:
            datas = [l[5:].strip() for l in raw.splitlines() if l.startswith("data:")]
            raw = datas[-1] if datas else raw
        msg = json.loads(raw)
        if "error" in msg:
            raise RuntimeError(f"MoSPI error: {msg['error']}")
        return msg["result"]

    def tool(self, name, **args):
        args.setdefault("user_query", QUERY)
        res = self._rpc("tools/call", {"name": name, "arguments": args})
        if res.get("isError"):
            raise RuntimeError(f"MoSPI tool {name} failed: {str(res)[:400]}")
        if "structuredContent" in res and res["structuredContent"]:
            sc = res["structuredContent"]
            return sc.get("result", sc) if isinstance(sc, dict) else sc
        text = "".join(c.get("text", "") for c in res.get("content", []) if c.get("type") == "text")
        try:
            return json.loads(text)
        except Exception:
            return text
