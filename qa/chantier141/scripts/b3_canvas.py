#!/usr/bin/env python3
"""B3 — canvas animation verifier: per <canvas> element, two element-shots 3s apart,
PIL pixel-diff -> verdict ANIMATING / FROZEN / BLANK. Also verifies presence
of drawn content (non-uniform pixels).

Output: evidence/B3/<slug>.canvas.json + evidence/B3/canvas-summary.json
"""
import asyncio, json, os
from playwright.async_api import async_playwright
from PIL import Image, ImageChops

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/B3"

ROUTES = ["/", "/solutions", "/solutions/startups", "/solutions/security-teams",
          "/solutions/enterprise", "/solutions/engineering-teams", "/how-it-works",
          "/report", "/writing", "/guides/ai-penetration-testing", "/contact"]
VP = (1440, 900)

CANVAS_JS = r"""
(() => Array.from(document.querySelectorAll('canvas')).map((c, i) => {
  const r = c.getBoundingClientRect();
  return {i, y: Math.round(r.top + window.scrollY), w: Math.round(r.width), h: Math.round(r.height),
          cls: (c.className || '').toString().slice(0, 60),
          parent: c.parentElement ? c.parentElement.className.toString().slice(0, 60) : ''};
}))()
"""

def diff_stats(a, b, thresh=8):
    """count pixels differing > thresh across the two images."""
    if os.path.getsize(a) == 0 or os.path.getsize(b) == 0:
        return None
    ia, ib = Image.open(a).convert("L"), Image.open(b).convert("L")
    if ia.size != ib.size:
        return {"error": f"size mismatch {ia.size} vs {ib.size}"}
    d = ImageChops.difference(ia, ib)
    hist = d.histogram()
    changed = sum(hist[thresh + 1:])
    total = ia.size[0] * ia.size[1]
    return {"changed_px": changed, "total_px": total,
            "changed_pct": round(100 * changed / total, 3)}

def uniformity(a):
    """is the canvas blank/uniform? -> content presence check."""
    ia = Image.open(a).convert("L")
    hist = ia.histogram()
    nonbg = sum(hist) - max(hist)  # pixels not of dominant level
    total = ia.size[0] * ia.size[1]
    return {"dominant_pct": round(100 * max(hist) / total, 1)}

async def canvas_route(browser, route):
    slug = (route.strip("/").replace("/", "-") or "home")
    ctx = await browser.new_context(viewport={"width": VP[0], "height": VP[1]})
    page = await ctx.new_page()
    await page.goto(BASE + route, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(2500)
    meta = await page.evaluate(CANVAS_JS)
    results = []
    for c in meta:
        # scroll canvas into view (center), allow reveal transition to finish
        await page.evaluate("(y) => window.scrollTo(0, Math.max(0, y - 300))", c["y"])
        await page.wait_for_timeout(1400)
        el = page.locator("canvas").nth(c["i"])
        try:
            a_path = f"{EV}/{slug}.cv{c['i']}a.png"
            b_path = f"{EV}/{slug}.cv{c['i']}b.png"
            await el.screenshot(path=a_path)
            await page.wait_for_timeout(3000)
            await el.screenshot(path=b_path)
            ds = diff_stats(a_path, b_path)
            uni = uniformity(a_path)
            if ds is None or "error" in ds:
                verdict = "SIZE-MISMATCH"
            elif ds["changed_px"] == 0:
                verdict = "FROZEN" if uni["dominant_pct"] < 99.5 else "BLANK/FROZEN"
            else:
                verdict = "ANIMATING"
            results.append({**c, "diff": ds, "uniform": uni, "verdict": verdict})
        except Exception as e:
            results.append({**c, "error": str(e)[:120]})
    out = {"route": route, "canvases": results}
    with open(f"{EV}/{slug}.canvas.json", "w") as f:
        json.dump(out, f, indent=1)
    await ctx.close()
    return out

async def main():
    os.makedirs(EV, exist_ok=True)
    all_out = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for route in ROUTES:
            try:
                r = await canvas_route(browser, route)
                line = " | ".join(
                    f"cv{i}: {c['w']}x{c['h']} {c['verdict']} changed={c.get('diff',{}).get('changed_px','-')}px" for i, c in enumerate(r["canvases"]))
                print(f"{route:42} {line}")
                all_out.append(r)
            except Exception as e:
                print(f"{route:42} FAILED {e}")
        await browser.close()
    with open(f"{EV}/canvas-summary.json", "w") as f:
        json.dump(all_out, f, indent=1)

if __name__ == "__main__":
    asyncio.run(main())
