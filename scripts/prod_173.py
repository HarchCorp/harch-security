#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 173 — vérification production : le desk, vivant sur harchsecurity.tech."""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto("https://harchsecurity.tech/demo#desk", wait_until="networkidle")
    page.wait_for_timeout(1500)

    for sid in ["desk", "desk-query", "desk-graph", "desk-chain", "desk-argue"]:
        assert page.locator(f"#{sid}").count() == 1, f"missing #{sid}"
    print("stations: all present")

    page.locator("#desk-query").scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    page.get_by_role("button", name="run the grammar's self-test").click()
    page.wait_for_timeout(600)
    st = page.locator("#desk-query").inner_text()
    print("production self-test:", "14/14 pass" if "14/14 pass" in st else "FAIL")

    page.locator("#desk-chain").scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    page.locator("button[aria-label='Verify the evidence chain from the bytes']").click()
    page.wait_for_timeout(12 * 260 + 900)
    ok = "chain verified — 12/12" in page.locator("#desk-chain").inner_text()
    print("production chain:", "PASS" if ok else "FAIL")

    # the desk's thread: preset → row click → argue station
    page.locator("#desk-query").scroll_into_view_if_needed()
    page.wait_for_timeout(300)
    page.get_by_role("button", name="open · high+").click()
    page.wait_for_timeout(300)
    page.locator(".cs-table tbody tr").filter(has_text="F-002").first.click()
    page.wait_for_timeout(900)
    pressed = page.locator("#desk-argue button[aria-pressed=true]").first
    print("production thread:", "F-002 taken" if "F-002" in pressed.inner_text() else "FAIL")

    print("production console errors:", len(errors), errors[:2] if errors else "")
    browser.close()
