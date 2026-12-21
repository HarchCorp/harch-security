#!/usr/bin/env bash
# test_build.sh — Chantier 24 (Axe 4) : test de build et d'intégrité du dépôt.
#
# 1. Build from scratch dans un dist neuf (python build_v4.py)
# 2. Vérifie l'intégrité : toutes les locales en parité, sitemap complet,
#    zéro lien interne cassé vers des pages attendues, assets présents.
# 3. Sert dist/ sur un port éphémère et vérifie 10 URLs critiques.
#
# Usage : bash scripts/test_build.sh   (exit 1 si échec)
set -u
cd "$(dirname "$0")/.."

PORT=8123
FAIL=0

echo "=== 1/3 build from scratch ==="
rm -rf dist
if ! python3 site/src/harch/build_v4.py > /tmp/build_test.log 2>&1; then
  echo "BUILD FAILED"; tail -20 /tmp/build_test.log; exit 1
fi
echo "build OK ($(find dist -name '*.html' | wc -l) pages html)"

echo "=== 2/3 intégrité statique ==="
# parité EN/FR page à page
EN=$(cd dist/en && find . -name "*.html" | sed 's|^\./||' | sort)
FR=$(cd dist/fr && find . -name "*.html" | sed 's|^\./||' | sort)
if [ "$EN" != "$FR" ]; then
  echo "PARITÉ EN/FR ROMPUE :"; diff <(echo "$EN") <(echo "$FR") | head -10; FAIL=1
else
  echo "parité EN/FR : $(echo "$EN" | wc -l) fichiers identiques des deux côtés"
fi
# sitemap : chaque page EN construite y figure — SAUF les pages noindex
# délibérées (chantier 58 : style guide, référence interne)
MISSING=0
while IFS= read -r f; do
  # Pages noindex délibérées, hors sitemap par design :
  #   - design-system.html (chantier 58 : référence interne)
  #   - account.html + account/estate.html (chantier 118 : écrans
  #     d'application du Compte Recensement — meta robots noindex,follow,
  #     aucune valeur de contenu public à indexer)
  case "$f" in design-system.html|account.html|account/estate.html) continue;; esac
  p="/en/${f%.html}"; p="${p%/index}"; [ -z "$p" ] && p="/en"
  grep -q "<loc>https://harchsecurity.tech${p}</loc>\|<loc>https://harchsecurity.tech${p}/</loc>" dist/sitemap.xml || { echo "absente du sitemap : $p"; MISSING=1; }
done <<< "$EN"
[ "$MISSING" = "0" ] && echo "sitemap : toutes les pages EN présentes" || FAIL=1
# Chantier 45 : unicité des <loc> — la classe du bug e63e5f2 (URLs dupliquées)
# ne doit plus pouvoir repasser la porte.
SM_TOTAL=$(grep -o "<loc>[^<]*</loc>" dist/sitemap.xml | wc -l)
SM_DUP=$(grep -o "<loc>[^<]*</loc>" dist/sitemap.xml | sort | uniq -d | wc -l)
if [ "$SM_DUP" != "0" ]; then
  echo "sitemap : $SM_DUP URLs dupliquées"; grep -o "<loc>[^<]*</loc>" dist/sitemap.xml | sort | uniq -d | head -5; FAIL=1
else
  echo "sitemap : $SM_TOTAL URLs, 0 doublon"
fi
# assets critiques (+ système d'icônes chantier 57)
for a in assets/css/main.css assets/js/main.js assets/og-default.png favicon.svg robots.txt \
         favicon-16.png favicon-32.png apple-touch-icon.png \
         assets/icon-192.png assets/icon-512.png \
         assets/mark-dark.svg assets/mark-light.svg assets/mark-mono.svg \
         assets/lockup-dark.svg assets/lockup-light.svg \
         assets/apple-touch-icon-180-white.png; do
  [ -f "dist/$a" ] || { echo "ASSET MANQUANT : $a"; FAIL=1; }
done
grep -q 'rel="apple-touch-icon"' dist/en/index.html || { echo "HEAD : apple-touch-icon absent"; FAIL=1; }
[ -f dist/en/method.html ] || { echo "PAGE MANQUANTE : /en/method"; FAIL=1; }
# Chantier 58 : style guide — présent, noindex, hors sitemap
for sgloc in en fr; do
  [ -f "dist/$sgloc/design-system.html" ] || { echo "PAGE MANQUANTE : /$sgloc/design-system"; FAIL=1; }
  grep -q 'noindex, nofollow' "dist/$sgloc/design-system.html" || { echo "STYLE GUIDE $sgloc : noindex absent"; FAIL=1; }
  grep -q 'sg-theme-toggle' "dist/$sgloc/design-system.html" || { echo "STYLE GUIDE $sgloc : toggle absent"; FAIL=1; }
done
grep -q "design-system" dist/sitemap.xml && { echo "SITEMAP : design-system ne doit pas y figurer"; FAIL=1; }
# Chantier 58 : tokens sémantiques présents dans le CSS compilé
for tok in --surface-0 --ink-1 --line-1 --danger --fs-5xl --sp-10 --r-full --elev-3 --dur-normal --focus-ring; do
  grep -q -- "$tok:" dist/assets/css/main.css || { echo "TOKEN MANQUANT : $tok"; FAIL=1; }
done
# chantier 100 (restart) : le défaut est PAPIER, le mode sombre est
# l'option — le bloc de thème attendu est [data-theme="dark"].
grep -q '\[data-theme="dark"\]' dist/assets/css/main.css || { echo "THEME DARK : bloc absent"; FAIL=1; }
[ "$FAIL" = "0" ] && echo "assets, pages critiques et design system OK"

echo "=== 3/3 URLs servies ==="
python3 scripts/serve_dev.py $PORT > /tmp/serve_test.log 2>&1 &
SRV=$!
# attendre que le port réponde (démarrage parfois > 1 s sous charge)
for i in $(seq 1 20); do
  curl -s -o /dev/null "http://127.0.0.1:$PORT/robots.txt" && break
  sleep 0.5
done
for u in /en/ /fr/ /en/method /fr/method /en/contact /en/services/mdr \
         /en/blog/morocco-09-08-personal-data-security \
         /fr/blog/morocco-outsourcing-article-12-controls \
         /assets/og-default.png /sitemap.xml /robots.txt \
         /en/design-system /fr/design-system \
         /en/pqc-index /fr/pqc-index /en/tls/google.com /fr/tls/lemonde.fr \
         /en/account /fr/account /en/account/estate /llms.txt \
         /en/pqc-index/banking /fr/pqc-index/banking /en/pqc-index/telecom \
         /en/pqc-index/media /fr/pqc-index/retail \
         /cbom/lemonde.fr.json /cbom/google.com.json; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "http://127.0.0.1:$PORT$u")
  if [ "$code" != "200" ]; then echo "URL $u -> $code"; FAIL=1; fi
done
kill $SRV 2>/dev/null
[ "$FAIL" = "0" ] && echo "29/29 URLs OK" || echo "des URLs échouent"

if [ "$FAIL" = "1" ]; then echo "=== TEST BUILD : ÉCHEC ==="; exit 1; fi
echo "=== TEST BUILD : OK ==="
