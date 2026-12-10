#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""boards_91a.py — Chantier 91A : contact sheet navigable + planches comparatives.
Génère shots/CONTACT-SHEET.html (toutes les captures, navigable) et
shots/COMPARISON-BOARDS.html (paires production ↔ prototypes, avant/après)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SH = os.path.join(HERE, "shots")
rel = lambda p: "shots/" + p  # noqa: E731

FRAME_TPL = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>@TITLE@ — Chantier 91A</title>
<style>
body{margin:0;background:#0f0f0f;color:#ece9e2;font:400 13px/1.5 ui-monospace,monospace;padding:2rem 1.4rem 4rem}
h1{font-weight:400;font-size:22px} p.lead{color:#9c988e;max-width:70ch}
h2{font-weight:400;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:#8b877d;margin:2.4rem 0 .6rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:1px;background:#2b2b28;border:1px solid #2b2b28}
.cell{background:#141412;padding:.7rem}.cell img{width:100%;display:block;background:#fff}
.cell figcaption{font-size:10.5px;color:#8b877d;margin-top:.5rem;letter-spacing:.04em}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:#2b2b28;border:1px solid #2b2b28;margin:0 0 1.6rem}
.pair>figure{margin:0;background:#141412;padding:.7rem}
.pair img{width:100%;display:block}
.pair figcaption{font-size:10.5px;color:#8b877d;margin-top:.5rem}
.pair .tag{color:#e8b64c}
.back{position:fixed;bottom:1rem;right:1rem;background:#141412;border:1px solid #2b2b28;padding:.5rem .9rem;font-size:11px;text-decoration:none;color:#ece9e2}
a{color:#e8b64c;text-decoration:none} a:hover{text-decoration:underline}
</style></head><body>@BODY@<a class="back" href="#top">↑ top</a></body></html>"""


def cells(items):
    out = []
    for path, cap in items:
        full = os.path.join(SH, path)
        if not os.path.exists(full):
            continue
        out.append('<figure class="cell"><img src="%s" alt="%s" loading="lazy">'
                   "<figcaption>%s</figcaption></figure>" % (rel(path), cap.replace('"', ""), cap))
    return '<div class="grid">%s</div>' % "".join(out)


def pairs(items):
    out = []
    for prod, proto, cap in items:
        for p in (prod, proto):
            if not os.path.exists(os.path.join(SH, p)):
                continue
        out.append('<div class="pair">'
                   '<figure><img src="%s" alt="production"><figcaption><span class="tag">BEFORE</span> · production harchsecurity.tech — %s</figcaption></figure>'
                   '<figure><img src="%s" alt="prototype"><figcaption><span class="tag">AFTER</span> · prototype — %s</figcaption></figure>'
                   "</div>" % (rel(prod), cap, rel(proto), cap))
    return "".join(out)


# ---------------- contact sheet ----------------
sections = [
    ("Prototype A — LEDGER (Corporate)", [("a/%s" % f, f) for f in sorted(os.listdir(os.path.join(SH, "a")))]),
    ("Prototype B — INSTRUMENT (Product)", [("b/%s" % f, f) for f in sorted(os.listdir(os.path.join(SH, "b")))]),
    ("Prototype C — ATHENAEUM (Knowledge)", [("c/%s" % f, f) for f in sorted(os.listdir(os.path.join(SH, "c")))]),
    ("Interaction states", [("interactions/%s" % f, f) for f in sorted(os.listdir(os.path.join(SH, "interactions")))]),
    ("Production « before » — harchsecurity.tech", [("prod/%s" % f, f) for f in sorted(os.listdir(os.path.join(SH, "prod")))]),
]
body = ['<h1 id="top">Chantier 91A — capture contact sheet</h1>',
        "<p class='lead'>55 deterministic captures: 3 prototypes × desktop/tablet/mobile/full-page, "
        "interaction states, and the current production site as « before ». "
        "Every prototype capture is cache-busted and re-verified non-blank.</p>"]
for title, items in sections:
    body.append("<h2>%s</h2>" % title)
    body.append(cells(items))
html = FRAME_TPL.replace("@TITLE@", "Contact sheet").replace("@BODY@", "".join(body))
open(os.path.join(SH, "CONTACT-SHEET.html"), "w").write(html)

# ---------------- comparison boards ----------------
PAIRS = [
    ("prod/home-d.png", "a/a_en_index-d.png", "Homepage — corporate LEDGER vs production"),
    ("prod/platform-d.png", "a/a_en_platform-d.png", "Platform overview — LEDGER vs production"),
    ("prod/solutions-d.png", "a/a_en_solutions-d.png", "Solutions hub — LEDGER vs production"),
    ("prod/industries-d.png", "a/a_en_industries-d.png", "Industries hub — LEDGER vs production"),
    ("prod/services-d.png", "a/a_en_services-d.png", "Services hub — LEDGER vs production"),
    ("prod/platform-d.png", "b/b_en_index-d.png", "Platform — INSTRUMENT (product experience) vs production"),
    ("prod/platform-d.png", "b/b_en_m1-d.png", "M1 CBOM Explorer — INSTRUMENT vs production platform"),
    ("prod/pqc-scan-d.png", "b/b_en_m5-d.png", "M5 scanner page — INSTRUMENT vs production scanner"),
    ("prod/pqc-d.png", "c/c_en_index-d.png", "Knowledge hub — ATHENAEUM vs production PQC center"),
    ("prod/pqc-d.png", "c/c_en_standards-d.png", "Standards doc — ATHENAEUM vs production PQC page"),
    ("prod/proof-d.png", "interactions/a_en_index-nav-open.png", "Proof expression — overlay « The Chain » vs production /proof"),
    ("prod/home-m.png", "a/a_en_index-m.png", "Mobile homepage — LEDGER vs production"),
]
body = ['<h1 id="top">Chantier 91A — before/after comparison boards</h1>',
        "<p class='lead'>Production harchsecurity.tech (left, BEFORE) against the three prototypes "
        "(right, AFTER) at identical 1440×1000. The founder asked to SEE the proposed "
        "architecture — The Chain overlay, footer-map, index rules, docs panes — rendered, not described.</p>"]
body.append(pairs(PAIRS))
html = FRAME_TPL.replace("@TITLE@", "Comparison boards").replace("@BODY@", "".join(body))
open(os.path.join(SH, "COMPARISON-BOARDS.html"), "w").write(html)
print("boards written:", os.path.getsize(os.path.join(SH, "CONTACT-SHEET.html")),
      os.path.getsize(os.path.join(SH, "COMPARISON-BOARDS.html")))
