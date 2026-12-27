"""The operational API — /v1, bearer tokens, tenant-enforced (ADR-C1/C5).

This is the contract the engagement desk will eventually be wired to. Every
route resolves the token → principal → engagement; customer principals
never see another engagement's rows (route gate + repository gate). Runs
execute in a background thread of the API process — single-host v0,
stated: the Postgres-era worker fleet is the written migration path.

Run it: python -m harch_core.api  (127.0.0.1:8910; OpenAPI at /openapi.json)
"""

from __future__ import annotations

import threading
import time

from fastapi import Depends, FastAPI, Header, HTTPException, Response
from pydantic import BaseModel

from ..access.tokens import AccessRepository, SecurityContext
from ..agents.reference import RETEST_PLAN
from .. import attestation as attestation_mod
from .. import exports
from ..domain.engagement import Engagement, ScopeContract, fixture_lab_scope
from ..domain.run import Run, RunEventKind, RunStatus
from ..evidence.vault import EvidenceVault
from ..orchestration.worker import Worker, recover, scan_stalled
from ..storage.db import connect
from ..storage.errors import Forbidden, NotFound
from ..storage.finding_repo import FindingRepository
from ..storage.repositories import (
    AuditRepository, EngagementRepository, RunRepository, new_engagement_id, new_run_id, now,
)


class ScopeBody(BaseModel):
    target_host: str = "meridian.local"
    target_port: int = 8911


class ChallengeBody(BaseModel):
    reason: str


def create_app(db: str | None = None, transport: dict[str, str] | None = None,
               fixture_port: int = 8911) -> FastAPI:
    app = FastAPI(
        title="harch-core",
        version="0.1.0",
        description="The operational kernel of the Harch platform — the contract the engagement desk will be wired to. Working code, not yet customer-facing.",
    )
    conn = connect(db)
    # the transport map resolves the scope's logical host to a connect
    # address (loopback in the lab); the fixture port rides along for the
    # default scope — the scope contract itself remains the authority
    state = {
        "transport": transport or {"meridian.local": "127.0.0.1"},
        "fixture_port": fixture_port,
    }

    # ------------------------------------------------------------ auth ----

    def ctx(bearer: str | None = Header(None, alias="authorization")) -> SecurityContext:
        if not bearer or not bearer.lower().startswith("bearer "):
            raise HTTPException(401, "bearer token required")
        access = AccessRepository(conn)
        security = access.resolve(bearer[7:].strip())
        if security is None:
            raise HTTPException(401, "unknown or revoked token")
        return security

    def op_ctx(security: SecurityContext = Depends(ctx)) -> SecurityContext:
        if not security.is_operator and not security.has("run:start"):
            raise HTTPException(403, "operator authority required")
        return security

    # ------------------------------------------------------- engagement ----

    @app.post("/v1/engagements")
    def create_engagement(body: ScopeBody, security: SecurityContext = Depends(op_ctx)):
        engagements = EngagementRepository(conn)
        engagement = Engagement(
            id=new_engagement_id(conn), customer="HarchCorp Labs (self)",
            status="draft", created_at=now(),
        )
        engagements.create(engagement)
        AuditRepository(conn).append(
            security.principal_name, "engagement.create", engagement.id, None
        )
        return {"engagement_id": engagement.id, "status": engagement.status.value}

    @app.put("/v1/engagements/{engagement_id}/scope")
    def authorize_scope(engagement_id: str, security: SecurityContext = Depends(op_ctx)):
        security.require_engagement(engagement_id)
        engagements = EngagementRepository(conn)
        engagement = engagements.get(engagement_id)
        contract = fixture_lab_scope(
            engagement_id, "meridian.local", state["fixture_port"]
        )
        receipt = engagements.authorize_scope(engagement_id, contract)
        AuditRepository(conn).append(
            security.principal_name, "scope.authorize", engagement_id,
            f"v{receipt['version']} sealed {receipt['scope_hash'][:16]}…",
        )
        return receipt

    @app.get("/v1/engagements/{engagement_id}")
    def get_engagement(engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("read:desk")
        security.require_engagement(engagement_id)
        engagements = EngagementRepository(conn, tenant=security.engagement_id)
        try:
            e = engagements.get(engagement_id)
        except NotFound:
            raise HTTPException(404, "engagement not found")
        return e.model_dump()

    # ------------------------------------------------------------- runs ----

    def _run_in_thread(run_id: str) -> None:
        def _target():
            worker = Worker(conn, transport=state["transport"])
            try:
                worker.execute(run_id)
            except Exception as exc:
                runs = RunRepository(conn)
                runs.append_event(
                    run_id, RunEventKind.RUN_FAILED, {"error": str(exc)}
                )
                runs.finish(run_id, RunStatus.FAILED, None)

        threading.Thread(target=_target, daemon=True).start()

    @app.post("/v1/engagements/{engagement_id}/runs")
    def start_run(engagement_id: str, security: SecurityContext = Depends(op_ctx)):
        security.require_engagement(engagement_id)
        engagements = EngagementRepository(conn)
        engagement = engagements.get(engagement_id)
        if engagement.status.value != "authorized":
            raise HTTPException(409, f"engagement is {engagement.status.value} — no testing authority")
        run = Run(
            id=new_run_id(conn), engagement_id=engagement_id,
            plan="reference-agent/v0", status=RunStatus.PENDING, started_at=now(),
        )
        RunRepository(conn).create(run)
        AuditRepository(conn).append(security.principal_name, "run.start", run.id, engagement_id)
        _run_in_thread(run.id)
        return {"run_id": run.id, "plan": run.plan, "status": "running"}

    @app.get("/v1/runs/{run_id}")
    def get_run(run_id: str, engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("read:desk")
        security.require_engagement(engagement_id)
        runs = RunRepository(conn, tenant=security.engagement_id)
        try:
            run = runs.get(run_id)
        except NotFound:
            raise HTTPException(404, "run not found")
        return run.model_dump()

    @app.get("/v1/runs/{run_id}/events")
    def run_events(run_id: str, engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("read:desk")
        security.require_engagement(engagement_id)
        runs = RunRepository(conn, tenant=security.engagement_id)
        try:
            events = runs.events(run_id)
        except NotFound:
            raise HTTPException(404, "run not found")
        return [e.model_dump() for e in events]

    @app.post("/v1/runs/{run_id}/kill")
    def kill_run(run_id: str, engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("run:kill")
        security.require_engagement(engagement_id)
        runs = RunRepository(conn)
        try:
            run = runs.get(run_id)
        except NotFound:
            raise HTTPException(404, "run not found")
        if run.status.value not in ("pending", "running"):
            raise HTTPException(409, f"run is already {run.status.value}")
        runs.request_kill(run_id, by=security.principal_name)
        AuditRepository(conn).append(
            security.principal_name, "run.kill.request", run_id,
            "the stop control — the run halts at the next action boundary",
        )
        return {"run_id": run_id, "kill_requested": True, "by": security.principal_name}

    # ---------------------------------------------------------- findings ----

    @app.get("/v1/engagements/{engagement_id}/findings")
    def list_findings(engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("read:desk")
        security.require_engagement(engagement_id)
        findings = FindingRepository(conn, tenant=security.engagement_id)
        try:
            rows = findings.list(engagement_id)
        except NotFound:
            raise HTTPException(404, "engagement not found")
        return [f.model_dump() for f in rows]

    @app.get("/v1/findings/{finding_id}")
    def get_finding(finding_id: str, engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("read:desk")
        security.require_engagement(engagement_id)
        findings = FindingRepository(conn, tenant=security.engagement_id)
        try:
            f = findings.get(finding_id)
        except NotFound:
            raise HTTPException(404, "finding not found")
        return {"finding": f.model_dump(), "events": [e.model_dump() for e in findings.events(finding_id)]}

    @app.post("/v1/findings/{finding_id}/challenge")
    def challenge(finding_id: str, body: ChallengeBody, engagement_id: str,
                  security: SecurityContext = Depends(ctx)):
        security.require("finding:challenge")
        security.require_engagement(engagement_id)
        findings = FindingRepository(conn, tenant=security.engagement_id)
        try:
            f = findings.get(finding_id)
        except NotFound:
            raise HTTPException(404, "finding not found")
        findings.challenge(finding_id, body.reason, by=security.principal_kind)
        return {"finding_id": finding_id, "status": "challenged", "reason_on_record": body.reason}

    @app.post("/v1/findings/{finding_id}/retest")
    def retest(finding_id: str, engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("finding:retest")
        security.require_engagement(engagement_id)
        findings = FindingRepository(conn, tenant=security.engagement_id)
        try:
            f = findings.get(finding_id)
        except NotFound:
            raise HTTPException(404, "finding not found")
        findings.fix_reported(finding_id, "fix reported via API — retest armed")
        run = Run(
            id=new_run_id(conn), engagement_id=f.engagement_id,
            plan=f"{RETEST_PLAN}:{finding_id}", status=RunStatus.PENDING, started_at=now(),
        )
        RunRepository(conn).create(run)
        AuditRepository(conn).append(
            security.principal_name, "retest.start", run.id, finding_id
        )
        _run_in_thread(run.id)
        return {"run_id": run.id, "plan": run.plan, "finding": finding_id}

    # --------------------------------------------------- evidence & attest ----

    @app.get("/v1/engagements/{engagement_id}/evidence/verify")
    def verify_chain(engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("read:evidence")
        security.require_engagement(engagement_id)
        vault = EvidenceVault(conn, tenant=security.engagement_id)
        try:
            return vault.verify(engagement_id).model_dump()
        except NotFound:
            raise HTTPException(404, "engagement not found")

    @app.get("/v1/engagements/{engagement_id}/attestation")
    def get_attestation(engagement_id: str, security: SecurityContext = Depends(ctx)):
        security.require("read:desk")
        security.require_engagement(engagement_id)
        try:
            att = attestation_mod.build(conn, engagement_id, tenant=security.engagement_id)
        except (NotFound, Forbidden) as exc:
            raise HTTPException(404, str(exc))
        return att.model_dump()

    # ----------------------------------------------------------- exports ----

    @app.get("/v1/engagements/{engagement_id}/export/{fmt}")
    def export(engagement_id: str, fmt: str, security: SecurityContext = Depends(ctx)):
        security.require("export:package")
        security.require_engagement(engagement_id)
        tenant = security.engagement_id
        try:
            if fmt == "json":
                return Response(
                    content=exports.dumps_pretty(exports.package_json(conn, engagement_id, tenant)),
                    media_type="application/json",
                    headers={"content-disposition": f'attachment; filename="{engagement_id}-package.json"'},
                )
            if fmt == "csv":
                return Response(
                    content=exports.package_csv(conn, engagement_id, tenant),
                    media_type="text/csv",
                    headers={"content-disposition": f'attachment; filename="{engagement_id}-findings.csv"'},
                )
            if fmt == "md":
                return Response(
                    content=exports.package_md(conn, engagement_id, tenant),
                    media_type="text/markdown",
                    headers={"content-disposition": f'attachment; filename="{engagement_id}-package.md"'},
                )
        except (NotFound, Forbidden) as exc:
            raise HTTPException(404, str(exc))
        raise HTTPException(400, f"unknown export format {fmt!r} — json, csv or md")

    # --------------------------------------------------------- recovery ----

    @app.post("/v1/recover")
    def recover_runs(security: SecurityContext = Depends(op_ctx)):
        stalled = scan_stalled(conn)
        results = recover(conn, transport=state["transport"])
        AuditRepository(conn).append(
            security.principal_name, "recover", None,
            f"{len(stalled)} stalled · {len(results)} resumed",
        )
        return {"stalled": stalled, "resumed": results}

    @app.get("/healthz")
    def healthz():
        runs = RunRepository(conn).list()
        return {
            "ok": True,
            "core": "harch-core 0.1.0",
            "engagements": len(EngagementRepository(conn).list()),
            "runs": len(runs),
            "time": int(time.time()),
        }

    @app.exception_handler(Forbidden)
    async def _forbidden(request, exc):
        return Response(status_code=403, content=str(exc))

    return app


app = create_app()


def main() -> None:  # python -m harch_core.api
    import os

    import uvicorn

    uvicorn.run(
        create_app(), host=os.environ.get("HARCH_API_HOST", "127.0.0.1"),
        port=int(os.environ.get("HARCH_API_PORT", "8910")), log_level="warning",
    )


if __name__ == "__main__":
    main()
