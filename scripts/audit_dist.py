#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit du build dist/ : liens internes cassés, marqueurs parasites, locales."""
import os, re, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist")
problems = []
href_re = re.compile(r'href="([^"]*)"')

def resolve(path):
    p = path.split("#")[0].split("?")[0]
    if not p.startswith("/"):
        return None
    if p in ("/", "/en", "/fr", "/en/", "/fr/"):
        return "root"
    parts = p.strip("/").split("/")
    if parts[0] not in ("en", "fr"):
        return "asset:" + os.path.join(OUT, *parts)
    rest = parts[1:]
    if not rest:
        return os.path.join(OUT, parts[0], "index.html")
    if p.endswith("/"):
        return os.path.join(OUT, parts[0], *rest, "index.html")
    return os.path.join(OUT, parts[0], *rest) + ".html"

html_files = []
for root, _, files in os.walk(OUT):
    for f in files:
        if f.endswith(".html"):
            html_files.append(os.path.join(root, f))

for fp in html_files:
    with open(fp, encoding="utf-8") as fh:
        src = fh.read()
    rel = os.path.relpath(fp, OUT)
    # CHANTIER 123 : hrefs et marqueurs parasites = CONTENU RENDU. Les blocs
    # <script> contiennent du CODE qui construit des hrefs à l'exécution
    # (ex. le rapport citable des scans récents) — un regex href= sur le code
    # produirait de faux « liens cassés ». Les vrais liens vivent dans le
    # markup ; les défauts d'exécution restent attrapés par la QA navigateur.
    markup = re.sub(r"<script[^>]*>.*?</script>", "", src, flags=re.S)
    # locale-concat bug pattern
    for m in re.finditer(r'href="/(en|fr)[a-z]', markup):
        problems.append("%s: locale-concat %s" % (rel, m.group(0)))
    for m in href_re.finditer(markup):
        href = m.group(1)
        if href.startswith(("http", "mailto:", "tel:", "#", "data:")):
            continue
        if href.startswith("//"):
            continue
        target = resolve(href)
        if target is None:
            continue
        if target == "root":
            continue
        if target.startswith("asset:"):
            if not os.path.isfile(target[6:]):
                problems.append("%s: asset manquant %s" % (rel, href))
            continue
        if not os.path.isfile(target):
            problems.append("%s: lien cassé %s" % (rel, href))
    # stray markers
    # CHANTIER 122 : la recherche porte sur le CONTENU RENDU, pas sur le code —
    # les écrans d'application (Compte Recensement) embarquent du JS inline où
    # « undefined » et « NaN » sont des opérandes légitimes (isNaN, === null).
    # Les vrais défauts de rendu restent attrapés par la QA navigateur (e2e,
    # captures, VLM). On retire donc les blocs <script> avant la passe.
    for pat in ("TODO", "XXX", "undefined", "NaN", "【"):
        if pat in markup:
            problems.append("%s: marqueur parasite %s" % (rel, pat))

print("Fichiers HTML: %d" % len(html_files))
if problems:
    print("PROBLÈMES (%d):" % len(problems))
    for p in problems[:40]:
        print(" -", p)
    sys.exit(1)
print("Aucun problème détecté.")
