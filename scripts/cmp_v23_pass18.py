#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cmp_v23_pass18.py — VLM comparison our capture vs reference, 8 views.
Writes qa/v23/cmp18-<view>.json and prints a fidelity summary.
Reproduces the pass-1..8 protocol (strict side-by-side audit, FIDÉLITÉ: NN%).
"""
import json, os, re, subprocess, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # harch-security/
QA = os.path.join(BASE, "qa", "v23")
UP = os.path.join(os.path.dirname(BASE), "upload")

VIEWS = [
    ("home-hero",     "655ff626-bd95-4009-b491-fba19f22244d.webp"),
    ("home-vision",   "b45d8d02-8c63-4aae-9e91-279c297e1d5f.webp"),
    ("home-join",     "4c0fef44-b3da-4116-850b-230515ef72f8.webp"),
    ("home-contact",  "ae4edcf9-c144-46fd-9441-bd048a4def56.webp"),
    ("autonomy",      "75c6af23-fbf5-4cc3-be38-952e813de38c.webp"),
    ("capabilities",  "e9f8d46d-baa7-46c9-8b03-c6ac139c2a14.webp"),
    ("products-rail", "1c5ce7ef-dd75-488a-bf0e-2150709c5447.webp"),
    ("blog",          "addddd3e-7d0f-4c1f-adab-5e5fa5112c9b.webp"),
]

PROMPT = (
    "Tu es un auditeur de fidélité visuelle, strict mais honnête. "
    "L'image 1 est l'implémentation Harch Security ; l'image 2 est la référence harmattan.ai "
    "(vue « %s », même position de page). "
    "Compare la SIMILARITÉ VISUELLE globale : composition, échelle et casse typographique, "
    "palette, imagerie, composants et chrome de navigation — pas le contenu textuel "
    "(vocabulaire/produits différent par construction, ne compte pas comme écart). "
    "Donne les 3 écarts résiduels les plus importants, numérotés, chacun avec sa sévérité "
    "(majeure/moyenne/faible), en français, terne et précis. "
    "Termine STRICTEMENT par la ligne « FIDÉLITÉ: NN%% »."
)

def run(view, ref_file):
    ours = os.path.join(QA, view + ".png")
    ref = os.path.join(UP, ref_file)
    out = os.path.join(QA, "cmp18-%s.json" % view)
    cmd = ["z-ai", "vision", "-p", PROMPT % view, "-i", ours, "-i", ref, "-o", out]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        print("FAIL", view, r.stderr[:200]); return None
    try:
        content = json.load(open(out, encoding="utf-8"))["choices"][0]["message"]["content"]
    except Exception as e:
        print("PARSE FAIL", view, e); return None
    m = re.search(r"FID[ÉE]LIT[ÉE][:\s]+(\d+)\s*%", content)
    return (m.group(1) if m else "?", content)

if __name__ == "__main__":
    only = sys.argv[1:] or None
    scores = {}
    for view, ref_file in VIEWS:
        if only and view not in only:
            continue
        res = run(view, ref_file)
        if res:
            scores[view] = int(res[0]) if res[0].isdigit() else 0
            print("=== %s : %s%% ===" % (view, res[0]))
            print(res[1].strip()[:900], "\n")
    if scores:
        avg = sum(scores.values()) / len(scores)
        print("MOYENNE pass 9 : %.1f%%  (%s)" % (avg, scores))
