"""The ordered schema migrations. Append-only: never edit an applied one."""

MIGRATIONS = [
    {
        "id": 1,
        "name": "operational-core-v0",
        "sql": """
CREATE TABLE engagements (
    id TEXT PRIMARY KEY,
    customer TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('draft','authorized','closed')),
    created_at INTEGER NOT NULL,
    authorized_at INTEGER,
    closed_at INTEGER
);

CREATE TABLE scope_versions (
    seq INTEGER PRIMARY KEY AUTOINCREMENT,
    engagement_id TEXT NOT NULL REFERENCES engagements(id),
    version INTEGER NOT NULL,
    contract_json TEXT NOT NULL,
    scope_hash TEXT NOT NULL,
    scope_hmac TEXT NOT NULL,
    reason TEXT NOT NULL,
    created_at INTEGER NOT NULL,
    UNIQUE (engagement_id, version)
);

CREATE TABLE principals (
    id TEXT PRIMARY KEY,
    kind TEXT NOT NULL CHECK (kind IN ('operator','customer')),
    name TEXT NOT NULL,
    engagement_id TEXT,
    created_at INTEGER NOT NULL
);

CREATE TABLE tokens (
    id TEXT PRIMARY KEY,
    principal_id TEXT NOT NULL REFERENCES principals(id),
    token_hash TEXT NOT NULL UNIQUE,
    perms TEXT NOT NULL,
    engagement_id TEXT,
    revoked INTEGER NOT NULL DEFAULT 0,
    created_at INTEGER NOT NULL,
    last_used_at INTEGER
);

CREATE TABLE runs (
    id TEXT PRIMARY KEY,
    engagement_id TEXT NOT NULL REFERENCES engagements(id),
    plan TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('pending','running','stalled','completed','failed','killed')),
    started_at INTEGER,
    finished_at INTEGER,
    journal_head TEXT,
    lease_worker TEXT,
    lease_until INTEGER,
    kill_requested INTEGER NOT NULL DEFAULT 0,
    kill_by TEXT,
    kill_at INTEGER
);
CREATE INDEX idx_runs_engagement ON runs(engagement_id);

CREATE TABLE run_events (
    seq INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT NOT NULL REFERENCES runs(id),
    ts INTEGER NOT NULL,
    kind TEXT NOT NULL,
    payload TEXT NOT NULL,
    idempotency_key TEXT,
    prev_hash TEXT NOT NULL,
    hash TEXT NOT NULL,
    UNIQUE (run_id, idempotency_key)
);
CREATE INDEX idx_run_events_run ON run_events(run_id, seq);

CREATE TABLE evidence_blobs (
    sha256 TEXT PRIMARY KEY,
    canonical_json TEXT NOT NULL,
    created_at INTEGER NOT NULL
);

CREATE TABLE evidence_log (
    seq INTEGER PRIMARY KEY AUTOINCREMENT,
    engagement_id TEXT NOT NULL REFERENCES engagements(id),
    ts INTEGER NOT NULL,
    blob_sha256 TEXT NOT NULL REFERENCES evidence_blobs(sha256),
    prev_hash TEXT NOT NULL,
    entry_hash TEXT NOT NULL
);
CREATE INDEX idx_evidence_log_engagement ON evidence_log(engagement_id, seq);

CREATE TABLE findings (
    id TEXT PRIMARY KEY,
    engagement_id TEXT NOT NULL REFERENCES engagements(id),
    first_run_id TEXT NOT NULL,
    signature_key TEXT NOT NULL,
    title TEXT NOT NULL,
    severity TEXT NOT NULL CHECK (severity IN ('critical','high','medium','low','info')),
    cwe TEXT,
    cvss TEXT,
    cvss_vector TEXT,
    endpoint TEXT,
    component TEXT,
    status TEXT NOT NULL CHECK (status IN ('candidate','reported','challenged','closed','regressed','dropped')),
    evidence_refs TEXT NOT NULL DEFAULT '[]',
    remediation TEXT,
    created_at INTEGER NOT NULL,
    closed_at INTEGER
);
CREATE INDEX idx_findings_engagement ON findings(engagement_id);
CREATE UNIQUE INDEX idx_findings_signature ON findings(engagement_id, signature_key);

CREATE TABLE finding_events (
    seq INTEGER PRIMARY KEY AUTOINCREMENT,
    finding_id TEXT NOT NULL REFERENCES findings(id),
    ts INTEGER NOT NULL,
    kind TEXT NOT NULL,
    actor TEXT NOT NULL,
    reason TEXT NOT NULL,
    payload TEXT NOT NULL DEFAULT '{}'
);
CREATE INDEX idx_finding_events_finding ON finding_events(finding_id, seq);

CREATE TABLE rate_state (
    engagement_id TEXT PRIMARY KEY,
    tokens REAL NOT NULL,
    updated_at REAL NOT NULL
);

CREATE TABLE audit_log (
    seq INTEGER PRIMARY KEY AUTOINCREMENT,
    ts INTEGER NOT NULL,
    actor TEXT NOT NULL,
    action TEXT NOT NULL,
    subject TEXT,
    detail TEXT
);
""",
    },
]
