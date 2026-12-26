#!/usr/bin/env python3
"""Chantier 141 — build the MASTER defect registry from all nine agents'
evidence + the technical director's verification probes.

Sources:
  - registry/defects-A1.json, defects-A2.json (recorded by agents)
  - registry/verify1.json, verify2.json, fixcheck.json (director probes)
  - VLM evidence consolidated in CONSOLIDATED.json
Writes: registry/defects.json (master, with fix + verification status)
"""
import json, glob, os

REG = "/home/z/my-project/harch-security/qa/chantier141/registry"


def load(p):
    try:
        return json.load(open(p))
    except Exception:
        return {}


def main():
    master = {"defects": [], "legend": {
        "severity": "P0 broken production / P1 major defect / P2 noticeable / P3 polish",
        "verification": "OPEN / VERIFIED-DOM (measured) / VERIFIED-VLM (seen in evidence image) / DISMISSED (artifact or misread) / FIXED-LOCAL (fix applied, awaiting prod verify) / VERIFIED-PROD (verified on production after deploy)",
    }}
    seen = {}

    def add(url, section, viewport, description, severity, agent, evidence="", repro="",
            root_cause="", correction="", status="OPEN", did=""):
        key = (url, description[:70])
        if key in seen:
            return
        did = did or f"X{len(master['defects'])+1:03d}"
        d = {"id": did, "url": url, "section": section, "viewport": viewport, "repro": repro,
             "evidence": evidence, "description": description, "severity": severity,
             "root_cause": root_cause, "correction": correction, "agent": agent,
             "verification": status}
        master["defects"].append(d)
        seen[key] = did

    # ---- agent-recorded defects (A1, A2) ----
    for f in ["defects-A1.json", "defects-A2.json"]:
        agent = f.replace("defects-", "").replace(".json", "")
        for d in load(f"{REG}/{f}").get("defects", []):
            add(d.get("url"), d.get("section"), d.get("viewport"), d.get("description"),
                d.get("severity", "P2"), agent, d.get("evidence", ""), d.get("repro", ""))

    # ---- director-verified defects from probes ----
    v1 = load(f"{REG}/verify1.json")
    v2 = load(f"{REG}/verify2.json")
    fc = load(f"{REG}/fixcheck.json")

    # D-01 hero console windows clipped (mobile + desktop) — FIXED
    add("/platform/black-box, /platform/code-review, /platform/agents, /platform/white-box",
        "product hero window", "mobile+desktop",
        "Fixed-height hero windows (360/420-600px, overflow-hidden) amputated their console mocks: "
        "DOM-measured clipping of 191px (white-box mobile), 290px (black-box mobile), 306px (code-review mobile), "
        "331px (agents mobile), 165px (black-box desktop), 73px (code-review desktop).",
        "P1", "C1+A1+DIRECTOR",
        evidence="registry/verify1.json, registry/mock-heights.json",
        repro="open any product page; scroll to hero window at 390px",
        root_cause="components/page.tsx fixed h-[360/440/600] and h-[420/480/520] crop the self-contained mocks",
        correction="window heights set to auto — mocks define their own height",
        status="FIXED-LOCAL")

    # D-02 duplicate sequence label — FIXED
    add("/solutions/enterprise, /solutions/security-teams, /solutions/startups, /solutions/engineering-teams",
        "the situation path exhibit", "desktop+mobile",
        "'sequence · 0N steps' rendered twice on every solutions route: once in the exhibit-cap header (10px) "
        "and again inside the SVG panel (9px, floating mid-panel) — read as a stray debug label.",
        "P2", "A2+DIRECTOR",
        evidence="registry/verify1.json (dupSeq x2 on 4 routes)",
        root_cause="path-section.tsx renders meta in exhibit-cap AND passes it to SituationPath which re-renders it in-SVG",
        correction="meta prop removed; in-SVG duplicate deleted",
        status="FIXED-LOCAL")

    # D-03 INCIDENT chip — FIXED
    add("/contact", "direct lines card", "desktop",
        "The INCIDENT inline code chip had ~1.35px vertical / 4.7px horizontal padding — visually colliding "
        "with the surrounding sentence text, no breathing room.",
        "P2", "A2+DIRECTOR",
        evidence="registry/verify1.json (pad 1.35px/4.725px)",
        root_cause=".code-inline padding .1em .35em",
        correction="padding .15em .45em",
        status="FIXED-LOCAL")

    # D-04 native select — FIXED
    add("/contact", "form", "desktop+mobile",
        "Team-size and topic selects rendered as native OS selects (default chevron, Arial metrics), "
        "breaking the grayscale design system.",
        "P2", "A2+DIRECTOR",
        evidence="registry/verify1.json (appearance:auto)",
        root_cause="no appearance-none styling on <select>",
        correction="appearance-none + mono chevron via .select-h, IBM Plex Mono, 0.875rem",
        status="FIXED-LOCAL")

    # D-05 floating cards translucent — FIXED
    add("/", "hero floating cards", "desktop (xl)",
        "Hero floating stat cards at 95% opacity let the console sidebar rows' text visibly bleed through "
        "the card bodies (text-on-text artifacts under the card).",
        "P2", "A1+A2+DIRECTOR",
        evidence="registry/verify1.json overlap pairs (Surface/Ranked-by-reach etc.)",
        root_cause="bg-[#0a0a0c]/95 backdrop-blur",
        correction="cards made fully opaque (bg-[#0a0a0c])",
        status="FIXED-LOCAL")

    # D-06 micro labels in solutions hero cards — FIXED (0.5rem -> 0.5625rem)
    add("/solutions/*", "hero card micro-labels", "all",
        "Estate/cadence card unit names + reach captions at 0.5rem (8px) — below the 9px legibility threshold; "
        "VLM agents misread them as broken labels.",
        "P3", "C1+DIRECTOR",
        root_cause="text-[0.5rem] micro-labels",
        correction="bumped to 0.5625rem (9px)",
        status="FIXED-LOCAL")

    # D-07 writing plate below-lg — FIXED
    add("/writing", "featured plate", "mobile+tablet",
        "Below lg the featured grid is single-column: the dither plate spans full width with a "
        "right-concentrated mask — reads as ~450px of blank panel with a faint corner blob.",
        "P2", "A3",
        evidence="evidence/verify/writing-plate-tablet.png",
        root_cause="mask centered at 78% 30% + h-[300px] at mobile full width",
        correction="plate heights 180/260px below lg + mask re-centered (62% 42%) below lg",
        status="FIXED-LOCAL")

    # D-08 guides H1 widow — FIXED
    add("/guides/cloud-attack-paths", "hero h1", "laptop",
        "H1 wrapped as 'Cloud attack paths: map the / route, / not the alert count.' — 'route,' "
        "stranded as a near-widow on its own line.",
        "P2", "A3",
        correction="text-wrap:balance on guide h1 spans (+ essay h1)",
        status="FIXED-LOCAL")

    # D-09 CTA heading cramped at mobile — FIXED
    add("/", "final CTA band", "mobile",
        "CTA h2 at 2.2rem/35px at 390px wraps 'Could an agent break into your app?' nearly edge-to-edge, "
        "cramped margins.",
        "P2", "A1",
        correction="clamp floor lowered to 1.9rem (30px)",
        status="FIXED-LOCAL")

    # D-10 accordion number + indent — FIXED
    add("/", "operating loop accordion", "mobile",
        "Row numbers '01' flush against the container edge (no leading padding), and the expanded body's "
        "52px indent did not align with the title column.",
        "P3", "A1",
        correction="button pl-1/pl-2 + body pl adjusted to [50px]/[68px]",
        status="FIXED-LOCAL")

    # DISMISSED (verified as artifacts or misreads) — keep for the record
    add("/about, /solutions/*, /writing", "various below-fold sections", "desktop",
        "'Ghost/faded sections' (near-invisible text at ~5-10% opacity) reported across many routes: "
        "DISMISSED as capture artifact — section shots never scrolled, so scroll-reveal states stayed at "
        "opacity 0. B3's real-scroll sweep measured every reveal reaching opacity 1 "
        "(never_reveal: [] on all 11 probed routes).",
        "INFO", "A2 vs B3+DIRECTOR",
        evidence="evidence/B3/*.scroll.json",
        status="DISMISSED")

    add("/solutions/enterprise, /solutions/security-teams, /solutions/engineering-teams, /solutions/startups",
        "route diagrams", "desktop",
        "'EDGE/API/RULE/HOLE labels colliding with node squares': DISMISSED — no such text nodes exist in "
        "the DOM (HTML or SVG); VLM misread the EstateCard's 8-9px unit names (payments/identity/exports...). "
        "The related 'stray dot + thick segment' are the designed traveling packet + acid-lit terminal.",
        "INFO", "A2 vs DIRECTOR",
        evidence="registry/verify2.json diagrams2 (nLabels=0)",
        status="DISMISSED")

    add("/solutions/enterprise", "metrics strip", "desktop",
        "'2 14' split stat: DISMISSED — '214' is a single text node (font-display 0.9375rem) inside the "
        "mock unit card; no split spans exist.",
        "INFO", "A2 vs DIRECTOR",
        evidence="DOM probe 2026-12-26",
        status="DISMISSED")

    # interaction health notes (B1/B2 verified working)
    add("/", "console mockup", "desktop+mobile",
        "Interaction health verified: numbered-step accordion flips state, mobile menu opens grouped overlay "
        "(22 links, scroll lock), form validates + posts to /api/lead, setup wizard next/back works, "
        "keyboard focus indicators on 12/12 steps, dropdown nav + browser back/forward restores, "
        "no dead styled buttons, no console/hydration errors on probed routes.",
        "PASS", "B1+B2",
        evidence="evidence/B1/*.json, evidence/B2/*.json",
        status="VERIFIED-DOM")

    with open(f"{REG}/defects.json", "w") as f:
        json.dump(master, f, indent=1)
    # summary
    from collections import Counter
    sev = Counter(d["severity"] for d in master["defects"])
    st = Counter(d["verification"] for d in master["defects"])
    print("MASTER REGISTRY:", len(master["defects"]), "entries")
    print("by severity:", dict(sev))
    print("by status:", dict(st))


if __name__ == "__main__":
    main()
