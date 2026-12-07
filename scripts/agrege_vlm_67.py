#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 67 — agrégation des analyses VLM (notes + défauts récurrents)."""
import json
import os
import re
from collections import Counter

notes, defauts = {}, []
for f in sorted(os.listdir('qa/chantier67/vlm')):
    d = json.load(open('qa/chantier67/vlm/' + f))
    txt = d['choices'][0]['message']['content']
    name = f[:-5]
    m = re.search(r'(\d{1,2})[.,]?\d*\s*/\s*10', txt)
    notes[name] = int(m.group(1)) if m else None
    # section 8 : tolerate "**8. DÉFAUTS PRÉCIS**" bold-markdown headers
    m8 = re.search(r'8[\.\)]\s*D[ÉE]FAUTS[^\n]*\n(.*?)(?=\n\s*9[\.\)]|\Z)', txt, re.S)
    if m8:
        for line in m8.group(1).strip().splitlines():
            line = line.strip('-•* ').strip()
            # numérotation "1. " ou "- "
            line = re.sub(r'^\d+[\.\)]\s*', '', line).strip()
            if len(line) > 12:
                defauts.append((name, line[:170]))

print('=== NOTES VLM (/10) ===')
for k, v in notes.items():
    print('%-28s %s' % (k, v if v else '?'))
vals = [v for v in notes.values() if v]
worst = min(notes, key=lambda k: notes[k] or 10)
print('moyenne : %.1f | min %d (%s) | max %d' % (sum(vals) / len(vals), min(vals), worst, max(vals)))

print('\n=== DÉFAUTS : THÈMES RÉCURRENTS ===')
themes = Counter()
for name, d in defauts:
    dl = d.lower()
    for t, kw in [
        ('hiérarchie/poids', ['hiérarch', 'poids', 'domin', 'guidage']),
        ('densité/mur de texte', ['densit', 'mur de texte', 'texte massif', 'trop de texte', 'aération', 'aéré', 'serré']),
        ('typographie', ['typograph', 'police', 'taille de texte', 'interlignage', 'casse']),
        ('contraste/lisibilité', ['contraste', 'lisible', 'lisibilité', 'visibilité']),
        ('alignement/grille', ['align', 'grille', 'flottant', 'désalign', 'décal']),
        ('CTA', ['cta', 'bouton', "appel à l'action"]),
        ('espacement/padding', ['padding', 'espac', 'marge', 'écart']),
        ('incohérence', ['incohéren', 'disparat', 'hétérog', 'uniformis']),
        ('vide/sparse', ['vide', 'sparse', 'creux']),
    ]:
        if any(k in dl for k in kw):
            themes[t] += 1
for t, n in themes.most_common():
    print('%-24s %d' % (t, n))

print('\n=== EXTRAITS MARQUANTS (dédupliqués) ===')
seen = set()
shown = 0
for name, d in defauts:
    key = d[:35]
    if key in seen:
        continue
    seen.add(key)
    shown += 1
    if shown <= 14:
        print('  [%s] %s' % (name.replace('en-', '').replace('-dark', ''), d[:150]))

# sauvegarde brute pour le rapport
json.dump({'notes': notes, 'defauts': defauts},
          open('qa/chantier67/vlm-agrege.json', 'w'), indent=1, ensure_ascii=False)
print('\n→ qa/chantier67/vlm-agrege.json')
