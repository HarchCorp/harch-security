#!/usr/bin/env bash
# Chantier 126 — VLM review of live captures, world-class standard.
set -u
CAP=/home/z/my-project/harch-security-repo/qa/chantier126/captures
OUT=/home/z/my-project/harch-security-repo/qa/chantier126/vlm
mkdir -p "$OUT"

PROMPT='You are auditing a page of harchsecurity.tech — Harch Security, a company presenting autonomous offensive security agents (AI agents that attack apps/APIs/code/cloud, prove findings, map attack paths). The bar: a world-class INTERNATIONAL cybersecurity company (think trident.security, Snyk, Semgrep). A CTO or CISO of a global company is judging. Review this screenshot and report EXHAUSTIVELY: (1) VISUAL DEFECTS — misalignment, contrast failures, overlapping or truncated elements, broken components, inconsistent spacing/typography, empty or dead zones; (2) CREDIBILITY — wording that reads as unprofessional, fake, overclaiming, or confusing; anything that would make a serious buyer doubt the company; (3) UX — unclear CTAs, confusing navigation, wasted space, mobile-specific problems; (4) WORLD-CLASS GAP — what the best competitors do on the equivalent page that this page lacks. Number every finding. End with a verdict line: VERDICT: SHIP — or — VERDICT: FIX — followed by the blocking items only.'

review () {
  local img="$1" name="$2"
  if [ -s "$OUT/$name.json" ]; then echo "skip $name (exists)"; return; fi
  z-ai vision -p "$PROMPT" -i "$img" -o "$OUT/$name.json" >/dev/null 2>&1 \
    && echo "done $name" || echo "FAIL $name"
}

for pair in \
  "d-home-fold:home-desktop-fold" \
  "m-home-fold:home-mobile-fold" \
  "d-how-it-works-full:howitworks-desktop-full" \
  "d-platform-full:platform-desktop-full" \
  "d-solutions-enterprise-full:solutions-enterprise-full" \
  "d-writing-full:writing-index-full" \
  "d-writing-offensive-turn-fold:article-fold" \
  "d-about-full:about-full" \
  "d-status-full:status-full" \
  "d-security-full:security-full" \
  "d-contact-full:contact-full" \
  "d-guides-full:guides-full" \
  "d-notfound-fold:notfound-desktop" \
  "m-how-it-works-fold:howitworks-mobile-fold" \
  ; do
  img="${pair%%:*}"; name="${pair##*:}"
  review "$CAP/$img.png" "$name"
done
echo "ALL DONE"
