#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 66.1 (SYNTHÉTIQUE) — harnais Playwright reproductible.

Complément des deux autres couloirs :
  - LABO (Lighthouse) : throttling simulé déterministe, scores ;
  - TERRAIN (CrUX) : indisponible aujourd'hui (constat documenté) ;
  - SYNTHÉTIQUE (ce script) : Chromium réel + réseau réel du sandbox
    (pas de throttling artificiel), mobile émulé (Moto G-like 412×823,
    DPR 2, touch), N=5 par page, variance rapportée.

Mesures par page (home, pqc-scan, products, mdr, blog) :
  TTFB, FCP, LCP (+ élément), CLS, poids transféré, nombre de
  requêtes, fin de chargement de la ressource critique (CSS), et
  proxy INP : latence d'interaction au premier clic sur le bouton
  hamburger/menu mobile (event.timing du handler).

Sortie : qa/chantier66/synthetique.json + tableau console.
Le CSV horodaté alimente l'observation 66.2 (tendance).
"""
import json
import statistics
import time

from playwright.sync_api import sync_playwright

BASE = 'https://harchsecurity.tech'
PAGES = ['en/', 'en/pqc-scan', 'en/products', 'en/services/mdr', 'en/blog']
N = 5
OUT = 'qa/chantier66/synthetique.json'

JS_METRICS = '''() => new Promise(resolve => {
    const nav = performance.getEntriesByType('navigation')[0];
    const paint = performance.getEntriesByType('paint');
    const rs = performance.getEntriesByType('resource');
    new PerformanceObserver(list => {
        const es = list.getEntries();
        const lcp = es[es.length - 1];
        let el = '';
        try {
            const idx = performance.getEntriesByType('element');
            if (idx.length) el = (idx[0].identifier || idx[0].url || '').slice(0, 70);
        } catch (e) {}
        resolve({
            ttfb: nav.responseStart - nav.startTime,
            fcp: (paint.find(p => p.name === 'first-contentful-paint') || {}).startTime,
            lcp: lcp.startTime,
            lcpEl: el || (lcp.element ? String(lcp.element).slice(0, 70) : ''),
            lcpUrl: lcp.url ? lcp.url.split('/').pop().slice(0, 60) : '',
            cls: new Promise(() => {}),  // placeholder, calculé ci-dessous
        });
    }).observe({type: 'largest-contentful-paint', buffered: true});
    // fallback si LCP déjà émis avant l'observer
    setTimeout(() => resolve(null), 6000);
})'''


def one_run(pg, url, i):
    """Un passage complet : navigation + métriques + interaction.

    LCP et CLS exigent un PerformanceObserver installé AVANT la charge :
    on injecte le collecteur au pire avant goto (addInitScript).
    """
    pg.add_init_script('''window.__perf = {lcp: null, lcpEl: '', cls: 0, events: []};
    try {
        new PerformanceObserver(l => {
            const es = l.getEntries(); if (!es.length) return;
            const e = es[es.length - 1];
            window.__perf.lcp = Math.round(e.startTime);
            window.__perf.lcpEl = (e.element && (e.element.tagName + '.' + (e.element.className || ''))) || (e.url || '').split('/').pop() || '';
        }).observe({type: 'largest-contentful-paint', buffered: true});
        new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) window.__perf.cls += e.value; }))
            .observe({type: 'layout-shift', buffered: true});
        new PerformanceObserver(l => l.getEntries().forEach(e => window.__perf.events.push(Math.round(e.duration))))
            .observe({type: 'event', buffered: true, durationThreshold: 16});
    } catch (e) {}''')
    pg.goto(url, wait_until='load')
    pg.wait_for_timeout(2500)  # laisser le hero vidéo/lazy se déclencher
    # proxy INP : cliquer le bouton menu puis lire les event entries
    pg.evaluate('''() => {
        const btn = document.querySelector('[data-nav-toggle], .nav-toggle, header button');
        if (btn) btn.click();
    }''')
    pg.wait_for_timeout(400)
    m = pg.evaluate('''() => {
        const nav = performance.getEntriesByType('navigation')[0];
        const paints = performance.getEntriesByType('paint');
        const fcp = (paints.find(p => p.name === 'first-contentful-paint') || {startTime: null}).startTime;
        const rs = performance.getEntriesByType('resource');
        const css = rs.filter(e => e.name.endsWith('.css'));
        return {
            ttfb: Math.round(nav.responseStart),
            fcp: fcp ? Math.round(fcp) : null,
            lcp: window.__perf.lcp,
            lcpEl: String(window.__perf.lcpEl).slice(0, 60),
            cls: Math.round(window.__perf.cls * 1000) / 1000,
            inpProxy: window.__perf.events.length ? Math.max(...window.__perf.events) : null,
            reqs: rs.length + 1,
            ko: Math.round(rs.reduce((a, e) => a + (e.transferSize || 0), 0) / 1024),
            cssEnd: css.length ? Math.round(Math.max(...css.map(e => e.responseEnd))) : null,
            loadEnd: Math.round(nav.loadEventEnd),
        };
    }''')
    m['run'] = i
    return m


def main():
    all_rows = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        for page in PAGES:
            url = '%s/%s' % (BASE, page)
            rows = []
            for i in range(1, N + 1):
                # contexte NEUF à chaque run : cache navigateur vide, comme un
                # visiteur qui arrive pour la première fois
                ctx = br.new_context(
                    viewport={'width': 412, 'height': 823},  # Moto G-like
                    device_scale_factor=2, is_mobile=True, has_touch=True,
                    user_agent='Mozilla/5.0 (Linux; Android 11; moto g power) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Mobile Safari/537.36')
                pg = ctx.new_page()
                try:
                    rows.append(one_run(pg, url, i))
                except Exception as e:
                    print('  run %d %s : %s' % (i, page, str(e)[:80]))
                finally:
                    ctx.close()
            if not rows:
                continue
            def agg(k):
                vals = [r[k] for r in rows if r.get(k) is not None]
                if not vals:
                    return None
                return {'med': statistics.median(vals), 'min': min(vals), 'max': max(vals)}
            summary = {'page': page, 'n': len(rows), 'ttfb': agg('ttfb'), 'fcp': agg('fcp'),
                       'lcp': agg('lcp'), 'cls': agg('cls'), 'reqs': agg('reqs'),
                       'ko': agg('ko'), 'css_end_ms': agg('cssEnd'),
                       'inp_proxy': agg('inpProxy'),
                       'lcpEl': rows[-1].get('lcpEl', '')}
            all_rows.append(summary)
            print('%-18s n=%d | TTFB %4.0f | FCP %5.0f | LCP %5.0f (%s) | CLS %.3f | INPproxy %s | %2.0f req | %5.0f Ko | cssEnd %5.0f' % (
                page, len(rows),
                summary['ttfb']['med'] if summary['ttfb'] else -1,
                summary['fcp']['med'] if summary['fcp'] else -1,
                summary['lcp']['med'] if summary['lcp'] else -1,
                summary['lcpEl'][:24] or '—',
                summary['cls']['med'] if summary['cls'] else 0,
                summary['inp_proxy']['med'] if summary['inp_proxy'] else -1,
                summary['reqs']['med'] if summary['reqs'] else -1,
                summary['ko']['med'] if summary['ko'] else -1,
                summary['css_end_ms']['med'] if summary['css_end_ms'] else -1))
        br.close()
    json.dump({'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': all_rows},
              open(OUT, 'w'), indent=1, ensure_ascii=False)
    print('→', OUT)


if __name__ == '__main__':
    main()
