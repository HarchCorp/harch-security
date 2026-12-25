#!/usr/bin/env python3
"""Chantier 126 — capture the LIVE v2 site for VLM review.

Desktop 1440x900 + mobile 390x844. Full-page + above-the-fold shots,
console error collection, and DOM facts (h1, nav links count, page height).
"""
import json
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright

BASE = __import__("sys").argv[1] if len(__import__("sys").argv) > 1 else "https://harchsecurity.tech"
OUT = pathlib.Path(__import__("sys").argv[2]) if len(__import__("sys").argv) > 2 else pathlib.Path("/home/z/my-project/harch-security-repo/qa/chantier126/captures")
OUT.mkdir(parents=True, exist_ok=True)

PAGES = [
    ("home", "/"),
    ("how-it-works", "/how-it-works"),
    ("platform", "/platform"),
    ("platform-black-box", "/platform/black-box"),
    ("platform-agents", "/platform/agents"),
    ("solutions", "/solutions"),
    ("solutions-enterprise", "/solutions/enterprise"),
    ("writing", "/writing"),
    ("writing-offensive-turn", "/writing/the-offensive-turn"),
    ("about", "/about"),
    ("status", "/status"),
    ("security", "/security"),
    ("contact", "/contact"),
    ("guides", "/guides"),
    ("notfound", "/this-page-does-not-exist"),
]

report = {"console_errors": {}, "facts": {}}

with sync_playwright() as p:
    browser = p.chromium.launch()
    for label, device, vw, vh in [("d", "desktop", 1440, 900), ("m", "mobile", 390, 844)]:
        ctx = browser.new_context(viewport={"width": vw, "height": vh},
                                  device_scale_factor=1, is_mobile=(label == "m"))
        page = ctx.new_page()
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        for name, path in PAGES:
            errors.clear()
            try:
                page.goto(BASE + path, wait_until="networkidle", timeout=45000)
            except Exception:
                try:
                    page.goto(BASE + path, wait_until="load", timeout=45000)
                except Exception as e:
                    report["facts"][f"{name}-{label}"] = {"error": str(e)[:200]}
                    continue
            time.sleep(1.2)
            # trigger reveal animations
            page.evaluate("""async () => {
                const step = 260;
                for (let y = 0; y < document.body.scrollHeight; y += step) {
                    window.scrollTo(0, y);
                    await new Promise(r => setTimeout(r, 70));
                }
                window.scrollTo(0, document.body.scrollHeight);
                await new Promise(r => setTimeout(r, 250));
                window.scrollTo(0, 0);
                await new Promise(r => setTimeout(r, 250));
            }""")
            time.sleep(0.6)
            page.screenshot(path=str(OUT / f"{label}-{name}-fold.png"))
            page.screenshot(path=str(OUT / f"{label}-{name}-full.png"), full_page=True)
            facts = page.evaluate("""() => {
                const q = (s) => document.querySelector(s);
                const links = [...document.querySelectorAll('header a')].map(a => a.textContent.trim()).filter(Boolean);
                return {
                    h1: q('h1') ? q('h1').textContent.trim().slice(0, 120) : null,
                    title: document.title.slice(0, 120),
                    headerLinks: links,
                    pageHeight: document.body.scrollHeight,
                    sections: [...document.querySelectorAll('section, [class*=\"section\"]')].length,
                    buttons: [...document.querySelectorAll('a[class*=\"btn\"], button')].length,
                };
            }""")
            report["facts"][f"{name}-{label}"] = facts
            report["console_errors"][f"{name}-{label}"] = errors[:5]
        ctx.close()
    browser.close()

(OUT.parent / "capture_report.json").write_text(json.dumps(report, indent=1))
errs = {k: v for k, v in report["console_errors"].items() if v}
print(f"captured {len(PAGES)*2} page-shots x2 (fold+full) -> {OUT}")
print(f"console errors on {len(errs)} pages:", json.dumps(errs)[:500])
