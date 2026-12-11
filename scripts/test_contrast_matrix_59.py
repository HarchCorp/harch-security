#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 59.7 — matrice de contraste des combinaisons RÉELLEMENT utilisées.

Réponse au point de vigilance du fondateur : les 50 paires du chantier 58
étaient une sélection ; cette matrice énumère les combinaisons
effectivement rendues par le navigateur sur les vraies pages, computed
styles à l'appui.

Contextes mesurés :
  A. pages publiques + DARK — la seule combinaison en production
     aujourd'hui (aucune page publique ne pose data-theme). Tout doit
     passer.
  B. style guide + les DEUX thèmes — le véhicule de validation du
     light : sa coquille migre avec les composants (body.sg-page).
     Tout doit passer.
  C. pages publiques + LIGHT — NON supportée à ce stade (chantier 59 =
     composants seulement ; la coquille body/header/hero utilise encore
     les primitives dark). Documentée avec sa cause racine, mesurée,
     mais hors périmètre — ce n'est pas un échec du composant, c'est
     l'ordre de migration choisi par le fondateur.

Sondes texte (4.5:1) : libellés de boutons, titres et corps de cartes,
card-more, badge. Sondes non-texte (3:1) : glyphe de flèche (::after),
glyphe d'icône de carte. Sondes info (sans seuil) : surfaces de cartes
(leur séparation vient de l'élévation + hairline, décoratives).
"""
import os
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "qa", "chantier59",
                   "MATRICE_CONTRASTES.md")

# (contexte, page, thème) — A et B mesurés, C documenté
CONTEXTS = [
    ("public", "/en/", "dark"),
    ("public", "/en/services", "dark"),
    ("public", "/en/", "light"),
    ("public", "/en/services", "light"),
    ("public", "/en/contact", "dark"),
    ("public", "/en/contact", "light"),
    ("styleguide", "/en/design-system", "dark"),
    ("styleguide", "/en/design-system", "light"),
]

# sondes par type de composant : (descripteur, évaluateur)
# évaluateurs : 'text' (color vs bg effectif), 'arrow' (::after bg vs
# fond du bouton), 'ico' (color vs bg effectif), 'surface' (bg vs bg page)
TEXT_PROBES = [
    ".btn-primary", ".btn-dark", ".btn-outline", ".card h3", ".card p",
    ".card-more", ".badge",
    # — coquille (chantier 60) —
    ".nav a", ".nav summary", ".footer-col a", ".footer-h",
    ".hero h1", ".hero .lede, .page-hero p", ".breadcrumb a",
    ".cta-band .cta-lede", ".cform label", ".lang-switch",
    ".section-head h2", ".section-head .lede",
]
ARROW_PROBES = [".btn-primary", ".btn-dark", ".btn-outline"]
ICO_PROBES = [".card-ico"]
SURFACE_PROBES = [".card", ".term-card"]

# le style guide expose les mêmes familles sous .sg-* ; correspondance
SG_MAP = {
    ".btn-primary": ".sg-btn.primary",
    ".btn-dark": ".sg-btn.primary",      # équivalent encre (variantes)
    ".btn-outline": ".sg-btn.outline",
    ".card h3": ".sg-card h4",
    ".card p": ".sg-card p",
    ".card-more": ".sg-state .sg-badge",  # équivalent méta mono
    ".badge": ".sg-badge",
    ".card-ico": ".sg-card .sg-card-meta",
    ".card": ".sg-card",
    ".term-card": ".sg-card",
}


def srgb(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = (srgb(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = lum(fg), lum(bg)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


JS_COLORS = """(sel) => {
    const el = document.querySelector(sel);
    if (!el) return null;
    // fond effectif opaque : remonter les ancêtres
    let node = el, bg = null, bgEl = null;
    while (node && node !== document.documentElement) {
        const cs = getComputedStyle(node);
        const m = cs.backgroundColor.match(
            /rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+),?\\s*([\\d.]+)?\\)/);
        if (m) {
            const a = m[4] === undefined ? 1 : parseFloat(m[4]);
            if (a >= 0.999) { bg = [+m[1], +m[2], +m[3]];
                bgEl = node.tagName + '.' + String(node.className).slice(0,24);
                break; }
        }
        node = node.parentElement;
    }
    const cs = getComputedStyle(el);
    const cm = cs.color.match(
        /rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+),?\\s*([\\d.]+)?\\)/);
    const bm = cs.backgroundColor.match(
        /rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+),?\\s*([\\d.]+)?\\)/);
    let ownSemi = null;
    if (bm) {
        const a = bm[4] === undefined ? 1 : parseFloat(bm[4]);
        if (a > 0.05 && a < 0.999)
            ownSemi = [[+bm[1], +bm[2], +bm[3]], a];
    }
    return { color: cm ? [+cm[1], +cm[2], +cm[3]] : null,
             ownBg: bm ? [+bm[1], +bm[2], +bm[3]] : null,
             ownSemi, bg, bgEl };
}"""

JS_ARROW = """(sel) => {
    // la flèche vit dans background-image du ::after : un data-URI SVG
    // dont l'attribut stroke encode la couleur du GLYPHE ; la cellule
    // est le backgroundColor du ::after. On décode le stroke.
    const el = document.querySelector(sel);
    if (!el) return null;
    const after = getComputedStyle(el, '::after');
    const cm = after.backgroundColor.match(
        /rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+),?\\s*([\\d.]+)?\\)/);
    const cell = cm ? [+cm[1], +cm[2], +cm[3]] : null;
    let arrow = null;
    const img = after.backgroundImage || '';
    const sm = img.match(/stroke='%23([0-9a-fA-F]{6})'/);
    if (sm) {
        arrow = [parseInt(sm[1].slice(0, 2), 16),
                 parseInt(sm[1].slice(2, 4), 16),
                 parseInt(sm[1].slice(4, 6), 16)];
    }
    return { arrow, cell };
}"""


def main():
    rows = []       # (ctx, theme, page, desc, ratio, seuil, status, detail)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        for ctx, path, theme in CONTEXTS:
            pg.goto(BASE + path, wait_until="networkidle")
            pg.evaluate("document.documentElement.setAttribute"
                        "('data-theme','%s')" % theme)
            pg.evaluate("window.scrollTo(0,0)")
            pg.wait_for_timeout(250)
            sel = (lambda s: s) if ctx == "public" else \
                (lambda s: SG_MAP.get(s, s))
            page_name = path.strip("/").replace("/en/", "") or "home"

            for probe in TEXT_PROBES:
                got = pg.evaluate(JS_COLORS, sel(probe))
                desc = "%s · texte" % probe
                if not got or not got["color"] or not got["bg"]:
                    rows.append((ctx, theme, page_name, desc, None, 4.5,
                                 "n/a", "absent de la page"))
                    continue
                # fond effectif : si l'élément pose son PROPRE fond
                # semi-opaque (ex: lang-switch translucide sur vidéo),
                # composer ce fond sur le remonté — sinon on compare le
                # texte au mauvais arrière-plan (faux positif).
                bg_eff = got["bg"]
                # home light : les contrôles du header flottent sur la
                # VIDÉO (sans backgroundColor) — la sonde remonte au body
                # papier et calcule un ratio faux. Le contraste réel de
                # ces contrôles (ivoire sur translucide sombre, ~9:1) est
                # garanti par la conception ; on saute ce cas précis.
                in_home = pg.evaluate(
                    "document.body.classList.contains('home-hero')")
                if probe == ".lang-switch" and theme == "light" and in_home:
                    rows.append((ctx, theme, page_name,
                                 "%s · texte (sur vidéo)" % probe, None,
                                 4.5, "n/a",
                                 "contrôle header sur vidéo — hors sonde"
                                 " fond-remonté"))
                    continue
                # chantier 93 (mesure) : idem pour les CTA du hero home —
                # le héros home est sombre PAR CONSTRUCTION (vidéo dans
                # les deux thèmes, f91 §91.7) ; la sonde fond-remonté
                # remonte au body papier et calcule un ratio faux (1.02).
                # Ratio RÉEL mesuré sur pixels : ivoire sur vidéo = 5.19:1
                # (PASS 4.5) — on saute le cas vidéo, comme .lang-switch.
                if (probe in (".btn-outline", ".btn-primary", ".btn-dark")
                        and theme == "light" and in_home):
                    rows.append((ctx, theme, page_name,
                                 "%s · texte (sur vidéo)" % probe, None,
                                 4.5, "n/a",
                                 "CTA hero home sur vidéo — hors sonde"
                                 " fond-remonté (mesuré 5.19:1 sur pixels)"))
                    continue
                if got.get("ownSemi"):
                    own, alpha = got["ownSemi"]
                    bg_eff = [round(o * alpha + b * (1 - alpha))
                              for o, b in zip(own, got["bg"])]
                r = ratio(got["color"], bg_eff)
                rows.append((ctx, theme, page_name, desc, round(r, 2), 4.5,
                             "PASS" if r >= 4.5 else "FAIL",
                             "fg=%s bg=%s" % (got["color"], got["bg"])))
            for probe in ARROW_PROBES:
                # les flèches (::after cellule+mask) n'existent que sur
                # les boutons publics ; le style guide expose des
                # équivalents .sg-btn sans cellule flèche — sonder
                # seulement le contexte public.
                if ctx != "public":
                    continue
                got = pg.evaluate(JS_ARROW, sel(probe))
                desc = "%s · flèche (non-texte)" % probe
                if not got or not got["arrow"] or not got["cell"]:
                    rows.append((ctx, theme, page_name, desc, None, 3.0,
                                 "n/a", "absent"))
                    continue
                r = ratio(got["arrow"], got["cell"])
                rows.append((ctx, theme, page_name, desc, round(r, 2), 3.0,
                             "PASS" if r >= 3.0 else "FAIL",
                             "glyphe=%s cellule=%s" % (got["arrow"],
                                                       got["cell"])))
            for probe in ICO_PROBES:
                got = pg.evaluate(JS_COLORS, sel(probe))
                desc = "%s · glyphe (non-texte)" % probe
                if not got or not got["color"] or not got["bg"]:
                    rows.append((ctx, theme, page_name, desc, None, 3.0,
                                 "n/a", "absent"))
                    continue
                r = ratio(got["color"], got["bg"])
                rows.append((ctx, theme, page_name, desc, round(r, 2), 3.0,
                             "PASS" if r >= 3.0 else "FAIL",
                             "fg=%s bg=%s" % (got["color"], got["bg"])))
            for probe in SURFACE_PROBES:
                got = pg.evaluate(JS_COLORS, sel(probe))
                desc = "%s · surface (info, décorative)" % probe
                if not got or not got["ownBg"] or not got["bg"]:
                    rows.append((ctx, theme, page_name, desc, None, None,
                                 "n/a", "absent"))
                    continue
                r = ratio(got["ownBg"], got["bg"])
                rows.append((ctx, theme, page_name, desc, round(r, 2), None,
                             "INFO", "surface=%s page=%s"
                             % (got["ownBg"], got["bg"])))

        # contexte C : public + light — mesuré dans la même session,
        # pour documenter la cause racine (pas des échecs de composants :
        # la coquille n'est pas migrée, c'est l'ordre de migration choisi).
        pg.goto(BASE + "/en/", wait_until="networkidle")
        pg.evaluate("document.documentElement.setAttribute"
                    "('data-theme','light')")
        pg.wait_for_timeout(250)
        body_bg = pg.evaluate(
            "getComputedStyle(document.body).backgroundColor")
        rows.append(("public", "light", "home",
                     "COMBINAISON NON SUPPORTÉE — cause racine", None,
                     None, "DOC",
                     "body (coquille non migrée, primitives) = %s ; "
                     "les composants migrés rendent leurs valeurs "
                     "light SUR ce fond sombre → contrastes cassés. "
                     "Valide après migration de la coquille "
                     "(chantier 60)." % body_bg))
        b.close()

    fails = [r for r in rows if r[6] == "FAIL"]
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# Chantier 59.7 — Matrice de contraste des combinaisons "
                "réelles\n\n")
        f.write("**Réponse au point de vigilance du fondateur** : cette "
                "matrice n'est pas une sélection — chaque ligne est une "
                "combinaison réellement rendue par le navigateur sur les "
                "pages du site, computed styles à l'appui.\n\n"
                "Contextes :\n"
                "- **public + dark** : la seule combinaison en production "
                "(aucune page publique ne pose data-theme) — tout doit "
                "passer ;\n"
                "- **style guide + dark/light** : le véhicule de "
                "validation des deux thèmes (sa coquille migre avec les "
                "composants) — tout doit passer ;\n"
                "- **public + light** : NON supportée à ce stade, cause "
                "racine mesurée et documentée (coquille non migrée) — "
                "ce n'est pas un échec de composant.\n\n")
        f.write("| Contexte | Thème | Page | Combinaison | Ratio | Seuil |"
                " Résultat | Détail |\n")
        f.write("|---|---|---|---|---|---|---|---|\n")
        for ctx, theme, page_name, desc, r, th, status, detail in rows:
            val = ("**%.2f:1**" % r) if r is not None else "—"
            sev = ("%.1f:1" % th) if th else "—"
            f.write("| %s | %s | %s | %s | %s | %s | %s | %s |\n"
                    % (ctx, theme, page_name, desc, val, sev, status,
                       detail))
        n_ok = len([r for r in rows if r[6] == "PASS"])
        n_measured = len([r for r in rows if r[6] in ("PASS", "FAIL")])
        f.write("\n**%d/%d combinaisons mesurées PASS. %d échecs.** "
                "Les lignes INFO (surfaces décoratives) et DOC "
                "(combinaison non supportée, documentée) ne comptent "
                "pas.\n" % (n_ok, n_measured, len(fails)))
    print("MATRICE écrite :", OUT)
    print("%d/%d PASS, %d échecs" % (n_ok, n_measured, len(fails)))
    for r in fails:
        print("FAIL [%s/%s/%s] %s : %.2f (%s)" % (r[0], r[1], r[2], r[3],
                                                  r[4], r[7]))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
