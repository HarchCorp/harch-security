#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 58.8 — tests de contraste WCAG 2.2 AA sur les tokens sémantiques.

Vérifie programmatiquement chaque paire texte/fond du design system dans
les DEUX thèmes (dark par défaut, light explicite) :
  - ink-1/2/3 sur surface-0/1/2/3 (corps et composants),
  - on-accent sur ink-1 (CTA),
  - danger/success/info/warning sur surface-0 ET sur leur -bg teinté,
  - focus-ring sur surface-0 et surface-2 (non-texte, seuil 3:1).

WCAG 2.2 AA : texte normal ≥ 4.5:1, texte large (≥24px ou ≥19px gras)
≥ 3:1, UI non-textuelle ≥ 3:1.

Sortie : qa/chantier58/CONTRASTES.md + exit 1 si échec.
Les valeurs hexadécimales sont lues DIRECTEMENT depuis main.css (source
de vérité), pas recopiées à la main.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(ROOT, "site", "src", "harch", "assets", "css", "main.css")
OUT = os.path.join(ROOT, "qa", "chantier58", "CONTRASTES.md")


def _flatten(value, theme):
    """Résout une valeur de token : hex direct, rgba() ou alias var()."""
    value = value.strip()
    if value.startswith("#"):
        return value
    m = re.match(r"rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)"
                 r"(?:,\s*([\d.]+))?\)", value)
    if m:
        r, g, b = (int(float(m.group(i))) for i in (1, 2, 3))
        a = float(m.group(4)) if m.group(4) else 1.0
        return (r, g, b, a)
    m = re.match(r"var\((--[\w-]+)\)", value)
    if m:
        return _flatten(THEMES[theme][m.group(1)], theme)
    raise ValueError("valeur non résolue : " + value)


def _parse(css):
    """Extrait les deux blocs de tokens : :root (dark) et
    [data-theme="light"]."""
    themes = {}
    # bloc :root sémantique (le 2e :root du fichier — celui du chantier 58)
    # on prend TOUS les :root et on fusionne dans l'ordre (les définitions
    # suivantes écrasent : le bloc 58 est après les primitives).
    for m in re.finditer(r":root\{(.*?)\}", css, re.S):
        for var, val in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", m.group(1)):
            themes.setdefault("dark", {})[var] = val
    # thème clair
    m = re.search(r'\[data-theme="light"\]\{(.*?)\}', css, re.S)
    if not m:
        raise SystemExit("bloc [data-theme=light] introuvable")
    light = dict(themes["dark"])  # hérite du dark, puis surcharge
    for var, val in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", m.group(1)):
        light[var] = val
    themes["light"] = light
    return themes


def srgb_to_lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def rel_lum(color):
    """color : '#hex' ou (r, g, b[, a]) — les alphas sont composés sur
    blanc ET sur noir et on prend le pire ratio (prudence)."""
    if isinstance(color, str):
        h = color.lstrip("#")
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        alpha = 1.0
    else:
        r, g, b = color[0], color[1], color[2]
        alpha = color[3] if len(color) > 3 else 1.0
    if alpha >= 0.999:
        rgb = (r, g, b)
    else:
        # composer sur les deux fonds extrêmes, garder le pire
        options = []
        for bg in ((12, 12, 12), (255, 255, 255)):
            comp = tuple(round(c * alpha + b2 * (1 - alpha))
                         for c, b2 in zip((r, g, b), bg))
            options.append(_lum_rgb(comp))
        return min(options)
    return _lum_rgb(rgb)


def _lum_rgb(rgb):
    r, g, b = (srgb_to_lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


THEMES = _parse(open(CSS, encoding="utf-8").read())

# paires à vérifier : (nom, token_texte, token_fond, seuil, contexte)
LARGE = 3.0
NORMAL = 4.5
UI = 3.0

PAIRS = []
for ink in ("--ink-1", "--ink-2", "--ink-3"):
    for surf in ("--surface-0", "--surface-1", "--surface-2", "--surface-3"):
        PAIRS.append((ink.replace("--", "") + " / " + surf.replace("--", ""),
                      ink, surf, NORMAL if ink != "--ink-3" else NORMAL,
                      "texte sur surface"))
for sem in ("--danger", "--success", "--info", "--warning"):
    PAIRS.append((sem.replace("--", "") + " / surface-0", sem, "--surface-0",
                  NORMAL, "sémantique (alerte, dot)"))
    PAIRS.append((sem.replace("--", "") + " / " + sem.replace("--", "") + "-bg",
                  sem, sem + "-bg", NORMAL, "sémantique sur fond teinté"))
PAIRS.append(("on-accent / ink-1", "--on-accent", "--ink-1", NORMAL,
              "texte CTA sur bouton ivoire"))
PAIRS.append(("focus-ring / surface-0", "--focus-ring", "--surface-0", UI,
              "focus non-textuel"))
PAIRS.append(("focus-ring / surface-2", "--focus-ring", "--surface-2", UI,
              "focus non-textuel sur carte"))
PAIRS.append(("line-2 / surface-0", "--line-2", "--surface-0", UI,
              "bordure interactive"))
PAIRS.append(("line-1 / surface-0", "--line-1", "--surface-0", 1.2,
              "hairline décorative (informationnelle minimale)"))


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    rows = []
    failures = []
    for theme in ("dark", "light"):
        for name, fg, bg, threshold, ctx in PAIRS:
            fg_v = _flatten(THEMES[theme].get(fg, "var(" + fg + ")"), theme)
            bg_v = _flatten(THEMES[theme].get(bg, "var(" + bg + ")"), theme)
            r = ratio(fg_v, bg_v)
            okk = r >= threshold
            rows.append((theme, name, ctx, round(r, 2), threshold,
                         "PASS" if okk else "FAIL"))
            if not okk:
                failures.append((theme, name, round(r, 2), threshold))

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# Chantier 58.8 — Contrastes WCAG 2.2 AA (tokens)\n\n")
        f.write("Paires vérifiées programmatiquement depuis `main.css` "
                "(source de vérité), valeurs composées sur les fonds "
                "extrêmes pour les alphas. Seuils AA : texte 4.5:1, "
                "non-textuel 3:1.\n\n")
        f.write("| Thème | Paire | Contexte | Ratio | Seuil | |\n")
        f.write("|---|---|---|---|---|---|\n")
        for theme, name, ctx, r, th, st in rows:
            f.write("| %s | `%s` | %s | **%.2f:1** | %.1f:1 | %s |\n"
                    % (theme, name, ctx, r, th, st))
        f.write("\n**Résultat : %d/%d paires PASS.**\n"
                % (len(rows) - len(failures), len(rows)))
        if failures:
            f.write("\nÉchecs :\n")
            for t, n, r, th in failures:
                f.write("- [%s] %s : %.2f:1 < %.1f:1\n" % (t, n, r, th))

    print("CONTRASTES écrit :", OUT)
    print("%d/%d paires PASS" % (len(rows) - len(failures), len(rows)))
    for t, n, r, th in failures:
        print("FAIL [%s] %s : %.2f:1 < %.1f:1" % (t, n, r, th))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
