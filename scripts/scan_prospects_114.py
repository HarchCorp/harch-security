#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scan_prospects_114.py — scans publisistes défensifs pour le kit de prospection.

Un handshake TLS par domaine public — exactement ce que fait le scanner
gratuit du site pour n'importe quel visiteur. Les constats alimentent le kit
de prospection : chaque premier e-mail peut citer des constats RÉELS et
vérifiables sur le domaine public du prospect.
"""
import json
import sys
import urllib.request
import urllib.parse

API = "https://harchsecurity.tech/api/scan?host=%s"

# ICP segments: FR/EU fintech & payments, SaaS with long-lived data, hosting,
# MA banks, LU digital-trust — public home endpoints only.
TARGETS = [
    ("qonto.com", "FR fintech — SME banking"),
    ("payfit.com", "FR HR SaaS — long-lived payroll data"),
    ("ovh.com", "FR hosting/cloud provider"),
    ("worldline.com", "FR payments processor"),
    ("attijariwafabank.com", "MA universal bank"),
    ("bankofafrica.ma", "MA universal bank"),
    ("luxtrust.lu", "LU identity & trust services"),
    ("davicoin.io", "example — replace"),
]


def main():
    out = {}
    for host, seg in TARGETS:
        if "example" in seg:
            continue
        url = API % urllib.parse.quote(host)
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            out[host] = {"segment": seg, "error": type(e).__name__}
            print("%-24s ERROR %s" % (host, type(e).__name__))
            continue
        qv = [f for f in data.get("findings", []) if f.get("quantum_vulnerable")]
        pq = [f for f in data.get("findings", []) if f.get("nist") == "pqc_standard"]
        out[host] = {
            "segment": seg,
            "tls": data.get("tls_version"),
            "kex": next((f["value"] for f in data.get("findings", [])
                          if "exchange" in f["surface"].lower()), ""),
            "cert_sig": next((f["value"] for f in data.get("findings", [])
                              if "signature" in f["surface"].lower()), ""),
            "qv_count": len(qv),
            "pq_kex": bool(pq),
            "qv_surfaces": [f["surface"] for f in qv][:4],
            "not_after": data.get("not_after", ""),
        }
        print("%-24s TLS %-7s KEX %-18s qv=%d pq_kex=%s" % (
            host, data.get("tls_version"),
            out[host]["kex"], len(qv), out[host]["pq_kex"]))
    with open("qa/chantier114/prospect_scans.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("\nsaved qa/chantier114/prospect_scans.json")


if __name__ == "__main__":
    sys.exit(main())
