# Writes licences.md and youtube-policy-notes.md for a video.  usage: python3 boiler.py <srcdir> <outdir>
import sys, os, importlib
src, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, src); os.chdir(src)
D = importlib.import_module("docspec")
N = D.NUM
lic = f"""# Licences for everything in Video {N}

| Item | Where it came from | Licence | What it allows |
|---|---|---|---|
| Voice | Dattatray's own voice, VoxCPM 1.5 with an add-on trained on his own "New voice sample", run in the public repo DagaleDattatray/Economics-video-uploads (weights fetched from his private repo, not stored in public) | VoxCPM: Apache-2.0 | Commercial use allowed. The voice is his own. |
| Music | Written in code for this video (source/audio.py), chord progressions by section, drop-outs before big reveals | Original work, no samples | No licence needed, no Content ID risk from third parties |
| Sound effects | Made in code ({D.SFX_NOTE}) | Original work | Same as music |
| Flags | flag-icons 7.8.0 by Lipis | MIT | Commercial use allowed, notice kept in assets/LICENSE-flag-icons.txt |
| Font | Inter by Rasmus Andersson | SIL Open Font License 1.1 | Use in videos allowed, notice in assets/LICENSE-inter-font.txt |
| Map shapes | world-atlas (Natural Earth based) GeoJSON | ISC / public domain | Use allowed |
| Data | {D.DATA_NOTE} | Quoted as facts with credit on screen and in the description | Facts and figures used with credit |
| {D.OBJ_NOTE}, icons, animation | Drawn in code for this channel | Original work | No licence needed |

No stock footage, stock music or third-party clips are used.
"""
pol = f"""# YouTube policy check: Video {N}

The YouTube help pages below were read on 12 Dec 2026 for video 01, and the same answers apply. This is my reading of the pages, not legal advice.

## 1. Inauthentic (mass-produced) content, for monetization
Page: https://support.google.com/youtube/answer/1311392
- How this video fits: {D.ORIGINAL_NOTE} Only the brand bug, caption style and outro are shared with other videos.

## 2. Altered or synthetic content label
Page: https://support.google.com/youtube/answer/14328491
- "Cloning one's own voice to create voice overs or dubs" does not need the label. Clearly animated graphics do not need it. So "Altered content" can be set to No.

## 3. Copyright
- Music and sound effects were made in code. Flags, map shapes and font are under open licences. Data is credited. Details in licences.md.

## 4. Misleading titles, thumbnails and descriptions
Page: https://support.google.com/youtube/answer/2801973
- {D.TITLE_NOTE}

## 5. Sensitive content and neutrality
Pages: https://support.google.com/youtube/answer/10834785 ; https://support.google.com/youtube/answer/6162278
- {D.NEUTRAL_NOTE}
- Made-up examples are marked EXAMPLE on screen.
- Not financial advice: said at the end of the description and on the outro.

## Things he does in Studio
1. Altered content: No (point 2).
2. Made for kids: No.
3. Category Education; title, description, tags and thumbnail from metadata.md and description.txt.
"""
open(f"{out}/licences.md", "w").write(lic)
open(f"{out}/youtube-policy-notes.md", "w").write(pol)
import re
def _fix(m): return f"{m.group(1)}{m.group(2)}  ({len(m.group(2))} characters)"
META = re.sub(r"^(\d\. )(.+?)  \(\d+ characters\)$", _fix, D.META, flags=re.M)
open(f"{out}/metadata.md", "w").write(META)
open(f"{out}/facts.md", "w").write(D.FACTS)
import shutil; shutil.copy("spoken.txt", f"{out}/spoken.txt")
t = [l for l in META.splitlines() if l[:3] in ("1. ", "2. ", "3. ")]
for l in t: print(l)
