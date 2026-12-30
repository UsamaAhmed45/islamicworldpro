#!/usr/bin/env python3
"""Stickers for the app (Android): it reads /assets/app-stickers/packs.json, so a push here shows them without an app update.

  python3 tools/add_stickers.py FOLDER --pack ramadan [--name "Ramadan" --ur "رمضان"] [--first]
FOLDER holds pictures (png/webp/jpg, transparent where possible), one per sticker, in name order. NAME.opus or NAME.m4a
beside a picture is its voice; NAME.txt may hold "emoji|description". A file with a name the pack already has replaces it.
A new pack needs --name and at least 3 stickers. Every change raises image_data_version, which makes phones refresh."""
import argparse, json, pathlib, re, shutil, sys
from PIL import Image, ImageOps
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/app-stickers"
a = argparse.ArgumentParser(); a.add_argument("folder"); a.add_argument("--pack", required=True); a.add_argument("--name"); a.add_argument("--ur"); a.add_argument("--first", action="store_true"); a = a.parse_args()
if not re.fullmatch(r"[a-z0-9_]{1,40}", a.pack): sys.exit("--pack: small letters, digits and _ only")
J = OUT / "packs.json"; data = json.loads(J.read_text()); packs = data["sticker_packs"]; d = OUT / a.pack
p = next((x for x in packs if x["identifier"] == "iwp_" + a.pack), None); fresh = p is None
if fresh:
    if not a.name: sys.exit("a new pack needs --name")
    p = dict(identifier="iwp_" + a.pack, dir=a.pack, name=a.name, publisher="UsamaBuilds", tray_image_file="tray.png", image_data_version="0", publisher_website="https://islamicworldpro.com", privacy_policy_website="https://islamicworldpro.com/privacy", titles={}, stickers=[])
if a.ur: p.setdefault("titles", {})["ur"] = a.ur
files = sorted(f for f in pathlib.Path(a.folder).iterdir() if f.suffix.lower() in {".png", ".webp", ".jpg", ".jpeg"} and f.stem != "tray")
names = {s["image_file"] for s in p["stickers"]} | {re.sub(r"[^A-Za-z0-9_-]", "_", f.stem)[:60] + ".webp" for f in files}
if not 3 <= len(names) <= 30: sys.exit(f"a pack holds 3 to 30 stickers, this would be {len(names)}")
d.mkdir(exist_ok=True)
for f in files:
    n = re.sub(r"[^A-Za-z0-9_-]", "_", f.stem)[:60]; im = ImageOps.exif_transpose(Image.open(f)).convert("RGBA")
    if im.size != (512, 512):
        box = im.getchannel("A").getbbox(); im = im.crop(box) if box else im; im.thumbnail((496, 496), Image.LANCZOS); o = Image.new("RGBA", (512, 512)); o.paste(im, ((512 - im.width) // 2, (512 - im.height) // 2)); im = o
    for q in (90, 80, 70, 60, 50, 40, 30):
        im.save(d / f"{n}.webp", "WEBP", quality=q, method=6)
        if (d / f"{n}.webp").stat().st_size < 99000: break
    else: sys.exit(f"{f.name}: cannot get under 100 KB")
    t = f.with_suffix(".txt"); e, _, txt = (t.read_text().strip() if t.exists() else "").partition("|")
    old = next((s for s in p["stickers"] if s["image_file"] == n + ".webp"), None); s = old or {"image_file": n + ".webp"}
    s["emojis"] = [e] if e else s.get("emojis", ["\U0001F319"]); s["accessibility_text"] = (txt or s.get("accessibility_text") or n.replace("_", " "))[:125]
    for x in (".opus", ".m4a"):
        if f.with_suffix(x).exists(): shutil.copy(f.with_suffix(x), d / (n + x)); s["sound_file"] = n + x
    if not old: p["stickers"].append(s)
if not (d / "tray.png").exists(): Image.open(d / p["stickers"][0]["image_file"]).resize((96, 96), Image.LANCZOS).save(d / "tray.png", optimize=True)
p["image_data_version"] = str(int(p["image_data_version"]) + 1)
if fresh: packs.insert(0, p)
elif a.first: packs.remove(p); packs.insert(0, p)
J.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n"); print(p["identifier"], "version", p["image_data_version"], "stickers", len(p["stickers"]))
