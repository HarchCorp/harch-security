#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vlm_90.py — Chantier 90, WALL 4 : analyses VLM des captures Palantir.
Usage: vlm_90.py <start> <end>  (tranche de la liste SHOTS)
Cache: saute les analyses déjà faites. Sortie JSON par capture dans research/palantir/vlm/."""
import json
import os
import subprocess
import sys

R = "/home/z/my-project/repos/harch-security/research/palantir"
OUT = R + "/vlm"
os.makedirs(OUT, exist_ok=True)

SHOTS = [
    ("home", "desktop/home-d.png", "Capture du viewport (1440x1000) de l'accueil palantir.com : header minimal (logo + Get Started + Show Search + Show Navigation), hero avec vidéo de fond, section Featured News avec carrousel à onglets."),
    ("sovereign", "desktop/sovereign-d.png", "Capture de la page campagne /protect-your-sovereignty (entrée top-level Sovereign AI du menu)."),
    ("platforms-hub", "desktop/platforms-hub-d.png", "Capture du hub /platforms présentant les 5 plateformes (AIP, Foundry, Gotham, Ontology, Apollo)."),
    ("aip", "desktop/aip-d.png", "Capture de la page produit de la plateforme AIP (Artificial Intelligence Platform)."),
    ("foundry", "desktop/foundry-d.png", "Capture de la page produit de la plateforme Foundry (système d'exploitation des données)."),
    ("apollo", "desktop/apollo-d.png", "Capture de la page produit de la plateforme Apollo (déploiement continu)."),
    ("offerings-hub", "desktop/offerings-hub-d.png", "Capture de l'index /offerings : liste des offres par industrie (defense, financial services, energy...)."),
    ("offerings-defense", "desktop/offerings-defense-d.png", "Capture d'une page industrie /offerings/defense."),
    ("impact-hub", "desktop/impact-hub-d.png", "Capture de l'index /impact des études de cas clients."),
    ("impact-airbus", "desktop/impact-airbus-d.png", "Capture d'une étude de cas client /impact/airbus."),
    ("blog", "desktop/blog-d.png", "Capture du hub /blog (articles éditoriaux)."),
    ("newsroom", "desktop/newsroom-d.png", "Capture du /newsroom (communiqués de presse, mentions média)."),
    ("careers", "desktop/careers-d.png", "Capture de la page /careers (recrutement)."),
    ("about", "desktop/about-d.png", "Capture de la page /about (mission, leadership, principes)."),
    ("contact", "desktop/contact-d.png", "Capture de la page /contact (conversion, formulaire)."),
    ("docs", "desktop/docs-d.png", "Capture de l'accueil de la documentation développeur /docs : sidebar de navigation, recherche, switcher de langue et de thème, sections capabilities."),
    ("docs-architecture", "interactions/docs-architecture-d.png", "Capture d'une page intérieure de la documentation (Architecture center) : sidebar gauche + contenu + table des matières droite."),
    ("letter", "desktop/letter-d.png", "Capture de la lettre aux actionnaires /q3-2026-letter (contenu éditorial long format)."),
    ("privacy-security", "desktop/privacy-security-d.png", "Capture de la page trust /privacy-and-security (politique, confiance)."),
    ("explained", "desktop/palantir-explained-d.png", "Capture de /palantir-explained (page pédagogique d'explication)."),
    ("usecase-aip", "desktop/usecase-aip-d.png", "Capture d'une page use-case /aip-for-asset-maintenance-scheduling."),
    ("home-m", "mobile/home-m.png", "Capture MOBILE 390x844 de l'accueil palantir.com."),
    ("nav-open", "interactions/home-nav-open-d.png", "Capture desktop de la navigation globale OUVERTE : menu principal à gauche (Sovereign AI, Offerings, Impact Studies, Documentation, Careers, Newsroom, Palantir Explained), contenu en vedette, quick links."),
    ("nav-open-m", "interactions/home-nav-open-m.png", "Capture MOBILE 390x844 de la navigation mobile OUVERTE."),
]

COMMON = (" Tu es chercheur UX senior en reconnaissance concurrentielle de design. "
          "Analyse UNIQUEMENT ce qui est visible. Réponds STRICTEMENT en JSON avec ces clés : "
          "{'famille':'type de page','composition':'agencement général (grille, colonnes, asymétrie, densité)',"
          "'sections':[{'titre':'','role':'','contenu':''}],"
          "'couleurs':{'palette_observable':['#hex estimé'],'fond':'','accent':'','remarque':''},"
          "'typographie':{'style':'','hierarchie':'','remarque':''},"
          "'media':{'types':'','traitement':''},"
          "'interactif':{'elements':'','etats':''},"
          "'distinctifs':['traits de design notables'],'adaptation_harch':'ce qui est transposable à un site technique B2B de cybersécurité post-quantique'} "
          "sans texte hors JSON. Les couleurs en hex sont des ESTIMATIONS visuelles, marque-les comme telles.")


def run(tag, path, desc):
    outj = "%s/%s.json" % (OUT, tag)
    if os.path.exists(outj) and os.path.getsize(outj) > 200:
        return "CACHED"
    prompt = desc + COMMON
    try:
        r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i",
                            "%s/screenshots/%s" % (R, path), "-o", outj],
                           capture_output=True, text=True, timeout=280)
    except subprocess.TimeoutExpired:
        return "TIMEOUT"
    try:
        return json.load(open(outj))["choices"][0]["message"]["content"][:120]
    except Exception:
        return "ERR: " + ((r.stderr or r.stdout or "?")[:150])


a, b = int(sys.argv[1]), int(sys.argv[2])
for i in range(a, min(b, len(SHOTS))):
    tag, path, desc = SHOTS[i]
    res = run(tag, path, desc)
    print("%02d %-18s %s" % (i, tag, res.replace("\n", " ")))
