"""CHALLENGE probe 3 — drawer rows/notes (correct selector) · DeliverySurfaces
canon on engineering-teams (interactive tabs) · read-body h3 ramp on a guide.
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

        # ---- drawer ----
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        pg = ctx.new_page()
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2000)
        try:
            pg.click("button[aria-label='Open menu']", timeout=5000)
            pg.wait_for_timeout(900)
            OUT["drawer"] = pg.evaluate(
                r"""() => {
              const drawer = [...document.querySelectorAll('div')].find(d =>
                (d.getAttribute('class') || '').includes('lg:hidden') && getComputedStyle(d).position === 'fixed');
              if (!drawer) return {found: false};
              const links = [...drawer.querySelectorAll('a')].filter(a => a.getBoundingClientRect().height > 10);
              const rows = links.slice(0, 10).map(a => {
                const r = a.getBoundingClientRect();
                const note = a.querySelector('span');
                return {t: a.textContent.trim().split('\n')[0].slice(0, 22), h: +r.height.toFixed(0),
                        note: note ? note.textContent.trim().slice(0, 36) : null};
              });
              return {found: true, rowTotal: links.length,
                      noteEls: links.filter(a => a.querySelector('span')).length,
                      rows44: links.filter(a => a.getBoundingClientRect().height >= 44).length,
                      rows: rows};
            }"""
            )
            shot(pg, "ch_drawer-m390.png")
        except Exception as e:
            OUT["drawer_error"] = repr(e)[:200]
        ctx.close()

        # ---- DeliverySurfaces canon (engineering-teams, interactive) ----
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(BASE + "/solutions/engineering-teams", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2000)
        y = pg.evaluate(
            """() => {
          const el = [...document.querySelectorAll('h2')].find(h => h.textContent.includes('In the review. In the shell.'));
          return el ? el.getBoundingClientRect().top + window.scrollY : null;
        }"""
        )
        if y:
            pg.evaluate(f"window.scrollTo(0, {int(y - 100)})")
            pg.wait_for_timeout(1000)
        OUT["delivery"] = pg.evaluate(
            r"""() => {
          const t = document.body.textContent;
          return {has_9_1: t.includes('9.1'), has_82: t.includes('8.2'),
                  has_exports: /exports bucket/i.test(t),
                  has_open: t.includes('open · proof held'),
                  has_orders: t.includes('/api/v1/orders'),
                  shellText: (() => {
                    const pre = [...document.querySelectorAll('pre, code, div')].find(e => e.textContent.includes('F-002'));
                    return pre ? pre.textContent.replace(/\s+/g, ' ').slice(0, 200) : null;
                  })()};
        }"""
        )
        # click the tabs to surface the output
        try:
            tabs = pg.evaluate(
                """() => [...document.querySelectorAll('button')].filter(b => /shell|editor|review|list/i.test(b.textContent)).map(b => b.textContent.trim().slice(0, 16)).slice(0, 8)"""
            )
            OUT["delivery_tabs"] = tabs
            pg.evaluate(
                """() => {
              const btn = [...document.querySelectorAll('button')].find(b => b.textContent.trim().toLowerCase().includes('shell'));
              if (btn) btn.click();
            }"""
            )
            pg.wait_for_timeout(700)
            pg.evaluate(
                """() => {
              const chip = [...document.querySelectorAll('button')].find(b => b.textContent.trim() === 'harch findings list');
              if (chip) chip.click();
            }"""
            )
            pg.wait_for_timeout(700)
            OUT["delivery_after_click"] = pg.evaluate(
                r"""() => {
              const t = document.body.textContent;
              const f002 = t.indexOf('F-002');
              return {has_9_1: t.includes('9.1'), f002_ctx: f002 >= 0 ? t.slice(f002 - 10, f002 + 70).replace(/\s+/g, ' ') : null};
            }"""
            )
        except Exception as e:
            OUT["delivery_click_error"] = repr(e)[:200]
        ctx.close()

        # ---- read-body h3 ramp on guides ----
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        for g in ["/guides/ai-pentest-vendors", "/guides/continuous-pentesting"]:
            pg.goto(BASE + g, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(1600)
            r = pg.evaluate(
                """() => {
                  const body = document.querySelector('.read-body');
                  const h3 = body ? body.querySelector('h3') : null;
                  const sec = document.querySelector('.sec-title');
                  return {route: location.pathname,
                          h3FS: h3 ? getComputedStyle(h3).fontSize : null,
                          secFS: sec ? getComputedStyle(sec).fontSize : null,
                          bodyFS: body ? getComputedStyle(body.querySelector('p') || body).fontSize : null};
                }"""
            )
            if r["h3FS"]:
                OUT["guide_ramp"] = r
                break
        ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_probe3.json", OUT)
    print(json.dumps(OUT, indent=1)[:3500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
