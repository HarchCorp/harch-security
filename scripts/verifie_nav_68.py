#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 69 — mur d'acceptation B2 : navigation complète et ordre du header.

Vérifie SUR LE SITE FINAL (dist/) :
  - le header expose les 5 entrées de premier niveau dans l'ordre
    Post-Quantum · Products · Solutions · Services · Resources (DIRECTION-68 §4) ;
  - /en/services et /fr/services sont atteignables en 1 clic depuis le header
    sur TOUTES les pages (l'orpheline B2 est résolue) ;
  - chaque page de premier niveau est atteignable en 1 clic de nav (EN 25 + FR 25) ;
  - le mega-menu PQC propose l'outil gratuit (scan) en tête de sa section action.

Sortie : qa/chantier69/verif-nav.json + code sortie 0/1.
Usage : python3 scripts/verifie_nav_68.py [--base http://127.0.0.1:8088]
"""
import argparse
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

BASE_DEFAULT = 'http://127.0.0.1:8088'

PAGES = ['index', 'services', 'solutions', 'method', 'products', 'pricing',
         'pqc-scan', 'pqc-assessment', 'pqc', 'about', 'contact', 'get-started',
         'industries', 'partners', 'resources', 'blog', 'newsroom', 'careers',
         'compliance', 'crypto-intelligence', 'design-system', 'privacy', 'support',
         'terms', 'responsible-disclosure']

# Pages qui doivent être atteignables EN 1 CLIC depuis le header de n'importe
# quelle page (les 5 entrées + les liens directs du header).
ORDRE_ATTENDU = ['pqc', 'products', 'solutions', 'services', 'resources']

JS = '''() => {
    // liens du header + nav (y compris sommaires <summary> des mega-menus : leur <a> interne)
    const out = [];
    const header = document.querySelector('header');
    if (!header) return out;
    for (const a of header.querySelectorAll('a[href]')) {
        out.push({t: (a.textContent || '').trim().slice(0, 36), href: a.getAttribute('href')});
    }
    return out;
}'''


def norm(href, lang):
    """'http://host/fr/services' ou '/fr/services' ou 'services' → 'services'."""
    if not href:
        return ''
    h = href.split('://', 1)[-1]
    h = '/' + h.split('/', 1)[1] if '/' in h else h
    for pfx in ('/' + lang + '/', '/'):
        if h.startswith(pfx):
            h = h[len(pfx):]
            break
    return h.rstrip('/').split('?')[0].split('#')[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default=BASE_DEFAULT)
    ap.add_argument('--json', default='qa/chantier69/verif-nav.json')
    args = ap.parse_args()

    rapport = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': {}, 'total': {}}
    problems = []

    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        for lang in ('en', 'fr'):
            for slug in PAGES:
                key = '%s/%s' % (lang, slug)
                try:
                    pg.goto('%s/%s/%s' % (args.base, lang, slug), wait_until='load')
                    pg.wait_for_timeout(250)
                    liens = pg.evaluate(JS)
                except Exception as e:
                    rapport['pages'][key] = {'error': str(e)[:80]}
                    problems.append((key, 'ERREUR', str(e)[:60]))
                    continue
                cibles = {norm(l['href'], lang) for l in liens if l['href']}
                # 1) les 5 entrées dans l'ordre
                nav_items = [norm(l['href'], lang) for l in liens if l['href']]
                ordre = [x for x in nav_items if x in ORDRE_ATTENDU]
                # ordre de première occurrence de chaque entrée
                vus, ordre_seq = set(), []
                for x in ordre:
                    if x not in vus:
                        vus.add(x)
                        ordre_seq.append(x)
                page_err = []
                if ordre_seq != ORDRE_ATTENDU:
                    page_err.append('ordre nav : %s' % '>'.join(ordre_seq))
                    problems.append((key, 'ORDRE', '>'.join(ordre_seq)))
                # 2) /services atteignable en 1 clic
                if 'services' not in cibles:
                    page_err.append('services INTROUVABLE dans le header')
                    problems.append((key, 'ORPHELINE', 'services absent'))
                # 3) toutes les pages de 1er niveau atteignables en 1 clic ?
                manquantes = [s for s in ORDRE_ATTENDU if s not in cibles]
                if manquantes:
                    page_err.append('absents : %s' % ','.join(manquantes))
                    problems.append((key, 'ABSENTS', ','.join(manquantes)))
                rapport['pages'][key] = {'ok': not page_err, 'erreurs': page_err,
                                         'n_liens_header': len(liens)}
        # mega-menu PQC sur la home : scan gratuit en tête de la colonne action
        for lang in ('en', 'fr'):
            pg.goto('%s/%s/' % (args.base, lang), wait_until='load')
            pg.wait_for_timeout(250)
            mega = pg.evaluate('''() => {
                const items = [...document.querySelectorAll('.nav-item')];
                const pqc = items.find(i => i.querySelector('a[href*="/pqc"]'));
                if (!pqc) return null;
                return [...pqc.querySelectorAll('.mega a[href]')].map(a => ({t: a.textContent.trim(), href: a.getAttribute('href')}));
            }''')
            if mega:
                # plafond DIRECTION-68 §4 : le mega PQC reste ≤ 13 liens
                if len(mega) > 13:
                    problems.append(('%s' % lang, 'MEGA_PQC_PLEIN', '%d liens (>13)' % len(mega)))
                action = [m for m in mega if any(k in m['href'] for k in ('pqc-scan', 'pqc-assessment'))]
                rapport['total']['mega_pqc_%s' % lang] = {'liens': len(mega),
                                                           'scan_en_tete': bool(action) and action[0]['href'].endswith('pqc-scan'),
                                                           'premier_action': action[0]['t'] if action else None}
        ctx.close()
        br.close()

    total = len(rapport['pages'])
    ok = sum(1 for v in rapport['pages'].values() if v.get('ok'))
    rapport['total'].update({'pages': total, 'pages_conformes': ok,
                             'problemes': problems[:30]})
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(rapport, open(args.json, 'w'), indent=1, ensure_ascii=False)

    print('=== MUR B2 — navigation (ordre, services, 1 clic) ===')
    print('pages : %d/%d conformes' % (ok, total))
    for k, v in rapport['total'].items():
        if k.startswith('mega_pqc'):
            print('  %s : %s' % (k, v))
    for pb in problems[:10]:
        print('  ⚠', pb)
    verdict = ok == total and not problems
    print('VERDICT :', 'PASS ✓' if verdict else 'FAIL ✗')
    print('→', args.json)
    sys.exit(0 if verdict else 1)


if __name__ == '__main__':
    main()
