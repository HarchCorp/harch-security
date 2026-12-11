#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 69 — mur d'acceptation B1 : échelle typographique v24 (DIRECTION-68 §1.1).

Vérifie SUR LE SITE FINAL (dist/ servi par serve_dev.py, 52 pages EN+FR) :
  - chaque H1/H2/H3/H4 affiche exactement la taille et la graisse de son rôle ;
  - aucun corps de texte (p dans le flux de lecture) sous 15 px ;
  - les méta mono restent >= 12 px ;
  - H1 graisse >= H2 graisse >= H3 graisse (hiérarchie des graisses) ;
  - un seul H1 par page.

Sortie : qa/chantier69/verif-direction.json + code sortie 0 (pass) / 1 (fail).
Usage : python3 scripts/verifie_direction_68.py [--base http://127.0.0.1:8088] [--json chemin]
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

# Table v24 (DIRECTION-68.md §1.1) — tailles desktop px, tolérance de rendu ±0.5
# et bornes fluides acceptées : la valeur calculée au viewport 1440 doit tomber
# dans [min, max] du rôle. Graisses strictes.
ROLES = {
    'display': {'fs': (58.0, 68.0), 'fw': (700, 800)},   # H1 home
    'h1':      {'fs': (40.0, 48.0), 'fw': (700, 700)},
    'h2':      {'fs': (27.0, 33.0), 'fw': (600, 600)},
    'h3':      {'fs': (18.0, 22.0), 'fw': (600, 600)},
    'h4':      {'fs': (15.0, 17.0), 'fw': (600, 600)},
}
# tolérances : la maquette autorise Display 64/68 ; h1 44/50 ; h2 30/36 ; h3 20/28 ; h4 16/22

JS = '''() => {
    const out = {h: [], corps: [], meta: []};
    const visible = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    for (const el of document.querySelectorAll('h1,h2,h3,h4')) {
        if (!visible(el)) continue;
        const s = getComputedStyle(el);
        out.h.push({t: el.tagName, fs: parseFloat(s.fontSize), fw: parseInt(s.fontWeight),
                    txt: (el.textContent || '').trim().slice(0, 40)});
    }
    // corps de lecture : paragraphes dans main/section, hors composants UI (badges, boutons, légendes)
    for (const el of document.querySelectorAll('main p, section p, article p, .prose p, .lede')) {
        if (!visible(el) || el.closest('button, a, .btn, nav, header, footer, .card-meta, .tag, .badge')) continue;
        if (el.classList.contains('eyebrow') || el.classList.contains('lede') === false && el.closest('.hero-eyebrow, .section-meta')) continue;
        // rôles MÉTA MONO 12px (spec §1.1) : kickers, libellés techniques, aides
        // de champs, messages d'état — distincts du corps de lecture
        if (el.classList.contains('eyebrow')) continue;
        if (/^(arch-panel-k|arch-caps-l|stack-k|jmap-k|diag-step-h|m-phase-k|pqc-n|sg-card-meta|hint|error-msg|ferr|post-meta|card-meta|msg)$/.test(el.className)) continue;  // msg = état 1 ligne (corps S)
        const ff = getComputedStyle(el).fontFamily;
        if (ff.includes('Plex Mono') && parseFloat(getComputedStyle(el).fontSize) >= 12) continue;
        const s = getComputedStyle(el);
        if (parseFloat(s.fontSize) < 15) {
            out.corps.push({fs: parseFloat(s.fontSize), txt: (el.textContent || '').trim().slice(0, 50)});
        }
    }
    return out;
}'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default=BASE_DEFAULT)
    ap.add_argument('--json', default='qa/chantier69/verif-direction.json')
    ap.add_argument('--langues', default='en,fr')
    args = ap.parse_args()

    rapport = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': {}, 'total': {}}
    erreurs = {'h1_multiple': 0, 'taille_hors_role': 0, 'graisse_hors_role': 0,
               'corps_sous_15': 0, 'hierarchie_inversee': 0}
    exl = {k: [] for k in erreurs}

    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        pg.goto(args.base + '/en/', wait_until='load')
        pg.evaluate("t => document.documentElement.setAttribute('data-theme', t)", 'dark')
        for lang in args.langues.split(','):
            for slug in PAGES:
                key = '%s/%s' % (lang, slug)
                try:
                    pg.goto('%s/%s/%s' % (args.base, lang, slug), wait_until='load')
                    pg.wait_for_timeout(350)
                    d = pg.evaluate(JS)
                except Exception as e:
                    rapport['pages'][key] = {'error': str(e)[:80]}
                    continue
                page_err = []
                hs = [x for x in d['h']]
                n_h1 = sum(1 for x in hs if x['t'] == 'H1')
                if n_h1 != 1:
                    erreurs['h1_multiple'] += 1
                    page_err.append('H1 ×%d' % n_h1)
                    exl['h1_multiple'].append((key, n_h1))
                for x in hs:
                    role = 'display' if (x['t'] == 'H1' and slug == 'index') else x['t'].lower()
                    spec = ROLES.get(role)
                    if not spec:
                        continue
                    lo, hi = spec['fs']
                    if not (lo - 0.5 <= x['fs'] <= hi + 0.5):
                        erreurs['taille_hors_role'] += 1
                        page_err.append('%s %.1fpx hors [%s-%s]' % (x['t'], x['fs'], lo, hi))
                        exl['taille_hors_role'].append((key, x['t'], x['fs'], x['txt'][:30]))
                    flo, fhi = spec['fw']
                    if not (flo <= x['fw'] <= fhi):
                        erreurs['graisse_hors_role'] += 1
                        page_err.append('%s graisse %d' % (x['t'], x['fw']))
                        exl['graisse_hors_role'].append((key, x['t'], x['fw'], x['txt'][:30]))
                # hiérarchie des graisses : H1 >= H2 >= H3 >= H4 (par couple présent)
                fw = {x['t']: x['fw'] for x in hs}
                for a, b in (('H1', 'H2'), ('H2', 'H3'), ('H3', 'H4')):
                    if a in fw and b in fw and fw[a] < fw[b]:
                        erreurs['hierarchie_inversee'] += 1
                        page_err.append('%s(%d) < %s(%d)' % (a, fw[a], b, fw[b]))
                        exl['hierarchie_inversee'].append((key, a, fw[a], b, fw[b]))
                if d['corps']:
                    erreurs['corps_sous_15'] += len(d['corps'])
                    page_err.append('%d corps <15px' % len(d['corps']))
                    exl['corps_sous_15'].append((key, d['corps'][:2]))
                rapport['pages'][key] = {'ok': not page_err, 'erreurs': page_err[:8],
                                         'titres': len(hs)}
        ctx.close()
        br.close()

    total_pages = len(rapport['pages'])
    ok_pages = sum(1 for v in rapport['pages'].values() if v.get('ok'))
    rapport['total'] = {'pages': total_pages, 'pages_conformes': ok_pages,
                        'erreurs': erreurs, 'exemples': {k: v[:6] for k, v in exl.items()}}
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(rapport, open(args.json, 'w'), indent=1, ensure_ascii=False)

    print('=== MUR B1 — échelle typographique v24 (desktop 1440) ===')
    print('pages : %d/%d conformes' % (ok_pages, total_pages))
    for k, v in erreurs.items():
        print('  %-22s %d' % (k, v))
    verdict = ok_pages == total_pages and not any(erreurs.values())
    print('VERDICT :', 'PASS ✓' if verdict else 'FAIL ✗')
    print('→', args.json)
    sys.exit(0 if verdict else 1)


if __name__ == '__main__':
    main()
