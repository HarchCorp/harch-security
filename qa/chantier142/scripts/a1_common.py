"""Shared harness for A1 (composition audit, chantier 142).

Real Playwright sessions against live sites; evidence written to
qa/chantier142/evidence/A1/ as we go (progress record on disk).
"""
import json, os, time
from playwright.sync_api import sync_playwright

SITES = {
    "trident": "https://trident.security",
    "harch": "https://harchsecurity.tech",
}
DESKTOP_VIEWPORTS = [
    ("1920x1280", 1920, 1280),
    ("1440x900", 1440, 900),
    ("1280x800", 1280, 800),
]
EVID = os.path.join(os.path.dirname(__file__), "..", "evidence", "A1")


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def slow_scroll_to_bottom(page, step=700, dwell=0.12):
    """Scroll in steps to fire reveal-on-intersection, then back to top."""
    total = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < total:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(int(dwell * 1000))
        y += step
    page.evaluate(f"window.scrollTo(0, {total})")
    page.wait_for_timeout(600)
    return total


SECTION_GEOM_JS = """
() => {
  const fmt = (el) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return {
      tag: el.tagName.toLowerCase(),
      id: el.id || undefined,
      cls: (el.className && typeof el.className === 'string')
        ? el.className.split(' ').slice(0, 4).join('.') : undefined,
      x: Math.round(r.x + scrollX), y: Math.round(r.y + scrollY),
      w: Math.round(r.width), h: Math.round(r.height),
      padT: cs.paddingTop, padB: cs.paddingBottom,
      bg: cs.backgroundColor, pos: cs.position,
      zIndex: cs.zIndex !== 'auto' ? cs.zIndex : undefined,
    };
  };
  const sections = [];
  const root = document.querySelector('main') || document.body;
  const cands = [...root.querySelectorAll('section, [data-section], header[class*=hero], footer')];
  for (const el of cands) {
    const g = fmt(el);
    if (g.h < 24) continue;
    // container width: widest child content box
    const kids = [...el.querySelectorAll('*')].slice(0, 600);
    let maxW = 0, contentW = 0;
    for (const k of kids) {
      const kr = k.getBoundingClientRect();
      if (kr.width > maxW) maxW = kr.width;
    }
    g.maxChildW = Math.round(maxW);
    // headings
    const heads = [...el.querySelectorAll('h1,h2,h3')].slice(0, 8).map(h => {
      const cs = getComputedStyle(h);
      const hr = h.getBoundingClientRect();
      const range = document.createRange();
      range.selectNodeContents(h);
      const rects = [...range.getClientRects()].filter(x => x.width > 4);
      return {
        level: h.tagName.toLowerCase(),
        text: (h.textContent || '').trim().slice(0, 60),
        fontSize: cs.fontSize, weight: cs.fontWeight,
        letterSpacing: cs.letterSpacing, lineHeight: cs.lineHeight,
        boxW: Math.round(hr.width), boxH: Math.round(hr.height),
        lines: rects.length > 12 ? null : rects.length,
      };
    });
    g.headings = heads;
    // density proxies
    const all = el.querySelectorAll('*').length;
    const text = el.textContent || '';
    const words = text.trim().split(/\\s+/).filter(Boolean).length;
    const imgs = el.querySelectorAll('img').length;
    const svgs = el.querySelectorAll('svg').length;
    const canvases = el.querySelectorAll('canvas').length;
    const abs = [...el.querySelectorAll('*')].filter(n => getComputedStyle(n).position === 'absolute').length;
    const fixed = [...el.querySelectorAll('*')].filter(n => getComputedStyle(n).position === 'fixed').length;
    g.nodes = all; g.words = words; g.imgs = imgs; g.svgs = svgs;
    g.canvases = canvases; g.absEls = abs; g.fixedEls = fixed;
    g.nodeDensity = +(all / Math.max(1, g.h / 100)).toFixed(1); // nodes per 100px height
    g.wordsPer100px = +(words / Math.max(1, g.h / 100)).toFixed(1);
    sections.push(g);
  }
  return {
    url: location.href,
    docH: document.documentElement.scrollHeight,
    docW: document.documentElement.scrollWidth,
    bodyFont: getComputedStyle(document.body).fontSize,
    sections,
  };
}
"""


def capture_route(page, site, route, vp_name, tag,
                  fullpage=True, section_shots=False, extra_shots=True):
    url = SITES[site] + route
    page.goto(url, wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(2500)  # let hero animations settle
    out = {"site": site, "route": route, "vp": vp_name}
    # initial state
    page.screenshot(path=ev_path(f"{tag}-{site}-{route.replace('/', '_').strip('_') or 'home'}-{vp_name}-initial.png"))
    # mid-scroll
    vh = page.viewport_size["height"]
    page.evaluate(f"window.scrollTo(0, {vh})")
    page.wait_for_timeout(700)
    if extra_shots:
        page.screenshot(path=ev_path(f"{tag}-{site}-{route.replace('/', '_').strip('_') or 'home'}-{vp_name}-mid.png"))
    # full reveal
    doc_h = slow_scroll_to_bottom(page)
    out["docH"] = doc_h
    # fully-revealed top (scroll back to top after reveals fired)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(900)
    if extra_shots:
        page.screenshot(path=ev_path(f"{tag}-{site}-{route.replace('/', '_').strip('_') or 'home'}-{vp_name}-top.png"))
    # geometry AFTER reveal (opacity 1 elements counted)
    geom = page.evaluate(SECTION_GEOM_JS)
    out.update(geom)
    json.dump(out, open(ev_path(f"{tag}-{site}-{route.replace('/', '_').strip('_') or 'home'}-{vp_name}-geom.json"), "w"), indent=1)
    if fullpage:
        page.screenshot(path=ev_path(f"{tag}-{site}-{route.replace('/', '_').strip('_') or 'home'}-{vp_name}-full.png"))
    if section_shots:
        capture_section_shots(page, site, route, vp_name, tag)
    return out


def capture_section_shots(page, site, route, vp_name, tag):
    """Element screenshot of each major section (>=160px tall) after reveal."""
    route_slug = (route.replace('/', '_').strip('_') or 'home')
    idxs = page.evaluate("""
    () => {
      const root = document.querySelector('main') || document.body;
      const cands = [...root.querySelectorAll('section, header[class*=hero], footer')];
      const out = [];
      cands.forEach((el, i) => {
        const r = el.getBoundingClientRect();
        if (r.height >= 160) out.push({i, y: Math.round(r.y + scrollY)});
      });
      return out;
    }""")
    root = page.evaluate_handle("document.querySelector('main') || document.body")
    for s in idxs:
        el = page.evaluate_handle(
            "([root, i]) => [...root.querySelectorAll('section, header[class*=hero], footer')][i]",
            [root, s["i"]])
        try:
            el.scroll_into_view_if_needed()
            page.wait_for_timeout(350)
            el.screenshot(path=ev_path(f"{tag}-{site}-{route_slug}-{vp_name}-sec{s['i']}.png"))
        except Exception:
            pass
        el.dispose()


def run(site, routes, viewports, tag, section_shots=False, extra_shots=True, fullpage=True):
    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for vp_name, w, h in viewports:
            ctx = browser.new_context(viewport={"width": w, "height": h},
                                      device_scale_factor=1)
            page = ctx.new_page()
            for route in routes:
                try:
                    r = capture_route(page, site, route, vp_name, tag,
                                      fullpage=fullpage,
                                      section_shots=section_shots and vp_name == "1440x900",
                                      extra_shots=extra_shots)
                    results.append(r)
                    print(f"OK {site} {route} @{vp_name} docH={r.get('docH')}")
                except Exception as e:
                    print(f"ERR {site} {route} @{vp_name}: {e}")
            ctx.close()
        browser.close()
    return results
