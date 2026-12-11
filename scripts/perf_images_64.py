#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 64.1 — référence réseau AVANT toute modification image.

Poids RÉELLEMENT TÉLÉCHARGÉ par page (desktop 1440 + mobile 390),
avec pour chaque image : URL, poids, dimensions intrinsèques vs
affichées, lazy/natif, et présence de srcset/sizes.
Usage : python3 scripts/perf_images_64.py avant|apres
"""
import json
import sys

from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8088'
LABEL = sys.argv[1] if len(sys.argv) > 1 else 'mesure'
PAGES = ['/en/', '/fr/', '/en/pqc-scan', '/en/blog', '/en/products', '/en/pricing']
PROFILES = [('desktop', {'width': 1440, 'height': 900}), ('mobile', {'width': 390, 'height': 844})]
OUT = 'qa/chantier64/perf-%s.json' % LABEL


def measure(pg, path):
    res = []

    def on_response(r, res=res):
        try:
            if r.status == 200:
                res.append({'url': r.url, 'bytes': int(r.headers.get('content-length') or 0)})
        except Exception:
            pass

    pg.on('response', on_response)
    pg.add_init_script('''window.__lcp = -1;
        new PerformanceObserver(l => {
            const es = l.getEntries();
            if (es.length) window.__lcp = Math.round(es[es.length - 1].startTime);
        }).observe({type: 'largest-contentful-paint', buffered: true});''')
    pg.goto(BASE + path, wait_until='load')
    pg.wait_for_timeout(2500)
    data = pg.evaluate('''() => {
        let cls = 0;
        try { cls = performance.getEntriesByType('layout-shift').reduce((a, e) => a + e.value, 0); } catch (e) {}
        const imgs = [...document.images].map(im => ({
            src: (im.currentSrc || im.src).split('/').slice(-2).join('/').slice(0, 60),
            bytes: im.naturalWidth,                       // marqueur (poids via réseau)
            aff: [Math.round(im.getBoundingClientRect().width), Math.round(im.getBoundingClientRect().height)],
            intr: [im.naturalWidth, im.naturalHeight],
            lazy: im.loading === 'lazy', dec: im.decoding,
            srcset: !!im.srcset, sizes: !!im.sizes,
            alt: (im.alt || '').slice(0, 24),
            dansViewport: im.getBoundingClientRect().top < innerHeight,
        }));
        const lcpEl = (performance.getEntriesByName('largest-contentful-paint').slice(-1)[0] || {});
        return {lcp: window.__lcp, cls, imgs,
                lcpUrl: (lcpEl.url || 'texte/hero-css').split('/').slice(-2).join('/').slice(0, 60),
                lcpKind: lcpEl.element ? lcpEl.element.tagName : 'paint'};
    }''')
    pg.remove_listener('response', on_response)
    images_dl = [r for r in res if any(x in r['url'] for x in ('.jpg', '.png', '.webp', '.avif', '.gif'))]
    videos_dl = [r for r in res if '.mp4' in r['url']]
    total = sum(r['bytes'] for r in res)
    img_bytes = sum(r['bytes'] for r in images_dl)
    return {'reqs': len(res), 'bytes': total, 'img_reqs': len(images_dl), 'img_bytes': img_bytes,
            'vid_reqs': len(videos_dl), 'lcp': data['lcp'], 'cls': round(data['cls'], 4),
            'lcp_url': data['lcpUrl'], 'lcp_kind': data['lcpKind'], 'imgs_dom': data['imgs']}


def main():
    out = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        for profile, vp in PROFILES:
            ctx = br.new_context(viewport=vp, device_scale_factor=2 if profile == 'mobile' else 1)
            for path in PAGES:
                pg = ctx.new_page()
                key = '%s %s' % (profile, path)
                try:
                    r = measure(pg, path)
                    out[key] = r
                    print('%-8s %-14s %2d req %7.1f Ko | img %2d req %6.1f Ko | LCP %5sms (%s %s) CLS %.4f' % (
                        profile, path, r['reqs'], r['bytes'] / 1024, r['img_reqs'], r['img_bytes'] / 1024,
                        r['lcp'], r['lcp_kind'], r['lcp_url'][:28], r['cls']))
                except Exception as e:
                    print('%-8s %-14s ERREUR %s' % (profile, path, str(e)[:60]))
                pg.close()
            ctx.close()
        br.close()
    json.dump(out, open(OUT, 'w'), indent=1, ensure_ascii=False)
    print('→', OUT)


if __name__ == '__main__':
    main()
