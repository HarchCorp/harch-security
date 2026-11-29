#!/bin/bash
# Audit des liens casse's sur harchsecurity.tech (production)
base="https://harchsecurity.tech"
pages="en/ fr/ en/about fr/about en/products fr/products en/products/ngfw en/products/network-security en/solutions/zero-trust-transformation en/services/mdr fr/products/ngfw en/resources/glossary/zero-trust en/partners en/get-started en/industries/financial-services fr/solutions/zero-trust-transformation"
echo "== sitemap total URLs =="
curl -s --max-time 20 "$base/sitemap.xml" | grep -oE '<loc>[^<]+' | sed 's/<loc>//' | wc -l
echo "== page audit =="
for p in $pages; do
  html=$(curl -s --max-time 15 "$base/$p")
  code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "$base/$p")
  a=$(echo "$html" | grep -c 'href="/en/products/ai-spm"' || true)
  b=$(echo "$html" | grep -cE 'href="/(en|fr)(products|solutions|industries|services|partners|resources|about|careers|newsroom|contact|get-started)' || true)
  echo "$p code=$code aispmlinks=$a noslashlinks=$b bytes=$(echo "$html" | wc -c)"
done
echo "== 404 check =="
curl -s -o /dev/null -w '%{http_code}\n' --max-time 15 "$base/this-page-does-not-exist"
