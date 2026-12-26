"""CHALLENGE 3 — interior-route claims on live prod.

A1-06/A1-12 paired solutions heroes (48px two-tone, ≤4 lines) ·
A3-01/02/03 reading type 19px @600px + article ramp + /how-it-works
PixelBands · C1-01/02/03 accordion hover, 0.5s underline, press states ·
C2-01 44px nav targets · C2-03 drawer notes · B3-05 canon coherence
across routes.
"""
import json
import sys

sys.path.insert(0, "qa/chantier142/scripts")
from ch_common import BASE, save, shot  # noqa: E402

from playwright.sync_api import sync_playwright  # noqa: E402

OUT = {}

SOLUTIONS = ["/solutions/enterprise", "/solutions/startups",
             "/solutions/security-teams", "/solutions/engineering-teams"]
ARTICLE = "/writing/the-offensive-turn"


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()

        # ---------- A1-06/A1-12 paired solutions heroes ----------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        heroes = {}
        for r in SOLUTIONS:
            pg.goto(BASE + r, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(1600)
            heroes[r] = pg.evaluate(
                r"""() => {
              const h1 = document.querySelector('h1');
              if (!h1) return {found: false};
              const cs = getComputedStyle(h1);
              const rect = h1.getBoundingClientRect();
              const lines = Math.round(rect.height / parseFloat(cs.lineHeight));
              const spans = [...h1.querySelectorAll('span')];
              const colors = spans.length > 1 ?
                spans.map(s => getComputedStyle(s).color) : [cs.color];
              const twoTone = new Set(colors).size > 1;
              return {found: true, fs: cs.fontSize, lines, twoTone,
                      w: +rect.width.toFixed(0),
                      text: h1.textContent.trim().slice(0, 60)};
            }"""
            )
        OUT["solution_heroes"] = heroes
        ctx.close()

        # ---------- A3-01/03 article reading type + ramp ----------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + ARTICLE, wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2200)
        pg.evaluate("window.scrollTo(0, 800)")
        pg.wait_for_timeout(800)
        OUT["article"] = pg.evaluate(
            r"""() => {
              const art = document.querySelector('article') || document.querySelector('main');
              if (!art) return {found: false};
              // first substantial paragraph after the h1
              const h1 = document.querySelector('h1');
              const para = [...document.querySelectorAll('p')].find(pp => {
                const cs = getComputedStyle(pp);
                const r = pp.getBoundingClientRect();
                return r.width > 400 && pp.textContent.trim().length > 120 && cs.fontSize !== '0.75rem';
              });
              const cs = para ? getComputedStyle(para) : null;
              const r = para ? para.getBoundingClientRect() : null;
              const h2 = document.querySelector('h2');
              const h3 = document.querySelector('h3');
              // the reading measure: width of the paragraph column
              return {found: true,
                      bodyFS: cs ? cs.fontSize : null,
                      bodyMeasure: r ? +r.width.toFixed(0) : null,
                      bodyLH: cs ? cs.lineHeight : null,
                      h1FS: h1 ? getComputedStyle(h1).fontSize : null,
                      h2FS: h2 ? getComputedStyle(h2).fontSize : null,
                      h3FS: h3 ? getComputedStyle(h3).fontSize : null,
                      paraSample: para ? para.textContent.trim().slice(0, 40) : null};
            }"""
        )
        shot(pg, "ch_article-d1440.png")
        ctx.close()

        # ---------- A3-02 /how-it-works PixelBands ----------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + "/how-it-works", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(1800)
        OUT["how_it_works"] = pg.evaluate(
            r"""() => {
          // PixelBand renders an svg dither band; count seam svgs outside mocks
          const bands = [...document.querySelectorAll('svg')].filter(s => {
            const vb = s.getAttribute('viewBox') || '';
            return /0 0 (2|4|6|8)?\d+ 1?6\d/.test(vb) || (s.getAttribute('class') || '').includes('band');
          });
          // fallback: count full-bleed strip divs with a brick pattern
          const allSvg = document.querySelectorAll('svg').length;
          return {candidateBands: bands.length, svgTotal: allSvg,
                  viewBoxes: [...document.querySelectorAll('svg')].map(s => s.getAttribute('viewBox')).filter(v => v && v.endsWith('160') || v && / \d+$/.test(v) && v.split(' ')[3] === '160').slice(0, 10)};
        }"""
        )
        OUT["how_it_works_bands"] = pg.evaluate(
            r"""() => {
          // the PixelBand component: an svg 100% x 160 with pixel bricks — find by aspect
          const out = [];
          for (const s of document.querySelectorAll('svg')) {
            const r = s.getBoundingClientRect();
            const vb = (s.getAttribute('viewBox') || '');
            if (r.width > window.innerWidth * 0.9 && r.height > 80 && r.height < 220 && s.querySelectorAll('rect').length > 8) {
              out.push({w: +r.width.toFixed(0), h: +r.height.toFixed(0), rects: s.querySelectorAll('rect').length, vb});
            }
          }
          return out;
        }"""
        )
        shot(pg, "ch_howitworks-d1440.png")
        ctx.close()

        # ---------- C1 interactions (guides page has accordions) ----------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + "/guides", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(1800)
        OUT["accordion"] = pg.evaluate(
            r"""() => {
          // C1-01: accordion hover — rows with bg transition
          const rows = [...document.querySelectorAll('button[aria-expanded], .acc-panel, details')];
          const withTransition = rows.filter(el => {
            const cs = getComputedStyle(el);
            return cs.transitionDuration !== '0s' && cs.transitionProperty !== 'none';
          }).length;
          const anyRotate = [...document.querySelectorAll('svg')].filter(s => {
            const p = s.parentElement;
            return p && (p.className + '').includes('rotate') ;
          }).length;
          return {rows: rows.length, withTransition, anyRotate};
        }"""
        )
        # 0.5s underline: hover a nav link and read computed transition on the underline element
        OUT["nav_link_grammar"] = pg.evaluate(
            r"""() => {
          // header nav links
          const links = [...document.querySelectorAll('header a, nav a')].filter(a => a.getBoundingClientRect().width > 20);
          const sample = links.slice(0, 6).map(a => {
            const cs = getComputedStyle(a);
            return {text: a.textContent.trim().slice(0, 18), dur: cs.transitionDuration,
                    prop: cs.transitionProperty, ul: cs.textDecorationLine,
                    ulColor: cs.textDecorationColor};
          });
          return {count: links.length, sample};
        }"""
        )
        # C1-03 press states: count elements with :active rules in prod CSS
        css_urls = pg.evaluate("[...document.querySelectorAll('link[rel=stylesheet]')].map(l => l.href)")
        blob = ""
        for u in css_urls:
            try:
                blob += pg.evaluate("u => fetch(u).then(r => r.text())", u)
            except Exception:
                pass
        OUT["press_states"] = {
            "active_rules": blob.count(":active"),
            "scale_rules": blob.count("scale(") if "scale(" in blob else blob.count("scale-98") ,
            "duration_500": blob.count(".5s") + blob.count("500ms"),
        }
        ctx.close()

        # ---------- C2: 44px nav targets + drawer notes (mobile) ----------
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2000)
        OUT["nav_mobile"] = pg.evaluate(
            r"""() => {
          const btn = document.querySelector('button[aria-label]');
          return {toggleH: btn ? +btn.getBoundingClientRect().height.toFixed(0) : null};
        }"""
        )
        # open the drawer
        try:
            pg.click("button[aria-label]")
            pg.wait_for_timeout(900)
            OUT["drawer"] = pg.evaluate(
                r"""() => {
              const drawer = document.querySelector('[role="dialog"], nav');
              const links = drawer ? [...drawer.querySelectorAll('a')].filter(a => a.getBoundingClientRect().height > 5) : [];
              const sample = links.slice(0, 8).map(a => {
                const r = a.getBoundingClientRect();
                return {t: a.textContent.trim().slice(0, 22), h: +r.height.toFixed(0),
                        note: (a.querySelector('p, span:last-child')||{}).textContent?.trim().slice(0, 30) || null};
              });
              // note subtext: paragraphs inside drawer links
              const notes = drawer ? drawer.querySelectorAll('a p, a .text-small, a span[class*="muted"]').length : 0;
              return {rows: links.length, sample, noteEls: notes,
                      rowsH: links.map(l => +l.getBoundingClientRect().height.toFixed(0)).slice(0, 12)};
            }"""
            )
            shot(pg, "ch_drawer-m390.png")
        except Exception as e:
            OUT["drawer_error"] = repr(e)[:150]
        ctx.close()

        # ---------- B3-05 canon coherence across routes ----------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        canon = {}
        for r in ["/platform", "/solutions/enterprise", "/how-it-works"]:
            pg.goto(BASE + r, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(1400)
            canon[r] = pg.evaluate(
                r"""() => {
                  const t = document.body.textContent;
                  const around = (n, s) => { const i = t.indexOf(n); return i < 0 ? null : t.slice(Math.max(0, i - s), i + n.length + s).replace(/\s+/g, ' ').trim(); };
                  return {code: around('Code', 40), nineone: t.includes('9.1'),
                          findings: around('open findings', 60) || around('Open findings', 60),
                          down12: /↓\s?12/.test(t)};
                }"""
            )
        OUT["canon_routes"] = canon
        ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_interior.json", OUT)
    print(json.dumps(OUT, indent=1)[:5000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
