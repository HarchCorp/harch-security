#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract the real URL map from the QA'd v2 build (sitemap.xml) for the architecture doc."""
import re, collections, json

SM = "/home/z/my-project/scripts/out/site/sitemap.xml"
urls = re.findall(r"<loc>(.*?)</loc>", open(SM, encoding="utf-8").read())

groups = collections.OrderedDict()
for u in urls:
    path = u.replace("https://harchsecurity.tech", "")
    parts = path.strip("/").split("/")
    lang = parts[0]
    key = "/".join(parts[1:3]) if len(parts) > 2 else (parts[1] if len(parts) > 1 else "(home)")
    groups.setdefault(key, {"en": 0, "fr": 0, "sample": path})

for u in urls:
    path = u.replace("https://harchsecurity.tech", "")
    parts = path.strip("/").split("/")
    key = "/".join(parts[1:3]) if len(parts) > 2 else (parts[1] if len(parts) > 1 else "(home)")
    groups[key][parts[0]] += 1

print(f"total URLs in sitemap: {len(urls)}")
for k in sorted(groups):
    g = groups[k]
    print(f"{k:42s} en={g['en']:2d} fr={g['fr']:2d}   e.g. {g['sample']}")

# search index stats
idx = json.load(open("/home/z/my-project/scripts/out/site/assets/js/search-index.json", encoding="utf-8"))
print(f"\nsearch index entries: {len(idx)} (en={sum(1 for i in idx if i['l']=='en')}, fr={sum(1 for i in idx if i['l']=='fr')})")
