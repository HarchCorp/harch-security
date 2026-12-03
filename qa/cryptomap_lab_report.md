# Cryptographic inventory and post-quantum exposure — lab report

_Harch CryptoMap laboratory prototype v0 — defensive discovery. This document is generated from a scoped inventory; it contains no claim about breaking, stressing or weakening any cryptographic mechanism._

**Generated:** 2026-12-03 08:23 UTC  
**Scope:** laboratory fixtures  
**Method:** NIST IR 8547 timeline (deprecation after 2030, disallowance after 2035); priorities computed by the documented, reproducible risk engine.

## 1. Executive summary

| Metric | Value |
|---|---|
| Cryptographic assets inventoried | 14 |
| Quantum-vulnerable mechanisms (Shor) | 11 |
| Keys below accepted minimum | 2 |
| Already post-quantum | 1 |

The estate depends on public-key mechanisms that NIST IR 8547 deprecates after 2030 and disallows after 2035. Data whose confidentiality must outlive those dates is exposed to harvest-now-decrypt-later collection today. The priorities below sequence the replacement work.

## 2. Inventory

| # | Kind | Algorithm | Key size | Location |
|---|---|---|---|---|
| 1 | certificate | rsaEncryption | 1024 | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/certs/legac` |
| 2 | private-key | rsa | 1024 | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/certs/legac` |
| 3 | source-reference | rsa | — | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/src/payment` |
| 4 | source-reference | rsa | — | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/src/legacy_` |
| 5 | certificate | rsaEncryption | 2048 | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/certs/porta` |
| 6 | jwt | RS256 | — | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/tokens/sess` |
| 7 | source-reference | sha1 | — | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/src/legacy_` |
| 8 | private-key | rsa | 2048 | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/certs/porta` |
| 9 | private-key | ec | 256 | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/certs/api_e` |
| 10 | jwk | ES256 | — | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/tokens/keys` |
| 11 | tls-endpoint | rsaEncryption | 2048 | `127.0.0.1:46663` |
| 12 | certificate | id-ecPublicKey | 256 | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/certs/api_e` |
| 13 | jwt | HS256 | — | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/tokens/lega` |
| 14 | source-reference | ml-kem | — | `/home/z/my-project/harch-security/cryptomap/lab/out/fixtures/src/pqc_pil` |

## 3. Priority queue

Score and deadline are computed by the documented risk engine (weights fixed in `cryptomap/risk.py`; same input, same output).

| Rank | Score | Deadline | Asset | Why |
|---|---|---|---|---|
| 1 | 132 | 2030 | rsaEncryption `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 2 | 106 | 2030 | rsa `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 3 | 103 | 2030 | rsa `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 4 | 96 | 2030 | rsa `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 5 | 86 | 2030 | rsaEncryption `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 6 | 86 | 2030 | RS256 `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 7 | 86 | 2030 | sha1 `/home/z/my-project/harch-security/cryptomap/lab/` | SHA-1 in the signature path — disallowed after 2030 (NIST IR 8547) |
| 8 | 81 | 2030 | rsa `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 9 | 81 | 2030 | ec `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 10 | 81 | 2030 | ES256 `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 11 | 81 | 2030 | rsaEncryption `127.0.0.1:46663` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 12 | 56 | 2030 | id-ecPublicKey `/home/z/my-project/harch-security/cryptomap/lab/` | quantum-vulnerable public-key mechanism (Shor) — deprecated after 2030, disallowed after 2 |
| 13 | 20 | 2035 | HS256 `/home/z/my-project/harch-security/cryptomap/lab/` | replacement complexity tier 2/3 — longer work starts earlier |
| 14 | 0 | — | ml-kem `/home/z/my-project/harch-security/cryptomap/lab/` | post-quantum standard (FIPS 203/204/205) — no migration needed |

## 4. Dependencies

Each mechanism is tied to the data it protects and that data's confidentiality horizon, as validated in the asset register.

| Location | Protects | Sensitivity | Horizon |
|---|---|---|---|
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | legacy cardholder data flows | 5/5 | 2036 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | payment service key material | 5/5 | 2036 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | legacy gateway sessions | 4/5 | 2033 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | customer portal sessions | 3/5 | 2032 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | portal session tokens | 3/5 | 2031 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | legacy gateway sessions | 4/5 | 2033 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | internal API authentication | 2/5 | 2029 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | legacy mobile sessions | 2/5 | 2028 |
| `/home/z/my-project/harch-security/cryptomap/lab/out/fixt` | pqc pilot channel | 5/5 | 2040 |

## 5. Sequenced roadmap

- **Now – 6 months.** Replace broken mechanisms and undersized keys; freeze new deployments of quantum-vulnerable mechanisms for long-horizon data.
- **6 – 18 months.** Pilot hybrid key establishment (ML-KEM per FIPS 203) on the highest-sensitivity flows; build crypto agility into the two most complex dependencies.
- **18 – 36 months.** Migrate remaining quantum-vulnerable mechanisms ahead of the 2030 deprecation; verify against the 2031 federal signature deadline where applicable.

_Laboratory report from the Harch Cryptographic Intelligence branch. The prototype runs on laboratory infrastructure only; commercial engagements run under written authorization on a scope defined with the client._
