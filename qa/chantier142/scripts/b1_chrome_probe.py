"""B1 console/mock chrome live probe — Harch homepage console + section mocks.

Finds mock-chrome surfaces (panel/rounded/night elements) and reports their
computed depth treatment: box-shadow, border, background layering, radius,
z-index. Also dumps the hero console window DOM subtree with computed
styles. Compared against the reference's console depth treatment.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from b1_common import SITES, ev_path, slow_scroll_to_bottom

# Find elements whose class contains shadow-[ ... arbitrary shadow token
ARBITRARY_JS = r"""
() => {
  const out = [];
  const all = document.querySelectorAll('*');
  for (const n of all) {
    if (typeof n.className !== 'string') continue;
    const cls = n.className;
    if (!/shadow-\[/.test(cls)) continue;
    const cs = getComputedStyle(n);
    const r = n.getBoundingClientRect();
    out.push({
      cls: cls.split(' ').filter(c => c.startsWith('shadow') || c.startsWith('rounded')).slice(0,3).join(' '),
      computed: cs.boxShadow.slice(0, 130),
      w: Math.round(r.width), h: Math.round(r.height), y: Math.round(r.y + scrollY),
      bg: cs.backgroundColor, border: cs.borderTopColor + ' ' + cs.borderTopWidth,
      radius: cs.borderRadius, zIndex: cs.zIndex,
    });
  }
  return out;
}
"""

# Console window subtree: the night panel in the hero (Harch) vs Trident's
# hero app window (div with role img / app-module). Generic: find by shadow /
# by known class fragments.
CONSOLE_JS = r"""
(sel) => {
  const n = document.querySelector(sel);
  if (!n) return null;
  const dump = (el, d) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const o = {t: el.tagName.toLowerCase(),
      c: (typeof el.className === 'string' ? el.className.split(' ').slice(0,4).join('.') : '').slice(0, 60),
      w: Math.round(r.width), h: Math.round(r.height),
      bg: cs.backgroundColor.slice(0, 40), bgi: cs.backgroundImage !== 'none' ? cs.backgroundImage.slice(0, 80) : undefined,
      shadow: cs.boxShadow !== 'none' ? cs.boxShadow.slice(0, 90) : undefined,
      border: (cs.borderTopWidth !== '0px' ? cs.borderTopColor + '/' + cs.borderTopWidth : undefined),
      radius: cs.borderRadius !== '0px' ? cs.borderRadius : undefined,
      z: cs.zIndex !== 'auto' ? cs.zIndex : undefined};
    if (d < 3) o.k = [...el.children].slice(0, 12).map(c => dump(c, d + 1)).filter(Boolean);
    return o;
  };
  return dump(n, 0);
}
"""

if __name__ == "__main__":
    for site in ["harch", "trident"]:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            ctx = b.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()
            page.goto(SITES[site] + "/", wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(2200)
            slow_scroll_to_bottom(page)
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(700)
            arb = page.evaluate(ARBITRARY_JS)
            # console window: harch = .night .panel; trident = largest window in hero
            sel = ".night .panel" if site == "harch" else "section [class*=app]"
            console = page.evaluate(CONSOLE_JS, sel)
            json.dump({"site": site, "arbitraryShadows": arb, "console": console},
                      open(ev_path(f"b1chrome-{site}-home-1440x900.json"), "w"),
                      indent=1)
            print(f"== {site}: arbitrary shadow elements: {len(arb)}")
            for a in arb[:10]:
                print("  ", a["cls"][:60], "|", a["computed"][:70], f"| {a['w']}x{a['h']} y={a['y']}")
            if console:
                print("  console root:", console["t"], console["c"][:50],
                      "shadow:", console.get("shadow"))
            ctx.close(); b.close()
