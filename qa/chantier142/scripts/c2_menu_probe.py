"""C2 — mobile menu / drawer motion probe (both sites, 390x844 + 320x568).

Real CDP touch taps on the header toggle; before/mid/after frames; rAF
sampler records the drawer's transform+opacity over time (motion profile:
duration, easing shape); body scroll-lock; link tap navigation; back
behavior; second open. Evidence: c2-menu-*.png / .json.
"""
import json, sys, time

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_tap, ev_path, dump, goto,
                       SITES)
from playwright.sync_api import sync_playwright

HEADER_BTNS_JS = r"""
() => {
  const out = [];
  const hdr = document.querySelector('header') ||
              [...document.querySelectorAll('div,nav')].find(d => {
                const r = d.getBoundingClientRect();
                return r.height > 30 && r.height < 120 && r.top <= 2
                       && (d.className + '').match(/head|nav|bar/i);
              }) || document.body.firstElementChild;
  for (const b of (hdr ? hdr.querySelectorAll('button,[role=button],a[aria-haspopup]') : [])) {
    const r = b.getBoundingClientRect();
    if (r.width < 2) continue;
    out.push({tag: b.tagName.toLowerCase(),
              label: b.getAttribute('aria-label') || null,
              expanded: b.getAttribute('aria-expanded') || null,
              cls: (b.className+'').slice(0,90),
              x: Math.round(r.x), y: Math.round(r.y),
              w: Math.round(r.width), h: Math.round(r.height)});
  }
  return {url: location.href, headerButtons: out};
}
"""

# sampler installed BEFORE opening, keyed on a selector decided after first open
SAMPLER_JS = r"""
(sel) => {
  window.__c2 = [];
  const el = document.querySelector(sel);
  if (!el) return 'no-el';
  const t0 = performance.now();
  const rec = () => {
    const cs = getComputedStyle(el);
    window.__c2.push({t: Math.round(performance.now() - t0),
                       tr: cs.transform, op: cs.opacity,
                       vis: cs.visibility});
    if (performance.now() - t0 < 1600) requestAnimationFrame(rec);
  };
  requestAnimationFrame(rec);
  return 'ok';
}
"""
READ_SAMPLER_JS = "() => window.__c2 || []"

FIND_DRAWER_JS = r"""
() => {
  // visible big fixed/absolute surfaces at high z — the drawer/panel + scrim
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.position !== 'fixed' && cs.position !== 'absolute') continue;
    const r = el.getBoundingClientRect();
    if (r.height < 120 || cs.zIndex === 'auto' && cs.position !== 'fixed') continue;
    if (parseInt(cs.zIndex || '0') < 20 && cs.position !== 'fixed') continue;
    if (cs.opacity === '0' || cs.visibility === 'hidden') continue;
    out.push({sel: el.tagName.toLowerCase() +
                     (el.id ? '#'+el.id : '') +
                     (el.className && typeof el.className === 'string'
                      ? '.'+el.className.trim().split(/\s+/).slice(0,3).join('.') : ''),
              z: cs.zIndex, pos: cs.position,
              w: Math.round(r.width), h: Math.round(r.height),
              x: Math.round(r.x), y: Math.round(r.y),
              bg: cs.backgroundColor.slice(0, 60),
              tr: cs.transform.slice(0, 50),
              trDur: cs.transitionDuration,
              trEase: cs.transitionTimingFunction,
              trProp: cs.transitionProperty,
              el: el});
    if (out.length > 8) break;
  }
  // also the scrim: dark overlay under the panel
  return out.map(o => {const {el, ...rest} = o; return rest;});
}
"""


def probe_site(browser, site, w, h, tag):
    out = {"site": site, "vp": f"{w}x{h}"}
    ctx = mobile_context(browser, w, h)
    page = ctx.new_page()
    sess = cdp(page)
    goto(page, site, "/")

    # 1. header button inventory
    hdr = page.evaluate(HEADER_BTNS_JS)
    out["headerButtons"] = hdr["headerButtons"]
    dump(f"{tag}-{site}-menubtns-{w}x{h}.json", hdr)
    page.screenshot(path=ev_path(f"{tag}-{site}-{w}x{h}-menu-closed.png"))

    # pick the toggle: aria-label menu/nav, else last small header button
    btns = hdr["headerButtons"]
    cand = next((b for b in btns if b.get("label") and
                 re_match(b["label"], r"menu|nav|burger")), None)
    if cand is None:
        small = [b for b in btns if b["w"] <= 64]
        cand = small[-1] if small else (btns[-1] if btns else None)
    if cand is None:
        out["error"] = "no menu button found"
        ctx.close()
        return out
    bx, by = cand["x"] + cand["w"] / 2, cand["y"] + cand["h"] / 2

    # 2. open — frames during motion
    touch_tap(sess, bx, by, hold_ms=90)
    frames = []
    for i, ms in enumerate([0, 120, 240, 400, 700]):
        page.wait_for_timeout(max(0, ms - (0 if i == 0 else [0,120,240,400,700][i-1])))
        page.screenshot(path=ev_path(f"{tag}-{site}-{w}x{h}-menu-open-f{i}.png"))
        frames.append(ms)
    out["openFrames_ms"] = frames

    # 3. drawer surface + scrim census
    surf = page.evaluate(FIND_DRAWER_JS)
    out["openSurfaces"] = surf
    # mark the biggest panel for the sampler
    panel_sel = page.evaluate(r"""
    () => {
      let best = null, bw = 0;
      for (const el of document.querySelectorAll('body *')) {
        const cs = getComputedStyle(el);
        if (cs.position !== 'fixed' && cs.position !== 'absolute') continue;
        if (cs.opacity === '0' || cs.visibility === 'hidden') continue;
        const r = el.getBoundingClientRect();
        if (r.height < 200) continue;
        const z = parseInt(cs.zIndex || '0');
        if (r.width * r.height > bw && r.width > innerWidth * 0.5) {bw = r.width * r.height; best = el;}
      }
      if (!best) return null;
      best.setAttribute('data-c2-panel', '');
      const cs = getComputedStyle(best);
      return {z: cs.zIndex, pos: cs.position,
             trDur: cs.transitionDuration, trEase: cs.transitionTimingFunction,
             trProp: cs.transitionProperty, transform: cs.transform,
             h: Math.round(best.getBoundingClientRect().height),
             w: Math.round(best.getBoundingClientRect().width),
             bodyOverflow: document.body.style.overflow,
             bodyScrollLocked: getComputedStyle(document.body).overflow === 'hidden',
             links: best.querySelectorAll('a,button').length};
    }
    """)
    out["panel"] = panel_sel
    page.screenshot(path=ev_path(f"{tag}-{site}-{w}x{h}-menu-open.png"))

    # 4. close (tap toggle again), install sampler, reopen → motion profile
    touch_tap(sess, bx, by, hold_ms=90)
    page.wait_for_timeout(800)
    out["closedAfterTap"] = page.evaluate(
        "() => {const p = document.querySelector('[data-c2-panel]');"
        "return p ? getComputedStyle(p).transform + ' op=' +"
        "getComputedStyle(p).opacity + ' vis=' + getComputedStyle(p).visibility"
        " : 'gone';}")
    # install sampler on the known panel, then reopen for the record
    page.evaluate(SAMPLER_JS, "[data-c2-panel]")
    touch_tap(sess, bx, by, hold_ms=90)
    page.wait_for_timeout(900)
    samples = page.evaluate(READ_SAMPLER_JS)
    out["openMotionSamples"] = samples[:40]
    # close with sampler too
    page.evaluate(SAMPLER_JS, "[data-c2-panel]")
    touch_tap(sess, bx, by, hold_ms=90)
    page.wait_for_timeout(900)
    out["closeMotionSamples"] = page.evaluate(READ_SAMPLER_JS)[:40]

    # 5. second open works + link tap navigation
    touch_tap(sess, bx, by, hold_ms=90)
    page.wait_for_timeout(900)
    link = page.query_selector("[data-c2-panel] a[href]")
    if link:
        lr = link.bounding_box()
        out["firstDrawerLink"] = {"text": (link.inner_text() or "")[:40]}
        touch_tap(sess, lr["x"] + lr["width"] / 2, lr["y"] + lr["height"] / 2, 90)
        page.wait_for_timeout(2500)
        out["afterLinkTap"] = {"url": page.url,
                                "panelGone": page.query_selector("[data-c2-panel]") is None or page.evaluate(
            "() => {const p = document.querySelector('[data-c2-panel]'); return p ? getComputedStyle(p).visibility : 'gone';}")}
        page.screenshot(path=ev_path(f"{tag}-{site}-{w}x{h}-after-navlink.png"))
        # 6. back behavior
        page.go_back(wait_until="domcontentloaded")
        page.wait_for_timeout(1800)
        out["backState"] = {"url": page.url,
                            "menuClosed": page.evaluate(
            "() => {const p = document.querySelector('[data-c2-panel]');"
            "return p ? getComputedStyle(p).transform : 'gone';}")}
        page.screenshot(path=ev_path(f"{tag}-{site}-{w}x{h}-after-back.png"))
    ctx.close()
    return out


def re_match(s, pat):
    import re
    return bool(re.search(pat, s, re.I))


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site in ("harch", "trident"):
            for (w, h) in ((390, 844), (320, 568)):
                try:
                    r = probe_site(browser, site, w, h, "c2-menu")
                    res.append(r)
                    print(f"OK {site} {w}x{h}: panel={r.get('panel')}")
                except Exception as e:
                    print(f"ERR {site} {w}x{h}: {e}")
                    res.append({"site": site, "vp": f"{w}x{h}", "error": str(e)})
        browser.close()
    dump("c2-menu-summary.json", res)


if __name__ == "__main__":
    main()
