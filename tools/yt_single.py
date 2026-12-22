"""Upload one video to Economics By Dattatray as PRIVATE, or (mode "public", only after his yes) make it public.
Reads youtube-single/run.json: {"mode": "upload", "item": "ep01"} or {"mode": "public", "item": "ep01"}.
Item metadata in youtube-single/<item>.json. The file comes as parts in youtube-single/files/<item>.mp4.part*
(each under GitHub's 100 MB limit), joined and hash-checked before upload. Results in youtube-single/results/.
Uses tools/yt_api.py (token refresh, resumable upload). Never prints a secret."""
import hashlib, glob, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_api as Y
ROOT = Y.ROOT; D = os.path.join(ROOT, "youtube-single"); RES = os.path.join(D, "results")
CHANNEL = "UCUdaIrWyAh6ZCfv25HRcyMA"   # Economics By Dattatray, confirmed by the private test clip on 20 Dec 2026
run = json.load(open(os.path.join(D, "run.json"))); item = run["item"]; meta = json.load(open(os.path.join(D, item + ".json")))
os.makedirs(RES, exist_ok=True); out_path = os.path.join(RES, item + ".json")
rec = json.load(open(out_path)) if os.path.exists(out_path) else {}
now = lambda: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
def save(): json.dump(rec, open(out_path, "w"), indent=2, ensure_ascii=False); print(json.dumps(rec, indent=2, ensure_ascii=False))
tok, info = Y.access_token()
if not tok:
    rec["last_error"] = {"time_utc": now(), "token_refresh": info}; save(); sys.exit(1)

if run["mode"] in ("upload", "upload_public"):
    pub = run["mode"] == "upload_public"
    if pub and (run.get("approved_by_him") is not True or rec.get("public_copy")):
        print("public copy needs his approval in run.json and is uploaded once"); sys.exit(0 if rec.get("public_copy") else 1)
    if not pub and rec.get("youtube_id"):
        print("already uploaded:", rec["youtube_id"]); sys.exit(0)
    path = "/tmp/" + item + ".mp4"
    with open(path, "wb") as f:
        for p in sorted(glob.glob(os.path.join(D, "files", item + ".mp4.part*"))): f.write(open(p, "rb").read())
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    want = open(os.path.join(D, "files", item + ".sha256")).read().strip()
    if h != want:
        rec["last_error"] = {"time_utc": now(), "error": "joined file hash does not match, uploaded nothing"}; save(); sys.exit(1)
    desc = open(os.path.join(D, "files", meta["description_file"]), encoding="utf-8").read().strip()
    body = {"snippet": {"title": meta["title"], "description": desc, "tags": meta.get("tags", []), "categoryId": "27",
                        "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "public" if pub else "private", "selfDeclaredMadeForKids": False, "embeddable": True,
                       "containsSyntheticMedia": bool(meta.get("contains_synthetic_media", False))}}
    res, err = Y.resumable_upload(tok, path, body)
    if err:
        rec["last_error"] = {"time_utc": now(), **err}; save(); sys.exit(1)
    r = {"youtube_id": res["id"], "title": meta["title"], "privacy": res["status"]["privacyStatus"],
         "channel_id": res["snippet"]["channelId"], "channel_ok": res["snippet"]["channelId"] == CHANNEL,
         "uploaded_utc": now(), "file_sha256": h}
    th = os.path.join(D, "files", meta["thumbnail"])
    st, _, raw = Y.http("POST", Y.UPLOAD + "/thumbnails/set?videoId=" + res["id"], tok, data=open(th, "rb").read(),
                        headers={"Content-Type": "image/png"})
    r["thumbnail"] = "set" if st == 200 else {"status": st, **Y.api_error(raw)}
    if pub: rec["public_copy"] = r
    else: rec.update(r)
    save(); sys.exit(0)

if run["mode"] == "probe":   # same privacy (private) sent back: changes nothing, shows whether the key may update videos
    vid = rec.get("youtube_id")
    body = {"id": vid, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "embeddable": True,
                                  "containsSyntheticMedia": bool(meta.get("contains_synthetic_media", False))}}
    st, _, raw = Y.http("PUT", Y.API + "/videos?part=status", tok, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    rec["update_probe"] = {"time_utc": now(), "scope": info.get("scope"), "status": st, **({} if st == 200 else Y.api_error(raw))}
    save(); sys.exit(0)

if run["mode"] == "public":
    vid = rec.get("youtube_id")
    if not vid or run.get("youtube_id") != vid or run.get("approved_by_him") is not True:
        rec["last_error"] = {"time_utc": now(), "error": "public mode needs the uploaded id and his approval in run.json"}; save(); sys.exit(1)
    body = {"id": vid, "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "embeddable": True,
                                  "containsSyntheticMedia": bool(meta.get("contains_synthetic_media", False))}}
    st, _, raw = Y.http("PUT", Y.API + "/videos?part=status", tok, data=json.dumps(body).encode(),
                        headers={"Content-Type": "application/json"})
    rec["make_public"] = {"time_utc": now(), "status": st, **({} if st == 200 else Y.api_error(raw))}
    if st == 200: rec["privacy"] = json.loads(raw)["status"]["privacyStatus"]
    save(); sys.exit(0 if st == 200 else 1)
