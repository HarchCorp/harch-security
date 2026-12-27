#!/usr/bin/env python3
"""Chantier 169 — verify the structured data on the local production build:
every page must emit valid JSON-LD with the expected @types."""
import json, subprocess

BASE = "http://localhost:3000"
EXPECT = {
    "/": ["Organization", "WebSite"],
    "/platform": ["Organization", "WebSite", "FAQPage", "SoftwareApplication"],
    "/platform/black-box": ["Organization", "WebSite", "BreadcrumbList"],
    "/platform/cloud": ["Organization", "WebSite", "BreadcrumbList"],
    "/solutions/enterprise": ["Organization", "WebSite", "BreadcrumbList"],
    "/how-it-works": ["Organization", "WebSite", "FAQPage"],
    "/writing/dependency-confusion": ["Organization", "WebSite", "Article", "FAQPage", "BreadcrumbList"],
    "/guides/continuous-pentesting": ["Organization", "WebSite", "Article", "FAQPage", "BreadcrumbList"],
    "/writing/the-offensive-turn": ["Organization", "WebSite", "Article", "BreadcrumbList"],  # no faq → no FAQPage
}

ok = True
for path, types in EXPECT.items():
    html = subprocess.run(
        ["curl", "-s", BASE + path], capture_output=True, text=True
    ).stdout
    # extract every application/ld+json block
    blocks = []
    i = 0
    while True:
        s = html.find('type="application/ld+json"', i)
        if s == -1:
            break
        start = html.find(">", s) + 1
        end = html.find("</script>", start)
        raw = html[start:end]
        try:
            blocks.append(json.loads(raw))
        except json.JSONDecodeError as e:
            print(f"FAIL {path}: invalid JSON-LD ({e})")
            ok = False
        i = end
    got = sorted({b.get("@type", "?") for b in blocks})
    missing = [t for t in types if t not in got]
    status = "OK" if not missing else f"MISSING {missing}"
    if missing:
        ok = False
    # duplicate check — a page must never carry two of the same @type
    counts = {}
    for b in blocks:
        counts[b.get("@type", "?")] = counts.get(b.get("@type", "?"), 0) + 1
    dupes = [f"{k}x{v}" for k, v in counts.items() if v > 1]
    if dupes:
        status = f"DUPLICATE {dupes}"
        ok = False
    print(f"{status:9} {path:42} types={got} blocks={len(blocks)}")

# deep-check one FAQPage: answers must be plain (no markdown residue)
html = subprocess.run(
    ["curl", "-s", BASE + "/writing/dependency-confusion"], capture_output=True, text=True
).stdout
faq_raw = None
i = 0
while True:
    s = html.find('type="application/ld+json"', i)
    if s == -1:
        break
    start = html.find(">", s) + 1
    end = html.find("</script>", start)
    raw = html[start:end]
    data = json.loads(raw)
    if data.get("@type") == "FAQPage":
        faq_raw = data
        break
    i = end
assert faq_raw is not None, "FAQPage block not found on /writing/dependency-confusion"
data = faq_raw
me = data["mainEntity"]
print(f"\n/writing/dependency-confusion FAQPage: {len(me)} questions")
for q in me:
    a = q["acceptedAnswer"]["text"]
    residue = [m for m in ("**", "](", "`") if m in a]
    print(f"  - {q['name'][:60]}{' RESIDUE:' + str(residue) if residue else ''}")
    if residue:
        ok = False

print("\nRESULT:", "ALL OK" if ok else "FAILURES ABOVE")
