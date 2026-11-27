import { NextResponse } from "next/server";
import { z } from "zod";
import { db } from "@/lib/db";

/**
 * Development-stage inbox: stores contact messages in the platform's own
 * database — no third-party processor. Basic protections: schema validation,
 * length caps, honeypot, and a simple in-memory rate limit (per IP).
 */
const ContactSchema = z.object({
  name: z.string().trim().min(1).max(120),
  email: z.string().trim().email().max(200),
  audience: z.string().trim().max(120).optional(),
  message: z.string().trim().min(1).max(5000),
  // Honeypot — must stay empty. Bots that fill "company" are dropped.
  company: z.string().max(0).optional(),
});

const hits = new Map<string, number[]>();
const WINDOW_MS = 60 * 60 * 1000;
const MAX_PER_WINDOW = 10;

function rateLimited(ip: string): boolean {
  const now = Date.now();
  const prior = (hits.get(ip) ?? []).filter((t) => now - t < WINDOW_MS);
  prior.push(now);
  hits.set(ip, prior);
  return prior.length > MAX_PER_WINDOW;
}

export async function POST(request: Request) {
  const ip =
    request.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ??
    "unknown";
  if (rateLimited(ip)) {
    return NextResponse.json({ error: "Too many requests" }, { status: 429 });
  }

  let body: unknown;
  try {
    body = await request.json();
  } catch {
    return NextResponse.json({ error: "Invalid JSON" }, { status: 400 });
  }

  const parsed = ContactSchema.safeParse(body);
  if (!parsed.success) {
    return NextResponse.json({ error: "Validation failed" }, { status: 400 });
  }

  const { name, email, audience, message } = parsed.data;

  try {
    await db.contactMessage.create({
      data: { name, email, audience: audience ?? null, message },
    });
    return NextResponse.json({ ok: true }, { status: 201 });
  } catch {
    return NextResponse.json({ error: "Storage failed" }, { status: 500 });
  }
}
