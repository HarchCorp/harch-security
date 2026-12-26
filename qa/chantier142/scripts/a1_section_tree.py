"""A1 runs-section tree census — full recursive skeleton at 1440x900, both sites."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from a1_common import SITES, ev_path, slow_scroll_to_bottom

TREE_JS = """
(arg) => {
  const [i, maxDepth] = arg;
  const root = document.querySelector('main') || document.body;
  const secs = [...root.querySelectorAll('section, header[class*=hero], footer')];
  const el = secs[i];
  const walk = (n, depth) => {
    const r = n.getBoundingClientRect();
    const cs = getComputedStyle(n);
    const o = {t: n.tagName.toLowerCase(), c: (typeof n.className === 'string' ? n.className.split(' ').slice(0,3).join('.') : '').slice(0,50),
               y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height)};
    if (cs.position !== 'static') o.p = cs.position;
    if (cs.zIndex !== 'auto' && cs.zIndex !== '0') o.z = cs.zIndex;
    if (n.tagName === 'SVG' || n.tagName === 'IMG' || n.tagName === 'CANVAS') o.a = 1;
    if (n.children.length && depth < maxDepth) {
      const kids = [...n.children].filter(c => c.getBoundingClientRect().width > 24 && c.getBoundingClientRect().height > 12).slice(0, 16);
      const ch = kids.map(k => walk(k, depth + 1)).filter(x => x);
      if (ch.length) o.k = ch;
    }
    return o;
  };
  return walk(el, 0);
}
"""

def tree(site, idx, maxDepth, name):
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(SITES[site] + "/", wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2000)
        slow_scroll_to_bottom(page)
        t = page.evaluate(TREE_JS, [idx, maxDepth])
        json.dump(t, open(ev_path(f"tree-{site}-{name}-1440x900.json"), "w"), indent=1)
        def pr(n, ind=0):
            extra = (' p=' + n['p']) if 'p' in n else ''
            extra += (' z=' + str(n['z'])) if 'z' in n else ''
            extra += ' ASSET' if 'a' in n else ''
            print('  ' * ind + f"{n['t']}[{n['c']}] y={n['y']} {n['w']}x{n['h']}{extra}")
            for c in n.get('k', []):
                pr(c, ind + 1)
        pr(t)
        ctx.close(); b.close()

if __name__ == "__main__":
    site, idx, name = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    tree(site, idx, 4, name)
