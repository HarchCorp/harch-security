# ADR-C4 — Scope is an enforced contract, checked per action, deny-by-default

Date: 2026-12-27 · Chantier 148 · Status: accepted

## Context

The engagement desk demonstrated scope as an *object* (targets, ceiling,
exclusions, window, kill switch). The operational foundation requires it as
an *enforced contract*. Research into agentic-pentest authorization (XBOW's
legal-boundaries analysis, the ROE literature) converges on one rule: written
terms and platform controls must both exist — the agent's ability to act must
be technically bounded by the authorization, with denials recorded so the
boundary is provable after the fact. Authorization drift is the failure mode
(53% of organizations report agents exceeding intended permissions — CSA,
April 2026); the architecture must make drift impossible rather than
unlikely.

## Decision

1. **The scope contract is versioned and signed.** Each engagement carries
   an ordered list of scope versions; each version's canonical JSON is hashed
   (`scope_hash`) and HMAC-signed under a platform-held key. The hash is an
   integrity seal — honestly *not* a legal signature; customer-held signature
   flows are cohort 01. Changing scope creates a new version with a reason on
   the record; history is append-only.
2. **Every action is checked before execution — deny-by-default.** The only
   route from "the agent wants to do something" to "an HTTP request leaves
   the process" passes through `ScopeEnforcer.check(scope, action, ctx)`.
   Evaluation order is fixed and deterministic: engagement state → kill
   switch → testing window → host → path (and exclusions) → method → rate
   budget. Any miss denies, with the rule that fired in the reason.
3. **Denials are boundary events, recorded on the journal and the evidence
   chain.** A deny is not an error to hide: it is the platform *proving* it
   respected the line — the "0 scope drift / boundary events" grammar of the
   desk, now with real bytes behind it.
4. **Controls are real mechanisms, not UI:**
   - rate ceiling: a token bucket per engagement, persisted, checked per
     action;
   - testing window: a UTC time fence checked per action;
   - kill switch: a persisted flag checked per action — a killed run stops
     at the next action boundary and the kill is attributed (who pulled it,
     when) in the audit log.
5. **The enforcer is pure** (no I/O in the decision path except the persisted
   controls it is given) — which is what makes the decision matrix fully
   testable and the audit trail meaningful.

## Consequences

- "Agents respected the engagement boundaries" is a query over boundary
  events + the chain, not a claim.
- Rate/window/kill are the same enforcement path as targets — one spine,
  not a feature list.
- The reference agent cannot, even by bug, reach an unauthorized host: the
  HTTP client it uses takes its scope from the enforcer, not from its plan.
