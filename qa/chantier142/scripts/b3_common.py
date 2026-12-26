"""Shared harness for B3 (visual-storytelling / motion audit, chantier 142).

Real Playwright sessions against the LIVE sites; evidence written to
qa/chantier142/evidence/B3/ as we go. Pixel-diff via PIL ImageChops.
"""

import json
import os

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

SITES = {
    "trident": "https://trident.security",
    "harch": "https://harchsecurity.tech",
}

HERE = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.normpath(os.path.join(HERE, "..", "evidence", "B3"))

VIEWPORTS = {
    # (w, h, mobile?, dsf)
    "1440x900": (1440, 900, False, 1),
    "390x844": (390, 844, True, 2),
}

IPHONE_UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 "
    "Mobile/15E148 Safari/604.1"
)


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def new_context(browser, vp_name, reduced_motion="no-preference"):
    w, h, mob, dsf = VIEWPORTS[vp_name]
    kwargs = {
        "viewport": {"width": w, "height": h},
        "device_scale_factor": dsf,
        "reduced_motion": reduced_motion,
    }
    if mob:
        kwargs.update({"is_mobile": True, "has_touch": True, "user_agent": IPHONE_UA})
    return browser.new_context(**kwargs)


def goto(page, site, route, settle=2500):
    page.goto(SITES[site] + route, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(settle)
    return page


# ---------------------------------------------------------------- diff ----

def diff_pct(a_path, b_path, region=None, tol=12):
    """Percent of pixels changed between two same-size captures.

    region: (x, y, w, h) applied to BOTH images before diffing (e.g. a
    viewport band). Returns None if sizes mismatch.
    """
    a = Image.open(a_path).convert("RGB")
    b = Image.open(b_path).convert("RGB")
    if region:
        x, y, w, h = region
        if a.size[0] < x + w or a.size[1] < y + h:
            return None
        a = a.crop((x, y, x + w, y + h))
        b = b.crop((x, y, x + w, y + h))
    if a.size != b.size:
        return None
    diff = ImageChops.difference(a, b)
    bbox = diff.getbbox()
    if not bbox:
        return 0.0
    hist = diff.convert("L").histogram()
    changed = sum(hist[tol:])  # pixels with channel delta > tol
    total = a.size[0] * a.size[1]
    return round(100.0 * changed / total, 3)


def diff_regions(a_path, b_path, bands=3, tol=12):
    """Split both captures into N horizontal bands, diff each, return list."""
    a = Image.open(a_path).convert("RGB")
    b = Image.open(b_path).convert("RGB")
    if a.size != b.size:
        return None
    W, H = a.size
    out = []
    step = H // bands
    for i in range(bands):
        y0, y1 = i * step, min((i + 1) * step, H)
        da = a.crop((0, y0, W, y1))
        db = b.crop((0, y0, W, y1))
        d = ImageChops.difference(da, db)
        hist = d.convert("L").histogram()
        changed = sum(hist[tol:])
        total = da.size[0] * da.size[1]
        out.append(round(100.0 * changed / total, 3) if total else 0.0)
    return out


# ------------------------------------------------------------- DOM help ----

HEADING_MAP_JS = r"""
() => {
  const out = [];
  const root = document.querySelector('main') || document.body;
  for (const el of root.querySelectorAll('h1,h2,h3,section')) {
    const r = el.getBoundingClientRect();
    if (r.height < 24) continue;
    const txt = (el.textContent || '').trim().replace(/\s+/g,' ').slice(0, 80);
    out.push({tag: el.tagName.toLowerCase(), y: Math.round(r.y + scrollY),
              h: Math.round(r.height), text: txt});
  }
  return out;
}
"""

STICKY_JS = r"""
() => {
  const out = [];
  const root = document.querySelector('main') || document.body;
  for (const el of root.querySelectorAll('*')) {
    const cs = getComputedStyle(el);
    if (cs.position === 'sticky' || cs.position === 'fixed') {
      if (el.getBoundingClientRect().height < 40) continue;
      out.push({
        pos: cs.position, top: cs.top,
        cls: (typeof el.className === 'string' ? el.className : '')
               .replace(/\s+/g, ' ').trim().slice(0, 70),
        rect: (() => { const r = el.getBoundingClientRect();
                       return [Math.round(r.x), Math.round(r.y),
                               Math.round(r.width), Math.round(r.height)]; })(),
      });
    }
  }
  return out.slice(0, 40);
}
"""


def heading_map(page):
    return page.evaluate(HEADING_MAP_JS)


def sticky_map(page):
    return page.evaluate(STICKY_JS)


def find_heading(page, needle, after=0):
    """Scroll-y of the first heading whose text contains needle (case-fold)."""
    for h in heading_map(page):
        if needle.lower() in (h.get("text") or "").lower() and h["y"] >= after:
            return h["y"], h
    return None, None


def dump(name, obj):
    with open(ev_path(name), "w") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
    return ev_path(name)
