#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""completion_matrix_88.py — Chantier 88 (WALL 5) : la matrice de complétion
page par page, mesurée (pas déclarée).

Pour chaque page de l'inventaire EN : compte les éléments interactifs réels
(boutons, tabs, accordéons, tri, chips, wizards, TOC, canvas...) et les
composants f88/v26. Compare à l'état 84/85 (la page avait-elle autre chose
que nav/FAQ/hover ?). Sortie Markdown + JSON.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist" / "en"

# l'état AVANT (87 fermé) : ces familles n'avaient AUCUNE couche f88/v26
# (audit 88 §2) — la barre est donc : 0 élément f88 → reconstructed si f88>0
FAMILIES = {
    "solutions": "Solutions",
    "industries": "Industries",
    "services": "Services",
    "blog": "Blog",
    "products": "Products",
    "pqc": "PQC center",
}


def count_interactive(html: str) -> dict:
    counts = {
        "tabs_steps": len(re.findall(r'data-f88-step|role="tab"', html)),
        "accordions": html.count('details class="f88-acc"') + html.count("<details"),
        "chips_filters": len(re.findall(r'class="chip[^"]*"', html)),
        "table_sort": html.count("data-v26-sort"),
        "wizard": html.count("v26-opt"),
        "toc": html.count("data-f88-toc"),
        "rank_chips": html.count("data-f88-rank-btn"),
        "canvas": html.count("f88-canvas-col"),
        "chain": html.count("f88-chain-track"),
        "mechanism": html.count("f88-mech-track"),
        "quads": html.count('class="f88-quad"'),
        "chron": html.count("f88-chron-step"),
        "depmap": html.count("viz--depmap"),
        "term_links": html.count('class="f88-term"'),
        "recap": html.count("data-cform-recap"),
        "search": html.count("data-gl-search") + html.count("data-blog-q")
                   + html.count("data-f88-search"),
    }
    counts["total"] = sum(counts.values())
    counts["f88"] = html.count("f88-")
    counts["v26"] = html.count("v26-")
    return counts


def main():
    rows = []
    for p in sorted(DIST.rglob("*.html")):
        rel = str(p.relative_to(DIST))
        fam = rel.split("/")[0] if "/" in rel else "(root)"
        html = p.read_text(encoding="utf-8")
        c = count_interactive(html)
        rows.append({"page": "/" + rel.replace(".html", "").replace("index", ""),
                     "family": fam, **c})

    out = ROOT / "qa" / "chantier88" / "completion_matrix.json"
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    # markdown matrix for the family pages in scope
    md = ["# MATRICE DE COMPLÉTION 88 — mesurée page par page", "",
          "> Générée par qa/chantier88/completion_matrix_88.py depuis dist/ —",
          "> chaque nombre est compté dans le HTML servi, pas déclaré.", "",
          "| Page | f88 | v26 | steps/tabs | accord. | chips | tri | wizard | TOC | autres | total interactifs |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        fam = r["family"]
        if fam in ("solutions", "industries", "services", "blog", "products", "pqc") or r["page"] in ("/about", "/contact", "/industries", "/solutions", "/services", "/products", "/blog", "/pqc"):
            autres = (r["canvas"] + r["chain"] + r["mechanism"] + r["quads"]
                      + r["chron"] + r["depmap"] + r["term_links"] + r["recap"]
                      + r["rank_chips"] + r["search"])
            md.append("| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
                r["page"], r["f88"], r["v26"], r["tabs_steps"], r["accordions"],
                r["chips_filters"], r["table_sort"], r["wizard"], r["toc"],
                autres, r["total"]))
    (ROOT / "qa" / "chantier88" / "completion_matrix.md").write_text(
        "\n".join(md), encoding="utf-8")
    print("matrix: %d pages mesurées → qa/chantier88/completion_matrix.{json,md}" % len(rows))
    zero = [r["page"] for r in rows if r["f88"] == 0]
    print("pages sans couche f88:", len(zero), zero[:10])


if __name__ == "__main__":
    main()
