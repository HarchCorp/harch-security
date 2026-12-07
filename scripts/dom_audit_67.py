#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 67 — audit DOM scripté (lecture seule).

Collecte par page (EN top 25 + FR top 25 + 2 articles blog) :
  - hiérarchie des titres H1-H6 (ordre, doublons H1, niveaux sautés)
  - typographie réelle : tailles/graisses/couleurs calculées des H1-H4, p, a
  - rythme vertical : distribution des marges verticales entre sections
  - couleurs affichées (computed) — vérifier l'écart au design system 122/74
  - composants : boutons, cartes, tableaux, formulaires (compte + classes)
  - navigation : liens header/footer, cohérence EN/FR (slugs miroirs)
  - longueurs : nb mots par page, paragraphe le plus long
Sortie : qa/chantier67/dom-audit.json + console.
"""
import json
import time

from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8088'
OUT = 'qa/chantier67/dom-audit.json'

EN_TOP = ['index', 'services', 'solutions', 'method', 'products', 'pricing',
          'pqc-scan', 'pqc-assessment', 'pqc', 'about', 'contact', 'get-started',
          'industries', 'partners', 'resources', 'blog', 'newsroom', 'careers',
          'compliance', 'crypto-intelligence', 'design-system', 'privacy', 'support',
          'terms', 'responsible-disclosure']

JS = '''() => {
    const r = {};
    // ---- titres
    r.h = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => ({
        t: h.tagName, txt: (h.textContent || '').trim().slice(0, 70),
        fs: getComputedStyle(h).fontSize, fw: getComputedStyle(h).fontWeight,
        c: getComputedStyle(h).color, m: getComputedStyle(h).marginBottom}));
    // ---- typo corps
    const p = document.querySelector('main p, .hero p, p');
    if (p) { const s = getComputedStyle(p);
        r.p = {fs: s.fontSize, lh: s.lineHeight, c: s.color, fw: s.fontWeight}; }
    // ---- liens/boutons
    r.btns = [...document.querySelectorAll('.btn, button, a[class*=btn], a[class*=button]')].map(b => ({
        txt: (b.textContent || '').trim().slice(0, 40), cls: (b.className || '').toString().slice(0, 60)}));
    r.a = document.querySelectorAll('a').length;
    // ---- cartes/tableaux/formulaires
    r.cards = document.querySelectorAll('[class*=card]').length;
    r.tables = document.querySelectorAll('table').length;
    r.inputs = document.querySelectorAll('input,select,textarea').length;
    // ---- sections & rythme vertical
    const secs = [...document.querySelectorAll('main > section, main > div > section, section')];
    r.sections = secs.length;
    r.sectionPads = secs.map(s => {
        const st = getComputedStyle(s);
        return [st.paddingTop, st.paddingBottom].join('/');
    });
    // ---- couleurs affichées (titres + fonds de section + boutons)
    const cols = {};
    const add = c => { if (c && !c.includes('(') === false) cols[c] = (cols[c] || 0) + 1; };
    [...document.querySelectorAll('h1,h2,h3,h4,p,a,section,div[class*=card],.btn,button')].forEach(el => {
        add(getComputedStyle(el).color); add(getComputedStyle(el).backgroundColor);
    });
    r.colors = cols;
    // ---- texte
    r.words = (document.body.innerText.match(/\\w+/g) || []).length;
    // ---- images sans alt / dimensions
    r.imgNoAlt = [...document.querySelectorAll('img')].filter(i => !i.alt).length;
    r.imgs = document.querySelectorAll('img').length;
    // ---- nav header
    r.navLinks = [...document.querySelectorAll('header a, nav a')].map(a => ({
        txt: (a.textContent || '').trim().slice(0, 30), href: a.getAttribute('href')})).slice(0, 25);
    // ---- CTA fin de page
    r.footerLinks = document.querySelectorAll('footer a').length;
    return r;
}'''


def main():
    audit = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'pages': {}}
    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        pg.goto(BASE + '/en/', wait_until='load')
        pg.evaluate("t => { localStorage.setItem('theme', t); document.documentElement.setAttribute('data-theme', t); }", 'dark')
        for lang in ('en', 'fr'):
            for slug in EN_TOP:
                url = '%s/%s/%s' % (BASE, lang, slug)
                try:
                    pg.goto(url, wait_until='load')
                    pg.wait_for_timeout(900)
                    audit['pages']['%s/%s' % (lang, slug)] = pg.evaluate(JS)
                except Exception as e:
                    audit['pages']['%s/%s' % (lang, slug)] = {'error': str(e)[:100]}
        # 2 articles blog EN (pages éditoriales)
        for slug in ('nist-ir-8547-what-changes', 'zero-trust-five-phases'):
            pg.goto('%s/en/blog/%s' % (BASE, slug), wait_until='load')
            pg.wait_for_timeout(900)
            audit['pages']['en/blog/%s' % slug] = pg.evaluate(JS)
        ctx.close()
        br.close()
    json.dump(audit, open(OUT, 'w'), indent=1, ensure_ascii=False)
    # résumé
    h1_0, h1_multi, h_none, words = 0, 0, 0, {}
    for k, v in audit['pages'].items():
        if 'error' in v:
            print('%-32s ERREUR %s' % (k, v['error'][:40])); continue
        hs = [x['t'] for x in v['h']]
        n1 = hs.count('H1')
        if n1 == 0: h1_0 += 1
        if n1 > 1: h1_multi += 1
        if not hs: h_none += 1
        words[k] = v['words']
    print('pages auditées :', len(audit['pages']))
    print('sans H1 :', h1_0, '| H1 multiples :', h1_multi, '| sans aucun titre :', h_none)
    lo = sorted(words.items(), key=lambda x: x[1])[:3]
    hi = sorted(words.items(), key=lambda x: -x[1])[:3]
    print('pages les plus courtes :', lo)
    print('pages les plus longues :', hi)
    print('→', OUT)


if __name__ == '__main__':
    main()
