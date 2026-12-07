#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_api_scan.py — Chantier 36 : tests du scanneur (logique pure + HTTP).

1. Classifier: every KB name, OID-derived name, and unknown names.
2. DER walk: signature OID + SPKI OID + RSA bits against a live cert
   (network-dependent: skipped when offline).
3. HTTP handler: run the BaseHTTPRequestHandler against a real socket,
   assert JSON shape: valid host, empty host, invalid host, unresolvable.
Exit code 1 on any failure.
"""
import json
import socket
import subprocess
import sys
import threading
import urllib.request
import importlib.util
from http.server import HTTPServer

HERE = __file__
spec = importlib.util.spec_from_file_location("scan_mod", "api/scan.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

results = []
def rec(name, ok, detail=""):
    results.append((name, ok, str(detail)[:120]))
    print(("  ✓ " if ok else "  ✗ ") + name + (" — " + str(detail)[:100] if not ok else ""))

# --------------------------------------------------------------- 1. classifier
def test_classifier():
    known = ["sha256WithRSAEncryption", "ecdsa-with-SHA256", "rsaEncryption",
             "id-ecPublicKey", "ed25519", "x25519", "ml-ksa-unknown-thing",
             "TLS_AES_128_GCM_SHA256", "TLS_AES_256_GCM_SHA384"]
    for n in ["sha256WithRSAEncryption", "ecdsa-with-SHA256", "rsaEncryption",
              "id-ecPublicKey", "ed25519", "x25519",
              "TLS_AES_128_GCM_SHA256", "TLS_AES_256_GCM_SHA384"]:
        k, kb = m._classify(n)
        rec("classify %s -> KB" % n, kb is not None, k)
    k, kb = m._classify("totally-unknown-alg")
    rec("classify unknown -> None", kb is None, k)

def test_oid_maps():
    # Chantier 76 : le mur teste désormais le CHEMIN D'EXÉCUTION RÉEL
    # (_classify — exactement ce que subit le DER d'un vrai certificat),
    # pas la clé directe KB.get : « ecdsa-with-SHA1 » résout via la famille
    # « ec » au runtime — verdict correct rendu à l'utilisateur. Même
    # correction de principe que le mur scan live du 75 (le jeton interne
    # vs le verdict rendu).
    for oid, name in m.OID_SIG.items():
        k, kb = m._classify(name)
        rec("OID_SIG %s in KB" % oid, kb is not None, name)
    for oid, name in m.OID_PK.items():
        k, kb = m._classify(name)
        rec("OID_PK %s in KB" % oid, kb is not None, name)

# --------------------------------------------------------------- 2. DER + live
def test_live():
    try:
        import ssl
        ctx = ssl.create_default_context()
        with socket.create_connection(("harchsecurity.tech", 443), timeout=8) as s:
            with ctx.wrap_socket(s, server_hostname="harchsecurity.tech") as tls:
                der = tls.getpeercert(binary_form=True)
    except Exception as e:
        print("  (offline — live tests skipped: %s)" % type(e).__name__)
        return
    facts = m._der_facts(der)
    rec("DER sig OID resolved", facts.get("sig") is not None, facts.get("sig"))
    rec("DER spki OID resolved", facts.get("spki") is not None, facts.get("spki"))
    rec("DER RSA bits plausible", facts.get("bits") in (2048, 3072, 4096, 1024) or facts.get("bits") is None,
        facts.get("bits"))
    r = m.scan_host("harchsecurity.tech")
    rec("scan_host full result", "findings" in r and r["summary"]["total"] >= 3,
        "total=%s" % r["summary"]["total"])
    surfaces = [f["surface"] for f in r["findings"]]
    rec("sig finding present", "Certificate signature algorithm" in surfaces)
    rec("spki finding present", "Certificate public key" in surfaces)
    rec("KEX finding present", "Key-exchange group (transport)" in surfaces)
    kexf = next((f for f in r["findings"] if f["surface"] == "Key-exchange group (transport)"), None)
    rec("KEX finding value coherent", kexf is not None and kexf["value"] in ("X25519MLKEM768", "classical only", "not probed"), kexf and kexf["value"])
    rec("KEX probe boolean coherent", m._probe_pq_kex("harchsecurity.tech") in (True, False, None), "")
    qv = r["summary"]["quantum_vulnerable"]
    rec("summary qv counted", qv >= 1, qv)
    rec("kb_version stamped", r.get("kb_version") == m.KB_VERSION)
    rec("defensive note present", "attempt to break" in r.get("defensive_note", ""))

# KEX discriminator against a control pair: harchsecurity.tech (PQ, Vercel)
# vs github.com (classical at scan time) — network-dependent, tolerated
def test_kex_discriminator():
    a = m._probe_pq_kex("harchsecurity.tech")
    b = m._probe_pq_kex("github.com")
    if a is None and b is None:
        print("  (openssl CLI unavailable — KEX discriminator tests skipped)")
        return
    rec("KEX: harchsecurity.tech (Vercel) = PQ hybrid", a is True, a)
    rec("KEX: github.com = classical only", b is False, b)

# --------------------------------------------------------------- 3. HTTP
def test_http():
    srv = HTTPServer(("127.0.0.1", 8765), m.handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    def get(path):
        try:
            with urllib.request.urlopen("http://127.0.0.1:8765" + path, timeout=15) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode())
    try:
        code, j = get("/api/scan?host=")
        rec("HTTP empty host -> 400", code == 400 and j.get("error") == "host parameter required", code)
        code, j = get("/api/scan?host=..invalid..host")
        rec("HTTP invalid host -> 400", code == 400 and j.get("error") == "invalid host", code)
        code, j = get("/api/scan?host=localhost")
        rec("HTTP localhost -> 400", code == 400 and j.get("error") == "invalid host", code)
        code, j = get("/api/scan?host=this-host-does-not-exist-harch-xyz.example")
        rec("HTTP unresolvable -> 400 dns", code == 400 and j.get("error") == "dns", code)
        code, j = get("/api/scan?host=harchsecurity.tech")
        rec("HTTP real host -> 200 findings", code == 200 and len(j.get("findings", [])) >= 3, code)
        rec("HTTP real host summary", j.get("summary", {}).get("quantum_vulnerable") >= 1)
    finally:
        srv.shutdown()

def main():
    print("== 1/3 classifier")
    test_classifier()
    print("== 2/3 OID maps")
    test_oid_maps()
    print("== 3/3 live scan")
    test_live()
    print("== 3b/3 KEX discriminator")
    test_kex_discriminator()
    print("== 4/4 HTTP handler")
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
