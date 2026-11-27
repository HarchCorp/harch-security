#!/usr/bin/env bash
# Harch Platform — test runner.
# Pushes the schema to a dedicated test database, then runs the suites.
set -euo pipefail
cd "$(dirname "$0")/.."

rm -f db/test.db
DATABASE_URL="file:/home/z/my-project/db/test.db" bunx prisma db push --accept-data-loss --skip-generate >/dev/null
bunx vitest run "$@"
