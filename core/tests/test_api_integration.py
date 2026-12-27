"""The API integration — a full engagement over real HTTP: engagement,
scope, run, findings, challenge, retest, exports, attestation, recovery.
The OpenAPI schema is captured as the contract artifact (the thing the
engagement desk will eventually be wired to)."""

from __future__ import annotations

import json
import time

import pytest
from starlette.testclient import TestClient

from harch_core.access.tokens import AccessRepository
from harch_core.api.app import create_app
from harch_core.domain.engagement import Engagement
from harch_core.storage.repositories import EngagementRepository, now

CUSTOMER_PERMS = ["read:desk", "read:evidence", "export:package", "run:kill",
                  "finding:challenge", "finding:retest"]


def _db_path(db):
    return db.execute("PRAGMA database_list").fetchone()[2]


@pytest.fixture()
def api(estate, db):
    app = create_app(
        db=_db_path(db), transport={"meridian.local": "127.0.0.1"},
        fixture_port=estate.port,
    )
    engagements = EngagementRepository(db)
    engagement = Engagement(id="ENG-API", customer="HarchCorp Labs (self)", created_at=now())
    engagements.create(engagement)

    access = AccessRepository(db)
    operator = access.create_principal("operator", "harch-operator")
    op_token, _ = access.issue_token(operator["id"], ["operate:all"])
    customer = access.create_principal("customer", "labs-customer", "ENG-API")
    cust_token, _ = access.issue_token(customer["id"], CUSTOMER_PERMS, "ENG-API")
    return {
        "client": TestClient(app),
        "op": {"authorization": f"Bearer {op_token}"},
        "cust": {"authorization": f"Bearer {cust_token}"},
        "engagement_id": "ENG-API",
        "estate": estate,
        "db": db,
    }


def _wait_run(api, run_id, timeout=60):
    deadline = time.time() + timeout
    while time.time() < deadline:
        r = api["client"].get(
            f"/v1/runs/{run_id}?engagement_id={api['engagement_id']}",
            headers=api["cust"],
        )
        if r.status_code == 200 and r.json()["status"] in ("completed", "failed", "killed"):
            return r.json()
        time.sleep(0.1)
    raise AssertionError(f"run {run_id} never finished")


def test_full_engagement_over_http(api):
    client = api["client"]

    # the operator defines and authorizes the engagement
    r = client.put(f"/v1/engagements/{api['engagement_id']}/scope", headers=api["op"])
    assert r.status_code == 200
    scope_receipt = r.json()
    assert len(scope_receipt["scope_hash"]) == 64

    # the run starts and completes; every action was checked
    r = client.post(f"/v1/engagements/{api['engagement_id']}/runs", headers=api["op"])
    assert r.status_code == 200
    run_id = r.json()["run_id"]
    finished = _wait_run(api, run_id)
    assert finished["status"] == "completed"

    r = client.get(f"/v1/runs/{run_id}/events?engagement_id={api['engagement_id']}", headers=api["cust"])
    events = r.json()
    kinds = [e["kind"] for e in events]
    assert kinds.count("action_requested") == 9
    denied = [e for e in events if e["kind"] == "action_requested"
              and not e["payload"]["decision"]["allowed"]]
    assert len(denied) == 3  # the boundary, on the record

    # the customer reads the findings queue
    r = client.get(f"/v1/engagements/{api['engagement_id']}/findings", headers=api["cust"])
    findings = r.json()
    assert len(findings) == 3
    idor = next(f for f in findings if f["signature_key"] == "idor_missing_object_check")
    assert idor["cvss"] == "6.5"
    assert idor["evidence_refs"][0]["label"].startswith("the control")

    # the evidence chain verifies through the API
    r = client.get(f"/v1/engagements/{api['engagement_id']}/evidence/verify", headers=api["cust"])
    assert r.status_code == 200 and r.json()["ok"] is True

    # the customer challenges a severity in writing
    r = client.post(
        f"/v1/findings/{idor['id']}/challenge?engagement_id={api['engagement_id']}",
        json={"reason": "the endpoint is internal-only; impact is contained"},
        headers=api["cust"],
    )
    assert r.status_code == 200
    r = client.get(f"/v1/findings/{idor['id']}?engagement_id={api['engagement_id']}", headers=api["cust"])
    assert r.json()["finding"]["status"] == "challenged"
    events = r.json()["events"]
    assert any("internal-only" in e["reason"] for e in events)  # the reason, in writing

    # the fix lands; the retest replays the proof and closes it
    api["estate"].land_fix()
    r = client.post(f"/v1/findings/{idor['id']}/retest?engagement_id={api['engagement_id']}", headers=api["cust"])
    assert r.status_code == 200
    retest_run = r.json()["run_id"]
    finished = _wait_run(api, retest_run)
    assert finished["status"] == "completed"
    r = client.get(f"/v1/findings/{idor['id']}?engagement_id={api['engagement_id']}", headers=api["cust"])
    assert r.json()["finding"]["status"] == "closed"
    kinds = [e["kind"] for e in r.json()["events"]]
    assert "fix_reported" in kinds and "retest_armed" in kinds and "retest_passed" in kinds

    # the attestation, sealed, through the API
    r = client.get(f"/v1/engagements/{api['engagement_id']}/attestation", headers=api["cust"])
    att = r.json()
    assert att["evidence_chain_verified"] is True
    assert att["actions_denied"] == 6  # 2 runs × 3 denials each
    assert att["findings"]["closed"] == 1

    # the exports in all three registers
    r = client.get(f"/v1/engagements/{api['engagement_id']}/export/json", headers=api["cust"])
    assert r.status_code == 200
    package = json.loads(r.text)
    assert package["format"] == "harch-evidence-package/1.0"
    assert package["attestation"]["integrity"]
    r = client.get(f"/v1/engagements/{api['engagement_id']}/export/csv", headers=api["cust"])
    assert r.status_code == 200
    assert r.text.splitlines()[0].startswith("id,title,severity")
    r = client.get(f"/v1/engagements/{api['engagement_id']}/export/md", headers=api["cust"])
    assert r.status_code == 200
    assert "Evidence package" in r.text

    # health
    assert client.get("/healthz").json()["ok"] is True


def test_kill_switch_over_http(api):
    client = api["client"]
    r = client.put(f"/v1/engagements/{api['engagement_id']}/scope", headers=api["op"])
    assert r.status_code == 200
    r = client.post(f"/v1/engagements/{api['engagement_id']}/runs", headers=api["op"])
    run_id = r.json()["run_id"]
    # the customer pulls the stop control — the run is racing, but the kill
    # must either stop it mid-flight or be reported honestly as too late
    r = client.post(f"/v1/runs/{run_id}/kill?engagement_id={api['engagement_id']}", headers=api["cust"])
    assert r.status_code in (200, 409)
    finished = _wait_run(api, run_id)
    assert finished["status"] in ("killed", "completed")
    if finished["status"] == "killed":
        events = client.get(
            f"/v1/runs/{run_id}/events?engagement_id={api['engagement_id']}", headers=api["cust"]
        ).json()
        assert any(e["kind"] == "run_killed" for e in events)


def test_the_openapi_contract_is_captured(api, tmp_path):
    """The OpenAPI schema is the integration contract artifact — the surface
    a future desk wiring consumes."""
    r = api["client"].get("/openapi.json")
    assert r.status_code == 200
    spec = r.json()
    assert spec["info"]["title"] == "harch-core"
    paths = set(spec["paths"])
    for expected in (
        "/v1/engagements", "/v1/engagements/{engagement_id}/scope",
        "/v1/engagements/{engagement_id}/runs", "/v1/runs/{run_id}/kill",
        "/v1/engagements/{engagement_id}/findings",
        "/v1/findings/{finding_id}/challenge", "/v1/findings/{finding_id}/retest",
        "/v1/engagements/{engagement_id}/attestation",
        "/v1/engagements/{engagement_id}/export/{fmt}",
        "/v1/engagements/{engagement_id}/evidence/verify", "/v1/recover",
    ):
        assert expected in paths, f"missing contract path {expected}"
    out = tmp_path / "openapi.json"
    out.write_text(json.dumps(spec, indent=2, sort_keys=True))
    assert out.stat().st_size > 4000
