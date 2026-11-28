// Harch Model Gateway — shared types and provider interface contracts.

export type GatewayPurpose = "PLANNING" | "ANALYSIS" | "VALIDATION_SUPPORT" | "REPORT_DRAFT"

export type AgentRoleKey = "coordinator" | "analyst" | "validator" | "reporter"

export interface ProviderAdapter {
  /** Stable registry key, e.g. "mock" or "glm". */
  key: string
  /** Human-readable provider name. */
  name: string
  /** INTERNAL (in-process fixture) or EXTERNAL (network API). */
  kind: "INTERNAL" | "EXTERNAL"
  /**
   * Whether the connector is enabled. Disabled connectors refuse every call.
   * The GLM connector must remain disabled until contractual clearance.
   */
  enabled: boolean
  /** Model keys served by this provider, e.g. ["mock/general"]. */
  models: string[]
  /** Perform an inference call (normalized request → normalized response). */
  invoke(req: NormalizedRequest): Promise<NormalizedResponse>
}

export interface NormalizedRequest {
  modelKey: string
  purpose: GatewayPurpose
  agentRole: AgentRoleKey
  /** Synthetic input context (never real customer data in this phase). */
  prompt: string
  /** Classification of data inside the prompt. */
  dataClassification: "SYNTHETIC" | "INTERNAL" | "RESTRICTED"
  maxOutputTokens: number
  timeoutMs: number
}

export interface NormalizedResponse {
  /** Raw normalized text output from the model. */
  text: string
  /** Structured payload, shape depends on purpose. */
  structured: unknown
  inputTokens: number
  outputTokens: number
  latencyMs: number
}

export type InvocationStatus = "COMPLETED" | "DENIED" | "PAUSED" | "FAILED"

export interface GatewayResult {
  status: InvocationStatus
  reason?: string
  response?: NormalizedResponse
  invocationId?: string
}
