"""B3 final synthesis — animation-intensity ledger + coherence verdicts.

Reads the on-disk probe evidence (timed-frames, pointer, click, scroll,
coherence extracts) and emits:
  1. b3-intensity-ledger.json — the consolidated animation-intensity ledger
     (site-paired records, character classification, reduced-motion state).
  2. b3coherence-verdicts.json — the curated mockup-data coherence verdicts
     (cross-checked live DOM text vs components/mocks source).
No new browser sessions: synthesis of evidence already on disk.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EVID = os.path.normpath(os.path.join(HERE, "..", "evidence", "B3"))


def load(name):
    return json.load(open(os.path.join(EVID, name)))


# ---------------------------------------------------------------- ledger ----
tf = load("timed-frames.json")
ptr = load("pointer-probes.json")
clk = load("click-probes.json")
scr = load("scroll-probes.json")

PAIRS = [
    # (trident_label, harch_label, region description)
    ("t-hero", "h-hero", "homepage hero (canvas field + console)"),
    ("t-killchain", "h-killchain", "kill-chain section"),
    ("t-runs-a", "h-runs-a", "runs section, top state"),
    ("t-runs-b", "h-runs-b", "runs section, mid state"),
    ("t-runs-c", None, "runs section, lower state"),
    ("t-notes", "h-notes", "notes/lab section"),
    ("t-standards", None, "standards band"),
    ("t-hiw-a", "h-hiw-a", "how-it-works, state A"),
    ("t-hiw-b", "h-hiw-b", "how-it-works, state B"),
    ("t-hiw-c", "h-hiw-c", "how-it-works, state C"),
    ("t-bb-diagram", None, "black-box diagram page"),
    ("t-sol-hero", "h-sol-hero", "solutions hero"),
    (None, "h-platform-4ways", "platform 4-ways"),
    (None, "h-security-night", "security night section"),
]

def find(vp_key, site, label):
    for r in tf.get(vp_key, []):
        if r["site"] == site and r["label"] == label:
            return r
    for r in ptr.get("extra_timed", []):
        if r["site"] == site and r.get("label") == label:
            return r
    return None

def character(pct):
    """Intensity character classification (proxy, not verdict)."""
    if pct >= 10: return "high-churn"
    if pct >= 1.0: return "living"
    if pct >= 0.1: return "subtle-drift"
    if pct > 0.0: return "near-static"
    return "static"

rows = []
for t_label, h_label, region in PAIRS:
    t = find("trident-1440x900", "trident", t_label) if t_label else None
    h = find("harch-1440x900", "harch", h_label) if h_label else None
    row = {"region": region,
           "trident": {"label": t_label,
                       "auto6s_pct": t["autonomous_pct_6s"] if t else None,
                       "character": character(t["autonomous_pct_6s"]) if t else None},
           "harch": {"label": h_label,
                     "auto6s_pct": h["autonomous_pct_6s"] if h else None,
                     "character": character(h["autonomous_pct_6s"]) if h else None}}
    if t and h:
        row["ratio_h_over_t"] = round(h["autonomous_pct_6s"] /
                                      max(t["autonomous_pct_6s"], 0.001), 2)
        row["delta"] = round(h["autonomous_pct_6s"] - t["autonomous_pct_6s"], 3)
    rows.append(row)

# mobile pair
mob = []
for t_label, h_label, region in [("t-hero-m", "h-hero-m", "hero @390"),
                                  ("t-killchain-m", "h-killchain-m", "kill-chain @390"),
                                  ("t-runs-m", "h-runs-m", "runs @390")]:
    t = find("trident-390x844", "trident", t_label)
    h = find("harch-390x844", "harch", h_label)
    mob.append({"region": region,
                "trident_pct": t["autonomous_pct_6s"] if t else None,
                "harch_pct": h["autonomous_pct_6s"] if h else None})

# reduced-motion state
rm = {r["label"]: r["autonomous_pct_6s"] for r in tf.get("reduced-motion-1440x900", [])}

# pointer responsiveness (hero): net = move-diff minus drift baseline
ptr_rows = []
for rec in ptr["pointer"]:
    if "site" in rec and "moves" in rec:
        base = rec["drift_pct"]
        nets = [m["net"] for m in rec["moves"]]
        ptr_rows.append({"site": rec["site"], "object": "hero",
                         "drift": base,
                         "net_min": min(nets), "net_max": max(nets),
                         "pointer_responsive": max(abs(n) for n in nets) > 0.3})

# click responsiveness (trident killchain stage)
clk_recs = clk[0]["clicks"] if clk else []
clk_summary = {"object": "trident kill-chain stage",
               "clicks": len(clk_recs),
               "responded": sum(1 for c in clk_recs if c["net"] > 0.3)}

# scroll-linked: sticky planes + overlap bands
sticky_summary = []
for rec in scr["probes"]:
    sticky_summary.append({
        "site": rec["site"], "label": rec["label"],
        "overlap_band_pct": rec["overlap_band_pct"],
        "sticky_planes": len(rec.get("sticky_at_y200", []))})

ledger = {
    "title": "B3 animation-intensity ledger — chantier 142",
    "method": "6-frame windows over 6s at fixed scroll; pixel-diff % of viewport "
              "(>12 channel tolerance); autonomous = no input; adjacent = per 1.2s "
              "frame gap; bands = viewport thirds. Intensity proxy, not a verdict.",
    "desktop_1440_pairs": rows,
    "mobile_390_pairs": mob,
    "reduced_motion_1440": {"harch": {k: v for k, v in rm.items() if k.startswith("h")},
                            "trident": {k: v for k, v in rm.items() if k.startswith("t")},
                            "verdict": "both sites fully honor prefers-reduced-motion "
                                       "(≤0.03% residual = jpeg noise)"},
    "pointer_responsiveness": ptr_rows,
    "click_responsiveness": clk_summary,
    "scroll_sticky_planes": sticky_summary,
    "notes": [
        "h-notes 52.5% = the lab-notes scanline + reveal burst (typewriter); "
        "t-killchain-m 9.1% = the reference's mobile kill-chain stage animating; "
        "h-runs-b 15.2% = console typewriter mid-cycle",
        "reference's flagship motion: runs section comets/paths (rd-* 41 running "
        "animations at 0.7-1.2% churn — slow spatial drift); Harch's equivalent "
        "churn is console-text-burst, not scene-scale motion",
    ],
}
json.dump(ledger, open(os.path.join(EVID, "b3-intensity-ledger.json"), "w"), indent=1)
print("== intensity ledger (desktop pairs) ==")
for r in rows:
    t = r["trident"]; h = r["harch"]
    tt = f"{t['auto6s_pct']:>6}%" if t["auto6s_pct"] is not None else "   —  "
    hh = f"{h['auto6s_pct']:>6}%" if h["auto6s_pct"] is not None else "   —  "
    ratio = f" x{r['ratio_h_over_t']}" if "ratio_h_over_t" in r else ""
    print(f"  {r['region'][:34]:36s} T={tt}  H={hh}{ratio}")
print("== mobile ==", mob)
print("== reduced-motion ==", ledger["reduced_motion_1440"]["verdict"])

# ------------------------------------------------- coherence verdicts ----
home = load("b3coherence-home-1440x900.json")

def blob(route_file):
    d = load(route_file)
    return " ".join(s["text"] for s in d["sections"])

home_txt = blob("b3coherence-home-1440x900.json")
bb_txt = blob("b3coherence-platform_black-box-1440x900.json")
sec_teams_txt = blob("b3coherence-solutions_security-teams-1440x900.json")
report_txt = blob("b3coherence-report-1440x900.json")

def has(txt, pat):
    return re.search(pat, txt) is not None

verdicts = []
V = verdicts.append

V({"id": "K1", "verdict": "COHERENT",
   "claim": "F-001 IDOR story arc identical across 7 surfaces",
   "detail": "hero console retest row 'retest · IDOR orders · replaying the proof'; "
             "fix-first list '01 IDOR on /api/v1/orders/:id · Web app · 68d'; notes ledger "
             "'F-001 IDOR on orders 8.2 checkout-web came back | d68'; /report 'F-001 | CVSS 8.2 | "
             "high | came back | open | 68 days ago'; standards band '01 IDOR ... reproduced with "
             "proof · Report — F-001 | CVSS 8.2 | proven'; kill-chain stage 03 'POST /api/v1/orders' "
             "+ stage 04 'src/api/orders.ts:41'. Endpoint, score, age, status all agree (8.2/68d/open)."})
V({"id": "K2", "verdict": "COHERENT",
   "claim": "Kill-chain badge 05 = 5 displayed stages",
   "detail": "console sidebar 'Kill chain 05' ↔ kill-chain section stages 01 Internet → "
             "02 Web app → 03 API → 04 Code+cloud → 05 Data."})
V({"id": "K3", "verdict": "COHERENT",
   "claim": "Surface inventory consistent everywhere",
   "detail": "214 endpoints / 03 flows / 04 repos / 03 cloud accounts / 03 domains on hero "
             "console (sidebar inventory + coverage chips), runs section loop map, notes ledger "
             "'of 214 endpoints walked', and /platform/black-box panel."})
V({"id": "K4", "verdict": "COHERENT",
   "claim": "Open-count 02 internally consistent on the console",
   "detail": "sidebar Findings 02 = headline 'Open findings 02 across 05 assets' = tracker "
             "sentence 'The 02 open findings (one critical, one high)' = severity classes "
             "Crit 01 + High 01 = 'Fix these first — closes 02' = standards band rows 01–02 "
             "reproduced. Trend sparkline: '14 open' at 30 days ago → 'today · 02' (labeled "
             "time series, coherent)."})
V({"id": "K5", "verdict": "COHERENT",
   "claim": "Dropped-coupon grammar identical across surfaces",
   "detail": "console dashed row '03 coupon applied twice at checkout — dropped' + 'never "
             "reproduced — dropped, not reported' ↔ standards band same row/label."})
V({"id": "K6", "verdict": "COHERENT",
   "claim": "F-IDs contiguous; ledger states match solutions ledger card",
   "detail": "F-001..F-005 contiguous; homepage notes ledger states (came back / fixed ×4) "
             "match /solutions/security-teams LedgerCard rows exactly; severities 8.2/5.3/7.4/6.5/3.1 "
             "(CVSS scale) ↔ card segbars 82/53/74/65/31 (percent scale) — same numbers, two scales."})
V({"id": "K7", "verdict": "COHERENT",
   "claim": "Honest labeling everywhere",
   "detail": "'Meridian is a fictional target — the engagement, reconstructed'; 'demo' badges; "
             "CTA 'Read-only access | scope in writing | no invented numbers'."})

# --- contradictions ---
V({"id": "X1", "verdict": "CONTRADICTION",
   "claim": "Exports bucket: OPEN on hero console + standards band vs FIXED on the ledger",
   "detail": "Hero console 'Fix these first — closes 02' lists 'Exports bucket grants public read "
             "· Cloud · 34d' as open (severity sparkbars, counted in Crit 01/High 01); standards band "
             "shows '02 Exports bucket grants public read — reproduced with proof'; but the homepage's "
             "own notes-section engagement ledger shows 'F-002 | Exports bucket 5.3 fixed | d21' and "
             "/solutions/security-teams LedgerCard also 'fixed'. Same engagement, same finding, "
             "opposite states across mocks on the same page."})
V({"id": "X2", "verdict": "CONTRADICTION",
   "claim": "Console sidebar badge 'Code 12' vs inventory 'Repositories 04'",
   "detail": "Badge grammar elsewhere matches inventory exactly (Kill chain 05 = 5 stages; "
             "Findings 02 = 02 open; Cloud 03 = 03 cloud accounts), and coverage strip says "
             "'04 repos watched' — but the Code badge reads 12, reconciled nowhere on any route."})
V({"id": "X3", "verdict": "CONTRADICTION",
   "claim": "Floating hero card 'Open findings 14 ↓ 37 · 30 days' vs console '02 open ↓ 12 closed'",
   "detail": "components/home/hero-cards.tsx floats a card headlining 'Open findings 14' with "
             "'↓ 37 · 30 days'. The console's current state is 02 open / '↓ 12 closed / 30 days', and "
             "the console trend labels 14 as the 30-days-ago value. The floating card drops the "
             "temporal qualifier (reads as current count) and its closed-delta 37 contradicts 12."})
V({"id": "X4", "verdict": "SOFT-CONTRADICTION",
   "claim": "Floating finding card 'IDOR on /api/orgs/:id/members' appears in no accounting",
   "detail": "The hero float shows a reproduced 8.2 IDOR on a different endpoint with a "
             "near-copy of F-001's description ('Any session reads any tenant — replayed with two "
             "accounts' vs 'any session reads any tenant's order'). It is not in the 02 open count, "
             "not in Crit 01/High 01, not in F-001..F-005, not in /report's '5 of 5 shown'. Reads "
             "either as an uncounted open finding (contradicts counts) or as endpoint copy-drift of "
             "F-001. Could be reconciled as the api-gateway run's '01 found' — but that run is 'done' "
             "and its finding is filed nowhere."})
V({"id": "X5", "verdict": "BORDERLINE",
   "claim": "'across 05 assets' vs 04 distinct assets among F-001..F-005",
   "detail": "Asset tags visible: checkout-web, cloud/data platform, billing, identity = 04. A 5th "
             "is derivable only by counting the in-flight api-gateway. Borderline coherent."})
V({"id": "X6", "verdict": "SOFT-CONTRADICTION",
   "claim": "Trend 'IDOR found' annotation sits inside the 30-day window; finding age is 68d",
   "detail": "Console trend annotates 'IDOR found' at the 30-days-ago end of the sparkline, while "
             "every other surface dates the IDOR at 68 days (ledger d68, /report '68 days ago', "
             "fix-first 'Web app · 68d'). Temporal inconsistency in the mock's own timeline."})
V({"id": "X7", "verdict": "LATENT (not live)",
   "claim": "components/mocks/console.tsx (AgentConsole) diverges from the live story and is unused",
   "detail": "AgentConsole carries 'Exports bucket public 9.1 PROOF critical' + '12 assets · 03 "
             "cloud' + '12 fixed / 30d' — diverging from the live console-app data (Exports 5.3/fixed, "
             "04 repos). No route imports it today (verified via import sweep + live-DOM absence of "
             "'9.1'); reviving it as-is would contradict the live story. Flagged so it is either "
             "reconciled or deleted."})

summary = {
    "routes_swept": 14,
    "mock_dense_sections": 91,
    "coherent": sum(1 for v in verdicts if v["verdict"] == "COHERENT"),
    "contradictions": [v["id"] for v in verdicts if v["verdict"] == "CONTRADICTION"],
    "soft": [v["id"] for v in verdicts if "SOFT" in v["verdict"] or v["verdict"] == "BORDERLINE"],
    "latent": [v["id"] for v in verdicts if v["verdict"].startswith("LATENT")],
}
out = {"summary": summary, "verdicts": verdicts,
       "evidence": ["b3coherence-*-1440x900.json (14 routes)",
                     "live hero console full-text probe",
                     "components/mocks/console-app.tsx, components/home/hero-cards.tsx, "
                     "components/mocks/console.tsx source reads"]}
json.dump(out, open(os.path.join(EVID, "b3coherence-verdicts.json"), "w"), indent=1)
print()
print("== coherence verdicts ==")
for v in verdicts:
    print(f"[{v['verdict']:16s}] {v['id']}: {v['claim']}")
print("summary:", json.dumps(summary))
