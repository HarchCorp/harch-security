#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""acquire_zai_112.py — Chantier 112 : recherche complémentaire via le CLI
z-ai image-search (résultats re-hébergés OSS stables, champ `source`).

On ne retient QUE les résultats dont la plateforme d'origine est à licence
libre (Unsplash / Pexels / Pixabay / Flickr / Wikimedia / rawpixel).
Sortie : qa/chantier112/research/candidates-zai.json
"""
import json, os, subprocess, time

OUT = "/home/z/my-project/harch-security/qa/chantier112/research/candidates-zai.json"
FREE = {"unsplash", "pexels", "pixabay", "flickr", "wikimedia", "wikimedia commons",
        "rawpixel", "stocksnap", "freerangestock", "life of pix", "gratisography"}

# slots à renforcer (vides ou pauvres côté Openverse) — requête simple, un concept
QUERIES = {
    "cat-network": "server room network switch cables close up",
    "cat-identity": "fingerprint biometric scanner on laptop",
    "cat-operations": "security operations center wall of monitors",
    "cat-data": "data center storage server drives",
    "cat-cryptography": "quantum computer hardware in laboratory",
    "cat-threat": "programmer analyzing code on multiple screens dark room",
    "cat-cloud": "modern data center server racks corridor",
    "cat-endpoint": "person using laptop in modern office",
    "cat-architecture": "modern glass office tower low angle",
    "ind-financial-services": "financial district skyscrapers at dusk",
    "ind-healthcare": "modern hospital corridor medical equipment",
    "ind-energy-utilities": "high voltage electricity pylons at sunset",
    "ind-manufacturing": "industrial robot arms in factory",
    "ind-retail-ecommerce": "parcel warehouse conveyor belts",
    "ind-education": "modern university campus library",
    "ind-public-sector": "government building classical facade",
    "ind-transportation-logistics": "container port terminal with cranes",
    "ind-small-medium-business": "small business team meeting office",
    "blog-nist-8547": "quantum computer golden chandelier",
    "blog-rsa-hides": "macro circuit board electronics chip",
    "blog-zero-trust": "server room aisle with racks",
    "blog-ransomware": "computer server backup drives storage",
    "blog-law-proof": "law books and official documents",
    "blog-morocco-data": "casablanca morocco modern architecture",
    "blog-passi-verify": "security audit checklist on clipboard",
    "blog-outsourcing": "business professionals contract meeting",
    "band-join": "diverse engineering team working together office",
    "hero-datacenter": "data center cold aisle long corridor",
    "company-about": "modern technology company office workspace",
    "careers": "software engineer focused on laptop code",
    "platform": "fiber optic network patch panel glowing",
    "blog-morocco-alt": "morocco casablanca business district",
}

def zai(query, count=8):
    cmd = ["z-ai", "image-search", "-q", query, "--count", str(count), "--gl", "us", "--no-rank"]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=170).stdout
        # stdout : bandeau + JSON — on extrait du premier '{'
        i = out.find("{")
        if i < 0: return None, out[:200]
        return json.loads(out[i:]), None
    except Exception as e:
        return None, str(e)

def main():
    results = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for slot, q in QUERIES.items():
        if len(results.get(slot, [])) >= 4:
            print("%-26s déjà pourvu, skip" % slot, flush=True); continue
        d, err = zai(q)
        kept = []
        if d and d.get("success"):
            for r in d.get("results", []):
                src = (r.get("source") or "").strip().lower()
                if src in FREE or any(f in src for f in FREE):
                    w = int((r.get("original_width") or "0").replace("px", "") or 0)
                    h = int((r.get("original_height") or "0").replace("px", "") or 0)
                    kept.append({"url": r.get("original_url"), "source": r.get("source"),
                                 "w": w, "h": h, "license": "free-platform (%s)" % r.get("source"),
                                 "landing": r.get("source_url") or "", "title": ""})
        results[slot] = kept
        print("%-26s %d retenus (source libre)" % (slot, len(kept)), flush=True)
        time.sleep(2)
    json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)
    total = sum(len(v) for v in results.values())
    empty = [k for k, v in results.items() if not v]
    print("TOTAL retenus: %d | vides: %s" % (total, empty or "aucun"))

if __name__ == "__main__":
    main()
