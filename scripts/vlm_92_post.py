#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — re-passe VLM ciblée sur les zones corrigées (pass 2)."""
import json
import os
import subprocess
import time

OUT = "/tmp/vlm92b"
SHOTS = "/home/z/my-project/qa/chantier92/captures"
os.makedirs(OUT, exist_ok=True)

P = """Tu es auditeur UX/UI senior. Voici une capture « post-correctif » du site Harch Security (cybersécurité post-quantique, thème sombre, %s). Réponds en français, STRICTEMENT en JSON :
{"verdict": "en 2 phrases, ce que tu vois dans la zone %s",
 "defauts": ["chaque anomalie concrète localisée, ou liste vide si aucune"],
 "note": X}
Sois exigeant et factuel — note sur 10 la qualité de la zone concernée."""

ZONES = [
    ("post-en-home", "EN home hero",
     "le bouton de thème dans le header (icône soleil) et le terminal à droite (pied : replay + note + bouton vert)"),
    ("post-fr-home", "FR home hero",
     "le bouton de thème dans le header (icône soleil)"),
    ("post-en-products-chain", "EN products, bande chaîne",
     "le diagramme horizontal 5 boîtes (Discovery, CBOM, Assessment, Migration, Orchestration) reliées par des flèches"),
    ("post-fr-pqc-assessment", "FR assessment, hero",
     "l'alignement des liens d'ancre (VOIR LES TROIS NIVEAUX) sous les boutons CTA à gauche"),
    ("post-en-method", "EN method, header",
     "le bouton de thème (icône soleil) et l'ensemble du header"),
    ("post-fr-products-chain-m", "FR products mobile, chaîne",
     "la liste verticale 01–05 (Découverte, CBOM, Évaluation, Migration, Orchestration)"),
    ("post-en-products-chain-m", "EN products mobile, chain",
     "the vertical 01–05 list (Discovery, CBOM, Assessment, Migration, Orchestration)"),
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
        time.sleep(15)
        r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", image,
                           "-o", out], capture_output=True, text=True, timeout=300)
        try:
            return json.load(open(out))["choices"][0]["message"]["content"]
        except Exception:
            return "ERREUR: " + ((r.stderr or r.stdout or "?")[:150])


res = {}
for name, title, zone in ZONES:
    prompt = P % ("sombre (mobile)" if "-m" in name else "sombre", zone)
    txt = vli(prompt, "%s/%s.png" % (SHOTS, name), "%s/%s.json" % (OUT, name))
    res[name] = txt
    print("== %s ==" % name)
    print(txt[:350])
    print()
with open("%s/_synthese.json" % OUT, "w") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("OK", len(res))
