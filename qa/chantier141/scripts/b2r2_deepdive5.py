#!/usr/bin/env python3
"""B2r deep-dive #5 — map /platform/black-box buttons to their sections; find
the attack-run Next/Back wizard; step it; also /report finding-reader next/prev."""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from h141 import BASE, EV, VIEWPORTS

OUT = f"{EV}/B2r"

MAP_JS = r"""(() => {
  return Array.from(document.querySelectorAll('main button')).map((b, i) => {
    const sec = b.closest('section');
    let head = null;
    if (sec) {
      const h = sec.querySelector('h2, h3');
      head = h ? h.textContent.trim().slice(0, 50) : (sec.innerText.split('\n')[0] || '').slice(0, 50);
    }
    const r = b.getBoundingClientRect();
    return {i, t: (b.textContent || '').trim().slice(0, 30), aria_exp: b.getAttribute('aria-expanded'),
            aria_lbl: b.getAttribute('aria-label'), sec: head, y: Math.round(r.y + window.scrollY),
            x: Math.round(r.x), w: Math.round(r.width), h: Math.round(r.height)};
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
        out["bb_buttons"] = await page.evaluate(MAP_JS)
        # find the attack-run wizard: section whose heading matches 'attack run'
        wiz = [b for b in out["bb_buttons"] if b["sec"] and "attack run" in b["sec"].lower()]
        out["bb_wizard_buttons"] = wiz
        # click Next in the attack-run section specifically
        nextbtns = [b for b in wiz if "next" in b["t"].lower()]
        backbtns = [b for b in wiz if "back" in b["t"].lower()]
        out["next_back"] = {"next": nextbtns, "back": backbtns}
        if nextbtns:
            n0 = nextbtns[0]
            el = page.locator(f"main button >> nth={n0['i']}")
            await el.scroll_into_view_if_needed(timeout=3000)
            await page.wait_for_timeout(1000)
            before_txt = await page.evaluate("""(i) => {
              const b = document.querySelectorAll('main button')[i];
              return b.closest('section').innerText.slice(0, 500);
            }""", n0["i"])
            await el.click(timeout=4000)
            await page.wait_for_timeout(600)
            after_txt = await page.evaluate("""(i) => {
              const b = document.querySelectorAll('main button')[i];
              return b.closest('section').innerText.slice(0, 500);
            }""", n0["i"])
            out["wizard_next_effect"] = {"changed": before_txt != after_txt,
                                          "before_head": before_txt[:160], "after_head": after_txt[:160]}
            await page.screenshot(path=f"{OUT}/platform-black-box.attackrun-next.png")
        # report route: finding reader prev/next
        await page.goto(BASE + "/report", wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2200)
        out["report_buttons"] = await page.evaluate(MAP_JS)
        await ctx.close()
        await browser.close()
    with open(f"{OUT}/deepdive5.json", "w") as f:
        json.dump(out, f, indent=1)
    # print compact
    for r in ("bb_buttons",):
        print("##", r)
        for b in out[r]:
            print(f"  [{b['i']:2d}] {b['t'][:26]!r:28} sec={b['sec']!r} y={b['y']} x={b['x']} aria_exp={b['aria_exp']}")
    print("wizard_next_effect:", json.dumps(out.get("wizard_next_effect"), indent=1)[:600])

asyncio.run(main())
