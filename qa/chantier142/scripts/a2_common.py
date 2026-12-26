"""Shared harness for A2 (mobile composition audit, chantier 142).

Real Playwright mobile sessions against the LIVE sites; evidence written to
qa/chantier142/evidence/A2/ as we go. Contexts are real touch viewports
(is_mobile + has_touch + iPhone UA, device_scale_factor 2 for legible
captures at 1x file size), per the responsive-visual-qa skill.
"""
import json, os

from playwright.sync_api import sync_playwright

SITES = {
    "trident": "https://trident.security",
    "harch": "https://harchsecurity.tech",
}

# (name, w, h, mobile?) — mobile contexts get touch + iPhone UA + dsf 2
VIEWPORTS = [
    ("390x844", 390, 844, True),
    ("320x568", 320, 568, True),
    ("768x1024", 768, 1024, False),
]

IPHONE_UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) "
             "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 "
             "Mobile/15E148 Safari/604.1")

HERE = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.normpath(os.path.join(HERE, "..", "evidence", "A2"))


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def new_context(browser, vp, dsf=2):
    """vp = (name, w, h, mobile?) from VIEWPORTS."""
    name, w, h, mob = vp
    kwargs = {"viewport": {"width": w, "height": h}, "device_scale_factor": dsf}
    if mob:
        kwargs.update({"is_mobile": True, "has_touch": True,
                        "user_agent": IPHONE_UA})
    return browser.new_context(**kwargs)


def slow_scroll_to_bottom(page, step=600, dwell=140):
    """Scroll in steps to fire reveal-on-intersection; stay at bottom."""
    total = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < total:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(dwell)
        y += step
    page.evaluate(f"window.scrollTo(0, {total})")
    page.wait_for_timeout(500)
    return total


def slug(route):
    return (route.replace("/", "_").strip("_") or "home")


# ---------------------------------------------------------------------------
# Ledger JS: top-level structural children, with the single-giant-wrapper
# unwrap (Harch's root div.bg-night), plus per-section internal stack.
# Each measured child is tagged data-a2-sec=N for element screenshots.
# ---------------------------------------------------------------------------
LEDGER_JS = r"""
() => {
  const SKIP = ['SCRIPT','STYLE','NOSCRIPT','LINK','META'];
  const root = document.querySelector('main') || document.body;
  let kids = [...root.children].filter(el => !SKIP.includes(el.tagName));
  if (kids.length === 1) {
    const only = kids[0];
    const or = only.getBoundingClientRect();
    if (or.height > 0.8 * document.documentElement.scrollHeight) {
      kids = [...only.children].filter(el => !SKIP.includes(el.tagName));
    }
  }
  const sections = [];
  kids.forEach((el, n) => {
    el.setAttribute('data-a2-sec', String(n));
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    const g = {
      n, tag: el.tagName.toLowerCase(),
      id: el.id || null,
      cls: (typeof el.className === 'string' ? el.className : '')
             .replace(/\s+/g, ' ').trim().slice(0, 100) || null,
      y: Math.round(r.y + scrollY), h: Math.round(r.height),
      w: Math.round(r.width),
      padT: cs.paddingTop, padB: cs.paddingBottom,
      marT: cs.marginTop, marB: cs.marginBottom,
      bg: cs.backgroundColor, pos: cs.position,
    };
    const h2 = el.querySelector('h1,h2,h3');
    if (h2) {
      const hcs = getComputedStyle(h2);
      const range = document.createRange();
      range.selectNodeContents(h2);
      const rects = [...range.getClientRects()].filter(x => x.width > 4);
      g.heading = (h2.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 70);
      g.hSize = hcs.fontSize; g.hWeight = hcs.fontWeight;
      g.hTracking = hcs.letterSpacing; g.hLineHeight = hcs.lineHeight;
      g.hLines = rects.length <= 20 ? rects.length : null;
    }
    const txt = (el.textContent || '');
    g.words = txt.trim().split(/\s+/).filter(Boolean).length;
    g.nodes = el.querySelectorAll('*').length;
    g.imgs = el.querySelectorAll('img').length;
    g.svgs = el.querySelectorAll('svg').length;
    g.canvases = el.querySelectorAll('canvas').length;
    g.links = el.querySelectorAll('a,button').length;
    // internal stack: direct children with their own heights
    const stack = [];
    let kidSum = 0;
    for (const c of el.children) {
      if (SKIP.includes(c.tagName)) continue;
      const cr = c.getBoundingClientRect();
      if (cr.height < 2 && cr.width < 2) continue;
      kidSum += cr.height;
      if (stack.length < 48) {
        stack.push({
          tag: c.tagName.toLowerCase(),
          id: c.id || null,
          cls: (typeof c.className === 'string' ? c.className : '')
                 .replace(/\s+/g, ' ').trim().slice(0, 60) || null,
          ly: Math.round(cr.y - r.y), h: Math.round(cr.height),
          w: Math.round(cr.width),
        });
      }
    }
    g.stack = stack;
    g.kidSum = Math.round(kidSum);
    g.stackCount = el.children.length;
    sections.push(g);
  });
  return {
    url: location.href,
    ua: navigator.userAgent.slice(0, 60),
    vw: innerWidth, vh: innerHeight,
    docH: document.documentElement.scrollHeight,
    docW: document.documentElement.scrollWidth,
    hScroll: document.documentElement.scrollWidth > innerWidth + 1,
    bodyFont: getComputedStyle(document.body).fontSize,
    sections,
  };
}
"""

# typography ramp: all headings + body font sizes in document order
RAMP_JS = r"""
() => {
  const out = [];
  for (const el of document.querySelectorAll('h1,h2,h3,h4,p,span,li')) {
    const cs = getComputedStyle(el);
    const fs = parseFloat(cs.fontSize);
    if (!out.some(o => o.fs === cs.fontSize && o.tag === el.tagName.toLowerCase())) {
      out.push({tag: el.tagName.toLowerCase(), fs: cs.fontSize,
                w: cs.fontWeight, lh: cs.lineHeight, ls: cs.letterSpacing});
    }
    if (out.length > 24) break;
  }
  return {bodyFont: getComputedStyle(document.body).fontSize, ramp: out};
}
"""


def capture_route(page, site, route, vp, tag="a2", shots=True):
    """Initial / mid-scroll / full-reveal capture + ledger + section shots."""
    name = vp[0]
    url = SITES[site] + route
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(2500)
    out = {"site": site, "route": route, "vp": name}
    base = f"{tag}-{site}-{slug(route)}-{name}"
    # state 1: initial fold
    page.screenshot(path=ev_path(f"{base}-initial.png"))
    # state 2: mid-scroll
    vh = page.viewport_size["height"]
    page.evaluate(f"window.scrollTo(0, {vh * 2})")
    page.wait_for_timeout(700)
    page.screenshot(path=ev_path(f"{base}-mid.png"))
    # state 3: full reveal (slow scroll fires intersections)
    out["docH"] = slow_scroll_to_bottom(page)
    # ledger AFTER reveal
    ledger = page.evaluate(LEDGER_JS)
    out.update(ledger)
    json.dump(out, open(ev_path(f"{base}-ledger.json"), "w"), indent=1)
    # section element shots (fully revealed)
    if shots:
        for g in ledger["sections"]:
            if g["h"] < 120:
                continue
            loc = page.locator(f"[data-a2-sec='{g['n']}']")
            try:
                loc.scroll_into_view_if_needed()
                page.wait_for_timeout(250)
                loc.screenshot(path=ev_path(f"{base}-sec{g['n']:02d}.png"))
            except Exception:
                pass
    return out


def run(site, routes, viewports, tag="a2", section_shots_vps=("390x844",)):
    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for vp in viewports:
            ctx = new_context(browser, vp)
            page = ctx.new_page()
            shots = vp[0] in section_shots_vps
            for route in routes:
                try:
                    r = capture_route(page, site, route, vp, tag,
                                       shots=shots)
                    results.append(r)
                    print(f"OK {site} {route} @{vp[0]} docH={r.get('docH')}")
                except Exception as e:
                    print(f"ERR {site} {route} @{vp[0]}: {e}")
            ctx.close()
        browser.close()
    return results
