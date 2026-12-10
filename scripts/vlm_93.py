#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 93 — boucle VLM : grille design sur chaque capture des zones c93
+ lecture à froid de la home. Sorties : /tmp/vlm93/*.json + synthèse
qa/chantier93/vlm_synthese.json."""
import json
import os
import subprocess
import time

SHOTS = "/home/z/my-project/qa/chantier93/captures"
OUT = "/tmp/vlm93"
FINAL = "/home/z/my-project/qa/chantier93"
os.makedirs(OUT, exist_ok=True)

DESIGN = """Tu es auditeur UX/UI senior pour une société de cybersécurité post-quantique (Harch Security, site bilingue EN/FR, thème sombre). Analyse cette capture « %s » (viewport %s) selon EXACTEMENT cette grille, en français, concise et factuelle :
1. PREMIÈRE IMPRESSION (2 phrases max).
2. HIÉRARCHIE : le regard est-il guidé ?
3. DENSITÉ/ESPACE : sections trop vides ou trop chargées ?
4. TYPOGRAPHIE : lisibilité, cohérence.
5. COULEUR/AMBIANCE : zones ternes, accents bien placés ?
6. COMPOSITION : alignements, rythme, éléments flottants ou cassés.
7. CTA : visibilité, concurrence.
8. DÉFAUTS PRÉCIS : liste les anomalies concrètes localisées (section exacte) — s'il n'y en a AUCUNE écris « AUCUN ».
9. NOTE /10 + le PLUS gros levier."""

COLD = """Tu es un lecteur FROID : tu ne connais rien de cette entreprise, tu ne peux lire QUE cette capture d'un site web.
Réponds en français, STRICTEMENT en JSON :
{"vend": "ce que cette entreprise vend, en une phrase",
 "premier_pas": "comment un visiteur commence (premier pas actionnable précis)",
 "confiance": "un signe de crédibilité concret visible sur la page",
 "bloquant": "ce qui manque ou bloque la conversion, ou 'aucun'"}
Sois exigeant et factuel. Ne devine pas."""

SHOTS_LIST = [
    ("en-home", "1440x1000"), ("fr-home", "1440x1000"),
    ("en-home-rotor2", "1440x1000"), ("en-signal", "1440x1000"),
    ("en-signal-pqc", "1440x1000"), ("en-vision-emph", "1440x1000"),
    ("en-left-to-secure", "1440x1000"), ("en-record-cards", "1440x1000"),
    ("en-chain-news", "1440x1000"),
    ("en-home-m", "390x844"), ("en-signal-m", "390x844"),
    ("en-record-m", "390x844"), ("en-more-m", "390x844"),
    ("en-chain-m", "390x844"),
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
    notes = {}
    for name, vp in SHOTS_LIST:
        img = "%s/%s.png" % (SHOTS, name)
        if not os.path.isfile(img):
            continue
        prompt = DESIGN % (name, vp)
        out = "%s/%s.design.json" % (OUT, name)
        c = vli(prompt, img, out)
        notes[name] = c
        # score extraction
        import re
        m = re.search(r"(\d+[.,]?\d*)\s*/\s*10", c)
        score = float(m.group(1).replace(",", ".")) if m else None
        has_def = "AUCUN" not in c.upper() and "aucun" not in c
        print("%-20s score=%s défauts-déclarés=%s" % (name, score, has_def))
    # cold read on the home
    img = "%s/en-home.png" % SHOTS
    c = vli(COLD, img, "%s/en-home.cold.json" % OUT)
    notes["cold-en-home"] = c
    imgfr = "%s/fr-home.png" % SHOTS
    cfr = vli(COLD, imgfr, "%s/fr-home.cold.json" % OUT)
    notes["cold-fr-home"] = cfr
    with open("%s/vlm_synthese.json" % FINAL, "w") as f:
        json.dump({"ts": "2026-12-10", "design": notes}, f, ensure_ascii=False, indent=1)
    print("SYNTHÈSE → %s/vlm_synthese.json" % FINAL)


if __name__ == "__main__":
    main()
