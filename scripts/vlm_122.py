#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — boucle VLM : LA MÉMOIRE DU PARC.

Capture auditées (scripts/capture_122.py) — coffre peuplé de MESURES
RÉELLES (5 hôtes scannés en direct), fixtures antérieures documentées pour
que la ronde écrive le journal (renouvellement, hybride PQ gagné).

Verdicts classés comme au 115/116/117/121 :
  BLOQUANT  = empêche la compréhension ou la conversion,
  A_CORRIGER = défaut visible non bloquant,
  ACCEPTABLE = rendu propre.

Usage : python3 scripts/vlm_122.py   (les captures doivent exister)
"""
import json
import os
import re
import subprocess

SHOTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "qa", "chantier122", "captures")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "qa", "chantier122", "vlm")
os.makedirs(OUT, exist_ok=True)

BASE_Q = """
Réponds en français, STRICTEMENT et FACTUELLEMENT (tu ne notes QUE ce qui est
visible dans la capture), en 5 points numérotés :
1. PREMIER ÉCRAN : décris en une phrase ce que montre cette capture
   (structure, message principal, appel à l'action).
2. TABLEAU/DONNÉES : les chiffres affichés sont-ils lisibles, alignés, dans
   des cellules propres ? Aucune colonne vide, aucune ligne cassée ?
3. INTERACTIONS VISIBLES : liste les éléments interactifs visibles
   (boutons, liens, puces, champs, tiroirs).
4. INTÉGRITÉ : anomalies concrètes LOCALISÉES (chevauchement, texte tronqué,
   colonne cassée, élément vide, glyphe orphelin, contraste illisible,
   alignement bancal, texte coupé au bord du viewport). Sinon « AUCUNE ».
   Pour CHAQUE anomalie, donne une sévérité : BLOQUANT (empêche la lecture
   ou l'action), A_CORRIGER (défaut visible non bloquant) ou ACCEPTABLE.
5. VERDICT : termine EXACTEMENT par une ligne « VERDICT: PASS » si aucune
   anomalie BLOQUANTE ou A_CORRIGER, sinon « VERDICT: FAIL » suivi du compte.
"""

CHROME_NOTE = """
CONTEXTE CHROME (standard mesuré du site — ne le note comme anomalie QUE
s'il est cassé visuellement) : la barre d'action fixe en bas (FREE TLS
SCAN / GET STARTED) recouvre volontairement le bas du viewport ; le bouton
« FR » de l'en-tête est le sélecteur de langue ; la page est un ÉCRAN
D'APPLICATION (noindex) : ses données viennent du coffre local du
navigateur, les valeurs vides « — » y sont honnêtes tant que la colonne
est rendue proprement."""

ESTATE_NOTE = """
ÉLÉMENTS ATTENDUS : un bandeau « SINCE YOUR LAST VISIT » — il n'affiche QUE
les cellules qui ont un fait à signaler (une seule cellule quand un seul fait
est vrai, ou la phrase « Nothing changed » si rien n'a bougé) ; un bandeau de
synthèse (HOSTS IN YOUR ESTATE / SOONEST EXPIRY / QV / PQ HYBRID), un panneau
« THE ROUNDS » (statut de re-scan + note de phase 2 + bouton « Scan the
whole estate now »), un tableau d'hôtes (hôte, expiration avec compte à
rebours en jours, verdict, TLS, échange de clés, actions), des filtres par
étiquette (chips), un panneau « ESTATE SCORE » avec la tendance deux
courbes (ambre = vulnérables au quantique, vert = hybride PQ) et sa
légende, un « JOURNAL » d'événements horodatés (renouvellements de
certificats, hybride PQ gagné, ajouts d'hôtes — tons vert/ambre/rouge),
et des exports (CALENDAR .ICS / CSV / ESTATE FILE / ESTATE REPORT HTML).
Les valeurs chiffrées proviennent de mesures TLS réelles effectuées en
direct ; elles peuvent différer d'une capture à l'autre — c'est normal."""

PROMPTS = {
    "en-estate-fold-d": """Capture DESKTOP 1440px (premier viewport) du tableau de bord du
Compte Recensement (Census) de Harch Security — l'écran où un opérateur
retrouve SON parc cryptographique. Vérifie la hiérarchie visuelle : le
bandeau « since your last visit » et le bandeau de synthèse doivent être
lisibles au premier coup d'œil.""" + ESTATE_NOTE + CHROME_NOTE + BASE_Q,

    "en-estate-full-d": """Capture DESKTOP 1440px PLEINE PAGE du tableau de bord du Compte
Recensement : bandeau du matin, bandeau de synthèse, ronde, ajout d'hôtes,
suggestions crt.sh, tableau complet des 5 hôtes mesurés (avec étiquettes
« client A » et « edge network »), score de parc + tendance deux courbes,
journal des changements, exports, mur/FAQ. Vérifie CHAQUE section —
notamment le journal (les événements doivent être des phrases lisibles,
datées, avec le nom d'hôte) et la tendance (deux lignes + légende)."""
    + ESTATE_NOTE + CHROME_NOTE + BASE_Q,

    "en-estate-drawer-d": """Capture DESKTOP 1440px : le tableau de bord avec le TIROIR
D'HISTORIQUE d'un hôte (github.com) ouvert sous sa ligne — 2 mesures
horodatées avec l'écart de jours (+/-), un champ d'étiquette avec son
bouton « Save tag ». Vérifie la lisibilité du tiroir et son alignement
avec la ligne du tableau.""" + CHROME_NOTE + BASE_Q,

    "en-estate-wall-d": """Capture DESKTOP 1440px : LE MUR du 6e hôte dans le Compte
Recensement — un panneau intitulé autour de l'ouverture d'un bloc
(25 hôtes, 9 €/mois), un CTA vers les prix, et le formulaire « Request
block activation » (e-mail pour la facture + note facultative + bouton
d'envoi, avec la mention qu'aucun formulaire de paiement n'existe : le
fondateur facture par e-mail). Vérifie que le mur est compréhensible au
premier regard.""" + CHROME_NOTE + BASE_Q,

    "en-digest-d": """Capture PLEINE PAGE du RAPPORT DE PARC HTML autonome exporté
par le Compte Recensement (document standalone destiné à la hiérarchie ou
à l'auditeur) : marque, titre « State of the estate », date générée +
opérateur, 5 cellules de chiffres (hôtes, mesurés, vulnérables au
quantique, hybride PQ, expiration la plus proche), la tendance deux
courbes avec légende, le journal des derniers changements, le tableau
des mesures, et un pied de page méthodologique. Vérifie que ce document
a une tête de rapport présentable.""" + BASE_Q,

    "fr-estate-full-d": """Capture DESKTOP 1440px PLEINE PAGE de la même mémoire du parc,
en FRANÇAIS : bandeau « depuis votre dernière visite », « la ronde »,
tableau, journal (« certificat renouvelé », « hybride post-quantique »),
tendance deux courbes avec légende française, exports. Vérifie
spécifiquement que le français est partout correct et cohérent (pas
d'anglais mélangé, pas de faute de grammaire visible dans les libellés)."""
    + ESTATE_NOTE + CHROME_NOTE + BASE_Q,

    "en-account-cont-d": """Capture DESKTOP 1440px de la page /account avec un coffre
existant : le formulaire de création est remplacé par un panneau « A vault
exists on this browser — Continue as operator@harch-demo.example » avec un
bouton « Open my estate » et un lien texte « Erase this vault ». Vérifie la
clarté du panneau de reprise. NOTE MESURÉE : le contraste des textes de cette
page a été auditité au DOM (corps 15.1:1, petite note 4.6:1 — WCAG AA
atteint) — ne signale le contraste QUE si un texte est réellement invisible,
et ne compte pas la coupe basse du viewport comme troncature (bord de
capture).""" + CHROME_NOTE + BASE_Q,

    "en-estate-full-m": """Capture MOBILE 390px PLEINE PAGE du tableau de bord du Compte
Recensement. Vérifie la lisibilité sans zoom : cellules du bandeau, tableau
(le conteneur peut défiler horizontalement — prévu), journal, tendance,
exports ; aucun débordement latéral de la page.""" + ESTATE_NOTE
    + CHROME_NOTE + BASE_Q,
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
        m = re.search(r"VERDICT\S*:\s*(.+)", synth[name])
        if m:
            verdict = m.group(1).strip()
        print("=== %s → %s" % (name, verdict))
        with open(os.path.join(OUT, "SYNTHESE.json"), "w", encoding="utf-8") as f:
            json.dump(synth, f, ensure_ascii=False, indent=1)

    bad = [k for k, v in synth.items()
           if isinstance(v, str) and (not re.search(r"VERDICT\S*:\s*PASS", v))]
    print("\n=== %d/%d captures à revoir : %s" % (len(bad), len(synth), ", ".join(bad) or "aucune"))


if __name__ == "__main__":
    main()
