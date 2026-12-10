#!/usr/bin/env bash
# vlm_88.sh — Chantier 88 (WALL 4) : boucle VLM sur les captures viewport.
# Protocole 85/87 : le VLM ne voit fiable que le viewport ; les allégations
# sont vérifiées au DOM avant correction ; sortie structurée JSON.
set -u
cd "$(dirname "$0")/../.."   # repo root
OUT=qa/chantier88/vlm
mkdir -p "$OUT"

declare -a SHOTS=(
  "sol-mech-en:Three-act mechanism flow (I/II/III tabs) with capability accordions below. Check: tabs aligned, active state visible, accordion styling consistent, no overflow/overlap. PASS or defects."
  "sol-mech-fr:French version of the same mechanism flow. Check: French labels render correctly (no mojibake, no truncation), tabs and accordion work visually. PASS or defects."
  "sol-wizard-en:Two-question recommendation wizard on a solutions hub. Check: question layout, answer options as selectable rows, no overlap. PASS or defects."
  "ind-chain-en:Interactive five-stage threat chain (Entry to Impact) with a panel below showing stage details and control chips. Check: five numbered nodes connected by arrows, active node highlighted, panel readable. PASS or defects."
  "ind-chain-fr:French version of the five-stage threat chain. Check: French labels render, control chips visible under the panel heading. PASS or defects."
  "ind-rank-en:Nine sector cards in a grid with filter chips above (Regulatory pressure etc.) and published weights. Check: cards aligned, chips readable. PASS or defects."
  "svc-canvas-en:Service engagement canvas with three columns (prerequisites left, numbered steps center, deliverables right). Check: three columns balanced, step buttons visible, no overlap on this viewport width. PASS or defects."
  "svc-canvas-fr:French version of the engagement canvas. Check French labels and column layout. PASS or defects."
  "blog-toc-en:Blog article with a sticky table of contents on the left (In this article) and article body right. Check: TOC aligned, one link highlighted as current. PASS or defects."
  "prod-sheet-en:Product datasheet with an identity band (chain diagram), capability accordions, and a comparison table. Check: chain mini renders, table columns aligned, rows readable. PASS or defects."
  "prod-sheet-fr:French version of the product datasheet. Check French labels and table rendering. PASS or defects."
  "pqc-quad-en:PQC hub with four quadrants each listing sub-pages with counts. Check: quadrant grid 2x2, lists aligned. PASS or defects."
  "about-tl-en:Company page with a vertical timeline of numbered chantier steps. Check: timeline nodes aligned on a vertical line, texts readable. PASS or defects."
  "contact-recap-en:Contact form step 3 showing a review summary (read-back of entered values as dt/dd list) before sending. Check: the recap list renders with labels and values aligned. PASS or defects."
)

for entry in "${SHOTS[@]}"; do
  slug="${entry%%:*}"
  prompt="${entry#*:}"
  f="qa/chantier88/captures/${slug}-d.png"
  [ -f "$f" ] || f="qa/chantier88/captures/${slug}-m.png"
  [ -f "$f" ] || continue
  echo "— VLM: $slug"
  z-ai vision -p "You are a rigorous web QA reviewer. ${prompt} Report defects with location, then strengths, then verdict PASS/FAIL." -i "./$f" -o "$OUT/${slug}.json" >/dev/null 2>&1 || echo "  (VLM error on $slug)"
  python3 - "$OUT/${slug}.json" "$slug" << 'PY'
import json, sys
try:
    d = json.load(open(sys.argv[1]))
    c = d["choices"][0]["message"]["content"]
    verdict = "PASS" if "PASS" in c.split("Verdict")[-1] if False else ("FAIL" if "FAIL" in c[-200:] else "?")
    print("  verdict:", verdict)
    print("  ", c[:220].replace("\n", " "))
except Exception as e:
    print("  parse error:", e)
PY
done
echo "done: $OUT"
