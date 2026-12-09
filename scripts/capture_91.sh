#!/usr/bin/env bash
# Chantier 91 — captures de la couche f91 (chrome + états interactifs) et
# faits DOM (erreurs console, overflow horizontal) sur le build local.
set -u
BASE="http://127.0.0.1:8088"
OUT="/home/z/my-project/harch-security/qa/chantier91/captures/f91"
mkdir -p "$OUT"

srv_pid=""
cleanup() { [ -n "$srv_pid" ] && kill "$srv_pid" 2>/dev/null; }
trap cleanup EXIT

python3 scripts/serve_dev.py 8088 > /tmp/serve_91.log 2>&1 &
srv_pid=$!
for i in $(seq 1 30); do
  curl -s -o /dev/null "$BASE/robots.txt" && break
  sleep 0.5
done

echo "== f91 chrome : desktop 1440x1000 =="
agent-browser set viewport 1440 1000 >/dev/null 2>&1
snap() { # $1 name  $2 url
  agent-browser open "$BASE$2" >/dev/null 2>&1
  agent-browser wait --load networkidle >/dev/null 2>&1
  agent-browser screenshot "$OUT/$1.png" >/dev/null 2>&1
  echo "  $1"
}
snap en-home-top "/en/"
agent-browser screenshot --full-page "$OUT/en-home-full.png" >/dev/null 2>&1
snap en-platform "/en/platform"
snap en-pqc "/en/pqc"
snap en-products "/en/products"
snap en-proof "/en/proof"
snap fr-home "/fr/"

echo "== f91 états interactifs =="
# overlay « The Chain » ouvert (desktop)
agent-browser open "$BASE/en/" >/dev/null 2>&1
agent-browser wait --load networkidle >/dev/null 2>&1
agent-browser click "[data-open-nav]" >/dev/null 2>&1
sleep 0.6
agent-browser screenshot "$OUT/en-overlay-open.png" >/dev/null 2>&1
echo "  en-overlay-open"
# overlay + hover d'un item (sous-liens ↳ révélés)
agent-browser hover ".nav-ov-it:nth-child(3) .nav-ov-a" >/dev/null 2>&1
sleep 0.3
agent-browser screenshot "$OUT/en-overlay-hover.png" >/dev/null 2>&1
echo "  en-overlay-hover"
agent-browser click "[data-close-nav]" >/dev/null 2>&1
sleep 0.3
# advisory : visible au chargement (localStorage vide dans la session neuve)
agent-browser screenshot "$OUT/en-advisory-top.png" >/dev/null 2>&1
echo "  en-advisory-top"

echo "== f91 mobile 390x844 =="
agent-browser set viewport 390 844 >/dev/null 2>&1
snap m-home "/en/"
agent-browser screenshot --full-page "$OUT/m-home-full.png" >/dev/null 2>&1
snap m-platform "/en/platform"
# overlay mobile
agent-browser open "$BASE/en/" >/dev/null 2>&1
agent-browser wait --load networkidle >/dev/null 2>&1
agent-browser click "[data-open-nav]" >/dev/null 2>&1
sleep 0.6
agent-browser screenshot "$OUT/m-overlay-open.png" >/dev/null 2>&1
echo "  m-overlay-open"
agent-browser click "[data-close-nav]" >/dev/null 2>&1
sleep 0.3
snap fr-home-m "/fr/"

echo "== f91 faits DOM : console + overflow =="
python3 - <<'PYEOF'
import json, subprocess, sys
BASE = "http://127.0.0.1:8088"
pages = ["/en/", "/fr/", "/en/platform", "/en/pqc", "/en/products", "/en/proof",
         "/en/pricing", "/en/blog", "/en/contact", "/en/resources/glossary",
         "/en/solutions", "/en/industries", "/en/services", "/en/about",
         "/en/get-started", "/en/pqc-scan"]
fails = 0
report = []
for p in pages:
    out = subprocess.run(
        ["agent-browser", "eval", "--url", BASE + p,
         "JSON.stringify({errors: window.__errs ? window.__errs.length : -1,"
         " ovwX: document.documentElement.scrollWidth - document.documentElement.clientWidth,"
         " adv: !!document.querySelector('[data-advisory]'),"
         " hasAdv: document.body.classList.contains('has-advisory'),"
         " advH: document.documentElement.style.getPropertyValue('--adv-h') || '',"
         " hdr: !!document.querySelector('.hdr'),"
         " navov: !!document.querySelector('#navov'),"
         " fontsLoaded: document.fonts.check('1rem Archivo') && document.fonts.check('1rem \"Space Grotesk\"')})"],
        capture_output=True, text=True)
    try:
        r = json.loads(out.stdout.strip().strip('"').replace('\\"', '"'))
    except Exception:
        r = {"parse_error": out.stdout[:200]}
    report.append((p, r))
    if r.get("errors", 1) not in (0, -1) or r.get("ovwX", 1) != 0 or not r.get("hdr"):
        fails += 1
        print("FAIL", p, r)
    else:
        print("PASS", p, "adv=%s h=%s fonts=%s" % (r.get("adv"), r.get("advH"), r.get("fontsLoaded")))
with open("/home/z/my-project/harch-security/qa/chantier91/captures/f91/dom_facts.json", "w") as f:
    json.dump({p: r for p, r in report}, f, indent=1)
print("DOM facts:", fails, "échecs /", len(pages), "pages")
sys.exit(1 if fails else 0)
PYEOF

echo "DONE"
