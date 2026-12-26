"""A2 — probe what lies BELOW main content (docH tail) on both homepages @390.

Harch docH=14512 while main content ends at ~12691 — ~1821px unaccounted.
Trident docH=11834, sections end ~10109, footer outside main ~1725px.

Usage: python3 qa/chantier142/scripts/a2_tail_probe.py
"""
import json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_common import SITES, ev_path
from playwright.sync_api import sync_playwright

JS = r"""
() => {
  const out = [];
  const root = document.querySelector('main') || document.body;
  const rootBottom = root.getBoundingClientRect().bottom + scrollY;
  // 1. direct children of body (headers, footers, banners outside main)
  const bodyKids = [...document.body.children].filter(
    el => !['SCRIPT','STYLE','NOSCRIPT','LINK','META'].includes(el.tagName));
  const kids = bodyKids.map(el => {
    const r = el.getBoundingClientRect();
    return {tag: el.tagName.toLowerCase(),
            cls: (typeof el.className === 'string' ? el.className : '')
                   .replace(/\s+/g,' ').trim().slice(0, 90) || null,
            y: Math.round(r.y + scrollY), h: Math.round(r.height),
            w: Math.round(r.width), pos: getComputedStyle(el).position};
  });
  // 2. anything whose bottom extends beyond root bottom + 100
  const deep = [];
  for (const el of document.body.querySelectorAll('*')) {
    const r = el.getBoundingClientRect();
    const bottom = r.bottom + scrollY;
    if (bottom > rootBottom + 100 && r.height > 40) {
      deep.push({tag: el.tagName.toLowerCase(),
                 cls: (typeof el.className === 'string' ? el.className : '')
                  .replace(/\s+/g,' ').trim().slice(0, 90) || null,
                 y: Math.round(r.y + scrollY), h: Math.round(r.height),
                 w: Math.round(r.width),
                 pos: getComputedStyle(el).position,
                 bottom: Math.round(bottom)});
    }
  }
  return {docH: document.documentElement.scrollHeight,
          rootBottom: Math.round(rootBottom), bodyKids: kids, deepTail: deep.slice(0, 30)};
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
            # scroll to bottom to fire any lazy tail content
            total = page.evaluate("document.documentElement.scrollHeight")
            page.evaluate(f"window.scrollTo(0, {total})")
            page.wait_for_timeout(800)
            res[site] = page.evaluate(JS)
            print(f"== {site}: docH={res[site]['docH']} "
                  f"rootBottom={res[site]['rootBottom']}")
            for k in res[site]["bodyKids"]:
                print(f"   body> {k['tag']} y={k['y']} h={k['h']} "
                      f"pos={k['pos']} {(k['cls'] or '')[:60]}")
            for k in res[site]["deepTail"]:
                print(f"   tail {k['tag']} y={k['y']} h={k['h']} "
                      f"pos={k['pos']} bottom={k['bottom']} "
                      f"{(k['cls'] or '')[:60]}")
            ctx.close()
        browser.close()
    json.dump(res, open(ev_path("a2-tail-probe-390.json"), "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
