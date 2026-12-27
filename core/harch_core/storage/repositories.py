"""Repositories — the operational record, with the tenant gate (ADR-C5/C6).

Every engagement-scoped read goes through here; when a repository is
constructed with `tenant=`, its reads are filtered by that engagement and
a row on another engagement is NotFound — the storage-layer isolation the
API relies on in addition to route checks. The journal chain logic lives
here too: appending is transactional, ordered, and hash-chained per run.
"""

from __future__ import annotations

import json
import secrets
import time

from ..domain.canonical import GENESIS_HASH, canonical_json, canonical_sha256, hmac_hex
from ..domain.engagement import Engagement, EngagementStatus, ScopeContract
from ..domain.run import Run, RunEvent, RunEventKind, RunStatus
from .errors import NotFound
from .platform_key import KEY_ID, platform_key


def now() -> int:
    return int(time.time())


# -------------------------------------------------------------- engagement --

class EngagementRepository:
    def __init__(self, conn, tenant: str | None = None):
        self.conn = conn
        self.tenant = tenant

    def _scope_tenant(self, engagement_id: str) -> None:
        if self.tenant is not None and engagement_id != self.tenant:
            raise NotFound(f"engagement {engagement_id}")

    def create(self, engagement: Engagement) -> Engagement:
        self.conn.execute(
            "INSERT INTO engagements (id, customer, status, created_at) VALUES (?,?,?,?)",
            (engagement.id, engagement.customer, engagement.status.value, engagement.created_at),
        )
        return engagement

    def get(self, engagement_id: str) -> Engagement:
        self._scope_tenant(engagement_id)
        row = self.conn.execute(
            "SELECT * FROM engagements WHERE id=?", (engagement_id,)
        ).fetchone()
        if not row:
            raise NotFound(f"engagement {engagement_id}")
        return Engagement(
            id=row["id"],
            customer=row["customer"],
            status=EngagementStatus(row["status"]),
            created_at=row["created_at"],
            authorized_at=row["authorized_at"],
            closed_at=row["closed_at"],
        )

    def list(self) -> list[Engagement]:
        sql = "SELECT * FROM engagements"
        args: tuple = ()
        if self.tenant:
            sql += " WHERE id=?"
            args = (self.tenant,)
        sql += " ORDER BY created_at, id"
        return [self._from_row(r) for r in self.conn.execute(sql, args)]

    def _from_row(self, row) -> Engagement:
        return Engagement(
            id=row["id"], customer=row["customer"],
            status=EngagementStatus(row["status"]),
            created_at=row["created_at"],
            authorized_at=row["authorized_at"], closed_at=row["closed_at"],
        )

    # -- scope: append-only versions, hashed + HMAC-sealed (ADR-C4) --

    def authorize_scope(self, engagement_id: str, contract: ScopeContract) -> dict:
        """Append a scope version and seal it. The engagement must be found;
        the contract's engagement_id must match; versions must increase."""
        self._scope_tenant(engagement_id)
        if contract.engagement_id != engagement_id:
            raise ValueError("contract engagement_id mismatch")
        row = self.conn.execute(
            "SELECT MAX(version) AS v FROM scope_versions WHERE engagement_id=?",
            (engagement_id,),
        ).fetchone()
        next_version = (row["v"] or 0) + 1
        if contract.version != next_version:
            raise ValueError(f"scope version must be {next_version}")
        cjson = canonical_json(contract.contract_dict())
        chash = canonical_sha256(contract.contract_dict())
        seal = hmac_hex(platform_key(), cjson)
        ts = now()
        self.conn.execute("BEGIN IMMEDIATE")
        try:
            self.conn.execute(
                "INSERT INTO scope_versions (engagement_id, version, contract_json,"
                " scope_hash, scope_hmac, reason, created_at) VALUES (?,?,?,?,?,?,?)",
                (engagement_id, contract.version, cjson, chash, seal, contract.reason, ts),
            )
            self.conn.execute(
                "UPDATE engagements SET status='authorized', authorized_at=? WHERE id=?",
                (ts, engagement_id),
            )
            self.conn.execute("COMMIT")
        except Exception:
            self.conn.execute("ROLLBACK")
            raise
        return {"version": contract.version, "scope_hash": chash, "hmac": seal, "sealed_at": ts}

    def current_scope(self, engagement_id: str) -> tuple[ScopeContract, str, str, int]:
        self._scope_tenant(engagement_id)
        row = self.conn.execute(
            "SELECT * FROM scope_versions WHERE engagement_id=? ORDER BY version DESC LIMIT 1",
            (engagement_id,),
        ).fetchone()
        if not row:
            raise NotFound(f"no scope version for {engagement_id}")
        contract = ScopeContract(**json.loads(row["contract_json"]))
        return contract, row["scope_hash"], row["scope_hmac"], row["version"]

    def scope_versions(self, engagement_id: str) -> list[dict]:
        self._scope_tenant(engagement_id)
        return [
            {
                "version": r["version"], "scope_hash": r["scope_hash"],
                "reason": r["reason"], "created_at": r["created_at"],
            }
            for r in self.conn.execute(
                "SELECT * FROM scope_versions WHERE engagement_id=? ORDER BY version",
                (engagement_id,),
            )
        ]

    def verify_scope_seal(self, engagement_id: str, version: int) -> bool:
        row = self.conn.execute(
            "SELECT contract_json, scope_hash, scope_hmac FROM scope_versions"
            " WHERE engagement_id=? AND version=?",
            (engagement_id, version),
        ).fetchone()
        if not row:
            return False
        ok_hash = canonical_sha256(json.loads(row["contract_json"])) == row["scope_hash"]
        ok_seal = hmac_hex(platform_key(), row["contract_json"]) == row["scope_hmac"]
        return ok_hash and ok_seal


# --------------------------------------------------------------------- run --

class RunRepository:
    def __init__(self, conn, tenant: str | None = None):
        self.conn = conn
        self.tenant = tenant

    def _from_row(self, row) -> Run:
        return Run(
            id=row["id"], engagement_id=row["engagement_id"], plan=row["plan"],
            status=RunStatus(row["status"]), started_at=row["started_at"],
            finished_at=row["finished_at"], journal_head=row["journal_head"],
            lease_worker=row["lease_worker"], lease_until=row["lease_until"],
            kill_requested=bool(row["kill_requested"]),
            kill_by=row["kill_by"], kill_at=row["kill_at"],
        )

    def _run_row(self, run_id: str):
        row = self.conn.execute("SELECT * FROM runs WHERE id=?", (run_id,)).fetchone()
        if not row:
            raise NotFound(f"run {run_id}")
        if self.tenant is not None and row["engagement_id"] != self.tenant:
            raise NotFound(f"run {run_id}")
        return row

    def create(self, run: Run) -> Run:
        self.conn.execute(
            "INSERT INTO runs (id, engagement_id, plan, status, started_at) VALUES (?,?,?,?,?)",
            (run.id, run.engagement_id, run.plan, run.status.value, run.started_at),
        )
        return run

    def get(self, run_id: str) -> Run:
        return self._from_row(self._run_row(run_id))

    def list(self, engagement_id: str | None = None) -> list[Run]:
        sql, args = "SELECT * FROM runs", ()
        eng = engagement_id or self.tenant
        if eng:
            sql += " WHERE engagement_id=?"
            args = (eng,)
        sql += " ORDER BY COALESCE(started_at, 0), id"
        return [self._from_row(r) for r in self.conn.execute(sql, args)]

    def acquire_lease(self, run_id: str, worker_id: str, ttl_s: int) -> Run:
        """Take the run (pending/stalled/failed are resumable) under
        BEGIN IMMEDIATE — the single-writer lease (ADR-C2 §5)."""
        self.conn.execute("BEGIN IMMEDIATE")
        try:
            row = self.conn.execute("SELECT * FROM runs WHERE id=?", (run_id,)).fetchone()
            if not row:
                raise NotFound(f"run {run_id}")
            if self.tenant is not None and row["engagement_id"] != self.tenant:
                raise NotFound(f"run {run_id}")
            if row["status"] not in ("pending", "stalled", "failed"):
                raise ValueError(f"run {run_id} is {row['status']} — not resumable")
            until = now() + ttl_s
            self.conn.execute(
                "UPDATE runs SET status='running', lease_worker=?, lease_until=?,"
                " started_at=COALESCE(started_at, ?) WHERE id=?",
                (worker_id, until, now(), run_id),
            )
            self.conn.execute("COMMIT")
        except Exception:
            self.conn.execute("ROLLBACK")
            raise
        return self.get(run_id)

    def renew_lease(self, run_id: str, worker_id: str, ttl_s: int) -> None:
        self.conn.execute(
            "UPDATE runs SET lease_until=? WHERE id=? AND lease_worker=?",
            (now() + ttl_s, run_id, worker_id),
        )

    def finish(self, run_id: str, status: RunStatus, head: str | None) -> Run:
        self.conn.execute(
            "UPDATE runs SET status=?, finished_at=?, journal_head=?, lease_worker=NULL,"
            " lease_until=NULL WHERE id=?",
            (status.value, now(), head, run_id),
        )
        return self.get(run_id)

    def request_kill(self, run_id: str, by: str) -> None:
        self.conn.execute(
            "UPDATE runs SET kill_requested=1, kill_by=?, kill_at=? WHERE id=?",
            (by, now(), run_id),
        )

    def kill_requested(self, run_id: str) -> bool:
        return bool(self._run_row(run_id)["kill_requested"])

    # -- the journal: append-only, hash-chained, idempotent (ADR-C2) --

    def append_event(
        self, run_id: str, kind: RunEventKind, payload: dict,
        idempotency_key: str | None = None, ts: int | None = None,
    ) -> RunEvent:
        """Append one journal row. The hash covers seq, run, ts, kind,
        payload, idempotency_key and the previous row's hash. Idempotency:
        a key already committed returns the existing row (replay-safe)."""
        self.conn.execute("BEGIN IMMEDIATE")
        try:
            if idempotency_key is not None:
                existing = self.conn.execute(
                    "SELECT * FROM run_events WHERE run_id=? AND idempotency_key=?",
                    (run_id, idempotency_key),
                ).fetchone()
                if existing:
                    self.conn.execute("COMMIT")
                    return self._event_from_row(existing)
            prev = self.conn.execute(
                "SELECT hash FROM run_events WHERE run_id=? ORDER BY seq DESC LIMIT 1",
                (run_id,),
            ).fetchone()
            prev_hash = prev["hash"] if prev else GENESIS_HASH
            ts = ts if ts is not None else now()
            seq_row = self.conn.execute(
                "SELECT COALESCE(MAX(seq),0)+1 AS s FROM run_events"
            ).fetchone()
            seq = seq_row["s"]
            payload_json = canonical_json(payload)
            digest = canonical_sha256(
                {
                    "seq": seq, "run_id": run_id, "ts": ts, "kind": kind.value,
                    "payload": payload, "idempotency_key": idempotency_key,
                    "prev_hash": prev_hash,
                }
            )
            self.conn.execute(
                "INSERT INTO run_events (seq, run_id, ts, kind, payload, idempotency_key,"
                " prev_hash, hash) VALUES (?,?,?,?,?,?,?,?)",
                (seq, run_id, ts, kind.value, payload_json, idempotency_key,
                 prev_hash, digest),
            )
            self.conn.execute(
                "UPDATE runs SET journal_head=? WHERE id=?", (digest, run_id)
            )
            self.conn.execute("COMMIT")
            return RunEvent(
                seq=seq, run_id=run_id, ts=ts, kind=kind, payload=payload,
                idempotency_key=idempotency_key, prev_hash=prev_hash, hash=digest,
            )
        except Exception:
            self.conn.execute("ROLLBACK")
            raise

    def events(self, run_id: str) -> list[RunEvent]:
        self._run_row(run_id)  # tenant gate
        return [
            self._event_from_row(r)
            for r in self.conn.execute(
                "SELECT * FROM run_events WHERE run_id=? ORDER BY seq", (run_id,)
            )
        ]

    def journal_keys(self, run_id: str) -> set[str]:
        return {
            r["idempotency_key"]
            for r in self.conn.execute(
                "SELECT idempotency_key FROM run_events WHERE run_id=?"
                " AND idempotency_key IS NOT NULL",
                (run_id,),
            )
        }

    def verify_journal(self, run_id: str) -> tuple[bool, str | None]:
        """Recompute the run's chain from the rows. Returns (ok, first divergence)."""
        prev = GENESIS_HASH
        for r in self.conn.execute(
            "SELECT * FROM run_events WHERE run_id=? ORDER BY seq", (run_id,)
        ):
            digest = canonical_sha256(
                {
                    "seq": r["seq"], "run_id": r["run_id"], "ts": r["ts"],
                    "kind": r["kind"], "payload": json.loads(r["payload"]),
                    "idempotency_key": r["idempotency_key"],
                    "prev_hash": r["prev_hash"],
                }
            )
            if r["prev_hash"] != prev:
                return False, f"seq {r['seq']}: prev_hash breaks the chain"
            if r["hash"] != digest:
                return False, f"seq {r['seq']}: hash does not cover the row"
            prev = r["hash"]
        return True, None

    def _event_from_row(self, r) -> RunEvent:
        return RunEvent(
            seq=r["seq"], run_id=r["run_id"], ts=r["ts"],
            kind=RunEventKind(r["kind"]), payload=json.loads(r["payload"]),
            idempotency_key=r["idempotency_key"], prev_hash=r["prev_hash"],
            hash=r["hash"],
        )

    # -- supervision / recovery (ADR-C2 §4) --

    def stale_runs(self, at_ts: int) -> list[Run]:
        return [
            self._from_row(r)
            for r in self.conn.execute(
                "SELECT * FROM runs WHERE status='running' AND lease_until < ?", (at_ts,)
            )
        ]

    def mark_stalled(self, run_id: str, reason: str) -> None:
        self.conn.execute(
            "UPDATE runs SET status='stalled', lease_worker=NULL, lease_until=NULL WHERE id=?",
            (run_id,),
        )
        self.append_event(
            run_id, RunEventKind.RUN_STALLED, {"reason": reason}, ts=now()
        )


# ------------------------------------------------------------------- audit --

class AuditRepository:
    def __init__(self, conn):
        self.conn = conn

    def append(self, actor: str, action: str, subject: str | None, detail: str | None = None) -> None:
        self.conn.execute(
            "INSERT INTO audit_log (ts, actor, action, subject, detail) VALUES (?,?,?,?,?)",
            (now(), actor, action, subject, detail),
        )

    def list(self, limit: int = 200) -> list[dict]:
        return [
            {"ts": r["ts"], "actor": r["actor"], "action": r["action"],
             "subject": r["subject"], "detail": r["detail"]}
            for r in self.conn.execute(
                "SELECT * FROM audit_log ORDER BY seq DESC LIMIT ?", (limit,)
            )
        ]


# ------------------------------------------------------------- rate state --

class RateStateRepository:
    def __init__(self, conn):
        self.conn = conn

    def load(self, engagement_id: str, capacity: float, refill_per_s: float):
        row = self.conn.execute(
            "SELECT tokens, updated_at FROM rate_state WHERE engagement_id=?",
            (engagement_id,),
        ).fetchone()
        nowf = time.time()
        if row is None:
            tokens = capacity
        else:
            elapsed = max(0.0, nowf - row["updated_at"])
            tokens = min(capacity, row["tokens"] + elapsed * refill_per_s)
        return {"engagement_id": engagement_id, "tokens": tokens, "updated_at": nowf}

    def store(self, state: dict) -> None:
        self.conn.execute(
            "INSERT INTO rate_state (engagement_id, tokens, updated_at) VALUES (?,?,?)"
            " ON CONFLICT(engagement_id) DO UPDATE SET tokens=excluded.tokens,"
            " updated_at=excluded.updated_at",
            (state["engagement_id"], state["tokens"], state["updated_at"]),
        )


# id helpers — readable, sequential, deterministic for the reference plans
def new_engagement_id(conn) -> str:
    row = conn.execute("SELECT COUNT(*) AS c FROM engagements").fetchone()
    return f"ENG-{row['c'] + 1:04d}"


def new_run_id(conn) -> str:
    row = conn.execute("SELECT COUNT(*) AS c FROM runs").fetchone()
    return f"RUN-{row['c'] + 1:04d}"


def new_token() -> str:
    return "h_" + secrets.token_hex(24)
