# -*- coding: utf-8 -*-
"""api/lead.py — Harch Security contact-form intake (Chantier 37).

Receives the contact form server-side so a lead never depends on the
visitor's mail client (the previous mailto-only path silently died at
harchsecurity.tech — the domain has no MX record yet).

DEFENSIVE ONLY + privacy-first: the payload is the form's own fields,
nothing else. No IP logging, no fingerprinting, no cookies.

Storage modes (first available wins, reported honestly in the response):
  1. "blob"     — Vercel Blob store when BLOB_STORE_ID is configured
                  (founder sets it once in the dashboard; then leads persist
                  durably). Needs the `vercel` package — optional import.
  2. "logged"  — the submission JSON is written to the function's stderr,
                  which Vercel retains in the project's function logs. Not a
                  durable database — an incident-scene hold-open until Blob
                  is configured. Stated plainly in the API response.

Anti-spam (ported from the client's Chantier 24 logic to the server, where
it can't be bypassed):
  - honeypot field must be empty
  - time-trap: elapsed form-fill time < 4 s → rejected
  - payload size cap, field length caps, email shape check

The response returns a tracking reference the visitor can quote. That same
reference is embedded in the stored record, tying the two together.
"""
from http.server import BaseHTTPRequestHandler
import json
import sys
import time
import uuid

MAX_BODY = 8 * 1024        # 8 KB — a form, not a file upload
MAX_FIELD = 2000           # per-field cap (message gets more)
MAX_MSG = 4000
MIN_FORM_SECONDS = 2.5     # time-trap threshold — matches the client's
                            # pre-check (2500 ms); a fast human still passes
# Chantier 122 : « block » — demande d'activation d'un bloc Recensement
# (le mur du 6e hôte). Même canal, même confidentialité : le fondateur
# facture manuellement par e-mail — pas de formulaire de paiement.
ALLOWED_TOPICS = {"demo", "audit", "incident", "partner", "signup", "block", "other"}
ALLOWED_SIZES = {"1-49", "50-249", "250-999", "1000+", "unknown"}
ALLOWED_WHEN = {"now", "month", "quarter", "explore"}
ALLOWED_SECTORS_LEN = 64   # free text, capped

STORAGE_MODE = None


def _field_ok(v, cap):
    return isinstance(v, str) and 0 < len(v) <= cap


def _email_ok(v):
    if not isinstance(v, str) or len(v) > 254:
        return False
    return ("@" in v and "." in v.split("@")[-1]
            and all(c not in v for c in (" ", "\t", "\n", "\r")))


def _new_ref():
    return "HAR-" + uuid.uuid4().hex[:10].upper()


# ---------------------------------------------------------------------------
# Chantier 114 — revenue last-mile: GitHub issue relay (env-gated, optional)
# ---------------------------------------------------------------------------
def _relay_github(record, source):
    """Optional GitHub-issue relay (Chantier 114).

    When GITHUB_LEADS_TOKEN is set in the project environment, every stored
    lead ALSO opens one issue in GITHUB_LEADS_REPO (default
    HarchCorp/harch-security, private). GitHub emails the repo owner within
    seconds of a new issue — the notification last-mile that was missing while
    leads lived only in function logs nobody reads.

    Disabled entirely (returns None, zero network calls) until the founder
    sets the env var in the Vercel dashboard — see docs/leads-activation.md.
    Never raises and never blocks storage: a relay failure still leaves the
    lead in the log line. The token is never echoed in any error, response or
    log line.
    """
    import os
    import urllib.request
    import urllib.error
    token = (os.environ.get("GITHUB_LEADS_TOKEN") or "").strip()
    if not token:
        return None
    repo = (os.environ.get("GITHUB_LEADS_REPO") or "HarchCorp/harch-security").strip("/")
    ref = record.get("ref", "?")
    topic = record.get("topic") or record.get("source") or "?"
    title = "Lead %s — %s — %s" % (ref, topic, record.get("company", "(no company)"))
    rows = [("received_at", record.get("received_at", "")),
            ("locale", record.get("locale", "")),
            ("name", record.get("name", "")),
            ("email", record.get("email", "")),
            ("company", record.get("company", "(not given)")),
            ("sector", record.get("sector", "")),
            ("topic", topic),
            ("size", record.get("size", "")),
            ("when", record.get("when", ""))]
    for extra in ("scanned_host", "scanned_hosts", "estate_summary",
                  "scan_verdict", "source"):
        if extra in record:
            rows.append((extra, json.dumps(record[extra], ensure_ascii=False)))
    lines = ["**Lead record %s** (source: %s)" % (ref, source), "",
             "| field | value |", "| --- | --- |"]
    for k, v in rows:
        lines.append("| %s | %s |" % (k, str(v).replace("|", "/")))
    if record.get("message"):
        lines.append("| message | %s |" % str(record["message"]).replace("|", "/"))
    lines += ["",
              "**Action**: reply to `%s` — quote the reference `%s` in any follow-up." % (record.get("email", ""), ref),
              "_Personal data: handled under the site privacy policy; delete this issue once the lead is handled._"]
    url = "https://api.github.com/repos/%s/issues" % repo
    req = urllib.request.Request(
        url,
        data=json.dumps({"title": title, "body": "\n".join(lines)},
                        ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": "token " + token,
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "harch-lead-relay",
                 "Content-Type": "application/json; charset=utf-8"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read().decode("utf-8") or "{}")
            return data.get("html_url") or ("issue #%s" % data.get("number", "?"))
    except urllib.error.HTTPError as e:
        try:
            e.read()  # drain the error body so the socket closes cleanly
        except Exception:
            pass
        sys.stderr.write("[lead] github relay failed: http_%s\n"
                         % getattr(e, "code", "?"))
    except Exception as e:  # noqa: BLE001 — a relay failure never loses the lead
        sys.stderr.write("[lead] github relay failed: %s\n" % type(e).__name__)
    return None


def _store_lead(record):
    """Notification relay + storage: GitHub issue (optional) + Blob (optional)
    → logged fallback.
    Returns (storage_mode, detail). Never raises — a lead must not be lost
    because storage hiccupped; it falls to 'logged' with the record in stderr.
    """
    # --- GitHub relay (Chantier 114): the notification last-mile. Runs first
    # because it is the channel the founder actually sees; the log line below
    # remains the durable audit trail in every mode.
    issue = _relay_github(record, "contact-form")
    # --- Blob path (optional; works the moment BLOB_STORE_ID exists)
    store_id = None
    try:
        import os
        store_id = os.environ.get("BLOB_STORE_ID")
    except Exception:
        store_id = None
    if store_id:
        try:
            from vercel.blob.sync import put_blob
            pathname = "leads/%s.json" % record["ref"].lower()
            put_blob(pathname, json.dumps(record, ensure_ascii=False).encode("utf-8"),
                     access="private", content_type="application/json",
                     add_random_suffix=True)
            if issue:
                record["relay"] = issue
                return "blob+github", pathname + " + issue"
            return "blob", pathname
        except Exception as e:  # noqa: BLE001 — fall through to logged
            sys.stderr.write("[lead] blob attempt failed: %r\n" % (e,))
    # --- Logged fallback (Vercel retains function logs server-side)
    try:
        sys.stderr.write("[LEAD] %s\n" % json.dumps(record, ensure_ascii=False))
    except Exception:
        pass
    if issue:
        record["relay"] = issue
        return "github+logged", "issue + function-log"
    return "logged", "function-log"


def submit_lead(payload):
    """Validate + normalize + store one submission. Returns the response dict.
    Raises ValueError with a code on validation failure."""
    if not isinstance(payload, dict):
        raise ValueError("bad_payload")
    # honeypot: client-side hidden field — must be absent or empty
    if payload.get("company_url", "").strip():
        raise ValueError("spam")
    # time-trap: ms spent on the form (client sends t0 delta)
    try:
        elapsed_ms = int(payload.get("elapsed_ms", 0))
    except (TypeError, ValueError):
        elapsed_ms = 0
    if elapsed_ms < MIN_FORM_SECONDS * 1000:
        raise ValueError("spam")

    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    company = (payload.get("company") or "").strip()
    sector = (payload.get("sector") or "").strip()
    topic = (payload.get("topic") or "other").strip()
    size = (payload.get("size") or "unknown").strip()
    when = (payload.get("when") or "explore").strip()
    msg = (payload.get("message") or "").strip()
    consent = bool(payload.get("consent"))
    locale = payload.get("locale") or "en"
    if locale not in ("en", "fr"):
        locale = "en"

    if not _field_ok(name, 200):
        raise ValueError("name")
    if not _email_ok(email):
        raise ValueError("email")
    if not _field_ok(msg, MAX_MSG) or len(msg) < 20:
        raise ValueError("message")
    if not consent:
        raise ValueError("consent")
    if topic not in ALLOWED_TOPICS:
        raise ValueError("topic")
    if size not in ALLOWED_SIZES:
        size = "unknown"
    if when not in ALLOWED_WHEN:
        when = "explore"
    sector = sector[:ALLOWED_SECTORS_LEN]
    company = company[:MAX_FIELD]

    ref = _new_ref()
    record = dict(
        ref=ref,
        received_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        locale=locale,
        name=name, email=email, company=company or "(not given)",
        sector=sector or "(not given)", topic=topic, size=size, when=when,
        message=msg,
    )
    mode, detail = _store_lead(record)
    record["storage"] = mode
    return dict(
        ok=True, ref=ref, storage_mode=mode, storage_detail=detail,
        received_at=record["received_at"],
        note=("Your request is recorded with its tracking reference. "
              "We reply to the email you gave; quote the reference in any "
              "follow-up." if locale == "en" else
              "Votre demande est enregistrée avec sa référence de suivi. "
              "Nous répondons à l'e-mail indiqué ; citez la référence dans "
              "tout suivi."),
    )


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
            return self._send(400, dict(ok=False, error="bad_request",
                                        code="size"))
        raw = self.rfile.read(n)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return self._send(400, dict(ok=False, error="bad_request",
                                        code="json"))
        try:
            resp = submit_lead(payload)
            return self._send(200, resp)
        except ValueError as e:
            code = str(e) or "invalid"
            if code == "spam":
                # spam: respond EXACTLY like a stored lead (bot can't learn it
                # was caught) — but nothing was stored
                return self._send(200, dict(
                    ok=True, ref=_new_ref(), storage_mode="logged",
                    storage_detail="function-log",
                    received_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    note=""))
            return self._send(400, dict(ok=False, error="invalid_field",
                                        code=code))

    def do_GET(self):
        # health probe — one line, no data echoed
        return self._send(200, dict(ok=True, endpoint="lead",
                                    version="1.1.0-chantier114"))

    def log_message(self, fmt, *args):
        # keep request lines out of the logs — the lead JSON line is the
        # signal; do not dilute it (and no IP retention either)
        pass
