#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 92 — captures POST-fix des 5 zones corrigées + re-passe VLM."""
import json
import os
import subprocess
import time

BASE = "http://127.0.0.1:8088"
OUT = "/home/z/my-project/qa/chantier92/captures"
os.makedirs(OUT, exist_ok=True)


def ab(*args):
    return subprocess.run(["agent-browser", *args], capture_output=True,
                          text=True, timeout=120)


def shot(name):
    ab("screenshot", "%s/post-%s.png" % (OUT, name))
    print("  post-%s" % name)


ab("set", "viewport", "1440", "1000")
# 1. home (toggle + terminal)
ab("open", BASE + "/en/")
ab("wait", "--load", "networkidle")
time.sleep(4)
shot("en-home")
ab("open", BASE + "/fr/")
ab("wait", "--load", "networkidle")
time.sleep(4)
shot("fr-home")
# 2. products hub (chain desktop)
ab("open", BASE + "/en/products")
ab("wait", "--load", "networkidle")
time.sleep(1)
ab("scrollintoview", ".chain-wrap")
time.sleep(1)
shot("en-products-chain")
# 3. FR assessment (anchor alignment)
ab("open", BASE + "/fr/pqc-assessment")
ab("wait", "--load", "networkidle")
time.sleep(1)
shot("fr-pqc-assessment")
# 4. internal page toggle
ab("open", BASE + "/en/method")
ab("wait", "--load", "networkidle")
time.sleep(1)
shot("en-method")
# 5. mobile products (chain list)
ab("set", "viewport", "390", "844")
ab("open", BASE + "/fr/products")
ab("wait", "--load", "networkidle")
time.sleep(1)
ab("scrollintoview", ".chain-wrap")
time.sleep(1)
shot("fr-products-chain-m")
ab("open", BASE + "/en/products")
ab("wait", "--load", "networkidle")
time.sleep(1)
ab("scrollintoview", ".chain-wrap")
time.sleep(1)
shot("en-products-chain-m")
ab("set", "viewport", "1440", "1000")
print("DONE")
