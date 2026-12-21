#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_api_report.py — Chantiers 39+41+43 : tests du pont scan → rapport.

1. Token : émission (make_token) + validation (check_token) ; jetons
   expirés, falsifiés, mal formés → None.
2. submit_report_request : email valide + token valide → ok + ref ;
   mauvais email → ValueError ; token invalide → ValueError(token).
3. HTTP : POST ok (200), token invalide (401), GET probe (200).
4. Parc (Chantier 41) : source, résumé, dédoublonnage.
5. PDF (Chantier 43) : rendu direct (structure, EN/FR, parc, sans constat,
   valeur > 96 caractères rejetée) + chemins HTTP format=pdf.
6. E-mail sortant (Chantier 44) : non configuré → honnête ; configuré +
   transport simulé → PDF joint envoyé ; échec transport → piste conservée.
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
    lead_line = cap.getvalue().split("[LEAD] ", 1)[1].split("\n", 1)[0]
    record = _json.loads(lead_line)
    rec("estate: source=pqc-scan-report-estate", record.get("source") == "pqc-scan-report-estate", record.get("source"))
    es = record.get("estate_summary") or {}
    rec("estate: résumé (2 hôtes, 1 qv, 1 pq_kex)", es == {"hosts": 2, "quantum_vulnerable_hosts": 1, "pq_kex_hosts": 1}, str(es))
    hosts = [h["host"] for h in record.get("scanned_hosts", [])]
    rec("estate: dédoublonnage par hôte", hosts == ["a.example.com", "b.example.com"], str(hosts))
    rec("estate: note EN mentionne le parc", "Estate report request recorded" in out.get("note", ""), out.get("note", "")[:60])


def _valid_pdf(b):
    """(nb_pages, erreur) — structure PDF minimale valide."""
    if not isinstance(b, (bytes, bytearray)) or len(b) < 500:
        return 0, "corps trop petit"
    if not b.startswith(b"%PDF-"):
        return 0, "en-tête absent"
    if b"%%EOF" not in b[-64:]:
        return 0, "EOF absent"
    if b"xref" not in b:
        return 0, "xref absent"
    return b.count(b"/Type /Page") - b.count(b"/Type /Pages"), ""


def test_pdf():
    """Chantier 43 : rapport PDF en libre-service (rendu + HTTP)."""
    f_classical = [["sig", "sha256WithRSAEncryption", "qv"],
                   ["spki", "rsaEncryption (2048 bits)", "qv"],
                   ["cipher", "TLS_AES_128_GCM_SHA256", "info"],
                   ["tlsver", "TLSv1.3", "info"],
                   ["kex", "classical only", "qv"],
                   ["expiry", "Mar 12 2027", "info"]]
    tok = m.make_token("example.com", 3, False, findings=f_classical, kb="engine-v0.2.0")
    d = m.check_token(tok)
    rec("jeton porte les constats (6)", isinstance(d.get("f"), list) and len(d["f"]) == 6, d.get("f"))
    rec("jeton porte la version de BD", d.get("v") == "engine-v0.2.0", d.get("v"))

    pdf = m.render_scan_pdf([d], "en")
    n, err = _valid_pdf(pdf)
    rec("PDF simple EN valide (1 page)", n == 1 and not err, "pages=%s err=%s" % (n, err))

    # FR + parc (2 hôtes) — au moins 1 page, synthèse présente
    t1 = m.make_token("a.example.com", 2, False,
                      findings=f_classical[:3], kb="engine-v0.2.0")
    t2 = m.make_token("b.example.com", 0, True,
                      findings=[["kex", "X25519MLKEM768", "pqc"]], kb="engine-v0.2.0")
    d1, d2 = m.check_token(t1), m.check_token(t2)
    pdf = m.render_scan_pdf([d1, d2], "fr")
    n, err = _valid_pdf(pdf)
    rec("PDF parc FR valide", n >= 1 and not err, "pages=%s err=%s" % (n, err))

    # jeton sans constats du tout → PDF quand même (verdict compteur seul)
    bare = m.check_token(m.make_token("bare.example.com", 0, False))
    pdf = m.render_scan_pdf([bare], "en")
    n, err = _valid_pdf(pdf)
    rec("PDF sans constats valide", n >= 1 and not err, "pages=%s err=%s" % (n, err))

    # valeur > 96 caractères → jeton refusé (garde-fou structurel)
    longtok = m.make_token("x.example.com", 0, False,
                           findings=[["spki", "v" * 97, "info"]])
    rec("constat > 96 caractères → jeton refusé", m.check_token(longtok) is None)

    # code 5 non normalisé → jeton refusé
    badcode = m.make_token("y.example.com", 0, False,
                           findings=[["sig", "sha256WithRSAEncryption", "zzz"]])
    rec("verdict non normalisé → jeton refusé", m.check_token(badcode) is None)


def test_pdf_http():
    """Chantier 43 : chemins HTTP format=pdf (POST + GET)."""
    srv = HTTPServer(("127.0.0.1", 8768), m.handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()

    def post(body):
        req = urllib.request.Request("http://127.0.0.1:8768/api/report",
                                     data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            return e.code, dict(e.headers), e.read()

    try:
        f_classical = [["sig", "sha256WithRSAEncryption", "qv"],
                       ["spki", "rsaEncryption (2048 bits)", "qv"],
                       ["kex", "classical only", "qv"]]
        tok = m.make_token("example.com", 3, False, findings=f_classical, kb="engine-v0.2.0")
        code, hd, body = post({"format": "pdf", "locale": "en", "token": tok})
        n, err = _valid_pdf(body)
        rec("POST pdf simple → 200 application/pdf", code == 200 and (hd.get("Content-Type") or "").startswith("application/pdf"),
            "code=%s ct=%s" % (code, hd.get("Content-Type")))
        rec("POST pdf simple : corps valide (1 page)", n == 1 and not err, "pages=%s err=%s" % (n, err))
        cd = hd.get("Content-Disposition") or ""
        rec("POST pdf simple : nom de fichier hôte+date", "harch-pqc-scan-example.com-" in cd, cd)

        toks = [m.make_token("h%d.example.com" % i, i, False, findings=f_classical, kb="engine-v0.2.0") for i in range(2)]
        code, hd, body = post({"format": "pdf", "locale": "fr", "tokens": toks + toks[:1]})
        rec("POST pdf parc (dédupe) → 200", code == 200 and body.startswith(b"%PDF-"), "code=%s" % code)
        rec("POST pdf parc : nom estate", "estate" in (hd.get("Content-Disposition") or ""), hd.get("Content-Disposition") or "")

        code, hd, body = post({"format": "pdf", "locale": "en", "token": "forged.0000"})
        rec("POST pdf falsifié → 401", code == 401, "code=%s" % code)
        code, hd, body = post({"format": "pdf", "locale": "en"})
        rec("POST pdf sans jeton → 400", code == 400, "code=%s" % code)
        six = [m.make_token("h%d.example.com" % i, 1, False) for i in range(6)]
        code, hd, body = post({"format": "pdf", "locale": "en", "tokens": six})
        rec("POST pdf 6 jetons → 400", code == 400, "code=%s" % code)

        url = "http://127.0.0.1:8768/api/report?format=pdf&locale=en&token=" + tok
        with urllib.request.urlopen(url, timeout=20) as r:
            gb = r.read()
            rec("GET pdf simple → 200 PDF", r.status == 200 and gb.startswith(b"%PDF-"), "code=%s" % r.status)
    finally:
        srv.shutdown()


def test_email_outbound():
    """Chantier 44 : e-mail sortant du rapport (transport simulé).

    1. Non configuré → email_sent False, note « enregistrée », piste stockée.
    2. Configuré + transport local 200 → email_sent True ; le transport a reçu
       Authorization Bearer, to = visiteur, pièce jointe = PDF valide.
    3. Configuré + transport 500 → email_sent False MAIS piste stockée
       (le ref est renvoyé — l'échec d'envoi ne perd jamais la piste).
    """
    import base64
    import io
    import threading
    from http.server import HTTPServer, BaseHTTPRequestHandler

    tok = m.make_token("example.com", 3, False,
                       findings=[["sig", "sha256WithRSAEncryption", "qv"],
                                 ["spki", "rsaEncryption (2048 bits)", "qv"],
                                 ["kex", "classical only", "qv"]],
                       kb="engine-v0.2.0")

    # --- 1. non configuré
    old_key = os.environ.pop("REPORT_EMAIL_API_KEY", None)
    try:
        out = m.submit_report_request({"token": tok, "email": "v@example.com",
                                      "locale": "en", "elapsed_ms": 9000})
    finally:
        pass
    rec("non configuré → email_sent False", out.get("email_sent") is False, out.get("email_sent"))
    rec("non configuré : note « recorded »", "Report request recorded" in out.get("note", ""), out.get("note", "")[:60])

    # --- 2. configuré + transport local qui répond 200
    seen = {}

    class Mock200(BaseHTTPRequestHandler):
        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            seen["auth"] = self.headers.get("Authorization") or ""
            seen["body"] = self.rfile.read(n)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"{}")

        def log_message(self, fmt, *args):
            pass

    srv = HTTPServer(("127.0.0.1", 8769), Mock200)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    os.environ["REPORT_EMAIL_API_KEY"] = "re_test_key_0123456789"
    os.environ["REPORT_EMAIL_API_URL"] = "http://127.0.0.1:8769/emails"
    import importlib
    try:
        old, cap = sys.stderr, io.StringIO()
        sys.stderr = cap
        out = m.submit_report_request({"token": tok, "email": "v@example.com",
                                      "locale": "en", "elapsed_ms": 9000})
    finally:
        sys.stderr = old
        srv.shutdown()
    rec("configuré + transport 200 → email_sent True", out.get("email_sent") is True, out.get("email_sent"))
    rec("note « has just been sent »", "has just been sent" in out.get("note", ""), out.get("note", "")[:80])
    rec("log [REPORT-EMAIL] sent", "[REPORT-EMAIL] sent" in cap.getvalue(), cap.getvalue()[:80])
    rec("transport : Authorization Bearer", seen.get("auth") == "Bearer re_test_key_0123456789", seen.get("auth"))
    try:
        req = json.loads(seen.get("body") or b"{}")
    except Exception:
        req = {}
    rec("transport : to = visiteur", req.get("to") == ["v@example.com"], req.get("to"))
    rec("transport : sujet contient l'hôte", "example.com" in (req.get("subject") or ""), req.get("subject"))
    att = (req.get("attachments") or [{}])[0]
    try:
        pdf = base64.b64decode(att.get("content") or "")
    except Exception:
        pdf = b""
    rec("transport : pièce jointe = PDF valide", pdf.startswith(b"%PDF-") and len(pdf) > 500,
        "len=%d" % len(pdf))
    rec("transport : nom de fichier rapport", (att.get("filename") or "").startswith("harch-pqc-scan-example.com-"), att.get("filename"))

    # --- 3. configuré + transport en échec (500) → piste conservée
    class Mock500(BaseHTTPRequestHandler):
        def do_POST(self):
            self.send_response(500)
            self.send_header("Content-Length", "0")
            self.end_headers()

        def log_message(self, fmt, *args):
            pass

    srv2 = HTTPServer(("127.0.0.1", 8770), Mock500)
    threading.Thread(target=srv2.serve_forever, daemon=True).start()
    os.environ["REPORT_EMAIL_API_URL"] = "http://127.0.0.1:8770/emails"
    try:
        old, cap = sys.stderr, io.StringIO()
        sys.stderr = cap
        out = m.submit_report_request({"token": tok, "email": "v@example.com",
                                      "locale": "en", "elapsed_ms": 9000})
    finally:
        sys.stderr = old
        srv2.shutdown()
    rec("échec 500 → email_sent False", out.get("email_sent") is False, out.get("email_sent"))
    rec("échec 500 : ref quand même renvoyé (piste conservée)", (out.get("ref") or "").startswith("HAR-"), out.get("ref"))
    rec("échec 500 : piste stockée ([LEAD])", "[LEAD]" in cap.getvalue(), "")
    rec("échec 500 : note « manually »", "reply manually" in out.get("note", ""), out.get("note", "")[:80])
    rec("échec 500 : log [REPORT-EMAIL] failed", "[REPORT-EMAIL] failed" in cap.getvalue(), "")


# ---------------------------------------------------------------------------
# Chantier 121 — la ligne de preuve : format=html (page citable) +
# format=cbom (CycloneDX 1.6). Même garde que le PDF : rendu depuis le jeton
# signé uniquement.
# ---------------------------------------------------------------------------
def test_html_report():
    f = [["sig", "sha256WithRSAEncryption", "qv"],
         ["spki", "rsaEncryption (2048 bits)", "qv"],
         ["cipher", "TLS_AES_128_GCM_SHA256", "ok"],
         ["tlsver", "TLSv1.3", "info"],
         ["kex", "X25519MLKEM768", "pqc"]]
    tok = m.make_token("example.com", 2, True, findings=f, kb="engine-v0.2.3")
    d = m.check_token(tok)
    html = m.render_report_html(d, "en").decode("utf-8")
    rec("HTML : page complète (<html>)", html.startswith("<!DOCTYPE html>") and "</html>" in html, len(html))
    rec("HTML : hôte présent", "example.com" in html)
    rec("HTML : noindex dans <head>", '<meta name="robots" content="noindex, nofollow">' in html)
    rec("HTML : verdict vulnérable rendu", "Quantum-vulnerable" in html)
    rec("HTML : constats rendus (5 lignes)", html.count("<tr><td>") >= 5)
    rec("HTML : expiration du lien affichée", "expires" in html)
    rec("HTML : autonome (CSS inline, zéro requête externe)", "<style>" in html and "http" not in html.split("<style>")[1].split("</style>")[0])
    html_fr = m.render_report_html(d, "fr").decode("utf-8")
    rec("HTML FR : rendu", "Rapport d'exposition post-quantique" in html_fr and "expire" in html_fr)
    # jeton propre de zéro constats → note honnête
    bare = m.check_token(m.make_token("bare.example.com", 0, False))
    html_bare = m.render_report_html(bare, "en").decode("utf-8")
    rec("HTML sans constats : note honnête", "predates the detailed findings format" in html_bare)


def test_cbom():
    f = [["sig", "sha256WithRSAEncryption", "qv"],
         ["spki", "rsaEncryption (2048 bits)", "qv"],
         ["cipher", "TLS_AES_128_GCM_SHA256", "ok"],
         ["tlsver", "TLSv1.3", "info"],
         ["kex", "X25519MLKEM768", "pqc"],
         ["expiry", "Mar 12 2027", "info"]]
    tok = m.make_token("example.com", 2, True, findings=f, kb="engine-v0.2.3")
    d = m.check_token(tok)
    bom = json.loads(m.render_scan_cbom([d], "en"))
    rec("CBOM : bomFormat CycloneDX 1.6", bom["bomFormat"] == "CycloneDX" and bom["specVersion"] == "1.6")
    rec("CBOM : 4 crypto-assets (sig+spki+cipher+kex)", len(bom["components"]) == 4, len(bom["components"]))
    names = [c["name"] for c in bom["components"]]
    rec("CBOM : algorithme PQ listé", "X25519MLKEM768" in names)
    qv_props = [c for c in bom["components"] if c["properties"][0]["value"].startswith("deprecated")]
    rec("CBOM : verdict NIST par asset", len(qv_props) == 2, len(qv_props))
    oids = [c["cryptoProperties"].get("oid") for c in bom["components"]]
    rec("CBOM : OID exact de sha256WithRSAEncryption", "1.2.840.113549.1.1.11" in oids)
    rec("CBOM : parameterSetIdentifier 2048 sur RSA",
        any(c["cryptoProperties"]["algorithmProperties"].get("parameterSetIdentifier") == "2048"
            for c in bom["components"] if "rsa" in c["name"].lower()))
    # estate : 2 jetons → 2 services, refs uniques
    tok2 = m.make_token("two.example.com", 1, False,
                        findings=[["sig", "ecdsa-with-SHA256", "qv"]], kb="engine-v0.2.3")
    bom2 = json.loads(m.render_scan_cbom([m.check_token(tok), m.check_token(tok2)], "en"))
    rec("CBOM parc : 2 services", len(bom2["services"]) == 2)
    refs = [c["bom-ref"] for c in bom2["components"]]
    rec("CBOM parc : bom-refs uniques", len(refs) == len(set(refs)), refs)
    # validation schéma CycloneDX officiel (si la lib est présente localement)
    try:
        from cyclonedx.validation.json import JsonStrictValidator
        from cyclonedx.schema import SchemaVersion
        v = JsonStrictValidator(SchemaVersion.V1_6)
        e1 = v.validate_str(json.dumps(bom))
        e2 = v.validate_str(json.dumps(bom2))
        rec("CBOM : schéma CycloneDX 1.6 strict — simple", e1 is None, str(e1)[:80])
        rec("CBOM : schéma CycloneDX 1.6 strict — parc", e2 is None, str(e2)[:80])
    except ImportError:
        rec("CBOM : schéma CycloneDX (lib absente — sauté)", True, "skipped")


def test_evidence_http():
    """Chantier 121 : chemins HTTP format=html et format=cbom (GET + POST)."""
    srv = HTTPServer(("127.0.0.1", 8769), m.handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()

    def get(path):
        try:
            r = urllib.request.urlopen("http://127.0.0.1:8769" + path, timeout=10)
            return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            return e.code, dict(e.headers), e.read()

    f = [["sig", "sha256WithRSAEncryption", "qv"],
         ["spki", "rsaEncryption (2048 bits)", "qv"],
         ["kex", "X25519MLKEM768", "pqc"]]
    tok = m.make_token("example.com", 2, True, findings=f, kb="engine-v0.2.3")
    tok2 = m.make_token("two.example.com", 1, False,
                        findings=[["sig", "ecdsa-with-SHA256", "qv"]], kb="engine-v0.2.3")
    from urllib.parse import quote as _q

    st, hd, body = get("/api/report?format=html&token=" + _q(tok))
    rec("HTTP GET format=html → 200 text/html",
        st == 200 and "text/html" in (hd.get("Content-Type") or ""))
    rec("HTTP GET format=html : en-tête X-Robots-Tag noindex",
        "noindex" in (hd.get("X-Robots-Tag") or ""))
    rec("HTTP GET format=html : no-store", "no-store" in (hd.get("Cache-Control") or ""))

    st, hd, body = get("/api/report?format=html&tokens=" + _q(tok + "," + tok2))
    rec("HTTP format=html 2 jetons → 400 single_token_only",
        st == 400 and json.loads(body).get("error") == "single_token_only")

    st, hd, body = get("/api/report?format=html&token=AAAA.BBBB")
    rec("HTTP format=html mauvais jeton → 401 invalid_token",
        st == 401 and json.loads(body).get("error") == "invalid_token")

    st, hd, body = get("/api/report?format=cbom&token=" + _q(tok))
    bom = json.loads(body)
    rec("HTTP GET format=cbom → 200 JSON + attachment",
        st == 200 and (hd.get("Content-Disposition") or "").startswith("attachment"))
    rec("HTTP GET format=cbom : nom de fichier hôte-datable",
        "harch-cbom-example.com-" in (hd.get("Content-Disposition") or ""))
    rec("HTTP GET format=cbom : contenu CycloneDX", bom.get("bomFormat") == "CycloneDX")

    st, hd, body = get("/api/report?format=cbom&tokens=" + _q(tok + "," + tok2))
    bom = json.loads(body)
    rec("HTTP GET format=cbom parc (2 jetons) → 2 services", len(bom.get("services", [])) == 2)

    req = urllib.request.Request("http://127.0.0.1:8769/api/report",
                                 data=json.dumps({"format": "cbom", "token": tok,
                                                   "locale": "fr"}).encode(),
                                 headers={"Content-Type": "application/json"})
    r = urllib.request.urlopen(req, timeout=10)
    rec("HTTP POST format=cbom → 200", r.status == 200 and
        json.loads(r.read()).get("bomFormat") == "CycloneDX")

    st, hd, body = get("/api/report")
    probe = json.loads(body)
    rec("probe : html + cbom annoncés", probe.get("html") is True and probe.get("cbom") is True)
    rec("probe : version chantier 121", "121" in (probe.get("version") or ""), probe.get("version"))
    srv.shutdown()


def main():
    print("== 1/3 tokens")
    test_tokens()
    print("== 2/3 submit")
    test_submit()
    print("== 3/3 HTTP")
    test_http()
    print("== 4/6 estate (Chantier 41)")
    test_estate()
    print("== 5/6 PDF rendu (Chantier 43)")
    test_pdf()
    print("== 6/7 PDF HTTP (Chantier 43)")
    test_pdf_http()
    print("== 7/7 e-mail sortant (Chantier 44)")
    test_email_outbound()
    print("== 8/10 page citable format=html (Chantier 121)")
    test_html_report()
    print("== 9/10 CBOM CycloneDX (Chantier 121)")
    test_cbom()
    print("== 10/10 HTTP preuves (Chantier 121)")
    test_evidence_http()
    bad = [r for r in results if not r[1]]
    print("\n%d/%d tests pass" % (len(results) - len(bad), len(results)))
    if bad:
        for n, _, d in bad:
            print("  ✗ %s — %s" % (n, d))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
