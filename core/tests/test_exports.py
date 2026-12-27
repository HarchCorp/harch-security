"""The exports — the package's every hash must resolve in the store.

The desk's browser-side generators became store-backed generators; this
test is the integrity claim behind that: each finding's evidence refs
exist as blobs whose bytes hash to the reference, the attestation inside
the package verifies, and the CSV/MD registers agree with the JSON one.
"""

from __future__ import annotations

import csv
import io
import json

from harch_core import exports
from harch_core.domain.canonical import canonical_sha256
from harch_core.domain.run import Run, RunStatus
from harch_core.evidence.vault import EvidenceVault
from harch_core.orchestration.worker import Worker
from harch_core.storage.finding_repo import FindingRepository
from harch_core.storage.repositories import RunRepository, now, new_run_id


def _completed_run(engaged):
    conn = engaged["conn"]
    run = Run(
        id=new_run_id(conn), engagement_id=engaged["engagement_id"],
        plan="reference-agent/v0", status=RunStatus.PENDING, started_at=now(),
    )
    RunRepository(conn).create(run)
    return Worker(conn, transport={"meridian.local": "127.0.0.1"}).execute(run.id)


def test_package_json_evidence_resolves_in_the_store(engaged):
    _completed_run(engaged)
    conn = engaged["conn"]
    package = exports.package_json(conn, engaged["engagement_id"])
    vault = EvidenceVault(conn)

    assert package["format"] == "harch-evidence-package/1.0"
    assert len(package["findings"]) == 3
    findings = FindingRepository(conn).list(engaged["engagement_id"])
    blob_shas = set()
    for finding in package["findings"]:
        assert finding["evidence"], "every finding carries evidence"
        for ref in finding["evidence"]:
            blob = vault.blob(ref["sha256"])  # resolves — or the export lies
            assert canonical_sha256(blob) == ref["sha256"]
            assert blob["run_id"].startswith("RUN-")
            assert blob["action"]["purpose"], "the purpose travels with the proof"
            blob_shas.add(ref["sha256"])
    assert len(blob_shas) >= 4  # control + probe + search + banner reads

    # the attestation inside the package is the sealed artifact
    att = package["attestation"]
    assert att["integrity"]
    assert att["evidence_chain_verified"] is True

    # the scope in the package is the sealed contract
    assert package["scope"]["hash"]
    assert any(t["host"] == "meridian.local" for t in package["scope"]["targets"])


def test_csv_is_the_queue_import_shape(engaged):
    _completed_run(engaged)
    conn = engaged["conn"]
    text = exports.package_csv(conn, engaged["engagement_id"])
    rows = list(csv.reader(io.StringIO(text)))
    assert rows[0] == ["id", "title", "severity", "cvss", "cwe", "status", "endpoint", "component"]
    assert len(rows) == 4  # header + 3 findings
    idor_row = next(r for r in rows[1:] if r[0].endswith("2") or "object-level" in r[1])
    assert idor_row[2] == "medium" and idor_row[3] == "6.5" and idor_row[4] == "CWE-284"


def test_md_index_agrees_with_the_json(engaged):
    _completed_run(engaged)
    conn = engaged["conn"]
    md = exports.package_md(conn, engaged["engagement_id"])
    package = exports.package_json(conn, engaged["engagement_id"])
    for finding in package["findings"]:
        assert finding["id"] in md and finding["title"] in md
    assert package["attestation"]["evidence_chain_head"][:24] in md


def test_authorized_blob_never_contains_the_bearer_token(engaged):
    """The covenant, enforced by the bytes: credentials are redacted at
    capture, so no evidence blob — and no export of them — carries one."""
    _completed_run(engaged)
    conn = engaged["conn"]
    for row in conn.execute("SELECT canonical_json FROM evidence_blobs"):
        assert "meridian-token-a" not in row[0]
        assert "meridian-token-b" not in row[0]
    package_text = json.dumps(exports.package_json(conn, engaged["engagement_id"]))
    assert "meridian-token" not in package_text
