#!/bin/bash
# C2 batch geometry sweep — desktop 1440x900. Usage: bash c2_batch.sh <start_idx> <end_idx>
cd /home/z/my-project/harch-security
ROUTES=(/ /about /contact /guides /guides/ai-penetration-testing /guides/choosing-an-ai-pentest-vendor /guides/cloud-attack-paths /guides/continuous-pentesting /how-it-works /legal/privacy /legal/responsible-disclosure /legal/terms /platform /platform/agents /platform/black-box /platform/cloud /platform/code-review /platform/white-box /report /security /solutions /solutions/engineering-teams /solutions/enterprise /solutions/security-teams /solutions/startups /status /writing /writing/anatomy-of-an-idor /writing/dependency-confusion /writing/ssrf-the-door-to-your-cloud /writing/the-offensive-turn)
S=${1:-0}
E=${2:-30}
for ((i=S; i<=E; i++)); do
  R="${ROUTES[$i]}"
  SLUG=$(echo "$R" | sed 's|^/||; s|^$|home|; s|/|-|g')
  OUT="qa/chantier141/evidence/geometry/${SLUG}.desktop.json"
  if [ -f "$OUT" ] && [ "$1" != "--force" ]; then
    echo "[skip] $R (exists)"
    continue
  fi
  echo "[run ] $R"
  timeout 180 python3 qa/chantier141/scripts/h141.py geometry --route "$R" --vp desktop > /tmp/c2_geo_${SLUG}.log 2>&1
  EXIT=$?
  if [ $EXIT -ne 0 ]; then
    echo "  !! exit=$EXIT for $R"
  fi
  # compact summary
  python3 -c "
import json
try:
    d = json.load(open('$OUT'))
    kinds = {}
    for iss in d['issues']:
        kinds[iss['kind']] = kinds.get(iss['kind'], 0) + 1
    print('  ->', d['status'], len(d['issues']), 'issues:', kinds)
except Exception as e:
    print('  -> parse error', e)
"
done
echo "BATCH DONE ($S..$E)"