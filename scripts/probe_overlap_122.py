#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — réfuter ou confirmer au DOM : « un panneau flottant chevauche
la colonne ACTIONS des deux premières lignes » (allégation VLM drawer-d).
Reproduit l'état (coffre semé + tiroir github ouvert, scroll auto du clic) et
mesure les boîtes réelles de tous les éléments fixed/sticky vs les boutons
Re-scan/Remove des lignes 1-2."""
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8092
BASE = "http://127.0.0.1:%d" % PORT

server = subprocess.Popen([sys.executable, os.path.join(ROOT, "scripts", "serve_dev.py"), str(PORT)],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
        page = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
        page.goto(BASE + "/en/account", wait_until="domcontentloaded")
        page.evaluate(r"""() => {
            const mk = (h, na) => {
              const m = {not_after: na, days: 60, tls: 'TLSv1.3',
                cipher: 'TLS_AES_256_GCM_SHA384', kex_group: 'X25519MLKEM768',
                kex_pq: true, qv: 2, issuer: 'Let\'s Encrypt', subject: h,
                scanned_at: new Date().toISOString(), elapsed_ms: 100, token: null};
              const older = Object.assign({}, m,
                {not_after: '2026-12-20T00:00:00Z', days: -2, kex_group: 'X25519', kex_pq: false,
                 scanned_at: new Date(Date.now() - 8*86400000).toISOString()});
              return {host: h, tag: '', added_at: new Date().toISOString(),
                      history: [m, older], last_scan: m};
            };
            localStorage.setItem('harch.census.v1', JSON.stringify({
              v: 2, email: 'probe@x.example', name: 'p',
              created_at: new Date().toISOString(),
              last_visit: new Date().toISOString(), journal: [], score_history: [],
              hosts: [mk('harchsecurity.tech', '2027-03-05T01:41:02Z'),
                      mk('github.com', '2027-02-20T12:00:00Z')]}));
        }""")
        page.goto(BASE + "/en/account/estate", wait_until="domcontentloaded")
        page.wait_for_selector("tr:has-text('github.com')", timeout=8000)
        # reproduire la séquence de capture : tiroir github ouvert via le clic
        # (le clic auto-scrolle la ligne en vue — l'état exact de la capture)
        page.click("[data-hist='github.com']")
        page.wait_for_selector("[data-drawer-in='github.com'] .est-hist li", timeout=5000)
        page.wait_for_timeout(400)
        data = page.evaluate("""() => {
            const out = {fixed: [], actions: [], scrollY: window.scrollY};
            document.querySelectorAll('*').forEach(el => {
                const cs = getComputedStyle(el);
                if ((cs.position === 'fixed' || cs.position === 'sticky') &&
                    cs.display !== 'none' && cs.visibility !== 'hidden') {
                    const r = el.getBoundingClientRect();
                    if (r.width > 20 && r.height > 10 && r.width < 1600)
                        out.fixed.push({sel: el.tagName + '.' + String(el.className).split(' ')[0],
                                        x: r.x, y: r.y, w: r.width, h: r.height,
                                        txt: (el.textContent || '').trim().slice(0, 60)});
                }
            });
            document.querySelectorAll('[data-rescan]').forEach(el => {
                const r = el.getBoundingClientRect();
                out.actions.push({host: el.getAttribute('data-rescan'),
                                  x: r.x, y: r.y, w: r.width, h: r.height});
            });
            return out;
        }""")
        print("scrollY =", data["scrollY"])
        print("\n-- fixed/sticky elements --")
        for f in data["fixed"]:
            print("  %-28s x=%4.0f y=%4.0f w=%4.0f h=%3.0f  %r" % (f["sel"], f["x"], f["y"], f["w"], f["h"], f["txt"][:40]))
        print("\n-- action buttons --")
        for a in data["actions"]:
            print("  %-22s x=%4.0f y=%4.0f w=%4.0f h=%3.0f" % (a["host"], a["x"], a["y"], a["w"], a["h"]))
        print("\n-- overlaps (fixed element ∩ action button) --")
        found = False
        for f in data["fixed"]:
            for a in data["actions"]:
                ox = max(0, min(f["x"] + f["w"], a["x"] + a["w"]) - max(f["x"], a["x"]))
                oy = max(0, min(f["y"] + f["h"], a["y"] + a["h"]) - max(f["y"], a["y"]))
                if ox > 2 and oy > 2:
                    found = True
                    print("  OVERLAP: %s covers %s by %.0fx%.0f px" % (f["sel"], a["host"], ox, oy))
        if not found:
            print("  NONE — aucun bouton d'action n'est recouvert (allégation réfutée au DOM)")
        browser.close()
finally:
    server.terminate()
    server.wait(timeout=5)
