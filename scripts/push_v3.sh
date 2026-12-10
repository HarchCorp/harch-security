#!/usr/bin/env bash
# =============================================================================
# Harch Security v3 — push the full multi-page build to HarchCorp/harch-security
# Repo:   HarchCorp/harch-security (private), branch main
# Input:  GH_TOKEN — env var only. Never printed, never in argv, never stored.
# Batches: 1) static site (216 pages EN/FR)  2) docs  3) in-repo generator
# Pre-req: /tmp/harch-clone (clean clone verified by the preflight step).
# =============================================================================
set -euo pipefail
: "${GH_TOKEN:?Set GH_TOKEN.}"
REPO=HarchCorp/harch-security
SRC=/home/z/my-project/site
GEN=/home/z/my-project/scripts
WORK=/tmp/harch-clone

log() { printf '\n[%s] %s\n' "$(date +%H:%M:%S)" "$*"; }

[ -d "$WORK/.git" ] || { echo "ABORT: $WORK missing — run the preflight clone first."; exit 1; }

mkdir -p /tmp/harch-auth
printf '#!/usr/bin/env bash\ncase "$1" in *sername*) echo "x-access-token";; *) printf "%%s" "$GH_TOKEN";; esac\n' > /tmp/harch-auth/askpass.sh
chmod +x /tmp/harch-auth/askpass.sh
export GIT_ASKPASS=/tmp/harch-auth/askpass.sh GIT_TERMINAL_PROMPT=0

cd "$WORK"
log "0/4 Syncing with origin/main"
git fetch -q origin main
git reset -q --hard origin/main
git clean -qfd
git config user.name  "Vitalcheffe"
git config user.email "amineharchelkorane5@gmail.com"

log "1/4 Batch 1 — static site (216 pages EN/FR)"
rm -rf en fr assets
cp -r "$SRC/en" en
cp -r "$SRC/fr" fr
cp -r "$SRC/assets" assets
for f in index.html 404.html robots.txt sitemap.xml vercel.json README.md favicon.svg; do
  [ -f "$SRC/$f" ] && cp "$SRC/$f" "$f"
done
echo "  staged: $(find en fr -name '*.html' | wc -l) html files in en/ + fr/"

# Pre-push gate: full internal link check inside the staged tree
python3 - <<'PY'
import os, re, sys
files = set()
for root, dirs, fs in os.walk('.'):
    if root.startswith('./.git'): continue
    for f in fs: files.add(os.path.normpath(os.path.join(root, f)).lstrip('./'))
def ok(href):
    if href.startswith('/assets/'): return href.lstrip('/') in files
    m = re.match(r'^/(en|fr)(/.*)?$', href)
    if not m: return True
    loc, rest = m.group(1), (m.group(2) or '/').rstrip('/')
    if rest == '': return os.path.normpath('%s/index.html' % loc) in files
    return os.path.normpath('%s%s.html' % (loc, rest)) in files
bad = total = 0
for path in sorted(files):
    if not path.endswith('.html'): continue
    s = open(path, encoding='utf-8').read()
    for h in re.findall(r'href="(/[^\"]*)"', s):
        total += 1
        if not ok(h): bad += 1; print('BROKEN:', path, '->', h)
print('  link gate: %d links checked, %d broken' % (total, bad))
sys.exit(1 if bad else 0)
PY

git add -A en fr assets index.html 404.html robots.txt sitemap.xml vercel.json README.md favicon.svg
git commit -q -m "site(v3): full market-parity build — 216 pages EN/FR (products 7 groups / 31 capabilities, solutions 8, industries 9, services 9, glossary 26, partners 3, company, legal, get-started); IA merged from PANW/CrowdStrike/Cloudflare research; cleanUrls, 216-URL sitemap, hreflang EN/FR/x-default, JSON-LD; 34k internal links verified"
echo "  committed: batch 1 (static site)"

log "2/4 Batch 2 — docs (architecture, IA research, EN/FR dictionary, founder register)"
mkdir -p docs
cp "$SRC"/docs/*.md docs/
git add -A docs
git commit -q -m "docs(v3): three-leader IA research (PANW/CrowdStrike/Cloudflare), site architecture, EN/FR parity dictionary (160 entries generated from data modules), founder register updated with v3 site workstream"
echo "  committed: batch 2 (docs)"

log "3/4 Batch 3 — in-repo generator + .vercelignore"
mkdir -p site/src/harch
for f in build_site.py build_dictionary.py template.py site_data_core.py site_data_products1.py site_data_products2.py site_data_solutions.py site_data_services.py site_data_glossary.py site_data_misc.py; do
  cp "$GEN/$f" site/src/harch/$f
done
cp -r "$GEN/assets" site/src/harch/assets
printf 'site\n' > .vercelignore
git add -A site .vercelignore
git commit -q -m "feat(site): v3 generator pipeline in-repo (site/src/harch) — data modules, template, builder, dictionary generator; auto-detects repo root (HARCH_OUT override); generator excluded from deployment via .vercelignore"
echo "  committed: batch 3 (generator)"

log "4/4 Pushing to main"
git push -q origin main
echo "  remote head: $(git ls-remote origin refs/heads/main | cut -c1-12)"
git log --oneline origin/main -4 | sed 's/^/    /'
echo "  files on main: $(git ls-tree -r origin/main --name-only | wc -l)"
