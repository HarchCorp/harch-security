"use client";

/* SessionForm (chantier 144) — the demo page's own request card. The same
   defensive contract as the contact form (honeypot + time-trap, the
   /api/lead route, honest storage note), compacted to the one question a
   walkthrough actually needs: who, where, and what we should look at. */

import { useRef, useState, type FormEvent } from "react";
import { SITE } from "@/lib/site";

const inputCls =
  "w-full bg-night border border-nline-2 rounded-[2px] px-4 py-3 text-[0.9375rem] text-cream placeholder:text-cream-3/70 focus:outline-none focus:border-cream-3 transition-colors";

const labelCls = "block kicker mb-2.5";

export function SessionForm() {
  const startedAt = useRef(Date.now());
  const [state, setState] = useState<"idle" | "sending" | "done" | "error">("idle");
  const [result, setResult] = useState<{ reference: string; note: string } | null>(null);
  const [error, setError] = useState("");

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setState("sending");
    setError("");
    const form = new FormData(e.currentTarget);
    const target = String(form.get("target") ?? "").trim();
    const message = String(form.get("message") ?? "").trim();
    const payload = {
      name: form.get("name"),
      email: form.get("email"),
      company: form.get("company"),
      topic: "demo",
      size: "unknown",
      message: target ? `Target: ${target}\n${message}` : message,
      website: form.get("website"), // honeypot
      elapsed_ms: Date.now() - startedAt.current,
    };
    try {
      const res = await fetch("/api/lead", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await res.json();
      if (res.ok && data.ok) {
        setResult({ reference: data.reference, note: data.storage_note });
        setState("done");
      } else {
        setError(data.error || "Something went wrong. Email us instead — it always works.");
        setState("error");
      }
    } catch {
      setError("Network error. Email us instead — it always works.");
      setState("error");
    }
  }

  if (state === "done" && result) {
    return (
      <div className="night panel p-8 lg:p-10">
        <p className="kicker kicker-acid mb-5">received</p>
        <p className="font-display text-[1.375rem] text-cream">Thank you — it landed.</p>
        <p className="mt-3 text-body text-cream-2 leading-relaxed max-w-md">
          Your tracking reference is{" "}
          <span className="font-mono text-[0.875rem] text-cream">{result.reference}</span>. Quote it
          in any email. {result.note}
        </p>
        <p className="mt-5 text-small text-cream-2 leading-relaxed">
          In a hurry? Write directly to{" "}
          <a href={`mailto:${SITE.email}`} className="link-n">
            {SITE.email}
          </a>{" "}
          — the founder reads everything.
        </p>
      </div>
    );
  }

  return (
    <form onSubmit={onSubmit} className="night panel p-6 lg:p-9" noValidate={false}>
      <div className="grid sm:grid-cols-2 gap-5">
        <div>
          <label htmlFor="d-name" className={labelCls}>Name *</label>
          <input id="d-name" name="name" required maxLength={200} className={inputCls} autoComplete="name" />
        </div>
        <div>
          <label htmlFor="d-email" className={labelCls}>Work email *</label>
          <input id="d-email" name="email" type="email" required maxLength={254} className={inputCls} autoComplete="email" />
        </div>
        <div className="sm:col-span-2">
          <label htmlFor="d-company" className={labelCls}>Company</label>
          <input id="d-company" name="company" maxLength={200} className={inputCls} autoComplete="organization" />
        </div>
        <div className="sm:col-span-2">
          <label htmlFor="d-target" className={labelCls}>The app the walkthrough should look at</label>
          <input
            id="d-target"
            name="target"
            maxLength={200}
            className={`${inputCls} font-mono text-[0.875rem]`}
            placeholder="staging.yourapp.com — read-only, scope in writing"
          />
        </div>
        <div className="sm:col-span-2">
          <label htmlFor="d-message" className={labelCls}>What should we know? *</label>
          <textarea
            id="d-message"
            name="message"
            required
            maxLength={4000}
            rows={3}
            className={`${inputCls} resize-y`}
            placeholder="The stack, the concern, the deadline — two lines are enough."
          />
        </div>
        {/* honeypot — hidden from humans, magnetic to bots */}
        <div aria-hidden="true" className="hidden">
          <label htmlFor="d-website">Website</label>
          <input id="d-website" name="website" tabIndex={-1} autoComplete="off" />
        </div>
      </div>

      {state === "error" && (
        <p className="mt-4 font-mono text-[0.75rem] leading-relaxed text-err-n">{error}</p>
      )}

      <div className="mt-6 flex flex-wrap items-center gap-4">
        <button type="submit" disabled={state === "sending"} className="btn btn-primary group/mega">
          {state === "sending" ? "Sending…" : "Book the walkthrough"}
          <span className="btn-arrow" aria-hidden="true">→</span>
        </button>
        <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase leading-relaxed text-cream-3 max-w-[16rem]">
          No tracking, no cookies — the payload is the form&apos;s own fields
        </p>
      </div>
    </form>
  );
}
