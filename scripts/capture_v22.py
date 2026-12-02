#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""capture_v22.py — captures du rendu local + QA chiffrée (protocole v22).

Capture les pages clés à 1440px et 390px (viewport de mesure du protocole),
sauvegarde dans download/v22-shots/, puis exécute la passe de mesure
screenshot_intake.py sur NOS captures (la boucle QA du protocole §6).

Usage:  python3 scripts/capture_v22.py [--pages en-home,en-products,...]
"""
import argparse, os, subprocess, sys

BASE_URL = "http://127.0.0.1:8088"
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "/home/z/my-project/download/v22-shots"
INTAKE = os.path.join(REPO, "scripts", "screenshot_intake.py")

PAGES = [
    ("en-home", "/en/"),
    ("fr-home", "/fr/"),
    ("en-products", "/en/products"),
    ("en-products-network", "/en/products/network-security"),
    ("en-solutions", "/en/solutions"),
    ("en-services", "/en/services"),
    ("en-industries", "/en/industries"),
    ("en-resources", "/en/resources"),
    ("en-partners", "/en/partners"),
    ("en-pricing", "/en/pricing"),
    ("en-contact", "/en/contact"),
    ("en-404", "/en/no-such-page"),
]
VIEWPORTS = [("desktop", 1440, 900), ("mobile", 390, 844)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", help="sous-ensemble: en-home,fr-home,...")
    args = ap.parse_args()
    pages = PAGES
    if args.pages:
        want = set(args.pages.split(","))
        pages = [p for p in PAGES if p[0] in want]
    os.makedirs(OUT, exist_ok=True)
    # capture script (playwright sync)
    script = r'''
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  for (const [vp, w, h] of [["desktop",1440,900],["mobile",390,844]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h } });
    const page = await ctx.newPage();
    for (const [name, path] of PAGES) {
      try {
        await page.goto(BASE + path, { waitUntil: "networkidle", timeout: 20000 });
        await page.waitForTimeout(700);
        await page.screenshot({ path: `${OUT}/${name}-${vp}.png` });
        console.log("OK", name, vp);
      } catch (e) { console.log("FAIL", name, vp, e.message.split("\n")[0]); }
    }
    await ctx.close();
  }
  await browser.close();
})();
'''.replace("PAGES", json_pages(pages)).replace("BASE", '"' + BASE_URL + '"').replace("OUT", '"' + OUT + '"')
    js_path = "/tmp/capture_v22.js"
    with open(js_path, "w") as f:
        f.write(script)
    # playwright is installed as a Python package but the JS script needs node's playwright
    # → use the Python playwright instead
    run_python_capture(pages)
    # QA chiffrée : intake sur nos captures desktop
    subprocess.run([sys.executable, INTAKE, "--batch", OUT,
                    "--json", os.path.join(OUT, "intake.json"),
                    "--report", os.path.join(OUT, "intake.md")], check=False)
    print("\nCaptures + QA →", OUT)

def json_pages(pages):
    return "[" + ",".join('["%s","%s"]' % (n, p) for n, p in pages) + "]"

def run_python_capture(pages):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for vp, w, h in VIEWPORTS:
            ctx = browser.new_context(viewport={"width": w, "height": h})
            page = ctx.new_page()
            for name, path in pages:
                try:
                    page.goto(BASE_URL + path, wait_until="networkidle", timeout=20000)
                    page.wait_for_timeout(700)
                    page.screenshot(path=os.path.join(OUT, "%s-%s.png" % (name, vp)))
                    print("OK  %-22s %s" % (name, vp))
                except Exception as e:
                    print("FAIL %-22s %s  %s" % (name, vp, str(e).split("\n")[0]))
            ctx.close()
        browser.close()

if __name__ == "__main__":
    main()
