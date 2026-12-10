#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — extraction des défauts (point 8) par capture."""
import json
import re

d = json.load(open('/home/z/my-project/qa/chantier92/vlm_synthese.json'))
for name, txt in sorted(d['design'].items()):
    # find section 8 (défauts) up to section 9
    m = re.search(r'8\.\s*D[ÉE]FAUTS[^\n]*:?\s*(.*?)(?=\n\s*9\.|\Z)', txt, re.S)
    block = m.group(1).strip() if m else '(section 8 introuvable)'
    # compress whitespace
    block = re.sub(r'\n\s+', ' | ', block)[:600]
    print('### %-26s' % name)
    print(block)
    print()
