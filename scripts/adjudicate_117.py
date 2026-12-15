#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 117 — adjudication DOM des constats VLM (mesure, pas des goûts).

Chaque constat de la ronde 1 est vérifié au DOM avant toute correction :
  A. barre d'action collante : le dernier contenu peut-il passer AU-DESSUS
     de la barre à la fin du défilement ? (mobile + desktop)
  B. badge « ≈ N MIN READ » : position réelle vs bandeau advisory + plafond
  C. home mobile : débordement droit du bouton « PQC assessment »
  D. 404 : contraste du logo (scène void)
  E. get-started : bande vide centrale réelle ?
  F. glossaire : rail A→Z tronqué à droite ?
  G. MDR : texte « becomes effective » coupé à droite ?
  H. pqc mobile : boutons d'en-tête rognés ?
"""
import json

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = {}

MEASURE_JS = """() => {
  const r = {};
  const sticky = document.querySelector('.action-bar, .cta-dock, [class*="sticky"], .scan-next');
  const all = [...document.querySelectorAll('div,nav,aside,section')].filter(e => {
    const s = getComputedStyle(e);
    return (s.position === 'fixed' || s.position === 'sticky') && e.offsetHeight > 30 && e.offsetWidth > 200;
  });
  // find the fixed bottom bar heuristically
  let bar = null;
  for (const e of all) {
    const b = e.getBoundingClientRect();
    if (b.bottom >= innerHeight - 2 && b.height < innerHeight * 0.25 && b.top > innerHeight * 0.6) { bar = e; break; }
  }
  r.bar = bar ? {cls: bar.className.toString().slice(0,60), h: bar.offsetHeight} : null;
  // last real content block
  const main = document.querySelector('main') || document.body;
  const lastEl = [...main.children].filter(e => e.offsetHeight > 40).pop();
  if (lastEl && bar) {
    const b1 = lastEl.getBoundingClientRect();
    r.last_content_bottom = Math.round(b1.bottom + scrollY);
    r.doc_h = document.documentElement.scrollHeight;
    // after scrolling to the absolute end, where does last content sit vs bar top?
  }
  // horizontal overflow check
  r.h_overflow = document.documentElement.scrollWidth - innerWidth;
  // elements exceeding viewport right
  r.right_offenders = [];
  if (r.h_overflow > 1) {
    for (const e of document.querySelectorAll('main *')) {
      const b = e.getBoundingClientRect();
      if (b.width > 40 && b.right > innerWidth + 1 && b.left < innerWidth) {
        r.right_offenders.push({tag: e.tagName, cls: (e.className||'').toString().slice(0,50), right: Math.round(b.right), txt: (e.textContent||'').trim().slice(0,40)});
        if (r.right_offenders.length >= 6) break;
      }
    }
  }
  return r;
}"""

PAGES = [
    ("home-m", "/en/", 390, 844),
    ("method-m", "/en/method", 390, 844),
    ("solutions-m", "/en/solutions", 390, 844),
    ("home-d", "/en/", 1440, 900),
    ("glossary-d", "/en/resources/glossary", 1440, 900),
    ("mdr-d", "/en/services/mdr", 1440, 900),
    ("docs-d", "/en/docs", 1440, 900),
    ("getstarted-d", "/en/get-started", 1440, 900),
    ("pqc-m", "/en/pqc", 390, 844),
    ("fr-method-m", "/fr/method", 390, 844),
]


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, path, w, h in PAGES:
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.goto(BASE + path, wait_until="networkidle")
            pg.wait_for_timeout(400)
            res = {"page": name}

            # A. sticky bar + scroll end measurement
            m = pg.evaluate(MEASURE_JS)
            if m.get("bar"):
                pg.evaluate("window.scrollTo({top: document.documentElement.scrollHeight, behavior: 'instant'})")
                pg.wait_for_timeout(500)
                end = pg.evaluate("""() => {
                    const bar = [...document.querySelectorAll('div,nav,aside,section')].find(e => {
                        const s = getComputedStyle(e);
                        if (s.position !== 'fixed' && s.position !== 'sticky') return false;
                        const b = e.getBoundingClientRect();
                        return b.bottom >= innerHeight - 2 && b.height < innerHeight * 0.25 && b.top > innerHeight * 0.6;
                    });
                    if (!bar) return {bar: false};
                    const main = document.querySelector('main') || document.body;
                    const last = [...main.children].filter(e => e.offsetHeight > 40).pop();
                    const lb = last.getBoundingClientRect();
                    return {bar: true, bar_top: Math.round(bar.getBoundingClientRect().top),
                            last_bottom: Math.round(lb.bottom), overlap: lb.bottom - bar.getBoundingClientRect().top};
                }""")
                res["sticky_end"] = end
            res["bar"] = m.get("bar")
            res["h_overflow"] = m.get("h_overflow")
            res["right_offenders"] = m.get("right_offenders")

            # B. read-time badge position (content pages)
            badge = pg.evaluate("""() => {
                const el = [...document.querySelectorAll('*')].find(e => /^≈\\s*\\d+\\s*MIN/i.test((e.textContent||'').trim()) && e.children.length === 0);
                if (!el) return null;
                const b = el.getBoundingClientRect();
                const adv = document.querySelector('[class*="adv"], .advisory, header .top, .topband');
                let advb = adv ? adv.getBoundingClientRect() : null;
                return {txt: el.textContent.trim().slice(0,20), top: Math.round(b.top), left: Math.round(b.left),
                        w: Math.round(b.width), h: Math.round(b.height),
                        adv_h: advb ? Math.round(advb.bottom) : null, vw: innerWidth};
            }""")
            res["badge"] = badge

            # F. glossary A-Z rail right edge
            if name == "glossary-d":
                rail = pg.evaluate("""() => {
                    const rail = [...document.querySelectorAll('nav, ol, ul')].find(e => /A\\s*B\\s*C|Z/.test(e.textContent.replace(/\\s+/g,' ')) && e.textContent.replace(/\\s+/g,'').length < 60);
                    if (!rail) return null;
                    const b = rail.getBoundingClientRect();
                    return {right: Math.round(b.right), vw: innerWidth, scrollW: rail.scrollWidth, clientW: rail.clientWidth, txt: rail.textContent.replace(/\\s+/g,'')};
                }""")
                res["rail"] = rail

            # D. 404 logo contrast — separate page
            if name == "home-d":
                pg2 = b.new_page(viewport={"width": 1440, "height": 900})
                pg2.goto(BASE + "/en/does-not-exist-404-test", wait_until="networkidle")
                res["404"] = pg2.evaluate("""() => {
                    const imgs = [...document.querySelectorAll('img')].map(e => ({src: e.getAttribute('src'), alt: e.alt}));
                    const marks = [...document.querySelectorAll('svg')].slice(0,3).map(e => ({cls: (e.className||'').toString().slice(0,40), w: e.getBoundingClientRect().width}));
                    const bodyBg = getComputedStyle(document.body).backgroundColor;
                    return {imgs, marks: marks.filter(m => m.w > 20), bodyBg};
                }""")
                pg2.close()

            # E. get-started empty band measurement
            if name == "getstarted-d":
                res["bands"] = pg.evaluate("""() => {
                    const out = [];
                    const main = document.querySelector('main') || document.body;
                    for (const e of main.querySelectorAll('section, .step-wizard, .wizard, [class*="step"]')) {
                        const b = e.getBoundingClientRect();
                        if (b.height > 200) out.push({cls: (e.className||'').toString().slice(0,50), h: Math.round(b.height), txt_len: (e.textContent||'').trim().length});
                    }
                    return out;
                }""")

            # H. pqc mobile header buttons
            if name == "pqc-m":
                pg.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
                pg.wait_for_timeout(300)
                res["header_m"] = pg.evaluate("""() => {
                    const hdr = document.querySelector('header') || document.querySelector('[class*="header"]');
                    if (!hdr) return null;
                    const hb = hdr.getBoundingClientRect();
                    const btns = [...hdr.querySelectorAll('a, button')].map(e => {
                        const b = e.getBoundingClientRect();
                        return {txt: (e.textContent||'').trim().slice(0,22), top: Math.round(b.top), bottom: Math.round(b.bottom), left: Math.round(b.left), right: Math.round(b.right), h: Math.round(b.height)};
                    }).filter(x => x.txt);
                    return {hdr_top: Math.round(hb.top), hdr_h: Math.round(hb.height), vw: innerWidth, btns: btns.slice(-6)};
                }""")

            pg.close()
            OUT[name] = res
            print("measured", name)
        b.close()
    print(json.dumps(OUT, ensure_ascii=False, indent=1)[:6000])
    json.dump(OUT, open("qa/chantier117/adjudication-dom.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
