#!/usr/bin/env python3
"""C2 DOM probe 5 — FAQ answer ancestry on /platform/agents: why do answer
paragraphs (h=97) overflow their 68px group containers and overlap each other?"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c2"

JS = """
() => {
  const grab = (txt) => Array.from(document.querySelectorAll('body *')).filter(el =>
    el.children.length === 0 && (el.textContent||'').trim().startsWith(txt)).map(el => {
    const chain = [];
    let n = el;
    for (let k = 0; k < 8 && n.parentElement; k++) {
      const b = n.getBoundingClientRect();
      const cs = getComputedStyle(n);
      chain.push({tag: n.tagName.toLowerCase(),
        cls: (n.className||'').toString().slice(0, 60),
        y: Math.round(b.y + scrollY), h: Math.round(b.height),
        overflow: cs.overflow, display: cs.display,
        maxH: cs.maxHeight, opacity: cs.opacity, visibility: cs.visibility,
        transform: cs.transform !== 'none' ? cs.transform.slice(0, 40) : 'none'});
      n = n.parentElement;
    }
    return chain;
  });
  return {a: grab('Yes — planned. Findings are'), b: grab('Because a delivered finding is'),
          q: grab('Is Jira or GitHub issues')};
}
"""

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        await page.goto(BASE + "/platform/agents", wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(2500)
        res = await page.evaluate(JS)
        print(json.dumps(res, indent=1)[:4500])
        with open(f"{OUT}/deep_probe5.json", "w") as f:
            json.dump(res, f, indent=1)
        await ctx.close(); await browser.close()

asyncio.run(main())