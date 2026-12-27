#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 173 — sonde focalisée : toutes les boîtes de labels d'arêtes
actives, mesurées, avec identification des nœuds."""
import json

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:3403"

MEASURE = """
() => {
  const svg = document.querySelector("#desk-graph svg");
  const nodes = [...svg.querySelectorAll("g.cs-path-node")];
  const labels = [...svg.querySelectorAll("g.cs-path-link text")];
  const nodeRects = nodes.map(g => {
    const r = g.querySelector("rect:not([fill='transparent'])");
    const name = g.querySelector("text");
    const b = r.getBoundingClientRect();
    return { id: name ? name.textContent : "?", x: b.x, y: b.y, w: b.width, h: b.height };
  });
  const labelBoxes = labels.map(t => {
    const b = t.getBoundingClientRect();
    return { text: t.textContent, x: b.x, y: b.y, w: Math.round(b.width), h: Math.round(b.height) };
  });
  const hits = [];
  for (const l of labelBoxes) {
    for (const n of nodeRects) {
      const ox = Math.min(l.x + l.w, n.x + n.w) - Math.max(l.x, n.x);
      const oy = Math.min(l.y + l.h, n.y + n.h) - Math.max(l.y, n.y);
      if (ox > 1 && oy > 1) hits.push({ label: l.text, on: n.id, ox: Math.round(ox), oy: Math.round(oy) });
    }
  }
  return { labels: labelBoxes, hits };
}
"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
    page.goto(BASE + "/demo", wait_until="networkidle")
    page.wait_for_timeout(1000)
    page.locator("#desk-graph").scroll_into_view_if_needed()
    page.wait_for_timeout(500)

    out = {}
    # probe: every node, collect hits with names + the label boxes of interest
    node_count = page.locator("#desk-graph g.cs-path-node rect[tabindex='0']").count()
    for i in range(node_count):
        page.locator("#desk-graph g.cs-path-node rect[tabindex='0']").nth(i).click(force=True)
        page.wait_for_timeout(50)
        m = page.evaluate(MEASURE)
        if m["hits"]:
            out[f"node-{i}"] = m

    for k, v in out.items():
        print(k)
        for h in v["hits"]:
            print(f"   COLLISION: '{h['label']}' on [{h['on']}] {h['ox']}x{h['oy']}px")
    if not out:
        print("no collisions")

    # also: dump the label boxes for F-001 selected (i=7? find index) — print all labels for the F-001 click
    browser.close()
