"""Shared harness for C1 (desktop interaction & motion-quality audit, chantier 142).

Real Playwright sessions against the LIVE sites; evidence written to
qa/chantier142/evidence/C1/ as we go. Pixel-diff via PIL ImageChops (tol=12,
same convention as the other teams).
"""

import json
import os

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

SITES = {
    "trident": "https://trident.security",
    "harch": "https://harchsecurity.tech",
}

HERE = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.normpath(os.path.join(HERE, "..", "evidence", "C1"))

VIEWPORTS = {
    "1440x900": (1440, 900),
    "1920x1080": (1920, 1080),
}


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def new_context(browser, vp_name, reduced_motion="no-preference"):
    w, h = VIEWPORTS[vp_name]
    return browser.new_context(
        viewport={"width": w, "height": h},
        device_scale_factor=1,
        reduced_motion=reduced_motion,
    )


def goto(page, site, route, settle=2500):
    page.goto(SITES[site] + route, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(settle)
    return page


# ---------------------------------------------------------------- diff ----

def diff_pct(a_path, b_path, region=None, tol=12):
    """Percent of pixels changed between two same-size captures."""
    a = Image.open(a_path).convert("RGB")
    b = Image.open(b_path).convert("RGB")
    if region:
        x, y, w, h = region
        if a.size[0] < x + w or a.size[1] < y + h:
            return None
        a = a.crop((x, y, x + w, y + h))
        b = b.crop((x, y, x + w, y + h))
    if a.size != b.size:
        return None
    diff = ImageChops.difference(a, b)
    bbox = diff.getbbox()
    if not bbox:
        return 0.0
    hist = diff.convert("L").histogram()
    changed = sum(hist[tol:])  # pixels with channel delta > tol
    total = a.size[0] * a.size[1]
    return round(100.0 * changed / total, 3)


# ------------------------------------------------------- element tagging ----
# Tag candidate interactive elements with data-c1 ids and classify them.

TAG_JS = r"""
(caps) => {
  const seen = new Set();
  const out = [];
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return false;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false;
    return true;
  };
  const sel = 'a, button, [role=button], [role=tab], summary, input, textarea, select, label';
  const els = [...document.querySelectorAll(sel)];
  let i = 0;
  for (const el of els) {
    if (!visible(el)) continue;
    if (seen.has(el)) continue;
    const r = el.getBoundingClientRect();
    const inHeader = !!el.closest('header');
    const tag = el.tagName;
    const role = el.getAttribute('role');
    let cls;
    const isForm = ['INPUT','TEXTAREA','SELECT','LABEL'].includes(tag);
    if (isForm) cls = 'input';
    else if (inHeader) cls = 'nav';
    else if (role === 'tab' || el.getAttribute('aria-selected') !== null) cls = 'tab';
    else if (el.closest('details,[role=accordion]') || tag === 'SUMMARY') cls = 'accordion';
    else if (tag === 'BUTTON' || role === 'button') cls = 'button';
    else if (tag === 'A') {
      const hasHeading = !!el.querySelector('h1,h2,h3,h4');
      const area = r.width * r.height;
      if (hasHeading || (area > 12000 && el.querySelector('p,svg,img,div'))) cls = 'card';
      else cls = 'link';
    } else cls = 'other';
    const d = el.ownerDocument;
    el.setAttribute('data-c1', String(i));
    seen.add(el);
    const txt = (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 70);
    out.push({
      i: i, cls: cls, tag: tag,
      text: txt,
      href: (tag === 'A' ? el.getAttribute('href') : null),
      rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)],
      yDoc: Math.round(r.y + scrollY),
    });
    i++;
  }
  // apply per-class caps by picking evenly spread elements
  const byCls = {};
  for (const e of out) (byCls[e.cls] = byCls[e.cls] || []).push(e);
  const keep = new Set();
  for (const [cls, list] of Object.entries(byCls)) {
    const cap = caps[cls] || 6;
    list.sort((a, b) => a.yDoc - b.yDoc);
    if (cls === 'nav') { for (const e of list) keep.add(e.i); continue; }
    const n = Math.min(cap, list.length);
    for (let k = 0; k < n; k++) {
      const idx = Math.round(k * (list.length - 1) / Math.max(1, n - 1));
      keep.add(list[idx].i);
    }
  }
  return {all: out, kept: [...keep]};
}
"""

STYLE_FIELDS = r"""
  const pick = (cs) => ({
    transitionProperty: cs.transitionProperty,
    transitionDuration: cs.transitionDuration,
    transitionTimingFunction: cs.transitionTimingFunction,
    transitionDelay: cs.transitionDelay,
    animationName: cs.animationName,
    animationDuration: cs.animationDuration,
    animationTimingFunction: cs.animationTimingFunction,
    animationIterationCount: cs.animationIterationCount,
    transform: cs.transform === 'none' ? 'none' : cs.transform.slice(0, 90),
    translate: cs.translate, scale: cs.scale, rotate: cs.rotate,
    color: cs.color,
    backgroundColor: cs.backgroundColor,
    borderColor: cs.borderColor,
    boxShadow: cs.boxShadow === 'none' ? 'none' : cs.boxShadow.slice(0, 120),
    opacity: cs.opacity,
    cursor: cs.cursor,
    textDecorationLine: cs.textDecorationLine,
    filter: cs.filter === 'none' ? 'none' : cs.filter.slice(0, 90),
    outlineWidth: cs.outlineWidth, outlineStyle: cs.outlineStyle,
    outlineColor: cs.outlineColor, outlineOffset: cs.outlineOffset,
    fontFamily: cs.fontFamily.split(',')[0],
    fontSize: cs.fontSize,
  });
"""

SNAP_JS = r"""
(i) => {
  const el = document.querySelector('[data-c1="' + i + '"]');
  if (!el) return null;
  const cs = getComputedStyle(el);
PICKDEF
  const pseudo = (p) => {
    const s = getComputedStyle(el, p);
    return {
      content: (s.content || 'none').slice(0, 40),
      width: s.width, height: s.height,
      transform: s.transform === 'none' ? 'none' : s.transform.slice(0, 80),
      opacity: s.opacity,
      backgroundColor: s.backgroundColor,
      transitionDuration: s.transitionDuration,
      transitionProperty: s.transitionProperty,
    };
  };
  // children snapshot: first 8 descendants carrying transform/transition
  const kids = [];
  for (const d of el.querySelectorAll('*')) {
    if (kids.length >= 8) break;
    const r = d.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const dc = getComputedStyle(d);
    const hasT = dc.transitionProperty !== 'none' && dc.transitionProperty !== 'all';
    const hasTr = dc.transform !== 'none' || dc.translate !== 'none' || dc.scale !== 'none';
    if (hasT || hasTr || (dc.animationName && dc.animationName !== 'none')) {
      kids.push({
        tag: d.tagName,
        cls: (typeof d.className === 'string' ? d.className : '').replace(/\s+/g, ' ').slice(0, 60),
        transform: dc.transform === 'none' ? 'none' : dc.transform.slice(0, 80),
        translate: dc.translate, scale: dc.scale,
        opacity: dc.opacity,
        transitionProperty: dc.transitionProperty,
        transitionDuration: dc.transitionDuration,
        transitionTimingFunction: dc.transitionTimingFunction,
        animationName: dc.animationName,
        backgroundColor: dc.backgroundColor,
        color: dc.color,
      });
    }
  }
  return {self: pick(cs), after: pseudo('::after'), beforeEl: pseudo('::before'), kids: kids};
}
""".replace("PICKDEF", STYLE_FIELDS)

# CSS-rule interaction census (same-origin CSSOM accessible on both sites)
CENSUS_JS = r"""
() => {
  const c = {sheets: 0, rules: 0, hover: 0, focusVisible: 0, active: 0,
             focusWithin: 0, focusAny: 0, transitionRules: 0, keyframes: 0,
             easings: {}, durations: {}, hoverSelectors: [], focusSelectors: []};
  const bump = (m, k) => { m[k] = (m[k] || 0) + 1; };
  const walk = (rules) => {
    for (const r of rules) {
      if (r.cssRules) { walk(r.cssRules); }
      if (r.type === 7) { c.keyframes++; continue; }
      const t = r.cssText || '';
      c.rules++;
      if (t.includes(':hover')) { c.hover++; if (c.hoverSelectors.length < 100) c.hoverSelectors.push((r.selectorText || '').slice(0, 110)); }
      if (t.includes(':focus-visible')) { c.focusVisible++; if (c.focusSelectors.length < 100) c.focusSelectors.push((r.selectorText || '').slice(0, 110)); }
      if (t.includes(':active')) c.active++;
      if (t.includes(':focus-within')) c.focusWithin++;
      if (/:focus(?!-)/.test(t)) c.focusAny++;
      const m = t.match(/transition(?:-duration|-timing-function|-property)?:\s*([^;]+);/);
      if (m) {
        c.transitionRules++;
        const v = m[1].trim().slice(0, 60);
        if (/transition-duration|transition:/.test(t)) {
          const dm = v.match(/([\d.]+m?s)/); if (dm) bump(c.durations, dm[1]);
        }
        const em = v.match(/(cubic-bezier\([^)]*\)|ease-in-out|ease-in(?!-out)|ease-out|ease|linear|steps\([^)]*\))/);
        if (em) bump(c.easings, em[1]);
      }
    }
  };
  for (const s of [...document.styleSheets]) {
    let rules; try { rules = s.cssRules; } catch (e) { continue; }
    c.sheets++;
    walk(rules);
  }
  return c;
}
"""

# Dropdown / popover open-state probe
DROPDOWN_STATE_JS = r"""
() => {
  const q = '[aria-expanded], [data-state], [role=menu], [role=dialog], [role=listbox], [data-radix-popper-content-wrapper], .popover, [data-side]';
  const out = {expanded: [], openState: [], menus: 0, menuItems: 0, tooltips: 0, titles: 0};
  for (const el of document.querySelectorAll(q)) {
    const r = el.getBoundingClientRect();
    const visible = r.width > 0 && r.height > 0;
    const ex = el.getAttribute('aria-expanded');
    if (ex === 'true' && visible) out.expanded.push((el.textContent || '').trim().slice(0, 40));
    if (el.getAttribute('data-state') === 'open' && visible) out.openState.push((typeof el.className === 'string' ? el.className : '').slice(0, 60));
    if ((el.getAttribute('role') === 'menu' || el.getAttribute('role') === 'listbox') && visible) { out.menus++; out.menuItems += el.querySelectorAll('a,button,[role=menuitem]').length; }
  }
  out.tooltips = document.querySelectorAll('[role=tooltip]').length;
  out.titles = document.querySelectorAll('[title]').length;
  return out;
}
"""


def dump(name, obj):
    with open(ev_path(name), "w") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
    return ev_path(name)
