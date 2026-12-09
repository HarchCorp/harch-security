#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""reprise_variance_terrain_88.py — refait les 2 runs de variance sur /en/
(protocol 66 exact) et remplace les lignes '/' (redirection) du résumé
terrain par les mesures /en/ comparables."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

BASE = 'https://harchsecurity.tech'
OUT = 'qa/chantier88/lighthouse-terrain'
SUMMARY = 'qa/chantier88/lighthouse-summary-terrain.json'
CHROME = os.path.expanduser('~/.cache/ms-playwright/chromium-1200/chrome-linux64/chrome')
PAGES = ['en/']
EXTRA_VARIANCE = [('en/', 'mobile'), ('en/', 'mobile')]

cmd = ['npx', '-y', 'lighthouse@12', BASE + '/en/',
       '--preset=perf', '--output=json',
       '--output-path=%s/en-mobile-var1.json' % OUT,
       '--chrome-flags=--headless=new --no-sandbox --disable-dev-shm-usage',
       '--max-wait-for-load=90000', '--quiet']
env = dict(os.environ, CHROME_PATH=CHROME)
r = subprocess.run if False else None  # placeholder


def run(url, tag):
    import subprocess
    out_json = '%s/%s.json' % (OUT, tag)
    cmd = ['npx', '-y', 'lighthouse@12', url,
           '--preset=perf', '--output=json', '--output-path=%s' % out_json,
           '--chrome-flags=--headless=new --no-sandbox --disable-dev-shm-usage',
           '--max-wait-for-load=90000', '--quiet']
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=240)
    if not os.path.isfile(out_json):
        print('ÉCHEC %s : %s' % (tag, (r.stderr or r.stdout)[-300:]))
        return None
    d = json.load(open(out_json))
    m = d['audits']['metrics']['details']['items'][0]
    reqs = d['audits']['network-requests']['details']['items']
    weight = sum(x.get('resourceSize') or 0 for x in reqs) / 1024.0
    return {
        "page": "en/",
        "preset": "mobile",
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
        "LCP_element": "",
        "critiques_ms": [],
    }


rows = json.load(open(SUMMARY))
rows = [x for x in rows if x['page'] != '/']  # retire les runs sur la redirection
for i in (1, 2):
    row = run(BASE + '/en/', 'en-mobile-var%d' % i)
    if row:
        rows.append(row)
        print('var%d : score=%d LCP=%d FCP=%d' % (i, row['score'], row['LCP_ms'], row['FCP_ms']))
json.dump(rows, open(SUMMARY, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('résumé corrigé : %d runs' % len(rows))
