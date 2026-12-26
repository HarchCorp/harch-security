"""C2 pass 2 — targeted drawer motion + menu content census.

Harch drawer: div.lg:hidden.fixed.inset-0 (translate-Y slide, 300ms).
Trident sheet: [class*=mSheet] (clip-path reveal, 380ms) + z-49 scrim.
rAF samplers record transform/clip-path/backgroundColor through open+close;
menu link census (text, tap height); tap link -> nav; real back behavior.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_tap, ev_path, dump, goto)
from playwright.sync_api import sync_playwright

SAMPLER2_JS = r"""
(arg) => {
  window.__c2m = [];
  const {sel, key} = arg;
  const el = document.querySelector(sel);
  if (!el) return 'no-el';
  const t0 = performance.now();
  const rec = () => {
    const cs = getComputedStyle(el);
    const o = {t: Math.round(performance.now() - t0)};
    o[key] = key === 'bg' ? cs.backgroundColor : (key === 'clip' ? cs.clipPath : cs.transform);
    window.__c2m.push(o);
    if (performance.now() - t0 < 1300) requestAnimationFrame(rec);
  };
  requestAnimationFrame(rec);
  return 'ok';
}
"""
READ = "() => window.__c2m || []"

MENU_CENSUS_JS = r"""
(sel) => {
  const el = document.querySelector(sel);
  if (!el) return null;
  const links = [...el.querySelectorAll('a, button')].map(a => {
    const r = a.getBoundingClientRect();
    return {text: (a.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 60),
            h: Math.round(r.height), w: Math.round(r.width),
            hasNote: !!a.querySelector('p, span[class*=note], span[class*=desc]')};
  });
  const elr = el.getBoundingClientRect();
  return {links, count: links.length,
          sheetH: Math.round(elr.height),
          scrollable: el.scrollHeight > el.clientHeight + 4,
          groups: [...el.querySelectorAll('p, [class*=label], [class*=kicker]')]
                   .map(p => (p.textContent || '').trim().slice(0, 40))
                   .filter(Boolean).slice(0, 12)};
}
"""

SITE_SEL = {
    "harch": {
        "drawer": "div.lg\\:hidden.fixed.inset-0",   # escape for querySelector
        "key": "transform", "drawer_alt": "div.lg\\:hidden.fixed",
    },
    "trident": {
        "drawer": "[class*='mSheet']", "key": "clip",
        "scrim": "div.pointer-events-none.fixed.inset-0",
    },
}


def probe(browser, site, w, h):
    out = {"site": site, "vp": f"{w}x{h}"}
    ctx = mobile_context(browser, w, h)
    page = ctx.new_page()
    sess = cdp(page)
    # start on an interior route so back-history is real
    goto(page, site, "/writing" if site == "harch" else "/blog")
    page.goto(__import__("c2_common", fromlist=["SITES"]).SITES[site] + "/",
              wait_until="domcontentloaded")
    page.wait_for_timeout(2200)

    # find toggle
    btn = page.query_selector('button[aria-label*="menu" i], button[aria-label*="navigation" i]')
    br = btn.bounding_box()
    out["toggle"] = {"w": round(br["width"]), "h": round(br["height"]),
                     "label": btn.get_attribute("aria-label")}

    sel = SITE_SEL[site]["drawer"]
    key = SITE_SEL[site]["key"]

    # OPEN with sampler on the drawer (+ scrim for trident)
    page.evaluate(SAMPLER2_JS, {"sel": sel, "key": key})
    if site == "trident":
        page.evaluate(SAMPLER2_JS, {"sel": SITE_SEL[site]["scrim"], "key": "bg"})
    touch_tap(sess, br["x"] + br["width"] / 2, br["y"] + br["height"] / 2, 90)
    page.wait_for_timeout(1000)
    out["openSamples"] = page.evaluate(READ)[:36]
    page.screenshot(path=ev_path(f"c2-menu2-{site}-{w}x{h}-open.png"))

    # census
    out["menuCensus"] = page.evaluate(MENU_CENSUS_JS, sel)

    # CLOSE with sampler
    page.evaluate(SAMPLER2_JS, {"sel": sel, "key": key})
    if site == "trident":
        page.evaluate(SAMPLER2_JS, {"sel": SITE_SEL[site]["scrim"], "key": "bg"})
    touch_tap(sess, br["x"] + br["width"] / 2, br["y"] + br["height"] / 2, 90)
    page.wait_for_timeout(1000)
    out["closeSamples"] = page.evaluate(READ)[:36]

    # reopen, tap first non-current link, verify nav, back
    touch_tap(sess, br["x"] + br["width"] / 2, br["y"] + br["height"] / 2, 90)
    page.wait_for_timeout(800)
    links = page.query_selector_all(f"{sel} a[href]")
    target = None
    for l in links:
        hr = l.get_attribute("href")
        if hr and hr not in ("/", ""):
            target = l
            break
    if target:
        tr = target.bounding_box()
        out["tappedLink"] = {"text": (target.inner_text() or "").strip()[:40],
                             "h": round(tr["height"])}
        touch_tap(sess, tr["x"] + tr["width"] / 2, tr["y"] + tr["height"] / 2, 90)
        page.wait_for_timeout(2600)
        out["afterNav"] = {"url": page.url}
        page.screenshot(path=ev_path(f"c2-menu2-{site}-{w}x{h}-after-nav.png"))
        page.go_back(wait_until="domcontentloaded")
        page.wait_for_timeout(1800)
        out["afterBack"] = {"url": page.url,
                            "menuState": page.evaluate(
            "sel => {const p = document.querySelector(sel);"
            "return p ? getComputedStyle(p).visibility + '/' + getComputedStyle(p).transform + '/cls=' + p.className.slice(-60) : 'gone';}",
            sel),
                            "toggleExpanded": page.evaluate(
            "() => {const b = document.querySelector('button[aria-label*=menu i]'); return b ? b.getAttribute('aria-expanded') : null;}")}
        page.screenshot(path=ev_path(f"c2-menu2-{site}-{w}x{h}-after-back.png"))
    ctx.close()
    return out


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site in ("harch", "trident"):
            for (w, h) in ((390, 844), (320, 568)):
                try:
                    r = probe(browser, site, w, h)
                    res.append(r)
                    print(f"OK {site} {w}x{h} links={(r.get('menuCensus') or {}).get('count')}")
                except Exception as e:
                    import traceback
                    traceback.print_exc()
                    res.append({"site": site, "vp": f"{w}x{h}", "error": str(e)})
        browser.close()
    dump("c2-menu2-summary.json", res)


if __name__ == "__main__":
    main()
