"""B1 pseudo-element + real-shadow probe on both heroes.

Checks: (a) gradients/shadows/filters living on ::before/::after (missed by
element-only scans), (b) visible (non-transparent) box-shadows with their
owners, (c) the console/mock chrome depth treatment live.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from b1_common import SITES, ev_path, slow_scroll_to_bottom

PROBE_JS = r"""
() => {
  const out = {pseudo: [], realShadows: [], bgLayers: []};
  const all = document.querySelectorAll('main *');
  for (const n of all) {
    const r = n.getBoundingClientRect();
    if (r.width < 40 || r.height < 10) continue;
    const desc = (n) => (n.tagName.toLowerCase() + '.' +
      (typeof n.className === 'string' ? n.className.split(' ').slice(0,3).join('.') : ''));
    for (const pseudo of ['::before', '::after']) {
      try {
        const cs = getComputedStyle(n, pseudo);
        const interesting = (cs.backgroundImage && cs.backgroundImage.includes('gradient')) ||
                            (cs.boxShadow && cs.boxShadow !== 'none' &&
                             !cs.boxShadow.startsWith('rgba(0, 0, 0, 0)')) ||
                            (cs.filter && cs.filter !== 'none') ||
                            (cs.opacity && cs.opacity !== '0' && cs.opacity !== '1') ||
                            cs.content !== 'none' && (cs.backgroundImage !== 'none' || cs.boxShadow !== 'none');
        if (!interesting) continue;
        const pr = n.getBoundingClientRect();
        out.pseudo.push({
          owner: desc(n).slice(0, 70), pseudo,
          w: Math.round(pr.width), h: Math.round(pr.height),
          y: Math.round(pr.y + scrollY),
          bg: (cs.backgroundImage || 'none').slice(0, 120),
          shadow: (cs.boxShadow || 'none').slice(0, 90),
          filter: cs.filter !== 'none' ? cs.filter.slice(0, 50) : undefined,
          opacity: cs.opacity !== '1' ? cs.opacity : undefined,
          zIndex: cs.zIndex !== 'auto' ? cs.zIndex : undefined,
        });
      } catch (e) {}
    }
    const cs = getComputedStyle(n);
    if (cs.boxShadow && cs.boxShadow !== 'none') {
      const visible = cs.boxShadow.split(/,(?=[a-z])/).some(part =>
        !part.includes('rgba(0, 0, 0, 0)'));
      if (visible) {
        out.realShadows.push({owner: desc(n).slice(0, 70),
          shadow: cs.boxShadow.slice(0, 110),
          w: Math.round(r.width), h: Math.round(r.height),
          y: Math.round(r.y + scrollY),
          inset: cs.boxShadow.includes('inset')});
      }
    }
  }
  return out;
}
"""

if __name__ == "__main__":
    for site in ["trident", "harch"]:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            ctx = b.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()
            page.goto(SITES[site] + "/", wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(2200)
            # probe at top (hero region) BEFORE scroll (pseudo in hero)
            top = page.evaluate(PROBE_JS)
            slow_scroll_to_bottom(page)
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(700)
            top2 = page.evaluate(PROBE_JS)
            json.dump({"site": site, "top": top, "topAfterReveal": top2},
                      open(ev_path(f"b1pseudo-{site}-home-1440x900.json"), "w"),
                      indent=1)
            print(site, "pseudo(top):", len(top["pseudo"]),
                  "realShadows(top):", len(top["realShadows"]),
                  "| after reveal pseudo:", len(top2["pseudo"]),
                  "shadows:", len(top2["realShadows"]))
            for s in top2["realShadows"][:12]:
                print("   SHADOW", s["owner"], "->", s["shadow"][:80])
            for s in top2["pseudo"][:14]:
                print("   PSEUDO", s["owner"], s["pseudo"], "bg:", (s["bg"] or "")[:60],
                      "sh:", (s.get("shadow") or "")[:40])
            ctx.close(); b.close()
