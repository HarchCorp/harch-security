"""Crash recovery — kill -9 the worker mid-run, then recover (ADR-C2 §4).

This is the founder's "the ability to recover and continue when processes
fail" requirement, executed for real: a real worker process, really
killed, on a real store, against the real fixture estate. The recovery
command marks the run stalled (lease expiry), replays the journal,
resumes the plan — and the run completes with exactly one journal row per
step, a verifying journal, a verifying evidence chain, and the findings
the interrupted run was about to file.
"""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from harch_core.domain.run import Run, RunEventKind, RunStatus
from harch_core.evidence.vault import EvidenceVault
from harch_core.orchestration.worker import recover, scan_stalled
from harch_core.storage.finding_repo import FindingRepository
from harch_core.storage.repositories import RunRepository, now, new_run_id

CORE_ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture()
def crashed_run(engaged):
    """The engagement whose worker was SIGKILLed mid-run."""
    conn = engaged["conn"]
    runs = RunRepository(conn)
    run = Run(
        id=new_run_id(conn), engagement_id=engaged["engagement_id"],
        plan="reference-agent/v0", status=RunStatus.PENDING, started_at=now(),
    )
    runs.create(run)

    env = {**os.environ, "HARCH_DB": "", "PYTHONPATH": str(CORE_ROOT)}
    from harch_core.storage.db import DEFAULT_DB

    db_path = str(DEFAULT_DB)
    # use the same on-disk store the test connection has (tmp path):
    db_path = conn.execute("PRAGMA database_list").fetchone()[2]
    env["HARCH_DB"] = db_path

    proc = subprocess.Popen(
        [sys.executable, str(Path(__file__).parent / "recovery_child.py"), db_path, run.id],
        cwd=str(CORE_ROOT), env=env,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
    # wait until at least 3 step rows are committed (the run is truly in flight)
    deadline = time.time() + 40
    while time.time() < deadline:
        rows = conn.execute(
            "SELECT COUNT(*) AS c FROM run_events WHERE run_id=? AND kind='action_requested'",
            (run.id,),
        ).fetchone()["c"]
        if rows >= 3:
            break
        if proc.poll() is not None:
            raise AssertionError(f"child finished too early: {proc.stdout.read()}")
        time.sleep(0.05)
    else:
        proc.kill()
        raise AssertionError("child never reached step 3")

    # the kill: SIGKILL — no cleanup, no handler, the process is gone
    os.kill(proc.pid, signal.SIGKILL)
    proc.wait()
    yield {"run": run, "db_path": db_path, "pid": proc.pid}


def test_kill9_then_recover_completes_with_exactly_once_journal(crashed_run, engaged):
    conn = engaged["conn"]
    run = crashed_run["run"]

    # the run is orphaned 'running' with a dead worker — the lease must now
    # expire (the supervisor's honest window: no guessing, just the lease)
    assert RunRepository(conn).get(run.id).status == RunStatus.RUNNING
    stalled = []
    deadline = time.time() + 15
    while time.time() < deadline:
        stalled = scan_stalled(conn)
        if run.id in stalled:
            break
        time.sleep(0.5)
    assert run.id in stalled, "the lease never expired after the worker died"

    results = recover(conn, transport={"meridian.local": "127.0.0.1"})
    assert results and results[0]["status"] == "completed"

    # exactly once: one journal row per plan step — the UNIQUE constraint
    # enforces it; the count proves the resumed run finished the plan
    runs = RunRepository(conn)
    keys = runs.journal_keys(run.id)
    assert "run-completed" in keys
    assert len(keys) == 11  # 9 steps + run-started + run-completed
    step_keys = [k for k in keys if k not in ("run-started", "run-completed")]
    assert len(step_keys) == 9

    # the journal chain re-verifies from the rows
    ok, div = runs.verify_journal(run.id)
    assert ok, div

    # the resume is on the record
    kinds = [e.kind for e in runs.events(run.id)]
    assert RunEventKind.RUN_STALLED in kinds
    assert RunEventKind.RUN_RESUMED in kinds

    # the evidence chain verifies; every allowed step filed evidence
    vault = EvidenceVault(conn)
    verification = vault.verify(engaged["engagement_id"])
    assert verification.ok
    assert verification.entries >= 6  # six allowed steps (a re-issued
    # interrupted step may add a real, recorded request)

    # the findings the interrupted run was filing — all there
    findings = FindingRepository(conn).list(engaged["engagement_id"])
    signatures = {f.signature_key for f in findings}
    assert "idor_missing_object_check" in signatures
    assert "reflected_query_unencoded" in signatures
    assert "verbose_server_banner" in signatures


def test_kill9_left_no_corruption_before_recovery(crashed_run, engaged):
    """The moment after the crash, before any recovery: committed state is
    already consistent — the journal chain verifies, the evidence chain
    verifies. A crash never corrupts what was committed."""
    conn = engaged["conn"]
    runs = RunRepository(conn)
    ok, div = runs.verify_journal(crashed_run["run"].id)
    assert ok, div
    vault = EvidenceVault(conn)
    v = vault.verify(engaged["engagement_id"])
    assert v.ok
    # the worker is gone but its lease is still nominally alive — that is
    # exactly the window the supervisor exists to close
    assert runs.get(crashed_run["run"].id).status == RunStatus.RUNNING
