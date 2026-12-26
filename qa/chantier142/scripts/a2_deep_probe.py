"""A2 — deep block-level probe of the heavy homepage sections @390.

For each paired section (hero, ways, kill, runs, notes, about, cta) on both
live homepages at the mobile touch viewport: inventory every visual block
(height >= 70, width >= 180) — y/h/w, tag, classes, grid columns, font sizes
of headings — plus gaps between consecutive blocks. This is the evidence
that says WHY Harch's mobile reflow stacks taller and what the reference
does instead.

Usage: python3 qa/chantier142/scripts/a2_deep_probe.py
"""
import json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_common import SITES, ev_path
from playwright.sync_api import sync_playwright

JS = r"""
(sectionsSel) => {
  const out = {};
  const root = document.querySelector('main') || document.body;
  // unwrap single giant wrapper
  let kids = [...root.children].filter(
    el => !['SCRIPT','STYLE','NOSCRIPT','LINK','META'].includes(el.tagName));
  if (kids.length === 1 && kids[0].getBoundingClientRect().height >
      0.8 * document.documentElement.scrollHeight) {
    kids = [...kids[0].children].filter(
      el => !['SCRIPT','STYLE','NOSCRIPT','LINK','META'].includes(el.tagName));
  }
  const secs = kids.filter(el => el.getBoundingClientRect().height >= 400);
  secs.forEach((sec, i) => {
    const sr = sec.getBoundingClientRect();
    const blocks = [];
    for (const el of sec.querySelectorAll('*')) {
      const r = el.getBoundingClientRect();
      if (r.height < 70 || r.width < 180) continue;
      const cs = getComputedStyle(el);
      if (cs.position === 'absolute' && r.width > 0.95 * sr.width &&
          cs.pointerEvents === 'none') continue; // skip bg layers
      if (cs.display === 'none') continue;
      let grid = null;
      if (cs.display.includes('grid')) {
        grid = cs.gridTemplateColumns.split(' ').length + ' cols';
      }
      blocks.push({
        tag: el.tagName.toLowerCase(),
        cls: (typeof el.className === 'string' ? el.className : '')
          .replace(/\s+/g, ' ').trim().slice(0, 70) || null,
        y: Math.round(r.y - sr.y), h: Math.round(r.height),
        w: Math.round(r.width), fs: cs.fontSize,
        grid, role: el.getAttribute('role') || null,
      });
    }
    const heads = [...sec.querySelectorAll('h1,h2,h3,p')].slice(0, 14).map(p => {
      const cs = getComputedStyle(p);
      const r = p.getBoundingClientRect();
      return {tag: p.tagName.toLowerCase(), fs: cs.fontSize,
              lh: cs.lineHeight, h: Math.round(r.height),
              txt: (p.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 44)};
    });
    out[`sec${i}`] = {n: i, h: Math.round(sr.height), blocks, heads};
  });
  return out;
}
"""


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        res = {}
        for site in ("trident", "harch"):
            ctx = browser.new_context(
                viewport={"width": 390, "height": 844}, device_scale_factor=2,
                is_mobile=True, has_touch=True,
                user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X)")
            page = ctx.new_page()
            page.goto(SITES[site] + "/", wait_until="domcontentloaded",
                      timeout=60000)
            page.wait_for_timeout(2500)
            total = page.evaluate("document.documentElement.scrollHeight")
            y = 0
            while y < total:
                page.evaluate(f"window.scrollTo(0, {y})")
                page.wait_for_timeout(120)
                y += 600
            page.wait_for_timeout(600)
            res[site] = page.evaluate(JS)
            ctx.close()
            print(f"{site}: {len(res[site])} heavy sections probed")
        browser.close()
    json.dump(res, open(ev_path("a2-deep-blocks-390.json"), "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
