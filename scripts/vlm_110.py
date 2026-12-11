#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 110 — boucle VLM ciblée sur les deux corrections de langue.

1. en-chain*      : la section « The chain, end to end » de la home EN doit
                    être 100 % ANGLAISE (elle affichait 5 descriptions et 4
                    compteurs français).
2. fr-figures*    : le graphe d'exposition de la home FR doit porter des
                    libellés FRANÇAIS (il affichait « Quantum-exposed »,
                    « Not assessable »... avec le reste de la page en FR).

Le VLM doit aussi vérifier l'intégrité visuelle de ces sections (aucun
chevauchement, troncature, barre cassée).

Usage : python3 scripts/vlm_110.py
"""
import json
import os
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier110/captures"
OUT = "/home/z/my-project/harch-security/qa/chantier110/vlm"
os.makedirs(OUT, exist_ok=True)

PROMPTS = {
    "en-chain": """Capture de la section « The chain, end to end » de la page d'accueil ANGLAISE
de Harch Security (5 étapes numérotées 1-5 : Discovery, CBOM, Assessment,
Migration, Orchestration, chaque étape portant un badge LAB + un fait chiffré).
Réponds en français, STRICTEMENT et FACTUELLEMENT :
1. LANGUE : cite TOUT texte de cette section qui n'est PAS en anglais
   (descriptions des étapes, compteurs comme « 87 actifs », libellés).
   S'il n'y en a AUCUN, écris « 100% EN ».
2. CONTENU : les 5 étapes sont-elles complètes et lisibles (numéro, titre,
   description, badge LAB, fait chiffré) ?
3. INTÉGRITÉ : anomalies concrètes localisées — chevauchement, texte tronqué,
   alignement rompu, carte cassée. Sinon écris « AUCUNE ».""",
    "en-chain-m": """Capture MOBILE 390px de la section « The chain, end to end » de la home
ANGLAISE de Harch Security.
Réponds en français, STRICTEMENT et FACTUELLEMENT :
1. LANGUE : cite tout texte non anglais visible. Sinon « 100% EN ».
2. LISIBILITÉ mobile : rien de rogné, étapes lisibles sans zoom.
3. INTÉGRITÉ : anomalies concrètes, sinon « AUCUNE ».""",
    "fr-figures": """Capture de la section « Le laboratoire, en figures » de la page d'accueil
FRANÇAISE de Harch Security : un graphe à barres horizontales des classes
d'exposition (6 classes : Exposé au quantique, Legacy / déprécié, Non classé,
Non évaluable, Résistance quantique présente, Quantum-safe) + un graphe de
disponibilité (bloqués / en attente) + un chemin de dépendance.
Réponds en français, STRICTEMENT et FACTUELLEMENT :
1. LANGUE : cite TOUT libellé de ces graphes qui n'est PAS en français.
   S'il n'y en a AUCUN, écris « 100% FR ».
2. CONTENU : barres + compteurs lisibles, légendes complètes ?
3. INTÉGRITÉ : anomalies concrètes (barre hors cadre, texte tronqué,
   chevauchement). Sinon « AUCUNE ».""",
    "fr-figures-m": """Capture MOBILE 390px de la section « Le laboratoire, en figures » de la
home FRANÇAISE de Harch Security (graphe à barres d'exposition).
Réponds en français, STRICTEMENT et FACTUELLEMENT :
1. LANGUE : cite tout libellé non français visible. Sinon « 100% FR ».
2. LISIBILITÉ mobile : barres et compteurs lisibles sans zoom ?
3. INTÉGRITÉ : anomalies concrètes, sinon « AUCUNE ».""",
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
        img = "%s/%s.png" % (SHOTS, name)
        if not os.path.isfile(img):
            synth[name] = "CAPTURE MANQUANTE"
            continue
        out = "%s/%s.vlm.json" % (OUT, name)
        c = vli(prompt, img, out)
        synth[name] = c
        print("=" * 24, name)
        print(c[:700])
    with open("%s/vlm_synthese.json" % OUT, "w", encoding="utf-8") as f:
        json.dump(synth, f, indent=1, ensure_ascii=False)
    print("\nsynthèse écrite : qa/chantier110/vlm/vlm_synthese.json")


if __name__ == "__main__":
    main()
