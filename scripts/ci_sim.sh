#!/usr/bin/env bash
# Stage the HarchCorp/harch-security push bundle and run a clean-room CI simulation
# of .github/workflows/deploy-site.yml's build step (python site/src/harch/build.py).
set -euo pipefail

ROOT=/home/z/my-project
STAGE="$ROOT/download/harch-push"
SRC="$ROOT/scripts/harch"
QA="$ROOT/scripts/out/site"          # the QA'd v2 build (129 files)
SIM="$ROOT/scripts/ci-sim"

rm -rf "$STAGE" "$SIM"
mkdir -p "$STAGE/.github/workflows" "$STAGE/site/src/harch" "$STAGE/docs/design" "$SIM/site/src"

# --- stage generator + workflow ---
cp "$SRC"/*.py "$STAGE/site/src/harch/"
cp "$SRC/deploy-site.yml" "$STAGE/.github/workflows/deploy-site.yml"

# --- clean-room CI simulation: exactly what the Action runs ---
cp -a "$STAGE/site/src/harch" "$SIM/site/src/"
cd "$SIM"
python3 site/src/harch/build.py

OUT="$SIM/site/src/out/site"
echo "--- sim output: $(find "$OUT" -type f | wc -l) files (expect 129)"
if ! diff -r "$OUT" "$QA" >/tmp/ci-sim.diff 2>&1; then
  echo "DIFF FAILED:"; head -40 /tmp/ci-sim.diff; exit 1
fi
echo "CLEAN-ROOM CI SIM: byte-identical to QA'd build ✓"
