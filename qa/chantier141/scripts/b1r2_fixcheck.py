#!/usr/bin/env python3
"""B1r (Round 2) — verify round-1 fix batch on MY routes at mobile 390x844.

Checks (production, commit c4aa9d5 deploy):
  X001/X002/X014 — hero console card clipping on /platform/white-box and
      /platform/black-box: fixed-height windows should no longer amputate
      the mock. Measure scrollHeight vs clientHeight of the hero window
      container + mid-glyph cut probe (any element's rect crossing the
      container bottom edge).
  X022 — home final CTA band h2 clamp floor 1.9rem (30px) at 390px.
  X023 — home operating-loop accordion: row numbers no longer flush to
      container edge (leading padding present), expanded body indent
      aligns with title column.
  X017 — /contact selects: appearance-none styling + mono font applied.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1r"
os.makedirs(OUT, exist_ok=True)

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

HERO_WINDOW_JS = r"""
(() => {
  // find fixed-height hero window cards (the round-1 offenders used
  // overflow-hidden with h-[360/420]px). Now they should be auto-height.
  const out = [];
  document.querySelectorAll('main .overflow-hidden').forEach(el => {
    const cls = (el.getAttribute('class') || '');
    const r = el.getBoundingClientRect();
    if (r.width < 100 || r.height < 120) return;
    // candidate console/mock windows: monospace content or border panels
    const cs = getComputedStyle(el);
    const inner = el.scrollHeight, outer = el.clientHeight;
    const fixedH = /h-\[\d+px\]|h-\d+/.test(cls);
    out.push({cls: cls.slice(0, 140), rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      scrollHeight: el.scrollHeight, clientHeight: el.clientHeight,
      clipped: el.scrollHeight - el.clientHeight,
      childrenCrossingBottom: (() => {
        const box = r.bottom;
        let n = 0, examples = [];
        el.querySelectorAll('*').forEach(ch => {
          const cr = ch.getBoundingClientRect();
          if (cr.height > 0 && cr.bottom > box + 1 && cr.top < box && cr.height > 4) {
            n++;
            if (examples.length < 3) examples.push((ch.textContent||'').trim().slice(0,40));
          }
        });
        return {count: n, examples};
      })()});
  });
  return out;
})()
"""


async def fix_hero(route):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"route": route, "windows": []}
        try:
            await page.goto(BASE + route, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2500)
            res["windows"] = await page.evaluate(HERO_WINDOW_JS)
            slug = route.strip("/").replace("/", "-")
            await page.screenshot(path=f"{OUT}/{slug}.mobile.hero-window.png")
        except Exception as e:
            res["error"] = str(e)[:300]
        await browser.close()
        return res


async def fix_home():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"route": "/", "checks": []}
        try:
            await page.goto(BASE + "/", wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2500)
            # ---- X022: final CTA band h2 font size at 390px
            cta = await page.evaluate("""() => {
              const h2s = Array.from(document.querySelectorAll('h2'));
              const ctaH2 = h2s.find(h => /break into your app/i.test(h.textContent)) || h2s[h2s.length-1];
              if (!ctaH2) return null;
              const cs = getComputedStyle(ctaH2);
              const r = ctaH2.getBoundingClientRect();
              return {text: ctaH2.textContent.trim().slice(0,60), fontSize: cs.fontSize,
                      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]};
            }""")
            res["checks"].append({"check": "X022-cta-h2", **(cta or {})})
            # ---- X023: operating loop accordion rows
            acc = await page.evaluate("""() => {
              // operating loop = details rows with number '01'-'05'
              const details = Array.from(document.querySelectorAll('details')).filter(d =>
                /^0[1-9]$/.test((d.querySelector('summary')||{}).textContent?.trim()?.slice(0,2) || ''));
              return details.slice(0,5).map(d => {
                const s = d.querySelector('summary');
                const sr = s.getBoundingClientRect();
                const num = s.querySelector('.font-mono, [class*="tracking"]');
                const numr = num ? num.getBoundingClientRect() : null;
                // container left edge for padding comparison
                const cont = d.closest('div, section');
                const cr = cont ? cont.getBoundingClientRect() : null;
                return {row: s.textContent.trim().replace(/\\s+/g,' ').slice(0,50),
                  num_left: numr ? Math.round(numr.x) : Math.round(sr.x),
                  summary_left: Math.round(sr.x),
                  container_left: cr ? Math.round(cr.x) : null,
                  leading_gap: numr ? Math.round(numr.x - (cr ? cr.x : sr.x)) : null};
              });
            }""")
            res["checks"].append({"check": "X023-accordion-rows", "rows": acc})
            await page.screenshot(path=f"{OUT}/home.mobile.cta-band.png")
            # scroll to CTA band for the shot
            await page.evaluate("""() => { const h2s = Array.from(document.querySelectorAll('h2'));
              const c = h2s.find(h => /break into your app/i.test(h.textContent));
              if (c) c.scrollIntoView({block:'center'}); }""")
            await page.wait_for_timeout(600)
            await page.screenshot(path=f"{OUT}/home.mobile.cta-band.png")
        except Exception as e:
            res["error"] = str(e)[:300]
        await browser.close()
        return res


async def fix_contact():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"route": "/contact", "checks": []}
        try:
            await page.goto(BASE + "/contact", wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(2200)
            sel = await page.evaluate("""() => {
              const out = [];
              document.querySelectorAll('select').forEach(s => {
                const cs = getComputedStyle(s);
                out.push({id: s.id, appearance: cs.appearance || cs.webkitAppearance,
                  fontFamily: cs.fontFamily, fontSize: cs.fontSize, height: Math.round(s.getBoundingClientRect().height)});
              });
              return out;
            }""")
            res["checks"].append({"check": "X017-selects", "selects": sel})
        except Exception as e:
            res["error"] = str(e)[:300]
        await browser.close()
        return res


async def main():
    out = {"hero_windows": [], "home": None, "contact": None}
    for route in ("/platform/white-box", "/platform/black-box"):
        r = await fix_hero(route)
        out["hero_windows"].append(r)
        print(json.dumps(r, indent=1)[:1800], flush=True)
    out["home"] = await fix_home()
    print(json.dumps(out["home"], indent=1)[:1500], flush=True)
    out["contact"] = await fix_contact()
    print(json.dumps(out["contact"], indent=1)[:900], flush=True)
    with open(f"{OUT}/b1r2_fixcheck.json", "w") as f:
        json.dump(out, f, indent=1)
    print("saved b1r2_fixcheck.json")

asyncio.run(main())
