#!/usr/bin/env python3
"""B2r deep-dive #6 — the real black-box setup wizard ('Point it at a URL' section,
Next: Access → / ← Back) + 'Walk one run' numbered steps + /report prev/next finding."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

SEC_TXT_JS = """(needle) => {
  const secs = Array.from(document.querySelectorAll('main section'));
  const sec = secs.find(s => s.innerText.toLowerCase().includes(needle.toLowerCase()));
  return sec ? sec.innerText.slice(0, 600) : null;
}"""

STEP_JS = r"""(() => {
  return Array.from(document.querySelectorAll('main button')).map((b, i) => {
    const sec = b.closest('section');
    const h = sec ? (sec.querySelector('h2,h3') || {}).textContent || (sec.innerText.split('\n')[0] || '') : '';
    return {i, t: (b.textContent || '').trim().slice(0, 30), sec: h.trim().slice(0, 40),
            aria_exp: b.getAttribute('aria-expanded'), y: Math.round(b.getBoundingClientRect().y + window.scrollY)};
  });
})()"""


async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)

        # ---- wizard: 'Point it at a URL' section ----
        w = {}
        t0 = await page.evaluate(SEC_TXT_JS, "point it at a url")
        w["step0_head"] = (t0 or "").split("\n")[:6]
        nxt = page.locator("button", has_text="Next:")
        w["next_count"] = await nxt.count()
        if await nxt.count():
            await nxt.first.scroll_into_view_if_needed(timeout=3000)
            await page.wait_for_timeout(900)
            await page.screenshot(path=f"{OUT}/platform-black-box.wizard-step0.png")
            await nxt.first.click(timeout=4000)
            await page.wait_for_timeout(700)
            t1 = await page.evaluate(SEC_TXT_JS, "point it at a url")
            w["step1_head"] = (t1 or "").split("\n")[:6]
            await page.screenshot(path=f"{OUT}/platform-black-box.wizard-step1.png")
            # second next if still present
            if await page.locator("button", has_text="Next:").count():
                await page.locator("button", has_text="Next:").first.click(timeout=4000)
                await page.wait_for_timeout(700)
                t2 = await page.evaluate(SEC_TXT_JS, "point it at a url")
                w["step2_head"] = (t2 or "").split("\n")[:6]
                await page.screenshot(path=f"{OUT}/platform-black-box.wizard-step2.png")
            # back
            back = page.locator("button", has_text="← Back")
            if await back.count():
                await back.first.click(timeout=4000)
                await page.wait_for_timeout(700)
                tb = await page.evaluate(SEC_TXT_JS, "point it at a url")
                w["back_head"] = (tb or "").split("\n")[:6]
        out["wizard"] = w

        # ---- numbered steps: 'Walk one run' accordion ----
        s = {}
        btns = await page.evaluate(STEP_JS)
        steps = [b for b in btns if b["sec"].startswith("Walk one run")]
        s["n"] = len(steps)
        # their aria states via dedicated query
        states0 = await page.evaluate(r"""() => Array.from(document.querySelectorAll('main button'))
            .filter(b => /^0\d/.test((b.textContent||'').trim()))
            .map(b => ({t: (b.textContent||'').trim().slice(0,26), exp: b.getAttribute('aria-expanded')}))""")
        s["states0"] = states0
        if steps:
            el = page.locator(f"main button >> nth={steps[1]['i']}")
            await el.scroll_into_view_if_needed(timeout=3000)
            await page.wait_for_timeout(900)
            await el.click(timeout=4000)
            await page.wait_for_timeout(600)
            states1 = await page.evaluate(r"""() => Array.from(document.querySelectorAll('main button'))
                .filter(b => /^0\d/.test((b.textContent||'').trim()))
                .map(b => ({t: (b.textContent||'').trim().slice(0,26), exp: b.getAttribute('aria-expanded')}))""")
            s["states1"] = states1
            await page.screenshot(path=f"{OUT}/platform-black-box.step2-open.png")
        out["numbered_steps"] = s

        # ---- /report finding reader prev/next ----
        await page.goto(BASE + "/report", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        r = {}
        btns = await page.evaluate(STEP_JS)
        nav = [b for b in btns if ("prev" in b["t"].lower() or "next" in b["t"].lower())]
        r["nav_buttons"] = nav
        cur = await page.evaluate("""() => {
          const m = document.querySelector('main').innerText.match(/finding 00\\d/i);
          return m ? m[0] : null;
        }""")
        r["finding_before"] = cur
        nb = [b for b in nav if "next" in b["t"].lower()]
        if nb:
            el = page.locator(f"main button >> nth={nb[0]['i']}")
            await el.scroll_into_view_if_needed(timeout=3000)
            await page.wait_for_timeout(900)
            await el.click(timeout=4000)
            await page.wait_for_timeout(700)
            r["finding_after_next"] = await page.evaluate("""() => {
              const m = document.querySelector('main').innerText.match(/finding 00\\d/i);
              return m ? m[0] : null;
            }""")
            await page.screenshot(path=f"{OUT}/report.next-finding.png")
            pb = [b for b in nav if "prev" in b["t"].lower()]
            if pb:
                el = page.locator(f"main button >> nth={pb[0]['i']}")
                await el.click(timeout=4000)
                await page.wait_for_timeout(700)
                r["finding_after_prev"] = await page.evaluate("""() => {
                  const m = document.querySelector('main').innerText.match(/finding 00\\d/i);
                  return m ? m[0] : null;
                }""")
        out["report_reader"] = r
        await ctx.close()
        await browser.close()

    with open(f"{OUT}/deepdive6.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:4500])

asyncio.run(main())
