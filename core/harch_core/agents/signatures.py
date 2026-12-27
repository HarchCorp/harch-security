"""The detection signatures — what the reference agent recognizes, honestly.

Each signature states: the condition on the evidence (as testable code),
the finding it raises, the impact in plain words, and its score. Scores
come from the CVSS arithmetic in cvss.py — computed from the vector, never
asserted. Where a score would need proof we do not yet have (execution of a
reflected input as XSS, for instance), the vector is withheld and the
finding says why — no invented numbers.
"""

from __future__ import annotations

import json

from pydantic import BaseModel

from .cvss import base_score, severity_of


class Detection(BaseModel):
    """What a signature raises when it fires on evidence."""
    signature_key: str
    title: str
    severity: str
    cwe: str | None = None
    cvss: str | None = None
    cvss_vector: str | None = None
    endpoint: str | None = None
    component: str | None = None
    impact: str | None = None
    remediation: str | None = None


# ---------------------------------------------------------------- vectors --

_IDOR_VECTOR = "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N"
# rationale: authenticated network path (PR:L), no user interaction, an
# authenticated session of another tenant reads complete order history
# (C:H) — computed by cvss.base_score, severity derived from the band.


def _detections_for(step_key: str, status: int, resp_headers: dict, body: str) -> list[Detection]:
    """Evaluate the reference signatures on one step's outcome. Returns
    detections that FIRED — never speculative ones."""
    fired: list[Detection] = []

    if step_key == "order-probe-b":
        # the probe: a tenant-B session requested a tenant-A object.
        # fires when the response is 200 AND the object still belongs to
        # tenant A — the object-level check is missing.
        try:
            payload = json.loads(body) if body else {}
        except json.JSONDecodeError:
            payload = {}
        if status == 200 and isinstance(payload, dict) and payload.get("org") == "tenant-a":
            score = base_score(_IDOR_VECTOR)
            fired.append(
                Detection(
                    signature_key="idor_missing_object_check",
                    title="Broken object-level authorization on /api/orders/{id}",
                    severity=severity_of(score),
                    cwe="CWE-284",
                    cvss=f"{score:.1f}" if score is not None else None,
                    cvss_vector=_IDOR_VECTOR,
                    endpoint="/api/orders/{id}",
                    component="orders-api",
                    impact=(
                        "An authenticated session of any tenant can read order "
                        "objects of other tenants — order contents, masked customer "
                        "addresses, payment references — by iterating the object id."
                    ),
                    remediation=(
                        "Scope every object read to the session's tenant: resolve "
                        "the order, compare its owning tenant with the session's, "
                        "refuse with 403 on mismatch. Add the regression test to "
                        "the retest plan — the replayer catches this exact flaw."
                    ),
                )
            )

    if step_key == "search-probe":
        # the probe: a marker in the query string. fires when the marker
        # comes back verbatim in the body — input reflected unencoded.
        # NOT scored as XSS: execution is unproven — the finding says so.
        if status == 200 and "HARCH-probe-7f3a" in body:
            fired.append(
                Detection(
                    signature_key="reflected_query_unencoded",
                    title="Query input reflected unencoded in /api/search",
                    severity="low",  # disclosure-level until execution is proven
                    cwe="CWE-116",
                    cvss=None,
                    cvss_vector=None,
                    endpoint="/api/search",
                    component="search-api",
                    impact=(
                        "The query string is reflected into the response body "
                        "without encoding. Harmless as read — but it is the "
                        "substrate reflected XSS needs."
                    ),
                    remediation=(
                        "Encode every reflected value at output (context-aware "
                        "encoding), and re-verify with an execution probe — "
                        "until one passes, this stays a low, disclosure-level finding."
                    ),
                )
            )

    # the estate's own banner: a version-bearing Server header is an
    # information disclosure the reference agent records honestly as info.
    server = (resp_headers or {}).get("server", "")
    if "meridian-local/1." in server:
        fired.append(
            Detection(
                signature_key="verbose_server_banner",
                title="Server banner discloses estate version",
                severity="info",
                cwe="CWE-200",
                cvss=None,
                cvss_vector=None,
                component="estate-front",
                impact="The Server header discloses the exact version — reconnaissance aid, no direct impact alone.",
                remediation="Suppress version-bearing server banners at the edge.",
            )
        )

    return fired


IDOR_SIGNATURE = "idor_missing_object_check"
