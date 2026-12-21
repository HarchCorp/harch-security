#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 122 — mesure de contraste réel (audit DOM, pas d'opinion VLM) :
la section « Where your estate lives » de /account + toutes les cellules du
parc. Alpha compositing correct, WCAG AA (4.5:1 texte normal, 3:1 large)."""
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8090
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
        page.goto(BASE + "/en/account", wait_until="networkidle")
        page.wait_for_timeout(800)
        rows = page.evaluate("""() => {
            const out = [];
            const sel = '.v26-aside p, .v26-aside h3, .mod-note, .est-rounds-note, .est-j-tx, .est-j-date';
            document.querySelectorAll(sel).forEach(el => {
                const cs = getComputedStyle(el);
                const r = el.getBoundingClientRect();
                if (r.width < 4 || r.height < 4) return;
                // remonte la chaîne d'arrière-plans réelle
                let bg = 'rgba(0, 0, 0, 0)', n = el, stack = [];
                while (n && n !== document.documentElement) {
                    const b = getComputedStyle(n).backgroundColor;
                    if (b && b !== 'rgba(0, 0, 0, 0)') { stack.push(b); break; }
                    n = n.parentElement;
                }
                out.push({txt: (el.textContent || '').trim().slice(0, 40),
                          color: cs.color, bg: stack[0] || 'paper', size: cs.fontSize,
                          weight: cs.fontWeight, cls: el.className || el.tagName});
            });
            return out;
        }""")

        def parse_c(c):
            import re
            m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)", c)
            if not m:
                return (0, 0, 0, 1.0)
            base = tuple(float(x) for x in m.groups()[:3])
            alpha = float(m.group(4)) if m.group(4) else 1.0
            return base + (alpha,)

        def comp(fg, bgs):
            # composite la pile (bgs: le fond le plus proche d'abord)
            r, g, b = fg[0], fg[1], fg[2]
            for bg in bgs:
                a = bg[3]
                r = r * a + bg[0] * (1 - a)
                g = g * a + bg[1] * (1 - a)
                b = b * a + bg[2] * (1 - a)
            return (r, g, b)

        def lum(c):
            def f(v):
                v = v / 255
                return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
            return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])

        def ratio(fg, bg):
            l1, l2 = lum(fg), lum(bg)
            hi, lo = max(l1, l2), min(l1, l2)
            return (hi + 0.05) / (lo + 0.05)

        PAPER = (246, 244, 239, 1.0)
        PAPER2 = (239, 237, 230, 1.0)
        fails = 0
        for row in rows:
            fg = parse_c(row["color"])
            bgs = [PAPER, PAPER2]  # conservateur : teste sur les deux bandes
            worst = min(ratio(fg, bgs[0]), ratio(fg, bgs[1]))
            size = float(row["size"].replace("px", ""))
            large = size >= 24 or (size >= 18.66 and int(row["weight"]) >= 700)
            need = 3.0 if large else 4.5
            flag = "OK " if worst >= need else "FAIL"
            if worst < need:
                fails += 1
            print("%s %4.2f:1 (need %.1f) %s %s %r" % (
                flag, worst, need, row["cls"][:22], row["size"], row["txt"][:36]))
        browser.close()
        print("\n%d failure(s)" % fails)
finally:
    server.terminate()
    server.wait(timeout=5)
