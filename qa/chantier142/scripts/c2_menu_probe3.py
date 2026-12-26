"""C2 pass 3 — precise drawer motion profiles.

Harch: drawer uses the CSS `translate` property (TW4) — sample cs.translate
through open/close; also the hamburger bars' morph (transform per bar).
Trident: mSheet clip-path through open + scrim opacity + a menu link's own
entrance (transform/opacity) to detect staggered item reveals.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_tap, ev_path, dump, goto)
from playwright.sync_api import sync_playwright

SAMPLER3_JS = r"""
(arg) => {
  window.__c2p3 = [];
  const {targets} = arg;  // [{sel, key}]
  const els = targets.map(t => ({el: document.querySelector(t.sel), key: t.key}));
  if (els.some(e => !e.el)) return 'no-el:' + targets.map(t=>t.sel).join('|');
  const t0 = performance.now();
  const rec = () => {
    const o = {t: Math.round(performance.now() - t0)};
    for (const {el, key} of els) {
      const cs = getComputedStyle(el);
      o[key] = key === 'clip' ? cs.clipPath :
               key === 'translate' ? cs.translate :
               key === 'opacity' ? cs.opacity :
               key === 'bg' ? cs.backgroundColor : cs.transform;
    }
    window.__c2p3.push(o);
    if (performance.now() - t0 < 900) requestAnimationFrame(rec);
  };
  requestAnimationFrame(rec);
  return 'ok';
}
"""
READ3 = "() => window.__c2p3 || []"


def harch(browser):
    out = {"site": "harch", "vp": "390x844"}
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page(); sess = cdp(page)
    goto(page, "harch", "/")
    btn = page.query_selector('button[aria-label*="menu" i]')
    br = btn.bounding_box()
    drawer = "div.lg\\:hidden.fixed.inset-0"
    # sample drawer translate + first bar transform + second bar opacity
    res = page.evaluate(SAMPLER3_JS, {"targets": [
        {"sel": drawer, "key": "translate"},
        {"sel": "div.lg\\:hidden.fixed.inset-0 + button span.nav-bar, button span.nav-bar", "key": "transform"},
        {"sel": "button span.nav-bar:nth-child(2)", "key": "opacity"},
    ]})
    out["samplerInstall"] = res
    touch_tap(sess, br["x"] + 20, br["y"] + 20, 90)
    page.wait_for_timeout(800)
    out["openSamples"] = page.evaluate(READ3)
    out["drawerTransition"] = page.evaluate(
        "() => {const d = document.querySelector('div.lg\\\\:hidden.fixed.inset-0');"
        "const cs = getComputedStyle(d); return {dur: cs.transitionDuration,"
        " ease: cs.transitionTimingFunction, prop: cs.transitionProperty};}")
    page.evaluate(SAMPLER3_JS, {"targets": [
        {"sel": drawer, "key": "translate"},
        {"sel": "button span.nav-bar:nth-child(1)", "key": "transform"},
        {"sel": "button span.nav-bar:nth-child(2)", "key": "opacity"},
    ]})
    touch_tap(sess, br["x"] + 20, br["y"] + 20, 90)
    page.wait_for_timeout(800)
    out["closeSamples"] = page.evaluate(READ3)
    ctx.close()
    return out


def trident(browser):
    out = {"site": "trident", "vp": "390x844"}
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page(); sess = cdp(page)
    goto(page, "trident", "/")
    btn = page.query_selector('button[aria-label*="menu" i]')
    br = btn.bounding_box()
    page.evaluate(SAMPLER3_JS, {"targets": [
        {"sel": "[class*='mSheet']", "key": "clip"},
        {"sel": "div.pointer-events-none.fixed.inset-0", "key": "opacity"},
    ]})
    touch_tap(sess, br["x"] + 22, br["y"] + 22, 90)
    page.wait_for_timeout(800)
    out["openSamples"] = page.evaluate(READ3)
    out["sheetTransition"] = page.evaluate(
        "() => {const d = document.querySelector('[class*=mSheet]');"
        "const cs = getComputedStyle(d); return {dur: cs.transitionDuration,"
        " ease: cs.transitionTimingFunction, prop: cs.transitionProperty};}")
    # link entrance: sample one deep menu link's transform+opacity on 2nd open
    page.evaluate(SAMPLER3_JS, {"targets": [{"sel": "[class*='mSheet']", "key": "clip"}]})
    touch_tap(sess, br["x"] + 22, br["y"] + 22, 90)
    page.wait_for_timeout(700)
    link_sel = page.evaluate(
        "() => {const ls = document.querySelectorAll('[class*=mSheet] a');"
        "if (!ls.length) return null; ls[Math.min(6, ls.length-1)].setAttribute('data-c2-link','');"
        "return ls.length;}")
    out["menuLinkCount"] = link_sel
    # close then open again, sampling the link itself
    touch_tap(sess, br["x"] + 22, br["y"] + 22, 90)
    page.wait_for_timeout(700)
    page.evaluate(SAMPLER3_JS, {"targets": [
        {"sel": "[data-c2-link]", "key": "opacity"},
        {"sel": "[data-c2-link]", "key": "transform"},
    ]})
    touch_tap(sess, br["x"] + 22, br["y"] + 22, 90)
    page.wait_for_timeout(800)
    out["linkEntranceSamples"] = page.evaluate(READ3)[:40]
    out["linkTransition"] = page.evaluate(
        "() => {const d = document.querySelector('[data-c2-link]');"
        "const cs = getComputedStyle(d); return {dur: cs.transitionDuration,"
        " ease: cs.transitionTimingFunction, anim: cs.animation,"
        " animName: cs.animationName, animDur: cs.animationDuration};}")
    ctx.close()
    return out


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for fn in (harch, trident):
            try:
                r = fn(browser)
                res.append(r)
                print("OK", r["site"], "samples", len(r.get("openSamples", [])))
            except Exception as e:
                import traceback; traceback.print_exc()
        browser.close()
    dump("c2-menu3-summary.json", res)


if __name__ == "__main__":
    main()
