#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""submit_indexnow.py — Chantier 42 : soumission des URLs à IndexNow.

POST https://api.indexnow.org/IndexNow avec le lot JSON (host, key,
keyLocation, urlList). Le protocole est self-service : la clé est publique,
le fichier {clé}.txt à la racine prouve la propriété du domaine. Moteurs
participants : Bing, Yandex, Seznam, Naver, Yep… (pas Google).
Réponses attendues : 200 (OK) / 202 (accepté, crawl à venir) ; 400/403 =
erreur (clé invalide, URLs d'un autre hôte…).
"""
import json
import re
import sys
import urllib.request

HOST = "harchsecurity.tech"
KEY = "9c2f74e1a5d83b06f41a2c9d6e7b8a04"
KEY_LOCATION = "https://%s/%s.txt" % (HOST, KEY)
SITEMAP = "https://%s/sitemap.xml" % HOST


def main():
    with urllib.request.urlopen(SITEMAP, timeout=30) as r:
        xml = r.read().decode()
    urls = re.findall(r"<loc>([^<]+)</loc>", xml)
    urls = [u for u in urls if u.startswith("https://" + HOST)]
    print("URLs du sitemap : %d" % len(urls))
    # vérifier le fichier de clé avant de soumettre
    with urllib.request.urlopen(KEY_LOCATION, timeout=30) as r:
        body = r.read().decode().strip()
    assert body == KEY, "key file mismatch: %r" % body[:40]
    print("fichier de clé vérifié : %s" % KEY_LOCATION)
    payload = json.dumps({
        "host": HOST, "key": KEY, "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }).encode()
    req = urllib.request.Request("https://api.indexnow.org/IndexNow",
                                 data=payload, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            print("réponse IndexNow : %d %s" % (r.status, r.read().decode()[:120]))
            ok = r.status in (200, 202)
    except urllib.error.HTTPError as e:
        print("réponse IndexNow : ERREUR %d %s" % (e.code, e.read().decode()[:200]))
        ok = False
    # persister la trace de la soumission
    trace = dict(submitted=len(urls), ok=ok,
                 key_location=KEY_LOCATION, endpoint="https://api.indexnow.org/IndexNow")
    with open("qa/indexnow_submission.json", "w", encoding="utf-8") as f:
        json.dump(trace, f, ensure_ascii=False, indent=2)
    print("trace : qa/indexnow_submission.json")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
