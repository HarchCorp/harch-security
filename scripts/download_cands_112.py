#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""download_cands_112.py — Chantier 112 : télécharge les meilleurs candidats
par slot (≤5/slot) vers qa/chantier112/research/raw/ pour QC visuel.
Throttle par domaine (wikimedia/flickr), UA propre, reprise (skip existant).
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

def ext_of(url):
    q = urllib.parse.urlparse(url).path.lower()
    for e in (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"):
        if q.endswith(e): return e
    return ".jpg"

def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 20000:
        return "exists"
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            data = r.read()
        if len(data) < 30000:  # <30 Ko = probablement une erreur/petite vignette
            return "too-small(%d)" % len(data)
        open(dest, "wb").write(data)
        return "ok(%d Ko)" % (len(data) // 1024)
    except Exception as e:
        return "err:%s" % str(e)[:60]

def main(limit_per_slot=5):
    stats = {"ok": 0, "err": 0, "skip": 0}
    last_domain = {"": 0}
    for slot in sorted(pools.get("candidates-commons.json", {}).keys()):
        # ordre de préférence : commons → openverse → z-ai
        cands = []
        seen = set()
        for src in ("candidates-commons.json", "candidates-openverse.json", "candidates-zai.json"):
            for c in pools.get(src, {}).get(slot, []):
                u = c.get("url")
                if u and u not in seen:
                    seen.add(u); cands.append((src, c))
        cands = cands[:limit_per_slot]
        for i, (src, c) in enumerate(cands):
            url = c["url"]
            dom = urllib.parse.urlparse(url).netloc
            # throttle par domaine (2 s)
            now = time.time()
            wait = last_domain.get(dom, 0) + 2.0 - now
            if wait > 0: time.sleep(min(wait, 3))
            last_domain[dom] = time.time()
            dest = os.path.join(RAW, "%s--%d%s" % (slot, i, ext_of(url)))
            res = fetch(url, dest)
            if res.startswith("ok") or res == "exists":
                stats["ok" if res != "exists" else "skip"] += 1
                c["_file"] = dest  # garde la trace dans le pool source
                pools[src if False else src] = pools.get(src, {})
            else:
                stats["err"] += 1
                print("   %s [%s] %s" % (slot, src.split("-")[1][:5], res), flush=True)
    # re-sauvegarde des pools avec les fichiers associés (trace)
    for src, data in pools.items():
        json.dump(data, open(os.path.join(R, src), "w"), indent=1, ensure_ascii=False)
    print(stats)

if __name__ == "__main__":
    main()
