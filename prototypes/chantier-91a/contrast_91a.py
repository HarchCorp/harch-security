#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""contrast_91a.py — Chantier 91A : batterie de contrastes WCAG des 3 directions.
Les tokens des trois systèmes, vérifiés au build — la même rigueur que le chantier 90
mesurait Palantir (16.18:1). Cible : titres ≥ 10:1, corps ≥ 7:1, méta ≥ 4.5:1."""
import json


def lum(hexv):
    h = hexv.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    def f(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(fg, bg):
    l1, l2 = lum(fg), lum(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def blend(fg_hex, alpha, bg_hex):
    """Coupe l'alpha : le texte rgba() sur fond opaque → couleur effective."""
    fh = fg_hex.lstrip("#")
    bh = bg_hex.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(fh[i:i + 2], 16) * alpha + int(bh[i:i + 2], 16) * (1 - alpha)
        out.append(int(round(c)))
    return "#%02x%02x%02x" % tuple(out)


import re


def read_tokens(css_path):
    """Lit les tokens :root réels du CSS livré — jamais de valeurs recopiées."""
    css = open(css_path).read()
    m = re.search(r":root\s*{([^}]+)}", css)
    toks = {}
    for name, val in re.findall(r"--([a-z0-9-]+):\s*(#[0-9A-Fa-f]{6})", m.group(1)):
        toks[name] = val
    return toks


DIRECTIONS = {
    "A — LEDGER (paper)": read_tokens("assets/css/ledger.css"),
    "B — INSTRUMENT (night)": read_tokens("assets/css/instrument.css"),
    "C — ATHENAEUM (board)": read_tokens("assets/css/athenaeum.css"),
}

# hairline alpha ~14-16% sur fond : texte méta sur filet invisible — pas pertinent.
# Les couples exigés :
COUPLES = [
    ("ink-1 (titres) sur surface-0", "ink-1", "surface-0", 10.0, 12.0),
    ("ink-2 (corps) sur surface-0", "ink-2", "surface-0", 7.0, 9.0),
    ("ink-3 (méta mono) sur surface-0", "ink-3", "surface-0", 4.5, 6.0),
    ("accent (marqueurs) sur surface-0", "accent", "surface-0", 3.0, 4.5),
]

all_ok = True
rows = []
for name, toks in DIRECTIONS.items():
    print("== %s ==" % name)
    for label, fg, bg, minr, target in COUPLES:
        r = ratio(toks[fg], toks[bg])
        ok = r >= minr
        all_ok = all_ok and ok
        flag = "PASS" if ok else "FAIL"
        tgt = "· cible AA" if r >= target else ("· AAA" if r >= 7 else "")
        print("   %-38s %6.2f:1  %s %s" % (label, r, flag, tgt))
        rows.append({"direction": name, "pair": label, "ratio": round(r, 2),
                     "min": minr, "ok": ok})

# Palantir mesuré au chantier 90 : 16.18:1 — la référence de rigueur.
print()
print("Référence Palantir (chantier 90, mesurée) : 16.18:1 — bichromie #FFFFFF/#1E2124.")
print("Résultat batterie : %s (%d/%d couples)" % ("PASS" if all_ok else "FAIL",
                                                  sum(1 for r in rows if r["ok"]), len(rows)))
json.dump(rows, open("contrast_91a.json", "w"), indent=1)
raise SystemExit(0 if all_ok else 1)
