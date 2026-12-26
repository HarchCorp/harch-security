"""C2 — mobile reveal timing/stagger + touch press feedback (390x844).

REVEAL: watch every element with an opacity transition that starts hidden;
rAF timeline records opacity over a slow scroll; per-element reveal
duration + stagger within sibling groups; computed transition metadata.
Both sites' home pages.
PRESS: CDP touchStart-hold-screenshot-touchEnd on key controls; pixel-diff
(pressed vs resting) inside the control bbox = visible tap feedback.
Evidence: c2-reveal-*.json, c2-press-*.png/.json.
"""
import json, sys

sys.path.insert(0, ".")
from c2_common import (mobile_context, cdp, touch_tap, ev_path, dump, goto)
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops

WATCH_JS = r"""
() => {
  // registry of elements with opacity transitions that start hidden
  const reg = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (!/opacity/.test(cs.transitionProperty)) continue;
    const op = parseFloat(cs.opacity);
    if (op >= 0.95 || cs.display === 'none') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 24 || r.height < 8) continue;
    el.setAttribute('data-c2-rv', String(reg.length));
    reg.push({i: reg.length,
              dur: cs.transitionDuration, delay: cs.transitionDelay,
              ease: cs.transitionTimingFunction,
              prop: cs.transitionProperty,
              cls: (typeof el.className === 'string' ? el.className : '')
                    .replace(/\s+/g,' ').trim().slice(0, 50)});
    if (reg.length >= 130) break;
  }
  window.__c2rv = {reg, timeline: []};
  const t0 = performance.now();
  const seen = new Array(reg.length).fill(-1);
  const rec = () => {
    const frame = {t: Math.round(performance.now() - t0), ops: []};
    let dirty = false;
    for (const e of document.querySelectorAll('[data-c2-rv]')) {
      const i = +e.getAttribute('data-c2-rv');
      const op = parseFloat(getComputedStyle(e).opacity);
      if (Math.abs(op - seen[i]) > 0.02) {
        seen[i] = op;
        frame.ops.push([i, Math.round(op * 100) / 100]);
        dirty = true;
      }
    }
    if (dirty) window.__c2rv.timeline.push(frame);
    requestAnimationFrame(rec);
  };
  requestAnimationFrame(rec);
  return reg.length;
}
"""
READRV = "() => window.__c2rv"


def scroll_slow(page, step=280, dwell=160):
    total = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < total:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(dwell)
        y += step
    page.wait_for_timeout(600)


def clip_diff(a_path, b_path, box, scale=2):
    """Pixel-diff of two viewport screenshots within bbox (CSS px, dsf 2)."""
    a = Image.open(a_path).convert("RGB")
    b = Image.open(b_path).convert("RGB")
    x, y, w, h = [int(v * scale) for v in box]
    ca = a.crop((x, y, x + w, y + h))
    cb = b.crop((x, y, x + w, y + h))
    diff = ImageChops.difference(ca, cb)
    bbox = diff.getbbox()
    if not bbox:
        return 0.0
    hist = diff.convert("L").histogram()
    changed = sum(hist[12:])  # pixels with channel delta > ~12
    return round(changed / (w * h) * 100, 2)


def press_probe(page, sess, targets, tag):
    out = []
    for label, sel in targets:
        el = page.query_selector(sel)
        if not el:
            out.append({"label": label, "missing": True})
            continue
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(700)
        br = el.bounding_box()
        box = (br["x"], br["y"], br["width"], br["height"])
        cx, cy = br["x"] + br["width"] / 2, br["y"] + br["height"] / 2
        rest = f"{tag}-{label}-rest.png"
        page.screenshot(path=ev_path(rest))
        # press and hold
        sess.send("Input.dispatchTouchEvent",
                  {"type": "touchStart", "touchPoints": [{"x": cx, "y": cy}]})
        page.wait_for_timeout(260)
        pressed = f"{tag}-{label}-pressed.png"
        page.screenshot(path=ev_path(pressed))
        sess.send("Input.dispatchTouchEvent",
                  {"type": "touchEnd", "touchPoints": []})
        page.wait_for_timeout(400)
        after = f"{tag}-{label}-after.png"
        page.screenshot(path=ev_path(after))
        d1 = clip_diff(ev_path(rest), ev_path(pressed), box)
        d2 = clip_diff(ev_path(rest), ev_path(after), box)
        cs = page.evaluate(
            "el => {const cs = getComputedStyle(el); return {"
            "dur: cs.transitionDuration, ease: cs.transitionTimingFunction,"
            "prop: cs.transitionProperty, active: el.matches(':active')};}", el)
        out.append({"label": label, "box": [round(v) for v in box],
                    "pressedDiffPct": d1, "afterDiffPct": d2, "cs": cs})
    return out


def run_site(browser, site):
    out = {"site": site, "vp": "390x844"}
    ctx = mobile_context(browser, 390, 844)
    page = ctx.new_page(); sess = cdp(page)
    goto(page, site, "/")

    # ---- reveal watch
    n = page.evaluate(WATCH_JS)
    page.wait_for_timeout(1400)  # fold reveals land in timeline
    scroll_slow(page)
    rv = page.evaluate(READRV)
    reg, tl = rv["reg"], rv["timeline"]

    # per-element: first frame op>0.1, first frame op>=0.95 -> duration
    per = {}
    for fr in tl:
        for i, op in fr["ops"]:
            p = per.setdefault(i, {})
            if op > 0.1 and "start" not in p:
                p["start"] = fr["t"]
            if op >= 0.95 and "end" not in p:
                p["end"] = fr["t"]
    rows = []
    for i, p in per.items():
        if "start" in p and "end" in p:
            rows.append({"i": i, "start": p["start"], "end": p["end"],
                         "ms": p["end"] - p["start"],
                         **{k: reg[i][k] for k in
                            ("dur", "delay", "ease", "cls")}})
    rows.sort(key=lambda r: r.get("start", 0))
    # sibling stagger: group rows whose start-times are within 700ms windows
    groups, g = [], []
    for r in rows:
        if g and r["start"] - g[-1]["start"] > 700:
            groups.append(g); g = []
        g.append(r)
    if g: groups.append(g)
    stag = [{"n": len(x),
             "starts": [q["start"] for q in x],
             "deltaMs": (max(q["start"] for q in x) -
                         min(q["start"] for q in x)) if len(x) > 1 else 0}
            for x in groups if len(x) > 1]
    out["reveal"] = {
        "watched": n, "revealed": len(per), "withTimeline": len(rows),
        "transitionMeta": reg[:14],
        "rows": rows[:40], "staggerGroups": stag[:14],
        "medianMs": (sorted(r["ms"] for r in rows)
                     [len(rows) // 2] if rows else None),
    }
    dump(f"c2-reveal-{site}-home-390.json", out["reveal"])

    # ---- press feedback
    targets = [
        ("cta1", "a.btn-primary, a[class*='btn'][href*='contact'], "
                 "a[href*='contact'].btn, button.btn-primary"),
    ]
    if site == "harch":
        targets += [
            ("cta2", "a.btn-ghost"),
            ("runsRow", "[aria-expanded]:near(ul, li)"),
        ]
        # find a runs row + a ways card link generically
        rows_ = page.query_selector_all("[aria-expanded]")
        way = page.query_selector("a:has(h3), a:has(span.font-display)")
    else:
        targets += [("cta2", "a[class*='btn']:has-text('Book'), "
                             "a:has-text('Book a'), a:has-text('Contact')")]
    press = []
    for label, sel in targets:
        el = None
        try:
            el = page.query_selector(sel)
        except Exception:
            el = None
        if el is None and label == "cta1":
            el = page.evaluate_handle(
                "() => document.querySelector('a') ")  # fallback no-op
            el = None
        if el is None:
            press.append({"label": label, "missing": True})
            continue
        br = el.bounding_box()
        if not br or br["height"] < 8:
            press.append({"label": label, "missing": True})
            continue
        box = (br["x"], br["y"], br["width"], br["height"])
        cx, cy = br["x"] + br["width"] / 2, br["y"] + br["height"] / 2
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(700)
        br = el.bounding_box()
        box = (br["x"], br["y"], br["width"], br["height"])
        rest = f"c2-press-{site}-{label}-rest.png"
        page.screenshot(path=ev_path(rest))
        sess.send("Input.dispatchTouchEvent",
                  {"type": "touchStart", "touchPoints": [{"x": cx, "y": cy}]})
        page.wait_for_timeout(280)
        pr = f"c2-press-{site}-{label}-pressed.png"
        page.screenshot(path=ev_path(pr))
        sess.send("Input.dispatchTouchEvent",
                  {"type": "touchEnd", "touchPoints": []})
        page.wait_for_timeout(420)
        af = f"c2-press-{site}-{label}-after.png"
        page.screenshot(path=ev_path(af))
        press.append({
            "label": label,
            "text": (el.inner_text() or "")[:30],
            "box": [round(v) for v in box],
            "pressedDiffPct": clip_diff(ev_path(rest), ev_path(pr), box),
            "afterDiffPct": clip_diff(ev_path(rest), ev_path(af), box),
        })
    out["press"] = press
    dump(f"c2-press-{site}-home-390.json", press)
    ctx.close()
    return out


def main():
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        for site in ("harch", "trident"):
            try:
                r = run_site(browser, site)
                res.append(r)
                print(f"OK {site}: watched={r['reveal']['watched']} "
                      f"rows={r['reveal']['withTimeline']} "
                      f"median={r['reveal']['medianMs']}ms "
                      f"press={[(p.get('label'), p.get('pressedDiffPct')) for p in r['press']]}")
            except Exception as e:
                import traceback; traceback.print_exc()
        browser.close()
    dump("c2-revealpress-summary.json", res)


if __name__ == "__main__":
    main()
