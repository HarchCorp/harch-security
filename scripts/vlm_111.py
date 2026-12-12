#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 111 — boucle VLM sur les nouvelles pages et composants.

Sont vérifiés FACTUELLEMENT (réponses en français) :
  1. glossary-term (desktop + mobile) : bannière catégorie bien incrustée,
     bande méta (copier définition), rail A→Z, paginateur voisin ;
  2. industry (desktop + mobile) : bannière secteur, intégrité ;
  3. legal-privacy : bande méta + FAQ ;
  4. partner : 4 étapes + FAQ ;
  5. careers : accordéon disciplines ;
  6. trust / demo / docs : nouvelles pages A→Z ;
  7. blog-hub : illustrations générées sur les cartes ;
  8. home : intégrité (bande join remplacée par l'image 1920).
Usage : python3 scripts/vlm_111.py
"""
import json
import os
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier111/captures"
OUT = "/home/z/my-project/harch-security/qa/chantier111/vlm"
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT, en 4 points numérotés :
1. IMAGE : une image/bannière illustrée est-elle présente ? Est-elle BIEN
   INCRUSTÉE (cadre net, recadrage propre, aucune pixelisation, aucun débordement,
   texte lisible par-dessus le cas échéant) ? Décris ce que tu vois en une phrase.
2. INTERACTIONS VISIBLES : liste les éléments interactifs visibles dans la
   capture (boutons, puces, accordéons, rail de navigation, compteur…).
3. INTÉGRITÉ : anomalies concrètes localisées (chevauchement, texte tronqué,
   colonne cassée, élément vide). Sinon « AUCUNE ».
4. QUALITÉ : « premium », « correct » ou « à retravailler », avec une raison
   en une demi-ligne.
"""

PROMPTS = {
    "glossary-term-en--d": """Capture DESKTOP d'une page de définition du glossaire Harch Security
(terme « Zero Trust ») : hero avec bannière illustrée, bande de métadonnées
(badge famille + boutons « Copy the definition » / « Copy this term's link »),
définition, sections, rail de lettres A→Z, paginateur de termes voisins.
""" + BASE_Q,
    "glossary-term-en--m": """Capture MOBILE 390px de la même page-terme du glossaire (Zero Trust).
Vérifie : lisibilité sans zoom, rail A→Z utilisable, paginateur empilé proprement.
""" + BASE_Q,
    "industry-en--d": """Capture DESKTOP de la page secteur « Financial Services » de Harch Security :
hero avec bannière illustrée (tours de lumière), claim, CTA, sections du programme.
""" + BASE_Q,
    "industry-en--m": """Capture MOBILE 390px de la page secteur « Financial Services ».
""" + BASE_Q,
    "legal-privacy-en--d": """Capture DESKTOP de la politique de confidentialité Harch Security :
bande de métadonnées (badge « Text last revised », boutons « Cite this page »
et « Print this page »), sections ancrées, documents liés, FAQ.
""" + BASE_Q,
    "partner-en--d": """Capture DESKTOP de la page partenaire MSSP Harch Security :
programme (4 cartes), 4 étapes numérotées (Application, Fit review, Enablement,
Joint operation), FAQ dépliable, autres programmes.
""" + BASE_Q,
    "careers-en--d": """Capture DESKTOP de la page Carrières Harch Security :
accordéon « Where we hire » (3 disciplines dépliables), 3 étapes de candidature,
FAQ candidat.
""" + BASE_Q,
    "trust-en--d": """Capture DESKTOP du Trust Center Harch Security (nouvelle page) :
posture du site, divulgation responsable, conformité, sous-traitants, FAQ.
""" + BASE_Q,
    "demo-en--d": """Capture DESKTOP de la page Demo Harch Security (nouvelle page) :
formats de démo, couverture, checklist de préparation, CTA contact.
""" + BASE_Q,
    "docs-en--d": """Capture DESKTOP de la page Documentation Harch Security (nouvelle page) :
référence API de scan, format d'entrée évaluation, lecture CBOM, preuves.
""" + BASE_Q,
    "blog-hub-en--d": """Capture DESKTOP du hub Blog Harch Security : grille de cartes articles,
chaque carte portant une ILLUSTRATION générée (portrait 3:4), puces de filtre,
recherche, FAQ.
""" + BASE_Q,
    "blog-hub-en--m": """Capture MOBILE 390px du hub Blog (cartes empilées avec illustrations 3:4).
""" + BASE_Q,
    "home-en--d": """Capture DESKTOP du haut de la page d'accueil ANGLAISE de Harch Security.
Vérifie que le site garde son intégrité : header, hero, aucune régression.
""" + BASE_Q,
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
        print("=== %s ===\n%s\n" % (name, synth[name][:1500]))
    with open(os.path.join(OUT, "SYNTHÈSE.json"), "w", encoding="utf-8") as f:
        json.dump(synth, f, ensure_ascii=False, indent=1)
    # verdict automatique
    bad = []
    for k, v in synth.items():
        if not isinstance(v, str):
            continue
        low = v.lower()
        if ("à retravailler" in low) or ("integrite" in low and "aucune" not in low.replace("integrite", "")) or v.startswith(("ERREUR", "CAPTURE")):
            bad.append(k)
    print("\n=== %d/%d captures à revoir : %s" % (len(bad), len(synth), ", ".join(bad) or "aucune"))


if __name__ == "__main__":
    main()
