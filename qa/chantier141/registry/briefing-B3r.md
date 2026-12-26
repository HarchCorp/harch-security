# BRIEFING — AGENT B3r (Round 2 — MOTION & TEMPORAL (Team B))

You are agent B3r in Chantier 141's SECOND independent production inspection round. Round 1 fixed a defect batch, deployed to https://harchsecurity.tech (commit c4aa9d5). This round: (a) verify the fixes in YOUR domain on production, (b) find defects that remain or were introduced. The technical director consolidates. AUDIT ONLY — no source edits, no commits.

## Your assignment
Viewport: desktop 1440x900 (+mobile 390 on 3 richest routes). Routes (all 11): /, /solutions, 4 solutions subpages, /how-it-works, /report, /writing, /guides/ai-penetration-testing, /contact. Re-verify: reveals all reach opacity 1, canvases animate (pixel-diff two captures 3s apart), no layout shift during entrance, sticky clean. Find remaining motion defects.

## Method
cd /home/z/my-project/harch-security — shared harness: python3 qa/chantier141/scripts/h141.py (subcommands: capture --route R --vp V --tag T --sections; geometry --route R --vp V; interact --route R --vp V --tag T; tokens; defect --file F --add JSON). Route inventory: qa/chantier141/registry/routes.json (31 routes). Playwright installed — write your own probes as qa/chantier141/scripts/<id-lower>r2_*.py. Evidence → qa/chantier141/evidence/B3r/.
VLM quota is rate-limited: use SPARINGLY (≤6 calls, 30s+ spacing): z-ai vision -p "PROMPT" -i <img> -o /tmp/<id>.json (then read /tmp/<id>.json). Prefer DOM measurement over VLM.

## Defect recording (only verified-real items)
python3 qa/chantier141/scripts/h141.py defect --file qa/chantier141/registry/defects-B3r.json --add '{"url":"...","section":"...","viewport":"...","repro":"...","evidence":"...","description":"... WITH MEASUREMENTS","severity":"P2","agent":"B3r"}'
Severity: P0 broken / P1 major / P2 noticeable / P3 polish. Known-dismissed patterns (do NOT re-report): below-fold reveal ghosts in static crops (reveal system verified working); designed floating-card overlaps; chip labels inside their own chips; sticky-header-in-crop artifacts.

## Deliverables
- defects in qa/chantier141/registry/defects-B3r.json
- report at qa/chantier141/registry/B3r-REPORT.md: fixes-verified list, new defects by severity, coverage, honest notes.
Final return message: ROUTES_DONE: n/N; FIXES_VERIFIED: x/y; DEFECTS: P0=x P1=x P2=x P3=x; TOP-3 FINDINGS; report path.
Real evidence only. No fabrication. No VLM over-reliance.
