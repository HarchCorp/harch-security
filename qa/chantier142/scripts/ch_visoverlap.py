"""CHALLENGE probe 4 — visibility-aware overlap verdicts.

The raw rect scan flags pairs inside overflow-hidden mock windows (the
196px artifact cap + fade). This pass computes each leaf's VISIBLE rect
(intersection with every clipping ancestor) before declaring a hit:
runs walk at 1440 + 1280, kill-chain at 1440 + 1280, hero at 1440.
"""
import json
import sys

sys.path.insert(0, "qa/chantier142/scripts")
from ch_common import BASE, save, shot  # noqa: E402

from playwright.sync_api import sync_playwright  # noqa: E402

OUT = {}

VIS_OVERLAP_JS = r"""
(needle) => {
  const section = [...document.querySelectorAll('section')].find(s =>
    s.querySelector('h2') && s.querySelector('h2').textContent.includes(needle));
  if (!section) return null;
  const clipChain = (el) => {
    const clips = [];
    let cur = el.parentElement;
    while (cur && cur !== section.parentElement) {
      const cs = getComputedStyle(cur);
      if (cs.overflowX !== 'visible' || cs.overflowY !== 'visible') {
        const r = cur.getBoundingClientRect();
        if (r.width > 0 && r.height > 0) clips.push(r);
      }
      cur = cur.parentElement;
    }
    return clips;
  };
  const visibleRect = (el) => {
    let r = el.getBoundingClientRect();
    for (const c of clipChain(el)) {
      const l = Math.max(r.left, c.left), t = Math.max(r.top, c.top);
      const rt = Math.min(r.right, c.right), b = Math.min(r.bottom, c.bottom);
      if (rt - l < 0 || b - t < 0) return null;
      r = {left: l, top: t, right: rt, bottom: b, width: rt - l, height: b - t};
    }
    return r;
  };
  const leaves = [];
  const walk = (el) => {
    for (const c of el.children) walk(c);
    const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).length > 0;
    if (!own) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const vis = visibleRect(el);
    if (!vis || vis.width < 4 || vis.height < 6) return;
    leaves.push({el, r: vis, text: el.textContent.trim().slice(0, 36)});
  };
  walk(section);
  const hits = [];
  for (let i = 0; i < leaves.length; i++) {
    for (let j = i + 1; j < leaves.length; j++) {
      const a = leaves[i], b = leaves[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
      const oy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (ox > 3 && oy > 3) {
        hits.push({a: a.text, b: b.text, ox: +ox.toFixed(1), oy: +oy.toFixed(1),
                   ax: +a.r.x.toFixed(0), ay: +a.r.y.toFixed(0)});
      }
    }
  }
  return {leaves: leaves.length, hits: hits.slice(0, 12)};
}
"""


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for vw, vh, tag in [(1440, 900, "d1440"), (1280, 800, "d1280")]:
            ctx = browser.new_context(viewport={"width": vw, "height": vh})
            pg = ctx.new_page()
            pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(3000)
            # park the walk mid-track (step 02 area) so mocks render
            y = pg.evaluate(
                """() => {
              const runs = [...document.querySelectorAll('section')].find(s =>
                s.querySelector('h2') && s.querySelector('h2').textContent.includes('runs at every step'));
              const sticky = [...runs.querySelectorAll('div')].find(d => getComputedStyle(d).position === 'sticky');
              return sticky.parentElement.getBoundingClientRect().top + window.scrollY + 700;
            }"""
            )
            pg.evaluate(f"window.scrollTo(0, {int(y)})")
            pg.wait_for_timeout(1000)
            OUT[f"runs_vis_overlap_{tag}"] = pg.evaluate(VIS_OVERLAP_JS, "runs at every step")
            OUT[f"kc_vis_overlap_{tag}"] = pg.evaluate(VIS_OVERLAP_JS, "story tells you")
            OUT[f"hero_vis_overlap_{tag}"] = pg.evaluate(VIS_OVERLAP_JS, "Prove your security")
            if tag == "d1280":
                shot(pg, "ch_runs-mid-d1280.png")
            ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_visoverlap.json", OUT)
    print(json.dumps(OUT, indent=1)[:3500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
