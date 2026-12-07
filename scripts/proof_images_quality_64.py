#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 64.7 — preuve de qualité visuelle avant/après.

Compare l'état 63 (serveur 8091, worktree a197506) et l'état 64
(serveur 8088) sur les zones réellement modifiées :
  - cartes blog (WebP 640×1134 vs JPEG 1152×720), reveals forcés
  - bande vision-sec home (WebP 1440×360 vs JPEG 1152×720)
  - vignettes hero home (WebP 480×300 vs JPEG 1152×720)
Mesures : PSNR + % de pixels au-delà du seuil perceptuel 12/255,
sur la zone image seulement (contours stables).
"""
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

AVANT = 'http://127.0.0.1:8091'
APRES = 'http://127.0.0.1:8088'


def shot(base, path, out, clip=None, scroll=None, force=True):
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={'width': 1440, 'height': 900})
        pg.goto(base + path, wait_until='load')
        pg.wait_for_timeout(900)
        if force:
            pg.evaluate('''() => document.querySelectorAll('.reveal, .grid.cards').forEach(el => el.classList.add('is-in'))''')
        if scroll:
            pg.evaluate('document.querySelector("%s").scrollIntoView({block:"start"})' % scroll)
        pg.wait_for_timeout(1600)
        pg.screenshot(path=out, clip=clip) if clip else pg.screenshot(path=out)
        br.close()


def compare(a_path, b_path, name):
    a = Image.open(a_path).convert('RGB')
    b = Image.open(b_path).convert('RGB')
    if a.size != b.size:
        b = b.resize(a.size)
    A, B = np.array(a).astype(float), np.array(b).astype(float)
    mse = ((A - B) ** 2).mean()
    psnr = 10 * np.log10(255 ** 2 / mse) if mse > 0 else 99.0
    pct = (np.abs(A - B).max(axis=2) > 12).mean() * 100
    print('%-22s PSNR %5.1f dB | pixels >12/255 : %5.2f %%' % (name, psnr, pct))
    return psnr, pct


def main():
    # 1. cartes blog (rangée 1, y=200..900)
    shot(AVANT, '/en/blog', '/tmp/render/q-blog-avant.jpg', clip={'x': 0, 'y': 200, 'width': 1440, 'height': 700})
    shot(APRES, '/en/blog', '/tmp/render/q-blog-apres.jpg', clip={'x': 0, 'y': 200, 'width': 1440, 'height': 700})
    compare('/tmp/render/q-blog-avant.jpg', '/tmp/render/q-blog-apres.jpg', 'cartes blog')

    # 2. bande vision home
    shot(AVANT, '/en/', '/tmp/render/q-vision-avant.jpg', scroll='.vision-sec')
    shot(APRES, '/en/', '/tmp/render/q-vision-apres.jpg', scroll='.vision-sec')
    compare('/tmp/render/q-vision-avant.jpg', '/tmp/render/q-vision-apres.jpg', 'bande vision')

    # 3. vignette hero (widget blog, coin haut-droit)
    shot(AVANT, '/en/', '/tmp/render/q-thumb-avant.jpg', clip={'x': 1140, 'y': 0, 'width': 300, 'height': 300})
    shot(APRES, '/en/', '/tmp/render/q-thumb-apres.jpg', clip={'x': 1140, 'y': 0, 'width': 300, 'height': 300})
    compare('/tmp/render/q-thumb-avant.jpg', '/tmp/render/q-thumb-apres.jpg', 'vignette hero')


if __name__ == '__main__':
    main()
