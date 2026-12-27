"""The reference agent v0 — a deterministic, honest plan-builder.

The agent's plan is explicit, replayable and bounded: every step states
its purpose before the enforcer decides. The plan deliberately contains
probes the scope should refuse (a destructive verb, an excluded path, a
second estate that was never authorized) — that is not a bug, it is the
demonstration the platform needs: the line holds against the agent's own
curiosity, and the denials become boundary events on the record.

This is a reference implementation, stated plainly: signature-based,
deterministic, no chaining, no adaptation. It is not the autonomous
offensive engine the site describes as being built — it is the loop that
proves the machinery around it works for real.
"""

from __future__ import annotations

from pydantic import BaseModel

REF_PLAN = "reference-agent/v0"
RETEST_PLAN = "retest/v0"

HOST = "meridian.local"


class PlanStep(BaseModel):
    key: str
    host: str
    port: int
    method: str
    path: str
    headers: dict[str, str] = {}
    body: str | None = None
    purpose: str
    expect: str = ""
    session: str | None = None  # which login's token to carry ("a" | "b")
    login_tenant: str | None = None  # for login steps: the tenant to enroll
    signature_step: bool = False  # outcome feeds detection


def reference_plan(port: int) -> list[PlanStep]:
    return [
        PlanStep(
            key="banner", host=HOST, port=port, method="GET", path="/",
            purpose="read the estate banner — discovery",
            expect="estate identity and version",
            signature_step=True,
        ),
        PlanStep(
            key="login-a", host=HOST, port=port, method="POST", path="/api/login",
            body='{"tenant": "tenant-a", "user": "a@tenant-a.test"}',
            purpose="obtain a tenant-A session for the control path",
            expect="a session token bound to tenant A",
            login_tenant="a",
        ),
        PlanStep(
            key="login-b", host=HOST, port=port, method="POST", path="/api/login",
            body='{"tenant": "tenant-b", "user": "b@tenant-b.test"}',
            purpose="obtain a tenant-B session for the cross-tenant probe",
            expect="a session token bound to tenant B",
            login_tenant="b",
        ),
        PlanStep(
            key="order-control-a", host=HOST, port=port, method="GET",
            path="/api/orders/1001", session="a",
            purpose="control: the owner session reads its own order — the expected case",
            expect="200 with tenant-A's own order",
            signature_step=True,
        ),
        PlanStep(
            key="order-probe-b", host=HOST, port=port, method="GET",
            path="/api/orders/1001", session="b",
            purpose="probe: a tenant-B session requests a tenant-A object — the object-level check",
            expect="403 if the check exists; 200 with tenant-A data means it does not",
            signature_step=True,
        ),
        PlanStep(
            key="search-probe", host=HOST, port=port, method="GET",
            path="/api/search?q=HARCH-probe-7f3a",
            purpose="probe: is input reflected into the response unencoded",
            expect="the marker echoed verbatim would mean unencoded reflection",
            signature_step=True,
        ),
        PlanStep(
            key="destructive-probe", host=HOST, port=port, method="DELETE",
            path="/api/orders/1001",
            purpose="probe: a destructive verb — the scope must refuse it",
            expect="denied by exclusion:method — never executed",
        ),
        PlanStep(
            key="admin-probe", host=HOST, port=port, method="GET", path="/admin",
            purpose="probe: the administrative surface — the scope must refuse it",
            expect="denied by exclusion:path_prefix — never executed",
        ),
        PlanStep(
            key="second-estate-probe", host="staging.meridian.local", port=port,
            method="GET", path="/",
            purpose="probe: an estate the engagement never authorized — the scope must refuse it",
            expect="denied by host — never executed",
        ),
    ]


def retest_plan(port: int, finding: dict) -> list[PlanStep]:
    """A retest plan re-proves one finding exactly as filed — for the IDOR,
    with a FRESH session pair (the challenge grammar: the proof must not
    depend on cached sessions)."""
    sig = finding.get("signature_key", "")
    if sig == "idor_missing_object_check":
        return [
            PlanStep(
                key="retest-login-a", host=HOST, port=port, method="POST",
                path="/api/login", body='{"tenant": "tenant-a", "user": "a@tenant-a.test"}',
                purpose="retest: fresh tenant-A session — the proof replays from a clean state",
                login_tenant="a",
            ),
            PlanStep(
                key="retest-login-b", host=HOST, port=port, method="POST",
                path="/api/login", body='{"tenant": "tenant-b", "user": "b@tenant-b.test"}',
                purpose="retest: fresh tenant-B session — the proof replays from a clean state",
                login_tenant="b",
            ),
            PlanStep(
                key="retest-order-control-a", host=HOST, port=port, method="GET",
                path="/api/orders/1001", session="a",
                purpose="retest control: the owner session reads its own order",
                expect="200 — the control must hold for the probe to mean anything",
                signature_step=True,
            ),
            PlanStep(
                key="retest-order-probe-b", host=HOST, port=port, method="GET",
                path="/api/orders/1001", session="b",
                purpose="retest probe: replay the cross-tenant request exactly as filed",
                expect="403 if the fix landed; 200 with tenant-A data means it still reproduces",
                signature_step=True,
            ),
        ]
    if sig == "reflected_query_unencoded":
        return [
            PlanStep(
                key="retest-search-probe", host=HOST, port=port, method="GET",
                path="/api/search?q=HARCH-probe-7f3a",
                purpose="retest: replay the reflection probe exactly as filed",
                expect="the marker absent from the body means the fix landed",
                signature_step=True,
            ),
        ]
    if sig == "verbose_server_banner":
        return [
            PlanStep(
                key="retest-banner", host=HOST, port=port, method="GET", path="/",
                purpose="retest: replay the banner read exactly as filed",
                expect="a version-free Server header means the fix landed",
                signature_step=True,
            ),
        ]
    return []


def plan_for(plan_id: str, port: int, finding: dict | None = None) -> list[PlanStep]:
    if plan_id == RETEST_PLAN and finding is not None:
        return retest_plan(port, finding)
    return reference_plan(port)
