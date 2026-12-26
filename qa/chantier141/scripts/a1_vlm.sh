#!/usr/bin/env bash
# A1 VLM inspection helper (fail-safe, 429-aware):
#   a1_vlm.sh <image> <route-label> [extra-context]
# Unique output file per call; verifies fresh output; long exponential backoff on failure.
IMG="$1"; ROUTE="$2"; EXTRA="${3:-}"
STAMP=$$
OUT="/tmp/A1-${STAMP}-$(basename "$IMG" .png).vlm.json"
rm -f "$OUT"
PROMPT="You are a meticulous frontend QA inspector looking at a MOBILE (390px wide) screenshot${EXTRA} of route $ROUTE of harchsecurity.tech (grayscale security-agency site, near-black bg #0c0d10, off-white text). List EVERY visual defect visible: overlapping or colliding text, text touching or clipped by container edges, elements overlapping each other, misaligned elements, broken columns, cramped or inconsistent spacing, truncated words, mis-centered icons, awkward composition, illegible text (too small/low contrast). For each defect give approximate position (top/middle/bottom, left/center/right), what exactly you see, and severity (P0 broken, P1 major, P2 noticeable, P3 minor). Be exhaustive but ONLY report REAL visible defects, not stylistic choices like dark background or tiny mono labels in console mockups unless genuinely illegible. If a defect is not visible in this crop, say nothing about it."
ok=0
for attempt in 1 2 3 4 5 6 7 8; do
  if z-ai vision -p "$PROMPT" -i "$IMG" -o "$OUT" >/dev/null 2>&1 && [ -s "$OUT" ]; then
    ok=1; break
  fi
  # backoff: 6,12,25,45,70,100,140 s (with small jitter)
  sleep $(python3 -c "import random;print(int($((attempt*attempt)) * 1.6 + random.uniform(0,4)))")
done
if [ "$ok" != "1" ]; then echo "VLM_FAILED for $IMG"; exit 1; fi
python3 -c "
import json,sys
try:
    d=json.load(open('$OUT'))
    c=d['choices'][0]['message']['content']
    if not c or not c.strip(): sys.exit('EMPTY')
    print(c)
except Exception:
    print('VLM_BAD_OUTPUT'); sys.exit(1)
" || { echo "VLM_FAILED(parse) for $IMG"; exit 1; }
