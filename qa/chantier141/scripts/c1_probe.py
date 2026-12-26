#!/usr/bin/env python3
"""C1 verification probes for the mobile geometry sweep (chantier 141).

Subcommands:
  header  <route>                     — header/drawer hit-test probe (interactive-overlap FP check)
  region  <route> <y> <tag> [q...]    — scroll to y, screenshot viewport, measure elements matching text queries
  drawer  <route>                     — open mobile drawer, screenshot, measure link tap targets
"""
import sys, json, os, asyncio

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/c1probes"
os.makedirs(OUT, exist_ok=True)

VP = {"width": 390, "height": 844, "is_mobile": True, "has_touch": True,
      "user_agent": ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                     "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")}


async def newpage(p):
    browser = await p.chromium.launch(headless=True)
    ctx = await browser.new_context(viewport=VP, device_scale_factor=2)
    page = await ctx.new_page()
    return browser, ctx, page


HEADER_JS = r"""
(() => {
  const out = {points: [], headerEls: [], drawer: null, suspects: []};
  const probe = (x, y) => {
    const el = document.elementFromPoint(x, y);
    if (!el) return null;
    const r = el.getBoundingClientRect();
    return {x, y, tag: el.tagName, text: (el.textContent||'').trim().slice(0,40),
      cls: (el.className||'').toString().slice(0,80), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
      cursor: getComputedStyle(el).cursor, pe: getComputedStyle(el).pointerEvents};
  };
  [[83,25],[100,25],[200,25],[300,25],[354,22],[354,45],[20,60],[370,60]].forEach(pt => out.points.push(probe(pt[0], pt[1])));
  // inventory of interactive-ish elements in the top 100px of viewport
  document.querySelectorAll('a, button, [role=button]').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.height > 0 && r.top < 100 && r.bottom > 0) {
      out.headerEls.push({tag: el.tagName, text: (el.textContent||el.getAttribute('aria-label')||'').trim().slice(0,40),
        aria: el.getAttribute('aria-label'), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
        display: getComputedStyle(el).display, pe: getComputedStyle(el).pointerEvents,
        z: getComputedStyle(el).zIndex});
    }
  });
  // the suspects: any element containing text 'Field guides' or 'Writing' or 'Solutions' anywhere in DOM with its chain
  const wanted = ['Field guides', 'Writing', 'Solutions', 'Platform', 'Research'];
  document.querySelectorAll('a, button, [role=button], summary').forEach(el => {
    const t = (el.textContent||'').trim();
    if (wanted.includes(t)) {
      const chain = [];
      let n = el;
      for (let k=0; k<7 && n && n !== document.body; k++, n = n.parentElement) {
        const cs = getComputedStyle(n);
        const r = n.getBoundingClientRect();
        chain.push({tag: n.tagName, cls: (n.className||'').toString().slice(0,60),
          display: cs.display, pos: cs.position, transform: cs.transform, translate: cs.translate,
          overflow: cs.overflow, h: Math.round(r.height), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
          hidden: n.hasAttribute('hidden'), inert: n.hasAttribute('inert'), ariaHidden: n.getAttribute('aria-hidden')});
      }
      const r = el.getBoundingClientRect();
      out.suspects.push({text: t, tag: el.tagName, rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
        display: getComputedStyle(el).display, pe: getComputedStyle(el).pointerEvents, cursor: getComputedStyle(el).cursor, chain});
    }
  });
  // drawer element state
  const drawer = document.querySelector('.lg\\:hidden.fixed');
  if (drawer) {
    const r = drawer.getBoundingClientRect(); const cs = getComputedStyle(drawer);
    out.drawer = {cls: drawer.className.toString().slice(0,120), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
      transform: cs.transform, translate: cs.translate, display: cs.display, ariaHidden: drawer.getAttribute('aria-hidden'), inert: drawer.hasAttribute('inert')};
  }
  return out;
})()
"""

MEASURE_JS = r"""
(queries) => {
  const res = [];
  const leaves = [];
  document.querySelectorAll('body *').forEach(el => {
    if (el.children.length === 0 && (el.textContent||'').trim().length > 1) leaves.push(el);
  });
  for (const q of queries) {
    const hits = leaves.filter(el => el.textContent.includes(q)).slice(0, 6);
    for (const el of hits) {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      res.push({query: q, tag: el.tagName, text: el.textContent.trim().slice(0,70),
        rect: [Math.round(r.left), Math.round(r.top + window.scrollY), Math.round(r.width), Math.round(r.height)],
        scrollW: el.scrollWidth, clientW: el.clientWidth, scrollH: el.scrollHeight, clientH: el.clientHeight,
        overflowX: cs.overflowX, overflowY: cs.overflowY, fontSize: cs.fontSize, whiteSpace: cs.whiteSpace,
        textOverflow: cs.textOverflow, cls: (el.className||'').toString().slice(0,80),
        parentCls: (el.parentElement ? (el.parentElement.className||'').toString().slice(0,80) : null),
        parentOverflow: el.parentElement ? getComputedStyle(el.parentElement).overflowX + '/' + getComputedStyle(el.parentElement).overflowY : null});
    }
  }
  return res;
}
"""


async def cmd_header(route):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser, ctx, page = await newpage(p)
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)
        await page.screenshot(path=f"{OUT}/{route.strip('/') or 'home'}.header-closed.png")
        data = await page.evaluate(HEADER_JS)
        # also open the drawer and capture
        burger = page.locator("button[aria-label='Open menu']").first
        try:
            await burger.click(timeout=3000)
            await page.wait_for_timeout(700)
            await page.screenshot(path=f"{OUT}/{route.strip('/') or 'home'}.drawer-open.png")
            drawer_links = await page.evaluate("""() => {
              const out = [];
              document.querySelectorAll('div.lg\\\\:hidden.fixed a').forEach(el => {
                const r = el.getBoundingClientRect();
                out.push({text: (el.textContent||'').trim().slice(0,30), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]});
              });
              return out;
            }""")
            data["drawer_open_links"] = drawer_links[:20]
        except Exception as e:
            data["drawer_error"] = str(e)[:200]
        await ctx.close(); await browser.close()
    with open(f"{OUT}/{route.strip('/') or 'home'}.header.json", "w") as f:
        json.dump(data, f, indent=1)
    print(json.dumps(data, indent=1)[:7000])


async def cmd_region(route, y, tag, queries):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser, ctx, page = await newpage(p)
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        await page.evaluate(f"window.scrollTo(0, {y})")
        await page.wait_for_timeout(800)
        await page.screenshot(path=f"{OUT}/{tag}.png")
        data = {"route": route, "y": y}
        if queries:
            data["measure"] = await page.evaluate(MEASURE_JS, queries)
        await ctx.close(); await browser.close()
    with open(f"{OUT}/{tag}.json", "w") as f:
        json.dump(data, f, indent=1)
    print(json.dumps(data, indent=1)[:6000])


async def cmd_drawer(route):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser, ctx, page = await newpage(p)
        await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2000)
        burger = page.locator("button[aria-label='Open menu']").first
        await burger.click()
        await page.wait_for_timeout(700)
        await page.screenshot(path=f"{OUT}/{route.strip('/') or 'home'}.drawer-open2.png")
        # tap-target quality of drawer links + scroll drawer
        links = await page.evaluate("""() => {
          const out = [];
          const drawer = document.querySelector('div.lg\\\\:hidden.fixed');
          drawer.querySelectorAll('a').forEach(el => {
            const r = el.getBoundingClientRect();
            const cs = getComputedStyle(el);
            out.push({text: (el.textContent||'').trim().slice(0,30), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
              fs: cs.fontSize, lh: cs.lineHeight});
          });
          return out;
        }""")
        await ctx.close(); await browser.close()
    print(json.dumps(links, indent=1)[:5000])


def main():
    cmd = sys.argv[1]
    if cmd == "header":
        asyncio.run(cmd_header(sys.argv[2]))
    elif cmd == "region":
        asyncio.run(cmd_region(sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5:]))
    elif cmd == "drawer":
        asyncio.run(cmd_drawer(sys.argv[2]))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
