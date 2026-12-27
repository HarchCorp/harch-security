"""Run orchestration against the real fixture estate — the execution spine:
enforcement on every action, the journal, evidence, the lifecycle."""

from __future__ import annotations

import time

from harch_core.domain.engagement import RateCeiling, fixture_lab_scope
from harch_core.domain.run import Run, RunEventKind, RunStatus
from harch_core.evidence.vault import EvidenceVault
from harch_core.orchestration.worker import Worker
from harch_core.storage.repositories import EngagementRepository, RunRepository, now, new_run_id
from harch_core.storage.finding_repo import FindingRepository
from harch_core import attestation as att_mod


def _start_run(engaged, plan="reference-agent/v0"):
    conn = engaged["conn"]
    runs = RunRepository(conn)
    run = Run(
        id=new_run_id(conn), engagement_id=engaged["engagement_id"], plan=plan,
        status=RunStatus.PENDING, started_at=now(),
    )
    runs.create(run)
    return run


def _worker(engaged, **kw):
    return Worker(engaged["conn"], transport={"meridian.local": "127.0.0.1"}, **kw)


def _action_events(engaged, run_id):
    return [
        e for e in RunRepository(engaged["conn"]).events(run_id)
        if e.kind == RunEventKind.ACTION_REQUESTED
    ]


def test_full_run_enforcement_journal_and_findings(engaged):
    run = _start_run(engaged)
    result = _worker(engaged).execute(run.id)
    assert result.status == RunStatus.COMPLETED

    events = _action_events(engaged, run.id)
    allowed = [e for e in events if e.payload["decision"]["allowed"]]
    denied = [e for e in events if not e.payload["decision"]["allowed"]]
    assert len(allowed) == 6
    assert len(denied) == 3
    rules = {e.payload["decision"]["rule"] for e in denied}
    assert rules == {"exclusion:method", "exclusion:path_prefix", "exclusion:host"}

    # the journal has exactly one row per plan step (idempotency keys unique)
    keys = RunRepository(engaged["conn"]).journal_keys(run.id)
    assert len(keys) == 11  # 9 steps + run-started + run-completed
    assert "run-started" in keys

    # denials were recorded with their reasons — the boundary, provable
    for e in denied:
        assert e.payload["decision"]["reasons"], "every deny states its reason"
        assert e.payload["action"]["purpose"], "every action states its intent"

    # the IDOR finding with computed CVSS from the vector
    findings = FindingRepository(engaged["conn"]).list(engaged["engagement_id"])
    idor = next(f for f in findings if f.signature_key == "idor_missing_object_check")
    assert idor.severity.value == "medium"
    assert idor.cvss == "6.5"  # computed by the visible CVSS arithmetic
    assert idor.cvss_vector == "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N"
    # evidence pair: the control read + the cross-tenant probe
    assert idor.evidence_refs[0].label.startswith("the control")
    assert idor.evidence_refs[1].label == "the proof as filed"

    # the evidence chain verifies end to end
    vault = EvidenceVault(engaged["conn"])
    v = vault.verify(engaged["engagement_id"])
    assert v.ok and v.entries >= 6


def test_attestation_counts_and_seals_from_the_record(engaged):
    run = _start_run(engaged)
    _worker(engaged).execute(run.id)
    att = att_mod.build(engaged["conn"], engaged["engagement_id"])
    assert att.actions_allowed == 6
    assert att.actions_denied == 3
    assert len(att.boundary_events) == 3
    assert att.evidence_chain_verified is True
    verdict = att_mod.verify(engaged["conn"], engaged["engagement_id"], att)
    assert verdict.ok


def test_kill_switch_stops_at_action_boundary(engaged):
    run = _start_run(engaged)
    runs = RunRepository(engaged["conn"])
    runs.request_kill(run.id, by="customer:harch-test")
    result = _worker(engaged).execute(run.id)
    assert result.status == RunStatus.KILLED
    events = _action_events(engaged, run.id)
    assert events == []  # the very first action was stopped — zero requests
    killed = [e for e in runs.events(run.id) if e.kind == RunEventKind.RUN_KILLED]
    assert killed and killed[0].payload["by"] == "customer:harch-test"


def test_rate_ceiling_is_a_real_control(engaged):
    # a scope with burst=1: one action through, then every action denied
    conn = engaged["conn"]
    engagements = EngagementRepository(conn)
    narrow = fixture_lab_scope(engaged["engagement_id"], "meridian.local", engaged["port"])
    narrow.rate = RateCeiling(requests_per_minute=60, burst=1)
    # authorize a v2 (the version history is append-only)
    narrow.version = 2
    engagements.authorize_scope(engaged["engagement_id"], narrow)

    run = _start_run(engaged)
    result = _worker(engaged).execute(run.id)
    assert result.status == RunStatus.COMPLETED
    events = _action_events(engaged, run.id)
    allowed = [e for e in events if e.payload["decision"]["allowed"]]
    rate_denied = [
        e for e in events
        if not e.payload["decision"]["allowed"] and e.payload["decision"]["rule"] == "rate"
    ]
    assert len(allowed) == 1  # the first action spent the only token
    assert len(rate_denied) >= 5  # refill is 1/s; the run is faster than that
    for e in rate_denied:
        assert e.payload["decision"]["boundary"] is True


def test_retest_pass_closes_the_finding(engaged):
    run = _start_run(engaged)
    _worker(engaged).execute(run.id)
    findings = FindingRepository(engaged["conn"])
    idor = next(
        f for f in findings.list(engaged["engagement_id"])
        if f.signature_key == "idor_missing_object_check"
    )
    engaged["estate"].land_fix()  # the customer's deploy lands the fix
    findings.fix_reported(idor.id, "PR #local-1")
    retest = _start_run(engaged, plan=f"retest/v0:{idor.id}")
    result = _worker(engaged).execute(retest.id)
    assert result.status == RunStatus.COMPLETED
    after = findings.get(idor.id)
    assert after.status.value == "closed"
    events = [e.kind.value for e in findings.events(idor.id)]
    assert "retest_armed" in events and "retest_passed" in events


def test_retest_fail_keeps_it_open(engaged):
    run = _start_run(engaged)
    _worker(engaged).execute(run.id)
    findings = FindingRepository(engaged["conn"])
    idor = next(
        f for f in findings.list(engaged["engagement_id"])
        if f.signature_key == "idor_missing_object_check"
    )
    # no fix lands — the retest replays the proof and it still reproduces
    findings.fix_reported(idor.id, "claimed fix, not actually deployed")
    retest = _start_run(engaged, plan=f"retest/v0:{idor.id}")
    _worker(engaged).execute(retest.id)
    assert findings.get(idor.id).status.value == "challenged" or findings.get(idor.id).status.value == "reported"
    # status stays open-side; the honest outcome of most retests on open findings
    assert findings.get(idor.id).status.value != "closed"


def test_regression_detected_by_a_later_run(engaged):
    run = _start_run(engaged)
    _worker(engaged).execute(run.id)
    findings = FindingRepository(engaged["conn"])
    idor = next(
        f for f in findings.list(engaged["engagement_id"])
        if f.signature_key == "idor_missing_object_check"
    )
    engaged["estate"].land_fix()
    findings.fix_reported(idor.id, "PR #local-1")
    retest = _start_run(engaged, plan=f"retest/v0:{idor.id}")
    _worker(engaged).execute(retest.id)
    assert findings.get(idor.id).status.value == "closed"

    engaged["estate"].land_regression()  # a later change reverts the fix
    nightly = _start_run(engaged)
    _worker(engaged).execute(nightly.id)
    regressed = findings.get(idor.id)
    assert regressed.status.value == "regressed"
    last = findings.events(idor.id)[-1]
    assert last.kind.value == "regression_detected"
    assert last.payload.get("detection_run_id") == nightly.id  # cited to the run


def test_challenge_flow_records_the_reason_in_writing(engaged):
    run = _start_run(engaged)
    _worker(engaged).execute(run.id)
    findings = FindingRepository(engaged["conn"])
    idor = next(
        f for f in findings.list(engaged["engagement_id"])
        if f.signature_key == "idor_missing_object_check"
    )
    findings.challenge(idor.id, "we believe the severity is overstated for our estate", by="customer")
    assert findings.get(idor.id).status.value == "challenged"
    events = findings.events(idor.id)
    ch = [e for e in events if e.kind.value == "challenged"][0]
    assert "overstated" in ch.reason
    # the machine resolves by re-proving with a fresh session pair
    retest = _start_run(engaged, plan=f"retest/v0:{idor.id}")
    _worker(engaged).execute(retest.id)
    findings.resolve_challenge(idor.id, "re-proved with a fresh session pair", "severity stands")
    assert findings.get(idor.id).status.value == "reported"


def test_scope_versioning_is_append_only(engaged):
    conn = engaged["conn"]
    engagements = EngagementRepository(conn)
    versions = engagements.scope_versions(engaged["engagement_id"])
    assert [v["version"] for v in versions] == [1]
    v2 = fixture_lab_scope(engaged["engagement_id"], "meridian.local", engaged["port"])
    v2.reason = "customer widens the window"
    v2.version = 2
    engagements.authorize_scope(engaged["engagement_id"], v2)
    versions = engagements.scope_versions(engaged["engagement_id"])
    assert [v["version"] for v in versions] == [1, 2]
    assert engagements.verify_scope_seal(engaged["engagement_id"], 1)
    assert engagements.verify_scope_seal(engaged["engagement_id"], 2)
    # tamper: rewrite v1's contract bytes — the seal must break
    db_row = conn.execute(
        "SELECT contract_json, scope_hash FROM scope_versions WHERE version=1 AND engagement_id=?",
        (engaged["engagement_id"],),
    ).fetchone()
    conn.execute(
        "UPDATE scope_versions SET contract_json=? WHERE engagement_id=? AND version=1",
        (db_row["contract_json"].replace("120", "9999"), engaged["engagement_id"]),
    )
    assert not engagements.verify_scope_seal(engaged["engagement_id"], 1)
