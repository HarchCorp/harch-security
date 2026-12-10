#!/usr/bin/env bash
# vlm_recapture_terrain_88.sh — relance le VLM sur les captures recapturées
# (protocole corrigé : méga-menu fermé, sections scrollées, stagger terminé).
set -u
cd "$(dirname "$0")/../.."
OUT=qa/chantier88/vlm-terrain
mkdir -p "$OUT"

declare -a SHOTS=(
  "sol-wizard-en:Two-question recommendation wizard on the solutions hub, one answer selected and rendered as a filled checkbox in the active question. Check: question layout, the selected answer row shows its box filled, published weights footnote, no overlap. PASS or defects."
  "ind-rank-en:Nine sector cards in a grid with filter chips above (Regulatory pressure etc.) and published weights below. Check: cards aligned and fully visible (no semi-transparent card), chips readable, no overlap. PASS or defects."
  "prod-sheet-fr:French product datasheet EDR with the domain comparator table centered in view (stacked rows with uppercase labels). Check: French labels render correctly (no mojibake), table rows readable, no clipping mid-row. PASS or defects."
  "pqc-quad-en:PQC hub with four quadrants each listing sub-pages with counts. Check: quadrant grid 2x2, lists aligned, no nav dropdown overlaying the content. PASS or defects."
  "about-tl-en:Company page with a vertical numbered timeline of chantier steps 77 to 88. Check: timeline nodes aligned on a vertical rail, every step numbered and readable, no overlap. PASS or defects."
)

for entry in "${SHOTS[@]}"; do
  slug="${entry%%:*}"
  prompt="${entry#*:}"
  f="qa/chantier88/terrain/${slug}-d.png"
  [ -f "$f" ] || continue
  echo "— VLM recapture: $slug"
  z-ai vision -p "You are a rigorous web QA reviewer inspecting a LIVE PRODUCTION capture of harchsecurity.tech. ${prompt} Report defects with location, then strengths, then verdict PASS/FAIL." -i "./$f" -o "$OUT/${slug}.json" >/dev/null 2>&1 || echo "  (VLM error on $slug)"
  python3 - "$OUT/${slug}.json" << 'PY'
import json, sys, re
try:
    c = json.load(open(sys.argv[1]))["choices"][0]["message"]["content"]
    tail = c[-400:]
    verdict = "FAIL" if re.search(r'\bFAIL\b', tail) else ("PASS" if re.search(r'\bPASS\b', tail) else "?")
    print("  verdict: %s" % verdict)
    open(sys.argv[1] + ".txt", "w").write(c)
except Exception as e:
    print("  (parse error: %s)" % e)
PY
done
