#!/bin/bash
# campaign_91a.sh — Chantier 91A : campagne de captures (prototypes + production « avant »).
# Sorties déterministes dans prototypes/chantier-91a/shots/{a,b,c,interactions,prod}/
set -u
cd /home/z/my-project/repos/harch-security/prototypes/chantier-91a
S=/home/z/my-project/repos/harch-security/prototypes/chantier-91a/shots
rm -rf "$S"; mkdir -p "$S/a" "$S/b" "$S/c" "$S/interactions" "$S/prod"
BASE=http://localhost:8765

ab () { agent-browser "$@" >/dev/null 2>&1; }
VER=$(date +%s)
url () { case "$1" in *index) echo "$BASE/$1.html?r=$VER";; *) echo "$BASE/$1/index.html?r=$VER";; esac; }

# ---------- PRODUCTION « avant » (accès public ordinaire) ----------
ab set viewport 1440 1000
for p in "" "platform/" "solutions/" "industries/" "services/" "pqc/" "pqc-scan/" "proof/"; do
  slug=$(echo "$p" | tr -d '/' | sed 's/^$/home/')
  ab open "https://harchsecurity.tech/en/$p"
  ab wait 4500
  ab screenshot "$S/prod/${slug}-d.png"
  echo "prod $slug"
done
ab set viewport 390 844
ab open "https://harchsecurity.tech/en/"
ab wait 4500
ab screenshot "$S/prod/home-m.png"
echo "prod home-m"

# ---------- PROTOTYPES : desktop 1440 ----------
ab set viewport 1440 1000
for p in a/en/index a/en/platform a/en/solutions a/en/industries a/en/services a/fr/index \
         b/en/index b/en/m1 b/en/m2 b/en/m3 b/en/m4 b/en/m5 b/fr/m1 \
         c/en/index c/en/standards c/en/timeline c/en/article c/en/search c/en/glossary c/en/architecture c/fr/standards; do
  slug=$(echo "$p" | tr '/' '_')
  proto=$(echo "$p" | cut -d/ -f1)
  ab open "$(url "$p")"
  ab wait 2400
  ab screenshot "$S/$proto/${slug}-d.png"
  echo "proto $p"
done

# ---------- MOBILE 390 + TABLET 768 ----------
ab set viewport 390 844
for p in a/en/index b/en/index b/en/m1 c/en/index c/en/standards; do
  slug=$(echo "$p" | tr '/' '_')
  proto=$(echo "$p" | cut -d/ -f1)
  ab open "$(url "$p")"
  ab wait 2200
  ab screenshot "$S/$proto/${slug}-m.png"
  echo "mobile $p"
done
ab set viewport 768 1024
for p in a/en/index b/en/index c/en/index; do
  slug=$(echo "$p" | tr '/' '_')
  proto=$(echo "$p" | cut -d/ -f1)
  ab open "$(url "$p")"
  ab wait 2200
  ab screenshot "$S/$proto/${slug}-t.png"
  echo "tablet $p"
done

# ---------- ÉTATS D'INTERACTION ----------
ab set viewport 1440 1000
# nav overlay ouverte × 3 (desktop) + mobile drawer (a)
for p in a/en/index b/en/index c/en/index; do
  slug=$(echo "$p" | tr '/' '_')
  ab open "$(url "$p")"
  ab wait 2000
  ab click "[data-open-nav]"
  ab wait 700
  ab screenshot "$S/interactions/${slug}-nav-open.png"
  echo "nav-open $p"
done
ab set viewport 390 844
ab open "$(url "a/en/index")"; ab wait 2000; ab click "[data-open-nav]"; ab wait 700
ab screenshot "$S/interactions/a_en_index-nav-open-m.png"
echo "nav-open-m a"

# A : accordéon solutions ouvert (2 lignes)
ab set viewport 1440 1000
ab open "$(url "a/en/solutions")"; ab wait 2200
ab eval "document.querySelectorAll('[data-idx-expand]')[0].click()" >/dev/null 2>&1
ab eval "document.querySelectorAll('[data-idx-expand]')[3].click()" >/dev/null 2>&1
ab wait 500
ab screenshot "$S/interactions/a_solutions-expanded.png"
echo "a solutions expanded"

# B : M1 filtré (quantum-exposed) + fiche sélectionnée
ab open "$(url "b/en/m1")"; ab wait 2200
ab eval "document.querySelectorAll('.chip')[0].click(); document.querySelectorAll('.chip')[0].click()" >/dev/null 2>&1
ab wait 300
ab eval "document.querySelectorAll('.chip')[1].click(); document.querySelectorAll('.chip')[1].click()" >/dev/null 2>&1
ab wait 600
ab eval "document.querySelector('#m1table tbody tr:not([hidden])').click()" >/dev/null 2>&1
ab wait 500
ab screenshot "$S/interactions/b_m1-filtered-selected.png"
echo "b m1 filtered+selected"

# B : M2 — recherche d'actif
ab open "$(url "b/en/m2")"; ab wait 2200
ab type "[data-table-search]" "ec-256"
ab wait 800
ab screenshot "$S/interactions/b_m2-searched.png"
echo "b m2 searched"

# C : onglet Build
ab open "$(url "c/en/index")"; ab wait 2000
ab eval "document.querySelectorAll('[role=tab]')[1].click()" >/dev/null 2>&1
ab wait 500
ab screenshot "$S/interactions/c_learn-build-tab.png"
echo "c build tab"

# C : recherche « lattice » + « 2030 »
ab open "$(url "c/en/search")"; ab wait 1800
ab type "[data-search-input]" "lattice"
ab wait 800
ab screenshot "$S/interactions/c_search-lattice.png"
ab eval "var i=document.querySelector('[data-search-input]'); i.value='2030'; i.dispatchEvent(new Event('input',{bubbles:true}))" >/dev/null 2>&1
ab wait 600
ab screenshot "$S/interactions/c_search-2030.png"
echo "c search states"

# C : glossaire filtré
ab open "$(url "c/en/glossary")"; ab wait 1800
ab type "[data-search-input]" "lattice"
ab wait 600
ab screenshot "$S/interactions/c_glossary-filtered.png"
echo "c glossary filtered"

# C : article scrollé (TOC active + rail)
ab open "$(url "c/en/article")"; ab wait 2000
ab eval "document.getElementById('sec3').scrollIntoView()" >/dev/null 2>&1
ab wait 900
ab screenshot "$S/interactions/c_article-toc-active.png"
echo "c article toc active"

# ---------- PLEINES PAGES ----------
for p in a/en/index b/en/index c/en/index a/en/platform c/en/standards; do
  slug=$(echo "$p" | tr '/' '_')
  proto=$(echo "$p" | cut -d/ -f1)
  ab open "$(url "$p")"
  ab wait 2400
  ab screenshot --full "$S/$proto/${slug}-full.png"
  echo "full $p"
done
echo "CAMPAIGN DONE"
