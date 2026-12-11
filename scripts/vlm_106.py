#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 106 — boucle VLM du fondateur : « screenshot and vlm analyse the
website it needs to be perfect 100 % ». Même protocole que le chantier 105 :
grille stricte sur chaque capture, allégations ensuite tranchées par mesure
DOM (ne pas corriger ce que la mesure réfute). Sorties : qa/chantier106/vlm/.
"""
import json
import os
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier106/captures"
OUT = "/home/z/my-project/harch-security/qa/chantier106/vlm"
os.makedirs(OUT, exist_ok=True)

DESIGN = """Tu es auditeur UX/UI senior pour une société de cybersécurité post-quantique (Harch Security, site bilingue EN/FR, référent visuel : densité et discipline de Palantir). Analyse cette capture « {name} » selon EXACTEMENT cette grille, en français, concise et factuelle :
1. PREMIÈRE IMPRESSION (2 phrases max).
2. HIÉRARCHIE : le regard est-il guidé ?
3. DENSITÉ/ESPACE : sections trop vides ou trop chargées ?
4. TYPOGRAPHIE : lisibilité, cohérence.
5. COULEUR/AMBIANCE : zones ternes, accents bien placés ?
6. COMPOSITION : alignements, rythme, éléments flottants ou cassés.
7. CTA : visibilité, concurrence.
8. DÉFAUTS PRÉCIS : liste les anomalies concrètes localisées (section exacte) — s'il n'y en a AUCUNE écris « AUCUN ».
9. NOTE /10 + le PLUS gros levier d'amélioration.
Sois exigeant : la barre est « parfait 100 pour cent »."""

FOOTER_SPECIAL = "\nATTENTION PARTICULIÈRE : cette zone montre le bas de page — vérifie l'alignement de la signature/carbone sur la grille, les écarts entre credits et liens légaux, et la rangée de tuiles du footer."

VIDEO_SPECIAL = "\nATTENTION PARTICULIÈRE : ce hero doit contenir une vidéo d'ambiance RÉELLE (footage documentée — dunes/tempête de sable) en arrière-plan derrière un scrim : décris ce que tu vois réellement en fond (vidéo animée figée en image, poster statique, ou rien), et la lisibilité du texte par-dessus."

SPECIAL = {
    "en-home-bottom": FOOTER_SPECIAL,
    "en-home-top": VIDEO_SPECIAL,
    "fr-home-top": VIDEO_SPECIAL,
    "en-products": VIDEO_SPECIAL,
    "en-solutions": VIDEO_SPECIAL,
    "en-services": VIDEO_SPECIAL,
    "en-home-top-dark": VIDEO_SPECIAL + "\nThème SOMBRE — vérifie aussi contraste et cohérence avec le thème papier.",
    "en-home-m": "\nMOBILE 390px — vérifie : texte lisible sans zoom, cta atteignables, rien de rogné.",
    "en-products-m": "\nMOBILE 390px — vérifie : hero lisible, rien de rogné.",
    "fr-home-m": "\nMOBILE 390px — vérifie : rien de rogné, lisibilité.",
}

SHOTS_LIST = [
    "en-home-top", "en-home-mid", "en-home-bottom", "en-home-full",
    "en-products", "en-solutions", "en-services",
    "en-pqc-scan", "en-contact",
    "fr-home-top",
    "en-home-top-dark", "en-contact-dark",
    "en-home-m", "en-products-m", "fr-home-m",
]


def vli(prompt, image, out):
    if os.path.exists(out) and os.path.getsize(out) > 200:
        try:
            return json.load(open(out))["choices"][0]["message"]["content"]
        except Exception:
            pass
    r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", image,
                       "-o", out], capture_output=True, text=True, timeout=300)
    try:
        return json.load(open(out))["choices"][0]["message"]["content"]
    except Exception:
        return "ERREUR: " + ((r.stderr or r.stdout or "aucune sortie")[:180])


def main():
    synthese = {}
    for name in SHOTS_LIST:
        img = "%s/%s.png" % (SHOTS, name)
        if not os.path.isfile(img):
            synthese[name] = "CAPTURE MANQUANTE"
            continue
        prompt = DESIGN.format(name=name) + SPECIAL.get(name, "")
        out = "%s/%s.vlm.json" % (OUT, name)
        c = vli(prompt, img, out)
        synthese[name] = c
        print("=" * 30, name)
        print(c[:600])
    with open("%s/vlm_synthese.json" % OUT, "w") as f:
        json.dump(synthese, f, indent=1, ensure_ascii=False)
    print("\nSYNTHÈSE ÉCRITE :", OUT + "/vlm_synthese.json")


if __name__ == "__main__":
    main()
