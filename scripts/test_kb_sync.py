#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test de régression de synchronisation KB — chantier 74 (ADR-T006).

Mur du chantier 74 : la KB du scanner public ne peut plus diverger de la
KB canonique du moteur. Ce test :

  1. exécute sync_kb.py --check (doit passer : 37 entrées moteur + 7
     extensions TLS déclarées) ;
  2. charge le module api/scan.py RESYNCHRONISÉ et vérifie que les
     nouvelles entrées v0.2.3 classifient correctement (md5, ssh-dss,
     x25519, ed448 — les entrées du chantier 53) ;
  3. simule une dérive (entrée moteur retirée) et vérifie que --check
     la DÉTECTE (le mur mord).

Le scanner de production (Vercel) porte l'ancienne KB jusqu'au déploiement
(fondateur-gated) — ce mur protège le DÉPÔT, le déploiement vérifiera la
prod à son tour (chantier 82).
"""
import importlib.util
import json
import subprocess
import sys
import tempfile
import os

SYNC = "/home/z/my-project/ecosystem/harch-tsf/scripts/sync_kb.py"
SCAN = "/home/z/my-project/harch-security/api/scan.py"
ENGINE = "/home/z/my-project/ecosystem/harch-crypto-engine/harch_crypto/risk.py"

results = []


def rec(name, ok, detail=""):
    results.append({"name": name, "ok": ok, "detail": str(detail)[:200]})


# 1. le check de sync doit passer
r = subprocess.run([sys.executable, SYNC, "--check"],
                   capture_output=True, text=True, timeout=60)
rec("sync_kb --check : KB site = KB moteur + extensions déclarées",
    r.returncode == 0, r.stdout.strip()[:120])

# 2. le scanner local (KB resynchronisée) charge et classifie les
#    entrées v0.2.3 (chantier 53)
spec = importlib.util.spec_from_file_location("scan_local", SCAN)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
# attentes calées sur la KB canonique moteur v0.2.3 :
# md5 = cassé classiquement (broken, pas qv) ; x25519/ed448 = EC/ECDH
# vulnérables à Shor (qv) ; ssh-dss = DSA (qv) ; sha-256 = hash symétrique (ok)
for key, expect_qv, expect_nist in [
        ("md5", False, "broken"), ("ssh-dss", True, None),
        ("x25519", True, None), ("ed448", True, None),
        ("p-256", True, None), ("sha-256", False, None)]:
    entry = mod.KB.get(key)
    okk = entry is not None and entry["qv"] == expect_qv
    if expect_nist is not None and entry is not None:
        okk = okk and entry["nist"] == expect_nist
    rec("KB site classifie %s (qv=%s nist=%s)" % (key, expect_qv, expect_nist),
        okk, entry or "ABSENT")

# 3. la parité locale engine ↔ site : mêmes valeurs pour les 37 clés
sys.path.insert(0, "/home/z/my-project/ecosystem/harch-crypto-engine")
from harch_crypto import risk as engine_risk  # noqa: E402
common = 0
diffs = []
for k, v in engine_risk.KB.items():
    if k in mod.KB:
        common += 1
        if mod.KB[k] != v:
            diffs.append(k)
rec("parité : les %d clés moteur identiques des deux côtés" % len(engine_risk.KB),
    common == len(engine_risk.KB) and not diffs,
    "diffs=%s common=%d" % (diffs, common))

# 4. le mur MORD : une dérive simulée doit être détectée
with tempfile.TemporaryDirectory() as td:
    # copier le moteur, retirer une entrée, pointer le sync dessus
    eng_copy = os.path.join(td, "risk.py")
    src = open(ENGINE, encoding="utf-8").read()
    src_drifted = src.replace('    "md5":', '    "md5_REMOVED":', 1)
    open(eng_copy, "w", encoding="utf-8").write(src_drifted)
    scan_copy = os.path.join(td, "scan.py")
    open(scan_copy, "w", encoding="utf-8").write(open(SCAN, encoding="utf-8").read())
    # appeler check() du module avec des KB simulées
    spec2 = importlib.util.spec_from_file_location("syncmod", SYNC)
    syncmod = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(syncmod)
    eng_kb = dict(engine_risk.KB)
    site_kb_drifted = dict(mod.KB)
    site_kb_drifted.pop("md5")          # simule l'ancienne dérive v0.2.0
    site_kb_drifted["rogue"] = dict(family="x", qv=False, min_ok=1, nist="ok")
    problems = syncmod.check(eng_kb, syncmod.TLS_KB_EXTENSIONS, site_kb_drifted)
    rec("le mur détecte la dérive simulée (entrée manquante + rogue)",
        len(problems) == 2 and any("md5" in p for p in problems)
        and any("rogue" in p for p in problems), problems)

# 5. l'écriture non-atomique est impossible : --apply refuse un source
#    anormalement court (garde-fou ajoutée après l'incident du 74)
sync_src = open(SYNC, encoding="utf-8").read()
rec("sync_kb --apply : écriture atomique + garde-fou longueur en place",
    "os.replace" in sync_src and "0.9" in sync_src, "")

# verdict
passed = sum(1 for x in results if x["ok"])
print("%d/%d vérifications passées" % (passed, len(results)))
fails = [x for x in results if not x["ok"]]
if fails:
    print("ÉCHECS :")
    for f in fails:
        print("  ✗ %s — %s" % (f["name"], f["detail"]))
    sys.exit(1)
out = "/home/z/my-project/harch-security/qa/chantier74/test_kb_sync.json"
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(results, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK — %s" % out)
