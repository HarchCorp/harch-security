// Harch Platform — domain constants.
// SQLite (dev) cannot hold enums, so statuses are plain strings validated here
// and in zod schemas. Keep this file the single source of truth.

export const USER_ROLES = ["OWNER", "ADMIN", "ANALYST", "VALIDATOR", "VIEWER"] as const
export type UserRole = (typeof USER_ROLES)[number]

export const ENGAGEMENT_STATUS = ["DRAFT", "ACTIVE", "CLOSED"] as const
export type EngagementStatus = (typeof ENGAGEMENT_STATUS)[number]

export const DATA_CLASSIFICATIONS = ["SYNTHETIC", "INTERNAL", "RESTRICTED"] as const
export type DataClassification = (typeof DATA_CLASSIFICATIONS)[number]

export const MISSION_STATUS = [
  "PLANNING",
  "EXECUTING",
  "VALIDATION",
  "REPORTING",
  "COMPLETED",
  "PAUSED",
] as const
export type MissionStatus = (typeof MISSION_STATUS)[number]

export const TASK_STATUS = ["PENDING", "RUNNING", "DONE", "FAILED", "PAUSED"] as const
export type TaskStatus = (typeof TASK_STATUS)[number]

export const TASK_PURPOSE = [
  "PLANNING",
  "ANALYSIS",
  "VALIDATION_SUPPORT",
  "REPORT_DRAFT",
] as const
export type TaskPurpose = (typeof TASK_PURPOSE)[number]

export const AGENT_ROLES = ["coordinator", "analyst", "validator", "reporter"] as const
export type AgentRoleKey = (typeof AGENT_ROLES)[number]

export const AGENT_ROLE_LABELS: Record<AgentRoleKey, string> = {
  coordinator: "Mission Coordinator",
  analyst: "Security Analyst",
  validator: "Independent Validator",
  reporter: "Reporting Specialist",
}

export const FINDING_SEVERITY = ["INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"] as const
export type FindingSeverity = (typeof FINDING_SEVERITY)[number]

export const FINDING_STATUS = ["DRAFT", "PROPOSED", "VALIDATED", "REJECTED"] as const
export type FindingStatus = (typeof FINDING_STATUS)[number]

export const REPORT_STATUS = ["DRAFT", "FINAL"] as const
export const COST_CATEGORIES = [
  "MODEL_USAGE",
  "INFRASTRUCTURE",
  "HUMAN_VALIDATION",
] as const

// Mission state machine — allowed transitions only, enforced in services.
export const MISSION_TRANSITIONS: Record<MissionStatus, MissionStatus[]> = {
  PLANNING: ["EXECUTING", "PAUSED"],
  EXECUTING: ["VALIDATION", "PAUSED"],
  VALIDATION: ["REPORTING", "PAUSED"],
  REPORTING: ["COMPLETED", "PAUSED"],
  COMPLETED: [],
  PAUSED: ["PLANNING", "EXECUTING", "VALIDATION", "REPORTING"],
}

export function canTransitionMission(from: MissionStatus, to: MissionStatus): boolean {
  return (MISSION_TRANSITIONS[from] ?? []).includes(to)
}
