# Harch Security — Platform Foundation

> AI-native cybersecurity company built by **HarchCorp**. This repository contains
> the first foundation release: the corporate website and the proprietary
> operational platform ("Harch Platform"), engineered with **synthetic data only**.

**Status:** Engineering phase. No commercial cybersecurity service is operating.
No production AI provider is activated. GLM connector is **disabled by default**
pending Z.ai contractual clearance.

## What this release contains

1. **Corporate website** (`/`, `/company`, `/capabilities`, `/technology`,
   `/methodology`, `/contact`) — honest capability statements, Harch brand
   system, no invented references or claims.
2. **Harch Platform** (`/login` → `/platform`) — operator application with:
   - Client, engagement and authorization management
   - Mission management with an enforced state machine
   - Task orchestration through four logical agent roles
   - **Harch Model Gateway** (mock provider enabled; GLM connector disabled)
   - Findings with hash-verified evidence and human validation
   - Reports, cost records and a complete audit trail
   - Tenant isolation, RBAC and session auth (scrypt)

## Quick start

```bash
bun install
bun run db:push        # push the schema to the development database
bun run seed           # seed synthetic fixtures (never real data)
bun run dev            # http://localhost:3000
```

Demo accounts (`owner@harch.dev`,
`admin@harch.dev`, `analyst@harch.dev`, `validator@harch.dev`,
`viewer@harch.dev`) — the generated password is printed by `bun run seed` (override with `HARCH_DEV_SEED_PASSWORD`; never ship a shared default).

## Tests

```bash
bun run test           # pushes schema to db/test.db and runs vitest
```

22 automated tests: unit (state machine, RBAC, fixtures), integration
(full workflow, tenant isolation, gateway enforcement, no-failover guarantee).

## Documentation

See `docs/` — the documentation describes the implementation that actually
exists, not what is merely intended. Key entries:

- `docs/00_FOUNDER_CONTEXT.md` — vision, confirmed and open decisions
- `docs/01_AUDIT_BASELINE.md` — environment audit evidence (Phase 0)
- `docs/02_ARCHITECTURE.md` — system architecture and data model
- `docs/03_SECURITY_DESIGN.md` — data classification and tenant isolation
- `docs/04_MODEL_GATEWAY.md` — gateway specification
- `docs/06_ZAI_DEPENDENCY_REGISTER.md` — contractual dependency
- `docs/10_DELIVERY_REPORT.md` — this release's factual delivery record

## Non-negotiable constraints honored in this phase

- No real customer data — synthetic fixtures only.
- No production GLM API calls; connector disabled by default.
- No alternative model providers; **no automatic failover**.
- Model policies are enforced outside the agents, in Harch-owned code.
- Machine outputs are drafts until human validation.
- No claims of certifications, PASSI qualification, customers or history.

## License

Proprietary — HarchCorp. All rights reserved.
