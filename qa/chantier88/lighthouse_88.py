#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 88 (WALL 4) — Lighthouse AVANT/APRÈS en conditions comparables.

Protocole IDENTIQUE à la baseline 66 (même binaire Lighthouse 12, mêmes
presets simulés déterministes, mêmes 5 pages, même double-run de variance
sur la home mobile) — la comparaison est donc équitable. Seule différence :
la base servie est le dist local (le 66 mesurait la production 84 ;
le 88 mesure la reconstruction 88 — le déploiement terrain est vérifié
au mur 5).

  - mobile  : preset Lighthouse « perf » (Moto G Power + slow 4G simulé)
  - desktop : preset desktop (40 ms RTT, 10 Mbps)

Résumé accumulé dans qa/chantier88/lighthouse-summary.json ; JSON
complets dans qa/chantier88/lighthouse/.
"""
import json
import os
import subprocess
import sys

BASE = os.environ.get('LH_BASE', 'http://127.0.0.1:8088')
OUT = os.environ.get('LH_OUT', 'qa/chantier88/lighthouse')
SUMMARY = os.environ.get('LH_SUMMARY', 'qa/chantier88/lighthouse-summary.json')
CHROME = os.path.expanduser('~/.cache/ms-playwright/chromium-1200/chrome-linux64/chrome')

PAGES = ['en/', 'en/pqc-scan', 'en/products', 'en/services/mdr', 'en/blog']
EXTRA_VARIANCE = [('en/', 'mobile'), ('en/', 'mobile')]


def run(url, preset, tag):
    out_json = '%s/%s.json' % (OUT, tag)
    lh_preset = 'perf' if preset == 'mobile' else preset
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
    weight = sum(x.get('resourceSize') or 0 for x in reqs) / 1024.0
    lcp_el = ''
    try:
        el = d['audits']['largest-contentful-paint-element']['details']['items'][0]
        for it in el.get('items', []):
            if it.get('node', {}).get('nodeLabel'):
                lcp_el = it['node']['nodeLabel'][:60]
                break
    except Exception:
        pass
    row = {
        "page": url.replace(BASE, '') or '/',
        "preset": preset,
        "score": int(d['categories']['performance']['score'] * 100),
        "FCP_ms": m['firstContentfulPaint'],
        "LCP_ms": m['largestContentfulPaint'],
        "CLS": m['cumulativeLayoutShift'],
        "TBT_ms": m['totalBlockingTime'],
        "SI_ms": m['speedIndex'],
        "TTI_ms": m['interactive'],
        "TTFB_ms": None,
        "requetes": len(reqs),
        "poids_Ko": round(weight, 1),
        "LCP_element": lcp_el,
        "critiques_ms": [],
    }
    print("%-22s %-7s score=%3d LCP=%6d FCP=%6d CLS=%.3f TBT=%3d SI=%6d req=%d p=%.0f Ko" % (
        row['page'], preset, row['score'], row['LCP_ms'], row['FCP_ms'],
        row['CLS'], row['TBT_ms'], row['SI_ms'], row['requetes'], row['poids_Ko']))
    return row


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for p in PAGES:
        for preset in ('mobile', 'desktop'):
            tag = ('en' if p.endswith('/') else p.replace('/', '-')) + '-' + preset
            row = run(BASE + '/' + p, preset, tag)
            if row:
                rows.append(row)
    for i, (p, preset) in enumerate(EXTRA_VARIANCE, 1):
        row = run(BASE + '/' + p, preset, 'en-mobile-var%d' % i)
        if row:
            rows.append(row)
    with open(SUMMARY, 'w', encoding='utf-8') as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    print("\nRésumé écrit : %s (%d runs)" % (SUMMARY, len(rows)))


if __name__ == '__main__':
    main()
