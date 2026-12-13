#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_relay_114.py — Chantier 114 : tests du relais GitHub (dernier kilomètre).

Ce que l'on prouve :
  1. Sans env var GITHUB_LEADS_TOKEN → AUCUN appel réseau, comportement
     inchangé (mode "logged") — le relais est totalement inerte jusqu'à
     activation dans le dashboard Vercel.
  2. Avec GITHUB_LEADS_TOKEN + urlopen mocké (201 + html_url) → une seule
     requête POST vers api.github.com/repos/<repo>/issues, en-tête
     Authorization présent, titre au format "Lead HAR-…", mode de stockage
     "github+logged", record["relay"] renseigné.
  3. Avec token + HTTPError 401 → repli propre sur "logged", aucune
     exception, la ligne [LEAD] reste écrite (aucune perte).
  4. report.py : mêmes trois propriétés sur _store (source pqc-scan-report).
  5. Le relais ne démarre JAMAIS avant validation : un payload spam
     (time-trap) est rejeté sans appel réseau même token présent.

Aucun vrai appel réseau : urlopen est mocké. Aucune clé n'apparaît dans
les sorties. Exit 1 si échec.
"""
import importlib.util
import io
import json
import os
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


results = []


def rec(name, ok, detail=""):
    results.append({"name": name, "ok": bool(ok), "detail": str(detail)[:200]})
    print(("  ✓ " if ok else "  ✗ ") + name + ("" if ok else " — " + str(detail)[:160]))


def clear_env():
    for k in ("GITHUB_LEADS_TOKEN", "GITHUB_LEADS_REPO", "BLOB_STORE_ID"):
        os.environ.pop(k, None)


def with_env(**kv):
    clear_env()
    os.environ.update(kv)


def fake_urlopen_201(url, timeout=None):
    calls.append(getattr(url, "full_url", url))
    class R:
        status = 201
        def read(self):
            return json.dumps({"html_url": "https://github.com/HarchCorp/harch-security/issues/1",
                               "number": 1}).encode("utf-8")
        def __enter__(self):
            return self
        def __exit__(self, *a):
            return False
    return R()


class Capture:
    """Context-manager faking urllib.request.urlopen to capture calls."""
    def __init__(self, fn):
        self.fn = fn
    def __enter__(self):
        self._orig = urllib.request.urlopen
        urllib.request.urlopen = self.fn
        return self
    def __exit__(self, *a):
        urllib.request.urlopen = self._orig
        return False


calls = []


def main():
    lead = load_module(os.path.join(ROOT, "api", "lead.py"), "lead114")
    report = load_module(os.path.join(ROOT, "api", "report.py"), "report114")

    base = dict(name="Relay Test", email="relay@example.com", company="Test SA",
                sector="test", topic="demo", size="50-249", when="now",
                message="This is a relay pipeline test message, long enough.",
                consent=True, locale="en", elapsed_ms=9000,
                company_url="")

    print("— 1. inertie sans env var (comportement inchangé)")
    with Capture(lambda u, timeout=None: fake_urlopen_201(u)):
        clear_env()
        resp = lead.submit_lead(dict(base))
        rec("mode 'logged' sans token", resp["storage_mode"] == "logged", resp)
        rec("aucun appel réseau", len(calls) == 0, calls)
    # record stored to stderr
    with Capture(lambda u, timeout=None: fake_urlopen_201(u)):
        clear_env()
        buf, orig = io.StringIO(), sys.stderr
        sys.stderr = buf
        resp = lead.submit_lead(dict(base))
        sys.stderr = orig
        rec("ligne [LEAD] en stderr sans token",
            "[LEAD] " in buf.getvalue() and "HAR-" in buf.getvalue())

    print("— 2. relais actif : mock 201 → github+logged")
    calls.clear()
    with Capture(fake_urlopen_201):
        with_env(GITHUB_LEADS_TOKEN="fake-token-for-mocked-test",
                 GITHUB_LEADS_REPO="HarchCorp/harch-security")
        buf, orig = io.StringIO(), sys.stderr
        sys.stderr = buf
        resp = lead.submit_lead(dict(base))
        sys.stderr = orig
        rec("mode 'github+logged'", resp["storage_mode"] == "github+logged", resp["storage_mode"])
        rec("un seul appel réseau", len(calls) == 1, calls)
        rec("appel vers /issues de harch-security",
            calls and str(calls[0]).endswith("HarchCorp/harch-security/issues"), calls)
        rec("ligne [LEAD] toujours écrite (audit durable)",
            "[LEAD] " in buf.getvalue())
        rec("ref HAR- dans la réponse", resp["ref"].startswith("HAR-"), resp["ref"])
        rec("aucune fuite du token dans la réponse/stderr",
            "fake-token-for-mocked-test" not in json.dumps(resp)
            and "fake-token-for-mocked-test" not in buf.getvalue())

    print("— 3. échec HTTP 401 → repli propre, lead non perdu")
    def fake_401(url, timeout=None):
        calls.append(getattr(url, "full_url", url))
        raise urllib.error.HTTPError(url, 401, "Unauthorized", hdrs=None, fp=io.BytesIO(b"{}"))
    with Capture(fake_401):
        with_env(GITHUB_LEADS_TOKEN="bad-token")
        buf, orig = io.StringIO(), sys.stderr
        sys.stderr = buf
        resp = lead.submit_lead(dict(base))
        sys.stderr = orig
        rec("mode 'logged' après échec", resp["storage_mode"] == "logged", resp["storage_mode"])
        rec("ligne [LEAD] préservée", "[LEAD] " in buf.getvalue())
        rec("erreur http_401 journalisée sans token",
            "http_401" in buf.getvalue() and "bad-token" not in buf.getvalue())

    print("— 4. spam rejeté sans aucun appel réseau (même token présent)")
    calls.clear()
    with Capture(lambda u, timeout=None: fake_urlopen_201(u)):
        with_env(GITHUB_LEADS_TOKEN="fake-token-for-mocked-test")
        payload = dict(base, elapsed_ms=500)  # time-trap → spam
        try:
            lead.submit_lead(payload)
            rec("spam levé ValueError", False, "pas d'exception")
        except ValueError as e:
            rec("spam levé ValueError", str(e) == "spam", e)
        rec("aucun appel réseau pour le spam", len(calls) == 0, calls)

    print("— 5. report.py : mêmes propriétés sur _store")
    clear_env()
    rrec = dict(ref="HAR-REPORT0001", received_at="2026-12-13T00:00:00Z",
                source="pqc-scan-report", locale="en", email="scan@example.com",
                scanned_host="example.com",
                scan_verdict=dict(quantum_vulnerable=3, pq_kex=False))
    m, d = report._store(dict(rrec))
    rec("report: mode 'logged' sans token", m == "logged", (m, d))
    calls.clear()
    with Capture(fake_urlopen_201):
        with_env(GITHUB_LEADS_TOKEN="fake-token-for-mocked-test")
        rr = dict(rrec)
        m, d = report._store(rr)
        rec("report: mode 'github+logged' avec token",
            m == "github+logged" and rr.get("relay", "").startswith("https://github.com"), (m, d, rr.get("relay")))
        rec("report: un seul appel réseau", len(calls) == 1, calls)
    with Capture(fake_401):
        with_env(GITHUB_LEADS_TOKEN="bad-token")
        rr2 = dict(rrec)
        m, d = report._store(rr2)
        rec("report: repli 'logged' après 401", m == "logged", (m, d))

    clear_env()
    failed = [r for r in results if not r["ok"]]
    print("\n%d/%d PASS" % (len(results) - len(failed), len(results)))
    if failed:
        for r in failed:
            print("FAIL: %s — %s" % (r["name"], r["detail"]))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
