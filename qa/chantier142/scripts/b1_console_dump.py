"""B1 mock-console depth comparison — Trident hero app window vs Harch console.

Dumps the full computed-style subtree of each site's hero console/mock window
(borders, surfaces, shadows, radii, z-index) so the mock-chrome depth grammar
can be compared element-by-element. Companion: static source inventory of
components/mocks/* (done by b1_mocks_source.py).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from b1_common import SITES, ev_path, slow_scroll_to_bottom

DUMP_JS = r"""
(site) => {
  // find the hero console window by geometry inside hero section
  const root = document.querySelector('main') || document.body;
  const hero = [...root.querySelectorAll('section, header[class*=hero]')][0];
  if (!hero) return {missing: 'no hero'};
  let n = null;
  if (site === 'harch') {
    n = hero.querySelector('.night');
  } else {
    // trident: the largest abs-positioned div in the lower half of the hero
    let best = null, bestA = 0;
    for (const d of hero.querySelectorAll('div')) {
      const cs = getComputedStyle(d);
      if (cs.position !== 'absolute') continue;
      const r = d.getBoundingClientRect();
      const heroR = hero.getBoundingClientRect();
      if (r.height < 300 || r.width < 600) continue;
      if (r.y - heroR.y < heroR.height * 0.3) continue; // lower 70%
      const a = r.width * r.height;
      if (a > bestA) { bestA = a; best = d; }
    }
    n = best;
  }
  if (!n) return {missing: 'no console found'};
  const dump = (el, d) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const DORM = 'rgba(0, 0, 0, 0) 0px 0px 0px 0px';
    const sh = cs.boxShadow !== 'none' ?
      cs.boxShadow.split(DORM).join('').replace(/,\s*,\s*/g, ', ').trim().slice(0, 100) : null;
    const o = {t: el.tagName.toLowerCase(),
      c: (typeof el.className === 'string' ? el.className.split(' ').slice(0, 3).join('.') : '').slice(0, 46),
      w: Math.round(r.width), h: Math.round(r.height),
      bg: cs.backgroundColor !== 'rgba(0, 0, 0, 0)' ? cs.backgroundColor.slice(0, 34) : undefined,
      bgi: cs.backgroundImage !== 'none' ? cs.backgroundImage.slice(0, 90) : undefined,
      sh: sh && sh.length > 2 ? sh : undefined,
      bd: cs.borderTopWidth !== '0px' ? (cs.borderTopColor + ' ' + cs.borderTopWidth) : undefined,
      rad: cs.borderRadius !== '0px' ? cs.borderRadius : undefined,
      z: cs.zIndex !== 'auto' ? cs.zIndex : undefined,
      op: cs.opacity !== '1' ? cs.opacity : undefined,
      anim: cs.animationName !== 'none' ? cs.animationName.slice(0, 30) : undefined};
    if (d < 7) {
      const kids = [...el.children].filter(c => {
        const cr = c.getBoundingClientRect();
        return cr.width > 2;
      }).slice(0, 18);
      const ch = kids.map(c => dump(c, d + 1));
      if (ch.length) o.k = ch;
    }
    return o;
  };
  return dump(n, 0);
}
"""

SELECTORS = {
    "trident": None,  # found by geometry inside hero
    "harch": None,
}

if __name__ == "__main__":
    for site in ["trident", "harch"]:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            ctx = b.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()
            page.goto(SITES[site] + "/", wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(2400)
            slow_scroll_to_bottom(page)
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(700)
            tree = page.evaluate(DUMP_JS, site)
            # console-window element shot for visual evidence
            try:
                el = page.evaluate_handle(
                    """() => {
                      const root = document.querySelector('main') || document.body;
                      const hero = [...root.querySelectorAll('section, header[class*=hero]')][0];
                      return hero ? hero.querySelector('.night') : null;
                    }""" if site == "harch" else """() => {
                      const root = document.querySelector('main') || document.body;
                      const hero = [...root.querySelectorAll('section, header[class*=hero]')][0];
                      let best = null, bestA = 0;
                      for (const d of hero.querySelectorAll('div')) {
                        const cs = getComputedStyle(d);
                        if (cs.position !== 'absolute') continue;
                        const r = d.getBoundingClientRect();
                        const heroR = hero.getBoundingClientRect();
                        if (r.height < 300 || r.width < 600) continue;
                        if (r.y - heroR.y < heroR.height * 0.3) continue;
                        const a = r.width * r.height;
                        if (a > bestA) { bestA = a; best = d; }
                      }
                      return best;
                    }""")
                el.screenshot(path=ev_path(f"b1console-{site}-home-1440x900.png"))
                el.dispose()
            except Exception as e:
                print("shot err", e)
            json.dump({"site": site, "tree": tree},
                      open(ev_path(f"b1console-{site}-home-1440x900.json"), "w"),
                      indent=1)
            # walk: count surfaces/borders/shadows in the tree
            def walk(n, acc):
                if "k" in n:
                    for c in n["k"]:
                        walk(c, acc)
                acc["els"] += 1
                if n.get("sh"): acc["shadows"] += 1
                if n.get("bd"): acc["borders"] += 1
                if n.get("bgi"): acc["gradients"] += 1
                if n.get("z"): acc["zstack"] += 1
                if n.get("bg"): acc["surfaces"] += 1
                if n.get("rad"): acc["radii"] += 1
                return acc
            acc = walk(tree if "t" in tree else {"k": []}, {"els": 0, "shadows": 0,
                "borders": 0, "gradients": 0, "zstack": 0, "surfaces": 0, "radii": 0})
            print(f"{site}: console subtree els={acc['els']} shadows={acc['shadows']} "
                  f"borders={acc['borders']} gradients={acc['gradients']} "
                  f"z-set={acc['zstack']} colored-surfaces={acc['surfaces']} "
                  f"radii={acc['radii']}")
            ctx.close(); b.close()
