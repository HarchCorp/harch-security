# ADR-003 — Authentication and authorization

**Status:** Accepted (2026-11-28)

## Context

The platform needs operator authentication and strictly enforced permissions
for five operator roles, plus four logical agent roles with no privileged
identity of their own.

## Decision

- **Session auth**: email + password (scrypt via `node:crypto`), opaque
  session tokens in the database, HttpOnly cookie, 12-hour expiry.
- **RBAC**: a permission matrix (`src/lib/rbac.ts`) checked in the service
  layer on every operation; roles OWNER / ADMIN / ANALYST / VALIDATOR / VIEWER.
- **Agents are logical roles**, not principals: tasks record which user
  executed them; agent permissions are mirrors of code-enforced rules.

## Rationale

- No external auth provider is needed at this stage; credentials live in the
  platform's own store (synthetic in this phase).
- Enforcement lives in code, not in prompts — an agent instruction cannot
  grant a permission.
- NextAuth was available but adds provider surface this phase does not need;
  the custom session layer is ~100 auditable lines.

## Consequences

- Password reset / 2FA / SSO are backlog items before any customer-facing use.
- Sessions are revocable server-side (delete the row).
