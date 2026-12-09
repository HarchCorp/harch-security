#!/bin/bash
# palantir_campaign.sh — Chantier 90, WALL 3 : campagne de captures.
# Usage: palantir_campaign.sh <liste slug|url> <dest_dir> "<W> <H>" <suffix> <facts_on 1|0> [wait_ms]
R=/home/z/my-project/repos/harch-security/research/palantir
LIST="$1"; DEST="$2"; VIEWPORT="$3"; SUFFIX="$4"; FACTS_ON="$5"; WAITMS="${6:-3500}"; FULL="${7:-}"
FACTS=$R/manifests/dom_facts.jsonl
mkdir -p "$DEST" "$R/manifests"

JS='JSON.stringify({u:location.href,t:document.title,h1:document.querySelectorAll("h1").length,h2:document.querySelectorAll("h2").length,h3:document.querySelectorAll("h3").length,p:document.querySelectorAll("p").length,img:document.querySelectorAll("img").length,video:document.querySelectorAll("video").length,svg:document.querySelectorAll("svg").length,section:document.querySelectorAll("section").length,form:document.querySelectorAll("form").length,button:document.querySelectorAll("button").length,a:document.querySelectorAll("a").length,table:document.querySelectorAll("table").length,bg:getComputedStyle(document.body).backgroundColor,fg:getComputedStyle(document.body).color,font:getComputedStyle(document.body).fontFamily.split(",")[0],docH:document.body.scrollHeight,docW:document.body.scrollWidth})'

agent-browser set viewport $VIEWPORT >/dev/null 2>&1
n=0; ok=0
while IFS='|' read -r slug url; do
  [ -z "$slug" ] && continue
  n=$((n+1))
  agent-browser open "$url" >/dev/null 2>&1
  agent-browser wait $WAITMS >/dev/null 2>&1
  if agent-browser screenshot $FULL "$DEST/$slug$SUFFIX.png" >/dev/null 2>&1; then ok=$((ok+1)); fi
  if [ "$FACTS_ON" = "1" ]; then
    F=$(agent-browser eval "$JS" 2>/dev/null)
    [ -n "$F" ] && echo "$F" >> "$FACTS"
  fi
  echo "$n/$ok $slug"
  sleep 1
done < "$LIST"
echo "CAMPAIGN DONE: $n pages, $ok screenshots"
