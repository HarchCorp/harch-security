// Harch Platform — input validation schemas (zod).
// All API mutations validate their payloads through these schemas.

import { z } from "zod"

export const loginSchema = z.object({
  email: z.string().email(),
  password: z.string().min(8, "Password must be at least 8 characters"),
})

export const clientSchema = z.object({
  name: z.string().min(2).max(120),
  code: z
    .string()
    .min(2)
    .max(16)
    .regex(/^[A-Z0-9-]+$/, "Uppercase letters, digits and dashes only"),
  sector: z.string().min(2).max(60),
  notes: z.string().max(2000).optional(),
})

export const engagementSchema = z.object({
  clientId: z.string().min(1),
  title: z.string().min(4).max(160),
  scopeSummary: z.string().min(10).max(2000),
})

export const authorizationSchema = z.object({
  engagementId: z.string().min(1),
  scope: z.string().min(10).max(1000),
  constraints: z.string().max(1000).optional(),
  dataClassification: z.enum(["SYNTHETIC", "INTERNAL", "RESTRICTED"]).default("SYNTHETIC"),
})

export const missionSchema = z.object({
  engagementId: z.string().min(1),
  title: z.string().min(4).max(160),
  objective: z.string().min(10).max(2000),
})

export const missionTransitionSchema = z.object({
  status: z.enum([
    "PLANNING",
    "EXECUTING",
    "VALIDATION",
    "REPORTING",
    "COMPLETED",
    "PAUSED",
  ]),
})

export const findingValidateSchema = z.object({
  decision: z.enum(["VALIDATED", "REJECTED"]),
  note: z.string().max(1000).optional(),
})

export const reportFinalizeSchema = z.object({
  reportId: z.string().min(1),
})

export const costRecordSchema = z.object({
  missionId: z.string().min(1),
  category: z.enum(["MODEL_USAGE", "INFRASTRUCTURE", "HUMAN_VALIDATION"]),
  description: z.string().min(3).max(500),
  amount: z.number().int().min(0).max(1_000_000),
})

export function badRequest(message: string) {
  return Response.json({ error: message }, { status: 400 })
}

export function unauthorized() {
  return Response.json({ error: "Authentication required" }, { status: 401 })
}

export function forbidden(message = "Insufficient permissions for this operation") {
  return Response.json({ error: message }, { status: 403 })
}

export function notFound(message = "Resource not found in your organization") {
  return Response.json({ error: message }, { status: 404 })
}

export function serverError(message = "Internal error") {
  return Response.json({ error: message }, { status: 500 })
}
