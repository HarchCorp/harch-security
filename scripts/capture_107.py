#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 107 — QA locale du build (protocole 105) :
- console JS : aucune erreur (les 336 pages partagent main.js — la home
  porte les nouveaux blocs 107.A/B/C) ;
- mobile 390×844 : scrollWidth == clientWidth (rien de rogné) ;
- flèches ‹ › visibles en desktop, cachées ≤980px ;
- vision reveal : .has-rv + états is-live/is-past pilotés au scroll ;
- header translucide (backdrop-filter actif) ;
- pilules footer rendues ; rangées « Our software » présentes.
Captures pour le dossier : en-home-top, en-home-software, en-home-vision,
en-home-m (+ en-home-signal pour le carrousel)."""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/harch-security/qa/chantier107/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}

report = {"console_errors": [], "checks": {}}


def shot(pg, name, settle=900):
    pg.wait_for_timeout(settle)
    pg.screenshot(path="%s/%s.png" % (OUT, name))
    print("capture:", name)


with sync_playwright() as p:
    b = p.chromium.launch()

    # ---------- EN desktop ----------
    pg = b.new_page(viewport=DESKTOP)
    errors = []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(1200)

    r = pg.evaluate("""() => {
      const q = s => document.querySelector(s);
      const qa = s => document.querySelectorAll(s);
      const hdr = q('.hdr');
      const cs = getComputedStyle(hdr);
      const arrows = qa('.sig-arrow');
      const arrowVisible = [...arrows].every(a => a.offsetParent !== null);
      const track = q('.sig-track');
      const bleed = q('.sig-slide--bleed');
      const swRows = qa('.c107-sw-row');
      const pills = qa('.footer-soc');
      return {
        sigArrows: arrows.length,
        arrowVisible,
        bleedW: bleed ? bleed.getBoundingClientRect().width : 0,
        trackW: track.getBoundingClientRect().width,
        sigSection: q('.c107-signal') !== null,
        hasSigJs: q('.c107-signal').classList.contains('has-sig-js'),
        hdrBackdrop: cs.backdropFilter || cs.webkitBackdropFilter || '',
        hdrBg: cs.backgroundColor,
        swRows: swRows.length,
        swIdx0: q('.c107-sw-i') ? q('.c107-sw-i').textContent : '',
        pills: pills.length,
        pillLabels: [...qa('.footer-soc-l')].map(x => x.textContent),
        isoSvg: q('.c107-iso') !== null,
        rvLines: qa('.rv-ln').length,
        bodyClass: document.body.className,
        heroH1: q('h1').textContent.trim()
      };
    }""")
    report["checks"]["en_desktop"] = r
    print("EN desktop:", json.dumps(r, indent=1, ensure_ascii=False))

    # carousel : flèche suivante → scrollLeft avance + is-off pose
    pg.click("[data-sig-next]")
    pg.wait_for_timeout(1100)
    r2 = pg.evaluate("""() => {
      const t = document.querySelector('.sig-track');
      const act = document.querySelector('.sig-slide.is-active');
      const off = document.querySelector('.sig-slide.is-off');
      return {scrollLeft: Math.round(t.scrollLeft),
              activeCat: act ? act.getAttribute('data-sig-cat') : null,
              offCount: document.querySelectorAll('.sig-slide.is-off').length};
    }""")
    report["checks"]["carousel_next"] = r2
    print("carousel next:", r2)
    shot(pg, "en-home-signal")

    # vision reveal : scroll pour amener la vision au point focal
    # (scrollIntoView instant — html{scroll-behavior:smooth} anime sinon)
    pg.evaluate("document.querySelector('.vision-sec').scrollIntoView({block:'center',behavior:'instant'})")
    pg.wait_for_timeout(900)
    r3 = pg.evaluate("""() => {
      const sec = document.querySelector('.vision-sec');
      const lines = [...sec.querySelectorAll('.rv-ln')];
      return {hasRv: sec.classList.contains('has-rv'),
              live: lines.findIndex(l => l.classList.contains('is-live')),
              past: lines.filter(l => l.classList.contains('is-past')).length,
              liveColor: getComputedStyle(lines[Math.max(0, lines.findIndex(l => l.classList.contains('is-live')))] || lines[0]).color};
    }""")
    report["checks"]["vision_reveal"] = r3
    print("vision reveal:", r3)
    shot(pg, "en-home-vision")

    # software index
    pg.evaluate("document.querySelector('.c107-sw').scrollIntoView({block:'start',behavior:'instant'})")
    pg.wait_for_timeout(800)
    shot(pg, "en-home-software")
    report["checks"]["swInView"] = pg.evaluate(
        "() => document.querySelectorAll('.c107-sw-row.is-in').length")

    pg.evaluate("window.scrollTo(0, 0)")
    shot(pg, "en-home-top")

    # instruments hall — la scène isométrique (directive 3)
    pg.evaluate("document.querySelector('#instruments').scrollIntoView({block:'start',behavior:'instant'})")
    pg.wait_for_timeout(800)
    shot(pg, "en-home-instruments")

    report["console_errors"] = errors
    print("console errors:", errors)

    # ---------- FR desktop (parité rapide + zéro erreur console) ----------
    pgf = b.new_page(viewport=DESKTOP)
    ferr = []
    pgf.on("console", lambda m: ferr.append(m.text) if m.type == "error" else None)
    pgf.on("pageerror", lambda e: ferr.append(str(e)))
    pgf.goto(BASE + "/fr/", wait_until="load")
    pgf.wait_for_timeout(900)
    rf = pgf.evaluate("""() => ({
      sigArrows: document.querySelectorAll('.sig-arrow').length,
      swRows: document.querySelectorAll('.c107-sw-row').length,
      swFirst: document.querySelector('.c107-sw-i').textContent,
      heroH1: document.querySelector('h1').textContent.trim(),
      rvLines: document.querySelectorAll('.rv-ln').length,
      isoSvg: document.querySelector('.c107-iso') !== null
    })""")
    report["checks"]["fr_desktop"] = rf
    report["console_errors_fr"] = ferr
    print("FR desktop:", json.dumps(rf, ensure_ascii=False), "errors:", ferr)
    pgf.close()

    # ---------- mobile 390×844 ----------
    pgm = b.new_page(viewport=MOBILE)
    merr = []
    pgm.on("console", lambda m: merr.append(m.text) if m.type == "error" else None)
    pgm.on("pageerror", lambda e: merr.append(str(e)))
    pgm.goto(BASE + "/en/", wait_until="load")
    pgm.wait_for_timeout(900)
    rm = pgm.evaluate("""() => ({
      sw: document.documentElement.scrollWidth,
      cw: document.documentElement.clientWidth,
      arrowsHidden: [...document.querySelectorAll('.sig-arrow')].every(a => a.offsetParent === null),
      isoHidden: getComputedStyle(document.querySelector('.c107-iso-wrap')).display === 'none',
      chainM: document.querySelectorAll('.chain-m li').length
    })""")
    report["checks"]["en_mobile"] = rm
    report["console_errors_mobile"] = merr
    print("EN mobile:", rm, "errors:", merr)
    shot(pgm, "en-home-m")
    # sw==cw sur toute la hauteur (scroll par pas)
    bad = []
    h = pgm.evaluate("document.body.scrollHeight")
    for y in range(0, h, 700):
        pgm.evaluate("window.scrollTo(0, %d)" % y)
        pgm.wait_for_timeout(120)
        d = pgm.evaluate("() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]")
        if d[0] != d[1]:
            bad.append((y, d))
    report["checks"]["mobile_sw_cw_steps"] = {"steps": len(range(0, h, 700)), "violations": bad}
    print("mobile sw==cw steps:", report["checks"]["mobile_sw_cw_steps"])

    b.close()

with open("/home/z/my-project/harch-security/qa/chantier107/selfcheck.json", "w") as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print("report → qa/chantier107/selfcheck.json")
