"""Saves a copy of every photo into /images so the site no longer loads them from Wikimedia.
Run once from this folder:  python3 get-photos.py"""
import re, time, urllib.request, urllib.parse, pathlib
here = pathlib.Path(__file__).parent
js = here / "js/photos.js"
text = js.read_text(encoding="utf-8")
out = here / "images"; out.mkdir(exist_ok=True)
T, U = "https://thumb.wikimedia.org/wikipedia/commons/thumb/", "https://upload.wikimedia.org/wikipedia/commons/"
big = re.search(r"BIG=\[(.*?)\]", text)[1]
missing = 0
for key, thumb, direct in re.findall(r"^(\w+):\[(?:th\('(.+?)'\)|U\+'(.+?)'),", text, re.M):
    f = out / (key + ".jpg")
    if f.exists(): continue
    if thumb:
        folder, name = thumb.split("','")
        url = f"{T}{folder}/{name}/{'1920' if key in big else '960'}px-{name}"
    else:
        url = U + direct
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "AhsanAlQasas/1.0 (personal study site)"})
        f.write_bytes(urllib.request.urlopen(req, timeout=60).read()); print("saved", key)
    except Exception as e:
        missing += 1; print("could not save", key, e)
    time.sleep(3)
if missing: print(missing, "photos missing. Run this again in a few minutes.")
else:
    js.write_text(text.replace("const LOCAL=false", "const LOCAL=true"), encoding="utf-8"); print("Done. The site now uses its own copies.")
