#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 66.2 — observation du cache en production (multi-jours).

RÈGLE FONDATRICE : observation seule, AUCUNE modification des règles de
cache pendant la période. Ce script ne fait que lire et enregistrer.

Collecte à chaque exécution (appelée par cron quotidiennement) :
  1. Pour chaque famille d'assets (HTML, CSS/JS fingerprinté, WebP/JPEG,
     SVG, MP4, og, favicons) : Cache-Control, ETag, x-vercel-cache
     (HIT/MISS), Age, statut.
  2. Distribution 200/304 : If-None-Match sur 6 assets représentatifs
     (réponse attendue 304, 0 octet).
  3. Volume transféré : content-length de chaque échantillon.
  4. 404 sur anciennes URLs : les URLs originales pré-65 (main.css,
     main.js, real-sandstorm.mp4…) doivent rester 200 — un 404 serait
     une régression (originaux conservés par construction).
  5. Première visite vs répétée (navigateur neuf vs rechargement) :
     ressources servies du cache navigateur, Ko réseau.
  6. Âge du déploiement courant : hash du CSS référencé par la home —
     détecte un redéploiement (invalidation par construction : les
     snapshots qui suivent mesurent le nouveau déploiement).

Sortie : qa/chantier66/cache-observe/YYYY-MM-DD.json (un snapshot/jour,
exécutions multiples le même jour = suffixe). Le cron appelle ce script
une fois par jour ; l'agrégation se fait à la lecture des snapshots.
"""
import json
import os
import re
import time
import urllib.request

BASE = 'https://harchsecurity.tech'
OUTDIR = 'qa/chantier66/cache-observe'
# URLs originales pré-65 : doivent rester 200 (jamais 404)
LEGACY = ['/assets/css/main.css', '/assets/js/main.js',
          '/assets/video/real-sandstorm.mp4', '/assets/video/poster-real-dunes.jpg',
          '/assets/mark-light.svg', '/assets/icon-192.png', '/assets/og-default.png']


def head(url, headers=None):
    req = urllib.request.Request(BASE + url, method='HEAD', headers=headers or {})
    try:
        r = urllib.request.urlopen(req, timeout=15)
        return {'status': r.status,
                'cache_control': r.headers.get('Cache-Control'),
                'etag': r.headers.get('ETag'), 'age': r.headers.get('Age'),
                'cdn': r.headers.get('x-vercel-cache'),
                'bytes': int(r.headers.get('Content-Length') or 0),
                'type': r.headers.get('Content-Type')}
    except urllib.error.HTTPError as e:
        return {'status': e.code}
    except Exception as e:
        return {'status': 0, 'error': str(e)[:80]}


def get(url):
    try:
        req = urllib.request.Request(BASE + url)
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, b'', dict(e.headers)
    except Exception as e:
        return 0, str(e)[:80].encode(), {}


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    snap = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'familles': {}, 'revalidation': {},
            'legacy_urls': {}, 'visites': {}, 'deploiement': {}}

    # 1. familles : trouver les URLs fingerprintées réelles depuis la home
    code, html, _ = get('/en/')
    fps = re.findall(r'/assets/cache/[a-z0-9._-]+', html.decode())
    fam_urls = {
        'html': ['/en/', '/fr/'],
        'css_fp': [u for u in fps if u.endswith('.css')][:1],
        'js_fp': [u for u in fps if u.endswith('.js')][:1],
        'webp_fp': [u for u in fps if u.endswith('.webp')][:2],
        'jpg_fp': [u for u in fps if u.endswith('.jpg')][:1],
        'mp4_fp': [u for u in fps if u.endswith('.mp4')][:2],
        'svg_fp': [u for u in fps if u.endswith('.svg')][:1],
        'json_fp': [u for u in fps if u.endswith('.json')][:1],
    }
    for fam, urls in fam_urls.items():
        snap['familles'][fam] = [head(u) for u in urls]

    # 2. distribution 200/304 : If-None-Match sur les mêmes échantillons
    for fam, urls in fam_urls.items():
        if fam == 'html' or not urls:
            continue
        u = urls[0]
        etag = head(u).get('etag')
        if not etag:
            continue
        req = urllib.request.Request(BASE + u, headers={'If-None-Match': etag})
        try:
            r = urllib.request.urlopen(req, timeout=15)
            snap['revalidation'][fam] = {'status': r.status,
                                         'bytes_lus': len(r.read())}
        except urllib.error.HTTPError as e:
            snap['revalidation'][fam] = {'status': e.code, 'bytes_lus': 0}

    # 3+4. volume + anciennes URLs (404 interdits)
    for u in LEGACY:
        snap['legacy_urls'][u] = {k: v for k, v in head(u).items() if k in ('status', 'cache_control', 'cdn')}

    # 6. déploiement courant (hash du CSS de la home)
    m = re.search(r'href="(/assets/cache/main-[a-z0-9]+\.css)"', html.decode())
    snap['deploiement']['css_fp'] = m.group(1) if m else 'INTROUVABLE'
    snap['deploiement']['etag_html'] = head('/en/').get('etag')

    # 5. visites navigateur (1re vs répétée)
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            br = p.chromium.launch()
            ctx = br.new_context(viewport={'width': 412, 'height': 823})
            pg = ctx.new_page()
            pg.goto(BASE + '/en/', wait_until='load')
            pg.wait_for_timeout(2200)
            def stats(tag):
                r = pg.evaluate('''() => {
                    const rs = performance.getEntriesByType('resource');
                    return {total: rs.length,
                            du_cache: rs.filter(e => e.transferSize === 0).length,
                            ko: +(rs.reduce((a, e) => a + (e.transferSize || 0), 0) / 1024).toFixed(1)};
                }''')
                snap['visites'][tag] = r
            stats('premiere')
            pg.reload(wait_until='load')
            pg.wait_for_timeout(2200)
            stats('repetition')
            ctx.close()
            br.close()
    except Exception as e:
        snap['visites']['erreur'] = str(e)[:120]

    day = time.strftime('%Y-%m-%d')
    path = '%s/%s.json' % (OUTDIR, day)
    i = 2
    while os.path.exists(path):
        path = '%s/%s-%d.json' % (OUTDIR, day, i)
        i += 1
    json.dump(snap, open(path, 'w'), indent=1, ensure_ascii=False)
    # résumé console
    fp_hit = sum(1 for fam in ('css_fp', 'js_fp', 'mp4_fp') for h in snap['familles'].get(fam, [])
                 if h.get('cdn') == 'HIT')
    fp_tot = sum(len(snap['familles'].get(fam, [])) for fam in ('css_fp', 'js_fp', 'mp4_fp'))
    n304 = sum(1 for v in snap['revalidation'].values() if v['status'] == 304)
    n404 = sum(1 for v in snap['legacy_urls'].values() if v.get('status') != 200)
    v = snap['visites']
    print('%s | CDN HIT fingerprintés %d/%d | 304 %d/%d | 404 legacy %d | 1re visite %s Ko (%d du cache) | répétée %s Ko' % (
        day, fp_hit, fp_tot, n304, len(snap['revalidation']), n404,
        v.get('premiere', {}).get('ko'), v.get('premiere', {}).get('du_cache', 0),
        v.get('repetition', {}).get('ko')))
    print('→', path)


if __name__ == '__main__':
    main()
