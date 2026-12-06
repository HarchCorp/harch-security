#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 61.3c — migration F3/F4 : voiles et hairlines translucides.

F3 : rgba(12,12,12,α) → rgba(var(--ink-rgb),α) — 59 occurrences.
F4 : rgba(238,233,229,α) → rgba(var(--ivory-rgb),α) — 41 occurrences.
Les encres brunes v23 (10,10,9 / 16,15,13 / 17,16,14 / 20,16,12 / …)
sont des variantes HISTORIQUES mesurées sur le référent : remplacées
par la base ink UNIQUEMENT si l'écart visuel est nul à l'alpha donné —
sinon conservées (règle 61). Ici : conservées (elles ne suivent PAS le
même dessein : ce sont des surfaces verdicts du scanneur, déjà couvertes
par --scan-* pour les états ; les autres restent brutes, documentées).

Le noir rgba(0,0,0,α) = OMBRES (box-shadow, text-shadow) : indépendant
du thème par nature (une ombre reste une ombre) — conservé, documenté.

Exclusions : data-URI (SVG encodés), blocs de définition de tokens.
"""
import re

CSS = "site/src/harch/assets/css/main.css"


def migrate(s):
    n_ink = n_ivo = 0
    out = []
    pos = 0
    rx_ink = re.compile(r"rgba\(12,\s*12,\s*12,\s*([\d.]+)\)")
    rx_ivo = re.compile(r"rgba\(238,\s*233,\s*229,\s*([\d.]+)\)")
    for m in re.finditer(r"rgba\((?:12,\s*12,\s*12|238,\s*233,\s*229)"
                         r",\s*[\d.]+\)", s):
        start = m.start()
        line_start = s.rfind("\n", 0, start) + 1
        line = s[line_start:s.find("\n", start)]
        # exclusions
        if "data:image" in line:
            continue
        before = s[max(0, start - 40):start]
        if re.search(r"--[\w-]+:\s*$", before):
            continue  # définition de token
        token = m.group(0)
        a = re.search(r",\s*([\d.]+)\)$", token).group(1)
        if token.startswith("rgba(12"):
            out.append((start, m.end(),
                        "rgba(var(--ink-rgb),%s)" % a))
            n_ink += 1
        else:
            out.append((start, m.end(),
                        "rgba(var(--ivory-rgb),%s)" % a))
            n_ivo += 1
    for start, end, new in reversed(out):
        s = s[:start] + new + s[end:]
    return s, n_ink, n_ivo


def main():
    s = open(CSS, encoding="utf-8").read()
    s, n_ink, n_ivo = migrate(s)
    open(CSS, "w", encoding="utf-8").write(s)
    print("F3 : %d voiles ink → var(--ink-rgb)" % n_ink)
    print("F4 : %d hairlines ivoire → var(--ivory-rgb)" % n_ivo)


if __name__ == "__main__":
    main()
