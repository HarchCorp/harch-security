"""CHALLENGE 1 — desktop claims re-measured at 1440x900 on live prod.

A2-01 footers (/, /about) · B1-01/02 hero planes + floaters + shadows ·
B1-03/04 tonal shadow tokens + console chrome · A1-10 h1 measure ·
A1-04 ways-in breathing · A1-05 standards band + trust object ·
A1-01/B3-02 runs walk track/sticky/progress/pin · A1-03/B3-01 kill-chain
asymmetric header/stage/callouts · B3-05 canon numbers · docH.
"""
import json
import sys

sys.path.insert(0, "qa/chantier142/scripts")
from ch_common import BASE, ev_path, save, shot  # noqa: E402

from playwright.sync_api import sync_playwright  # noqa: E402

OUT = {}


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append("PAGEERR:" + str(e)[:120]))
        pg.on("console", lambda m: errs.append("CONSOLE:" + m.text[:120]) if m.type == "error" else None)
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)

        # ---- A2-01 footers on / and /about ----
        OUT["footers_home"] = pg.evaluate("document.querySelectorAll('footer').length")
        OUT["footers_home_ids"] = pg.evaluate(
            "[...document.querySelectorAll('footer')].map(f => f.getBoundingClientRect().height.toFixed(0))"
        )
        pg.goto(BASE + "/about", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(1500)
        OUT["footers_about"] = pg.evaluate("document.querySelectorAll('footer').length")
        pg.goto(BASE + "/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(2500)

        # ---- B1-01 hero planes; B1-02 floaters + shadow families ----
        OUT["hero"] = pg.evaluate(
            r"""() => {
          const hero = document.querySelector('section');
          const planes = [...hero.querySelectorAll(':scope > [aria-hidden="true"], :scope > div[aria-hidden="true"]')];
          const planesDiv = [...hero.children].filter(c => c.getAttribute && c.getAttribute('aria-hidden') === 'true' && c.tagName === 'DIV');
          // the window the floaters ride
          const win = [...hero.querySelectorAll('div')].find(d => (d.className+'').includes('rounded-[5px]'));
          const winR = win ? win.getBoundingClientRect() : null;
          // floaters: aria-hidden absolute elements in the window wrapper zone
          const floaters = [...hero.querySelectorAll('[aria-hidden="true"]')].filter(el => {
            const cs = getComputedStyle(el);
            if (cs.position !== 'absolute') return false;
            const r = el.getBoundingClientRect();
            return r.height > 18 && r.width > 60 && !el.className.toString().includes('pointer-events');
          }).map(el => {
            const cs = getComputedStyle(el);
            const r = el.getBoundingClientRect();
            return {z: cs.zIndex, w: +r.width.toFixed(0), h: +r.height.toFixed(0),
                    y: +r.top.toFixed(0), shadow: cs.boxShadow.slice(0, 150),
                    sample: el.textContent.trim().slice(0, 26)};
          });
          const zPlanes = [...new Set(floaters.map(f => String(f.z)))];
          const h1 = hero.querySelector('h1');
          // depth planes relative to the window: above its top edge, straddling, below
          const depthPlanes = new Set(floaters.map(f => {
            if (winR) {
              if (f.y + f.h < winR.top + 40) return 'above-window';
              if (f.y > winR.bottom - 90) return 'below-window';
              return 'on-window-edge';
            }
            return 'nowin';
          }));
          return {
            planeCount: planesDiv.length,
            planeStyles: planesDiv.map(d => (d.getAttribute('style') || '').slice(0, 60)),
            floaterCount: floaters.length,
            zPlanes,
            depthPlanes: [...depthPlanes],
            floaters,
            h1W: +h1.getBoundingClientRect().width.toFixed(1),
            h1FS: getComputedStyle(h1).fontSize,
            h1Lines: Math.round(h1.getBoundingClientRect().height / parseFloat(getComputedStyle(h1).lineHeight)),
          };
        }"""
        )

        # ---- B1-03/04 shadow tokens in production CSS ----
        css_urls = pg.evaluate(
            "[...document.querySelectorAll('link[rel=stylesheet]')].map(l => l.href)"
        )
        tokens = {}
        css_blob = ""
        for u in css_urls:
            try:
                css_blob += pg.evaluate("u => fetch(u).then(r => r.text())", u)
            except Exception:
                css_blob += ""
        for t in ["--sh-micro", "--sh-ring", "--sh-card", "--sh-lift", "--sh-window", "--sh-lit"]:
            tokens[t] = t + ":" in css_blob
        OUT["css_tokens"] = tokens
        OUT["css_urls"] = [u.rsplit("/", 1)[-1][:24] for u in css_urls]

        # ---- B1-03 console chrome: translucent border + inset lit edge ----
        OUT["console_chrome"] = pg.evaluate(
            r"""() => {
          const strip = [...document.querySelectorAll('div')].find(d => (d.className+'').includes('rounded-[5px]'));
          if (!strip) return null;
          const cs = getComputedStyle(strip);
          let translucent = 0, inset = 0;
          for (const el of strip.querySelectorAll('*')) {
            const e = getComputedStyle(el);
            const c = e.borderTopColor;
            if (c.startsWith('rgba') && !c.endsWith(', 0)') && !c.endsWith(', 1)')) translucent++;
            if (e.boxShadow.indexOf('inset') === 0 || e.boxShadow.includes(' inset') || /inset/.test(e.boxShadow)) inset++;
          }
          const tones = new Set();
          for (const el of strip.querySelectorAll('*')) {
            const bg = getComputedStyle(el).backgroundColor;
            if (bg && !bg.includes('0, 0, 0, 0') && bg !== 'transparent') tones.add(bg);
          }
          return {border: cs.borderColor, shadow: cs.boxShadow.slice(0, 120),
                  translucentBorders: translucent, insetShadows: inset,
                  distinctBgTones: tones.size, tones: [...tones].slice(0, 8)};
        }"""
        )

        # ---- A1-04 ways-in band breathing ----
        OUT["ways_in"] = pg.evaluate(
            r"""() => {
          const band = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('Three ways in'));
          if (!band) return {found: false};
          const inner = band.querySelector('.container-h');
          const cards = inner ? inner.lastElementChild : null;
          const bandR = band.getBoundingClientRect();
          // bottom of cards wrapper to bottom of section = the breathing room
          const cardsR = cards ? cards.getBoundingClientRect() : null;
          return {found: true,
                  bandBottomBreath: +(bandR.bottom - (cardsR ? cardsR.bottom : bandR.bottom)).toFixed(0),
                  bandH: +bandR.height.toFixed(0)};
        }"""
        )

        # ---- A1-05 standards band (about band): 2:1 grid + trust object ----
        OUT["standards"] = pg.evaluate(
            r"""() => {
          const sec = [...document.querySelectorAll('section')].find(s => s.querySelector('svg[aria-label*="trust scope"]'));
          if (!sec) return {found: false};
          const svg = sec.querySelector('svg[aria-label*="trust scope"]');
          const grid = [...sec.querySelectorAll('div')].find(d => (d.className+'').toString().includes('lg:grid-cols-'));
          const h3 = sec.querySelector('h3');
          const paras = [...sec.querySelectorAll('p')].filter(p => p.textContent.trim().length > 60);
          const svgR = svg.getBoundingClientRect();
          let cols = null;
          if (grid) {
            cols = getComputedStyle(grid).gridTemplateColumns;
          }
          return {found: true,
                  gridCols: cols,
                  svgW: +svgR.width.toFixed(0), svgH: +svgR.height.toFixed(0),
                  svgRatio: +(svgR.width / svgR.height).toFixed(3),
                  h3: h3 ? h3.textContent.trim().slice(0, 40) : null,
                  h3FS: h3 ? getComputedStyle(h3).fontSize : null,
                  bodyParas: paras.length,
                  svgInViewport: svgR.right <= window.innerWidth && svgR.left >= 0};
        }"""
        )

        # ---- A1-01/B3-02 the runs walk ----
        OUT["runs"] = pg.evaluate(
            r"""() => {
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          const stickyEl = [...runs.querySelectorAll('div')].find(d => getComputedStyle(d).position === 'sticky');
          const track = stickyEl ? stickyEl.parentElement : null;
          return {
            found: !!runs,
            trackH: track ? +track.getBoundingClientRect().height.toFixed(0) : null,
            trackClass: track ? (track.getAttribute('class') || '').slice(0, 60) : null,
            stickyH: stickyEl ? +stickyEl.getBoundingClientRect().height.toFixed(0) : null,
            stickyTop: stickyEl ? getComputedStyle(stickyEl).top : null,
          };
        }"""
        )
        # walk: recompute with the component's OWN progress formula
        walk_probe = pg.evaluate(
            r"""() => {
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          const stickyEl = [...runs.querySelectorAll('div')].find(d => getComputedStyle(d).position === 'sticky');
          const track = stickyEl.parentElement;
          const r = track.getBoundingClientRect();
          const vh = window.innerHeight;
          const start = vh * 0.6, end = -(r.height - vh * 0.4);
          const trackTopDoc = r.top + window.scrollY;
          const stepAt = (t) => Math.max(0, Math.min(4, Math.floor(t * 5)));
          const scrollForT = (t) => trackTopDoc - (start - t * (start - end));
          return {trackH: r.height, vh, start, end, span: start - end,
                  scrollFor: {t10: scrollForT(0.10), t50: scrollForT(0.50), t85: scrollForT(0.85)}};
        }"""
        )
        OUT["runs_walk_math"] = walk_probe
        walk = []
        for frac in [0.10, 0.50, 0.85]:
            y = int(walk_probe["scrollFor"]["t%d" % int(frac * 100)])
            pg.evaluate(f"window.scrollTo(0, {y})")
            pg.wait_for_timeout(500)
            act = pg.evaluate(
                """() => {
              const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
              const btn = [...runs.querySelectorAll('ol button')].find(b => b.getAttribute('aria-current') === 'step');
              return btn ? btn.textContent.trim().slice(0, 12) : null;
            }"""
            )
            walk.append({"progress": frac, "step": act})
        OUT["runs_walk"] = walk

        # click pin: click step 04, scroll to 85%, must stay 04
        pg.evaluate(
            """() => {
              const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
              const btns = [...runs.querySelectorAll('ol button')];
              btns[3].click();
            }"""
        )
        pg.wait_for_timeout(400)
        pg.evaluate(f"window.scrollTo(0, {int(walk_probe['scrollFor']['t85'])})")
        pg.wait_for_timeout(500)
        OUT["runs_pin"] = pg.evaluate(
            """() => {
          const runs = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('runs at every step'));
          const btn = [...runs.querySelectorAll('ol button')].find(b => b.getAttribute('aria-current') === 'step');
          const pinLabel = [...runs.querySelectorAll('ol li, ol p, ol span')].map(e => e.textContent).join(' ');
          return {stepAfterScrollTo85: btn ? btn.textContent.trim().slice(0, 12) : null,
                  pinLabel: pinLabel.includes('pinned')};
        }"""
        )
        shot(pg, "ch_runs-mid-d1440.png")

        # ---- A1-03/B3-01 kill-chain asymmetric header + stage + callouts ----
        pg.evaluate("window.scrollTo(0, 0)")
        pg.wait_for_timeout(600)
        OUT["kill_chain"] = pg.evaluate(
            r"""() => {
          const kc = [...document.querySelectorAll('section')].find(s => (s.querySelector('h2')||{}).textContent?.includes('story tells you how'));
          if (!kc) return {found: false};
          const h2 = kc.querySelector('h2');
          const para = [...kc.querySelectorAll('p')].find(p => p.textContent.includes('Most tools hand you a count'));
          const svg = kc.querySelector('svg[role="img"]') || kc.querySelector('svg');
          const h2R = h2.getBoundingClientRect();
          const paraR = para ? para.getBoundingClientRect() : null;
          const svgR = svg ? svg.getBoundingClientRect() : null;
          // callouts = the swapping row under the stage
          const calloutRow = [...kc.querySelectorAll('div')].find(d => d.className.toString().includes('grid') && d.querySelectorAll('button, div').length >= 3 && d.getBoundingClientRect().top > (svgR ? svgR.bottom : 0));
          const calloutR = calloutRow ? calloutRow.getBoundingClientRect() : null;
          // two-tone: second line span muted?
          const span = h2.querySelector('span');
          return {found: true,
                  h2W: +h2R.width.toFixed(0), h2H: +h2R.height.toFixed(0),
                  h2Lines: +(h2R.height / parseFloat(getComputedStyle(h2).lineHeight)).toFixed(2),
                  twoTone: span ? getComputedStyle(span).color : null,
                  paraW: paraR ? +paraR.width.toFixed(0) : null,
                  h2ParaGap: paraR ? +(paraR.left - h2R.right).toFixed(0) : null,
                  h2ParaOverlapY: paraR ? Math.min(h2R.bottom, paraR.bottom) - Math.max(h2R.top, paraR.top) : null,
                  stageW: svgR ? +svgR.width.toFixed(0) : null,
                  stageH: svgR ? +svgR.height.toFixed(0) : null,
                  calloutGap: (svgR && calloutR) ? +(calloutR.top - svgR.bottom).toFixed(0) : null,
                  calloutW: calloutR ? +calloutR.width.toFixed(0) : null};
        }"""
        )
        shot(pg, "ch_killchain-d1440.png")

        # ---- B3-05 canon numbers on the homepage ----
        OUT["canon"] = pg.evaluate(
            r"""() => {
          const t = document.body.textContent;
          const around = (needle, span) => {
            const i = t.indexOf(needle);
            return i < 0 ? null : t.slice(Math.max(0, i - span), i + needle.length + span).replace(/\\s+/g, ' ').trim();
          };
          return {
            exports_ctx: around('Exports', 90),
            has_9_1: t.includes('9.1'),
            code_ctx: around('Code', 60),
            open_findings_ctx: around('Open findings', 80),
            has_down_12_30d: /↓\\s?12/.test(t) && /30 day/.test(t.replace('30 days','30 day')),
            has_orders_id: t.includes('/api/v1/orders/:id'),
          };
        }"""
        )

        OUT["docH_desktop"] = pg.evaluate("document.documentElement.scrollHeight")
        OUT["errors_home"] = errs[:8]
        shot(pg, "ch_hero-d1440.png")
        ctx.close()
        browser.close()


def main():
    try:
        run()
    except Exception as e:
        OUT["fatal"] = repr(e)[:300]
    save("ch_desktop.json", OUT)
    print(json.dumps(OUT, indent=1)[:4000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
