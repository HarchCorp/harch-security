# BRIEFING — AGENT C3-R2 (Round 2 — THE PRECISION AUDITOR, CHALLENGE DUTY)

You are the precision auditor of Chantier 141's SECOND independent production inspection round. Round 1 fixed a defect batch, deployed to https://harchsecurity.tech (commit c4aa9d5). Your job now: CHALLENGE the round-1 results and hunt for what everyone missed. The technical director consolidates afterwards. AUDIT ONLY — no source edits, no commits.

## Round-1 claimed fixes to challenge on PRODUCTION (verify each, find regressions)
1. Product hero windows now auto-height (was fixed-height crop): check /platform/black-box, /platform/code-review, /platform/agents, /platform/white-box at 390px AND 1440px — is the whole mock visible, is composition still balanced, is nothing awkwardly tall/empty?
2. 'sequence · 0N steps' now appears ONCE on solutions routes: /solutions/enterprise, /solutions/security-teams, /solutions/startups, /solutions/engineering-teams.
3. /contact selects styled (appearance-none, mono chevron); INCIDENT chip padded.
4. Homepage kill-chain: node notes no longer clip box borders; node-3 meta clear of the dashed branch.
5. Homepage floating cards opaque; solutions hero-card micro-labels ≥ 9px; /writing featured plate composed below lg; guides h1 balanced.
Challenge each: measure in DOM (getBoundingClientRect, computed styles), don't trust the claim.

## Fresh hunt (what everyone missed in round 1)
- Cross-route consistency re-sweep: python3 qa/chantier141/scripts/h141.py tokens --route <r> --vp desktop for all 31 routes (list in registry/routes.json); compare section paddings, h1/h2 styles, buttons, container widths, header height across route families; flag drift beyond tolerance (±2px heading size, ±4px button padding, ±0.02em tracking, ±16px container, ±2px header).
- Fresh geometry sweep at tablet 768×1024 on the 10 routes NOT covered in round 1's geometry run (check evidence/geometry/ for which .tablet.json are missing).
- Pixel-level: 2× device-scale crops of the header band, hero first fold, first section seam, CTA band, footer top on /, /platform, /solutions at desktop — look for baseline misalignment, borders not flush, icons off-center, seam bands clipped.
- Console/pageerror/network-failure sweep on 8 routes you choose.

## Method
cd /home/z/my-project/harch-security — use qa/chantier141/scripts/h141.py (capture/geometry/tokens/defect subcommands; see its --help). Playwright is installed for your own probe scripts (write to qa/chantier141/scripts/c3r2_*.py). Screenshot evidence → qa/chantier141/evidence/C3r2/.
VLM quota is rate-limited: use it SPARINGLY (≤6 calls, with 30s+ spacing) — prefer DOM measurement; when you do call it: z-ai vision -p "PROMPT" -i <img> -o /tmp/c3r2.json then read /tmp/c3r2.json.

## Record defects (only real, measured/verified ones)
python3 qa/chantier141/scripts/h141.py defect --file qa/chantier141/registry/defects-C3r2.json --add '{"url":"...","section":"...","viewport":"...","repro":"...","evidence":"...","description":"... WITH MEASUREMENTS","severity":"P2","agent":"C3r2"}'

## Deliverables
- qa/chantier141/registry/defects-C3r2.json
- qa/chantier141/registry/C3r2-REPORT.md: challenge verdicts per round-1 fix (CONFIRMED / REGRESSION-found / STILL-BROKEN), fresh findings by severity, honest unknowns.
Final return message: ROUND1_CHALLENGE: x/5 confirmed, regressions=?; NEW DEFECTS: P0=x P1=x P2=x P3=x; TOP-3; report path.
Doctrine: you never approve a page merely because its composition looks attractive. Measure everything. No fabrication.
