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
sys.path.insert(0, ROOT)          # api.report / api.scan : imports du déploiement
import serve_dev  # noqa: E402 — VercelHandler + ThreadingHTTPServer


def _load(name):
    spec = importlib.util.spec_from_file_location(
        "harch_api_" + name, os.path.join(ROOT, "api", name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# report d'abord : scan fait « from api.report import make_token » — le
# module doit exister sous CE nom pour que le scan émette ses jetons.
report_mod = _load("report")
sys.modules.setdefault("api.report", report_mod)
scan_mod = _load("scan")
lead_mod = _load("lead")


class Handler(serve_dev.VercelHandler):
    def do_GET(self):
        p = self.path.split("?")[0]
        if p == "/api/scan":
            return self._api_scan()
        if p == "/api/report":
            return self._api_report()
        return super().do_GET()

    def do_POST(self):
        p = self.path.split("?")[0]
        if p == "/api/lead":
            return self._api_lead()
        if p == "/api/scan":
            return self._api_scan()
        if p == "/api/report":
            return self._api_report_post()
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

    def _api_report(self):
        """Chantier 121 : les chemins de l'API rapport (pdf/html/cbom).

        Le module api/report.py rend tout depuis des jetons signés ; ses
        réponses non-JSON (PDF binaire, page HTML citable, CBOM JSON en
        pièce jointe) sont écrites ici octet pour octet — même contrat que
        le runtime Vercel.
        """
        import hashlib
        import hmac as _hmac
        from urllib.parse import urlparse, parse_qs
        rm = report_mod
        # même dérivation du secret que la fonction (env local de test)
        if not rm.SECRET:
            return self._json(503, dict(ok=False, error="tokens_disabled"))
        q = parse_qs(urlparse(self.path).query)
        fmt = (q.get("format") or [""])[0].strip().lower()
        raw = list(q.get("token") or [])
        for grp in (q.get("tokens") or []):
            raw.extend([t for t in grp.split(",") if t])
        locale = (q.get("locale") or ["en"])[0]

        def _records(tokens):
            out = []
            for t in tokens:
                d = rm.check_token(t)
                if d is None:
                    return None
                out.append(d)
            seen, ded = set(), []
            for d in out:
                if d["h"] not in seen:
                    seen.add(d["h"])
                    ded.append(d)
            return ded

        def _binary(ctype, fname, body):
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Disposition", 'attachment; filename="%s"' % fname)
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        if fmt == "pdf":
            recs = _records(raw)
            if recs is None:
                return self._json(401, dict(ok=False, error="invalid_token"))
            pdf = rm.render_scan_pdf(recs, locale)
            fname = rm._pdf_filename(recs)
            return _binary("application/pdf", fname, pdf)
        if fmt == "cbom":
            recs = _records(raw)
            if recs is None:
                return self._json(401, dict(ok=False, error="invalid_token"))
            bom = rm.render_scan_cbom(recs, locale)
            return _binary("application/json; charset=utf-8",
                           rm._cbom_filename(recs), bom)
        if fmt == "html":
            if len(raw) > 1:
                return self._json(400, dict(ok=False, error="single_token_only"))
            if not raw:
                return self._json(400, dict(ok=False, error="bad_request", code="token"))
            d = rm.check_token(raw[0])
            if d is None:
                return self._json(401, dict(ok=False, error="invalid_token"))
            body = rm.render_report_html(d, locale)
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store, max-age=0")
            self.send_header("X-Robots-Tag", "noindex, nofollow")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return None
        # POST (rapport par e-mail) : JSON seulement
        return self._json(200, dict(ok=True, endpoint="report",
                                    tokens_enabled=True, pdf=True, html=True,
                                    cbom=True, version="1.3.0-chantier121"))

    def _api_report_post(self):
        """POST /api/report : pdf/cbom en libre-service ou demande par e-mail."""
        import json as _json
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > 32 * 1024:
                raise ValueError("size")
            payload = _json.loads(self.rfile.read(n) or b"{}")
        except (ValueError, UnicodeDecodeError):
            return self._json(400, dict(ok=False, error="bad_request"))
        fmt = str(payload.get("format") or "").strip().lower()
        if fmt in ("pdf", "cbom"):
            toks = payload.get("tokens") if isinstance(payload.get("tokens"), list) \
                else ([payload["token"]] if isinstance(payload.get("token"), str) else [])
            toks = [t for t in toks if isinstance(t, str) and t]
            recs = []
            for t in toks:
                d = report_mod.check_token(t)
                if d is None:
                    return self._json(401, dict(ok=False, error="invalid_token"))
                recs.append(d)
            if not recs:
                return self._json(400, dict(ok=False, error="bad_request", code="token"))
            locale = payload.get("locale") or "en"
            if fmt == "pdf":
                body = report_mod.render_scan_pdf(recs, locale)
                ctype = "application/pdf"
                fname = report_mod._pdf_filename(recs)
            else:
                body = report_mod.render_scan_cbom(recs, locale)
                ctype = "application/json; charset=utf-8"
                fname = report_mod._cbom_filename(recs)
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Disposition", 'attachment; filename="%s"' % fname)
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return None
        # demande e-mail : le vrai chemin serveur (stockage + relais)
        try:
            return self._json(200, report_mod.submit_report_request(payload))
        except ValueError as e:
            code = str(e)
            if code == "spam":
                return self._json(200, dict(ok=True, ref="HAR-TESTLOCAL000"))
            if code == "token":
                return self._json(401, dict(ok=False, error="invalid_token"))
            return self._json(400, dict(ok=False, error="invalid_field", code=code))

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8232
    os.chdir(serve_dev.ROOT)  # translate_path résout relatif au cwd — comme main()
    from http.server import ThreadingHTTPServer
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print("serve_with_api on http://127.0.0.1:%d (dist/ + /api/scan + /api/lead)" % port)
    srv.serve_forever()
