#!/usr/bin/env bash
# Chantier 91 — faits DOM (console, overflow, chrome f91, fontes) via
# agent-browser, orchestration en Python pour un parsing robuste.
set -u
BASE="http://127.0.0.1:8088"
srv_pid=""
cleanup() { [ -n "$srv_pid" ] && kill "$srv_pid" 2>/dev/null; }
trap cleanup EXIT
python3 scripts/serve_dev.py 8088 > /tmp/serve_91.log 2>&1 &
srv_pid=$!
for i in $(seq 1 30); do curl -s -o /dev/null "$BASE/robots.txt" && break; sleep 0.5; done

python3 - "$BASE" <<'PYEOF'
import json, subprocess, sys
BASE = sys.argv[1]
subprocess.run(["agent-browser", "set", "viewport", "1440", "1000"],
               capture_output=True)
pages = ["/en/", "/fr/", "/en/platform", "/en/pqc", "/en/products",
         "/en/proof", "/en/pricing", "/en/blog", "/en/contact",
         "/en/resources/glossary", "/en/solutions", "/en/industries",
         "/en/services", "/en/about", "/en/get-started", "/en/pqc-scan"]
JS = ("JSON.stringify({ovwX: document.documentElement.scrollWidth - "
      "document.documentElement.clientWidth, hdr: !!document.querySelector('.hdr'),"
      "navov: !!document.querySelector('#navov'),"
      "adv: !!document.querySelector('[data-advisory]'),"
      "hasAdv: document.body.classList.contains('has-advisory'),"
      "fArchivo: document.fonts.check('1rem Archivo'),"
      "fGrot: document.fonts.check('1rem \"Space Grotesk\"'),"
      "fMono: document.fonts.check('1rem \"IBM Plex Mono\"'),"
      "links: document.querySelectorAll('.footer--map a').length})")
report, fails = {}, 0
for p in pages:
    subprocess.run(["agent-browser", "open", BASE + p], capture_output=True)
    subprocess.run(["agent-browser", "wait", "--load", "networkidle"],
                   capture_output=True)
    errs = subprocess.run(["agent-browser", "errors"], capture_output=True,
                           text=True).stdout.strip()
    raw = subprocess.run(["agent-browser", "eval", JS], capture_output=True,
                         text=True).stdout.strip()
    try:
        facts = json.loads(json.loads(raw)) if raw.startswith('"') else json.loads(raw)
    except Exception:
        facts = {"parse_error": raw[:160]}
    n_err = len([l for l in errs.splitlines() if l.strip()]) if errs else 0
    ok = (n_err == 0 and facts.get("ovwX") == 0 and facts.get("hdr")
          and facts.get("navov"))
    if not ok:
        fails += 1
    facts["consoleErrors"] = n_err
    report[p] = facts
    print("PASS" if ok else "FAIL", p, json.dumps(facts, ensure_ascii=False))
with open("/home/z/my-project/harch-security/qa/chantier91/captures/f91/dom_facts.json",
          "w") as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print("DOM facts :", len(pages) - fails, "/", len(pages), "pages OK")
sys.exit(1 if fails else 0)
PYEOF
