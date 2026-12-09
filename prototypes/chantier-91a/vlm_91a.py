#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vlm_91a.py — Chantier 91A : boucle VLM d'évaluation qui DÉFIE les prototypes.
Usage : vlm_91a.py <a|b|c|all>
Sortie JSON par capture dans shots/vlm/ — caché (re-run = skip)."""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SH = os.path.join(HERE, "shots")
OUT = os.path.join(SH, "vlm")
os.makedirs(OUT, exist_ok=True)

# (tag, path, brief) — le brief décrit CE qu'on cherche ; le prompt commun DÉFIE.
SHOTS = [
    ("a-home-d", "a/a_en_index-d.png", "Prototype A LEDGER, homepage. Journal technique : papier ivoire, encre, un accent oxyde. Évalue la une comme un directeur artistique exigeant."),
    ("a-home-full", "a/a_en_index-full.png", "La même une, PLEINE PAGE. Vérifie la profondeur (budget écrans), la cohérence de toutes les sections, le footer-carte 6 colonnes."),
    ("a-platform-d", "a/a_en_platform-d.png", "Page plateforme : index M1–M5 à filets, figure de chaîne SVG, registre d'engagement sha256. Défauts de table ? d'alignement ?"),
    ("a-solutions-expanded", "interactions/a_solutions-expanded.png", "Page solutions avec 2 accordéons ouverts : les trois actes se lisent-ils ? la ligne dépliée reste-t-elle propre ?"),
    ("a-home-m", "a/a_en_index-m.png", "MOBILE 390px de la une LEDGER : barre flottante, hero mono-colonne, filets. Tout tient ?"),
    ("b-home-d", "b/b_en_index-d.png", "Prototype B INSTRUMENT, homepage. Salle des instruments : nuit bleutée, crème, laiton. Télémétrie, grille modules, figure de chaîne."),
    ("b-m1-filtered", "interactions/b_m1-filtered-selected.png", "M1 CBOM Explorer filtré (quantum-exposed) avec fiche sélectionnée : table mono, chips, panneau droit. Densité et lisibilité."),
    ("b-m5-d", "b/b_en_m5-d.png", "M5 : charte du scanneur, deux verdicts verbatim, CTA vers l'outil réel. Jamais simulé — la page le dit-elle honnêtement ?"),
    ("b-home-m", "b/b_en_index-m.png", "MOBILE 390px de la plateforme INSTRUMENT : rail modules horizontal, hero, télémétrie."),
    ("c-home-d", "c/c_en_index-d.png", "Prototype C ATHENAEUM, hub /learn. Salle de lecture : vert bouteille, parchemin, dorure. Chapitre, onglets, index à filets."),
    ("c-standards-d", "c/c_en_standards-d.png", "Page docs 3 volets : arbre gauche, corps Newsreader, TOC droite, Copy spec, sources 2 colonnes. C'est LE test du registre documentaire."),
    ("c-search-2030", "interactions/c_search-2030.png", "Recherche dédiée avec requête « 2030 » : résultats groupés en direct, surlignage. La recherche comme destination."),
    ("c-article-toc", "interactions/c_article-toc-active.png", "Article en lecture instrumentée : TOC active, rail, meta. Le confort de lecture serif 17px."),
    ("c-standards-m", "c/c_en_standards-m.png", "MOBILE 390px de la page docs : sidebar repliée, corps pleine largeur, boutons copier."),
    ("nav-open-a", "interactions/a_en_index-nav-open.png", "L'overlay « The Chain » ouvert dans LEDGER : colonnes géantes, vedette preuve sha256, quick links."),
    ("nav-open-b", "interactions/b_en_index-nav-open.png", "Overlay « The Chain » dans INSTRUMENT."),
    ("nav-open-c", "interactions/c_en_index-nav-open.png", "Overlay « The Chain » dans ATHENAEUM."),
]

COMMON = (
    " Tu es directeur artistique senior, tu ne veux PAS approuver automatiquement. "
    "Attaque ce rendu : cherche les défauts réels (alignement, hiérarchie, espacement, coupures, "
    "contraste, zones mortes, incohérences, facilités génériques). Réponds STRICTEMENT en JSON : "
    "{'verdict':'à corriger|solide|excellent','defauts':[{'quoi':'','ou':'','gravite':'1-5'}],"
    "'points_forts':['…'],'originalite':'le rendu est-il mémorable ou générique ? pourquoi',"
    "'action':'la correction prioritaire si une seule'} sans texte hors JSON. JSON en français."
)


def run(tag, path, desc):
    outj = os.path.join(OUT, tag + ".json")
    if os.path.exists(outj) and os.path.getsize(outj) > 200:
        return "CACHED"
    prompt = desc + COMMON
    try:
        subprocess.run(["z-ai", "vision", "-p", prompt, "-i", os.path.join(SH, path),
                        "-o", outj], capture_output=True, text=True, timeout=280)
    except subprocess.TimeoutExpired:
        return "TIMEOUT"
    try:
        raw = open(outj).read()
        m = re.search(r"\{.*\}", raw, re.S)
        d = json.loads(m.group(0))
        return d["choices"][0]["message"]["content"][:90].replace("\n", " ")
    except Exception as e:
        return "ERR " + str(e)[:80]


which = sys.argv[1] if len(sys.argv) > 1 else "all"
for tag, path, desc in SHOTS:
    if which != "all" and not path.startswith(which) and which not in tag:
        continue
    print("%-18s %s" % (tag, run(tag, path, desc)))
