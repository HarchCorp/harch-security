"""Shared harness for AGENT C2 (mobile touch interaction & motion quality,
chantier 142). Real Playwright mobile touch sessions (has_touch=True, iPhone
UA, is_mobile) against the LIVE sites; evidence to evidence/C2/.

CDP-level touch helpers: Input.dispatchTouchEvent drives real browser input
(touchStart/touchMove/touchEnd), which sets :active states, drives scroll
inertia-free swipes and tap targets the way a finger does.
"""
import json, os

from playwright.sync_api import sync_playwright

SITES = {
    "trident": "https://trident.security",
    "harch": "https://harchsecurity.tech",
}

IPHONE_UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) "
             "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 "
             "Mobile/15E148 Safari/604.1")

HERE = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.normpath(os.path.join(HERE, "..", "evidence", "C2"))


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def mobile_context(browser, w=390, h=844, dsf=2):
    return browser.new_context(
        viewport={"width": w, "height": h},
        device_scale_factor=dsf,
        is_mobile=True,
        has_touch=True,
        user_agent=IPHONE_UA,
    )


def cdp(page):
    return page.context.new_cdp_session(page)


def touch_tap(cdp_sess, x, y, hold_ms=180):
    """Finger tap through CDP: down, hold (catches :active visuals), up."""
    cdp_sess.send("Input.dispatchTouchEvent", {
        "type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    import time
    time.sleep(hold_ms / 1000.0)
    cdp_sess.send("Input.dispatchTouchEvent", {
        "type": "touchEnd", "touchPoints": []})


def touch_swipe(cdp_sess, x, y, dx, dy=0, steps=8, hold_ms=60):
    """Finger swipe: touchStart -> touchMove steps -> touchEnd."""
    import time
    cdp_sess.send("Input.dispatchTouchEvent", {
        "type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    time.sleep(hold_ms / 1000.0)
    for i in range(1, steps + 1):
        cdp_sess.send("Input.dispatchTouchEvent", {
            "type": "touchMove",
            "touchPoints": [{"x": x + dx * i / steps, "y": y + dy * i / steps}]})
        time.sleep(0.016)
    cdp_sess.send("Input.dispatchTouchEvent", {"type": "touchEnd",
                                               "touchPoints": []})


def dump(name, obj):
    p = ev_path(name)
    with open(p, "w") as f:
        json.dump(obj, f, indent=1, default=str)
    return p


def slug(route):
    return (route.replace("/", "_").strip("_") or "home")


def goto(page, site, route, settle=2200):
    page.goto(SITES[site] + route, wait_until="domcontentloaded",
              timeout=60000)
    page.wait_for_timeout(settle)


# JS: inventory every tappable control — size, tap-target verdict, computed
# transition (duration/easing/property) so motion quality is measurable.
TAPPABLES_JS = r"""
() => {
  const out = [];
  const sel = 'a, button, [role="button"], [role="tab"], summary, label, input, select, [onclick]';
  for (const el of document.querySelectorAll(sel)) {
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) continue;
    // visible in layout (not display:none) — bbox>0 covers most
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const walk = el.closest('[inert]');
    if (walk) continue;
    const t = (el.textContent || '').trim().replace(/\s+/g,' ').slice(0, 40);
    out.push({
      tag: el.tagName.toLowerCase(),
      role: el.getAttribute('role') || null,
      text: t || null,
      href: el.getAttribute('href') || null,
      x: Math.round(r.x), y: Math.round(r.y),
      w: Math.round(r.width), h: Math.round(r.height),
      tapOK: (r.height >= 44 && r.width >= 44),
      // interaction motion profile
      trDur: cs.transitionDuration, trProp: cs.transitionProperty,
      trEase: cs.transitionTimingFunction,
      cursor: cs.cursor,
      tapHighlight: cs.webkitTapHighlightColor || null,
      touchAction: cs.touchAction,
    });
    if (out.length > 260) break;
  }
  return {
    url: location.href, vw: innerWidth, vh: innerHeight,
    count: out.length,
    small: out.filter(o => !o.tapOK).length,
    tappables: out,
  };
}
"""
