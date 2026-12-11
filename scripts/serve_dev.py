#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""serve_dev.py — serveur statique fidèle à la config Vercel du dépôt.

Émule pour les tests E2E locaux :
  - cleanUrls: true  → /en/contact sert dist/en/contact.html (le FICHIER
    prime sur le RÉPERTOIRE homonyme, comme Vercel)
  - 404 → dist/404.html
  - charset UTF-8 pour html/css/js
  - gzip sur les types textuels (chantier 88 : la production Vercel sert
    gzip — un labo sans compression fausserait tout Lighthouse mobile)
  - headers cache de vercel.json (chantier 65.2 : /assets/cache/* =
    fingerprinté → immutable 1 an ; le reste en revalidation).

Usage : python3 scripts/serve_dev.py [port]  (défaut 8088, sert dist/)
"""
import gzip
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8088


class VercelHandler(SimpleHTTPRequestHandler):
    def resolve(self, path):
        """Vercel cleanUrls resolution: file.html beats directory/."""
        p = super().translate_path(path)
        # file exists as-is → serve it
        if os.path.isfile(p):
            return p
        # cleanUrls: try path + '.html' BEFORE falling back to the directory
        cand = p + ".html"
        if os.path.isfile(cand):
            return cand
        # directory with index
        idx = os.path.join(p, "index.html") if os.path.isdir(p) else None
        if idx and os.path.isfile(idx):
            return idx
        return p

    def translate_path(self, path):
        return self.resolve(path)

    def do_GET(self):
        # never let the parent emit a 301 to a trailing-slash directory:
        # Vercel cleanUrls means /en/products is the FILE, not the dir
        self.path = self.path.split("?")[0]
        target = self.resolve(self.path)
        if os.path.isdir(target) and not os.path.isfile(target):
            # trailing-slash dir → index or 404
            idx = os.path.join(target, "index.html")
            if os.path.isfile(idx):
                self.path = self.path.rstrip("/") + "/index.html"
                target = self.resolve(self.path)
            else:
                self.send_error(404, "File not found")
                return
        ctype = self.guess_type(target)
        if os.path.isfile(target) and (
                "text/" in ctype or "javascript" in ctype or "json" in ctype):
            # CHANTIER 88 : la production Vercel sert gzip — les octets
            # transmis, pas les octets sur disque, sont ce que le
            # throttling Lighthouse facture.
            try:
                with open(target, "rb") as f:
                    body = f.read()
                enc = gzip.compress(body, 6)
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Encoding", "gzip")
                self.send_header("Content-Length", str(len(enc)))
                self.end_headers()
                self.wfile.write(enc)
            except BrokenPipeError:
                pass
            return
        super().do_GET()

    def guess_type(self, path):
        t = super().guess_type(path)
        if "html" in t or "css" in t or "javascript" in t or "json" in t:
            return t + "; charset=utf-8"
        return t

    def end_headers(self):
        # chantier 65.2 : émuler les headers cache de vercel.json —
        # /assets/cache/* = fingerprinté → immutable 1 an ; le reste (HTML,
        # posters, og, favicons : mutables) reste en revalidation.
        if self.path.startswith("/assets/cache/"):
            self.send_header("Cache-Control", "public, max-age=31536000, immutable")
        else:
            self.send_header("Cache-Control", "public, max-age=0, must-revalidate")
        super().end_headers()


def main():
    os.chdir(ROOT)
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), VercelHandler)
    print("serve_dev: http://127.0.0.1:%d -> %s (cleanUrls ON, gzip ON)" % (PORT, ROOT))
    srv.serve_forever()


if __name__ == "__main__":
    main()
