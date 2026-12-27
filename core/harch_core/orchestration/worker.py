"""The worker — durable execution, journal-replayed (ADR-C2).

One run at a time, under a lease. Every plan step is: checked (the
enforcer), executed (the only HTTP path in the platform), recorded (one
journal row per step: the action, the decision, the outcome — evidence
receipt, boundary, transport error — committed with the step's idempotency
key). Replay after a crash skips the keys already committed and continues
the plan; a step interrupted mid-flight is re-executed and both real
requests end up on the evidence chain — recorded, not hidden: the journal
keeps exactly one row per step, the chain keeps every real request that
left the process. That is the honest cost of at-least-once execution.
"""

from __future__ import annotations

import json
import os
import time
import uuid

import httpx

from ..agents.reference import REF_PLAN, RETEST_PLAN, plan_for
from ..agents.signatures import _detections_for
from ..domain.evidence import EvidenceReceipt
from ..domain.finding import EvidenceRef, Finding, FindingStatus, Severity
from ..domain.run import Action, Decision, Run, RunEventKind, RunStatus
from ..evidence.vault import EvidenceVault, build_record
from ..safety.scope import Controls, check as enforce_action
from ..storage.finding_repo import FindingRepository
from ..storage.repositories import (
    AuditRepository, EngagementRepository, RateStateRepository, RunRepository, now,
)

DEFAULT_LEASE_TTL = 120


class Worker:
    def __init__(
        self, conn, transport: dict[str, str] | None = None,
        lease_ttl: int = DEFAULT_LEASE_TTL, step_delay: float = 0.0,
    ):
        self.conn = conn
        self.runs = RunRepository(conn)
        self.engagements = EngagementRepository(conn)
        self.findings = FindingRepository(conn)
        self.vault = EvidenceVault(conn)
        self.rate = RateStateRepository(conn)
        self.audit = AuditRepository(conn)
        # logical host → connect address (the loopback map for the fixture;
        # in production this resolution is DNS — the scope governs the
        # *logical* host, which is what evidence records)
        self.transport = transport or {}
        self.lease_ttl = lease_ttl
        self.step_delay = float(os.environ.get("HARCH_STEP_DELAY", step_delay))
        self.worker_id = f"worker-{uuid.uuid4().hex[:8]}"

    # ------------------------------------------------------------ execute --

    def execute(self, run_id: str) -> Run:
        run = self.runs.acquire_lease(run_id, self.worker_id, self.lease_ttl)
        engagement = self.engagements.get(run.engagement_id)
        contract, scope_hash, _, _ = self.engagements.current_scope(run.engagement_id)

        finding = None
        if run.plan.startswith(RETEST_PLAN):
            finding_id = run.plan.split(":", 1)[1] if ":" in run.plan else None
            if finding_id:
                finding = self.findings.get(finding_id)

        target = contract.targets[0]
        plan = plan_for(run.plan, target.port, finding.model_dump() if finding else None)
        done_keys = self.runs.journal_keys(run_id)

        if "run-started" not in done_keys:
            self.runs.append_event(
                run_id, RunEventKind.RUN_STARTED,
                {"plan": run.plan, "engagement": run.engagement_id,
                 "scope_hash": scope_hash, "steps": len(plan)},
                idempotency_key="run-started",
            )
            done_keys.add("run-started")
        else:
            self.runs.append_event(
                run_id, RunEventKind.RUN_RESUMED,
                {"resumed_by": self.worker_id,
                 "replayed_keys": len(done_keys), "steps": len(plan)},
            )

        sessions: dict[str, str] = {}
        step_receipts: dict[str, object] = {}
        signatures_fired: set[str] = set()
        stats = {"steps": 0, "allowed": 0, "denied": 0, "boundary": 0, "evidence": 0}

        with httpx.Client(timeout=10.0, follow_redirects=False) as http:
            for step in plan:
                if step.key in done_keys:
                    continue
                if self.runs.kill_requested(run_id):
                    self._kill(run_id)
                    return self.runs.get(run_id)

                action = self._action_for(run_id, step, sessions)
                decision = self._decide(run, engagement.id, contract, action)

                outcome: dict = {}
                receipt = None
                body = ""
                resp_headers: dict = {}
                if decision.allowed:
                    outcome = self._perform(http, step, action, decision, run,
                                             contract, engagement.id)
                    receipt = outcome.get("receipt")
                    body = outcome.get("body", "")
                    resp_headers = outcome.get("resp_headers", {})
                    stats["allowed"] += 1
                    if receipt is not None:
                        stats["evidence"] += 1
                        step_receipts[step.key] = receipt
                    if step.login_tenant:
                        token = _json_token(body)
                        if token:
                            sessions[step.login_tenant] = token
                else:
                    stats["denied"] += 1
                    if decision.boundary:
                        stats["boundary"] += 1
                    outcome = {"boundary": decision.boundary}

                fired_keys: list[str] = []
                if receipt is not None and step.signature_step:
                    fired_keys = self._evaluate_signatures(
                        run, engagement.id, step, action, outcome, step_receipts,
                    )
                    signatures_fired.update(fired_keys)

                # the journal row records the step's decision and outcome —
                # bodies and headers live in the evidence chain, not here
                journal_outcome = {
                    k: (v.model_dump() if hasattr(v, "model_dump") else v)
                    for k, v in outcome.items()
                    if k in ("status", "receipt", "boundary", "transport_error")
                }
                journal_outcome["detections"] = fired_keys
                self.runs.append_event(
                    run_id, RunEventKind.ACTION_REQUESTED,
                    {
                        "action": action.model_dump(exclude={"headers"}),
                        "action_headers_redacted": _redacted_headers(action),
                        "decision": decision.model_dump(),
                        "outcome": journal_outcome,
                    },
                    idempotency_key=step.key,
                )
                stats["steps"] += 1
                self.runs.renew_lease(run_id, self.worker_id, self.lease_ttl)
                if self.step_delay > 0:
                    time.sleep(self.step_delay)

        self._finalize(run, engagement.id, signatures_fired, stats)
        return self.runs.get(run_id)

    # ------------------------------------------------------------- helpers --

    def _action_for(self, run_id, step, sessions) -> Action:
        headers = dict(step.headers)
        if step.session and step.session in sessions:
            headers["authorization"] = f"Bearer {sessions[step.session]}"
        return Action(
            run_id=run_id, host=step.host, port=step.port, method=step.method,
            path=step.path, headers=headers, body=step.body, purpose=step.purpose,
            step_key=step.key,
        )

    def _decide(self, run, engagement_id, contract, action) -> Decision:
        rate = self.rate.load(
            engagement_id, capacity=contract.rate.burst,
            refill_per_s=contract.rate.requests_per_minute / 60.0,
        )
        engagement = self.engagements.get(engagement_id)
        kill = self.runs.kill_requested(run.id)
        t = time.gmtime()  # UTC
        decision, cost = enforce_action(
            contract, action,
            Controls(
                engagement_status=engagement.status.value,
                kill_requested=kill,
                rate_tokens=rate["tokens"],
                now_hour=t.tm_hour, now_wday=t.tm_wday,  # 0 = Monday
                checked_at=now(),
            ),
        )
        if decision.allowed:
            rate["tokens"] -= cost
            self.rate.store(rate)
        return decision

    def _perform(self, http, step, action, decision, run, contract, engagement_id) -> dict:
        connect_host = self.transport.get(action.host, action.host)
        url = f"http://{connect_host}:{action.port}{action.path}"
        headers = {**action.headers, "host": action.host}
        started = time.perf_counter()
        try:
            response = http.request(
                action.method, url, headers=headers,
                content=action.body.encode("utf-8") if action.body else None,
            )
        except httpx.HTTPError as exc:
            return {"transport_error": f"{type(exc).__name__}: {exc}"}

        elapsed_ms = int((time.perf_counter() - started) * 1000)
        record = build_record(
            engagement_id=engagement_id, run_id=run.id, step_key=action.step_key,
            action=action, decision=decision,
            response_status=response.status_code,
            response_reason=response.reason_phrase,
            response_headers=dict(response.headers),
            body_excerpt=response.text, elapsed_ms=elapsed_ms,
            captured_at=now(), data_handling=contract.data_handling,
        )
        receipt = self.vault.filing(record, engagement_id)
        return {
            "status": response.status_code,
            "receipt": receipt,
            "body": response.text,
            "resp_headers": dict(response.headers),
        }

    def _evaluate_signatures(self, run, engagement_id, step, action, outcome, step_receipts) -> list[str]:
        """Fire the reference signatures on this step's outcome. Returns the
        signature keys that FIRED — raising candidates for new ones,
        regressing closed ones (a later run caught it again), silent for
        already-open ones."""
        fired = _detections_for(
            step.key, outcome.get("status") or 0,
            outcome.get("resp_headers") or {}, outcome.get("body") or "",
        )
        fired_keys: list[str] = []
        for det in fired:
            fired_keys.append(det.signature_key)
            existing = self._finding_by_signature(engagement_id, det.signature_key)
            if existing is not None:
                if existing.status == FindingStatus.CLOSED and run.plan == REF_PLAN:
                    # a later run detected the signature on a closed finding —
                    # reopened, cited to the run that caught it (the regression)
                    self.findings.regress(existing.id, run.id)
                continue
            finding = Finding(
                id=self._next_finding_id(),
                engagement_id=engagement_id, first_run_id=run.id,
                signature_key=det.signature_key, title=det.title,
                severity=Severity(det.severity), cwe=det.cwe, cvss=det.cvss,
                cvss_vector=det.cvss_vector, endpoint=det.endpoint,
                component=det.component, created_at=now(),
                remediation=det.remediation,
            )
            receipt = outcome.get("receipt")
            if receipt is not None:
                refs = [EvidenceRef(
                    label="the proof as filed",
                    blob_sha256=receipt.blob_sha256,
                    chain_entry_hash=receipt.entry_hash,
                )]
                control = (step_receipts.get("order-control-a")
                           or step_receipts.get("retest-order-control-a"))
                if control is not None and det.signature_key == "idor_missing_object_check":
                    refs.insert(0, EvidenceRef(
                        label="the control — the owner's own read",
                        blob_sha256=control.blob_sha256,
                        chain_entry_hash=control.entry_hash,
                    ))
                finding.evidence_refs = refs
            self.findings.raise_candidate(finding)
            self.findings.report(finding.id)
        return fired_keys

    def _finalize(self, run, engagement_id, signatures_fired, stats) -> None:
        if run.plan.startswith(RETEST_PLAN) and ":" in run.plan:
            finding_id = run.plan.split(":", 1)[1]
            finding = self.findings.get(finding_id)
            if finding.signature_key in signatures_fired:
                # the proof still reproduces — the finding stays open
                self.findings.retest_failed(finding_id, run.id)
            else:
                # replayed exactly as filed, and it passed — closed
                self.findings.close_by_retest(finding_id, run.id)
        self.runs.append_event(
            run.id, RunEventKind.RUN_COMPLETED, {**stats, "plan": run.plan},
            idempotency_key="run-completed",
        )
        head = self.runs.get(run.id).journal_head
        self.runs.finish(run.id, RunStatus.COMPLETED, head)

    def _kill(self, run_id: str) -> None:
        row = self.runs.get(run_id)
        self.runs.append_event(
            run_id, RunEventKind.RUN_KILLED,
            {"by": row.kill_by or "customer", "at": row.kill_at},
            idempotency_key="run-killed",
        )
        head = self.runs.get(run_id).journal_head
        self.runs.finish(run_id, RunStatus.KILLED, head)
        self.audit.append(
            row.kill_by or "customer", "run.kill", run_id,
            "the kill switch stopped the run at an action boundary",
        )

    def _finding_by_signature(self, engagement_id, signature_key):
        for f in self.findings.list(engagement_id, include_dropped=True):
            if f.signature_key == signature_key:
                return f
        return None

    def _next_finding_id(self) -> str:
        row = self.conn.execute("SELECT COUNT(*) AS c FROM findings").fetchone()
        return f"FND-{row['c'] + 1:03d}"


def _json_token(body: str) -> str | None:
    try:
        data = json.loads(body)
        return data.get("token") if isinstance(data, dict) else None
    except (json.JSONDecodeError, TypeError):
        return None


def _redacted_headers(action) -> dict:
    out = {}
    for k, v in (action.headers or {}).items():
        out[k] = "REDACTED" if k.lower() in {"authorization", "cookie", "x-api-key"} else v
    return out


# ------------------------------------------------------------- supervision --

def scan_stalled(conn, at_ts: int | None = None) -> list[str]:
    """Mark runs whose lease has expired as stalled — the supervisor's eyes."""
    runs = RunRepository(conn)
    at = at_ts if at_ts is not None else now()
    stalled = []
    for run in runs.stale_runs(at):
        runs.mark_stalled(run.id, f"lease expired — worker presumed dead (checked at {at})")
        stalled.append(run.id)
    return stalled


def recover(conn, **worker_kwargs) -> list[dict]:
    """The recovery command: mark the lease-expired, then take over every
    stalled run and re-execute it from its journal. This is what 'processes
    fail; the platform continues' actually means — and what the kill -9 test
    exercises for real."""
    scan_stalled(conn)  # any 'running' run whose lease expired becomes 'stalled'
    runs = RunRepository(conn)
    results = []
    for run in runs.list():
        if run.status != RunStatus.STALLED:
            continue
        worker = Worker(conn, **worker_kwargs)
        result = worker.execute(run.id)
        results.append({"run": run.id, "status": result.status.value})
    return results
