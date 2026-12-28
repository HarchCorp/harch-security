#!/usr/bin/env python3
"""Chantier 176 — browser QA for the report article.
Checks (tolerance 0): console errors/pageerrors; mobile 390 horizontal spill;
code-block overflow (the 175 lesson); the anatomy + ledger tables; the FAQ
details; internal links resolve; blog index card; sitemap + feed carry the URL.
Output: qa/chantier176/browser.json + captures."""
import json, os
from playwright.sync_api import sync_playwright

BASE = "http://localhost:3111"
ART = "/blog/what-a-pentest-report-must-contain"
OUT = "/home/z/my-project/harch-security/qa/chantier176"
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

    # -- desktop 1600 --
    ctx = browser.new_context(viewport={"width": 1600, "height": 900})
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE + ART, wait_until="networkidle")
    page.wait_for_timeout(1200)
    check("desktop · 0 console error", len(errs) == 0, "; ".join(errs[:3]))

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

    # the two external sources point where they claim
    nist = page.locator('a[href="https://csrc.nist.gov/pubs/sp/800/115/final"]').count()
    cvss = page.locator('a[href="https://www.first.org/cvss/v3.1/specification-document/"]').count()
    check("desktop · the two primary sources linked", nist >= 1 and cvss >= 1, f"nist={nist} cvss={cvss}")

    # FAQ details operable
    faq_count = page.locator("details").count()
    if faq_count:
        page.locator("details").first.click()
        page.wait_for_timeout(300)
        open_ok = page.locator("details").first.get_attribute("open") is not None
        check(f"desktop · FAQ toggles operable ({faq_count} details)", open_ok)
    else:
        check("desktop · FAQ present", False, "no <details> found")

    # the evidence code block renders, no spill (the 175 lesson)
    code_n = page.locator("pre.code-block").count()
    spill_n = page.evaluate(
        "() => Array.from(document.querySelectorAll('pre.code-block'))"
        ".map(p => ({ w: p.scrollWidth, c: p.clientWidth }))"
        ".filter(x => x.w > x.c).length"
    )
    check("desktop · the code block renders without spill", code_n >= 1 and spill_n == 0, f"n={code_n} spill={spill_n}")
    ev1 = page.get_by_text("session A · owner").count()
    ev2 = page.get_by_text("session B · not the owner").count()
    ev3 = page.get_by_text("403 tenant_scope_denied").count()
    check("desktop · the three evidence pairs in the block", ev1 >= 1 and ev2 >= 1 and ev3 >= 1,
          f"ev1={ev1} ev2={ev2} ev3={ev3}")

    # the anatomy table: 8 field rows + the ledger table: 5 stamp rows
    tables = page.locator("figure table")
    anatomy_rows = page.evaluate(
        "() => { const t = document.querySelector('figure table');"
        " return t ? t.querySelectorAll('tbody tr').length : 0; }"
    )
    check("desktop · the anatomy table carries its 8 fields", anatomy_rows == 8, f"{anatomy_rows} rows")
    ledger = page.get_by_text("reopened by the nightly, cited to the commit").count()
    armed = page.get_by_text("retest armed").count()
    check("desktop · the ledger table carries the comeback and the armed retest",
          ledger >= 1 and armed >= 1, f"comeback={ledger} armed={armed}")

    # italics render as <em> (the 175 asterisk lesson) — no raw *word* pairs
    em_n = page.locator("main em").count()
    raw = page.evaluate(
        "() => (document.querySelector('main').innerText.match(/\\*[^\\n*]{1,60}\\*/g) || []).length"
    )
    check("desktop · italics render as <em>, no literal asterisks", em_n >= 1 and raw == 0, f"em={em_n} raw={raw}")

    # the NIST quotes render in the body (not just in the sources ledger)
    q1 = page.get_by_text("Upon completion of analysis, a report should be generated").count()
    q2 = page.get_by_text("root cause analysis", exact=False).count()
    check("desktop · both NIST quotes in the body", q1 >= 1 and q2 >= 1, f"q1={q1} q2={q2}")

    # captures — measured anchor positions, not guessed
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(600)
    page.screenshot(path=f"{OUT}/article-top.png")
    anatomy_y = page.evaluate(
        "() => { const t = document.querySelector('figure table');"
        " return t ? t.getBoundingClientRect().top + window.scrollY - 110 : 900; }"
    )
    page.evaluate(f"window.scrollTo(0, {anatomy_y})")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/article-anatomy-table.png")
    code_y = page.evaluate(
        "() => { const t = document.querySelector('pre.code-block');"
        " return t ? t.getBoundingClientRect().top + window.scrollY - 110 : 2400; }"
    )
    page.evaluate(f"window.scrollTo(0, {code_y})")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/article-evidence-block.png")
    ledger_y = page.evaluate(
        "() => { const t = Array.from(document.querySelectorAll('figure table'));"
        " return t.length > 1 ? t[1].getBoundingClientRect().top + window.scrollY - 120 : 3400; }"
    )
    page.evaluate(f"window.scrollTo(0, {ledger_y})")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/article-ledger-table.png")
    ctx.close()

    # blog index shows the card
    ctx = browser.new_context(viewport={"width": 1600, "height": 900})
    page = ctx.new_page()
    page.goto(BASE + "/blog", wait_until="networkidle")
    card = page.locator('a[href="/blog/what-a-pentest-report-must-contain"]').count()
    check("blog index · the article card present", card >= 1)
    card_y = page.evaluate(
        "() => { const a = document.querySelector('a[href=\"/blog/what-a-pentest-report-must-contain\"]');"
        " return a ? a.getBoundingClientRect().top + window.scrollY - 140 : 0; }"
    )
    page.evaluate(f"window.scrollTo(0, {card_y})")
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/blog-index.png")
    ctx.close()

    browser.close()

# -- URL-level checks over plain HTTP (outside the browser) --
import urllib.request
def fetch(path):
    with urllib.request.urlopen(BASE + path) as r:
        return r.status, r.read().decode("utf-8", "replace")

sm_st, sm_txt = fetch("/sitemap.xml")
check("sitemap carries the article URL", sm_st == 200 and ART in sm_txt)
feed_st, feed_txt = fetch("/blog/feed.xml")
check("RSS feed carries the article URL", feed_st == 200 and ART in feed_txt)
pr_st, _ = fetch("/products/pentest")
dm_st, _ = fetch("/demo")
check("the conversion targets answer 200", pr_st == 200 and dm_st == 200,
      f"pentest={pr_st} demo={dm_st}")

fails = [c for c in results["checks"] if not c["ok"]]
results["summary"] = f"{len(results['checks']) - len(fails)}/{len(results['checks'])} PASS"
with open(f"{OUT}/browser.json", "w") as f:
    json.dump(results, f, indent=2)
print("\n" + results["summary"])
exit(1 if fails else 0)
