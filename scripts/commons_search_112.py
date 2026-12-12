#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""commons_search_112.py — Chantier 112 : recherche Wikimedia Commons (par
API, licence vérifiée via extmetadata) pour les slots encore vides.

Sortie : qa/chantier112/research/candidates-commons.json
"""
import json, os, re, time, urllib.parse, urllib.request

OUT = "/home/z/my-project/harch-security/qa/chantier112/research/candidates-commons.json"
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)"}

QUERIES = {
    # slot : (termes de recherche Commons, min_largeur, portrait?)
    "cat-network":      (["network switch ethernet", "server room network cables"], 1600, False),
    "cat-identity":     (["fingerprint scanner", "biometric authentication"], 1200, False),
    "cat-operations":   (["network operations center", "control room monitors", "flight control room"], 1600, False),
    "cat-data":         (["server room storage", "data center servers", "hard disk array"], 1600, False),
    "cat-cryptography": (["quantum computer", "IBM quantum computer", "dilution refrigerator"], 1200, False),
    "cat-threat":       (["computer security hacker", "malware analysis screen", "code on screen dark"], 1200, False),
    "ind-healthcare":   (["hospital corridor modern", "operating room", "medical technology"], 1600, False),
    "ind-manufacturing":(["industrial robot", "factory automation line", "automotive assembly line"], 1600, False),
    "ind-retail-ecommerce": (["distribution warehouse", "parcel conveyor", "fulfillment center"], 1600, False),
    "ind-education":    (["university campus library", "university building modern"], 1600, False),
    "ind-public-sector": (["government building", "ministry building facade", "parliament building"], 1600, False),
    "ind-small-medium-business": (["office team working", "coworking space", "open space office"], 1400, False),
    "blog-rsa-hides":   (["circuit board macro", "motherboard closeup", "microchip macro"], 900, True),
    "blog-ransomware":  (["server room backup", "tape library", "data backup"], 900, True),
    "blog-law-proof":   (["law books library", "official journal", "legal documents"], 900, True),
    "blog-morocco-data": (["Casablanca finance city", "Casablanca modern building", "Morocco business"], 900, True),
    "blog-passi-verify": (["audit checklist", "inspection clipboard", "certification audit"], 900, True),
    "blog-outsourcing": (["business meeting office", "professional meeting"], 900, True),
    "band-join":        (["engineers office team", "software team working", "developers team"], 1600, False),
    "hero-datacenter":  (["data center aisle", "datacenter racks", "server aisle"], 1920, False),
    "company-about":    (["technology company office", "modern office interior"], 1600, False),
    "careers":          (["developer working laptop", "programmer screen code"], 1600, False),
    "platform":         (["patch panel cables", "fiber optic patch", "cable management rack"], 1600, False),
    "blog-nist-8547":   (["quantum computer"], 900, True),
    "blog-zero-trust":  (["server room aisle"], 900, True),
    "cat-cloud":        (["data center corridor", "server racks corridor"], 1600, False),
    "cat-endpoint":     (["laptop office desk", "thinkpad desk"], 1600, False),
    "cat-architecture": (["modern architecture facade", "glass facade building"], 1600, False),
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

def search_titles(term, limit=12):
    d = api({"action": "query", "list": "search", "srsearch": term + " filetype:bitmap",
             "srnamespace": "6", "srlimit": str(limit), "format": "json"})
    if not d: return []
    return [x["title"] for x in d.get("query", {}).get("search", [])]

def imageinfo(titles):
    d = api({"action": "query", "titles": "|".join(titles), "prop": "imageinfo",
             "iiprop": "url|size|mime|extmetadata", "format": "json"})
    if not d: return []
    pages = d.get("query", {}).get("pages", {})
    out = []
    for pid, p in pages.items():
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii: continue
        meta = ii.get("extmetadata") or {}
        def m(k): return ((meta.get(k) or {}).get("value") or "").strip()
        lic = m("LicenseShortName") or m("UsageTerms") or ""
        artist = re.sub(r"<[^>]+>", "", m("Artist") or "")[:80]
        credit = re.sub(r"<[^>]+>", "", m("Credit") or "")[:80]
        out.append({
            "title": p.get("title", ""), "url": ii.get("url"),
            "descpage": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(p.get("title", "").replace(" ", "_")),
            "w": ii.get("width", 0), "h": ii.get("height", 0),
            "license": lic, "artist": artist, "credit": credit,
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
            infos = imageinfo(titles[:10])
            time.sleep(2.5)
            for x in infos:
                if x["url"] in seen: continue
                if x["w"] < min_w: continue
                if portrait and x["h"] < 1100: continue
                if not OK_LIC.search(x["license"]) or BAD_LIC.search(x["license"]):
                    continue
                seen.add(x["url"]); cands.append(x)
        results[slot] = cands
        print("%-28s %d candidats Commons" % (slot, len(cands)), flush=True)
    json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)
    total = sum(len(v) for v in results.values())
    empty = [k for k, v in results.items() if not v]
    print("TOTAL: %d | vides restants: %s" % (total, empty or "aucun"))

if __name__ == "__main__":
    main()
