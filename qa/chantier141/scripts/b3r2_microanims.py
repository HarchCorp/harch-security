#!/usr/bin/env python3
"""B3r — micro-animation audit on production (motion/temporal domain).

Per route: 
  1. document.getAnimations() inventory (names, playStates) at load and after
     scrolling to animated sections — CSS keyframe animations must be RUNNING.
  2. .draw-line strokes: after full reveal, computed stroke-dashoffset must be 0
     (lines drawn); any left at --len = invisible line.
  3. .h-type clip: after settle, scrollWidth <= clientWidth (typing complete,
     text not clipped).
  4. Home kill-chain SMIL: screenshot-diff the diagram 3s apart (probe pulses).
  5. /report reading-progress bar: width must grow with scroll.
"""
import asyncio, json, os
from playwright.async_api import async_playwright
from PIL import Image, ImageChops

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3r"

ANIMS_JS = r"""
(() => {
  const an = document.getAnimations();
  const names = {};
  for (const a of an) {
    const n = (a.animationName || a.transitionProperty || (a.effect && a.effect.getKeyframes && a.effect.getKeyframes()[0] && a.effect.getKeyframes()[0].animationName) || '?').toString();
    const key = n.slice(0, 30);
    names[key] = names[key] || {n: 0, states: {}};
    names[key].n += 1;
    names[key].states[a.playState] = (names[key].states[a.playState] || 0) + 1;
  }
  return {total: an.length, names};
})()
"""

DRAWLINE_JS = r"""
(() => {
  return Array.from(document.querySelectorAll('.draw-line')).map((el, i) => {
    const cs = getComputedStyle(el);
    return {i, dashoffset: cs.strokeDashoffset, dasharray: cs.strokeDasharray,
            len: el.style.getPropertyValue('--len') || null,
            w: Math.round(el.getBoundingClientRect().width)};
  });
})()
"""

HTYPE_JS = r"""
(() => {
  return Array.from(document.querySelectorAll('.h-type')).map((el, i) => {
    const clipped = el.scrollWidth > el.clientWidth + 1;
    return {i, scrollW: el.scrollWidth, clientW: el.clientWidth, clipped,
            text: (el.textContent || '').slice(0, 40)};
  });
})()
"""

PROGRESS_JS = r"""
(() => {
  const bar = document.querySelector('.rp-toolbar .h-full.bg-acid-night, [class*="bg-acid-night"].h-full');
  if (!bar) return null;
  const r = bar.getBoundingClientRect();
  return {w: Math.round(r.width), pct: bar.style.width};
})()
"""


def diff_shots(p1, p2):
    a, b = Image.open(p1).convert("RGB"), Image.open(p2).convert("RGB")
    if a.size != b.size:
        b = b.resize(a.size)
    d = ImageChops.difference(a, b)
    px = list(d.getdata())
    return sum(1 for p in px if p[0] > 8 or p[1] > 8 or p[2] > 8)


async def run(p, route, vp="desktop"):
    slug = (route.strip("/").replace("/", "-") or "home")
    for attempt in (1, 2):
        try:
            browser = await p.chromium.launch(headless=True)
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(2500)
            anims_top = await page.evaluate(ANIMS_JS)
            # scroll to bottom slowly to trigger everything, then measure finals
            doc_h = await page.evaluate("document.documentElement.scrollHeight")
            y = 0
            while y < doc_h:
                await page.evaluate(f"window.scrollTo(0, {y})")
                await page.wait_for_timeout(250)
                y += 700
            await page.evaluate(f"window.scrollTo(0, {doc_h})")
            await page.wait_for_timeout(1500)
            drawlines = await page.evaluate(DRAWLINE_JS)
            htypes = await page.evaluate(HTYPE_JS)
            anims_bottom = await page.evaluate(ANIMS_JS)
            extra = {}
            # SMIL / kill-chain region diff (home): scroll to kill chain, diff 3s
            if route == "/":
                kc = page.locator("text=The kill chain").first
                try:
                    await kc.scroll_into_view_if_needed(timeout=5000)
                    await page.wait_for_timeout(700)
                    q1, q2 = f"{EV}/home.killchain.a.png", f"{EV}/home.killchain.b.png"
                    await page.screenshot(path=q1, clip={"x": 0, "y": 300, "width": 1440, "height": 520})
                    await page.wait_for_timeout(3000)
                    await page.screenshot(path=q2, clip={"x": 0, "y": 300, "width": 1440, "height": 520})
                    extra["killchain_diff_px"] = diff_shots(q1, q2)
                except Exception as e:
                    extra["killchain_err"] = str(e)[:80]
            if route == "/report":
                await page.evaluate("window.scrollTo(0, 0)")
                await page.wait_for_timeout(800)
                p0 = await page.evaluate(PROGRESS_JS)
                await page.evaluate("window.scrollTo(0, 3000)")
                await page.wait_for_timeout(800)
                p1 = await page.evaluate(PROGRESS_JS)
                extra["progress_at0"] = p0
                extra["progress_at3000"] = p1
            await ctx.close(); await browser.close()
            return {"route": route, "anims_top": anims_top, "anims_bottom": anims_bottom,
                    "drawlines": drawlines, "htypes": htypes, "extra": extra}
        except Exception as e:
            try:
                await ctx.close(); await browser.close()
            except Exception:
                pass
            print(f"  {route} attempt{attempt} FAILED {str(e)[:90]}", flush=True)
            await asyncio.sleep(6)
    return None


async def main():
    routes = ["/", "/solutions", "/solutions/enterprise", "/how-it-works", "/report"]
    results = []
    async with async_playwright() as p:
        for route in routes:
            r = await run(p, route)
            if r:
                print(f"{route:38} animsTop={r['anims_top']['total']:3} animsBottom={r['anims_bottom']['total']:3} "
                      f"drawlines={len(r['drawlines'])} (undrawn={sum(1 for d in r['drawlines'] if d['dashoffset'] not in ('0px', '0'))}) "
                      f"htypes={len(r['htypes'])} (clipped={sum(1 for h in r['htypes'] if h['clipped'])}) "
                      f"extra={json.dumps(r['extra'])[:140]}", flush=True)
                top_names = {k: v['n'] for k, v in r['anims_top']['names'].items() if v['n'] >= 1}
                print(f"    top anims: {json.dumps(top_names)[:340]}")
                results.append(r)
    with open(f"{EV}/microanims.json", "w") as f:
        json.dump(results, f, indent=1)
    print(f"saved {EV}/microanims.json")

if __name__ == "__main__":
    asyncio.run(main())
