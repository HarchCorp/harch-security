#!/usr/bin/env bash
# vlm_terrain_88.sh — Chantier 88 (WALL 5) : boucle VLM sur les captures terrain PRODUCTION.
# Protocole 85/87/88 : le VLM voit le viewport (captures lisibles) ; les
# allégations sont vérifiées au DOM avant correction ; sortie JSON structurée.
set -u
cd "$(dirname "$0")/../.."   # repo root
OUT=qa/chantier88/vlm-terrain
mkdir -p "$OUT"

declare -a SHOTS=(
  "home-en:Live production homepage with hero, animated terminal panel and facts strip. Check: hero title readable, terminal panel rendered without overlap, no broken glyphs or mojibake, layout intact at this width. PASS or defects."
  "home-fr:French production homepage. Check: French labels render correctly (accents intact, no mojibake, no truncation), same layout quality as the English version. PASS or defects."
  "sol-mech-en:Three-act mechanism flow (I/II/III tabs) on a solution page, act II active. Check: tabs aligned, active state visible, accordion styling consistent, no overflow or overlap. PASS or defects."
  "sol-mech-fr:French version of the mechanism flow, act II active. Check: French labels render correctly, tabs and accordion work visually. PASS or defects."
  "sol-wizard-en:Two-question recommendation wizard on the solutions hub, one answer selected. Check: question layout, answer options as selectable rows, published weights visible, no overlap. PASS or defects."
  "ind-chain-en:Interactive five-stage threat chain (Entry to Impact) on the healthcare industry page, stage 4 active. Check: five numbered nodes connected by arrows, active node highlighted, panel below readable with control chips. PASS or defects."
  "ind-chain-fr:French version of the five-stage threat chain, stage 4 active. Check: French labels render, control chips visible under the panel heading. PASS or defects."
  "ind-rank-en:Nine sector cards in a grid with filter chips above and published weights. Check: cards aligned, chips readable, no overlap. PASS or defects."
  "svc-canvas-en:Service engagement canvas with three columns (prerequisites, numbered steps, deliverables), step 3 active. Check: three columns balanced, step buttons visible, no overlap at this viewport width. PASS or defects."
  "svc-canvas-fr:French version of the engagement canvas, step 3 active. Check French labels and column layout. PASS or defects."
  "blog-toc-en:Blog article with a sticky table of contents on the left and article body right, section 2 active. Check: TOC aligned, one link highlighted as current, reading rail visible. PASS or defects."
  "prod-sheet-en:Product datasheet with an identity band (chain diagram), capability accordions, and a comparison table (sorted). Check: chain mini renders, table columns aligned, rows readable. PASS or defects."
  "prod-sheet-fr:French version of the product datasheet. Check French labels and table rendering. PASS or defects."
  "pqc-quad-en:PQC hub with four quadrants each listing sub-pages with counts. Check: quadrant grid 2x2, lists aligned, no overlap. PASS or defects."
  "about-tl-en:Company page with a vertical timeline of numbered chantier steps 77 to 88. Check: timeline nodes aligned on a vertical line, texts readable. PASS or defects."
  "contact-recap-en:Contact form step 3 showing a review summary (read-back of entered values as a list) before sending. Check: the recap list renders with labels and values aligned, no clipped text. PASS or defects."
)

for entry in "${SHOTS[@]}"; do
  slug="${entry%%:*}"
  prompt="${entry#*:}"
  f="qa/chantier88/terrain/${slug}-d.png"
  [ -f "$f" ] || f="qa/chantier88/terrain/${slug}-m.png"
  [ -f "$f" ] || continue
  echo "— VLM terrain: $slug"
  z-ai vision -p "You are a rigorous web QA reviewer inspecting a LIVE PRODUCTION capture of harchsecurity.tech. ${prompt} Report defects with location, then strengths, then verdict PASS/FAIL." -i "./$f" -o "$OUT/${slug}.json" >/dev/null 2>&1 || echo "  (VLM error on $slug)"
  python3 - "$OUT/${slug}.json" "$slug" << 'PY'
import json, sys, re
try:
    d = json.load(open(sys.argv[1]))
    c = d["choices"][0]["message"]["content"]
    tail = c[-400:]
    verdict = "FAIL" if re.search(r'\bFAIL\b', tail) else ("PASS" if re.search(r'\bPASS\b', tail) else "?")
    print("  verdict: %s" % verdict)
    open(sys.argv[1] + ".txt", "w").write(c)
except Exception as e:
    print("  (parse error: %s)" % e)
PY
done
echo "DONE — agrégation…"
python3 - <<'PY'
import json, glob, re
rows = []
for f in sorted(glob.glob('qa/chantier88/vlm-terrain/*.json')):
    slug = f.split('/')[-1].replace('.json', '')
    try:
        c = json.load(open(f))["choices"][0]["message"]["content"]
    except Exception:
        continue
    tail = c[-400:]
    v = "FAIL" if re.search(r'\bFAIL\b', tail) else ("PASS" if re.search(r'\bPASS\b', tail) else "?")
    rows.append({"slug": slug, "verdict": v, "chars": len(c)})
json.dump(rows, open('qa/chantier88/vlm-terrain/agrege.json', 'w'), indent=1)
p = sum(1 for r in rows if r["verdict"] == "PASS")
print("VLM terrain: %d PASS / %d total" % (p, len(rows)))
for r in rows:
    if r["verdict"] != "PASS":
        print("  !!", r["slug"], r["verdict"])
PY
