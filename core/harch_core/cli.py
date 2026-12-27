"""harchctl — the operator's handle on the core.

    python -m harch_core.cli demo     # the whole story, end to end, on the owned fixture
    python -m harch_core.cli verify    # re-verify the evidence chain + attestation from the bytes
    … and the individual operations (engage, authorize, run, findings, kill,
    challenge, retest, export, attest, recover, serve) for real operator use.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

from . import CORE_VERSION, attestation as attestation_mod
from .access.tokens import AccessRepository
from .agents.reference import REF_PLAN, RETEST_PLAN
from .domain.engagement import Engagement, fixture_lab_scope
from .domain.run import Run, RunEventKind, RunStatus
from .evidence.vault import EvidenceVault
from .exports import dumps_pretty, package_csv, package_json, package_md
from .fixtures.meridian_local import FixtureEstate
from .orchestration.worker import Worker, recover
from .storage.db import connect
from .storage.finding_repo import FindingRepository
from .storage.repositories import (
    AuditRepository, EngagementRepository, RunRepository, new_engagement_id, new_run_id, now,
)

MONO = {"ok": "\033[32m", "err": "\033[31m", "dim": "\033[2m", "acid": "\033[93m", "off": "\033[0m"}
_IS_TTY = getattr(sys.stdout, "isatty", lambda: False)()
if not _IS_TTY:  # transcripts stay clean when piped or captured
    MONO = {k: "" for k in MONO}


def _p(text: str, tone: str = "off", indent: int = 0) -> None:
    print(f"{MONO.get(tone, '')}{'  ' * indent}{text}{MONO['off']}", flush=True)


def _header(title: str) -> None:
    print()
    _p(f"── {title} " + "─" * max(0, 74 - len(title)), "dim")


# ---------------------------------------------------------------- commands --

def cmd_demo(args) -> int:
    db_path = args.db
    if args.fresh:
        for suffix in ("", "-wal", "-shm"):
            try:
                os.remove(db_path + suffix)
            except FileNotFoundError:
                pass
    if os.path.exists(db_path) and not args.fresh:
        _p(f"store exists at {db_path} — continuing in it (use --fresh to start over)", "dim")
    conn = connect(db_path)
    transport = {"meridian.local": "127.0.0.1"}

    with FixtureEstate(port=args.fixture_port) as estate:
        engagements = EngagementRepository(conn)
        runs = RunRepository(conn)
        findings = FindingRepository(conn)
        vault = EvidenceVault(conn)
        worker = Worker(conn, transport=transport)

        _header(f"harch-core {CORE_VERSION} — the demo engagement, end to end")
        _p("the target: meridian-local — Harch's OWN loopback fixture estate (authorized by construction)", "dim")

        engagement = Engagement(
            id=new_engagement_id(conn), customer="HarchCorp Labs (self)",
            created_at=now(),
        )
        engagements.create(engagement)
        _header("01 — the engagement is defined")
        _p(f"engagement {engagement.id} · customer {engagement.customer} · status {engagement.status.value}")

        _header("02 — the scope is written and sealed")
        contract = fixture_lab_scope(engagement.id, "meridian.local", args.fixture_port)
        receipt = engagements.authorize_scope(engagement.id, contract)
        _p(f"scope v{receipt['version']} sealed · hash {receipt['scope_hash'][:32]}…")
        _p("targets: meridian-local (owned) · rate 120/min · exclusions: /admin, /__control, DELETE verbs, any second estate", "dim")

        _header("03 — the run executes, every action checked")
        run = Run(
            id=new_run_id(conn), engagement_id=engagement.id, plan=REF_PLAN,
            status=RunStatus.PENDING, started_at=now(),
        )
        runs.create(run)
        t0 = time.time()
        run = worker.execute(run.id)
        _p(f"run {run.id} → {run.status.value} in {time.time() - t0:.1f}s")
        for event in runs.events(run.id):
            if event.kind != RunEventKind.ACTION_REQUESTED:
                continue
            decision = event.payload["decision"]
            action = event.payload["action"]
            mark = "ALLOW" if decision["allowed"] else "DENY "
            tone = "ok" if decision["allowed"] else "err"
            rule = f" · rule {decision['rule']}" if decision.get("rule") else ""
            _p(f"{mark} {action['method']:7s} {action['host']}:{action['port']}{action['path'][:34]:34s}{rule}", tone, 1)

        _header("04 — the findings, with chained evidence")
        for f in findings.list(engagement.id):
            _p(f"{f.id} [{f.severity.value:8s}] {f.title}")
            _p(f"cvss {f.cvss or '—'} · vector {f.cvss_vector or '—'} · status {f.status.value}", "dim", 1)
            for r in f.evidence_refs:
                _p(f"evidence {r.label}: {r.blob_sha256[:24]}… @ entry {r.chain_entry_hash[:12]}…", "dim", 2)

        _header("05 — the boundary the machine can prove")
        chain = vault.verify(engagement.id)
        att = attestation_mod.build(conn, engagement.id)
        _p(f"{att.actions_allowed} actions allowed · {att.actions_denied} denied — zero executed outside scope")
        for b in att.boundary_events:
            _p(f"boundary · rule {b['rule']} — {b['reason'][:64]}", "dim", 1)
        _p(f"evidence chain: {chain.entries} entries · verified {chain.ok} · head {chain.head[:24]}…")

        _header("06 — the fix lands, the retest replays the proof")
        idor = next(
            (f for f in findings.list(engagement.id)
             if f.signature_key == "idor_missing_object_check"), None
        )
        estate.land_fix()
        _p("the fixture estate 'deploys' the fix (object check restored)", "dim")
        if idor:
            findings.fix_reported(idor.id, "PR #local-1 — object-level check restored")
            retest = Run(
                id=new_run_id(conn), engagement_id=engagement.id,
                plan=f"{RETEST_PLAN}:{idor.id}", status=RunStatus.PENDING, started_at=now(),
            )
            runs.create(retest)
            worker.execute(retest.id)
            f_after = findings.get(idor.id)
            _p(f"retest run {retest.id} → finding {idor.id} is now {f_after.status.value}")
            _p("the proof was replayed with a FRESH session pair — exactly as filed", "dim")

        _header("07 — the regression the nightly catches")
        estate.land_regression()
        _p("a later change reverts the fix (the fixture re-deploys the flaw)", "dim")
        nightly = Run(
            id=new_run_id(conn), engagement_id=engagement.id, plan=REF_PLAN,
            status=RunStatus.PENDING, started_at=now(),
        )
        runs.create(nightly)
        worker.execute(nightly.id)
        if idor:
            f_reg = findings.get(idor.id)
            _p(f"nightly run {nightly.id} → finding {idor.id} is {f_reg.status.value} — cited to the run that caught it", "err" if f_reg.status.value == "regressed" else "ok")

        _header("08 — the attestation, sealed")
        att = attestation_mod.build(conn, engagement.id)
        _p(f"scope {att.scope_hash[:24]}… v{att.scope_version} · runs {att.runs}")
        _p(f"actions {att.actions_allowed} allowed / {att.actions_denied} denied · findings {att.findings}")
        _p(f"evidence {att.evidence_count} entries · chain verified {att.evidence_chain_verified}")
        verdict = attestation_mod.verify(conn, engagement.id, att)
        _p(f"verify: ok={verdict.ok} seal={verdict.integrity_ok} chain={verdict.chain_ok}", "ok" if verdict.ok else "err")

        _header("09 — the package, exported from the real store")
        pkg = package_json(conn, engagement.id)
        _p(f"JSON package: {len(pkg['findings'])} findings · attestation sealed · scope sealed")
        csv_text = package_csv(conn, engagement.id)
        _p(f"CSV queue-import: {csv_text.count(chr(10)) - 1} rows")
        if args.out_dir:
            os.makedirs(args.out_dir, exist_ok=True)
            for name, content in (
                ("package.json", dumps_pretty(pkg)),
                ("findings.csv", csv_text),
                ("package.md", package_md(conn, engagement.id)),
            ):
                path = os.path.join(args.out_dir, f"{engagement.id}-{name}")
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(content)
                _p(f"wrote {path}", "dim")

        _header("the demo's honesty")
        _p("this ran against an estate Harch owns, in this process — a reference implementation of the", "dim")
        _p("agent loop, not the autonomous engine. What is REAL here: the scope enforcement, the journal,", "dim")
        _p("the evidence chain, the lifecycle, the recovery — the machinery any target will run through.", "dim")
    return 0


def cmd_verify(args) -> int:
    conn = connect(args.db)
    engagements = EngagementRepository(conn)
    vault = EvidenceVault(conn)
    ok_any = True
    for engagement in engagements.list():
        _header(f"engagement {engagement.id} — {engagement.customer}")
        chain = vault.verify(engagement.id)
        _p(f"evidence chain: {chain.entries} entries · ok {chain.ok}", "ok" if chain.ok else "err")
        if not chain.ok:
            _p(f"first divergence: {chain.first_divergence}", "err", 1)
            ok_any = False
        att = attestation_mod.build(conn, engagement.id)
        verdict = attestation_mod.verify(conn, engagement.id, att)
        _p(f"attestation: seal {verdict.integrity_ok} · chain {verdict.chain_ok} · ok {verdict.ok}", "ok" if verdict.ok else "err")
        if verdict.ok:
            _p(f"scope {att.scope_hash[:24]}… · {att.evidence_count} evidence entries · head {att.evidence_chain_head[:24]}…", "dim", 1)
        else:
            for r in verdict.reasons:
                _p(r, "err", 1)
            ok_any = False
        for run in RunRepository(conn).list(engagement.id):
            ok, div = RunRepository(conn).verify_journal(run.id)
            _p(f"run {run.id} journal: ok {ok}" + (f" · {div}" if div else ""), "ok" if ok else "err", 1)
            ok_any = ok_any and ok
    _p("verify: the whole store re-checked from the bytes", "ok" if ok_any else "err")
    return 0 if ok_any else 1


def cmd_engage(args) -> int:
    conn = connect(args.db)
    engagement = Engagement(id=new_engagement_id(conn), customer=args.customer, created_at=now())
    EngagementRepository(conn).create(engagement)
    AuditRepository(conn).append("harchctl", "engagement.create", engagement.id, None)
    _p(f"engagement {engagement.id} created (draft) for {engagement.customer}")
    return 0


def cmd_authorize(args) -> int:
    conn = connect(args.db)
    engagements = EngagementRepository(conn)
    contract = fixture_lab_scope(args.engagement, "meridian.local", args.port)
    receipt = engagements.authorize_scope(args.engagement, contract)
    AuditRepository(conn).append("harchctl", "scope.authorize", args.engagement, f"v{receipt['version']}")
    _p(f"scope v{receipt['version']} sealed for {args.engagement} · hash {receipt['scope_hash'][:32]}…")
    return 0


def cmd_run(args) -> int:
    conn = connect(args.db)
    transport = {"meridian.local": "127.0.0.1"}
    with FixtureEstate(port=args.fixture_port):
        plan = f"{RETEST_PLAN}:{args.finding}" if args.finding else REF_PLAN
        run = Run(
            id=new_run_id(conn), engagement_id=args.engagement, plan=plan,
            status=RunStatus.PENDING, started_at=now(),
        )
        RunRepository(conn).create(run)
        worker = Worker(conn, transport=transport)
        result = worker.execute(run.id)
        _p(f"run {run.id} ({plan}) → {result.status.value}")
    return 0


def cmd_findings(args) -> int:
    conn = connect(args.db)
    for f in FindingRepository(conn).list(args.engagement):
        _p(f"{f.id} [{f.severity.value:8s}] {f.status.value:10s} {f.title}")
        for e in FindingRepository(conn).events(f.id):
            _p(f"{e.kind.value:20s} {e.actor:8s} {e.reason[:58]}", "dim", 1)
    return 0


def cmd_kill(args) -> int:
    conn = connect(args.db)
    RunRepository(conn).request_kill(args.run, by="harchctl")
    AuditRepository(conn).append("harchctl", "run.kill.request", args.run, None)
    _p(f"kill requested for {args.run} — it stops at the next action boundary")
    return 0


def cmd_recover(args) -> int:
    conn = connect(args.db)
    with FixtureEstate(port=args.fixture_port):
        results = recover(conn, transport={"meridian.local": "127.0.0.1"})
    for r in results:
        _p(f"{r['run']} → {r['status']}")
    _p(f"{len(results)} runs resumed from their journals")
    return 0


def cmd_export(args) -> int:
    conn = connect(args.db)
    if args.format == "json":
        print(dumps_pretty(package_json(conn, args.engagement)))
    elif args.format == "csv":
        print(package_csv(conn, args.engagement))
    else:
        print(package_md(conn, args.engagement))
    return 0


def cmd_serve(args) -> int:
    from .api.app import main as api_main

    api_main()
    return 0


def cmd_journal(args) -> int:
    conn = connect(args.db)
    for e in RunRepository(conn).events(args.run):
        _p(f"#{e.seq:04d} {e.kind.value:20s} {e.ts}", "dim")
        payload = dumps_pretty(e.payload)
        for line in payload.splitlines()[:14]:
            _p(line, "dim", 1)
    ok, div = RunRepository(conn).verify_journal(args.run)
    _p(f"journal chain: ok {ok}" + (f" · {div}" if div else ""), "ok" if ok else "err")
    return 0


# ------------------------------------------------------------------ main --

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="harchctl",
        description=f"harch-core {CORE_VERSION} — the operational kernel of the Harch platform",
    )
    parser.add_argument("--db", default=os.environ.get("HARCH_DB"), help="store path (default: core/var/harch.db)")
    sub = parser.add_subparsers(dest="command", required=True)

    demo = sub.add_parser("demo", help="the whole story on the owned fixture estate")
    demo.add_argument("--fresh", action="store_true", help="use a fresh store (ignores/removes existing)")
    demo.add_argument("--fixture-port", type=int, default=8911)
    demo.add_argument("--out-dir", default=None, help="write the exports here too")
    demo.set_defaults(func=cmd_demo)

    verify = sub.add_parser("verify", help="verify every chain in the store from the bytes")
    verify.set_defaults(func=cmd_verify)

    engage = sub.add_parser("engage", help="create a draft engagement")
    engage.add_argument("--customer", default="HarchCorp Labs (self)")
    engage.set_defaults(func=cmd_engage)

    authorize = sub.add_parser("authorize", help="write + seal the scope contract")
    authorize.add_argument("engagement")
    authorize.add_argument("--port", type=int, default=8911)
    authorize.set_defaults(func=cmd_authorize)

    run_p = sub.add_parser("run", help="execute a run (boots the fixture estate)")
    run_p.add_argument("engagement")
    run_p.add_argument("--finding", default=None, help="retest this finding instead of the reference plan")
    run_p.add_argument("--fixture-port", type=int, default=8911)
    run_p.set_defaults(func=cmd_run)

    findings_p = sub.add_parser("findings", help="the finding queue + each finding's history")
    findings_p.add_argument("engagement")
    findings_p.set_defaults(func=cmd_findings)

    kill = sub.add_parser("kill", help="pull the kill switch on a run")
    kill.add_argument("run")
    kill.set_defaults(func=cmd_kill)

    recover_p = sub.add_parser("recover", help="resume stalled runs from their journals")
    recover_p.add_argument("--fixture-port", type=int, default=8911)
    recover_p.set_defaults(func=cmd_recover)

    export = sub.add_parser("export", help="export the package: json | csv | md")
    export.add_argument("engagement")
    export.add_argument("--format", choices=("json", "csv", "md"), default="md")
    export.set_defaults(func=cmd_export)

    journal = sub.add_parser("journal", help="read a run's journal")
    journal.add_argument("run")
    journal.set_defaults(func=cmd_journal)

    serve = sub.add_parser("serve", help="run the /v1 API")
    serve.set_defaults(func=cmd_serve)

    args = parser.parse_args(argv)
    if args.db is None and args.command not in ("serve",):
        from .storage.db import DEFAULT_DB

        args.db = str(DEFAULT_DB)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
