# -*- coding: utf-8 -*-
"""api/report.py — Harch Security scan-result report intake (Chantier 39).

The bridge between the free scan and the assessment offer (second rung of
the ladder): after a scan, the visitor can ask for the report by email.
This function validates the scan token (issued by /api/scan), stores the
request with the scan summary attached (same storage cascade as /api/lead:
Blob when BLOB_STORE_ID exists, logged otherwise), and answers honestly.

Token design (stateless, no DB, no PII in the token itself):
  token = base64url(payload) + "." + hex(hmac_sha256(secret, payload))
  payload = {"h": host, "q": qv_count, "p": pq_kex_bool, "t": unix_time}
The secret is SCAN_TOKEN_SECRET (env var). If unset, the function refuses
to issue/validate tokens (a startup-time value the founder sets once).
Never invents: if the token is bad, the caller is told so, plainly.

Privacy: the token carries the hostname and verdict counts only — no name,
no email. The email given for the report is submitted here and stored with
the request, exactly like the contact form, under the same policy.
"""
from http.server import BaseHTTPRequestHandler
import base64
import hashlib
import hmac
import json
import os
import time
import uuid

MAX_BODY = 4 * 1024
MAX_TOKENS = 5            # estate scan: up to 5 hosts per report request
TOKEN_TTL = 6 * 3600          # a scan result is valuable for 6 hours

def _derive_secret():
    """SCAN_TOKEN_SECRET if set; else derive from Vercel runtime env vars
    (auto-injected into every function — no dashboard setup needed). The
    derivation is stable within a project, so tokens survive redeploys."""
    explicit = os.environ.get("SCAN_TOKEN_SECRET", "")
    if explicit:
        return explicit.encode("utf-8")
    basis = (os.environ.get("VERCEL_PROJECT_ID", "") + ":" +
             os.environ.get("VERCEL_ENV", "") + ":harch-scan-tokens-v1")
    if os.environ.get("VERCEL_PROJECT_ID"):
        return hashlib.sha256(basis.encode("utf-8")).hexdigest().encode("ascii")
    return None

SECRET = _derive_secret()


# ---------------------------------------------------------------------------
# token helpers (pure)
# ---------------------------------------------------------------------------
def _b64e(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def _b64d(s):
    pad = "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s + pad)


def make_token(host, qv, pq_kex):
    payload = json.dumps({"h": host, "q": qv, "p": pq_kex, "t": int(time.time())},
                         separators=(",", ":")).encode("utf-8")
    sig = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    return _b64e(payload) + "." + sig


def check_token(token):
    """Returns the payload dict or None (bad/absent/expired)."""
    if not SECRET or not token or not isinstance(token, str):
        return None
    parts = token.split(".")
    if len(parts) != 2:
        return None
    body, sig = parts
    try:
        payload = _b64d(body)
    except Exception:
        return None
    good = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(good, sig):
        return None
    try:
        d = json.loads(payload.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return None
    if not isinstance(d, dict) or not isinstance(d.get("t"), int):
        return None
    if abs(time.time() - d["t"]) > TOKEN_TTL:
        return None
    if not isinstance(d.get("h"), str) or len(d["h"]) > 253:
        return None
    return d


# ---------------------------------------------------------------------------
# shared lead-storage path (identical cascade to api/lead.py)
# ---------------------------------------------------------------------------
def _store(record):
    import sys
    store_id = os.environ.get("BLOB_STORE_ID")
    if store_id:
        try:
            from vercel.blob.sync import put_blob
            pathname = "leads/%s.json" % record["ref"].lower()
            put_blob(pathname, json.dumps(record, ensure_ascii=False).encode("utf-8"),
                     access="private", content_type="application/json",
                     add_random_suffix=True)
            return "blob", pathname
        except Exception as e:  # noqa: BLE001
            sys.stderr.write("[report] blob attempt failed: %r\n" % (e,))
    import sys as _s
    try:
        _s.stderr.write("[LEAD] %s\n" % json.dumps(record, ensure_ascii=False))
    except Exception:
        pass
    return "logged", "function-log"


def submit_report_request(payload):
    """Validate the scan token(s) + email, store the request. Returns the response.

    Chantier 41: `payload["tokens"]` may carry up to 5 scan tokens (estate
    scan). The record then stores the per-host verdicts plus an estate
    summary — a lead pre-qualified across its estate, not one host.
    A single `token` keeps the previous single-host record shape.
    """
    if not isinstance(payload, dict):
        raise ValueError("bad_payload")
    # --- token(s): single (legacy) or batch (estate, max 5)
    batch = payload.get("tokens")
    results = []
    if isinstance(batch, list) and batch:
        if len(batch) > MAX_TOKENS:
            raise ValueError("tokens")
        for tok in batch:
            if not isinstance(tok, str):
                raise ValueError("token")
            d = check_token(tok)
            if d is None:
                raise ValueError("token")
            results.append(d)
        # dedupe by host (a visitor re-scanning the same host adds nothing)
        seen = set()
        dedup = []
        for d in results:
            if d["h"] not in seen:
                seen.add(d["h"])
                dedup.append(d)
        results = dedup
    else:
        token = payload.get("token") or ""
        data = check_token(token)
        if data is None:
            raise ValueError("token")
        results = [data]
    email = (payload.get("email") or "").strip()
    if not isinstance(email, str) or len(email) > 254 or "@" not in email \
            or "." not in email.split("@")[-1] or " " in email:
        raise ValueError("email")
    locale = payload.get("locale") or "en"
    if locale not in ("en", "fr"):
        locale = "en"
    # elapsed anti-spam (reuse the lead threshold; the panel is small)
    try:
        elapsed_ms = int(payload.get("elapsed_ms", 0))
    except (TypeError, ValueError):
        elapsed_ms = 0
    if elapsed_ms and elapsed_ms < 2500:
        raise ValueError("spam")
    ref = "HAR-" + uuid.uuid4().hex[:10].upper()
    received_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if len(results) > 1:
        # estate record: per-host verdicts + summary
        hosts = [dict(host=d["h"], quantum_vulnerable=d.get("q"), pq_kex=d.get("p"),
                      scanned_at=d.get("t")) for d in results]
        qv_hosts = sum(1 for h in hosts if h["quantum_vulnerable"])
        pq_hosts = sum(1 for h in hosts if h["pq_kex"])
        record = dict(
            ref=ref, received_at=received_at,
            source="pqc-scan-report-estate",
            locale=locale, email=email,
            scanned_hosts=hosts,
            estate_summary=dict(hosts=len(hosts), quantum_vulnerable_hosts=qv_hosts,
                                pq_kex_hosts=pq_hosts),
        )
    else:
        d = results[0]
        record = dict(
            ref=ref, received_at=received_at,
            source="pqc-scan-report",
            locale=locale, email=email,
            scanned_host=d["h"],
            scan_verdict=dict(quantum_vulnerable=d.get("q"), pq_kex=d.get("p"),
                              scanned_at=d.get("t")),
        )
    mode, detail = _store(record)
    if len(results) > 1:
        note = ("Estate report request recorded. The verdicts for all scanned "
                "hosts are attached; we will reply to the email you gave, with "
                "the estate findings and what the NIST IR 8547 schedule means "
                "for each host." if locale == "en" else
                "Demande de rapport de parc enregistrée. Les verdicts de tous les "
                "hôtes scannés sont joints ; nous répondrons à l'e-mail indiqué, avec "
                "les constats et ce que le calendrier NIST IR 8547 signifie pour "
                "chaque hôte.")
    else:
        note = ("Report request recorded. The scan verdict is attached; we will "
                "reply to the email you gave, with the findings and what the "
                "NIST IR 8547 schedule means for the scanned host." if locale == "en" else
                "Demande de rapport enregistrée. Le verdict du scan est joint ; nous "
                "répondrons à l'e-mail indiqué, avec les constats et ce que le calendrier "
                "NIST IR 8547 signifie pour l'hôte scanné.")
    return dict(ok=True, ref=ref, storage_mode=mode, storage_detail=detail,
                received_at=received_at, note=note)


class handler(BaseHTTPRequestHandler):

    def _send(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BODY:
            return self._send(400, dict(ok=False, error="bad_request", code="size"))
        raw = self.rfile.read(n)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return self._send(400, dict(ok=False, error="bad_request", code="json"))
        try:
            return self._send(200, submit_report_request(payload))
        except ValueError as e:
            code = str(e) or "invalid"
            if code == "spam":
                return self._send(200, dict(
                    ok=True, ref="HAR-" + uuid.uuid4().hex[:10].upper(),
                    storage_mode="logged", storage_detail="function-log",
                    received_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    note=""))
            if code == "token":
                return self._send(401, dict(ok=False, error="invalid_token",
                                            code="token"))
            return self._send(400, dict(ok=False, error="invalid_field", code=code))

    def do_GET(self):
        # probe: states whether tokens are enabled (secret configured) —
        # the page needs to know before showing the email step
        return self._send(200, dict(ok=True, endpoint="report",
                                    tokens_enabled=bool(SECRET),
                                    version="1.0.0-chantier39"))

    def log_message(self, fmt, *args):
        pass
