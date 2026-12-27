#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 173 — sonde géométrique du graphe : les collisions que le VLM
voit, mesurées dans le DOM.

Pour CHAQUE nœud du graphe (cliqué un par un, donc toutes les arêtes actives
tour à tour) :
  1. bbox de chaque label d'arête active (texte) ;
  2. bbox de chaque boîte de nœud ;
  3. intersection label×boîte → collision réelle ou non ;
  4. label coupé par les bords du viewport SVG.

Aussi : le svg déborde-t-il de son conteneur ?
"""
import json

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:3403"

MEASURE = """
() => {
  const svg = document.querySelector("#desk-graph svg");
  const svgBox = svg.getBoundingClientRect();
  const nodes = [...svg.querySelectorAll("g.cs-path-node")];
  const labels = [...svg.querySelectorAll("g.cs-path-link text")];
  const nodeRects = nodes.map(g => {
    const r = g.querySelector("rect:not([fill='transparent'])");
    const b = r.getBoundingClientRect();
    return { id: g.getAttribute("aria-label") || "?", x: b.x, y: b.y, w: b.width, h: b.height };
  });
  const labelBoxes = labels.map(t => {
    const b = t.getBoundingClientRect();
    return { text: t.textContent, x: b.x, y: b.y, w: b.width, h: b.height };
  });
  const hits = [];
  for (const l of labelBoxes) {
    for (const n of nodeRects) {
      const ox = Math.max(0, Math.min(l.x + l.w, n.x + n.w) - Math.max(l.x, n.x));
      const oy = Math.max(0, Math.min(l.y + l.h, n.y + n.h) - Math.max(l.y, n.y));
      if (ox > 1 && oy > 1) hits.push({ label: l.text, node: n.id, ox: Math.round(ox), oy: Math.round(oy) });
    }
    // cut by svg viewport edge?
    if (l.x < svgBox.x - 0.5 || l.x + l.w > svgBox.right + 0.5) {
      hits.push({ label: l.text, node: "SVG-EDGE", ox: Math.round(Math.min(svgBox.right, l.x + l.w) - Math.max(svgBox.x, l.x)), oy: 0 });
    }
  }
  return { svg: { x: svgBox.x, right: svgBox.right, w: svgBox.width }, nLabels: labelBoxes.length, hits };
}
"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
    page.goto(BASE + "/demo", wait_until="networkidle")
    page.wait_for_timeout(1000)
    page.locator("#desk-graph").scroll_into_view_if_needed()
    page.wait_for_timeout(600)

    # clear any trace first
    clear = page.locator("#desk-graph button", has_text="clear the trace")
    if clear.count():
        clear.first.click()
        page.wait_for_timeout(200)

    node_count = page.locator("#desk-graph g.cs-path-node").count()
    all_hits = []
    per_node = []
    for i in range(node_count):
        node = page.locator("#desk-graph g.cs-path-node rect[tabindex='0']").nth(i)
        node.click(force=True)
        page.wait_for_timeout(60)
        m = page.evaluate(MEASURE)
        per_node.append({ "i": i, "labels": m["nLabels"], "hits": m["hits"] })
        all_hits.extend(m["hits"])

    # summary: unique collisions
    uniq = {}
    for h in all_hits:
        k = f"{h['label']} × {h['node']}"
        if k not in uniq or h["ox"] * h["oy"] > uniq[k]["area"]:
            uniq[k] = { **h, "area": h["ox"] * max(h["oy"], 1) }

    print(f"nodes probed: {node_count}")
    print(f"unique collisions: {len(uniq)}")
    for k, v in sorted(uniq.items(), key=lambda kv: -kv[1]["area"]):
        print(f"  {k} — overlap {v['ox']}×{v['oy']}px")

    # svg vs container overflow check
    m = page.evaluate(MEASURE)
    print("\nsvg box:", m["svg"])
    spill = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    print("page-level spill:", spill, "px")

    with open("/home/z/my-project/harch-security/qa/chantier173/graph-probe.json", "w") as f:
        json.dump({ "per_node": per_node, "unique": uniq }, f, indent=1, ensure_ascii=False)

    browser.close()
