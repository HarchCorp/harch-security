"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";

/**
 * Development-stage inbox: posts to the platform's own /api/contact route,
 * which stores the message in the platform database. No third-party
 * processor, no newsletter — stated on the page.
 */
export function ContactForm() {
  const t = useTranslations("contact.form");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState("");
  const [audience, setAudience] = useState("");
  const [state, setState] = useState<"idle" | "sending" | "success" | "error" | "invalid">("idle");

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!name.trim() || !message.trim() || !/^\S+@\S+\.\S+$/.test(email)) {
      setState("invalid");
      return;
    }
    setState("sending");
    try {
      const res = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, message, audience }),
      });
      setState(res.ok ? "success" : "error");
      if (res.ok) {
        setName("");
        setEmail("");
        setMessage("");
        setAudience("");
      }
    } catch {
      setState("error");
    }
  }

  const input =
    "w-full rounded-lg border border-neutral-200 bg-white px-4 py-3 text-body text-neutral-950 placeholder:text-neutral-400 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950";

  return (
    <form onSubmit={onSubmit} className="rounded-2xl border border-neutral-200 bg-white p-8">
      <h3 className="text-body-lg xl:text-subtitle font-bold text-neutral-950">{t("title")}</h3>
      <p className="mt-3 text-caption leading-relaxed text-neutral-500">{t("note")}</p>

      <div className="mt-8 grid gap-6 md:grid-cols-2">
        <div>
          <label htmlFor="contact-name" className="mb-2 block font-mono text-label uppercase tracking-widest text-neutral-500">
            {t("name")}
          </label>
          <input
            id="contact-name"
            className={input}
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder={t("namePlaceholder")}
            autoComplete="name"
            required
          />
        </div>
        <div>
          <label htmlFor="contact-email" className="mb-2 block font-mono text-label uppercase tracking-widest text-neutral-500">
            {t("email")}
          </label>
          <input
            id="contact-email"
            type="email"
            className={input}
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            placeholder={t("emailPlaceholder")}
            autoComplete="email"
            required
          />
        </div>
      </div>

      <div className="mt-6">
        <label htmlFor="contact-audience" className="mb-2 block font-mono text-label uppercase tracking-widest text-neutral-500">
          {t("audience")}
        </label>
        <select
          id="contact-audience"
          className={input}
          value={audience}
          onChange={(e) => setAudience(e.target.value)}
        >
          <option value="">—</option>
          {(t.raw("audienceOptions") as string[]).map((opt) => (
            <option key={opt} value={opt}>
              {opt}
            </option>
          ))}
        </select>
      </div>

      <div className="mt-6">
        <label htmlFor="contact-message" className="mb-2 block font-mono text-label uppercase tracking-widest text-neutral-500">
          {t("message")}
        </label>
        <textarea
          id="contact-message"
          rows={6}
          className={input}
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder={t("messagePlaceholder")}
          required
        />
      </div>

      <div className="mt-8 flex flex-wrap items-center gap-6">
        <button
          type="submit"
          disabled={state === "sending" || state === "success"}
          className="inline-flex min-h-12 items-center justify-center gap-2 bg-emerald-500 px-8 text-caption font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400 disabled:opacity-50"
        >
          {state === "sending" ? t("sending") : t("submit")}
        </button>
        <p aria-live="polite" className="text-caption">
          {state === "success" && <span className="font-mono uppercase tracking-wider text-emerald-700">✓ {t("success")}</span>}
          {state === "error" && <span className="text-neutral-600">{t("error")}</span>}
          {state === "invalid" && <span className="text-neutral-600">{t("validation")}</span>}
        </p>
      </div>

      <p className="mt-8 border-t border-neutral-200 pt-6 text-label leading-relaxed text-neutral-500">
        {t("privacy")}
      </p>
    </form>
  );
}
