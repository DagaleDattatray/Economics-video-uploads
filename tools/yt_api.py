"""YouTube Data API v3 helper for the Economics By Dattatray channel.

Modes (from youtube/run.json):
  check     refresh the OAuth token and read what the key can see. Uploads nothing.
  schedule  upload every entry in youtube/schedule.json that is not yet in
            youtube/results/uploaded.json, as PRIVATE with publishAt, then set
            its thumbnail. Runs only when schedule.json has "approved": true.

Secrets come from the environment (YT_CLIENT_ID, YT_CLIENT_SECRET,
YT_REFRESH_TOKEN). Nothing secret is ever printed or written to a file.
Standard library only.
"""
import calendar, json, os, sys, time, urllib.request, urllib.parse, urllib.error

TOKEN_URL = "https://oauth2.googleapis.com/token"
API = "https://www.googleapis.com/youtube/v3"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "youtube", "results")


def http(method, url, token=None, data=None, headers=None, timeout=120):
    h = dict(headers or {})
    if token:
        h["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def access_token():
    body = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }).encode()
    st, _, raw = http("POST", TOKEN_URL, data=body,
                      headers={"Content-Type": "application/x-www-form-urlencoded"})
    j = json.loads(raw or b"{}")
    if st != 200 or "access_token" not in j:
        # error and error_description hold no secret
        return None, {"status": st, "error": j.get("error"), "error_description": j.get("error_description")}
    tok = j["access_token"]
    print("::add-mask::" + tok)
    return tok, {"status": st, "scope": j.get("scope"), "expires_in": j.get("expires_in")}


def api_error(raw):
    try:
        e = json.loads(raw).get("error", {})
        return {"code": e.get("code"), "message": e.get("message"),
                "reasons": [x.get("reason") for x in e.get("errors", [])]}
    except Exception:
        return {"raw": raw[:300].decode("utf-8", "replace")}


def save(name, obj):
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, name), "w") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def check():
    out = {"mode": "check", "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "uploaded_anything": False}
    tok, info = access_token()
    out["token_refresh"] = info
    if tok:
        st, _, raw = http("GET", API + "/channels?part=snippet,status&mine=true", tok)
        if st == 200:
            items = json.loads(raw).get("items", [])
            out["channels"] = [{"id": c["id"], "title": c["snippet"].get("title"),
                                "customUrl": c["snippet"].get("customUrl"),
                                "longUploadsStatus": c.get("status", {}).get("longUploadsStatus")} for c in items]
        else:
            out["channels_list"] = {"status": st, **api_error(raw)}
    save("check.json", out)
    print(json.dumps(out, indent=2))
    return 0 if tok else 1


def resumable_upload(tok, path, meta):
    size = os.path.getsize(path)
    st, hd, raw = http("POST", UPLOAD + "/videos?uploadType=resumable&part=snippet,status",
                       tok, data=json.dumps(meta).encode(),
                       headers={"Content-Type": "application/json; charset=UTF-8",
                                "X-Upload-Content-Type": "video/mp4",
                                "X-Upload-Content-Length": str(size)})
    if st != 200:
        return None, {"stage": "start", "status": st, **api_error(raw)}
    loc = {k.lower(): v for k, v in hd.items()}["location"]
    sent = 0
    chunk = 16 * 1024 * 1024
    with open(path, "rb") as f:
        tries = 0
        while sent < size:
            f.seek(sent)
            buf = f.read(chunk)
            end = sent + len(buf) - 1
            st, hd, raw = http("PUT", loc, tok, data=buf, timeout=600,
                               headers={"Content-Length": str(len(buf)),
                                        "Content-Range": f"bytes {sent}-{end}/{size}"})
            if st in (200, 201):
                return json.loads(raw), None
            if st == 308:
                rng = {k.lower(): v for k, v in hd.items()}.get("range")
                sent = int(rng.split("-")[1]) + 1 if rng else 0
                tries = 0
                continue
            tries += 1
            if st >= 500 and tries < 6:
                time.sleep(5 * tries)
                st2, hd2, _ = http("PUT", loc, tok, data=b"",
                                   headers={"Content-Length": "0", "Content-Range": f"bytes */{size}"})
                rng = {k.lower(): v for k, v in hd2.items()}.get("range")
                sent = int(rng.split("-")[1]) + 1 if (st2 == 308 and rng) else 0
                continue
            return None, {"stage": "send", "status": st, **api_error(raw)}
    return None, {"stage": "send", "status": "incomplete"}


def schedule():
    sched = json.load(open(os.path.join(ROOT, "youtube", "schedule.json")))
    if sched.get("approved") is not True:
        print("schedule.json is not approved; uploading nothing.")
        return 0
    done_path = os.path.join(RES, "uploaded.json")
    done = json.load(open(done_path)) if os.path.exists(done_path) else {}
    tok, info = access_token()
    if not tok:
        save("last-run.json", {"mode": "schedule", "token_refresh": info})
        return 1
    want = sched.get("expected_channel_id")
    st, _, raw = http("GET", API + "/channels?part=snippet&mine=true", tok)
    how = "channels.list"
    if st == 200:
        ids = [c["id"] for c in json.loads(raw).get("items", [])]
    elif st == 403 and sched.get("allow_test_clip_check") and "test_clip" not in done:
        # The key can only upload, so upload a 3-second private clip and read
        # which channel YouTube put it on. It stays private; delete it in Studio.
        how = "test clip"
        res, err = resumable_upload(tok, os.path.join(ROOT, "youtube", "check-clip.mp4"), {
            "snippet": {"title": "Channel check - safe to delete", "description": "Private test upload.",
                        "categoryId": "27"},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False}})
        ids = [res["snippet"]["channelId"]] if res else []
        done["test_clip"] = {"youtube_id": res["id"] if res else None, "channel_id": ids[0] if ids else None,
                             "error": err, "uploaded_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        save("uploaded.json", done)
    elif "test_clip" in done:
        how = "earlier test clip"
        ids = [done["test_clip"].get("channel_id")]
    else:
        ids = []
    if not want or want not in ids:
        msg = {"mode": "schedule", "stopped": "channel not confirmed, uploaded no video",
               "checked_by": how, "channels_list_status": st, "channel_ids_seen": ids}
        save("last-run.json", msg)
        print(json.dumps(msg, indent=2))
        return 1
    log = []
    limit = int(os.environ.get("MAX_UPLOADS", "60"))
    now = time.time()
    for e in sched["videos"]:
        key = e["video"]
        if key in done:
            continue
        if limit <= 0:
            break
        pub = calendar.timegm(time.strptime(e["publish_at_utc"], "%Y-%m-%dT%H:%M:%SZ"))
        if pub < now + 3600:
            log.append({"video": key, "skipped": "publish time is less than 1 hour away"})
            continue
        path = os.path.join(ROOT, e["file"])
        if not os.path.exists(path):
            log.append({"video": key, "skipped": "file not found: " + e["file"]})
            continue
        desc = open(os.path.join(ROOT, e["description_file"]), encoding="utf-8").read().strip()
        meta = {
            "snippet": {"title": e["title"], "description": desc, "tags": e.get("tags", []),
                        "categoryId": "27", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "private", "publishAt": e["publish_at_utc"],
                       "selfDeclaredMadeForKids": False, "embeddable": True,
                       "containsSyntheticMedia": bool(sched.get("contains_synthetic_media", False))},
        }
        res, err = resumable_upload(tok, path, meta)
        if err:
            log.append({"video": key, "error": err})
            if err.get("reasons") and any(r in ("quotaExceeded", "uploadLimitExceeded") for r in err["reasons"]):
                break
            continue
        vid = res["id"]
        rec = {"youtube_id": vid, "title": e["title"], "publish_at_utc": e["publish_at_utc"],
               "privacy": res.get("status", {}).get("privacyStatus"),
               "uploaded_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        th = e.get("thumbnail")
        if th and os.path.exists(os.path.join(ROOT, th)):
            ct = "image/png" if th.endswith(".png") else "image/jpeg"
            st, _, raw = http("POST", UPLOAD + "/thumbnails/set?videoId=" + vid, tok,
                              data=open(os.path.join(ROOT, th), "rb").read(),
                              headers={"Content-Type": ct})
            rec["thumbnail"] = "set" if st == 200 else {"status": st, **api_error(raw)}
        done[key] = rec
        save("uploaded.json", done)
        log.append({"video": key, "ok": vid})
        limit -= 1
    save("last-run.json", {"mode": "schedule", "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "log": log})
    print(json.dumps(log, indent=2))
    return 0


if __name__ == "__main__":
    mode = json.load(open(os.path.join(ROOT, "youtube", "run.json"))).get("mode")
    sys.exit(check() if mode == "check" else schedule() if mode == "schedule" else 2)
