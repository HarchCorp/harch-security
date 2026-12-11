#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 107 — boucle VLM finale (protocole 105/106) : grille stricte sur
les 12 captures post-build-définitif, avec instructions spéciales par zone
axées sur les NOUVEAUTÉS 107 (header verre, flèches carrousel, plein-cadre,
révélation ligne par ligne, index /0.x, scène iso, pilules footer). Sorties :
qa/chantier107/vlm/."""
import json
import os
import subprocess

SHOTS = "/home/z/my-project/harch-security/qa/chantier107/captures"
OUT = "/home/z/my-project/harch-security/qa/chantier107/vlm"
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

SIGNAL_SPECIAL = """
ATTENTION PARTICULIÈRE : cette zone montre le carrousel « The signal » après le pass Palantir-107 : vérifie (a) les deux boutons-flèches rectangulaires translucides ‹ › de chaque côté, (b) la première slide plein-cadre avec sa carte-titre ancrée en haut-gauche (eyebrow gris pâle + titre sentence-case + ↗), (c) la frange de la slide suivante visible au bord droit, (d) les slides non-actives estompées, (e) l'alignement des étiquettes-filtres et le bouton rectangulaire outline VOIR LE REGISTRE."""

TOP_SPECIAL = """
ATTENTION PARTICULIÈRE : cette zone montre le haut de la home après le pass Palantir-107 : vérifie (a) le header « verre » translucide (flou léger, contenu visible dessous) avec les deux tuiles carrées collées loupe|menu et le bouton GET STARTED, (b) le H1 géant maintenant en sentence-case graisse plus fine ( registre « Post-quantum security, engineered ») toujours lisible sur la vidéo d'ambiance, (c) le bandeau advisory dismissible, (d) le rotor de mot central."""

VISION_SPECIAL = """
ATTENTION PARTICULIÈRE : cette zone montre la déclaration typographique après le pass 107 : vérifie (a) l'échelle « hero » (~plein écran) du texte, (b) la révélation ligne par ligne — certaines lignes en gris pâle, la ligne courante à l'encre pleine, (c) le mot en emphase pâle conservé, (d) la respiration verticale."""

SOFTWARE_SPECIAL = """
ATTENTION PARTICULIÈRE : cette zone montre la nouvelle section « Our software » : vérifie (a) l'index monumental /0.1 … /0.7 en gris pâle devant les noms de familles géants, (b) la tagline une ligne sous chaque nom, (c) les hairlines pleine largeur entre les rangées, (d) l'alignement gauche strict de l'ensemble."""

ISO_SPECIAL = """
ATTENTION PARTICULIÈRE : cette zone montre la salle des instruments avec la nouvelle scène isométrique SVG : vérifie (a) la lisibilité des étiquettes en perspective, (b) la pyramide de couches et le champ de cubes, (c) les pilules-connecteurs et anneaux d'accent, (d) aucun chevauchement qui casse la lecture."""

MORE_SPECIAL = """
ATTENTION PARTICULIÈRE : cette zone montre le split « There is so much left to secure » après le pass 107 : vérifie (a) la grille quasi 50/50 photo/carte, (b) la carte blanche pleine hauteur au contenu centré, (c) la bande de fond gris clair autour de la carte, (d) le bouton LEARN MORE."""

FOOTER_SPECIAL = """
ATTENTION PARTICULIÈRE : cette zone montre le footer après le pass 107 : vérifie (a) les pilules sociales « stadium » entièrement arrondies empilées (LINKEDIN / X / GITHUB) avec icône + libellé uppercase, (b) l'alignement des colonnes de liens sur la grille, (c) la signature sha256 et la rangée légale, (d) l'écart credits/liens légaux."""

MOBILE_SPECIAL = """
MOBILE 390px — vérifie : texte lisible sans zoom, flèches du carrousel bien cachées (navigation par swipe/chips), l'index /0.x lisible, rien de rogné horizontalement."""

DARK_SPECIAL = "\nThème SOMBRE — vérifie aussi : contraste des nouvelles sections (header verre, pilules, index /0.x) et cohérence avec le thème papier."

SPECIAL = {
    "en-home-top": TOP_SPECIAL,
    "en-home-signal": SIGNAL_SPECIAL,
    "en-home-vision": VISION_SPECIAL,
    "en-home-software": SOFTWARE_SPECIAL,
    "en-home-instruments": ISO_SPECIAL,
    "en-home-more": MORE_SPECIAL,
    "en-home-footer": FOOTER_SPECIAL,
    "en-home-m": MOBILE_SPECIAL,
    "fr-home-top": TOP_SPECIAL,
    "fr-home-signal": SIGNAL_SPECIAL,
    "en-home-top-dark": TOP_SPECIAL + DARK_SPECIAL,
    "en-home-signal-dark": SIGNAL_SPECIAL + DARK_SPECIAL,
}

SHOTS_LIST = list(SPECIAL.keys())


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
        print(c[:700])
    with open("%s/vlm_synthese.json" % OUT, "w") as f:
        json.dump(synthese, f, indent=1, ensure_ascii=False)
    print("\nSYNTHÈSE ÉCRITE :", OUT + "/vlm_synthese.json")


if __name__ == "__main__":
    main()
