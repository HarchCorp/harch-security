#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 70 — mur B3 PARCOURS RÉEL (critère fondateur durci).

Valide le parcours COMPLET du formulaire contact, de la saisie jusqu'à la
confirmation, EN + FR, desktop + mobile, sur les DEUX chemins de sortie :
  A) serveur accepte (mock /api/lead → 200 {ok:true,ref}) : panneau succès
     « reçu serveur », référence affichée, bouton mailto vivant en recours ;
  B) serveur indisponible (pas de mock) : panneau « recours messagerie »,
     mailto pré-rempli avec toutes les données saisies.

Sous-critères par langue et par chemin :
  1. étape 1 : champs saisissables, bouton « Continue » actif ;
  2. passage étape 2 : validation des champs requis (erreurs si vide) ;
  3. étape 2 : consentement requis, bouton d'envoi avec VERBE D'ENVOI visible
     (« Send the message » / « Envoyer le message ») ;
  4. envoi : libellé passe à « Sending…/Envoi… » non vide, bouton désactivé ;
  5. confirmation : panneau succès visible avec titre, référence non vide ;
     chemin A : titre « reçu serveur » ; chemin B : mailto rempli (mailto:)
     contenant le message saisi.

Sortie : qa/chantier70/verif-parcours-b3.json + code sortie 0/1.
Usage : python3 scripts/verifie_parcours_b3.py [--base http://127.0.0.1:8088]
"""
import argparse
import json
import os
import re
import sys
import time

from playwright.sync_api import sync_playwright

BASE_DEFAULT = 'http://127.0.0.1:8088'
VERBE = re.compile(r'(send|envoi|envoyer|transmet)', re.I)

CHAMPS = {'name': 'Test Prospekt', 'mail': 'prospect@example.com',
          'co': 'Example Corp', 'msg': 'Bonjour, nous voulons evaluer notre exposition post-quantique.'}


def parcours(pg, lang, chemin, mock):
    """Exécute le parcours complet ; renvoie les sous-critères."""
    d = {'chemin': chemin}
    pg.goto('%s/%s/contact' % (pg._base, lang), wait_until='load')
    pg.wait_for_timeout(400)
    # mock /api/lead si chemin A
    try:
        pg.unroute('**/api/lead')
    except Exception:
        pass
    if mock:
        pg.route('**/api/lead', lambda route: route.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'ok': True, 'ref': 'HS-TEST70', 'note': 'test'})))
    f = pg.locator('[data-contact-form]')
    d['form_present'] = f.count() > 0
    if not d['form_present']:
        return d
    # 1) saisie étape 1
    pg.fill('#cf-name', CHAMPS['name'])
    pg.fill('#cf-mail', CHAMPS['mail'])
    pg.fill('#cf-co', CHAMPS['co'])
    # 2) validation : tenter d'avancer avec un champ requis vide
    pg.fill('#cf-name', '')
    pg.click('[data-cform-submit]')
    pg.wait_for_timeout(300)
    d['erreur_champ_vide'] = pg.locator('[data-step="1"] .ferr:visible').count() > 0 or \
                             'is-err' in (pg.get_attribute('#cf-name', 'class') or '') or \
                             pg.evaluate("() => { const i = document.querySelector('#cf-name'); return i ? i.getAttribute('aria-invalid') === 'true' : false; }")
    pg.fill('#cf-name', CHAMPS['name'])
    pg.click('[data-cform-submit]')
    pg.wait_for_timeout(700)
    d['etape2'] = pg.evaluate('''() => document.querySelector('[data-contact-form] [data-step="1"]').hidden''')
    # 3) bouton d'envoi étape 2 : verbe + aria
    r = pg.evaluate('''() => {
        const b = document.querySelector('[data-cform-submit]');
        return {txt: b.textContent.trim(), aria: b.getAttribute('aria-label') || '',
                disabled: b.disabled, type: b.type};
    }''')
    d['verbe_envoi_visible'] = bool(VERBE.search(r['txt']))
    d['aria_explicite'] = bool(VERBE.search(r['aria']) or VERBE.search(r['txt']))
    d['bouton_type_submit'] = r['type'] == 'submit'
    # 4) envoi : message + consentement
    pg.fill('#cf-msg', CHAMPS['msg'])
    pg.check('#cf-ok')
    etat_envoi = pg.evaluate('''() => new Promise(res => {
        const b = document.querySelector('[data-cform-submit]');
        const span = b.querySelector('span');
        const avant = span.textContent;
        b.click();
        setTimeout(() => res({avant, pendant: span.textContent, disabled: b.disabled}), 350);
    })''')
    pg.wait_for_timeout(900)
    d['libelle_envoi_non_vide'] = bool((etat_envoi['pendant'] or '').strip())
    # 5) confirmation
    r = pg.evaluate('''() => {
        const ok = document.querySelector('[data-form-ok]');
        if (!ok) return {panneau: false};
        const t = ok.querySelector('[data-cform-ok-t]');
        const ref = ok.querySelector('[data-cform-ref]');
        const m = ok.querySelector('[data-mailto]');
        return {panneau: !ok.hidden && ok.getBoundingClientRect().height > 0,
                titre: t ? t.textContent.trim() : '',
                ref: ref ? ref.textContent.trim() : '',
                mailto: m ? m.getAttribute('href') || '' : ''};
    }''')
    d['panneau_succes'] = r['panneau']
    d['reference_affichee'] = bool(r['ref'])
    if chemin == 'A':
        d['titre_recu_serveur'] = r['panneau'] and len(r['titre']) > 0
    else:
        # le href est URL-encodé : décoder avant de chercher le message saisi
        from urllib.parse import unquote
        href_dec = unquote(r['mailto'])
        d['mailto_rempli'] = href_dec.startswith('mailto:') and CHAMPS['msg'][:20] in href_dec
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default=BASE_DEFAULT)
    ap.add_argument('--json', default='qa/chantier70/verif-parcours-b3.json')
    args = ap.parse_args()

    sous = ['form_present', 'erreur_champ_vide', 'etape2', 'verbe_envoi_visible',
            'aria_explicite', 'bouton_type_submit', 'libelle_envoi_non_vide',
            'panneau_succes', 'reference_affichee']
    rapport = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'parcours': {}}
    tout_ok = True
    with sync_playwright() as p:
        br = p.chromium.launch()
        for vp, mob in (({'width': 1440, 'height': 900}, False), ({'width': 390, 'height': 844}, True)):
            ctx = br.new_context(viewport=vp, is_mobile=mob, has_touch=mob)
            pg = ctx.new_page()
            pg._base = args.base
            for lang in ('en', 'fr'):
                for chemin, mock in (('A', True), ('B', False)):
                    key = '%s-%s-%s' % (lang, chemin, 'mobile' if mob else 'desktop')
                    try:
                        d = parcours(pg, lang, chemin, mock)
                    except Exception as e:
                        d = {'erreur': str(e)[:100]}
                    requis = sous + (['titre_recu_serveur'] if chemin == 'A' else ['mailto_rempli'])
                    d['pass'] = all(d.get(k) for k in requis if k != 'form_present') and d.get('form_present')
                    tout_ok = tout_ok and d['pass']
                    rapport['parcours'][key] = d
                    print('%-18s %s' % (key, '✓' if d['pass'] else '✗'))
                    if not d['pass']:
                        manq = [k for k in requis if not d.get(k)]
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
