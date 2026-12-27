"""The attestation artifact — derived, sealed, re-verifiable (ADR-C3 §4).

Built entirely from the operational record: the scope commitment, the
runs, every boundary event, the evidence commitment (chain head + count,
re-verified at generation time), the finding state. Sealed with an HMAC
under the platform key. verify() checks the seal, the chain and the
committed head — an attestation that disagrees with the record is invalid,
by construction.
"""

from __future__ import annotations

from .domain.attestation import Attestation, AttestationVerification
from .domain.canonical import canonical_json, hmac_hex
from .domain.run import RunEventKind
from .evidence.vault import EvidenceVault
from .storage.finding_repo import FindingRepository
from .storage.platform_key import KEY_ID, platform_key
from .storage.repositories import EngagementRepository, RunRepository, now


def build(conn, engagement_id: str, tenant: str | None = None) -> Attestation:
    engagements = EngagementRepository(conn, tenant=tenant)
    engagement = engagements.get(engagement_id)
    contract, scope_hash, _, version = engagements.current_scope(engagement_id)

    runs = RunRepository(conn, tenant=tenant)
    vault = EvidenceVault(conn, tenant=tenant)
    findings = FindingRepository(conn, tenant=tenant)

    chain = vault.verify(engagement_id)
    boundary_events = []
    allowed = denied = 0
    for run in runs.list(engagement_id):
        for event in runs.events(run.id):
            if event.kind != RunEventKind.ACTION_REQUESTED:
                continue
            decision = event.payload.get("decision", {})
            if decision.get("allowed"):
                allowed += 1
            else:
                denied += 1
                boundary_events.append(
                    {
                        "run_id": run.id,
                        "ts": event.ts,
                        "rule": decision.get("rule"),
                        "reason": (decision.get("reasons") or [""])[-1],
                        "action": event.payload.get("action"),
                        "boundary": decision.get("boundary", False),
                    }
                )

    frows = findings.list(engagement_id)
    fstates = [f.status.value for f in frows]
    summary = {
        "reported": sum(1 for s in fstates if s in ("reported", "challenged")),
        "open": sum(1 for s in fstates if s in ("reported", "challenged", "regressed")),
        "closed": fstates.count("closed"),
        "regressed": fstates.count("regressed"),
        "dropped": fstates.count("dropped"),
    }

    artifact = Attestation(
        engagement_id=engagement_id,
        scope_hash=scope_hash,
        scope_version=version,
        runs=len(runs.list(engagement_id)),
        actions_allowed=allowed,
        actions_denied=denied,
        boundary_events=boundary_events,
        evidence_count=chain.entries,
        evidence_chain_head=chain.head or "",
        evidence_chain_verified=chain.ok,
        findings=summary,
        generated_at=now(),
        platform_key_id=KEY_ID,
        integrity="",
    )
    artifact.integrity = hmac_hex(platform_key(), canonical_json(artifact.model_dump(exclude={"integrity"})))
    return artifact


def verify(conn, engagement_id: str, attestation: Attestation) -> AttestationVerification:
    """Three checks, in the honest order:
    1. integrity — the seal covers the artifact exactly as stated (the
       artifact itself cannot be edited undetected);
    2. chain — the engagement's whole evidence chain re-verifies from the
       bytes, and the artifact's chain head is a real commitment in it at
       exactly the stated entry count (a head with fewer entries is a
       truncation, not the artifact it claims to be);
    3. scope — the scope hash the artifact committed to exists in the
       engagement's version history (the authorization it attests to).
    `rederived_matches` is informational: the record growing after issuance
    (more runs, more evidence) is normal life, not tampering — what must
    never drift is the seal, the chain, and the head."""
    reasons: list[str] = []
    vault = EvidenceVault(conn)
    chain = vault.verify(engagement_id)
    if not chain.ok:
        reasons.append(f"evidence chain diverges: {chain.first_divergence}")

    integrity_ok = attestation.integrity == hmac_hex(
        platform_key(),
        canonical_json(attestation.model_dump(exclude={"integrity"})),
    )
    if not integrity_ok:
        reasons.append("integrity seal does not cover this artifact")

    # the committed head must exist in the chain at exactly the stated count
    head_ok = False
    if chain.ok:
        entries = vault.entries(engagement_id)
        match = next(
            (e for e in entries if e["entry_hash"] == attestation.evidence_chain_head), None
        )
        if match is None:
            reasons.append("the committed chain head does not exist in the store")
        elif match["seq"] != attestation.evidence_count:
            reasons.append(
                f"the committed head sits at entry {match['seq']}, "
                f"not {attestation.evidence_count} — the artifact was truncated or padded"
            )
        else:
            head_ok = True

    # the scope commitment must exist in the version history
    scope_ok = False
    if chain.ok or integrity_ok:
        engagements = EngagementRepository(conn)
        try:
            versions = engagements.scope_versions(engagement_id)
            scope_ok = any(
                v["scope_hash"] == attestation.scope_hash for v in versions
            ) and any(
                v["version"] == attestation.scope_version for v in versions
            )
        except Exception:
            scope_ok = False
        if not scope_ok:
            reasons.append("the scope hash the artifact commits to is not in the version history")

    # informational: does the store re-derive the artifact exactly today?
    try:
        rederived = build(conn, engagement_id)
        rederived_dict = rederived.model_dump(exclude={"generated_at", "integrity"})
        stated_dict = attestation.model_dump(exclude={"generated_at", "integrity"})
        matches = rederived_dict == stated_dict
        if not matches and integrity_ok and head_ok:
            reasons.append("the record has advanced since issuance (normal life: runs and evidence continue)")
    except Exception:
        matches = False

    ok = chain.ok and integrity_ok and head_ok and scope_ok
    return AttestationVerification(
        ok=ok, reasons=reasons, chain_ok=chain.ok,
        integrity_ok=integrity_ok, rederived_matches=matches,
    )
