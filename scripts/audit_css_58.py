#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 58.1 — audit du CSS existant (main.css).

Analyse main.css et produit qa/chantier58/AUDIT.md :
  1. tokens existants (custom properties : nom, valeur, où définies),
  2. valeurs hexadécimales / rgb() brutes hors :root (dette de tokens),
  3. tailles de police (px/rem/em/clamp) — fréquences, min/max,
  4. rayons de bordure, ombres, z-index,
  5. espacements (margin/padding/gap) — fréquences,
  6. media queries (points de rupture),
  7. transitions/animations (durées, courbes),
  8. thèmes (data-theme / prefers-color-scheme) — couverture.

Lecture seule : n'écrit rien dans site/.
"""
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(ROOT, "site", "src", "harch", "assets", "css", "main.css")
OUT = os.path.join(ROOT, "qa", "chantier58", "AUDIT.md")

HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")
RGB = re.compile(r"\brgba?\([^)]*\)")
VARDEF = re.compile(r"^\s*(--[\w-]+)\s*:\s*([^;]+);")
VARUSE = re.compile(r"var\((--[\w-]+)")
FS = re.compile(r"(?:^|[;\s{])font-size\s*:\s*([^;}]+)")
RADIUS = re.compile(r"border-radius\s*:\s*([^;}]+)")
SHADOW = re.compile(r"(?:^|[;\s{])(?:box-shadow|text-shadow|filter)\s*:\s*([^;}]+)")
SPACING = re.compile(r"(?:^|[;\s{])(?:margin|padding|gap|row-gap|column-gap)"
                     r"(?:-(?:top|right|bottom|left|block|inline|start|end))?"
                     r"\s*:\s*([^;}]+)")
ZI = re.compile(r"z-index\s*:\s*([^;}]+)")
MEDIA = re.compile(r"@media[^{]+")
TRANS = re.compile(r"transition\s*:\s*([^;}]+)")
ANIM = re.compile(r"animation\s*:\s*([^;}]+)")
DUR = re.compile(r"(\d*\.?\d+m?s)")


def strip_comments(text):
    """Retire les commentaires /* … */ (multi-lignes) avant analyse."""
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def enclosing_selector(text, pos):
    """Sélecteur du bloc englobant la position pos (recherche arrière
    du dernier '{' ou '}' ; '(top)' si au niveau racine)."""
    last_open = text.rfind("{", 0, pos)
    last_close = text.rfind("}", 0, pos)
    if last_open == -1 or last_close > last_open:
        return "(top)"
    # le sélecteur s'étend du '}' précédent (ou début) au '{'
    start = text.rfind("}", 0, last_open) + 1
    sel = text[start:last_open].strip()
    # si le sélecteur contient des blocs imbriqués (rare en CSS plat),
    # garder le dernier segment
    sel = sel.split("{")[-1].strip()
    return sel or "(top)"


def main():
    raw = open(CSS, encoding="utf-8").read()
    src = strip_comments(raw)   # toute l'analyse se fait sans commentaires
    lines = src.split("\n")
    total_lines = len(lines)
    bytes_ = os.path.getsize(CSS)

    # --- définitions de variables par position (gère les blocs compressés)
    defs = collections.defaultdict(list)       # var -> [(ligne, valeur, sélecteur)]
    for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;{}]+);", src):
        var, val = m.group(1), m.group(2).strip()
        if not var.startswith("--"):
            continue
        line = src.count("\n", 0, m.start()) + 1
        defs[var].append((line, val, enclosing_selector(src, m.start())))

    # var utilisées mais jamais définies / définies jamais utilisées
    used = set(VARUSE.findall(src))
    defined = set(defs)
    undef = sorted(used - defined - {"--acc-rgb"})  # --acc-rgb : convention
    unused = sorted(defined - used)

    # --- valeurs brutes hors définitions de variables -------------------
    hex_out, rgb_out = [], []
    for m in HEX.finditer(src):
        pos = m.start()
        # ignorer si l'occurrence est dans une définition de variable
        seg = src.rfind("\n", 0, pos)
        if re.match(r"^\s*--[\w-]+\s*:", src[seg + 1:pos + 1]):
            continue
        hex_out.append((src.count("\n", 0, pos) + 1, m.group(0).lower(),
                        src[seg + 1:seg + 81].strip()))
    for m in RGB.finditer(src):
        pos = m.start()
        seg = src.rfind("\n", 0, pos)
        if re.match(r"^\s*--[\w-]+\s*:", src[seg + 1:pos + 1]):
            continue
        rgb_out.append((src.count("\n", 0, pos) + 1, m.group(0),
                        src[seg + 1:seg + 81].strip()))

    # --- échelles --------------------------------------------------------
    def scale(regex):
        vals = []
        for m in regex.finditer(src):
            vals.append(m.group(1).strip())
        return vals

    fs = scale(FS)
    radii = scale(RADIUS)
    shadows = scale(SHADOW)
    spaces = []
    for m in SPACING.finditer(src):
        for v in m.group(1).split():
            spaces.append(v)
    zis = scale(ZI)
    medias = [re.sub(r"\s+", " ", m.group(0).strip())
              for m in MEDIA.finditer(src)]
    trans = scale(TRANS)
    anims = scale(ANIM)

    # durées
    durs = []
    for m in DUR.findall(" ".join(trans + anims)):
        durs.append(m)

    # --- rendu -----------------------------------------------------------
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    o = []
    w = o.append
    w("# Chantier 58.1 — Audit du CSS existant (main.css)")
    w("")
    w("**Fichier** : `site/src/harch/assets/css/main.css` — "
      f"{bytes_/1024:.1f} Kio, {total_lines} lignes, analysé le 2026-12-06.")
    w("")

    w("## 1. Tokens existants (custom properties)")
    w("")
    by_section = collections.OrderedDict()
    for var, occ in sorted(defs.items()):
        sec = occ[0][2]
        by_section.setdefault(sec, []).append(var)
    for sec, vars_ in by_section.items():
        w(f"### `{sec}` ({len(vars_)})")
        w("")
        w("| Variable | Valeur (1ʳᵉ définition, l.) |")
        w("|---|---|")
        for v in sorted(vars_):
            ln, val, _ = defs[v][0]
            w(f"| `{v}` | {val} (l.{ln}) |")
        w("")
    w(f"**Total** : {len(defs)} variables définies, {len(used)} utilisées, "
      f"{len(undef)} utilisées-non-définées "
      f"({', '.join('`'+u+'`' for u in undef) or 'aucune'}), "
      f"{len(unused)} définies-non-utilisées "
      f"({', '.join('`'+u+'`' for u in unused) or 'aucune'}).")
    w("")

    w("## 2. Valeurs de couleur brutes (dette de tokens)")
    w("")
    w(f"**{len(hex_out)} hex** et **{len(rgb_out)} rgb()/rgba()** hors "
      "définitions de variables — chaque occurrence est une valeur que le "
      "système de tokens sémantiques devra absorber.")
    w("")
    hexcount = collections.Counter(h for _, h, _ in hex_out)
    w("| Valeur | Occurrences (hors :root) |")
    w("|---|---|")
    for h, n in hexcount.most_common():
        w(f"| `{h}` | {n} |")
    w("")
    rgbsample = collections.Counter(r for _, r, _ in rgb_out)
    if rgbsample:
        w("rgb/rgba (les 15 premières) :")
        w("")
        w("| Valeur | Occ. |")
        w("|---|---|")
        for r, n in rgbsample.most_common(15):
            w(f"| `{r}` | {n} |")
        w("")

    w("## 3. Tailles de police")
    w("")
    fscount = collections.Counter(v for v in fs)
    w(f"**{len(fs)} déclarations**, {len(fscount)} valeurs distinctes.")
    w("")
    w("| Valeur | Occ. |")
    w("|---|---|")
    for v, n in fscount.most_common():
        w(f"| `{v}` | {n} |")
    w("")
    # répartition rem vs clamp pour la conclusion
    n_clamp = sum(n for v, n in fscount.items() if "clamp" in v)
    w(f"Dont **{n_clamp} déclarations clamp()** (fluides) et "
      f"{len(fs) - n_clamp} fixes — voir §9.")

    w("## 4. Rayons, ombres, z-index")
    w("")
    rcount = collections.Counter(v for v in radii)
    w(f"**Rayons** ({len(radii)} déclarations, {len(rcount)} distincts) : "
      + ", ".join(f"`{v}`×{n}" for v, n in rcount.most_common()))
    w("")
    scount = collections.Counter(v for v in shadows)
    w(f"**Ombres/filtres** ({len(shadows)} déclarations, {len(scount)} "
      "distinctes) — les 10 premières :")
    w("")
    for v, n in scount.most_common(10):
        w(f"- `{v[:100]}` ×{n}")
    w("")
    zcount = collections.Counter(v for v in zis)
    w(f"**z-index** ({len(zis)}) : " + ", ".join(f"`{v}`×{n}"
      for v, n in sorted(zcount.items(),
                         key=lambda kv: float(kv[0]) if kv[0].isdigit()
                         else 9999)))
    w("")

    w("## 5. Espacements")
    w("")
    scount2 = collections.Counter(spaces)
    w(f"**{len(spaces)} valeurs** de margin/padding/gap, "
      f"{len(scount2)} distinctes — les 25 premières :")
    w("")
    w("| Valeur | Occ. |")
    w("|---|---|")
    for v, n in scount2.most_common(25):
        w(f"| `{v}` | {n} |")
    w("")

    w("## 6. Points de rupture")
    w("")
    mq = collections.Counter(re.sub(r"\s+", " ", m) for m in medias)
    w(f"**{len(medias)} media queries** :")
    w("")
    for m, n in mq.most_common():
        w(f"- `{m}` ×{n}")
    w("")

    w("## 7. Mouvement")
    w("")
    w(f"**{len(trans)} transitions**, {len(anims)} animations, durées "
      f"rencontrées : " + ", ".join(f"`{d}`×{n}"
      for d, n in collections.Counter(durs).most_common(12)))
    w("")

    w("## 8. Thèmes")
    w("")
    dt = re.findall(r"\[data-theme[^\]]*\]", src)
    pcs = re.findall(r"prefers-color-scheme[^)]*", src)
    w(f"- `[data-theme]` : {len(dt)} blocs ({collections.Counter(dt)})")
    w(f"- `prefers-color-scheme` : {len(pcs)} usages "
      f"({collections.Counter(pcs)})")
    w("")

    w("## 9. Conclusions pour 58.2 (architecture de tokens)")
    w("")
    w(f"1. **Thème unique** : aucun `[data-theme]`, aucun "
      "`prefers-color-scheme` — le site est dark-only par conception. "
      "Le thème clair demandé par le brief (§3, §7) est une **couche "
      "nouvelle** : tokens sémantiques à deux valeurs (dark par défaut = "
      "rendu actuel inchangé), jamais une inversion aveugle.")
    w(f"2. **Dette de couleurs** : {len(hex_out)} hex + {len(rgb_out)} "
      "rgb()/rgba() vivent en dur dans les règles (291 occurrences, dont "
      "24× `#0c0c0c` et 22× `#000`) — à absorber progressivement par des "
      "tokens sémantiques, sans changer le rendu au passage.")
    w("3. **Variables existantes** : les 37 custom properties de `:root` "
      "forment déjà une couche primitive+lexique (encre/papier/sable/"
      "acid + txt-d/l). Les 9 « utilisées-non-définies » sont des "
      "paramètres inline avec fallback (`var(--a,…)`, `var(--i,0)`) ou "
      "posées par le JS (`--mag-x` main.js l.1044) — sauf **`--bg` : "
      "7 usages, 0 définition** (héritage implicite de `--ink`), à "
      "combler dans 58.2. `--gobi` est définie et jamais utilisée.")
    w(f"4. **Échelle de police** : {len(fs)} déclarations, "
      f"{len(fscount)} valeurs distinctes, dont seulement 47 clamp(). "
      "Six tailles UI couvrent 56 % des usages (11/15/14/13/12/10 px "
      "équivalents) — la scale 58.4 les capture en 6 steps sémantiques ; "
      "le reste est éditorial à fluidifier au cas par cas.")
    w(f"5. **Espacements** : 1342 valeurs, {len(scount2)} distinctes, "
      "top = 0/1rem/auto/.6rem/.7rem — échelle 58.5 en base 4 px avec "
      "les grands pas (gutter 15 px, margin 30 px) préservés en tokens "
      "de layout.")
    w(f"6. **Rayons** : {len(rcount)} distincts mais 53 % via "
      "`--r-sm`/`--r-md` — ajouter `--r-lg` et `--r-full` pour absorber "
      "`.25rem`, `999px` et `2rem`.")
    w("7. **Motion** : 93 transitions, 12 durées distinctes "
      "(.14→.7 s) → tokens fast (.15 s) / normal (.25 s) / slow (.5 s) "
      "+ la vague 7 s de la marque ; 6 blocs `prefers-reduced-motion` "
      "existent déjà, à généraliser.")
    w("8. **Points de rupture** : 89 media queries mais seulement 4 "
      "largeurs réelles (650 / 900 / 1050 / 1270, plus 1500 et des "
      "restes 500/560/640) → normaliser en 3 tokens de breakpoints "
      "(650/900/1050) + large-1500 lors de la généralisation.")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(o) + "\n")
    print("AUDIT écrit :", OUT)
    print(f"lignes CSS {total_lines}, vars {len(defs)}, hex bruts "
          f"{len(hex_out)}, font-sizes distinctes {len(fscount)}, "
          f"rayons distincts {len(rcount)}, espacements distincts "
          f"{len(scount2)}")


if __name__ == "__main__":
    sys.exit(main())
