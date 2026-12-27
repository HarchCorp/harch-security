#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 174 — IndexNow : la soumission.

Le protocole : une clé générée par nous, servie à la racine
(harchsecurity.tech/{key}.txt), puis la liste des URLs postée à l'API
partagée (Bing, Yandex, Seznam et les autres moteurs IndexNow la
relisent). Ce script soumet toutes les URLs du sitemap vivant.

Usage : python3 scripts/indexnow_submit.py [--dry]
"""
import json
import os
import sys
import urllib.request

DOMAIN = "https://harchsecurity.tech"
KEY_FILE = "/home/z/my-project/scripts/.indexnow_key"
SITEMAP = f"{DOMAIN}/sitemap.xml"
ENDPOINT = "https://api.indexnow.org/indexnow"


def main():
    dry = "--dry" in sys.argv
    key = open(KEY_FILE).read().strip()
    key_location = f"{DOMAIN}/{key}.txt"

    # fetch the live sitemap
    with urllib.request.urlopen(SITEMAP) as r:
        xml = r.read().decode("utf-8")
    urls = [
        line.split("<loc>")[1].split("</loc>")[0]
        for line in xml.split("<url>")
        if "<loc>" in line
    ]
    urls = [u for u in urls if "/defend" not in u]  # noindex, jamais soumise
    print(f"{len(urls)} URLs from the live sitemap")
    print(f"key location: {key_location}")

    # verify the key file is served before submitting
    with urllib.request.urlopen(key_location) as r:
        served = r.read().decode("utf-8").strip()
    assert served == key, f"key file mismatch: served {served!r}"
    print("key file: served, matches")

    if dry:
        for u in urls:
            print("  would submit:", u)
        return

    body = json.dumps({
        "host": "harchsecurity.tech",
        "key": key,
        "keyLocation": key_location,
        "urlList": urls,
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as r:
            print("response:", r.status, r.reason)
    except urllib.error.HTTPError as e:
        # 200/202 = accepted; 400 bad request; 403 key invalid; 422 no valid urls
        print("response:", e.code, e.reason)
        print(e.read().decode("utf-8", "replace")[:300])

    out = "/home/z/my-project/harch-security/qa/chantier174/indexnow-submit.json"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump({"urls": urls, "keyLocation": key_location, "at": "2026-12-28"}, f, indent=1)


if __name__ == "__main__":
    main()
