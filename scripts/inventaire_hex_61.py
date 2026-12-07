#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 61.1 — inventaire exhaustif des couleurs brutes de main.css.

Parse le CSS par blocs (accolades équilibrées) : chaque déclaration de
règle reçoit son sélecteur, sa section (commentaire englobant) ; les
blocs de définition de tokens (:root, [data-theme]) sont exclus. Puis
chaque valeur littérale de couleur (hex/rgb/rgba/hsl) est extraite.

Sortie : qa/chantier61/INVENTAIRE_HEX.md + inventaire.json.
"""
import json
import os
import re
from collections import defaultdict

CSS = "site/src/harch/assets/css/main.css"
OUT_DIR = "qa/chantier61"
os.makedirs(OUT_DIR, exist_ok=True)

COLOR_RE = re.compile(
    r"(#[0-9a-fA-F]{3}(?![0-9a-fA-F])|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{8}\b"
    r"|rgba?\(\s*[\d.]+%?\s*,\s*[\d.]+%?\s*,\s*[\d.]+%?[^)]*\)"
    r"|hsla?\([^)]*\))")


def normalize(color):
    c = color.strip().lower()
    if c.startswith("#"):
        if len(c) == 4:
            return "#%s%s%s" % (c[1] * 2, c[2] * 2, c[3] * 2)
        return c
    m = re.match(r"rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)"
                 r"\s*(?:,\s*([\d.]+)\s*)?\)", c)
    if m:
        r, g, b = (int(float(x)) for x in m.groups()[:3])
        a = float(m.group(4)) if m.group(4) is not None else 1.0
        if a == 0:
            return "transparent"
        if a == 1.0:
            return "#%02x%02x%02x" % (r, g, b)
        return "rgba(%d,%d,%d,%.2f)" % (r, g, b, a)
    return c


def strip_comments(css):
    """Retire les commentaires mais garde une table ligne→section."""
    lines = css.split("\n")
    section = "(préambule)"
    line_section = {}
    out = []
    in_block_comment = False
    for i, l in enumerate(lines, 1):
        code = l
        if in_block_comment:
            end = code.find("*/")
            if end == -1:
                line_section[i] = section
                out.append("")
                continue
            code = code[end + 2:]
            in_block_comment = False
        # retirer les commentaires restants (ligne ou ouverture)
        code = re.sub(r"/\*.*?\*/", "", code)
        opener = code.find("/*")
        if opener != -1:
            code = code[:opener]
            in_block_comment = True
        # commentaires de section (sur la ligne source, avant nettoyage)
        m = re.match(r"\s*/\*\s*-{2,}\s*(.+?)\s*-{2,}\s*\*/", l)
        if not m:
            m = re.match(r"\s*/\*\s*-{2,}(.+)", l)
            if m and m.group(1).strip().rstrip("- ").strip():
                m = (m.group(1).strip().rstrip("- ").strip(),)
            else:
                m = None
        if m:
            section = m[0][:64]
        line_section[i] = section
        out.append(code)
    return "\n".join(out), line_section


def main():
    css = open(CSS, encoding="utf-8").read()
    code, line_section = strip_comments(css)
    line_starts = [1] + [i + 2 for i, c in enumerate(code) if c == "\n"]

    # découpage en blocs top-level : sélecteur { déclarations }
    occurrences = []
    depth = 0
    buf_sel = ""
    buf_body_start = None
    i = 0
    n = len(code)
    line_no = 1
    # simple machine à états sur les caractères
    sel_buf = []
    body_stack = []  # [(sélecteur, profondeur_entrée)]
    body_start_line = {}
    cur = []
    pos_line = 1
    for idx, ch in enumerate(code):
        if ch == "\n":
            pos_line += 1
        elif ch == "{":
            sel = "".join(sel_buf).strip()
            sel_buf = []
            body_stack.append((sel, depth, pos_line))
            depth += 1
        elif ch == "}":
            if body_stack:
                sel, d0, ln = body_stack.pop()
                depth -= 1
                if depth == 0:
                    # bloc complet : extraire si pas un bloc token
                    body = code[idx - (pos_line - ln and 0):idx]  # inutilisé
                    block_start = ln
                    is_token = re.match(r"^(:root|\[data-theme[^\]]*\])"
                                        r"(\s*,\s*[^{]+)?$",
                                        " ".join(sel.split()))
                    # retrouver le texte du bloc : entre { et ce }
                    # (on rescane par regex sur le code source ci-dessous)
            else:
                depth = 0
        elif depth == 0 and ch not in " \t\r\n":
            sel_buf.append(ch)
        elif depth == 0:
            sel_buf.append(ch)

    # approche plus robuste : regex sur blocs complets
    occurrences = []
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", code):
        sel = " ".join(m.group(1).split())
        body = m.group(2)
        # ligne de début du bloc
        start_off = m.start(1)
        ln = code.count("\n", 0, start_off) + 1
        if re.match(r"^(:root|\[data-theme[^\]]*\])(\s*,\s*[^{]+)?$", sel):
            continue
        # at-rules (@media…) : le sélecteur interne est dans sel du
        # bloc imbriqué — le finditer ne gère pas l'imbrication ; on
        # traite les @media à part en scannant leurs blocs internes.
        section = line_section.get(min(ln, len(line_section)),
                                   "(?)") if line_section else "(?)"
        for dm in re.finditer(r"([a-z-]+)\s*:\s*([^;{}]+)", body):
            prop, val = dm.group(1), dm.group(2)
            for cm in COLOR_RE.finditer(val):
                occurrences.append({
                    "line": ln, "selector": sel[:90],
                    "section": section, "prop": prop,
                    "raw": cm.group(1),
                    "color": normalize(cm.group(1)),
                    "in_media": False,
                })

    # blocs DANS les @media : scanner chaque @media … { blocs }
    for mm in re.finditer(r"@media[^{]+\{", code):
        start = mm.end()
        depth = 1
        pos = start
        while pos < len(code) and depth:
            if code[pos] == "{":
                depth += 1
            elif code[pos] == "}":
                depth -= 1
            pos += 1
        inner = code[start:pos - 1]
        media_q = " ".join(mm.group(0).split())[:60]
        for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", inner):
            sel = " ".join(m.group(1).split())
            body = m.group(2)
            ln = code.count("\n", 0, mm.start() + m.start(1)) + 1
            if re.match(r"^(:root|\[data-theme[^\]]*\])", sel):
                continue
            section = line_section.get(ln, "(?)")
            for dm in re.finditer(r"([a-z-]+)\s*:\s*([^;{}]+)", body):
                prop, val = dm.group(1), dm.group(2)
                for cm in COLOR_RE.finditer(val):
                    occurrences.append({
                        "line": ln,
                        "selector": sel[:90],
                        "section": section, "prop": prop,
                        "raw": cm.group(1),
                        "color": normalize(cm.group(1)),
                        "in_media": True, "media": media_q,
                    })

    by_color = defaultdict(list)
    for o in occurrences:
        by_color[o["color"]].append(o)

    css_text = css
    token_defs = {}
    for m in re.finditer(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{3,8})\s*;",
                         css_text):
        token_defs.setdefault(normalize(m.group(2)),
                              []).append(m.group(1))

    with open(os.path.join(OUT_DIR, "INVENTAIRE_HEX.md"), "w",
              encoding="utf-8") as f:
        f.write("# Chantier 61.1 — Inventaire des couleurs brutes\n\n"
                "Couleurs littérales hors blocs de définitions de tokens "
                "dans `main.css` (blocs `:root` / `[data-theme]` exclus ; "
                "celles déjà référencées via `var()` comptent 0 fois ici)."
                "\n\n")
        f.write("**%d occurrences, %d couleurs distinctes, %d couleurs "
                "ayant un token de même valeur.**\n\n"
                % (len(occurrences), len(by_color),
                   sum(1 for c in by_color if c in token_defs)))
        f.write("| Couleur | Occ. | Token de même valeur | Sections "
                "concernées |\n|---|---|---|---|\n")
        for color, occs in sorted(by_color.items(),
                                  key=lambda kv: -len(kv[1])):
            tok = ", ".join(sorted(set(token_defs.get(color, [])))[:3]) \
                or "—"
            secs = "; ".join(sorted(set(o["section"][:36]
                                        for o in occs))[:3])
            f.write("| `%s` | %d | %s | %s |\n"
                    % (color, len(occs), tok, secs))

        f.write("\n## Détail par occurrence\n\n"
                "| Ligne | Couleur | Prop. | Sélecteur | Section | MQ? |\n"
                "|---|---|---|---|---|---|\n")
        for o in sorted(occurrences, key=lambda o: o["line"]):
            f.write("| %d | `%s` | %s | `%s` | %s | %s |\n"
                    % (o["line"], o["color"], o["prop"],
                       o["selector"][:58], o["section"][:38],
                       "oui" if o.get("in_media") else ""))

    json.dump({"occurrences": occurrences,
               "by_color": {k: len(v) for k, v in by_color.items()},
               "token_defs": token_defs},
              open(os.path.join(OUT_DIR, "inventaire.json"), "w"),
              ensure_ascii=False, indent=1)
    print("occurrences :", len(occurrences))
    print("couleurs distinctes :", len(by_color))
    print("avec token de même valeur :",
          sum(1 for c in by_color if c in token_defs))
    print("→ qa/chantier61/INVENTAIRE_HEX.md")


if __name__ == "__main__":
    main()
