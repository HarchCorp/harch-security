#!/usr/bin/env bash
# =============================================================================
# Harch Security v2 — autonomous push + live verification
# Repo:   HarchCorp/harch-security (private), branch main
# Input:  GH_TOKEN — a GitHub PAT with repo scope, passed as an ENVIRONMENT
#         variable. It is never printed, never written to argv, never stored.
# Usage:  GH_TOKEN=<pat> bash /home/z/my-project/scripts/push_harch.sh
#
# Pushes (exact order, mirrors the locally verified clean-room CI simulation):
#   A. docs/design/07-market-parity-architecture.md        (documentation)
#   B. site/src/harch/*.py                                  (generator, 7 files)
#   C. .github/workflows/deploy-site.yml                    (triggers CI publish)
# Then waits for the GitHub Action to publish the site and for Vercel to
# deploy, and verifies the live URLs on harchsecurity.tech.
# =============================================================================
set -euo pipefail

: "${GH_TOKEN:?Set GH_TOKEN to a GitHub PAT with repo scope. It is never printed or stored.}"
REPO=HarchCorp/harch-security
SITE=https://harchsecurity.tech
STAGE=/home/z/my-project/download/harch-push
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

log() { printf '\n[%s] %s\n' "$(date +%H:%M:%S)" "$*"; }

# --- git credential via GIT_ASKPASS only: token stays out of argv and .git/config
printf '#!/usr/bin/env bash\ncase "$1" in *sername*) echo "x-access-token";; *) printf "%%s" "$GH_TOKEN";; esac\n' \
  > "$WORK/askpass.sh"
chmod +x "$WORK/askpass.sh"
export GIT_ASKPASS="$WORK/askpass.sh" GIT_TERMINAL_PROMPT=0

log "1/7 Cloning $REPO (read-only pre-flight)"
git clone --quiet --depth 1 "https://github.com/$REPO.git" "$WORK/repo"
cd "$WORK/repo"

log "2/7 Pre-flight: remote root contents"
ls -A . | sed 's/^/    /'
for f in package.json next.config.js next.config.ts src app; do
  [ -e "$f" ] && { echo "ABORT: root contains $f (expected the v1 static site, not an app). Nothing pushed."; exit 1; }
done
[ -f index.html ] || { echo "ABORT: no index.html at root — unexpected repo state. Nothing pushed."; exit 1; }
echo "    pre-flight OK (v1 static site detected)"

log "3/7 Staging commits"
git config user.name  "Vitalcheffe"
git config user.email "amineharchelkorane5@gmail.com"

stage_one() { # $1=repo path  $2=local source  $3=commit message
  local dest="$1" src="$2" msg="$3"
  if [ -e "$dest" ] && ! diff -q "$src" "$dest" >/dev/null 2>&1; then
    echo "ABORT: $dest already exists with DIFFERENT content. Nothing pushed."; exit 1
  fi
  mkdir -p "$(dirname "$dest")"; cp "$src" "$dest"; git add "$dest"
  if git diff --cached --quiet; then echo "    skip (identical): $dest"; return 0; fi
  git commit --quiet -m "$msg" && echo "    committed: $dest"
}

stage_one "docs/design/07-market-parity-architecture.md" \
  "$STAGE/docs/design/07-market-parity-architecture.md" \
  "docs(design): market-parity architecture v2 — three-leader taxonomy (PANW/CrowdStrike/Cloudflare), URL system, EN/FR dictionary"

mkdir -p site/src/harch
for f in app_js.py build.py content_core.py content_resources.py content_solutions.py i18n.py style.py; do
  stage_one "site/src/harch/$f" "$STAGE/site/src/harch/$f" \
    "feat(site): v2 market-parity static site generator — 120 routes (60 EN + 60 FR), mega-menu, search, sitemap+hreflang"
done

stage_one ".github/workflows/deploy-site.yml" \
  "$STAGE/.github/workflows/deploy-site.yml" \
  "ci(site): build & publish workflow — builds site/src/harch on push, publishes generated tree to repo root"

log "4/7 Pushing to main"
git push --quiet origin main
echo "    remote head: $(git ls-remote origin refs/heads/main | cut -c1-12)"
git log --oneline origin/main -3 | sed 's/^/    /'

log "5/7 Waiting for the GitHub Action to build & publish (CI ~2-4 min)"
API="https://api.github.com/repos/$REPO/actions/runs?per_page=1"
sleep 20
for i in $(seq 1 40); do
  RUN=$(curl -sS -K - "$API" <<CFG
header = "Authorization: Bearer $GH_TOKEN"
header = "Accept: application/vnd.github+json"
CFG
)
  STATUS=$(printf '%s' "$RUN" | grep -o '"status": *"[^"]*"' | head -1 | sed 's/.*: *"//;s/"//')
  CONCL=$(printf '%s' "$RUN" | grep -o '"conclusion": *"[^"]*"' | head -1 | sed 's/.*: *"//;s/"//')
  LOC=$(curl -s "$SITE/sitemap.xml" | grep -c "<loc>" || true)
  printf '    attempt %02d: workflow=%s/%s  live <loc>=%s\n' "$i" "${STATUS:-?}" "${CONCL:-}" "${LOC:-0}"
  [ "${LOC:-0}" -ge 100 ] && { echo "    CI published: sitemap now has $LOC URLs (v2 live on Vercel)"; break; }
  if [ "${CONCL:-}" = "failure" ]; then
    echo "    WORKFLOW FAILED — inspect the run: https://github.com/$REPO/actions"
    exit 1
  fi
  sleep 20
done

log "6/7 Live verification on $SITE"
fail=0
check() { # $1=path  $2=expected code
  code=$(curl -s -o /dev/null -w "%{http_code}" -m 20 "$SITE$1") || code=000
  [ "$code" = "$2" ] && echo "    OK   $1 -> $code" || { echo "    FAIL $1 -> $code (want $2)"; fail=1; }
}
check / 302
check /en/ 200
check /fr/ 200
check /en/platform 200
check /en/products 200
check /en/products/security-operations/xdr 200
check /fr/products/security-operations/xdr 200
check /en/solutions/industries/healthcare 200
check /fr/solutions/industries/healthcare 200
check /en/services/incident-response 200
check /fr/learning/what-is-zero-trust 200
check /en/company/about 200
check /fr/partners 200
check /no-such-page 404
sm=$(curl -s "$SITE/sitemap.xml" | grep -c "<loc>" || true)
[ "$sm" -ge 100 ] && echo "    OK   sitemap.xml: $sm URLs (v2)" || { echo "    FAIL sitemap.xml: $sm URLs"; fail=1; }

log "7/7 Result"
if [ "$fail" = 0 ]; then
  echo "    ALL GREEN — v2 market-parity site is live on $SITE (EN+FR, 120 routes)."
  echo "    Recommended after first successful run: rotate the PAT you used."
else
  echo "    Some live checks failed — the CI publish or the Vercel deploy may still be in flight."
  echo "    Re-run the verification block in a few minutes before investigating."
  exit 1
fi
