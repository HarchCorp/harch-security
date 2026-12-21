#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 118 — serve_with_api.py : serve_dev + les fonctions API réelles.

Pour l'E2E local du Compte Recensement : sert dist/ comme serve_dev.py
(cleanUrls Vercel) ET délègue /api/scan et /api/lead aux VRAIS modules
api/scan.py / api/lead.py — le navigateur exécute le cycle complet
(signup → lead serveur → parc → scans réels → mur → exports).

Usage : python3 scripts/serve_with_api.py [port]   (défaut 8232)
"""
import importlib.util
import json
import os
import socket
import ssl
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import serve_dev  # noqa: E402 — VercelHandler + ThreadingHTTPServer


def _load(name):
    spec = importlib.util.spec_from_file_location(
        "harch_api_" + name, os.path.join(ROOT, "api", name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


scan_mod = _load("scan")
lead_mod = _load("lead")


class Handler(serve_dev.VercelHandler):
    def do_GET(self):
        if self.path.split("?")[0] == "/api/scan":
            return self._api_scan()
        return super().do_GET()

    def do_POST(self):
        p = self.path.split("?")[0]
        if p == "/api/lead":
            return self._api_lead()
        if p == "/api/scan":
            return self._api_scan()
        return super().do_POST() if hasattr(super(), "do_POST") else \
            self.send_error(404)

    def _json(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _api_scan(self):
        from urllib.parse import urlparse, parse_qs
        q = parse_qs(urlparse(self.path).query)
        host = (q.get("host") or [""])[0].strip()
        if not host:
            return self._json(400, dict(error="host parameter required"))
        if not scan_mod._valid_host(host):
            return self._json(400, dict(error="invalid host",
                                         detail="Use a plain public hostname, e.g. example.com"))
        try:
            return self._json(200, scan_mod.scan_host(host))
        except (socket.timeout, TimeoutError):
            return self._json(504, dict(error="timeout"))
        except ConnectionRefusedError:
            return self._json(502, dict(error="refused"))
        except ssl.SSLCertVerificationError as e:
            # même politique que la production : aucune donnée servie depuis
            # une poignée non vérifiable — le constat, pas la chaîne
            return self._json(200, dict(
                host=host, tls_error="certificate verification failed",
                detail=str(e)[:200],
                findings=[dict(surface="TLS handshake",
                               value="unverifiable certificate chain",
                               family="tls", quantum_vulnerable=None,
                               nist=None,
                               nist_label="The presented chain could not be verified.")],
                summary=dict(quantum_vulnerable=0, already_pqc=0, total=1),
                kb_version=scan_mod.KB_VERSION,
                defensive_note="verification failed before classification."))
        except socket.gaierror:
            return self._json(400, dict(error="dns", detail="Hostname not resolvable"))
        except OSError as e:
            return self._json(502, dict(error="network", detail=str(e)[:200]))

    def _api_lead(self):
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > 64 * 1024:
                raise ValueError("size")
            payload = json.loads(self.rfile.read(n) or b"{}")
            return self._json(200, lead_mod.submit_lead(payload))
        except ValueError as e:
            return self._json(400, dict(ok=False, error=str(e)))
        except Exception:  # noqa: BLE001
            return self._json(400, dict(ok=False, error="bad_payload"))

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8232
    os.chdir(serve_dev.ROOT)  # translate_path résout relatif au cwd — comme main()
    from http.server import ThreadingHTTPServer
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print("serve_with_api on http://127.0.0.1:%d (dist/ + /api/scan + /api/lead)" % port)
    srv.serve_forever()
