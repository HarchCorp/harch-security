"""SQLite (WAL) connection + migration runner — ADR-C6.

One file per installation (HARCH_DB env, default core/var/harch.db).
Migrations are ordered, checksumed SQL applied inside one transaction each,
recorded in schema_migrations. Plain SQL, no ORM: the queries live where
engineers read them. BEGIN IMMEDIATE leases give the single-worker honesty
its teeth.
"""

from __future__ import annotations

import os
import sqlite3
import time
from pathlib import Path

from .migrations import MIGRATIONS

DEFAULT_DB = Path(__file__).resolve().parent.parent.parent / "var" / "harch.db"


def connect(db_path: str | Path | None = None) -> sqlite3.Connection:
    """Open (and migrate) the operational store. WAL mode, foreign keys on,
    deterministic row ordering (nothing may depend on insertion rowid order for
    correctness — every read orders explicitly)."""
    path = Path(db_path or os.environ.get("HARCH_DB") or DEFAULT_DB)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path), timeout=30, isolation_level=None, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("PRAGMA synchronous=NORMAL")
    _migrate(conn)
    return conn


def _migrate(conn: sqlite3.Connection) -> None:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS schema_migrations ("
        "id INTEGER PRIMARY KEY, name TEXT NOT NULL, applied_at INTEGER NOT NULL)"
    )
    applied = {row["id"] for row in conn.execute("SELECT id FROM schema_migrations")}
    for m in MIGRATIONS:
        if m["id"] in applied:
            continue
        statements = [s.strip() for s in m["sql"].split(";") if s.strip()]
        conn.execute("BEGIN IMMEDIATE")
        try:
            for stmt in statements:
                conn.execute(stmt)
            conn.execute(
                "INSERT INTO schema_migrations (id, name, applied_at) VALUES (?, ?, ?)",
                (m["id"], m["name"], int(time.time())),
            )
            conn.execute("COMMIT")
        except Exception:
            conn.execute("ROLLBACK")
            raise
