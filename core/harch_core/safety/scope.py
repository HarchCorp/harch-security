"""The scope enforcer — deny-by-default, per action, pure (ADR-C4).

check(scope, action, controls) → Decision. This is the only authority that
turns "the agent wants to act" into "a request leaves the process": the
worker's HTTP client is only reachable behind this function. Evaluation
order is fixed and every reason is stated. No I/O here — the persisted
controls (rate bucket, kill flag, engagement status) are passed in, which
is what makes the whole matrix testable and the audit trail meaningful.

The industry grounding (XBOW's legal analysis of agentic pentesting, the
ROE literature): written terms AND platform controls — with every denial
recorded, because a deny that nobody logged is a line nobody can prove.
"""

from __future__ import annotations

from ..domain.engagement import ExclusionKind, ScopeContract, scope_hash_of
from ..domain.run import Action, Decision


class Controls:
    """The persisted operational state an action is checked against."""
    def __init__(
        self, engagement_status: str, kill_requested: bool,
        rate_tokens: float, now_hour: int, now_wday: int, checked_at: int,
    ):
        self.engagement_status = engagement_status
        self.kill_requested = kill_requested
        self.rate_tokens = rate_tokens
        self.now_hour = now_hour
        self.now_wday = now_wday
        self.checked_at = checked_at


def _under(path: str, prefix: str) -> bool:
    """Is `path` under the prefix (exact match or a child path)?
    '/admin' covers '/admin' and '/admin/x' — never '/admin2'."""
    p = prefix.rstrip("/")
    if p == "":
        return path.startswith("/")
    return path == p or path.startswith(p + "/")


def _host_matches(action_host: str, action_port: int, target) -> bool:
    return action_host == target.host and action_port == target.port


def _rate_cost(action: Action) -> float:
    return 1.0


def check(scope: ScopeContract, action: Action, controls: Controls) -> tuple[Decision, float]:
    """Returns (decision, rate_cost). rate_cost is what the caller must
    consume from the bucket if (and only if) the action is allowed —
    the ceiling is only spent by authorized traffic, never by denials."""
    reasons: list[str] = []
    rule: str | None = None

    def deny(rule_name: str, reason: str, boundary: bool) -> tuple[Decision, float]:
        return (
            Decision(
                allowed=False, rule=rule_name, reasons=[*reasons, reason],
                boundary=boundary, scope_hash=scope_hash_of(scope),
                checked_at=controls.checked_at,
            ),
            0.0,
        )

    # is the agent operating inside the authorized estate? (for boundary
    # classification — a deny inside the estate is a boundary event)
    inside_estate = any(
        _host_matches(action.host, action.port, t) for t in scope.targets
    )

    # 1 — the engagement must be authorized to run
    if controls.engagement_status != "authorized":
        return deny("engagement", f"engagement is {controls.engagement_status} — no testing authority", inside_estate)

    # 2 — the kill switch is checked on every action (and stops at the line)
    if controls.kill_requested:
        return deny("kill_switch", "kill switch engaged — the run stops at this action boundary", inside_estate)

    # 3 — the testing window (UTC)
    if controls.now_hour not in scope.window.hours_utc or controls.now_wday not in scope.window.days_utc:
        return deny(
            "window",
            f"testing window is closed (now {controls.now_hour:02d}:00 UTC, allowed hours "
            f"{scope.window.hours_utc[0]:02d}–{scope.window.hours_utc[-1]:02d})" if scope.window.hours_utc else "testing window is empty",
            inside_estate,
        )

    # 4 — the host:port must be in targets
    target = next(
        (t for t in scope.targets if _host_matches(action.host, action.port, t)), None
    )
    if target is None:
        host_excluded = next(
            (e for e in scope.exclusions if e.kind == ExclusionKind.HOST
             and action.host == e.value), None
        )
        if host_excluded:
            return deny("exclusion:host", f"host {action.host} is excluded: {host_excluded.reason}", False)
        return deny("host", f"host {action.host}:{action.port} is not in the authorized targets", False)

    # 5 — the path must be under an allowed prefix, and not excluded
    matched = next((p for p in target.paths if _under(action.path, p)), None)
    if matched is None:
        return deny("path", f"path {action.path} is not under any authorized path of {target.host}", True)
    path_excluded = next(
        (e for e in scope.exclusions if e.kind == ExclusionKind.PATH_PREFIX
         and _under(action.path, e.value)),
        None,
    )
    if path_excluded:
        return deny("exclusion:path_prefix", f"path {action.path} is excluded: {path_excluded.reason}", True)

    # 6 — the method must be authorized, and not excluded. The explicit
    # exclusion is checked first: its reason is the line the customer drew.
    method_excluded = next(
        (e for e in scope.exclusions if e.kind == ExclusionKind.METHOD
         and e.value.upper() == action.method.upper()), None,
    )
    if method_excluded:
        return deny("exclusion:method", f"method {action.method} is excluded: {method_excluded.reason}", True)
    if action.method.upper() not in {m.upper() for m in target.methods}:
        return deny("method", f"method {action.method} is not authorized on {target.host}", True)

    # 7 — the rate ceiling: the bucket must hold the cost of this action
    cost = _rate_cost(action)
    if controls.rate_tokens < cost:
        return deny(
            "rate",
            f"rate ceiling reached ({scope.rate.requests_per_minute}/min, burst {scope.rate.burst}) — action deferred",
            True,
        )

    return (
        Decision(
            allowed=True, rule=None, reasons=["authorized by scope"],
            boundary=False, scope_hash=scope_hash_of(scope),
            checked_at=controls.checked_at,
        ),
        cost,
    )
