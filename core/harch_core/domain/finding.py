"""The finding lifecycle — every transition on the record (ADR-C2/C3).

Findings are raised by the machine from evidence (candidates), reported,
challenged by the customer in writing, re-proved or re-scored, closed by
retest — never by a human's word — and reopened when a later run detects
the signature again (the regression). The machine also drops its own
candidates when re-verification fails: the discipline the site states
("C-017 — the machine drops its own findings too") as a real mechanism.
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class FindingStatus(str, Enum):
    CANDIDATE = "candidate"      # raised from evidence, not yet reported
    REPORTED = "reported"        # filed to the customer queue
    CHALLENGED = "challenged"    # the customer disputes it, in writing
    CLOSED = "closed"            # fix landed, retest replayed the proof, passed
    REGRESSED = "regressed"      # closed once, reopened by a later detection
    DROPPED = "dropped"          # the machine withdrew its own candidate


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class EvidenceRef(BaseModel):
    """A finding points at evidence by content hash — never by copy."""
    label: str  # e.g. "session A · owner" / "session B · not the owner"
    blob_sha256: str
    chain_entry_hash: str  # where in the engagement's chain it was filed


class Finding(BaseModel):
    id: str
    engagement_id: str
    first_run_id: str
    signature_key: str  # the machine's detection signature that raised it
    title: str
    severity: Severity
    cwe: str | None = None
    cvss: str | None = None  # base score, from the signature's documented vector
    cvss_vector: str | None = None
    endpoint: str | None = None
    component: str | None = None
    status: FindingStatus = FindingStatus.CANDIDATE
    evidence_refs: list[EvidenceRef] = Field(default_factory=list)
    remediation: str | None = None
    created_at: int
    closed_at: int | None = None


class FindingEventKind(str, Enum):
    CANDIDATE_RAISED = "candidate_raised"
    REPORTED = "reported"
    CHALLENGED = "challenged"           # reason in writing, on the record
    CHALLENGE_RESOLVED = "challenge_resolved"  # re-proved or re-scored, reason on record
    FIX_REPORTED = "fix_reported"
    RETEST_ARMED = "retest_armed"
    RETEST_PASSED = "retest_passed"     # → closed
    RETEST_FAILED = "retest_failed"     # still open — the honest outcome of most retests on open findings
    REGRESSION_DETECTED = "regression_detected"  # a later run saw the signature again
    DROPPED = "dropped"                 # the machine withdrew its own candidate
    REOPENED = "reopened"


class FindingEvent(BaseModel):
    seq: int
    finding_id: str
    ts: int
    kind: FindingEventKind
    actor: str  # 'machine' | 'operator' | 'customer'
    reason: str
    payload: dict = {}


class Challenge(BaseModel):
    finding_id: str
    reason: str
    filed_by: str = "customer"


# The retest verdict, as the machine measures it.
class RetestVerdict(str, Enum):
    PASSED = "passed"
    FAILED = "failed"
