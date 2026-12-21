# -*- coding: utf-8 -*-
"""api/scan.py — Harch Security free TLS crypto-exposure scanner (Chantier 36).

A Vercel Python function (BaseHTTPRequestHandler) that performs ONE live TLS
handshake against a user-supplied host:443 and classifies what it finds
against the same published NIST IR 8547 knowledge base that powers the
harch-crypto-engine and Harch CryptoMap.

DEFENSIVE ONLY: it reads the published properties of the algorithms a server
already announces (one handshake, no probing, no breaking). It never attempts
to break, stress or weaken any cryptographic mechanism.

Self-contained by design: this KB is vendored from harch-crypto-engine
risk.py (single source of truth in that repo; re-vendor on KB change there).
KB version tracked below so scan results stay honest about their basis.
"""
from http.server import BaseHTTPRequestHandler
import json
import socket
import ssl
import time

KB_VERSION = "engine-v0.2.3+tls-ext (generated, sha 9ebf4afacab6)"
SCAN_TIMEOUT = 8  # seconds, one handshake
MAX_RESULTS_HOSTS = 1  # one host per scan, deliberately

# ---------------------------------------------------------------------------
# Vendored knowledge base — published properties only
# (harch-crypto-engine/harch_crypto/risk.py, engine v0.2.0, 2026-12-04)
# ---------------------------------------------------------------------------
# ── Knowledge base (GENERATED — DO NOT EDIT BY HAND) ──────────────
# Canonical source : harch-crypto-engine/harch_crypto/risk.py
# Engine source sha256[:12] : 9ebf4afacab6
# + scanner-local TLS extensions, declared & justified in
#   harch-tsf/scripts/sync_kb.py (TLS_KB_EXTENSIONS)
# Regenerate : harch-tsf/scripts/sync_kb.py --apply
# Drift check : harch-tsf/scripts/sync_kb.py --check (CI-enforced)
KB = {
    "rsaEncryption": dict(family='rsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "rsa": dict(family='rsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "id-ecPublicKey": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "ec": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "ecdsa-with-sha256": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "ed25519": dict(family='ed25519', qv=True, min_ok=256, nist='deprecated_2030'),
    "ssh-ed25519": dict(family='ed25519', qv=True, min_ok=256, nist='deprecated_2030'),
    "ssh-rsa": dict(family='rsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "dh": dict(family='dh', qv=True, min_ok=2048, nist='deprecated_2030'),
    "rs256": dict(family='rsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "es256": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "hs256": dict(family='hmac', qv=False, min_ok=256, nist='ok'),
    "sha1": dict(family='sha1', qv=False, min_ok=0, nist='disallowed_2030'),
    "sha256withrsaencryption": dict(family='rsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "sha1withrsaencryption": dict(family='rsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "md5withrsaencryption": dict(family='rsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "md5": dict(family='md5', qv=False, min_ok=0, nist='broken'),
    "dsa": dict(family='dsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "ssh-dss": dict(family='dsa', qv=True, min_ok=2048, nist='deprecated_2030'),
    "x25519": dict(family='x25519', qv=True, min_ok=256, nist='deprecated_2030'),
    "x448": dict(family='x448', qv=True, min_ok=448, nist='deprecated_2030'),
    "ed448": dict(family='ed25519', qv=True, min_ok=448, nist='deprecated_2030'),
    "p-256": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "p-384": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "p-521": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "secp256r1": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "prime256v1": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "secp256k1": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "secp384r1": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "secp521r1": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
    "sha2": dict(family='sha2', qv=False, min_ok=0, nist='ok'),
    "sha-256": dict(family='sha2', qv=False, min_ok=0, nist='ok'),
    "aes": dict(family='aes', qv=False, min_ok=128, nist='ok'),
    "3des": dict(family='3des', qv=False, min_ok=0, nist='broken'),
    "ml-kem": dict(family='ml-kem', qv=False, min_ok=0, nist='pqc_standard'),
    "ml-dsa": dict(family='ml-dsa', qv=False, min_ok=0, nist='pqc_standard'),
    "slh-dsa": dict(family='slh-dsa', qv=False, min_ok=0, nist='pqc_standard'),
    # ── scanner-local TLS extensions (declared) ──
    "tlsaes128gcmsha256": dict(family='aes-gcm', qv=False, min_ok=128, nist='ok'),
    "tlsaes256gcmsha384": dict(family='aes-gcm', qv=False, min_ok=256, nist='ok'),
    "ecdsa-with-sha384": dict(family='ec', qv=True, min_ok=384, nist='deprecated_2030'),
    "ecdsa-with-sha512": dict(family='ec', qv=True, min_ok=512, nist='deprecated_2030'),
    "sha384withrsaencryption": dict(family='rsa', qv=True, min_ok=3072, nist='deprecated_2030'),
    "sha512withrsaencryption": dict(family='rsa', qv=True, min_ok=3072, nist='deprecated_2030'),
    "id-eccPublicKey": dict(family='ec', qv=True, min_ok=256, nist='deprecated_2030'),
}

NIST_LABELS = {
    "ok": "No migration pressure",
    "deprecated_2030": "Quantum-vulnerable — deprecated after 2030 (NIST IR 8547)",
    "disallowed_2030": "Disallowed after 2030",
    "disallowed_2035": "Disallowed after 2035",
    "pqc_standard": "Post-quantum standard (FIPS 203/204/205) — no migration needed",
}

def _classify(name):
    """Normalize an OpenSSL-style name to (kb_key, kb_entry) or (name, None)."""
    n = name.lower().replace("-", "").replace("_", "").replace(" ", "")
    # direct + family-prefix lookup
    for key in KB:
        if n == key.lower().replace("-", ""):
            return key, KB[key]
    for key in KB:
        if n.startswith(key.lower().replace("-", "")) or key.lower().replace("-", "") in n:
            return key, KB[key]
    return name, None

# ---------------------------------------------------------------------------
# Minimal DER (X.509) walk — pure stdlib, defensive reads of published fields.
# Extracts: signature-algorithm OID, SPKI algorithm OID, RSA modulus bits.
# ---------------------------------------------------------------------------
def _tlv(data, i=0):
    tag = data[i]; i += 1
    ln = data[i]; i += 1
    if ln & 0x80:
        n = ln & 0x7f
        ln = int.from_bytes(data[i:i + n], "big"); i += n
    return tag, data[i:i + ln], i + ln

def _items(content):
    i = 0
    out = []
    while i < len(content):
        t, v, i2 = _tlv(content, i)
        out.append((t, v))
        i = i2
    return out

def _oid(b):
    out = []
    acc = 0
    for x in b[1:]:
        acc = (acc << 7) | (x & 0x7f)
        if x < 128:
            out.append(acc)
            acc = 0
    return "%d.%d.%s" % (b[0] // 40, b[0] % 40, ".".join(str(v) for v in out))

# OIDs actually seen in server certificates (defensive whitelist — anything
# else is reported as "not in the public knowledge base", never guessed)
OID_SIG = {
    "1.2.840.113549.1.1.11": "sha256WithRSAEncryption",
    "1.2.840.113549.1.1.12": "sha384WithRSAEncryption",
    "1.2.840.113549.1.1.13": "sha512WithRSAEncryption",
    "1.2.840.113549.1.1.5": "sha1WithRSAEncryption",
    "1.2.840.113549.1.1.4": "md5WithRSAEncryption",
    "1.2.840.10045.4.3.2": "ecdsa-with-SHA256",
    "1.2.840.10045.4.3.3": "ecdsa-with-SHA384",
    "1.2.840.10045.4.3.4": "ecdsa-with-SHA512",
    # Chantier 76 : « 1.2.840.10045.4.3 » retiré — l'arc nu id-ecdsa-with-sha2
    # n'apparaît jamais dans un certificat réel (les certificats portent
    # 4.3.2/.3.3/.3.4) et il était étiqueté « ecdsa-with-SHA1 » à tort
    # (SHA1 = 1.2.840.10045.4.1) — étiquette fausse supprimée, rien deviné.
    "1.2.840.10045.4.1": "ecdsa-with-SHA1",
}
OID_PK = {
    "1.2.840.113549.1.1.1": "rsaEncryption",
    "1.2.840.10045.2.1": "id-ecPublicKey",
    "1.3.101.112": "ed25519",
    "1.3.101.113": "ed448",
    "1.3.101.110": "x25519",
}

def _der_facts(der):
    """Extract (sig_alg_name, spki_alg_name, rsa_bits_or_None) from a DER cert."""
    out = dict(sig=None, spki=None, bits=None)
    try:
        _, content, _ = _tlv(der)
        outer = _items(content)
        tbs = outer[0][1]
        tb = _items(tbs)
        base = 1 if tb[0][0] == 0xA0 else 0
        sig_items = _items(tb[base + 1][1])
        out["sig"] = OID_SIG.get(_oid(sig_items[0][1]))
        spki_parts = _items(tb[base + 5][1])
        alg_items = _items(spki_parts[0][1])
        oid = _oid(alg_items[0][1])
        out["spki"] = OID_PK.get(oid)
        if oid == "1.2.840.113549.1.1.1":  # rsaEncryption → modulus size
            key_content = spki_parts[1][1][1:]
            _, rsa_seq, _ = _tlv(key_content)
            rsa_items = _items(rsa_seq)
            modulus = rsa_items[0][1]
            out["bits"] = (len(modulus) - (1 if modulus[0] == 0 else 0)) * 8
    except (IndexError, ValueError):
        pass
    return out

def _sig_algo_info(cert, der):
    """Prefer the DER walk (exact); fall back to the stdlib field if any."""
    if der:
        facts = _der_facts(der)
        if facts.get("sig"):
            kb = KB.get(facts["sig"].lower())
            return dict(raw=facts["sig"], kb_key=facts["sig"].lower(), kb=kb)
    sig = cert.get("signatureAlgorithm") or cert.get("sigalg") or ""
    if sig:
        k, kb = _classify(sig)
        return dict(raw=sig, kb_key=k, kb=kb)
    return None

def _cipher_families(peer_ciphers):
    """Classify the negotiated cipher + curves actually used (best effort:
    OpenSSL cipher names contain the family, e.g. ECDHE-RSA-AES128-GCM)."""
    out = []
    for c in peer_ciphers:
        k, kb = _classify(c)
        if kb:
            out.append(dict(raw=c, kb_key=k, family=kb["family"], qv=kb["qv"], nist=kb["nist"]))
    return out

def _pubkey_family(cert):
    """Certificate public-key type from the decoded cert dict (stdlib gives
    e.g. ('RSA', '2048') tuples under 'subjectAltName'-adjacent keys)."""
    # python stdlib: cert dict has no direct key-type field; derive from the
    # signature algorithm + SPKI embedded info is not exposed. Instead use
    # the PEM 'subjectPublicKeyAlgorithm' when present (py>=3.13) or fall back
    # to the signature algorithm family as an honest approximation.
    for key in ("subjectPublicKeyAlgorithm", "publicKeyAlgorithm"):
        if cert.get(key):
            return cert[key]
    return None

# Chantier 43 : compact findings carried inside the signed token (the PDF
# renders exactly this — nothing client-side can alter it). Surfaces map to
# short codes; values capped; verdicts normalized to 5 codes.
_SURFACE_CODES = {
    "Certificate signature algorithm": "sig",
    "Certificate public key": "spki",
    "Negotiated cipher suite": "cipher",
    "TLS protocol version": "tlsver",
    "Key-exchange group (transport)": "kex",
    "Certificate expiry": "expiry",
}

def _compact_findings(findings):
    out = []
    for f in findings:
        qv = f.get("quantum_vulnerable")
        if qv is True:
            code = "qv"
        elif f.get("value") == "X25519MLKEM768" or f.get("nist") == "pqc_standard":
            code = "pqc"
        elif qv is False:
            code = "ok"
        elif f.get("family") == "unknown":
            code = "unk"
        else:
            code = "info"
        surface = f.get("surface") or ""
        out.append([_SURFACE_CODES.get(surface, surface[:28]),
                    str(f.get("value") or "")[:96], code])
    return out[:8]

def scan_host(host, port=443):
    """One handshake, one read of published properties. Defensive only."""
    t0 = time.time()
    ctx = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=SCAN_TIMEOUT) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as tls:
            cert = tls.getpeercert()
            der = tls.getpeercert(binary_form=True)
            version = tls.version()
            cipher = tls.cipher()          # (name, proto, bits)
            shared = tls.shared_ciphers() if hasattr(tls, "shared_ciphers") else []
            if not shared:
                shared = []
    elapsed_ms = int((time.time() - t0) * 1000)

    # --- signature algorithm + certificate public key (the cert's own
    # quantum-vulnerable surface — extracted from the DER, published fields)
    sig = _sig_algo_info(cert, der)
    findings = []
    if sig and sig["kb"]:
        findings.append(dict(
            surface="Certificate signature algorithm",
            value=sig["raw"],
            family=sig["kb"]["family"],
            quantum_vulnerable=sig["kb"]["qv"],
            nist=sig["kb"]["nist"],
            nist_label=NIST_LABELS.get(sig["kb"]["nist"], sig["kb"]["nist"]),
        ))
    elif sig:
        findings.append(dict(
            surface="Certificate signature algorithm", value=sig["raw"],
            family="unknown", quantum_vulnerable=None, nist=None,
            nist_label="Not in the public knowledge base — no verdict issued"))

    der_facts = _der_facts(der)
    if der_facts.get("spki"):
        spki_kb = KB.get(der_facts["spki"])
        bits = der_facts.get("bits")
        value = der_facts["spki"] + (" (%d bits)" % bits if bits else "")
        if spki_kb:
            weak = bits is not None and bits < spki_kb["min_ok"]
            findings.append(dict(
                surface="Certificate public key", value=value,
                family=spki_kb["family"], quantum_vulnerable=spki_kb["qv"],
                nist=spki_kb["nist"],
                nist_label=NIST_LABELS.get(spki_kb["nist"], spki_kb["nist"]) +
                           (" — below the %d-bit classical minimum for this family" % spki_kb["min_ok"] if weak else ""),
                below_classical_minimum=weak or None,
            ))
        else:
            findings.append(dict(
                surface="Certificate public key", value=value,
                family="unknown", quantum_vulnerable=None, nist=None,
                nist_label="Not in the public knowledge base — no verdict issued"))

    # --- negotiated cipher suite + Kx family (what the endpoint actually uses)
    if cipher:
        cname, proto, bits = cipher[0], cipher[1], cipher[2]
        k, kb = _classify(cname)
        if kb:
            findings.append(dict(
                surface="Negotiated cipher suite", value=cname,
                family=kb["family"], quantum_vulnerable=kb["qv"],
                nist=kb["nist"], nist_label=NIST_LABELS.get(kb["nist"], kb["nist"])))
        else:
            # honest fallback: classify by name tokens
            qv = any(t in cname.upper() for t in ("RSA", "ECDH", "ECDHE", "DHE"))
            findings.append(dict(
                surface="Negotiated cipher suite", value=cname,
                family="tls", quantum_vulnerable=qv if qv else None,
                nist=None,
                nist_label=("Key exchange uses a quantum-vulnerable public-key mechanism"
                            if qv else
                            "Symmetric/AEAD suite — no public-key migration pressure")))
    findings.append(dict(
        surface="TLS protocol version", value=version,
        family="tls", quantum_vulnerable=None, nist=None,
        nist_label="Protocol version recorded; not itself a public-key mechanism"))

    # --- key-exchange layer (transport): does the endpoint negotiate a
    # quantum-safe hybrid group? One extra handshake offering ONLY
    # X25519MLKEM768 (FIPS 203 + RFC 9370 hybrid). If the handshake
    # succeeds, the server does PQ key exchange today; if it fails, every
    # connection it accepts uses a classical (quantum-vulnerable) KEM.
    pq_kex = _probe_pq_kex(host, port)
    if pq_kex is True:
        findings.append(dict(
            surface="Key-exchange group (transport)", value="X25519MLKEM768",
            family="ml-kem-hybrid", quantum_vulnerable=False, nist="pqc_standard",
            nist_label="Quantum-safe hybrid key exchange (ML-KEM, FIPS 203) negotiated — the transport layer of this endpoint is post-quantum"))
    elif pq_kex is False:
        findings.append(dict(
            surface="Key-exchange group (transport)", value="classical only",
            family="classical-kex", quantum_vulnerable=True, nist="deprecated_2030",
            nist_label="No quantum-safe key exchange offered — classical groups only (quantum-vulnerable, NIST IR 8547); enable hybrid X25519MLKEM768"))
    else:
        # probe unavailable (no openssl CLI on the platform): say so
        # honestly rather than guessing
        findings.append(dict(
            surface="Key-exchange group (transport)", value="not probed",
            family="kex", quantum_vulnerable=None, nist=None,
            nist_label="Key-exchange layer not probed on this platform — certificate findings stand; a full assessment covers the transport layer"))

    # --- expiry (published property, maintenance signal)
    not_after = cert.get("notAfter")
    if not_after:
        findings.append(dict(
            surface="Certificate expiry", value=not_after, family="x509",
            quantum_vulnerable=None, nist=None,
            nist_label="Maintenance signal: renew before expiry"))

    subject = dict(x[0] for x in cert.get("subject", ())) if cert.get("subject") else {}
    issuer = dict(x[0] for x in cert.get("issuer", ())) if cert.get("issuer") else {}
    # Chantier 118 (fix) : le SAN de getpeercert() est un tuple de paires
    # (('DNS','a'), ('DNS','b')) — l'ancien accès .get("DNS", []) sur ce
    # tuple échouait silencieusement → toujours []. Les deux formes gérées.
    san_raw = cert.get("subjectAltName")
    if isinstance(san_raw, dict):
        sans = [v for k, v in (san_raw.get("DNS") or [])]
    else:
        sans = [v for k, v in (san_raw or ()) if k == "DNS"]
    qv_count = sum(1 for f in findings if f["quantum_vulnerable"])
    pqc_count = sum(1 for f in findings if f.get("nist") == "pqc_standard")
    # scan-result token (lets the visitor request the report by email; the
    # /api/report function validates it — stateless, HMAC)
    token = None
    try:
        from api.report import make_token  # same deployment root
    except ImportError:
        try:
            import report as _report_mod  # Vercel python runtime: flat imports
            make_token = _report_mod.make_token
        except ImportError:
            make_token = None
    if make_token is not None:
        try:
            pq_flag = any(f.get("value") == "X25519MLKEM768" for f in findings)
            token = make_token(host, qv_count, pq_flag,
                               findings=_compact_findings(findings), kb=KB_VERSION)
        except Exception:
            token = None
    return dict(
        host=host, port=port, tls_version=version, cipher=cipher[0] if cipher else None,
        subject=subject.get("commonName") or subject.get("organizationName") or host,
        issuer=issuer.get("commonName") or issuer.get("organizationName") or "",
        sans=sans[:20], not_after=not_after,
        findings=findings,
        summary=dict(quantum_vulnerable=qv_count, already_pqc=pqc_count,
                     total=len(findings)),
        elapsed_ms=elapsed_ms,
        kb_version=KB_VERSION,
        scanned_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        token=token,
        defensive_note=("One handshake per layer, published properties only — this scan "
                        "classifies what the endpoint already announces; it does not "
                        "attempt to break, stress or weaken any cryptographic mechanism."),
    )

_INVALID = ("is not a valid hostname",)
def _valid_host(h):
    if not h or not isinstance(h, str) or len(h) > 253:
        return False
    host = h.strip().lower()
    if host in ("localhost", "0.0.0.0", "127.0.0.1", "::1"):
        return False
    # letters/digits/hyphen/dots only (IDN rejected rather than punycoded —
    # honest limitation, noted in the response)
    import re
    if not re.match(r"^[a-z0-9.-]+$", host):
        return False
    if ".." in host or host.startswith(".") or host.endswith("."):
        return False
    return True


# ---------------------------------------------------------------------------
# Key-exchange layer probe (transport). Offers ONLY the quantum-safe hybrid
# group X25519MLKEM768 in a fresh TLS 1.3 handshake: if the server accepts,
# it performs PQ key exchange today. Uses the openssl CLI when present
# (OpenSSL >= 3.5 knows the group); returns None when the CLI or group is
# unavailable — the caller then says "not probed" honestly.
# ---------------------------------------------------------------------------
PQ_KEX_GROUP = "X25519MLKEM768"

def _probe_pq_kex(host, port=443):
    """True = PQ hybrid negotiated; False = classical only; None = not probed."""
    import shutil
    import subprocess
    exe = shutil.which("openssl")
    if not exe:
        return None
    try:
        p = subprocess.run(
            [exe, "s_client", "-connect", "%s:%d" % (host, port),
             "-groups", PQ_KEX_GROUP, "-tls1_3", "-brief"],
            input=b"", capture_output=True, timeout=SCAN_TIMEOUT + 4)
    except (subprocess.TimeoutExpired, OSError):
        return None
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        text = out.decode("utf-8", "replace")
    except Exception:
        return None
    if PQ_KEX_GROUP in text:
        return True
    # handshake refused → no PQ group on the server side
    if ("SSL routines" in text or "no protocols" in text.lower()
            or "handshake failure" in text.lower() or p.returncode != 0):
        return False
    return None


class handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        from urllib.parse import urlparse, parse_qs
        q = parse_qs(urlparse(self.path).query)
        host = (q.get("host") or [""])[0].strip()
        if not host:
            return self._send(400, dict(error="host parameter required"))
        if not _valid_host(host):
            return self._send(400, dict(
                error="invalid host", detail="Use a plain public hostname, e.g. example.com"))
        try:
            result = scan_host(host)
            return self._send(200, result)
        except (socket.timeout, TimeoutError):
            return self._send(504, dict(error="timeout",
                                         detail="No TLS answer within %ds" % SCAN_TIMEOUT))
        except ConnectionRefusedError:
            return self._send(502, dict(error="refused",
                                         detail="Connection refused on port 443"))
        except ssl.SSLCertVerificationError as e:
            # certificate cannot be verified — still return published data? No:
            # an unverifiable chain is a finding, but we do NOT serve results
            # from an untrusted handshake; report it as a finding instead.
            return self._send(200, dict(
                host=host, tls_error="certificate verification failed",
                detail=str(e)[:200],
                findings=[dict(
                    surface="TLS handshake", value="unverifiable certificate chain",
                    family="tls", quantum_vulnerable=None, nist=None,
                    nist_label="The presented chain could not be verified — treat as a "
                               "configuration finding; a full assessment reviews the chain.")],
                summary=dict(quantum_vulnerable=0, already_pqc=0, total=1),
                kb_version=KB_VERSION,
                scanned_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                defensive_note="One handshake attempted; verification failed before any classification."))
        except (socket.gaierror, UnicodeError):
            return self._send(400, dict(error="dns", detail="Hostname not resolvable"))
        except OSError as e:
            return self._send(502, dict(error="network", detail=str(e)[:200]))

    def do_POST(self):
        return self.do_GET()

    def log_message(self, fmt, *args):
        pass  # keep Vercel logs quiet and free
