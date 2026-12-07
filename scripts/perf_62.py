#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 62.5 — mesure de performance réseau/rendu par page.

Mesure : nombre de requêtes, poids transféré, temps load, fonts.ready,
DCL. Exécuté en AVANT (référence) puis APRÈS les changements 62.
"""
import sys
import time

from playwright.sync_api import sync_playwright

PAGES = ['/en/', '/fr/', '/en/pqc-scan', '/en/blog']
BASE = 'http://127.0.0.1:8088'
LABEL = sys.argv[1] if len(sys.argv) > 1 else 'mesure'
OUT = 'qa/chantier62/perf-%s.md' % LABEL


def main():
    rows = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        for path in PAGES:
            pg = ctx.new_page()
            resources = []

            def on_response(r, resources=resources):
                try:
                    if r.status == 200:
                        resources.append((r.url, int(r.headers.get('content-length') or 0)))
                except Exception:
                    pass

            pg.on('response', on_response)
            t0 = time.time()
            pg.goto(BASE + path, wait_until='load')
            load_ms = (time.time() - t0) * 1000
            fonts_ms = pg.evaluate('''async () => {
                const t = performance.now();
                await document.fonts.ready;
                const nav = performance.getEntriesByType('navigation')[0];
                return {fontsReady: Math.round(performance.now() - t),
                        dcl: Math.round(nav.domContentLoadedEventEnd),
                        fcp: Math.round((performance.getEntriesByName('first-contentful-paint')[0] || {startTime: -1}).startTime)};
            }''')
            pg.wait_for_timeout(400)
            total = sum(b for _, b in resources)
            rows.append((path, len(resources), total, load_ms, fonts_ms))
            pg.close()
        br.close()

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('# Perf %s — %s\n\n| Page | Requêtes | Poids | load | FCP | DCL | fonts.ready(+)\n|---|---|---|---|---|---|---\n' % (LABEL, time.strftime('%H:%M:%S')))
        for path, n, total, load_ms, fm in rows:
            f.write('| %s | %d | %.1f Ko | %.0f ms | %s ms | %s ms | +%s ms |\n' % (
                path, n, total / 1024, load_ms, fm['fcp'], fm['dcl'], fm['fontsReady']))
    for path, n, total, load_ms, fm in rows:
        print('%-14s %2d req %7.1f Ko | load %4.0f ms FCP %sms DCL %sms fonts+%sms' % (
            path, n, total / 1024, load_ms, fm['fcp'], fm['dcl'], fm['fontsReady']))
    print('→', OUT)


if __name__ == '__main__':
    main()
