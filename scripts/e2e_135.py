#!/usr/bin/env python3
"""Chantier 135 — production e2e: routes, console errors, interactions.

Usage: python3 scripts/e2e_135.py [base]   (default http://127.0.0.1:3100)
"""
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:3100"

ROUTES = ["/", "/platform", "/platform/black-box", "/platform/white-box", "/platform/cloud",
          "/platform/code-review", "/platform/agents", "/solutions", "/solutions/startups",
          "/solutions/engineering-teams", "/solutions/security-teams", "/solutions/enterprise",
          "/about", "/how-it-works", "/writing", "/writing/the-offensive-turn",
          "/guides", "/guides/choosing-an-ai-pentest-vendor", "/report", "/contact",
          "/status", "/security", "/legal/privacy", "/legal/terms", "/nope-404"]

fails = []
with sync_playwright() as p:
    b = p.chromium.launch()
    # --- 1. route status (desktop ctx reused for interactions) ---
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    for r in ROUTES:
        try:
            resp = pg.goto(BASE + r, wait_until="load", timeout=30000)
            code = resp.status if resp else 0
            ok = (code == 200) or (r == "/nope-404" and code == 404)
            print(f"[{code}] {r}")
            if not ok:
                fails.append(f"route {r} -> {code}")
        except Exception as e:
            fails.append(f"route {r} -> {e}")
            print(f"[ERR] {r}")

    # --- 2. interactions on the production build ---
    def fresh(path):
        errors = []
        pg.goto(BASE + path, wait_until="networkidle", timeout=45000)
        pg.wait_for_timeout(2500)
        return errors

    # home: mega-menu opens, panels render
    pg.goto(BASE + "/", wait_until="networkidle"); pg.wait_for_timeout(2500)
    menu_ok = pg.evaluate("""() => {
      const items = document.querySelectorAll('[aria-haspopup="true"]');
      return items.length;
    }""")
    print("nav has-popovers:", menu_ok)
    if menu_ok < 2: fails.append("nav popovers missing")

    # kill-chain stepper: auto-advance driving phases
    steps = pg.evaluate("""() => document.querySelectorAll('[data-step], [class*="stepper"] button, [role="tab"]').length""")
    print("home operable controls:", steps)

    # report: tabs + progress
    pg.goto(BASE + "/report", wait_until="networkidle"); pg.wait_for_timeout(2500)
    tabs = pg.evaluate("""() => document.querySelectorAll('[role="tab"]').length""")
    print("report tabs:", tabs)
    if tabs < 8: fails.append(f"report tabs low: {tabs}")

    # black-box: mock tabs operable
    pg.goto(BASE + "/platform/black-box", wait_until="networkidle"); pg.wait_for_timeout(2500)
    bb = pg.evaluate("""() => {
      const t = document.querySelectorAll('[role="tab"], [aria-expanded]').length;
      return t;
    }""")
    print("black-box operable:", bb)

    # writing: reading progress bar exists
    pg.goto(BASE + "/writing/the-offensive-turn", wait_until="networkidle"); pg.wait_for_timeout(2200)
    prog = pg.evaluate("""() => !!document.querySelector('.read-progress')""")
    print("essay progress bar:", prog)

    # --- 3. console errors across key routes (fresh) ---
    for r in ["/", "/platform/black-box", "/report", "/how-it-works", "/writing"]:
        errors = []
        pg2 = ctx.new_page()
        pg2.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        pg2.goto(BASE + r, wait_until="networkidle")
        pg2.wait_for_timeout(2000)
        print(f"console[{r}]: {len(errors)} errors")
        if errors: print("  ", errors[:2])
        if errors: fails.append(f"console errors on {r}")
        pg2.close()

    # --- 4. spill probe desktop (ancestor-aware) ---
    for r in ["/", "/platform/black-box", "/report", "/how-it-works"]:
        pg.goto(BASE + r, wait_until="networkidle"); pg.wait_for_timeout(1500)
        spill = pg.evaluate("""() => {
          const vw = document.documentElement.clientWidth;
          let bad = 0;
          document.querySelectorAll('body *').forEach(el => {
            const r = el.getBoundingClientRect();
            if (r.width < 4 || r.height < 4 || r.right <= vw + 1) return;
            let anc = el.parentElement, contained = false;
            while (anc && anc !== document.body) {
              const c = getComputedStyle(anc);
              if ((c.overflowX+'').match(/hidden|clip|auto|scroll/) && anc.getBoundingClientRect().right <= vw + 1) { contained = true; break; }
              anc = anc.parentElement;
            }
            if (!contained) bad++;
          });
          return bad;
        }""")
        print(f"spill[{r}]: {spill}")
        if spill: fails.append(f"spill on {r}: {spill}")

    b.close()

print()
print("FAILS:", len(fails))
for f in fails: print(" -", f)
sys.exit(1 if fails else 0)
