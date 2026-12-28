#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 178 — la ronde VLM sur l'article du prix.

Captures auditées (scripts/qa178_browser.py) :
  · d-article-top / m-article-top — le header de l'article ;
  · d-article-table — le tableau des fourchettes marché (7 lignes) ;
  · m-article-table — le même tableau à 390px ;
  · blog-index — la carte dans la grille du /blog.

Verdicts classés comme au 121/177 : BLOQUANT / A_CORRIGER / ACCEPTABLE.
"""
import json
import os
import re
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier178"
OUT = "/home/z/my-project/harch-security/qa/chantier178/vlm"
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
mono, tableaux à hairlines fines. Les fourchettes de prix en dollars sont des
données de marché citées de guides vendeurs publiés — ne pas noter les
montants comme anomalie. Meridian est une cible fictive assumée."""

PROMPTS = {
    "d-article-top": """Capture DESKTOP 1600px du haut de l'article « What a penetration test
costs » sur /blog : kicker « NOTES FROM THE LAB / THE QUOTE », titre long,
dek, bandeau « TL;DR — 05 things this piece settles » avec les 5 points clés,
sommaire des 6 sections. Vérifier : le titre complet lisible, aucun point clé
tronqué ou chevauchant, les puces bien séparées, la hiérarchie claire."""
    + NOTE + BASE_Q,
    "d-article-table": """Capture DESKTOP 1600px du tableau des fourchettes de prix du marché :
3 colonnes (Test type / Invicti's guide / FireCompass's guide), 7 lignes de
types de test (web app, API, external network, internal network, cloud,
mobile, red team), chaque cellule avec un intervalle en dollars, légende sous
le tableau. Vérifier : les 7 lignes présentes et alignées, aucune cellule
vide ou tronquée, les tirets d'intervalles (–) lisibles, aucune colonne
cassée.""" + NOTE + BASE_Q,
    "m-article-top": """Capture MOBILE 390px du haut de l'article « What a penetration test
costs » : kicker, titre long sur plusieurs lignes, dek, bandeau TL;DR avec
les 5 points clés. Vérifier : aucun débordement horizontal, aucun texte coupé
au bord droit, les points clés lisibles en colonne étroite."""
    + NOTE + BASE_Q,
    "m-article-table": """Capture MOBILE 390px du tableau des fourchettes de prix en colonne
étroite. Vérifier : aucun débordement horizontal de la page, le tableau lisible
(défilement horizontal propre du tableau acceptable si le conteneur est net,
sans casser la page), aucune cellule vide ou colonne cassée."""
    + NOTE + BASE_Q,
    "blog-index": """Capture DESKTOP 1600px de la grille « the writing » du /blog de Harch
Security : la carte de l'article « What a penetration test costs » avec son
mini-terminal de couverture, le kicker avec glyphe, le titre, le dek, la date
et le temps de lecture. Vérifier : la carte complète et alignée avec ses
voisines, le terminal de couverture rendu, aucun texte coupé au bord."""
    + NOTE + BASE_Q,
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
        print(f"{name:16} → {verdict}")
    with open(os.path.join(OUT, "synthese.json"), "w") as f:
        json.dump(synth, f, indent=2, ensure_ascii=False)
    n_pass = sum(1 for v in synth.values() if "VERDICT: PASS" in v)
    print(f"\n{n_pass}/{len(synth)} PASS")


if __name__ == "__main__":
    main()
