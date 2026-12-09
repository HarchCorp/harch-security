#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""palantir_inventory.py — Chantier 90, WALL 1 : classification des 624 URLs
du sitemap public palantir.com en familles de pages + inventaire CSV v0."""
import csv
import re
from urllib.parse import urlparse

R = "/home/z/my-project/repos/harch-security/research/palantir"
urls = [u.strip() for u in open("/tmp/palantir_urls.txt") if u.strip()]


def family(path):
    p = path.strip("/")
    if p == "":
        return "root-home"
    if p.startswith("platforms/"):
        return "platforms"
    if p.startswith("docs/"):
        return "documentation"
    if p.startswith("developers/") or p == "developers" or p == "aip/developers":
        return "developers"
    if p.startswith("offerings/"):
        return "offerings"
    if p.startswith("impact") or "impact-" in p:
        return "impact-studies"
    if p.startswith("blog"):
        return "blog"
    if "letter" in p or "2022-annual" in p:
        return "letters-shareholder"
    if p.startswith("careers") or "recruitment" in p or "fellowship" in p:
        return "careers"
    if p in ("about", "attributes", "first-breakfast"):
        return "about-company"
    if p.startswith("contact"):
        return "contact-conversion"
    if p.startswith("newsroom"):
        return "newsroom"
    if p.startswith("careers"):
        return "careers"
    if p.startswith("search") or p == "sitemap" or p == "500" or p == "pagenotfound":
        return "system"
    if p in ("jp", "uk") or re.match(r"^[a-z]{2}/", p):
        return "localized-home"
    if re.search(r"/(fr|de|en|jp|uk)/?$", p):
        return "localized-home"
    if p.startswith("devcon") or p.startswith("aipcon") or p == "hannover":
        return "events"
    if "market-study" in p or p.startswith("market-studies"):
        return "market-studies"
    if p.startswith("master-classes") or p == "insights" or p == "palantir-explained":
        return "thought-leadership"
    if any(k in p for k in ("privacy", "terms", "human-rights", "modern-slavery",
                            "cookie", "responsible", "sustainability", "us-public",
                            "climate", "information-security", "responsible-disclosure")):
        return "legal-policy-trust"
    if any(k in p for k in ("aip-for-", "aip-sensor")):
        return "use-case-aip"
    if p.startswith("partnership") or p == "partnerships":
        return "partnerships"
    if any(k in p for k in ("shipos", "warpspeed", "titan", "chain-reaction",
                            "sovereign", "migration", "alpha", "unlock", "vertex",
                            "rubix", "mission-manager", "army", "ncmec", "titanium",
                            "dora", "foundation", "veterans", "security-forge",
                            "foundry", "aip-now")):
        return "product-initiative"
    return "content-editorial"


rows = []
for u in urls:
    path = urlparse(u).path
    fam = family(path)
    rows.append({"url": u, "path": path, "family": fam,
                 "title": "", "parent": "", "nav_entry": "", "language": "en",
                 "purpose": "", "structure": "", "media": "", "interactive": "",
                 "responsive": "", "screenshot_ref": "", "confidence": "medium",
                 "research_status": "discovered"})

with open(R + "/inventory/PALANTIR-PAGE-INVENTORY.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

from collections import Counter
c = Counter(r["family"] for r in rows)
print("FAMILLES (%d URLs):" % len(rows))
for fam, n in c.most_common():
    print("  %-24s %3d" % (fam, n))
print("\nEchantillon par famille:")
seen = set()
for r in rows:
    if r["family"] not in seen:
        seen.add(r["family"])
        print("  %-24s %s" % (r["family"], r["url"]))
