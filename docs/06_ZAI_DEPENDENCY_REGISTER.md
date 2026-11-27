# 06 — Z.ai Contractual Dependency Register

> **Blocking dependency for commercial activation of the GLM connector.**
> This register records what is known, what is unknown, and what must not be
> assumed.

## Current state

- Z.ai's published terms and the API DPA are **under review**; written
  clarification has not been obtained.
- No Z.ai approval of Harch Security's business model exists or may be claimed.
- No production GLM API call has ever been made from this platform.

## Engineering posture (enforced in code)

- The GLM connector is implemented but **disabled by default**.
- Enabling it requires OWNER permission **and** the environment flag
  `HARCH_GLM_CONTRACTUAL_CLEARANCE=true`, intended to be set only after
  written contractual compatibility is established.
- Alternative model providers: none selected, none added.
- No automatic failover: unavailable/uncleared providers pause operations.

## Open questions (from the consolidated inquiry scope — unanswered)

1. Permitted defensive cybersecurity use cases.
2. Qualification and professional-review restrictions.
3. Decision-making restrictions (machine determinations vs. drafts).
4. Code analysis and defensive code generation permissions.
5. Commercial downstream integration terms.
6. AI content identification and disclosure obligations.
7. International export and commercialization restrictions.
8. US-specific data restrictions.
9. Personal and non-personal data processing boundaries.
10. Technical information and source-code confidentiality.
11. Data retention and deletion.
12. Enterprise SLAs and liability.
13. Model availability and continuity commitments.

## Process rule

Sending the consolidated inquiry to Z.ai requires separate founder
authorization and appropriate adult involvement. Until answers arrive and are
reviewed, this register stays **blocking** for: connector activation, any
real customer data processing, and any commercial service launch.

## Related evidence

- Gmail audit (docs/01): ~15 Z.ai-related threads exist; no consolidated
  inquiry draft was identified in the reviewed drafts. No mailbox mutations
  were performed.
