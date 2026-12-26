#!/usr/bin/env python3
"""Chantier 141 — unified production QA harness.

Subcommands:
  capture   : load a production route at a viewport, collect console/network/
             page errors, dump section geometry + save full-page & viewport shots.
  geometry  : run in-page geometry checks (overlaps, clipping, escapes).
  interact  : probe interactions (menus, tabs, accordions, hover, focus, keyboard).
  defect    : add/list defects in the shared registry.

Viewports: wide(1920x1280) desktop(1440x900) laptop(1280x800)
           tablet(768x1024) mobile(390x844) narrow(320x568)

Evidence root: qa/chantier141/evidence/<tag>/
Registry:      qa/chantier141/registry/defects.json
"""
import argparse, json, os, sys, time, asyncio

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence"
REG = f"{ROOT}/qa/chantier141/registry/defects.json"
ROUTES = f"{ROOT}/qa/chantier141/registry/routes.json"

VIEWPORTS = {
    "wide": (1920, 1280),
    "desktop": (1440, 900),
    "laptop": (1280, 800),
    "tablet": (768, 1024),
    "mobile": (390, 844),
    "narrow": (320, 568),
}

SECTION_JS = r"""
(() => {
  const main = document.querySelector('main') || document.body;
  const secs = Array.from(main.querySelectorAll('section, footer > section, [data-qa-section]'));
  return secs.map((s, i) => {
    const r = s.getBoundingClientRect();
    const h = s.querySelector('h1,h2,h3');
    return {i, tag: s.tagName.toLowerCase(), y: Math.round(r.top + window.scrollY),
            h: Math.round(r.height), w: Math.round(r.width),
            heading: h ? h.textContent.trim().slice(0, 80) : null,
            cls: (s.className || '').toString().slice(0, 70)};
  });
})()
"""

GEOMETRY_JS = r"""
(() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const issues = [];
  const TOL = 1; // px tolerance
  const isVisible = (el) => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 2 && r.height > 2 && (r.bottom > 0 && r.top < vh);
  };
  const rect = (el) => { const r = el.getBoundingClientRect();
    return {t: r.top + window.scrollY, b: r.bottom + window.scrollY, l: r.left, r: r.right, w: r.width, h: r.height}; };
  const isTextLeaf = (el) => el.children.length === 0 && (el.textContent || '').trim().length > 1;

  // collect text leaves and interactive elements in viewport band
  const texts = [], inter = [], decor = [];
  const all = document.querySelectorAll('body *');
  for (const el of all) {
    if (!isVisible(el)) continue;
    const tag = el.tagName.toLowerCase();
    const cs = getComputedStyle(el);
    const role = el.getAttribute('role');
    const interactive = tag === 'a' || tag === 'button' || tag === 'select' || tag === 'input' ||
      tag === 'summary' || tag === 'details' || role === 'button' || role === 'tab' ||
      (cs.cursor === 'pointer' && el.closest('a,button,[role=button],summary'));
    const decorative = tag === 'svg' || tag === 'canvas' || (tag === 'img' && !el.closest('a,button')) ||
      tag === 'video' || tag === 'iframe';
    if (isTextLeaf(el) && !interactive) texts.push(el);
    if (interactive) inter.push(el);
    if (decorative) decor.push(el);
  }
  const band = (r) => r.b > window.scrollY - 200 && r.t < window.scrollY + vh + 200;

  // 1. text-vs-text overlap between non-related blocks
  for (let i = 0; i < texts.length; i++) {
    for (let j = i + 1; j < texts.length; j++) {
      const a = texts[i], b = texts[j];
      if (a.contains(b) || b.contains(a)) continue;
      const ra = rect(a), rb = rect(b);
      if (!band(ra) || !band(rb)) continue;
      const ox = Math.min(ra.r, rb.r) - Math.max(ra.l, rb.l);
      const oy = Math.min(ra.b, rb.b) - Math.max(ra.t, rb.t);
      if (ox > 6 && oy > 6) {
        issues.push({kind: 'text-overlap-text', a: a.textContent.trim().slice(0, 40),
          b: b.textContent.trim().slice(0, 40), rect: [Math.round(ra.l), Math.round(ra.t), Math.round(ox), Math.round(oy)]});
      }
    }
  }
  // 2. clipped text: scrollWidth/Height beyond client (excludes intentional hidden)
  for (const el of texts) {
    const r = rect(el);
    if (!band(r)) continue;
    if (el.scrollWidth > el.clientWidth + 3 && getComputedStyle(el).overflowX !== 'visible') {
      issues.push({kind: 'clipped-text-x', text: el.textContent.trim().slice(0, 40),
        scrollW: el.scrollWidth, clientW: el.clientWidth, rect: [Math.round(r.l), Math.round(r.t), Math.round(r.w), Math.round(r.h)]});
    }
    if (el.scrollHeight > el.clientHeight + 3 && getComputedStyle(el).overflowY !== 'visible') {
      issues.push({kind: 'clipped-text-y', text: el.textContent.trim().slice(0, 40),
        scrollH: el.scrollHeight, clientH: el.clientHeight, rect: [Math.round(r.l), Math.round(r.t), Math.round(r.w), Math.round(r.h)]});
    }
  }
  // 3. interactive overlap
  for (let i = 0; i < inter.length; i++) {
    for (let j = i + 1; j < inter.length; j++) {
      const a = inter[i], b = inter[j];
      if (a.contains(b) || b.contains(a) || a.parentElement === b.parentElement && a === b) continue;
      if (a.contains(b) || b.contains(a)) continue;
      const ra = rect(a), rb = rect(b);
      if (!band(ra) || !band(rb)) continue;
      const ox = Math.min(ra.r, rb.r) - Math.max(ra.l, rb.l);
      const oy = Math.min(ra.b, rb.b) - Math.max(ra.t, rb.t);
      if (ox > 4 && oy > 4) {
        issues.push({kind: 'interactive-overlap', a: (a.textContent || a.getAttribute('aria-label') || a.tagName).trim().slice(0, 30),
          b: (b.textContent || b.getAttribute('aria-label') || b.tagName).trim().slice(0, 30),
          rect: [Math.round(ra.l), Math.round(ra.t), Math.round(ox), Math.round(oy)]});
      }
    }
  }
  // 4. text over decorative (svg/canvas/img) — potential text-on-illustration collision
  for (const t of texts) {
    for (const d of decor) {
      if (d.contains(t) || t.contains(d)) continue;
      if (getComputedStyle(d).position === 'absolute' || getComputedStyle(d).position === 'fixed') {
        const rd = rect(d), rt = rect(t);
        if (!band(rd) || !band(rt)) continue;
        const ox = Math.min(rd.r, rt.r) - Math.max(rd.l, rt.l);
        const oy = Math.min(rd.b, rt.b) - Math.max(rd.t, rt.t);
        const drect = d.getBoundingClientRect();
        const trect = t.getBoundingClientRect();
        const tx = (trect.x - drect.x) / drect.width, ty = (trect.y - drect.y) / drect.height;
        if (ox > 20 && oy > 12) {
          issues.push({kind: 'text-over-decor', text: t.textContent.trim().slice(0, 36),
            decor: d.tagName.toLowerCase(), rect: [Math.round(rt.l), Math.round(rt.t), Math.round(ox), Math.round(oy)]});
        }
      }
    }
  }
  // 5. page horizontal overflow
  const de = document.scrollingElement || document.documentElement;
  if (de.scrollWidth > window.innerWidth + 2) {
    issues.push({kind: 'page-h-overflow', scrollW: de.scrollWidth, vw: window.innerWidth});
  }
  // 6. zero-size decorative
  for (const d of decor) {
    const r = rect(d);
    if ((r.w < 3 || r.h < 3) && getComputedStyle(d).display !== 'none') {
      issues.push({kind: 'zero-size-decor', decor: d.tagName.toLowerCase(), cls: (d.className || '').toString().slice(0, 50)});
    }
  }
  // 7. icon centering: svg inside buttons/links with fixed size
  const smalls = document.querySelectorAll('a svg, button svg, [role=button] svg');
  for (const s of smalls) {
    const host = s.closest('a,button,[role=button]');
    if (!host) continue;
    const rh = host.getBoundingClientRect(), rs = s.getBoundingClientRect();
    const cxh = rh.left + rh.width / 2, cyh = rh.top + rh.height / 2;
    const cxs = rs.left + rs.width / 2, cys = rs.top + rs.height / 2;
    if (Math.abs(cxs - cxh) > 3 || Math.abs(cys - cyh) > 3) {
      issues.push({kind: 'icon-offcenter', host: host.textContent.trim().slice(0, 24),
        dx: Math.round(cxs - cxh), dy: Math.round(cys - cyh)});
    }
  }
  // 8. tiny fonts
  for (const t of texts) {
    const fs = parseFloat(getComputedStyle(t).fontSize);
    if (fs > 0 && fs < 10) {
      issues.push({kind: 'font-too-small', text: t.textContent.trim().slice(0, 30), fs});
    }
  }
  return issues.slice(0, 200);
})()
"""

INTERACT_JS = r"""
(() => {
  // enumerate interactive elements with refs for follow-up
  const els = document.querySelectorAll('a, button, [role=button], [role=tab], summary, select, input, textarea, label');
  return Array.from(els).slice(0, 300).map((e, i) => {
    const r = e.getBoundingClientRect();
    return {i, tag: e.tagName.toLowerCase(), text: (e.textContent || '').trim().slice(0, 40),
      href: e.getAttribute('href'), visible: r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight,
      y: Math.round(r.top), x: Math.round(r.left), w: Math.round(r.width), h: Math.round(r.height)};
  });
})()
"""


async def new_page(browser, vp, reduced_motion=False, device_scale=1):
    ctx_args = {"viewport": {"width": VIEWPORTS[vp][0], "height": VIEWPORTS[vp][1]},
                "device_scale_factor": device_scale}
    if vp in ("mobile", "narrow"):
        ctx_args["is_mobile"] = True
        ctx_args["has_touch"] = True
        ctx_args["user_agent"] = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                  "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    ctx = await browser.new_context(**ctx_args)
    if reduced_motion:
        await ctx.add_init_script("matchMedia('prefers-reduced-motion: true')")
    page = await ctx.new_page()
    return ctx, page


async def load(page, path, wait_s=3.0):
    console_msgs, pageerrors, failed = [], [], []
    page.on("console", lambda m: console_msgs.append({"type": m.type, "text": m.text[:300]}) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: pageerrors.append(str(e)[:300]))
    page.on("requestfailed", lambda r: failed.append({"url": r.url[:200], "failure": str(r.failure)[:120]}))
    resp = await page.goto(BASE + path, wait_until="networkidle", timeout=45000)
    await page.wait_for_timeout(int(wait_s * 1000))
    return {"status": resp.status if resp else None, "console": console_msgs, "pageerrors": pageerrors,
            "requestfailed": failed}


def slug(path, vp):
    return (path.strip("/").replace("/", "-") or "home") + f".{vp}"


async def cmd_capture(args):
    from playwright.async_api import async_playwright
    tag = args.tag
    outdir = f"{EV}/{tag}"
    os.makedirs(outdir, exist_ok=True)
    base = slug(args.route, args.vp)
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx, page = await new_page(browser, args.vp)
        meta = await load(page, args.route, args.wait)
        await page.screenshot(path=f"{outdir}/{base}.viewport.png")
        await page.screenshot(path=f"{outdir}/{base}.full.png", full_page=True)
        sections = await page.evaluate(SECTION_JS)
        geometry = await page.evaluate(GEOMETRY_JS)
        # per-section shots for precise VLM inspection
        if args.sections:
            for s in sections:
                try:
                    el = await page.evaluate_handle(
                        "(y) => { const secs = document.querySelectorAll('main section, [data-qa-section]'); "
                        "for (const e of secs) { if (Math.round(e.getBoundingClientRect().top + window.scrollY) === y) return e; } return null; }", s["y"])
                    if el:
                        await el.screenshot(path=f"{outdir}/{base}.s{s['i']:02d}.png")
                except Exception:
                    pass
        doc = await page.evaluate("() => ({h: document.documentElement.scrollHeight, w: document.scrollingElement.scrollWidth, title: document.title})")
        await ctx.close(); await browser.close()
    data = {"route": args.route, "viewport": args.vp, "meta": meta, "doc": doc,
            "sections": sections, "geometry": geometry}
    with open(f"{outdir}/{base}.json", "w") as f:
        json.dump(data, f, indent=1)
    n_err = len(meta["console"]) + len(meta["pageerrors"])
    print(f"captured {args.route} @{args.vp} status={meta['status']} sections={len(sections)} "
          f"geo-issues={len(geometry)} console/page-errors={n_err} -> {outdir}/{base}.png")


async def cmd_geometry(args):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx, page = await new_page(browser, args.vp)
        meta = await load(page, args.route, 2.5)
        out = {"route": args.route, "viewport": args.vp, "status": meta["status"], "issues": []}
        # run geometry across the whole page by scrolling in viewport steps
        total = await page.evaluate("document.documentElement.scrollHeight")
        vh = VIEWPORTS[args.vp][1]
        seen_kinds = {}
        y = 0
        while y <= total:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(400)
            issues = await page.evaluate(GEOMETRY_JS)
            for iss in issues:
                key = json.dumps(iss, sort_keys=True)[:120]
                if key not in seen_kinds:
                    seen_kinds[key] = iss
            y += int(vh * 0.8)
        out["issues"] = list(seen_kinds.values())
        await ctx.close(); await browser.close()
    print(json.dumps(out, indent=1)[:6000])
    outf = f"{EV}/geometry/{slug(args.route, args.vp)}.json"
    os.makedirs(os.path.dirname(outf), exist_ok=True)
    with open(outf, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\ngeometry: {len(out['issues'])} issues -> {outf}")


async def cmd_interact(args):
    from playwright.async_api import async_playwright
    outdir = f"{EV}/{args.tag}"
    os.makedirs(outdir, exist_ok=True)
    base = slug(args.route, args.vp)
    findings = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx, page = await new_page(browser, args.vp)
        meta = await load(page, args.route, 2.0)

        # 1. interactive inventory
        inv = await page.evaluate(INTERACT_JS)
        # 2. menu probe (mobile: hamburger; desktop: hover dropdowns)
        burger = await page.query_selector("button[aria-label*='menu' i], button[aria-expanded]")
        if burger and args.vp in ("mobile", "narrow", "tablet"):
            await burger.click()
            await page.wait_for_timeout(600)
            state = await page.evaluate("() => { const m = document.querySelector('nav'); return m ? {display: getComputedStyle(m).display, links: m.querySelectorAll('a').length} : null }")
            await page.screenshot(path=f"{outdir}/{base}.menu-open.png")
            findings.append({"probe": "mobile-menu", "state": state})
            await burger.click() if state else None
            await page.wait_for_timeout(400)
        # 3. tabs probe
        tabs = await page.query_selector_all("[role=tab], [data-qa-tab]")
        if tabs:
            for t in tabs[:6]:
                await t.click()
                await page.wait_for_timeout(500)
            await page.screenshot(path=f"{outdir}/{base}.tab-cycled.png")
            findings.append({"probe": "tabs", "count": len(tabs)})
        # 4. accordions
        sums = await page.query_selector_all("summary, [data-qa-accordion]")
        if sums:
            for s in sums[:5]:
                try:
                    await s.click()
                    await page.wait_for_timeout(300)
                except Exception:
                    pass
            await page.screenshot(path=f"{outdir}/{base}.accordion-open.png")
            findings.append({"probe": "accordions", "count": len(sums)})
        # 5. hover states (desktop only)
        if args.vp in ("wide", "desktop", "laptop"):
            hovers = await page.query_selector_all("a, button")
            for h in list(hovers)[:8]:
                try:
                    await h.hover()
                    await page.wait_for_timeout(250)
                except Exception:
                    pass
            await page.screenshot(path=f"{outdir}/{base}.hovered.png")
        # 6. keyboard nav
        await page.keyboard.press("Tab")
        for _ in range(6):
            await page.keyboard.press("Tab")
        focused = await page.evaluate("() => document.activeElement ? document.activeElement.tagName + '.' + (document.activeElement.className||'').toString().slice(0,40) : null")
        findings.append({"probe": "keyboard-tab", "reached": focused})
        # 7. reduced motion rerun
        await ctx.close(); await browser.close()
        async with async_playwright() as p2:
            browser2 = await p2.chromium.launch(headless=True)
            ctx2, page2 = await new_page(browser2, args.vp, reduced_motion=True)
            m2 = await load(page2, args.route, 2.0)
            findings.append({"probe": "reduced-motion", "console_errors": len(m2["pageerrors"])})
            await ctx2.close(); await browser2.close()
    out = {"route": args.route, "viewport": args.vp, "interact_inventory": inv, "findings": findings}
    with open(f"{outdir}/{base}.interact.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"route": args.route, "vp": args.vp, "interactive_count": len(inv),
                      "findings": findings}, indent=1)[:3000])


TOKENS_JS = r"""
(() => {
  const out = {sections: [], h1: null, h2s: [], buttons: [], container: null, header: null};
  const pick = (el, props) => { const cs = getComputedStyle(el); const r = {}; for (const p of props) r[p] = cs[p]; return r; };
  const rects = (el) => { const r = el.getBoundingClientRect(); return {w: Math.round(r.width), h: Math.round(r.height), x: Math.round(r.x), y: Math.round(r.y)}; };
  const main = document.querySelector('main') || document.body;
  const secs = Array.from(main.querySelectorAll('section'));
  for (const s of secs) {
    const h = s.querySelector('h1,h2,h3');
    out.sections.push({rect: rects(s), padding: pick(s, ['paddingTop','paddingBottom','paddingLeft','paddingRight']),
      bg: getComputedStyle(s).backgroundColor,
      heading: h ? {text: h.textContent.trim().slice(0, 50), style: pick(h, ['fontSize','fontWeight','letterSpacing','lineHeight','fontFamily'])} : null});
  }
  const h1 = document.querySelector('h1');
  if (h1) out.h1 = {rect: rects(h1), style: pick(h1, ['fontSize','fontWeight','letterSpacing','lineHeight','fontFamily'])};
  for (const h2 of Array.from(document.querySelectorAll('h2')).slice(0, 4)) {
    out.h2s.push({rect: rects(h2), style: pick(h2, ['fontSize','fontWeight','letterSpacing','lineHeight'])});
  }
  for (const b of Array.from(document.querySelectorAll('a[class*=btn], button[class*=btn], a[class*=Button], [class*=cta] a')).slice(0, 8)) {
    out.buttons.push({rect: rects(b), style: pick(b, ['paddingTop','paddingBottom','paddingLeft','paddingRight','fontSize','fontWeight','letterSpacing','borderRadius','backgroundColor','border']),
      text: b.textContent.trim().slice(0, 30)});
  }
  const cont = document.querySelector('main > section > div, main section:first-of-type > div');
  if (cont) out.container = {rect: rects(cont)};
  const hd = document.querySelector('header');
  if (hd) out.header = {rect: rects(hd), style: pick(hd, ['height','position','backgroundColor','borderBottom'])};
  return out;
})()
"""


def cmd_tokens(args):
    from playwright.async_api import async_playwright
    import asyncio
    outdir = f"{EV}/tokens"
    os.makedirs(outdir, exist_ok=True)
    base = slug(args.route, args.vp)
    async def run():
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            ctx, page = await new_page(browser, args.vp)
            await load(page, args.route, 2.0)
            data = await page.evaluate(TOKENS_JS)
            await ctx.close(); await browser.close()
            return data
    data = asyncio.run(run())
    with open(f"{outdir}/{base}.json", "w") as f:
        json.dump({"route": args.route, "viewport": args.vp, "tokens": data}, f, indent=1)
    secs = data["sections"]
    print(f"route={args.route} vp={args.vp} sections={len(secs)}")
    for i, s in enumerate(secs):
        hg = (s.get('heading') or {}).get('style', {}).get('fontSize', '-')
        txt = (s.get('heading') or {}).get('text', '')[:34]
        print(f"  s{i:02d} w={s['rect']['w']} pad={s['padding']['paddingTop']}/{s['padding']['paddingBottom']} bg={s['bg']} h={hg} {txt!r}")
    if data.get("h1"):
        print(f"  H1 {data['h1']['rect']['w']}x{data['h1']['rect']['h']} fs={data['h1']['style']['fontSize']} fw={data['h1']['style']['fontWeight']} ls={data['h1']['style']['letterSpacing']}")


def load_registry(path=REG):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"defects": []}


def cmd_defect(args):
    regpath = args.file or REG
    reg = load_registry(regpath)
    if args.add:
        fields = json.loads(args.add)
        d = {"id": f"D{len(reg['defects'])+1:03d}", "url": fields.get("url"), "section": fields.get("section"),
             "viewport": fields.get("viewport"), "repro": fields.get("repro"), "evidence": fields.get("evidence"),
             "description": fields.get("description"), "severity": fields.get("severity", "P2"),
             "root_cause": fields.get("root_cause"), "correction": fields.get("correction"),
             "agent": fields.get("agent"), "verification": "OPEN"}
        reg["defects"].append(d)
        with open(regpath, "w") as f:
            json.dump(reg, f, indent=1)
        print(f"added {d['id']}: {d['description'][:80]}")
    elif args.list:
        for d in reg["defects"]:
            print(f"{d['id']} {d['severity']} {d['verification']:8} {d['viewport'] or '-':8} {d['url']}: {d['description'][:90]}")
        print(f"total in {regpath}: {len(reg['defects'])}")
    elif args.json:
        print(json.dumps(reg, indent=1))
    elif args.verify:
        # mark verified in production: --verify D001,P0-fixed
        ids, note = args.verify.split(":") if ":" in args.verify else (args.verify, "")
        for d in reg["defects"]:
            if d["id"] in ids.split(","):
                d["verification"] = "VERIFIED-PRODUCTION"
                d["verify_note"] = note
        with open(regpath, "w") as f:
            json.dump(reg, f, indent=1)
        print("verified:", ids)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("capture")
    c.add_argument("--route", required=True); c.add_argument("--vp", default="desktop")
    c.add_argument("--tag", default="probe"); c.add_argument("--wait", type=float, default=3.0)
    c.add_argument("--sections", action="store_true")
    c.set_defaults(func=cmd_capture)
    g = sub.add_parser("geometry")
    g.add_argument("--route", required=True); g.add_argument("--vp", default="desktop")
    g.set_defaults(func=cmd_geometry)
    i = sub.add_parser("interact")
    i.add_argument("--route", required=True); i.add_argument("--vp", default="desktop"); i.add_argument("--tag", default="probe")
    i.set_defaults(func=cmd_interact)
    t2 = sub.add_parser("tokens")
    t2.add_argument("--route", required=True); t2.add_argument("--vp", default="desktop")
    t2.set_defaults(func=cmd_tokens)
    d = sub.add_parser("defect")
    d.add_argument("--add"); d.add_argument("--list", action="store_true")
    d.add_argument("--json", action="store_true"); d.add_argument("--verify")
    d.add_argument("--file")
    d.set_defaults(func=cmd_defect)
    args = ap.parse_args()
    if not hasattr(args, "func"):
        ap.print_help(); return
    fn = args.func
    import asyncio
    if asyncio.iscoroutinefunction(fn):
        asyncio.run(fn(args))
    else:
        fn(args)


if __name__ == "__main__":
    main()
