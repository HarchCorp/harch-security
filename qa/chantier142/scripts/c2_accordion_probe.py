"""C2 — accordion / disclosure mechanics at 390x844, both sites' homes.

A. disclosure inventory ([aria-expanded], details/summary) per site.
B. Harch runs accordion: tap row 03 → acc-panel height profile (grid-rows
   0fr→1fr), aria flip, pinned (auto-advance pauses) — verify 9s later.
C. Harch kill-chain vertical stepper: tap step 02 → row growth profile.
D. Trident runs accordion: tap a closed row → body height profile,
   computed transition of the expanding body.
Evidence: c2-acc-*.json/png.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_tap, ev_path, dump, goto,
                       touch_swipe)
from playwright.sync_api import sync_playwright

DISCLOSURE_JS = r"""
() => {
  const out = [];
  for (const el of document.querySelectorAll('[aria-expanded], details, summary')) {
    const r = el.getBoundingClientRect();
    if (r.width < 4) continue;
    const cs = getComputedStyle(el);
    out.push({tag: el.tagName.toLowerCase(),
              text: (el.textContent || '').trim().replace(/\s+/g,' ').slice(0, 50),
              expanded: el.getAttribute('aria-expanded'),
              w: Math.round(r.width), h: Math.round(r.height),
              y: Math.round(r.y),
              trDur: cs.transitionDuration, trEase: cs.transitionTimingFunction,
              cursor: cs.cursor});
    if (out.length > 40) break;
  }
  return {count: out.length, items: out};
}
"""

# sampler for a list of elements' heights + maxHeight
HEIGHT_SAMPLER_JS = r"""
(sel) => {
  window.__c2h = [];
  const els = [...document.querySelectorAll(sel)];
  if (!els.length) return 0;
  const t0 = performance.now();
  const rec = () => {
    const o = {t: Math.round(performance.now() - t0)};
    els.forEach((el, i) => {
      const r = el.getBoundingClientRect();
      o['h' + i] = Math.round(r.height);
    });
    window.__c2h.push(o);
    if (performance.now() - t0 < 1000) requestAnimationFrame(rec);
  };
  requestAnimationFrame(rec);
  return els.length;
}
"""
READH = "() => window.__c2h || []"


def disclosure_inventory(page, site, tag):
    d = page.evaluate(DISCLOSURE_JS)
    dump(f"{tag}-{site}-disclosure-390.json", d)
    return d


def acc_height_probe(page, sess, btn, tag, shots_prefix, sel_panel=None):
    """Tap a button, sample heights of panels during open, frames, aria."""
    br = btn.bounding_box()
    before = page.evaluate(
        "b => b.getAttribute('aria-expanded')", btn)
    page.screenshot(path=ev_path(f"{shots_prefix}-before.png"))
    n = page.evaluate(HEIGHT_SAMPLER_JS, sel_panel or
                     "[data-open]") if sel_panel else 0
    touch_tap(sess, br["x"] + br["width"] / 2, br["y"] + br["height"] / 2, 90)
    page.wait_for_timeout(900)
    samples = page.evaluate(READH)
    after = page.evaluate("b => b.getAttribute('aria-expanded')", btn)
    page.screenshot(path=ev_path(f"{shots_prefix}-after.png"))
    return {"tap": {"text": (btn.inner_text() or "").strip()[:30],
                    "h": round(br["height"]), "w": round(br["width"])},
            "ariaBefore": before, "ariaAfter": after,
            "panelCount": n, "heightSamples": samples[:40]}


def harch_home(browser):
    out = {"site": "harch", "vp": "390x844"}
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page(); sess = cdp(page)
    goto(page, "harch", "/")
    out["disclosures"] = disclosure_inventory(page, "harch", "c2-acc")

    # --- runs accordion: find the button rows (aria-expanded) inside the
    # section that contains 'runs at every step'
    runs_sec = page.query_selector("text=Harch runs at every step")
    host = runs_sec
    btns = page.query_selector_all("section [aria-expanded], main [aria-expanded]")
    runs_btns = [b for b in btns if any(
        k in (b.inner_text() or "") for k in
        ("Map the surface", "Attack like", "Review every", "Trace cloud",
         "Retest until"))]
    # scroll the runs section into view
    if runs_btns:
        runs_btns[0].scroll_into_view_if_needed()
        page.wait_for_timeout(600)
        # sampler on the .acc-panel that follows the 3rd button's row
        out["runsRow03"] = acc_height_probe(
            page, sess, runs_btns[2], None, "c2-acc-harch-runs03",
            sel_panel=".acc-panel")
        # pinned check: wait past the 7s interval, aria still on 03?
        page.wait_for_timeout(9500)
        out["runsPinnedAfter9s"] = page.evaluate(
            "() => [...document.querySelectorAll('[aria-expanded]')]"
            ".map(b => (b.textContent||'').trim().slice(0,18) + '=' + b.getAttribute('aria-expanded'))"
            ".filter(s => /Map|Attack|Review|Trace|Retest/.test(s))")
        page.screenshot(path=ev_path("c2-acc-harch-runs03-pinned9s.png"))
    # panel transition CSS
    out["accPanelCSS"] = page.evaluate(
        "() => {const p = document.querySelector('.acc-panel'); return p ? {"
        "dur: getComputedStyle(p).transitionDuration,"
        "prop: getComputedStyle(p).transitionProperty,"
        "ease: getComputedStyle(p).transitionTimingFunction} : null;}")

    # --- kill-chain vertical stepper (role=tab at mobile)
    tabs = page.query_selector_all('[role="tab"][aria-selected]')
    kc_tabs = [t for t in tabs if t.is_visible()]
    if kc_tabs:
        kc_tabs[1].scroll_into_view_if_needed()
        page.wait_for_timeout(600)
        br = kc_tabs[1].bounding_box()
        out["killchainTab02"] = {
            "h": round(br["height"]), "w": round(br["width"]),
            "ariaBefore": kc_tabs[1].get_attribute("aria-selected")}
        page.screenshot(path=ev_path("c2-acc-harch-kill02-before.png"))
        # sampler on all role=tab heights
        page.evaluate(HEIGHT_SAMPLER_JS, '[role="tab"]')
        touch_tap(sess, br["x"] + br["width"] / 2, br["y"] + br["height"] / 2, 90)
        page.wait_for_timeout(900)
        out["killchainTab02"]["heightSamples"] = page.evaluate(READH)[:30]
        out["killchainTab02"]["ariaAfter"] = kc_tabs[1].get_attribute("aria-selected")
        page.screenshot(path=ev_path("c2-acc-harch-kill02-after.png"))
    ctx.close()
    return out


def trident_home(browser):
    out = {"site": "trident", "vp": "390x844"}
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page(); sess = cdp(page)
    goto(page, "trident", "/")
    out["disclosures"] = disclosure_inventory(page, "trident", "c2-acc")

    # find their runs/loop accordion rows: buttons with aria-expanded
    btns = page.query_selector_all("button[aria-expanded]")
    vis = [b for b in btns if b.is_visible()]
    out["expandedButtons"] = [
        {"text": (b.inner_text() or "").strip().replace("\n", " ")[:40],
         "h": round(b.bounding_box()["height"])}
        for b in vis][:12]
    if vis:
        # pick the 3rd visible row (likely inside the loop section)
        target = None
        for b in vis:
            t = (b.inner_text() or "")
            if any(k in t for k in ("Attack", "Map", "Recon", "Exploit",
                                    "Report", "Retest")):
                target = b
                break
        target = target or vis[min(2, len(vis) - 1)]
        target.scroll_into_view_if_needed()
        page.wait_for_timeout(600)
        br = target.bounding_box()
        out["rowTap"] = {"text": (target.inner_text() or "")[:40],
                         "h": round(br["height"])}
        # sample: the button's own height + its next element sibling (body)
        page.evaluate(HEIGHT_SAMPLER_JS, "button[aria-expanded]")
        page.screenshot(path=ev_path("c2-acc-trident-row-before.png"))
        touch_tap(sess, br["x"] + br["width"] / 2, br["y"] + br["height"] / 2, 90)
        page.wait_for_timeout(900)
        out["rowHeightSamples"] = page.evaluate(READH)[:30]
        out["rowAriaAfter"] = target.get_attribute("aria-expanded")
        page.screenshot(path=ev_path("c2-acc-trident-row-after.png"))
        # what does the body element look like (transition?)
        out["bodyCSS"] = page.evaluate(
            "b => {const el = b.nextElementSibling || b.parentElement;"
            "const cs = getComputedStyle(el);"
            "return {tag: el.tagName, cls: (el.className||'').toString().slice(0,80),"
            "dur: cs.transitionDuration, prop: cs.transitionProperty,"
            "ease: cs.transitionTimingFunction, h: Math.round(el.getBoundingClientRect().height)};}",
            target)
    ctx.close()
    return out


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for fn in (harch_home, trident_home):
            try:
                r = fn(browser)
                res.append(r)
                print("OK", r["site"], "disclosures:", r["disclosures"]["count"])
            except Exception as e:
                import traceback; traceback.print_exc()
        browser.close()
    dump("c2-acc-summary.json", res)


if __name__ == "__main__":
    main()
