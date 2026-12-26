#!/usr/bin/env python3
"""A3 probe: measure right-edge/width consistency of key article blocks + locate overlapping texts.
Usage: a3_probe_blocks.py <route> <vp>
"""
import asyncio, json, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
VPS = {"tablet": (768, 1024), "laptop": (1280, 800)}


async def main(route, vp):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
        page = await ctx.new_page()
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        data = await page.evaluate(r"""
        () => {
          const out = {blocks: [], overlaps: []};
          // measure main article-grid blocks: h1, meta grid, toc, tldr, body sections
          const sels = ['h1', 'main > section', 'article', '[class*=tldr]', '[class*=toc]',
                        '[class*=meta]', '[class*=card]', '[class*=grid]', 'footer'];
          const seen = new Set();
          for (const sel of sels) {
            for (const el of document.querySelectorAll(sel)) {
              const r = el.getBoundingClientRect();
              if (r.width < 50 || r.height < 20) continue;
              const key = sel + '|' + Math.round(r.width) + 'x' + Math.round(r.height);
              if (seen.has(key)) continue;
              seen.add(key);
              out.blocks.push({sel, x: Math.round(r.left), y: Math.round(r.top + scrollY),
                               w: Math.round(r.width), h: Math.round(r.height),
                               right: Math.round(r.right),
                               cls: (el.className || '').toString().slice(0, 60),
                               text: (el.textContent || '').trim().slice(0, 40)});
            }
          }
          // locate specific texts flagged by geometry
          const targets = ['NIST SP 800-115', '03A', 'WORKFLOW', 'Read the letter'];
          const all = document.querySelectorAll('a, span, div, p, h2, h3, li');
          for (const el of all) {
            const t = (el.textContent || '').trim();
            for (const tg of targets) {
              if (t.includes(tg) && t.length < 200 && el.children.length <= 1) {
                const r = el.getBoundingClientRect();
                if (r.width > 0)
                  out.overlaps.push({match: tg, text: t.slice(0, 60), tag: el.tagName,
                    x: Math.round(r.left), y: Math.round(r.top + scrollY),
                    w: Math.round(r.width), h: Math.round(r.height)});
                break;
              }
            }
          }
          return out;
        }
        """)
        await ctx.close(); await browser.close()
    print(json.dumps(data, indent=1)[:5000])


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
