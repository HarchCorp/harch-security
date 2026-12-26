#!/usr/bin/env python3
"""B3r — canvas animation audit (re-verify round-1: canvases animate).

Per route: load, find every visible canvas >20x20px, scroll each into view,
take two element screenshots 3s apart, pixel-diff (PIL). Verdict ANIMATING /
STATIC. Reduced-motion variant on 3 representative routes: canvases must be
STATIC under prefers-reduced-motion (fx loops honor matchMedia).
"""
import asyncio, json, os
from playwright.async_api import async_playwright
from PIL import Image, ImageChops

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3r"
os.makedirs(EV, exist_ok=True)

DESKTOP = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
           "/solutions/engineering-teams", "/solutions/enterprise", "/how-it-works",
           "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]
MOBILE = ["/", "/how-it-works", "/guides/ai-penetration-testing"]
REDUCE_ROUTES = ["/", "/solutions/enterprise", "/report"]

FIND_JS = r"""
(() => {
  return Array.from(document.querySelectorAll('canvas')).map((c, i) => {
    const r = c.getBoundingClientRect();
    const cs = getComputedStyle(c);
    return {i, x: Math.round(r.x), y: Math.round(r.y + window.scrollY),
            w: Math.round(r.width), h: Math.round(r.height),
            visible: r.width > 20 && r.height > 20 && cs.visibility !== 'hidden' && cs.display !== 'none',
            cls: (c.className || '').toString().slice(0, 40)};
  }).filter(c => c.visible);
})()
"""

def diff_pct(p1, p2):
    a, b = Image.open(p1).convert("RGB"), Image.open(p2).convert("RGB")
    if a.size != b.size:
        b = b.resize(a.size)
    diff = ImageChops.difference(a, b)
    px = list(diff.getdata())
    changed = sum(1 for p in px if p[0] > 8 or p[1] > 8 or p[2] > 8)
    total = len(px)
    return changed, total


async def audit(page, route, vp, reduce_mode):
    slug = (route.strip("/").replace("/", "-") or "home")
    doc_h = await page.evaluate("document.documentElement.scrollHeight")
    canvases = await page.evaluate(FIND_JS)
    out = []
    for c in canvases:
        try:
            handle = page.locator("canvas").nth(c["i"])
            await handle.scroll_into_view_if_needed(timeout=8000)
            await page.wait_for_timeout(400)
            tag = f"{slug}.{vp}{'-rm' if reduce_mode else ''}.cv{c['i']}"
            p1 = f"{EV}/{tag}a.png"; p2 = f"{EV}/{tag}b.png"
            await handle.screenshot(path=p1)
            await page.wait_for_timeout(3000)
            await handle.screenshot(path=p2)
            changed, total = diff_pct(p1, p2)
            verdict = "ANIMATING" if (changed or 0) > max(30, total * 0.0005) else "STATIC"
            out.append({**c, "changed_px": changed, "total_px": total,
                        "changed_pct": round(100 * changed / total, 3) if total else None,
                        "verdict": verdict, "shots": [p1, p2]})
        except Exception as e:
            out.append({**c, "error": str(e)[:80]})
    return {"route": route, "vp": vp, "reduce": reduce_mode, "docH": doc_h, "canvases": out}


async def run(p, route, vp):
    res = []
    for attempt in (1, 2):
        try:
            browser = await p.chromium.launch(headless=True)
            w, h = (1440, 900) if vp == "desktop" else (390, 844)
            ctx = await browser.new_context(viewport={"width": w, "height": h},
                                            is_mobile=(vp != "desktop"), has_touch=(vp != "desktop"))
            page = await ctx.new_page()
            await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
            await page.wait_for_timeout(3000)
            res.append(await audit(page, route, vp, False))
            if route in REDUCE_ROUTES and vp == "desktop":
                page2 = await ctx.new_page()
                await page2.emulate_media(reduced_motion="reduce")
                await page2.goto(BASE + route, wait_until="networkidle", timeout=45000)
                await page2.wait_for_timeout(3000)
                res.append(await audit(page2, route, vp, True))
            await ctx.close(); await browser.close()
            return res
        except Exception as e:
            try:
                await ctx.close(); await browser.close()
            except Exception:
                pass
            print(f"  {route} {vp} attempt{attempt} FAILED {str(e)[:90]}", flush=True)
            await asyncio.sleep(6)
    return res


async def main():
    results = []
    async with async_playwright() as p:
        jobs = [("desktop", r) for r in DESKTOP] + [("mobile", r) for r in MOBILE]
        for vp, route in jobs:
            res = await run(p, route, vp)
            for r in res:
                for c in r["canvases"]:
                    if "error" in c:
                        print(f"{r['route']:38} {r['vp']:8} rm={int(r['reduce'])} cv{c['i']:2} {c['w']}x{c['h']} ERR {c['error']}", flush=True)
                    else:
                        print(f"{r['route']:38} {r['vp']:8} rm={int(r['reduce'])} cv{c['i']:2} {c['w']}x{c['h']:5} "
                              f"changed={c['changed_px']:7} ({c['changed_pct']}%) -> {c['verdict']}", flush=True)
                results.append(r)
    with open(f"{EV}/canvas.json", "w") as f:
        json.dump(results, f, indent=1)
    print(f"saved {EV}/canvas.json")

if __name__ == "__main__":
    asyncio.run(main())
