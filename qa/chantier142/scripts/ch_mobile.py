"""CHALLENGE 2 — mobile claims re-measured at 390x844 on live prod.

A2-02 glimpse strip 216px + bottom fade + one floating card · floating
card vs console text overlap · A2-03 runs mobile grammar (pipeline +
accordion, incident+artifact in open body) · trust object at 390 ·
44px nav toggle · docH.
"""
import json
import sys

sys.path.insert(0, "qa/chantier142/scripts")
from ch_common import BASE, save, shot  # noqa: E402

from playwright.sync_api import sync_playwright  # noqa: E402

OUT = {}


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append("PAGEERR:" + str(e)[:120]))
        pg.on("console", lambda m: errs.append("CONSOLE:" + m.text[:120]) if m.type == "error" else None)
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)

        # ---- A2-02 glimpse strip + fade + floating card ----
        OUT["glimpse"] = pg.evaluate(
            r"""() => {
          const strip = [...document.querySelectorAll('div')].find(d => (d.className + '').includes('rounded-[5px]') && (d.className + '').includes('h-[216px]'));
          if (!strip) return {found: false};
          const r = strip.getBoundingClientRect();
          const cs = getComputedStyle(strip);
          // the bottom fade (lg:hidden gradient overlay)
          const fade = [...strip.querySelectorAll('div')].find(d => (d.className + '').includes('lg:hidden') && (d.className + '').includes('gradient') === false && getComputedStyle(d).backgroundImage.includes('gradient'));
          const fadeEl = [...strip.children].find(c => (c.className + '').includes('lg:hidden'));
          const fadeCs = fadeEl ? getComputedStyle(fadeEl) : null;
          // floating cards visible at 390: absolute aria-hidden elements in the window wrapper
          const wrap = strip.parentElement;
          const cards = [...wrap.querySelectorAll(':scope > [aria-hidden="true"]')].filter(el => {
            const c = getComputedStyle(el);
            if (c.position !== 'absolute' || c.display === 'none') return false;
            const rr = el.getBoundingClientRect();
            return rr.width > 60 && rr.height > 40;
          }).map(el => {
            const rr = el.getBoundingClientRect();
            return {sample: el.textContent.trim().slice(0, 24), w: +rr.width.toFixed(0),
                    x: +rr.x.toFixed(0), y: +rr.y.toFixed(0), h: +rr.height.toFixed(0),
                    shadow: getComputedStyle(el).boxShadow.slice(0, 110)};
          });
          // does the visible floating card cover console text inside the strip?
          const textLeaves = [];
          const walk = (el) => {
            for (const c of el.children) walk(c);
            if (el.children.length) return;
            const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
            if (!own) return;
            const rr = el.getBoundingClientRect();
            if (rr.width < 3 || rr.height < 4) return;
            textLeaves.push({t: el.textContent.trim().slice(0, 30), r: rr});
          };
          walk(strip);
          const overlaps = [];
          for (const card of cards) {
            for (const leaf of textLeaves) {
              const cr = {left: card.x, top: card.y, right: card.x + card.w, bottom: card.y + card.h};
              const ox = Math.min(cr.right, leaf.r.right) - Math.max(cr.left, leaf.r.left);
              const oy = Math.min(cr.bottom, leaf.r.bottom) - Math.max(cr.top, leaf.r.top);
              if (ox > 6 && oy > 6) overlaps.push({card: card.sample, text: leaf.t, ox: +ox.toFixed(0), oy: +oy.toFixed(0)});
            }
          }
          return {found: true, h: +r.height.toFixed(0), w: +r.width.toFixed(0),
                  fadeH: fadeCs ? fadeCs.height : null,
                  fadeGrad: fadeCs ? fadeCs.backgroundImage.slice(0, 90) : null,
                  cardsVisible: cards, consoleTextOverlaps: overlaps};
        }"""
        )
        shot(pg, "ch_hero-m390.png")

        # ---- A2-03 runs mobile ----
        OUT["runs_mobile"] = pg.evaluate(
            r"""() => {
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          if (!runs) return {found: false};
          // desktop walk track must be display:none below lg
          const stickyEl = [...runs.querySelectorAll('div')].find(d => getComputedStyle(d).position === 'sticky');
          const track = stickyEl ? stickyEl.parentElement : [...runs.querySelectorAll('div')].find(d => (d.getAttribute('class')||'').includes('lg:h-[2100px]'));
          const trackHidden = track ? getComputedStyle(track).display === 'none' : 'no-track';
          const svgs = [...runs.querySelectorAll('svg[role="img"]')].filter(s => getComputedStyle(s).display !== 'none');
          // accordion rows (buttons with aria-expanded)
          const rows = [...runs.querySelectorAll('button[aria-expanded]')];
          const open = rows.find(b => b.getAttribute('aria-expanded') === 'true');
          const openPanel = open ? open.parentElement.querySelector('.acc-panel') : null;
          const panelTxt = openPanel ? openPanel.textContent : '';
          return {found: true, trackHidden,
                  pipelineSvgs: svgs.length,
                  accordionRows: rows.length,
                  openRow: open ? open.textContent.trim().slice(0, 10) : null,
                  openPanelHasIncident: panelTxt.includes('incident, structured'),
                  openPanelHasArtifact: /harch|surface map|reproduced|proof|merge|attack|deploy/i.test(panelTxt),
                  openPanelH: openPanel ? +openPanel.getBoundingClientRect().height.toFixed(0) : null,
                  runsSectionH: +runs.getBoundingClientRect().height.toFixed(0)};
        }"""
        )
        # scroll to the runs section so the accordion renders, then re-measure open body
        y = pg.evaluate(
            """() => {
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          return runs.getBoundingClientRect().top + window.scrollY;
        }"""
        )
        pg.evaluate(f"window.scrollTo(0, {int(y)})")
        pg.wait_for_timeout(1200)
        OUT["runs_mobile_open"] = pg.evaluate(
            r"""() => {
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          const rows = [...runs.querySelectorAll('button[aria-expanded]')];
          const open = rows.find(b => b.getAttribute('aria-expanded') === 'true');
          const panel = open ? open.parentElement.querySelector('.acc-panel') : null;
          const txt = panel ? panel.textContent : '';
          return {openRow: open ? open.textContent.trim().slice(0, 12) : null,
                  openPanelHasIncident: txt.includes('incident, structured'),
                  openPanelArtifactMarker: (txt.match(/harch — surface map|IDOR|PR #482|internet → data|closed by the retest/i) || [null])[0],
                  openPanelH: panel ? +panel.getBoundingClientRect().height.toFixed(0) : null};
        }"""
        )
        shot(pg, "ch_runs-m390.png")

        # ---- trust object at 390 ----
        OUT["trust_mobile"] = pg.evaluate(
            r"""() => {
          const svg = document.querySelector('svg[aria-label*="trust scope"]');
          if (!svg) return {found: false};
          const r = svg.getBoundingClientRect();
          return {found: true, w: +r.width.toFixed(0), h: +r.height.toFixed(0),
                  x: +r.x.toFixed(0), inViewportX: r.left >= -1 && r.right <= window.innerWidth + 1};
        }"""
        )

        # ---- nav touch target 44px ----
        OUT["nav"] = pg.evaluate(
            r"""() => {
          const btn = document.querySelector('button[aria-label]');
          const r = btn ? btn.getBoundingClientRect() : null;
          return {toggleH: r ? +r.height.toFixed(0) : null, toggleW: r ? +r.width.toFixed(0) : null};
        }"""
        )

        # ---- docH + h-scroll ----
        total = pg.evaluate("document.documentElement.scrollHeight")
        yy = 0
        while yy < total:
            yy += 700
            pg.evaluate(f"window.scrollTo(0, {yy})")
            pg.wait_for_timeout(120)
        OUT["docH_mobile"] = pg.evaluate("document.documentElement.scrollHeight")
        OUT["hScroll_mobile"] = pg.evaluate("document.documentElement.scrollWidth > window.innerWidth + 2")
        OUT["h1w_mobile"] = pg.evaluate(
            "() => { const h = document.querySelector('section h1'); return h ? +h.getBoundingClientRect().width.toFixed(0) : null; }"
        )
        OUT["errors_mobile"] = errs[:8]
        ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_mobile.json", OUT)
    print(json.dumps(OUT, indent=1)[:4000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
