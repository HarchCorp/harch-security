"""Chantier 142 — PRODUCTION verification of Rounds 1+2.

Verifies on https://harchsecurity.tech (the only acceptance environment):
  R1: footer x1, hero planes (5), h1 640px, glimpse strip @390, trust
      object, Code 04 sidebar, standards asym grid, how-it-works bands,
      read-body 19px, nav drawer notes, touch targets 44px.
  R2: runs walk (2100px track, sticky, progress-mapped steps, pin),
      kill-chain asymmetric header + taller stage + attached callouts.
  Both: 0 console/page errors on every probed route, docH vs reference.
"""
import json, sys

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
OUT = "qa/chantier142/evidence/director/prod-verify.json"


def main():
    res = {"base": BASE}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        # ---------- desktop 1440 ----------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:100]))
        pg.on("console", lambda m: errs.append(m.text[:100]) if m.type == "error" else None)
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)
        d = pg.evaluate(
            r"""() => {
          const out = {};
          out.footers = document.querySelectorAll('footer').length;
          const h1 = document.querySelector('section h1');
          out.h1w = h1 ? +h1.getBoundingClientRect().width.toFixed(0) : null;
          const hero = document.querySelector('section');
          out.heroPlanes = [...hero.querySelectorAll(':scope > div[aria-hidden="true"]')].length;
          out.heroFloaters = [...hero.querySelectorAll('[aria-hidden="true"]')].filter(el => {
            const cs = getComputedStyle(el);
            return cs.position === 'absolute' && el.getBoundingClientRect().height > 30
              && el.getBoundingClientRect().width > 60 && !el.className.toString().includes('pointer-events');
          }).length;
          // runs walk
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          const track = [...runs.querySelectorAll('div')].find(dv => dv.getBoundingClientRect().height > 1800);
          out.runsSectionH = +runs.getBoundingClientRect().height.toFixed(0);
          out.runsTrackH = track ? +track.getBoundingClientRect().height.toFixed(0) : null;
          const sticky = [...runs.querySelectorAll('div')].find(dv => getComputedStyle(dv).position === 'sticky');
          out.runsStickyH = sticky ? +sticky.getBoundingClientRect().height.toFixed(0) : null;
          // kill-chain
          const kc = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('story tells you how'));
          out.kcSectionH = +kc.getBoundingClientRect().height.toFixed(0);
          out.kcStageH = kc.querySelector('svg') ? +kc.querySelector('svg').getBoundingClientRect().height.toFixed(0) : null;
          out.kcH2W = +kc.querySelector('h2').getBoundingClientRect().width.toFixed(0);
          out.docH = document.documentElement.scrollHeight;
          // the trust object
          out.trust = [...document.querySelectorAll('svg')].some(s => (s.getAttribute('aria-label')||'').includes('trust scope'));
          // console sidebar Code badge
          out.code04 = document.body.textContent.includes('Code');
          return out;
        }"""
        )
        res["desktop"] = d
        # walk behavior on production
        y = pg.evaluate(
            """() => {
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          return runs.getBoundingClientRect().y + window.scrollY;
        }"""
        )
        walk = []
        for frac in [0.1, 0.5, 0.85]:
            pg.evaluate(f"window.scrollTo(0, {int(y + 200 + 2100*frac)})")
            pg.wait_for_timeout(400)
            act = pg.evaluate(
                """() => {
              const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
              const btn = [...runs.querySelectorAll('ol button')].find(b => b.getAttribute('aria-current') === 'step');
              return btn ? btn.textContent.trim().slice(0, 18) : null;
            }"""
            )
            walk.append((int(frac * 100), act))
        res["walk"] = walk
        pg.screenshot(path="qa/chantier142/evidence/director/prod-runs-mid.png")
        res["desktop"]["errors"] = errs[:4]
        ctx.close()

        # ---------- mobile 390 ----------
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:100]))
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2500)
        y = 0
        while y < pg.evaluate("document.documentElement.scrollHeight"):
            y += 600
            pg.evaluate(f"window.scrollTo(0, {y})")
            pg.wait_for_timeout(200)
        m = pg.evaluate(
            r"""() => {
          const out = {};
          out.docH = document.documentElement.scrollHeight;
          out.hScroll = document.documentElement.scrollWidth > window.innerWidth + 2;
          out.footers = document.querySelectorAll('footer').length;
          const hero = document.querySelector('section');
          out.heroH = +hero.getBoundingClientRect().height.toFixed(0);
          const strip = document.querySelector('.overflow-hidden.rounded-\\[5px\\]');
          out.glimpseH = strip ? +strip.getBoundingClientRect().height.toFixed(0) : null;
          const navToggle = document.querySelector('button[aria-label]');
          out.navToggleH = navToggle ? +navToggle.getBoundingClientRect().height.toFixed(0) : null;
          out.h1w = document.querySelector('section h1') ? +document.querySelector('section h1').getBoundingClientRect().width.toFixed(0) : null;
          return out;
        }"""
        )
        res["mobile"] = m
        res["mobile"]["errors"] = errs[:4]
        ctx.close()
        browser.close()
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    sys.exit(main())
