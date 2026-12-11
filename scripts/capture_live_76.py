#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 76 — captures LIVE après-déploiement (protocole 75 §10)."""
import json
import os
import time

from playwright.sync_api import sync_playwright

BASE = 'https://harchsecurity.tech'
OUT = '/tmp/shots76live'
os.makedirs(OUT, exist_ok=True)

PAGES = [
    ('en/', 'en-home'),
    ('en/platform', 'en-platform'),
    ('en/services', 'en-services'),
    ('en/pqc-assessment', 'en-offre'),
    ('en/pricing', 'en-pricing'),
    ('fr/platform', 'fr-platform'),
]
REVEAL_CSS = ('.reveal.is-hidden{opacity:1 !important;transform:none !important}'
              ' html.js .reveal-stagger>*{opacity:1 !important;transform:none !important}')


def main():
    meta = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': []}
    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        errors = []
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errors.append(str(e)[:200]))
        pg.on('console', lambda m: errors.append('console.%s: %s' % (m.type, m.text[:160]))
              if m.type == 'error' else None)
        for path, name in PAGES:
            errors.clear()
            pg.goto('%s/%s' % (BASE, path), wait_until='load', timeout=90000)
            pg.evaluate("() => document.documentElement.setAttribute('data-theme', 'dark')")
            pg.wait_for_timeout(2600)
            pg.add_style_tag(content=REVEAL_CSS)
            pg.screenshot(path='%s/%s.png' % (OUT, name), full_page=True)
            with open('%s/%s.txt' % (OUT, name), 'w') as f:
                f.write(pg.evaluate('() => document.body.innerText'))
            # vérification objective : les nouveaux composants sont bien en prod
            comps = pg.evaluate("""() => ({
              rows: document.querySelectorAll('.platform-row').length,
              badges: document.querySelectorAll('.platform-badge').length,
              psvc: document.querySelectorAll('.psvc-row').length,
              faq_cols: (document.querySelector('.faq')||{}).children
                        ? getComputedStyle(document.querySelector('.faq')||document.body).gridTemplateColumns : '',
              faq_single: !!document.querySelector('.faq--single'),
              btn_contact: !!Array.from(document.querySelectorAll('.btn')).find(b => /contact us now/i.test(b.textContent)),
              modules: document.querySelectorAll('.platform-modules').length,
              offer_strip: document.querySelectorAll('.offer-strip').length,
              h1: document.querySelectorAll('h1').length,
              broken_imgs: [...document.images].filter(i => i.complete && i.naturalWidth === 0).length})""")
            meta['pages'].append({'name': name, 'path': path,
                                  'console_errors': list(errors), 'comps': comps})
            print('%-13s rows=%(rows)s badges=%(badges)s psvc=%(psvc)s offer=%(offer_strip)s '
                  'faq_single=%(faq_single)s h1=%(h1)s broken=%(broken_imgs)s' % comps)
        br.close()
    with open('%s/_meta.json' % OUT, 'w') as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    errs = [(x['name'], x['console_errors']) for x in meta['pages'] if x['console_errors']]
    print('PAGES:', len(meta['pages']), '| JS ERRORS:', len(errs))
    for n, e in errs:
        print(' !', n, e[:2])


if __name__ == '__main__':
    main()
