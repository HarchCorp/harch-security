#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — driver de reprise VLM (groupe EN) avec backoff 429.

Ne modifie rien hors qa/chantier108/vlm/. Réutilise le prompt exact de
scripts/vlm_108.py (import dynamique, aucune copie). Écrit les mêmes
sorties <capture>.vlm.json, avec attente/reprise sur erreur 429.
"""
import importlib.util
import json
import os
import subprocess
import sys
import time

ROOT = "/home/z/my-project/harch-security"
SHOTS = ROOT + "/qa/chantier108/captures"
OUT = ROOT + "/qa/chantier108/vlm"

spec = importlib.util.spec_from_file_location("vlm108", ROOT + "/scripts/vlm_108.py")
m = importlib.util.module_from_spec(spec)
sys.argv = ["vlm_108.py", "en"]
spec.loader.exec_module(m)  # lit GRP/NAMES/DESIGN/HINTS sans exécuter main()

NAMES = m.NAMES
HINTS = m.HINTS

def valid(out):
    if not (os.path.exists(out) and os.path.getsize(out) > 200):
        return False
    try:
        c = json.load(open(out))["choices"][0]["message"]["content"]
        return not c.startswith("ERREUR")
    except Exception:
        return False

def analyze(name):
    """Analyse une capture avec reprises (backoff) jusqu'à réussite."""
    img = "%s/%s.png" % (SHOTS, name)
    out = "%s/%s.vlm.json" % (OUT, name)
    if not os.path.isfile(img):
        return "CAPTURE MANQUANTE"
    if valid(out):
        try:
            return json.load(open(out))["choices"][0]["message"]["content"]
        except Exception:
            pass
    prompt = m.DESIGN.format(name=name, hint=HINTS.get(name, "page du site"))
    waits = [0, 45, 90, 120, 180, 240, 300, 300, 300, 300]
    for i, w in enumerate(waits):
        if w:
            print("  attente %ds avant tentative %d…" % (w, i + 1), flush=True)
            time.sleep(w)
        r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", img, "-o", out],
                           capture_output=True, text=True, timeout=300)
        if valid(out):
            try:
                return json.load(open(out))["choices"][0]["message"]["content"]
            except Exception:
                pass
        err = (r.stderr or r.stdout or "")[:200].replace("\n", " ")
        print("  échec %d/%d : %s" % (i + 1, len(waits), err), flush=True)
    return None

def main():
    ok, ko = 0, 0
    for name in NAMES:
        print("=" * 24, name, flush=True)
        c = analyze(name)
        if c is None:
            ko += 1
            print("ÉCHEC DÉFINITIF : %s" % name, flush=True)
        else:
            ok += 1
            print(c[:400], flush=True)
    print("BILAN ok=%d ko=%d" % (ok, ko), flush=True)

if __name__ == "__main__":
    main()
