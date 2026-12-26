"""C2 — tap-state CSS grammar census (both sites, 390x844 + 320x568).

Enumerates stylesheet rules: :active / :hover / :focus-visible selector
counts + samples, touch-action & -webkit-tap-highlight-color usage, button
transition profiles (computed). Runtime :active cannot be held via CDP —
the CSS rule census + computed transitions is the grammar evidence.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, ev_path, dump, goto)
from playwright.sync_api import sync_playwright

CSSRULES_JS = r"""
() => {
  const out = {active: [], hover: 0, focusVis: 0, touchAction: [],
               tapHighlight: [], activeCount: 0};
  const walk = (rs) => {
    for (const r of rs) {
      if (r.selectorText) {
        const s = r.selectorText;
        const css = (r.style && r.style.cssText || '');
        if (s.includes(':active')) {
          out.activeCount++;
          if (out.active.length < 14) {
            out.active.push({sel: s.slice(0, 90), css: css.slice(0, 110)});
          }
        }
        if (s.includes(':hover')) out.hover++;
        if (s.includes(':focus-visible')) out.focusVis++;
        if (css.includes('touch-action') && out.touchAction.length < 10) {
          out.touchAction.push({sel: s.slice(0, 70), css: css.slice(0, 60)});
        }
        if (css.includes('tap-highlight') && out.tapHighlight.length < 8) {
          out.tapHighlight.push({sel: s.slice(0, 60), css: css.slice(0, 60)});
        }
      }
      if (r.cssRules) walk(r.cssRules);
    }
  };
  for (const sheet of document.styleSheets) {
    try { walk(sheet.cssRules); } catch (e) {}
  }
  return out;
}
"""

BTN_PROFILE_JS = r"""
() => {
  const out = [];
  for (const el of document.querySelectorAll('a, button')) {
    const cls = (typeof el.className === 'string' ? el.className : '');
    if (!/btn|cta|fill|inverse|primary/i.test(cls)) continue;
    const r = el.getBoundingClientRect();
    if (r.height < 30 || r.width < 90 || r.y > 800) continue;
    const cs = getComputedStyle(el);
    out.push({text: (el.textContent || '').trim().slice(0, 26),
             cls: cls.slice(0, 50), h: Math.round(r.height),
             w: Math.round(r.width),
             trDur: cs.transitionDuration, trEase: cs.transitionTimingFunction,
             trProp: cs.transitionProperty.slice(0, 70),
             touchAction: cs.touchAction,
             transform: cs.transform !== 'none'});
    if (out.length > 6) break;
  }
  return out;
}
"""


def probe(browser, site, w, h):
    ctx = mobile_context(browser, w, h)
    page = ctx.new_page()
    goto(page, site, "/")
    rules = page.evaluate(CSSRULES_JS)
    btns = page.evaluate(BTN_PROFILE_JS)
    ctx.close()
    return {"site": site, "vp": f"{w}x{h}", "rules": rules, "buttons": btns}


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site in ("harch", "trident"):
            for (w, h) in ((390, 844), (320, 568)):
                try:
                    r = probe(browser, site, w, h)
                    res.append(r)
                    ru = r["rules"]
                    print(f"OK {site} {w}x{h}: :active={ru['activeCount']} "
                          f":hover={ru['hover']} :focus-vis={ru['focusVis']} "
                          f"touchAction={len(ru['touchAction'])} "
                          f"tapHighlight={len(ru['tapHighlight'])}")
                except Exception as e:
                    print(f"ERR {site}: {e}")
        browser.close()
    dump("c2-cssrules-summary.json", res)


if __name__ == "__main__":
    main()
