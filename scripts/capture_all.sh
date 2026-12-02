#!/usr/bin/env bash
# Capture les pages clés du site local (desktop + mobile) pour analyse VLM.
set -u
BASE="http://127.0.0.1:8088"
OUT="/home/z/my-project/shots"
PAGES=(
  "en-home:/en/"
  "en-products:/en/products"
  "en-products-network:/en/products/network-security"
  "en-product-ngfw:/en/products/ngfw"
  "en-solutions:/en/solutions"
  "en-solution-zt:/en/solutions/zero-trust-transformation"
  "en-services:/en/services"
  "en-service-ir:/en/services/incident-response"
  "en-industries:/en/industries"
  "en-industry-fin:/en/industries/financial-services"
  "en-resources:/en/resources"
  "en-glossary:/en/resources/glossary"
  "en-term-zero-trust:/en/resources/glossary/zero-trust"
  "en-partners:/en/partners"
  "en-pricing:/en/pricing"
  "en-support:/en/support"
  "en-compliance:/en/compliance"
  "en-blog:/en/blog"
  "en-post-zt:/en/blog/zero-trust-five-phases"
  "en-about:/en/about"
  "en-contact:/en/contact"
  "en-get-started:/en/get-started"
  "fr-home:/fr/"
  "fr-products:/fr/products"
  "fr-product-ngfw:/fr/products/ngfw"
  "fr-solution-zt:/fr/solutions/zero-trust-transformation"
  "fr-service-ir:/fr/services/incident-response"
  "fr-glossary:/fr/resources/glossary"
  "fr-pricing:/fr/pricing"
  "fr-blog:/fr/blog"
  "fr-contact:/fr/contact"
)
capture() { # $1 viewport_w $2 viewport_h $3 suffix
  agent-browser set viewport "$1" "$2" >/dev/null 2>&1
  for entry in "${PAGES[@]}"; do
    name="${entry%%:*}"; path="${entry#*:}"
    agent-browser open "$BASE$path" >/dev/null 2>&1
    agent-browser wait --load networkidle >/dev/null 2>&1
    agent-browser screenshot "$OUT/$name-$3.png" >/dev/null 2>&1
    echo "  $name-$3"
  done
}
echo "== DESKTOP 1440x900 =="
capture 1440 900 d
echo "== MOBILE 375x667 =="
capture 375 667 m
echo "DONE: $(ls $OUT | wc -l) fichiers"
