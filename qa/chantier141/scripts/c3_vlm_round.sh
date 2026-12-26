#!/usr/bin/env bash
# C3 VLM inspection loop with 429 backoff — inspects crops, saves JSON evidence.
set -u
cd /home/z/my-project/harch-security
OUT=qa/chantier141/evidence/vlm-c3
mkdir -p "$OUT"

inspect () {  # $1 image, $2 name, $3 desc
  local img="$1" name="$2" desc="$3" out="$OUT/$2.json"
  [ -f "$img" ] || { echo "SKIP(no img) $name"; return; }
  [ -f "$out" ] && { echo "EXISTS $name"; return; }
  local prompt="Precision forensic inspector. 2x zoomed crop of $desc of harchsecurity.tech (grayscale site, near-black #0c0d10, off-white #f4f4f5, graphite tones). Find pixel-level defects: baselines misaligned between adjacent elements, borders not flush with edges, text vertically off-center in its button by more than 2px, icons off-center, dither/brick transition bands clipped or malformed, text overlapping decorative lines, elements 1-3px off their grid column. Report each defect with its position and approximate px deviation. If none, say CLEAN. Terse."
  for attempt in 1 2 3 4; do
    z-ai vision -p "$prompt" -i "$img" -o "$out" >/dev/null 2>&1
    if [ -f "$out" ]; then echo "OK($attempt) $name"; return; fi
    echo "RETRY($attempt) $name (429 backoff)"
    sleep $((attempt*45))
  done
  echo "FAIL $name"
}

for n in home platform platform-black-box solutions how-it-works report; do
  inspect "qa/chantier141/evidence/pixel/crops/$n.hero.png" "$n.hero" "the first hero block"
done
for n in home platform platform-black-box solutions how-it-works report; do
  inspect "qa/chantier141/evidence/pixel/crops/$n.seam.png" "$n.seam" "the first section seam (dither/brick transition band)"
done
for n in home how-it-works report; do
  inspect "qa/chantier141/evidence/pixel/crops/$n.cta.png" "$n.cta" "the CTA band before the footer"
  inspect "qa/chantier141/evidence/pixel/crops/$n.footer.png" "$n.footer" "the footer top"
done
inspect "qa/chantier141/evidence/pixel/crops/home.herobottom.png" "home.herobottom" "the hero-bottom seam (dither/brick transition band)"
inspect "qa/chantier141/evidence/pixel/crops/how-it-works.herobottom.png" "how-it-works.herobottom" "the hero-bottom transition"
for n in home platform platform-black-box solutions how-it-works report; do
  inspect "qa/chantier141/evidence/pixel/crops/$n.header.png" "$n.header" "the header (top 96px)"
done
echo "---"
ls "$OUT" | wc -l
