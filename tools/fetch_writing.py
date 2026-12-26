#!/usr/bin/env python3
"""نوشته‌های منتشرشده در nimania.net را از مخزن عمومی nimasdiner می‌خواند و با یادداشت‌های مطبوعاتی
(content/writing-sources.json) در content/writing.json می‌گذارد. اختیاری: مسیر نسخهٔ محلی nimasdiner."""
import json, pathlib, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://nimania.net"


def load(name):
    if len(sys.argv) > 1:
        return json.loads((pathlib.Path(sys.argv[1]) / "content" / name).read_text("utf-8"))
    with urllib.request.urlopen("https://raw.githubusercontent.com/nimania/nimasdiner/main/content/" + name, timeout=30) as r:
        return json.load(r)


fix = lambda s: " ".join(s.replace("ي", "ی").replace("ك", "ک").split())
out = [{"kind": "press", "label": p["outlet"], **{k: p[k] for k in ("title", "date", "url", "summary")}}
       for p in json.loads((ROOT / "content/writing-sources.json").read_text("utf-8"))["press"]]
for i in load("media-collections.json")["items"]:
    note = i["kind"] == "noktehaye-nima"
    out.append({"kind": "nokteha" if note else "matn", "label": "نکته‌های نیما" if note else "جان ماجرا", "title": i["title"], "date": i["date"], "url": f"{SITE}/{i['kind']}/{i['slug']}/", "summary": i["summary"]})
for e in load("jan-kalam.json")["episodes"]:
    if e["status"] == "published":
        out.append({"kind": "matn", "label": "جان کلام", "title": e["title"], "date": e["publishedAt"], "url": f"{SITE}/jan-kalam/{e['slug']}/", "summary": e["summary"]})
for r in load("reviews.json")["reviews"]:
    if r["status"] == "published" and r["author"] == "نیما افشارنادری":
        out.append({"kind": "review", "label": "نقد رستوران و کافه", "title": r["title"], "date": r["publishedAt"], "url": f"{SITE}/reviews/{r['slug']}/", "summary": r["summary"]})
for o in out:
    o["title"], o["summary"] = fix(o["title"]), fix(o["summary"])
out.sort(key=lambda o: o["date"], reverse=True)
(ROOT / "content/writing.json").write_text("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n]\n", "utf-8")
print(len(out), "writings")
