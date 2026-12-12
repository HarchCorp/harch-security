#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_media_112.py — Chantier 112 : audit complet du média des 356 pages.

Analyse dist/ (le build courant) et site/src/harch/assets/ :
  1. Références média dans chaque page HTML (img/video/poster/css url()).
  2. Classement par famille de pages.
  3. Existence du fichier, dimensions, poids.
  4. Doublons d'usage, pages sans média.
Sortie : qa/chantier112/evidence/media-audit.json + media-audit.md
"""
import json, os, re, sys
from html.parser import HTMLParser

ROOT = "/home/z/my-project/harch-security"
DIST = os.path.join(ROOT, "dist")
OUTDIR = os.path.join(ROOT, "qa", "chantier112", "evidence")
os.makedirs(OUTDIR, exist_ok=True)

MEDIA_RE = re.compile(r'(/assets/(?:img|video)/[A-Za-z0-9._-]+)')
SRCSET_RE = re.compile(r'(/assets/(?:img|video)/[A-Za-z0-9._-]+\.(?:webp|jpg|jpeg|mp4|png)[^"\s]*)')

class MediaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = set()
        self.imgs = []          # (src, alt, w, h)
        self.videos = []       # (src, poster)
        self.empty_alt = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            for k in ("src", "data-src"):
                if a.get(k):
                    self.found.add(a[k])
                    if k == "src":
                        self.imgs.append((a.get("src",""), a.get("alt",""), a.get("width",""), a.get("height","")))
                        if not a.get("alt"): self.empty_alt += 1
        if tag in ("video", "source"):
            if a.get("src"): self.found.add(a["src"])
            if a.get("poster"): self.found.add(a["poster"])
            if tag == "video":
                self.videos.append((a.get("src",""), a.get("poster","")))
        if a.get("srcset"):
            for part in a["srcset"].split(","):
                self.found.add(part.strip().split(" ")[0])

# --- families ---------------------------------------------------------------
def family(page_path):
    p = page_path.lower()
    first = p.split("/")[2] if p.count("/") >= 2 else ""
    table = [
        ("homepage", lambda: p in ("/en/index.html", "/fr/index.html")),
        ("solutions-platform", lambda: "/platform/" in p or "/solutions/" in p or "/m1-" in p or "/m2-" in p or "/m3-" in p or "/m4-" in p or "/m5-" in p),
        ("modules", lambda: "/modules/" in p),
        ("services", lambda: "/services/" in p),
        ("industries", lambda: "/industries/" in p),
        ("pqc-knowledge", lambda: "/pqc/" in p or "/knowledge/" in p),
        ("crypto-intel", lambda: "/crypto-intelligence/" in p or "/laboratory/" in p),
        ("glossary", lambda: "/glossary/" in p or "/gloss" in p),
        ("blog", lambda: "/blog/" in p or "/insights/" in p or "/research/" in p),
        ("docs", lambda: "/docs/" in p),
        ("careers", lambda: "/careers/" in p or "/jobs" in p),
        ("company", lambda: "/company/" in p or "/about" in p or "/team" in p or "/leadership" in p),
        ("trust-legal", lambda: "/trust/" in p or "/legal/" in p or "/security" in p or "/privacy" in p or "/terms" in p or "/compliance" in p or "/status" in p),
        ("pricing", lambda: "/pricing" in p or "/plans" in p),
        ("structural", lambda: "/404" in p or p.endswith("index.html")),
    ]
    for name, fn in table:
        if fn(): return name
    return "other:%s" % (first or "root")

# --- walk -------------------------------------------------------------------
pages = []
for lang in ("en", "fr"):
    base = os.path.join(DIST, lang)
    for dirpath, _dirs, files in os.walk(base):
        for f in sorted(files):
            if not f.endswith(".html"): continue
            full = os.path.join(dirpath, f)
            rel = "/" + os.path.relpath(full, DIST)
            html = open(full, encoding="utf-8", errors="replace").read()
            mp = MediaParser()
            try: mp.feed(html)
            except Exception: pass
            css_media = set(MEDIA_RE.findall(html)) - set(x for x in mp.found if x.startswith("/assets"))
            pages.append({
                "page": rel, "family": family(rel), "lang": lang,
                "media": sorted(m for m in mp.found if "/assets/" in m),
                "n_img": len(mp.imgs), "n_video": len(mp.videos),
                "empty_alt": mp.empty_alt,
                "n_media": len(set(m for m in mp.found if "/assets/" in m)),
            })

# --- asset inventory --------------------------------------------------------
def probe(path):
    rel = path
    full = os.path.join(DIST, path.lstrip("/"))
    info = {"path": rel, "exists": os.path.exists(full)}
    if info["exists"]:
        info["bytes"] = os.path.getsize(full)
        try:
            from PIL import Image
            im = Image.open(full)
            info["w"], info["h"] = im.size
        except Exception:
            try:
                out = os.popen('ffprobe -v error -select_streams v:0 -show_entries stream=width,height,duration -of csv=p=0 "%s" 2>/dev/null' % full).read().strip()
                if out:
                    w, h, d = (out.split(",") + ["", ""])[:3]
                    info["w"], info["h"], info["dur"] = int(w), int(h), float(d)
            except Exception:
                pass
    return info

all_refs = set()
for p in pages: all_refs.update(p["media"])
# CSS references
css_files = []
for dirpath, _d, files in os.walk(os.path.join(DIST, "assets")):
    for f in files:
        if f.endswith(".css"): css_files.append(os.path.join(dirpath, f))
css_refs = set()
for cf in css_files:
    css = open(cf, encoding="utf-8", errors="replace").read()
    css_refs.update(MEDIA_RE.findall(css))
all_refs.update(css_refs)

assets = {}
for ref in sorted(all_refs):
    if "/assets/cache/" in ref:  # fingerprinted copies resolve to source
        src = ref.split("/assets/cache/")[-1]
    a = probe(ref)
    used_on = [p["page"] for p in pages if ref in p["media"]]
    a["used_on_count"] = len(used_on)
    a["used_on"] = used_on[:8]
    a["in_css"] = ref in css_refs
    assets[ref] = a

# --- classification ----------------------------------------------------------
SRC = os.path.join(ROOT, "site", "src", "harch", "assets")
def classify(rel):
    if "/img/cat-" in rel: return "replaced-candidate:cat (Ch111 généré)"
    if "/img/ind-" in rel: return "replaced-candidate:ind (Ch111 généré)"
    if "/img/blog-" in rel: return "replaced-candidate:blog (Ch111 généré)"
    if "/img/band-join" in rel: return "replaced-candidate:band (Ch111 généré)"
    if "/video/real-" in rel or "/video/still-" in rel or "/video/poster-" in rel:
        return "wikimedia-footage (Harmattan v23: dunes/sahara/CNC)"
    if "/video/ambient-" in rel: return "ambient loop"
    return "brand/static"
for a in assets.values(): a["classification"] = classify(a["path"])

# --- summary -----------------------------------------------------------------
fam_stats = {}
for p in pages:
    fam = p["family"]
    fam_stats.setdefault(fam, {"pages": 0, "with_media": 0, "media_total": 0, "empty_alt": 0})
    fam_stats[fam]["pages"] += 1
    if p["n_media"]: fam_stats[fam]["with_media"] += 1
    fam_stats[fam]["media_total"] += p["n_media"]
    fam_stats[fam]["empty_alt"] += p["empty_alt"]

total_pages = len(pages)
no_media = [p["page"] for p in pages if not p["n_media"]]
json.dump({"pages": pages, "assets": assets, "families": fam_stats},
          open(os.path.join(OUTDIR, "media-audit.json"), "w"), indent=1, ensure_ascii=False)

L = []
L.append("# Chantier 112 — Audit média des pages (%s)" % total_pages)
L.append("")
L.append("| Famille | Pages | Avec média | Total refs média | alt vides |")
L.append("|---|---|---|---|---|")
for fam, s in sorted(fam_stats.items()):
    L.append("| %s | %d | %d | %d | %d |" % (fam, s["pages"], s["with_media"], s["media_total"], s["empty_alt"]))
L.append("")
L.append("**Assets référencés : %d** (imgs+videos+posters, CSS inclus)" % len(assets))
L.append("")
L.append("| Asset | Existe | Dims | Ko | Usage | Classe |")
L.append("|---|---|---|---|---|---|")
for rel, a in sorted(assets.items()):
    dims = "%sx%s" % (a.get("w", "?"), a.get("h", "?"))
    ko = round(a.get("bytes", 0) / 1024)
    L.append("| `%s` | %s | %s | %d | %d | %s |" % (rel, a["exists"], dims, ko, a["used_on_count"], a["classification"]))
L.append("")
L.append("**Pages sans aucun média : %d / %d**" % (len(no_media), total_pages))
for p in no_media[:20]: L.append("- %s" % p)
if len(no_media) > 20: L.append("- … +%d autres" % (len(no_media) - 20))
open(os.path.join(OUTDIR, "media-audit.md"), "w").write("\n".join(L))
print("pages:", total_pages, "| assets référencés:", len(assets), "| sans média:", len(no_media))
print("familles:", {k: v["pages"] for k, v in sorted(fam_stats.items())})
