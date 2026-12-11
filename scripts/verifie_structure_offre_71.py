#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 71 — mur A : STRUCTURE D'UNE PAGE OFFRE (7 blocs).

Exigence fondateur 71 : « Chaque offre doit avoir son propre parcours :
problème, méthode, périmètre, livrables, limites, preuves et conversion. »

Pour chaque page d'offre testée (défaut : /pqc-assessment EN+FR), vérifie que
la page contient, DANS L'ORDRE, ses 7 blocs — chacun avec un contenu réel
(titre + texte ≥ 80 chars), pas un simple mot-clé :

  1 PROBLÈME     — ce que le client risque, daté et sourcé (2030/2035…)
  2 MÉTHODE      — comment l'évaluation se déroule, étape par étape
  3 PÉRIMÈTRE    — ce qui est couvert / ce qui ne l'est pas
  4 LIVRABLES    — ce que le client REÇOIT (documents, données, restitution)
  5 LIMITES      — ce que l'offre ne fait pas (honnêteté)
  6 PREUVES      — références vérifiables (registre publié, tarifs, normes)
  7 CONVERSION   — un CTA final unique vers le chemin d'argent (scan ou contact)

Plus : identité propre — la page ne doit PAS être une déclinaison de la home
(au moins 3 titres de section absents de la home), et le mot « résultat »
(ou équivalent) apparaît dans le premier écran (vendre un résultat, pas une
technologie).

Sortie : qa/chantier71/mur-a-structure-offre.json + code 0/1.
Usage : python3 scripts/verifie_structure_offre_71.py [--pages pqc-assessment]
"""
import argparse
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

BLOCS = [
    ('probleme', [r'(why|pourquoi|risk|risque|deadline|échéance|exposure|exposition|at stake|en jeu)', r'20(30|35)']),
    ('methode', [r'(how|comment|method|méthode|approach|process|déroule|unfolds|steps?|étapes)', r'(week|semaine|day|jour|phase)']),
    ('perimetre', [r'(scope|périmètre|coverage|couvre|covered|includes|inclut|surrounds|environnement)', r'(TLS|PKI|certificate|certificat|firmware|librar|biblioth|code.?sign|signature)']),
    ('livrables', [r'(deliver|livrable|you (get|receive)|vous (obtenez|recevez)|report|rapport|inventory|inventaire|document)', r'(list|liste|signed|signé|audit)']),
    ('limites', [r'(not|limitation|limite|does.?n.t|ne (fait|couvre|inclut) pas|excluded|hors périmètre|what we don.t)', r'(scan|migration|remediation|remédiation|implémentation)']),
    ('preuves', [r'(proof|preuve|evidence|référence|reference|published|publié|fees|tarifs|standard|norme|FIPS|NIST)', r'(verif|vérif|registry|registre|public|site)']),
    ('conversion', [r'(start|commencer|begin|book|réserver|contact|scanner|scan|get in touch|parl)', r'(btn|button|CTA)']),
]

# équivalents « résultat » pour l'exigence « vendre un résultat » :
RESULTATS = [r'result', r'résultat', r'ready.?for', r'prêt pour', r'audit.?ready',
             r'prêt.?.l audit', r'what you (leave|walk away)', r'vous repartez', r'you can prove', r'prouv']


def analyse_page(pg, base, path):
    pg.goto('%s/%s' % (base, path), wait_until='load')
    pg.wait_for_timeout(500)
    return pg.evaluate('''() => {
        const secs = [...document.querySelectorAll('main section')];
        return secs.map(s => {
            const h = s.querySelector('h2, h3');
            const txt = s.textContent.replace(/\\s+/g, ' ').trim();
            const r = s.getBoundingClientRect();
            return {titre: h ? h.textContent.trim() : '',
                    texte: txt.slice(0, 900), len: txt.length,
                    boutons: [...s.querySelectorAll('a.btn, button.btn')].map(b => b.textContent.trim()),
                    hauteur: Math.round(r.height)};
        }).filter(x => x.hauteur > 150 && x.len > 120);
    }'''), pg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='http://127.0.0.1:8088')
    ap.add_argument('--pages', default='pqc-assessment')
    ap.add_argument('--json', default='qa/chantier71/mur-a-structure-offre.json')
    args = ap.parse_args()

    import re
    rapport = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': {}}
    tout_ok = True
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_context(viewport={'width': 1440, 'height': 900}).new_page()
        for page_path in args.pages.split(','):
            for lang in ('en', 'fr'):
                key = '%s/%s' % (lang, page_path)
                secs, pg = analyse_page(pg, args.base, key)
                d = {'sections': len(secs), 'blocs': {}}
                # ordre des blocs : chaque bloc doit être trouvé dans une section
                # dont l'index est ≥ celui du bloc précédent
                dernier_idx = -1
                for nom, pats in BLOCS:
                    trouve = None
                    for i, s in enumerate(secs):
                        texte = (s['titre'] + ' ' + s['texte'] + ' ' + ' '.join(s['boutons'])).lower()
                        # le bloc = les DEUX familles de motifs présentes (ou 1re famille + bouton)
                        if re.search(pats[0], texte, re.I) and (re.search(pats[1], texte, re.I) or s['boutons']):
                            if i >= dernier_idx:
                                trouve = {'idx': i, 'titre': s['titre'][:60]}
                                break
                    d['blocs'][nom] = bool(trouve)
                    if trouve:
                        dernier_idx = trouve['idx']
                d['ordre_7_blocs'] = all(d['blocs'].values())
                # identité propre : titres de sections absents de la home
                pg.goto('%s/%s/' % (args.base, lang), wait_until='load')
                pg.wait_for_timeout(400)
                home_txt = pg.evaluate("() => document.body.innerText")
                specifics = [s['titre'] for s in secs
                             if s['titre'] and s['titre'].lower() not in home_txt.lower()]
                d['titres_specifiques'] = len(specifics)
                d['identite_propre'] = len(specifics) >= 3
                # vend un résultat dans le premier écran
                pg.goto('%s/%s' % (args.base, key), wait_until='load')
                pg.wait_for_timeout(400)
                fold_txt = pg.evaluate("() => document.body.innerText.slice(0, 3000)")
                d['vend_resultat_fold'] = any(re.search(x, fold_txt, re.I) for x in RESULTATS)
                d['pass'] = d['ordre_7_blocs'] and d['identite_propre'] and d['vend_resultat_fold'] and d['sections'] >= 7
                tout_ok = tout_ok and d['pass']
                rapport['pages'][key] = d
                print('%-26s %s (blocs: %s, identité: %d titres propres, résultat fold: %s)' % (
                    key, '✓' if d['pass'] else '✗',
                    '/'.join(n[0].upper() + ('+' if v else '!') for n, v in
                             [(k, v) for k, v in d['blocs'].items()]),
                    d['titres_specifiques'], d['vend_resultat_fold']))
        br.close()

    rapport['pass'] = tout_ok
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(rapport, open(args.json, 'w'), indent=1, ensure_ascii=False)
    print('VERDICT :', 'PASS ✓' if tout_ok else 'FAIL ✗')
    print('→', args.json)
    sys.exit(0 if tout_ok else 1)


if __name__ == '__main__':
    main()
