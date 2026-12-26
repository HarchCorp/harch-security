#!/usr/bin/env python3
"""C3r2 — THE PRECISION AUDITOR. Challenge probe of round-1 claimed fixes.

Challenge items (all measured in DOM on production, commit c4aa9d5):
 1. hero windows auto-height: 4 platform routes @390 + @1440 — clip, empty tail, tall-ness
 2. 'sequence · 0N steps' count on 4 solutions routes
 3. /contact selects styled (appearance-none + mono chevron) & INCIDENT chip padding
 4. kill-chain: note-vs-nodebox overlap, node-3 meta vs dashed connector
 5. floating cards opacity, solutions hero micro-label font floors,
    /writing plate below-lg, /guides h1 balance

Out: qa/chantier141/evidence/C3r2/challenge.json (+ screenshots)
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
EV = f"{ROOT}/qa/chantier141/evidence/C3r2"
os.makedirs(EV, exist_ok=True)

VPS = {"mobile": (390, 844, True), "desktop": (1440, 900, False), "laptop": (1280, 800, False), "tablet": (768, 1024, False)}

HERO_ROUTES = ["/platform/black-box", "/platform/code-review", "/platform/agents", "/platform/white-box", "/platform/cloud"]
SOL_ROUTES = ["/solutions/enterprise", "/solutions/security-teams", "/solutions/startups", "/solutions/engineering-teams"]

# ---------- challenge 1: hero windows ----------
WIN_JS = r"""
(() => {
  const secs = Array.from(document.querySelectorAll('main section'));
  const hero = secs[0] && secs[0].parentElement ? secs[0] : document.querySelector('main');
  const out = [];
  const scope = hero || document.querySelector('main');
  for (const el of scope.querySelectorAll('*')) {
    const cs = getComputedStyle(el);
    if (cs.overflowY !== 'hidden' && cs.overflowX !== 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.height < 150 || r.width < 200) continue;
    // only the deepest such wrappers (skip ancestors of another overflow-hidden)
    let nested = false;
    for (const other of scope.querySelectorAll('*')) {
      if (other === el) continue;
      const cs2 = getComputedStyle(other);
      if ((cs2.overflowY === 'hidden' || cs2.overflowX === 'hidden') && other.contains(el)) {
        const r2 = other.getBoundingClientRect();
        if (r2.height >= 150 && r2.width >= 200) { nested = true; break; }
      }
    }
    if (nested) continue;
    // measure children extents
    let maxBottom = -Infinity, maxRight = -Infinity, minTop = Infinity;
    const kids = el.querySelectorAll('*');
    let clippedBottom = 0, clippedRight = 0, worstBottom = 0, worstText = null;
    for (const k of kids) {
      const kr = k.getBoundingClientRect();
      if (kr.height < 2 && kr.width < 2) continue;
      maxBottom = Math.max(maxBottom, kr.bottom); maxRight = Math.max(maxRight, kr.right);
      minTop = Math.min(minTop, kr.top);
      if (kr.bottom > r.bottom + 2 && kr.top < r.bottom - 4) {
        clippedBottom++;
        const over = kr.bottom - r.bottom;
        if (over > worstBottom) { worstBottom = over; worstText = (k.textContent||'').trim().slice(0,40); }
      }
      if (kr.right > r.right + 2 && kr.left < r.right - 4) clippedRight++;
    }
    const emptyTail = Math.round(r.bottom - (maxBottom > -Infinity ? maxBottom : r.bottom));
    const emptyRight = Math.round(r.right - (maxRight > -Infinity ? maxRight : r.right));
    out.push({
      cls: (el.className || '').toString().slice(0, 90),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      vh_ratio: +(r.height / window.innerHeight).toFixed(2),
      clippedBottom, clippedRight, worstBottom: Math.round(worstBottom), worstText,
      emptyTail, emptyRight,
      childCount: kids.length
    });
  }
  return out.slice(0, 8);
})()
"""

# ---------- challenge 2: sequence label ----------
SEQ_JS = r"""
(() => {
  const hits = [];
  const walk = (el) => {
    for (const c of el.children) walk(c);
    if (el.children.length === 0) {
      const t = (el.textContent || '').trim();
      if (/sequence\s*·\s*\d+\s+steps/i.test(t)) {
        const r = el.getBoundingClientRect();
        hits.push({t: t.slice(0, 40), fs: getComputedStyle(el).fontSize,
                   rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
                   cls: (el.className || '').toString().slice(0, 60)});
      }
    }
  };
  walk(document.querySelector('main') || document.body);
  return hits;
})()
"""

# ---------- challenge 3: contact ----------
CONTACT_JS = r"""
(() => {
  const selects = Array.from(document.querySelectorAll('select')).map(s => {
    const cs = getComputedStyle(s); const r = s.getBoundingClientRect();
    return {id: s.id, appearance: cs.appearance, bgImage: (cs.backgroundImage || '').slice(0, 60),
            bgSize: cs.backgroundSize, bgPos: cs.backgroundPosition,
            fontFamily: cs.fontFamily.slice(0, 24), fontSize: cs.fontSize,
            pad: [cs.paddingTop, cs.paddingRight, cs.paddingBottom, cs.paddingLeft],
            h: Math.round(r.height), w: Math.round(r.width), radius: cs.borderRadius,
            border: cs.borderColor + ' ' + cs.borderWidth};
  });
  const input = document.querySelector('input:not([type=hidden])');
  const inputCs = input ? getComputedStyle(input) : null;
  const chips = Array.from(document.querySelectorAll('code, span, b')).filter(e =>
    /^(INCIDENT|GENERAL|T$)$/i.test((e.textContent || '').trim())).slice(0, 6).map(e => {
    const cs = getComputedStyle(e); const r = e.getBoundingClientRect();
    return {t: (e.textContent || '').trim(), pad: [cs.paddingTop, cs.paddingRight, cs.paddingBottom, cs.paddingLeft],
            fs: cs.fontSize, lh: cs.lineHeight, h: Math.round(r.height), w: Math.round(r.width),
            cls: (e.className || '').toString().slice(0, 40)};
  });
  return {selects, input: inputCs ? {pad: [inputCs.paddingTop, inputCs.paddingRight], h: inputCs.height,
          fontSize: inputCs.fontSize, radius: inputCs.borderRadius} : null, chips};
})()
"""

# ---------- challenge 4: kill-chain ----------
KILLCHAIN_JS = r"""
(() => {
  let target = null;
  for (const svg of Array.from(document.querySelectorAll('main svg'))) {
    const texts = svg.querySelectorAll('text');
    for (const t of texts) if (/checkout\.meridian\.shop/.test(t.textContent || '')) { target = svg; break; }
    if (target) break;
  }
  if (!target) return {found: false};
  const svgR = target.getBoundingClientRect();
  const texts = Array.from(target.querySelectorAll('text')).map(t => {
    const r = t.getBoundingClientRect();
    return {t: (t.textContent || '').trim().slice(0, 34),
            rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]};
  });
  const rects = Array.from(target.querySelectorAll('rect')).map(rc => {
    const r = rc.getBoundingClientRect();
    return {rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
            dash: getComputedStyle(rc).strokeDasharray};
  }).filter(o => o.rect[2] >= 24 && o.rect[3] >= 24);
  // 1. text vs node-box overlap (tolerance 1px)
  const overlaps = [];
  for (const l of texts) {
    if (/^\d\d$/.test(l.t)) continue; // step numbers live inside boxes by design
    const [lx, ly, lw, lh] = l.rect;
    for (const b of rects) {
      const [bx, by, bw, bh] = b.rect;
      const ox = Math.min(lx + lw, bx + bw) - Math.max(lx, bx);
      const oy = Math.min(ly + lh, by + bh) - Math.max(ly, by);
      if (ox > 1 && oy > 1) overlaps.push({label: l.t, box: [bx, by, bw, bh], ov: [Math.round(ox), Math.round(oy)]});
    }
  }
  // 2. dashed connector paths vs text — sample points along each dashed path
  const dashedHits = [];
  const dashed = Array.from(target.querySelectorAll('path, line')).filter(pp => {
    const da = getComputedStyle(pp).strokeDasharray;
    return da && da !== 'none' && getComputedStyle(pp).strokeWidth !== '0px';
  });
  for (const pp of dashed) {
    const len = pp.getTotalLength ? pp.getTotalLength() : 0;
    if (!len) continue;
    const pr = pp.getBoundingClientRect();
    for (let i = 0; i <= 60; i++) {
      const pt = pp.getPointAtLength(len * i / 60);
      const px = svgR.left === undefined ? 0 : 0; // point is in svg user units
      // convert user units -> client: use svg.createSVGPoint + matrix transform
      const ctm = pp.getScreenCTM && pp.getCTM ? null : null;
      break; // handle conversion below outside loop
    }
    // fallback: transform path bbox to client and check against texts
    const hits = [];
    for (const l of texts) {
      const [lx, ly, lw, lh] = l.rect;
      // sample the path in user space via getPointAtLength, map with screen CTM
      let crosses = false;
      try {
        const matrix = target.getScreenCTM().inverse();
        for (let i = 0; i <= 40; i++) {
          const p = pp.getPointAtLength(len * i / 40);
          // map client point back to user coords of svg
          const dp = target.createSVGPoint(); dp.x = p.x; dp.y = p.y;
          // p is already in user units of the svg's coordinate system (same viewBox)
          // text bboxes were client-based: convert text rect to svg user units
          const inv = target.getScreenCTM().inverse();
          const corners = [[lx, ly], [lx + lw, ly + lh]];
          // simpler: convert sampled path point to client coords
          const cp = target.createSVGPoint(); cp.x = p.x; cp.y = p.y;
          const cc = cp.matrixTransform(target.getScreenCTM());
          if (cc.x >= lx && cc.x <= lx + lw && cc.y >= ly && cc.y <= ly + lh) { crosses = true; break; }
        }
      } catch (e) { crosses = false; }
      if (crosses) hits.push(l.t);
    }
    if (hits.length) dashedHits.push({pathRect: [Math.round(pr.x), Math.round(pr.y), Math.round(pr.width), Math.round(pr.height)], texts: hits});
  }
  // 3. per-node: label/note/meta clearance (above-midline nodes)
  const nodes = [];
  for (const b of rects) {
    const [bx, by, bw, bh] = b.rect;
    const inside = texts.filter(l => l.rect[0] >= bx - 2 && l.rect[0] < bx + bw && l.rect[1] >= by - 2 && l.rect[1] < by + bh);
    const near = texts.filter(l => {
      const [lx, ly, lw, lh] = l.rect;
      const cx = lx + lw / 2;
      return Math.abs(cx - (bx + bw / 2)) < bw * 1.4 && ly + lh < by + 4 && ly + lh > by - 120;
    });
    for (const l of near) nodes.push({box: [bx, by, bw, bh], label: l.t, gap: by - (l.rect[1] + l.rect[3])});
  }
  return {found: true, svgRect: [Math.round(svgR.x), Math.round(svgR.y), Math.round(svgR.width), Math.round(svgR.height)],
          texts, rects, overlaps, dashedHits, nodes};
})()
"""

# ---------- challenge 5a: floating cards opacity ----------
FLOAT_JS = r"""
(() => {
  const els = Array.from(document.querySelectorAll('main [class*="bg-[#0a0a0c]"], main .shadow-\\[0_38px'));
  return els.map(e => {
    const cs = getComputedStyle(e); const r = e.getBoundingClientRect();
    return {bg: cs.backgroundColor, opacity: cs.opacity, backdrop: cs.backdropFilter,
            cls: (e.className || '').toString().slice(0, 110),
            rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
            visible: r.width > 50 && r.height > 50};
  }).slice(0, 6);
})()
"""

# ---------- challenge 5b: hero micro-labels floor ----------
MICRO_JS = r"""
(() => {
  const sec = document.querySelector('main section');
  const scope = sec || document.querySelector('main');
  const smalls = [];
  for (const e of scope.querySelectorAll('*')) {
    if (e.children.length > 0) continue;
    const t = (e.textContent || '').trim();
    if (t.length < 2 || t.length > 40) continue;
    const fs = parseFloat(getComputedStyle(e).fontSize);
    if (fs < 9.5) smalls.push({t: t.slice(0, 34), fs, cls: (e.className || '').toString().slice(0, 70)});
  }
  return smalls.slice(0, 60);
})()
"""

# ---------- challenge 5c: writing plate below lg ----------
PLATE_JS = r"""
(() => {
  const wrap = document.querySelector('.plate-wrap');
  const mask = document.querySelector('.plate-mask');
  if (!wrap) return {found: false};
  const r = wrap.getBoundingClientRect();
  return {found: true,
    wrapRect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
    h: Math.round(r.height),
    mask: mask ? {maskImage: (getComputedStyle(mask).maskImage || getComputedStyle(mask).getPropertyValue('-webkit-mask-image') || 'none').slice(0, 140),
                  webkit: getComputedStyle(mask).getPropertyValue('-webkit-mask-image').slice(0, 140)} : null};
})()
"""

# ---------- challenge 5d: guides h1 balance ----------
H1BAL_JS = r"""
(() => {
  const h1 = document.querySelector('h1');
  if (!h1) return {found: false};
  const spans = Array.from(h1.querySelectorAll('span'));
  const measure = (el) => {
    const rg = document.createRange(); rg.selectNodeContents(el);
    const rects = Array.from(rg.getClientRects()).filter(r => r.width > 1);
    // merge rects on same line
    const lines = [];
    for (const r of rects) {
      const last = lines[lines.length - 1];
      if (last && Math.abs(last.y - r.y) < 4) { last.w = Math.max(last.x + last.w, r.x + r.width) - last.x; }
      else lines.push({x: r.x, y: r.y, w: r.width, h: r.height});
    }
    return lines.map(l => ({x: Math.round(l.x), w: Math.round(l.w)}));
  };
  const cs = getComputedStyle(h1);
  return {found: true, wrap: cs.textWrap || cs.getPropertyValue('text-wrap'),
    fs: cs.fontSize, spanCount: spans.length,
    spans: spans.map(s => ({text: (s.textContent || '').trim().slice(0, 60), lines: measure(s)})),
    h1Lines: measure(h1)};
})()
"""


async def load(page, path, wait=2.5, settle=True):
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)[:200]))
    await page.goto(BASE + path, wait_until="networkidle", timeout=60000)
    await page.wait_for_timeout(int(wait * 1000))
    if settle:  # run reveals: scroll through then back
        total = await page.evaluate("document.documentElement.scrollHeight")
        y = 0
        while y <= total:
            await page.evaluate(f"window.scrollTo(0, {y})")
            await page.wait_for_timeout(150)
            y += 800
        await page.evaluate("window.scrollTo(0, 0)")
        await page.wait_for_timeout(400)
    return errs


async def run():
    out = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # ============ challenge 1: hero windows ============
        win = {}
        for vp in ("mobile", "desktop"):
            w, h, mob = VPS[vp]
            ctx = await browser.new_context(viewport={"width": w, "height": h}, is_mobile=mob, has_touch=mob,
                                            device_scale_factor=2 if vp == "desktop" else 2)
            pg = await ctx.new_page()
            win[vp] = {}
            for route in HERO_ROUTES:
                await load(pg, route, wait=2.0, settle=True)
                win[vp][route] = await pg.evaluate(WIN_JS)
                name = route.strip("/").replace("/", "-") or "home"
                if route in ("/platform/black-box", "/platform/white-box"):
                    await pg.screenshot(path=f"{EV}/{name}.{vp}.hero.full.png", full_page=False)
            await ctx.close()
        out["hero_windows"] = win

        # ============ challenge 2: sequence labels ============
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        pg = await ctx.new_page()
        seq = {}
        for route in SOL_ROUTES:
            await load(pg, route, wait=1.5, settle=False)
            seq[route] = await pg.evaluate(SEQ_JS)
        out["sequence_labels"] = seq
        await ctx.close()

        # ============ challenge 3: contact ============
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        pg = await ctx.new_page()
        await load(pg, "/contact", wait=2.0, settle=False)
        out["contact"] = await pg.evaluate(CONTACT_JS)
        await pg.screenshot(path=f"{EV}/contact.desktop.png", full_page=True)
        await ctx.close()

        # ============ challenge 4: kill-chain ============
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        pg = await ctx.new_page()
        await load(pg, "/", wait=2.5, settle=True)
        # scroll kill-chain into view
        await pg.evaluate("window.scrollTo(0, 2600)")
        await pg.wait_for_timeout(1600)
        out["killchain"] = await pg.evaluate(KILLCHAIN_JS)
        await pg.screenshot(path=f"{EV}/home.killchain.png", full_page=False)
        # challenge 5a floating cards (xl: only >= 1280)
        out["floating_cards"] = await pg.evaluate(FLOAT_JS)
        await ctx.close()

        # ============ challenge 5b: micro-labels ============
        micro = {}
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        pg = await ctx.new_page()
        for route in SOL_ROUTES:
            await load(pg, route, wait=1.5, settle=False)
            micro[route] = await pg.evaluate(MICRO_JS)
        out["hero_micro_labels"] = micro
        await ctx.close()

        # ============ challenge 5c: writing plate @ tablet ============
        ctx = await browser.new_context(viewport={"width": 768, "height": 1024})
        pg = await ctx.new_page()
        await load(pg, "/writing", wait=2.0, settle=False)
        out["writing_plate_tablet"] = await pg.evaluate(PLATE_JS)
        # pixel analysis of plate region
        plate = out["writing_plate_tablet"]
        if plate.get("found"):
            x, y, w, h = plate["wrapRect"]
            await pg.screenshot(path=f"{EV}/writing.tablet.plate.png", clip={"x": 0, "y": 0, "width": 768, "height": 1024})
        # also at 390 for the blank-panel claim
        await ctx.close()
        ctx = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pg = await ctx.new_page()
        await load(pg, "/writing", wait=2.0, settle=False)
        out["writing_plate_mobile"] = await pg.evaluate(PLATE_JS)
        await pg.screenshot(path=f"{EV}/writing.mobile.png", full_page=True)
        await ctx.close()

        # ============ challenge 5d: guides h1 balance ============
        bal = {}
        for vp in ("laptop", "tablet"):
            ctx = await browser.new_context(viewport={"width": VPS[vp][0], "height": VPS[vp][1]})
            pg = await ctx.new_page()
            await load(pg, "/guides/cloud-attack-paths", wait=2.0, settle=False)
            bal[vp] = await pg.evaluate(H1BAL_JS)
            h1r = await pg.evaluate("(() => { const r = document.querySelector('h1').getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; })()")
            await pg.screenshot(path=f"{EV}/guides-cloud-attack-paths.h1.{vp}.png",
                                clip={"x": max(0, h1r[0] - 40), "y": max(0, h1r[1] - 30), "width": 420, "height": h1r[3] + 60})
            await ctx.close()
        out["guides_h1"] = bal
        await browser.close()

    with open(f"{EV}/challenge.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:9000])


asyncio.run(run())
