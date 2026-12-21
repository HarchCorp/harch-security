#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 118 — measure the Harch PQC Index.

Re-uses the PRODUCTION scanner (api/scan.py: scan_host, _probe_pq_kex) against
a curated seed list of high-visibility public websites (FR / EU / global).
Defensive only: one TLS handshake per host, published properties only — the
same single visit any browser makes. No probing, no breaking.

Output: data/pqc-index/measurements.json (committed; the deterministic build
READS it — the build itself never touches the network).

Re-run cadence: monthly/quarterly (founder or agent) — the page shows the
measurement date; data is never presented as live.

Usage: python3 scripts/measure_pqc_index.py [--workers 10]
"""
import concurrent.futures as cf
import datetime as dt
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "api"))
import scan as HARCH_SCAN  # noqa: E402  (the production scanner module)

SEED = [
    # region, host — FR: most-visited French public sites (media, banks,
    # retail, telcos, transport, health)
    ("fr", "lemonde.fr"), ("fr", "lefigaro.fr"), ("fr", "liberation.fr"),
    ("fr", "france24.com"), ("fr", "francetvinfo.fr"), ("fr", "bfmtv.com"),
    ("fr", "ouest-france.fr"), ("fr", "orange.fr"), ("fr", "free.fr"),
    ("fr", "sfr.fr"), ("fr", "bouyguestelecom.fr"), ("fr", "boursorama.fr"),
    ("fr", "bnpparibas.com"), ("fr", "credit-agricole.fr"), ("fr", "socgen.com"),
    ("fr", "lcl.fr"), ("fr", "labanquepostale.fr"), ("fr", "carrefour.fr"),
    ("fr", "leroymerlin.fr"), ("fr", "decathlon.fr"), ("fr", "fnac.com"),
    ("fr", "cdiscount.com"), ("fr", "sncf-connect.com"), ("fr", "airfrance.com"),
    ("fr", "doctolib.fr"),
    # EU anchors
    ("eu", "booking.com"), ("eu", "spotify.com"), ("eu", "zalando.de"),
    ("eu", "spiegel.de"), ("eu", "t-online.de"), ("eu", "ing.com"),
    ("eu", "nordea.com"), ("eu", "telekom.com"), ("eu", "repubblica.it"),
    ("eu", "elpais.com"),
    # Global anchors
    ("global", "google.com"), ("global", "cloudflare.com"),
    ("global", "apple.com"), ("global", "microsoft.com"),
    ("global", "github.com"), ("global", "wikipedia.org"),
    ("global", "paypal.com"),
]


def _days_to_expiry(not_after):
    if not not_after:
        return None
    try:
        exp = dt.datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z")
    except (ValueError, TypeError):
        return None
    return (exp - dt.datetime.utcnow()).days


def _one(region, host):
    rec = dict(region=region, host=host, ok=False, error=None,
               tls_version=None, cipher=None, kex_group=None, kex_pq=None,
               cert_sig=None, cert_pubkey=None, issuer=None, not_after=None,
               days_to_expiry=None, sans_count=None, qv_findings=0,
               pqc_findings=0, total_findings=0, elapsed_ms=None)
    t0 = time.time()
    try:
        r = HARCH_SCAN.scan_host(host)
        kex = HARCH_SCAN._probe_pq_kex(host)
        rec.update(
            ok=True,
            tls_version=r.get("tls_version"),
            cipher=r.get("cipher"),
            kex_pq=kex,
            cert_sig=next((f["value"] for f in r.get("findings", [])
                           if f.get("surface") == "Certificate signature algorithm"), None),
            cert_pubkey=next((f["value"] for f in r.get("findings", [])
                               if f.get("surface") == "Certificate public key"), None),
            issuer=r.get("issuer"),
            not_after=r.get("not_after"),
            days_to_expiry=_days_to_expiry(r.get("not_after")),
            sans_count=len(r.get("sans") or []),
            qv_findings=r.get("summary", {}).get("quantum_vulnerable", 0),
            pqc_findings=r.get("summary", {}).get("already_pqc", 0),
            total_findings=r.get("summary", {}).get("total", 0),
        )
        # Kex group label, when present in the findings
        for f in r.get("findings", []):
            if f.get("surface") == "Key-exchange group (transport)":
                rec["kex_group"] = f.get("value")
    except Exception as e:  # honest: record the failure, never guess
        rec["error"] = "%s: %s" % (type(e).__name__, str(e)[:180])
    rec["elapsed_ms"] = int((time.time() - t0) * 1000)
    return rec


def main():
    workers = 10
    if "--workers" in sys.argv:
        try:
            workers = int(sys.argv[sys.argv.index("--workers") + 1])
        except (ValueError, IndexError):
            pass
    print("Measuring %d hosts, %d workers (OpenSSL kex probe: %s)..." % (
        len(SEED), workers, HARCH_SCAN._probe_pq_kex.__doc__ and "available" or "?"))
    hosts = []
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(_one, region, host): (region, host)
                for region, host in SEED}
        for fut in cf.as_completed(futs):
            region, host = futs[fut]
            try:
                rec = fut.result()
            except Exception as e:
                rec = dict(region=region, host=host, ok=False,
                           error="future:%s" % str(e)[:120])
            hosts.append(rec)
            mark = "OK " if rec.get("ok") else "ERR"
            pq = {True: "PQ-HYBRID", False: "classical", None: "not-probed"}[
                rec.get("kex_pq")]
            print("  %s %-24s %s  tls=%s kex=%s exp=%s" % (
                mark, rec["host"], pq, rec.get("tls_version"),
                rec.get("kex_group"), rec.get("days_to_expiry")))
    # deterministic order: the seed order
    order = {h: i for i, (_, h) in enumerate(SEED)}
    hosts.sort(key=lambda r: (order.get(r["host"], 999), r["host"]))
    out = dict(
        measured_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        kb_version=HARCH_SCAN.KB_VERSION,
        pq_kex_group=HARCH_SCAN.PQ_KEX_GROUP,
        workers=workers,
        hosts=hosts,
        methodology=("One TLS handshake per host (python ssl, default client), "
                     "one OpenSSL s_client offer of the X25519MLKEM768 hybrid "
                     "group, published properties only. Defensive: no probing "
                     "beyond the handshake a browser performs, no breaking. "
                     "Measured by Harch Security; snapshot is not live."),
    )
    dest = os.path.join(ROOT, "data", "pqc-index")
    os.makedirs(dest, exist_ok=True)
    path = os.path.join(dest, "measurements.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    ok = sum(1 for h in hosts if h.get("ok"))
    pq = sum(1 for h in hosts if h.get("kex_pq") is True)
    print("DONE %d/%d ok, %d hosts negotiate the PQ hybrid kex -> %s"
          % (ok, len(hosts), pq, path))


if __name__ == "__main__":
    main()
