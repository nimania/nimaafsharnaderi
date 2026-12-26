#!/usr/bin/env python3
"""ویدئوهای تازه را از فید عمومی یوتیوب می‌گیرد و به content/videos.json اضافه می‌کند.
جلدها در assets/videos/ ذخیره می‌شوند تا بدون دسترسی به یوتیوب هم دیده شوند.
برنامهٔ هر ویدئو از نام آن در عنوان، و بعد از پلی‌لیست تشخیص داده می‌شود. نیاز: Pillow"""
import io, json, pathlib, re, sys, time, urllib.request
import xml.etree.ElementTree as ET
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "content/video-programs.json").read_text("utf-8"))
OUT, THUMBS = ROOT / "content/videos.json", ROOT / "assets/videos"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}


def get(url):
    for n in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                return r.read()
        except Exception as e:
            err = e
            if getattr(e, "code", 0) == 404 and "ytimg" in url:
                break
            time.sleep(3 * (n + 1))
    raise err


def plain(s):
    return re.sub(r"[\u064b-\u0652\u200c\s]", "", s.replace("ي", "ی").replace("ك", "ک"))


def feed(playlist):
    root = ET.fromstring(get("https://www.youtube.com/feeds/videos.xml?playlist_id=" + playlist))
    for e in root.findall("a:entry", NS):
        if e.findtext("yt:channelId", "", NS) != CFG["channel"]:
            continue
        yield {"id": e.findtext("yt:videoId", "", NS), "title": " ".join(e.findtext("a:title", "", NS).split()), "published": e.findtext("a:published", "", NS)}


def by_title(title, playlist=""):
    """اگر نام چند برنامه در عنوان باشد، پلی‌لیست تعیین می‌کند."""
    hits = [p["key"] for p in CFG["programs"] if plain(p["name"]) in plain(title)]
    return playlist if playlist in hits or not hits else hits[0]


def thumb(vid):
    path = THUMBS / (vid + ".webp")
    if path.exists():
        return
    for name in ("maxresdefault", "hq720", "sddefault", "hqdefault"):
        try:
            im = Image.open(io.BytesIO(get(f"https://i.ytimg.com/vi/{vid}/{name}.jpg"))).convert("RGB")
        except Exception:
            continue
        w, h = im.size
        if w < 400:
            continue
        nh = round(w * 9 / 16)
        im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh)).resize((640, 360), Image.LANCZOS).save(path, "WEBP", quality=78, method=6)
        return


THUMBS.mkdir(parents=True, exist_ok=True)
old = {v["id"]: v for v in json.loads(OUT.read_text("utf-8"))} if OUT.exists() else {}
new, ok = dict(old), 0
# UULF + شناسهٔ کانال: فهرست ویدئوهای بلند، بدون شورتز
for key, pl in [("", "UULF" + CFG["channel"][2:])] + [(p["key"], p["playlist"]) for p in CFG["programs"] if p.get("playlist")]:
    try:
        for v in feed(pl):
            ok += 1
            v["program"] = by_title(v["title"], key or new.get(v["id"], {}).get("program", ""))
            new[v["id"]] = v
    except Exception as e:
        print("feed failed", pl, e, file=sys.stderr)
if not ok:
    sys.exit("هیچ فیدی خوانده نشد؛ فهرست قبلی دست‌نخورده ماند.")
items = sorted(new.values(), key=lambda v: v["published"], reverse=True)
items = [v for i, v in enumerate(items) if i < CFG["keep"] or v["id"] == CFG["featured"]]
for v in items:
    thumb(v["id"])
items = [v for v in items if (THUMBS / (v["id"] + ".webp")).exists()]
keep = {v["id"] for v in items}
for f in THUMBS.glob("*.webp"):
    if f.stem not in keep:
        f.unlink()
OUT.write_text("[\n" + ",\n".join(json.dumps(v, ensure_ascii=False) for v in items) + "\n]\n", "utf-8")
print(ok, "feed entries;", len(items), "videos;", len(keep - set(old)), "new")
