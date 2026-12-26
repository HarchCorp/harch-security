"""Chantier 142 — A3 evidence: the reference's block-code chrome (Trident).

The pkgconf article's code figures use <code> in a wrapper div with a
language label + 'Copy code' control above, transparent background —
recorded so the Harch exhibit chrome gap (no copy control, 13px vs 14px)
cites a file, not memory.

Usage: python3 a3_trident_code_chrome.py
Output: evidence/A3/editorial/trident-code-chrome.json
"""
import json, os

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "qa", "chantier142", "evidence", "A3", "editorial", "trident-code-chrome.json")

JS = r"""
() => {
  const out = [];
  for (const c of document.querySelectorAll('code')) {
    if (c.className || c.getBoundingClientRect().width < 300) continue;
    const par = c.parentElement, gp = par.parentElement;
    const cs = getComputedStyle(par);
    out.push({codeW: Math.round(c.getBoundingClientRect().width), codeFs: getComputedStyle(c).fontSize,
              parPad: cs.padding, parBg: cs.backgroundColor,
              chromeRow: gp.previousElementSibling ? gp.previousElementSibling.textContent.trim().replace(/\s+/g,' ').slice(0,40) : null,
              gpCls: (gp.className||'').toString().slice(0,60)});
  }
  return out.slice(0,5);
}
"""

def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto("https://trident.security/blog/pkgconf-env-shell-injection", timeout=60000)
        page.wait_for_timeout(2500)
        h = page.evaluate("document.documentElement.scrollHeight")
        y = 0
        while y < h:
            y += 540
            page.evaluate(f"window.scrollTo(0,{y})")
            page.wait_for_timeout(180)
        data = page.evaluate(JS)
        with open(OUT, "w") as fh:
            json.dump({"url": "/blog/pkgconf-env-shell-injection", "vw": "1440x900", "blocks": data}, fh, indent=1)
        print("written", OUT, len(data))
        b.close()

if __name__ == "__main__":
    main()
