"""C1 focus-visible quality probe (chantier 142).

Keyboard-tab through the live sites at desktop, capture per-focus-stop:
computed outline (width/style/color/offset), box-shadow, transform, plus a
screenshot clip of the focused element. Also dump every :focus-visible /
:focus rule body from the CSSOM so we can quote exact coverage.
Evidence: qa/chantier142/evidence/C1/c1-focus-<site>-<route>-1440x900.json
          + c1focus-<site>-<route>-<n>.png

Usage: python c1_focus_probe.py <site> [route]
"""

import json
import os
import sys

from playwright.sync_api import sync_playwright

import c1_common as C

STYLE_JS = r"""
() => {
  const el = document.activeElement;
  if (!el || el === document.body) return null;
  const r = el.getBoundingClientRect();
  const cs = getComputedStyle(el);
  const pick = (s) => ({
    outlineWidth: s.outlineWidth, outlineStyle: s.outlineStyle,
    outlineColor: s.outlineColor, outlineOffset: s.outlineOffset,
    boxShadow: s.boxShadow, transform: s.transform, translate: s.translate,
    scale: s.scale, backgroundColor: s.backgroundColor,
    borderColor: s.borderColor, color: s.color, fontWeight: s.fontWeight,
    textDecorationLine: s.textDecorationLine,
  });
  return {
    tag: el.tagName, cls: el.className && String(el.className).slice(0, 60),
    text: (el.textContent || "").trim().slice(0, 50),
    href: el.getAttribute("href"),
    rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
    self: pick(cs),
    beforeEl: (() => { const s = getComputedStyle(el, "::before");
      return { content: s.content, transform: s.transform, opacity: s.opacity,
               backgroundColor: s.backgroundColor }; })(),
  };
}
"""

RULES_JS = r"""
() => {
  const out = [];
  for (const sheet of document.styleSheets) {
    let rules; try { rules = sheet.cssRules; } catch (e) { continue; }
    const walk = (rs) => {
      for (const r of rs || []) {
        if (r.type === 1) { // CSSStyleRule
          const sel = r.selectorText || "";
          if (/:focus-visible|:focus(?!-)/i.test(sel)) {
            out.push(sel + " { " + (r.style.cssText || "").slice(0, 160) + " }");
          }
          if (r.cssRules) walk(r.cssRules);
        } else if (r.cssRules) { walk(r.cssRules); }
      }
    };
    walk(rules);
  }
  return out;
}
"""

FOCUS_CANDIDATES_JS = r"""
() => {
  // Focusable elements in DOM order near the top of the page (what a real
  // keyboard user tabs through first): header, then first content section.
  const sels = 'header a, header button, main a, main button';
  const els = [...document.querySelectorAll(sels)].filter(el => {
    const r = el.getBoundingClientRect();
    return r.width > 4 && r.height > 4 && r.y < 2000;
  });
  els.forEach((el, i) => el.setAttribute('data-c1f', String(i)));
  return els.map((el, i) => {
    const r = el.getBoundingClientRect();
    return {i, tag: el.tagName, text: (el.textContent || '').trim().slice(0, 40),
            rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]};
  });
}
"""


def clip_of(rect, vw, vh, pad=24):
    x, y, w, h = rect
    x0 = max(0, x - pad); y0 = max(0, y - pad)
    x1 = min(vw, x + w + pad); y1 = min(vh, y + h + pad)
    if x1 - x0 < 8 or y1 - y0 < 8:
        return None
    return {"x": int(x0), "y": int(y0), "width": int(x1 - x0), "height": int(y1 - y0)}


def run(site, route):
    vp = "1440x900"
    vw, vh = C.VIEWPORTS[vp]
    key = f"{site}-{(route or '/').strip('/').replace('/', '_') or 'home'}"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = C.new_context(browser, vp)
        page = ctx.new_page()
        C.goto(page, site, route)
        focus_rules = page.evaluate(RULES_JS)
        cands = page.evaluate(FOCUS_CANDIDATES_JS)
        stops = []
        seen = 0
        target_n = 14  # first 14 tab stops
        page.keyboard.press("Tab")
        for _ in range(120):
            if seen >= target_n:
                break
            st = page.evaluate(STYLE_JS)
            if st is None:
                page.keyboard.press("Tab")
                continue
            if any(s["rect"] == st["rect"] and s["text"] == st["text"] for s in stops):
                page.keyboard.press("Tab")  # already recorded this one
                continue
            seen += 1
            clip = clip_of(st["rect"], vw, vh)
            png = f"c1focus-{key}-{seen:02d}.png"
            if clip:
                page.screenshot(path=C.ev_path(png), clip=clip)
            stops.append({"n": seen, "shot": png if clip else None, **st})
            page.keyboard.press("Tab")
        C.dump(f"c1-focus-{key}-{vp}.json", {
            "site": site, "route": route, "vp": vp,
            "focus_rules": focus_rules, "stops": stops,
        })
        print(f"[{site}{route}] {len(stops)} stops, {len(focus_rules)} focus rules")
        ctx.close(); browser.close()


if __name__ == "__main__":
    site = sys.argv[1] if len(sys.argv) > 1 else "harch"
    route = sys.argv[2] if len(sys.argv) > 2 else "/"
    run(site, route)
