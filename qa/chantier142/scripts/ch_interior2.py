"""CHALLENGE 3b — corrected probes for the interior claims that the first
pass measured with the wrong selector.

A1-06/A1-12 two-tone check (h1 own color vs accent span) · A3-01
.read-body 19px/600px + A3-03 ramp (sec-title, h3) · A3-02 PixelBands on
/how-it-works (viewBox match) · C1-01 accordion hover on home · C1-02
writing-card zoom · C2-01/C2-03 drawer rows 44px + notes · B3-05 canon on
the mock-bearing routes.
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

        # ---- two-tone heroes (h1 vs accent span) ----
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        heroes = {}
        for r in ["/solutions/enterprise", "/solutions/startups",
                  "/solutions/security-teams", "/solutions/engineering-teams"]:
            pg.goto(BASE + r, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(1500)
            heroes[r] = pg.evaluate(
                r"""() => {
              const h1 = document.querySelector('h1');
              if (!h1) return {found: false};
              const cs = getComputedStyle(h1);
              const span = h1.querySelector('span');
              const spanCs = span ? getComputedStyle(span) : null;
              const rect = h1.getBoundingClientRect();
              return {fs: cs.fontSize, lines: Math.round(rect.height / parseFloat(cs.lineHeight)),
                      w: +rect.width.toFixed(0),
                      mainColor: cs.color,
                      accentColor: spanCs ? spanCs.color : null,
                      twoTone: spanCs ? spanCs.color !== cs.color : false};
            }"""
            )
        OUT["solution_heroes"] = heroes
        ctx.close()

        # ---- A3 reading room ----
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + "/writing/the-offensive-turn", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2200)
        pg.evaluate("window.scrollTo(0, 900)")
        pg.wait_for_timeout(700)
        OUT["reading"] = pg.evaluate(
            r"""() => {
          const body = document.querySelector('.read-body');
          const p = body ? body.querySelector('p') : null;
          const h1 = document.querySelector('h1');
          const sec = document.querySelector('.sec-title');
          const h3 = body ? body.querySelector('h3') : null;
          return {
            readBodyFS: p ? getComputedStyle(p).fontSize : null,
            readBodyLH: p ? getComputedStyle(p).lineHeight : null,
            readBodyMeasure: p ? +p.getBoundingClientRect().width.toFixed(0) : null,
            readBodyMaxW: body ? getComputedStyle(body).maxWidth : null,
            h1FS: h1 ? getComputedStyle(h1).fontSize : null,
            secTitleFS: sec ? getComputedStyle(sec).fontSize : null,
            h3FS: h3 ? getComputedStyle(h3).fontSize : null,
          };
        }"""
        )
        # C1-02: writing-card zoom duration on /writing
        pg.goto(BASE + "/writing", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(1800)
        OUT["writing_cards"] = pg.evaluate(
            r"""() => {
          const cards = [...document.querySelectorAll('a')].filter(a => a.href.includes('/writing/'));
          return cards.slice(0, 6).map(a => {
            const cs = getComputedStyle(a);
            return {t: a.textContent.trim().slice(0, 24), dur: cs.transitionDuration,
                    prop: cs.transitionProperty.slice(0, 60)};
          });
        }"""
        )
        ctx.close()

        # ---- A3-02: PixelBands on /how-it-works ----
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + "/how-it-works", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(1800)
        OUT["hiw_bands"] = pg.evaluate(
            r"""() => {
          const bands = [...document.querySelectorAll('svg')].filter(s => {
            const vb = s.getAttribute('viewBox') || '';
            return vb.startsWith('-1920 0 5280 80') || vb.startsWith('0 0 4096 64');
          }).map(s => {
            const r = s.getBoundingClientRect();
            return {vb: s.getAttribute('viewBox'), w: +r.width.toFixed(0), h: +r.height.toFixed(0)};
          });
          return {count: bands.length, bands};
        }"""
        )
        ctx.close()

        # ---- C1-01 accordion hover on home (390 + 1440) ----
        for vw, vh, tag in [(390, 844, "m"), (1440, 900, "d")]:
            ctx = browser.new_context(viewport={"width": vw, "height": vh})
            pg = ctx.new_page()
            pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(2500)
            y = pg.evaluate(
                """() => {
              const runs = [...document.querySelectorAll('section')].find(s => s.querySelector('h2') && s.querySelector('h2').textContent.includes('runs at every step'));
              return runs.getBoundingClientRect().top + window.scrollY;
            }"""
            )
            pg.evaluate(f"window.scrollTo(0, {int(y)})")
            pg.wait_for_timeout(900)
            OUT[f"accordion_{tag}"] = pg.evaluate(
                r"""() => {
              const runs = [...document.querySelectorAll('section')].find(s => s.querySelector('h2') && s.querySelector('h2').textContent.includes('runs at every step'));
              const rows = [...runs.querySelectorAll('button[aria-expanded]')];
              const anyRow = rows[0];
              const icon = anyRow ? anyRow.querySelector('svg') : null;
              const iconSpan = icon ? icon.parentElement : null;
              return {rows: rows.length,
                      rowTransition: anyRow ? getComputedStyle(anyRow).transitionDuration + ' / ' + getComputedStyle(anyRow).transitionProperty.slice(0, 40) : null,
                      rowHoverOpacity: anyRow ? getComputedStyle(anyRow).opacity : null,
                      iconRotateTransition: iconSpan ? getComputedStyle(iconSpan).transitionDuration + ' / ' + getComputedStyle(iconSpan).transitionProperty : null,
                      iconRotateClass: iconSpan ? iconSpan.className : null};
            }"""
            )
            ctx.close()

        # ---- C2 drawer: open via the menu button, measure rows + notes ----
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2000)
        try:
            pg.click("button[aria-label='Open menu']", timeout=5000)
            pg.wait_for_timeout(800)
            OUT["drawer"] = pg.evaluate(
                r"""() => {
              const drawer = document.querySelector('div.lg:hidden.fixed');
              if (!drawer) return {found: false};
              const links = [...drawer.querySelectorAll('a')].filter(a => a.getBoundingClientRect().height > 10);
              const rows = links.map(a => {
                const r = a.getBoundingClientRect();
                const note = a.querySelector('span');
                return {t: a.textContent.trim().split('\n')[0].slice(0, 20), h: +r.height.toFixed(0),
                        note: note ? note.textContent.trim().slice(0, 34) : null};
              });
              const noteCount = links.filter(a => a.querySelector('span')).length;
              const tall44 = links.filter(a => a.getBoundingClientRect().height >= 44).length;
              return {found: true, rows: rows.slice(0, 10), rowTotal: links.length,
                      noteEls: noteCount, rows44px: tall44};
            }"""
            )
            shot(pg, "ch_drawer-m390.png")
        except Exception as e:
            OUT["drawer_error"] = repr(e)[:200]
        ctx.close()

        # ---- B3-05 canon on the mock-bearing routes ----
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        canon = {}
        for r in ["/", "/solutions/engineering-teams", "/solutions/enterprise"]:
            pg.goto(BASE + r, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(1600)
            canon[r] = pg.evaluate(
                r"""() => {
                  const t = document.body.textContent;
                  const ctx = (needle, before) => {
                    const i = t.indexOf(needle);
                    if (i < 0) return null;
                    return t.slice(Math.max(0, i - before), i + 60).replace(/\s+/g, ' ').trim();
                  };
                  return {
                    nine_one: t.includes('9.1'),
                    exports: ctx('Exports', 40) || ctx('exports bucket', 40),
                    code04: /Code\s*04|04\s*watched|04\s*repos/.test(t),
                    findings02: /02\s*open|open findings\s*02|Findings\s*02/.test(t),
                    down12: t.includes('↓ 12') || t.includes('↓12'),
                    orders: t.includes('/api/v1/orders'),
                  };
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
    save("ch_interior2.json", OUT)
    print(json.dumps(OUT, indent=1)[:5000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
