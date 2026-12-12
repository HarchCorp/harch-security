#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""download_cands_112b.py — Chantier 112 : téléchargement (v2, robuste).

Wikimedia → URL de vignette 1920px (thumb) plutôt que l'original (TIFF/PNG
géants). Reprise : fichiers existants sautés. Un slot = ≤5 candidats.
"""
import json, os, time, urllib.request, urllib.parse

R = "/home/z/my-project/harch-security/qa/chantier112/research"
RAW = os.path.join(R, "raw")
os.makedirs(RAW, exist_ok=True)
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)"}

pools = {}
for src in ("candidates-commons.json", "candidates-openverse.json", "candidates-zai.json"):
    p = os.path.join(R, src)
    if os.path.exists(p):
        pools[src] = json.load(open(p))

def wikimedia_thumb(url, width=1920):
    """https://upload.wikimedia.org/wikipedia/commons/a/ab/F.jpg
       → .../commons/thumb/a/ab/F.jpg/1920px-F.jpg (PNG reste PNG, TIF→JPG)"""
    q = urllib.parse.urlparse(url).path
    if "/thumb/" in q: return url
    m = q.replace("/wikipedia/commons/", "/wikipedia/commons/thumb/")
    name = m.rsplit("/", 1)[-1]
    ext = name.rsplit(".", 1)[-1].lower()
    out_ext = "jpg" if ext in ("tif", "tiff") else ext
    thumb_name = "%dpx-%s" % (width, name.rsplit(".", 1)[0] + "." + out_ext)
    return "https://upload.wikimedia.org" + m + "/" + thumb_name

def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 20000:
        return "exists"
    req = urllib.request.Request(url, headers=UA)
    for attempt in (0, 1):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            if len(data) < 30000:
                return "small"
            open(dest, "wb").write(data)
            return "ok"
        except Exception as e:
            if attempt == 1: return "err:%s" % str(e)[:50]
            time.sleep(3)

def ext_of(url):
    q = urllib.parse.urlparse(url).path.lower()
    for e in (".jpg", ".jpeg", ".png", ".webp"):
        if q.endswith(e): return e
    return ".jpg"

def main():
    stats = {"ok": 0, "err": 0, "skip": 0, "small": 0}
    last = {}
    allslots = sorted({s for pool in pools.values() for s in pool})
    for slot in allslots:
        cands, seen = [], set()
        for src in ("candidates-commons.json", "candidates-openverse.json", "candidates-zai.json"):
            for c in pools.get(src, {}).get(slot, []):
                u = c.get("url")
                if u and u not in seen:
                    seen.add(u); cands.append((src, c))
        for i, (src, c) in enumerate(cands[:5]):
            url = c["url"]
            if "upload.wikimedia.org" in url:
                url = wikimedia_thumb(url)
            dom = urllib.parse.urlparse(url).netloc
            now = time.time()
            w = last.get(dom, 0) + 1.2 - now
            if w > 0: time.sleep(min(w, 2.5))
            last[dom] = time.time()
            dest = os.path.join(RAW, "%s--%d%s" % (slot, i, ext_of(url)))
            res = fetch(url, dest)
            if res == "ok": stats["ok"] += 1; c["_file"] = dest
            elif res == "exists": stats["skip"] += 1; c["_file"] = dest
            elif res == "small": stats["small"] += 1
            else:
                stats["err"] += 1; print("   %s %s" % (slot, res), flush=True)
    for src, data in pools.items():
        json.dump(data, open(os.path.join(R, src), "w"), indent=1, ensure_ascii=False)
    print(stats)

if __name__ == "__main__":
    main()
