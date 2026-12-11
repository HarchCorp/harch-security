#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — évaluation globale, AXE PARITÉ EN/FR.

Pour chacune des 167 paires de pages (en ↔ fr) :
 1. signature structurelle : nombre de h1/h2/h3, sections, img, video,
    a, button, form, table, svg — divergence entre locales ;
 2. symétrie des liens internes (préfixe de locale normalisé) ;
 3. symétrie des images (src identiques) ;
 4. fuite de langue : mots fonctionnels anglais dans le texte visible FR
    (balises script/style/svg/code exclues) ;
 5. meta description identique EN↔FR (non traduite).

Sortie : qa/chantier108/parity.json + synthèse console.
"""
import json
import os
import re
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
OUT = os.path.join(ROOT, "qa", "chantier108", "parity.json")

# mots fonctionnels anglais absents du français courant (frontières de mot)
EN_WORDS = re.compile(
    r"\b(the|and|with|from|your|our|their|will|would|this|that|these|those|"
    r"are|was|were|has|have|had|not|you|they|about|which|should|because|"
    r"between|through|during|before|after|where|when|what|more|most|also)\b",
    re.IGNORECASE)
# mots trop ambiguës exclus : for, of, can, we, its, it, an, at, by, no,
# so, do, be, or, as, is, on, up, out, all, how, who, new, now, per, via.

EXCLUDE_TAGS = {"script", "style", "svg", "code", "pre", "kbd"}


class Sig(HTMLParser):
    def __init__(self, loc):
        super().__init__(convert_charrefs=True)
        self.loc = loc
        self.counts = {}
        self.links = set()
        self.imgs = set()
        self.text = []
        self._skip = 0
        self.meta_desc = ""
        self.in_meta = False

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in ("h1", "h2", "h3", "section", "img", "video", "a", "button",
                   "form", "table", "svg", "article", "ul", "footer"):
            self.counts[tag] = self.counts.get(tag, 0) + 1
        if tag == "a" and d.get("href", "").startswith("/"):
            self.links.add(d["href"].split("#")[0])
        if tag == "img":
            self.imgs.add(d.get("src", ""))
        if tag in EXCLUDE_TAGS:
            self._skip += 1
        if tag == "meta" and d.get("name") == "description":
            self.meta_desc = d.get("content", "")

    def handle_endtag(self, tag):
        if tag in EXCLUDE_TAGS and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.text.append(data)


def sig(path, loc):
    p = Sig(loc)
    p.feed(open(path, encoding="utf-8").read())
    p.text = " ".join(" ".join(p.text).split())
    return p


def norm_links(links, loc):
    """Normalise les cibles internes en chemin sans préfixe de locale."""
    out = set()
    for l in links:
        p = l[len("/" + loc):] if l == "/" + loc + "/" or l.startswith("/" + loc + "/") else l
        p = p.strip("/") or "HOME"
        out.add(p)
    return out


def main():
    pairs = []
    for dirpath, _, files in os.walk(os.path.join(DIST, "en")):
        for fn in files:
            if fn.endswith(".html"):
                rel = os.path.relpath(os.path.join(dirpath, fn), os.path.join(DIST, "en"))
                frp = os.path.join(DIST, "fr", rel)
                pairs.append((rel, os.path.join(dirpath, fn), frp))

    report = {"structure_diff": [], "links_diff": [], "imgs_diff": [], "en_leak_fr": [],
              "desc_not_translated": [], "missing_fr": [], "stats": {}}
    leaks = []
    for rel, enp, frp in pairs:
        if not os.path.isfile(frp):
            report["missing_fr"].append(rel)
            continue
        e, f = sig(enp, "en"), sig(frp, "fr")
        keys = set(e.counts) | set(f.counts)
        diff = {k: (e.counts.get(k, 0), f.counts.get(k, 0)) for k in keys
                if e.counts.get(k, 0) != f.counts.get(k, 0)}
        if diff:
            report["structure_diff"].append({"page": rel, "diff": diff})
        el, fl = norm_links(e.links, "en"), norm_links(f.links, "fr")
        if el != fl:
            report["links_diff"].append({"page": rel,
                                          "en_only": sorted(el - fl)[:6],
                                          "fr_only": sorted(fl - el)[:6]})
        if e.imgs != f.imgs:
            report["imgs_diff"].append({"page": rel,
                                        "en_only": sorted(e.imgs - f.imgs)[:4],
                                        "fr_only": sorted(f.imgs - e.imgs)[:4]})
        if e.meta_desc and e.meta_desc == f.meta_desc:
            report["desc_not_translated"].append(rel)
        # fuite d'anglais sur FR
        hits = {}
        for m in EN_WORDS.finditer(f.text):
            w = m.group(0).lower()
            ctx = f.text[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")
            hits.setdefault(w, []).append(ctx)
        if hits:
            report["en_leak_fr"].append({"page": rel, "words": {k: len(v) for k, v in hits.items()},
                                          "ctx": {k: v[0][:90] for k, v in list(hits.items())[:3]}})
            leaks.append((rel, sum(len(v) for v in hits.values())))

    report["stats"] = {"pairs": len(pairs), "leak_pages": len(report["en_leak_fr"]),
                        "worst_leaks": sorted(leaks, key=lambda x: -x[1])[:10]}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(report, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("paires:", len(pairs), "| FR manquantes:", len(report["missing_fr"]))
    print("structure divergente:", len(report["structure_diff"]))
    print("liens divergents:", len(report["links_diff"]))
    print("images divergentes:", len(report["imgs_diff"]))
    print("descriptions non traduites:", len(report["desc_not_translated"]))
    print("pages FR avec mots anglais:", len(report["en_leak_fr"]))
    print("pires fuites:", report["stats"]["worst_leaks"])
    for it in report["links_diff"][:5]:
        print("  liens:", it["page"], "en_only:", it["en_only"], "fr_only:", it["fr_only"])
    for it in report["structure_diff"][:5]:
        print("  struct:", it["page"], it["diff"])
    for it in report["en_leak_fr"][:8]:
        print("  fuite:", it["page"], it["words"], "|", str(it["ctx"])[:150])
    print("→", OUT)


if __name__ == "__main__":
    main()
