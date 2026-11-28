// Harch Platform — password hashing utilities (no Next.js imports so the seed
// script and tests can reuse them).

import { createHash, randomBytes, scryptSync, timingSafeEqual } from "node:crypto"

export function hashPassword(password: string): string {
  const salt = randomBytes(16).toString("hex")
  const derived = scryptSync(password, salt, 64).toString("hex")
  return `scrypt:${salt}:${derived}`
}

export function verifyPassword(password: string, stored: string): boolean {
  const parts = stored.split(":")
  if (parts.length !== 3 || parts[0] !== "scrypt") return false
  const [, salt, expected] = parts
  const derived = scryptSync(password, salt, 64).toString("hex")
  const a = Buffer.from(derived, "hex")
  const b = Buffer.from(expected, "hex")
  return a.length === b.length && timingSafeEqual(a, b)
}

export function sha256(content: string): string {
  return createHash("sha256").update(content).digest("hex")
}
