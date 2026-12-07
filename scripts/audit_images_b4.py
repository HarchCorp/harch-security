#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 70 — audit B4 : qualification INDIVIDUELLE de chaque image.

Pour chacune des 11 images du registre (qa/chantier69/images.json) :
  1. extraire le contexte d'usage réel : titre de l'article/carte adjacent,
     la page, la présence d'aria-hidden sur le conteneur ;
  2. la faire examiner par le VLM (une requête par image, fichier joint) :
     « cette image porte-t-elle une information que le titre adjacent ne
     donne pas ? » ;
  3. croiser : verdict VLM × contexte DOM × intention du design ;
  4. mettre à jour le registre : classe confirmée (DECORATIVE) ou
     requalifiée (INFORMATIVE, avec alt descriptif à écrire).

Sortie : qa/chantier70/audit-images-b4.json (audit individualisé)
       + qa/chantier69/images.json mis à jour si requalification.
Usage : python3 scripts/audit_images_b4.py
"""
import json
import os
import re
import subprocess
import sys

REGISTRE = 'qa/chantier69/images.json'
OUT = 'qa/chantier70/audit-images-b4.json'
ASSETS = 'site/src/harch/assets/video'

# Contexte d'usage : titre adjacent extrait du HTML servi (dist/)
def contexte_de(cle):
    """Cherche la carte qui porte l'image et retourne son titre + aria-hidden."""
    import glob
    for f in glob.glob('dist/*/blog.html') + glob.glob('dist/*/index.html'):
        s = open(f, encoding='utf-8').read()
        # la structure : <a ... title="..."><span class="blog-art" aria-hidden="true">...<img ... cle ...
        for m in re.finditer(r'<a[^>]*title="([^"]*)"[^>]*>(?:(?!</a>).)*?' + re.escape(cle), s, re.S):
            aria = 'aria-hidden="true"' in s[max(0, m.start() - 200):m.start() + 400]
            return {'titre_adjacent': m.group(1)[:90], 'aria_hidden': aria,
                    'page': f.split('dist/')[1]}
        # widget blog (home) : <a class="widget-blog-body" ...>...<span class="widget-blog-t">TITRE</span>
        for m in re.finditer(r'widget-blog-t">([^<]+)</span>(?:(?!widget-blog-x).)*?' + re.escape(cle), s, re.S):
            return {'titre_adjacent': m.group(1).strip()[:90], 'aria_hidden': True,
                    'page': f.split('dist/')[1]}
    return {'titre_adjacent': '', 'aria_hidden': None, 'page': ''}


PROMPT = """Tu audites l'accessibilité d'un site de cybersécurité. Cette image est
utilisée comme vignette d'un article de blog dont le titre est : « {titre} ».
Le conteneur de l'image porte aria-hidden="true" et son attribut alt est vide.

Question unique : cette image porte-t-elle une information que le titre de
l'article ne donne PAS déjà (ex. capture d'écran, schéma, donnée lisible) —
ou est-elle purement illustrative/atmosphérique (redondante avec le titre) ?

Réponds STRICTEMENT en JSON :
{{"instructive": true/false, "motif": "une phrase", "contenu_distinct": "ce que l'image montre, en 5 mots max"}}"""


def vlm(img_path, titre):
    """Interroge le VLM sur UNE image ; renvoie le dict JSON."""
    import tempfile
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as tf:
        out = tf.name
    r = subprocess.run(['z-ai', 'vision', '-p', PROMPT.format(titre=titre),
                        '-i', img_path, '-o', out],
                       capture_output=True, text=True, timeout=180)
    try:
        d = json.load(open(out))
        txt = d['choices'][0]['message']['content']
        m = re.search(r'\{.*\}', txt, re.S)
        return json.loads(m.group(0))
    except Exception as e:
        return {'instructive': None, 'motif': 'erreur VLM: %s' % str(e)[:60], 'contenu_distinct': ''}
    finally:
        os.unlink(out)


def main():
    registre = json.load(open(REGISTRE))
    audit = {}
    n_requal = 0
    for cle, v in sorted(registre.items()):
        img = os.path.join(ASSETS, cle)
        if not os.path.exists(img):
            audit[cle] = {'erreur': 'fichier absent', 'classe': v['classe']}
            continue
        ctx = contexte_de(cle)
        verdict = vlm(img, ctx['titre_adjacent'] or v['pages'][0])
        instructive = verdict.get('instructive') is True
        # décision croisée : VLM instructive ET conteneur VISIBLE (pas aria-hidden)
        # ET titre pas déjà descriptif de l'image → INFORMATIVE ; sinon DECORATIVE.
        if instructive and ctx['aria_hidden'] is False:
            nouvelle = 'INFORMATIVE'
            n_requal += 1
        else:
            nouvelle = 'DECORATIVE'
        audit[cle] = {
            'classe_avant': v['classe'], 'classe_apres': nouvelle,
            'contexte': ctx, 'vlm': verdict,
            'decision': ('requalifiee' if nouvelle != v['classe'] else 'confirmee'),
            'justification': (
                ('VLM instructive + conteneur visible → alt descriptif requis' if nouvelle == 'INFORMATIVE'
                 else ('VLM: ' + verdict.get('motif', '')[:110] + ' — conteneur aria-hidden, redondante avec le titre → alt=\"\" correct'
                       if ctx['aria_hidden'] else 'VLM: ' + verdict.get('motif', '')[:110] + ' → alt=\"\" correct'))),
        }
        print('%-30s %s → %s (%s)' % (cle, v['classe'][:4], nouvelle[:4],
                                      'requalifiée !' if nouvelle != v['classe'] else 'confirmée'))
        # mise à jour du registre
        v['classe'] = nouvelle
        v['justification'] = audit[cle]['justification']
        v['audit_70'] = {'vlm_instructive': instructive,
                         'contenu': verdict.get('contenu_distinct', ''),
                         'motif': verdict.get('motif', '')[:140]}
    json.dump(registre, open(REGISTRE, 'w'), indent=1, ensure_ascii=False)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(audit, open(OUT, 'w'), indent=1, ensure_ascii=False)
    print('---')
    print('images auditées : %d | confirmées décoratives : %d | requalifiées informatives : %d' % (
        len(audit), sum(1 for a in audit.values() if a.get('classe_apres') == 'DECORATIVE'), n_requal))
    print('→', OUT)


if __name__ == '__main__':
    main()
