#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 75 — captures LIVE de la production (harchsecurity.tech).

Protocole établi (chantiers 67/71) :
  - attente 2600 ms (héros vidéo + lazy) après le chargement ;
  - état .reveal FORCÉ dans la capture (un vrai visiteur défile ; la capture
    pleine page ne déclenche pas l'IntersectionObserver — sinon le VLM lit
    des sections « vides » qui n'existent pas) ;
  - DOM innerText sauvé en fichier compagnon .txt pour le recoupement
    anti-hallucination ;
  - erreurs console/JS collectées par page (détection de défauts réels) ;
  - thèmes sombre (défaut) + clair (4 pages clés), desktop + mobile.

Sortie : /tmp/shots75/<nom>.png + .txt + _meta.json
"""
import json
import os
import time

from playwright.sync_api import sync_playwright

BASE = 'https://harchsecurity.tech'
OUT = '/tmp/shots75'

DESKTOP = [
    ('en/', 'en-home'),
    ('en/pqc-assessment', 'en-offre'),
    ('en/products/post-quantum-scanner', 'en-produit'),
    ('en/pqc-scan', 'en-scan'),
    ('en/platform', 'en-platform'),
    ('en/contact', 'en-contact'),
    ('en/services', 'en-services'),
    ('en/method', 'en-method'),
    ('en/pricing', 'en-pricing'),
    ('en/products', 'en-products'),
    ('en/solutions', 'en-solutions'),
    ('fr/', 'fr-home'),
    ('fr/pqc-assessment', 'fr-offre'),
    ('fr/products/post-quantum-scanner', 'fr-produit'),
    ('fr/platform', 'fr-platform'),
    ('fr/contact', 'fr-contact'),
]
MOBILE = [
    ('en/', 'en-home'),
    ('en/pqc-assessment', 'en-offre'),
    ('en/products/post-quantum-scanner', 'en-produit'),
    ('en/pqc-scan', 'en-scan'),
    ('en/contact', 'en-contact'),
    ('en/platform', 'en-platform'),
]
LIGHT = [
    ('en/contact', 'en-contact'),
    ('en/pqc-scan', 'en-scan'),
    ('en/products', 'en-products'),
    ('en/pricing', 'en-pricing'),
]
REVEAL_CSS = ('.reveal.is-hidden{opacity:1 !important;transform:none !important}'
              ' html.js .reveal-stagger>*{opacity:1 !important;transform:none !important}')


def new_page(ctx, errors):
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errors.append(str(e)[:200]))
    pg.on('console', lambda m: errors.append('console.%s: %s' % (m.type, m.text[:160]))
          if m.type == 'error' else None)
    return pg


def shoot(pg, path, name, theme=None, errors=None):
    pg.goto('%s/%s' % (BASE, path), wait_until='load', timeout=60000)
    if theme:
        pg.evaluate(
            "t => { localStorage.setItem('theme', t);"
            " localStorage.setItem('harch-theme', t);"
            " document.documentElement.setAttribute('data-theme', t); }", theme)
        pg.wait_for_timeout(350)
    else:
        pg.evaluate(
            "() => document.documentElement.setAttribute('data-theme', 'dark')")
    pg.wait_for_timeout(2600)  # héros vidéo + lazy
    pg.add_style_tag(content=REVEAL_CSS)
    shot = '%s/%s.png' % (OUT, name)
    pg.screenshot(path=shot, full_page=True)
    dom = pg.evaluate('() => document.body.innerText')
    with open('%s/%s.txt' % (OUT, name), 'w') as f:
        f.write(dom)
    return {'name': name, 'path': path, 'title': pg.title(), 'url': pg.url,
            'console_errors': list(errors)}


def run_batch(br, pages, w, h, suffix, theme, mobile=False):
    res = []
    ctx = br.new_context(viewport={'width': w, 'height': h},
                          is_mobile=mobile, has_touch=mobile)
    errors = []
    pg = new_page(ctx, errors)
    for path, name in pages:
        errors.clear()
        res.append(shoot(pg, path, name + suffix, theme, errors))
        print('  capturé %s%s' % (name, suffix))
    ctx.close()
    return res


def main():
    os.makedirs(OUT, exist_ok=True)
    meta = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'base': BASE, 'pages': []}
    with sync_playwright() as p:
        br = p.chromium.launch()
        print('== DESKTOP 1440 sombre ==')
        meta['pages'] += run_batch(br, DESKTOP, 1440, 900, '', 'dark')
        print('== MOBILE 390 sombre ==')
        meta['pages'] += run_batch(br, MOBILE, 390, 844, '-m', 'dark', mobile=True)
        print('== DESKTOP 1440 clair ==')
        meta['pages'] += run_batch(br, LIGHT, 1440, 900, '-light', 'light')
        br.close()
    with open('%s/_meta.json' % OUT, 'w') as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    errs = [(x['name'], x['console_errors']) for x in meta['pages'] if x['console_errors']]
    print('PAGES:', len(meta['pages']), '| AVEC ERREURS JS:', len(errs))
    for n, e in errs:
        print(' !', n, e[:3])


if __name__ == '__main__':
    main()
