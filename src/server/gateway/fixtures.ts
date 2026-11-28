// Harch Model Gateway — synthetic fixture outputs.
// Deterministic generators used by the mock provider. All content is obviously
// synthetic: fictional organization names, fictional assets, no real data.

import type { NormalizedRequest } from "./types"

function pick<T>(seed: number, arr: T[], offset: number): T {
  return arr[(seed + offset) % arr.length]
}

// ---------------------------------------------------------------------------
// PLANNING — the Mission Coordinator drafts a task plan.
// ---------------------------------------------------------------------------

export interface PlannedStep {
  seq: number
  title: string
  description: string
  agentRole: "coordinator" | "analyst" | "validator" | "reporter"
  purpose: "PLANNING" | "ANALYSIS" | "VALIDATION_SUPPORT" | "REPORT_DRAFT"
  requiresGateway: boolean
}

export interface PlanningOutput {
  kind: "planning"
  missionTitle: string
  steps: PlannedStep[]
}

export function generatePlanning(req: NormalizedRequest, seed: number): PlanningOutput {
  const objective = req.prompt.slice(0, 120)
  const steps: PlannedStep[] = [
    {
      seq: 1,
      title: "Establish mission baseline",
      description: `Confirm scope against the recorded authorization: ${objective}`,
      agentRole: "coordinator",
      purpose: "PLANNING",
      requiresGateway: true,
    },
    {
      seq: 2,
      title: "Analyze synthetic attack surface",
      description: "Review fictional asset inventory and configuration fixtures",
      agentRole: "analyst",
      purpose: "ANALYSIS",
      requiresGateway: true,
    },
    {
      seq: 3,
      title: "Record findings with evidence",
      description: "Draft findings with attached synthetic evidence records",
      agentRole: "analyst",
      purpose: "ANALYSIS",
      requiresGateway: true,
    },
    {
      seq: 4,
      title: "Independent consistency check",
      description: "Cross-check findings against evidence and mission objective",
      agentRole: "validator",
      purpose: "VALIDATION_SUPPORT",
      requiresGateway: true,
    },
    {
      seq: 5,
      title: "Draft engagement report",
      description: "Assemble validated findings into a structured draft report",
      agentRole: "reporter",
      purpose: "REPORT_DRAFT",
      requiresGateway: true,
    },
  ]
  // Seed-driven variation: occasionally add a remediation analysis task.
  // Inserted BEFORE the validation step so pipeline order stays coherent.
  if (seed % 2 === 0) {
    steps.splice(3, 0, {
      seq: 4,
      title: pick(seed, [
        "Draft remediation guidance",
        "Draft exposure-management notes",
      ], 1),
      description: "Summarize recommended remediation sequence for validated findings",
      agentRole: "analyst",
      purpose: "ANALYSIS",
      requiresGateway: true,
    })
  }
  return { kind: "planning", missionTitle: objective, steps: steps.map((s, i) => ({ ...s, seq: i + 1 })) }
}

// ---------------------------------------------------------------------------
// ANALYSIS — the Security Analyst drafts findings (PROPOSED, never final).
// ---------------------------------------------------------------------------

export interface FindingDraft {
  kind: "finding-draft"
  identifier: string
  title: string
  severity: "INFO" | "LOW" | "MEDIUM" | "HIGH" | "CRITICAL"
  description: string
  evidenceKind: "SYNTHETIC_LOG" | "SYNTHETIC_CONFIG" | "SYNTHETIC_CODE_REVIEW"
  evidenceDescription: string
  recommendation: string
}

export interface AnalysisOutput {
  kind: "analysis"
  findingDrafts: FindingDraft[]
  note: string
}

const FINDING_TEMPLATES: Array<Omit<FindingDraft, "kind" | "identifier">> = [
  {
    title: "Synthetic session token lifetime exceeds policy",
    severity: "MEDIUM",
    description:
      "Fixture: the fictional 'atlas-demo' web session cookie expires after 30 days, exceeding the 12-hour internal policy used for this demonstration environment.",
    evidenceKind: "SYNTHETIC_CONFIG",
    evidenceDescription: "mock/config/session-lifetime.json (synthetic fixture)",
    recommendation: "Reduce fixture session TTL and document the rationale.",
  },
  {
    title: "Synthetic dependency pinning missing",
    severity: "LOW",
    description:
      "Fixture: the fictional 'atlas-demo' package manifest references floating versions for two internal helper packages.",
    evidenceKind: "SYNTHETIC_CODE_REVIEW",
    evidenceDescription: "mock/code/dependency-manifest.json (synthetic fixture)",
    recommendation: "Pin fixture dependencies and record checksums.",
  },
  {
    title: "Synthetic log retention undefined",
    severity: "INFO",
    description:
      "Fixture: log retention for the fictional 'atlas-demo' fixture environment is not recorded, preventing a retention statement in the draft report.",
    evidenceKind: "SYNTHETIC_LOG",
    evidenceDescription: "mock/logs/retention-policy.txt (synthetic fixture)",
    recommendation: "Define and document retention for the fixture environment.",
  },
  {
    title: "Synthetic admin path lacks second factor",
    severity: "HIGH",
    description:
      "Fixture: the fictional 'atlas-demo' administration entry point in the fixture environment does not require a second authentication factor.",
    evidenceKind: "SYNTHETIC_CONFIG",
    evidenceDescription: "mock/config/admin-auth.json (synthetic fixture)",
    recommendation: "Add a second factor to the fixture administration path.",
  },
]

export function generateAnalysis(req: NormalizedRequest, seed: number): AnalysisOutput {
  const count = 3 + (seed % 2)
  const drafts: FindingDraft[] = []
  for (let i = 0; i < count; i++) {
    const template = pick(seed, FINDING_TEMPLATES, i)
    drafts.push({
      ...template,
      kind: "finding-draft",
      identifier: `F-00${drafts.length + 1}`,
    })
  }
  return {
    kind: "analysis",
    findingDrafts: drafts,
    note:
      "Model output is a DRAFT. Findings become official only after independent human validation.",
  }
}

// ---------------------------------------------------------------------------
// VALIDATION_SUPPORT — the Independent Validator gets a consistency checklist.
// ---------------------------------------------------------------------------

export interface ValidationCheck {
  kind: "validation-check"
  check: string
  expected: string
  appliesTo: string
}

export interface ValidationSupportOutput {
  kind: "validation-support"
  checks: ValidationCheck[]
}

export function generateValidationSupport(_req: NormalizedRequest, seed: number): ValidationSupportOutput {
  const checks: ValidationCheck[] = [
    {
      kind: "validation-check",
      check: "Every PROPOSED finding has at least one evidence record",
      expected: "true",
      appliesTo: "findings",
    },
    {
      kind: "validation-check",
      check: "Finding severity is consistent with its description",
      expected: "manual review",
      appliesTo: "findings",
    },
    {
      kind: "validation-check",
      check: "No finding references assets outside the authorized scope",
      expected: "true",
      appliesTo: "authorization",
    },
    {
      kind: "validation-check",
      check: "Evidence content hash matches recorded hash",
      expected: "true",
      appliesTo: "evidence",
    },
  ]
  if (seed % 3 === 0) {
    checks.push({
      kind: "validation-check",
      check: "Mission objective covers all validated findings",
      expected: "manual review",
      appliesTo: "mission",
    })
  }
  return { kind: "validation-support", checks }
}

// ---------------------------------------------------------------------------
// REPORT_DRAFT — the Reporting Specialist assembles a markdown draft.
// ---------------------------------------------------------------------------

export interface ReportDraftOutput {
  kind: "report-draft"
  markdown: string
}

export function generateReportDraft(req: NormalizedRequest, seed: number): ReportDraftOutput {
  const mission = req.prompt.slice(0, 80)
  const markdown = `# Security Review — Draft Report (SYNTHETIC)

**Mission:** ${mission}
**Classification:** SYNTHETIC — development fixture content only
**Status:** DRAFT — awaiting human approval

## 1. Scope and authorization

This draft report is generated by the Harch mock inference provider for
engineering validation. It describes a fictional engagement executed against
synthetic assets only. It must not be presented as a real customer deliverable.

## 2. Methodology

The mission followed the Harch operating methodology: authorized scope,
coordinated execution, evidence-backed findings, independent validation and
human-approved reporting.

## 3. Findings summary

Findings are recorded in the platform and validated by a human operator
before inclusion. See the mission record for the authoritative list.

## 4. Remedation direction

Draft remediation sequencing is proposed by the platform and reviewed by the
mission validator. ${seed % 2 === 0 ? "Prioritize configuration findings first." : "Prioritize high-severity findings first."}

## 5. Validation statement

This report is a machine-generated draft. It carries no professional
determination until reviewed, validated and released by an authorized human.
`
  return { kind: "report-draft", markdown }
}
