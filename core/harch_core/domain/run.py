"""The run and its journal — durable execution, event-sourced (ADR-C2).

A run is the execution of a plan by an agent against an engagement's
authorized scope. Everything that happens is appended to the run journal
(`run_events`): state transitions, every action with its enforcement
decision, evidence filings, heartbeats. The journal is hash-chained per
run; the run's `journal_head` commits to the whole history.
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel


class RunStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    STALLED = "stalled"      # lease expired without completion — recoverable
    COMPLETED = "completed"
    FAILED = "failed"        # an unexpected error ended it — recoverable
    KILLED = "killed"        # the kill switch stopped it at an action boundary


class Run(BaseModel):
    id: str
    engagement_id: str
    plan: str  # e.g. "reference-agent/v0", "retest/v0"
    status: RunStatus = RunStatus.PENDING
    started_at: int | None = None
    finished_at: int | None = None
    journal_head: str | None = None
    lease_worker: str | None = None
    lease_until: int | None = None  # epoch seconds
    kill_requested: bool = False
    kill_by: str | None = None
    kill_at: int | None = None


class RunEventKind(str, Enum):
    RUN_STARTED = "run_started"
    RUN_COMPLETED = "run_completed"
    RUN_FAILED = "run_failed"
    RUN_KILLED = "run_killed"
    RUN_STALLED = "run_stalled"
    RUN_RESUMED = "run_resumed"
    HEARTBEAT = "heartbeat"
    ACTION_REQUESTED = "action_requested"  # one row per plan step: the action,
    # the enforcement decision, and the outcome (evidence receipt, boundary,
    # transport error) — the step's whole truth, committed atomically
    KILL_REQUESTED = "kill_requested"


class RunEvent(BaseModel):
    seq: int
    run_id: str
    ts: int  # epoch seconds
    kind: RunEventKind
    payload: dict
    idempotency_key: str | None = None  # present for replayable steps
    prev_hash: str
    hash: str


# The action an agent wants to perform — checked before any execution.
# `purpose` is mandatory: the audit trail records *why*, not only what
# (the agentic-pentest authorization requirement, made structural).

class Action(BaseModel):
    run_id: str
    host: str
    port: int
    method: str
    path: str
    headers: dict[str, str] = {}
    body: str | None = None
    purpose: str
    step_key: str  # the plan step's idempotency key


class Decision(BaseModel):
    allowed: bool
    rule: str | None  # which rule decided, e.g. "host", "exclusion:path_prefix"
    reasons: list[str]
    boundary: bool  # denied while operating inside the authorized estate
    scope_hash: str
    checked_at: int


# A retest request — a run of the retest plan for one finding.
class RetestRequest(BaseModel):
    finding_id: str
    requested_by: str  # 'customer' | 'operator' | 'machine'
    reason: str = "fix reported — retest armed"
