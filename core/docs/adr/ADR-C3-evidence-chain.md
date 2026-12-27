# ADR-C3 — Evidence is content-addressed and hash-chained (tamper-evident)

Date: 2026-12-27 · Chantier 148 · Status: accepted

## Context

"Requests, not screenshots" is already the product's proof grammar. The
founder's foundation list requires "evidence generation, integrity and
traceability." The strongest existing approach for artifact integrity at
scale is the transparency-log family (Certificate Transparency, Sigstore
Rekor): an append-only, hash-chained log where each entry commits to the
previous one, plus content-addressed storage; auditors verify consistency,
inclusion is provable per entry, and any mutation, removal or reordering is
detectable.

## Decision

1. **Every evidence record is canonical JSON, stored content-addressed**:
   `sha256(canonical_json)` is its identity (`evidence_blobs`). Identical
   evidence dedupes naturally; a record's content and its hash cannot drift
   apart.
2. **Every filing is an entry in the engagement's evidence log**
   (`evidence_log`): `(seq, ts, blob_sha256, prev_hash, entry_hash)` where
   `entry_hash = sha256(seq ‖ prev_hash ‖ blob_sha256 ‖ ts)`. The log is
   append-only — no updates, no deletes, enforced at the repository layer.
3. **A verifier walks the whole chain** (`verify()`): recomputes every entry
   hash, checks the links, checks each blob's content hash, checks
   monotonic sequence — and reports the exact first divergence. Tests mutate,
   delete and reorder rows in the database itself and require detection.
4. **The attestation artifact commits to the chain**: it carries
   `chain_head` (the last entry hash) and the entry count, so any later
   tampering of the evidence store invalidates the attestation that quoted it.
5. **Traceability**: every finding references evidence by blob hash; every
   evidence blob records the run, step and action that produced it; every
   journal row links the run. Finding → evidence → action → decision →
   scope_hash is one walkable chain of custody.

## Consequences

- "The machine can prove what it did" becomes a checkable property of the
  store, not a sentence on a website.
- External anchoring (publishing chain heads to a third-party log or
  timestamp authority) is an obvious, honest next step — not claimed today.
- Keys/secret material are never part of canonical evidence (redaction at
  capture time; the scope's data-handling rules govern it).
