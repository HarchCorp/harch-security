#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 63 — preuve d'identité visuelle vidéo (frame clé t=0).

Compare la home EN : (A) sources attachées immédiatement = comportement
d'avant le chantier, (B) comportement réel après (IO : hero au load,
join-band au scroll). Les deux vidéos sont figées sur la frame clé 0,
déterministe. Le contenu statique (10-70 %, 90 %+) doit être identique.
"""
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright


def shot(path, mode):
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={'width': 1440, 'height': 900})
        pg.goto('http://127.0.0.1:8088/en/', wait_until='load')
        if mode == 'manuel':
            pg.evaluate('''() => {
                document.querySelectorAll('video[data-ambient-src]').forEach(v => {
                    const s = document.createElement('source');
                    s.setAttribute('src', v.getAttribute('data-ambient-src'));
                    v.appendChild(s); v.load();
                });
            }''')
        else:
            pg.wait_for_timeout(1500)
            pg.evaluate('document.querySelector(".join-band video").scrollIntoView({block:"center"})')
        pg.wait_for_timeout(2500)
        pg.evaluate('''() => {
            document.querySelectorAll('video').forEach(v => {
                v.pause();
                try { v.currentTime = 0; } catch (e) {}
            });
        }''')
        pg.wait_for_timeout(600)
        pg.screenshot(path=path, full_page=True)
        br.close()


def main():
    shot('/tmp/render/h-avant-kf.png', 'manuel')
    shot('/tmp/render/h-apres-kf.png', 'io')
    a = np.array(Image.open('/tmp/render/h-avant-kf.png').convert('RGB')).astype(int)
    b = np.array(Image.open('/tmp/render/h-apres-kf.png').convert('RGB')).astype(int)
    d = (np.abs(a - b).sum(axis=2) > 24)
    print('diff total :', int(d.sum()), 'px / %d px' % d.size)
    H = d.shape[0]
    zones = {'hero (0-10%)': (0.0, 0.10), 'contenu (10-70%)': (0.10, 0.70),
             'join (70-90%)': (0.70, 0.90), 'footer (90%+)': (0.90, 1.01)}
    for name, (lo, hi) in zones.items():
        n = int(d[int(H * lo):int(H * hi)].sum())
        print('  %-18s %d px' % (name, n))


if __name__ == '__main__':
    main()
