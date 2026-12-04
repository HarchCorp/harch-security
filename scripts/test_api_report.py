#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_api_report.py — Chantiers 39+41 : tests du pont scan → rapport (simple + parc).

1. Token : émission (make_token) + validation (check_token) ; jetons
   expirés, falsifiés, mal formés → None.
2. submit_report_request : email valide + token valide → ok + ref ;
   mauvais email → ValueError ; token invalide → ValueError(token).
3. HTTP : POST ok (200), token invalide (401), GET probe (200).
Exit 1 si échec.
"""
import importlib.util
import json
import os
import sys
import threading
import urllib.request
import urllib.error
from http.server import HTTPServer

os.environ.setdefault("SCAN_TOKEN_SECRET", "test-secret-local")
spec = importlib.util.spec_from_file_location("report_mod", "api/report.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

results = []


def rec(name, ok, detail=""):
    results.append((name, ok, str(detail)[:120]))
    print(("  ✓ " if ok else "  ✗ ") + name + (" — " + str(detail)[:100] if not ok else ""))


def test_tokens():
    rec("secret actif", m.SECRET is not None)
    tok = m.make_token("example.com", 2, True)
    rec("make_token → str", isinstance(tok, str) and len(tok) > 40, tok[:30] if isinstance(tok, str) else "")
    d = m.check_token(tok)
    rec("check_token round-trip", d == {"h": "example.com", "q": 2, "p": True, "t": d["t"]} if d else False, d)
    # forged signature
    body, sig = tok.split(".")
    rec("forged sig → None", m.check_token(body + "." + ("0" * len(sig))) is None)
    # expired: build manually
    import time as _t
    old = json.dumps({"h": "example.com", "q": 2, "p": True, "t": int(_t.time()) - 25 * 3600},
                     separators=(",", ":")).encode()
    import hashlib, hmac as _hmac
    import base64 as _b64
    oldtok = _b64.urlsafe_b64encode(old).rstrip(b"=").decode() + "." + _hmac.new(m.SECRET, old, hashlib.sha256).hexdigest()
    rec("expired token (25 h) → None", m.check_token(oldtok) is None)
    rec("garbage token → None", m.check_token("not.a.token") is None)
    rec("empty token → None", m.check_token("") is None)


def test_submit():
    import io
    tok = m.make_token("example.com", 2, True)
    old, cap = sys.stderr, io.StringIO()
    sys.stderr = cap
    try:
        out = m.submit_report_request({"token": tok, "email": "v@example.com", "locale": "fr", "elapsed_ms": 9000})
    finally:
        sys.stderr = old
    err = cap.getvalue()
    rec("valid → ok + ref + note FR", out.get("ok") and out["ref"].startswith("HAR-") and "enregistrée" in out.get("note", ""), out.get("ref"))
    rec("record stored ([LEAD] + source pqc-scan-report)", '"source": "pqc-scan-report"' in err, err[:60])
    try:
        m.submit_report_request({"token": tok, "email": "nope", "elapsed_ms": 9000})
        rec("bad email → ValueError", False, "no raise")
    except ValueError as e:
        rec("bad email → ValueError(%s)" % e, True)
    try:
        m.submit_report_request({"token": "bad.token", "email": "v@example.com", "elapsed_ms": 9000})
        rec("bad token → ValueError(token)", False, "no raise")
    except ValueError as e:
        rec("bad token → ValueError(%s)" % e, str(e) == "token")


def test_http():
    srv = HTTPServer(("127.0.0.1", 8767), m.handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()

    def post(body):
        req = urllib.request.Request("http://127.0.0.1:8767/api/report",
                                     data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode())

    def get():
        try:
            with urllib.request.urlopen("http://127.0.0.1:8767/api/report", timeout=10) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, {}

    try:
        code, j = get()
        rec("GET probe → 200 tokens_enabled", code == 200 and j.get("tokens_enabled") is True, j)
        tok = m.make_token("example.com", 2, True)
        code, j = post({"token": tok, "email": "v@example.com", "elapsed_ms": 9000})
        rec("POST valid → 200 + ref", code == 200 and j.get("ref", "").startswith("HAR-"), j)
        code, j = post({"token": "bad.token", "email": "v@example.com"})
        rec("POST invalid token → 401", code == 401 and j.get("code") == "token", j)
        # Chantier 41 : lot de jetons (parc)
        t1 = m.make_token("a.example.com", 2, True)
        t2 = m.make_token("b.example.com", 0, False)
        code, j = post({"tokens": [t1, t2, t1], "email": "v@example.com", "elapsed_ms": 9000})
        rec("POST lot (dédupe 3→2) → 200", code == 200 and j.get("ok"), j)
        six = [m.make_token("h%d.example.com" % i, 1, False) for i in range(6)]
        code, j = post({"tokens": six, "email": "v@example.com", "elapsed_ms": 9000})
        rec("POST 6 jetons → 400 tokens", code == 400 and j.get("code") == "tokens", j)
        code, j = post({"tokens": [t1, "bad.token"], "email": "v@example.com"})
        rec("POST lot avec jeton falsifié → 401", code == 401, j)
    finally:
        srv.shutdown()


def test_estate():
    """Chantier 41 : enregistrement de parc (résumé + hôtes par hôte)."""
    import io
    import json as _json
    t1 = m.make_token("a.example.com", 2, True)
    t2 = m.make_token("b.example.com", 0, False)
    old, cap = sys.stderr, io.StringIO()
    sys.stderr = cap
    try:
        out = m.submit_report_request({"tokens": [t1, t2, t1], "email": "e@example.com", "elapsed_ms": 9000})
    finally:
        sys.stderr = old
    record = _json.loads(cap.getvalue().split("[LEAD] ", 1)[1])
    rec("estate: source=pqc-scan-report-estate", record.get("source") == "pqc-scan-report-estate", record.get("source"))
    es = record.get("estate_summary") or {}
    rec("estate: résumé (2 hôtes, 1 qv, 1 pq_kex)", es == {"hosts": 2, "quantum_vulnerable_hosts": 1, "pq_kex_hosts": 1}, str(es))
    hosts = [h["host"] for h in record.get("scanned_hosts", [])]
    rec("estate: dédoublonnage par hôte", hosts == ["a.example.com", "b.example.com"], str(hosts))
    rec("estate: note EN mentionne le parc", "Estate report request recorded" in out.get("note", ""), out.get("note", "")[:60])


def main():
    print("== 1/3 tokens")
    test_tokens()
    print("== 2/3 submit")
    test_submit()
    print("== 3/3 HTTP")
    test_http()
    print("== 4/4 estate (Chantier 41)")
    test_estate()
    bad = [r for r in results if not r[1]]
    print("\n%d/%d tests pass" % (len(results) - len(bad), len(results)))
    if bad:
        for n, _, d in bad:
            print("  ✗ %s — %s" % (n, d))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
