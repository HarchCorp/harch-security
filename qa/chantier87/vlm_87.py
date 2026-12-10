#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vlm_87.py — WALL 4 : analyses VLM structurées des états reconstruits.
Chaque analyse vise une exigence 87 PRÉCISE. Les captures sont viewport-
sized (protocole 85 corrigé : les pleine-page trop hautes sont illisibles)."""
import json
import os
import subprocess

SHOTS = "/home/z/my-project/ecosystem/harch-security/qa/chantier87/audit"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier87/vlm"
os.makedirs(OUT, exist_ok=True)

COMMON = (" Tu es auditeur UX/design senior. Réponds STRICTEMENT en JSON "
          "{'verdict':'pass'|'fail','defauts':[{'id':..,'gravite':'bloquant'|"
          "'majeur'|'mineur','quoi':..,'ou':..}],'points_forts':[..]}. Sans "
          "commentaire hors JSON.")

Q = {}

Q["01_home_term"] = (
 "Capture 1920x1040 du viewport de la page d'accueil Harch Security. À "
 "gauche : titre POST-QUANTUM SECURITY ENGINEERED + 2 CTA (un acide). À "
 "droite : un TERMINAL de démo avec barre de titre, 7 lignes de résultat "
 "colorées (vert = ok, orange = vulnérable, gris = info) et un pied avec "
 "bouton replay + CTA acide. Exigences : (a) le terminal est LISIBLE (les "
 "lignes verdict se distinguent) ; (b) le terminal ne chevauche rien ; "
 "(c) la hiérarchie titre > sous-titre > CTA est claire ; (d) aucune zone "
 "vide anormale au-dessus de la ligne de flottaison ; (e) l'ensemble "
 "communique « entreprise technique sérieuse », pas template SaaS." + COMMON)

Q["02_facts_chain"] = (
 "Capture d'une page sombre montrant : une BANDE de 6 cellules de faits "
 "chiffrées (87, 18, 173, 69, 37, 54 environ — nombres monospace grands, "
 "labels dessous), puis une section « The chain, end to end » avec un rail "
 "vertical numéroté 1-2-3-4-5 (Discovery, CBOM, Assessment, Migration, "
 "Orchestration). Exigences : (a) les 6 chiffres sont alignés et lisibles ; "
 "(b) les étapes du rail se distinguent avec leur numéro encerclé ; "
 "(c) chaque étape montre titre + description ; (d) aucun chevauchement." + COMMON)

Q["03_hall"] = (
 "Capture de la section « The instrument hall » : un diagramme SVG "
 "horizontal à 5 blocs reliés par flèches (Discovery→CBOM→Assessment→"
 "Migration→Orchestration), puis une rangée de 5 panneaux (M1-M5) chacun "
 "avec un badge (lab ou live) coloré, un titre, une description. Exigences : "
 "(a) le diagramme est lisible et non écrasé ; (b) les 5 panneaux ont la "
 "même hauteur visuelle, badges visibles ; (c) les badges lab/live se "
 "distinguent réellement (couleur) ; (d) composition premium pas grilles "
 "de cartes génériques." + COMMON)

Q["04_figures"] = (
 "Capture de la section « The laboratory, in figures » : deux figures "
 "côte à côte — à gauche un diagramme en BARRES horizontales (6 classes "
 "d'exposition avec compteurs), à droite une barre de readiness (bloqués "
 "15 / en attente 22) ; dessous une légende mono. Exigences : (a) les "
 "barres ont des longueurs différenciées proportionnelles ; (b) les "
 "labels et compteurs se lisent ; (c) les couleurs distinguent gravités ; "
 "(d) la caption source est visible sous les figures." + COMMON)

Q["05_scan_verdict"] = (
 "Capture de la page « Post-Quantum TLS Scan » : hero avec formulaire "
 "(champ hostname + bouton acide Scan), puis 3 cartes « Reading a "
 "verdict » avec badges (quantum-vulnerable rouge, no migration pressure "
 "vert, no verdict gris) dont une OUVERTE avec texte d'explication "
 "développé. Exigences : (a) les 3 badges se distinguent par la couleur ; "
 "(b) la carte ouverte montre le texte complet sans coupure ; (c) la "
 "composition du hero outil est claire (le formulaire domine)." + COMMON)

Q["06_wizard"] = (
 "Capture de la page « Get started » : un wizard 4 questions avec points "
 "de progression, la DERNIÈRE étape affichée et un RÉSULTAT en bas : "
 "« Your entry point, recounted: assessment · 5  scan · 4 » sous forme de "
 "chips cliquables. Exigences : (a) la question courante et ses options "
 "sont lisibles ; (b) le résultat avec les chips recommandations est "
 "visible et non coupé ; (c) l'ensemble ne déborde pas." + COMMON)

Q["07_proof"] = (
 "Capture de la page « What is verifiable » : un tableau registre mono "
 "(artefact | sha256 | octets | contenu) avec 5 lignes d'empreintes, une "
 "bande de 6 compteurs en dessous. Exigences : (a) le tableau est "
 "régulier, colonnes alignées, aucune cellule vide ; (b) les sha256 "
 "tronqués se lisissent en monospace ; (c) l'identité « dossier de "
 "preuve » est immédiate ; (d) les compteurs se réconcilient visuellement "
 "avec les descriptions." + COMMON)

Q["08_algorithms"] = (
 "Capture de la page « Inside the standardized algorithms » : un tableau "
 "explorable de paramètres (mechanism | standard | object | bytes) trié "
 "par octets décroissants (SLH-DSA 7,856 en premier). Exigences : (a) le "
 "tri par octets est visible (la plus grande valeur en tête) ; (b) "
 "l'en-tête de colonne active se distingue (flèche) ; (c) les valeurs "
 "avec séparateurs de milliers se lisent ; (d) aucun débordement." + COMMON)

Q["09_home_mobile"] = (
 "Capture MOBILE 375px du viewport de la page d'accueil : titre "
 "POST-QUANTUM sur 3 lignes, 2 CTA empilés pleine largeur, et le terminal "
 "sous le texte. Exigences : (a) le titre ne déborde pas ; (b) les CTA "
 "sont tapables (hauteur ≥ 44px) ; (c) le terminal occupe la largeur sans "
 "chevauchement ; (d) la hiérarchie mobile est claire." + COMMON)

Q["10_timeline"] = (
 "Capture d'une figure SVG « timeline » : un axe horizontal avec 8 points "
 "datés (2024, 2026 ×3, 2027, 2030, 2031, 2035), chaque point avec année "
 "au-dessus et libellé dessous. Exigences : (a) les points sont espacés "
 "régulièrement ; (b) les libellés ne se chevauchent pas ; (c) la "
 "progression chronologique se lit d'un regard." + COMMON)

CAPTURE = {
    "01_home_term": "01-home-viewport-d.png",
    "02_facts_chain": "02-home-facts-chain-d.png",
    "03_hall": "03-home-hall-d.png",
    "04_figures": "04-home-figures-d.png",
    "05_scan_verdict": "10-scan-verdict-d.png",
    "06_wizard": "09-getstarted-wizard-d.png",
    "07_proof": "08-proof-ledger-d.png",
    "08_algorithms": "11-algorithms-sorted-d.png",
    "09_home_mobile": "05-home-viewport-m.png",
    "10_timeline": "12-timeline-viz-d.png",
}


def vli(prompt, image, out):
    r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", image,
                        "-o", out], capture_output=True, text=True, timeout=300)
    try:
        return json.load(open(out))["choices"][0]["message"]["content"]
    except Exception:
        return "ERREUR: " + ((r.stderr or r.stdout or "aucune sortie")[:300])


for tag, prompt in Q.items():
    outj = "%s/%s.json" % (OUT, tag)
    if os.path.exists(outj) and os.path.getsize(outj) > 200:
        txt = json.load(open(outj))["choices"][0]["message"]["content"]
    else:
        txt = vli(prompt, "%s/%s" % (SHOTS, CAPTURE[tag]), outj)
    open("%s/%s.md" % (OUT, tag), "w").write(txt)
    print("== %s: %.180s" % (tag, txt.replace("\n", " ")))
