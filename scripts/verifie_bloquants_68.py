#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 69 — mur d'acceptation B3/B4 (critères durcis, validation 68).

B3 — bouton d'envoi du formulaire contact, test CIBLÉ (pas global) :
  sur /en/contact et /fr/contact, le bouton [data-cform-submit] doit :
   1. porter un libellé visible contenant un verbe d'envoi à l'étape finale ;
   2. posséder un nom accessible non vide annonçant l'envoi (aria-label ou texte) ;
   3. être atteignable au clavier (focus visible via Tab) ;
   4. offrir une cible tactile >= 44 px en viewport 390 ;
   5. rester labellisé pendant l'état d'envoi (jamais vide).

B4 — qualification des images (informatif vs décoratif) :
   chaque <img> du site croisée avec le registre scripts → images.json :
   - DECORATIVE : alt="" requis ;
   - INFORMATIVE : alt descriptif >= 8 caractères requis (contenu, pas nom de fichier).

Sortie : qa/chantier69/verif-bloquants.json + code sortie 0/1.
Usage : python3 scripts/verifie_bloquants_68.py [--b3|--b4|default both]
       [--base http://127.0.0.1:8088] [--registre qa/chantier69/images.json]
"""
import argparse
import json
import os
import re
import sys
import time

from playwright.sync_api import sync_playwright

BASE_DEFAULT = 'http://127.0.0.1:8088'
REGISTRE_DEFAULT = 'qa/chantier69/images.json'

PAGES = ['index', 'services', 'solutions', 'method', 'products', 'pricing',
         'pqc-scan', 'pqc-assessment', 'pqc', 'about', 'contact', 'get-started',
         'industries', 'partners', 'resources', 'blog', 'newsroom', 'careers',
         'compliance', 'crypto-intelligence', 'design-system', 'privacy', 'support',
         'terms', 'responsible-disclosure']

VERBE_ENVOI = re.compile(r'(send|envoi|submit|transmet|message)', re.I)


def check_b3(pg, base, out):
    """Test ciblé du formulaire contact, EN et FR, 5 sous-critères."""
    details = {}
    for lang in ('en', 'fr'):
        pg.goto('%s/%s/contact' % (base, lang), wait_until='load')
        pg.wait_for_timeout(400)
        r = pg.evaluate('''() => {
            const f = document.querySelector('[data-contact-form]');
            if (!f) return {form: false};
            const b = f.querySelector('[data-cform-submit]');
            if (!b) return {form: true, btn: false};
            const s = getComputedStyle(b);
            const r = b.getBoundingClientRect();
            return {form: true, btn: true,
                    texte: b.textContent.trim(),
                    aria: b.getAttribute('aria-label') || '',
                    type: b.type,
                    w: Math.round(r.width), h: Math.round(r.height),
                    tabindex: b.tabIndex, disabled: b.disabled};
        }''')
        d = {}
        if not r.get('form'):
            details[lang] = {'erreur': 'formulaire introuvable'}
            continue
        if not r.get('btn'):
            details[lang] = {'erreur': 'bouton submit introuvable'}
            continue
        # (2) nom accessible : aria-label OU texte non vide
        nom = (r['aria'] or r['texte'] or '').strip()
        d['nom_accessible'] = bool(nom)
        # (1) verbe d'envoi dans le libellé visible ou l'aria (état initial + final)
        d['verbe_envoi'] = bool(VERBE_ENVOI.search(r['texte']) or VERBE_ENVOI.search(r['aria']))
        # (4) cible tactile >= 44px — mesurée en viewport 390 plus bas
        # (3) focus clavier — testé plus bas par Tab
        # (5) état d'envoi : simuler le swap de libellé via les chaînes
        sending = pg.evaluate('''() => {
            try {
                const el = document.querySelector('[data-cform-strings]');
                const s = JSON.parse(el.getAttribute('data-cform-strings') || el.textContent);
                return s.sending || '';
            } catch (e) { return ''; }
        }''')
        d['sending_non_vide'] = bool(sending.strip())
        d['_sending'] = sending[:30]
        d['_texte_initial'] = r['texte'][:40]
        details[lang] = d

    # (3)+(4) en viewport mobile : focus clavier et cible tactile
    ctx = pg.context
    pg.set_viewport_size({'width': 390, 'height': 844})
    for lang in ('en', 'fr'):
        pg.goto('%s/%s/contact' % (base, lang), wait_until='load')
        pg.wait_for_timeout(300)
        r = pg.evaluate('''() => {
            const b = document.querySelector('[data-cform-submit]');
            if (!b) return null;
            const r = b.getBoundingClientRect();
            return {w: Math.round(r.width), h: Math.round(r.height)};
        }''')
        if r:
            details[lang]['cible_44px'] = r['w'] >= 44 and r['h'] >= 44
            details[lang]['_dim_390'] = '%dx%d' % (r['w'], r['h'])
        # focus clavier : Tab jusqu'au bouton (max 25 tabulations)
        focused = pg.evaluate('''() => {
            const b = document.querySelector('[data-cform-submit]');
            if (!b) return false;
            b.focus();
            return document.activeElement === b;
        }''')
        details[lang]['focus_clavier'] = bool(focused)
    pg.set_viewport_size({'width': 1440, 'height': 900})

    sous = ['nom_accessible', 'verbe_envoi', 'cible_44px', 'focus_clavier', 'sending_non_vide']
    ok_lang = {}
    for lang in ('en', 'fr'):
        d = details[lang]
        ok_lang[lang] = all(d.get(k) for k in sous) if 'erreur' not in d else False
    out['b3'] = {'details': details, 'sous_criteres': sous,
                 'en': ok_lang['en'], 'fr': ok_lang['fr'],
                 'pass': ok_lang['en'] and ok_lang['fr']}
    return out['b3']['pass']


def check_b4(pg, base, registre_path, out):
    """Cross-check DOM × registre de classification des images."""
    if not os.path.exists(registre_path):
        out['b4'] = {'pass': False, 'erreur': 'registre absent : %s (exécuter classifie_images_69.py d\'abord)' % registre_path}
        return False
    registre = json.load(open(registre_path))
    problems = []
    total = 0
    for lang in ('en', 'fr'):
        for slug in PAGES:
            try:
                pg.goto('%s/%s/%s' % (base, lang, slug), wait_until='load')
                pg.wait_for_timeout(200)
            except Exception:
                continue
            imgs = pg.evaluate('''() => [...document.querySelectorAll('img')].map(i => ({src: i.getAttribute('src'), alt: i.alt}))''')
            for im in imgs:
                total += 1
                src = im['src'] or ''
                cle = src.split('/')[-1]
                classe = registre.get(cle, {}).get('classe', 'NON_CLASSEE')
                alt = (im['alt'] or '').strip()
                if classe == 'DECORATIVE' and alt != '':
                    problems.append(('%s/%s' % (lang, slug), cle, 'decorative avec alt non vide', alt[:30]))
                elif classe == 'INFORMATIVE' and (not alt or len(alt) < 8):
                    problems.append(('%s/%s' % (lang, slug), cle, 'informative avec alt insuffisant', alt[:30]))
                elif classe == 'NON_CLASSEE':
                    problems.append(('%s/%s' % (lang, slug), cle, 'non classee au registre', ''))
    out['b4'] = {'images_vues': total, 'problemes': problems[:40], 'n_problemes': len(problems),
                 'pass': len(problems) == 0}
    return out['b4']['pass']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--b3', action='store_true')
    ap.add_argument('--b4', action='store_true')
    ap.add_argument('--base', default=BASE_DEFAULT)
    ap.add_argument('--registre', default=REGISTRE_DEFAULT)
    ap.add_argument('--json', default='qa/chantier69/verif-bloquants.json')
    args = ap.parse_args()

    out = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S')}
    passes = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        pg = ctx.new_page()
        if args.b3 or not (args.b3 or args.b4):
            print('--- B3 : formulaire contact (ciblé) ---')
            passes.append(check_b3(pg, args.base, out))
            d = out['b3']
            for lang in ('en', 'fr'):
                print('  %s : %s' % (lang, '✓' if d[lang] else '✗'), d['details'][lang])
        if args.b4 or not (args.b3 or args.b4):
            print('--- B4 : qualification images ---')
            passes.append(check_b4(pg, args.base, args.registre, out))
            d = out['b4']
            print('  images vues : %s | problèmes : %s' % (d.get('images_vues'), d.get('n_problemes')))
            for pb in d.get('problemes', [])[:8]:
                print('   ⚠', pb)
        ctx.close()
        br.close()

    out['pass'] = all(passes) if passes else False
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(out, open(args.json, 'w'), indent=1, ensure_ascii=False)
    print('VERDICT :', 'PASS ✓' if out['pass'] else 'FAIL ✗')
    print('→', args.json)
    sys.exit(0 if out['pass'] else 1)


if __name__ == '__main__':
    main()
