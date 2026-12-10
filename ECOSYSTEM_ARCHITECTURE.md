# ECOSYSTEM ARCHITECTURE — HarchCorp

> Ecosystem-level map, owned by the lead. Last updated: 2026-12-04.
> Repository-level detail lives in each repo's `*_STATE.md`.

## Surfaces and lifecycles

```
                          ┌─────────────────────────────────────────────┐
                          │  harch-security  (corporate site, EN/FR)    │
                          │  294 pages, deterministic Python generator  │
                          │  → harchsecurity.tech  (Vercel, auto)       │
                          └─────────────────────────────────────────────┘

  harch-sentinel (independent CTI observatory)         Cryptographic Intelligence branch
  5 sources → normalize → provenance gate             ┌────────────────────────────────┐
  → committed snapshot → static site                  │ harch-crypto-engine (Python,    │
  → harchcorp.github.io/harch-sentinel/               │ stdlib-only, v0.2.0)            │
                                                       │ discovery → risk → dep-graph    │
  No data crosses into or out of sentinel;            │ → report  (lab/export_demo.py) │
  its only external surface is public feeds.          └───────────┬────────────────────┘
                                                                 │ frozen outputs:
                                                                 │ data/lab/*.json
                                                                 ▼
                                                       ┌────────────────────────────────┐
                                                       │ harch-cryptomap (Next.js 16)   │
                                                       │ TS risk port (item-by-item      │
                                                       │ parity with report.json) +     │
                                                       │ graph.json read-only            │
                                                       │ → app.harchsecurity.tech (pend.)│
                                                       └────────────────────────────────┘
  harch-crypto-lab (research: notes + protocol experiments, no shared code)
  → lab.harchsecurity.tech (pending)
  harch-crypto-docs (governance: ADRs, architecture, methodology, runbooks)
  → docs.harchsecurity.tech (pending)
```

## Contracts (the only cross-repo couplings)

| Contract | Producer | Consumer | Enforcement |
|---|---|---|---|
| `harch-crypto-dependency-graph/1.0` (graph.json) | engine | cryptomap | parser strictness + CI on both sides; additive-only changes |
| `report.json` risk scores | engine | cryptomap TS port | item-by-item parity tests (35/35, incl. 16 hand-computed vectors) |
| Demo dataset `data/lab/*.json` | engine `lab/export_demo.py` | cryptomap (committed copy + PROVENANCE.md) | dataset smoke test: no node/edge silently dropped |
| EN/FR parity (294 pages) + honesty labels | harch-security generator | — | e2e 51/51 + internal audits |
| Sentinel snapshot integrity | ingestion pipeline | site + CI | `scripts/validate_data.py` in CI and before every ingest commit |

Verified 2026-12-04: engine `lab/export_demo.py` output and cryptomap's
committed `graph.json` are node/chain identical (34 nodes, 33 edges, 9 chains;
only per-run SPKI fingerprints differ). The engine's session fixes kept all
output formats unchanged — zero score drift, `ENGINE_VERSION` deliberately
still 0.2.0 so cryptomap's parity metadata does not move.

## Deliberate independence (keep as is)

- **sentinel** is structurally separate from the crypto branch (different data
  domain, different consumers). ADR-level note suggested: declare this
  explicitly in harch-crypto-docs rather than leaving it implicit.
- **engine stays stdlib-only** (zero third-party Python deps) — treated as a
  security review property.
- **lab shares no code** with engine/app (separation charter); its experiments
  are protocol-governed and reproducible.
- No shared component libraries across repos; the "duplication" that exists
  (CSS chrome on the corporate site vs app design tokens) is intentional
  surface separation, not tech debt.

## Integration gaps found in session 1 (all low-risk, none break contracts)

1. cryptomap's TS `classify("ml-kem-768")` → `nist:"unknown"` while the Python
   engine classifies composite PQC names — needs a cross-repo check, then add
   the names to both KBs (engine: `risk.py`, app: `src/lib/risk.ts`).
2. Engine README changelog says "14 new unit tests" vs 16 now in v0.2.0 (minor).
3. No automated cross-repo check that cryptomap's committed dataset stays in
   sync with engine output (currently guarded by PROVENANCE.md + smoke test;
   a CI job comparing the two repos would close it).
4. The three pending Vercel projects are the only thing between the branch and
   a fully deployed ecosystem (code is green on all three).

## Numbers worth knowing (verified this session)

- Corporate site: 294 pages, EN/FR 1:1, 27,446 internal links resolved, sitemap
  deduplicated, contrast measured 8.28–17.33:1 (all AA/AAA).
- Engine: 62 unit tests, selftest 31/31, zero score drift after fixes.
- Sentinel: 1,964 records = index = stats, 0 orphans/dangling; 44/44 tests.
- Cryptomap: 35/35 tests, 5 routes built, 0 px mobile overflow policy.
- Lab: E1 sieve 78,498 primes < 10⁶ (largest 999,983) verified; E2 records
  table internally consistent.


## Commercial surface (Chantier 35, 2026-12-04)
- harchsecurity.tech `/pqc-assessment` (EN/FR): fixed-fee PQC assessment, three tiers,
  conversion → `/contact?topic=audit`.
- harch-cryptomap home: "From the lab to your estate" section → the offer.
