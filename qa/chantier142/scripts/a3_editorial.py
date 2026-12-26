"""Chantier 142 — A3 editorial composition measurement (binding instrument).

For every editorial route (Trident: /blog + 3 articles, /resources + 2 pages;
Harch: /writing + 4 articles, /guides + 4 guides) at 3 viewports:

  * full-page JPEG + 3 viewport crops (hero / mid / close seam)
  * DOM geometry of the reading column: modal paragraph x/width, chars-per-line
    (median over long paragraphs), font-size / line-height / family
  * side rails: sticky elements, width, top offset, live stickiness at mid-doc
  * figures (incl. hero figure): width vs column width, caption grammar
  * code blocks: width, chrome label, background, padding, font
  * heading ramp: computed h1..h4 size/weight/tracking per route
  * whitespace rhythm: paragraph margin rhythm, section padding, seam list
    (light/dark order + separator type + gap), footer entry gap

Usage:
  python3 a3_editorial.py --site trident --vw desktop
  python3 a3_editorial.py --site harch --vw laptop
Output: qa/chantier142/evidence/A3/editorial/{site}-{slug}-{vw}.json + shots.
"""
import argparse, json, os, statistics, sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "qa", "chantier142", "evidence", "A3", "editorial")

VPS = {"laptop": (1280, 800), "desktop": (1440, 900), "tablet": (768, 1024)}

ROUTES = {
    "trident": [
        "https://trident.security/blog",
        "https://trident.security/blog/pkgconf-env-shell-injection",
        "https://trident.security/blog/oracle-bounds-mismatch-vault-freeze",
        "https://trident.security/blog/cisco-cucm-rce",
        "https://trident.security/resources",
        "https://trident.security/resources/ai-penetration-testing",
        "https://trident.security/resources/cloud-attack-path-analysis",
    ],
    "harch": [
        "https://harchsecurity.tech/writing",
        "https://harchsecurity.tech/writing/anatomy-of-an-idor",
        "https://harchsecurity.tech/writing/dependency-confusion",
        "https://harchsecurity.tech/writing/ssrf-the-door-to-your-cloud",
        "https://harchsecurity.tech/writing/the-offensive-turn",
        "https://harchsecurity.tech/guides",
        "https://harchsecurity.tech/guides/ai-penetration-testing",
        "https://harchsecurity.tech/guides/choosing-an-ai-pentest-vendor",
        "https://harchsecurity.tech/guides/cloud-attack-paths",
        "https://harchsecurity.tech/guides/continuous-pentesting",
    ],
}

MEASURE_JS = r"""
() => {
  const lum = c => { const m = c.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/); return m ? (+m[1]*.2126 + +m[2]*.7152 + +m[3]*.0722)/255 : null; };
  const txt = el => el.textContent.trim().replace(/\s+/g,' ');
  const main = document.querySelector('main') || document.body;

  // ---- reading column: long visible paragraphs ----
  const ps = [...document.querySelectorAll('main p, article p, main li')]
    .filter(p => { const t = txt(p); if (t.length < 90) return false;
      const r = p.getBoundingClientRect(); if (r.width < 100) return false;
      const cs = getComputedStyle(p); if (cs.visibility==='hidden' || cs.display==='none') return false;
      // exclude nav/footer chrome
      if (p.closest('nav, footer, header nav')) return false; return true; });
  const groups = {};
  for (const p of ps) { const k = Math.round(p.getBoundingClientRect().x/8)*8; (groups[k] = groups[k]||[]).push(p); }
  let modalX = null, colP = [];
  const keys = Object.keys(groups).sort((a,b)=>groups[b].length-groups[a].length);
  if (keys.length) { modalX = +keys[0]; colP = groups[modalX]; }
  const cpl = [], widths = [], pStyles = [];
  for (const p of colP.slice(0, 24)) {
    const r = p.getBoundingClientRect(); const cs = getComputedStyle(p);
    const lh = parseFloat(cs.lineHeight) || (parseFloat(cs.fontSize)*1.5);
    const lines = Math.max(1, Math.round(r.height/lh));
    if (txt(p).length/lines > 8) cpl.push(+(txt(p).length/lines).toFixed(1));
    widths.push(+r.width.toFixed(1));
    if (pStyles.length < 2) pStyles.push({fs: cs.fontSize, lh: cs.lineHeight, ff: cs.fontFamily.split(',')[0], mt: cs.marginTop, mb: cs.marginBottom});
  }
  // column max-width ancestors of first column paragraph
  let maxW = [];
  if (colP.length) { let el = colP[0];
    for (let i=0;i<7 && el;i++) { const mw = getComputedStyle(el).maxWidth; if (mw && mw !== 'none') maxW.push(mw); el = el.parentElement; } }

  // ---- sticky rails ----
  const sticky = [];
  const walk = (el, d) => { if (d > 7 || sticky.length > 14) return;
    for (const c of el.children) { if (['SCRIPT','STYLE','NOSCRIPT','svg','path'].includes(c.tagName)) continue;
      const cs = getComputedStyle(c); const r = c.getBoundingClientRect();
      if (cs.position === 'sticky' && r.width > 20 && r.height > 20)
        sticky.push({tag: c.tagName.toLowerCase(), cls: (c.className||'').toString().slice(0,70),
                     w: +r.width.toFixed(0), h: +r.height.toFixed(0), x: +r.x.toFixed(0), top: cs.top, z: cs.zIndex,
                     label: (c.querySelector('p, h2, h3, summary') || {}).textContent ? txt(c.querySelector('p, h2, h3, summary')||c).slice(0,30) : null,
                     links: c.querySelectorAll('a').length});
      walk(c, d+1); } };
  walk(main, 0);

  // ---- figures ----
  const figs = [...document.querySelectorAll('article figure, main figure')].map(f => {
    const r = f.getBoundingClientRect(); const cap = f.querySelector('figcaption, caption');
    const cc = cap ? getComputedStyle(cap) : null;
    return {w: +r.width.toFixed(0), h: +r.height.toFixed(0), x: +r.x.toFixed(0), y: +Math.round(r.y),
            img: f.querySelector('img,svg,canvas') ? f.querySelector('img,svg,canvas').tagName.toLowerCase() : null,
            capText: cap ? txt(cap).slice(0,80) : null,
            capFs: cc ? cc.fontSize : null, capFf: cc ? cc.fontFamily.split(',')[0] : null,
            capTT: cc ? cc.textTransform : null};
  }).filter(f => f.h > 40);

  // hero media: large img/svg/canvas above the fold, outside figures
  const heroMedia = [...document.querySelectorAll('article img, main img, article svg, article canvas')]
    .filter(el => { const r = el.getBoundingClientRect(); return r.width > 400 && r.y > -100 && r.y < 1400 && !el.closest('figure'); })
    .slice(0,4).map(el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
      return {tag: el.tagName.toLowerCase(), w: +r.width.toFixed(0), h: +r.height.toFixed(0), x:+r.x.toFixed(0), y:+Math.round(r.y), radius: cs.borderRadius, parentCls: (el.parentElement.className||'').toString().slice(0,60)};});

  // ---- code blocks ----
  const codeBlocks = [...document.querySelectorAll('main pre, article pre')].slice(0,8).map(pre => {
    const r = pre.getBoundingClientRect(); const cs = getComputedStyle(pre);
    let chrome = null;
    const prev = pre.previousElementSibling;
    if (prev && getComputedStyle(prev).display !== 'none' && txt(prev)) chrome = txt(prev).slice(0,70);
    return {w: +r.width.toFixed(0), x: +r.x.toFixed(0), h: +r.height.toFixed(0), fs: cs.fontSize, ff: cs.fontFamily.split(',')[0],
            bg: cs.backgroundColor, pad: cs.padding, radius: cs.borderRadius, chrome};
  });

  // ---- heading ramp ----
  const ramp = {};
  for (const t of ['h1','h2','h3','h4']) {
    const els = [...document.querySelectorAll(`main ${t}, article ${t}`)].filter(el => {
      const r = el.getBoundingClientRect(); return r.width > 30 && r.height > 5 && !el.closest('nav,footer'); });
    if (els.length) { const cs = getComputedStyle(els[0]);
      ramp[t] = {n: els.length, fs: cs.fontSize, fw: cs.fontWeight, ls: cs.letterSpacing, lh: cs.lineHeight,
                 ff: cs.fontFamily.split(',')[0]}; } }

  // ---- top-level sections + seams ----
  const secs = [];
  for (const el of main.children) {
    if (['SCRIPT','STYLE','NOSCRIPT'].includes(el.tagName)) continue;
    const r = el.getBoundingClientRect(); if (r.height < 40) continue;
    const cs = getComputedStyle(el);
    const l = lum(cs.backgroundColor);
    secs.push({tag: el.tagName.toLowerCase(), cls: (el.className||'').toString().slice(0,50),
                y: +r.y.toFixed(0), h: +r.height.toFixed(0), w: +r.width.toFixed(0),
                bg: cs.backgroundColor, lum: l === null ? null : +l.toFixed(2),
                tone: l === null ? 'clear' : (l < .35 ? 'dark' : 'light'),
                pt: cs.paddingTop, pb: cs.paddingBottom});
  }
  // pixel bands / dither seams anywhere at top level of body
  const bands = [];
  for (const el of document.querySelectorAll('body [aria-hidden="true"]')) {
    const r = el.getBoundingClientRect(); const h = Math.round(r.height);
    const svg = el.querySelector('svg');
    if (svg) { const vb = svg.getAttribute('viewBox') || '';
      if (vb.includes('5280') || vb.includes('4096')) bands.push({h, vb, x:+r.x.toFixed(0), y:+Math.round(r.y)}); }
  }

  // ---- footer entry ----
  const footer = document.querySelector('footer');
  let footerGap = null, footerBg = null;
  if (footer) { const fr = footer.getBoundingClientRect();
    footerBg = getComputedStyle(footer).backgroundColor;
    const last = secs.length ? secs[secs.length-1] : null;
    if (last) footerGap = +(fr.top - (last.y + last.h)).toFixed(0); }

  const h1 = document.querySelector('main h1, article h1');
  let hero = null;
  if (h1) { const r = h1.getBoundingClientRect(); const cs = getComputedStyle(h1);
    hero = {fs: cs.fontSize, fw: cs.fontWeight, ls: cs.letterSpacing, lh: cs.lineHeight, w: +r.width.toFixed(0), h: +r.height.toFixed(0)};
    let el = h1; for (let i=0;i<6;i++) { el = el.parentElement; if (!el) break;
      const g = getComputedStyle(el);
      if (g.display.includes('grid')) { hero.grid = g.gridTemplateColumns; break; } } }

  return {
    url: location.pathname, docH: document.documentElement.scrollHeight,
    vw: {w: innerWidth, h: innerHeight},
    column: {modalX, n: colP.length, medianW: widths.length ? +statistics(widths) : null,
             medianCPL: cpl.length ? +statistics(cpl) : null, ancestorMaxW: maxW, pStyles},
    rails: sticky, figures: figs.slice(0,10), heroMedia, codeBlocks, ramp, sections: secs.slice(0,20),
    pixelBands: bands.slice(0,12), footer: {gap: footerGap, bg: footerBg}, hero,
    bodyBg: getComputedStyle(document.body).backgroundColor,
  };
  function statistics(a){ return a.slice().sort((x,y)=>x-y)[Math.floor(a.length/2)]; }
}
"""


def slugify(url: str) -> str:
    path = url.split("/", 3)[-1] if len(url.split("/")) > 3 else ""
    s = (path or "index").strip("/").replace("/", "-")
    return s[:60] or "index"


def capture_shots(page, outdir, base, doc_h):
    page.screenshot(path=os.path.join(outdir, f"{base}-full.jpeg"), full_page=True, type="jpeg", quality=72)
    vh = page.evaluate("innerHeight")
    for name, y in [("hero", 0), ("mid", int(doc_h * 0.42)), ("close", max(0, doc_h - 2 * vh))]:
        page.evaluate(f"window.scrollTo(0,{y})")
        page.wait_for_timeout(500)
        page.screenshot(path=os.path.join(outdir, f"{base}-{name}.jpeg"), type="jpeg", quality=80)
    page.evaluate("window.scrollTo(0,0)")
    page.wait_for_timeout(400)


def run(site: str, vw_name: str):
    w, h = VPS[vw_name]
    os.makedirs(OUT, exist_ok=True)
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                                  reduced_motion="no-preference")
        page = ctx.new_page()
        for url in ROUTES[site]:
            slug = slugify(url)
            base = f"{site}-{slug}-{vw_name}"
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(2500)
                doc_h = page.evaluate("document.documentElement.scrollHeight")
                y = 0
                while y < doc_h:
                    y = min(y + h * 0.6, doc_h)
                    page.evaluate(f"window.scrollTo(0,{y})")
                    page.wait_for_timeout(260)
                page.wait_for_timeout(800)
                data = page.evaluate(MEASURE_JS)
                capture_shots(page, OUT, base, doc_h)
                with open(os.path.join(OUT, f"{base}.json"), "w", encoding="utf-8") as fh:
                    json.dump(data, fh, indent=1, ensure_ascii=False)
                col = data["column"]
                results[url] = dict(docH=data["docH"], x=col["modalX"], w=col["medianW"],
                                    cpl=col["medianCPL"], rails=len(data["rails"]),
                                    figs=len(data["figures"]))
                print(f"OK {base}: docH={data['docH']} col@x={col['modalX']} w={col['medianW']} cpl={col['medianCPL']} rails={len(data['rails'])} figs={len(data['figures'])}")
            except Exception as exc:  # noqa: BLE001
                print(f"FAIL {base}: {exc}")
        ctx.close()
        browser.close()
    with open(os.path.join(OUT, f"{site}-editorial-{vw_name}-summary.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, choices=["trident", "harch"])
    ap.add_argument("--vw", required=True, choices=list(VPS))
    a = ap.parse_args()
    run(a.site, a.vw)
