"""Access — principals, tokens, tenant isolation (ADR-C5).

A principal is an operator or a customer bound to exactly one engagement.
Tokens are random secrets shown once, stored only as sha256, scoped by
permission set, revocable, and resolved per request. What is deliberately
absent is stated in the ADR: no passwords, no resets, no sessions, no SSO —
cohort 01. This is the capability foundation those flows will sit on.
"""

from __future__ import annotations

import secrets
import time

from ..domain.canonical import sha256_hex
from ..storage.errors import Forbidden, NotFound
from ..storage.repositories import now

PERMS = (
    "operate:all",    # operators — the full operational surface
    "read:desk",      # customers — the engagement view
    "read:evidence",  # customers — evidence blobs + chain status
    "export:package",  # customers — JSON/CSV/MD exports
    "run:kill",       # customers + operators — the stop control
    "run:start",      # operators only
    "finding:challenge",  # customers — dispute in writing
    "finding:retest",  # customers + operators — request the retest
)


class SecurityContext:
    def __init__(self, principal: dict, token_id: str, perms: list[str]):
        self.principal_id = principal["id"]
        self.principal_kind = principal["kind"]
        self.principal_name = principal["name"]
        self.engagement_id = principal["engagement_id"]  # None for operators
        self.token_id = token_id
        self.perms = set(perms)

    @property
    def is_operator(self) -> bool:
        return self.principal_kind == "operator"

    def has(self, perm: str) -> bool:
        return "operate:all" in self.perms or perm in self.perms

    def require(self, perm: str) -> None:
        if not self.has(perm):
            raise Forbidden(f"token lacks permission {perm}")

    def require_engagement(self, engagement_id: str) -> None:
        """The tenant gate at the route layer: a customer principal can
        only ever touch its own engagement — operators can touch any."""
        if self.engagement_id is not None and engagement_id != self.engagement_id:
            raise Forbidden("this engagement is not yours")


class AccessRepository:
    def __init__(self, conn):
        self.conn = conn

    def create_principal(self, kind: str, name: str, engagement_id: str | None = None) -> dict:
        pid = f"PRN-{'O' if kind == 'operator' else 'C'}-{secrets.token_hex(3)}"
        self.conn.execute(
            "INSERT INTO principals (id, kind, name, engagement_id, created_at)"
            " VALUES (?,?,?,?,?)",
            (pid, kind, name, engagement_id, now()),
        )
        return self.get_principal(pid)

    def get_principal(self, principal_id: str) -> dict:
        row = self.conn.execute(
            "SELECT * FROM principals WHERE id=?", (principal_id,)
        ).fetchone()
        if not row:
            raise NotFound(f"principal {principal_id}")
        return dict(row)

    def issue_token(self, principal_id: str, perms: list[str],
                    engagement_id: str | None = None) -> tuple[str, dict]:
        """Returns (secret, token_row). The secret is shown once — only its
        sha256 is ever stored."""
        token = "h_" + secrets.token_hex(24)
        tid = f"TKN-{secrets.token_hex(4)}"
        self.conn.execute(
            "INSERT INTO tokens (id, principal_id, token_hash, perms, engagement_id,"
            " created_at) VALUES (?,?,?,?,?,?)",
            (tid, principal_id, sha256_hex(token), _dump(perms), engagement_id, now()),
        )
        return token, self.get_token_row(tid)

    def get_token_row(self, token_id: str) -> dict:
        row = self.conn.execute("SELECT * FROM tokens WHERE id=?", (token_id,)).fetchone()
        if not row:
            raise NotFound(f"token {token_id}")
        return dict(row)

    def resolve(self, bearer: str | None) -> SecurityContext | None:
        """Bearer → SecurityContext. Constant compare by hash; revoked and
        unknown tokens resolve to None — indistinguishable."""
        if not bearer:
            return None
        row = self.conn.execute(
            "SELECT * FROM tokens WHERE token_hash=?", (sha256_hex(bearer),)
        ).fetchone()
        if row is None or row["revoked"]:
            return None
        principal = self.get_principal(row["principal_id"])
        self.conn.execute(
            "UPDATE tokens SET last_used_at=? WHERE id=?", (int(time.time()), row["id"])
        )
        return SecurityContext(principal, row["id"], _load(row["perms"]))

    def revoke(self, token_id: str) -> None:
        self.conn.execute("UPDATE tokens SET revoked=1 WHERE id=?", (token_id,))


def _dump(perms: list[str]) -> str:
    import json

    return json.dumps(sorted(set(perms)))


def _load(text: str) -> list[str]:
    import json

    return list(json.loads(text))
