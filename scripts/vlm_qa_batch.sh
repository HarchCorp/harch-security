#!/usr/bin/env bash
# Vision QA over the key Wave-1 screenshots.
set -u
OUT=/home/z/my-project/download/qa-screens/vlm
mkdir -p "$OUT"

PROMPT_TMPL='You are performing a strict design QA review of a full-page screenshot of a cybersecurity corporate website page ("%s", locale %s) rendered at %s. Evaluate tersely, scoring 1-5 each: 1. Spaciousness (generous margins/negative space, no cramped layouts). 2. Layout geometry (grid alignment, balanced compositions, precise alignment). 3. Cinematic storytelling. 4. Typography and contrast. 5. Visual defects (overlaps, misalignment, overflow, awkward gaps, monotone repetition). End with VERDICT: PASS or FAIL and the top issues. Be terse and specific.'

run() {
  local file="$1" label="$2" locale="$3" width="$4"
  local out="$OUT/${locale}-${width}-$(basename "$file" .png).json"
  [ -s "$out" ] && { echo "skip $label (cached)"; return; }
  z-ai vision -p "$(printf "$PROMPT_TMPL" "$label" "$locale" "$width")" -i "$file" -o "$out" >/dev/null 2>&1
  echo "done $label @$width"
}

S=/home/z/my-project/download/qa-screens

run "$S/en/1440/home.png"                 "homepage" en 1440
run "$S/en/1024/home.png"                 "homepage" en 1024
run "$S/en/390/home.png"                  "homepage" en 390
run "$S/en/1920/platform.png"             "platform hub" en 1920
run "$S/en/390/platform.png"              "platform hub" en 390
run "$S/en/1920/capabilities.png"         "capabilities hub" en 1920
run "$S/en/1920/trust.png"                "trust hub" en 1920
run "$S/en/1920/contact.png"             "contact" en 1920
run "$S/en/1920/insights.png"            "insights hub" en 1920
run "$S/en/1920/legal-privacy.png"        "legal privacy" en 1920
run "$S/en/1920/platform-model-gateway.png" "model gateway" en 1920
run "$S/en/1920/platform-task-lifecycle.png" "task lifecycle" en 1920
run "$S/en/1920/audiences.png"            "audiences hub" en 1920
run "$S/en/1920/industries.png"           "industries hub" en 1920
run "$S/en/390/industries.png"            "industries hub" en 390
run "$S/en/1920/about.png"                "about" en 1920
run "$S/fr/1920/home.png"                  "homepage" fr 1920
run "$S/fr/1920/platform.png"             "platform hub" fr 1920
run "$S/fr/390/home.png"                  "homepage" fr 390
echo "ALL DONE"
