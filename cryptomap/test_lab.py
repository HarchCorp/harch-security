#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harch CryptoMap — laboratory selftest (Chantier 30, criterion #5).

Runs the full pipeline against the lab fixtures ONLY:
  generate fixtures -> scan (certs, JOSE, source) + live TLS against a local
  ephemeral server -> risk prioritization -> report export -> assertions.

Writes qa/cryptomap_selftest.json. Exit code 1 on any failure.
"""
import http.server
import json
import os
import ssl
import subprocess
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "lab"))

import cryptomap  # noqa: E402
import risk       # noqa: E402
import report_export  # noqa: E402
import gen_fixtures    # noqa: E402

REPO = os.path.dirname(HERE)
QA = os.path.join(REPO, "qa", "cryptomap_selftest.json")
FIXTURES = gen_fixtures.OUT

results = []


def check(name, ok, detail=""):
    results.append(dict(name=name, ok=bool(ok), detail=str(detail)[:160]))
    print(("  PASS " if ok else "  FAIL ") + name + ("  — " + str(detail)[:80] if detail else ""))


def start_tls_server(certfile, keyfile, port=0):
    """Ephemeral TLS server serving one page; returns (port, shutdown)."""
    httpd = http.server.HTTPServer(("127.0.0.1", port), http.server.SimpleHTTPRequestHandler)
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(certfile, keyfile)
    httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd.server_address[1], httpd.shutdown


def main():
    print("== Harch CryptoMap — lab selftest ==")
    # 1. fixtures
    gen_fixtures.main()
    check("fixtures générées (certs, JOSE, sources, registre)", os.path.isdir(FIXTURES))

    # 2. inventory: files
    assets = cryptomap.scan([FIXTURES])
    certs = [a for a in assets if a["kind"] == "certificate"]
    keys = [a for a in assets if a["kind"] == "private-key"]
    jwts = [a for a in assets if a["kind"] == "jwt"]
    jwks = [a for a in assets if a["kind"] == "jwk"]
    srcs = [a for a in assets if a["kind"] == "source-reference"]

    rsa1024 = next((c for c in certs if c.get("key_size") == 1024), None)
    rsa2048 = next((c for c in certs if c.get("key_size") == 2048), None)
    ecdsa = next((c for c in certs if "ecPublicKey" in (c.get("algorithm") or "")), None)

    check("inventaire: certificat RSA-1024 détecté", rsa1024 is not None, rsa1024)
    check("inventaire: certificat RSA-2048 détecté", rsa2048 is not None, rsa2048)
    check("inventaire: certificat ECDSA P-256 détecté", ecdsa is not None, ecdsa)
    check("inventaire: clés privées détectées", len(keys) >= 3, len(keys))
    check("inventaire: JWT RS256 détecté", any(j.get("algorithm") == "RS256" for j in jwts), jwts)
    check("inventaire: JWT HS256 détecté", any(j.get("algorithm") == "HS256" for j in jwts), jwts)
    check("inventaire: JWK EC détecté", any(k.get("key_type") == "EC" for k in jwks), jwks)
    algos = {a.get("algorithm") for a in srcs}
    check("inventaire: références source (rsa, sha1, ml-kem)", {"rsa", "sha1", "ml-kem"} <= algos, sorted(algos))

    # 3. inventory: live TLS endpoint (local ephemeral server)
    port, shutdown = start_tls_server(
        os.path.join(FIXTURES, "certs", "portal_rsa2048.pem"),
        os.path.join(FIXTURES, "certs", "portal_rsa2048.key"))
    try:
        tls_assets = cryptomap.collect_tls("127.0.0.1", port)
    finally:
        shutdown()
    tls_ok = [a for a in tls_assets if a.get("algorithm") and not a.get("error")]
    check("inventaire: endpoint TLS vivant (cert + protocole + cipher)",
          bool(tls_ok) and tls_ok[0].get("protocol") and tls_ok[0].get("cipher"),
          tls_ok[0] if tls_ok else tls_assets)
    if tls_ok:
        assets += tls_ok

    # 4. risk engine — deterministic + correct ordering
    register = json.load(open(os.path.join(FIXTURES, "assets_register.json")))
    q1 = risk.prioritize(assets, register)
    q2 = risk.prioritize(assets, register)
    check("risque: reproductible (deux passes identiques)",
          [x["score"] for x in q1] == [x["score"] for x in q2])
    top3 = [(x["asset"].get("location"), x["score"]) for x in q1[:3]]
    legacy_first = any("legacy" in str(l) for l, _ in top3)
    check("risque: la passerelle legacy (RSA-1024/SHA-1, sensibilité haute) sort en tête",
          legacy_first, top3)
    pqc = [x for x in q1 if any("post-quantum standard" in r for r in x["reasons"])]
    check("risque: le pilote ML-KEM est classé sans pression de migration",
          bool(pqc) and pqc[-1]["score"] == 0, [(x["asset"].get("location"), x["score"]) for x in pqc])
    reasons_ok = all(isinstance(x["reasons"], list) and x["reasons"] for x in q1 if x["score"] > 0)
    check("risque: chaque item prioritaire porte ses justifications", reasons_ok)

    # 5. report export — board-readable
    md = os.path.join(REPO, "qa", "cryptomap_lab_report.md")
    js = os.path.join(REPO, "qa", "cryptomap_lab_report.json")
    report_export.export_markdown(dict(assets=assets), q1, md, meta=dict(scope="laboratory fixtures"))
    report_export.export_json(dict(assets=assets), q1, js, meta=dict(scope="laboratory fixtures"))
    md_txt = open(md, encoding="utf-8").read()
    check("rapport: markdown exporté avec les 5 sections",
          all(s in md_txt for s in ("Executive summary", "Inventory", "Priority queue", "Dependencies", "roadmap")))
    check("rapport: mention défensive présente (séparation recherche/commerce)",
          "defensive" in md_txt and "no claim" in md_txt)
    json_doc = json.load(open(js))
    check("rapport: JSON exporté et cohérent avec l'inventaire",
          len(json_doc["inventory"]["assets"]) == len(assets) and len(json_doc["priorities"]) == len(q1))

    # 6. CBOM export
    cbom = cryptomap.to_cbom(assets, meta=dict(scope="laboratory fixtures"))
    check("CBOM: export structuré (schema + assets)", cbom["schema"].startswith("harch-cryptomap-cbom") and len(cbom["assets"]) == len(assets))

    passed = sum(1 for r in results if r["ok"])
    total = len(results)
    doc = dict(passed=passed, total=total, results=results,
               summary="Harch CryptoMap lab prototype v0 — selftest on laboratory fixtures only")
    os.makedirs(os.path.dirname(QA), exist_ok=True)
    with open(QA, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
    print("\n%d/%d checks passed -> %s" % (passed, total, QA))
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
