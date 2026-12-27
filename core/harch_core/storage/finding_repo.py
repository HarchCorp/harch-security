"""Finding repository — the lifecycle's state transitions, all on the record."""

from __future__ import annotations

import json

from ..domain.finding import EvidenceRef, Finding, FindingEvent, FindingEventKind, FindingStatus, Severity
from .errors import NotFound
from .repositories import now


class FindingRepository:
    def __init__(self, conn, tenant: str | None = None):
        self.conn = conn
        self.tenant = tenant

    def _from_row(self, row) -> Finding:
        return Finding(
            id=row["id"], engagement_id=row["engagement_id"],
            first_run_id=row["first_run_id"], signature_key=row["signature_key"],
            title=row["title"], severity=Severity(row["severity"]), cwe=row["cwe"],
            cvss=row["cvss"], cvss_vector=row["cvss_vector"],
            endpoint=row["endpoint"], component=row["component"],
            status=FindingStatus(row["status"]),
            evidence_refs=[EvidenceRef(**e) for e in json.loads(row["evidence_refs"])],
            remediation=row["remediation"], created_at=row["created_at"],
            closed_at=row["closed_at"],
        )

    def _finding_row(self, finding_id: str):
        row = self.conn.execute(
            "SELECT * FROM findings WHERE id=?", (finding_id,)
        ).fetchone()
        if not row:
            raise NotFound(f"finding {finding_id}")
        if self.tenant is not None and row["engagement_id"] != self.tenant:
            raise NotFound(f"finding {finding_id}")
        return row

    def raise_candidate(
        self, finding: Finding, actor: str = "machine", reason: str = "signature fired on evidence"
    ) -> Finding:
        """A new candidate from a detection. One finding per signature per
        engagement (UNIQUE index): the second sighting is an event, not a row."""
        existing = self.conn.execute(
            "SELECT id FROM findings WHERE engagement_id=? AND signature_key=?",
            (finding.engagement_id, finding.signature_key),
        ).fetchone()
        if existing:
            return self.get(existing["id"])
        self.conn.execute(
            "INSERT INTO findings (id, engagement_id, first_run_id, signature_key, title,"
            " severity, cwe, cvss, cvss_vector, endpoint, component, status, evidence_refs,"
            " remediation, created_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (finding.id, finding.engagement_id, finding.first_run_id,
             finding.signature_key, finding.title, finding.severity.value, finding.cwe,
             finding.cvss, finding.cvss_vector, finding.endpoint, finding.component,
             finding.status.value, json.dumps([e.model_dump() for e in finding.evidence_refs]),
             finding.remediation, finding.created_at),
        )
        self.append_event(
            finding.id, FindingEventKind.CANDIDATE_RAISED, actor, reason,
            {"run_id": finding.first_run_id, "severity": finding.severity.value},
        )
        return finding

    def add_evidence_ref(self, finding_id: str, ref: EvidenceRef) -> None:
        row = self._finding_row(finding_id)
        refs = json.loads(row["evidence_refs"])
        refs.append(ref.model_dump())
        self.conn.execute(
            "UPDATE findings SET evidence_refs=? WHERE id=?",
            (json.dumps(refs), finding_id),
        )

    def get(self, finding_id: str) -> Finding:
        return self._from_row(self._finding_row(finding_id))

    def list(self, engagement_id: str | None = None, include_dropped: bool = True) -> list[Finding]:
        eng = engagement_id or self.tenant
        sql = "SELECT * FROM findings"
        args: tuple = ()
        if eng:
            sql += " WHERE engagement_id=?"
            args = (eng,)
        if not include_dropped:
            sql += (" AND" if eng else " WHERE") + " status != 'dropped'"
        sql += " ORDER BY created_at, id"
        return [self._from_row(r) for r in self.conn.execute(sql, args)]

    def append_event(
        self, finding_id: str, kind: FindingEventKind, actor: str, reason: str,
        payload: dict | None = None,
    ) -> FindingEvent:
        seq = self.conn.execute(
            "SELECT COALESCE(MAX(seq),0)+1 AS s FROM finding_events"
        ).fetchone()["s"]
        self.conn.execute(
            "INSERT INTO finding_events (seq, finding_id, ts, kind, actor, reason, payload)"
            " VALUES (?,?,?,?,?,?,?)",
            (seq, finding_id, now(), kind.value, actor, reason,
             json.dumps(payload or {}, sort_keys=True)),
        )
        return FindingEvent(
            seq=seq, finding_id=finding_id, ts=now(), kind=kind, actor=actor,
            reason=reason, payload=payload or {},
        )

    def set_status(self, finding_id: str, status: FindingStatus, closed_at: int | None = None) -> None:
        self.conn.execute(
            "UPDATE findings SET status=?, closed_at=? WHERE id=?",
            (status.value, closed_at, finding_id),
        )

    def report(self, finding_id: str, actor: str = "machine") -> None:
        self.set_status(finding_id, FindingStatus.REPORTED)
        self.append_event(finding_id, FindingEventKind.REPORTED, actor, "candidate filed to the customer queue")

    def challenge(self, finding_id: str, reason: str, by: str = "customer") -> None:
        self.set_status(finding_id, FindingStatus.CHALLENGED)
        self.append_event(
            finding_id, FindingEventKind.CHALLENGED, by,
            f"severity or validity disputed in writing: {reason}",
        )

    def resolve_challenge(self, finding_id: str, verdict: str, reason: str) -> None:
        self.set_status(finding_id, FindingStatus.REPORTED)
        self.append_event(
            finding_id, FindingEventKind.CHALLENGE_RESOLVED, "machine", verdict,
            {"reason": reason},
        )

    def drop(self, finding_id: str, reason: str) -> None:
        self.set_status(finding_id, FindingStatus.DROPPED)
        self.append_event(finding_id, FindingEventKind.DROPPED, "machine", reason)

    def fix_reported(self, finding_id: str, fix_ref: str) -> None:
        self.append_event(
            finding_id, FindingEventKind.FIX_REPORTED, "customer", "fix reported",
            {"fix_ref": fix_ref},
        )
        self.append_event(
            finding_id, FindingEventKind.RETEST_ARMED, "machine",
            "retest armed — standing by default, not requested",
        )

    def close_by_retest(self, finding_id: str, retest_run_id: str) -> None:
        self.set_status(finding_id, FindingStatus.CLOSED, closed_at=now())
        self.append_event(
            finding_id, FindingEventKind.RETEST_PASSED, "machine",
            "the proof was replayed exactly as filed — passed",
            {"retest_run_id": retest_run_id},
        )

    def retest_failed(self, finding_id: str, retest_run_id: str) -> None:
        self.append_event(
            finding_id, FindingEventKind.RETEST_FAILED, "machine",
            "the proof still reproduces — the finding stays open",
            {"retest_run_id": retest_run_id},
        )

    def regress(self, finding_id: str, detection_run_id: str) -> None:
        """A later run detected the signature on a closed finding — reopened,
        cited to the run that caught it."""
        self.set_status(finding_id, FindingStatus.REGRESSED, closed_at=None)
        self.append_event(
            finding_id, FindingEventKind.REGRESSION_DETECTED, "machine",
            "a later run detected the signature again — reopened, cited to the run",
            {"detection_run_id": detection_run_id},
        )

    def events(self, finding_id: str) -> list[FindingEvent]:
        self._finding_row(finding_id)
        return [
            FindingEvent(
                seq=r["seq"], finding_id=r["finding_id"], ts=r["ts"],
                kind=FindingEventKind(r["kind"]), actor=r["actor"],
                reason=r["reason"], payload=json.loads(r["payload"]),
            )
            for r in self.conn.execute(
                "SELECT * FROM finding_events WHERE finding_id=? ORDER BY seq",
                (finding_id,),
            )
        ]
