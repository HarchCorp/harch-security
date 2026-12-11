#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — extraction des notes et défauts depuis la synthèse VLM."""
import json
import re

d = json.load(open('/home/z/my-project/qa/chantier92/vlm_synthese.json'))
print('=== NOTES /10 (grille design) ===')
scores = {}
for name, txt in d['design'].items():
    m = re.findall(r'(\d+(?:[.,]\d+)?)\s*/\s*10', txt)
    scores[name] = float(m[-1].replace(',', '.')) if m else None
    print('%-28s %s' % (name, m[-1] if m else 'aucune note'))
vals = [v for v in scores.values() if v is not None]
if vals:
    print('moyenne: %.2f | min: %.1f | max: %.1f | n=%d' % (
        sum(vals) / len(vals), min(vals), max(vals), len(vals)))

print()
print('=== LECTURE À FROIDE (pages argent) ===')
for name, txt in d['froide'].items():
    print('---', name, '---')
    print(txt[:400])
    print()
