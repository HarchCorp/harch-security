"""CHALLENGE 5 — regression hunt on the new r1+r2 work.

1280x800: kill-chain asymmetric header fit · runs sticky viewport fit +
caption-row text overlaps · 320x568: glimpse strip + hero fit · 1920:
flanking chips vs h1 · C1 geometry sweep (clipped text + overlapping
interactive elements) at 1440 and 390 · mobile floating card vs console
text at 390 and 320.
"""
import json
import sys

sys.path.insert(0, "qa/chantier142/scripts")
from ch_common import BASE, save, shot  # noqa: E402

from playwright.sync_api import sync_playwright  # noqa: E402

OUT = {}

OVERLAP_JS = r"""
(needle) => {
  const root = [...document.querySelectorAll('section')].find(s =>
    s.querySelector('h2') && s.querySelector('h2').textContent.includes(needle));
  if (!root) return null;
  const leaves = [];
  const walk = (el) => {
    for (const c of el.children) walk(c);
    const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).length > 0;
    if (!own) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 6) return;
    leaves.push({el, r, text: el.textContent.trim().slice(0, 36)});
  };
  walk(root);
  const hits = [];
  for (let i = 0; i < leaves.length; i++) {
    for (let j = i + 1; j < leaves.length; j++) {
      const a = leaves[i], b = leaves[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
      const oy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (ox > 3 && oy > 3) {
        hits.push({a: a.text, b: b.text, ox: +ox.toFixed(1), oy: +oy.toFixed(1)});
      }
    }
  }
  return {leaves: leaves.length, hits: hits.slice(0, 12)};
}
"""


def find_run_section_js():
    return ("[...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent"
            " && s.querySelector('h2').textContent.includes('runs at every step'))")


def find_kc_section_js():
    return ("[...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent"
            " && s.querySelector('h2').textContent.includes('story tells you how'))")


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()

        # ================= 1280x800 — narrow desktop =================
        ctx = browser.new_context(viewport={"width": 1280, "height": 800})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)
        # scroll to kill chain
        y = pg.evaluate(f"({find_kc_section_js()}).getBoundingClientRect().top + window.scrollY")
        pg.evaluate(f"window.scrollTo(0, {int(y - 60)})")
        pg.wait_for_timeout(1000)
        OUT["kc_1280"] = pg.evaluate(
            r"""() => {
          const kc = [...document.querySelectorAll('section')].find(s => s.querySelector('h2') && s.querySelector('h2').textContent.includes('story tells you how'));
          const h2 = kc.querySelector('h2');
          const para = [...kc.querySelectorAll('p')].find(pp => pp.textContent.includes('Most tools hand you a count'));
          const h2R = h2.getBoundingClientRect();
          const pR = para.getBoundingClientRect();
          const overlap = Math.min(h2R.right, pR.right) - Math.max(h2R.left, pR.left);
          const stage = kc.querySelector('svg');
          const sR = stage ? stage.getBoundingClientRect() : null;
          return {h2W: +h2R.width.toFixed(0), h2Lines: +(h2R.height / parseFloat(getComputedStyle(h2).lineHeight)).toFixed(2),
                  paraW: +pR.width.toFixed(0),
                  horizOverlap: +overlap.toFixed(1),
                  stageH: sR ? +sR.height.toFixed(0) : null,
                  stageW: sR ? +sR.width.toFixed(0) : null,
                  stageInViewport: sR ? sR.right <= window.innerWidth : null};
        }"""
        )
        # runs sticky at 1280x800
        y = pg.evaluate(f"({find_run_section_js()}).getBoundingClientRect().top + window.scrollY")
        pg.evaluate(f"window.scrollTo(0, {int(y + 600)})")
        pg.wait_for_timeout(1000)
        OUT["runs_1280"] = pg.evaluate(
            r"""() => {
          const runs = [...document.querySelectorAll('section')].find(s => s.querySelector('h2') && s.querySelector('h2').textContent.includes('runs at every step'));
          const sticky = [...runs.querySelectorAll('div')].find(d => getComputedStyle(d).position === 'sticky');
          const track = sticky.parentElement;
          const sR = sticky.getBoundingClientRect();
          const lastRow = [...runs.querySelectorAll('ol li')].filter(l => l.getBoundingClientRect().height > 8).pop();
          const lR = lastRow ? lastRow.getBoundingClientRect() : null;
          return {stickyH: +sR.height.toFixed(0), stickyTop: +sR.top.toFixed(0),
                  stickyBottom: +sR.bottom.toFixed(0), vh: window.innerHeight,
                  clippedBelowFold: +(Math.max(0, sR.bottom - window.innerHeight)).toFixed(0),
                  lastRowVisibleWhileStuck: lR ? +(window.innerHeight - lR.bottom).toFixed(0) : null,
                  trackH: +track.getBoundingClientRect().height.toFixed(0)};
        }"""
        )
        # caption rows + whole sticky text-overlap scan at mid-walk
        pg.wait_for_timeout(400)
        OUT["runs_overlap_1280"] = pg.evaluate(OVERLAP_JS, "runs at every step")
        OUT["kc_overlap_1280"] = pg.evaluate(OVERLAP_JS, "story tells you")
        shot(pg, "ch_killchain-d1280.png")
        ctx.close()

        # ================= 320x568 — small phone =================
        ctx = browser.new_context(viewport={"width": 320, "height": 568})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)
        OUT["glimpse_320"] = pg.evaluate(
            r"""() => {
          const strip = [...document.querySelectorAll('div')].find(d => (d.className + '').includes('rounded-[5px]') && (d.className + '').includes('h-[216px]'));
          if (!strip) return {found: false};
          const r = strip.getBoundingClientRect();
          const h1 = document.querySelector('section h1');
          const h1R = h1 ? h1.getBoundingClientRect() : null;
          // floating card at 320
          const wrap = strip.parentElement;
          const cards = [...wrap.querySelectorAll(':scope > [aria-hidden="true"]')].filter(el => {
            const c = getComputedStyle(el);
            return c.position === 'absolute' && c.display !== 'none' && el.getBoundingClientRect().width > 50;
          }).map(el => ({w: +el.getBoundingClientRect().width.toFixed(0),
                         x: +el.getBoundingClientRect().x.toFixed(0),
                         r: +el.getBoundingClientRect().right.toFixed(0)}));
          return {found: true, h: +r.height.toFixed(0), w: +r.width.toFixed(0),
                  x: +r.x.toFixed(0), right: +r.right.toFixed(0),
                  h1FS: h1R ? getComputedStyle(h1).fontSize : null,
                  h1Lines: h1R ? +(h1R.height / parseFloat(getComputedStyle(h1).lineHeight)).toFixed(1) : null,
                  cards, hScroll: document.documentElement.scrollWidth > window.innerWidth + 2};
        }"""
        )
        # floating card overlap console text at 320
        OUT["card_vs_console_320"] = pg.evaluate(
            r"""() => {
          const strip = [...document.querySelectorAll('div')].find(d => (d.className + '').includes('rounded-[5px]') && (d.className + '').includes('h-[216px]'));
          const wrap = strip.parentElement;
          const card = [...wrap.querySelectorAll(':scope > [aria-hidden="true"]')].find(el => {
            const c = getComputedStyle(el);
            return c.position === 'absolute' && c.display !== 'none' && el.getBoundingClientRect().width > 50;
          });
          if (!card) return {card: null};
          const cr = card.getBoundingClientRect();
          const leaves = [];
          const walk = (el) => {
            for (const c of el.children) walk(c);
            if (el.children.length) return;
            if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
            leaves.push({t: el.textContent.trim().slice(0, 30), r: el.getBoundingClientRect()});
          };
          walk(strip);
          const hits = [];
          for (const l of leaves) {
            const ox = Math.min(cr.right, l.r.right) - Math.max(cr.left, l.r.left);
            const oy = Math.min(cr.bottom, l.r.bottom) - Math.max(cr.top, l.r.top);
            if (ox > 6 && oy > 6) hits.push({text: l.t, ox: +ox.toFixed(0), oy: +oy.toFixed(0)});
          }
          return {cardW: +cr.width.toFixed(0), cardX: +cr.x.toFixed(0), hits: hits.slice(0, 8)};
        }"""
        )
        shot(pg, "ch_hero-m320.png")
        ctx.close()

        # ================= 1920x1080 — flanking chips vs h1 =================
        ctx = browser.new_context(viewport={"width": 1920, "height": 1080})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)
        OUT["chips_1920"] = pg.evaluate(
            r"""() => {
          const hero = document.querySelector('section');
          const h1 = hero.querySelector('h1');
          const h1R = h1.getBoundingClientRect();
          const para = [...hero.querySelectorAll('p')].find(pp => pp.textContent.includes('Autonomous offensive'));
          const ctas = [...hero.querySelectorAll('a, button')].filter(a => a.getBoundingClientRect().height > 20 && a.getBoundingClientRect().top < h1R.bottom + 400);
          const chips = [...hero.querySelectorAll('[aria-hidden="true"]')].filter(el => {
            const t = el.textContent.trim();
            return t.includes('agent · live') || t.includes('authz');
          });
          const chipRects = chips.map(c => {
            const r = c.getBoundingClientRect();
            return {t: c.textContent.trim().slice(0, 14), x: +r.x.toFixed(0), y: +r.y.toFixed(0),
                    w: +r.width.toFixed(0), h: +r.height.toFixed(0), right: +r.right.toFixed(0), bottom: +r.bottom.toFixed(0)};
          });
          const h1Box = {x: h1R.x, y: h1R.y, right: h1R.right, bottom: h1R.bottom};
          const hits = [];
          for (const c of chipRects) {
            const targets = {h1: h1Box};
            if (para) { const pR = para.getBoundingClientRect(); targets.para = {x: pR.x, y: pR.y, right: pR.right, bottom: pR.bottom}; }
            for (const [name, b] of Object.entries(targets)) {
              const ox = Math.min(c.right, b.right) - Math.max(c.x, b.x);
              const oy = Math.min(c.bottom, b.bottom) - Math.max(c.y, b.y);
              if (ox > 2 && oy > 2) hits.push({chip: c.t, vs: name, ox: +ox.toFixed(0), oy: +oy.toFixed(0)});
            }
          }
          return {h1Box: {x: +h1R.x.toFixed(0), w: +h1R.width.toFixed(0), y: +h1R.y.toFixed(0)},
                  chips: chipRects, collisions: hits};
        }"""
        )
        shot(pg, "ch_hero-d1920.png")
        ctx.close()

        # ================= C1 geometry sweep on / at 1440 + 390 =================
        for vw, vh, tag in [(1440, 900, "d1440"), (390, 844, "m390")]:
            ctx = browser.new_context(viewport={"width": vw, "height": vh})
            pg = ctx.new_page()
            pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(3000)
            # slow scroll through the walk so all rows render
            total = pg.evaluate("document.documentElement.scrollHeight")
            yy = 0
            while yy < total:
                yy += 800
                pg.evaluate(f"window.scrollTo(0, {yy})")
                pg.wait_for_timeout(150)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(800)
            OUT[f"clipped_{tag}"] = pg.evaluate(
                r"""() => {
              const out = [];
              for (const el of document.querySelectorAll('body *')) {
                if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
                const cs = getComputedStyle(el);
                if (cs.display === 'none' || cs.visibility === 'hidden') continue;
                let clipper = null, cur = el;
                while (cur && cur !== document.body) {
                  const ccs = getComputedStyle(cur);
                  if (ccs.overflowX !== 'visible') { clipper = cur; break; }
                  cur = cur.parentElement;
                }
                if (!clipper) continue;
                if (el.scrollWidth > clipper.clientWidth + 2) {
                  const decor = !!el.closest('[aria-hidden="true"]');
                  out.push({t: el.textContent.trim().slice(0, 34), sw: el.scrollWidth,
                            cw: clipper.clientWidth, decor});
                }
              }
              return out.slice(0, 20);
            }"""
            )
            OUT[f"interactive_overlap_{tag}"] = pg.evaluate(
                r"""() => {
              const els = [...document.querySelectorAll('a, button')].filter(e => {
                const cs = getComputedStyle(e);
                if (cs.display === 'none' || cs.visibility === 'hidden') return false;
                const r = e.getBoundingClientRect();
                return r.width > 10 && r.height > 8;
              });
              const hits = [];
              for (let i = 0; i < els.length; i++) {
                for (let j = i + 1; j < els.length; j++) {
                  const a = els[i], b = els[j];
                  if (a.contains(b) || b.contains(a)) continue;
                  const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
                  const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
                  const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
                  if (ox > 6 && oy > 6) {
                    hits.push({a: (a.textContent || a.getAttribute('aria-label') || '·').trim().slice(0, 24),
                               b: (b.textContent || b.getAttribute('aria-label') || '·').trim().slice(0, 24),
                               ox: +ox.toFixed(0), oy: +oy.toFixed(0)});
                  }
                }
              }
              return hits.slice(0, 14);
            }"""
            )
            ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_regressions.json", OUT)
    print(json.dumps(OUT, indent=1)[:5000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
