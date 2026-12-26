"""C3 — ground-truth line counts via Range.getClientRects() for the
disputed heading-line claims (A1-06: /about h2 7L, /contact h1 6L;
A1-12: /solutions/startups h1 10L; A1-06 avg h2 3.4L vs ref 1.5L).
One rect per visual line — the definitive instrument.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from c3_common import SITES, save

from playwright.sync_api import sync_playwright

LINES_JS = r"""
() => {
  const res = [];
  for (const sel of ['h1', 'h2']) {
    for (const n of document.querySelectorAll(sel)) {
      const r = n.getBoundingClientRect();
      const cs = getComputedStyle(n);
      let rects = 0;
      try {
        const range = document.createRange();
        range.selectNodeContents(n);
        const cr = range.getClientRects();
        rects = cr.length;
      } catch (e) { rects = -1; }
      res.push({
        tag: sel, size: cs.fontSize, w: Math.round(r.width),
        h: Math.round(r.height), lh: cs.lineHeight,
        hDivLh: Math.round(r.height / parseFloat(cs.lineHeight)),
        rangeRects: rects,
        txt: (n.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60),
      });
    }
  }
  return res;
}
"""

ROUTES = [
    ("harch", "/solutions/startups"), ("harch", "/about"),
    ("harch", "/contact"), ("harch", "/solutions"),
    ("harch", "/platform"), ("harch", "/platform/agents"),
    ("harch", "/how-it-works"),
    ("trident", "/about"), ("trident", "/solutions/enterprise"),
    ("trident", "/how-it-works"), ("trident", "/products"),
]


def main():
    out = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        for site, route in ROUTES:
            page.goto(SITES[site] + route, timeout=45000,
                      wait_until="domcontentloaded")
            page.wait_for_timeout(900)
            out[f"{site}{route}"] = page.evaluate(LINES_JS)
        ctx.close()
        browser.close()
    save("c3head-lines-groundtruth.json", out)
    agg = {}
    for key, rows in out.items():
        site = key.split("/")[0] if "/" in key else key[:5]
        h2 = [r["rangeRects"] for r in rows if r["tag"] == "h2"]
        h1 = [r["rangeRects"] for r in rows if r["tag"] == "h1"]
        if h2:
            agg.setdefault(key, {})["h2"] = h2
        if h1:
            agg.setdefault(key, {})["h1"] = h1
        print(key, "h1(rects)=", h1, "h2(rects)=", h2)
    # averages
    for site in ("harch", "trident"):
        h2s, h1s = [], []
        for key, v in agg.items():
            if key.startswith(site):
                h2s += v.get("h2", [])
                h1s += v.get("h1", [])
        if h2s:
            print(f"{site}: h2 avg lines={sum(h2s)/len(h2s):.2f} over {len(h2s)}"
                  f" h2s, max={max(h2s)}; h1 avg={sum(h1s)/len(h1s):.2f} over"
                  f" {len(h1s)} h1s, max={max(h1s)}")


if __name__ == "__main__":
    main()
