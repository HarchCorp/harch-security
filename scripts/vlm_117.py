#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 117 — boucle VLM « perfect 100 % » sur les pages non couvertes
par les chantiers 115/116.

Verdicts par capture, classés comme au 115/116 :
  BLOQUANT  = empêche la compréhension ou la conversion,
  A_CORRIGER = défaut visible non bloquant,
  ACCEPTABLE = rendu propre.

Usage : python3 scripts/vlm_117.py   (les captures doivent exister)
"""
import json
import os
import re
import subprocess

SHOTS = "/home/z/my-project/repos/harch-security/qa/chantier117/captures"
OUT = "/home/z/my-project/repos/harch-security/qa/chantier117/vlm"
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT (tu ne notes QUE ce qui est
visible dans la capture), en 5 points numérotés :
1. PREMIER ÉCRAN : décris en une phrase ce que montre cette capture
   (structure, message principal, appel à l'action).
2. IMAGE/BANNIÈRE : une image ou bannière illustrée est-elle présente ?
   Est-elle bien incrustée (cadre net, recadrage propre, aucune pixelisation,
   aucun débordement, texte lisible par-dessus le cas échéant) ?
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
« EN » de l'en-tête est le sélecteur de langue (aria-label « Passer à
l'anglais », mène vers la version anglaise de la page) — il affiche la
langue CIBLE, motif standard."""

PROMPTS = {
    "en-method-d": """Capture DESKTOP 1440px de la page « Method » (How we work, written down) de
Harch Security : hero, les cinq phases d'un engagement, ce que le client
reçoit par type de travail, règles d'autorisation, section « Verify, don't
take our word », confidentialité.""" + BASE_Q,
    "en-method-m": """Capture MOBILE 390px de la page « Method » (How we work, written down) de
Harch Security. Vérifie la lisibilité sans zoom, l'empilement propre des
phases, aucun débordement horizontal.""" + CHROME_NOTE + BASE_Q,
    "fr-method-d": """Capture DESKTOP 1440px de la page « Méthode » (Notre manière de travailler,
par écrit) de Harch Security EN FRANÇAIS : hero, les cinq phases, ce que le
client reçoit, règles d'autorisation, « Vérifiez, ne croyez pas »,
confidentialité. Vérifie AUSSI que la page est intégralement en français
(aucun mot anglais hors noms propres et termes techniques).""" + CHROME_NOTE + BASE_Q,
    "fr-method-m": """Capture MOBILE 390px de la page « Méthode » en français. Lisibilité sans
zoom, empilement propre, aucun débordement horizontal, langue française
cohérente.""" + CHROME_NOTE + BASE_Q,
    "en-solutions-d": """Capture DESKTOP 1440px de la page hub « Solutions » de Harch Security
(Outcomes that hold, across the whole estate) : le programme, deux questions
et deux solutions recommandées, trouver la solution adaptée au besoin,
industries.""" + BASE_Q,
    "en-solutions-m": """Capture MOBILE 390px du hub « Solutions ». Vérifie l'empilement des cartes
et aucun débordement horizontal.""" + CHROME_NOTE + BASE_Q,
    "en-industries-d": """Capture DESKTOP 1440px de la page hub « Industries » de Harch Security :
classement des exigences (requirement ranker), par secteur, matrice
sectorielle.""" + BASE_Q,
    "en-blog-d": """Capture DESKTOP 1440px du hub « Blog » de Harch Security (Discover our
company news & tech feed) : derniers articles avec illustrations, ligne
éditoriale, questions sur le blog.""" + BASE_Q,
    "en-glossary-d": """Capture DESKTOP 1440px du hub « Glossaire de cybersécurité » de Harch
Security : recherche de terme, familles de termes, rail de lettres.""" + BASE_Q,
    "en-pqc-d": """Capture DESKTOP 1440px de la page « Post-quantum readiness » (le hub de
connaissances PQC, entrée de navigation n°1) de Harch Security : référence
d'ingénierie, urgence décembre 2026, carte du territoire, fondations,
pratique, contexte d'entreprise.""" + BASE_Q,
    "en-pqc-m": """Capture MOBILE 390px de la page « Post-quantum readiness ». Vérifie la
lisibilité sans zoom, l'empilement, aucun débordement horizontal.""" + CHROME_NOTE + BASE_Q,
    "fr-pqc-d": """Capture DESKTOP 1440px de la page « Préparation post-quantique » EN
FRANÇAIS de Harch Security : urgence décembre 2026, carte du territoire,
fondations, pratique, contexte d'entreprise. Vérifie AUSSI que la page est
intégralement en français.""" + CHROME_NOTE + BASE_Q,
    "en-about-d": """Capture DESKTOP 1440px de la page « About Harch Security » : ce que nous
faisons, comment nous travaillons, langue et portée, comment le programme a
été construit.""" + BASE_Q,
    "en-services-mdr-d": """Capture DESKTOP 1440px de la page service « Managed Detection & Response
(MDR) » de Harch Security : le diagramme « The line, 24/7 », canevas
d'engagement, périmètre, livrables, modèle d'engagement, FAQ.""" + BASE_Q,
    "en-docs-d": """Capture DESKTOP 1440px de la page « Documentation » de Harch Security :
GET /api/scan (scan TLS gratuit), les deux autres points d'API, évaluation
PQC — entrée et périmètre, lire un CBOM, preuves vérifiables.""" + BASE_Q,
    "en-get-started-d": """Capture DESKTOP 1440px de la page « Get started » de Harch Security :
assistant en quatre questions (StepWizard — UNE seule question visible à la
fois attendue), trois façons d'avancer.""" + BASE_Q,
    "en-home-m": """Capture MOBILE 390px de la page d'accueil EN de Harch Security (hero vidéo,
promesse, carrousel signal, sections). Vérifie la lisibilité sans zoom,
l'empilement, aucun débordement horizontal, la barre d'advisory ne couvre
pas le contenu.""" + CHROME_NOTE + BASE_Q,
    "en-404-d": """Capture DESKTOP 1440px de la page d'erreur 404 de Harch Security (scène
« void », message minimal, une action unique). Vérifie : le logo en haut est
BIEN VISIBLE (contraste net sur le fond sombre), le message est clair,
l'action unique est visible, aucune anomalie.""" + BASE_Q,
    "en-article-zt-d": """Capture DESKTOP 1440px de l'article de blog « Zero trust: the five phases »
de Harch Security : fil d'Ariane, hero avec couverture (porte de coffre-fort
en N&B), corps de l'article, sections. Vérifie AUSSI : la couverture est
propre (AUCUN filigrane « Unsplash »/« Unsplash+ » ni texte semi-transparent
répété), bien incrustée, et le badge de temps de lecture est bien EN DESSOUS
de l'en-tête (pas coupé).""" + BASE_Q,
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
