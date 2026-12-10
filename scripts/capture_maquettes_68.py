#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 68 — captures des maquettes (desktop 1440 / mobile 390, thèmes).

Les maquettes sont des fichiers statiques (file://) : pas de serveur nécessaire.
Sortie : qa/chantier68/captures/*.png (pleine page).
"""
import os

from playwright.sync_api import sync_playwright

SRC = 'qa/chantier68/maquettes'
OUT = 'qa/chantier68/captures'

PAGES = ['home', 'technique', 'produit', 'composants']


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()

        # desktop 1440 sombre — les 4 maquettes
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        for name in PAGES:
            pg.goto('file://%s/%s/%s.html' % (os.path.abspath('.'), SRC, name))
            pg.wait_for_timeout(1200)  # fonts Google
            pg.screenshot(path='%s/%s-dark.png' % (OUT, name), full_page=True)
            print('capture %s-dark' % name)
        # home claire (bascule data-theme)
        pg.goto('file://%s/%s/home.html' % (os.path.abspath('.'), SRC))
        pg.evaluate("() => document.documentElement.setAttribute('data-theme','light')")
        pg.wait_for_timeout(600)
        pg.screenshot(path='%s/home-light.png' % OUT, full_page=True)
        print('capture home-light')
        ctx.close()

        # mobile 390 sombre — les 4 maquettes (bottombar + hero vertical)
        ctx = br.new_context(viewport={'width': 390, 'height': 844},
                             is_mobile=True, has_touch=True, device_scale_factor=2)
        pg = ctx.new_page()
        for name in PAGES:
            pg.goto('file://%s/%s/%s.html' % (os.path.abspath('.'), SRC, name))
            pg.wait_for_timeout(1200)
            pg.screenshot(path='%s/%s-mobile.png' % (OUT, name), full_page=True)
            print('capture %s-mobile' % name)
        ctx.close()
        br.close()
    print('→ %s (%d fichiers)' % (OUT, len(os.listdir(OUT))))


if __name__ == '__main__':
    main()
