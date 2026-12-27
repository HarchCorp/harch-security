"""The attestation artifact — derived from the store, verifiable from the bytes.

The engagement desk demonstrated the attestation letter; the core produces
the machine object underneath it: the scope commitment, what ran, every
boundary event, the evidence commitment (chain head + count), and the
finding state — sealed with an HMAC under the platform key. The honest
boundary: this is a platform-integrity seal, not a third-party anchor;
external anchoring (a published checkpoint) is named as the next step.
"""

from __future__ import annotations

from pydantic import BaseModel


class Attestation(BaseModel):
    engagement_id: str
    scope_hash: str
    scope_version: int
    runs: int
    actions_allowed: int
    actions_denied: int
    boundary_events: list[dict]  # BoundaryEvent.model_dump() each
    evidence_count: int
    evidence_chain_head: str
    evidence_chain_verified: bool  # re-verified at generation time
    findings: dict  # {reported, open, closed, regressed, dropped}
    generated_at: int
    platform_key_id: str
    integrity: str  # HMAC over the canonical artifact


class AttestationVerification(BaseModel):
    ok: bool
    reasons: list[str]
    chain_ok: bool
    integrity_ok: bool
    rederived_matches: bool
