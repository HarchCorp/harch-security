#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 173 — la ronde VLM sur le desk de l'agent.

Captures auditées (scripts/qa173_desk.py) :
  · desk-top — la section au complet : corpus strip, roster, index des stations ;
  · desk-query-result — la ligne de requête avec résultats + self-test ;
  · desk-graph — le graphe de relations (27 nœuds, 23 arêtes) ;
  · chain-forged — la chaîne après forge (divergence e05 nommée) ;
  · severity-argued — le poste de sévérité avec leviers ;
  · m-desk-top / m-desk-query — mobile 390px.

Verdicts classés comme au 121/161-172 :
  BLOQUANT   = empêche la compréhension ou l'action,
  A_CORRIGER = défaut visible non bloquant,
  ACCEPTABLE = rendu propre.
"""
import json
import os
import re
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier173/captures"
OUT = "/home/z/my-project/harch-security/qa/chantier173/vlm"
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
CONTEXTE (mesuré, ne pas noter comme anomalie sauf casse visible) : section
nuit du site Harch Security — fond sombre, typo mono crème, hairlines fines.
Le graphe est large PAR CONCEPTION : son panneau défile horizontalement.
Les points d'interrogation de rendu (reveals au vol) sont des animations
d'entrée : juger la capture dans son état final."""

PROMPTS = {
    "desk-top": """Capture DESKTOP 1440px de « the agent's desk » — la nouvelle section de
harchsecurity.tech/demo : titre « Operate the evidence yourself », strip « the
corpus » (engagement HR-041, findings, evidence, runs, agents, dropped),
grille « the roster » de 6 agents (kestrel, azim, recon, crawler, fuzzer,
verifier) avec point d'état, index de 4 stations (interrogate, follow, verify,
argue). Vérifier : les 6 cartes roster lisibles, aucune carte vide, les
compteurs du strip corpus cohérents (5 findings, 12 pairs, 5 runs, 6 agents,
2 dropped).""" + NOTE + BASE_Q,
    "desk-query-result": """Capture DESKTOP 1440px de la station 01 « interrogate » du desk : ligne de
requête mono avec bouton run, presets, tableau de résultats (findings F-001
et F-002 avec sévérités), ligne « N rows · X ms, measured · ast », et le
self-test « 14/14 pass ». Vérifier : tableau propre (colonnes alignées,
aucune cellule vide), la ligne de statut lisible, le self-test visible.""" + NOTE + BASE_Q,
    "desk-graph": """Capture DESKTOP 1440px de la station 02 « follow » du desk : graphe SVG de
relations — colonnes de nœuds (runs, candidats droppés, findings, composants,
lignes d'origine, PRs), arêtes courbes, boutons « trace F-001 / trace F-002 /
clear », readout en bas avec l'histoire du nœud sélectionné et ses voisins.
Vérifier : aucun nœud superposé sur un autre, les labels lisibles, le readout
peuplé.""" + NOTE + BASE_Q,
    "chain-forged": """Capture DESKTOP 1440px de la station 03 « verify » du desk après une forge :
12 blocs e01-e12 reliés, le bloc e05 en état forgé (bordure warm, statut
« first divergence: e05 — F-002… »), le statut inline et l'éditeur de forge
en dessous. Vérifier : la divergence visible sur le bloc ET dans le texte,
aucun bloc vide, les digests lisibles.""" + NOTE + BASE_Q,
    "severity-argued": """Capture DESKTOP 1440px de la station 04 « argue » du desk : sélecteur des 5
findings (F-001 actif), les 8 leviers CVSS avec glossaires, le score calculé
en grand, les 3 cartes arithmétiques (impact, exploitability, the filed), la
note de cas. Vérifier : leviers alignés en grille 2 colonnes propre, score
et delta lisibles, aucune carte vide.""" + NOTE + BASE_Q,
    "m-desk-top": """Capture MOBILE 390px de « the agent's desk » : le strip corpus et le roster
des 6 agents empilés. Vérifier : aucune carte coupée au bord, les textes
lisibles à 390px, pas de débordement horizontal.""" + NOTE + BASE_Q,
    "m-desk-query": """Capture MOBILE 390px de la station 01 « interrogate » : la ligne de requête,
les presets en wrap, le tableau de résultats. Vérifier : le tableau tient
dans le viewport (ou défile proprement), aucun texte coupé.""" + NOTE + BASE_Q,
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
