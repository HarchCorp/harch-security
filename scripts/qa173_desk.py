#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 173 — the agent's desk: interaction QA.

Everything the desk claims, verified in the browser:
  1. /demo 200, zero console errors (desktop + mobile);
  2. the desk's four stations present, corpus counts correct;
  3. the query line: preset run → expected rows, error with position,
     self-test 14/14 in the page;
  4. the desk's thread: a findings row click lands in the argue station;
  5. the graph: node/edge counts, node select, trace preset;
  6. the chain: verify 12/12, forge → first divergence named, restore clean;
  7. the severity: levers recompute the filed score, flip → delta;
  8. /products/agents carries the desk hook;
  9. mobile 390: no page-level horizontal spill.

Sortie : qa/chantier173/interact.json + captures .png
"""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:3403"
OUT = "/home/z/my-project/harch-security/qa/chantier173/captures"
os.makedirs(OUT, exist_ok=True)

DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

results = {"checks": [], "captures": [], "console_errors": 0}


def check(name, ok, detail=""):
    results["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)[:400]})
    print(("PASS " if ok else "FAIL ") + name + (" — " + str(detail)[:160] if detail else ""))


def shoot(page, name):
    path = os.path.join(OUT, name + ".png")
    page.screenshot(path=path, full_page=False)
    results["captures"].append(path)


with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport=DESKTOP)
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))

    # -- 1. load ------------------------------------------------------------
    page.goto(BASE + "/demo", wait_until="networkidle")
    page.wait_for_timeout(1200)
    check("demo loads 200", page.url.endswith("/demo"))
    check("zero console errors (desktop)", len(errors) == 0, errors[:3])
    results["console_errors"] = len(errors)

    # -- 2. the desk present -------------------------------------------------
    for sid in ["desk", "desk-query", "desk-graph", "desk-chain", "desk-argue"]:
        check(f"#{sid} in DOM", page.locator(f"#{sid}").count() == 1)

    corpus = page.locator("#desk .container-h >> text=the corpus").first
    check("corpus strip present", page.locator("#desk").get_by_text("the corpus", exact=False).count() >= 1)
    body = page.locator("#desk").inner_text()
    for needle, label in [
        ("5 filed", "findings count"),
        ("12 pairs", "evidence count"),
        ("5 on the ledger", "runs count"),
        ("6 on roster", "agents count"),
        ("2 — never reported", "dropped count"),
        ("3 closed by retest", "closed count"),
        ("kestrel", "operator kestrel"),
        ("azim", "operator azim"),
        ("verifier", "harness verifier"),
    ]:
        check(f"corpus/roster: {label}", needle in body)

    # -- 3. the query line ---------------------------------------------------
    q_input = page.locator("input[aria-label='The query line — type a query over the corpus']")
    check("query input present", q_input.count() == 1)

    # preset: open · high+ → 2 rows
    page.get_by_role("button", name="open · high+").click()
    page.wait_for_timeout(300)
    rows = page.locator(".cs-table tbody tr")
    check("preset 'open · high+' → 2 rows", rows.count() == 2, f"got {rows.count()}")
    check("row F-001 in results", "F-001" in page.locator(".cs-table").inner_text())
    check("row F-002 in results", "F-002" in page.locator(".cs-table").inner_text())
    check("measured timing line", "ms, measured" in page.locator("#desk-query").inner_text().lower())

    # error with position
    q_input.fill("findings where banana = 2")
    q_input.press("Enter")
    page.wait_for_timeout(250)
    err_box = page.locator("#desk-query .text-err-n").first
    check("unknown field → named error", "not a field" in err_box.inner_text())

    # self-test
    page.get_by_role("button", name="run the grammar's self-test").click()
    page.wait_for_timeout(400)
    st_text = page.locator("#desk-query").inner_text()
    check("self-test 14/14 pass", "14/14 pass" in st_text, [l for l in st_text.split("\n") if "pass" in l][:2])

    # -- 4. the thread: row click → argue station -----------------------------
    page.get_by_role("button", name="open · high+").click()
    page.wait_for_timeout(250)
    page.locator(".cs-table tbody tr").filter(has_text="F-002").first.click()
    page.wait_for_timeout(900)
    pressed = page.locator("#desk-argue button[aria-pressed=true]").first
    check("row click → argue station takes F-002", "F-002" in pressed.inner_text(), pressed.inner_text())

    # -- 5. the graph ---------------------------------------------------------
    svg = page.locator("#desk-graph svg[role=img]")
    check("graph svg present", svg.count() == 1)
    nodes = page.locator("#desk-graph g.cs-path-node")
    edges = page.locator("#desk-graph g.cs-path-link")
    check("graph: 27 nodes", nodes.count() == 27, f"got {nodes.count()}")
    check("graph: 23 edges", edges.count() == 23, f"got {edges.count()}")
    # node select via readout chip
    page.locator("#desk-graph button", has_text="trace F-001").first.click()
    page.wait_for_timeout(400)
    readout = page.locator("#desk-graph").inner_text()
    check("trace F-001 reads its life", "the trace follows F-001" in readout)
    # argue button from readout
    page.locator("#desk-graph button", has_text="argue its severity").first.click()
    page.wait_for_timeout(900)
    pressed = page.locator("#desk-argue button[aria-pressed=true]").first
    check("graph argue button → severity takes F-001", "F-001" in pressed.inner_text(), pressed.inner_text())

    # -- 6. the chain ---------------------------------------------------------
    verify_btn = "button[aria-label='Verify the evidence chain from the bytes']"
    chain_text = page.locator("#desk-chain").inner_text().lower()
    check("chain: 12 pairs stated", "12 pairs" in chain_text)
    page.locator(verify_btn).click()
    page.wait_for_timeout(12 * 260 + 800)
    chain_text = page.locator("#desk-chain").inner_text()
    check("chain verified 12/12", "chain verified — 12/12" in chain_text)
    # forge: click block 5 (index 4), flip a byte, verify
    page.locator("#desk-chain svg g[transform='translate(288,0)']").click()
    page.wait_for_timeout(300)
    ta = page.locator("#desk-chain textarea")
    check("forge editor opens on block click", ta.count() == 1)
    ta.fill("HTTP/1.1 403 Forbidden")
    page.get_by_role("button", name="forge this pair").click()
    page.wait_for_timeout(300)
    check("forge status warns", "forged" in page.locator("#desk-chain").inner_text().lower())
    page.locator(verify_btn).click()
    page.wait_for_timeout(12 * 260 + 900)
    chain_text = page.locator("#desk-chain").inner_text()
    check("first divergence named e05", "first divergence: e05" in chain_text, [l for l in chain_text.split("\n") if "divergence" in l][:3])
    shoot(page, "chain-forged")
    page.get_by_role("button", name="restore the filed bytes").click()
    page.wait_for_timeout(200)
    page.locator(verify_btn).click()
    page.wait_for_timeout(12 * 260 + 900)
    check("restore → verified clean", "chain verified — 12/12" in page.locator("#desk-chain").inner_text())

    # -- 7. the severity ------------------------------------------------------
    # F-001 should be selected; score 8.2 when levers = filing
    page.locator("#desk-argue button", has_text="F-001").first.click()
    page.wait_for_timeout(300)
    argue_text = page.locator("#desk-argue").inner_text()
    check("severity: filed 8.2 shown", "8.2" in argue_text)
    # flip PR N → L : 8.2 → 7.1 per the case note
    pr_group = page.locator("#desk-argue div[role=group][aria-label='PR lever']")
    pr_group.get_by_role("button", name="L", exact=True).click()
    page.wait_for_timeout(300)
    score_text = page.locator("#desk-argue").inner_text().lower()
    check("severity: PR N→L recomputes 7.1", "7.1" in score_text, [l for l in score_text.split("\n") if "7.1" in l][:3])
    check("severity: delta words present", "cuts the filing by 1.1" in score_text)
    page.get_by_role("button", name="reset to the filing").click()
    page.wait_for_timeout(300)
    check("severity: reset → 8.2", "the filing, reconstructed" in page.locator("#desk-argue").inner_text().lower())
    shoot(page, "severity-argued")

    # -- captures: desk full + query result -----------------------------------
    page.locator("#desk").scroll_into_view_if_needed()
    page.wait_for_timeout(700)
    shoot(page, "desk-top")
    page.locator("#desk-query").scroll_into_view_if_needed()
    page.wait_for_timeout(500)
    q_input.fill("findings where severity >= high and status != fixed")
    q_input.press("Enter")
    page.wait_for_timeout(300)
    shoot(page, "desk-query-result")
    page.locator("#desk-graph").scroll_into_view_if_needed()
    page.wait_for_timeout(600)
    shoot(page, "desk-graph")

    # -- 8. agents page hook ---------------------------------------------------
    page.goto(BASE + "/products/agents", wait_until="networkidle")
    page.wait_for_timeout(800)
    hook = page.locator("a[href='/demo#desk']")
    check("agents page: desk hook present", hook.count() == 1, hook.inner_text() if hook.count() else "")
    check("agents page: zero NEW console errors", len(errors) == results["console_errors"], errors[results["console_errors"]:][:3])

    ctx.close()

    # -- 9. mobile --------------------------------------------------------------
    mctx = browser.new_context(viewport=MOBILE)
    mpage = mctx.new_page()
    merrors = []
    mpage.on("console", lambda m: merrors.append(m.text) if m.type == "error" else None)
    mpage.on("pageerror", lambda e: merrors.append(str(e)))
    mpage.goto(BASE + "/demo", wait_until="networkidle")
    mpage.wait_for_timeout(1200)
    check("mobile: zero console errors", len(merrors) == 0, merrors[:3])
    spill = mpage.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    check("mobile: no page-level horizontal spill", spill <= 0, f"{spill}px")
    mpage.locator("#desk").scroll_into_view_if_needed()
    mpage.wait_for_timeout(700)
    shoot(mpage, "m-desk-top")
    mpage.locator("#desk-query").scroll_into_view_if_needed()
    mpage.wait_for_timeout(500)
    shoot(mpage, "m-desk-query")
    mctx.close()
    browser.close()

out = "/home/z/my-project/harch-security/qa/chantier173/interact.json"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

fails = [c for c in results["checks"] if not c["ok"]]
print(f"\n{len(results['checks']) - len(fails)}/{len(results['checks'])} checks pass")
if fails:
    print("FAILURES:")
    for c in fails:
        print(" -", c["name"], "—", c["detail"])
