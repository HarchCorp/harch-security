#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""commons_cat_112.py — passe 4 : catégories Commons (Google data centers,
server rooms, data centers) — les vraies photos de centres de données."""
import json, os, re, time, urllib.parse, urllib.request

R = "/home/z/my-project/harch-security/qa/chantier112/research"
OUT = os.path.join(R, "candidates-commons4.json")
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)"}

CATS = ["Category:Google data centers", "Category:Server rooms", "Category:Data centers",
        "Category:Data centers by country", "Category:Network operations centers"]

def api(params, tries=3):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    for t in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if t == tries - 1:
                print("   api err:", str(e)[:60]); return None
            time.sleep(4)

OK_LIC = re.compile(r"cc0|public domain|pd|cc by(?!-sa)|cc-by(?!-sa)|attribution", re.I)
BAD_LIC = re.compile(r"share-alike|noncommercial|no derivatives|fair use", re.I)

def cat_images(cat, min_w=1920):
    d = api({"action": "query", "generator": "categorymembers", "gcmtitle": cat,
             "gcmtype": "file", "gcmlimit": "50", "prop": "imageinfo",
             "iiprop": "url|size|mime|extmetadata", "format": "json"})
    if not d: return []
    out = []
    pages = d.get("query", {}).get("pages", {})
    # continuation éventuelle ignorée (50 premiers suffisent)
    for pid, p in pages.items():
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii: continue
        if (ii.get("mime") or "") not in ("image/jpeg", "image/png"): continue
        if ii.get("width", 0) < min_w: continue
        meta = ii.get("extmetadata") or {}
        def m(k): return ((meta.get(k) or {}).get("value") or "").strip()
        lic = m("LicenseShortName") or m("UsageTerms") or ""
        if not OK_LIC.search(lic) or BAD_LIC.search(lic): continue
        artist = re.sub(r"<[^>]+>", "", m("Artist") or "")[:80]
        title = p.get("title", "")
        # filtrage anti-diagrammes/plan/texte
        if re.search(r"diagram|map|plan \b|logo|icon|\.svg|chart", title, re.I): continue
        out.append({"title": title, "url": ii.get("url"),
                    "descpage": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
                    "w": ii.get("width", 0), "h": ii.get("height", 0),
                    "license": lic, "artist": artist, "cat": cat})
    return out

def main():
    results = json.load(open(OUT)) if os.path.exists(OUT) else {}
    pool = []
    seen = set()
    for cat in CATS:
        got = cat_images(cat)
        for x in got:
            if x["url"] not in seen:
                seen.add(x["url"]); pool.append(x)
        print("%-28s → %d fichiers CC-BY/PD ≥1920px" % (cat, len(got)), flush=True)
        time.sleep(2.2)
    # tri : plus large d'abord, on garde 20
    pool.sort(key=lambda x: -x["w"])
    results["hero-datacenter"] = pool[:24]
    json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("TOTAL gardés:", len(results["hero-datacenter"]))
    for x in results["hero-datacenter"][:12]:
        print("  ", x["w"], "x", x["h"], "|", x["license"], "|", x["title"][:70])

if __name__ == "__main__":
    main()
