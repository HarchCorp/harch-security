#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 71 — mur B : STRUCTURE D'UNE PAGE PRODUIT (6 blocs).

Exigence fondateur 71 : « Les pages produits doivent être distinctes des pages
services : fonctionnalités, utilisateurs concernés, fonctionnement, données,
limites et démonstration. »

Pour la page produit pilote (défaut : /products/post-quantum EN+FR) :
  1 FONCTIONNALITÉS — ce que le produit FAIT (verbes, capacités) ;
  2 UTILISATEURS    — à qui il s'adresse (rôles nommés : RSSI, auditeur…) ;
  3 FONCTIONNEMENT  — comment il marche (architecture, flux, étapes) ;
  4 DONNÉES         — ce qui entre / sort / est stocké (et ce qui ne l'est pas) ;
  5 LIMITES         — ce qu'il ne fait pas, étiquettes d'honnêteté ;
  6 DÉMONSTRATION   — une démo visible (console simulée marquée comme telle,
                     ou lien vers le scan public) — jamais présentée comme
                     un accès en cours.

Plus : DISTINCTION services vs produit — la page ne réutilise pas les titres
de /services, et porte au moins un élément d'interface console (panneau,
terminal, tableau de bord) qui n'existe pas sur les pages services.

Sortie : qa/chantier71/mur-b-structure-produit.json + code 0/1.
Usage : python3 scripts/verifie_structure_produit_71.py
"""
import argparse
import json
import os
import re
import sys
import time

from playwright.sync_api import sync_playwright

BLOCS = [
    # famille 1 = le SUJET du bloc (mots du titre ou des cartes) ;
    # famille 2 = un marqueur de CONTENU réel (verbes/objets des cartes).
    # Ordre = ordre de lecture de la page : la démo suit le hero (le lecteur
    # voit le format de rapport AVANT le détail des capacités).
    ('demonstration', [r'(report format|format de rapport|demo|démonstration|representative|représentative|console|terminal)', r'(scan|sample|exemple|example|run a real|lancer un scan|free|gratuit)']),
    ('fonctionnalites', [r'(what .{0,20} (does|do)|scanner does|capabilit|capacité|feature|fonctionnal|ce que le scanner fait)', r'(scan|classif|inventory|inventaire|handshake|report|rapport|badge|verdict)']),
    ('utilisateurs', [r'(who it|who it is for|pour qui|à qui il sert|user|utilisateur|role|rôle|CISO|RSSI|auditor|auditeur|engineer|ingénieur)', r'(look|regarde|first|premier|bring|porte|committee|comité|run|lance|cite|citable|re-?run|relanc)']),
    ('fonctionnement', [r'(how it works|comment il fonctionne|fonctionne|architecture|pipeline|étape|step|process|déroule)', r'(handshake|poignée|knowledge base|base de connaissance|engine|NIST|verdict|port 443)']),
    ('donnees', [r'(what goes in|ce qui entre|data|donnée|input|entrée|output|sortie|kept|gardé|stored|stocké)', r'(hostname|hôte|nothing|rien|memory|mémoire|not stored|pas stocké|refresh|actualise|report|rapport)']),
    ('limites', [r'(what it does not|ce qu.i.?l ne fait pas|limit|limite|does.?n.t|ne (fait|peut) pas)', r'(one host|un hôte|estate|patrimoine|assessment|évaluation|paid|payante|remediation|remédiation|engagement|external view|vue externe)']),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='http://127.0.0.1:8088')
    ap.add_argument('--pages', default='products/post-quantum-scanner')
    ap.add_argument('--json', default='qa/chantier71/mur-b-structure-produit.json')
    args = ap.parse_args()

    rapport = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': {}}
    tout_ok = True
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_context(viewport={'width': 1440, 'height': 900}).new_page()
        for page_path in args.pages.split(','):
            for lang in ('en', 'fr'):
                key = '%s/%s' % (lang, page_path)
                pg.goto('%s/%s' % (args.base, key), wait_until='load')
                pg.wait_for_timeout(500)
                secs = pg.evaluate('''() => {
                    return [...document.querySelectorAll('main section')].map(s => {
                        const h = s.querySelector('h2, h3');
                        const txt = s.textContent.replace(/\\s+/g, ' ').trim();
                        const r = s.getBoundingClientRect();
                        return {titre: h ? h.textContent.trim() : '', texte: txt.slice(0, 2000),
                                len: txt.length, hauteur: Math.round(r.height),
                                boutons: [...s.querySelectorAll('a.btn, button.btn')].map(b => b.textContent.trim())};
                    }).filter(x => x.hauteur > 150 && x.len > 120);
                }''')
                d = {'sections': len(secs), 'blocs': {}}
                dernier_idx = -1
                for nom, pats in BLOCS:
                    trouve = None
                    for i, s in enumerate(secs):
                        if i < dernier_idx:
                            continue
                        texte = (s['titre'] + ' ' + s['texte'] + ' ' + ' '.join(s['boutons'])).lower()
                        if re.search(pats[0], texte, re.I) and (re.search(pats[1], texte, re.I) or s['boutons']):
                            trouve = {'idx': i, 'titre': s['titre'][:60]}
                            break
                    d['blocs'][nom] = bool(trouve)
                    if trouve:
                        dernier_idx = trouve['idx']
                d['ordre_6_blocs'] = all(d['blocs'].values())
                # distinction vs /services : titres de la page produit absents de /services
                pg.goto('%s/%s/services' % (args.base, lang), wait_until='load')
                pg.wait_for_timeout(400)
                srv_txt = pg.evaluate("() => document.body.innerText")
                specifics = [s['titre'] for s in secs if s['titre'] and s['titre'].lower() not in srv_txt.lower()]
                d['titres_specifiques_vs_services'] = len(specifics)
                # élément console présent (panneau terminal/tableau de bord simulé)
                pg.goto('%s/%s' % (args.base, key), wait_until='load')
                pg.wait_for_timeout(400)
                d['element_console'] = pg.evaluate('''() => {
                    const sels = ['.console', '.term-body', '.ht-body', '[data-console]', '.dashboard', '.mock-panel', '.scan-demo'];
                    return sels.some(s => { const e = document.querySelector(s); return e && e.getBoundingClientRect().height > 40; });
                }''')
                # la démo est-elle marquée comme représentative ? (vigilance 70)
                d['demo_marquee_representative'] = pg.evaluate(
                    "() => /representative|représentative|démonstration|demonstration/i.test(document.body.innerText.slice(0, 4000))")
                d['pass'] = (d['ordre_6_blocs'] and len(specifics) >= 3
                             and d['element_console'] and d['demo_marquee_representative'])
                tout_ok = tout_ok and d['pass']
                rapport['pages'][key] = d
                print('%-34s %s (blocs: %s, vs services: %d, console: %s, démo marquée: %s)' % (
                    key, '✓' if d['pass'] else '✗',
                    '/'.join(k[0].upper() + ('+' if v else '!') for k, v in d['blocs'].items()),
                    len(specifics), d['element_console'], d['demo_marquee_representative']))
        br.close()

    rapport['pass'] = tout_ok
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(rapport, open(args.json, 'w'), indent=1, ensure_ascii=False)
    print('VERDICT :', 'PASS ✓' if tout_ok else 'FAIL ✗')
    print('→', args.json)
    sys.exit(0 if tout_ok else 1)


if __name__ == '__main__':
    main()
