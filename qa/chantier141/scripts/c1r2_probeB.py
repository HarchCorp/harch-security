#!/usr/bin/env python3
"""C1r probe B — surgical checks:
  B1 /how-it-works hero: step chips vs h1 muted span over time & scroll (reveal mechanism)
  B2 /how-it-works diff mock: precise rects of number spans vs code text spans + crop shots
  B3 /guides/ai-penetration-testing FAQ: are stacked answers really both rendered? crop + styles
  B4 mobile drawer nav mechanism ('Writing','Field guides' links)
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/C1r"

async def new_page(browser):
    ctx = await browser.new_context(
        viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True,
        user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
    return ctx, await ctx.new_page()

async def load(page, path):
    await page.goto(BASE + path, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(2500)

HERO_MEASURE = r"""
(step) => {
  const chipSel = step.chips, paraSel = step.para;
  const grab = (els) => els.map(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    return {t:(e.textContent||'').trim().slice(0,24), x:Math.round(r.left), y:Math.round(r.top+window.scrollY),
      w:Math.round(r.width), h:Math.round(r.height), fs:cs.fontSize, op:cs.opacity, vis:cs.visibility,
      disp:cs.display, tr:cs.transform.slice(0,40), cls:(e.className||'').toString().slice(0,60)}; });
  const chips = Array.from(document.querySelectorAll('button, span, a')).filter(e =>
     /^0[1-5]$/.test((e.textContent||'').trim()) && (e.className||'').toString().includes('font-mono'));
  const paras = Array.from(document.querySelectorAll('h1 span, h1, p')).filter(e =>
     (e.textContent||'').includes('Every one leaves evidence'));
  return {chips: grab(chips.slice(0,6)), paras: grab(paras.slice(0,4)), scrollY: window.scrollY};
}
"""

DIFF_MEASURE = r"""
() => {
  // find diff rows containing 'export async function getInvoicePdf'
  const rows = Array.from(document.querySelectorAll('div, pre, p')).filter(e =>
    /getInvoicePdf|db\.invoice\.findUnique|where: \{ id: req\.params\.id/.test(e.textContent||'') && e.children.length > 0 && e.textContent.length < 400);
  const out = [];
  for (const row of rows.slice(0, 3)) {
    const leaves = [];
    for (const el of row.querySelectorAll('*')) {
      if (el.children.length === 0 && (el.textContent||'').trim()) {
        const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
        leaves.push({t:(el.textContent||'').trim().slice(0,26), x:Math.round(r.left),
          x2:Math.round(r.right), y:Math.round(r.top+window.scrollY), w:Math.round(r.width),
          disp:cs.display, pos:cs.position, cls:(el.className||'').toString().slice(0,44)});
      }
    }
    out.push({rowCls:(row.className||'').toString().slice(0,70), y:Math.round(row.getBoundingClientRect().top+window.scrollY), leaves});
  }
  return out;
}
"""

FAQ_MEASURE = r"""
() => {
  const out = {structure: [], answers: []};
  const qs = Array.from(document.querySelectorAll('details')).slice(0, 8);
  for (const d of qs) {
    const r = d.getBoundingClientRect(); const cs = getComputedStyle(d);
    out.structure.push({open: d.hasAttribute('open'), y: Math.round(r.top+window.scrollY), h: Math.round(r.height),
      summary: (d.querySelector('summary') ? d.querySelector('summary').textContent.trim().slice(0,40) : null),
      cls: (d.className||'').toString().slice(0,50)});
  }
  const ans = Array.from(document.querySelectorAll('details > div, details > p, details p')).filter(e =>
    /scanner matches|replaces human hours|pentest touches data/.test(e.textContent||''));
  for (const a of ans.slice(0, 6)) {
    const r = a.getBoundingClientRect(); const cs = getComputedStyle(a);
    out.answers.push({t:(a.textContent||'').trim().slice(0,30), y:Math.round(r.top+window.scrollY),
      h:Math.round(r.height), op:cs.opacity, vis:cs.visibility, disp:cs.display,
      pos:cs.position, z:cs.zIndex, cls:(a.className||'').toString().slice(0,50)});
  }
  return out;
}
"""

DRAWER_MEASURE = r"""
() => {
  const links = Array.from(document.querySelectorAll('a')).filter(e =>
    ['Writing','Field guides','About','Contact','Status'].includes((e.textContent||'').trim()));
  return links.slice(0, 10).map(e => {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    let chain = []; let a = e;
    for (let k = 0; k < 6 && a; k++, a = a.parentElement) {
      const acs = getComputedStyle(a);
      chain.push({tag: a.tagName, cls: (a.className||'').toString().slice(0,44),
        disp: acs.display, vis: acs.visibility, op: acs.opacity, pos: acs.position,
        tr: acs.transform !== 'none' ? acs.transform.slice(0,36) : 'none',
        clip: acs.clipPath !== 'none' ? 'clip' : 'none', peer: acs.pointerEvents});
    }
    return {t:(e.textContent||'').trim(), x:Math.round(r.left), y:Math.round(r.top), w:Math.round(r.width),
      h:Math.round(r.height), chain};
  });
}
"""

async def main():
    res = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # B1 hero chips over time
        ctx, page = await new_page(browser)
        await load(page, "/how-it-works")
        res["B1_t0"] = await page.evaluate(HERO_MEASURE, {"chips":"", "para":""})
        await page.wait_for_timeout(1200)
        res["B1_t1200"] = await page.evaluate(HERO_MEASURE, {"chips":"", "para":""})
        await page.evaluate("window.scrollTo(0, 400)")
        await page.wait_for_timeout(800)
        res["B1_scrolled400"] = await page.evaluate(HERO_MEASURE, {"chips":"", "para":""})
        await ctx.close()

        # B2 diff rows precise leaves + crop
        ctx, page = await new_page(browser)
        await load(page, "/how-it-works")
        await page.evaluate("window.scrollTo(0, 4650)")
        await page.wait_for_timeout(700)
        res["B2_diff"] = await page.evaluate(DIFF_MEASURE)
        # screenshot of the mock container holding the diff
        el = page.evaluate_handle("""() => {
          const rows = Array.from(document.querySelectorAll('div,pre')).filter(e => /getInvoicePdf/.test(e.textContent||'') && e.textContent.length < 3000);
          let n = rows[0];
          while (n && n.getBoundingClientRect().height < 200) n = n.parentElement;
          return n;
        }""")
        try:
            await el.screenshot(path=f"{OUT}/crop.hiw.diff-mock.png")
        except Exception as e:
            res["B2_shot_err"] = str(e)[:120]
        await ctx.close()

        # B3 FAQ structure + crop
        ctx, page = await new_page(browser)
        await load(page, "/guides/ai-penetration-testing")
        await page.evaluate("window.scrollTo(0, 15850)")
        await page.wait_for_timeout(700)
        res["B3_faq"] = await page.evaluate(FAQ_MEASURE)
        el = page.evaluate_handle("""() => {
          const hdr = Array.from(document.querySelectorAll('h2')).find(h => /Questions, answered/.test(h.textContent||''));
          return hdr ? hdr.closest('section') || hdr.parentElement : null;
        }""")
        try:
            await el.screenshot(path=f"{OUT}/crop.faq.ai-pentest.png")
        except Exception as e:
            res["B3_shot_err"] = str(e)[:120]
        await ctx.close()

        # B4 drawer mechanism on /about
        ctx, page = await new_page(browser)
        await load(page, "/about")
        res["B4_drawer"] = await page.evaluate(DRAWER_MEASURE)
        await ctx.close()

        await browser.close()

    with open(f"{OUT}/probeB.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:7000])

if __name__ == "__main__":
    asyncio.run(main())
