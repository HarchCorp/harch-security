# Harch CryptoMap — laboratory prototype v0

Cryptographic asset discovery and post-quantum risk prioritization engine for
the **Harch Cryptographic Intelligence & Post-Quantum Readiness** branch
(Chantier 30). This directory is the *research/engineering laboratory* side of
the branch — see the separation charter below and on
`/crypto-intelligence`.

## What it does (defensive only)

1. **Discovery** (`cryptomap.py`) — inventories where an estate depends on
   cryptographic mechanisms:
   - X.509 certificates and keys on disk (`openssl` CLI — no dependencies)
   - live TLS endpoints (stdlib `ssl`: certificate, protocol version, cipher)
   - SSH host keys (`ssh-keyscan`, optional)
   - JOSE artefacts (JWT algorithms, JWK key types) in files
   - cryptographic references in source code (RSA, EC, Ed25519, SHA-1, SHA-2,
     AES, 3DES, ML-KEM, ML-DSA)
2. **Risk prioritization** (`risk.py`) — a documented, deterministic scoring
   engine: quantum vulnerability (NIST IR 8547: public-key algorithms
   deprecated after 2030, disallowed after 2035), key strength, data
   sensitivity, confidentiality horizon (harvest-now-decrypt-later), and
   replacement complexity. Same input, same output — reproducible by design.
3. **Reporting** (`report_export.py`) — a board-readable Markdown report and a
   machine-readable JSON (inventory, exposure summary, priority queue,
   dependencies, sequenced roadmap), plus a CBOM-flavoured export
   (`to_cbom`).

## Run the lab selftest

```bash
python3 cryptomap/test_lab.py
```

Generates the lab fixtures (certificates RSA-1024/RSA-2048/ECDSA P-256, JWTs,
JWK, source files, asset register), scans them **and** a live ephemeral TLS
server on localhost, prioritizes, exports the reports, and asserts 18 checks.
Results: `qa/cryptomap_selftest.json`, report: `qa/cryptomap_lab_report.md`.

Scan a scope you are authorized to inventory:

```bash
python3 cryptomap/cryptomap.py scan --scope /path/to/authorized/dir --out inv.json --cbom cbom.json
python3 cryptomap/cryptomap.py tls --host host.example.com --port 443 --out tls.json
```

## Separation charter (research vs commerce)

- This engine **discovers and classifies**. It never attempts to break,
  stress or weaken any cryptographic mechanism. No factorization experiments,
  no attack tooling — those belong to the mathematical research laboratory
  and are never presented as operational capabilities.
- Laboratory experiments run in isolated environments, on data we generated
  (`lab/`), against systems we built. Nothing here touches third-party
  infrastructure.
- Commercial engagements (Post-Quantum Readiness Review) describe what we
  deliver on the client's own infrastructure, under written authorization.
  The engine is a laboratory prototype, not a deployed product — the public
  page says exactly that.

## Status — honest

| Chantier 30 criterion | State |
|---|---|
| 1 — functioning inventory engine on lab infrastructure | done in lab (this directory) |
| 2 — dependency map | CBOM-flavoured export + asset register (partial — system-level graph is next) |
| 3 — documented, reproducible risk engine | done (fixed weights, pure function) |
| 4 — NIST-aligned methodology | documented (IR 8547, FIPS 203/204/205) |
| 5 — prototype tested on lab infrastructure | selftest 18/18 (`qa/cryptomap_selftest.json`) |
| 6 — exportable report | done (Markdown + JSON) |
| 7 — commercial offer, bounded and honest | scoped pilot (`/services/pqc-readiness`) |

Requirements: Python 3.9+ and an `openssl` binary. `ssh-keyscan` is optional.
Generated fixtures live in `lab/out/` (gitignored — nothing generated is
committed).
