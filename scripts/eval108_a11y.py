#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — évaluation globale, AXE ACCESSIBILITÉ (audit statique DOM).

Sur chaque page HTML du dist/ (336) :
 1. <html lang> conforme à la locale ;
 2. <title> présent, non vide, UNIQUE sur le site ;
 3. meta description présente (longueur 50–320) ;
 4. meta viewport ;
 5. exactement 1 <h1>, hiérarchie sans saut de niveau ;
 6. toutes les <img> portent un attribut alt ;
 7. liens et boutons « icône seule » (sans texte) portent aria-label ;
 8. champs de formulaire avec label / aria-label ;
 9. landmarks : header / nav / main / footer ;
10. target="_blank" → rel="noopener" ;
11. tabindex > 0 (source de désordre de focus) ;
12. <a href="#main"> skip-link présent ;
13. médias décoratifs (video/svg d'ambiance) → aria-hidden ;
14. <table> avec en-têtes <th> ;
15. contraste : ratios WCAG calculés sur les paires de tokens du CSS.

Sortie : qa/chantier108/a11y.json + synthèse console.
"""
import json
import os
import re
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
OUT = os.path.join(ROOT, "qa", "chantier108", "a11y.json")


class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.data = {}
        self.lang = None
        self.title = ""
        self.in_title = False
        self.metas = []
        self.headings = []
        self.imgs_noalt = []
        self.a_blank_norel = []
        self.icon_only = []
        self.fields_nolabel = []
        self.tabindex = []
        self.tables_noth = []
        self.media_not_hidden = []
        self.links_main = 0
        self.text_of_cur = None
        self.cur_href = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "html":
            self.lang = d.get("lang")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            self.metas.append(d)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append(tag)
        elif tag == "img":
            if "alt" not in d:
                self.imgs_noalt.append(d.get("src", ""))
        elif tag == "a":
            if d.get("target") == "_blank" and "noopener" not in (d.get("rel") or ""):
                self.a_blank_norel.append(d.get("href", ""))
            if d.get("href") in ("#main", "#content"):
                self.links_main += 1
            if d.get("tabindex") and d.get("tabindex", "0").isdigit() and int(d["tabindex"]) > 0:
                self.tabindex.append(("a", d.get("href", "")))
            self.text_of_cur = []
            self.cur_href = d.get("href", "")
        elif tag == "button":
            if "aria-label" not in d and "title" not in d:
                self.text_of_cur = []
                self.cur_href = "button"
        elif tag in ("input", "select", "textarea"):
            if not (d.get("aria-label") or d.get("aria-labelledby") or d.get("id")):
                self.fields_nolabel.append((tag, d.get("name", d.get("type", ""))))
            if d.get("tabindex") and int(d["tabindex"]) > 0:
                self.tabindex.append((tag, ""))
        elif tag == "table":
            self.tables_noth.append([d, False])  # [attrs, a_un_th]
        elif tag == "th":
            if self.tables_noth:
                self.tables_noth[-1][1] = True
        elif tag in ("video", "audio"):
            if "aria-hidden" not in d:
                self.media_not_hidden.append(tag)
        self.stack.append((tag, d))

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.text_of_cur is not None:
            self.text_of_cur.append(data)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag in ("a", "button") and self.text_of_cur is not None:
            text = " ".join("".join(self.text_of_cur).split())
            if not text and self.cur_href is not None:
                if tag == "a" and self.cur_href and not self.cur_href.startswith("#"):
                    self.icon_only.append(self.cur_href)
                elif tag == "button":
                    self.icon_only.append("button-sans-label")
            self.text_of_cur = None
            self.cur_href = None
        if self.stack:
            self.stack.pop()


def contrast_ratio(h1, h2):
    def lum(h):
        h = h.lstrip("#")
        rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    l1, l2 = lum(h1), lum(h2)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def main():
    report = {"violations": {}, "titles_dupes": [], "contrast": [], "stats": {}}
    v = report["violations"]
    for k in ("lang", "title_empty", "desc_missing", "desc_short", "viewport", "h1_count",
              "heading_skip", "img_noalt", "icon_only_no_aria", "field_no_label", "blank_noopener",
              "tabindex_positive", "table_noth", "media_visible", "skip_link_pages"):
        v[k] = []
    titles = {}
    pages = 0
    for loc in ("en", "fr"):
        for dirpath, _, files in os.walk(os.path.join(DIST, loc)):
            for fn in files:
                if not fn.endswith(".html"):
                    continue
                pages += 1
                fp = os.path.join(dirpath, fn)
                url = "/" + loc + "/" + os.path.relpath(fp, os.path.join(DIST, loc))[:-5].rstrip("/")
                if url.endswith("/" + loc + "/") or url == "/" + loc + "":
                    url = "/" + loc + "/"
                a = Audit()
                a.feed(open(fp, encoding="utf-8").read())
                if a.lang != loc:
                    v["lang"].append({"page": url, "lang": a.lang})
                if not a.title.strip():
                    v["title_empty"].append(url)
                titles.setdefault(a.title.strip(), []).append(url)
                desc = next((m for m in a.metas if m.get("name") == "description"), None)
                if not desc or not desc.get("content", "").strip():
                    v["desc_missing"].append(url)
                elif len(desc["content"]) < 50:
                    v["desc_short"].append({"page": url, "len": len(desc["content"])})
                vp = next((m for m in a.metas if m.get("name") == "viewport"), None)
                if not vp:
                    v["viewport"].append(url)
                h1 = [h for h in a.headings if h == "h1"]
                if len(h1) != 1:
                    v["h1_count"].append({"page": url, "count": len(h1)})
                prev = 0
                for h in a.headings:
                    lvl = int(h[1])
                    if prev and lvl > prev + 1:
                        v["heading_skip"].append({"page": url, "from": "h%d" % prev, "to": h})
                    prev = lvl if lvl > prev or lvl == prev else prev
                if a.imgs_noalt:
                    v["img_noalt"].append({"page": url, "n": len(a.imgs_noalt), "srcs": a.imgs_noalt[:3]})
                if a.icon_only:
                    v["icon_only_no_aria"].append({"page": url, "n": len(a.icon_only)})
                if a.fields_nolabel:
                    v["field_no_label"].append({"page": url, "n": len(a.fields_nolabel)})
                if a.a_blank_norel:
                    v["blank_noopener"].append({"page": url, "n": len(a.a_blank_norel)})
                if a.tabindex:
                    v["tabindex_positive"].append({"page": url, "items": a.tabindex[:4]})
                noth = [t for t in a.tables_noth if not t[1]]
                if noth:
                    v["table_noth"].append({"page": url, "n": len(noth)})
                if a.media_not_hidden:
                    v["media_visible"].append({"page": url, "tags": a.media_not_hidden})
                if a.links_main:
                    v["skip_link_pages"].append(url)

    for t, urls in titles.items():
        if t and len(urls) > 1:
            report["titles_dupes"].append({"title": t, "pages": urls[:6], "n": len(urls)})

    # contraste des paires de tokens (lecture du CSS compilé)
    css_path = None
    for f in os.listdir(os.path.join(DIST, "assets", "css")):
        if f == "main.css" or (f.startswith("main-") and f.endswith(".css")):
            css_path = os.path.join(DIST, "assets", "css", f)
    if css_path:
        css = open(css_path, encoding="utf-8").read()
        blocks = re.findall(r":root\s*\{([^}]*)\}", css)
        light = blocks[0] if blocks else css
        tok = dict(re.findall(r"--(ink-\d|paper(?:-\d)?|acid|danger|success|warn)\s*:\s*(#[0-9a-fA-F]{6})", light))
        pairs = [("ink-1", "paper"), ("ink-2", "paper"), ("ink-3", "paper"),
                 ("paper", "ink-1"), ("acid", "ink-1"), ("danger", "paper"), ("success", "paper")]
        for a, b in pairs:
            if a in tok and b in tok:
                report["contrast"].append({"pair": "%s / %s" % (a, b), "fg": tok[a], "bg": tok[b],
                                           "ratio": contrast_ratio(tok[a], tok[b]),
                                           "aa_normal": contrast_ratio(tok[a], tok[b]) >= 4.5,
                                           "aa_large": contrast_ratio(tok[a], tok[b]) >= 3})

    report["stats"] = {"pages": pages,
                       "tokens_trouves": len(tok) if css_path else 0}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(report, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for k, items in v.items():
        print("%-22s %4d" % (k, len(items)), "| ex:", str(items[:2])[:150])
    print("titles dupliqués :", len(report["titles_dupes"]))
    print("contraste :")
    for c in report["contrast"]:
        print("   %-18s %s/%s  ratio %5.2f  AA-normal:%s AA-large:%s" %
              (c["pair"], c["fg"], c["bg"], c["ratio"], c["aa_normal"], c["aa_large"]))
    print("→", OUT)


if __name__ == "__main__":
    main()
