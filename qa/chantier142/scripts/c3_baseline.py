"""C3-2 — forensic re-verification of the four BASELINE.md §4.3 facts.

Independent instruments, live domains, 1440×900 + 390×844:
  F1 section heights (doc, hero, ways-in, kill-chain, runs, notes,
     standards, CTA) post-reveal;
  F2 the runs 1360-vs-2402 gap (heights + sticky/scroll-track anatomy);
  F3 the +22% mobile height (initial vs fully-revealed docH — the
     artifact-vs-real check on capture state);
  F4 hero layer counts (background planes, canvas, console window, chips).

Writes evidence/C3/c3baseline-<site>-<vp>.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from c3_common import SITES, slow_scroll, save

from playwright.sync_api import sync_playwright

SECTIONS_JS = r"""
() => {
  const main = document.querySelector('main') || document.body;
  const secs = [...main.querySelectorAll('section')];
  return secs.map((s, i) => {
    const r = s.getBoundingClientRect();
    const cs = getComputedStyle(s);
    return {
      i, tag: s.tagName.toLowerCase(), h: Math.round(r.height),
      y: Math.round(r.y + scrollY), w: Math.round(r.width),
      pad: cs.paddingTop + '/' + cs.paddingBottom,
      head: (s.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 90),
      sticky: [...s.querySelectorAll('*')].filter(
        n => getComputedStyle(n).position === 'sticky').map(
        n => ({cls: (n.className || '').toString().slice(0, 60),
               h: Math.round(n.getBoundingClientRect().height),
               w: Math.round(n.getBoundingClientRect().width),
               top: getComputedStyle(n).top,
               parentH: Math.round(n.parentElement.getBoundingClientRect().height),
               parentCls: (n.parentElement.className || '').toString().slice(0, 60)})),
    };
  });
}
"""

HERO_JS = r"""
() => {
  const main = document.querySelector('main') || document.body;
  const secs = [...main.querySelectorAll('section')];
  const hero = secs[0];
  if (!hero) return null;
  const vw = window.innerWidth;
  const r = hero.getBoundingClientRect();
  const out = {heroH: Math.round(r.height), vw,
              bgPlanes: [], floaters: [], canvases: [], bigEls: []};
  for (const n of hero.querySelectorAll('*')) {
    const cs = getComputedStyle(n);
    const b = n.getBoundingClientRect();
    const w = Math.round(b.width), h = Math.round(b.height);
    if (n.tagName.toLowerCase() === 'canvas')
      out.canvases.push({w, h, display: cs.display, z: cs.zIndex});
    if (cs.position === 'absolute' || cs.position === 'fixed') {
      const full = w >= vw * 0.9;
      if (full) out.bgPlanes.push({
        tag: n.tagName.toLowerCase(), w, h, z: cs.zIndex,
        cls: (n.className || '').toString().slice(0, 70),
        bg: (cs.backgroundImage || 'none').slice(0, 60),
        opacity: cs.opacity,
      });
      else if (h >= 40) out.floaters.push({
        tag: n.tagName.toLowerCase(), w, h, z: cs.zIndex,
        cls: (n.className || '').toString().slice(0, 70),
        shadow: (cs.boxShadow || 'none').slice(0, 80),
      });
    }
    if (h >= 300 && cs.position !== 'absolute' && cs.position !== 'fixed' &&
        n.tagName.toLowerCase() !== 'canvas')
      out.bigEls.push({tag: n.tagName.toLowerCase(), w, h,
                       cls: (n.className || '').toString().slice(0, 70)});
  }
  out.footers = document.querySelectorAll('footer').length;
  return out;
}
"""

RUNS_JS = r"""
() => {
  const main = document.querySelector('main') || document.body;
  const secs = [...main.querySelectorAll('section')];
  let runs = null, idx = -1;
  for (let i = 0; i < secs.length; i++) {
    const t = (secs[i].textContent || '').toLowerCase();
    if (t.includes('runs at every step') || t.includes('operating loop')) {
      runs = secs[i]; idx = i; break;
    }
  }
  if (!runs) return null;
  const r = runs.getBoundingClientRect();
  const words = (runs.textContent || '').trim().split(/\s+/).length;
  const nodes = runs.querySelectorAll('*').length;
  const sticky = [...runs.querySelectorAll('*')].filter(
    n => getComputedStyle(n).position === 'sticky').map(n => {
    const b = n.getBoundingClientRect();
    // the scroll track = the sticky element's offset parent chain height
    let track = null, tp = n.parentElement;
    while (tp && tp !== runs) {
      const tb = tp.getBoundingClientRect();
      if (tb.height > b.height * 1.2) { track = Math.round(tb.height); break; }
      tp = tp.parentElement;
    }
    return {cls: (n.className || '').toString().slice(0, 70),
           w: Math.round(b.width), h: Math.round(b.height),
           top: getComputedStyle(n).top, track,
           trackCls: tp ? (tp.className || '').toString().slice(0, 70) : ''};
  });
  return {idx, h: Math.round(r.height), y: Math.round(r.y + scrollY),
          words, nodes, sticky,
          head: (runs.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 70)};
}
"""

DOC_JS = "() => ({docH: document.documentElement.scrollHeight, " \
          "hScroll: document.documentElement.scrollWidth > innerWidth + 2})"


def measure(page, site, vp_label):
    data = {"site": site, "vp": vp_label}
    data["doc_initial"] = page.evaluate(DOC_JS)
    slow_scroll(page, step=650, dwell=0.13, settle=0.8)
    data["doc_revealed"] = page.evaluate(DOC_JS)
    data["sections"] = page.evaluate(SECTIONS_JS)
    data["hero"] = page.evaluate(HERO_JS)
    data["runs"] = page.evaluate(RUNS_JS)
    return data


def main():
    plan = [("1440x900", 1440, 900), ("390x844", 390, 844)]
    for site in ("harch", "trident"):
        base = SITES[site]
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for label, w, h in plan:
                ctx = browser.new_context(viewport={"width": w, "height": h})
                page = ctx.new_page()
                page.goto(base + "/", timeout=45000,
                          wait_until="domcontentloaded")
                page.wait_for_timeout(1500)
                data = measure(page, site, label)
                save(f"c3baseline-{site}-{label}.json", data)
                rr = data.get("runs") or {}
                print(f"{site} {label}: docH init={data['doc_initial']['docH']} "
                      f"revealed={data['doc_revealed']['docH']} "
                      f"runs={rr.get('h')} sections={len(data['sections'])} "
                      f"footers={data['hero']['footers']}")
                ctx.close()
            browser.close()


if __name__ == "__main__":
    main()
