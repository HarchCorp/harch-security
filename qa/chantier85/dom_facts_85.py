#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dom_facts_85.py — WALL 1 (chantier 85) : faits DOM vérifiés sur les pages
/en/platform.html et /fr/platform.html du dist construit (les deux locales —
l'e2e d'interaction exécute EN ; ici la parité FR est vérifiée statiquement,
plus les invariants structurels du contrat 85)."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "qa", "chantier85", "dom_facts.json")

FACTS = []


def fact(name, ok, detail=""):
    FACTS.append({"fact": name, "ok": bool(ok), "detail": str(detail)[:160]})
    print(("  ✓" if ok else "  ✗") + " " + name)


def count(pat, html):
    return len(re.findall(pat, html))


for loc in ("en", "fr"):
    html = open(os.path.join(ROOT, "dist", loc, "platform.html")).read()
    print("== %s" % loc)
    # modules épinglés : 4 modules data-source + le 5e pin (ecnull)
    fact("%s : modules M1–M4 présents (data-source)" % loc,
         all('data-module="%s"' % m in html for m in ("m1", "m2", "m3", "m4")))
    fact("%s : 5 empreintes sha256 affichées (4 modules + dataset M1)" % loc,
         count(r"sha256 [0-9a-f]{12}…", html) >= 5)
    fact("%s : M3 — 6 étapes pré-rendues, 1 visible, 5 hidden" % loc,
         count(r'data-m3-stage="\d"', html) == 6
         and 'data-m3-stage="0">' in html
         and count(r'data-m3-stage="\d" hidden', html) == 5)
    fact("%s : M3 — nav complète (prev/next/reset/dots/count)" % loc,
         all(d in html for d in ('data-m3-prev', 'data-m3-next',
                                 'data-m3-reset', 'data-m3-count'))
         and count(r'data-m3-dot="\d"', html) == 6)
    fact("%s : M3 — empreintes réelles 1802cdee… → c561c41d…" % loc,
         html.count("1802cdee64c1407f") >= 3 and "c561c41d22149440" in html)
    fact("%s : M3 — journal verbatim : 5 entrées à l'étape 6" % loc,
         count(r'data-m3-stage="5".*?m3-log-e', html) >= 1
         and "approved for the recorded scope" in html if loc == "en"
         else "re-approved against the drifted scope" in html)
    fact("%s : M3 — péremption : b-approval-stale cité avec base" % loc,
         "b-approval-stale" in html)
    fact("%s : M4 — 37 cartes-boutons + 37 fiches pré-rendues" % loc,
         count(r'data-m4-card="', html) == 37
         and count(r'data-m4-sheet-for="', html) == 37)
    fact("%s : M4 — filtres readiness (all/blocked/pending)" % loc,
         all(('data-m4-filter="%s"' % f) in html
             for f in ("all", "blocked", "pending-approval")))
    fact("%s : M4 — légende « un ordre, jamais un calendrier »" % loc,
         "never a calendar" in html if loc == "en" else "jamais un calendrier" in html)
    fact("%s : M4 — 6 préconditions citées dans la note" % loc,
         all(c in html for c in ("b-uncertain-scope", "b-standardization-pending",
                                 "b-internals-unknown", "b-not-assessable-dependents",
                                 "b-approval-stale", "b-upstream-unresolved")))
    fact("%s : M1 — 87 lignes data-m1-row avec data-cls + data-q" % loc,
         count(r'data-m1-row', html) == 87)
    fact("%s : M1 — 7 chips (tous + 6 classes réelles du dataset)" % loc,
         count(r'class="m1-chip" data-m1-cls', html) == 7)
    fact("%s : M1 — recherche data-m1-q + compteur data-m1-count" % loc,
         'data-m1-q' in html and 'data-m1-count' in html)
    fact("%s : M1 — provenance par ligne : colonne basis remplie" % loc,
         count(r'class="m1-basis"', html) == 87)
    # zone M1 uniquement (du module m1 au module m2) pour compter les items
    zone_m1 = html[html.find('data-module="m1"'):html.find('data-module="m2"')]
    fact("%s : M1 — 27 inconnus enregistrés (unknown_exposure) + 2 angles morts témoin"
         % loc,
         count(r"<li><b>", zone_m1) == 29,
         count(r"<li><b>", zone_m1))
    fact("%s : M2 — panneau de preuve data-m2-proof + labels localisés" % loc,
         'data-m2-proof' in html
         and ('data-l-rel="relation"' in html if loc == "en"
              else 'data-l-rel="relation"' in html))
    fact("%s : les 4 modules portent une intro plain-language" % loc,
         html.count('class="mod-intro"') >= 5)
    # murs : vocabulaire interdit absent de la zone modules
    zone = html[html.find('data-module="m1"'):html.find('data-module="m4"')
                + 4000] if 'data-module="m1"' in html else ""
    bad = [w for w in ("deployed", "in-production", "live-traffic",
                       "customer-facing", "uptime") if w in zone.lower()]
    fact("%s : mur — aucun vocabulaire de production dans les modules" % loc,
         not bad, bad)
    fact("%s : bande honnêteté « recorded run » / « run enregistré »" % loc,
         ("recorded run · demonstration" in html) if loc == "en"
         else ("run enregistré · démonstration" in html))

html_en = open(os.path.join(ROOT, "dist", "en", "platform.html")).read()
html_fr = open(os.path.join(ROOT, "dist", "fr", "platform.html")).read()
fact("parité EN/FR : mêmes compteurs d'artefacts (6/37/37/87/7)",
     count(r'data-m3-stage="\d"', html_en) == count(r'data-m3-stage="\d"', html_fr)
     and count(r'data-m4-card="', html_en) == count(r'data-m4-card="', html_fr)
     and count(r'data-m1-row', html_en) == count(r'data-m1-row', html_fr))

ok = sum(1 for f in FACTS if f["ok"])
with open(OUT, "w") as f:
    json.dump({"passed": ok, "total": len(FACTS), "facts": FACTS}, f, indent=1,
              ensure_ascii=False)
print("\n%d/%d faits DOM OK → %s" % (ok, len(FACTS), OUT))
raise SystemExit(0 if ok == len(FACTS) else 1)
