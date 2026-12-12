#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""commons_search3_112.py — passe 3 ciblée (slots critiques restants).
Commons + Openverse. Sortie : candidates-commons3.json"""
import json, os, re, time, urllib.parse, urllib.request

R = "/home/z/my-project/harch-security/qa/chantier112/research"
OUT = os.path.join(R, "candidates-commons3.json")
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)"}

QUERIES = {
    "hero-datacenter": (["Google data center", "Wikimedia servers", "data center Google",
                          "Hamina data center", "Connie Zhou data center", "Facebook data center"], 1920, False),
    "cat-threat":      (["supercomputer", "MareNostrum", "CERN Computer Centre",
                          "server room red", "IBM supercomputer"], 1400, False),
    "company-about":   (["coworking", "startup office", "shared workspace office",
                          "modern meeting room", "office building lobby interior"], 1600, False),
    "band-join":       (["coworking space people", "developer meeting office", "GitHub office",
                          "technology company employees working"], 1600, False),
    "careers":         (["programmer laptop office", "student laptop library"], 1400, False),
}

# Openverse (simple requêtes) pour office/team
OV = {
    "company-about": ["office interior", "coworking", "conference room"],
    "band-join": ["team meeting office", "people working office", "coworking space"],
    "careers": ["programmer laptop", "developer working"],
}

def api(params, base="commons", tries=3):
    url = (base == "commons" and "https://commons.wikimedia.org/w/api.php?"
           or "https://api.openverse.org/v1/images/?") + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    for t in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if t == tries - 1:
                print("   api err:", str(e)[:60]); return None
            time.sleep(4)

def search_titles(term, limit=16):
    d = api({"action": "query", "list": "search", "srsearch": term + " filetype:bitmap",
             "srnamespace": "6", "srlimit": str(limit), "format": "json"})
    return [x["title"] for x in (d or {}).get("query", {}).get("search", [])] if d else []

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
        out.append({"title": p.get("title", ""), "url": ii.get("url"),
                    "descpage": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(p.get("title", "").replace(" ", "_")),
                    "w": ii.get("width", 0), "h": ii.get("height", 0),
                    "license": m("LicenseShortName") or m("UsageTerms") or "", "artist": artist})
    return out

OK_LIC = re.compile(r"cc0|public domain|pd|cc by(?!-sa)|cc-by(?!-sa)|attribution", re.I)
BAD_LIC = re.compile(r"share-alike|noncommercial|no derivatives|fair use", re.I)

def ov(q):
    d = api({"q": q, "license": "cc0,by,pdm", "page_size": "8"}, base="ov")
    if not d: return []
    out = []
    for x in d.get("results", []):
        w = x.get("width") or 0
        out.append({"title": (x.get("title") or "")[:100], "url": x.get("url"),
                    "descpage": x.get("foreign_landing_url"),
                    "w": w, "h": x.get("height") or 0,
                    "license": "%s %s" % (x.get("license") or "", x.get("license_version") or ""),
                    "artist": (x.get("creator") or "")[:80], "source": x.get("source")})
    return out

def main():
    results = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for slot, (terms, min_w, portrait) in QUERIES.items():
        cands = list(results.get(slot, []))
        seen = set(c["url"] for c in cands)
        for term in terms:
            if len(cands) >= 8: break
            titles = search_titles(term)
            time.sleep(2.2)
            if not titles: continue
            for x in imageinfo(titles[:12]):
                time.sleep(0)
                if x["url"] in seen or x["w"] < min_w: continue
                if portrait and x["h"] < 1100: continue
                if not OK_LIC.search(x["license"]) or BAD_LIC.search(x["license"]): continue
                seen.add(x["url"]); cands.append(x)
            time.sleep(2.2)
        # Openverse en complément
        for q in OV.get(slot, []):
            for x in ov(q):
                if x["url"] in seen or x["w"] < min_w: continue
                seen.add(x["url"]); cands.append(x)
            time.sleep(1.2)
        results[slot] = cands
        print("%-18s %d candidats v3" % (slot, len(cands)), flush=True)
    json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("TOTAL:", sum(len(v) for v in results.values()))

if __name__ == "__main__":
    main()
