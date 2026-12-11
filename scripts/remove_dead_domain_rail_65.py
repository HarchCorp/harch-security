#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 65.1 — suppression du code mort domain_rail, preuves à l'appui.

Périmètre prouvé mort (audit 65.1) :
  1. template.py : fonction domain_rail() — 0 appel direct (grep dépôt),
     0 appel dynamique (aucun getattr/exec/eval ; imports T.* tous
     énumérés : build_v4/pqc/site n'utilisent que les symboles importés,
     jamais T.domain_rail).
  2. main.css : blocs dont TOUS les sélecteurs référencent exclusivement
     .dcard* ou .rail* (SAUF .loop-strip[data-rail] et .xp-rail*, vivants).
     Les règles à sélecteurs MIXTES (ex. ".dcard:hover .card-more" où
     .card-more a des émetteurs vivants) ne meurent QUE si .dcard est mort :
     un sélecteur descendant ne matche jamais si l'ancêtre n'existe plus —
     suppression sûre de la règle ENTIÈRE.
  3. main.js : CONSERVÉ — [data-rail] a un 2e émetteur vivant (loop_strip,
     incident-response), nav=null est géré (if (!nav) return).
  4. Invariant documenté : #0b0a09 n'existe que dans ".v23 .dcard" →
     l'inventaire couleurs passera de 129 à 128 (justifié, trace au rapport).

Garde-fous : le script affiche chaque bloc supprimé, compte les octets,
et échoue si un sélecteur à supprimer contient xp-rail/loop-/data-rail.
"""
import re

TPL = 'site/src/harch/template.py'
CSS = 'site/src/harch/assets/css/main.css'


def is_dead_selector(sel):
    """Sélecteur mort ssi : contient .dcard* ou .rail* ET ni xp-rail ni loop-."""
    if 'xp-rail' in sel or 'loop-' in sel:
        return False
    if '[data-rail]' in sel:  # sélecteur d'attribut : partagé (loop-strip)
        return False
    return bool(re.search(r'\.dcard|\.rail(?!-strip)', sel))


def main():
    # --- 1. template.py : retirer la fonction entière ---
    src = open(TPL).read()
    lines = src.split('\n')
    start = next(i for i, l in enumerate(lines) if l.startswith('def domain_rail'))
    end = next(i for i in range(start + 1, len(lines))
              if lines[i].startswith('def ') or lines[i].startswith('# ---'))
    func = '\n'.join(lines[start:end])
    assert 'DOM_IMG' in func and 'dcard' in func, 'fonction inattendue'
    del lines[start:end]
    open(TPL, 'w').write('\n'.join(lines))
    print('template.py : domain_rail() retirée (%d lignes, %d octets)' % (end - start, len(func)))

    # --- 2. main.css : retirer les blocs morts ---
    css = open(CSS).read()
    removed_blocks = []

    def strip_block(m):
        sel, body = m.group(1), m.group(2)
        # un bloc meurt si TOUS ses sélecteurs (séparés par ,) sont morts
        parts = [p for p in sel.split(',')]
        if parts and all(is_dead_selector(p) for p in parts):
            removed_blocks.append(sel.strip().replace('\n', ' '))
            return ''
        return m.group(0)

    new_css = re.sub(r'([^{}]+)\{([^{}]*)\}', strip_block, css)
    # nettoyer les lignes vides multiples créées + commentaires orphelins
    new_css = re.sub(r'\n{3,}', '\n\n', new_css)
    # commentaires de section devenus orphelins (plus aucune règle après eux
    # avant le prochain commentaire) :
    new_css = re.sub(r'\n(/\* -+ [^*]+ -+ \*/)\n+(?=/\* )', '\n', new_css)
    open(CSS, 'w').write(new_css)
    print('main.css : %d blocs retirés (%d octets → %d, -%d)' % (
        len(removed_blocks), len(css), len(new_css), len(css) - len(new_css)))
    for b in removed_blocks:
        print('   retiré :', b[:76])

    # --- 3. invariants ---
    assert 'xp-rail' not in ''.join(removed_blocks)
    assert 'domain_rail' not in open(TPL).read()
    # .rail (le conteneur scroll) : le loop-strip utilise data-rail mais a-t-il
    # besoin de la règle .rail ? NON : loop-strip a ses propres règles .loop-strip.
    # Vérif : .loop-strip existe toujours :
    assert '.loop-strip' in new_css
    print('invariants OK (xp-rail/loop-strip intacts, fonction absente)')


if __name__ == '__main__':
    main()
