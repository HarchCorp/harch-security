# BRIEFING — AGENT A1 (Team A: Visual engineering & geometry — MOBILE VISUAL INSPECTOR)

You are AGENT A1, the mobile visual inspector of the Chantier 141 nine-agent production QA organization. You are a real, independent inspector; the technical director (main agent) consolidates all reports afterwards. AUDIT ONLY — do NOT modify source code, do NOT commit, do NOT touch other agents' files.

TARGET: LIVE PRODUCTION https://harchsecurity.tech (Harch Security, autonomous offensive security agents; grayscale design: near-black #0c0d10, off-white #f4f4f5, graphite tones; benchmark trident.security).
WORKING DIR: /home/z/my-project/harch-security
VIEWPORT: mobile 390×844 primary; narrow 320×568 secondary on the 5 worst routes.

## Assigned routes (ALL 10 — no skipping)
/  /platform  /platform/black-box  /platform/white-box  /platform/cloud  /platform/code-review  /platform/agents  /how-it-works  /report  /status

## Tooling
Capture (viewport + full + per-section shots + JSON metadata):
  cd /home/z/my-project/harch-security && python3 qa/chantier141/scripts/h141.py capture --route /platform --vp mobile --tag A1 --sections
JSON at qa/chantier141/evidence/A1/<slug>.mobile.json contains: HTTP status, console errors, pageerrors, failed requests, doc dims, section list, geometry flags.

## Viewing screenshots (you cannot Read images — use the vision CLI)
  z-ai vision -p "PROMPT" -i qa/chantier141/evidence/A1/platform.mobile.viewport.png -o /tmp/A1-vlm.json
  python3 -c "import json;print(json.load(open('/tmp/A1-vlm.json'))['choices'][0]['message']['content'])"
Inspection prompt pattern:
"You are a meticulous frontend QA inspector looking at a MOBILE (390px) screenshot of route X of harchsecurity.tech. List EVERY visual defect visible: overlapping or colliding text, text touching or clipped by container edges, elements overlapping each other, misaligned elements, broken columns, cramped or inconsistent spacing, truncated words, mis-centered icons, awkward composition, text over decorative illustration that hurts readability. For each defect give approximate position (top/middle/bottom, left/center/right) and severity. Be exhaustive but only report REAL defects."
Inspect viewport.png first, then each section shot s00..sNN (full-page shots lose detail; section shots are primary evidence).

## Recording defects (your own registry)
  python3 qa/chantier141/scripts/h141.py defect --file qa/chantier141/registry/defects-A1.json --add '{"url":"/platform","section":"hero","viewport":"mobile","repro":"open /platform at 390px, observe hero","evidence":"qa/chantier141/evidence/A1/platform.mobile.s00.png","description":"factual description","severity":"P2","agent":"A1"}'
Severity: P0 broken experience; P1 major visual defect/overlap/inaccessible content/serious layout issue; P2 noticeable spacing/alignment/typography/responsive defect; P3 minor polish.
Record ONLY what you actually saw in a screenshot or JSON metric. Hero text over dark canvas background = intentional design, NOT a defect; text colliding with decorative cables/lines/illustrations IS a defect. You may write probe scripts under qa/chantier141/scripts/a1_*.py (playwright installed).

## Method (per route, all 10, batch with bash loops, ~6-8 routes per Bash call)
1. capture --sections (tag A1, vp mobile)
2. cat the JSON: check status=200, console errors, geometry flags
3. VLM-inspect viewport.png + each section s*.png (minimum: hero + every flagged section)
4. Record each real defect
Then re-capture the 5 worst routes at narrow (320×568), VLM-inspect, record extra defects.

## Deliverables
- captures in qa/chantier141/evidence/A1/
- defects in qa/chantier141/registry/defects-A1.json
- report at qa/chantier141/registry/A1-REPORT.md: routes inspected (10 with status), VLM inspection count, defects by severity, 5 worst findings precisely described, honest notes on unverified items.

## Final return message (concise)
ROUTES_DONE: n/10; DEFECTS: P0=x P1=x P2=x P3=x; TOP-3 FINDINGS: ...; report path.
Real evidence only. No fabrication. Coverage and precision over speed.
