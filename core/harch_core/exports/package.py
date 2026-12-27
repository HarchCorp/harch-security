"""Exports — the evidence package, from the real store (the desk's station
06, made operational: the generators that ran in the browser now read the
operational record). Three registers:
- JSON — the machine file: findings with evidence hashes, scope, attestation
- CSV  — the triage import: the industry's generic finding-queue shape
- MD   — the human read: the package index
Every reference in every register resolves in the store — the export test
proves each blob hash exists.
"""

from __future__ import annotations

import csv
import io
import json

from .. import attestation as attestation_mod
from ..evidence.vault import EvidenceVault
from ..storage.finding_repo import FindingRepository
from ..storage.repositories import EngagementRepository


def _finding_public(f) -> dict:
    return {
        "id": f.id,
        "title": f.title,
        "severity": f.severity.value,
        "status": f.status.value,
        "cwe": f.cwe,
        "cvss": f.cvss,
        "cvss_vector": f.cvss_vector,
        "endpoint": f.endpoint,
        "component": f.component,
        "signature_key": f.signature_key,
        "remediation": f.remediation,
        "first_seen_run": f.first_run_id,
        "evidence": [
            {"label": r.label, "sha256": r.blob_sha256, "chain_entry": r.chain_entry_hash}
            for r in f.evidence_refs
        ],
    }


def package_json(conn, engagement_id: str, tenant: str | None = None) -> dict:
    engagements = EngagementRepository(conn, tenant=tenant)
    engagement = engagements.get(engagement_id)
    contract, scope_hash, scope_hmac, version = engagements.current_scope(engagement_id)
    findings = FindingRepository(conn, tenant=tenant)
    att = attestation_mod.build(conn, engagement_id, tenant=tenant)
    return {
        "format": "harch-evidence-package/1.0",
        "engagement": {
            "id": engagement.id,
            "customer": engagement.customer,
            "status": engagement.status.value,
        },
        "scope": {
            "version": contract.version,
            "hash": scope_hash,
            "seal": scope_hmac[:16] + "…",
            "targets": [t.model_dump() for t in contract.targets],
            "exclusions": [e.model_dump() for e in contract.exclusions],
            "rate": contract.rate.model_dump(),
            "window": contract.window.model_dump(),
        },
        "attestation": att.model_dump(),
        "findings": [_finding_public(f) for f in findings.list(engagement_id)],
    }


def package_csv(conn, engagement_id: str, tenant: str | None = None) -> str:
    """The queue-import shape (the industry's generic finding import:
    id, title, severity, cvss, cwe, status, endpoint, component)."""
    findings = FindingRepository(conn, tenant=tenant)
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["id", "title", "severity", "cvss", "cwe", "status", "endpoint", "component"])
    for f in findings.list(engagement_id, include_dropped=False):
        writer.writerow([
            f.id, f.title, f.severity.value, f.cvss or "", f.cwe or "",
            f.status.value, f.endpoint or "", f.component or "",
        ])
    return out.getvalue()


def package_md(conn, engagement_id: str, tenant: str | None = None) -> str:
    engagements = EngagementRepository(conn, tenant=tenant)
    engagement = engagements.get(engagement_id)
    findings = FindingRepository(conn, tenant=tenant)
    vault = EvidenceVault(conn, tenant=tenant)
    att = attestation_mod.build(conn, engagement_id, tenant=tenant)
    lines = [
        f"# Evidence package — {engagement.id}",
        "",
        f"Customer: {engagement.customer} · engagement {engagement.id} ({engagement.status.value})",
        f"Scope commitment: `{att.scope_hash[:24]}…` (version {att.scope_version})",
        "",
        "## Findings",
        "",
    ]
    for f in findings.list(engagement_id):
        cvss = f" · CVSS {f.cvss}" if f.cvss else ""
        lines.append(f"- **{f.id} — {f.title}** ({f.severity.value}{cvss}) — {f.status.value}")
        lines.append(f"  evidence: {', '.join(r.blob_sha256[:12] + '…' for r in f.evidence_refs) or '—'}")
    lines += [
        "",
        "## Evidence chain",
        "",
        f"{att.evidence_count} entries · head `{att.evidence_chain_head[:24]}…` · verified: {att.evidence_chain_verified}",
        f"{att.actions_allowed} actions allowed · {att.actions_denied} denied at the boundary",
        "",
        "Generated from the operational record by harch-core. Every hash resolves in the store.",
        "",
    ]
    return "\n".join(lines)


def dumps_pretty(obj: dict) -> str:
    return json.dumps(obj, indent=2, sort_keys=True)
