"""Send the built pages to Blogger as pages.

Safety rule: this script only ever creates DRAFT pages. It never publishes.
You publish each page yourself once, with the Publish button in Blogger.
After that, the weekly run updates the page's content and it stays live.

Needs four repository secrets: BLOG_ID, BLOGGER_CLIENT_ID,
BLOGGER_CLIENT_SECRET, BLOGGER_REFRESH_TOKEN. Without them it only prints
what it would send.
"""
import json
import os
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://www.googleapis.com/blogger/v3"


def call(method, url, token=None, body=None, form=None):
    headers = {"User-Agent": "india-in-numbers/1.0"}
    data = None
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json; charset=utf-8"
    if form is not None:
        data = urllib.parse.urlencode(form).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {url.split('?')[0]} -> {e.code}: {e.read().decode()[:300]}")


def access_token():
    r = call("POST", "https://oauth2.googleapis.com/token", form={
        "client_id": os.environ["BLOGGER_CLIENT_ID"],
        "client_secret": os.environ["BLOGGER_CLIENT_SECRET"],
        "refresh_token": os.environ["BLOGGER_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    })
    return r["access_token"]


def main():
    cfg = json.loads((ROOT / "indicators.json").read_text())
    wanted = [(cfg["site"]["hub_title"], "hub")] + [(i["title"], i["id"]) for i in cfg["indicators"]]
    wanted = [(t, k) for t, k in wanted if (ROOT / "pages" / f"{k}.html").exists()]
    need = ["BLOG_ID", "BLOGGER_CLIENT_ID", "BLOGGER_CLIENT_SECRET", "BLOGGER_REFRESH_TOKEN"]
    if not all(os.environ.get(n) for n in need):
        print("Blogger secrets are not set yet, so nothing was sent. Pages that would be sent:")
        for t, k in wanted:
            print(f"  - {t} ({len((ROOT / 'pages' / f'{k}.html').read_text())} characters)")
        return
    blog = os.environ["BLOG_ID"]
    token = access_token()
    info = call("GET", f"{API}/blogs/{blog}?fields=name,url", token)
    print(f"Blog: {info.get('name')} ({info.get('url')})")
    have = {}
    q = urllib.parse.urlencode([("status", "live"), ("status", "draft"), ("fetchBodies", "false")])
    for p in call("GET", f"{API}/blogs/{blog}/pages?{q}", token).get("items", []):
        have[p["title"]] = p
    links = {k: (have.get(t) or {}).get("url") or "#" for t, k in wanted}
    for title, key in wanted:
        content = (ROOT / "pages" / f"{key}.html").read_text()
        content = re.sub(r"\{\{LINK:([a-z0-9-]+)\}\}", lambda m: links.get(m.group(1), "#"), content)
        page = have.get(title)
        if page:
            call("PATCH", f"{API}/blogs/{blog}/pages/{page['id']}", token, {"content": content})
            print(f"updated ({page.get('status', '?').lower()}): {title}")
        else:
            made = call("POST", f"{API}/blogs/{blog}/pages?isDraft=true", token,
                        {"title": title, "content": content})
            print(f"created as draft: {title} (id {made.get('id')})")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Blogger step failed:", e)
        sys.exit(1)
