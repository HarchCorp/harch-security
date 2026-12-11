#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — boucle VLM de la passe perfection : grille design sur chaque
capture (desktop, mobile, états interactifs) + lecture à froid pages argent.
Sorties : /tmp/vlm92/*.json + synthèse qa/chantier92/vlm_synthese.json."""
import json
import os
import subprocess
import time

SHOTS = "/home/z/my-project/qa/chantier92/captures"
OUT = "/tmp/vlm92"
FINAL = "/home/z/my-project/qa/chantier92"
os.makedirs(OUT, exist_ok=True)

DESIGN = """Tu es auditeur UX/UI senior pour une société de cybersécurité post-quantique (Harch Security, site bilingue EN/FR, thème %s). Analyse cette capture « %s » (viewport %s) selon EXACTEMENT cette grille, en français, concise et factuelle :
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


def theme_of(name):
    return "sombre (mobile)" if name.endswith("-m") else "sombre"


def viewport_of(name):
    return "390×844 mobile" if name.endswith("-m") else "1440×1000 desktop"


def main():
    shots = sorted(f[:-4] for f in os.listdir(SHOTS)
                   if f.endswith(".png"))
    synthese = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "design": {}, "froide": {}}
    print("== GRILLE DESIGN : %d captures ==" % len(shots))
    for name in shots:
        prompt = DESIGN % (theme_of(name), name, viewport_of(name))
        txt = vli(prompt, "%s/%s.png" % (SHOTS, name), "%s/design-%s.json" % (OUT, name))
        synthese["design"][name] = txt
        print("  %-28s %d car." % (name, len(txt)))
    print("== LECTURE À FROIDE (pages argent) ==")
    for name in ["en-home", "en-pqc-assessment", "en-pqc-scan", "fr-home"]:
        txt = vli(COLD, "%s/%s.png" % (SHOTS, name), "%s/froide-%s.json" % (OUT, name))
        synthese["froide"][name] = txt
        print("  %-28s %d car." % (name, len(txt)))
    with open("%s/vlm_synthese.json" % FINAL, "w") as f:
        json.dump(synthese, f, indent=1, ensure_ascii=False)
    print("SYNTHÈSE ÉCRITE : %s/vlm_synthese.json" % FINAL)


if __name__ == "__main__":
    main()
