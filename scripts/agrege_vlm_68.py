#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 68 — agrégation des notes VLM des maquettes + comparaison 67 → 68."""
import json
import os
import re

notes67 = {}
for f in os.listdir('qa/chantier67/vlm'):
    d = json.load(open('qa/chantier67/vlm/' + f))
    m = re.search(r'(\d{1,2})[.,]?\d*\s*/\s*10', d['choices'][0]['message']['content'])
    if m:
        notes67[f[:-5]] = int(m.group(1))

notes68, defauts = {}, []
for f in sorted(os.listdir('qa/chantier68/vlm')):
    d = json.load(open('qa/chantier68/vlm/' + f))
    txt = d['choices'][0]['message']['content']
    name = f[:-5]
    m = re.search(r'(\d{1,2})[.,]?\d*\s*/\s*10', txt)
    notes68[name] = int(m.group(1)) if m else None
    m8 = re.search(r'8[\.\)]?\s*\*?\*?D[ÉE]FAUTS[^\n]*\n(.*?)(?=\n\s*\*?\*?9[\.\)]|\Z)', txt, re.S)
    if m8:
        for line in m8.group(1).strip().splitlines():
            line = re.sub(r'^\d+[\.\)]\s*', '', line.strip('-•* ').strip())
            if len(line) > 12:
                defauts.append((name, line[:170]))

print('=== NOTES VLM 68 (/10) — même grille que l\'audit 67 ===')
for k, v in notes68.items():
    print('%-22s %s' % (k, v))
vals = [v for v in notes68.values() if v]
moy68 = sum(vals) / len(vals)
print('moyenne 68 : %.1f (min %d, max %d)  |  moyenne 67 : %.1f' % (
    moy68, min(vals), max(vals), sum(notes67.values()) / len(notes67)))

# comparaison par paire équivalente (avant = pages réelles, après = maquettes)
paires = [('home-dark', 'en-index-dark'), ('home-light', 'en-contact-light'),
          ('home-mobile', 'en-index-mobile-dark'), ('technique-dark', 'en-pqc-scan-dark'),
          ('technique-mobile', 'en-pqc-scan-mobile-dark')]
print('\n=== PAIRES AVANT (67) → APRÈS (68, maquettes) ===')
for ap, av in paires:
    print('%-20s %d → %-18s %d' % (av, notes67.get(av, '?'), ap, notes68.get(ap, '?')))

print('\n=== DÉFAUTS RELEVÉS SUR LES MAQUETTES (à corriger avant 69) ===')
for name, d in defauts:
    print('  [%s] %s' % (name, d[:150]))

json.dump({'notes': notes68, 'moyenne': moy68, 'defauts': defauts},
          open('qa/chantier68/vlm-agrege.json', 'w'), indent=1, ensure_ascii=False)
print('\n→ qa/chantier68/vlm-agrege.json')
