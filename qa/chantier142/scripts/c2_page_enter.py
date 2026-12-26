"""C2 — page-enter / app-like transition + sticky header probe (390x844).

Per site: tap an in-page link to an interior route; frames at t+150/450ms;
document.getAnimations() census at load, after enter, and after go_back
(enter choreography: count, durations, target classes). Sticky header
behavior across a down/up scroll walk. Evidence: c2-enter-*.png/.json.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_tap, ev_path, dump, goto)
from playwright.sync_api import sync_playwright

ANIMS_JS = r"""
() => {
  const out = [];
  for (const a of document.getAnimations()) {
    try {
      const t = a.effect && a.effect.target;
      const tim = a.effect.getTiming();
      const kf = a.effect.getKeyframes ? a.effect.getKeyframes() : [];
      const props = [...new Set(kf.flatMap(k =>
        Object.keys(k).filter(x => !['offset','easing','composite']
          .includes(x))))].slice(0, 6);
      out.push({kind: a.constructor.name.replace('Animation',''),
                dur: tim.duration, delay: tim.delay,
                iterations: tim.iterations, fill: tim.fill,
                playState: a.playState,
                target: t ? (t.tagName + '.' +
                  (typeof t.className === 'string' ? t.className : ''))
                  .slice(0, 60) : null,
                props});
    } catch (e) {}
    if (out.length > 60) break;
  }
  return {url: location.href, total: out.length, anims: out};
}
"""

LINK_JS = r"""
(want) => {
  const links = [...document.querySelectorAll('a[href]')];
  const vis = links.filter(a => {
    const r = a.getBoundingClientRect();
    return a.href.includes(want) && r.height > 20 &&
           r.y > 40 && r.y < innerHeight - 60 &&
           !a.closest('[inert]') &&
           getComputedStyle(a).visibility !== 'hidden';
  });
  const hit = vis[0] || links.find(a => a.href.includes(want) &&
                                       !a.closest('[inert]'));
  if (!hit) return null;
  const r = hit.getBoundingClientRect();
  return {text: (hit.textContent || '').trim().slice(0, 30),
          x: r.x + r.width / 2, y: r.y + r.height / 2,
          h: Math.round(r.height), inFold: vis.length > 0};
}
"""

HEADER_JS = r"""
() => {
  const b = document.querySelector('button[aria-label*=menu i]');
  const h = document.querySelector('header') ||
            (b ? b.closest('header,nav,div') : null) ||
            document.querySelector('[class*=header-module__]');
  if (!h) return null;
  const r = h.getBoundingClientRect();
  return {y: Math.round(r.y), h: Math.round(r.height),
          tone: h.getAttribute('data-tone'),
          vis: r.height > 0 && r.height < 200 &&
               getComputedStyle(h).display !== 'none'};
}
"""


def probe(browser, site, target_route):
    out = {"site": site, "vp": "390x844", "to": target_route}
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page(); sess = cdp(page)
    # prime history so go_back has a real previous entry
    page.goto("https://" + ("harchsecurity.tech/writing" if site == "harch"
                            else "trident.security/blog"),
              wait_until="domcontentloaded")
    page.wait_for_timeout(600)
    goto(page, site, "/")

    out["animAtLoad"] = page.evaluate(ANIMS_JS)
    out["headerAtTop"] = page.evaluate(HEADER_JS)

    # ---- sticky header walk: down 600, down 1400, up 600
    hdr = []
    for y in (600, 1400, 600, 0):
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(450)
        hdr.append({"y": y, "hdr": page.evaluate(HEADER_JS)})
    out["headerWalk"] = hdr

    # ---- tap link to interior route (scroll it into the fold first)
    link = page.evaluate(LINK_JS, target_route)
    out["tappedLink"] = link
    if not link:
        ctx.close(); return out
    if not link.get("inFold"):
        page.evaluate(
            "want => {const a = [...document.querySelectorAll('a[href]')]"
            ".find(a => a.href.includes(want) && !a.closest('[inert]'));"
            "a && a.scrollIntoView({block: 'center'});}", target_route)
        page.wait_for_timeout(700)
        link = page.evaluate(LINK_JS, target_route)
        out["tappedLink"] = link
    # rest frame right before tap (fold state)
    page.screenshot(path=ev_path(f"c2-enter-{site}-before.png"))
    touch_tap(sess, link["x"], link["y"], 90)
    page.wait_for_timeout(150)
    page.screenshot(path=ev_path(f"c2-enter-{site}-t150.png"))
    out["stateT150"] = {
        "url": page.url,
        "animCount": page.evaluate("() => document.getAnimations().length"),
        "mainOpacity": page.evaluate(
            "() => {const m = document.querySelector('main') || document.body;"
            "return getComputedStyle(m).opacity;}")}
    page.wait_for_timeout(300)
    page.screenshot(path=ev_path(f"c2-enter-{site}-t450.png"))
    out["animAfterEnter"] = page.evaluate(ANIMS_JS)
    out["stateT450"] = {
        "url": page.url,
        "animCount": page.evaluate("() => document.getAnimations().length")}

    # ---- back behavior
    page.go_back(wait_until="domcontentloaded")
    page.wait_for_timeout(400)
    page.screenshot(path=ev_path(f"c2-enter-{site}-back-t400.png"))
    out["backT400"] = {
        "url": page.url, "scrollY": page.evaluate("window.scrollY"),
        "animCount": page.evaluate("() => document.getAnimations().length")}
    page.wait_for_timeout(1200)
    out["backSettled"] = {
        "url": page.url, "scrollY": page.evaluate("window.scrollY"),
        "animCensus": page.evaluate(ANIMS_JS)}
    ctx.close()
    return out


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site, route in (("harch", "/how-it-works"),
                            ("trident", "/products/")):
            try:
                r = probe(browser, site, route)
                res.append(r)
                print(f"OK {site}: loadAnims={r['animAtLoad']['total']} "
                      f"enterAnims={r['animAfterEnter']['total']} "
                      f"backAnims={r['backSettled']['animCensus']['total']} "
                      f"backScrollY={r['backSettled']['scrollY']}")
            except Exception as e:
                import traceback; traceback.print_exc()
        browser.close()
    dump("c2-enter-summary.json", res)


if __name__ == "__main__":
    main()
