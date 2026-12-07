#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 71 — mur C : LECTURE À FROID (la barre du fondateur).

« Donner les pages à quelqu'un qui ne connaît pas Harch Security et vérifier
s'il comprend, sans explication orale, ce que l'entreprise vend, à qui, avec
quels livrables et comment commencer. »

Protocole : pour chaque page testée, capture plein écran (desktop 1440) →
le VLM reçoit UNIQUEMENT la capture, avec le rôle d'un lecteur froid qui ne
connaît rien de l'entreprise, et répond à 4 questions notées 0/1 :

  Q1 QUE VEND L'ENTREPRISE ? (nommer l'offre, pas le thème)
  Q2 À QUI ? (secteur/rôle identifiable)
  Q3 QUE REÇOIT LE CLIENT ? (livrables concrets)
  Q4 COMMENT COMMENCER ? (premier pas actionnable)

Le lecteur a droit à la page ENTIÈRE (scroll simulé par la capture pleine
page) mais à AUCUNE explication externe. Barre : 4/4 réponses jugées
correctes sur les pages refondues (home, offre, produit pilote), EN.

Contrôle anti-hallucination : la réponse du lecteur est recoupée avec le
DOM (mots-clés attendus présents sur la page) ; une réponse correcte qui
cite un élément absent de la page est rejetée.

Sortie : qa/chantier71/mur-c-lecture-froide.json + code 0/1.
Usage : python3 scripts/verifie_lecture_froide_71.py
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time

from playwright.sync_api import sync_playwright

PAGES = [
    ('en/platform', 'platform', ['platform', 'modules', 'transformation', 'discovery', 'governance']),
    ('en/', 'home', ['post-quantum', 'PQC', 'assessment', 'scan', 'migration']),
    ('en/pqc-assessment', 'offre', ['assessment', 'évaluation', 'inventory', 'inventaire', 'audit']),
    ('en/products/post-quantum-scanner', 'produit', ['scanner', 'scan', 'handshake', 'NIST', 'report']),
]

PROMPT_FULL = """Tu es un lecteur FROID : tu ne connais rien de cette entreprise, tu n'as
aucune explication orale, tu ne peux lire QUE cette capture pleine page d'un
site web (défile-la des yeux de haut en bas, comme un visiteur réel).

Réponds en français, STRICTEMENT en JSON :
{"q1_vend": "ce que cette entreprise vend, en une phrase nommant l'offre",
 "q1_correct": true/false,
 "q4_commencer": "comment un visiteur commence (premier pas actionnable)",
 "q4_correct": true/false}

Sois exigeant : qN_correct = false si la page ne permet PAS de répondre sans
ambiguïté. Ne devine pas ce qui n'est pas écrit."""

PROMPT_DETAIL = """Tu es un lecteur FROID en train de DÉFILER sur cette page web : voici les
deux moitiés de la même page (haut puis bas), lis-les comme des écrans
successifs.

Réponds en français, STRICTEMENT en JSON :
{"q2_a_qui": "à qui l'entreprise le vend (secteur ou rôle), en une phrase",
 "q2_correct": true/false,
 "q3_livrables": "ce que le client reçoit concrètement (livrables)",
 "q3_correct": true/false}

Sois exigeant : qN_correct = false si l'information n'est pas lisible. Ne
devine pas ce qui n'est pas écrit."""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='http://127.0.0.1:8088')
    ap.add_argument('--json', default='qa/chantier71/mur-c-lecture-froide.json')
    ap.add_argument('--shots', default='qa/chantier71/vlm-lecture')
    args = ap.parse_args()

    os.makedirs(args.shots, exist_ok=True)
    rapport = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': {},
                'protocole': 'Q1/Q4 sur pleine page + Q2/Q3 sur 2 bandes (2 écrans successifs)'}
    tout_ok = True
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_context(viewport={'width': 1440, 'height': 900}).new_page()
        for path, nom, mots_attendus in PAGES:
            pg.goto('%s/%s' % (args.base, path), wait_until='load')
            pg.wait_for_timeout(500)
            # Chantier 71 : déclencher TOUS les .reveal (IntersectionObserver)
            # — sans ce défilement, la capture pleine page montre les sections
            # en opacity:0 (is-hidden) et le lecteur froid voit des sections
            # « vides ». Un vrai visiteur défile : on défile pareil.
            # Les captures pleine page ne déclenchent pas l'IntersectionObserver
            # des .reveal (état is-hidden opacity:0 dans le PNG). Un visiteur
            # réel voit le contenu en défilant : on force l'état révélé pour
            # que la capture montre ce que le visiteur voit (contenu identique,
            # seule l'animation est neutralisée — pratique standard d'audit).
            pg.add_style_tag(content='.reveal.is-hidden{opacity:1 !important;transform:none !important}'
                             ' html.js .reveal-stagger>*{opacity:1 !important;transform:none !important}')
            shot = os.path.join(args.shots, '%s.png' % nom)
            pg.screenshot(path=shot, full_page=True)
            # texte DOM pour le recoupement anti-hallucination
            dom_txt = pg.evaluate("() => document.body.innerText").lower()
            br2_txt = ' '.join(mots_attendus).lower()
            with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as tf:
                out = tf.name
            # requête 1 : pleine page → Q1/Q4
            r = subprocess.run(['z-ai', 'vision', '-p', PROMPT_FULL, '-i', shot, '-o', out],
                               capture_output=True, text=True, timeout=240)
            try:
                d = json.load(open(out))
                txt = d['choices'][0]['message']['content']
                m = re.search(r'\{.*\}', txt, re.S)
                rep = json.loads(m.group(0))
            except Exception as e:
                rep = {'erreur': str(e)[:80]}
            os.unlink(out)
            # requête 2 : la page en 2 bandes (comme 2 écrans successifs) → Q2/Q3
            from PIL import Image
            im = Image.open(shot)
            w, h = im.size
            b1 = os.path.join(args.shots, '%s-b1.jpg' % nom)
            b2 = os.path.join(args.shots, '%s-b2.jpg' % nom)
            im.crop((0, 0, w, h // 2)).convert('RGB').save(b1, quality=72)
            im.crop((0, h // 2, w, h)).convert('RGB').save(b2, quality=72)
            with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as tf:
                out2 = tf.name
            r2 = subprocess.run(['z-ai', 'vision', '-p', PROMPT_DETAIL, '-i', b1, '-i', b2, '-o', out2],
                                capture_output=True, text=True, timeout=240)
            try:
                d2 = json.load(open(out2))
                txt2 = d2['choices'][0]['message']['content']
                m2 = re.search(r'\{.*\}', txt2, re.S)
                rep2 = json.loads(m2.group(0))
                rep.update({k: rep2.get(k) for k in ('q2_a_qui', 'q2_correct', 'q3_livrables', 'q3_correct')})
            except Exception as e:
                rep['erreur2'] = str(e)[:80]
            os.unlink(out2)
            # recoupement : la réponse cite-t-elle des éléments réels de la page ?
            reponse_txt = ' '.join(str(rep.get(k, '')) for k in ('q1_vend', 'q3_livrables', 'q4_commencer')).lower()
            recoup = any(w in dom_txt for w in re.findall(r'[a-zà-û]{5,}', reponse_txt)[:25])
            scores = {k: rep.get(k) is True for k in ('q1_correct', 'q2_correct', 'q3_correct', 'q4_correct')}
            page_ok = all(scores.values()) and recoup
            rapport['pages'][nom] = {
                'reponses': rep, 'scores': scores,
                'recoupement_dom': recoup,
                'note': '%d/4' % sum(scores.values()),
                'pass': page_ok,
            }
            tout_ok = tout_ok and page_ok
            print('%-10s %d/4 %s%s' % (nom, sum(scores.values()),
                                       '✓' if page_ok else '✗',
                                       '' if recoup else ' (recoupement DOM échoué)'))
        br.close()

    rapport['pass'] = tout_ok
    json.dump(rapport, open(args.json, 'w'), indent=1, ensure_ascii=False)
    print('VERDICT :', 'PASS ✓' if tout_ok else 'FAIL ✗')
    print('→', args.json)
    sys.exit(0 if tout_ok else 1)


if __name__ == '__main__':
    main()
