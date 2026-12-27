"""Tenant isolation — the cross-tenant attack, tested as an attack (ADR-C5).

Two engagements, two customer tokens, one operator token. Customer A's token
requests engagement B's record: runs, findings, exports, attestation,
evidence — every path must refuse. Operators may touch both. Wrong-permission
and revoked tokens refuse too.
"""

from __future__ import annotations

import pytest
from starlette.testclient import TestClient

from harch_core.access.tokens import AccessRepository
from harch_core.api.app import create_app
from harch_core.domain.engagement import Engagement
from harch_core.domain.finding import EvidenceRef, Finding, Severity
from harch_core.storage.repositories import EngagementRepository, now

CUSTOMER_PERMS = ["read:desk", "read:evidence", "export:package", "run:kill",
                  "finding:challenge", "finding:retest"]


@pytest.fixture()
def two_tenants(db):
    """Engagement A and engagement B, each with a finding on record, and
    three tokens: customer A, customer B, operator."""
    engagements = EngagementRepository(db)
    for eid in ("ENG-A", "ENG-B"):
        engagement = Engagement(id=eid, customer=f"tenant {eid[-1]}", created_at=now())
        engagements.create(engagement)
        from harch_core.domain.engagement import fixture_lab_scope

        engagements.authorize_scope(eid, fixture_lab_scope(eid, "meridian.local", 8999))

    from harch_core.storage.finding_repo import FindingRepository

    findings = FindingRepository(db)
    for eid in ("ENG-A", "ENG-B"):
        f = Finding(
            id=f"FND-{eid[-1]}", engagement_id=eid, first_run_id="RUN-X",
            signature_key=f"sig-{eid[-1]}", title=f"finding on {eid}",
            severity=Severity.HIGH, created_at=now(),
            evidence_refs=[EvidenceRef(label="the proof", blob_sha256="0" * 64,
                                       chain_entry_hash="1" * 64)],
        )
        findings.raise_candidate(f)

    access = AccessRepository(db)
    operator = access.create_principal("operator", "harch-operator")
    op_token, _ = access.issue_token(operator["id"], ["operate:all"])
    tokens = {}
    for eid in ("ENG-A", "ENG-B"):
        principal = access.create_principal("customer", f"customer-{eid[-1]}", eid)
        secret, _ = access.issue_token(principal["id"], CUSTOMER_PERMS, eid)
        tokens[eid] = secret
    return {"app": create_app.__wrapped__ if False else None,
            "db": db, "op_token": op_token, "token_a": tokens["ENG-A"],
            "token_b": tokens["ENG-B"]}


def _client(app):
    return TestClient(app)


def test_customer_reads_own_engagement_only(two_tenants):
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    # own engagement: 200
    r = client.get("/v1/engagements/ENG-A", headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 200
    assert r.json()["id"] == "ENG-A"
    # the other engagement: refused — 403, no existence oracle beyond that
    r = client.get("/v1/engagements/ENG-B", headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 403
    # operator: both
    r = client.get("/v1/engagements/ENG-B", headers={"authorization": f"Bearer {two_tenants['op_token']}"})
    assert r.status_code == 200


def test_customer_lists_only_own_findings(two_tenants):
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    r = client.get("/v1/engagements/ENG-A/findings",
                   headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 200
    assert [f["id"] for f in r.json()] == ["FND-A"]
    r = client.get("/v1/engagements/ENG-B/findings",
                   headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 403


def test_cross_tenant_export_is_refused(two_tenants):
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    r = client.get("/v1/engagements/ENG-B/export/json",
                   headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 403
    r = client.get("/v1/engagements/ENG-A/export/json",
                   headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 200


def test_cross_tenant_attestation_is_refused(two_tenants):
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    r = client.get("/v1/engagements/ENG-B/attestation",
                   headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 403


def test_cross_tenant_evidence_verify_is_refused(two_tenants):
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    r = client.get("/v1/engagements/ENG-B/evidence/verify",
                   headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 403
    r = client.get("/v1/engagements/ENG-A/evidence/verify",
                   headers={"authorization": f"Bearer {two_tenants['token_a']}"})
    assert r.status_code == 200
    assert r.json()["ok"] is True  # an empty chain verifies trivially


def test_missing_permission_is_refused(two_tenants):
    access = AccessRepository(two_tenants["db"])
    # a customer token WITHOUT export:package
    principal = access.create_principal("customer", "no-export", "ENG-A")
    secret, _ = access.issue_token(principal["id"], ["read:desk"], "ENG-A")
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    r = client.get("/v1/engagements/ENG-A/export/json",
                   headers={"authorization": f"Bearer {secret}"})
    assert r.status_code == 403
    r = client.get("/v1/engagements/ENG-A",
                   headers={"authorization": f"Bearer {secret}"})
    assert r.status_code == 200  # what it does have still works


def test_revoked_token_is_dead(two_tenants):
    access = AccessRepository(two_tenants["db"])
    principal = access.create_principal("customer", "revoked-c", "ENG-A")
    secret, row = access.issue_token(principal["id"], CUSTOMER_PERMS, "ENG-A")
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    r = client.get("/v1/engagements/ENG-A",
                   headers={"authorization": f"Bearer {secret}"})
    assert r.status_code == 200
    access.revoke(row["id"])
    r = client.get("/v1/engagements/ENG-A",
                   headers={"authorization": f"Bearer {secret}"})
    assert r.status_code == 401


def test_no_token_and_garbage_token_are_refused(two_tenants):
    app = create_app(db=_db_path(two_tenants))
    client = _client(app)
    assert client.get("/v1/engagements/ENG-A").status_code == 401
    assert client.get(
        "/v1/engagements/ENG-A", headers={"authorization": "Bearer nope"}
    ).status_code == 401


def _db_path(two_tenants):
    return two_tenants["db"].execute("PRAGMA database_list").fetchone()[2]
