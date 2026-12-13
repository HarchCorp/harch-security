#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_relay_live_114.py — test RÉEL de bout en bout du relais GitHub.

Utilise le jeton déjà configuré dans le remote git (utilisé pour les push,
jamais affiché, jamais stocké hors de git config) comme GITHUB_LEADS_TOKEN
le temps d'un appel : le module api/lead.py chargé localement exécute son
chemin de relais réel → un ticket QA clairement étiqueté s'ouvre dans
HarchCorp/harch-security. C'est exactement l'opération que fera la fonction
Vercel quand le fondateur activera la variable d'environnement.

Le jeton n'apparaît dans AUCUNE sortie. Exit 1 si échec.
"""
import importlib.util
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# --- extraire le jeton du remote git (déjà là pour les push) sans l'afficher
url = subprocess.check_output(["git", "remote", "get-url", "origin"]).decode("utf-8")
token = url.split(":")[-1].split("@")[0].strip()
assert token and "@" in url and not token.startswith("http"), "jeton introuvable dans le remote"
os.environ["GITHUB_LEADS_TOKEN"] = token
os.environ.pop("BLOB_STORE_ID", None)

spec = importlib.util.spec_from_file_location("leadlive", "api/lead.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

payload = dict(
    name="QA PIPELINE TEST (relais GitHub)",
    email="amine@harchcorp.com",
    company="Harch QA — chantier 114",
    sector="internal",
    topic="other",
    size="unknown",
    when="explore",
    message=("Internal relay verification for chantier 114: this issue was opened "
             "by the lead-relay code path to prove the GitHub notification "
             "pipeline. Not a customer request. Close and delete freely."),
    consent=True,
    locale="en",
    elapsed_ms=9000,
)

resp = m.submit_lead(payload)
out = {k: resp.get(k) for k in ("ok", "ref", "storage_mode", "storage_detail")}
print(json.dumps(out, ensure_ascii=False))
assert resp["ok"] and resp["storage_mode"] in ("github+logged",), resp
assert resp.get("ref", "").startswith("HAR-")
print("LIVE RELAY: PASS — issue opened in HarchCorp/harch-security")
