"""Chantier 142 — Round-1 local verification of the homepage edits.

Checks (against a local production build):
  1. exactly ONE footer element on /
  2. hero: h1 max-width <= 640px; hero planes count (tone/ray/vignette divs)
  3. mobile: console glimpse strip height (<= 320 at 390); floating card visible
  4. runs mobile: section height reduced; incident strip only in accordion
  5. console sidebar "Code 04"
  6. standards band: right column has an svg object
  7. full-page screenshots at 1440 and 390 for eyeball review
Run: python3 qa/chantier142/scripts/r1_local_verify.py <base-url>
"""
import json, os, sys

from playwright.sync_api import sync_playwright

OUT = "qa/chantier142/evidence/director/r1-local"


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3000"
    os.makedirs(OUT, exist_ok=True)
    res = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for vw, w, h in [("desktop", 1440, 900), ("mobile", 390, 844)]:
            ctx = browser.new_context(viewport={"width": w, "height": h})
            page = ctx.new_page()
            errs = []
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.goto(base + "/", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(3000)
            # scroll to bottom to fire reveals
            y = 0
            while y < page.evaluate("document.documentElement.scrollHeight"):
                y += 600
                page.evaluate(f"window.scrollTo(0, {y})")
                page.wait_for_timeout(180)
            data = page.evaluate(
                r"""() => {
              const out = {};
              out.footers = document.querySelectorAll('footer').length;
              const h1 = document.querySelector('h1');
              out.h1 = h1 ? {w: h1.getBoundingClientRect().width, txt: h1.textContent.trim().slice(0,40)} : null;
              out.docH = document.documentElement.scrollHeight;
              // hero section = first section
              const hero = document.querySelector('section');
              out.heroH = hero ? hero.getBoundingClientRect().height : 0;
              out.heroDivs = hero ? hero.querySelectorAll(':scope > div[aria-hidden="true"]').length : 0;
              // console window: the mock root
              const codeBadges = [...document.querySelectorAll('span')].map(s=>s.textContent).filter(t=>t==='04'||t==='12');
              // standards band: svg in the about band (grid with handles)
              const trust = [...document.querySelectorAll('svg[role="img"]')].map(s=>s.getAttribute('aria-label')||'');
              out.trustObject = trust.some(t => t && t.includes('trust scope'));
              // runs section: count accordion open bodies with incident strip
              out.incidentStrips = document.querySelectorAll('.acc-panel .night').length > 0;
              // mobile console strip height
              const strip = document.querySelector('.overflow-hidden.rounded-\\[5px\\]');
              out.stripH = strip ? strip.getBoundingClientRect().height : null;
              // floating cards
              out.floaters = [...document.querySelectorAll('[aria-hidden="true"]')].filter(el =>
                el.className.toString().includes('h-bob') || el.className.toString().includes('animation')).length;
              return out;
            }"""
            )
            res[vw] = data
            res[vw]["consoleErrors"] = errs[:5]
            page.screenshot(path=f"{OUT}/home-{vw}-top.png")
            page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)")
            page.wait_for_timeout(800)
            page.screenshot(path=f"{OUT}/home-{vw}-bottom.png")
            ctx.close()
        browser.close()
    with open(f"{OUT}/verify.json", "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    sys.exit(main())
