"""C3-3 — CHALLENGE re-measurements of the other agents' highest-impact
V1 entries (chantier 142), with artifact-vs-real checks.

Challenged entries and their owners:
  A1-01 runs density gap (2402 vs 1360)          [re-measured in c3_baseline]
  A2-01 footer rendered twice                    [here: footers block]
  B1-01/B1-02 hero depth planes + floaters       [here: hero shadows + c3_baseline]
  A1-06/A1-12 heading system 3-7 line h2s        [here: headings block]
  B2-01/B2-03 mobile mock scale reflow vs glimpse[here: mockscale block]
  B3-05 mockup-data contradictions X1/X2/X3      [here: mockdata block]

Writes evidence/C3/c3challenge-*.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from c3_common import SITES, slow_scroll, save

from playwright.sync_api import sync_playwright

# ---------------------------------------------------------------- footers --
FOOTER_JS = r"""
() => {
  const fs = [...document.querySelectorAll('footer')];
  return {
    n: fs.length,
    footers: fs.map(f => {
      const r = f.getBoundingClientRect();
      const links = f.querySelectorAll('a').length;
      const words = (f.innerText || '').trim().split(/\s+/).filter(Boolean).length;
      return {y: Math.round(r.y + scrollY), w: Math.round(r.width),
              h: Math.round(r.height), links, words,
              head: (f.innerText || '').replace(/\s+/g,' ').trim().slice(0, 70)};
    }),
    docH: document.documentElement.scrollHeight,
  };
}
"""

# --------------------------------------------------------------- headings --
HEADING_JS = r"""
() => {
  const out = {h1: [], h2: []};
  const grab = (sel, key) => {
    for (const n of document.querySelectorAll(sel)) {
      const cs = getComputedStyle(n);
      const r = n.getBoundingClientRect();
      const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.2;
      const lines = Math.max(1, Math.round(r.height / lh));
      const txt = (n.textContent || '').replace(/\s+/g, ' ').trim();
      out[key].push({
        size: cs.fontSize, wt: cs.fontWeight,
        w: Math.round(r.width), h: Math.round(r.height), lines,
        words: txt.split(' ').filter(Boolean).length,
        chars: txt.length, ls: cs.letterSpacing,
        txt: txt.slice(0, 70),
      });
    }
  };
  grab('h1', 'h1'); grab('h2', 'h2');
  return out;
}
"""

# -------------------------------------------------------------- mock scale --
MOCKSCALE_JS = r"""
() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const main = document.querySelector('main') || document.body;
  const secs = [...main.querySelectorAll('section')];
  const hero = secs[0];
  const out = {vw, vh, heroH: Math.round(hero.getBoundingClientRect().height),
              scaled: [], bigBlocks: []};
  const walk = (root) => {
    for (const n of root.querySelectorAll('*')) {
      if (!(n instanceof HTMLElement)) continue;
      const cs = getComputedStyle(n);
      const tr = cs.transform;
      const r = n.getBoundingClientRect();
      if (tr && tr !== 'none' && tr.includes('matrix')) {
        // decompose scale from matrix
        const m = tr.match(/matrix\(([^)]+)\)/);
        if (m) {
          const pts = m[1].split(',').map(parseFloat);
          const sx = pts[0], sy = pts[3];
          if (Math.abs(sx - 1) > 0.01 || Math.abs(sy - 1) > 0.01) {
            out.scaled.push({
              cls: (n.className || '').toString().slice(0, 60),
              w: Math.round(r.width), h: Math.round(r.height),
              scale: Math.round(sx * 1000) / 1000,
              naturalW: Math.round(r.width / sx), naturalH: Math.round(r.height / sy),
              origin: cs.transformOrigin, tag: n.tagName.toLowerCase(),
            });
          }
        }
      }
      if (r.height > vh * 0.4 && r.width > 80)
        out.bigBlocks.push({tag: n.tagName.toLowerCase(),
                            w: Math.round(r.width), h: Math.round(r.height),
                            cls: (n.className || '').toString().slice(0, 60)});
    }
  };
  walk(hero);
  out.bigBlocks = out.bigBlocks.slice(0, 10);
  out.scaled = out.scaled.slice(0, 8);
  return out;
}
"""

# ----------------------------------------------------------------- mockdata --
MOCKDATA_JS = r"""
() => {
  const main = document.querySelector('main') || document.body;
  const secs = [...main.querySelectorAll('section')];
  const grab = (el) => (el.innerText || '').replace(/[ \t]+/g, ' ');
  const out = {hero: secs[0] ? grab(secs[0]).slice(0, 4000) : '',
               notes: secs[4] ? grab(secs[4]).slice(0, 2500) : '',
               standards: secs[5] ? grab(secs[5]).slice(0, 2000) : ''};
  return out;
}
"""

FLOATER_JS = r"""
() => {
  const main = document.querySelector('main') || document.body;
  const secs = [...main.querySelectorAll('section')];
  const hero = secs[0];
  const out = [];
  for (const n of hero.querySelectorAll('*')) {
    const cs = getComputedStyle(n);
    if (cs.position !== 'absolute') continue;
    const r = n.getBoundingClientRect();
    const w = r.width, h = r.height;
    if (w < window.innerWidth * 0.9 && h >= 60 && h <= 300 && w <= 500) {
      out.push({w: Math.round(w), h: Math.round(h), z: cs.zIndex,
                shadow: cs.boxShadow.slice(0, 160),
                txt: (n.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 80)});
    }
  }
  return out;
}
"""

SEARCH_TERMS = ["Exports", "Fix these first", "closes", "Repositories", "Code ",
                "Kill chain", "open findings", "closed", "30 days", "d21",
                "reproduced with proof", "In flight", "8.2", "F-001", "F-005"]


def find_context(text, terms):
    hits = []
    for t in terms:
        start = 0
        while True:
            i = text.find(t, start)
            if i < 0:
                break
            hits.append({"term": t,
                         "ctx": text[max(0, i - 60):i + 90].replace("\n", " ")})
            start = i + len(t)
            if len([h for h in hits if h["term"] == t]) >= 4:
                break
    return hits


def main():
    res = {}

    # ---- A2-01 footers -------------------------------------------------
    print("footers:")
    for site, routes, vps in (("harch", ["/", "/about"], [("390x844", 390, 844),
                                                          ("1440x900", 1440, 900)]),):
        base = SITES[site]
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for label, w, h in vps:
                ctx = browser.new_context(viewport={"width": w, "height": h})
                page = ctx.new_page()
                block = {}
                for route in routes:
                    page.goto(base + route, timeout=45000,
                              wait_until="domcontentloaded")
                    page.wait_for_timeout(800)
                    block[route] = page.evaluate(FOOTER_JS)
                    print(f"  {site} {label} {route}: footers="
                          f"{block[route]['n']} "
                          f"hs={[f['h'] for f in block[route]['footers']]}")
                res.setdefault("footers", {})[f"{site}-{label}"] = block
                ctx.close()
            browser.close()

    # ---- A1-06 headings -------------------------------------------------
    print("headings:")
    harch_routes = ["/solutions", "/solutions/startups", "/platform",
                    "/platform/agents", "/about", "/contact", "/how-it-works"]
    tri_routes = ["/products", "/about", "/how-it-works",
                  "/solutions/enterprise"]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        head = {}
        for site, routes in (("harch", harch_routes), ("trident", tri_routes)):
            head[site] = {}
            for route in routes:
                page.goto(SITES[site] + route, timeout=45000,
                          wait_until="domcontentloaded")
                page.wait_for_timeout(700)
                head[site][route] = page.evaluate(HEADING_JS)
                h1s = head[site][route]["h1"]
                h2s = head[site][route]["h2"]
                print(f"  {site} {route}: h1={[(x['size'], x['lines']) for x in h1s]}"
                      f" h2lines={[x['lines'] for x in h2s]}")
        res["headings"] = head
        ctx.close()
        browser.close()

    # ---- B2-01/B2-03 mock scale at 390 -----------------------------------
    print("mock scale @390:")
    mock = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        page = ctx.new_page()
        for site, route in (("harch", "/"), ("harch", "/platform/agents"),
                            ("harch", "/platform/black-box"),
                            ("trident", "/"), ("trident", "/about")):
            page.goto(SITES[site] + route, timeout=45000,
                      wait_until="domcontentloaded")
            page.wait_for_timeout(1200)
            key = f"{site}{route}"
            mock[key] = page.evaluate(MOCKSCALE_JS)
            m = mock[key]
            print(f"  {key}: scaled={[(s['scale'], s['w'], s['h']) for s in m['scaled']]}"
                  f" bigBlocks={[(b['w'], b['h']) for b in m['bigBlocks'][:4]]}")
        res["mockscale"] = mock
        ctx.close()
        browser.close()

    # ---- B3-05 mockup data coherence --------------------------------------
    print("mock data:")
    md = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        # home: wait for the typewriter to complete
        page.goto(SITES["harch"] + "/", timeout=45000,
                  wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        slow_scroll(page, step=700, dwell=0.12, settle=0.6)
        page.evaluate("window.scrollTo(0,0)")
        page.wait_for_timeout(12000)  # typewriter settle
        home = page.evaluate(MOCKDATA_JS)
        home["floaters"] = page.evaluate(FLOATER_JS)
        md["harch-home"] = home
        print("  harch home text captured:",
              len(home["hero"]), "chars hero /", len(home["notes"]),
              "notes /", len(home["standards"]), "standards; floaters:",
              len(home["floaters"]))
        # security-teams LedgerCard
        page.goto(SITES["harch"] + "/solutions/security-teams", timeout=45000,
                  wait_until="domcontentloaded")
        page.wait_for_timeout(1200)
        md["harch-security-teams"] = {
            "body": (page.evaluate("() => document.querySelector('main').innerText")
                     or "")[:6000]}
        # report page
        page.goto(SITES["harch"] + "/report", timeout=45000,
                  wait_until="domcontentloaded")
        page.wait_for_timeout(1200)
        md["harch-report"] = {
            "body": (page.evaluate("() => document.querySelector('main').innerText")
                     or "")[:6000]}
        ctx.close()
        browser.close()

    # term search
    md["hits"] = {}
    for key in ("harch-home", "harch-security-teams", "harch-report"):
        text = json.dumps(md[key], ensure_ascii=False)
        md["hits"][key] = find_context(text, SEARCH_TERMS)
    res["mockdata"] = md

    save("c3challenge-all.json", res)
    print("saved c3challenge-all.json")


if __name__ == "__main__":
    main()
