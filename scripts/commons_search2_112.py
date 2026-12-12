#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""commons_search2_112.py — Chantier 112, passe 2 : meilleurs termes pour
les slots faibles (v2). Sortie : candidates-commons2.json
"""
import json, os, re, time, urllib.parse, urllib.request

OUT = "/home/z/my-project/harch-security/qa/chantier112/research/candidates-commons2.json"
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)"}

QUERIES = {
    "band-join":      (["Google office Zurich", "developers at work office", "hackathon", "software company office"], 1600, False),
    "blog-passi-verify": (["technician server maintenance", "data center technician", "engineer inspection server"], 1200, True),
    "cat-threat":     (["Security operations center", "security analyst screens", "programming code screens dark"], 1400, False),
    "cat-network":    (["patch panel network", "network rack", "cable management data center", "ethernet switch rack"], 1400, False),
    "company-about":  (["coworking space office", "modern office interior open plan", "office lobby modern"], 1600, False),
    "ind-retail-ecommerce": (["Amazon fulfillment center", "fulfillment center interior", "distribution center warehouse interior"], 1600, False),
    "hero-datacenter": (["Google data center", "data center cold aisle", "server room modern", "datacenter racks"], 1920, False),
    "careers":        (["developer conference", "programmer laptop cafe", "software engineer portrait work"], 1400, False),
}

def api(params, tries=3):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    for t in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if t == tries - 1:
                print("   api err:", e); return None
            time.sleep(4)

def search_titles(term, limit=14):
    d = api({"action": "query", "list": "search", "srsearch": term + " filetype:bitmap",
             "srnamespace": "6", "srlimit": str(limit), "format": "json"})
    if not d: return []
    return [x["title"] for x in d.get("query", {}).get("search", [])]

def imageinfo(titles):
    d = api({"action": "query", "titles": "|".join(titles), "prop": "imageinfo",
             "iiprop": "url|size|mime|extmetadata", "format": "json"})
    if not d: return []
    out = []
    for pid, p in d.get("query", {}).get("pages", {}).items():
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii: continue
        meta = ii.get("extmetadata") or {}
        def m(k): return ((meta.get(k) or {}).get("value") or "").strip()
        artist = re.sub(r"<[^>]+>", "", m("Artist") or "")[:80]
        out.append({
            "title": p.get("title", ""), "url": ii.get("url"),
            "descpage": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(p.get("title", "").replace(" ", "_")),
            "w": ii.get("width", 0), "h": ii.get("height", 0),
            "license": m("LicenseShortName") or m("UsageTerms") or "",
            "artist": artist,
        })
    return out

OK_LIC = re.compile(r"cc0|public domain|pd|cc by(?!-sa)|cc-by(?!-sa)|attribution", re.I)
BAD_LIC = re.compile(r"sa|share-alike|noncommercial|no derivatives|nd|fair use", re.I)

def main():
    results = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for slot, (terms, min_w, portrait) in QUERIES.items():
        cands = list(results.get(slot, []))
        seen = set(c["url"] for c in cands)
        for term in terms:
            if len(cands) >= 6: break
            titles = search_titles(term)
            time.sleep(2.5)
            if not titles: continue
            infos = imageinfo(titles[:12])
            time.sleep(2.5)
            for x in infos:
                if x["url"] in seen or x["w"] < min_w: continue
                if portrait and x["h"] < 1100: continue
                if not OK_LIC.search(x["license"]) or BAD_LIC.search(x["license"]): continue
                seen.add(x["url"]); cands.append(x)
        results[slot] = cands
        print("%-24s %d candidats v2" % (slot, len(cands)), flush=True)
    json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("TOTAL:", sum(len(v) for v in results.values()))

if __name__ == "__main__":
    main()
