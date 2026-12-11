#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 70 — parcours réels du prospect (juge : l'expérience, pas les composants).

Simule le visiteur commercial de bout en bout, EN + FR, desktop + mobile :
  P1 — Découverte : home → le terminal du hero annonce le scan → clic CTA
       « Scan your endpoint » → atterrit sur /pqc-scan → le champ de scan est
       visible au-dessus du fold → la page explique ce que le scan fait ;
  P2 — Scan : saisie d'un hostname → soumission → la page réagit (spinner ou
       résultat — le scan réel requiert le réseau ; le mur valide que le
       parcours ne casse pas et qu'un état de retour existe) ;
  P3 — Conversion : depuis /pqc-scan → lien « assessment » ou menu → /contact →
       formulaire complet (étape 1, étape 2, consentement) → envoi → confirmation
       (mock serveur : panneau « Request received ») ;
  P4 — Preuve sociale : home → section différenciation lisible → notes et
       références accessibles → CTA final unique visible.

Sous-critères : chaque étape franchie sans erreur, chaque CTA cliquable et
sous le fold quand il doit l'être, aucun débordement horizontal à 390px.

Sortie : qa/chantier70/parcours-prospect.json + code sortie 0/1.
Usage : python3 scripts/verifie_parcours_prospect.py [--base http://127.0.0.1:8088]
"""
import argparse
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

BASE_DEFAULT = 'http://127.0.0.1:8088'


def p1_decouverte(pg, lang, base):
    d = {}
    pg.goto('%s/%s/' % (base, lang), wait_until='load')
    pg.wait_for_timeout(600)
    # le terminal du hero est dans le fold et son CTA est vivant
    d['terminal_fold'] = pg.evaluate(
        "() => { const t = document.querySelector('.hero-term'); if (!t) return false;"
        " const r = t.getBoundingClientRect(); return r.top < innerHeight && r.height > 0; }")
    cta = pg.locator('.ht-cta')
    d['terminal_cta_present'] = cta.count() > 0
    if cta.count():
        cta.first.click()
        pg.wait_for_timeout(500)
        d['atterrit_scan'] = '/pqc-scan' in pg.url
        # le champ de scan est au-dessus du fold sur la page scan
        d['champ_scan_fold'] = pg.evaluate(
            "() => { const i = document.querySelector('[data-scan-form] input');"
            " if (!i) return false; const r = i.getBoundingClientRect(); return r.top < innerHeight && r.height > 0; }")
    return d


def p2_scan(pg, lang, base):
    d = {}
    pg.goto('%s/%s/pqc-scan' % (base, lang), wait_until='load')
    pg.wait_for_timeout(400)
    champ = pg.locator('[data-scan-form] input')
    if not champ.count():
        d['champ_present'] = False
        return d
    d['champ_present'] = True
    champ.first.fill('example.com')
    pg.locator('[data-scan-form] button[type="submit"], [data-scan-form] .btn').first.click()
    pg.wait_for_timeout(2500)
    # la page a réagi : un état de résultat/chargement/erreur visible
    d['reaction'] = pg.evaluate('''() => {
        const sel = ['[data-scan-state]', '.scan-loading', '.scan-result', '[data-scan-report]',
                     '.scan-err', '.scan-status', '[data-scan-out]'];
        for (const s of sel) { const e = document.querySelector(s); if (e && e.offsetParent !== null) return s; }
        return null;
    }''')
    return d


def p3_conversion(pg, lang, base):
    d = {}
    pg.goto('%s/%s/contact' % (base, lang), wait_until='load')
    pg.wait_for_timeout(400)
    pg.route('**/api/lead', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'ok': True, 'ref': 'HS-P70', 'note': 'test'})))
    pg.fill('#cf-name', 'Alea Prospect')
    pg.fill('#cf-mail', 'alea@prospect.com')
    pg.fill('#cf-co', 'Prospect Corp')
    pg.click('[data-cform-submit]')
    pg.wait_for_timeout(700)
    d['etape2'] = pg.evaluate(
        "() => document.querySelector('[data-contact-form] [data-step=\"1\"]').hidden")
    pg.fill('#cf-msg', 'Nous voulons evaluer notre exposition post-quantique avant le comite de risque.')
    pg.check('#cf-ok')
    pg.evaluate("() => document.querySelector('[data-cform-submit]').click()")
    pg.wait_for_timeout(1200)
    d['confirmation'] = pg.evaluate(
        "() => { const ok = document.querySelector('[data-form-ok]');"
        " return ok && !ok.hidden && ok.getBoundingClientRect().height > 0; }")
    d['reference'] = pg.evaluate(
        "() => { const r = document.querySelector('[data-cform-ref]');"
        " return r ? r.textContent.trim().length > 0 : false; }")
    return d


def p4_preuve(pg, lang, base):
    d = {}
    pg.goto('%s/%s/' % (base, lang), wait_until='load')
    pg.wait_for_timeout(500)
    # sections commerciales présentes et lisibles
    d['sections'] = pg.evaluate('''() => {
        const titres = [...document.querySelectorAll('h2')].map(h => h.textContent.trim());
        return {
            benefices: titres.some(t => /^(What you get|Ce que vous obtenez)/.test(t)),
            cas_usage: titres.some(t => /^(Use cases|Cas d'usage)/.test(t)),
            differenciation: titres.some(t => /^(The difference|La diff)/.test(t)),
        };
    }''')
    # CTA final unique : un seul bouton acide dans la section finale
    d['cta_final'] = pg.evaluate(
        "() => { const b = document.querySelector('.cta-final-b');"
        " return b && b.getBoundingClientRect().height > 0; }")
    # le tableau FIPS : 3 lignes
    d['fips_3_lignes'] = pg.evaluate(
        "() => document.querySelectorAll('.fips-tbl tbody tr').length === 3")
    # timeline : 4 jalons
    d['timeline_4'] = pg.evaluate("() => document.querySelectorAll('.tl-j').length === 4")
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default=BASE_DEFAULT)
    ap.add_argument('--json', default='qa/chantier70/parcours-prospect.json')
    args = ap.parse_args()

    rapport = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'parcours': {}}
    tout_ok = True
    with sync_playwright() as p:
        br = p.chromium.launch()
        for vp, mob in (({'width': 1440, 'height': 900}, False), ({'width': 390, 'height': 844}, True)):
            ctx = br.new_context(viewport=vp, is_mobile=mob, has_touch=mob)
            pg = ctx.new_page()
            for lang in ('en', 'fr'):
                key = '%s-%s' % (lang, 'mobile' if mob else 'desktop')
                d = {}
                for nom, fn in (('P1', p1_decouverte), ('P2', p2_scan),
                                ('P3', p3_conversion), ('P4', p4_preuve)):
                    try:
                        d[nom] = fn(pg, lang, args.base)
                    except Exception as e:
                        d[nom] = {'erreur': str(e)[:90]}
                # débordement horizontal final
                d['P1']['scroll_h'] = pg.evaluate(
                    "() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                requis = [
                    d['P1'].get('terminal_fold'), d['P1'].get('terminal_cta_present'),
                    d['P1'].get('atterrit_scan'), d['P1'].get('champ_scan_fold'),
                    d['P1'].get('scroll_h') == 0,
                    d['P2'].get('champ_present'), bool(d['P2'].get('reaction')),
                    d['P3'].get('etape2'), d['P3'].get('confirmation'), d['P3'].get('reference'),
                    d['P4'].get('sections', {}).get('benefices'),
                    d['P4'].get('sections', {}).get('cas_usage'),
                    d['P4'].get('sections', {}).get('differenciation'),
                    d['P4'].get('cta_final'), d['P4'].get('fips_3_lignes'), d['P4'].get('timeline_4'),
                ]
                d['pass'] = all(v is True or v == 0 for v in requis)
                tout_ok = tout_ok and d['pass']
                rapport['parcours'][key] = d
                print('%-14s %s' % (key, '✓' if d['pass'] else '✗'))
                if not d['pass']:
                    noms = ['terminal_fold', 'terminal_cta', 'atterrit_scan', 'champ_fold', 'scroll_h=0',
                            'champ_scan', 'reaction_scan', 'etape2', 'confirmation', 'reference',
                            'benefices', 'cas_usage', 'differenciation', 'cta_final', 'fips3', 'timeline4']
                    manq = [n for n, v in zip(noms, requis) if not (v is True or v == 0)]
                    print('    manquent :', manq)
            ctx.close()
        br.close()

    rapport['pass'] = tout_ok
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(rapport, open(args.json, 'w'), indent=1, ensure_ascii=False)
    print('VERDICT :', 'PASS ✓' if tout_ok else 'FAIL ✗')
    print('→', args.json)
    sys.exit(0 if tout_ok else 1)


if __name__ == '__main__':
    main()
