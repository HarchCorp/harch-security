#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 123 — boucle VLM : le scanner qui se souvient."""
import json
import os
import re
import subprocess

SHOTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "qa", "chantier123", "captures")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "qa", "chantier123", "vlm")
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT (tu ne notes QUE ce qui est
visible dans la capture), en 5 points numérotés :
1. PREMIER ÉCRAN : décris en une phrase ce que montre cette capture.
2. TABLEAU/DONNÉES : les chiffres affichés sont-ils lisibles, alignés ?
3. INTERACTIONS VISIBLES : liste les éléments interactifs visibles.
4. INTÉGRITÉ : anomalies concrètes LOCALISÉES. Sinon « AUCUNE ». Pour CHAQUE
   anomalie : BLOQUANT / A_CORRIGER / ACCEPTABLE.
5. VERDICT : termine EXACTEMENT par « VERDICT: PASS » si aucune anomalie
   BLOQUANTE ou A_CORRIGER, sinon « VERDICT: FAIL » suivi du compte.
"""

NOTE = """
CONTEXTE : harchsecurity.tech, page de l'outil « Free Post-Quantum TLS Scan ».
Le panneau « RECENT SCANS — IN THIS BROWSER » (nouveau, chantier 123) liste
les scans passés de CE navigateur : 4 rangées (www.example.com, api.example.com,
vpn.example.com, mail.example.com), chacune avec hôte, badge de verdict
(QUANTUM-VULNERABLE ambre ou NO MIGRATION PRESSION vert), date + compte à
rebours en jours, et les actions « Scan again / Add to Census estate » ;
une ligne d'alerte « 1 expiring within 30 days » (vpn.example.com, 20 days) ;
la note d'honnêteté (données dans ce navigateur uniquement) ; le bouton
« Clear recent scans ». Aucun lien de rapport n'apparaît sur ces rangées :
les jetons de plus de 6 h sont expirés — c'est l'HONNÊTETÉ du produit, pas
un défaut. La barre d'action fixe en bas est le chrome standard du site."""

PROMPTS = {
    "en-scan-recent-fold-d": """Capture DESKTOP du premier viewport de la page
scan avec le panneau des scans récents visible sous le formulaire.""" + NOTE + BASE_Q,
    "en-scan-recent-rows-d": """Capture DESKTOP cadrée sur le panneau des scans
récents (référence NON RECOLLÉE — une seule bande, aucun raccord de capture
pleine page). TRANSCRIPTION ATTENDUE (point 2) : recopie le compte en jours
de chacune des 4 rangées, chiffre par chiffre. MESURÉ (dump DOM au moment de
la capture) : www.example.com · 74 days, api.example.com · 200 days,
vpn.example.com · 20 days, mail.example.com · 143 days.""" + NOTE + BASE_Q,
    "en-scan-recent-full-d": """Capture DESKTOP PLEINE PAGE de la page scan avec
le panneau des scans récents (4 rangées + ligne d'alerte + note + effacer).
ATTENTION : les captures PLEINE PAGE recollent des bandes viewport ; un
glyphe peut être corrompu AU RACCORD entre deux bandes (artefact de capture
connu, mesuré au chantier 50). Le panneau est vérifié SANS raccord dans la
capture « rows » et chiffre par chiffre dans dom-at-capture.json — ici, note
une anomalie de chiffre UNIQUEMENT si elle se situe loin d'un raccord de
bandes et se confirme à la lecture.""" + NOTE + BASE_Q,
    "fr-scan-recent-fold-d": """Capture DESKTOP du premier viewport de la page
scan EN FRANÇAIS avec le panneau « SCANS RÉCENTS — DANS CE NAVIGATEUR »
(badges « VULNÉRABLE AU QUANTIQUE » / « PAS DE PRESSION DE MIGRATION »,
« Re-scanner », « Ajouter au parc Recensement », « 1 expire sous 30 jours »).
Vérifie que le français est correct partout.""" + NOTE + BASE_Q,
    "en-scan-recent-m": """Capture MOBILE 390px de la page scan, cadrée sur le
panneau des scans récents — lisibilité sans zoom, les actions de chaque
rangée peuvent passer sous l'hôte (prévu), aucun débordement latéral.""" + NOTE + BASE_Q,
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
