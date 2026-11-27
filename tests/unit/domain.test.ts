// Harch Platform — unit tests for domain rules, RBAC and gateway fixtures.
// These tests do not touch the database.

import { describe, it, expect } from "vitest"
import {
  canTransitionMission,
  MISSION_TRANSITIONS,
  type MissionStatus,
} from "@/lib/domain"
import { hasPermission, canValidateFinding } from "@/lib/rbac"
import { generatePlanning, generateAnalysis, generateReportDraft, generateValidationSupport } from "@/server/gateway/fixtures"
import { verifyPassword, hashPassword, sha256 } from "@/lib/password"
import type { NormalizedRequest } from "@/server/gateway/types"

const req = (over: Partial<NormalizedRequest> = {}): NormalizedRequest => ({
  modelKey: "mock/general",
  purpose: "PLANNING",
  agentRole: "coordinator",
  prompt: "Fixture objective for synthetic mission",
  dataClassification: "SYNTHETIC",
  maxOutputTokens: 2048,
  timeoutMs: 30000,
  ...over,
})

describe("mission state machine", () => {
  it("follows only allowed transitions", () => {
    expect(canTransitionMission("PLANNING", "EXECUTING")).toBe(true)
    expect(canTransitionMission("EXECUTING", "VALIDATION")).toBe(true)
    expect(canTransitionMission("VALIDATION", "REPORTING")).toBe(true)
    expect(canTransitionMission("REPORTING", "COMPLETED")).toBe(true)
    expect(canTransitionMission("PLANNING", "COMPLETED")).toBe(false)
    expect(canTransitionMission("EXECUTING", "COMPLETED")).toBe(false)
    expect(canTransitionMission("COMPLETED", "PLANNING")).toBe(false)
  })

  it("defines PAUSED as the recovery path from every active state", () => {
    for (const [from, targets] of Object.entries(MISSION_TRANSITIONS) as Array<[MissionStatus, MissionStatus[]]>) {
      if (from === "COMPLETED") expect(targets).toEqual([])
      else if (from === "PAUSED") continue // PAUSED resumes; it does not self-loop
      else expect(targets).toContain("PAUSED")
    }
  })
})

describe("RBAC matrix", () => {
  it("gives OWNER every permission", () => {
    expect(hasPermission("OWNER", "gateway:configure")).toBe(true)
    expect(hasPermission("OWNER", "finding:validate")).toBe(true)
  })
  it("denies ANALYST validation and gateway configuration", () => {
    expect(hasPermission("ANALYST", "finding:validate")).toBe(false)
    expect(hasPermission("ANALYST", "gateway:configure")).toBe(false)
  })
  it("restricts VIEWER to read-only", () => {
    expect(hasPermission("VIEWER", "client:read")).toBe(true)
    expect(hasPermission("VIEWER", "mission:write")).toBe(false)
    expect(hasPermission("VIEWER", "task:run")).toBe(false)
  })
  it("blocks unknown roles entirely", () => {
    expect(hasPermission("SUPERUSER", "mission:write")).toBe(false)
  })
})

describe("separation of duties", () => {
  it("prevents self-validation of own findings", () => {
    expect(canValidateFinding("VALIDATOR", "user-a", "user-a")).toBe(false)
    expect(canValidateFinding("VALIDATOR", "user-a", "user-b")).toBe(true)
    expect(canValidateFinding("VALIDATOR", null, "user-a")).toBe(true)
  })
  it("prevents non-validators from validating", () => {
    expect(canValidateFinding("ANALYST", "user-a", "user-b")).toBe(false)
    expect(canValidateFinding("OWNER", "user-a", "user-b")).toBe(true)
  })
})

describe("password utilities", () => {
  it("hashes and verifies", () => {
    const stored = hashPassword("HarchDev2026!")
    expect(verifyPassword("HarchDev2026!", stored)).toBe(true)
    expect(verifyPassword("wrong-password", stored)).toBe(false)
  })
  it("produces stable content hashes", () => {
    expect(sha256("abc")).toHaveLength(64)
    expect(sha256("abc")).toBe(sha256("abc"))
    expect(sha256("abc")).not.toBe(sha256("abd"))
  })
})

describe("mock fixture generation", () => {
  it("planning yields at least 3 steps with valid roles", () => {
    const plan = generatePlanning(req({ purpose: "PLANNING" }), 42)
    expect(plan.steps.length).toBeGreaterThanOrEqual(3)
    for (const step of plan.steps) {
      expect(["coordinator", "analyst", "validator", "reporter"]).toContain(step.agentRole)
    }
  })
  it("analysis yields draft findings marked as machine output", () => {
    const analysis = generateAnalysis(req({ purpose: "ANALYSIS", agentRole: "analyst" }), 7)
    expect(analysis.findingDrafts.length).toBeGreaterThanOrEqual(3)
    expect(analysis.note).toMatch(/DRAFT/i)
    for (const draft of analysis.findingDrafts) {
      expect(["INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"]).toContain(draft.severity)
      expect(draft.description).toMatch(/fixture|synthetic|fictional/i)
    }
  })
  it("validation support yields at least 3 checks", () => {
    const support = generateValidationSupport(req({ purpose: "VALIDATION_SUPPORT", agentRole: "validator" }), 3)
    expect(support.checks.length).toBeGreaterThanOrEqual(3)
  })
  it("report draft contains an explicit human-approval statement", () => {
    const draft = generateReportDraft(req({ purpose: "REPORT_DRAFT", agentRole: "reporter" }), 1)
    expect(draft.markdown).toMatch(/DRAFT/i)
    expect(draft.markdown).toMatch(/human/i)
    expect(draft.markdown.length).toBeGreaterThan(50)
  })
})
