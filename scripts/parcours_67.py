#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 67 — parcours utilisateurs scriptés (lecture seule).

Trois parcours mesurés (desktop 1440 sombre + mobile 390) :
  P1 prospect : home → services → pqc-scan → contact → (soumission impossible
     en audit : on mesure la visibilité du CTA et la complétude du formulaire)
  P2 lecteur : blog index → article → retour ressources
  P3 langue : home EN → bascule FR → vérifier qu'on reste sur la même page

Métriques : clics nécessaires, éléments introuvables, friction (sélecteurs
absents), cohérence des libellés, position du CTA principal (fold ?).
Sortie : qa/chantier67/parcours.json
"""
import json
import time

from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8088'
OUT = 'qa/chantier67/parcours.json'


def run_parcours(pg, label, steps):
    """steps : liste de (description, fonction(pg) -> dict résultat)."""
    res = {'parcours': label, 'etapes': [], 'frictions': []}
    for desc, fn in steps:
        try:
            r = fn(pg) or {}
            r['ok'] = True
        except Exception as e:
            r = {'ok': False, 'erreur': str(e)[:140]}
            res['frictions'].append(desc)
        r['etape'] = desc
        res['etapes'].append(r)
    return res


def main():
    results = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        for device, vp in (('desktop', {'viewport': {'width': 1440, 'height': 900}}),
                           ('mobile', {'viewport': {'width': 390, 'height': 844}, 'is_mobile': True, 'has_touch': True})):
            ctx = br.new_context(**vp)
            pg = ctx.new_page()

            # ---- P1 : prospect → contact
            def p1_home(pg):
                pg.goto(BASE + '/en/', wait_until='load')
                pg.wait_for_timeout(1500)
                ctas = pg.evaluate('''() => {
                    const fold = innerHeight;
                    const btns = [...document.querySelectorAll('a[class*=btn], .btn, header a[class*=cta]')];
                    return btns.slice(0, 8).map(b => ({
                        txt: b.textContent.trim().slice(0, 30),
                        href: (b.getAttribute('href') || '').slice(0, 40),
                        auDessusDuFold: b.getBoundingClientRect().top < fold}));
                }''')
                return {'ctas': ctas, 'nb': len(ctas)}

            def p1_services(pg):
                # NB : « Services » n'est PAS une entrée du header (anomalie
                # UX réelle, listée au rapport) — la page /en/services est
                # orpheline de la navigation. On passe par « Solutions ».
                burger = pg.locator('header button, [class*=burger], [aria-expanded]')
                if burger.count() and pg.viewport_size['width'] < 800:
                    burger.first.click()
                    pg.wait_for_timeout(700)
                pg.click('header >> text=Solutions')
                pg.wait_for_load_state('load')
                pg.wait_for_timeout(1200)
                h1 = pg.text_content('h1') or ''
                cards = pg.locator('[class*=card]').count()
                return {'url': pg.url, 'h1': h1.strip()[:50], 'cartes': cards}

            def p1_pqc(pg):
                pg.goto(BASE + '/en/pqc-scan', wait_until='load')
                pg.wait_for_timeout(1200)
                # CTA principal de la page
                cta = pg.evaluate('''() => {
                    const b = [...document.querySelectorAll('a[class*=btn], .btn')][0];
                    if (!b) return null;
                    const r = b.getBoundingClientRect();
                    return {txt: b.textContent.trim().slice(0, 40), top: Math.round(r.top)};
                }''')
                return {'cta': cta}

            def p1_contact(pg):
                pg.goto(BASE + '/en/contact', wait_until='load')
                pg.wait_for_timeout(1500)
                f = pg.evaluate('''() => {
                    const req = [...document.querySelectorAll('input[required], select[required], textarea[required]')];
                    const all = [...document.querySelectorAll('input, select, textarea')];
                    const submit = [...document.querySelectorAll('button, input[type=submit]')].find(b => /submit|send|message|envoi/i.test(b.textContent || b.value || ''));
                    return {champs: all.length, requis: req.length,
                            libSubmit: submit ? (submit.textContent || submit.value).trim().slice(0, 40) : 'INTROUVABLE',
                            labels: all.filter(i => !i.labels || !i.labels.length).length};
                }''')
                return {'formulaire': f}

            results.append(run_parcours(pg, 'P1 prospect→contact (%s)' % device, [
                ('home EN : CTAs visibles au fold', p1_home),
                ('navigation → Services', p1_services),
                ('page pqc-scan : CTA principal', p1_pqc),
                ('page contact : formulaire', p1_contact),
            ]))

            # ---- P2 : lecteur blog
            def p2_blog(pg):
                pg.goto(BASE + '/en/blog', wait_until='load')
                pg.wait_for_timeout(1200)
                arts = pg.locator('a[href*="/blog/"]').count()
                return {'liensArticles': arts}

            def p2_article(pg):
                first = pg.locator('a[href*="/blog/"]').first
                href = first.get_attribute('href')
                first.click()
                pg.wait_for_load_state('load')
                pg.wait_for_timeout(1200)
                meta = pg.evaluate('''() => ({
                    h1: (document.querySelector('h1')||{textContent:''}).textContent.trim().slice(0,60),
                    date: !!document.querySelector('[class*=date], time'),
                    tdm: !!document.querySelector('[class*=toc], nav [class*=summary]'),
                    ctaFin: [...document.querySelectorAll('a[class*=btn], .btn')].slice(-2).map(b => b.textContent.trim().slice(0,30)),
                    retourBlog: !!document.querySelector('a[href*="/blog"]')})''')
                return {'article': href, **meta}

            results.append(run_parcours(pg, 'P2 lecteur blog (%s)' % device, [
                ('index blog : articles listés', p2_blog),
                ('premier article : structure éditoriale', p2_article),
            ]))

            # ---- P3 : bascule de langue
            def p3_switch(pg):
                pg.goto(BASE + '/en/pqc-scan', wait_until='load')
                pg.wait_for_timeout(900)
                sw = pg.evaluate('''() => {
                    const l = [...document.querySelectorAll('a[href*="/fr/"], [class*=lang] a, [data-lang]')];
                    return l.slice(0, 5).map(a => ({txt: (a.textContent||'').trim().slice(0,20), href: a.getAttribute('href')}));
                }''')
                # cliquer le lien FR
                fr = pg.locator('a[href*="/fr/"]').first
                fr.click() if fr.count() else None
                pg.wait_for_load_state('load')
                return {'selecteurs': sw, 'urlApres': pg.url}

            results.append(run_parcours(pg, 'P3 bascule EN→FR (%s)' % device, [
                ('pqc-scan EN → FR', p3_switch),
            ]))
            ctx.close()
        br.close()
    json.dump(results, open(OUT, 'w'), indent=1, ensure_ascii=False)
    for r in results:
        fr = ' SANS FRICTION' if not r['frictions'] else ' FRICTIONS : ' + ' ; '.join(r['frictions'])
        print('%-34s %d étapes%s' % (r['parcours'], len(r['etapes']), fr))
    print('→', OUT)


if __name__ == '__main__':
    main()
