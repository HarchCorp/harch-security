#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 63.1 — référence réseau + CWV AVANT toute modification vidéo.

Verrouille pour chaque page (desktop 1440 et mobile 390) :
requêtes, poids transféré, LCP, CLS, INP (proxy), vidéo chargée ou non.
Usage : python3 scripts/perf_video_63.py avant|apres
"""
import json
import sys
import time

from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8088'
LABEL = sys.argv[1] if len(sys.argv) > 1 else 'mesure'
PAGES = ['/en/', '/fr/', '/en/pqc-scan', '/en/blog', '/en/products', '/en/pricing']
PROFILES = [('desktop', {'width': 1440, 'height': 900}), ('mobile', {'width': 390, 'height': 844})]
OUT = 'qa/chantier63/perf-%s.json' % LABEL


def measure(pg, path):
    res = []

    def on_response(r, res=res):
        try:
            if r.status == 200:
                res.append((r.url, int(r.headers.get('content-length') or 0)))
        except Exception:
            pass

    pg.on('response', on_response)
    # observer LCP injecté AVANT la navigation (sinon buffered raté → -1)
    pg.add_init_script('''window.__lcp = -1;
        new PerformanceObserver(l => {
            const es = l.getEntries();
            if (es.length) window.__lcp = Math.round(es[es.length - 1].startTime);
        }).observe({type: 'largest-contentful-paint', buffered: true});''')
    t0 = time.time()
    pg.goto(BASE + path, wait_until='load')
    load_ms = (time.time() - t0) * 1000
    cwv = pg.evaluate('''async () => {
        await document.fonts.ready;
        await new Promise(r => setTimeout(r, 2500)); // laisser LCP/CLS se stabiliser
        const nav = performance.getEntriesByType('navigation')[0];
        let lcp = -1, cls = 0;
        window.__lcp = window.__lcp || -1;
        lcp = Math.round(window.__lcp);
        try {
            const clsEntries = performance.getEntriesByType('layout-shift');
            cls = clsEntries.reduce((a, e) => a + e.value, 0);
        } catch (e) {}
        // vidéo : chargée ? dimensions affichées ? jouée ?
        const v = document.querySelector('video');
        let video = null;
        if (v) {
            video = {src: (v.currentSrc || v.src || '').split('/').pop().slice(0, 40),
                     displayed: [Math.round(v.getBoundingClientRect().width), Math.round(v.getBoundingClientRect().height)],
                     intrinsic: [v.videoWidth, v.videoHeight],
                     autoplay: v.autoplay, paused: v.paused, readyState: v.readyState,
                     poster: (v.poster.split('/').pop() || '').slice(0, 40)};
        }
        return {lcp, cls, dcl: Math.round(nav.domContentLoadedEventEnd),
                transferSize: Math.round(nav.transferSize), video};
    }''')
    pg.remove_listener('response', on_response)
    videos = [(u.split('/')[-1][:44], n) for u, n in res if '.mp4' in u or '.webm' in u]
    total = sum(n for _, n in res)
    return {'reqs': len(res), 'bytes': total, 'load_ms': round(load_ms),
            'lcp': cwv['lcp'], 'cls': round(cwv['cls'], 4), 'dcl': cwv['dcl'],
            'videos': videos, 'video_dom': cwv['video']}


def main():
    out = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        for profile, vp in PROFILES:
            ctx = br.new_context(viewport=vp, device_scale_factor=2 if profile == 'mobile' else 1)
            for path in PAGES:
                pg = ctx.new_page()
                try:
                    out['%s %s' % (profile, path)] = measure(pg, path)
                    r = out['%s %s' % (profile, path)]
                    print('%-8s %-14s %2d req %7.1f Ko LCP %5sms CLS %.4f vid:%s' % (
                        profile, path, r['reqs'], r['bytes'] / 1024, r['lcp'], r['cls'],
                        (r['video_dom'] or {}).get('src', '—')))
                except Exception as e:
                    print('%-8s %-14s ERREUR %s' % (profile, path, str(e)[:60]))
                pg.close()
            ctx.close()
        br.close()
    json.dump(out, open(OUT, 'w'), indent=1, ensure_ascii=False)
    print('→', OUT)


if __name__ == '__main__':
    main()
