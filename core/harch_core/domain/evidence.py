"""Evidence — content-addressed records, hash-chained per engagement (ADR-C3).

An evidence record captures one action and its outcome: the request as sent
(with credentials redacted at capture time, per the scope's data-handling
rules), the response as received (excerpted), the enforcement decision that
permitted it, and the purpose the agent declared. The record is canonical
JSON; its sha256 is its identity; filing it appends an entry to the
engagement's append-only chain. "A screenshot is a claim; a request is a
fact" — these are the facts, verifiable from the bytes.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from .run import Action, Decision


class EvidenceRecord(BaseModel):
    run_id: str
    step_key: str
    engagement_id: str
    action: dict  # Action.model_dump() — host, method, path, purpose…
    decision: dict  # Decision.model_dump() — the scope check that allowed it
    request: dict = Field(default_factory=dict)
    # {"method","path","headers"(redacted),"body_sha256","body_excerpt"}
    response: dict = Field(default_factory=dict)
    # {"status","reason","headers"(redacted),"body_excerpt","elapsed_ms"}
    captured_at: int


class EvidenceReceipt(BaseModel):
    """What filing returns: the blob's content hash and its chain commitment."""
    blob_sha256: str
    seq: int            # position in the engagement's evidence chain
    entry_hash: str     # the chain entry's hash
    prev_hash: str


class BoundaryEvent(BaseModel):
    """A denial recorded on the journal while operating inside the estate —
    the platform proving it respected the line (denied action, zero drift)."""
    run_id: str
    ts: int
    rule: str
    reason: str
    action: dict
    scope_hash: str


class ChainVerification(BaseModel):
    """The verifier's report: the whole chain re-checked from the bytes."""
    engagement_id: str
    ok: bool
    entries: int
    head: str | None
    first_divergence: str | None = None  # seq + what diverged
    checked_at: int
