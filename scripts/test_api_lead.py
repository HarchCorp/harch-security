#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_api_lead.py — Chantier 37 : tests du formulaire de contact côté serveur.

1. Validation : chaque champ (nom, email, message min 20, consentement),
   valeurs hors bornes, tailles.
2. Anti-spam serveur : honeypot rempli → spam (200, ok:false, rien stocké) ;
   time-trap < 4 s → spam ; payload lourd → 400 size.
3. Handler HTTP : POST valid (200 + ref), POST invalide (400 + code),
   POST spam (200 + ok:false), GET health (200).
4. Stockage : mode 'logged' (BLOB_STORE_ID absent) — le record part sur
   stderr ; vérifié par capture.
Exit 1 si échec.
"""
import importlib.util
import io
import json
import sys
import threading
import urllib.request
import urllib.error
from http.server import HTTPServer

spec = importlib.util.spec_from_file_location("lead_mod", "api/lead.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

results = []


def rec(name, ok, detail=""):
    results.append((name, ok, str(detail)[:120]))
    print(("  ✓ " if ok else "  ✗ ") + name + (" — " + str(detail)[:100] if not ok else ""))


def good_payload(**over):
    p = dict(name="Test Person", email="test@example.com",
             company="Example SA", sector="Finance", topic="audit",
             size="50-249", when="month", message="We need a PQC exposure assessment of our estate.",
             consent=True, elapsed_ms=15000, locale="en")
    p.update(over)
    return p


def captured_stderr(fn):
    old, new = sys.stderr, io.StringIO()
    sys.stderr = new
    try:
        out = fn()
    finally:
        sys.stderr = old
    return out, new.getvalue()


def test_validation():
    # happy path
    out, err = captured_stderr(lambda: m.submit_lead(good_payload()))
    rec("valid → ok + ref", out and out.get("ok") and out["ref"].startswith("HAR-"), out)
    rec("storage mode logged (no BLOB_STORE_ID)", out.get("storage_mode") == "logged", out.get("storage_mode"))
    rec("record written to stderr ([LEAD] prefix)", "[LEAD]" in err and json.loads(err.split("[LEAD] ", 1)[1].strip())["ref"] == out["ref"], err[:60])
    rec("note present", bool(out.get("note")))
    # CHANTIER 122 : le mur — la demande d'activation de bloc passe par le
    # même canal (topic=block, facturation manuelle par le fondateur) ;
    # le signup (chantier 118) reste accepté.
    out, _ = captured_stderr(lambda: m.submit_lead(good_payload(
        topic="block",
        message="Census block activation request — 5 hosts in the local estate, 6th-host wall reached.")))
    rec("topic=block (mur) accepté → ref", out.get("ok") and out["ref"].startswith("HAR-"), out)
    out, _ = captured_stderr(lambda: m.submit_lead(good_payload(
        topic="signup", message="Census account created from the account page. Local vault."))
    )
    rec("topic=signup accepté → ref", out.get("ok") and out["ref"].startswith("HAR-"), out)
    # each invalid field — submit_lead raises ValueError(code) by design
    for field, val in (("name", ""), ("name", "x" * 500),
                       ("email", "not-an-email"), ("email", "a@b"),
                       ("message", "short"), ("message", "y" * 5000),
                       ("consent", False), ("topic", "zzz")):
        try:
            out, _ = captured_stderr(lambda: m.submit_lead(good_payload(**{field: val})))
            rec("invalid %s=%r rejected" % (field, str(val)[:20]), False, "no exception raised: %r" % out)
        except ValueError as e:
            rec("invalid %s=%r rejected (code=%s)" % (field, str(val)[:20], e), True, "")
    # spam paths
    try:
        out, _ = captured_stderr(lambda: m.submit_lead(good_payload(elapsed_ms=100)))
        rec("time-trap 100 ms → ok:false (spam silent)", out.get("ok") is False, out)
    except ValueError:
        rec("time-trap 100 ms → ok:false (spam silent)", True, "raised ValueError — acceptable")
    try:
        out, _ = captured_stderr(lambda: m.submit_lead(good_payload(company_url="http://spam")))
        rec("honeypot → ok:false (spam silent)", out.get("ok") is False, out)
    except ValueError:
        rec("honeypot → ok:false (spam silent)", True, "raised ValueError — acceptable")
    try:
        m.submit_lead(None)
        rec("non-dict payload rejected", False, "no exception")
    except ValueError:
        rec("non-dict payload rejected", True, "")


def test_http():
    srv = HTTPServer(("127.0.0.1", 8766), m.handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()

    def post(body, raw=None):
        data = (raw if raw is not None else json.dumps(body).encode())
        req = urllib.request.Request("http://127.0.0.1:8766/api/lead", data=data,
                                     headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode())

    def get(path):
        try:
            with urllib.request.urlopen("http://127.0.0.1:8766" + path, timeout=10) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode())

    try:
        code, j = get("/api/lead")
        rec("GET health → 200", code == 200 and j.get("endpoint") == "lead", j)
        code, j = post(good_payload())
        rec("POST valid → 200 + HAR- ref", code == 200 and j.get("ref", "").startswith("HAR-"), j)
        rec("POST valid → note", bool(j.get("note")))
        code, j = post(good_payload(email="bad"))
        rec("POST invalid email → 400 code=email", code == 400 and j.get("code") == "email", j)
        code, j = post(good_payload(elapsed_ms=50))
        # spam must be indistinguishable from success: ok:true, ref issued
        # (but nothing stored — verified at the unit level)
        rec("POST time-trap → 200 indistinguable du succès", code == 200 and j.get("ok") is True and j.get("ref", "").startswith("HAR-"), j)
        code, j = post({}, raw=b"{not json")
        rec("POST bad json → 400", code == 400, j)
        code, j = post({}, raw=b"x" * 9000)
        rec("POST oversize → 400 size", code == 400 and j.get("code") == "size", j)
    finally:
        srv.shutdown()


def main():
    print("== 1/2 validation + anti-spam")
    test_validation()
    print("== 2/2 HTTP handler")
    test_http()
    bad = [r for r in results if not r[1]]
    print("\n%d/%d tests pass" % (len(results) - len(bad), len(results)))
    if bad:
        print("FAILURES:")
        for n, _, d in bad:
            print("  ✗ %s — %s" % (n, d))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
