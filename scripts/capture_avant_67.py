#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 67 — captures « avant » pour l'audit UX/UI.

Corpus systématique (état AVANT refonte) :
  - 8 pages EN top (desktop 1440, thème sombre = défaut)
  - miroir FR des mêmes pages (parité EN/FR)
  - thème clair sur 4 pages clés (contact, pqc-scan, products, pricing)
  - mobile 390 px (iPhone-like) sur 4 pages clés, sombre + clair
Full-page PNG dans qa/chantier67/avant/. Lecture seule du site.
"""
import os

from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8088'
OUT = 'qa/chantier67/avant'

EN = ['index', 'services', 'solutions', 'method', 'products', 'pricing', 'pqc-scan', 'contact']
FR_MIRROR = ['index', 'services', 'solutions', 'method', 'products', 'pricing', 'pqc-scan', 'contact']
LIGHT = ['contact', 'pqc-scan', 'products', 'pricing']
MOBILE = ['index', 'services', 'pqc-scan', 'contact']


def shoot(pg, path, name, theme=None):
    pg.goto('%s/%s' % (BASE, path), wait_until='load')
    if theme:
        set_theme(pg, theme)
    pg.wait_for_timeout(2600)  # hero vidéo + lazy
    pg.screenshot(path='%s/%s.png' % (OUT, name), full_page=True)
    print('capture', name)


def set_theme(pg, theme):
    # bascule data-theme sur <html> (design system 59) — persistée localStorage
    pg.evaluate("t => { localStorage.setItem('theme', t); document.documentElement.setAttribute('data-theme', t); }", theme)
    pg.wait_for_timeout(350)


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()

        # 1. EN desktop sombre (défaut)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        for page in EN:
            shoot(pg, 'en/%s' % page, 'en-%s-dark' % page, 'dark')
        ctx.close()

        # 2. FR desktop sombre (parité)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        for page in FR_MIRROR:
            shoot(pg, 'fr/%s' % page, 'fr-%s-dark' % page, 'dark')
        ctx.close()

        # 3. EN desktop clair (4 pages clés)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        for page in LIGHT:
            shoot(pg, 'en/%s' % page, 'en-%s-light' % page, 'light')
        ctx.close()

        # 4. mobile 390 (sombre + clair sur 4 pages clés)
        for theme in ('dark', 'light'):
            ctx = br.new_context(viewport={'width': 390, 'height': 844},
                                 is_mobile=True, has_touch=True, device_scale_factor=2)
            pg = ctx.new_page()
            for page in MOBILE:
                shoot(pg, 'en/%s' % page, 'en-%s-mobile-%s' % (page, theme), theme)
            ctx.close()

        br.close()
    print('corpus : %d captures → %s' % (len(os.listdir(OUT)), OUT))


if __name__ == '__main__':
    main()
