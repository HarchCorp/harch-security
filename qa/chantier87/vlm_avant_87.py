#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vlm_avant_87.py — WALL 1 : audit VLM structuré des captures AVANT.
Objectif : dresser l'inventaire des défauts réels de l'expérience actuelle
par famille de pages — pas une note générique, des défauts localisés."""
import json
import os
import subprocess

SHOTS = "/home/z/my-project/ecosystem/harch-security/qa/chantier87/avant"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier87/vlm"
os.makedirs(OUT, exist_ok=True)

COMMON = (" Tu es auditeur UX/design senior. Réponds STRICTEMENT en JSON "
          "{'score':0-10,'verdict':'pass'|'fail','defauts':[{'id':..,"
          "'gravite':'bloquant'|'majeur'|'mineur','quoi':..,'ou':..}],"
          "'points_forts':[..],'interactivite_visible':'liste brève des zones "
          "qui semblent interactives'}. Sans commentaire hors JSON.")

Q = {}

Q["home_d"] = (
 "Capture PLEINE PAGE 1920px de la page d'accueil d'une entreprise de sécurité "
 "cryptographique (Harch Security). Évalue : (a) l'impression visuelle générale "
 "et la distinction (ressemble-t-elle à un template SaaS générique ?) ; (b) la "
 "hiérarchie et la composition du hero ; (c) l'intégration des médias ( vidéos/"
 "images ambient) ; (d) la variété des compositions section par section "
 "(répétition de cards identiques ?) ; (e) les opportunités d'interaction "
 "réellement visibles ; (f) la clarté du parcours commercial." + COMMON)

Q["home_m"] = (
 "Capture PLEINE PAGE mobile 375px de la même page d'accueil. Évalue "
 "spécifiquement : composition recomposée ou simplement rétrécie ? hiérarchie "
 "mobile ? lisibilité ? interactions tactiles visibles ? défauts de débordement "
 "ou de collage ?" + COMMON)

Q["platform_d"] = (
 "Capture PLEINE PAGE 1920px d'une page « platform » présentant 4 modules "
 "produit interactifs (CBOM Explorer, Path Walker, Governed Approval Flow, "
 "Migration Sequencer). Évalue : (a) la profondeur interactive réelle visible ; "
 "(b) l'intégration visuelle des modules dans la page ; (c) la qualité de la "
 "présentation des données techniques ; (d) l'envie d'explorer qu'elle génère ; "
 "(e) le rythme visuel global." + COMMON)

Q["pqc_d"] = (
 "Capture PLEINE PAGE 1920px d'un hub « Post-Quantum Cryptography ». Évalue : "
 "composition, distinction, clarté du parcours, profondeur interactive, "
 "intégration des médias." + COMMON)

Q["products_d"] = (
 "Capture PLEINE PAGE 1920px d'un hub produits (7 groupes, 31+ capacités). "
 "Évalue : (a) la répétition visuelle des cards ; (b) la hiérarchie ; (c) les "
 "interactions de découverte offertes ; (d) la crédibilité technique qui s'en "
 "dégage." + COMMON)

Q["solutions_d"] = (
 "Capture PLEINE PAGE 1920px d'un hub solutions (8 solutions). Évalue : "
 "composition, distinction, clarté, interactions, crédibilité." + COMMON)

Q["contact_d"] = (
 "Capture PLEINE PAGE 1920px d'une page contact avec formulaire. Évalue : (a) "
 "la qualité du parcours de conversion ; (b) la hiérarchie des CTA ; (c) la "
 "confiance et la crédibilité ; (d) le formulaire (champs, validation, "
 "feedback)." + COMMON)

Q["pqc_scan_d"] = (
 "Capture PLEINE PAGE 1920px d'une page outil de scan TLS gratuit (formulaire "
 "dans le hero). Évalue : (a) l'expérience d'outil ; (b) la crédibilité "
 "technique ; (c) la conversion ; (d) la composition." + COMMON)

def vli(prompt, image, out):
    r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", image,
                        "-o", out], capture_output=True, text=True, timeout=300)
    try:
        return json.load(open(out))["choices"][0]["message"]["content"]
    except Exception:
        return "ERREUR: " + ((r.stderr or r.stdout or "aucune sortie")[:300])


CAPTURE = {
    "home_d": "home-d.png", "home_m": "home-m.png",
    "platform_d": "platform-d.png", "pqc_d": "pqc-d.png",
    "products_d": "products-d.png", "solutions_d": "solutions-d.png",
    "contact_d": "contact-d.png", "pqc_scan_d": "pqc-scan-d.png",
}

for tag, prompt in Q.items():
    outj = "%s/%s.json" % (OUT, tag)
    if os.path.exists(outj) and os.path.getsize(outj) > 200:
        txt = json.load(open(outj))["choices"][0]["message"]["content"]
    else:
        txt = vli(prompt, "%s/%s" % (SHOTS, CAPTURE[tag]), outj)
    open("%s/%s.md" % (OUT, tag), "w").write(txt)
    print("== %s: %.200s" % (tag, txt.replace("\n", " ")))
