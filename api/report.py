# -*- coding: utf-8 -*-
"""api/report.py — Harch Security scan-result report intake (Chantiers 39/41/43/44/121).

Rungs live here:
- Email-me-this-report (39/41): the visitor asks for the report by email;
  the request is validated against the scan token and stored as a lead
  (Blob when BLOB_STORE_ID exists, logged otherwise).
- Self-serve PDF report (43): GET/POST format=pdf renders a downloadable
  A4 PDF directly from the HMAC-signed token payload — no email, no lead
  stored, nothing retained. The PDF shows only what the signed token
  carries (host, verdict counts, compact findings), so an edited report
  cannot carry this function's signature chain.
- Outbound report email (44): when REPORT_EMAIL_API_KEY is set, the
  "email me this report" step ALSO delivers the rendered PDF to the
  visitor through a Resend-compatible HTTPS endpoint (pure stdlib).
  Storage happens FIRST — a send failure never loses the lead — and the
  response tells the visitor exactly whether the email went out.
- Public citable report page (121): format=html renders a self-contained
  HTML report from the signed token — a URL the visitor can put in an
  audit, a ticket or a message. The page is stateless (the token is the
  whole state), carries no PII, is marked noindex (it expires after 6 h —
  a search engine would cache a verdict that dies), and states its own
  expiry. A one-token-per-page rule keeps the citation one-host-one-URL.
- Cryptographic Bill of Materials (121): format=cbom renders a CycloneDX
  1.6 cryptographic-asset BOM from the signed findings — the machine-
  readable artifact a security team can feed to tooling. Verified
  against the CycloneDX 1.6 JSON schema by the test suite; emitted with
  stdlib json only (no runtime dependency added to the function).

Token design (stateless, no DB, no PII in the token itself):
  token = base64url(payload) + "." + hex(hmac_sha256(secret, payload))
  payload = {"h": host, "q": qv_count, "p": pq_kex_bool, "t": unix_time}
The secret is SCAN_TOKEN_SECRET (env var). If unset, the function refuses
to issue/validate tokens (a startup-time value the founder sets once).
Never invents: if the token is bad, the caller is told so, plainly.

Privacy: the token carries the hostname, verdict counts and compact
findings only — no name, no email. The email given for the report is
submitted here and stored with the request, exactly like the contact
form, under the same policy. The PDF path stores nothing at all.
"""
from http.server import BaseHTTPRequestHandler
import base64
import hashlib
import hmac
import json
import os
import time
import uuid

MAX_BODY = 12 * 1024        # Chantier 43: tokens now carry compact findings (estate ≈ 5 KB)
MAX_TOKENS = 5            # estate scan: up to 5 hosts per report request
TOKEN_TTL = 6 * 3600          # a scan result is valuable for 6 hours

# Chantier 44 — outbound report email (optional, env-activated).
# REPORT_EMAIL_API_KEY set → the rendered PDF is ALSO emailed to the visitor
# through a Resend-compatible REST endpoint (pure stdlib HTTPS, one request,
# PDF attached as base64). Unset (the default) → current behaviour: request
# stored, a human replies. The response says which one happened — a send is
# never claimed unless the provider accepted it. A send failure never loses
# the lead: storage happens first, sending is attempted after.
# REPORT_EMAIL_API_URL (default https://api.resend.com/emails) is read at
# call time so tests can point the transport at a local mock;
# REPORT_EMAIL_FROM lets the founder switch the verified sender (with
# Resend's free tier the day-one address is onboarding@resend.dev until a
# domain is verified there).
REPORT_EMAIL_FROM = os.environ.get("REPORT_EMAIL_FROM", "Harch Security <onboarding@resend.dev>")

def _derive_secret():
    """SCAN_TOKEN_SECRET if set; else derive from Vercel runtime env vars
    (auto-injected into every function — no dashboard setup needed). The
    derivation is stable within a project, so tokens survive redeploys."""
    explicit = os.environ.get("SCAN_TOKEN_SECRET", "")
    if explicit:
        return explicit.encode("utf-8")
    basis = (os.environ.get("VERCEL_PROJECT_ID", "") + ":" +
             os.environ.get("VERCEL_ENV", "") + ":harch-scan-tokens-v1")
    if os.environ.get("VERCEL_PROJECT_ID"):
        return hashlib.sha256(basis.encode("utf-8")).hexdigest().encode("ascii")
    return None

SECRET = _derive_secret()


# ---------------------------------------------------------------------------
# token helpers (pure)
# ---------------------------------------------------------------------------
def _b64e(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def _b64d(s):
    pad = "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s + pad)


def make_token(host, qv, pq_kex, findings=None, kb=None):
    p = {"h": host, "q": qv, "p": pq_kex, "t": int(time.time())}
    if findings:
        p["f"] = findings          # compact findings (Chantier 43)
    if kb:
        p["v"] = kb                # knowledge-base version (Chantier 43)
    payload = json.dumps(p, separators=(",", ":")).encode("utf-8")
    sig = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    return _b64e(payload) + "." + sig


def check_token(token):
    """Returns the payload dict or None (bad/absent/expired)."""
    if not SECRET or not token or not isinstance(token, str):
        return None
    parts = token.split(".")
    if len(parts) != 2:
        return None
    body, sig = parts
    try:
        payload = _b64d(body)
    except Exception:
        return None
    good = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(good, sig):
        return None
    try:
        d = json.loads(payload.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return None
    if not isinstance(d, dict) or not isinstance(d.get("t"), int):
        return None
    if abs(time.time() - d["t"]) > TOKEN_TTL:
        return None
    if not isinstance(d.get("h"), str) or len(d["h"]) > 253:
        return None
    # Chantier 43 : optional compact findings ("f") + kb version ("v").
    # Structure-validated and size-capped; anything odd drops the token.
    f = d.get("f")
    if f is not None:
        if not isinstance(f, list) or not f or len(f) > 8:
            return None
        clean = []
        for item in f:
            if not isinstance(item, list) or len(item) != 3:
                return None
            s, v, c = item
            if not isinstance(s, str) or not isinstance(v, str) or not isinstance(c, str):
                return None
            if len(s) > 40 or len(v) > 96 or c not in ("qv", "pqc", "ok", "info", "unk"):
                return None
            clean.append([s, v, c])
        d["f"] = clean
    kbv = d.get("v")
    if kbv is not None and (not isinstance(kbv, str) or not kbv or len(kbv) > 24):
        d.pop("v", None)
    return d


def _dedupe(seq):
    seen = set()
    out = []
    for t in seq:
        if t and t not in seen:
            seen.add(t)
            out.append(t)
    return out


# ---------------------------------------------------------------------------
# Chantier 43 : PDF generator (self-serve report) — pure stdlib, A4 portrait,
# base-14 fonts (Helvetica / Helvetica-Bold, WinAnsiEncoding). The report
# renders ONLY what the HMAC-signed token carries; nothing client-supplied
# can enter the PDF, so a forged or edited report cannot carry this
# function's signature chain.
# ---------------------------------------------------------------------------
PAGE_W, PAGE_H = 595.28, 841.89
_MX = 48.0
_MW = PAGE_W - 2 * _MX
_INK = (0.078, 0.075, 0.067)
_MUTE = (0.42, 0.41, 0.38)
_FAINT = (0.62, 0.60, 0.56)
_CREAM = (0.953, 0.945, 0.925)
_BAND = (0.965, 0.960, 0.945)
_QV = (0.760, 0.254, 0.047)     # #c2410c — verdict rouge/orange du site
_OK = (0.082, 0.502, 0.239)     # #15803d — verdict vert du site
_AMB = (0.65, 0.42, 0.09)
_OLIVE = (0.443, 0.525, 0.365)  # #71865d — accent olive v22
_LINE = (0.86, 0.85, 0.82)

_SURFACE = {
    "sig": ("Certificate signature algorithm", "Algorithme de signature du certificat"),
    "spki": ("Certificate public key", "Clé publique du certificat"),
    "cipher": ("Negotiated cipher suite", "Suite cryptographique négociée"),
    "tlsver": ("TLS protocol version", "Version du protocole TLS"),
    "kex": ("Key-exchange group (transport)", "Groupe d'échange de clés (transport)"),
    "expiry": ("Certificate expiry", "Expiration du certificat"),
}

PDF_COPY = {
 "en": dict(
    brand="HARCH SECURITY",
    doc_t="Post-Quantum Exposure Scan",
    doc_s="Free scan — published properties only",
    site="harchsecurity.tech",
    host="Host", host_sec="Host", scanned="Scanned", generated="Generated", kb="Knowledge base",
    vq_k="VERDICT",
    vq_t="Quantum-vulnerable public-key cryptography in use",
    vq_d=("The certificate on this endpoint carries public-key mechanisms that NIST IR 8547 "
          "deprecates after 2030 and disallows after 2035. Harvest-now-decrypt-later applies "
          "to every recorded handshake from today."),
    vc_t="No quantum-vulnerable finding on this surface",
    vc_d=("For the endpoint scanned, no quantum-vulnerable finding was identified on either layer "
          "(certificate or key exchange). One surface is not an estate: code, SSH keys, internal "
          "services and the CA chain can still carry RSA/ECC."),
    find_t="Findings", c1="Surface", c2="What was found", c3="NIST IR 8547 verdict",
    lab=dict(qv="Quantum-vulnerable", pqc="Post-quantum standard", ok="No migration pressure",
             info="Informational", unk="Not in the public KB"),
    ctx_h="Reading the schedule",
    ctx_p=("NIST IR 8547 (final, October 2026) deprecates every quantum-vulnerable public-key "
           "algorithm after 2030 and disallows it after 2035 — at any key size. A hybrid ML-KEM "
           "key exchange protects connections recorded today; migrating certificates, stored keys "
           "and dependencies is the multi-year part of the program."),
    hon_h="What this scan is — and is not",
    hon_p=("One TLS handshake per layer against the hostname entered, reading published properties "
           "only — the same handshake a browser performs. No probing, no stress, no attempt to "
           "break or weaken any mechanism. Results are computed in memory and not retained."),
    nxt_h="The estate is the risk",
    nxt_p=("A full Post-Quantum Exposure Assessment inventories every authorized scope — "
           "certificates, algorithm usage, dependencies — ranked against the same schedule. "
           "Fixed fees, published."),
    tiers="Baseline €1,900 · Estate €4,900 · Regulated €12,500 (ex. VAT)",
    offer="harchsecurity.tech/pqc-assessment", mail="amine@harchcorp.com",
    estate_t="Estate summary", e1="Host", e2="QV mechanisms", e3="PQ key exchange", e4="Verdict",
    yes="yes", no="no", exposed="Exposed", clean="Clean",
    est_line="%d host(s) scanned — %d carry a quantum-vulnerable finding, %d negotiate quantum-safe key exchange",
    old_note="This scan link predates the detailed findings format — run a fresh scan for the full findings table.",
 ),
 "fr": dict(
    brand="HARCH SECURITY",
    doc_t="Scan d'exposition post-quantique",
    doc_s="Scan gratuit — propriétés publiées uniquement",
    site="harchsecurity.tech",
    host="Hôte", host_sec="Hôte", scanned="Scanné", generated="Généré", kb="Base de connaissances",
    vq_k="VERDICT",
    vq_t="Cryptographie à clé publique vulnérable au quantique en usage",
    vq_d=("Le certificat de ce point de terminaison porte des mécanismes à clé publique que le "
          "NIST IR 8547 déprécie après 2030 et interdit après 2035. « Moissonner maintenant, "
          "déchiffrer plus tard » s'applique à toute poignée de main enregistrée dès aujourd'hui."),
    vc_t="Aucun constat vulnérable au quantique sur cette surface",
    vc_d=("Pour le point de terminaison scanné, aucun constat vulnérable au quantique n'a été "
          "identifié sur l'une ou l'autre couche. Une surface n'est pas un parc : code, clés SSH, "
          "services internes et chaîne d'autorité peuvent encore porter RSA/ECC."),
    find_t="Constats", c1="Surface", c2="Ce qui a été trouvé", c3="Verdict NIST IR 8547",
    lab=dict(qv="Vulnérable au quantique", pqc="Standard post-quantique", ok="Aucune pression de migration",
             info="Information", unk="Hors base publique"),
    ctx_h="Lire le calendrier",
    ctx_p=("Le NIST IR 8547 (final, octobre 2026) déprécie tout algorithme à clé publique vulnérable "
           "au quantique après 2030 et l'interdit après 2035 — quelle que soit la taille de clé. Un "
           "échange de clés hybride ML-KEM protège les connexions enregistrées dès aujourd'hui ; la "
           "migration des certificats, clés stockées et dépendances est la partie pluriannuelle du programme."),
    hon_h="Ce que ce scan est — et n'est pas",
    hon_p=("Une poignée de main TLS par couche vers le nom d'hôte saisi, lecture des propriétés "
           "publiées uniquement — la même poignée de main qu'un navigateur. Aucun sondage, aucun "
           "éprouvement, aucune tentative de casser ou d'affaiblir un mécanisme. Les résultats sont "
           "calculés en mémoire et non conservés."),
    nxt_h="Le parc, c'est le risque",
    nxt_p=("Une Évaluation d'exposition post-quantique complète inventorie chaque périmètre autorisé — "
           "certificats, usages d'algorithmes, dépendances — classés au regard du même calendrier. "
           "Tarifs fixes, publiés."),
    tiers="Baseline 1 900 € · Estate 4 900 € · Regulated 12 500 € HT",
    offer="harchsecurity.tech/pqc-assessment", mail="amine@harchcorp.com",
    estate_t="Synthèse du parc", e1="Hôte", e2="Mécanismes QV", e3="Échange PQ", e4="Verdict",
    yes="oui", no="non", exposed="Exposé", clean="Propre",
    est_line="%d hôte(s) scanné(s) — %d portent un constat vulnérable au quantique, %d négocient un échange quantique-sûr",
    old_note="Ce lien de scan précède le format de rapport détaillé — relancez le scan pour obtenir le tableau des constats complet.",
 ),
}

_MONTHS = {
    "en": ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"),
    "fr": ("janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."),
}

def _fmt_ts(ts, loc):
    t = time.gmtime(ts if isinstance(ts, (int, float)) and ts > 0 else time.time())
    return "%d %s %d, %02d:%02d UTC" % (t[2], _MONTHS[loc][t[1] - 1], t[0], t[3], t[4])

# Helvetica / Helvetica-Bold AFM widths for ASCII 32..126 (per 1000 units);
# non-ASCII falls back to 556. Used for precise wrapping — no dependencies.
_W_REG = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278,
          556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556,
          1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778,
          667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556, 333,
          556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556,
          333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]
_W_BOLD = [278, 333, 474, 556, 556, 889, 722, 238, 333, 333, 389, 584, 278, 333, 278, 278,
           556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 333, 333, 584, 584, 584, 611,
           975, 722, 722, 722, 722, 667, 611, 778, 722, 278, 556, 722, 611, 833, 722, 778,
           667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 333, 278, 333, 584, 556, 333,
           556, 611, 556, 611, 556, 333, 611, 611, 278, 278, 556, 278, 889, 611, 611, 611, 611,
           389, 556, 333, 611, 556, 778, 556, 556, 500, 389, 280, 389, 584]

def _tw(text, size, bold=False):
    tbl = _W_BOLD if bold else _W_REG
    total = 0
    for ch in text:
        o = ord(ch)
        total += tbl[o - 32] if 32 <= o < 127 else 556
    return size * total / 1000.0

def _wrap(text, size, max_w, bold=False):
    text = (text or "").replace("\r", " ").replace("\n", " ").replace("\t", " ").strip()
    if not text:
        return [""]
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        cand = (cur + " " + w) if cur else w
        if _tw(cand, size, bold) <= max_w:
            cur = cand
            continue
        if cur:
            lines.append(cur)
            cur = ""
        while _tw(w, size, bold) > max_w and len(w) > 1:
            lo, hi = 1, len(w)
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if _tw(w[:mid], size, bold) <= max_w:
                    lo = mid
                else:
                    hi = mid - 1
            lines.append(w[:lo])
            w = w[lo:]
        cur = w
    if cur:
        lines.append(cur)
    return lines

def _pdf_esc(s):
    if not isinstance(s, str):
        s = "" if s is None else str(s)
    s = (s.replace("\u2192", "-").replace("\u2190", "-").replace("\u00a0", " ")
          .replace("\u2011", "-").replace("\u200b", "").replace("\t", " "))
    s = s.encode("cp1252", "replace").decode("cp1252")
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class _PDFDoc(object):
    """Minimal single-pass PDF builder: list of op-strings per page."""

    def __init__(self, footer):
        self.footer = footer
        self.pages = []
        self.y = PAGE_H
        self._first = True
        self.new_page()

    def new_page(self):
        self.cur = []
        self.pages.append(self.cur)
        if self._first:
            self._first = False
            self.y = PAGE_H - 130.0      # dark title band zone (drawn by caller)
        else:
            self.hline(_MX, PAGE_H - 24.0, _MW, _FAINT, 0.6)
            self.txt(_MX, PAGE_H - 34.0, 7.5, self.footer[:92], False, _MUTE)
            self.y = PAGE_H - 54.0

    def break_if(self, need):
        if self.y - need < 82.0:
            self.new_page()

    def txt(self, x, y, size, text, bold=False, color=_INK):
        f = "F2" if bold else "F1"
        self.cur.append("%.3f %.3f %.3f rg BT /%s %.2f Tf 1 0 0 1 %.2f %.2f Tm (%s) Tj ET"
                        % (color[0], color[1], color[2], f, size, x, y, _pdf_esc(text)))

    def rect(self, x, y, w, h, color):
        self.cur.append("%.3f %.3f %.3f rg %.2f %.2f %.2f %.2f re f"
                        % (color[0], color[1], color[2], x, y, w, h))

    def hline(self, x, y, w, color=_LINE, width=0.7):
        self.cur.append("%.2f w %.3f %.3f %.3f RG %.2f %.2f m %.2f %.2f l S"
                        % (width, color[0], color[1], color[2], x, y, x + w, y))

    def para(self, x, y, size, text, max_w, bold=False, color=_INK, lh=1.44):
        for ln in _wrap(text, size, max_w, bold):
            y -= size
            self.txt(x, y, size, ln, bold, color)
            y -= size * (lh - 1.0)
        return y

    def title_band(self, L):
        self.rect(0.0, PAGE_H - 96.0, PAGE_W, 96.0, _INK)
        self.txt(_MX, PAGE_H - 38.0, 19.0, L["doc_t"], True, _CREAM)
        self.txt(_MX, PAGE_H - 56.0, 8.5, L["brand"] + "  —  " + L["doc_s"], False, (0.80, 0.78, 0.74))
        sw = _tw(L["site"], 8.5)
        self.txt(PAGE_W - _MX - sw, PAGE_H - 56.0, 8.5, L["site"], False, (0.80, 0.78, 0.74))

    def build(self):
        total = len(self.pages)
        for i, ops in enumerate(self.pages, 1):
            ops.append("0.6 w %.3f %.3f %.3f RG %.1f 46 m %.1f 46 l S"
                       % (_FAINT + (_MX, PAGE_W - _MX)))
            ops.append("%.3f %.3f %.3f rg BT /F1 7.2 Tf 1 0 0 1 %.1f 35 Tm (%s) Tj ET"
                       % (_FAINT + (_MX, _pdf_esc(self.footer[:100]))))
            pn = "%d / %d" % (i, total)
            ops.append("%.3f %.3f %.3f rg BT /F1 7.2 Tf 1 0 0 1 %.2f 35 Tm (%s) Tj ET"
                       % (_FAINT + (PAGE_W - _MX - _tw(pn, 7.2), _pdf_esc(pn))))
        return _assemble(self.pages)


def _assemble(pages_ops):
    objs = []

    def add(body):
        objs.append(body if isinstance(body, bytes) else str(body).encode("cp1252", "replace"))
        return len(objs)

    add(b"")  # 1 — catalog (placeholder)
    add(b"")  # 2 — pages tree (placeholder)
    f1 = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    f2 = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    page_ids = []
    for ops in pages_ops:
        sb = "\n".join(ops).encode("cp1252", "replace")
        cnum = add(b"<< /Length %d >>\nstream\n" % len(sb) + sb + b"\nendstream")
        page_ids.append(add("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.2f %.2f] "
                            "/Resources << /Font << /F1 %d 0 R /F2 %d 0 R >> >> "
                            "/Contents %d 0 R >>" % (PAGE_W, PAGE_H, f1, f2, cnum)))
    kids = " ".join("%d 0 R" % n for n in page_ids)
    objs[1] = ("<< /Type /Pages /Kids [%s] /Count %d >>" % (kids, len(page_ids))).encode()
    objs[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for i, body in enumerate(objs, 1):
        offsets.append(len(out))
        out.extend(("%d 0 obj\n" % i).encode())
        out.extend(body)
        out.extend(b"\nendobj\n")
    xref_pos = len(out)
    n = len(objs)
    out.extend(("xref\n0 %d\n" % (n + 1)).encode())
    out.extend(b"0000000000 65535 f \n")
    for off in offsets:
        out.extend(("%010d 00000 n \n" % off).encode())
    out.extend(("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n"
                % (n + 1, xref_pos)).encode())
    return bytes(out)


def _findings_table(doc, L, loc, f):
    C1, C2 = 150.0, 196.0
    x1 = _MX
    x2 = x1 + C1 + 12.0
    x3 = x2 + C2 + 12.0
    if not f:
        # honest note: the signed token predates the detailed findings format
        doc.y = doc.para(_MX, doc.y, 9.0, L["old_note"], _MW, color=_MUTE)
        doc.y -= 12.0
        return
    doc.txt(_MX, doc.y - 11.0, 11.0, L["find_t"], True, _INK)
    doc.y -= 16.0

    def header_row():
        hh = 20.0
        doc.rect(_MX, doc.y - hh, _MW, hh, (0.945, 0.94, 0.925))
        doc.txt(x1, doc.y - 13.0, 7.4, L["c1"].upper(), True, _MUTE)
        doc.txt(x2, doc.y - 13.0, 7.4, L["c2"].upper(), True, _MUTE)
        doc.txt(x3, doc.y - 13.0, 7.4, L["c3"].upper(), True, _MUTE)
        doc.y -= hh

    header_row()
    vcol = {"qv": _QV, "pqc": _OK, "ok": _OK, "info": _MUTE, "unk": _AMB}
    for surf, val, code in f:
        s_lab = _SURFACE.get(surf)
        s_txt = (s_lab[1] if loc == "fr" else s_lab[0]) if s_lab else surf
        s_lines = _wrap(s_txt, 8.4, C1)
        v_lines = _wrap(val, 8.4, C2)
        row_h = max(15.0, max(len(s_lines), len(v_lines)) * 11.0 + 9.0)
        if doc.y - row_h < 82.0:
            doc.new_page()
            header_row()
        y0 = doc.y - 11.0
        for i, ln in enumerate(s_lines):
            doc.txt(x1, y0 - i * 11.0, 8.4, ln, False, _INK)
        for i, ln in enumerate(v_lines):
            doc.txt(x2, y0 - i * 11.0, 8.4, ln, False, _INK)
        doc.txt(x3, y0, 8.4, L["lab"][code], True, vcol.get(code, _MUTE))
        doc.y -= row_h
        doc.hline(_MX, doc.y + 1.0, _MW)
    doc.y -= 10.0


def _host_section(doc, L, loc, r, sec_no):
    host = r.get("h") or "?"
    qv = r.get("q") or 0
    f = r.get("f") or []
    kb = r.get("v") or ""
    if sec_no:
        doc.break_if(140.0)
        head = "%s %d — %s" % (L["host_sec"], sec_no, host)
    else:
        head = "%s: %s" % (L["host"], host)
    doc.txt(_MX, doc.y - 12.0, 12.5, head, True, _INK)
    doc.y -= 22.0
    meta = "%s: %s" % (L["scanned"], _fmt_ts(r.get("t"), loc))
    if kb:
        meta += "   ·   %s: %s" % (L["kb"], kb)
    meta += "   ·   %s: %s" % (L["generated"], _fmt_ts(time.time(), loc))
    doc.txt(_MX, doc.y - 8.0, 8.0, meta, False, _MUTE)
    doc.y -= 24.0
    # ---- verdict box
    exposed = qv > 0
    vt, vd = (L["vq_t"], L["vq_d"]) if exposed else (L["vc_t"], L["vc_d"])
    accent = _QV if exposed else _OK
    tl = _wrap(vt, 12.5, _MW - 36.0, True)
    dl = _wrap(vd, 9.0, _MW - 36.0)
    box_h = 26.0 + len(tl) * 15.5 + 4.0 + len(dl) * 12.6 + 16.0
    doc.break_if(box_h + 36.0)
    top = doc.y
    doc.rect(_MX, top - box_h, _MW, box_h, _BAND)
    doc.rect(_MX, top - box_h, 3.0, box_h, accent)
    y = top - 24.0
    doc.txt(_MX + 18.0, y, 7.5, L["vq_k"], True, accent)
    y -= 15.0
    for ln in tl:
        doc.txt(_MX + 18.0, y, 12.5, ln, True, _INK)
        y -= 15.5
    y -= 5.0
    for ln in dl:
        doc.txt(_MX + 18.0, y, 9.0, ln, False, _MUTE)
        y -= 12.6
    doc.y = top - box_h - 18.0
    # ---- findings
    _findings_table(doc, L, loc, f)


def _estate_summary(doc, L, records):
    doc.txt(_MX, doc.y - 12.0, 12.0, L["estate_t"], True, _INK)
    doc.y -= 24.0
    qv_hosts = sum(1 for r in records if (r.get("q") or 0) > 0)
    pq_hosts = sum(1 for r in records if r.get("p"))
    doc.txt(_MX, doc.y - 9.0, 9.5, L["est_line"] % (len(records), qv_hosts, pq_hosts), False, _MUTE)
    doc.y -= 24.0
    WH = 214.0
    WQ = 96.0
    WP = 96.0
    x1 = _MX
    x2 = x1 + WH + 10.0
    x3 = x2 + WQ + 10.0
    x4 = x3 + WP + 10.0
    hh = 20.0
    doc.rect(_MX, doc.y - hh, _MW, hh, (0.945, 0.94, 0.925))
    doc.txt(x1, doc.y - 13.0, 7.4, L["e1"].upper(), True, _MUTE)
    doc.txt(x2, doc.y - 13.0, 7.4, L["e2"].upper(), True, _MUTE)
    doc.txt(x3, doc.y - 13.0, 7.4, L["e3"].upper(), True, _MUTE)
    doc.txt(x4, doc.y - 13.0, 7.4, L["e4"].upper(), True, _MUTE)
    doc.y -= hh
    for r in records:
        exposed = (r.get("q") or 0) > 0
        h_lines = _wrap(r.get("h") or "?", 8.4, WH, True)
        row_h = max(16.0, len(h_lines) * 11.0 + 8.0)
        if doc.y - row_h < 82.0:
            doc.new_page()
        y0 = doc.y - 11.0
        for i, ln in enumerate(h_lines):
            doc.txt(x1, y0 - i * 11.0, 8.4, ln, True, _INK)
        doc.txt(x2, y0, 8.4, str(r.get("q") or 0), False, _INK)
        doc.txt(x3, y0, 8.4, L["yes"] if r.get("p") else L["no"], False, _INK)
        doc.txt(x4, y0, 8.4, L["exposed"] if exposed else L["clean"], True, _QV if exposed else _OK)
        doc.y -= row_h
        doc.hline(_MX, doc.y + 1.0, _MW)
    doc.y -= 16.0


def _tail(doc, L):
    doc.break_if(140.0)
    doc.y -= 4.0
    doc.y = doc.para(_MX, doc.y, 10.5, L["ctx_h"], _MW, bold=True)
    doc.y = doc.para(_MX, doc.y + 1.0, 9.0, L["ctx_p"], _MW, color=_MUTE)
    doc.y -= 3.0
    doc.y = doc.para(_MX, doc.y, 9.0, L["hon_h"], _MW, bold=True, color=_MUTE)
    doc.y = doc.para(_MX, doc.y + 1.0, 8.4, L["hon_p"], _MW, color=_MUTE)
    doc.y -= 8.0
    nl = _wrap(L["nxt_p"], 9.0, _MW - 36.0)
    band_h = 30.0 + 16.0 + len(nl) * 12.4 + 8.0 + 18.0 + 14.0
    doc.break_if(band_h + 30.0)
    top = doc.y
    doc.rect(_MX, top - band_h, _MW, band_h, (0.945, 0.95, 0.92))
    doc.rect(_MX, top - band_h, 3.0, band_h, _OLIVE)
    yy = top - 24.0
    doc.txt(_MX + 18.0, yy, 11.5, L["nxt_h"], True, _INK)
    yy -= 18.0
    for ln in nl:
        doc.txt(_MX + 18.0, yy, 9.0, ln, False, _MUTE)
        yy -= 12.4
    yy -= 8.0
    doc.txt(_MX + 18.0, yy, 9.5, L["tiers"], True, _INK)
    yy -= 14.0
    doc.txt(_MX + 18.0, yy, 8.4, L["offer"] + "   ·   " + L["mail"], False, _MUTE)
    doc.y = top - band_h - 8.0


def render_scan_pdf(records, locale):
    """records: 1..MAX_TOKENS validated token payloads. Returns PDF bytes (A4)."""
    loc = "fr" if str(locale or "").strip().lower().startswith("fr") else "en"
    L = PDF_COPY[loc]
    doc = _PDFDoc("Harch Security — %s · %s/pqc-scan" % (L["doc_t"], L["site"]))
    doc.title_band(L)
    if len(records) == 1:
        _host_section(doc, L, loc, records[0], sec_no=None)
        _tail(doc, L)
    else:
        _estate_summary(doc, L, records)
        for i, r in enumerate(records, 1):
            _host_section(doc, L, loc, r, sec_no=i)
        _tail(doc, L)
    return doc.build()


# ---------------------------------------------------------------------------
# shared lead-storage path (identical cascade to api/lead.py)
# ---------------------------------------------------------------------------
def _pdf_filename(records):
    """Chantier 43/44: deterministic report filename from validated tokens."""
    if len(records) == 1:
        host = records[0].get("h") or "scan"
        safe = "".join(ch for ch in host.lower() if ch.isalnum() or ch in ".-") or "scan"
        date = time.strftime("%Y%m%d", time.gmtime(records[0].get("t") or time.time()))
        return "harch-pqc-scan-%s-%s.pdf" % (safe, date)
    return "harch-pqc-estate-%s.pdf" % time.strftime("%Y%m%d", time.gmtime())


def send_report_email(email, records, locale):
    """Chantier 44: email the rendered PDF to the visitor (defensive, honest).

    Returns (sent_bool, detail). Requires REPORT_EMAIL_API_KEY; the transport
    is a single HTTPS POST (Resend-compatible JSON + base64 attachment) to
    REPORT_EMAIL_API_URL. Any failure returns (False, reason) — the caller
    keeps the stored lead and tells the visitor the truth.
    """
    key = os.environ.get("REPORT_EMAIL_API_KEY", "")
    if not key:
        return False, "not_configured"
    loc = "fr" if str(locale or "").strip().lower().startswith("fr") else "en"
    try:
        pdf = render_scan_pdf(records, loc)
    except Exception as e:  # noqa: BLE001
        return False, "pdf_error:%s" % str(e)[:80]
    fname = _pdf_filename(records)
    qv_hosts = sum(1 for r in records if (r.get("q") or 0) > 0)
    if loc == "fr":
        subject = "Rapport d'exposition post-quantique — %s" % (
            records[0].get("h") if len(records) == 1 else "%d hôtes" % len(records))
        body = ("Bonjour,\n\nVotre rapport d'exposition post-quantique est en pièce "
                "jointe (%d hôte(s) porteur(s) de mécanismes vulnérables au quantique "
                "sur %d analysé(s)). Il est issu de votre scan signé — aucun compte "
                "n'est nécessaire, rien d'autre n'est conservé.\n\nCalendrier de "
                "référence : NIST IR 8547 — dépréciation après 2030, interdiction "
                "après 2035.\n\nHarch Security\nharchsecurity.tech/pqc-scan\n"
                % (qv_hosts, len(records)))
    else:
        subject = "Post-quantum exposure report — %s" % (
            records[0].get("h") if len(records) == 1 else "%d hosts" % len(records))
        body = ("Hello,\n\nYour post-quantum exposure report is attached (%d of %d "
                "scanned host(s) carry quantum-vulnerable mechanisms). It is rendered "
                "from your signed scan — no account needed, nothing else retained.\n\n"
                "Reference schedule: NIST IR 8547 — deprecated after 2030, disallowed "
                "after 2035.\n\nHarch Security\nharchsecurity.tech/pqc-scan\n"
                % (qv_hosts, len(records)))
    payload = {
        "from": REPORT_EMAIL_FROM,
        "to": [email],
        "subject": subject,
        "text": body,
        "attachments": [{"filename": fname,
                         "content": base64.b64encode(pdf).decode("ascii")}],
    }
    import urllib.request
    url = os.environ.get("REPORT_EMAIL_API_URL", "https://api.resend.com/emails")
    req = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": "Bearer " + key,
                 "Content-Type": "application/json; charset=utf-8"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return 200 <= r.status < 300, "http_%d" % r.status
    except urllib.error.HTTPError as e:
        return False, "http_%d" % e.code
    except Exception as e:  # noqa: BLE001 — transport failure must not lose the lead
        return False, "transport:%s" % str(e)[:80]


# ---------------------------------------------------------------------------
# Chantier 114 — revenue last-mile: GitHub issue relay (env-gated, optional)
# ---------------------------------------------------------------------------
def _relay_github(record, source):
    """Optional GitHub-issue relay (Chantier 114) — identical contract to the
    copy vendored in api/lead.py so each function stays self-contained.

    When GITHUB_LEADS_TOKEN is set in the project environment, every stored
    lead ALSO opens one issue in GITHUB_LEADS_REPO (default
    HarchCorp/harch-security, private). GitHub emails the repo owner within
    seconds — the notification last-mile that was missing while leads lived
    only in function logs nobody reads. Disabled entirely (no network calls)
    until the founder sets the env var — see docs/leads-activation.md.
    Never raises, never blocks storage, never echoes the token.
    """
    import sys
    import urllib.request
    import urllib.error
    token = (os.environ.get("GITHUB_LEADS_TOKEN") or "").strip()
    if not token:
        return None
    repo = (os.environ.get("GITHUB_LEADS_REPO") or "HarchCorp/harch-security").strip("/")
    ref = record.get("ref", "?")
    topic = record.get("topic") or record.get("source") or "?"
    title = "Lead %s — %s — %s" % (ref, topic, record.get("company", "(scan report)"))
    rows = [("received_at", record.get("received_at", "")),
            ("locale", record.get("locale", "")),
            ("email", record.get("email", ""))]
    for extra in ("scanned_host", "scanned_hosts", "estate_summary",
                  "scan_verdict", "source", "name", "company", "sector",
                  "topic", "size", "when"):
        if extra in record:
            rows.append((extra, json.dumps(record[extra], ensure_ascii=False)
                         if isinstance(record[extra], (dict, list)) else record[extra]))
    lines = ["**Lead record %s** (source: %s)" % (ref, source), "",
             "| field | value |", "| --- | --- |"]
    for k, v in rows:
        lines.append("| %s | %s |" % (k, str(v).replace("|", "/")))
    if record.get("message"):
        lines.append("| message | %s |" % str(record["message"]).replace("|", "/"))
    lines += ["",
              "**Action**: reply to `%s` — quote the reference `%s` in any follow-up." % (record.get("email", ""), ref),
              "_Personal data: handled under the site privacy policy; delete this issue once the lead is handled._"]
    url = "https://api.github.com/repos/%s/issues" % repo
    req = urllib.request.Request(
        url,
        data=json.dumps({"title": title, "body": "\n".join(lines)},
                        ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": "token " + token,
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "harch-lead-relay",
                 "Content-Type": "application/json; charset=utf-8"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read().decode("utf-8") or "{}")
            return data.get("html_url") or ("issue #%s" % data.get("number", "?"))
    except urllib.error.HTTPError as e:
        try:
            e.read()  # drain the error body so the socket closes cleanly
        except Exception:
            pass
        sys.stderr.write("[report] github relay failed: http_%s\n"
                         % getattr(e, "code", "?"))
    except Exception as e:  # noqa: BLE001 — a relay failure never loses the lead
        sys.stderr.write("[report] github relay failed: %s\n" % type(e).__name__)
    return None


def _store(record):
    import sys
    # --- GitHub relay (Chantier 114): notification first; the log line below
    # remains the durable audit trail in every mode.
    issue = _relay_github(record, record.get("source") or "scan-report")
    store_id = os.environ.get("BLOB_STORE_ID")
    if store_id:
        try:
            from vercel.blob.sync import put_blob
            pathname = "leads/%s.json" % record["ref"].lower()
            put_blob(pathname, json.dumps(record, ensure_ascii=False).encode("utf-8"),
                     access="private", content_type="application/json",
                     add_random_suffix=True)
            if issue:
                record["relay"] = issue
                return "blob+github", pathname + " + issue"
            return "blob", pathname
        except Exception as e:  # noqa: BLE001
            sys.stderr.write("[report] blob attempt failed: %r\n" % (e,))
    import sys as _s
    try:
        _s.stderr.write("[LEAD] %s\n" % json.dumps(record, ensure_ascii=False))
    except Exception:
        pass
    if issue:
        record["relay"] = issue
        return "github+logged", "issue + function-log"
    return "logged", "function-log"


def submit_report_request(payload):
    """Validate the scan token(s) + email, store the request. Returns the response.

    Chantier 41: `payload["tokens"]` may carry up to 5 scan tokens (estate
    scan). The record then stores the per-host verdicts plus an estate
    summary — a lead pre-qualified across its estate, not one host.
    A single `token` keeps the previous single-host record shape.
    """
    if not isinstance(payload, dict):
        raise ValueError("bad_payload")
    # --- token(s): single (legacy) or batch (estate, max 5)
    batch = payload.get("tokens")
    results = []
    if isinstance(batch, list) and batch:
        if len(batch) > MAX_TOKENS:
            raise ValueError("tokens")
        for tok in batch:
            if not isinstance(tok, str):
                raise ValueError("token")
            d = check_token(tok)
            if d is None:
                raise ValueError("token")
            results.append(d)
        # dedupe by host (a visitor re-scanning the same host adds nothing)
        seen = set()
        dedup = []
        for d in results:
            if d["h"] not in seen:
                seen.add(d["h"])
                dedup.append(d)
        results = dedup
    else:
        token = payload.get("token") or ""
        data = check_token(token)
        if data is None:
            raise ValueError("token")
        results = [data]
    email = (payload.get("email") or "").strip()
    if not isinstance(email, str) or len(email) > 254 or "@" not in email \
            or "." not in email.split("@")[-1] or " " in email:
        raise ValueError("email")
    locale = payload.get("locale") or "en"
    if locale not in ("en", "fr"):
        locale = "en"
    # elapsed anti-spam (reuse the lead threshold; the panel is small)
    try:
        elapsed_ms = int(payload.get("elapsed_ms", 0))
    except (TypeError, ValueError):
        elapsed_ms = 0
    if elapsed_ms and elapsed_ms < 2500:
        raise ValueError("spam")
    ref = "HAR-" + uuid.uuid4().hex[:10].upper()
    received_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if len(results) > 1:
        # estate record: per-host verdicts + summary
        hosts = [dict(host=d["h"], quantum_vulnerable=d.get("q"), pq_kex=d.get("p"),
                      scanned_at=d.get("t")) for d in results]
        qv_hosts = sum(1 for h in hosts if h["quantum_vulnerable"])
        pq_hosts = sum(1 for h in hosts if h["pq_kex"])
        record = dict(
            ref=ref, received_at=received_at,
            source="pqc-scan-report-estate",
            locale=locale, email=email,
            scanned_hosts=hosts,
            estate_summary=dict(hosts=len(hosts), quantum_vulnerable_hosts=qv_hosts,
                                pq_kex_hosts=pq_hosts),
        )
    else:
        d = results[0]
        record = dict(
            ref=ref, received_at=received_at,
            source="pqc-scan-report",
            locale=locale, email=email,
            scanned_host=d["h"],
            scan_verdict=dict(quantum_vulnerable=d.get("q"), pq_kex=d.get("p"),
                              scanned_at=d.get("t")),
        )
    mode, detail = _store(record)
    # Chantier 44 : storage first (a lead is never lost to a send failure),
    # then attempt the outbound report email when configured. The response
    # tells the visitor exactly which one happened.
    sent, send_detail = send_report_email(email, results, locale)
    if len(results) > 1:
        if sent and locale == "en":
            note = ("Estate report request recorded — and the PDF report for all "
                    "%d scanned hosts has just been sent to the email you gave. "
                    "Your reference is below; quote it in any follow-up."
                    % len(results))
        elif sent:
            note = ("Demande de rapport de parc enregistrée — et le rapport PDF "
                    "des %d hôtes scannés vient d'être envoyé à l'e-mail indiqué. "
                    "Votre référence est ci-dessous ; citez-la dans tout suivi."
                    % len(results))
        elif send_detail == "not_configured" and locale == "en":
            note = ("Estate report request recorded. The verdicts for all scanned "
                    "hosts are attached; we will reply to the email you gave, with "
                    "the estate findings and what the NIST IR 8547 schedule means "
                    "for each host.")
        elif send_detail == "not_configured":
            note = ("Demande de rapport de parc enregistrée. Les verdicts de tous les "
                    "hôtes scannés sont joints ; nous répondrons à l'e-mail indiqué, avec "
                    "les constats et ce que le calendrier NIST IR 8547 signifie pour "
                    "chaque hôte.")
        elif locale == "en":
            note = ("Estate report request recorded. The automatic email could not "
                    "be delivered, so we will reply manually to the email you gave.")
        else:
            note = ("Demande de rapport de parc enregistrée. L'envoi automatique n'a "
                    "pas abouti ; nous répondrons manuellement à l'e-mail indiqué.")
    else:
        if sent and locale == "en":
            note = ("Report request recorded — and the PDF report has just been "
                    "sent to the email you gave. Your reference is below; quote it "
                    "in any follow-up.")
        elif sent:
            note = ("Demande de rapport enregistrée — et le rapport PDF vient "
                    "d'être envoyé à l'e-mail indiqué. Votre référence est "
                    "ci-dessous ; citez-la dans tout suivi.")
        elif send_detail == "not_configured" and locale == "en":
            note = ("Report request recorded. The scan verdict is attached; we will "
                    "reply to the email you gave, with the findings and what the "
                    "NIST IR 8547 schedule means for the scanned host.")
        elif send_detail == "not_configured":
            note = ("Demande de rapport enregistrée. Le verdict du scan est joint ; nous "
                    "répondrons à l'e-mail indiqué, avec les constats et ce que le calendrier "
                    "NIST IR 8547 signifie pour l'hôte scanné.")
        elif locale == "en":
            note = ("Report request recorded. The automatic email could not be "
                    "delivered, so we will reply manually to the email you gave.")
        else:
            note = ("Demande de rapport enregistrée. L'envoi automatique n'a pas "
                    "abouti ; nous répondrons manuellement à l'e-mail indiqué.")
    if sent:
        try:
            import sys
            sys.stderr.write("[REPORT-EMAIL] sent ref=%s to=%s file=%s\n"
                             % (ref, email, _pdf_filename(results)))
        except Exception:
            pass
    elif send_detail != "not_configured":
        # not_configured is the default state, not a failure — stay quiet;
        # a real transport failure is logged so the founder can trace it.
        try:
            import sys
            sys.stderr.write("[REPORT-EMAIL] failed ref=%s to=%s reason=%s\n"
                             % (ref, email, send_detail))
        except Exception:
            pass
    return dict(ok=True, ref=ref, storage_mode=mode, storage_detail=detail,
                received_at=received_at, email_sent=bool(sent),
                note=note)


# ---------------------------------------------------------------------------
# Chantier 121 — the public citable report page (format=html).
# Self-contained HTML (inline CSS, no script, no external asset) rendered
# ONLY from the validated token payload. One token = one page = one host:
# a citation in an audit points at one endpoint's measured verdict, dated.
# noindex by design: the token expires after 6 h — a search engine would
# index a verdict that dies; /tls/<host>/ profiles carry the durable
# equivalent. The page says its own expiry so a printed citation stays
# honest long after the URL stops answering.
# ---------------------------------------------------------------------------
_HTML_COPY = {
 "en": dict(
    brand="Harch Security",
    title="Post-quantum exposure report",
    vq_t="Quantum-vulnerable public-key cryptography in use",
    vq_d=("The certificate on this endpoint carries public-key mechanisms that NIST IR 8547 "
          "deprecates after 2030 and disallows after 2035. Harvest-now-decrypt-later applies "
          "to every recorded handshake from today."),
    vc_t="No quantum-vulnerable finding on this surface",
    vc_d=("For the endpoint scanned, no quantum-vulnerable finding was identified on either "
          "layer (certificate or key exchange). One surface is not an estate: code, SSH keys, "
          "internal services and the CA chain can still carry RSA/ECC."),
    scanned="Scanned", kb="Knowledge base", expires="This report link expires", at="at",
    findings="Findings", c1="Surface", c2="What was found", c3="NIST IR 8547 verdict",
    lab=dict(qv="Quantum-vulnerable", pqc="Post-quantum standard", ok="No migration pressure",
             info="Informational", unk="Not in the public KB"),
    defensive=("One TLS handshake per layer, published properties only — this scan classified "
               "what the endpoint already announces; it does not attempt to break, stress or "
               "weaken any cryptographic mechanism. Nothing was stored: this page was rendered "
               "from the signed scan result and carries no identifier of the person who ran it."),
    verdict="VERDICT", scan_h="Scan your own host — free, no signup",
    scan_b="Scan a host", scan_d=("This page is one dated snapshot. The scanner measures any "
                                  "public host live, in seconds, without an account."),
    method="Read the terms behind the verdicts",
 ),
 "fr": dict(
    brand="Harch Security",
    title="Rapport d'exposition post-quantique",
    vq_t="Cryptographie à clé publique vulnérable au quantique en usage",
    vq_d=("Le certificat de ce point de terminaison porte des mécanismes à clé publique que le "
          "NIST IR 8547 déprécie après 2030 et interdit après 2035. « Moissonner maintenant, "
          "déchiffrer plus tard » s'applique à toute poignée de main enregistrée dès aujourd'hui."),
    vc_t="Aucun constat vulnérable au quantique sur cette surface",
    vc_d=("Pour le point de terminaison scanné, aucun constat vulnérable au quantique n'a été "
          "identifié sur l'une ou l'autre couche. Une surface n'est pas un parc : code, clés SSH, "
          "services internes et chaîne d'autorité peuvent encore porter RSA/ECC."),
    scanned="Scanné", kb="Base de connaissances", expires="Ce lien de rapport expire", at="à",
    findings="Constats", c1="Surface", c2="Ce qui a été trouvé", c3="Verdict NIST IR 8547",
    lab=dict(qv="Vulnérable au quantique", pqc="Standard post-quantique",
            ok="Aucune pression de migration", info="Information", unk="Hors base publique"),
    defensive=("Une poignée de main TLS par couche, propriétés publiées uniquement — ce scan a "
               "classifié ce que le point de terminaison annonce déjà ; il ne tente de casser ni "
               "de stresser ni d'affaiblir aucun mécanisme cryptographique. Rien n'a été stocké : "
               "cette page a été rendue depuis le résultat de scan signé et ne porte aucun "
               "identifiant de la personne qui l'a exécuté."),
    verdict="VERDICT", scan_h="Scannez votre propre hôte — gratuit, sans inscription",
    scan_b="Scanner un hôte", scan_d=("Cette page est un instantané daté. Le scanner mesure tout "
                                      "hôte public en direct, en secondes, sans compte."),
    method="Lire les termes derrière les verdicts",
 ),
}


def _html_esc(s):
    if not isinstance(s, str):
        s = "" if s is None else str(s)
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


# The report page's stylesheet — deliberately unformatted text (no % chars
# in play), self-contained so the citable page works offline/printed.
_REPORT_CSS = """
:root{--ink:#141311;--mute:#6b6862;--line:#dbd8cf;--bg:#f2efe6;--card:#faf8f2;
--acid:#71865d;--qv:#c2410c;--ok:#15803d;--na:#946b2d}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
font:16px/1.6 "Segoe UI",system-ui,-apple-system,Arial,sans-serif}
main{max-width:46rem;margin:0 auto;padding:2rem 1.25rem 3rem}
header{border-bottom:2px solid var(--ink);padding:.6rem 0 1rem;margin-bottom:1.6rem;
display:flex;justify-content:space-between;align-items:baseline;gap:1rem;flex-wrap:wrap}
.brand{font-weight:700;letter-spacing:.04em;font-size:.9rem;text-transform:uppercase}
.brand a{color:var(--ink);text-decoration:none}
h1{font-size:1.55rem;line-height:1.25;margin:0 0 .3rem}
.host{font-family:ui-monospace,Consolas,monospace;font-size:1.05rem;color:var(--mute)}
.meta{color:var(--mute);font-size:.85rem;margin:.6rem 0 0}
.meta code{font-family:ui-monospace,Consolas,monospace;font-size:.8rem}
.verdict{border:1px solid var(--line);border-left:5px solid var(--accent,var(--qv));
background:var(--card);padding:1.1rem 1.25rem;margin:1.4rem 0}
.verdict.okk{--accent:var(--ok)}
.vk{font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--accent,var(--qv))}
.vt{font-weight:700;font-size:1.08rem;margin:.35rem 0}
.vd{margin:0;color:var(--mute);font-size:.92rem}
table{width:100%;border-collapse:collapse;margin:1.2rem 0;font-size:.92rem}
th{font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);
text-align:left;border-bottom:2px solid var(--ink);padding:.5rem .6rem}
td{border-bottom:1px solid var(--line);padding:.6rem;vertical-align:top}
td code{font-family:ui-monospace,Consolas,monospace;font-size:.85em}
.b{font-size:.78rem;font-weight:700;padding:.18rem .5rem;border-radius:99px;white-space:nowrap}
.b--qv{background:#fbe9e2;color:var(--qv)}
.b--ok{background:#e7f3ec;color:var(--ok)}
.b--na{background:#f3ead9;color:var(--na)}
.old{color:var(--mute)}
.note{border:1px dashed var(--line);padding:.9rem 1rem;color:var(--mute);font-size:.85rem;margin:1.2rem 0}
.exp{font-size:.85rem;color:var(--mute)}
.exp b{color:var(--ink)}
.next{display:flex;gap:1rem;flex-wrap:wrap;align-items:center;justify-content:space-between;
border:1px solid var(--line);background:var(--card);padding:1.1rem 1.25rem;margin-top:1.6rem}
.next h2{font-size:1.02rem;margin:0 0 .25rem}
.next p{margin:0;color:var(--mute);font-size:.88rem}
.links{margin-top:1.6rem;font-size:.85rem;color:var(--mute)}
.links a{color:var(--acid);font-weight:600;text-decoration:none;border-bottom:1px solid currentColor}
.btn{display:inline-block;background:var(--acid);color:#fff;text-decoration:none;
padding:.55rem 1.1rem;border-radius:.5rem;font-weight:600;font-size:.9rem}
@media (max-width:640px){main{padding:1.2rem .9rem 2rem}
h1{font-size:1.25rem}.next{flex-direction:column;align-items:flex-start}
table{font-size:.82rem}td,th{padding:.45rem .4rem}}
"""


def render_report_html(record, locale):
    """One validated token payload -> a self-contained citable HTML page."""
    loc = "fr" if str(locale or "").strip().lower().startswith("fr") else "en"
    L = _HTML_COPY[loc]
    host = record.get("h") or "?"
    qv = record.get("q") or 0
    f = record.get("f") or []
    kb = record.get("v") or ""
    t = record.get("t")
    scanned_at = _fmt_ts(t, loc)
    expires_at = _fmt_ts((t or time.time()) + TOKEN_TTL, loc)
    exposed = qv > 0
    vt, vd = (L["vq_t"], L["vq_d"]) if exposed else (L["vc_t"], L["vc_d"])
    scan_url = "https://harchsecurity.tech/%s/pqc-scan" % loc
    method_url = "https://harchsecurity.tech/%s/pqc/standards" % loc

    def esc(s):
        return _html_esc(s)

    rows = []
    for surf, val, code in f:
        s_lab = _SURFACE.get(surf)
        s_txt = (s_lab[1] if loc == "fr" else s_lab[0]) if s_lab else surf
        cls = {"qv": "qv", "pqc": "ok", "ok": "ok"}.get(code, "na")
        rows.append(
            '<tr><td>%s</td><td><code>%s</code></td>'
            '<td><span class="b b--%s">%s</span></td></tr>'
            % (esc(s_txt), esc(val), cls, esc(L["lab"].get(code, code))))
    if not rows:
        rows.append('<tr><td colspan="3" class="old">%s</td></tr>' % (
            esc(PDF_COPY[loc]["old_note"])))

    meta_bits = ["%s %s" % (esc(L["scanned"]), esc(scanned_at))]
    if kb:
        meta_bits.append("%s: <code>%s</code>" % (esc(L["kb"]), esc(kb)))
    meta = ' · '.join(meta_bits)

    html = (
        '<!DOCTYPE html>\n<html lang="' + loc + '">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        '<title>' + esc(L["title"]) + ' — ' + esc(host) + ' | ' + esc(L["brand"]) + '</title>\n'
        '<style>' + _REPORT_CSS + '</style>\n'
        '</head>\n<body>\n<main>\n'
        '<header><span class="brand"><a href="https://harchsecurity.tech/' + loc + '/">' + esc(L["brand"]) + '</a></span>\n'
        '<span class="exp">' + esc(L["expires"]) + ' <b>' + esc(expires_at) + '</b></span></header>\n'
        '<h1>' + esc(L["title"]) + '</h1>\n'
        '<p class="host">' + esc(host) + '</p>\n'
        '<p class="meta">' + meta + '</p>\n'
        '<div class="verdict' + ("" if exposed else " okk") + '"><p class="vk">' + esc(L["verdict"]) + '</p>'
        '<p class="vt">' + esc(vt) + '</p><p class="vd">' + esc(vd) + '</p></div>\n'
        '<table><thead><tr><th>' + esc(L["c1"]) + '</th><th>' + esc(L["c2"]) + '</th><th>' + esc(L["c3"]) + '</th></tr></thead>'
        '<tbody>' + "".join(rows) + '</tbody></table>\n'
        '<p class="note">' + esc(L["defensive"]) + '</p>\n'
        '<div class="next"><div><h2>' + esc(L["scan_h"]) + '</h2><p>' + esc(L["scan_d"]) + '</p></div>'
        '<a class="btn" href="' + scan_url + '">' + esc(L["scan_b"]) + '</a></div>\n'
        '<p class="links"><a href="' + method_url + '">' + esc(L["method"]) + '</a> — ' + esc(host) + '</p>\n'
        '</main>\n</body>\n</html>\n')
    return html.encode("utf-8")


# ---------------------------------------------------------------------------
# Chantier 121 — the Cryptographic Bill of Materials (format=cbom).
# CycloneDX 1.6, spec-valid (validated by the test suite against the
# published 1.6 JSON schema). Every cryptographic asset named here comes
# from the signed token's compact findings; the migration deadline is
# carried per-asset in properties so downstream tooling can sort on it.
# ---------------------------------------------------------------------------

# CycloneDX 1.6 — see https://cyclonedx.org/docs/1.6/json/ (components of
# type "cryptographic-asset" carry cryptoProperties: assetType algorithm/
# certificate/protocol/related-crypto-material; algorithmProperties holds
# primitive (enum), parameterSetIdentifier, mode, cryptoFunctions (enum);
# certificateProperties holds issuerName/notValidAfter/signatureAlgorithmRef).

# exact OIDs for the signature algorithms the scanner can actually read
_SIG_OIDS = {
    "sha256withrsaencryption": "1.2.840.113549.1.1.11",
    "sha384withrsaencryption": "1.2.840.113549.1.1.12",
    "sha512withrsaencryption": "1.2.840.113549.1.1.13",
    "sha1withrsaencryption": "1.2.840.113549.1.1.5",
    "md5withrsaencryption": "1.2.840.113549.1.1.4",
    "ecdsa-with-sha256": "1.2.840.10045.4.3.2",
    "ecdsa-with-sha384": "1.2.840.10045.4.3.3",
    "ecdsa-with-sha512": "1.2.840.10045.4.3.4",
    "ecdsa-with-sha1": "1.2.840.10045.4.1",
}

# NIST IR 8547 status -> human property value (kept verbatim from the KB)
_NIST_PROP = {
    "qv": "deprecated after 2030, disallowed after 2035 (NIST IR 8547)",
    "pqc": "post-quantum standard (FIPS 203/204/205) — no migration needed",
    "ok": "no migration pressure",
    "info": "informational — recorded, no verdict issued",
    "unk": "not in the public knowledge base — no verdict issued",
}


def _cbom_component(surf, val, code):
    """One token finding -> one cryptographic-asset component (or None)."""
    if surf == "tlsver" or surf == "expiry":
        return None                     # protocol version / expiry: not an algorithm
    name = val.strip()
    low = name.lower()
    props = [{"name": "harch:nist-ir-8547",
              "value": _NIST_PROP.get(code, _NIST_PROP["unk"])}]
    cp = {"assetType": "algorithm",
          "algorithmProperties": dict()}
    ap = cp["algorithmProperties"]
    if surf == "sig":
        ap["primitive"] = "signature"
        ap["cryptoFunctions"] = ["sign", "verify"]
        oid = _SIG_OIDS.get(low)
        if oid:
            cp["oid"] = oid
    elif surf == "spki":
        # certificate public key: family from the value we printed
        if "rsa" in low:
            ap["primitive"] = "signature"
            ap["cryptoFunctions"] = ["keygen", "sign", "verify"]
            cp["oid"] = "1.2.840.113549.1.1.1"
        elif "ecpublickey" in low or "ec" in low:
            ap["primitive"] = "signature"
            ap["cryptoFunctions"] = ["keygen", "sign", "verify"]
            cp["oid"] = "1.2.840.10045.2.1"
        elif "ed25519" in low:
            ap["primitive"] = "signature"
            ap["cryptoFunctions"] = ["keygen", "sign", "verify"]
            cp["oid"] = "1.3.101.112"
        else:
            ap["primitive"] = "unknown"
            ap["cryptoFunctions"] = ["keygen"]
        # key size, when the value carried it: "rsaEncryption (2048 bits)"
        if "(" in name and "bit" in low:
            try:
                ap["parameterSetIdentifier"] = str(int(low.split("(")[1].split()[0]))
            except (IndexError, ValueError):
                pass
    elif surf == "kex":
        if "mlkem" in low or "ml-kem" in low:
            ap["primitive"] = "kem"
            ap["cryptoFunctions"] = ["encapsulate", "decapsulate", "keygen"]
            ap["parameterSetIdentifier"] = "768"
        elif "x25519" in low:
            ap["primitive"] = "key-agree"
            ap["cryptoFunctions"] = ["keygen"]
        elif low in ("classical only", "not probed"):
            return None                  # a status, not a named mechanism
        else:
            ap["primitive"] = "key-agree"
            ap["cryptoFunctions"] = ["keygen"]
    else:  # cipher
        ap["primitive"] = "ae"
        ap["cryptoFunctions"] = ["encrypt", "decrypt"]
        if "128" in low:
            ap["parameterSetIdentifier"] = "128"
        elif "256" in low:
            ap["parameterSetIdentifier"] = "256"
        if "gcm" in low:
            ap["mode"] = "gcm"
    return {
        "type": "cryptographic-asset",
        "bom-ref": "crypto-%s" % low.replace(" ", "-")[:60],
        "name": name,
        "cryptoProperties": dict(
            assetType=cp["assetType"],
            algorithmProperties=ap,
            **({"oid": cp["oid"]} if cp.get("oid") else {}),
        ),
        # properties sit on the component (schema-valid), carrying the
        # NIST verdict so tooling can filter without parsing names.
        "properties": props,
    }


def render_scan_cbom(records, locale="en"):
    """1..5 validated token payloads -> a CycloneDX 1.6 CBOM (JSON bytes).

    The BOM describes the cryptographic assets each scanned endpoint
    announced during one handshake, each classified against NIST IR 8547.
    """
    loc = "fr" if str(locale or "").strip().lower().startswith("fr") else "en"
    components = []
    services = []
    for idx, r in enumerate(records, 1):
        host = r.get("h") or "unknown-%d" % idx
        f = r.get("f") or []
        refs = []
        for surf, val, code in f:
            comp = _cbom_component(surf, val, code)
            if comp is None:
                continue
            # unique bom-ref per host (the same algorithm on two hosts is
            # two deployments — an inventory counts deployments)
            comp["bom-ref"] = "%s-%d" % (comp["bom-ref"], idx)
            components.append(comp)
            refs.append(comp["bom-ref"])
        services.append({
            "bom-ref": "service-%d" % idx,
            "name": host,
            "description": ("TLS endpoint scanned %s — one handshake, published properties only"
                            % _fmt_ts(r.get("t"), loc)),
            "properties": [
                {"name": "harch:scan:quantum-vulnerable-count", "value": str(r.get("q") or 0)},
                {"name": "harch:scan:pq-kex", "value": "true" if r.get("p") else "false"},
                {"name": "harch:scan:kb-version", "value": r.get("v") or "n/a"},
            ],
        })
    bom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "version": 1,
        "metadata": {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "tools": {"components": [{
                "type": "application",
                "name": "Harch Security TLS Scanner",
                "version": (records[0].get("v") if records and records[0].get("v") else "1.0"),
            }]},
            "properties": [
                {"name": "harch:scan:method",
                 "value": "one TLS handshake per layer, published properties only"},
            ],
        },
        "components": components,
        "services": services,
    }
    return (json.dumps(bom, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def _cbom_filename(records):
    if len(records) == 1:
        host = records[0].get("h") or "scan"
        safe = "".join(ch for ch in host.lower() if ch.isalnum() or ch in ".-") or "scan"
        date = time.strftime("%Y%m%d", time.gmtime(records[0].get("t") or time.time()))
        return "harch-cbom-%s-%s.json" % (safe, date)
    return "harch-cbom-estate-%s.json" % time.strftime("%Y%m%d", time.gmtime())


class handler(BaseHTTPRequestHandler):

    def _send(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _pdf_response(self, tokens, locale):
        """Chantier 43 : render the self-serve PDF from validated tokens only."""
        records = self._validate_tokens(tokens)
        if records is None:
            return
        loc = "fr" if str(locale or "").strip().lower().startswith("fr") else "en"
        try:
            pdf = render_scan_pdf(records, loc)
        except Exception as e:  # noqa: BLE001
            return self._send(500, dict(ok=False, error="pdf_error", detail=str(e)[:120]))
        if len(records) == 1:
            host = records[0].get("h") or "scan"
            safe = "".join(ch for ch in host.lower() if ch.isalnum() or ch in ".-") or "scan"
            date = time.strftime("%Y%m%d", time.gmtime(records[0].get("t") or time.time()))
            fname = "harch-pqc-scan-%s-%s.pdf" % (safe, date)
        else:
            fname = "harch-pqc-estate-%s.pdf" % time.strftime("%Y%m%d", time.gmtime())
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Disposition", 'attachment; filename="%s"' % fname)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(pdf)))
        self.end_headers()
        self.wfile.write(pdf)

    def _validate_tokens(self, tokens):
        """Common gate for every format: 1..MAX_TOKENS valid signed payloads."""
        if not SECRET:
            self._send(503, dict(ok=False, error="tokens_disabled"))
            return None
        if not tokens:
            self._send(400, dict(ok=False, error="bad_request", code="token"))
            return None
        if len(tokens) > MAX_TOKENS:
            self._send(400, dict(ok=False, error="bad_request", code="tokens"))
            return None
        records = []
        for t in tokens:
            d = check_token(t)
            if d is None:
                self._send(401, dict(ok=False, error="invalid_token", code="token"))
                return None
            records.append(d)
        # dedupe by host (re-scanning the same host adds nothing) — like
        # submit_report_request, on payload dicts rather than token strings
        seen = set()
        out = []
        for d in records:
            if d["h"] not in seen:
                seen.add(d["h"])
                out.append(d)
        return out

    def _html_response(self, tokens, locale):
        """Chantier 121 : one citable public report page from ONE token.

        The citation rule is one host per URL: an audit line cites one
        endpoint. Multi-token requests are refused here (the estate CBOM
        and PDF cover that job).
        """
        if not SECRET:
            return self._send(503, dict(ok=False, error="tokens_disabled"))
        if not tokens:
            return self._send(400, dict(ok=False, error="bad_request", code="token"))
        if len(tokens) > 1:
            return self._send(400, dict(ok=False, error="single_token_only",
                                         detail="A citable report page is one host per URL — "
                                                "use the CBOM or the PDF for an estate."))
        d = check_token(tokens[0])
        if d is None:
            return self._send(401, dict(ok=False, error="invalid_token", code="token"))
        loc = "fr" if str(locale or "").strip().lower().startswith("fr") else "en"
        try:
            html = render_report_html(d, loc)
        except Exception as e:  # noqa: BLE001
            return self._send(500, dict(ok=False, error="html_error", detail=str(e)[:120]))
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store, max-age=0")
        self.send_header("X-Robots-Tag", "noindex, nofollow")
        self.send_header("Content-Length", str(len(html)))
        self.end_headers()
        self.wfile.write(html)

    def _cbom_response(self, tokens, locale):
        """Chantier 121 : the CycloneDX 1.6 cryptographic BOM from tokens."""
        records = self._validate_tokens(tokens)
        if records is None:
            return
        loc = "fr" if str(locale or "").strip().lower().startswith("fr") else "en"
        try:
            bom = render_scan_cbom(records, loc)
        except Exception as e:  # noqa: BLE001
            return self._send(500, dict(ok=False, error="cbom_error", detail=str(e)[:120]))
        fname = _cbom_filename(records)
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Disposition", 'attachment; filename="%s"' % fname)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(bom)))
        self.end_headers()
        self.wfile.write(bom)

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BODY:
            return self._send(400, dict(ok=False, error="bad_request", code="size"))
        raw = self.rfile.read(n)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return self._send(400, dict(ok=False, error="bad_request", code="json"))
        if isinstance(payload, dict) and str(payload.get("format", "")).strip().lower() == "pdf":
            # Chantier 43 : PDF en libre-service — pas d'e-mail, pas de piste,
            # rien de stocké (rendu depuis le jeton signé uniquement).
            toks = []
            if isinstance(payload.get("tokens"), list) and payload["tokens"]:
                toks = [t for t in payload["tokens"] if isinstance(t, str) and t]
            elif isinstance(payload.get("token"), str) and payload["token"]:
                toks = [payload["token"]]
            return self._pdf_response(_dedupe(toks), payload.get("locale") or "en")
        if isinstance(payload, dict) and str(payload.get("format", "")).strip().lower() == "cbom":
            # Chantier 121 : CBOM CycloneDX 1.6 — l'artéfact machine-readable.
            toks = []
            if isinstance(payload.get("tokens"), list) and payload["tokens"]:
                toks = [t for t in payload["tokens"] if isinstance(t, str) and t]
            elif isinstance(payload.get("token"), str) and payload["token"]:
                toks = [payload["token"]]
            return self._cbom_response(_dedupe(toks), payload.get("locale") or "en")
        try:
            return self._send(200, submit_report_request(payload))
        except ValueError as e:
            code = str(e) or "invalid"
            if code == "spam":
                return self._send(200, dict(
                    ok=True, ref="HAR-" + uuid.uuid4().hex[:10].upper(),
                    storage_mode="logged", storage_detail="function-log",
                    received_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    note=""))
            if code == "token":
                return self._send(401, dict(ok=False, error="invalid_token",
                                            code="token"))
            return self._send(400, dict(ok=False, error="invalid_field", code=code))

    def do_GET(self):
        from urllib.parse import urlparse, parse_qs
        q = parse_qs(urlparse(self.path).query)
        fmt = (q.get("format") or [""])[0].strip().lower()
        raw = list(q.get("token") or [])
        for grp in (q.get("tokens") or []):
            raw.extend([t for t in grp.split(",") if t])
        locale = (q.get("locale") or ["en"])[0]
        if fmt == "pdf":
            return self._pdf_response(_dedupe(raw), locale)
        if fmt == "html":
            # Chantier 121 : the citable public report page — GET so the URL
            # can be pasted anywhere (audit, ticket, chat).
            return self._html_response(_dedupe(raw), locale)
        if fmt == "cbom":
            return self._cbom_response(_dedupe(raw), locale)
        # probe: states whether tokens are enabled (secret configured) —
        # the page needs to know before showing the email step
        return self._send(200, dict(ok=True, endpoint="report",
                                    tokens_enabled=bool(SECRET), pdf=True,
                                    html=True, cbom=True,
                                    version="1.3.0-chantier121"))

    def log_message(self, fmt, *args):
        pass
