#!/usr/bin/env python3
"""Serve dist/ with Vercel-like cleanUrls: /en/products -> /en/products.html.

Also serves / -> redirect to /en/, and directory paths -> index.html.
Usage: python3 scripts/serve_dist.py [port]  (default 8088)
"""
import os
import sys
import posixpath
import urllib.parse
import http.server
import socketserver

ROOT = os.environ.get("HARCH_SERVE_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "dist"))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8088


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        if code == 404:
            p404 = os.path.join(ROOT, "404.html")
            if os.path.isfile(p404):
                body = open(p404, "rb").read()
                self.send_response(404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
        super().send_error(code, message, explain)
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def translate_path(self, path):
        # strip query + fragment, unquote
        path = path.split("?", 1)[0].split("#", 1)[0]
        path = urllib.parse.unquote(path)
        path = posixpath.normpath(path).lstrip("/")
        full = os.path.join(ROOT, path)

        if os.path.isdir(full):
            idx = os.path.join(full, "index.html")
            if os.path.isfile(idx):
                full = idx
        if not os.path.isfile(full):
            cand = full + ".html"
            if os.path.isfile(cand):
                full = cand
        return full

    def do_GET(self):
        # root -> /en/ (mirrors vercel.json 302)
        if self.path in ("/", "/index.html"):
            self.send_response(302)
            self.send_header("Location", "/en/")
            self.end_headers()
            return
        return super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    with Server(("", PORT), Handler) as httpd:
        print("serving %s at http://127.0.0.1:%d" % (ROOT, PORT), flush=True)
        httpd.serve_forever()
