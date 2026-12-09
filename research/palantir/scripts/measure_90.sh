#!/bin/bash
# measure_90.sh — Chantier 90 : mesures CSS calculées multi-pages (tokens réels).
R=/home/z/my-project/repos/harch-security/research/palantir
OUT=$R/analysis/measured_tokens.jsonl
> "$OUT"
PAGES="home|https://www.palantir.com/ platforms-hub|https://www.palantir.com/platforms/ aip|https://www.palantir.com/platforms/aip/ foundry|https://www.palantir.com/platforms/foundry/ apollo|https://www.palantir.com/platforms/apollo/ offerings-hub|https://www.palantir.com/offerings/ offerings-defense|https://www.palantir.com/offerings/defense/ impact-hub|https://www.palantir.com/impact/ impact-airbus|https://www.palantir.com/impact/airbus/ about|https://www.palantir.com/about/ contact|https://www.palantir.com/contact/ docs|https://www.palantir.com/docs/ letter|https://www.palantir.com/q3-2026-letter/ blog|https://www.palantir.com/blog/ newsroom|https://www.palantir.com/newsroom/ careers|https://www.palantir.com/careers/"

JS='JSON.stringify({u:location.pathname,typo:(()=>{const pick=(sel)=>[...document.querySelectorAll(sel)].slice(0,3).map(e=>{const c=getComputedStyle(e);return{tag:e.tagName,txt:(e.textContent||"").trim().slice(0,40),size:c.fontSize,weight:c.fontWeight,family:c.fontFamily.split(",")[0],ls:c.letterSpacing,lh:c.lineHeight,tt:c.textTransform,color:c.color}});return{h1:pick("h1"),h2:pick("h2"),h3:pick("h3"),p:pick("p"),a:pick("a"),btn:pick("button")}})(),body:{bg:getComputedStyle(document.body).backgroundColor,fg:getComputedStyle(document.body).color,font:getComputedStyle(document.body).fontFamily},header:(()=>{const h=document.querySelector("header")||document.querySelector("nav");if(!h)return null;const c=getComputedStyle(h);return{h:h.offsetHeight,pos:c.position,bg:c.backgroundColor,border:c.borderBottom}})(),docH:document.body.scrollHeight,docW:document.body.scrollWidth})'

agent-browser set viewport 1440 1000 >/dev/null 2>&1
for pair in $PAGES; do
  slug="${pair%%|*}"; url="${pair#*|}"
  agent-browser open "$url" >/dev/null 2>&1
  agent-browser wait 3000 >/dev/null 2>&1
  F=$(agent-browser eval "$JS" 2>/dev/null)
  [ -n "$F" ] && echo "$F" >> "$OUT" && echo "measured: $slug"
  sleep 1
done
wc -l "$OUT"
