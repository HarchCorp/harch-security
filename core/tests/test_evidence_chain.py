"""The evidence chain — tamper detection proven as an attack (ADR-C3).

Filing, verification, dedup; then three tamper attacks launched directly
against the database (mutation, deletion, reordering) — each must be
caught, with the divergence named. The run journal gets the same treatment.
"""

from __future__ import annotations

import json

from harch_core.domain.canonical import canonical_sha256


def _engagement_row(db, engagement_id="ENG-1"):
    """The evidence log is FK-bound to the engagement — tests create it."""
    db.execute(
        "INSERT INTO engagements (id, customer, status, created_at)"
        " VALUES (?,?, 'draft', 1)",
        (engagement_id, "test customer"),
    )
from harch_core.evidence.vault import EvidenceVault
from harch_core.domain.run import RunEventKind, RunStatus, Run
from harch_core.storage.repositories import RunRepository


def _record(engagement_id: str, run_id: str, step: str, marker: str) -> dict:
    return {
        "engagement_id": engagement_id,
        "run_id": run_id,
        "step_key": step,
        "action": {"host": "meridian.local", "method": "GET", "path": "/x", "purpose": marker},
        "decision": {"allowed": True, "rule": None, "reasons": ["authorized by scope"],
                     "boundary": False, "scope_hash": "ab" * 32, "checked_at": 1},
        "request": {"method": "GET", "path": "/x", "headers": {}, "purpose": marker},
        "response": {"status": 200, "headers": {}, "body_excerpt": marker, "elapsed_ms": 12},
        "captured_at": 1_700_000_000,
    }


def test_filing_and_verification(db):
    _engagement_row(db)
    vault = EvidenceVault(db)
    r1 = vault.filing(_record("ENG-1", "RUN-1", "s1", "alpha"), "ENG-1")
    r2 = vault.filing(_record("ENG-1", "RUN-1", "s2", "beta"), "ENG-1")
    assert r1.seq == 1 and r2.seq == 2
    v = vault.verify("ENG-1")
    assert v.ok and v.entries == 2 and v.head == r2.entry_hash


def test_same_blob_dedupes_content_new_entry(db):
    _engagement_row(db)
    vault = EvidenceVault(db)
    r1 = vault.filing(_record("ENG-1", "RUN-1", "s1", "same"), "ENG-1")
    r2 = vault.filing(_record("ENG-1", "RUN-1", "s1", "same"), "ENG-1")
    assert r1.blob_sha256 == r2.blob_sha256  # content-addressed identity
    assert r1.seq != r2.seq  # but the chain records both real filings
    assert vault.verify("ENG-1").ok


def test_tamper_attack_mutated_blob(db):
    _engagement_row(db)
    vault = EvidenceVault(db)
    vault.filing(_record("ENG-1", "RUN-1", "s1", "alpha"), "ENG-1")
    vault.filing(_record("ENG-1", "RUN-1", "s2", "beta"), "ENG-1")
    # attack: rewrite the blob's stored content
    row = db.execute("SELECT blob_sha256 FROM evidence_log ORDER BY seq LIMIT 1").fetchone()
    db.execute(
        "UPDATE evidence_blobs SET canonical_json=? WHERE sha256=?",
        (json.dumps({**_record("ENG-1", "RUN-1", "s1", "alpha-REWRITTEN")}, sort_keys=True),
         row["blob_sha256"]),
    )
    v = vault.verify("ENG-1")
    assert not v.ok
    assert "blob content does not match its hash" in v.first_divergence


def test_tamper_attack_deleted_entry(db):
    _engagement_row(db)
    vault = EvidenceVault(db)
    vault.filing(_record("ENG-1", "RUN-1", "s1", "alpha"), "ENG-1")
    vault.filing(_record("ENG-1", "RUN-1", "s2", "beta"), "ENG-1")
    vault.filing(_record("ENG-1", "RUN-1", "s3", "gamma"), "ENG-1")
    # attack: remove the middle entry from the append-only log
    db.execute("DELETE FROM evidence_log WHERE seq=2")
    v = vault.verify("ENG-1")
    assert not v.ok
    assert "prev_hash breaks the chain" in v.first_divergence


def test_tamper_attack_reordered_entries(db):
    _engagement_row(db)
    vault = EvidenceVault(db)
    vault.filing(_record("ENG-1", "RUN-1", "s1", "alpha"), "ENG-1")
    vault.filing(_record("ENG-1", "RUN-1", "s2", "beta"), "ENG-1")
    # attack: swap the two entries' hashes — a reorder with edits
    rows = db.execute("SELECT seq, prev_hash, entry_hash FROM evidence_log ORDER BY seq").fetchall()
    db.execute(
        "UPDATE evidence_log SET entry_hash=? WHERE seq=1", (rows[1]["entry_hash"],)
    )
    v = vault.verify("ENG-1")
    assert not v.ok


def test_tamper_attack_forged_entry_hash(db):
    _engagement_row(db)
    vault = EvidenceVault(db)
    vault.filing(_record("ENG-1", "RUN-1", "s1", "alpha"), "ENG-1")
    db.execute(
        "UPDATE evidence_log SET entry_hash=? WHERE seq=1", ("f" * 64,)
    )
    v = vault.verify("ENG-1")
    assert not v.ok
    assert "entry hash does not cover the row" in v.first_divergence


def test_credentials_are_redacted_at_capture_time(db):
    from harch_core.evidence.vault import build_record
    from harch_core.domain.run import Action, Decision
    from harch_core.domain.engagement import DataHandling

    action = Action(
        run_id="RUN-1", host="h", port=1, method="GET", path="/x",
        headers={"authorization": "Bearer secret-token", "accept": "*/*"},
        purpose="p", step_key="s",
    )
    decision = Decision(
        allowed=True, rule=None, reasons=["authorized by scope"], boundary=False,
        scope_hash="0" * 64, checked_at=1,
    )
    record = build_record(
        engagement_id="E", run_id="RUN-1", step_key="s", action=action, decision=decision,
        response_status=200, response_reason="OK", response_headers={"set-cookie": "sid=secret"},
        body_excerpt="body", elapsed_ms=5, captured_at=1, data_handling=DataHandling(),
    )
    assert record["request"]["headers"]["authorization"] == "REDACTED"
    assert record["request"]["headers"]["accept"] == "*/*"
    assert record["response"]["headers"]["set-cookie"] == "REDACTED"
    assert "secret" not in json.dumps(record)


def test_run_journal_is_hash_chained_and_tamper_detected(db):
    _engagement_row(db)
    runs = RunRepository(db)
    runs.create(Run(id="RUN-1", engagement_id="ENG-1", plan="reference-agent/v0"))
    runs.append_event("RUN-1", RunEventKind.RUN_STARTED, {"a": 1}, idempotency_key="run-started")
    runs.append_event("RUN-1", RunEventKind.ACTION_REQUESTED, {"b": 2}, idempotency_key="s1")
    ok, div = runs.verify_journal("RUN-1")
    assert ok and div is None
    # attack: rewrite a payload after the fact
    row = db.execute("SELECT seq, payload FROM run_events WHERE idempotency_key='s1'").fetchone()
    db.execute(
        "UPDATE run_events SET payload=? WHERE seq=?",
        (json.dumps({"b": "tampered"}, sort_keys=True), row["seq"]),
    )
    ok, div = runs.verify_journal("RUN-1")
    assert not ok
    assert "hash does not cover the row" in div


def test_journal_idempotency_returns_existing_row(db):
    _engagement_row(db)
    runs = RunRepository(db)
    runs.create(Run(id="RUN-1", engagement_id="ENG-1", plan="reference-agent/v0"))
    first = runs.append_event("RUN-1", RunEventKind.RUN_STARTED, {"a": 1}, idempotency_key="run-started")
    again = runs.append_event("RUN-1", RunEventKind.RUN_STARTED, {"a": "DIFFERENT"}, idempotency_key="run-started")
    assert first.hash == again.hash  # replay never re-writes history
    assert len(runs.events("RUN-1")) == 1
