#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 85 — extraction du cas fondateur ec-null (chantier 81) vers le
JSON figé consommé par le module M3 du site.

Source RÉELLE : qa/chantier81/demo-orchestration.db (l'exécution consignée du
cas fondateur — 9 versions enregistrées de orc_796ace4e81). Lecture seule.

Le fichier produit (site/src/harch/data/ecnull_case.json) est FIGÉ : son
sha256 est épinglé dans docs/design/v25-modules-85-manifest.json et vérifié à
CHAQUE build par build_modules.load(). Toute divergence d'octet refuse le
build. Ré-exécuter ce script re-produit les mêmes octets (extraction
déterministe, clés triées).

Champs extraits — AUCUN n'est inventé :
  - pour chaque version enregistrée utile (v1, v5, v6, v7, v8, v9) : le
    package gp_75a56a99e5 (source algo:ec-null) avec governance_status,
    decision_validity, readiness, scope_fingerprint, scope_confirmed,
    decision_log (VERBATIM), blocking_reasons (code+basis), priority_basis ;
  - les ids réels de la chaîne de réévaluation (cbom/assessment/migration
    créés par le run de découverte du cas fondateur).
"""
import json
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
TSF = os.path.join(ROOT, "..", "harch-tsf", "qa", "chantier81", "demo-orchestration.db")
OUT = os.path.join(ROOT, "site", "src", "harch", "data", "ecnull_case.json")

# versions du document orchestration enregistrées dans le store du 81,
# dans l'ordre du cas fondateur (1=initial, 5=demande, 6=approbation,
# 7=dérive, 8=demande neuve, 9=ré-approbation)
STAGE_VERSIONS = [1, 5, 6, 7, 8, 9]


def package_fields(p):
    """Les champs du package réellement utilisés par M3 — rien d'autre."""
    return {
        "id": p["id"],
        "source_asset_id": p.get("source_asset_id"),
        "governance_status": p.get("governance_status"),
        "decision_validity": p.get("decision_validity"),
        "readiness": p.get("readiness"),
        "scope_fingerprint": p.get("scope_fingerprint"),
        "scope_confirmed": p.get("scope_confirmed", []),
        "decision_log": p.get("decision_log", []),
        "blocking_reasons": [
            {"code": b.get("code"), "basis": b.get("basis")}
            for b in p.get("blocking_reasons", []) or []],
        "priority": p.get("priority_basis", {}),
    }


def main():
    db = sqlite3.connect(TSF)
    db.row_factory = sqlite3.Row
    rows = db.execute(
        "SELECT version, doc FROM orchestrations WHERE id='orc_796ace4e81' "
        "ORDER BY version").fetchall()
    by_ver = {}
    for r in rows:
        by_ver.setdefault(int(r["version"]), json.loads(r["doc"]))

    stages = []
    for v in STAGE_VERSIONS:
        doc = by_ver[v]
        ec = next(p for p in doc["program"]["packages"]
                  if p.get("source_asset_id") == "algo:ec-null")
        stages.append({"store_version": v, "package": package_fields(ec)})

    # chaîne de réévaluation réellement créée par le run de découverte
    # (horodatée 2026-12-08T12:41:11Z — après le programme initial)
    chain2 = {
        "cbom": "cbom_a3e78fcd2e",
        "assessment": "asm_3ee7e2f8c2",
        "migration": "mig_6082ea82ba",
    }
    for t, key in (("cboms", "cbom"), ("assessments", "assessment"),
                   ("migrations", "migration")):
        got = db.execute("SELECT id FROM %s ORDER BY created_at" % t).fetchall()
        chain2[key] = [dict(x)["id"] for x in got][-1]

    out = {
        "case": "ec-null governed approval — founder case of chantier 81, "
                "replayed from the recorded store versions",
        "source_db": "harch-tsf/qa/chantier81/demo-orchestration.db",
        "orchestration_id": "orc_796ace4e81",
        "engine": "orchestration-1.0.0",
        "initial_chain": {
            "cbom": "cbom_9dd3f398bd", "assessment": "asm_9467fb2c2d",
            "migration": "mig_68e892fa0d"},
        "revalidation_chain": chain2,
        "stages": stages,
    }
    raw = json.dumps(out, ensure_ascii=False, indent=1,
                     sort_keys=True) + "\n"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(raw)
    import hashlib
    print("écrit", OUT)
    print("sha256:", hashlib.sha256(raw.encode("utf-8")).hexdigest())
    print("octets:", len(raw.encode("utf-8")))


if __name__ == "__main__":
    main()
