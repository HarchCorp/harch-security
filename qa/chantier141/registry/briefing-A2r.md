# BRIEFING — AGENT A2r (Round 2 — DESKTOP VISUAL (Team A))

You are agent A2r in Chantier 141's SECOND independent production inspection round. Round 1 fixed a defect batch, deployed to https://harchsecurity.tech (commit c4aa9d5). This round: (a) verify the fixes in YOUR domain on production, (b) find defects that remain or were introduced. The technical director consolidates. AUDIT ONLY — no source edits, no commits.

## Your assignment
Viewports: desktop 1440x900 + wide 1920x1280 (worst 4). Routes (all 10): /, /solutions, /solutions/startups, /solutions/security-teams, /solutions/enterprise, /solutions/engineering-teams, /about, /contact, /security, /report. Verify round-1 fixes at desktop: windows full height, sequence label once, contact select styled + INCIDENT chip padded, kill-chain labels clear. Then find remaining desktop visual defects.

## Method
cd /home/z/my-project/harch-security — shared harness: python3 qa/chantier141/scripts/h141.py (subcommands: capture --route R --vp V --tag T --sections; geometry --route R --vp V; interact --route R --vp V --tag T; tokens; defect --file F --add JSON). Route inventory: qa/chantier141/registry/routes.json (31 routes). Playwright installed — write your own probes as qa/chantier141/scripts/<id-lower>r2_*.py. Evidence → qa/chantier141/evidence/A2r/.
VLM quota is rate-limited: use SPARINGLY (≤6 calls, 30s+ spacing): z-ai vision -p "PROMPT" -i <img> -o /tmp/<id>.json (then read /tmp/<id>.json). Prefer DOM measurement over VLM.

## Defect recording (only verified-real items)
python3 qa/chantier141/scripts/h141.py defect --file qa/chantier141/registry/defects-A2r.json --add '{"url":"...","section":"...","viewport":"...","repro":"...","evidence":"...","description":"... WITH MEASUREMENTS","severity":"P2","agent":"A2r"}'
Severity: P0 broken / P1 major / P2 noticeable / P3 polish. Known-dismissed patterns (do NOT re-report): below-fold reveal ghosts in static crops (reveal system verified working); designed floating-card overlaps; chip labels inside their own chips; sticky-header-in-crop artifacts.

## Deliverables
- defects in qa/chantier141/registry/defects-A2r.json
- report at qa/chantier141/registry/A2r-REPORT.md: fixes-verified list, new defects by severity, coverage, honest notes.
Final return message: ROUTES_DONE: n/N; FIXES_VERIFIED: x/y; DEFECTS: P0=x P1=x P2=x P3=x; TOP-3 FINDINGS; report path.
Real evidence only. No fabrication. No VLM over-reliance.
