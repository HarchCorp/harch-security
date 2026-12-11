#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""serve_clean_85.py — serveur statique dist/ avec cleanUrls (miroir du
comportement Vercel : /en/contact → /en/contact.html, / → /en/). Utilisé par
les batteries e2e locales (e2e_chantier30 exige les URLs propres)."""
import http.server
import os
import socketserver
import sys
import urllib.parse

ROOT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "dist")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8088
ROOT = os.path.abspath(ROOT)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def translate_path(self, path):
        path = urllib.parse.unquote(path.split("?")[0])
        # cleanUrls Vercel : /en/products → /en/products.html AVANT la
        # résolution du dossier réel dist/en/products/ (les sous-pages),
        # /blog/ → blog/index.html, la racine → en/index.html.
        norm = path.rstrip("/") if path != "/" else "/"
        clean = os.path.join(ROOT, norm.lstrip("/"))
        if os.path.isfile(clean):
            return super().translate_path(path)
        if os.path.exists(clean + ".html"):
            return clean + ".html"
        if os.path.isdir(clean):
            idx = os.path.join(clean, "index.html")
            if os.path.exists(idx):
                return idx
        if norm == "/":
            return os.path.join(ROOT, "en", "index.html")
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), Handler) as httpd:
    print("serving %s on http://127.0.0.1:%d (cleanUrls)" % (ROOT, PORT))
    httpd.serve_forever()
