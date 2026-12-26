#!/usr/bin/env python3
"""B1r (Round 2) — /contact form interaction battery at mobile 390x844.

Empty submit (native validation), invalid email, valid end-to-end submission
(one QA-marked lead), select operability + X017 styled-select verify, input
font-size >= 16px (iOS focus auto-zoom guard), honeypot offscreen.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
ROOT = "/home/z/my-project/harch-security"
OUT = f"{ROOT}/qa/chantier141/evidence/B1r"
os.makedirs(OUT, exist_ok=True)
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        is_mobile=True, has_touch=True, user_agent=UA)
        page = await ctx.new_page()
        res = {"console": [], "pageerrors": [], "network": []}
        page.on("console", lambda m: res["console"].append({"t": m.type, "x": m.text[:200]}))
        page.on("pageerror", lambda e: res["pageerrors"].append(str(e)[:200]))
        page.on("request", lambda r: res["network"].append(r.url) if "/api/" in r.url else None)

        await page.goto(BASE + "/contact", wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(2200)

        # ---- inventory + iOS zoom guard + select styling
        inv = await page.evaluate("""() => {
          const f = document.querySelector('form');
          if (!f) return {err: 'no form'};
          const fields = Array.from(f.querySelectorAll('input,select,textarea')).map(el => {
            const cs = getComputedStyle(el);
            const r = el.getBoundingClientRect();
            return {id: el.id, tag: el.tagName.toLowerCase(), type: el.type || null,
              required: el.required,
              label: (document.querySelector(`label[for="${el.id}"]`)||{}).textContent || null,
              fontSize: cs.fontSize, fontFamily: cs.fontFamily,
              appearance: (cs.appearance || cs.webkitAppearance),
              rect: [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)],
              visible: !!(el.offsetParent || el.getClientRects().length > 0)};
          });
          const btn = f.querySelector('button[type=submit], button:not([type])');
          const honeypot = (() => { const h = f.querySelector('#website'); if (!h) return 'absent';
            const r = h.getBoundingClientRect(); return {rect:[Math.round(r.x),Math.round(r.y)], tabbable: h.tabIndex}; })();
          return {fields, submitText: btn ? btn.textContent.trim() : null,
                  submitRect: btn ? (()=>{const r=btn.getBoundingClientRect();
                    return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)];})() : null,
                  novalidate: f.noValidate, honeypot};
        }""")
        res["inventory"] = inv
        await page.screenshot(path=f"{OUT}/contact.mobile.form-initial.png")

        # ---- empty submit
        await page.locator("button[type=submit]").click()
        await page.wait_for_timeout(600)
        empty = await page.evaluate("""() => {
          const f = document.querySelector('form');
          const invalid = Array.from(f.querySelectorAll('input,select,textarea'))
            .filter(el => !el.checkValidity()).map(el => el.id);
          return {formValid: f.checkValidity(), invalidFields: invalid,
                  submitStillForm: !!document.querySelector('form')};
        }""")
        res["empty_submit"] = empty
        await page.screenshot(path=f"{OUT}/contact.mobile.form-empty-submit.png")

        # ---- invalid email
        await page.fill("#name", "B1r QA Inspector")
        await page.fill("#email", "not-an-email")
        await page.fill("#company", "Chantier 141 QA")
        await page.fill("#message", "QA audit submission — Chantier 141 round-2 mobile interaction audit. Disregard as a real lead.")
        await page.locator("button[type=submit]").click()
        await page.wait_for_timeout(600)
        bad = await page.evaluate("""() => {
          const f = document.querySelector('form');
          const email = document.querySelector('#email');
          return {formValid: f.checkValidity(),
                  emailValidity: email.validity.valid ? 'valid' : 'invalid',
                  stillForm: !!document.querySelector('form')};
        }""")
        res["invalid_email"] = bad
        await page.screenshot(path=f"{OUT}/contact.mobile.form-invalid-email.png")

        # ---- valid submission (2.5s time-trap long elapsed)
        await page.fill("#email", "qa-b1r@harchsecurity.tech")
        await page.select_option("#topic", "demo")
        await page.select_option("#size", "10-49")
        await page.wait_for_timeout(300)
        selvals = await page.evaluate("() => [document.querySelector('#topic').value, document.querySelector('#size').value]")
        res["selects"] = {"topic": selvals[0], "size": selvals[1]}
        await page.locator("button[type=submit]").click()
        for _ in range(20):
            await page.wait_for_timeout(500)
            if await page.evaluate("() => !document.querySelector('form')"):
                break
        done = await page.evaluate("""() => {
          const form = document.querySelector('form');
          const thanks = document.body.textContent.includes('Thank you — it landed');
          const ref = document.body.textContent.match(/[A-Z0-9]{2,}-[A-Z0-9-]+/);
          return {formGone: !form, thanksShown: thanks, reference: ref ? ref[0] : null};
        }""")
        res["valid_submit"] = done
        await page.screenshot(path=f"{OUT}/contact.mobile.form-success.png")
        res["api_calls"] = res["network"]
        await browser.close()
    with open(f"{OUT}/b1r2_form.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1)[:3200])

asyncio.run(main())
