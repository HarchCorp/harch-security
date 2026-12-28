#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 176 — la ronde VLM sur l'article du rapport.

Captures auditées (scripts/qa176_browser.py) :
  · article-top — le header de l'article : kicker, titre, dek, key points ;
  · article-anatomy-table — le tableau des 8 champs du finding ;
  · article-evidence-block — le bloc de code des 3 paires de preuve ;
  · article-ledger-table — le tableau des 5 lignes de garde de F-001 ;
  · blog-index — la carte de l'article dans la grille du /blog ;
  · m-article-mid — le milieu de l'article à 390px.

Verdicts classés comme au 121/161-175 :
  BLOQUANT   = empêche la compréhension ou l'action,
  A_CORRIGER = défaut visible non bloquant,
  ACCEPTABLE = rendu propre.
"""
import json
import os
import re
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier176"
OUT = "/home/z/my-project/harch-security/qa/chantier176/vlm"
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT (tu ne notes QUE ce qui est
visible dans la capture), en 5 points numérotés :
1. PREMIER ÉCRAN : décris en une phrase ce que montre cette capture.
2. LISIBILITÉ : les textes et chiffres sont-ils lisibles ? Hiérarchie claire ?
3. INTERACTIONS VISIBLES : liste les éléments interactifs visibles.
4. INTÉGRITÉ : anomalies concrètes LOCALISÉES (chevauchement, texte tronqué,
   colonne cassée, élément vide, glyphe orphelin, contraste illisible,
   alignement bancal, texte coupé au bord). Sinon « AUCUNE ».
   Pour CHAQUE anomalie, donne une sévérité : BLOQUANT, A_CORRIGER ou ACCEPTABLE.
5. VERDICT : termine EXACTEMENT par une ligne « VERDICT: PASS » si aucune
   anomalie BLOQUANTE ou A_CORRIGER, sinon « VERDICT: FAIL » suivi du compte.
"""

NOTE = """
CONTEXTE (mesuré, ne pas noter comme anomalie sauf casse visible) : article
du blog de Harch Security — fond papier clair, typo serif de lecture, kicker
mono, hairlines fines. Les nombres et exemples viennent d'un corpus de
démonstration fictif, assumé comme tel : ne pas noter la fiction comme
anomalie."""

PROMPTS = {
    "article-top": """Capture DESKTOP 1600px du haut de l'article « The pentest report, section by
section » sur harchsecurity.tech/blog : kicker « NOTES FROM THE LAB / THE
DELIVERABLE », titre long sur deux lignes, dek, bandeau « TL;DR — 05 things
this piece settles » avec les 5 points clés. Vérifier : le titre complet
lisible, aucun point clé tronqué ou chevauchant, les puces bien séparées,
la hiérarchie claire.""" + NOTE + BASE_Q,
    "article-anatomy-table": """Capture DESKTOP 1600px du tableau « the finding, field by field » de l'article :
3 colonnes (Field / Must carry / F-001, worked), 8 lignes de champs (id ·
title, severity · cvss · cwe, summary · impact · reach, repro · replay
command, evidence[], origin line, remediation[], history[]), légende sous le
tableau. Vérifier : les 8 lignes présentes et alignées, aucune cellule vide,
aucune colonne cassée, le texte en gras des champs rendu (pas d'astérisques
littéraux), la légende lisible.""" + NOTE + BASE_Q,
    "article-evidence-block": """Capture DESKTOP 1600px du bloc de code des preuves de F-001 : trois paires
(ev-1 session A · owner 200 OK, ev-2 session B · not the owner 200 OK avec
« a 200 here is the finding », ev-3 after PR #512 · the retest 403
tenant_scope_denied), chaque requête et annotation sur sa ligne, légende
sous le bloc. Vérifier : aucune ligne coupée au bord droit du bloc, les
flèches → lisibles, les trois paires complètes.""" + NOTE + BASE_Q,
    "article-ledger-table": """Capture DESKTOP 1600px du tableau de garde de F-001 : 2 colonnes (Stamp /
Event), 5 lignes (68d ago, day 03, Nov 11, 21d ago, now), légende. Vérifier :
les 5 lignes présentes et complètes, aucune cellule vide ou tronquée, la
ligne « 21d ago » lisible en entier (elle est la plus longue).""" + NOTE + BASE_Q,
    "blog-index": """Capture DESKTOP 1600px de la grille « the writing » du /blog de Harch
Security : la carte de l'article « The pentest report, section by section »
avec son mini-terminal de couverture (label « the report »), le kicker avec
glyphe, le titre, le dek, la date et le temps de lecture. Vérifier : la
carte complète et alignée avec ses voisines, le terminal de couverture
rendu avec ses deux lignes, aucun texte coupé au bord de la carte.""" + NOTE + BASE_Q,
    "m-article-mid": """Capture MOBILE 390px du milieu de l'article : tableau ou bloc de code de
l'article en colonne étroite. Vérifier : aucun débordement horizontal, le
texte lisible à 390px, les lignes du bloc non coupées (défilement horizontal
propre acceptable si propre).""" + NOTE + BASE_Q,
}


def vli(prompt, image, out):
    if os.path.exists(out) and os.path.getsize(out) > 200:
        try:
            return json.load(open(out))["choices"][0]["message"]["content"]
        except Exception:
            pass
    r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", image, "-o", out],
                       capture_output=True, text=True, timeout=300)
    try:
        return json.load(open(out))["choices"][0]["message"]["content"]
    except Exception:
        return "ERREUR: " + ((r.stderr or r.stdout or "aucune sortie")[:180])


def main():
    synth = {}
    for name, prompt in PROMPTS.items():
        img = os.path.join(SHOTS, name + ".png")
        if not os.path.isfile(img):
            synth[name] = "CAPTURE MANQUANTE: " + img
            continue
        synth[name] = vli(prompt, img, os.path.join(OUT, name + ".json"))
        verdict = "…"
        m = re.search(r"VERDICT:\s*(.+)", synth[name])
        if m:
            verdict = m.group(1).strip()
        print("=== %s → %s" % (name, verdict))
        with open(os.path.join(OUT, "SYNTHESE.json"), "w", encoding="utf-8") as f:
            json.dump(synth, f, ensure_ascii=False, indent=1)

    bad = [k for k, v in synth.items()
           if isinstance(v, str) and (not re.search(r"VERDICT\s*:\s*PASS", v))]
    print("\n=== %d/%d captures à revoir : %s" % (len(bad), len(synth), ", ".join(bad) or "aucune"))


if __name__ == "__main__":
    main()
