#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 144 — relecture VLM des captures /demo et /compare (desktop + mobile)."""
import json
import os
import re
import subprocess

SHOTS = "/home/z/my-project/qa-144"
OUT = "/home/z/my-project/harch-security/qa/chantier144/vlm"
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT (tu ne notes QUE ce qui est
visible dans la capture), en 5 points numérotés :
1. PREMIER ÉCRAN : décris en une phrase ce que montre cette capture.
2. STRUCTURE : liste les sections visibles dans l'ordre, avec une ligne chacune.
3. LISIBILITÉ : textes tronqués, chevauchements, colonnes vides, alignements
   cassés — cite la section.
4. INTÉGRITÉ : anomalies concrètes LOCALISÉES. Sinon « AUCUNE ». Pour CHAQUE
   anomalie : BLOQUANT / A_CORRIGER / ACCEPTABLE.
5. VERDICT : termine EXACTEMENT par « VERDICT: PASS » si aucune anomalie
   BLOQUANTE ou A_CORRIGER, sinon « VERDICT: FAIL » suivi du compte.
"""

CONTEXT = """
CONTEXTE : captures du site harchsecurity.tech en LOCAL (chantier 144 —
deux nouvelles pages : /demo « The walkthrough » et /compare « Four ways to
test your security »). Direction artistique maison : papier/gris/blanc + une
seule accent « acid » (sur fond nuit l'accent est blanc), monospace IBM Plex
Mono pour les kickers, Space Grotesk pour les displays, hairlines fines,
marques techniques mono-poids. Meridian est une cible fictive affichée comme
tel — ce n'est PAS un défaut.
"""

PROMPTS = {
    "demo-full": """Capture DESKTOP PLEINE PAGE de /demo. Attendu dans
l'ordre : hero nuit avec titre « Watch one run, end to end. », l'instrument
« Proof replay » (rail à 3 marches control/proof/close, requête tapée,
réponse, contrôles replay/prev/next), bande de pixels de transition, section
papier « The standard » (3 colonnes), section « The machine room » avec la
console produit complète (sidebar Meridian, findings 02, sparkline, CVSS),
bande nuit « The live session — thirty minutes » (4 rangées numérotées),
section papier « The session form » (formulaire nuit), liens croisés,
closing CTA nuit. Vérifie que l'instrument est bien rendu (3 marches, cartes
requête/réponse côte à côte) et que le formulaire est utilisable visuellement.
""" + CONTEXT + BASE_Q,
    "compare-full": """Capture DESKTOP PLEINE PAGE de /compare. Attendu dans
l'ordre : hero papier centré « Four ways to test your security. », 4 panneaux
« spec-sheet » (The scheduled pentest / The bug bounty / The scanner / The
continuous machine — le 4e avec un cadre épais et un chip « our way »),
la matrice (table 5 colonnes, colonne « The machine » sur fond gris),
bande nuit « Seven questions » (7 rangées numérotées), section papier
« Where Harch is not the answer yet » (3 rangées), closing CTA nuit.
Vérifie la table : 6 lignes, aucune cellule vide, en-têtes lisibles,
alignement des colonnes propre.
""" + CONTEXT + BASE_Q,
    "demo-mob-full": """Capture MOBILE 390px PLEINE PAGE de /demo. Attendu :
hero nuit (titre 2 lignes), l'instrument replay en pleine largeur (3 marches
empilées en rangée horizontale courte, requête/réponse empilées verticalement,
boutons replay/prev/next sur une ligne), sections papier, console adaptée,
4 rangées d'agenda, formulaire nuit, closing CTA. Vérifie qu'aucun texte ne
dépasse le viewport, que les marches du rail tiennent sur une ligne, et que
les boutons sont tapables (≥ 44px de haut).
""" + CONTEXT + BASE_Q,
    "compare-mob-full": """Capture MOBILE 390px PLEINE PAGE de /compare.
Attendu : hero papier, les 4 panneaux empilés (le 4e avec cadre épais), la
matrice VERSION MOBILE = 4 cartes empilées (The pentest / The bounty / The
scanner / The machine) chacune avec 6 lignes critère/valeur, la bande nuit des
7 questions, les 3 rangées de limites, closing CTA. Vérifie qu'aucune table
5 colonnes ne déborde (elle doit être cachée en mobile), que chaque valeur
des cartes tient sans troncature.
""" + CONTEXT + BASE_Q,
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
            synth[name] = "CAPTURE MANQUANTE"
            continue
        synth[name] = vli(prompt, img, os.path.join(OUT, name + ".json"))
        m = re.search(r"VERDICT\s*:\s*(.+)", synth[name])
        print("=== %s → %s" % (name, m.group(1).strip() if m else "…"))
    with open(os.path.join(OUT, "SYNTHESE.json"), "w", encoding="utf-8") as f:
        json.dump(synth, f, ensure_ascii=False, indent=1)
    bad = [k for k, v in synth.items() if isinstance(v, str) and not re.search(r"VERDICT\s*:\s*PASS", v)]
    print("\n%d/%d à revoir : %s" % (len(bad), len(synth), ", ".join(bad) or "aucune"))


if __name__ == "__main__":
    main()
