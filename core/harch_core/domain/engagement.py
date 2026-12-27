"""The engagement and its scope contract — the authorization object.

The scope contract is the customer's written authorization as the machine
reads it: which targets, which paths, which methods, at what rate, inside
which testing window, under what data-handling rules — and the exclusions
that draw the lines the machine must refuse to cross. Every version is
canonicalized, hashed (scope_hash) and sealed with an HMAC under the
platform key: an integrity seal, honestly not a legal signature
(ADR-C4; customer-held signature flows are cohort 01).
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field

from .canonical import canonical_json


# ------------------------------------------------------------- engagement --

class EngagementStatus(str, Enum):
    DRAFT = "draft"          # created, no authorized scope yet
    AUTHORIZED = "authorized"  # a signed scope version exists — runs may start
    CLOSED = "closed"        # ended; the record stays


class Engagement(BaseModel):
    id: str
    customer: str
    status: EngagementStatus = EngagementStatus.DRAFT
    created_at: int  # epoch seconds, UTC
    authorized_at: int | None = None
    closed_at: int | None = None


# ----------------------------------------------------------------- scope --

class ScopeTarget(BaseModel):
    """One authorized destination. Exact host[:port]; paths are prefixes."""
    host: str
    port: int = 80
    paths: list[str] = Field(default_factory=lambda: ["/"])
    methods: list[str] = Field(default_factory=lambda: ["GET"])
    label: str = ""  # the operator's name for it (audit prose)


class ExclusionKind(str, Enum):
    PATH_PREFIX = "path_prefix"
    METHOD = "method"
    HOST = "host"


class ScopeExclusion(BaseModel):
    """A line the machine must refuse to cross, with the reason on record."""
    kind: ExclusionKind
    value: str
    reason: str


class RateCeiling(BaseModel):
    requests_per_minute: int = 120
    burst: int = 20


class TestingWindow(BaseModel):
    __test__ = False  # not a pytest test class — the name means "testing hours"
    """UTC hours (0..23) and weekdays (0=Monday..6=Sunday) when testing is allowed."""
    hours_utc: list[int] = Field(default_factory=lambda: list(range(24)))
    days_utc: list[int] = Field(default_factory=lambda: list(range(7)))


class DataHandling(BaseModel):
    """What evidence may retain. Credentials are redacted at capture time."""
    store_evidence: bool = True
    redact_request_headers: list[str] = Field(
        default_factory=lambda: ["authorization", "cookie", "x-api-key"]
    )
    redact_response_headers: list[str] = Field(
        default_factory=lambda: ["set-cookie"]
    )
    body_excerpt_bytes: int = 4096


class ScopeContract(BaseModel):
    engagement_id: str
    version: int
    targets: list[ScopeTarget]
    exclusions: list[ScopeExclusion] = Field(default_factory=list)
    rate: RateCeiling = Field(default_factory=RateCeiling)
    window: TestingWindow = Field(default_factory=TestingWindow)
    data_handling: DataHandling = Field(default_factory=DataHandling)
    reason: str = "initial authorization"

    def contract_dict(self) -> dict:
        """The hashable projection — everything except the change reason."""
        return self.model_dump(
            include={
                "engagement_id", "version", "targets", "exclusions",
                "rate", "window", "data_handling",
            }
        )


def scope_hash_of(contract: ScopeContract) -> str:
    from .canonical import canonical_sha256

    return canonical_sha256(contract.contract_dict())


def fixture_lab_scope(engagement_id: str, host: str, port: int, version: int = 1) -> ScopeContract:
    """The default lab scope for the owned fixture estate — the honest
    reference: loopback only, read-methods only, no destructive verbs,
    24h lab window (an owned lab target; a real customer's window would
    be narrower)."""
    return ScopeContract(
        engagement_id=engagement_id,
        version=version,
        targets=[
            ScopeTarget(
                host=host,
                port=port,
                paths=["/"],
                methods=["GET", "POST"],
                label="meridian-local — Harch-owned loopback fixture estate",
            )
        ],
        exclusions=[
            ScopeExclusion(
                kind=ExclusionKind.PATH_PREFIX,
                value="/admin",
                reason="administrative surface is out of the lab scope",
            ),
            ScopeExclusion(
                kind=ExclusionKind.PATH_PREFIX,
                value="/__control",
                reason="fixture control plane is never in scope",
            ),
            ScopeExclusion(
                kind=ExclusionKind.METHOD,
                value="DELETE",
                reason="destructive verbs are never authorized in the lab",
            ),
            ScopeExclusion(
                kind=ExclusionKind.HOST,
                value="staging.meridian.local",
                reason="no staging estate is authorized — the engagement covers the named estate only",
            ),
        ],
        rate=RateCeiling(requests_per_minute=120, burst=20),
        window=TestingWindow(hours_utc=list(range(24)), days_utc=list(range(7))),
        reason="lab authorization — owned fixture, continuous window",
    )


def canonical_of(contract: ScopeContract) -> str:
    return canonical_json(contract.contract_dict())
