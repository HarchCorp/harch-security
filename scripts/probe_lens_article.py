#!/usr/bin/env python3
"""Chantier 175 — probe the three-lenses article's rendered output.
Ensures the local server is up first (the 172 lesson), then checks every
key claim, link, and wiring the article owes. Exit 1 on any miss."""
import subprocess, sys, time, urllib.request

BASE = "http://localhost:3000"
ART = "/blog/black-box-white-box-grey-box"

def up():
    try:
        return urllib.request.urlopen(BASE + "/blog", timeout=3).status == 200
    except Exception:
        return False

if not up():
    subprocess.run(["bash", "-c", "cd /home/z/my-project/harch-security && nohup npx next start -p 3000 > /tmp/serve.log 2>&1 &"])
    for _ in range(20):
        time.sleep(1)
        if up():
            break
    else:
        print("server never came up"); sys.exit(2)

html = urllib.request.urlopen(BASE + ART, timeout=10).read().decode()

checks = [
    # section spine
    "One variable, three names", "four findings, zero internals",
    "What the outside lens cannot see", "What reading alone misses",
    "The grey middle is where engagements actually live",
    "What no lens should report", "Choosing the lens: follow the risk",
    # corpus facts (verified against canon by verify_lens_article.ts)
    "214 endpoints", "critical 9.1", "8.2", "7.4", "6.5", "3.1",
    "run 041", "run 052", "run 061", "C-017", "C-021",
    "PR #482", "PR #512", "orgId", "read-only cloud role",
    "src/api/orders.ts", "four repositories", "three cloud accounts",
    "60-requests-per-minute", "did not reproduce",
    # sources
    "wstg.owasp.org", "nvlpubs.nist.gov",
    # internal links (money path + desk)
    'href="/products/black-box-pentest"', 'href="/products/white-box-pentest"',
    'href="/products/pentest"', 'href="/demo#desk"',
    'href="/blog/anatomy-of-an-idor"', 'href="/blog/the-severity-argued"',
    # honesty note
    "fictional target, stated as such",
    # json-ld
    '"@type":"FAQPage"',
]

misses = [c for c in checks if c not in html]
for c in checks:
    print(f"{'OK  ' if c not in misses else 'MISS'} · {c}")

# blog index lists the article
idx = urllib.request.urlopen(BASE + "/blog", timeout=10).read().decode()
for c in ['href="/blog/black-box-white-box-grey-box"', "two sessions, one order — from outside"]:
    ok = c in idx
    print(f"{'OK  ' if ok else 'MISS'} · blog index: {c}")
    if not ok: misses.append(f"index: {c}")

# sitemap + feed carry the URL
for path, name in [("/sitemap.xml", "sitemap"), (ART if False else "/blog/feed.xml", "feed")]:
    doc = urllib.request.urlopen(BASE + path, timeout=10).read().decode()
    ok = "/blog/black-box-white-box-grey-box" in doc
    print(f"{'OK  ' if ok else 'MISS'} · {name} carries the URL")
    if not ok: misses.append(f"{name}")

# the three product pages still 200 (nothing broke)
for p in ["/products/black-box-pentest", "/products/white-box-pentest", "/products/pentest"]:
    code = urllib.request.urlopen(BASE + p, timeout=10).status
    ok = code == 200
    print(f"{'OK  ' if ok else 'MISS'} · {p} → {code}")
    if not ok: misses.append(p)

print(f"\n{len(misses)} miss(es)" if misses else "\nALL RENDER CHECKS PASS")
sys.exit(1 if misses else 0)
