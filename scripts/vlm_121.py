#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 121 — boucle VLM sur la ligne de preuve.

Captures auditées (scripts/capture_121.py) :
  · les 4 coupes sectorielles (banking/telecom/media/retail) EN + banking FR,
  · la page Index avec les liens sectoriels,
  · le panneau de preuve du scan (cite + CBOM),
  · la page de rapport publique rendue par l'API (format=html).

Verdicts par capture, classés comme au 115/116/117 :
  BLOQUANT  = empêche la compréhension ou la conversion,
  A_CORRIGER = défaut visible non bloquant,
  ACCEPTABLE = rendu propre.

Usage : python3 scripts/vlm_121.py   (les captures doivent exister)
"""
import json
import os
import re
import subprocess

SHOTS = "/home/z/my-project/work/hs/qa/chantier121/captures"
OUT = "/home/z/my-project/work/hs/qa/chantier121/vlm"
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT (tu ne notes QUE ce qui est
visible dans la capture), en 5 points numérotés :
1. PREMIER ÉCRAN : décris en une phrase ce que montre cette capture
   (structure, message principal, appel à l'action).
2. TABLEAU/DONNÉES : les chiffres affichés sont-ils lisibles, alignés, dans
   des cellules propres ? Aucune colonne vide, aucune ligne cassée ?
3. INTERACTIONS VISIBLES : liste les éléments interactifs visibles
   (boutons, liens, puces, accordéons, rail de navigation, onglets…).
4. INTÉGRITÉ : anomalies concrètes LOCALISÉES (chevauchement, texte tronqué,
   colonne cassée, élément vide, glyphe orphelin, contraste illisible,
   alignement bancal, texte coupé au bord du viewport). Sinon « AUCUNE ».
   Pour CHAQUE anomalie, donne une sévérité : BLOQUANT (empêche la lecture
   ou l'action), A_CORRIGER (défaut visible non bloquant) ou ACCEPTABLE.
5. VERDICT : termine EXACTEMENT par une ligne « VERDICT: PASS » si aucune
   anomalie BLOQUANTE ou A_CORRIGER, sinon « VERDICT: FAIL » suivi du compte
   (ex. « VERDICT: FAIL (2 bloquant, 1 a_corriger) »).
"""

CHROME_NOTE = """
CONTEXTE CHROME (éléments standard du site, mesurés — ne les note comme
anomalie QUE s'ils sont cassés visuellement) : la barre d'action fixe en bas
(FREE TLS SCAN / GET STARTED) est le chrome de conversion standard présent
sur tout le site — elle recouvre TOUJOURS le bas du viewport par conception ;
le contenu passe au-dessus d'elle à la fin du défilement (mesuré). Le bouton
« FR » de l'en-tête est le sélecteur de langue (il affiche la langue CIBLE)."""

PROMPTS = {
    "en-sector-banking-d": """Capture DESKTOP 1440px de la page « Post-quantum TLS in European banking —
measured » de Harch Security : hero avec chiffres bancaires, 4 cartes de
statistiques (7/9 hôtes, 4/7 hybride PQ, 5/7 TLS 1.3, 7/7 certificat QV),
texte sectoriel, tableau des banques mesurées (BNP, Crédit Agricole, LCL,
La Banque Postale, ING, Nordea, PayPal + 2 non-mesurés nommés), méthodologie.
Vérifie que le tableau bancaire est complet et lisible.""" + CHROME_NOTE + BASE_Q,
    "en-sector-telecom-d": """Capture DESKTOP 1440px de la page « Post-quantum TLS in telecoms —
measured » de Harch Security : hero, 4 cartes de stats, texte sectoriel,
tableau des télécoms (Orange, Free, SFR, Bouygues, Telekom, T-Online).
Vérifie la lisibilité du tableau et des stats.""" + CHROME_NOTE + BASE_Q,
    "en-sector-media-d": """Capture DESKTOP 1440px de la page « Post-quantum TLS in news media —
measured » de Harch Security : hero, 4 cartes de stats, tableau des médias
(Le Monde, Le Figaro, Libération, France 24, Franceinfo, BFMTV, Ouest-France,
Spiegel, Repubblica, El País, Wikipédia).""" + CHROME_NOTE + BASE_Q,
    "en-sector-retail-d": """Capture DESKTOP 1440px de la page « Post-quantum TLS in European retail —
measured » de Harch Security : hero, 4 cartes de stats, tableau des
distributeurs (Carrefour, Leroy Merlin, Decathlon, Fnac, Cdiscount, Zalando,
Booking).""" + CHROME_NOTE + BASE_Q,
    "fr-sector-banking-d": """Capture DESKTOP 1440px de la page « TLS post-quantique dans la banque
européenne — mesuré » de Harch Security EN FRANÇAIS. Vérifie AUSSI que la
page est intégralement en français (aucun mot anglais hors noms propres et
termes techniques comme TLS).""" + CHROME_NOTE + BASE_Q,
    "en-pqc-index-cuts-d": """Capture DESKTOP 1440px de la page « The Harch PQC Index » de Harch
Security, vue où apparaissent « The sector cuts » : puces/liens sectoriels
(Banking, Telecom, News media, Retail). Vérifie que les 4 liens sectoriels
sont visibles et cliquables.""" + CHROME_NOTE + BASE_Q,
    "en-scan-evidence-full-d": """Capture DESKTOP 1440px de la page « Post-Quantum TLS Scan » de Harch
Security APRÈS un scan réel de harchsecurity.tech : le tableau de constats
est rendu, et le panneau « CITE THIS VERDICT » doit être visible avec ses
boutons (Copy the report URL, Open the report, Download the CBOM
(CycloneDX 1.6)). Vérifie que le panneau de preuve est complet, aligné et
que les boutons sont lisibles.""" + CHROME_NOTE + BASE_Q,
    "en-public-report-d": """Capture DESKTOP 1440px de la PAGE DE RAPPORT PUBLIQUE rendue par l'API
de Harch Security (pas le site vitrine, la page autonome au fond crème) :
titre « Post-quantum exposure report », hôte scanné, date, VERDICT, tableau
des constats, note défensive, encart « Scan your own host ». Page autonome
sans navigation du site principal — c'est voulu. Vérifie la lisibilité,
l'alignement du tableau et l'absence de texte coupé.""" + BASE_Q,
    "en-sector-banking-m": """Capture MOBILE 390px de la page « Post-quantum TLS in European banking —
measured ». Vérifie la lisibilité sans zoom, le tableau sans débordement
horizontal (le tableau peut défiler horizontalement dans son conteneur —
c'est prévu), aucun texte coupé au bord.""" + CHROME_NOTE + BASE_Q,
    "en-sector-retail-m": """Capture MOBILE 390px de la page « Post-quantum TLS in European retail —
measured ». Vérifie la lisibilité sans zoom et l'absence de débordement.""" + CHROME_NOTE + BASE_Q,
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
           if isinstance(v, str) and (not re.search(r"VERDICT:\s*PASS", v))]
    print("\n=== %d/%d captures à revoir : %s" % (len(bad), len(synth), ", ".join(bad) or "aucune"))


if __name__ == "__main__":
    main()
