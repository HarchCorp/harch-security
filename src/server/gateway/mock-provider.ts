// Harch Model Gateway — mock provider.
// Deterministic, in-process inference that simulates the full request/response
// lifecycle. This is the ONLY enabled provider in the first foundation release.

import { createHash } from "node:crypto"
import type { NormalizedRequest, NormalizedResponse, ProviderAdapter } from "./types"
import { generatePlanning, generateAnalysis, generateValidationSupport, generateReportDraft } from "./fixtures"

function estimateTokens(chars: number): number {
  return Math.max(1, Math.ceil(chars / 4))
}

async function invoke(req: NormalizedRequest): Promise<NormalizedResponse> {
  const started = Date.now()
  // Deterministic seed from request content — reproducible fixtures.
  const seedHex = createHash("sha256")
    .update(`${req.purpose}|${req.agentRole}|${req.prompt}`)
    .digest("hex")
  const seed = parseInt(seedHex.slice(0, 8), 16)

  let structured: unknown
  let text: string
  switch (req.purpose) {
    case "PLANNING":
      structured = generatePlanning(req, seed)
      text = JSON.stringify(structured, null, 2)
      break
    case "ANALYSIS":
      structured = generateAnalysis(req, seed)
      text = JSON.stringify(structured, null, 2)
      break
    case "VALIDATION_SUPPORT":
      structured = generateValidationSupport(req, seed)
      text = JSON.stringify(structured, null, 2)
      break
    case "REPORT_DRAFT":
      structured = generateReportDraft(req, seed)
      text = (structured as { markdown: string }).markdown
      break
    default: {
      const exhaustive: never = req.purpose
      throw new Error(`Unhandled purpose: ${String(exhaustive)}`)
    }
  }

  // Simulated inference latency (bounded).
  const latencyMs = 15 + (seed % 40)
  await new Promise((r) => setTimeout(r, 5))

  return {
    text,
    structured,
    inputTokens: estimateTokens(req.prompt.length),
    outputTokens: estimateTokens(text.length),
    latencyMs: latencyMs + Date.now() - started - (Date.now() - started) || latencyMs,
  }
}

export const mockProvider: ProviderAdapter = {
  key: "mock",
  name: "Harch Mock Inference (development fixture)",
  kind: "INTERNAL",
  enabled: true,
  models: ["mock/general"],
  invoke,
}
