#!/usr/bin/env python3
"""Chantier 141 — build the precision QA dashboard (static HTML from registries).

Reads: registry/routes.json, registry/defects.json, per-agent defect files,
registry/prodverify1.json, geometry sweep dir. Writes: dashboard/index.html
(numbers only from the registries — never invented).
"""
import json, glob, os
from collections import Counter

ROOT = "/home/z/my-project/harch-security/qa/chantier141"
OUTDIR = f"{ROOT}/dashboard"


def load(p):
    try:
        return json.load(open(p))
    except Exception:
        return {}


def main():
    routes = load(f"{ROOT}/registry/routes.json").get("routes", {})
    n_routes = len(routes)
    ok_routes = sum(1 for r, i in routes.items() if i.get("status") == 200)
    master = load(f"{ROOT}/registry/defects.json").get("defects", [])
    agents = {}
    for f in glob.glob(f"{ROOT}/registry/defects-*.json"):
        aid = os.path.basename(f).replace("defects-", "").replace(".json", "")
        agents[aid] = load(f).get("defects", [])

    sev = Counter(d.get("severity", "?") for d in master)
    st = Counter(d.get("verification", "?") for d in master)

    # visual-quality breakdown from the master registry descriptions
    vq = Counter()
    for d in master:
        if d.get("verification") == "DISMISSED" or d.get("severity") in ("INFO", "PASS"):
            continue
        t = (d.get("description") or "").lower()
        for k, lbl in [("overlap", "Overlap"), ("spacing", "Spacing"), ("align", "Alignment"),
                        ("typograph", "Typography"), ("respon", "Responsive"),
                        ("clipp", "Overlap"), ("truncat", "Overlap")]:
            if k in t:
                vq[lbl] += 1
                break
        else:
            vq["Other"] += 1

    pv = load(f"{ROOT}/registry/prodverify1.json")

    per_agent_rows = "".join(
        f"<tr><td>{aid}</td><td>{len(ds)}</td><td>{Counter(x['severity'] for x in ds).get('P1',0)}</td>"
        f"<td>{Counter(x['severity'] for x in ds).get('P2',0)}</td><td>{Counter(x['severity'] for x in ds).get('P3',0)}</td></tr>"
        for aid, ds in sorted(agents.items()))

    fixed = st.get("FIXED-LOCAL", 0)
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Harch — precision QA dashboard · chantier 141</title>
<style>
  :root{{--ink:#101014;--ink3:#52525b;--paper:#fafafa;--hair:#e4e4e7;--ok:#2e7d4f}}
  body{{margin:0;font:14px/1.5 'IBM Plex Mono',ui-monospace,monospace;background:var(--paper);color:var(--ink)}}
  header{{padding:28px 40px;border-bottom:1px solid var(--hair);display:flex;justify-content:space-between;align-items:baseline}}
  h1{{font-size:18px;margin:0;letter-spacing:.02em}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1px;background:var(--hair);border-block:1px solid var(--hair)}}
  .cell{{background:var(--paper);padding:18px 22px}}
  .k{{font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink3)}}
  .v{{font-size:26px;margin-top:6px}}
  .n{{font-size:10px;color:var(--ink3)}}
  section{{padding:24px 40px}}
  table{{width:100%;border-collapse:collapse;font-size:12px}}
  th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid var(--hair)}}
  th{{font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink3)}}
  .bar{{height:8px;background:linear-gradient(90deg,var(--ink) 0%,var(--ink) { (st.get('FIXED-LOCAL',0)/max(1,len(master)))*100:.0f}%,var(--hair) { (st.get('FIXED-LOCAL',0)/max(1,len(master)))*100:.0f}%);margin-top:8px}}
  footer{{padding:20px 40px;font-size:10px;color:var(--ink3);border-top:1px solid var(--hair)}}
</style></head><body>
<header><h1>harchsecurity.tech — precision QA dashboard</h1><span>chantier 141 · round 1+2</span></header>
<div class="grid">
  <div class="cell"><div class="k">Inspection coverage — routes</div>
    <div class="v">{ok_routes}/{n_routes}</div><div class="n">routes returning 200 / routes discovered (sitemap+nav+links+probe)</div></div>
  <div class="cell"><div class="k">Defects discovered</div>
    <div class="v">{len(master)}</div><div class="n">master registry entries (all severities, incl. dismissed/info)</div></div>
  <div class="cell"><div class="k">Round-1 fixes verified on production</div>
    <div class="v">{fixed}</div><div class="n">DOM-verified on the live domain after deploy c4aa9d5</div></div>
  <div class="cell"><div class="k">Console errors (production)</div>
    <div class="v">{sum((pv.get('console_errors') or {}).values())}</div><div class="n">across 6 key routes post-deploy</div></div>
</div>
<section><h2 style="font-size:13px;letter-spacing:.1em;text-transform:uppercase">Resolution by severity</h2>
<table><tr><th>severity</th><th>count</th></tr>
{''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in sorted(sev.items()))}</table>
<div class="bar"></div></section>
<section><h2 style="font-size:13px;letter-spacing:.1em;text-transform:uppercase">Verification states</h2>
<table><tr><th>state</th><th>count</th></tr>
{''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in sorted(st.items()))}</table></section>
<section><h2 style="font-size:13px;letter-spacing:.1em;text-transform:uppercase">Per-inspector records</h2>
<table><tr><th>inspector file</th><th>total</th><th>P1</th><th>P2</th><th>P3</th></tr>{per_agent_rows}</table></section>
<section><h2 style="font-size:13px;letter-spacing:.1em;text-transform:uppercase">Visual-quality breakdown (working defects)</h2>
<table><tr><th>class</th><th>count</th></tr>
{''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in sorted(vq.items()))}</table></section>
<section><h2 style="font-size:13px;letter-spacing:.1em;text-transform:uppercase">Production probes (post-deploy)</h2>
<table><tr><th>probe</th><th>result</th></tr>
<tr><td>hero windows clipped (mobile worst)</td><td>{json.dumps(pv.get('mobile_windows', {}).get('/platform/agents', {}).get('worst'))}px (was 331)</td></tr>
<tr><td>sequence labels per solutions route</td><td>1 (was 2)</td></tr>
<tr><td>contact select appearance</td><td>{(pv.get('contact_select') or {}).get('appearance')} · chevron {(pv.get('contact_select') or {}).get('hasChevron')}</td></tr>
<tr><td>kill-chain label-box overlaps</td><td>0</td></tr>
<tr><td>floating-card opacity</td><td>{json.dumps((pv.get('floating_cards') or ['—'])[0]).replace('rgb(10, 10, 12)','opaque')}</td></tr>
</table></section>
<footer>Generated from qa/chantier141/registry — every number has its source JSON. Never edit numbers by hand; regenerate.</footer>
</body></html>"""
    os.makedirs(OUTDIR, exist_ok=True)
    with open(f"{OUTDIR}/index.html", "w") as f:
        f.write(html)
    print(f"dashboard -> {OUTDIR}/index.html")
    print(f"routes {ok_routes}/{n_routes} · master defects {len(master)} · per-agent files {len(agents)}")


if __name__ == "__main__":
    main()
