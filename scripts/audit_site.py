#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit complet du site généré : liens internes, patterns cassés, parité EN/FR, sitemap."""
import os, re, sys
from html.parser import HTMLParser

OUT = "/home/z/my-project/harch-test"
problems = []
href_re = re.compile(r'href="([^"]*)"')

def resolve(path):
    """Map a URL path to the file that cleanUrls would serve."""
    p = path.split("#")[0].split("?")[0]
    if not p.startswith("/"):
        return None
    if p in ("/", "/en", "/fr"):
        return ("root", True)
    parts = p.strip("/").split("/")
    if parts[0] not in ("en", "fr"):
        return ("asset", os.path.join(OUT, *parts))
    rest = parts[1:]
    if not rest:
        return ("page", os.path.join(OUT, parts[0], "index.html"))
    if p.endswith("/"):
        return ("page", os.path.join(OUT, parts[0], *rest, "index.html"))
    return ("page", os.path.join(OUT, parts[0], *rest) + ".html")

# ---- 1. scan all html files
html_files = []
for root, _, files in os.walk(OUT):
    for f in files:
        if f.endswith(".html"):
            html_files.append(os.path.join(root, f))

bad_concat = re.compile(r'href="/(en|fr)(products|solutions|industries|services|partners|resources|about|careers|newsroom|contact|privacy|terms|get-started)')
link_count = 0
for hf in html_files:
    rel = os.path.relpath(hf, OUT)
    html = open(hf, encoding="utf-8").read()
    # pattern: concatenated locale+section (missing slash)
    for m in bad_concat.finditer(html):
        problems.append("BAD_CONCAT %s: %s" % (rel, m.group(0)))
    # placeholder over-use: ai-spm links (legit: 1 mega entry + related on its own page)
    n_ai = len(re.findall(r'href="/(?:en|fr)/products/ai-spm"', html))
    if n_ai > 4:
        problems.append("AI_SPM_PLACEHOLDER x%d %s" % (n_ai, rel))
    # undefined markers
    for pat in ("undefined", "NaN", "TODO", "None</", "{{", "}}"):
        if pat in html:
            problems.append("MARKER %s contains %r" % (rel, pat))
    # internal links resolve
    for href in href_re.findall(html):
        if href.startswith(("http://", "https://", "mailto:", "#", "tel:")):
            continue
        link_count += 1
        r = resolve(href)
        if r is None:
            problems.append("UNPARSED_HREF %s: %s" % (rel, href))
            continue
        kind, target = r
        if kind == "root":
            continue
        if kind == "asset" and not os.path.exists(target):
            problems.append("BROKEN_ASSET %s: %s -> %s" % (rel, href, target))
        if kind == "page" and not os.path.isfile(target):
            problems.append("BROKEN_LINK %s: %s -> %s" % (rel, href, target))

# ---- 2. EN/FR parity
en_paths, fr_paths = set(), set()
for hf in html_files:
    rel = os.path.relpath(hf, OUT).replace(os.sep, "/")
    if rel.startswith("en/"):
        en_paths.add(rel[3:])
    elif rel.startswith("fr/"):
        fr_paths.add(rel[3:])
missing_fr = en_paths - fr_paths
missing_en = fr_paths - en_paths
for p in sorted(missing_fr):
    problems.append("MISSING_FR /en/%s" % p)
for p in sorted(missing_en):
    problems.append("MISSING_EN /fr/%s" % p)

# ---- 3. sitemap validation
sm = open(os.path.join(OUT, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
for url in locs:
    path = url.replace("https://harchsecurity.tech", "")
    r = resolve(path)
    if r is None or (r[0] == "page" and not os.path.isfile(r[1])):
        problems.append("SITEMAP_BROKEN %s" % url)
alt_count = sm.count('hreflang="fr"')
canon = sm.count('hreflang="x-default"')

# ---- 4. per-page SEO basics (title + description + hreflang) on sample
sample = ["en/index.html", "fr/index.html", "en/products/ngfw.html", "fr/products/ngfw.html",
          "en/solutions/ransomware-defense.html", "fr/services/mdr.html", "en/resources/glossary/zero-trust.html"]
for s in sample:
    html = open(os.path.join(OUT, s), encoding="utf-8").read()
    if "<title>" not in html or 'name="description"' not in html:
        problems.append("SEO_MISSING %s" % s)
    if 'hreflang="en"' not in html or 'hreflang="fr"' not in html or 'hreflang="x-default"' not in html:
        problems.append("HREFLANG_MISSING %s" % s)
    if 'rel="canonical"' not in html:
        problems.append("CANONICAL_MISSING %s" % s)

# ---- report
print("HTML files scanned: %d" % len(html_files))
print("EN pages: %d  FR pages: %d  (parity gap: en-only=%d, fr-only=%d)" % (len(en_paths), len(fr_paths), len(missing_fr), len(missing_en)))
print("Internal links checked: %d" % link_count)
print("Sitemap URLs: %d (fr alternates: %d, x-default: %d)" % (len(locs), alt_count, canon))
if problems:
    print("\n!!! PROBLEMS (%d):" % len(problems))
    for p in problems[:80]:
        print(" -", p)
    sys.exit(1)
print("\nAUDIT PASS: 0 problems — all links resolve, parity EN/FR complete, sitemap valid.")
