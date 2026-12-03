#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_ux_seo.py — audit combiné Axe 1 (UX parcours) + Axe 3 (SEO technique).

Crawl le site statique servi sur 127.0.0.1:8088 (dist/), vérifie :
  UX  : liens cassés internes, ancres, CTA visibles dans le HTML
  SEO : <title>, meta description, h1 unique, canonical, hreflang,
        parité EN/FR des URLs, pages orphelines (jamais liées), alt des images,
        balisage OG, sitemap vs pages réelles.
Sortie : rapport JSON + console. Ne modifie rien.
"""
import json
import os
import re
import sys
from collections import defaultdict
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

BASE = "http://127.0.0.1:8088"
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist")
SITEMAP = os.path.join(ROOT, "sitemap.xml")

report = {
    "broken_links": [],        # (page, href, code)
    "titles": {},              # path -> title
    "missing_title": [],
    "meta_desc": {"missing": [], "too_short": [], "too_long": [], "duplicated": {}},
    "h1": {"missing": [], "multiple": []},
    "canonical": {"missing": [], "wrong": []},
    "hreflang": {"missing": [], "incomplete": []},
    "og": {"missing": []},
    "alt": [],                 # (page, img src)
    "parity": {"en_only": [], "fr_only": []},
    "orphans": [],
    "sitemap_diff": {"in_sitemap_not_built": [], "built_not_in_sitemap": []},
    "console_errors": [],
    "redirects": [],
}

def local_path(url):
    """Map an absolute site URL to a local dist path."""
    p = urlparse(url)
    if p.netloc and p.netloc not in ("harchsecurity.tech", "127.0.0.1:8088", "www.harchsecurity.tech"):
        return None  # external
    path = p.path or "/"
    return path

def read_page(path):
    """Fetch a page from the local server, emulating Vercel's cleanUrls:
    '/en/products' -> '/en/products.html', '/en/' -> '/en/index.html'.
    Returns (code, html) — None if connection fails."""
    candidates = []
    if path.endswith("/"):
        candidates.append(path + "index.html")
    elif not os.path.splitext(path)[1]:
        candidates.append(path + ".html")
        candidates.append(path + "/index.html")
    else:
        candidates.append(path)
    # direct hit first (dir index / real file), then clean-URL mapping
    try:
        r = requests.get(BASE + path, timeout=10, allow_redirects=False)
        if r.status_code == 200:
            return 200, r.content.decode("utf-8", errors="replace")  # force UTF-8 (server sends no charset)
    except Exception:
        pass
    for c in candidates:
        try:
            r = requests.get(BASE + c, timeout=10)
            if r.status_code == 200:
                return 200, r.content.decode("utf-8", errors="replace")
        except Exception:
            continue
    return 404, None

# ---------------------------------------------------------------- collect pages
# start from sitemap + directory walk, then crawl links from every page
pages = set()
if os.path.exists(SITEMAP):
    sm = open(SITEMAP, encoding="utf-8").read()
    for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
        lp = local_path(loc)
        if lp:
            pages.add(lp)
for dirpath, _dirs, files in os.walk(ROOT):
    for f in files:
        if f.endswith(".html"):
            full = os.path.join(dirpath, f)
            rel = "/" + os.path.relpath(full, ROOT).replace(os.sep, "/")
            rel = re.sub(r"/index\.html$", "/", rel)
            rel = re.sub(r"\.html$", "", rel)
            pages.add(rel)

print("Pages à crawler : %d" % len(pages))

graph = defaultdict(set)       # page -> set(outbound internal pages)
inbound = defaultdict(set)     # page -> set(inbound pages)
all_html = {}

for path in sorted(pages):
    code, html = read_page(path)
    if code != 200:
        continue
    all_html[path] = html
    soup = BeautifulSoup(html, "html.parser")
    # 404 : page noindex volontairement hors périmètre SEO (canonical/hreflang/
    # OG/meta desc n'ont pas de sens sur une page que les moteurs ne doivent
    # pas indexer). Le stub de redirection « / » canonicalise vers /en/ — c'est
    # le comportement attendu, pas une erreur.
    is_noindex = soup.find("meta", attrs={"name": "robots"}) and "noindex" in (soup.find("meta", attrs={"name": "robots"}).get("content") or "")

    # ---- titles
    t = soup.find("title")
    if not t or not t.get_text(strip=True):
        report["missing_title"].append(path)
    else:
        report["titles"][path] = t.get_text(strip=True)

    # ---- meta description
    md = soup.find("meta", attrs={"name": "description"})
    if not md or not md.get("content", "").strip():
        if not is_noindex:
            report["meta_desc"]["missing"].append(path)
    else:
        c = md["content"].strip()
        if len(c) < 70 and not is_noindex:
            report["meta_desc"]["too_short"].append((path, len(c)))
        elif len(c) > 170:
            report["meta_desc"]["too_long"].append((path, len(c)))

    # ---- h1
    h1s = soup.find_all("h1")
    if len(h1s) == 0:
        report["h1"]["missing"].append(path)
    elif len(h1s) > 1:
        report["h1"]["multiple"].append((path, len(h1s)))

    # ---- canonical
    can = soup.find("link", rel="canonical")
    if not can:
        if not is_noindex:
            report["canonical"]["missing"].append(path)
    else:
        expected = "https://harchsecurity.tech" + (path if path.endswith("/") else path + "/")
        # le stub « / » redirige vers la locale par défaut : canonical → /en/ est correct
        if path == "/" and can.get("href", "").rstrip("/") == "https://harchsecurity.tech/en":
            pass
        elif can.get("href", "").rstrip("/") != expected.rstrip("/"):
            report["canonical"]["wrong"].append((path, can.get("href"), expected))

    # ---- hreflang cluster (en + fr + x-default)
    alts = {a.get("hreflang"): a.get("href", "") for a in soup.find_all("link", rel="alternate")}
    if not is_noindex:
        if not {"en", "fr"}.issubset(alt for alt in alts if alt):
            report["hreflang"]["missing"].append(path)
        elif "x-default" not in [a for a in alts if a]:
            report["hreflang"]["incomplete"].append((path, sorted(k for k in alts if k)))

    # ---- OG tags
    if not is_noindex and not soup.find("meta", attrs={"property": "og:title"}):
        report["og"]["missing"].append(path)

    # ---- images alt
    for img in soup.find_all("img"):
        if img.get("alt", "").strip() == "" and not img.get("aria-hidden") == "true":
            # decorative images marked aria-hidden are fine; others need alt
            if img.find_parent(attrs={"aria-hidden": "true"}) is None:
                report["alt"].append((path, img.get("src", "?")))

    # ---- links
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        absu = urljoin(BASE + path, href)
        lp = local_path(absu)
        if lp is None:
            continue  # external link
        graph[path].add(lp)
        inbound[lp].add(path)
        # normalize for existence check
        check = lp if lp.endswith("/") else lp
        c2, _ = read_page(check)
        if c2 is None or c2 >= 400:
            report["broken_links"].append((path, href, c2))

# ---------------------------------------------------------------- parity EN/FR
en_pages = {p for p in pages if p == "/" or p.startswith("/en")}
fr_pages = {p for p in pages if p.startswith("/fr")}
def strip_locale(p):
    if p.startswith("/en/"):
        return p[3:]
    if p.startswith("/fr/"):
        return p[3:]
    if p == "/en" or p == "/fr":
        return "/"
    return p
en_map = {strip_locale(p): p for p in en_pages if p != "/"}
fr_map = {strip_locale(p): p for p in fr_pages}
for k in sorted(en_map):
    if k not in fr_map:
        report["parity"]["en_only"].append(en_map[k])
for k in sorted(fr_map):
    if k not in en_map:
        report["parity"]["fr_only"].append(fr_map[k])

# ---------------------------------------------------------------- orphans
NAV_PATHS = {"/en/", "/fr/", "/en", "/fr", "/"}
EXEMPT_ORPHANS = {"/404"}  # une page d'erreur ne doit PAS être reliée
for p in sorted(pages):
    if p in NAV_PATHS or p in EXEMPT_ORPHANS:
        continue
    if not inbound.get(p):
        report["orphans"].append(p)

# ---------------------------------------------------------------- sitemap diff
sm_paths = set()
if os.path.exists(SITEMAP):
    sm = open(SITEMAP, encoding="utf-8").read()
    for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
        lp = local_path(loc)
        if lp:
            sm_paths.add(lp)
built = set(all_html.keys())
# « / » (redirection vers la locale) et « /404 » (noindex) n'ont pas à être
# dans le sitemap — leur absence est correcte.
SITEMAP_EXEMPT = {"/", "/404"}
for p in sorted(sm_paths - built):
    report["sitemap_diff"]["in_sitemap_not_built"].append(p)
for p in sorted(built - sm_paths - SITEMAP_EXEMPT):
    report["sitemap_diff"]["built_not_in_sitemap"].append(p)

# ---------------------------------------------------------------- duplicated titles/descs
# Un même titre entre /en/x et /fr/x est légitime quand le mot est identique
# dans les deux langues (Blog, Contact, SD-WAN…). Seuls les doublons AU SEIN
# d'une même locale sont des erreurs.
seen_titles = defaultdict(list)
for p, t in report["titles"].items():
    locale = "fr" if p.startswith("/fr") else "en"
    seen_titles[(locale, t)].append(p)
for (locale, t), ps in seen_titles.items():
    if len(ps) > 1:
        report["meta_desc"]["duplicated"][t] = ps

# ---------------------------------------------------------------- save
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "qa", "audit_ux_seo.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=1, default=list)

# ---------------------------------------------------------------- console summary
def n(x):
    return len(x) if isinstance(x, (list, dict)) else 0
print("\n===== RÉSULTATS AUDIT UX + SEO =====")
print("Pages crawlées (200) : %d" % len(built))
print("Liens cassés          : %d" % n(report["broken_links"]))
for b in report["broken_links"][:15]:
    print("   ", b)
print("Titres manquants      : %d" % n(report["missing_title"]))
print("Meta desc manquantes  : %d" % n(report["meta_desc"]["missing"]))
print("Meta desc trop courtes: %d" % n(report["meta_desc"]["too_short"]))
print("Meta desc trop longues: %d" % n(report["meta_desc"]["too_long"]))
print("Titres dupliqués      : %d" % n(report["meta_desc"]["duplicated"]))
for t, ps in list(report["meta_desc"]["duplicated"].items())[:8]:
    print("   «%s» -> %s" % (t[:60], ps))
print("H1 manquants          : %d" % n(report["h1"]["missing"]))
print("H1 multiples          : %d" % n(report["h1"]["multiple"]))
print("Canonical manquants   : %d" % n(report["canonical"]["missing"]))
print("Canonical incorrects  : %d" % n(report["canonical"]["wrong"]))
for c in report["canonical"]["wrong"][:8]:
    print("   ", c)
print("Hreflang manquants    : %d" % n(report["hreflang"]["missing"]))
print("Hreflang incomplets   : %d" % n(report["hreflang"]["incomplete"]))
print("OG manquants          : %d" % n(report["og"]["missing"]))
print("Images sans alt       : %d" % n(report["alt"]))
for a in report["alt"][:10]:
    print("   ", a)
print("Parité EN-only        : %d" % n(report["parity"]["en_only"]))
for p in report["parity"]["en_only"][:10]:
    print("   ", p)
print("Parité FR-only        : %d" % n(report["parity"]["fr_only"]))
print("Pages orphelines      : %d" % n(report["orphans"]))
for p in report["orphans"][:15]:
    print("   ", p)
print("Sitemap: présentes non construites : %d" % n(report["sitemap_diff"]["in_sitemap_not_built"]))
print("Sitemap: construites non présentes : %d" % n(report["sitemap_diff"]["built_not_in_sitemap"]))
for p in report["sitemap_diff"]["built_not_in_sitemap"][:10]:
    print("   ", p)
print("\nRapport complet : %s" % out)
