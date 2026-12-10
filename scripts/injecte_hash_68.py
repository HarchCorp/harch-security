#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 68 — empreintes vérifiables dans les maquettes (v2).

L'auto-référence exacte (sha256 du fichier affiché dans le fichier) n'a pas de
point fixe calculable. Définition retenue, conforme à l'esprit de la spec §3
(« une donnée, pas un motif ») :

  * valeur affichée = SHA-256 du contenu NORMALISÉ, c'est-à-dire du fichier
    dans lequel tous les champs d'empreinte sont neutralisés (remplacés par
    des marqueurs de longueur identique) ;
  * trame du hero (home) = SHA-256 de la section hero elle-même normalisée ;
  * la vérification est automatisée par ce même script en mode « verify » :
    il neutralise les champs, recalcule et compare. Une empreinte affichée
    qui ne correspond pas à son contenu est un défaut détectable.

Marqueurs : 64 zéros pour la trame hero, 16 zéros pour les champs 16 hex
(kicker, divider, footer).
"""
import hashlib
import re
import sys

SRC = 'qa/chantier68/maquettes'
MARK_T = '0' * 64
MARK_H = '0' * 16


def normaliser(html):
    """Remplace toutes les valeurs d'empreinte par les marqueurs."""
    html = re.sub(r'\b[0-9a-f]{64}\b', MARK_T, html)
    html = re.sub(r'\b[0-9a-f]{16}\b', MARK_H, html)
    return html


def empreintes(path):
    """Calcule les empreintes du fichier neutralisé (sans l'écrire)."""
    norm = normaliser(open(path).read())
    h16 = hashlib.sha256(norm.encode()).hexdigest()[:16]
    m = re.search(r'<section class="hero">(.*?)</section>', norm, re.S)
    h_trame = hashlib.sha256(m.group(0).encode()).hexdigest() if m else None
    return h16, h_trame


def injecter(path):
    """Écrit le fichier avec les empreintes réelles du contenu normalisé."""
    html = open(path).read()
    h16, h_trame = empreintes(path)
    out = normaliser(html).replace(MARK_T, h_trame or h16 * 4).replace(MARK_H, h16)
    if out != html:
        open(path, 'w').write(out)
    return h16, (h_trame[:16] if h_trame else None)


def verifier(path):
    """Le fichier affiche-t-il exactement les empreintes de son contenu ?"""
    html = open(path).read()
    h16, h_trame = empreintes(path)
    return (h16 in html and (h_trame is None or h_trame in html)), h16, h_trame


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'inject'
    for name in ('home', 'technique', 'produit', 'composants'):
        p = '%s/%s.html' % (SRC, name)
        if mode == 'verify':
            ok, h16, ht = verifier(p)
            print('%-12s %s champ16=%s trame=%s' % (
                name, '✓ CONFORME' if ok else '✗ NON CONFORME', h16, (ht[:16] if ht else '—')))
        else:
            h16, ht = injecter(p)
            print('%-12s injecté champ16=%s trame=%s' % (name, h16, ht))
