#!/usr/bin/env python3
"""Chantier 175 — browser QA for the three-lenses article.
Checks (tolerance 0): console errors/pageerrors; mobile 390 horizontal spill;
desktop 1600 capture; the FAQ details operable; internal links resolve (no
404 in-article). Output: qa/chantier175/browser.json + captures."""
import json, os
from playwright.sync_api import sync_playwright

BASE = "http://localhost:3000"
ART = "/blog/black-box-white-box-grey-box"
OUT = "/home/z/my-project/harch-security/qa/chantier175"
os.makedirs(OUT, exist_ok=True)

results = {"errors": [], "checks": []}

def check(name, ok, detail=""):
    results["checks"].append({"name": name, "ok": ok, "detail": detail})
    print(f"{'OK  ' if ok else 'FAIL'} · {name}" + (f" — {detail}" if detail and not ok else ""))

with sync_playwright() as p:
    browser = p.chromium.launch()

    # -- mobile 390: zero console errors + zero horizontal spill --
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE + ART, wait_until="networkidle")
    page.wait_for_timeout(1200)
    spill = page.evaluate(
        "() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - document.documentElement.clientWidth"
    )
    check("mobile 390 · 0 console error", len(errs) == 0, "; ".join(errs[:3]))
    check("mobile 390 · 0px horizontal spill", spill == 0, f"{spill}px")
    page.screenshot(path=f"{OUT}/m-article-top.png")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight * 0.45)")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/m-article-mid.png")
    ctx.close()

    # -- desktop 1600: errors, in-article link resolution, FAQ operable --
    ctx = browser.new_context(viewport={"width": 1600, "height": 900})
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE + ART, wait_until="networkidle")
    page.wait_for_timeout(1200)
    check("desktop · 0 console error", len(errs) == 0, "; ".join(errs[:3]))

    # neutralize smooth scrolling before any capture (the 126/141 lesson:
    # screenshots fired mid-animation land at arbitrary scroll offsets)
    page.add_style_tag(content="html{scroll-behavior:auto !important}")

    # every internal href in the article body answers 200
    hrefs = page.eval_on_selector_all(
        "main a[href^='/']", "els => els.map(e => e.getAttribute('href'))"
    )
    uniq = sorted(set(hrefs))
    bad = []
    for h in uniq:
        r = page.request.get(BASE + h.split("#")[0])
        if r.status != 200:
            bad.append(f"{h}→{r.status}")
    check(f"desktop · {len(uniq)} internal links all 200", not bad, "; ".join(bad))

    # FAQ details operable: first toggle opens
    faq_count = page.locator("details").count()
    if faq_count:
        page.locator("details").first.click()
        page.wait_for_timeout(300)
        open_ok = page.locator("details").first.get_attribute("open") is not None
        check(f"desktop · FAQ toggles operable ({faq_count} details)", open_ok)
    else:
        check("desktop · FAQ present", False, "no <details> found")

    # the two code blocks render with content and nothing spills (the 175
    # VLM round caught the punchline clipped at the right edge — now machine-checked)
    code_n = page.locator("pre.code-block").count()
    check("desktop · both code blocks render", code_n >= 2, f"{code_n}")
    spill_n = page.evaluate(
        "() => Array.from(document.querySelectorAll('pre.code-block'))"
        ".map(p => ({ w: p.scrollWidth, c: p.clientWidth }))"
        ".filter(x => x.w > x.c).length"
    )
    check("desktop · no code block spills horizontally", spill_n == 0, f"{spill_n} spill")
    f001 = page.get_by_text("session B · tenant-b (not the owner)").count()
    f002 = page.get_by_text("no session at all").count()
    check("desktop · the two replay blocks carry their findings", f001 >= 1 and f002 >= 1)

    # italics render (the 175 VLM round caught literal asterisks — now
    # machine-checked: <em> present, no raw *word* pairs in body text)
    em_n = page.locator("main em").count()
    raw = page.evaluate(
        "() => (document.querySelector('main').innerText.match(/\\*[^\\n*]{1,60}\\*/g) || []).length"
    )
    check("desktop · italics render as <em>, no literal asterisks", em_n >= 8 and raw == 0, f"em={em_n} raw={raw}")

    # captures — scroll-behavior forced to auto; anchors measured, not guessed
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(600)
    page.screenshot(path=f"{OUT}/article-top.png")
    tbl1_y = page.evaluate(
        "() => { const t = document.querySelector('figure.exhibit table');"
        " return t ? t.getBoundingClientRect().top + window.scrollY - 100 : 640; }"
    )
    page.evaluate(f"window.scrollTo(0, {tbl1_y})")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/article-lens-table.png")
    # the readout table + exhibit 03 (positions from the live page, not guessed)
    tbl_y = page.evaluate(
        "() => { const t = Array.from(document.querySelectorAll('figure table'));"
        " return t.length > 1 ? t[1].getBoundingClientRect().top + window.scrollY - 120 : 3400; }"
    )
    page.evaluate(f"window.scrollTo(0, {tbl_y})")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/article-readout-table.png")
    ctx.close()

    # blog index shows the card on desktop (scrolled to the writing grid —
    # the 175 VLM round caught the card below the fold at scroll 0)
    ctx = browser.new_context(viewport={"width": 1600, "height": 900})
    page = ctx.new_page()
    page.goto(BASE + "/blog", wait_until="networkidle")
    card = page.locator('a[href="/blog/black-box-white-box-grey-box"]').count()
    check("blog index · the article card present", card >= 1)
    card_y = page.evaluate(
        "() => { const a = document.querySelector('a[href=\"/blog/black-box-white-box-grey-box\"]');"
        " return a ? a.getBoundingClientRect().top + window.scrollY - 140 : 0; }"
    )
    page.evaluate(f"window.scrollTo(0, {card_y})")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/blog-index.png")
    ctx.close()
    browser.close()

fails = [c for c in results["checks"] if not c["ok"]]
results["summary"] = f"{len(results['checks']) - len(fails)}/{len(results['checks'])} PASS"
with open(f"{OUT}/browser.json", "w") as f:
    json.dump(results, f, indent=2)
print("\n" + results["summary"])
exit(1 if fails else 0)
