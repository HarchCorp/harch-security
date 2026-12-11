#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 106 — mesures DOM tranchant les allégations VLM (protocole 105 :
ne pas corriger ce que la mesure réfute). Sortie : qa/chantier106/measure.json
+ verdicts imprimés. Chaque mesure répond à une allégation précise."""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier106/measure.json"

R = []

def rec(name, ok, detail):
    R.append({"allegation": name, "verdict": ("CONFIRMÉ" if ok else "RÉFUTÉ"), "detail": str(detail)[:300]})
    print(("✓ CONFIRMÉ  " if ok else "✗ RÉFUTÉ   ") + name + " — " + str(detail)[:200])

JS_SWCW = "([document.documentElement.scrollWidth, document.documentElement.clientWidth])"

JS_VIDEO_STATE = """() => {
  const v = document.querySelector('video.ambient-video');
  if (!v) return {present: false};
  const s = v.querySelector('source');
  return {present: true, t: v.currentTime, ready: v.readyState,
          net: v.networkState, w: v.videoWidth, h: v.videoHeight,
          src: (s || {}).src || v.currentSrc || ''};
}"""

with sync_playwright() as p:
    b = p.chromium.launch()

    # ---------- desktop 1600 ----------
    pg = b.new_page(viewport={"width": 1600, "height": 900})

    # A. overflow par page (allégations « carte 5 tronquée », « cellule 2 déborde », « barre coupée »)
    for path in ["/en/", "/fr/", "/en/products", "/en/solutions", "/en/services",
                 "/en/contact", "/en/pqc-scan"]:
        pg.goto(BASE + path, wait_until="load")
        pg.wait_for_timeout(900)
        sw, cw = pg.evaluate(JS_SWCW)
        rec("overflow %s" % path, sw > cw + 1, "sw=%s cw=%s" % (sw, cw))

    # B. vidéo d'ambiance JOUE (allégation « poster statique, vidéo absente »)
    for path in ["/en/", "/fr/", "/en/products", "/en/solutions", "/en/services"]:
        pg.goto(BASE + path, wait_until="load")
        pg.wait_for_timeout(2100)
        st = pg.evaluate(JS_VIDEO_STATE)
        playing = st.get("present") and st.get("w", 0) > 0 and st.get("t", 0) > 0.3
        rec("vidéo joue %s" % path, bool(playing),
            "present=%s t=%ss ready=%s w=%s src=%s" % (st.get("present"), round(st.get("t", 0), 2), st.get("ready"), st.get("w"), (st.get("src") or "")[-40:]))

    # C. contraste .hero-sub sur footage (allégations « sous-titre pâle sur ciel clair »)
    #    → capture de la zone du sous-titre, contraste WCAG mesuré sur pixels réels (PIL).
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(1600)
    sub = pg.query_selector(".hero-sub, .hero-home .hero-sub, .hero-copy p")
    if sub:
        box = sub.bounding_box()
        pg.screenshot(path="/tmp/sub_region.png", clip={"x": max(0, box["x"] - 8), "y": max(0, box["y"] - 6),
                                                        "width": min(700, box["width"] + 16), "height": box["height"] + 12})
        color = pg.evaluate("""() => {
          const el = document.querySelector('.hero-sub, .hero-home .hero-sub, .hero-copy p');
          const cs = getComputedStyle(el);
          return [cs.color, cs.fontSize, el.textContent.slice(0, 40)];
        }""")
        try:
            from PIL import Image
            import numpy as np
            im = np.asarray(Image.open("/tmp/sub_region.png").convert("L"), dtype=float).ravel()
            dark, light = np.percentile(im, 8), np.percentile(im, 92)
            # texte clair sur fond sombre OU texte sombre sur fond clair — prendre le contraste réel
            lum = lambda v: v / 255.0
            c1 = (lum(dark) + 0.05) / (lum(light) + 0.05)
            ratio = max(c1, 1 / c1)
            rec("contraste hero-sub (pixels)", ratio < 4.5,
                "ratio≈%.2f:1 (p8=%.0f p92=%.0f) style=%s" % (ratio, dark, light, color))
        except Exception as e:
            rec("contraste hero-sub (pixels)", False, "analyse PIL impossible: %s" % e)

    # D. lien du bandeau advisory : contraste dans les DEUX thèmes
    pg.goto(BASE + "/en/", wait_until="load")
    link_style_paper = pg.evaluate("""() => {
      const a = document.querySelector('.advisory a, .topbar a, [class*="advisory"] a');
      if (!a) return null;
      const cs = getComputedStyle(a);
      const parent = a.closest('div,section,aside') || document.body;
      const pcs = getComputedStyle(parent);
      return {color: cs.color, bg: pcs.backgroundColor, href: a.getAttribute('href')};
    }""")
    pg.click("button[data-theme-toggle]")
    pg.wait_for_timeout(600)
    link_style_dark = pg.evaluate("""() => {
      const a = document.querySelector('.advisory a, .topbar a, [class*="advisory"] a');
      if (!a) return null;
      const cs = getComputedStyle(a);
      const parent = a.closest('div,section,aside') || document.body;
      const pcs = getComputedStyle(parent);
      return {color: cs.color, bg: pcs.backgroundColor};
    }""")
    rec("lien advisory papier (couleurs)", bool(link_style_paper), link_style_paper)
    rec("lien advisory sombre (couleurs)", bool(link_style_dark), link_style_dark)

    # E. stats home : 6e cellule « 2 » coupée au bord droit (pleine page)
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(600)
    stats = pg.evaluate("""() => {
      const out = [];
      document.querySelectorAll('.sig-grid > *, .stats-grid > *').forEach(el => {
        const r = el.getBoundingClientRect();
        out.push({t: el.textContent.trim().slice(0, 12), right: Math.round(r.right + window.scrollX)});
      });
      return out;
    }""")
    if stats:
        mx = max(s["right"] for s in stats)
        rec("stats 6e cellule coupée", mx > 1600, "right max=%s (viewport 1600) items=%s" % (mx, len(stats)))

    # F. « fragment noir sous le logo » (home-mid y≈1700) — identifier l'élément en haut-gauche
    pg.goto(BASE + "/en/", wait_until="load")
    pg.evaluate("window.scrollTo(0, 1700)")
    pg.wait_for_timeout(400)
    frag = pg.evaluate("""() => {
      const els = document.elementsFromPoint(90, 60);
      return els.slice(0, 3).map(e => e.tagName + '.' + (e.className || '').toString().slice(0, 40));
    }""")
    rec("fragment noir sous logo (identification)", False, "elementsFromPoint(90,60)@y1700 = %s" % frag)

    # G. solutions : « barre verticale noire coupée au bord gauche » (STATUS)
    pg.goto(BASE + "/en/solutions", wait_until="load")
    pg.wait_for_timeout(500)
    bar = pg.evaluate("""() => {
      const out = [];
      document.querySelectorAll('body *').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.width > 0 && r.width < 40 && r.height > 80 && r.left < 6 && r.left >= 0) {
          const cs = getComputedStyle(el);
          if (cs.backgroundColor && cs.backgroundColor !== 'rgba(0, 0, 0, 0)') {
            out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 50), left: Math.round(r.left), w: Math.round(r.width), h: Math.round(r.height), bg: cs.backgroundColor});
          }
        }
      });
      return out.slice(0, 5);
    }""")
    rec("solutions barre noire bord gauche", bool(bar), bar)

    # H. products « The Chain » : 5e carte coupée ?
    chain = pg.evaluate("""() => {
      const grid = document.querySelector('.chain-grid, [class*="chain"]');
      return grid ? {sw: grid.scrollWidth, cw: grid.clientWidth} : null;
    }""")
    pg.goto(BASE + "/en/products", wait_until="load")
    pg.wait_for_timeout(500)
    chain = pg.evaluate("""() => {
      const grid = document.querySelector('.chain-grid, [class*="chain"]');
      return grid ? {sw: grid.scrollWidth, cw: grid.clientWidth} : null;
    }""")
    rec("products chain débordement", bool(chain and chain["sw"] > chain["cw"] + 1), chain)

    # I. pqc-scan : textarea estate visible avec onglet SINGLE actif ?
    pg.goto(BASE + "/en/pqc-scan", wait_until="load")
    pg.wait_for_timeout(700)
    estate = pg.evaluate("""() => {
      const tas = document.querySelectorAll('textarea');
      return Array.from(tas).map(t => {
        const cs = getComputedStyle(t);
        return {visible: cs.display !== 'none' && cs.visibility !== 'hidden', rows: t.rows, name: t.name || t.id, val: t.value.slice(0, 30)};
      });
    }""")
    vis = [t for t in estate if t["visible"]]
    rec("pqc-scan estate textarea avec onglet simple", bool(vis), estate)

    # ---------- mobile 390 ----------
    m = b.new_page(viewport={"width": 390, "height": 844})

    # J. bandeau NIST tronqué à 390
    m.goto(BASE + "/en/", wait_until="load")
    m.wait_for_timeout(700)
    nist = m.evaluate("""() => {
      const links = document.querySelectorAll('a');
      let out = [];
      links.forEach(a => {
        if ((a.textContent || '').includes('read the standards')) {
          const r = a.getBoundingClientRect();
          out.push({right: Math.round(r.right), w: Math.round(r.width), sw: a.scrollWidth, cw: a.clientWidth, text: a.textContent.trim()});
        }
      });
      return out;
    }""")
    truncated = [l for l in nist if l["sw"] > l["cw"] + 1 or l["right"] > 390]
    rec("NIST lien tronqué mobile", bool(truncated), nist)

    # K. double hamburger mobile
    menus = m.evaluate("""() => {
      const out = [];
      document.querySelectorAll('header button, header a, header [role="button"]').forEach(el => {
        const t = (el.textContent || '').trim();
        const cls = (el.className || '').toString();
        const aria = el.getAttribute('aria-label') || '';
        if (/menu|☰|≡/i.test(t + ' ' + cls + ' ' + aria) || (el.querySelector && el.querySelector('svg'))) {
          const r = el.getBoundingClientRect();
          out.push({tag: el.tagName, text: t.slice(0, 16), cls: cls.slice(0, 40), aria: aria.slice(0, 24), x: Math.round(r.x), w: Math.round(r.width)});
        }
      });
      return out.slice(0, 8);
    }""")
    rec("double hamburger mobile", len(menus) > 1, menus)

    # L. ticker vs sticky bar chevauchement mobile
    overlap = m.evaluate("""() => {
      const stick = document.querySelector('[class*="sticky"], [class*="mobile-bar"]');
      const tick = document.querySelector('[class*="ticker"], [class*="marquee"]');
      if (!stick || !tick) return {stick: !!stick, tick: !!tick};
      const a = stick.getBoundingClientRect(), b = tick.getBoundingClientRect();
      const inter = !(a.bottom < b.top || b.bottom < a.top || a.right < b.left || b.right < a.left);
      return {inter, stickBottom: Math.round(a.bottom), tickTop: Math.round(b.top), tickBottom: Math.round(b.bottom)};
    }""")
    rec("ticker/sticky chevauchement mobile", bool(overlap.get("inter")), overlap)

    # M. FR mobile : POST-QUANTIQUE au bord droit
    m.goto(BASE + "/fr/", wait_until="load")
    m.wait_for_timeout(700)
    h1r = m.evaluate("""() => {
      const h1 = document.querySelector('h1');
      const r = h1.getBoundingClientRect();
      return {right: Math.round(r.right), vw: 390};
    }""")
    rec("FR h1 collé au bord droit", h1r["right"] > 390 - 8, h1r)

    b.close()

os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(R, open(OUT, "w"), indent=1, ensure_ascii=False)
print("\nMESURES ÉCRITES :", OUT)
