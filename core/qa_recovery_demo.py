"""QA evidence script — the kill -9 story, told explicitly.

Boots the fixture, starts a real worker subprocess, SIGKILLs it mid-run,
waits for the lease to expire, recovers from the journal, and proves the
result: exactly-once journal, verifying chains, the findings filed.
"""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path

CORE = Path(__file__).resolve().parent
sys.path.insert(0, str(CORE))

from harch_core.domain.engagement import Engagement, fixture_lab_scope
from harch_core.domain.run import Run, RunEventKind, RunStatus
from harch_core.fixtures.meridian_local import FixtureEstate
from harch_core.orchestration.worker import recover, scan_stalled
from harch_core.storage.db import connect
from harch_core.storage.finding_repo import FindingRepository
from harch_core.storage.repositories import (
    EngagementRepository, RunRepository, now, new_engagement_id, new_run_id,
)

DB = CORE / "var" / "harch.db"


def main() -> int:
    for suffix in ("", "-wal", "-shm"):
        try:
            os.remove(str(DB) + suffix)
        except FileNotFoundError:
            pass
    conn = connect(str(DB))

    with FixtureEstate(port=8912) as estate:
        engagements = EngagementRepository(conn)
        engagement = Engagement(id=new_engagement_id(conn), customer="HarchCorp Labs (self)", created_at=now())
        engagements.create(engagement)
        contract = fixture_lab_scope(engagement.id, "meridian.local", estate.port)
        engagements.authorize_scope(engagement.id, contract)
        runs = RunRepository(conn)
        run = Run(
            id=new_run_id(conn), engagement_id=engagement.id,
            plan="reference-agent/v0", status=RunStatus.PENDING, started_at=now(),
        )
        runs.create(run)

        print("== the crash-recovery demonstration ==")
        print(f"engagement {engagement.id} · run {run.id} · worker: a real subprocess")
        proc = subprocess.Popen(
            [sys.executable, str(CORE / "tests" / "recovery_child.py"), str(DB), run.id],
            cwd=str(CORE), env={**os.environ, "HARCH_DB": str(DB), "HARCH_PLATFORM_KEY": "harch-qa-148"},
        )
        deadline = time.time() + 40
        rows = 0
        while time.time() < deadline:
            rows = conn.execute(
                "SELECT COUNT(*) AS c FROM run_events WHERE run_id=? AND kind='action_requested'",
                (run.id,),
            ).fetchone()["c"]
            if rows >= 3:
                break
            time.sleep(0.05)
        print(f"worker committed {rows} steps — killing it with SIGKILL mid-run")
        os.kill(proc.pid, signal.SIGKILL)
        proc.wait()
        print(f"worker process {proc.pid} is dead. No cleanup ran. Committed state:")

        ok, div = runs.verify_journal(run.id)
        print(f"  journal chain re-verifies: {ok}" + (f" ({div})" if div else ""))
        print(f"  run status: {runs.get(run.id).status.value} (orphaned — lease still alive)")

        print("waiting for the lease to expire (the supervisor's honest window)…")
        stalled = []
        deadline = time.time() + 15
        while time.time() < deadline:
            stalled = scan_stalled(conn)
            if run.id in stalled:
                break
            time.sleep(0.5)
        print(f"supervisor marked: {stalled}")

        results = recover(conn, transport={"meridian.local": "127.0.0.1"})
        print(f"recovery: {results}")

        keys = runs.journal_keys(run.id)
        events = runs.events(run.id)
        print(f"journal: {len(keys)} keys · exactly one row per step: {len(keys) == 11}")
        print(f"events include stalled/resumed: "
              f"{RunEventKind.RUN_STALLED in [e.kind for e in events]} / "
              f"{RunEventKind.RUN_RESUMED in [e.kind for e in events]}")

        from harch_core.evidence.vault import EvidenceVault

        v = EvidenceVault(conn).verify(engagement.id)
        print(f"evidence chain: {v.entries} entries · verifies: {v.ok}")

        findings = FindingRepository(conn).list(engagement.id)
        for f in findings:
            print(f"  finding {f.id} [{f.severity.value}] {f.title}")

        print("== a real process died; the platform continued ==")
    return 0


if __name__ == "__main__":
    sys.exit(main())
