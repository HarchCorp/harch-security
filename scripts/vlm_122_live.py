#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — boucle VLM sur les captures LIVE (production)."""
import json
import os
import re
import subprocess

SHOTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "qa", "chantier122", "captures-live")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "qa", "chantier122", "vlm-live")
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT (tu ne notes QUE ce qui est
visible dans la capture), en 5 points numérotés :
1. PREMIER ÉCRAN : décris en une phrase ce que montre cette capture.
2. TABLEAU/DONNÉES : les chiffres affichés sont-ils lisibles, alignés, dans
   des cellules propres ?
3. INTERACTIONS VISIBLES : liste les éléments interactifs visibles.
4. INTÉGRITÉ : anomalies concrètes LOCALISÉES. Sinon « AUCUNE ». Pour CHAQUE
   anomalie : BLOQUANT / A_CORRIGER / ACCEPTABLE.
5. VERDICT : termine EXACTEMENT par « VERDICT: PASS » si aucune anomalie
   BLOQUANTE ou A_CORRIGER, sinon « VERDICT: FAIL » suivi du compte.
"""

NOTE = """
CONTEXTE : capture du site harchsecurity.tech EN PRODUCTION — le tableau de
bord du Compte Recensement (écran d'application noindex, données du coffre
local du navigateur, mesures TLS réelles). Attendus : bandeau « SINCE YOUR
LAST VISIT » (cellules uniquement pour les faits vrais), bandeau de synthèse,
« THE ROUNDS » avec statut et note de phase 2, tableau d'hôtes mesurés
(compte à rebours, verdicts, TLS, échange de clés), score + tendance deux
courbes (ambre/vert) avec légende et ligne « How to read the verdict »,
journal d'événements datés, exports. La barre d'action fixe en bas est le
chrome standard du site (elle recouvre le bas du viewport par conception).
MESURÉ (protocole maison) : l'invariant « bandeau de synthèse ↔ tableau »
est asserté à chaque passe E2E (47/47) — la cellule SOONEST EXPIRY est
EXACTEMENT le minimum des comptes à rebours du tableau (même valeur stockée,
même passe de rendu) ; ne signale une contradiction entre les deux que si
les chiffres visibles diffèrent réellement à taille lisible (les petites
polices mono peuvent tromper la lecture — vérifie deux fois)."""

PROMPTS = {
    "live-en-estate-fold-d": """Capture DESKTOP du PREMIER VIEWPORT (haut de
page) du parc live — attendu ICI : bandeau d'avis, titre « Your estate »,
les boutons du hero, puis le bandeau « SINCE YOUR LAST VISIT » (cellules
uniquement pour les faits vrais — accord au singulier si le fait ne touche
qu'un hôte) et/ou le bandeau de synthèse. Les sections suivantes (ronde,
tableau, journal) sont VOLONTAIREMENT hors de ce viewport — ne les compte pas
comme absentes.""" + NOTE + BASE_Q,
    "live-en-estate-full-d": """Capture DESKTOP PLEINE PAGE du parc live avec
journal écrit par des scans de production.""" + NOTE + BASE_Q,
    "live-fr-estate-full-d": """Capture DESKTOP PLEINE PAGE du parc live EN
FRANÇAIS — vérifie que le français est partout correct (verdicts, journal,
bandeau — accord au singulier : « 1 hôte a changé », ronde, légende). NOTE
MESURÉE : le texte exact des badges est « vulnérable au quantique » (asserté
dans le DOM par l'E2E, 46/46) rendu en MAJUSCULES par la feuille de style —
ne signale une coquille dans ce badge QUE si le mot visible est réellement
différent de VULNÉRABLE AU QUANTIQUE à taille réelle.""" + NOTE + BASE_Q,
    "live-en-estate-full-m": """Capture MOBILE 390px PLEINE PAGE du parc live —
lisibilité sans zoom, aucun débordement latéral (le tableau peut défiler dans
son conteneur).""" + NOTE + BASE_Q,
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
        m = re.search(r"VERDICT\S*:\s*(.+)", synth[name])
        print("=== %s → %s" % (name, m.group(1).strip() if m else "…"))
        with open(os.path.join(OUT, "SYNTHESE.json"), "w", encoding="utf-8") as f:
            json.dump(synth, f, ensure_ascii=False, indent=1)
    bad = [k for k, v in synth.items() if isinstance(v, str) and not re.search(r"VERDICT\S*:\s*PASS", v)]
    print("\n%d/%d à revoir : %s" % (len(bad), len(synth), ", ".join(bad) or "aucune"))


if __name__ == "__main__":
    main()
