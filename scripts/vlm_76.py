#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 76 — balayage VLM des captures locales du build modifié.

Protocole 67/75 : grille design sur chaque capture + mur C (lecture à froid)
sur les pages argent touchées (home, offre, platform) EN + miroir FR.
Résultats : /tmp/vlm76/*.json + synthèse _synthese.json.
"""
import json
import os
import subprocess
import time

SHOTS = '/tmp/shots76'
OUT = '/tmp/vlm76'
os.makedirs(OUT, exist_ok=True)

DESIGN_PROMPT = """Tu es auditeur UX/UI senior pour une société de cybersécurité post-quantique (Harch Security, site bilingue EN/FR, thème %s). Analyse cette capture pleine page « %s » (viewport %s, build local du site) selon EXACTEMENT cette grille, en français, concise et factuelle :
1. PREMIÈRE IMPRESSION (2 phrases max).
2. HIÉRARCHIE : le regard est-il guidé ? trop d'éléments de même poids ?
3. DENSITÉ/ESPACE : sections trop vides ou trop chargées ? largeurs mortes ?
4. TYPOGRAPHIE : lisibilité (labels micro ?), cohérence des tailles.
5. COULEUR/AMBIANCE : zones ternes, accents bien placés ?
6. COMPOSITION : grilles/rangées/tableaux bien alignés ? rythme varié ou monotone ? éléments flottants.
7. CTA : visibilité, concurrence.
8. DÉFAUTS PRÉCIS : 3 à 6 anomalies concrètes localisées (nomme la section exacte).
9. NOTE /10 + le PLUS gros levier."""

COLD_FULL = """Tu es un lecteur FROID : tu ne connais rien de cette entreprise, tu ne peux lire QUE cette capture pleine page d'un site web (défile-la de haut en bas).
Réponds en français, STRICTEMENT en JSON :
{"q1_vend": "ce que cette entreprise vend, en une phrase nommant l'offre",
 "q1_correct": true,
 "q4_commencer": "comment un visiteur commence (premier pas actionnable)",
 "q4_correct": true}
Sois exigeant : qN_correct = false si la page ne permet PAS de répondre sans ambiguïté. Ne devine pas."""

COLD_DETAIL = """Tu es un lecteur FROID en train de DÉFILER sur cette page web : voici les
deux moitiés de la même page (haut puis bas), lis-les comme des écrans
successifs.
Réponds en français, STRICTEMENT en JSON :
{"q2_a_qui": "à qui l'entreprise le vend (secteur ou rôle), en une phrase",
 "q2_correct": true,
 "q3_livrables": "ce que le client reçoit concrètement (livrables)",
 "q3_correct": true}
Sois exigeant : qN_correct = false si l'information n'est pas lisible. Ne devine pas ce qui n'est pas écrit."""

MONEY = [('en-home', 'EN'), ('en-offre', 'EN'), ('en-platform', 'EN'),
         ('fr-home', 'FR'), ('fr-platform', 'FR'), ('fr-offre', 'FR')]

CAPTURES = sorted(f[:-4] for f in os.listdir(SHOTS)
                  if f.endswith('.png') and not f.startswith('_'))


def vli(prompt, image, out):
    r = subprocess.run(['z-ai', 'vision', '-p', prompt, '-i', image,
                        '-o', out], capture_output=True, text=True, timeout=300)
    try:
        d = json.load(open(out))
        return d['choices'][0]['message']['content']
    except Exception:
        return 'ERREUR: ' + ((r.stderr or r.stdout or 'aucune sortie')[:180])



from PIL import Image

def bands(name, path):
    """Découpe la capture en 2 bandes JPEG (protocole mur C Q2/Q3, 75)."""
    img = Image.open(path)
    w, h = img.size
    mid = h // 2
    top = '%s/%s-b1.jpg' % (OUT, name)
    bot = '%s/%s-b2.jpg' % (OUT, name)
    img.crop((0, 0, w, mid)).save(top, quality=82)
    img.crop((0, mid, w, h)).save(bot, quality=82)
    return top, bot

def theme_of(name):
    if name.endswith('-light'):
        return 'clair'
    if name.endswith('-m'):
        return 'sombre (mobile)'
    return 'sombre'


def viewport_of(name):
    return '390×844 mobile' if name.endswith('-m') else '1440×900 desktop'


def main():
    synthese = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'design': {}, 'froide': {}}
    print('== 1. GRILLE DESIGN (%d captures) ==' % len(CAPTURES))
    for name in CAPTURES:
        outj = '%s/design-%s.json' % (OUT, name)
        if os.path.exists(outj) and os.path.getsize(outj) > 200:
            synthese['design'][name] = json.load(open(outj))['choices'][0]['message']['content']
            print('  (cache) %s' % name)
            continue
        prompt = DESIGN_PROMPT % (theme_of(name), name, viewport_of(name))
        txt = vli(prompt, '%s/%s.png' % (SHOTS, name), outj)
        synthese['design'][name] = txt
        print('  design %s -> %d car.' % (name, len(txt)))
    print('== 2. LECTURE À FROIDE (%d pages argent) ==' % len(MONEY))
    for name, loc in MONEY:
        outj = '%s/froide-%s.json' % (OUT, name)
        if os.path.exists(outj) and os.path.getsize(outj) > 200:
            synthese['froide'][name] = json.load(open(outj))['choices'][0]['message']['content']
            print('  (cache) %s' % name)
            continue
        t1 = vli(COLD_FULL, '%s/%s.png' % (SHOTS, name), '%s/froide-full-%s.json' % (OUT, name))
        top, bot = bands(name, '%s/%s.png' % (SHOTS, name))
        t2 = vli(COLD_DETAIL.replace('les deux moitiés', 'la première moitié'),
                 top, '%s/froide-b1-%s.json' % (OUT, name))
        t3 = vli(COLD_DETAIL.replace('les deux moitiés', 'la seconde moitié'),
                 bot, '%s/froide-b2-%s.json' % (OUT, name))
        synthese['froide'][name] = {'full': t1, 'b1': t2, 'b2': t3}
        with open(outj, 'w') as f:
            json.dump(synthese['froide'][name], f, ensure_ascii=False)
        print('  froide %s -> 3 requêtes' % name)
    with open('%s/_synthese.json' % OUT, 'w') as f:
        json.dump(synthese, f, indent=1, ensure_ascii=False)
    print('SYNTHÈSE:', len(synthese['design']), 'design +', len(synthese['froide']), 'froide')


if __name__ == '__main__':
    main()
