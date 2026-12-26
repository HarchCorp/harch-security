"""Chantier 142 — baseline dual-site capture.

Captures, for both the reference (trident.security) and the target
(harchsecurity.tech):
  * initial viewport shot (no scroll, ~2s after load)
  * full-page shot after slow scroll-to-bottom (reveals fired)
  * a JSON map of top-level section geometry (tag, id, class, rect,
    computed background-color / padding) at desktop + mobile.

Usage: python3 qa/chantier142/scripts/baseline_capture.py
Output: qa/chantier142/baseline/{trident,harch}-<vw>/*.png + sections JSON.
"""
import json, os, sys, time

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "qa", "chantier142", "baseline")

VIEWPORTS = [
    ("wide", 1920, 1280),
    ("desktop", 1440, 900),
    ("laptop", 1280, 800),
    ("tablet", 768, 1024),
    ("mobile", 390, 844),
    ("narrow", 320, 568),
]

SITES = [("trident", "https://trident.security/"),
         ("harch", "https://harchsecurity.tech/")]

SECTION_JS = r"""
() => {
  const pick = (el) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const inner = el.querySelector('h1,h2,h3');
    return {
      tag: el.tagName.toLowerCase(),
      id: el.id || null,
      cls: (el.className || '').toString().slice(0, 90) || null,
      heading: inner ? inner.textContent.trim().slice(0, 70) : null,
      rect: {x: +r.x.toFixed(1), y: +r.y.toFixed(1), w: +r.width.toFixed(1), h: +r.height.toFixed(1)},
      bg: cs.backgroundColor, bgImage: cs.backgroundImage === 'none' ? null : cs.backgroundImage.slice(0, 80),
      pad: {t: cs.paddingTop, b: cs.paddingBottom},
      position: cs.position,
      z: cs.zIndex,
    };
  };
  // top-level sections: direct children of <body> 's main containers
  const out = [];
  const roots = document.querySelectorAll('main, [role=main]');
  const root = roots[0] || document.body;
  for (const el of root.children) {
    const r = el.getBoundingClientRect();
    if (r.height > 80 || r.width > 400) out.push(pick(el));
  }
  return {docH: document.documentElement.scrollHeight,
          viewport: {w: innerWidth, h: innerHeight},
          sections: out};
}
"""


def capture(page, url, outdir, name, vw_w, vw_h):
    os.makedirs(outdir, exist_ok=True)
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(2500)
    page.screenshot(path=os.path.join(outdir, f"{name}-initial.png"))
    # slow scroll to bottom to fire reveals
    h = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < h:
        y = min(y + vw_h * 0.6, h)
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(420)
    page.wait_for_timeout(1200)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(600)
    page.screenshot(path=os.path.join(outdir, f"{name}-top.png"))
    # geometry of sections
    data = page.evaluate(SECTION_JS)
    with open(os.path.join(outdir, f"{name}-sections.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False)
    return data


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--force-color-profile=srgb"])
        for vw_name, w, h in VIEWPORTS:
            for site, url in SITES:
                ctx = browser.new_context(viewport={"width": w, "height": h},
                                          device_scale_factor=1,
                                          reduced_motion="no-preference")
                page = ctx.new_page()
                outdir = os.path.join(OUT, f"{site}-{vw_name}")
                try:
                    d = capture(page, url, outdir, f"{site}-{vw_name}", w, h)
                    print(f"OK {site}-{vw_name}: docH={d['docH']} sections={len(d['sections'])}")
                except Exception as exc:  # noqa: BLE001
                    print(f"FAIL {site}-{vw_name}: {exc}")
                finally:
                    ctx.close()
        browser.close()


if __name__ == "__main__":
    sys.exit(main())
