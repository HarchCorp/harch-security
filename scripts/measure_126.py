#!/usr/bin/env python3
"""Chantier 126 — DOM measurement of VLM allegations (confirm or refute)."""
import json
from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
out = {}

def measure(page, name):
    out[name] = page.evaluate("""() => {
        const res = {};
        const header = document.querySelector('header');
        if (header) {
            res.header = {
                h: header.getBoundingClientRect().height,
                scrollW: header.scrollWidth, clientW: header.clientWidth,
                overflowing: header.scrollWidth > header.clientWidth,
                rightEdgeGap: window.innerWidth - header.getBoundingClientRect().right,
            };
        }
        // horizontally overflowing elements
        const bad = [];
        for (const el of document.querySelectorAll('body *')) {
            const r = el.getBoundingClientRect();
            if (r.width > 1 && (r.right > window.innerWidth + 1 || r.left < -1)) {
                const cls = (el.className && typeof el.className === 'string') ? el.className.slice(0, 60) : el.tagName;
                bad.push({tag: el.tagName, cls, left: Math.round(r.left), right: Math.round(r.right), w: Math.round(r.width)});
                if (bad.length >= 8) break;
            }
        }
        res.offscreen = bad;
        // footer watermark vs legal row overlap
        const wm = document.querySelector('footer > div[aria-hidden="true"]');
        const legal = [...document.querySelectorAll('footer a')].filter(a => a.textContent.match(/Privacy|Terms|Responsible/))[0];
        if (wm && legal) {
            const wr = wm.getBoundingClientRect(), lr = legal.getBoundingClientRect();
            res.watermark = {wmBottom: Math.round(wr.bottom), wmOpacity: getComputedStyle(wm).opacity, legalTop: Math.round(lr.top), overlap: wr.bottom > lr.top};
        }
        // footer tree rows wrapping (label wrapping to 2+ lines)
        const wrapped = [];
        for (const row of document.querySelectorAll('footer .tree-row')) {
            const h = row.getBoundingClientRect().height;
            if (h > 40) wrapped.push({text: row.textContent.trim().slice(0, 40), h: Math.round(h)});
            if (wrapped.length >= 5) break;
        }
        res.treeWrapped = wrapped;
        // empty tall zones: sections with >400px height and <2 children visible
        const emptyZones = [];
        for (const s of document.querySelectorAll('section')) {
            const r = s.getBoundingClientRect();
            if (r.height > 420) {
                const txt = (s.innerText || '').trim();
                if (txt.length < 80) emptyZones.push({cls: (s.className||'').toString().slice(0,50), h: Math.round(r.height), txt: txt.slice(0, 40)});
            }
        }
        res.emptyZones = emptyZones;
        // h1 position vs header (mobile edge-touch / clip)
        const h1 = document.querySelector('h1');
        if (h1) {
            const r = h1.getBoundingClientRect();
            res.h1 = {left: Math.round(r.left), right: Math.round(r.right), w: Math.round(r.width), top: Math.round(r.top), headerH: header ? Math.round(header.getBoundingClientRect().bottom) : 0};
        }
        return res;
    }""")

with sync_playwright() as p:
    browser = p.chromium.launch()
    for label, vw, vh, pages in [
        ("desktop", 1440, 900, ["/", "/status", "/solutions/enterprise", "/writing"]),
        ("mobile", 390, 844, ["/", "/how-it-works"]),
    ]:
        ctx = browser.new_context(viewport={"width": vw, "height": vh}, is_mobile=(label == "mobile"))
        page = ctx.new_page()
        for path in pages:
            try:
                page.goto(BASE + path, wait_until="networkidle", timeout=45000)
            except Exception:
                pass
            measure(page, f"{label}{path}")
        ctx.close()
    browser.close()

print(json.dumps(out, indent=1))
