"use client";

import { useRef, useState, type FormEvent } from "react";
import { Btn, Chip } from "@/components/ui";
import { SITE } from "@/lib/site";

const TOPICS = [
  ["pilot", "Request pilot access"],
  ["demo", "Book a walkthrough"],
  ["incident", "Security incident"],
  ["partner", "Partnership"],
  ["question", "A question"],
];

const SIZES = [
  ["1-9", "1–9"],
  ["10-49", "10–49"],
  ["50-249", "50–249"],
  ["250+", "250+"],
  ["unknown", "Rather not say"],
];

const inputCls =
  "w-full bg-paper border border-hairline-2 rounded-[2px] px-4 py-3 text-[0.9375rem] text-ink placeholder:text-ink-3/70 focus:outline-none focus:border-ink transition-colors";

/* chantier 141 — selects styled to the system: appearance-none + inline mono
   chevron, matching the bordered input grammar (no native OS chrome) */
const selectCls =
  inputCls + " select-h appearance-none pr-10 font-mono text-[0.875rem] cursor-pointer";

const labelCls = "block kicker mb-2.5";

export function ContactForm() {
  const startedAt = useRef(Date.now());
  const [state, setState] = useState<"idle" | "sending" | "done" | "error">("idle");
  const [result, setResult] = useState<{ reference: string; note: string } | null>(null);
  const [error, setError] = useState("");

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setState("sending");
    setError("");
    const form = new FormData(e.currentTarget);
    const payload = {
      name: form.get("name"),
      email: form.get("email"),
      company: form.get("company"),
      topic: form.get("topic"),
      size: form.get("size"),
      message: form.get("message"),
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
      <div className="panel-raised p-8 lg:p-10">
        <Chip tone="proof" className="mb-5">received</Chip>
        <p className="font-display text-[1.375rem] text-ink">Thank you — it landed.</p>
        <p className="mt-3 text-body muted-2 leading-relaxed max-w-md">
          Your tracking reference is{" "}
          <span className="font-mono text-[0.875rem] text-ink">{result.reference}</span>. Quote it
          in any email. {result.note}
        </p>
        <p className="mt-5 text-small muted-2 leading-relaxed">
          In a hurry? Write directly to{" "}
          <a href={`mailto:${SITE.email}`} className="link-h">
            {SITE.email}
          </a>{" "}
          — the founder reads everything.
        </p>
      </div>
    );
  }

  return (
    <form onSubmit={onSubmit} className="panel p-6 lg:p-9" noValidate={false}>
      <div className="grid sm:grid-cols-2 gap-5">
        <div>
          <label htmlFor="name" className={labelCls}>Name *</label>
          <input id="name" name="name" required maxLength={200} className={inputCls} autoComplete="name" />
        </div>
        <div>
          <label htmlFor="email" className={labelCls}>Work email *</label>
          <input id="email" name="email" type="email" required maxLength={254} className={inputCls} autoComplete="email" />
        </div>
        <div>
          <label htmlFor="company" className={labelCls}>Company</label>
          <input id="company" name="company" maxLength={200} className={inputCls} autoComplete="organization" />
        </div>
        <div>
          <label htmlFor="size" className={labelCls}>Team size</label>
          <select id="size" name="size" className={selectCls} defaultValue="unknown">
            {SIZES.map(([v, l]) => (
              <option key={v} value={v}>{l}</option>
            ))}
          </select>
        </div>
        <div className="sm:col-span-2">
          <label htmlFor="topic" className={labelCls}>What is this about?</label>
          <select id="topic" name="topic" className={selectCls} defaultValue="pilot">
            {TOPICS.map(([v, l]) => (
              <option key={v} value={v}>{l}</option>
            ))}
          </select>
        </div>
        <div className="sm:col-span-2">
          <label htmlFor="message" className={labelCls}>
            What should we look at? *
          </label>
          <textarea
            id="message"
            name="message"
            required
            rows={5}
            maxLength={4000}
            className={`${inputCls} resize-y`}
            placeholder="An app, an API, a repo, a cloud account — tell us what you'd want an attacker's opinion on."
          />
        </div>
      </div>

      {/* honeypot — hidden from humans, irresistible to bots */}
      <div aria-hidden="true" className="absolute -left-[9999px]">
        <label htmlFor="website">Website</label>
        <input id="website" name="website" tabIndex={-1} autoComplete="off" />
      </div>

      {state === "error" && (
        <p className="mt-5 font-mono text-[0.75rem] text-err">{error}</p>
      )}

      <div className="mt-7 flex flex-wrap items-center gap-5">
        <Btn type="submit" arrow={false} className={state === "sending" ? "opacity-60 pointer-events-none" : ""}>
          {state === "sending" ? "Sending…" : "Send"}
        </Btn>
        <p className="text-[0.8125rem] muted-2 leading-snug max-w-sm">
          Submissions carry a reference you can quote. No tracking, no newsletters, no sharing —{" "}
          <a href="/legal/privacy" className="link-h">the policy is short and honest</a>.
        </p>
      </div>
    </form>
  );
}
