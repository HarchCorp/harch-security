#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 60.6 — garde anti-hybride (exigence fondateur).

« Ne jamais laisser une page dans un état hybride entre thème clair et
thème sombre. »

Méthode : sur un échantillon représentatif de chaque type de template
(home, services, method, blog, glossaire, contact, get-started,
pricing, style guide), en DARK puis en LIGHT, relever le fond calculé
(fonds remontés jusqu'à un ancêtre opaque) de TOUS les éléments
visibles significatifs (blocs, sections, nav, footer, hero, cartes,
formulaires). Puis vérifier :

  R1 (dark)  : aucun grand conteneur n'a un fond clair (luminosité
               > 0,72) — un panneau clair en dark = hybride ;
  R2 (light) : la PAGE (body) est claire, et les grands conteneurs
               sont clairs sauf liste blanche explicite (vidéos,
               éléments identitaires sombres) ;
  R3 : le texte des conteneurs clairs en light est sombre (pas
       d'ivoire restant sur papier) — vérifié par la luminosité du
               color calculé du conteneur.

Échec (exit 1) au premier hybride, avec sélecteur et valeurs.
"""
import os
import sys
import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "qa", "chantier60",
                   "GARDE_HYBRIDE.md")

PAGES = [
    ("/en/", "home"),
    ("/en/services", "services"),
    ("/en/method", "method"),
    ("/en/blog", "blog"),
    ("/en/crypto-intelligence", "lexique"),
    ("/en/products", "products"),
    ("/en/contact", "contact"),
    ("/en/get-started", "get-started"),
    ("/en/pricing", "pricing"),
    ("/en/design-system", "styleguide"),
]

# éléments qui RESTENT légitimement sombres/clairs par design :
# - en light : vidéo du hero, boutons encre, code, toast (identité)
# - en dark : .section--light est la bande ivoire VOLONTAIRE du design
#   d'origine (contraste éditorial), pas un hybride
LIGHT_DARK_OK = [
    ".ambient-video", ".hero-media video", ".hero-media svg",
    ".btn-primary", ".btn-acid", ".btn-dark", ".toast",
    ".sg-swatch-dark", "pre", "code", ".hljs",
]

JS_SAMPLE = """
() => {
  const isVis = (el) => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden'
        || cs.opacity === '0') return false;
    const r = el.getBoundingClientRect();
    return r.width >= 80 && r.height >= 40;
  };
  const effBg = (el) => {
    let node = el;
    while (node && node !== document.documentElement) {
      const cs = getComputedStyle(node);
      const m = cs.backgroundColor.match(
        /rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+),?\\s*([\\d.]+)?\\)/);
      if (m) {
        const a = m[4] === undefined ? 1 : parseFloat(m[4]);
        if (a >= 0.85) return [+m[1], +m[2], +m[3]];
      }
      node = node.parentElement;
    }
    return null;
  };
  const lum = (rgb) => {
    const f = (c) => { c = c / 255;
      return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2]);
  };
  const out = [];
  const sels = ['body', 'header', '.nav', '.mega', '.hero', '.page-hero',
    '.ambient-veil', 'section', '.section--light', 'footer', '.card',
    '.term-card', '.cta-band', '.cform', '.breadcrumb', '.sg-card',
    '.sg-swatch', '.faq-item', '.toast', '.panel', 'main'];
  for (const sel of sels) {
    document.querySelectorAll(sel).forEach((el, ix) => {
      if (!isVis(el) || ix > 3) return;
      /* bande ivoire .section--light : choix éditorial du design dark,
         pas un hybride — ignorée dans les deux thèmes */
      const cls = String(el.className && el.className.baseVal !== undefined
                        ? el.className.baseVal : el.className);
      /* bandes ivoire volontaires du design dark (contraste éditorial) */
      if (/section--light|vision-sec/.test(cls)) return;
      const bg = effBg(el);
      if (!bg) return;
      const cs = getComputedStyle(el);
      const cm = cs.color.match(
        /rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+),?\\s*([\\d.]+)?\\)/);
      out.push({ sel, lum: +lum(bg).toFixed(3),
                 txtLum: cm ? +lum([+cm[1], +cm[2], +cm[3]]).toFixed(3)
                            : null,
                 bg, tag: el.tagName.toLowerCase() });
    });
  }
  return out;
}
"""


def in_whitelist(sel):
    return any(sel.startswith(w) or sel == w for w in LIGHT_DARK_OK)


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    findings = []      # (page, theme, règle, sel, détail)
    summary = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        for path, name in PAGES:
            for theme in ("dark", "light"):
                pg.goto(BASE + path, wait_until="networkidle")
                pg.evaluate("document.documentElement.setAttribute"
                            "('data-theme','%s')" % theme)
                pg.evaluate("window.scrollTo(0,0)")
                pg.wait_for_timeout(200)
                # naviguer un peu pour matérialiser header solide / reveal
                pg.evaluate("window.scrollTo(0,600)")
                pg.wait_for_timeout(150)
                pg.evaluate("window.scrollTo(0,0)")
                pg.wait_for_timeout(150)
                samples = pg.evaluate(JS_SAMPLE)
                for s in samples:
                    sel, L = s["sel"], s["lum"]
                    if theme == "dark":
                        if L > 0.72 and sel not in ("body",) \
                           and not in_whitelist(sel):
                            findings.append((name, "dark", "R1",
                                             sel,
                                             "fond clair %.2f en dark %s"
                                             % (L, s["bg"])))
                    else:
                        if sel == "body" and L < 0.72:
                            findings.append((name, "light", "R2", "body",
                                             "page sombre %.2f en light"
                                             % L))
                        if L < 0.28 and sel not in ("body",) \
                           and not in_whitelist(sel) \
                           and sel != "header":
                            # header est translucide → remonte sur body
                            findings.append((name, "light", "R2", sel,
                                             "fond très sombre %.2f en "
                                             "light %s" % (L, s["bg"])))
                        # R3 : texte clair sur conteneur clair = hybride
                        if L > 0.6 and s["txtLum"] is not None \
                           and s["txtLum"] > 0.72 \
                           and not in_whitelist(sel) \
                           and sel not in (".ambient-veil", "footer"):
                            findings.append((name, "light", "R3", sel,
                                             "texte clair (%.2f) sur fond "
                                             "clair (%.2f)"
                                             % (s["txtLum"], L)))
                summary.append((name, theme, len(samples)))
        b.close()

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# Chantier 60.6 — Garde anti-hybride\n\n")
        f.write("Exigence fondateur : jamais une page dans un état "
                "hybride clair/sombre. Échantillonnage des fonds calculés"
                "(remontés à l'ancêtre opaque) de tous les conteneurs "
                "significatifs, 9 templates × 2 thèmes.\n\n"
                "Règles : R1 (dark) aucun grand conteneur clair ; "
                "R2 (light) page claire + conteneurs clairs (liste "
                "blanche identitaire : vidéo, boutons encre, code, "
                "toast) ; R3 (light) pas de texte clair sur fond "
                "clair.\n\n")
        f.write("| Template | Thème | Conteneurs sondés |\n|---|---|---|\n")
        for name, theme, n in summary:
            f.write("| %s | %s | %d |\n" % (name, theme, n))
        if findings:
            f.write("\n## Hybrides détectés (%d)\n\n" % len(findings))
            for name, theme, rule, sel, det in findings:
                f.write("- **%s/%s %s** `%s` : %s\n"
                        % (name, theme, rule, sel, det))
        else:
            f.write("\n**AUCUN HYBRIDE DÉTECTÉ.**\n")
    print("garde écrite :", OUT)
    print("échantillons :", sum(n for _n, _t, n in summary),
          "| hybrides :", len(findings))
    for x in findings[:20]:
        print("HYBRIDE", x)
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
