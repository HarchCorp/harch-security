"""C3-4 — typography forensics on both homepages (1440x900).

Heading scale ramp (h1/h2/h3/body sizes + ratios), line lengths (measure
width, chars-per-line for headings AND body paragraphs), letter-spacing
inventory, uppercase-micro-label grammar (sizes, ls, families).
Writes evidence/C3/c3typography-<site>.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from c3_common import SITES, slow_scroll, save

from playwright.sync_api import sync_playwright

TYPO_JS = r"""
() => {
  const main = document.querySelector('main') || document.body;
  const out = {headings: [], body: [], upper: {}, ls: {}};
  const bump = (o, k) => { o[k] = (o[k] || 0) + 1; };
  for (const n of main.querySelectorAll('h1, h2, h3')) {
    const cs = getComputedStyle(n);
    const r = n.getBoundingClientRect();
    const lh = parseFloat(cs.lineHeight);
    const txt = (n.textContent || '').replace(/\s+/g, ' ').trim();
    let rects = 0;
    try {
      const range = document.createRange();
      range.selectNodeContents(n);
      rects = [...new Set([...range.getClientRects()].map(cr => Math.round(cr.top)))].length;
    } catch (e) {}
    out.headings.push({
      tag: n.tagName.toLowerCase(), size: cs.fontSize, wt: cs.fontWeight,
      fam: cs.fontFamily.split(',')[0], ls: cs.letterSpacing,
      lh: cs.lineHeight, w: Math.round(r.width), h: Math.round(r.height),
      lines: rects || Math.round(r.height / lh),
      chars: txt.length, cpl: txt.length ? Math.round(txt.length / (rects || 1)) : 0,
      txt: txt.slice(0, 60),
    });
  }
  let pcount = 0;
  for (const n of main.querySelectorAll('p')) {
    if (pcount >= 24) break;
    const cs = getComputedStyle(n);
    const r = n.getBoundingClientRect();
    if (r.width < 300 || r.height < 20) continue;
    if (cs.fontSize === '11px' || cs.fontSize === '9px') continue; // mock labels
    const txt = (n.textContent || '').replace(/\s+/g, ' ').trim();
    const lh = parseFloat(cs.lineHeight);
    const lines = Math.max(1, Math.round(r.height / lh));
    out.body.push({size: cs.fontSize, wt: cs.fontWeight,
                   fam: cs.fontFamily.split(',')[0], ls: cs.letterSpacing,
                   lh: cs.lineHeight, w: Math.round(r.width),
                   lines, chars: txt.length, cpl: Math.round(txt.length / lines),
                   txt: txt.slice(0, 50)});
    pcount++;
  }
  for (const n of main.querySelectorAll('*')) {
    if (!(n instanceof HTMLElement)) continue;
    const cs = getComputedStyle(n);
    if (cs.textTransform !== 'uppercase') continue;
    let hasText = false;
    for (const c of n.childNodes)
      if (c.nodeType === 3 && c.textContent.trim()) hasText = true;
    if (!hasText) continue;
    bump(out.upper, cs.fontSize + '/' + cs.letterSpacing + '/'
         + cs.fontFamily.split(',')[0]);
  }
  for (const n of main.querySelectorAll('*')) {
    if (!(n instanceof HTMLElement)) continue;
    const cs = getComputedStyle(n);
    if (cs.letterSpacing !== 'normal')
      bump(out.ls, cs.letterSpacing);
  }
  out.upperCount = Object.values(out.upper).reduce((a, b) => a + b, 0);
  return out;
}
"""


def main():
    for site in ("harch", "trident"):
        with sync_playwright() as p:
            browser = p.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()
            page.goto(SITES[site] + "/", timeout=45000,
                      wait_until="domcontentloaded")
            page.wait_for_timeout(1500)
            slow_scroll(page, step=700, dwell=0.12, settle=0.5)
            data = page.evaluate(TYPO_JS)
            save(f"c3typography-{site}.json", data)
            ramp = [h["size"] for h in data["headings"]]
            print(f"{site}: headings sizes={ramp[:12]}")
            print(f"  body: {[(b['size'], b['w'], b['cpl'], b['fam']) for b in data['body'][:6]]}")
            print(f"  upper labels: {len(data['upper'])} size/ls combos, "
                  f"total {data['upperCount']}")
            ctx.close()
            browser.close()


if __name__ == "__main__":
    main()
