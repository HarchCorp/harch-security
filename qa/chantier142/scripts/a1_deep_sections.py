"""A1 deep structure probe — hero / ways-in / kill-chain / runs on both homepages.

Dumps the internal composition skeleton: direct children boxes, grid columns,
sibling gaps, illustration sizes, floating (abs) object census.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from a1_common import SITES, ev_path, slow_scroll_to_bottom

DEEP_JS = """
(i) => {
  const root = document.querySelector('main') || document.body;
  const secs = [...root.querySelectorAll('section, header[class*=hero], footer')];
  const el = secs[i];
  if (!el) return null;
  const box = (r) => ({x: Math.round(r.x + scrollX), y: Math.round(r.y + scrollY),
                        w: Math.round(r.width), h: Math.round(r.height)});
  const desc = (n, depth) => {
    const r = n.getBoundingClientRect();
    const cs = getComputedStyle(n);
    const o = {tag: n.tagName.toLowerCase(), ...box(r)};
    o.cls = (typeof n.className === 'string') ? n.className.split(' ').slice(0,3).join('.') : '';
    if (cs.position !== 'static') o.pos = cs.position;
    if (cs.zIndex !== 'auto') o.z = cs.zIndex;
    if (n.tagName === 'SVG' || n.tagName === 'IMG' || n.tagName === 'CANVAS') o.asset = true;
    if (depth < 3 && r.height > 12 && r.width > 12) {
      const kids = [...n.children].filter(c => {
        const cr = c.getBoundingClientRect();
        return cr.width > 8 && cr.height > 8;
      }).slice(0, 14);
      o.children = kids.map(c => desc(c, depth + 1));
    }
    return o;
  };
  // grid columns detection in first-level rows
  const rows = [];
  for (const c of el.children) {
    const r = c.getBoundingClientRect();
    if (r.height < 20) continue;
    const cs = getComputedStyle(c);
    const display = cs.display;
    rows.push({tag: c.tagName.toLowerCase(), display,
               gridCols: cs.gridTemplateColumns !== 'none' ? cs.gridTemplateColumns : undefined,
               flex: display.includes('flex') ? cs.flexDirection : undefined,
               ...box(r)});
  }
  // absolute-position census inside section
  const absAll = [...el.querySelectorAll('*')].filter(n => getComputedStyle(n).position === 'absolute' && n.getBoundingClientRect().width > 30);
  const absCensus = absAll.slice(0, 40).map(n => {
    const r = n.getBoundingClientRect();
    const cs = getComputedStyle(n);
    return {tag: n.tagName.toLowerCase(), w: Math.round(r.width), h: Math.round(r.height),
            y: Math.round(r.y + scrollY - el.getBoundingClientRect().y - scrollY),
            z: cs.zIndex, op: cs.opacity, blur: cs.filter !== 'none' ? cs.filter.slice(0, 40) : undefined};
  });
  // paragraph/column text widths
  const paras = [...el.querySelectorAll('p')].slice(0, 12).map(p => {
    const r = p.getBoundingClientRect();
    const range = document.createRange(); range.selectNodeContents(p);
    const lines = [...range.getClientRects()].filter(x => x.width > 5).length;
    const cs = getComputedStyle(p);
    return {w: Math.round(r.width), h: Math.round(r.height), lines,
            fontSize: cs.fontSize, lh: cs.lineHeight, text: (p.textContent||'').trim().slice(0,50)};
  });
  return {sectionIndex: i, rows, absCensus, paras, absCount: absAll.length};
}
"""

# section indices discovered from home-*-geom.json at 1440x900
TARGETS = {
    "trident": {"hero": 0, "ways-in": 1, "kill-chain": 2, "runs": 3, "research": 4, "standards": 5},
    "harch": {"hero": 0, "ways-in": 1, "kill-chain": 2, "runs": 3, "research": 4, "standards": 5},
}

def deep(site):
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(SITES[site] + "/", wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2200)
        slow_scroll_to_bottom(page)
        out = {}
        for name, i in TARGETS[site].items():
            try:
                out[name] = page.evaluate(DEEP_JS, i)
            except Exception as e:
                out[name] = {"err": str(e)}
        json.dump({"site": site, "vp": "1440x900", "sections": out},
                  open(ev_path(f"deep-{site}-home-1440x900.json"), "w"), indent=1)
        print(f"deep {site}: " + ", ".join(f"{k}:{(v or {}).get('absCount','?') if isinstance(v, dict) else '?'}" for k, v in out.items()))
        ctx.close(); b.close()

if __name__ == "__main__":
    for site in ["trident", "harch"]:
        deep(site)
    print("deep done")
