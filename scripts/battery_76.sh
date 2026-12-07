#!/usr/bin/env bash
# Chantier 76 — batterie QA complète sur le build modifié (protocole 75).
# Démarre le serveur statique, exécute chaque mur, imprime les totaux.
set -u
cd "$(dirname "$0")/.."
PORT=8088
python3 scripts/serve_dist.py $PORT > /tmp/battery_serve.log 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
sleep 2
if ! curl -s -o /dev/null http://127.0.0.1:$PORT/en/; then
  echo "SERVEUR $PORT MORT — abandon"; exit 1
fi
echo "== 1. test_build.sh (rebuild + intégrité) =="
bash scripts/test_build.sh 2>&1 | tail -8
echo; echo "== 2. e2e_critical_paths.py =="
python3 scripts/e2e_critical_paths.py 2>&1 | tail -6
echo; echo "== 3. test_kb_sync.py (drift wall) =="
python3 scripts/test_kb_sync.py 2>&1 | tail -6
echo; echo "== 4. test_theme_hybrid_60.py (anti-hybride) =="
python3 scripts/test_theme_hybrid_60.py 2>&1 | tail -6
echo; echo "== 5. test_contrast_matrix_59.py =="
python3 scripts/test_contrast_matrix_59.py 2>&1 | tail -6
echo; echo "== 6. audit_dist.py =="
python3 scripts/audit_dist.py 2>&1 | tail -6
echo; echo "== 7. test_api_scan.py (classifier + handler) =="
python3 scripts/test_api_scan.py 2>&1 | tail -8
echo; echo "BATTERIE TERMINÉE"
