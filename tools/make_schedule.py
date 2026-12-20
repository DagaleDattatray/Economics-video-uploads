"""Build youtube/schedule.json from the yt-test folders.
Usage: python3 tools/make_schedule.py PROJECT_DIR FIRST_VIDEO LAST_VIDEO START_DATE(YYYY-MM-DD)"""
import re, glob, os, json, sys, datetime, shutil
P, a, b, start = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), datetime.date.fromisoformat(sys.argv[4])
vids = []
for i, n in enumerate(range(a, b + 1)):
    d = glob.glob(f'{P}/video-{n:02d}-*')[0]; slug = os.path.basename(d)
    md = open(d + '/metadata.md', encoding='utf-8').read()
    pick = int(re.search(r'My pick:\s*(\d)', md).group(1))
    title = re.search(rf'^{pick}\.\s+(.+?)\s+\(\d+ characters\)\s*$', md, re.M).group(1).strip()
    tags = [t.strip() for t in re.search(r'## Tags\s*\n(.+?)\n', md).group(1).split(',') if t.strip()]
    od = f'youtube/videos/{n:02d}'; os.makedirs(od, exist_ok=True)
    shutil.copy(d + '/description.txt', od + '/description.txt')
    shutil.copy(d + '/thumbnail.png', od + '/thumbnail.png')
    day = start + datetime.timedelta(days=i)
    vids.append({"video": f"{n:02d}", "title": title, "publish_ist": f"{day.isoformat()} 18:00",
                 "publish_at_utc": f"{day.isoformat()}T12:30:00Z", "file": f"youtube/files/{slug}.mp4",
                 "thumbnail": od + '/thumbnail.png', "description_file": od + '/description.txt', "tags": tags})
json.dump({"approved": False, "note": "Set approved to true only after Dattatray says yes to this schedule.",
           "expected_channel_id": "UCUdaIrWyAh6ZCfv25HRcyMA", "allow_test_clip_check": True,
           "contains_synthetic_media": False, "videos": vids}, open('youtube/schedule.json', 'w'), indent=2, ensure_ascii=False)
print(len(vids), vids[0]["publish_ist"], vids[-1]["publish_ist"])
