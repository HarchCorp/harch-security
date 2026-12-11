#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 69 — registre de qualification des images (prérequis mur B4).

Inventorie chaque <img> du site (src, contexte) et produit une classification
INITIALE corrigeable : DECORATIVE ou INFORMATIVE, avec la justification.

Règles de classification initiale (DIRECTION-68 + critère B4 durci) :
  - INFORMATIVE : l'image porte une information que le texte voisin ne donne pas
    (vignettes d'article de blog, captures de produit, schémas, logos de tiers,
    photos d'équipe) → alt descriptif requis ;
  - DECORATIVE : textures, stills vidéo d'ambiance, fond illustratif redondant
    avec le texte → alt="" correct ;
  - chaque classe porte une justification lisible, auditable par le fondateur.

Sortie : qa/chantier69/images.json (registre) + console.
Le registre est la source de vérité du mur B4 : verifie_bloquants_68.py --b4
le croise avec le DOM réel.
"""
import argparse
import json
import os
import re
import sys
import time

from playwright.sync_api import sync_playwright

BASE_DEFAULT = 'http://127.0.0.1:8088'

PAGES = ['index', 'services', 'solutions', 'method', 'products', 'pricing',
         'pqc-scan', 'pqc-assessment', 'pqc', 'about', 'contact', 'get-started',
         'industries', 'partners', 'resources', 'blog', 'newsroom', 'careers',
         'compliance', 'crypto-intelligence', 'design-system', 'privacy', 'support',
         'terms', 'responsible-disclosure']

# heuristique initiale sur le nom de fichier + contexte DOM
REGLES = [
    (re.compile(r'-card\.(jpg|webp|png)$', re.I), 'DECORATIVE',
     'still vidéo d\'ambiance en carte — redondant avec le titre de la carte'),
    (re.compile(r'still-', re.I), 'DECORATIVE',
     'extrait de vidéo d\'ambiance (footage désert) — purement illustratif'),
    (re.compile(r'logo|brand', re.I), 'INFORMATIVE',
     'logo/tiers — identifie une entité nommée'),
    (re.compile(r'avatar|team|portrait', re.I), 'INFORMATIVE',
     'photo de personne — identifie une personne'),
    (re.compile(r'screenshot|capture|diagram|schema|chart', re.I), 'INFORMATIVE',
     'capture ou schéma — porte une information technique'),
    (re.compile(r'og-|social|share', re.I), 'INFORMATIVE',
     'image de partage social — doit décrire la page'),
]


def classer(nom_fichier, contexte):
    for rx, classe, justif in REGLES:
        if rx.search(nom_fichier):
            return classe, justif
    # contexte DOM : dans une carte d'article → vignette informative
    if any(k in (contexte or '') for k in ('card-link', 'post-card', 'blog', 'article')):
        return 'INFORMATIVE', 'vignette d\'article — montre le sujet de l\'article'
    return 'NON_CLASSEE', 'à qualifier manuellement (aucune règle ne matche)'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default=BASE_DEFAULT)
    ap.add_argument('--out', default='qa/chantier69/images.json')
    args = ap.parse_args()

    inventaire = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_context(viewport={'width': 1440, 'height': 900}).new_page()
        for lang in ('en', 'fr'):
            for slug in PAGES:
                try:
                    pg.goto('%s/%s/%s' % (args.base, lang, slug), wait_until='load')
                    pg.wait_for_timeout(200)
                except Exception:
                    continue
                imgs = pg.evaluate('''() => [...document.querySelectorAll('img')].map(i => ({
                    src: i.getAttribute('src') || '',
                    alt: i.alt || '',
                    ctx: (i.closest('a,figure,article,div') ? (i.closest('a,figure,article,div').className || '') : '').toString().slice(0, 60),
                    pages_vues: []
                }))''')
                for im in imgs:
                    cle = (im['src'] or '').split('/')[-1]
                    if not cle:
                        continue
                    if cle not in inventaire:
                        classe, justif = classer(cle, im['ctx'])
                        inventaire[cle] = {'src': im['src'], 'classe': classe,
                                           'justification': justif,
                                           'alt_actuel': im['alt'],
                                           'contexte': im['ctx'], 'pages': []}
                    inventaire[cle]['pages'].append('%s/%s' % (lang, slug))
        br.close()

    # dédupliquer les pages
    for v in inventaire.values():
        v['pages'] = sorted(set(v['pages']))
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    json.dump(inventaire, open(args.out, 'w'), indent=1, ensure_ascii=False)

    n_dec = sum(1 for v in inventaire.values() if v['classe'] == 'DECORATIVE')
    n_inf = sum(1 for v in inventaire.values() if v['classe'] == 'INFORMATIVE')
    n_nc = sum(1 for v in inventaire.values() if v['classe'] == 'NON_CLASSEE')
    print('=== REGISTRE IMAGES (baseline 69) ===')
    print('images uniques : %d | décoratives : %d | informatives : %d | à qualifier : %d' % (
        len(inventaire), n_dec, n_inf, n_nc))
    for cle, v in inventaire.items():
        print('  %-34s %-12s %s' % (cle[:34], v['classe'], v['justification'][:60]))
    print('→', args.out)


if __name__ == '__main__':
    main()
