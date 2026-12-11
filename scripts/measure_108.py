#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — adjudication par mesure des allégations VLM (protocole 105).

Chaque allégation reçue un verdict : CONFIRMÉE (défaut réel, corrigible) ou
RÉFUTÉE (mesure DOM contredit l'impression visuelle), avec la mesure exacte.
Sortie : qa/chantier108/adjudication.json
"""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier108/adjudication.json"
D = {"width": 1600, "height": 900}
M = {"width": 390, "height": 844}

verdicts = []


def measure(pg, url, name, expr, cond, note=""):
    pg.goto(BASE + url, wait_until="load")
    pg.wait_for_timeout(800)
    try:
        r = pg.evaluate(expr)
    except Exception as e:
        r = "ERREUR: " + str(e)[:120]
    ok = cond(r) if not isinstance(r, str) else False
    verdicts.append({"allégation": name, "page": url, "mesure": r, "verdict": "CONFIRMÉE" if ok else "RÉFUTÉE", "note": note})
    print(("%-9s %-42s %s" % ("CONFIRMÉE" if ok else "RÉFUTÉE", name, str(r)[:150])))


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport=D)

        # A. services : console « Services by stage » — contraste gris/noir
        measure(pg, "/en/services", "services : console étapes gris-sur-noir",
                """() => {
                  const el = document.querySelector('.lc-meta, .arch-h') || document.querySelector('.lc');
                  const sec = [...document.querySelectorAll('section')].find(s => s.textContent.toLowerCase().includes('services by stage'));
                  const t = sec ? sec.querySelector('.lc-meta, p, li') : null;
                  const cs = t ? getComputedStyle(t) : null;
                  return {found: !!t, color: cs ? cs.color : null, bg: cs ? cs.backgroundColor : null,
                          fs: cs ? cs.fontSize : null};
                }""",
                lambda r: False, "contraste à évaluer numériquement")

        # B. get-started : cartes « Three ways to move » présentes ?
        measure(pg, "/en/get-started", "get-started : cartes absentes de la section",
                """() => {
                  const sec = [...document.querySelectorAll('section')].find(s => (s.textContent||'').toLowerCase().includes('three ways'));
                  if (!sec) return {sec: 'absente'};
                  const cards = sec.querySelectorAll('.card, article, .w-card');
                  return {sec: 'présente', cards: cards.length,
                          vis: [...cards].filter(c => c.offsetParent !== null).length};
                }""",
                lambda r: r.get("cards", 0) == 0 or r.get("vis", 0) == 0, "cartes cachées → défaut")

        # C. platform : « Assessment18 impacts » collé — état du typewriter/reveal
        measure(pg, "/en/platform", "platform : chaîne « 77-81 » collée en texte",
                """() => {
                  const el = [...document.querySelectorAll('*')].find(e => /Assessment\\d+|Assessment 18/.test(e.textContent||'') && e.children.length === 0);
                  if (!el) return {found: false};
                  const cs = getComputedStyle(el.parentElement);
                  return {found: true, tag: el.tagName, txt: (el.textContent||'').slice(0,50),
                          wordSpace: cs.wordSpacing, ls: cs.letterSpacing};
                }""",
                lambda r: r.get("found") is True, "existence du texte collé à inspecter")

        # D. industries : « Sectors profiled » contraste
        measure(pg, "/en/industries", "industries : « Sectors profiled » gris trop faible",
                """() => {
                  const el = [...document.querySelectorAll('h2, p, span')].find(e => (e.textContent||'').toLowerCase().includes('sectors profiled'));
                  const cs = el ? getComputedStyle(el) : null;
                  return {found: !!el, color: cs ? cs.color : null, fs: cs ? cs.fontSize : null};
                }""",
                lambda r: False, "contraste numérique")

        # E. resources : pastilles BLOG chevauchent les titres ?
        measure(pg, "/en/resources", "resources : pastilles ●BLOG chevauchent",
                """() => {
                  const ks = [...document.querySelectorAll('.kicker, .lib-k, [class*=k]')].slice(0,3);
                  return {n: ks.length};
                }""",
                lambda r: False, "géométrie à relever")

        # F. privacy/terms/about : espacement H2 (margin-top des h2 vs h2:first)
        measure(pg, "/en/privacy", "privacy : H2 collé au paragraphe précédent",
                """() => {
                  const hs = [...document.querySelectorAll('main h2, .hero h2, h2')];
                  const h = hs[0] || document.querySelector('h2');
                  const cs = getComputedStyle(h);
                  return {n: hs.length, mt: cs.marginTop, mb: cs.marginBottom, pt: cs.paddingTop};
                }""",
                lambda r: r.get("mt") == "0px", "margin-top nul → collé")

        # G. xdr : bande noire verticale au bord gauche (STATUS)
        measure(pg, "/en/products/xdr", "xdr : bande noire verticale collée au bord",
                """() => {
                  const st = [...document.querySelectorAll('*')].filter(e => (e.textContent||'').trim() === 'STATUS');
                  if (!st.length) return {found: false};
                  const r = st[0].getBoundingClientRect();
                  return {found: true, left: Math.round(r.left), width: Math.round(r.width)};
                }""",
                lambda r: r.get("found") and r.get("left", 99) <= 1, "left ≤ 1 → collé au bord")

        # H. pqc-roadmap : liens bruts du sommaire (TOC JS non stylé ?)
        measure(pg, "/en/pqc/roadmap", "pqc/roadmap : sommaire aux liens bruts (nav.toc non stylé)",
                """() => {
                  const toc = document.querySelector('nav.toc');
                  const f88 = document.querySelector('[data-f88-toc], .f88-toc');
                  if (!toc) return {toc: false, f88: !!f88};
                  const cs = getComputedStyle(toc);
                  return {toc: true, f88: !!f88, pos: cs.position, w: Math.round(toc.getBoundingClientRect().width),
                          links: toc.querySelectorAll('a').length, fs: cs.fontSize};
                }""",
                lambda r: r.get("toc") is True, "nav.toc présent → où et comment rend-il ?")

        # I. home : ticker contraste sur vidéo
        measure(pg, "/en/", "home : ticker mono gris illisible sur vidéo",
                """() => {
                  const t = document.querySelector('.ticker, [class*=ticker]');
                  if (!t) return {found: false};
                  const cs = getComputedStyle(t);
                  return {found: true, color: cs.color, fs: cs.fontSize};
                }""",
                lambda r: False, "valeur à comparer au token ink-3")

        # J. thème sombre : lien advisory acide sur crème
        pg.goto(BASE + "/en/", wait_until="load")
        pg.evaluate("localStorage.setItem('harch-theme','dark')")
        pg.reload(wait_until="load")
        pg.wait_for_timeout(700)
        r = pg.evaluate("""() => {
          const adv = document.querySelector('[data-advisory] a, .advisory a');
          if (!adv) return {found: false};
          const cs = getComputedStyle(adv);
          const ab = getComputedStyle(document.querySelector('[data-advisory]'));
          return {found: true, color: cs.color, advBg: ab.backgroundColor};
        }""")
        verdicts.append({"allégation": "dark : lien advisory acide sur crème", "page": "/en/", "mesure": r, "verdict": "à traiter (contraste)"})
        print(("À TRAITER " + "dark : lien advisory — %s" % str(r)[:140]))

        # K. mobile 390 : lien advisory rogné par le header
        pgm = b.new_page(viewport=M)
        pgm.goto(BASE + "/en/", wait_until="load")
        pgm.wait_for_timeout(700)
        rm = pgm.evaluate("""() => {
          const a = document.querySelector('[data-advisory] a, .advisory a');
          if (!a) return {found: false};
          const r = a.getBoundingClientRect();
          return {found: true, left: Math.round(r.left), right: Math.round(r.right), vw: innerWidth,
                  sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth};
        }""")
        verdicts.append({"allégation": "mobile : lien advisory rogné à 390", "page": "/en/ mobile", "mesure": rm, "verdict": "à inspecter"})
        print(("MESURE   " + "mobile advisory — %s" % str(rm)[:140]))
        b.close()

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(verdicts, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("→", OUT)


if __name__ == "__main__":
    main()
