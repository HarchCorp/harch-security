#!/usr/bin/env python3
"""Chantier 170 — the five VLM claims, settled with DOM proof on production:
  A. header CTA contrast over light sections (white-on-white?)
  B. footer link contrast + wordmark ramp
  C. hero badge 'Web app · 68d' clipping
  D. same-bar / standards band imbalance (left card vs right column)
  E. nav tone vs header background coherence while scrolling
"""
import json
from playwright.sync_api import sync_playwright

PROD = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier170/evidence"

def probe(pw):
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(PROD, wait_until="networkidle")
    pg.wait_for_timeout(1000)
    R = {}

    # --- C. hero badge clip: any element with 'Web app' overflowing its box
    R["hero_badges"] = pg.evaluate("""() => {
      const out = [];
      const els = document.querySelectorAll('main *');
      for (const el of els) {
        const t = (el.textContent || '').trim();
        if (t.startsWith('Web app') && t.length < 40 && el.children.length === 0) {
          const r = el.getBoundingClientRect();
          const p = el.closest('.overflow-hidden, [class*="overflow"] , [class*="rounded"]');
          const pr = p ? p.getBoundingClientRect() : null;
          out.push({
            text: t, x: r.x, y: r.y, w: r.width, h: r.height,
            clippedByParent: pr ? (r.right > pr.right + 1 || r.left < pr.left - 1) : null,
            scrollW: el.scrollWidth, clientW: el.clientWidth,
          });
        }
      }
      return out.slice(0, 6);
    }""")

    # --- A/E. walk the page: at each 200px step, read header tone, header bg,
    #     and the CTA's computed background — the truth about white-on-white
    R["header_walk"] = pg.evaluate("""async () => {
      const steps = [];
      const header = document.querySelector('.site-header');
      const cta = header ? header.querySelector('.btn-primary') : null;
      const H = document.body.scrollHeight;
      for (let y = 0; y <= H - 900; y += 200) {
        window.scrollTo(0, y);
        await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
        await new Promise(r => setTimeout(r, 60));
        if (!header) break;
        const tone = header.getAttribute('data-tone');
        const hb = getComputedStyle(header).backgroundColor;
        const cb = cta ? getComputedStyle(cta).backgroundColor : null;
        const cc = cta ? getComputedStyle(cta).color : null;
        steps.push({ y, tone, hb, cb, cc });
      }
      window.scrollTo(0, 0);
      return steps;
    }""")

    # dedupe the walk: keep only steps where tone/bg combos change + first/last
    walk = R["header_walk"]
    dedup = []
    prev = None
    for s in walk:
        key = (s["tone"], s["hb"], s["cb"])
        if key != prev:
            dedup.append(s)
            prev = key
    R["header_walk_dedup"] = dedup
    del R["header_walk"]

    # --- B. footer link contrast + wordmark opacity
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    pg.wait_for_timeout(1200)
    R["footer"] = pg.evaluate("""() => {
      const footer = document.querySelector('footer') || document.querySelector('body > div:last-of-type');
      const links = footer ? footer.querySelectorAll('a') : [];
      const sample = [];
      for (const a of links) {
        if (sample.length >= 8) break;
        const cs = getComputedStyle(a);
        sample.push({ text: (a.textContent||'').trim().slice(0,24), color: cs.color });
      }
      // the big wordmark: any svg/text with HARCH SECURITY
      let wm = null;
      for (const el of footer ? footer.querySelectorAll('*') : []) {
        if ((el.getAttribute('aria-label') || '').includes('HARCH SECURITY')) {
          const cs = getComputedStyle(el);
          wm = { tag: el.tagName, aria: el.getAttribute('aria-label'), opacity: cs.opacity, fill: cs.fill, color: cs.color };
          break;
        }
      }
      return { linkSample: sample, wordmark: wm };
    }""")

    # --- D. same-bar: the three square tiles + the standards band balance
    R["samebar"] = pg.evaluate("""() => {
      // find the section containing 'holds itself to the same bar'
      const secs = [...document.querySelectorAll('main section')];
      const sec = secs.find(s => (s.textContent || '').includes('holds itself to the same bar'));
      if (!sec) return { found: false };
      const tiles = [...sec.querySelectorAll('[class*="aspect-square"]')].map(t => {
        const r = t.getBoundingClientRect();
        return { w: Math.round(r.width), h: Math.round(r.height) };
      });
      // standards band: 'defensible guest' section grid children heights
      const band = secs.find(s => (s.textContent || '').includes('defensible guest'));
      let bandInfo = null;
      if (band) {
        const grid = band.querySelector('[class*="grid"]');
        if (grid) {
          const kids = [...grid.children].map(k => {
            const r = k.getBoundingClientRect();
            return { w: Math.round(r.width), h: Math.round(r.height) };
          });
          bandInfo = kids;
        }
      }
      return { found: true, tiles, band: bandInfo };
    }""")

    # screenshots for the record
    pg.evaluate("window.scrollTo(0, 0)")
    pg.wait_for_timeout(600)
    pg.locator(".site-header").screenshot(path=f"{OUT}/header-top.png")
    # a light-section header state (statement area is paper — scroll to it)
    pg.evaluate("window.scrollTo(0, 2400)")
    pg.wait_for_timeout(900)
    pg.locator(".site-header").screenshot(path=f"{OUT}/header-paper.png")
    b.close()
    return R

with sync_playwright() as pw:
    result = probe(pw)
print(json.dumps(result, indent=1)[:4000])
