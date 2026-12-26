"""CHALLENGE 1b — refined probes where the first pass was coarse.

A1-04 ways-in 128px bottom breath (padding on the wrapper) · A1-05
standards 2:1 computed grid · A1-03 callouts attached to the stage ·
B1-02 full shadow strings on floaters (ring + 18/40 drop; micro chips) ·
B3-05 hero console queue: Exports row OPEN + 9.1, Code 04 sidebar,
findings 02 ↓12/30d.
"""
import json
import sys

sys.path.insert(0, "qa/chantier142/scripts")
from ch_common import BASE, save  # noqa: E402

from playwright.sync_api import sync_playwright  # noqa: E402

OUT = {}


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)

        # ---- A1-04: the wrapper's padding-bottom = the breath ----
        OUT["ways_in"] = pg.evaluate(
            r"""() => {
          const band = [...document.querySelectorAll('section')].find(s => s.querySelector('h2') && s.querySelector('h2').textContent.includes('Three ways in'));
          const inner = band.querySelector('.container-h');
          const wrapper = [...inner.children].find(c => getComputedStyle(c).paddingBottom !== '0px');
          const first = inner.querySelector('h2').parentElement;
          return {wrapperPaddingBottom: +parseFloat(getComputedStyle(wrapper).paddingBottom).toFixed(0),
                  wrapperPaddingTop: +parseFloat(getComputedStyle(wrapper).paddingTop).toFixed(0),
                  containerPaddingTop: +parseFloat(getComputedStyle(inner).paddingTop).toFixed(0)};
        }"""
        )

        # ---- A1-05: standards band computed grid ----
        OUT["standards_grid"] = pg.evaluate(
            r"""() => {
          const sec = [...document.querySelectorAll('section')].find(s => s.querySelector('svg[aria-label*="trust scope"]'));
          const grid = [...sec.querySelectorAll('div')].find(d => d.getAttribute('class') && d.getAttribute('class').includes('md:grid-cols-[2fr_1fr]'));
          if (!grid) return {found: false};
          const cs = getComputedStyle(grid);
          const kids = [...grid.children].map(c => {
            const r = c.getBoundingClientRect();
            return +r.width.toFixed(0);
          });
          return {found: true, cols: cs.gridTemplateColumns, colWidths: kids,
                  ratio: kids.length === 2 ? +(kids[0] / kids[1]).toFixed(3) : null};
        }"""
        )

        # ---- A1-03: callouts row attached to the stage ----
        OUT["kc_callouts"] = pg.evaluate(
            r"""() => {
          const kc = [...document.querySelectorAll('section')].find(s => s.querySelector('h2') && s.querySelector('h2').textContent.includes('story tells you'));
          const stage = kc.querySelector('svg');
          const sR = stage.getBoundingClientRect();
          // the row directly following the stage wrapper: the swapping callouts
          let callout = null;
          const stageWrap = stage.closest('div[style*="50vw"], div');
          let cur = stage.parentElement;
          while (cur && cur !== kc) {
            const next = cur.nextElementSibling;
            if (next && !next.getAttribute('class').toString().includes('hidden')) {
              const r = next.getBoundingClientRect();
              if (r.top >= sR.bottom - 4) { callout = next; break; }
            }
            cur = cur.parentElement;
          }
          const cR = callout ? callout.getBoundingClientRect() : null;
          return {stageBottom: +sR.bottom.toFixed(0),
                  calloutTop: cR ? +cR.top.toFixed(0) : null,
                  gap: cR ? +(cR.top - sR.bottom).toFixed(0) : null,
                  calloutW: cR ? +cR.width.toFixed(0) : null,
                  calloutChildren: callout ? callout.querySelectorAll(':scope > *').length : null,
                  calloutSample: callout ? callout.textContent.replace(/\\s+/g, ' ').trim().slice(0, 90) : null};
        }"""
        )

        # ---- B1-02: full shadow strings ----
        OUT["shadows"] = pg.evaluate(
            r"""() => {
          const hero = document.querySelector('section');
          const win = [...hero.querySelectorAll('div')].find(d => (d.className+'').includes('rounded-[5px]'));
          const winR = win.getBoundingClientRect();
          const cards = [...hero.querySelectorAll('[aria-hidden="true"]')].filter(el => {
            const c = getComputedStyle(el);
            return c.position === 'absolute' && c.display !== 'none' && el.getBoundingClientRect().width > 100;
          });
          return cards.map(c => {
            const cs = getComputedStyle(c);
            const r = c.getBoundingClientRect();
            return {sample: c.textContent.trim().slice(0, 22),
                    y: +r.top.toFixed(0), h: +r.height.toFixed(0),
                    boxShadow: cs.boxShadow};
          });
        }"""
        )

        # ---- B3-05: the hero console queue rows ----
        OUT["console_queue"] = pg.evaluate(
            r"""() => {
          // rows mentioning Exports / IDOR / 9.1 inside the hero console mock
          const hero = document.querySelector('section');
          const rows = [];
          for (const el of hero.querySelectorAll('div, p, span, li')) {
            const t = (el.textContent || '').trim();
            if (!t || t.length > 120) continue;
            if (/9\\.1|8\\.2|Exports|OPEN|open/i.test(t) && el.children.length <= 6) {
              const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
              if (own) rows.push(t.replace(/\\s+/g, ' ').slice(0, 100));
            }
          }
          return [...new Set(rows)].slice(0, 14);
        }"""
        )

        # ---- the ↓12/30d marker, plain includes ----
        OUT["canon_markers"] = pg.evaluate(
            r"""() => {
          const t = document.body.textContent;
          const arrows = [...document.querySelectorAll('body *')].filter(e => {
            const own = [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).length;
            return own && /↓/.test(e.textContent) && /12/.test(e.textContent);
          }).slice(0, 3).map(e => e.textContent.replace(/\\s+/g, ' ').trim().slice(0, 60));
          return {arrow12: arrows, has_orders: t.includes('/api/v1/orders/:id'),
                  has_1043: t.includes('/api/v1/orders/1043')};
        }"""
        )
        ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_refine.json", OUT)
    print(json.dumps(OUT, indent=1)[:4000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
