"""CHALLENGE probe — kill-chain callout attachment · desktop floaters vs
console text (grammar check for the mobile card overlap) · trust object
ancestors/clipping at 390.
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

        # ---- callouts attached to the stage (desktop) ----
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)
        OUT["kc_callouts"] = pg.evaluate(
            r"""() => {
          const kc = [...document.querySelectorAll('section')].find(s => s.querySelector('h2') && s.querySelector('h2').textContent.includes('story tells you'));
          const stage = kc.querySelector('svg');
          const sR = stage.getBoundingClientRect();
          const row = [...kc.querySelectorAll('div')].find(d => {
            const cls = d.getAttribute('class') || '';
            return cls.includes('mt-7') && cls.includes('hidden');
          });
          if (!row) return {found: false, stageBottom: +sR.bottom.toFixed(0)};
          const r = row.getBoundingClientRect();
          return {found: true, stageBottom: +sR.bottom.toFixed(0),
                  calloutTop: +r.top.toFixed(0), gap: +(r.top - sR.bottom).toFixed(0),
                  calloutW: +r.width.toFixed(0), calloutH: +r.height.toFixed(0),
                  chips: row.querySelectorAll('div').length,
                  sample: row.textContent.replace(/\s+/g, ' ').trim().slice(0, 100)};
        }"""
        )
        # ---- desktop floaters vs console text (grammar?) ----
        OUT["floaters_vs_console_text"] = pg.evaluate(
            r"""() => {
          const hero = document.querySelector('section');
          const win = [...hero.querySelectorAll('div')].find(d => (d.className+'').includes('rounded-[5px]'));
          const wR = win.getBoundingClientRect();
          const cards = [...hero.querySelectorAll('[aria-hidden="true"]')].filter(el => {
            const c = getComputedStyle(el);
            return c.position === 'absolute' && c.display !== 'none'
              && el.getBoundingClientRect().width > 60 && el.getBoundingClientRect().height > 30
              && el.textContent.trim().length > 2;
          });
          const leaves = [];
          const walk = (el) => {
            for (const c of el.children) walk(c);
            if (el.children.length) return;
            if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
            const r = el.getBoundingClientRect();
            if (r.width < 3 || r.height < 4) return;
            leaves.push({t: el.textContent.trim().slice(0, 26), r});
          };
          walk(win);
          const hits = [];
          for (const card of cards) {
            const cr = card.getBoundingClientRect();
            for (const l of leaves) {
              const ox = Math.min(cr.right, l.r.right) - Math.max(cr.left, l.r.left);
              const oy = Math.min(cr.bottom, l.r.bottom) - Math.max(cr.top, l.r.top);
              if (ox > 6 && oy > 4) hits.push({card: card.textContent.trim().slice(0, 20), text: l.t, ox: +ox.toFixed(0), oy: +oy.toFixed(0)});
            }
          }
          return {windowTop: +wR.top.toFixed(0), cards: cards.length, hits: hits.slice(0, 10)};
        }"""
        )
        ctx.close()

        # ---- trust object ancestors at 390 ----
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2500)
        y = pg.evaluate(
            """() => {
          const svg = document.querySelector('svg[aria-label*="trust scope"]');
          return svg.getBoundingClientRect().top + window.scrollY;
        }"""
        )
        pg.evaluate(f"window.scrollTo(0, {int(y - 100)})")
        pg.wait_for_timeout(900)
        OUT["trust_ancestors"] = pg.evaluate(
            r"""() => {
          const svg = document.querySelector('svg[aria-label*="trust scope"]');
          const r = svg.getBoundingClientRect();
          const chain = [];
          let cur = svg.parentElement;
          while (cur && chain.length < 7) {
            const cs = getComputedStyle(cur);
            const rr = cur.getBoundingClientRect();
            chain.push({tag: cur.tagName, cls: (cur.getAttribute('class') || '').slice(0, 34),
                        x: +rr.x.toFixed(0), w: +rr.width.toFixed(0), right: +rr.right.toFixed(0),
                        overflowX: cs.overflowX, overflow: cs.overflow});
            cur = cur.parentElement;
          }
          const hScroll = document.documentElement.scrollWidth;
          return {svg: {x: +r.x.toFixed(0), w: +r.width.toFixed(0), right: +r.right.toFixed(0)},
                  docScrollW: hScroll, viewportW: window.innerWidth, chain};
        }"""
        )
        ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_probe2.json", OUT)
    print(json.dumps(OUT, indent=1)[:3000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
