#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 107 — arbitrage par mesure DOM des allégations VLM finales
(protocole 105/106 : ne corriger que ce que la mesure confirme)."""
import json

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8088"

ALLEGATIONS_JS = """
() => {
  const out = {};

  // A1 — flèche ‹ gauche chevauche la carte-titre de la slide plein-cadre ?
  const arrowL = document.querySelector('.sig-arrow[data-sig-prev], .sig-nav .sig-arrow:first-of-type, .sig-arrow');
  const arrows = [...document.querySelectorAll('.sig-arrow')];
  out.arrows = arrows.length;
  if (arrowL) {
    const a = arrowL.getBoundingClientRect();
    out.arrowL = {x: Math.round(a.x), y: Math.round(a.y), w: Math.round(a.width), h: Math.round(a.height)};
    const card = document.querySelector('.sig-slide--bleed .sig-slide-card');
    if (card) {
      const c = card.getBoundingClientRect();
      out.bleedCard = {x: Math.round(c.x), y: Math.round(c.y), w: Math.round(c.width), h: Math.round(c.height)};
      // intersection
      const ix = Math.max(0, Math.min(a.right, c.right) - Math.max(a.x, c.x));
      const iy = Math.max(0, Math.min(a.bottom, c.bottom) - Math.max(a.y, c.y));
      out.arrowCardOverlap = Math.round(ix * iy);
    }
  }

  // A2 — espace avant virgule dans le H1 ?
  const h1 = document.querySelector('.hero h1, h1');
  out.h1Text = h1 ? JSON.stringify(h1.textContent) : null;

  // A3 — flèche lime ↘ hors du bouton CTA primaire ?
  const cta = [...document.querySelectorAll('.hero a.btn, .hero .btn, .hero a[class*=btn]')].slice(0,3);
  out.heroCtas = cta.map(el => {
    const r = el.getBoundingClientRect();
    const svg = el.querySelector('svg');
    const sr = svg ? svg.getBoundingClientRect() : null;
    return {t: (el.textContent||'').trim().slice(0,30),
            box: {x:Math.round(r.x), y:Math.round(r.y), w:Math.round(r.width), h:Math.round(r.height)},
            svgInside: sr ? {inside: (sr.x >= r.x && sr.right <= r.right && sr.y >= r.y && sr.bottom <= r.bottom),
                              x:Math.round(sr.x), w:Math.round(sr.width)} : null};
  });

  // A4 — bandeau « Published ... » tronqué par le header (position sticky) ?
  // la zone au-dessus de .c93-signal : quel est l'élément juste avant ?
  const sig = document.querySelector('.c93-signal');
  if (sig) {
    let prev = sig.previousElementSibling;
    out.prevOfSignal = prev ? prev.className.slice(0,60) : null;
    const r = sig.getBoundingClientRect();
    out.signalTop = Math.round(r.top + window.scrollY);
    out.hdrH = Math.round(document.querySelector('.hdr').getBoundingClientRect().height);
  }

  // A5 — bouton scroll-top chevauche la frange ?
  const top = document.querySelector('[data-to-top], .to-top, button.to-top');
  if (top) {
    const r = top.getBoundingClientRect();
    out.toTop = {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)};
    const track = document.querySelector('.sig-track');
    if (track) {
      const t = track.getBoundingClientRect();
      const ix = Math.max(0, Math.min(r.right, t.right) - Math.max(r.x, t.x));
      const iy = Math.max(0, Math.min(r.bottom, t.bottom) - Math.max(r.y, t.y));
      out.toTopTrackOverlap = Math.round(ix * iy);
    }
  }

  // A6 — LEARN MORE : « bloc noir vide » à côté ? (dans .c93-more)
  const more = document.querySelector('.c93-more');
  if (more) {
    const kids = [...more.querySelectorAll('a, button, .c93-more-card > *')].map(el => {
      const r = el.getBoundingClientRect();
      const st = getComputedStyle(el);
      return {tag: el.tagName, cls: (el.className||'').toString().slice(0,40),
              txt: (el.textContent||'').trim().slice(0,40),
              bg: st.backgroundColor, x: Math.round(r.x), y: Math.round(r.y),
              w: Math.round(r.width), h: Math.round(r.height)};
    });
    out.moreKids = kids.slice(0, 12);
    // grille 50/50 ?
    const grid = more.querySelector('.c93-more-in');
    if (grid) {
      const cols = getComputedStyle(grid).gridTemplateColumns;
      out.moreGrid = cols;
      const ph = more.querySelector('.c93-more-ph, .c93-photo, picture');
      const card = more.querySelector('.c93-more-card');
      if (ph && card) {
        out.moreCols = {photo: Math.round(ph.getBoundingClientRect().width),
                        card: Math.round(card.getBoundingClientRect().width)};
      }
    }
  }

  // A7 — footer : capture précédente montrait l'overlay ? vérifier l'état
  out.navOvOpen = !!document.querySelector('.nav-ov.is-open, [data-nav-open], .navov.is-open');

  // A8 — advisory : croix de fermeture position/taillle
  const x = document.querySelector('.advisory-x');
  if (x) {
    const r = x.getBoundingClientRect();
    const body = document.body.getBoundingClientRect();
    out.advisoryX = {x: Math.round(r.x), right: Math.round(body.width - r.right), w: Math.round(r.width), h: Math.round(r.height)};
  }

  // A9 — chips : espacement hétérogène ?
  const chips = [...document.querySelectorAll('.sig-tag')];
  out.chips = chips.map(c => { const r = c.getBoundingClientRect();
    return {t: (c.textContent||'').trim(), w: Math.round(r.width), h: Math.round(r.height)}; });

  // A10 — tuiles header : frontière visible ?
  const tiles = [...document.querySelectorAll('.hdr .hdr-ctl button, .hdr button[data-search-open], .hdr button[data-open-nav]')];
  out.tiles = tiles.map(t => { const r = t.getBoundingClientRect(); const st = getComputedStyle(t);
    return {lbl: t.getAttribute('aria-label') || t.textContent.trim().slice(0,10),
            w: Math.round(r.width), h: Math.round(r.height),
            border: st.borderColor, bg: st.backgroundColor}; });

  return out;
}
"""

MOBILE_JS = """
() => {
  const out = {};
  // A11 — mobile : ligne tronquée sous le bandeau advisory ?
  out.sw = document.documentElement.scrollWidth;
  out.cw = document.documentElement.clientWidth;
  const adv = document.querySelector('.advisory');
  if (adv) {
    const r = adv.getBoundingClientRect();
    out.advisory = {w: Math.round(r.width), h: Math.round(r.height)};
    // contenu du bandeau déborde-t-il ?
    const pin = adv.querySelector('.advisory-in');
    out.advisoryInOverflowX = pin ? pin.scrollWidth > pin.clientWidth + 1 : null;
  }
  // hero coupé ?
  const h1 = document.querySelector('h1');
  if (h1) {
    const r = h1.getBoundingClientRect();
    out.h1 = {w: Math.round(r.width), clipped: r.width > window.innerWidth + 1};
  }
  // flèches cachées en mobile ?
  const arrows = [...document.querySelectorAll('.sig-arrow')];
  out.arrowHidden = arrows.map(a => getComputedStyle(a).display === 'none');
  return out;
}
"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1600, "height": 900})
    pg.goto(BASE + "/en/", wait_until="load")
    pg.wait_for_timeout(1000)
    # scroller au carrousel pour les mesures de chevauchement
    pg.evaluate("() => {const el = document.querySelector('.c93-signal');"
                "window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 60);}")
    pg.wait_for_timeout(400)
    r1 = pg.evaluate(ALLEGATIONS_JS)
    print("=== DESKTOP (carrousel) ===")
    print(json.dumps(r1, indent=1, ensure_ascii=False)[:3500])

    pm = b.new_page(viewport={"width": 390, "height": 844})
    pm.goto(BASE + "/en/", wait_until="load")
    pm.wait_for_timeout(800)
    r2 = pm.evaluate(MOBILE_JS)
    print("=== MOBILE 390 ===")
    print(json.dumps(r2, indent=1, ensure_ascii=False)[:1200])
    b.close()
