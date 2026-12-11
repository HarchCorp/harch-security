#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 110 — audit bidirectionnel des fuites de langue, sur dist/.

Le 108 (eval108_parity.py) ne regardait qu'UN sens : mots anglais dans les
pages FR. La home EN servait pourtant des descriptions françaises (chaîne
de bout en bout — viz87.chain_diagram passait le texte FR des deux côtés).
Ce script ajoute la direction manquante :

 1. FR → EN : mots français dans les pages EN
    - tier accents (très haute précision) : tout mot portant é/è/ê/à/â/ç/ù/û/î/ô/ï/œ
    - tier mots fonctionnels : les/des/aux/une/dans/pour/avec/sont/était/…
 2. EN → FR : reprise du détecteur du 108 (mots fonctionnels anglais),
    avec adjudication manuelle ensuite (noms propres d'agences, LOTL, etc.).

Exclusions : script/style/code/pre/kbd (le svg est gardé — ses <text>
portent du contenu visible). Texte + meta description + title.

Sortie : qa/chantier110/lang_audit.json + synthèse console.
"""
import json
import os
import re
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
OUT = os.path.join(ROOT, "qa", "chantier110", "lang_audit.json")

# mots fonctionnels anglais (reprise 108)
EN_WORDS = re.compile(
    r"\b(the|and|with|from|your|our|their|will|would|this|that|these|those|"
    r"are|was|were|has|have|had|not|you|they|about|which|should|because|"
    r"between|through|during|before|after|where|when|what|more|most|also)\b",
    re.IGNORECASE)

# mots français — sensibles à la casse (minuscules only) pour éviter
# EST/THE/THIS en acronymes. Mots non ambigus en anglais courant.
FR_WORDS = re.compile(
    r"\b(les|des|aux|une|dans|pour|avec|sont|était|cette|ces|mais|donc|être|"
    r"avoir|chaque|très|également|actifs|chemins|contraintes|inventaires|"
    r"clés|données|sécurité|référence|approbations|gouvernées|déjà|"
    r"toujours|jamais|rien|aucun|aucune|toutes|tous|autres|entreprises|"
    r"clients|certificats|réseaux|services|solutions|pages|travail|"
    r"équipe|vérifie|vérifié|publiée|publié|affirme|réelle|réels)\b")

# tout mot contenant un caractère accentué français (tier très haute précision)
FR_ACCENT = re.compile(r"\b[A-Za-z]*(?:[àâçéèêëîïôùûœ][A-Za-zàâçéèêëîïôùûœ]*)+\b")

# noms propres / termes volontairement conservés dans l'autre langue
ALLOW = re.compile(
    r"(Office of the National Cyber Director|Living-off-the-Land|"
    r"Français|English|LinkedIn|GitHub|X\b|Twitter)", re.IGNORECASE)

EXCLUDE_TAGS = {"script", "style", "code", "pre", "kbd"}


class TextGrab(HTMLParser):
    """Texte visible + title + meta description (+ og:title/og:description)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self._skip = 0
        self._intitle = 0

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in EXCLUDE_TAGS:
            self._skip += 1
        if tag == "title":
            self._intitle += 1
        if tag == "meta":
            if d.get("name") == "description" and d.get("content"):
                self.parts.append(" " + d["content"] + " ")
            elif d.get("property") in ("og:title", "og:description") and d.get("content"):
                self.parts.append(" " + d["content"] + " ")

    def handle_endtag(self, tag):
        if tag in EXCLUDE_TAGS and self._skip:
            self._skip -= 1
        if tag == "title" and self._intitle:
            self._intitle -= 1

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def text_of(path):
    p = TextGrab()
    p.feed(open(path, encoding="utf-8").read())
    return " ".join(" ".join(p.parts).split())


def hits_on(text, rx):
    out = {}
    for m in rx.finditer(text):
        w = m.group(0)
        ctx = text[max(0, m.start() - 55):m.end() + 55]
        if ALLOW.search(ctx):
            continue
        out.setdefault(w, []).append(ctx)
    return out


def main():
    report = {"fr_in_en": [], "en_in_fr": [], "stats": {}}
    for loc in ("en", "fr"):
        base = os.path.join(DIST, loc)
        for dirpath, _, files in os.walk(base):
            for fn in sorted(files):
                if not fn.endswith(".html"):
                    continue
                rel = os.path.relpath(os.path.join(dirpath, fn), base)
                text = text_of(os.path.join(dirpath, fn))
                if loc == "en":
                    h = hits_on(text, FR_WORDS)
                    a = hits_on(text, FR_ACCENT)
                    if h or a:
                        report["fr_in_en"].append({
                            "page": rel, "words": {k: len(v) for k, v in h.items()},
                            "accents": {k: len(v) for k, v in a.items()},
                            "ctx": {k: v[0][:110] for k, v in list(h.items())[:4]}})
                else:
                    h = hits_on(text, EN_WORDS)
                    if h:
                        report["en_in_fr"].append({
                            "page": rel, "words": {k: len(v) for k, v in h.items()},
                            "ctx": {k: v[0][:110] for k, v in list(h.items())[:4]}})

    report["stats"] = {
        "fr_in_en_pages": len(report["fr_in_en"]),
        "en_in_fr_pages": len(report["en_in_fr"]),
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(report, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("FR dans EN :", len(report["fr_in_en"]), "pages")
    for x in report["fr_in_en"]:
        print("  %-34s mots:%s accents:%s" % (x["page"], x["words"], x["accents"]))
    print("EN dans FR :", len(report["en_in_fr"]), "pages")
    for x in report["en_in_fr"]:
        print("  %-34s %s" % (x["page"], x["words"]))


if __name__ == "__main__":
    main()
