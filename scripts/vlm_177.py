#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 177 — la ronde VLM sur les bandes read-further.

Captures auditées (scripts/qa177_browser.py) :
  · d-bb-band / d-wb-band / d-wa-band — desktop 1600 des trois bandes ;
  · m-bb-band / m-wb-band / m-wa-band — mobile 390 des trois bandes.

Verdicts classés comme au 121/176 : BLOQUANT / A_CORRIGER / ACCEPTABLE.
"""
import json
import os
import re
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier177"
OUT = "/home/z/my-project/harch-security/qa/chantier177/vlm"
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
CONTEXTE (mesuré, ne pas noter comme anomalie sauf casse visible) : site de
Harch Security — fond papier clair, cartes « panel » à bordure fine (hairline),
kicker mono, flèche → dans les CTA « Read the note ». Les trois cartes sont un
module de lecture volontairement sobre."""

PROMPTS = {
    "d-bb-band": """Capture DESKTOP 1600px de la bande « Read further — The outside view,
dissected. » sur /products/black-box-pentest : en-tête de section (kicker,
titre, sous-titre), puis une grille de TROIS cartes d'articles (catégorie
mono, titre serif, dek, CTA « Read the note »). Vérifier : les trois cartes
de même hauteur, alignées, aucun texte coupé au bord des cartes, la flèche
du CTA visible, la hiérarchie claire.""" + NOTE + BASE_Q,
    "d-wb-band": """Capture DESKTOP 1600px de la bande « Read further — The code read,
dissected. » sur /products/white-box-pentest : même structure — en-tête de
section puis trois cartes d'articles. Vérifier : les trois cartes de même
hauteur, alignées, aucun texte coupé, la flèche du CTA visible.""" + NOTE + BASE_Q,
    "d-wa-band": """Capture DESKTOP 1600px de la bande « Read further — Three notes from the
web surface. » sur /products/web-app-pentesting : même structure — en-tête
puis trois cartes. Vérifier : les trois cartes de même hauteur, alignées,
aucun texte coupé, la flèche du CTA visible.""" + NOTE + BASE_Q,
    "m-bb-band": """Capture MOBILE 390px de la bande « Read further » sur
/products/black-box-pentest : les trois cartes empilées verticalement.
Vérifier : aucune carte coupée au bord droit, aucun débordement, le texte
des deks lisible en colonne étroite, les CTA « Read the note » entiers."""
    + NOTE + BASE_Q,
    "m-wb-band": """Capture MOBILE 390px de la bande « Read further » sur
/products/white-box-pentest : les trois cartes empilées verticalement.
Vérifier : aucune carte coupée au bord droit, aucun débordement, les CTA
« Read the note » entiers.""" + NOTE + BASE_Q,
    "m-wa-band": """Capture MOBILE 390px de la bande « Read further » sur
/products/web-app-pentesting : les trois cartes empilées verticalement.
Vérifier : aucune carte coupée au bord droit, aucun débordement, les CTA
« Read the note » entiers.""" + NOTE + BASE_Q,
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
        print(f"{name:14} → {verdict}")
    with open(os.path.join(OUT, "synthese.json"), "w") as f:
        json.dump(synth, f, indent=2, ensure_ascii=False)
    n_pass = sum(1 for v in synth.values() if "VERDICT: PASS" in v)
    print(f"\n{n_pass}/{len(synth)} PASS")


if __name__ == "__main__":
    main()
