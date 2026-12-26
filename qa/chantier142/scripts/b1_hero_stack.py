"""B1 hero background-stack probe — the layers behind each hero.

Trident: 4 stacked full-bleed layers (per A1 census: 2496px depth layer,
2x 2560x1296, 1296px canvas) + console window + floaters.
Harch: canvas + 2 divs + console row. This probe lists every abs-positioned
element >= 300px wide/200px tall in the hero with its full depth treatment
(background-image, background-color, filter, transform, z, animation).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from b1_common import SITES, ev_path, slow_scroll_to_bottom

STACK_JS = r"""
() => {
  const root = document.querySelector('main') || document.body;
  const hero = [...root.querySelectorAll('section, header[class*=hero]')][0];
  if (!hero) return null;
  const layers = [];
  for (const n of hero.querySelectorAll('*')) {
    const cs = getComputedStyle(n);
    if (cs.position !== 'absolute' && cs.position !== 'fixed') continue;
    const r = n.getBoundingClientRect();
    if (r.width < 300 || r.height < 200) continue;
    layers.push({
      t: n.tagName.toLowerCase(),
      cls: (typeof n.className === 'string' ?
        n.className.split(' ').slice(0, 5).join('.') : '').slice(0, 80),
      x: Math.round(r.x), y: Math.round(r.y + scrollY - hero.getBoundingClientRect().y - scrollY),
      w: Math.round(r.width), h: Math.round(r.height),
      bg: cs.backgroundColor !== 'rgba(0, 0, 0, 0)' ? cs.backgroundColor : undefined,
      bgi: cs.backgroundImage !== 'none' ? cs.backgroundImage.slice(0, 160) : undefined,
      filter: cs.filter !== 'none' ? cs.filter.slice(0, 60) : undefined,
      transform: cs.transform !== 'none' ? cs.transform.slice(0, 50) : undefined,
      z: cs.zIndex !== 'auto' ? cs.zIndex : undefined,
      opacity: cs.opacity !== '1' ? cs.opacity : undefined,
      anim: cs.animationName !== 'none' ? cs.animationName.slice(0, 40) : undefined,
      shadow: cs.boxShadow !== 'none' ?
        cs.boxShadow.split('rgba(0, 0, 0, 0) 0px 0px 0px 0px').join('').replace(/,\s*,\s*/g, ',').trim().slice(0, 90) || undefined : undefined,
    });
  }
  layers.sort((a, b) => (a.y || 0) - (b.y || 0));
  return {heroH: Math.round(hero.getBoundingClientRect().height), layers};
}
"""

if __name__ == "__main__":
    for site in ["trident", "harch"]:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            ctx = b.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()
            page.goto(SITES[site] + "/", wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(2400)
            stack = page.evaluate(STACK_JS)
            json.dump({"site": site, **stack},
                      open(ev_path(f"b1herostack-{site}-home-1440x900.json"), "w"),
                      indent=1)
            print(f"== {site} heroH={stack['heroH']} big-abs layers: {len(stack['layers'])}")
            for l in stack["layers"]:
                print(f"  {l['t']}.{l['cls'][:40]} {l['w']}x{l['h']} y={l['y']} "
                      f"z={l.get('z')} bg={str(l.get('bg'))[:24]} "
                      f"bgi={str(l.get('bgi'))[:60]} anim={l.get('anim')} "
                      f"sh={str(l.get('shadow'))[:40]}")
            ctx.close(); b.close()
