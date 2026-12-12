#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""footage_112.py — Chantier 112 : recherche de VIDÉOS Commons (webm/ogv/mp4)
pour remplacer les 3 clips désert (dunes/sandstorm/CNC).

Pour chaque fichier vidéo : URL directe, résolution, durée, licence, auteur.
Sortie : qa/chantier112/research/footage-candidates.json
"""
import json, os, re, time, urllib.parse, urllib.request

R = "/home/z/my-project/harch-security/qa/chantier112/research"
OUT = os.path.join(R, "footage-candidates.json")
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)"}

TERMS = [
    "data center filetype:video",
    "server room filetype:video",
    "datacenter filetype:video",
    "network operations center filetype:video",
    "supercomputer filetype:video",
    "quantum computer filetype:video",
    "fiber optic filetype:video",
    "circuit board filetype:video",
    "router network filetype:video",
    "data centre filetype:video",
    "cables server filetype:video",
    "IBM quantum filetype:video",
]

def api(params, tries=3):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    for t in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if t == tries - 1:
                print("  api err:", str(e)[:60]); return None
            time.sleep(5)

OK_LIC = re.compile(r"cc0|public domain|pd|cc by(?!-sa)|cc-by(?!-sa)|attribution", re.I)
BAD_LIC = re.compile(r"share-alike|noncommercial|no derivatives|fair use", re.I)

cands = []
seen = set()
for term in TERMS:
    d = api({"action": "query", "list": "search", "srsearch": term,
             "srnamespace": "6", "srlimit": "20", "format": "json"})
    time.sleep(2.5)
    titles = [x["title"] for x in (d or {}).get("query", {}).get("search", [])]
    # ne garde que les vidéos
    vt = [t for t in titles if re.search(r"\.(webm|ogv|mp4|mov)$", t, re.I)]
    if not vt: 
        print("%-40s 0 vidéo" % term, flush=True); continue
    d2 = api({"action": "query", "titles": "|".join(vt[:12]), "prop": "imageinfo",
              "iiprop": "url|size|mime|extmetadata", "format": "json"})
    time.sleep(2.5)
    for pid, p in (d2 or {}).get("query", {}).get("pages", {}).items():
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii: continue
        mime = ii.get("mime", "")
        if "video" not in mime: continue
        meta = ii.get("extmetadata") or {}
        def m(k): return ((meta.get(k) or {}).get("value") or "").strip()
        lic = m("LicenseShortName") or m("UsageTerms") or ""
        if not OK_LIC.search(lic) or BAD_LIC.search(lic): continue
        artist = re.sub(r"<[^>]+>", "", m("Artist") or "")[:80]
        title = p.get("title", "")
        if title in seen: continue
        seen.add(title)
        cands.append({"title": title, "url": ii.get("url"),
                      "descpage": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
                      "w": ii.get("width", 0), "h": ii.get("height", 0),
                      "mime": mime, "bytes": ii.get("size", 0),
                      "license": lic, "artist": artist})
    print("%-40s +%d (total %d)" % (term, len(cands), len(cands)), flush=True)

json.dump(cands, open(OUT, "w"), indent=1, ensure_ascii=False)
print("TOTAL vidéos CC-BY/PD:", len(cands))
for c in sorted(cands, key=lambda x: -x["w"] * x["h"])[:25]:
    print("%5dx%-5d %-6s %5.1f Mo | %-22s | %s" % (c["w"], c["h"], c["mime"].split("/")[-1],
          c["bytes"] / 1e6, c["license"], c["title"][5:70]))
