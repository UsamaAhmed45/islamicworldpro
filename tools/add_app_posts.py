#!/usr/bin/env python3
"""Add Daily Posts pictures for the app (read from /assets/app-posts/posts.json).

  python3 tools/add_app_posts.py FOLDER [--cat ayah|hadith|quote|dua|other] [--home] [--step-minutes 60]
Sub-folders named ayah, hadith, quote(s), dua(s), reminder(s)/other set the category. Files are taken in name order;
the last one is the newest. With --start the app shows each one by itself when its time comes. --home also shows the newest on the app's home slider for 7 days. Duplicates are skipped."""
import argparse, datetime, hashlib, json, pathlib, time
from PIL import Image, ImageOps
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/app-posts"
CAT = {"ayah":"ayah","ayat":"ayah","quran":"ayah","hadith":"hadith","hadees":"hadith","quote":"quote","quotes":"quote","dua":"dua","duas":"dua","reminder":"other","reminders":"other","other":"other"}
def save(im, w, q, p):
    im = im.copy()
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(p, "JPEG", quality=q, optimize=True, progressive=True)
a = argparse.ArgumentParser(); a.add_argument("folder"); a.add_argument("--cat", choices=sorted(set(CAT.values()))); a.add_argument("--home", action="store_true"); a.add_argument("--step-minutes", type=int, default=60); a.add_argument("--start", help="YYYY-MM-DD: queue the files from this day, one per --times slot (Qatar time)"); a.add_argument("--times", default="07:00,17:00"); a = a.parse_args()
root = pathlib.Path(a.folder); J = OUT / "posts.json"; data = json.loads(J.read_text()); have = {p["id"] for p in data["posts"]}
files = sorted((f for f in root.rglob("*") if f.suffix.lower() in {".jpg",".jpeg",".png",".webp"} and not f.name.startswith(".") and "__MACOSX" not in f.parts), key=lambda f: f.name.lower())
now = int(time.time() * 1000); new = []; bad = []
def slot(n):
    t = a.times.split(","); d = datetime.date.fromisoformat(a.start) + datetime.timedelta(days=n // len(t)); h, m = map(int, t[n % len(t)].split(":"))
    return int(datetime.datetime(d.year, d.month, d.day, h, m, tzinfo=datetime.timezone(datetime.timedelta(hours=3))).timestamp() * 1000)
for i, f in enumerate(files):
    cat = a.cat or next((CAT[x.lower().strip()] for x in reversed(f.relative_to(root).parts[:-1]) if x.lower().strip() in CAT), None)
    if not cat: bad.append(f.name); continue
    h = hashlib.sha1(f.read_bytes()).hexdigest()[:12]
    if h in have: print("already there:", f.name); continue
    have.add(h); im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    save(im, 1200, 84, OUT / f"{h}.jpg"); save(im, 400, 74, OUT / f"{h}_t.jpg")
    new.append({"id": h, "cat": cat, "ts": slot(len(new)) if a.start else now - (len(files) - 1 - i) * a.step_minutes * 60000, "f": f"{h}.jpg", "t": f"{h}_t.jpg"})
for p in (new if a.start else new[-1:]):
    if a.home: p["home"] = 1
data["posts"] = sorted(data["posts"] + new, key=lambda p: -p["ts"]); J.write_text(json.dumps(data, separators=(",", ":")) + "\n")
print("added", len(new), "total", len(data["posts"])); bad and print("NO CATEGORY:", *bad)
