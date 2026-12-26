"""Chantier 142 — homepage component-level geometry probe (both sites).

For Harch: measure every direct structural child of the page root div at
desktop + mobile. For Trident: same over its main children.

Usage: python3 qa/chantier142/scripts/baseline_home_geom.py
"""
import json, os, sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "qa", "chantier142", "baseline")

JS = r"""
() => {
  const out = [];
  const body = document.body;
  const walk = (el, depth) => {
    for (const child of el.children) {
      if (['SCRIPT','STYLE','NOSCRIPT','LINK','META'].includes(child.tagName)) continue;
      const r = child.getBoundingClientRect();
      const cs = getComputedStyle(child);
      if (r.height < 40 && r.width < 200) continue;
      if (r.width < 500) continue;
      const h = child.querySelector('h1,h2,h3,h4');
      out.push({d: depth,
        tag: child.tagName.toLowerCase(),
        cls: (child.className || '').toString().replace(/\s+/g,' ').slice(0, 80) || null,
        y: +r.y.toFixed(0), h: +r.height.toFixed(0), w: +r.width.toFixed(0),
        bg: cs.backgroundColor,
        bgImg: cs.backgroundImage !== 'none' ? 'Y' : null,
        pt: cs.paddingTop, pb: cs.paddingBottom,
        txt: (h ? h.textContent.trim().replace(/\s+/g,' ').slice(0, 60) : null)});
      if (depth < 2 && out.length < 90) walk(child, depth + 1);
    }
  };
  walk(document.querySelector('main') || body, 0);
  return {docH: document.documentElement.scrollHeight, items: out};
}
"""

SITES = [("harch", "https://harchsecurity.tech/"),
         ("trident", "https://trident.security/")]


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for vw_name, w, h in [("desktop", 1440, 900), ("mobile", 390, 844)]:
            for site, url in SITES:
                ctx = browser.new_context(viewport={"width": w, "height": h})
                page = ctx.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(3000)
                y = 0
                while y < page.evaluate("document.documentElement.scrollHeight"):
                    y += 700
                    page.evaluate(f"window.scrollTo(0, {y})")
                    page.wait_for_timeout(250)
                data = page.evaluate(JS)
                fn = os.path.join(OUT, f"{site}-home-geom-{vw_name}.json")
                with open(fn, "w", encoding="utf-8") as fh:
                    json.dump(data, fh, indent=1)
                print(f"{site}-{vw_name}: docH={data['docH']} items={len(data['items'])}")
                ctx.close()
        browser.close()


if __name__ == "__main__":
    sys.exit(main())
