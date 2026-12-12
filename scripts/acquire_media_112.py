#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""acquire_media_112.py — Chantier 112 : recherche de candidats (images).

Interroge Openverse (CC-licensed, métadonnées complètes) pour chaque slot
visuel du site. Sortie : qa/chantier112/research/candidates-openverse.json
Un slot = (slot_id, requête(s), ratio, usage). Résultat = candidats avec
licence + créateur + page source + URL directe + dimensions.
"""
import json, os, sys, time, urllib.parse, urllib.request

OUT = "/home/z/my-project/harch-security/qa/chantier112/research/candidates-openverse.json"
UA = {"User-Agent": "HarchSecurity-media-research/1.0 (amine@harchcorp.com)",
      "Accept": "application/json"}

# slot -> (queries, aspect, min_w, notes)
SLOTS = {
    # --- catégories glossaire (paysage ~1920x1100) -------------------------
    "cat-network":        (["network switch ethernet cables data center rack"], "wide", 1600),
    "cat-cloud":          (["data center server racks corridor", "server room data center"], "wide", 1600),
    "cat-endpoint":       (["laptop computer office desk workspace"], "wide", 1600),
    "cat-identity":       (["biometric fingerprint scanner authentication"], "wide", 1400),
    "cat-operations":     (["security operations center monitors network"], "wide", 1600),
    "cat-data":           (["server storage data center hard drives"], "wide", 1600),
    "cat-cryptography":   (["quantum computer laboratory", "encryption chip macro circuit"], "wide", 1600),
    "cat-architecture":   (["modern glass architecture building facade"], "wide", 1600),
    "cat-threat":         (["malware analysis code screen dark"], "wide", 1400),
    # --- industries (paysage) --------------------------------------------
    "ind-financial-services": (["financial district skyscrapers city"], "wide", 1600),
    "ind-healthcare":         (["hospital medical technology equipment"], "wide", 1600),
    "ind-energy-utilities":  (["electricity power transmission grid pylons"], "wide", 1600),
    "ind-manufacturing":      (["industrial robot factory automation"], "wide", 1600),
    "ind-retail-ecommerce":   (["warehouse logistics conveyor parcels"], "wide", 1600),
    "ind-education":          (["university campus modern building"], "wide", 1600),
    "ind-public-sector":      (["government building architecture"], "wide", 1600),
    "ind-transportation-logistics": (["container port cargo terminal cranes"], "wide", 1600),
    "ind-small-medium-business": (["small business team office working"], "wide", 1400),
    # --- couvertures blog (portrait 864x1152) ------------------------------
    "blog-nist-8547":   (["quantum computer", "quantum laboratory"], "tall", 900),
    "blog-rsa-hides":   (["circuit board chip macro"], "tall", 900),
    "blog-zero-trust":  (["server room racks technology"], "tall", 900),
    "blog-ransomware":  (["server backup storage data"], "tall", 900),
    "blog-law-proof":   (["law book legal documents"], "tall", 900),
    "blog-morocco-data": (["casablanca morocco modern architecture"], "tall", 900),
    "blog-passi-verify": (["security audit certification checklist"], "tall", 900),
    "blog-outsourcing": (["business team meeting office"], "tall", 900),
    # --- bande + structurels ----------------------------------------------
    "band-join":     (["engineering team working computers office"], "wide", 1600),
    "hero-datacenter": (["data center cold aisle server racks"], "wide", 1920),
    "company-about":   (["modern office team collaboration technology"], "wide", 1600),
    "careers":         (["software engineer developer working laptop"], "wide", 1600),
    "platform":        (["network cables data center patch panel"], "wide", 1600),
}

def ov_search(query, aspect, min_w, page_size=8, relaxed=False):
    """Recherche Openverse : CC0/BY/PDM, grande taille, ratio large/haut."""
    params = {
        "q": query, "license": "cc0,by,pdm",
        "page_size": str(page_size), "mature": "false",
    }
    if not relaxed:
        params["size"] = "large"
        if aspect == "tall":
            params["aspect_ratio"] = "tall"
    url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                d = json.load(r)
            out = []
            for x in d.get("results", []):
                w = x.get("width") or 0
                if (x.get("filetype") or "").lower() not in ("jpg", "jpeg", "png", "webp", "tiff"):
                    continue
                if aspect == "tall" and x.get("height", 0) < min_w:
                    continue
                if aspect == "wide" and w < min_w:
                    continue
                out.append({
                    "title": (x.get("title") or "")[:120],
                    "url": x.get("url"), "thumb": x.get("thumbnail") or x.get("url"),
                    "license": x.get("license"), "license_version": x.get("license_version"),
                    "license_url": x.get("license_url"), "creator": x.get("creator") or "",
                    "source": x.get("source"), "landing": x.get("foreign_landing_url"),
                    "w": w, "h": x.get("height") or 0,
                    "foreign_identifier": x.get("foreign_identifier"),
                })
            return out
        except Exception as e:
            if attempt == 2:
                print("  ERR %s: %s" % (query[:40], e)); return []
            time.sleep(3)

def main():
    results = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for slot, (queries, aspect, min_w) in SLOTS.items():
        cands = list(results.get(slot, []))
        seen = set(c["url"] for c in cands)
        relaxed = False
        if len(cands) < 4:
            relaxed = True  # second pass without size/aspect filters
        for q in queries:
            got = ov_search(q, aspect, min_w, relaxed=relaxed)
            for c in got:
                key = c["url"]
                if key not in seen:
                    seen.add(key); cands.append(c)
            time.sleep(1.2)
            if len(cands) >= 6: break
        if len(cands) < 3:  # last resort: relaxed + lower min_w
            for q in queries[:1]:
                got = ov_search(q, aspect, max(900, min_w // 2), relaxed=True)
                for c in got:
                    if c["url"] not in seen:
                        seen.add(c["url"]); cands.append(c)
                time.sleep(1.2)
        results[slot] = cands
        print("%-30s %d candidats" % (slot, len(cands)), flush=True)
    json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)
    total = sum(len(v) for v in results.values())
    empty = [k for k, v in results.items() if not v]
    print("TOTAL candidats: %d | slots vides: %s" % (total, empty or "aucun"))

if __name__ == "__main__":
    main()
