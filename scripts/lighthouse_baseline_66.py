#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 66.1 (LABO) — baseline Lighthouse, scénario reproductible.

Deux presets Lighthouse 12 (throttling-method=simulate, déterministe) :
  - mobile  : Moto G Power émulé + slow 4G (150 ms RTT, 1,6 Mbps) — le
              scénario mobile 4G standard, reproductible ;
  - desktop : preset desktop Lighthouse (40 ms RTT, 10 Mbps).
Pages représentatives de la production (5) + 2 runs supplémentaires sur
la home mobile pour estimer la variance inter-runs.

Chaque run : JSON complet dans qa/chantier66/lighthouse/ ; le résumé
(score, LCP, FCP, CLS, TBT, SI, TTI, TTFB labo, requêtes, poids,
lcpBreakdown) est accumulé dans qa/chantier66/lighthouse-summary.json.

Note de périmètre : Lighthouse labo ne mesure pas l'INP (donnée de
terrain) — le TBT en est le proxy labo ; l'INP arrive par CrUX (66.1
terrain) et par le harnais synthétique (66.1 synthétique).
"""
import json
import os
import subprocess
import sys

BASE = 'https://harchsecurity.tech'
OUT = 'qa/chantier66/lighthouse'
SUMMARY = 'qa/chantier66/lighthouse-summary.json'
CHROME = os.path.expanduser('~/.cache/ms-playwright/chromium-1200/chrome-linux64/chrome')

PAGES = ['en/', 'en/pqc-scan', 'en/products', 'en/services/mdr', 'en/blog']
EXTRA_VARIANCE = [('en/', 'mobile'), ('en/', 'mobile')]  # home mobile ×2 de plus


def run(url, preset, tag):
    out_json = '%s/%s.json' % (OUT, tag)
    lh_preset = 'perf' if preset == 'mobile' else preset  # LH12 : mobile = "perf"
    cmd = ['npx', '-y', 'lighthouse@12', url,
           '--preset=%s' % lh_preset,
           '--output=json', '--output-path=%s' % out_json,
           '--chrome-flags=--headless=new --no-sandbox --disable-dev-shm-usage',
           '--max-wait-for-load=90000',
           '--quiet']
    env = dict(os.environ, CHROME_PATH=CHROME)
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=240)
    if not os.path.isfile(out_json):
        print('ÉCHEC %s : %s' % (tag, (r.stderr or r.stdout)[-300:]))
        return None
    d = json.load(open(out_json))
    m = d['audits']['metrics']['details']['items'][0]
    reqs = d['audits']['network-requests']['details']['items']

    def met(*keys):
        for k in keys:
            if k in m and m[k] is not None:
                return m[k]
        return None

    # ressource critique la plus tardive parmi CSS/JS (fin de chargement
    # relative au début de navigation) + LCP élément
    lcp_el = d['audits']['largest-contentful-paint-element']
    lcp_node = ''
    try:
        items = lcp_el['details']['items'][0]['items']
        lcp_node = items[-1]['node']['nodeLabel'][:60].replace('\n', ' ')
    except Exception:
        pass
    crit = []
    for rq in reqs:
        if rq['resourceType'] in ('stylesheet', 'script') and rq.get('networkEndTime'):
            crit.append((rq['url'].split('/')[-1][:40], round(rq['networkEndTime'], 0)))
    crit.sort(key=lambda x: -x[1])
    row = {
        'page': url.replace(BASE + '/', ''),
        'preset': preset,
        'score': round(d['categories']['performance']['score'] * 100),
        'FCP_ms': met('observedFirstContentfulPaint', 'firstContentfulPaint'),
        'LCP_ms': met('observedLargestContentfulPaint', 'largestContentfulPaint'),
        'CLS': met('observedCumulativeLayoutShift', 'cumulativeLayoutShift'),
        'TBT_ms': met('totalBlockingTime'),
        'SI_ms': met('observedSpeedIndex', 'speedIndex'),
        'TTI_ms': met('observedInteractive', 'interactive'),
        'TTFB_ms': met('observedResponseTime', 'firstContentfulPaintTtfbMs'),
        'requetes': len(reqs),
        'poids_Ko': round(sum(r.get('transferSize', 0) for r in reqs) / 1024),
        'LCP_element': lcp_node,
        'critiques_ms': crit[:3],
    }
    print('%-22s %-7s score %3d | LCP %5d | FCP %5d | CLS %.3f | TBT %4d | %3d req | %5d Ko' % (
        row['page'], preset, row['score'], row['LCP_ms'], row['FCP_ms'],
        row['CLS'], row['TBT_ms'], row['requetes'], row['poids_Ko']))
    return row


def main():
    os.makedirs(OUT, exist_ok=True)
    runs = []
    preset = sys.argv[1] if len(sys.argv) > 1 else 'mobile'
    jobs = [(p, preset, '%s-%s' % (p.rstrip('/').replace('/', '-'), preset)) for p in PAGES]
    if preset == 'mobile':
        for i, (p, pr) in enumerate(EXTRA_VARIANCE):
            jobs.append((p, pr, '%s-%s-var%d' % (p.rstrip('/').replace('/', '-'), pr, i + 1)))
    for url, pr, tag in jobs:
        row = run('%s/%s' % (BASE, url), pr, tag)
        if row:
            runs.append(row)
    # fusion dans le résumé
    all_runs = json.load(open(SUMMARY)) if os.path.isfile(SUMMARY) else []
    all_runs = [r for r in all_runs if r['preset'] != preset] + runs
    json.dump(all_runs, open(SUMMARY, 'w'), indent=1, ensure_ascii=False)
    print('%d runs %s → %s (total %d runs)' % (len(runs), preset, SUMMARY, len(all_runs)))


if __name__ == '__main__':
    main()
