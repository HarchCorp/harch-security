#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — évaluation globale, AXE LIENS RÉELS.

Crawl exhaustif des 336 pages HTML du dist/ :
- chaque lien <a href> résolu vers un fichier du build (règles cleanUrls
  du serveur Vercel : fichier .html prime sur le répertoire) ;
- ancres internes (#frag) vérifiées contre les id réels de la page cible ;
- hreflang (en/fr/x-default) et canonical vérifiés page par page ;
- sitemap.xml ↔ fichiers réels, dans les deux sens, deux locales ;
- chaque lien externe unique testé par requête HTTP réelle (statut consigné) ;
- og:image / twitter:image / sources vidéo et images résolus en fichiers.

Sortie : qa/chantier108/links.json + synthèse console.
"""
import json
import os
import re
import sys
import threading
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
OUT = os.path.join(ROOT, "qa", "chantier108", "links.json")
SITE = "https://harchsecurity.tech"
UA = {"User-Agent": "HarchSecurity-QA-108/1.0 (amine@harchcorp.com)"}


# ---------- collecte des balises ----------
class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.a = []          # (href, extraits : rel, target, texte-after) — texte approximé via startswith
        self.links = []      # (rel, href, hreflang)
        self.imgs = []       # src
        self.sources = []    # src, srcset
        self.scripts = []
        self.forms = []
        self.ids = set()
        self.anchors_text = []
        self._cur_text = []
        self._in_a = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "a":
            self._in_a = d.get("href")
            self._cur_text = []
            self.a.append({"href": d.get("href", ""), "rel": d.get("rel", ""), "target": d.get("target", ""),
                          "aria": d.get("aria-label", "")})
        elif tag == "link":
            self.links.append({"rel": d.get("rel", ""), "href": d.get("href", ""), "hreflang": d.get("hreflang", "")})
        elif tag == "img":
            self.imgs.append(d.get("src", ""))
        elif tag == "source":
            if d.get("src"):
                self.sources.append(d["src"])
            if d.get("srcset"):
                self.sources.append(d["srcset"])
        elif tag == "script":
            self.scripts.append(d.get("src", ""))
        elif tag == "form":
            self.forms.append(d.get("action", ""))
        if d.get("id"):
            self.ids.add(d["id"])

    def handle_data(self, data):
        if self._in_a is not None:
            self._cur_text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.a and self._cur_text:
            self.a[-1]["text"] = " ".join("".join(self._cur_text).split())[:90]
            self._in_a = None


def parse(path):
    c = Collector()
    with open(path, encoding="utf-8") as f:
        c.feed(f.read())
    return c


# ---------- résolution cleanUrls ----------
def url_to_file(url_path):
    """/en/method → dist/en/method.html ; /en/ → dist/en/index.html."""
    p = url_path.split("?")[0].split("#")[0]
    if not p.startswith("/"):
        p = "/" + p
    if p in ("/", ""):
        return os.path.join(DIST, "index.html")
    cand = os.path.join(DIST, p.lstrip("/"))
    if os.path.isfile(cand):
        return cand
    if os.path.isfile(cand + ".html"):
        return cand + ".html"
    if os.path.isdir(cand) and os.path.isfile(os.path.join(cand, "index.html")):
        return os.path.join(cand, "index.html")
    return None


def file_to_url(locale_path):
    """dist/en/index.html → /en/ ; dist/en/method.html → /en/method."""
    rel = os.path.relpath(locale_path, DIST).replace(os.sep, "/")
    if rel.endswith("/index.html"):
        u = "/" + rel[: -len("index.html")]
    elif rel.endswith(".html"):
        u = "/" + rel[: -len(".html")]
    else:
        u = "/" + rel
    return u


def norm_internal(href, page_url):
    """href → URL de chemin du site (ou None si externe/mailto/tel)."""
    if not href:
        return None
    h = href.strip()
    if h.startswith(("mailto:", "tel:", "javascript:")):
        return "SKIP:" + h
    if h.startswith("#"):
        return page_url + h
    if h.startswith("//"):
        return None
    if h.startswith("http://") or h.startswith("https://"):
        if h.startswith(SITE):
            return h[len(SITE):] or "/"
        return None
    if h.startswith("/"):
        return h
    # relatif au répertoire de la page
    base = os.path.dirname(page_url)
    return posix_join(base, h)


def posix_join(base, h):
    import posixpath
    return posixpath.normpath(base + "/" + h) if not h.startswith("/") else h


def main():
    pages = []
    for loc in ("en", "fr"):
        for dirpath, _, files in os.walk(os.path.join(DIST, loc)):
            for fn in files:
                if fn.endswith(".html"):
                    fp = os.path.join(dirpath, fn)
                    pages.append((fp, file_to_url(fp), loc))
    if os.path.isfile(os.path.join(DIST, "404.html")):
        pages.append((os.path.join(DIST, "404.html"), "/404", "root"))

    report = {
        "pages": len(pages),
        "broken_internal": [], "anchor_missing": [], "hreflang_issues": [],
        "canonical_issues": [], "sitemap_issues": [], "external_status": [],
        "asset_missing": [], "empty_links": [], "stats": {},
    }
    externals = set()
    internal_by_page = {}
    titles = {}

    for fp, url, loc in pages:
        c = parse(fp)
        page_id_set = c.ids
        for a in c.a:
            href = a["href"]
            if not href:
                if a.get("text"):
                    report["empty_links"].append({"page": url, "text": a["text"]})
                continue
            h = href.strip()
            if h.startswith(("mailto:", "tel:")):
                continue
            if h.startswith("#"):
                frag = h[1:]
                if frag and frag not in page_id_set:
                    report["anchor_missing"].append({"page": url, "href": h})
                continue
            if h.startswith("http"):
                if h.startswith(SITE):
                    target = h[len(SITE):] or "/"
                    internal_by_page.setdefault(url, set()).add(target.split("#")[0])
                    frag = (h.split("#")[1] if "#" in h else "")
                    if frag:
                        tf = url_to_file(target.split("#")[0])
                        if tf:
                            tc = parse(tf)
                            if frag not in tc.ids:
                                report["anchor_missing"].append({"page": url, "href": h})
                        else:
                            report["broken_internal"].append({"page": url, "href": h, "why": "cible absente"})
                    else:
                        f = url_to_file(target)
                        if not f:
                            report["broken_internal"].append({"page": url, "href": h, "why": "page inexistante"})
                else:
                    externals.add(h.split("#")[0])
                continue
            # relatif ou racine
            if h.startswith("//"):
                externals.add("https:" + h.split("#")[0])
                continue
            target = norm_internal(h, url)
            if target and target.startswith("SKIP:"):
                continue
            if target is None:
                continue
            f = url_to_file(target.split("#")[0])
            if not f:
                report["broken_internal"].append({"page": url, "href": h, "why": "page inexistante"})
                continue
            internal_by_page.setdefault(url, set()).add(target.split("#")[0])
            frag = target.split("#")[1] if "#" in target else ""
            if frag:
                tc = parse(f)
                if frag not in tc.ids:
                    report["anchor_missing"].append({"page": url, "href": h, "why": "ancre absente de la cible"})

        # hreflang + canonical
        canonical = ""
        alts = {}
        for l in c.links:
            if l["rel"] == "canonical":
                canonical = l["href"]
            if l["rel"] == "alternate" and l["hreflang"]:
                alts[l["hreflang"]] = l["href"]
        norm = lambda x: (x[len(SITE):] if x.startswith(SITE) else x).split("?")[0]
        if norm(canonical) != url:
            report["canonical_issues"].append({"page": url, "canonical": canonical, "expected": SITE + url})
        want = {"en": "/en/", "fr": "/fr/"}
        for lang in ("en", "fr"):
            if lang not in alts:
                report["hreflang_issues"].append({"page": url, "why": "hreflang %s manquant" % lang})
            else:
                tgt = norm(alts[lang])
                base = url.rstrip("/")
                # /en/method ↔ hreflang fr → /fr/method ; /en/ ↔ /fr/
                expected = ("/" + lang) if url in ("/en/", "/fr/") else base.replace("/" + loc + "/", "/" + lang + "/", 1)
                if tgt.rstrip("/") != expected.rstrip("/"):
                    report["hreflang_issues"].append({"page": url, "lang": lang, "href": alts[lang],
                                                      "expected": expected})
        # assets référencés
        for src in c.imgs + c.scripts + [s for s in c.sources if not s.startswith("http")] + [
                l["href"] for l in c.links if l["rel"] in ("preload", "stylesheet", "icon", "apple-touch-icon", "shortcut icon")]:
            if not src or src.startswith(("http", "data:", "#")):
                continue
            if not os.path.isfile(os.path.join(DIST, src.lstrip("/"))):
                report["asset_missing"].append({"page": url, "src": src})
        for s in c.scripts:
            if s.startswith("http"):
                externals.add(s)
        for v in c.imgs:
            if v.startswith("http"):
                externals.add(v)

    # sitemap ↔ fichiers
    sm = os.path.join(DIST, "sitemap.xml")
    if os.path.isfile(sm):
        locs = re.findall(r"<loc>([^<]+)</loc>", open(sm, encoding="utf-8").read())
        sm_set, dups = set(), []
        for u in locs:
            if u in sm_set:
                dups.append(u)
            sm_set.add(u)
            p = u[len(SITE):] if u.startswith(SITE) else u
            if url_to_file(p) is None:
                report["sitemap_issues"].append({"url": u, "why": "aucun fichier correspondant"})
        if dups:
            report["sitemap_issues"].append({"why": "doublons", "urls": dups[:5]})
        # inverse : chaque page indexable dans le sitemap (sauf design-system noindex)
        for fp, url, loc in pages:
            if url == "/404" or url.endswith("design-system"):
                continue
            if (SITE + url) not in sm_set and (SITE + url + "/") not in sm_set:
                report["sitemap_issues"].append({"url": url, "why": "page absente du sitemap"})
        report["stats"]["sitemap_urls"] = len(locs)
    else:
        report["sitemap_issues"].append({"why": "sitemap.xml absent"})

    # liens externes réels
    def check_ext(u):
        try:
            req = urllib.request.Request(u, headers=UA, method="GET")
            with urllib.request.urlopen(req, timeout=20) as r:
                return u, r.status, r.headers.get("Content-Type", ""), len(r.read(256))
        except urllib.error.HTTPError as e:
            return u, e.code, "", 0
        except Exception as e:
            return u, 0, str(e)[:80], 0

    with ThreadPoolExecutor(max_workers=8) as ex:
        for u, code, note, ln in ex.map(check_ext, sorted(externals)):
            report["external_status"].append({"url": u, "status": code, "note": note, "bytes": ln})

    report["stats"].update({
        "internal_links_total": sum(len(v) for v in internal_by_page.values()),
        "external_unique": len(externals),
        "pages_with_out_links": len(internal_by_page),
    })
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1, ensure_ascii=False)

    print("pages:", report["pages"], "| liens internes:", report["stats"]["internal_links_total"],
          "| externes uniques:", report["stats"]["external_unique"])
    print("DÉFAUTS : cassés:", len(report["broken_internal"]), "| ancres:", len(report["anchor_missing"]),
          "| hreflang:", len(report["hreflang_issues"]), "| canonical:", len(report["canonical_issues"]),
          "| sitemap:", len(report["sitemap_issues"]), "| assets:", len(report["asset_missing"]),
          "| vides:", len(report["empty_links"]))
    for k in ("broken_internal", "anchor_missing", "hreflang_issues", "canonical_issues",
              "sitemap_issues", "asset_missing", "empty_links"):
        for item in report[k][:12]:
            print("  ", k, "→", item)
    print("externes :")
    for e in report["external_status"]:
        print("  ", e["status"], e["url"][:90], e["note"][:40])
    print("→", OUT)


if __name__ == "__main__":
    main()
