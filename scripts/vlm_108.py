#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — boucle VLM de COHÉRENCE VISUELLE (grille inter-pages).

Usage : python3 scripts/vlm_108.py en   → capture_*.png du groupe EN desktop
        python3 scripts/vlm_108.py fr   → FR + mobile + dark

Grille orientée expérience réelle : cohérence inter-pages (header, footer,
boutons, typo, tokens), anomalies concrètes localisées, Rien de cosmétique
gratuit. Sorties : qa/chantier108/vlm/<capture>.vlm.json + synthèse.
"""
import json
import os
import subprocess
import sys

GRP = sys.argv[1] if len(sys.argv) > 1 else "en"
SHOTS = "/home/z/my-project/harch-security/qa/chantier108/captures"
OUT = "/home/z/my-project/harch-security/qa/chantier108/vlm"
os.makedirs(OUT, exist_ok=True)

if GRP == "en":
    NAMES = ["en-home", "en-home-mid", "en-products", "en-products-mid", "en-product-xdr",
             "en-product-xdr-mid", "en-solutions", "en-services", "en-services-mid",
             "en-industries", "en-blog", "en-blog-article", "en-blog-article-mid",
             "en-glossary", "en-resources", "en-platform", "en-platform-mid", "en-method",
             "en-method-mid", "en-proof", "en-pricing", "en-pricing-mid", "en-contact",
             "en-about", "en-careers", "en-newsroom", "en-compliance",
             "en-crypto-intelligence", "en-pqc", "en-pqc-roadmap", "en-pqc-scan",
             "en-pqc-assessment", "en-get-started", "en-partners", "en-support",
             "en-privacy", "en-terms"]
else:
    NAMES = ["fr-home", "fr-products", "fr-blog-article", "fr-contact", "fr-services",
             "m-products", "m-blog-article", "m-contact", "m-platform", "m-glossary",
             "m-pricing", "en-home-dark", "en-products-dark", "en-pricing-dark",
             "en-contact-dark"]

DESIGN = """Tu es auditeur UX/UI senior d'un site bilingue de cybersécurité (Harch Security).
Toutes les pages partagent le MÊME système : header verre (logo, Get started, tuiles loupe|menu),
footer (colonnes + pilules LINKEDIN/X/GITHUB + signature), boutons rectangulaires, typo
display/sans/mono, fond papier crème, encre presque noire, accent vert acide réservé au CTA.
Capture : « {name} » ({hint}).
Réponds en français, STRICTEMENT et FACTUELLEMENT :
1. CHROME : le header et le footer sont-ils IDENTIQUES en structure aux autres pages du site ?
   (écart de structure = défaut)
2. GRAMMAIRE : boutons, chips, titres, hairlines, cartes — même langage visuel que le reste du site ?
3. PAGE : anomalies CONCRÈTES localisées (section exacte) : chevauchement, texte tronqué, colonne
   vide, carte cassée, alignement rompu, élément orphelin/non stylé (liens bruts, bloc gris),
   contraste illisible. S'il n'y en a AUCUNE écris « AUCUN ».
4. MOBILE (si capture 390px) : lisibilité sans zoom, rien de rogné.
5. NOTE /10 de conformité au système commun — pas de note d'originalité.
Sois exigeant mais ne signale pas de cosmétique gratuit : ne signale que ce qui dégrade VRAIMENT
la lecture ou l'usage."""

HINTS = {
    "en-home": "home — hero vidéo + carrousel + index /0.x", "en-home-mid": "home — milieu : vision/révélation, salle des instruments",
    "en-products": "hub produits — explore par domaine + A–Z", "en-products-mid": "hub produits — milieu",
    "en-product-xdr": "page produit XDR — table v26", "en-product-xdr-mid": "page produit XDR — milieu",
    "en-solutions": "hub solutions + assistant 2 questions", "en-services": "hub services + arc jr",
    "en-services-mid": "hub services — milieu", "en-industries": "industries — onglets",
    "en-blog": "index blog — recherche + catégories", "en-blog-article": "article blog — héro papier",
    "en-blog-article-mid": "article blog — corps de texte", "en-glossary": "glossaire A–Z — recherche + lettres",
    "en-resources": "hub ressources", "en-platform": "plateforme — modules m1/m2", "en-platform-mid": "plateforme — milieu",
    "en-method": "méthode — la chaîne", "en-method-mid": "méthode — milieu", "en-proof": "preuve — registre sha256",
    "en-pricing": "tarifs publiés + estimateur", "en-pricing-mid": "tarifs — milieu",
    "en-contact": "contact — formulaire multi-étapes", "en-about": "à propos", "en-careers": "recrutement",
    "en-newsroom": "salle de presse", "en-compliance": "conformité", "en-crypto-intelligence": "intelligence cryptographique",
    "en-pqc": "hub PQC", "en-pqc-roadmap": "PQC — feuille de route chronologique",
    "en-pqc-scan": "scan TLS gratuit", "en-pqc-assessment": "évaluation PQC", "en-get-started": "démarrage — assistant",
    "en-partners": "partenaires", "en-support": "support", "en-privacy": "légale — confidentialité",
    "en-terms": "légale — conditions",
    "fr-home": "home FR", "fr-products": "hub produits FR", "fr-blog-article": "article FR",
    "fr-contact": "contact FR", "fr-services": "services FR",
    "m-products": "MOBILE 390 — hub produits", "m-blog-article": "MOBILE 390 — article",
    "m-contact": "MOBILE 390 — formulaire", "m-platform": "MOBILE 390 — plateforme",
    "m-glossary": "MOBILE 390 — glossaire", "m-pricing": "MOBILE 390 — tarifs",
    "en-home-dark": "home THÈME SOMBRE", "en-products-dark": "produits THÈME SOMBRE",
    "en-pricing-dark": "tarifs THÈME SOMBRE", "en-contact-dark": "contact THÈME SOMBRE",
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
    for name in NAMES:
        img = "%s/%s.png" % (SHOTS, name)
        if not os.path.isfile(img):
            synth[name] = "CAPTURE MANQUANTE"
            continue
        prompt = DESIGN.format(name=name, hint=HINTS.get(name, "page du site"))
        out = "%s/%s.vlm.json" % (OUT, name)
        c = vli(prompt, img, out)
        synth[name] = c
        print("=" * 24, name)
        print(c[:600])
    with open("%s/vlm_synthese_%s.json" % (OUT, GRP), "w", encoding="utf-8") as f:
        json.dump(synth, f, indent=1, ensure_ascii=False)
    print("\nSYNTHÈSE →", OUT + "/vlm_synthese_%s.json" % GRP)


if __name__ == "__main__":
    main()
