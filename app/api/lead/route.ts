import { NextResponse } from "next/server";

/*
 * Harch lead intake — ported from the original api/lead.py (Chantier 37).
 * Defensive only, privacy-first: the payload is the form's own fields,
 * nothing else. No IP logging, no fingerprinting, no cookies.
 *
 * Storage modes (first available wins, reported honestly in the response):
 *   1. "blob"    — Vercel Blob when BLOB_READ_WRITE_TOKEN is configured.
 *   2. "logged"  — the submission JSON is written to function logs
 *                  (retained by the platform). Not a durable database —
 *                  a hold-open until Blob is configured.
 *
 * Anti-spam: honeypot field must be empty; time-trap (form fill < 2.5s)
 * is rejected; payload and per-field caps; email shape check.
 */

const MAX_BODY = 8 * 1024;
const MAX_FIELD = 500;
const MAX_MSG = 4000;
const MIN_FORM_MS = 2500;

const ALLOWED_TOPICS = new Set(["pilot", "demo", "incident", "partner", "question"]);
const ALLOWED_SIZES = new Set(["1-9", "10-49", "50-249", "250+", "unknown"]);

function fieldOk(v: unknown, cap: number): v is string {
  return typeof v === "string" && v.length > 0 && v.length <= cap;
}

function emailOk(v: unknown): v is string {
  if (typeof v !== "string" || v.length > 254) return false;
  return (
    v.includes("@") &&
    v.split("@").pop()!.includes(".") &&
    !/[\s\t\n\r]/.test(v)
  );
}

export async function POST(req: Request) {
  let body: unknown;
  try {
    const raw = await req.text();
    if (raw.length > MAX_BODY) {
      return NextResponse.json({ ok: false, error: "Payload too large." }, { status: 413 });
    }
    body = JSON.parse(raw);
  } catch {
    return NextResponse.json({ ok: false, error: "Malformed request." }, { status: 400 });
  }

  if (typeof body !== "object" || body === null) {
    return NextResponse.json({ ok: false, error: "Malformed request." }, { status: 400 });
  }
  const d = body as Record<string, unknown>;

  // honeypot — bots fill every field they see
  if (d.website !== undefined && d.website !== "") {
    return NextResponse.json({ ok: false, error: "Rejected." }, { status: 400 });
  }
  // time-trap — faster than any human can honestly fill the form
  const elapsed = Number(d.elapsed_ms);
  if (!Number.isFinite(elapsed) || elapsed < MIN_FORM_MS) {
    return NextResponse.json({ ok: false, error: "Please fill the form like a human — try again." }, { status: 400 });
  }

  if (!fieldOk(d.name, MAX_FIELD) || !emailOk(d.email) || !fieldOk(d.message, MAX_MSG)) {
    return NextResponse.json({ ok: false, error: "Name, a valid work email, and a message are required." }, { status: 400 });
  }

  const topic = ALLOWED_TOPICS.has(String(d.topic)) ? String(d.topic) : "question";
  const size = ALLOWED_SIZES.has(String(d.size)) ? String(d.size) : "unknown";
  const company = fieldOk(d.company, MAX_FIELD) ? d.company : "";

  const reference = "HR-" + new Date().toISOString().slice(0, 10).replaceAll("-", "") + "-" +
    Math.random().toString(36).slice(2, 8).toUpperCase();

  const record = {
    reference,
    received_at: new Date().toISOString(),
    name: d.name,
    email: d.email,
    company,
    topic,
    size,
    message: d.message,
  };

  let storageMode = "logged";
  const blobToken = process.env.BLOB_READ_WRITE_TOKEN;
  if (blobToken) {
    try {
      const { put } = await import("@vercel/blob");
      await put(`leads/${record.received_at}-${reference}.json`, JSON.stringify(record, null, 2), {
        access: "private",
        addRandomSuffix: false,
        token: blobToken,
      });
      storageMode = "blob";
    } catch {
      storageMode = "logged";
    }
  }

  // The durable hold-open: function logs retain this line even without Blob.
  console.log("[lead]", JSON.stringify(record));

  return NextResponse.json({
    ok: true,
    reference,
    storage: storageMode,
    storage_note:
      storageMode === "blob"
        ? "Stored durably in the Harch lead store."
        : "Recorded in the submission log. For guaranteed delivery, also email amine@harchcorp.com.",
  });
}
