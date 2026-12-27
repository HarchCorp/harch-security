"""The evidence vault — content-addressed blobs + the hash chain (ADR-C3).

filing(): canonicalize the record, sha256 it as identity, store the blob
(only if new), append one entry to the engagement's chain. The entry hash
covers seq, prev_hash, blob hash and ts. verify(): walk the entire chain
from the bytes, recompute every hash, check every link, check every blob's
content, check monotonic order — and name the first divergence. Mutation,
removal and reordering are all detected: the tests prove each one.

The record that goes into a blob is decided here once: request as sent with
credentials redacted at capture time, response as received (excerpted),
the enforcement decision that permitted it, the agent's declared purpose.
"""

from __future__ import annotations

import json

from ..domain.canonical import GENESIS_HASH, canonical_json, canonical_sha256
from ..domain.evidence import ChainVerification, EvidenceReceipt
from ..storage.errors import NotFound
from ..storage.repositories import now


def _redact(headers: dict, redact_list: list[str]) -> dict:
    out = {}
    for k, v in (headers or {}).items():
        out[k] = "REDACTED" if k.lower() in {r.lower() for r in redact_list} else v
    return out


# keys whose VALUES are credentials wherever they appear in a JSON body —
# the covenant's line: a session the platform holds in memory to continue
# the run is operational state; a session captured forever in evidence is
# a leaked credential
_CREDENTIAL_BODY_KEYS = {
    "token", "access_token", "refresh_token", "id_token", "session",
    "sessionid", "session_id", "secret", "password", "api_key", "apikey",
    "private_key", "client_secret",
}


def _redact_body(text: str | None, limit: int) -> str:
    """Excerpt a body, redacting credential values if the body is JSON."""
    if text is None:
        return ""
    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return text[:limit]

    def _walk(node):
        if isinstance(node, dict):
            return {
                k: ("REDACTED" if k.lower() in _CREDENTIAL_BODY_KEYS and isinstance(v, str) else _walk(v))
                for k, v in node.items()
            }
        if isinstance(node, list):
            return [_walk(v) for v in node]
        return node

    return canonical_json(_walk(parsed))[:limit]


def build_record(
    *, engagement_id: str, run_id: str, step_key: str, action, decision,
    response_status: int | None, response_reason: str | None,
    response_headers: dict | None, body_excerpt: str, elapsed_ms: int | None,
    captured_at: int, data_handling,
) -> dict:
    """Assemble the canonical evidence record with redaction applied at
    capture time — credentials never enter storage in the first place."""
    request_section = {
        "method": action.method,
        "host": action.host,
        "port": action.port,
        "path": action.path,
        "headers": _redact(action.headers, data_handling.redact_request_headers),
        "body_sha256": canonical_sha256(action.body) if action.body else None,
        "body_excerpt": _redact_body(action.body, data_handling.body_excerpt_bytes),
        "purpose": action.purpose,
    }
    response_section = {
        "status": response_status,
        "reason": response_reason,
        "headers": _redact(response_headers or {}, data_handling.redact_response_headers),
        "body_excerpt": _redact_body(body_excerpt, data_handling.body_excerpt_bytes),
        "elapsed_ms": elapsed_ms,
    }
    return {
        "engagement_id": engagement_id,
        "run_id": run_id,
        "step_key": step_key,
        "action": action.model_dump(exclude={"headers", "body"}),
        "decision": decision.model_dump(),
        "request": request_section,
        "response": response_section,
        "captured_at": captured_at,
    }


class EvidenceVault:
    def __init__(self, conn, tenant: str | None = None):
        self.conn = conn
        self.tenant = tenant

    def _scope_tenant(self, engagement_id: str) -> None:
        if self.tenant is not None and engagement_id != self.tenant:
            raise NotFound(f"engagement {engagement_id}")

    def filing(self, record: dict, engagement_id: str) -> EvidenceReceipt:
        """Store (if new) + chain-append one evidence record. One transaction:
        blob and entry commit together or not at all."""
        self._scope_tenant(engagement_id)
        blob = canonical_json(record)
        sha = canonical_sha256(record)
        ts = now()
        self.conn.execute("BEGIN IMMEDIATE")
        try:
            self.conn.execute(
                "INSERT OR IGNORE INTO evidence_blobs (sha256, canonical_json, created_at)"
                " VALUES (?,?,?)",
                (sha, blob, ts),
            )
            prev_row = self.conn.execute(
                "SELECT entry_hash FROM evidence_log WHERE engagement_id=?"
                " ORDER BY seq DESC LIMIT 1",
                (engagement_id,),
            ).fetchone()
            prev_hash = prev_row["entry_hash"] if prev_row else GENESIS_HASH
            seq = self.conn.execute(
                "SELECT COALESCE(MAX(seq),0)+1 AS s FROM evidence_log"
            ).fetchone()["s"]
            entry_hash = canonical_sha256(
                {"seq": seq, "prev_hash": prev_hash, "blob_sha256": sha, "ts": ts}
            )
            self.conn.execute(
                "INSERT INTO evidence_log (seq, engagement_id, ts, blob_sha256,"
                " prev_hash, entry_hash) VALUES (?,?,?,?,?,?)",
                (seq, engagement_id, ts, sha, prev_hash, entry_hash),
            )
            self.conn.execute("COMMIT")
        except Exception:
            self.conn.execute("ROLLBACK")
            raise
        return EvidenceReceipt(blob_sha256=sha, seq=seq, entry_hash=entry_hash, prev_hash=prev_hash)

    def blob(self, sha: str) -> dict:
        row = self.conn.execute(
            "SELECT canonical_json FROM evidence_blobs WHERE sha256=?", (sha,)
        ).fetchone()
        if not row:
            raise NotFound(f"evidence blob {sha[:12]}…")
        blob = json.loads(row["canonical_json"])
        if self.tenant is not None and blob.get("engagement_id") != self.tenant:
            raise NotFound(f"evidence blob {sha[:12]}…")
        return blob

    def entries(self, engagement_id: str) -> list[dict]:
        self._scope_tenant(engagement_id)
        return [
            {
                "seq": r["seq"], "ts": r["ts"], "blob_sha256": r["blob_sha256"],
                "prev_hash": r["prev_hash"], "entry_hash": r["entry_hash"],
            }
            for r in self.conn.execute(
                "SELECT * FROM evidence_log WHERE engagement_id=? ORDER BY seq",
                (engagement_id,),
            )
        ]

    def head(self, engagement_id: str) -> str | None:
        self._scope_tenant(engagement_id)
        row = self.conn.execute(
            "SELECT entry_hash FROM evidence_log WHERE engagement_id=?"
            " ORDER BY seq DESC LIMIT 1",
            (engagement_id,),
        ).fetchone()
        return row["entry_hash"] if row else None

    def count(self, engagement_id: str) -> int:
        self._scope_tenant(engagement_id)
        row = self.conn.execute(
            "SELECT COUNT(*) AS c FROM evidence_log WHERE engagement_id=?",
            (engagement_id,),
        ).fetchone()
        return row["c"]

    def verify(self, engagement_id: str) -> ChainVerification:
        """The whole chain, re-checked from the bytes (ADR-C3 §3)."""
        checked_at = now()
        prev = GENESIS_HASH
        last_hash = None
        for r in self.conn.execute(
            "SELECT * FROM evidence_log WHERE engagement_id=? ORDER BY seq",
            (engagement_id,),
        ):
            entry_hash = canonical_sha256(
                {"seq": r["seq"], "prev_hash": r["prev_hash"],
                 "blob_sha256": r["blob_sha256"], "ts": r["ts"]}
            )
            if r["prev_hash"] != prev:
                return ChainVerification(
                    engagement_id=engagement_id, ok=False, entries=r["seq"],
                    head=last_hash, first_divergence=f"seq {r['seq']}: prev_hash breaks the chain",
                    checked_at=checked_at,
                )
            if r["entry_hash"] != entry_hash:
                return ChainVerification(
                    engagement_id=engagement_id, ok=False, entries=r["seq"],
                    head=last_hash, first_divergence=f"seq {r['seq']}: entry hash does not cover the row",
                    checked_at=checked_at,
                )
            blob = self.conn.execute(
                "SELECT canonical_json FROM evidence_blobs WHERE sha256=?",
                (r["blob_sha256"],),
            ).fetchone()
            if blob is None:
                return ChainVerification(
                    engagement_id=engagement_id, ok=False, entries=r["seq"],
                    head=last_hash,
                    first_divergence=f"seq {r['seq']}: blob {r['blob_sha256'][:12]}… missing",
                    checked_at=checked_at,
                )
            if canonical_sha256(json.loads(blob["canonical_json"])) != r["blob_sha256"]:
                return ChainVerification(
                    engagement_id=engagement_id, ok=False, entries=r["seq"],
                    head=last_hash,
                    first_divergence=f"seq {r['seq']}: blob content does not match its hash",
                    checked_at=checked_at,
                )
            prev = r["entry_hash"]
            last_hash = r["entry_hash"]
        return ChainVerification(
            engagement_id=engagement_id, ok=True,
            entries=self.count(engagement_id), head=last_hash,
            checked_at=checked_at,
        )
