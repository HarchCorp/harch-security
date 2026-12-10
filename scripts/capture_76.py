#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 76 — captures locales du build modifié + mesures DOM ciblées.

Pages touchées : home (05+diffs en rangées, prose flush), platform (modules
en rangées, badges), pqc-assessment / pqc-scan / pricing (FAQ 2 colonnes),
services + produit (grilles — vérifier la dette monotonie).
Protocole établi 67/71/75 : attente 2600 ms, .reveal forcé, innerText
compagnon, erreurs console, thèmes sombre + clair, desktop + mobile.
"""
import atexit
import json
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

PORT = 8127
BASE = 'http://127.0.0.1:%d' % PORT
OUT = '/tmp/shots76'
os.makedirs(OUT, exist_ok=True)

# serveur intégré (le sandbox récolte les processus détachés entre appels)
_SRV = subprocess.Popen([sys.executable, 'scripts/serve_dist.py', str(PORT)],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
atexit.register(lambda: _SRV.terminate())
for _ in range(50):
    try:
        import urllib.request
        urllib.request.urlopen(BASE + '/en/', timeout=2)
        break
    except Exception:
        time.sleep(.2)

DESKTOP = [
    ('en/', 'en-home'),
    ('en/platform', 'en-platform'),
    ('en/pqc-assessment', 'en-offre'),
    ('en/pqc-scan', 'en-scan'),
    ('en/pricing', 'en-pricing'),
    ('en/services', 'en-services'),
    ('fr/services', 'fr-services'),
    ('en/products/post-quantum-scanner', 'en-produit'),
    ('fr/', 'fr-home'),
    ('fr/platform', 'fr-platform'),
    ('fr/pqc-assessment', 'fr-offre'),
]
MOBILE = [
    ('en/', 'en-home'),
    ('en/platform', 'en-platform'),
    ('en/pqc-assessment', 'en-offre'),
]
LIGHT = [
    ('en/platform', 'en-platform'),
    ('en/pricing', 'en-pricing'),
    ('en/services', 'en-services'),
]
REVEAL_CSS = ('.reveal.is-hidden{opacity:1 !important;transform:none !important}'
              ' html.js .reveal-stagger>*{opacity:1 !important;transform:none !important}')

MEASURE_JS = r"""() => {
  const r = (el) => el ? el.getBoundingClientRect() : null;
  const out = {};
  const faq = document.querySelector('.faq');
  if (faq) {
    const b = r(faq);
    out.faq = {x: b.x, w: b.width, cols: getComputedStyle(faq).gridTemplateColumns};
    const sec = faq.closest('.section');
    if (sec) { const sb = r(sec.querySelector('.container'));
      out.faq.container_w = sb ? sb.width : null; }
  }
  const pm = document.querySelector('.platform-modules');
  if (pm) {
    out.platform_modules = {count: pm.querySelectorAll('.platform-row').length,
                            height: r(pm).height,
                            row_h: r(pm.querySelector('.platform-row')).height};
    const badge = pm.querySelector('.platform-badge');
    if (badge) { const cs = getComputedStyle(badge);
      out.badge = {fs: cs.fontSize, color: cs.color, border: cs.borderColor}; }
    const today = pm.querySelector('.platform-today');
    if (today) out.today_fs = getComputedStyle(today).fontSize;
  }
  const psvc = document.querySelector('.psvc-list');
  if (psvc) { out.psvc = {count: psvc.querySelectorAll('.psvc-row').length,
                          row_h: r(psvc.querySelector('.psvc-row')).height}; }
  const path = location.pathname;
  if (path.endsWith('/') || path.endsWith('/en') || path.endsWith('/fr') || path === '/') {
    // home : bords gauches de la zone 01 (prose / tableau / tête)
    const sec01 = document.querySelector('.pqc-sec');
    if (sec01) {
      const head = sec01.querySelector('.pqc-head');
      const prose = sec01.querySelector('.prose');
      const tbl = sec01.querySelector('.fips-wrap');
      out.home01 = {head_x: head ? r(head).x : null,
                    head_text_x: head ? r(head.querySelector('div')).x : null,
                    prose_x: prose ? r(prose).x : null,
                    prose_w: prose ? r(prose).width : null,
                    fips_x: tbl ? r(tbl).x : null};
    }
    const grids = [...document.querySelectorAll('.section .grid.cards')];
    out.card_grids = grids.map(g => ({n: g.children.length, y: Math.round(r(g).y)}));
    out.psvc_lists = [...document.querySelectorAll('.section .psvc-list')]
        .map(l => ({n: l.children.length, y: Math.round(r(l).y)}));
  }
  const micro = document.querySelector('.eyebrow, .pricing-k, .tier-name, .status-k');
  if (micro) out.micro_fs = getComputedStyle(micro).fontSize;
  return out;
}"""


def new_page(ctx, errors):
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errors.append(str(e)[:200]))
    pg.on('console', lambda m: errors.append('console.%s: %s' % (m.type, m.text[:160]))
          if m.type == 'error' else None)
    return pg


def shoot(pg, path, name, theme, errors):
    pg.goto('%s/%s' % (BASE, path), wait_until='load', timeout=60000)
    if theme == 'light':
        pg.evaluate(
            "t => { localStorage.setItem('theme', t);"
            " localStorage.setItem('harch-theme', t);"
            " document.documentElement.setAttribute('data-theme', t); }", theme)
        pg.wait_for_timeout(350)
    else:
        pg.evaluate(
            "() => document.documentElement.setAttribute('data-theme', 'dark')")
    pg.wait_for_timeout(2600)
    pg.add_style_tag(content=REVEAL_CSS)
    shot = '%s/%s.png' % (OUT, name)
    pg.screenshot(path=shot, full_page=True)
    dom = pg.evaluate('() => document.body.innerText')
    with open('%s/%s.txt' % (OUT, name), 'w') as f:
        f.write(dom)
    # filet objectif (protocole 75 §5) : images, h1 — par page
    filet = pg.evaluate("""() => {
      const imgs = [...document.images];
      const broken = imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.src);
      const links = [...document.querySelectorAll('a[href^="/"]')].map(a => new URL(a.href, location.origin).pathname);
      return {imgs: imgs.length, broken_imgs: broken.length, broken_src: broken.slice(0,3),
              h1: document.querySelectorAll('h1').length, links: links.length};
    }""")
    try:
        mesures = pg.evaluate(MEASURE_JS)
    except Exception as e:
        mesures = {'err': str(e)[:200]}
    return {'name': name, 'path': path, 'console_errors': list(errors),
            'mesures': mesures, 'filet': filet}


def run_batch(br, pages, w, h, suffix, theme, mobile=False):
    res = []
    ctx = br.new_context(viewport={'width': w, 'height': h},
                          is_mobile=mobile, has_touch=mobile)
    errors = []
    pg = new_page(ctx, errors)
    for path, name in pages:
        errors.clear()
        res.append(shoot(pg, path, name + suffix, theme, errors))
        print('  capturé %s%s' % (name, suffix))
    ctx.close()
    return res


def main():
    all_res = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        print('== DESKTOP 1440 sombre ==')
        all_res += run_batch(br, DESKTOP, 1440, 900, '', 'dark')
        print('== MOBILE 390 sombre ==')
        all_res += run_batch(br, MOBILE, 390, 844, '-m', 'dark', mobile=True)
        print('== DESKTOP 1440 clair ==')
        all_res += run_batch(br, LIGHT, 1440, 900, '-light', 'light')
        br.close()
    with open('%s/_meta.json' % OUT, 'w') as f:
        json.dump({'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': all_res},
                  f, indent=1, ensure_ascii=False)
    errs = [(x['name'], x['console_errors']) for x in all_res if x['console_errors']]
    print('PAGES:', len(all_res), '| AVEC ERREURS JS:', len(errs))
    for n, e in errs:
        print(' !', n, e[:2])
    print('== FILET OBJECTIF ==')
    bad = 0
    for x in all_res:
        f = x.get('filet') or {}
        flag = ''
        if f.get('broken_imgs') or f.get('h1') != 1:
            flag = ' <-- PROBLÈME'; bad += 1
        print('  %-22s imgs=%-3d broken=%-2d h1=%d links=%d%s' % (
            x['name'], f.get('imgs', 0), f.get('broken_imgs', 0), f.get('h1', 0), f.get('links', 0), flag))
    print('filet : %d pages, %d avec problème' % (len(all_res), bad))
    print('== MESURES ==')
    for x in all_res:
        m = x.get('mesures') or {}
        keep = {k: v for k, v in m.items() if k in ('faq', 'platform_modules', 'badge', 'today_fs', 'psvc', 'home01', 'micro_fs')}
        if keep:
            print(x['name'], '->', json.dumps(keep, ensure_ascii=False)[:420])


if __name__ == '__main__':
    main()
