// Harch Platform — RBAC permission matrix.
// Permissions are enforced in the service layer and API routes, never by
// natural-language agent instructions.

export const PERMISSIONS = [
  "client:read",
  "client:write",
  "engagement:read",
  "engagement:write",
  "authorization:write",
  "mission:read",
  "mission:write",
  "task:run",
  "finding:read",
  "finding:propose",
  "finding:validate", // reserved for VALIDATOR / OWNER roles (independent check)
  "report:read",
  "report:write",
  "cost:read",
  "cost:write",
  "gateway:read",
  "gateway:configure", // toggling providers — OWNER only
  "audit:read",
] as const

export type Permission = (typeof PERMISSIONS)[number]

export const ROLE_PERMISSIONS: Record<string, Permission[]> = {
  OWNER: [...PERMISSIONS],
  ADMIN: [
    "client:read",
    "client:write",
    "engagement:read",
    "engagement:write",
    "authorization:write",
    "mission:read",
    "mission:write",
    "task:run",
    "finding:read",
    "finding:propose",
    "report:read",
    "report:write",
    "cost:read",
    "cost:write",
    "gateway:read",
    "audit:read",
  ],
  ANALYST: [
    "client:read",
    "engagement:read",
    "mission:read",
    "mission:write",
    "task:run",
    "finding:read",
    "finding:propose",
    "report:read",
    "cost:read",
    "gateway:read",
    "audit:read",
  ],
  VALIDATOR: [
    "client:read",
    "engagement:read",
    "mission:read",
    "task:run",
    "finding:read",
    "finding:validate",
    "report:read",
    "cost:read",
    "gateway:read",
    "audit:read",
  ],
  VIEWER: [
    "client:read",
    "engagement:read",
    "mission:read",
    "finding:read",
    "report:read",
    "cost:read",
    "gateway:read",
    "audit:read",
  ],
}

export function hasPermission(role: string, permission: Permission): boolean {
  const list = ROLE_PERMISSIONS[role]
  if (!list) return false
  return list.includes(permission)
}

/**
 * The Independent Validator must not be the author of the finding it validates
 * (separation of duties). Enforced structurally, not via prompts.
 */
export function canValidateFinding(
  validatorRole: string,
  proposedByUserId: string | null,
  validatorUserId: string,
): boolean {
  if (!hasPermission(validatorRole, "finding:validate")) return false
  // A user may not validate their own proposed finding.
  if (proposedByUserId && proposedByUserId === validatorUserId) return false
  return true
}
