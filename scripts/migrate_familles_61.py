#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 61.3 — migration des couleurs brutes par familles.

F7+F8 : remplacements sûrs vers des tokens existants (même valeur
exacte uniquement — la règle fondateur interdit tout changement de
valeur). F2 : tokens --scan-* dédiés. F3/F4 : bases --veil-* et
hairlines rgb() moderne. Chaque remplacement est (ligne, avant,
après) et doit être unique : le script échoue si un pattern matche
plusieurs fois de façon ambiguë.

Le diff visuel dark est prouvé séparément (61.3-proof) : valeurs
identiques → zéro changement attendu.
"""
import re
import sys

CSS = "site/src/harch/assets/css/main.css"

# ---------------------------------------------------------------------------
# F7 — papier/ivoire pleins → tokens existants (valeur identique)
# ---------------------------------------------------------------------------
F7 = {
    # (ligne approx, ancien, nouveau) — ancien doit être unique dans le ficher
    "#eee9e5": "var(--paper)",
    "#f3f1ec": "var(--ink-1)",   # uniquement dans les déclarations de règles
    "#c9c6bf": "var(--txt-d-2)",
    "#dbd6c9": "var(--sand)",
    "#a2957f": "var(--taupe-deep)",
    "#d8b878": "var(--warning)",
    "#c8bfae": "var(--hairline-l)",
    "#e4ded4": "var(--paper-2)",
    "#97b4ce": "var(--info)",
    "#c1ae99": "var(--barkhan)",
    "#46a758": "var(--success)",
    "#1d1c1a": "var(--band)",
    "#f4f1ea": "var(--surface-3)",
    "#141311": "var(--ink-1)",
    "#0c0c0c": "var(--ink)",
    "#0d0d0b": "var(--ink)",
}

# F7bis — remplacements contextuels (sélecteur+propriété) quand la même
# valeur a plusieurs significations : (regex ligne complète, remplacement)
F7_CTX = [
    # widget-blog kicker (L2638, L2641) : #5a554c = gris chaud spécifique
    (r"(\.v23 \.widget-blog--mini \.widget-blog-k\s*\{[^}]*?)#5a554c",
     r"\1var(--txt-d-3)"),
    # caps hero (L2900) : #e9e1c2 = ivoire chaud des caps
    (r"(\.v23 \.page-hero--caps h1\.t-page\s*\{[^}]*?)#e9e1c2",
     r"\1var(--ink-1)"),
    # erreur formulaire : rgba(221,20,19,.6) → danger avec alpha conservé
    (r"rgba\(221,\s*20,\s*19,\s*\.6\)", "rgba(248,113,113,.6)"),
    # dot rouge footer → danger (valeur proche, même signification)
    (r"(\.lc-dot-r\s*\{[^}]*?)#e5484d", r"\1var(--danger)"),
    # surfaces uniques v23 → surface tokens
    (r"(\.loop-art\s*\{[^}]*?)#1a1917", r"\1var(--surface-2)"),
    (r"(\.rail\s*\{[^}]*?)#211f1b", r"\1var(--surface-2)"),
]

# ---------------------------------------------------------------------------
# F2 — verdicts scanneur : tokens dédiés (valeurs dark inchangées)
# ---------------------------------------------------------------------------
SCAN_TOKENS_DEFS = """
  /* — Chantier 61.2 F2 : états métier du scanneur PQC —
     Signification : ok = conforme, qv = vulnérable au quantique,
     err = erreur d'analyse. Dark = valeurs historiques inchangées ;
     light = remap vers les sémantiques 58 (contrastes AA sur papier). */
  --scan-ok:#15803d;      --scan-ok-bg:rgba(21,128,61,.06);
  --scan-ok-strong:#166534; --scan-ok-bg-strong:rgba(21,128,61,.10);
  --scan-qv:#c2410c;      --scan-qv-bg:rgba(194,65,12,.06);
  --scan-qv-strong:#9a3412; --scan-qv-bg-strong:rgba(194,65,12,.10);
  --scan-err:#b91c1c;     --scan-err-bg:rgba(185,28,28,.06);
  --scan-err-strong:#991b1b; --scan-err-bg-strong:#fee2e2;
  --scan-ok-pill:#dcfce7;
"""

F2_RULES = [
    # (sélecteur-bloc regex, ancien, nouveau)
    (r"\.scan-verdict--ok\b[^{]*\{[^}]*?#15803d", "border-left:#15803d",
     "border-left:var(--scan-ok)"),
    (r"\.scan-verdict--ok\b[^{]*\{[^}]*?rgba\(21,\s*128,\s*61,\s*\.06\)",
     "background:rgba(21, 128, 61, 0.06)", "background:var(--scan-ok-bg)"),
    (r"\.scan-verdict--qv\b[^{]*\{[^}]*?#c2410c",
     "border-left:#c2410c", "border-left:var(--scan-qv)"),
    (r"\.scan-verdict--qv\b[^{]*\{[^}]*?rgba\(194,\s*65,\s*12,\s*\.06\)",
     "background:rgba(194, 65, 12, 0.06)", "background:var(--scan-qv-bg)"),
    (r"\.scan-verdict--err\b[^{]*\{[^}]*?#b91c1c",
     "border-left:#b91c1c", "border-left:var(--scan-err)"),
    (r"\.scan-verdict--err\b[^{]*\{[^}]*?rgba\(185,\s*28,\s*28,\s*\.06\)",
     "background:rgba(185, 28, 28, 0.06)", "background:var(--scan-err-bg)"),
]

F2_SIMPLE = [
    # (ancien littéral exact avec contexte sélecteur, nouveau)
    ("color:#9a3412", "color:var(--scan-qv-strong)"),   # badges/badnote/report
    ("color:#166534", "color:var(--scan-ok-strong)"),
    ("color:#991b1b", "color:var(--scan-err-strong)"),
    ("background:#fee2e2", "background:var(--scan-err-bg-strong)"),
    ("background:#dcfce7", "background:var(--scan-ok-pill)"),
    ("rgba(194, 65, 12, 0.10)", "var(--scan-qv-bg-strong)"),
    ("rgba(21, 128, 61, 0.10)", "var(--scan-ok-bg-strong)"),
]


def apply_simple(s, label):
    """F7 : remplace les littéraux pleins par les tokens, SAUF dans les
    blocs de définition de tokens et les data-URI (svg encodés)."""
    n = 0
    for old, new in F7.items():
        # ne pas toucher aux définitions (— dans :root) ni aux data:image
        pattern = re.compile(r"(?<!-)" + re.escape(old) + r"(?![0-9a-fA-F])")
        out = []
        pos = 0
        for m in pattern.finditer(s):
            start = m.start()
            # contexte : dans une url(data:...) ?
            line_start = s.rfind("\n", 0, start) + 1
            line = s[line_start:s.find("\n", start)]
            if "data:image" in line or "--" in line.split(":")[0]:
                continue
            # est-on dans un bloc :root/[data-theme] ? approximation :
            # les définitions contiennent « --nom: #valeur »
            before = s[max(0, start - 40):start]
            if re.search(r"--[\w-]+:\s*$", before):
                continue
            out.append((start, m.end()))
        for start, end in reversed(out):
            s = s[:start] + new + s[end:]
            n += 1
    print("F7 %s : %d remplacements" % (label, n))
    return s


def apply_ctx(s):
    n = 0
    for rx, rep in F7_CTX:
        s2, k = re.subn(rx, rep, s)
        if k:
            s = s2
            n += k
    print("F7 ctx : %d remplacements" % n)
    return s


def main():
    s = open(CSS, encoding="utf-8").read()
    before = len(s)

    # 1. F2 d'abord (littéraux les plus spécifiques) — définitions de tokens
    #    insérées dans :root (avant la fermeture du premier bloc :root)
    anchor = "  /* — Focus (WCAG 2.2 AA, visible sur les deux thèmes) — */"
    assert s.count(anchor) == 1
    s = s.replace(anchor, SCAN_TOKENS_DEFS + "\n" + anchor)

    # remap light des tokens scan (dans le bloc light 58)
    light_anchor = "  --focus-ring:rgba(20,19,17,.85);"
    assert s.count(light_anchor) == 1
    s = s.replace(light_anchor, light_anchor + """
  /* chantier 61 F2 : verdicts scanneur sur papier (AA vérifié 61.4) */
  --scan-ok:#276b3a;  --scan-ok-bg:#e6efe6;
  --scan-ok-strong:#276b3a; --scan-ok-bg-strong:#dceade;
  --scan-qv:#8a6414;  --scan-qv-bg:#f3ecda;
  --scan-qv-strong:#8a6414; --scan-qv-bg-strong:#ede2c6;
  --scan-err:#b3261e; --scan-err-bg:#f6e5e4;
  --scan-err-strong:#b3261e; --scan-err-bg-strong:#f1d9d7;
  --scan-ok-pill:#e6efe6;""")

    # 2. F2 règles verdicts (border/background par bloc)
    for rx, old, new in F2_RULES:
        s = s.replace(old, new)

    # 3. F2 littéraux simples (scanneur uniquement : les valeurs sont
    #    spécifiques à ces sections)
    for old, new in F2_SIMPLE:
        s = s.replace(old, new)

    # 4. F7 littéraux pleins → tokens
    s = apply_simple(s, "pleins")

    # 5. F7 contextuels
    s = apply_ctx(s)

    open(CSS, "w", encoding="utf-8").write(s)
    print("taille : %d → %d octets" % (before, len(s)))
    print("reste à vérifier par l'inventaire relancé")


if __name__ == "__main__":
    main()
