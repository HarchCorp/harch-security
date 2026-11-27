// Harch Model Gateway — GLM connector (DISABLED BY DEFAULT).
//
// FOUNDER CONSTRAINT (phase 1): production GLM API calls must not be activated
// until Z.ai contractual compatibility has been established in writing.
// The connector interface exists, but every invocation is refused while
// `enabled === false`. There is no automatic failover and no alternative
// provider: if this connector is required and disabled, operations PAUSE.
//
// No credentials exist in this file. When contractual clearance is obtained,
// configuration moves to server-side environment variables only.

import type { NormalizedRequest, NormalizedResponse, ProviderAdapter } from "./types"

export const GLM_CONNECTOR_DISABLED_REASON =
  "GLM connector is disabled by default pending Z.ai contractual clearance. " +
  "Enable it only after explicit founder authorization (see docs/06_ZAI_DEPENDENCY_REGISTER.md)."

const glmConnector: ProviderAdapter = {
  key: "glm",
  name: "GLM (Z.ai) — external intelligence layer",
  kind: "EXTERNAL",
  enabled: false,
  models: ["glm/5.3", "glm/5.4"],
  async invoke(_req: NormalizedRequest): Promise<NormalizedResponse> {
    // Unreachable while enabled === false — the gateway refuses before invoking.
    // Kept as a defensive double-check: the connector itself never performs a
    // network call unless the flag is flipped.
    if (!glmConnector.enabled) {
      throw new Error(GLM_CONNECTOR_DISABLED_REASON)
    }
    throw new Error("GLM connector implementation is intentionally not wired: contractual review pending.")
  },
}

export const glmProvider = glmConnector
