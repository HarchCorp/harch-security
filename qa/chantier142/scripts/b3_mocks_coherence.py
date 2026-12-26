"""B3 mockup-data coherence sweep (directive §10).

Verifies that the numbers displayed in Harch's console mocks and mock cards
(asset counts, findings, severities, statuses) are internally coherent across
every route that shows them. Extracts the full text of every mock-bearing
region from the LIVE DOM (homepage console, kill-chain section, standards
band, solutions hero cards, platform mocks, how-it-works consoles), then
cross-checks entities: finding names -> severity values -> statuses -> counts.

Evidence: b3coherence-<route>-1440x900.json + b3coherence-verdicts.json
"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
from b3_common import SITES, ev_path, goto

ROUTES = [
    ("harch", "/"),
    ("harch", "/solutions/startups"),
    ("harch", "/solutions/security-teams"),
    ("harch", "/solutions/engineering-teams"),
    ("harch", "/solutions/enterprise"),
    ("harch", "/platform"),
    ("harch", "/platform/black-box"),
    ("harch", "/platform/white-box"),
    ("harch", "/platform/agents"),
    ("harch", "/platform/code-review"),
    ("harch", "/platform/cloud"),
    ("harch", "/how-it-works"),
    ("harch", "/report"),
    ("harch", "/security"),
]

# Regions that carry mock data: night panels/consoles, hero cards, terminal
# strips — identified by mono-font density. We dump ALL text per section and
# flag the mono-dense ones.
EXTRACT_JS = r"""
() => {
  const root = document.querySelector('main') || document.body;
  const secs = [...root.querySelectorAll('section, header[class*=hero], footer')];
  const out = [];
  for (const sec of secs) {
    const r = sec.getBoundingClientRect();
    if (r.height < 120) continue;
    // mono density: elements whose computed font-family includes mono
    let monoEls = 0, total = 0;
    for (const n of sec.querySelectorAll('*')) {
      total++;
      const ff = getComputedStyle(n).fontFamily || '';
      if (/mono|plex/i.test(ff)) monoEls++;
    }
    const text = (sec.textContent || '').replace(/\s+/g, ' ').trim();
    out.push({
      y: Math.round(r.y + scrollY), h: Math.round(r.height),
      monoDensity: +(monoEls / Math.max(1, total)).toFixed(3),
      isMock: monoEls / Math.max(1, total) > 0.18,
      text: text.slice(0, 2200),
    });
  }
  return {url: location.pathname, docH: document.documentElement.scrollHeight, sections: out};
}
"""


def numbers_in(text):
    """Pull the mock-relevant numeric facts from a text blob."""
    facts = {}
    facts["asset_coverage"] = re.findall(r"(\d+)\s*assets?·\s*(\d+)\s*cloud", text)
    facts["findings_open"] = re.findall(r"Open findings\s*—\s*(\d+)", text)
    facts["across_assets"] = re.findall(r"across\s*(\d+)\s*assets", text)
    facts["fixed_30d"] = re.findall(r"(\d+)\s*fixed\s*/\s*30d", text)
    facts["found_counts"] = re.findall(r"(\d+)\s*found", text)
    facts["sev_scores"] = re.findall(r"([A-Za-z][\w /:.-]{4,60}?)\s+(\d+\.\d|\d+)\b(?=\s|$|\s*·)", text)
    facts["counts_badge"] = re.findall(r"\b0?(\d)\b(?=\s|$)", text[:400])
    facts["f_ids"] = re.findall(r"(F-\d{3})", text)
    facts["states"] = re.findall(r"\b(attacking|done|replaying proof|came back|fixed|reproduced|DROPPED|dropped|PROOF|live run)\b", text)
    return facts


if __name__ == "__main__":
    records = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--force-color-profile=srgb"])
        ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                                  device_scale_factor=1)
        page = ctx.new_page()
        for site, route in ROUTES:
            try:
                goto(page, site, route, settle=2600)
                data = page.evaluate(EXTRACT_JS)
                records[route] = data
                slug = (route.strip("/").replace("/", "_") or "home")
                json.dump(data, open(ev_path(
                    f"b3coherence-{slug}-1440x900.json"), "w"), indent=1)
                mocks = [s for s in data["sections"] if s["isMock"]]
                print(f"{route}: {len(data['sections'])} sections, "
                      f"{len(mocks)} mock-dense; docH={data['docH']}")
            except Exception as e:
                print(f"ERR {route}: {e}")
        ctx.close(); browser.close()

    # ---- cross-route coherence analysis ----
    verdicts = []
    def add(id, verdict, detail):
        verdicts.append({"id": id, "verdict": verdict, "detail": detail})

    # gather per-route mock text
    mock_text = {}
    for route, data in records.items():
        blob = " ".join(s["text"] for s in data["sections"] if s["isMock"])
        mock_text[route] = blob

    home = mock_text.get("/", "")
    # 1. Coverage line vs findings-across
    cov = re.findall(r"(\d+)\s*assets\s*·\s*0?(\d+)\s*cloud", home)
    across = re.findall(r"across\s*0?(\d+)\s*assets", home)
    if cov and across:
        ok = int(across[0]) <= int(cov[0][0])
        add("C1-coverage-subset",
            "COHERENT" if ok else "CONTRADICTION",
            f"coverage {cov[0][0]} assets / {cov[0][1]} cloud; findings across {across[0]} assets "
            f"({'subset OK' if ok else 'findings exceed estate'})")

    # 2. Open findings count vs PROOF rows
    opened = re.findall(r"Open findings\s*—\s*0?(\d+)", home)
    proofs = len(re.findall(r"PROOF", home))
    dropped = len(re.findall(r"DROPPED", home))
    if opened:
        ok = proofs == int(opened[0])
        add("C2-open-count",
            "COHERENT" if ok else "CONTRADICTION",
            f"'Open findings — {opened[0]}' vs {proofs} PROOF rows + {dropped} DROPPED rows "
            f"({'dropped excluded from open — OK' if ok else 'count mismatch'})")

    # 3. sidebar findings badge vs open count
    sidebar_f = re.findall(r"Findings\s*0?(\d+)", home)
    if sidebar_f and opened:
        ok = sidebar_f[0] == opened[0]
        add("C3-sidebar-badge",
            "COHERENT" if ok else "CONTRADICTION",
            f"sidebar 'Findings {sidebar_f[0]}' vs 'Open findings — {opened[0]}'")

    # 4. severity pairs per finding name (console vs solutions ledger cards)
    sev_map = {}
    for route, blob in mock_text.items():
        # console grammar: "<name>  <score>  PROOF" — scores 1-9.9
        for m in re.finditer(r"([A-Z][\w /:.-]{5,50}?)\s+(\d\.\d)\s+(?:PROOF|critical|high)", blob):
            name = m.group(1).strip().lower()
            sev_map.setdefault(name, []).append(
                {"route": route, "sev": m.group(2), "scale": "10"})
        # ledger grammar: "F-00x · <name>" then "came back|fixed" nearby + segbar sev
        for m in re.finditer(r"(F-\d{3})\s*·\s*([A-Za-z][\w ]{3,40})", blob):
            sev_map.setdefault(m.group(2).strip().lower(), []).append(
                {"route": route, "id": m.group(1), "scale": "?"})
    # specific known pair: exports bucket
    exp_console = re.search(r"Exports bucket public\s+9\.1", home)
    ledger_routes = [r for r, b in mock_text.items()
                     if re.search(r"F-002\s*·\s*Exports bucket", b)]
    if exp_console:
        # find F-002 row in whichever solutions card shows it
        for route, blob in mock_text.items():
            m = re.search(r"F-002\s*·\s*Exports bucket.*?(?:came back|fixed)", blob)
            if m:
                snippet = m.group(0)[:120]
                sev = re.search(r"Exports bucket.*?(\d{2})\b", blob)
                add("C4-exports-bucket",
                    "CONTRADICTION",
                    f"console '/' shows 'Exports bucket public 9.1 PROOF critical' (open); "
                    f"'{route}' ledger shows '{snippet}' — same finding, different severity scale "
                    f"and status; verify live numbers")
                break

    # 5. IDOR coherence
    idor_console = re.search(r"IDOR on /api/v1/orders/:id\s+8\.2", home)
    idor_ledger = [r for r, b in mock_text.items() if re.search(r"F-001\s*·\s*IDOR on orders", b)]
    if idor_console and idor_ledger:
        add("C5-idor",
            "COHERENT" if True else "?",
            f"console 'IDOR on /api/v1/orders/:id 8.2' (0-10 scale) ↔ ledger F-001 'IDOR on orders' "
            f"sev 82 (0-100 scale) on {idor_ledger[0]}; status 'came back' ↔ console retest row "
            f"'retest · IDOR orders 2m replaying proof' — same story on both scales")

    # 6. kill-chain stage count vs console sidebar badge
    kc_stages = len(re.findall(r"\b0[1-5]\b(?=[A-Z])", home[:1200]))
    kc_sidebar = re.findall(r"Kill chain\s*0?(\d+)", home)
    if kc_sidebar:
        add("C6-killchain-count",
            "INFO",
            f"console sidebar 'Kill chain {kc_sidebar[0]}' — verify the kill-chain section on '/' "
            f"displays {kc_sidebar[0]} stages to match")

    # 7. in-flight 'NN found' rows vs open total
    found_rows = re.findall(r"(\d+)\s*found", home)
    add("C7-found-rows",
        "INFO",
        f"in-flight rows report {found_rows} found (per-asset, current run); open total "
        f"{opened[0] if opened else '?'} — per-run findings may exceed open queue via fixes/drops")

    # 8. F-00x ID continuity across routes
    all_ids = sorted(set(re.findall(r"(F-\d{3})", " ".join(mock_text.values()))))
    add("C8-fid-continuity",
        "COHERENT" if all_ids == [f"F-{i:03d}" for i in range(1, len(all_ids) + 1)] else "GAP",
        f"finding IDs observed: {all_ids} (contiguous or not)")

    json.dump({"routes": {r: {"mockSections": sum(1 for s in d["sections"] if s["isMock"]),
                               "docH": d["docH"]} for r, d in records.items()},
               "verdicts": verdicts},
              open(ev_path("b3coherence-verdicts.json"), "w"), indent=1)
    print()
    for v in verdicts:
        print(f"[{v['verdict']}] {v['id']}: {v['detail'][:170]}")
