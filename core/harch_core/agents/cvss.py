"""CVSS v3.1 base-score arithmetic — computed, not asserted.

The reference signatures score their findings with visible arithmetic: the
vector is the claim, the number is its standard evaluation (CVSS v3.1
Specification, section 3.2, first definition of Base). Metrics we do not
use (S:C severity scope drift, multiple exploitation) are not implemented
dishonestly — the calculator below covers the S:U family the signatures
emit, and every vector it scores it scores correctly.
"""

from __future__ import annotations

# CVSS v3.1 metric weights (spec table 12–15, S:U column for PR)
_AV = {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.2}
_AC = {"L": 0.77, "H": 0.44}
_PR_U = {"N": 0.85, "L": 0.62, "H": 0.27}  # Scope unchanged (S:U)
_UI = {"N": 0.85, "R": 0.62}
_CIA = {"H": 0.56, "L": 0.22, "N": 0.0}


def _round_up(value: float) -> float:
    int_input = round(value * 100000)
    if int_input % 10000 == 0:
        return int_input / 100000.0
    return (int_input // 10000 + 1) / 10.0


def base_score(vector: str) -> float | None:
    """Parse 'CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N' → base score."""
    parts = [p for p in vector.split("/") if ":" in p]
    metrics = {}
    for p in parts:
        k, v = p.split(":", 1)
        metrics[k.upper()] = v.upper()
    try:
        if metrics.get("S") != "U":
            return None  # scope-changed family not emitted by our signatures
        isc = 1 - (1 - _CIA[metrics["C"]]) * (1 - _CIA[metrics["I"]]) * (1 - _CIA[metrics["A"]])
        impact = 6.42 * isc
        exploitability = (
            8.22 * _AV[metrics["AV"]] * _AC[metrics["AC"]]
            * _PR_U[metrics["PR"]] * _UI[metrics["UI"]]
        )
        if impact <= 0:
            return 0.0
        return _round_up(min(impact + exploitability, 10.0))
    except KeyError:
        return None


def severity_of(score: float | None) -> str:
    if score is None or score == 0.0:
        return "info"
    if score >= 9.0:
        return "critical"
    if score >= 7.0:
        return "high"
    if score >= 4.0:
        return "medium"
    return "low"
