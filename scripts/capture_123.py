#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 123 — captures du scanner qui se souvient (EN/FR/mobile).

Le panneau « scans récents » est semé avec des états réalistes (dont un à
+20 j pour la ligne d'alerte) — capture DESKTOP plein hero + FR + mobile.
Usage : python3 scripts/capture_123.py
"""
import json
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "chantier123", "captures")
os.makedirs(OUT, exist_ok=True)
PORT = 8090
BASE = "http://127.0.0.1:%d" % PORT

SEED = """(loc) => {
    const mk = (host, days, qv, agoHours) => ({
      host, qv, tls: 'TLSv1.3',
      not_after: new Date(Date.now() + days*86400000).toISOString(),
      token: null, t: Date.now() - agoHours*3600000, token_exp: 0});
    localStorage.setItem('harch.scans.v1', JSON.stringify({v: 1, scans: [
      mk('www.example.com', 74, 2, 30),
      mk('api.example.com', 200, 0, 52),
      mk('vpn.example.com', 20, 0, 76),
      mk('mail.example.com', 143, 2, 100)]}));
}"""


def full_scroll(page):
    page.evaluate("""() => new Promise(resolve => {
         const h = document.body.scrollHeight;
         let y = 0;
         const step = () => {
           y += 700;
           window.scrollTo({top: y, behavior: 'instant'});
             if (y < h) setTimeout(step, 90);
             else resolve();
         };
         step();
       })""")
    page.wait_for_timeout(600)
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(1100)


def main():
    server = subprocess.Popen([sys.executable, os.path.join(ROOT, "scripts", "serve_dev.py"), str(PORT)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    console = {}
    try:
        for _ in range(50):
            try:
                import urllib.request
                urllib.request.urlopen(BASE + "/en/", timeout=1).read(64)
                break
            except Exception:
                time.sleep(0.2)

        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            errors = []

            def watch(p, key):
                p.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                p.on("pageerror", lambda e: errors.append(str(e)))
                return p

            page = watch(ctx.new_page(), "en")
            page.goto(BASE + "/en/pqc-scan", wait_until="domcontentloaded")
            page.evaluate("(%s)('en')" % SEED)
            page.reload(wait_until="domcontentloaded")
            page.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=5000)
            page.wait_for_timeout(600)
            # dump DOM au moment de la capture — les comptes affichés sont
            # vérifiables chiffre par chiffre (protocole maison).
            dom = page.evaluate("""() => Array.from(document.querySelectorAll('.scan-rec-row'))
                .map(li => li.textContent.replace(/\\s+/g, ' ').trim())""")
            with open(os.path.join(OUT, "dom-at-capture.json"), "w", encoding="utf-8") as fh:
                json.dump(dom, fh, indent=1)
            print("rows at capture: %s" % json.dumps(dom)[:220])
            page.screenshot(path=os.path.join(OUT, "en-scan-recent-fold-d.png"))
            # r123 : la référence NON RECOLLÉE du panneau — les captures
            # pleine page recollent des bandes et peuvent corrompre un glyphe
            # au raccord (protocole maison : le DOM fait foi, cf. dom-at-capture).
            page.evaluate("""() => {
                const r = document.querySelector('[data-scan-recent]').getBoundingClientRect();
                window.scrollTo({top: window.scrollY + r.top - 150, behavior: 'instant'});
            }""")
            page.wait_for_timeout(500)
            page.screenshot(path=os.path.join(OUT, "en-scan-recent-rows-d.png"))
            full_scroll(page)
            page.screenshot(path=os.path.join(OUT, "en-scan-recent-full-d.png"), full_page=True)
            console["en"] = list(errors); errors.clear()

            fr = watch(ctx.new_page(), "fr")
            fr.goto(BASE + "/fr/pqc-scan", wait_until="domcontentloaded")
            fr.evaluate("(%s)('fr')" % SEED)
            fr.reload(wait_until="domcontentloaded")
            fr.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=5000)
            fr.evaluate("""() => {
                const r = document.querySelector('[data-scan-recent]').getBoundingClientRect();
                window.scrollTo({top: window.scrollY + r.top - 150, behavior: 'instant'});
            }""")
            fr.wait_for_timeout(400)
            fr.screenshot(path=os.path.join(OUT, "fr-scan-recent-fold-d.png"))
            console["fr"] = list(errors); errors.clear()

            state = ctx.storage_state()
            mctx = browser.new_context(viewport={"width": 390, "height": 844},
                                       storage_state=state)
            mp = watch(mctx.new_page(), "mobile")
            mp.goto(BASE + "/en/pqc-scan", wait_until="domcontentloaded")
            mp.wait_for_selector("[data-scan-recent]:not([hidden])", timeout=5000)
            mp.evaluate("""() => {
                const r = document.querySelector('[data-scan-recent]').getBoundingClientRect();
                window.scrollTo({top: window.scrollY + r.top - 120, behavior: 'instant'});
            }""")
            mp.wait_for_timeout(400)
            mp.screenshot(path=os.path.join(OUT, "en-scan-recent-m.png"))
            console["mobile"] = list(errors); errors.clear()

            browser.close()

        with open(os.path.join(OUT, "console-errors.json"), "w", encoding="utf-8") as fh:
            json.dump(console, fh, indent=1)
        bad = {k: v for k, v in console.items() if v}
        print("captures OK — console: %s" % (bad if bad else "0"))
        sys.exit(1 if bad else 0)
    finally:
        server.terminate()
        server.wait(timeout=5)


if __name__ == "__main__":
    main()
