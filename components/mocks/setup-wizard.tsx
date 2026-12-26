"use client";

/* SetupWizard (chantier 129) — the operable run-scoping window.
   Four steps the visitor can actually walk: Target (pick domains from the
   verified list), Access (how the agent signs in), Rules (the harness box),
   Check (the written authorization summary). Next validates per step —
   the same flow the shipped product enforces, none of it a PDF.
   Illustrative; Meridian is a fictional target. */

import { useState } from "react";
import { Corners } from "@/components/fx/corners";

const STEPS = [
  { id: "target", label: "Target" },
  { id: "access", label: "Access" },
  { id: "rules", label: "Rules" },
  { id: "check", label: "Check" },
] as const;

const DOMAINS = [
  { host: "checkout.meridian.shop", note: "swept today", state: "ok", meta: "tested 2h ago" },
  { host: "api.meridian.shop", note: "swept once", state: "ok", meta: "tested 1d ago" },
  { host: "staging.meridian.shop", note: "import summary", state: "warn", meta: "never tested" },
  { host: "internal.meridian.shop", note: "out of scope", state: "off", meta: "not authorized" },
] as const;

export function SetupWizard({ className = "" }: { className?: string }) {
  const [step, setStep] = useState(0);
  const [picked, setPicked] = useState<string[]>(["checkout.meridian.shop"]);

  const toggle = (host: string, state: string) => {
    if (state === "off") return;
    setPicked((p) => (p.includes(host) ? p.filter((h) => h !== host) : [...p, host]));
  };

  const canNext =
    step === 0 ? picked.length > 0 : step === 1 ? true : step === 2 ? true : false;

  return (
    <div
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
      } as React.CSSProperties}
    >
      <Corners />
      {/* window chrome */}
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2 truncate">New run <span className="text-cream-3">· meridian</span></p>
        <span className="font-mono text-[0.5625rem] text-cream-3 shrink-0">step {step + 1} / 4</span>
      </div>

      {/* stepper */}
      <div className="px-4 sm:px-5 pt-4 flex items-center gap-1.5" aria-hidden="true">
        {STEPS.map((s, i) => (
          <div key={s.id} className="flex items-center gap-1.5 min-w-0">
            <span
              className="sdot"
              data-s={i < step ? "done" : i === step ? "live" : "todo"}
            />
            <span className={`font-mono text-[0.5625rem] uppercase tracking-[0.08em] hidden sm:inline ${
              i === step ? "text-cream" : i < step ? "text-cream-2" : "text-cream-3/60"
            }`}>{s.label}</span>
            {i < STEPS.length - 1 && <span className={`w-4 sm:w-7 border-t ${i < step ? "border-acid-night/60" : "border-nline"}`} />}
          </div>
        ))}
      </div>

      {/* body */}
      <div className="px-4 sm:px-5 py-4 min-h-[218px]">
        {step === 0 && (
          <div className="mpanel" key="s0">
            <p className="font-display text-[1rem] text-cream">What should Harch test?</p>
            <p className="mt-1 font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
              Pick from the verified domains — what Harch knows going in decides how it attacks.
            </p>
            <div className="mt-3 border border-nline rounded-[3px] overflow-hidden font-mono text-[0.625rem]">
              {DOMAINS.map((d, i) => (
                <button
                  key={d.host}
                  type="button"
                  onClick={() => toggle(d.host, d.state)}
                  aria-pressed={picked.includes(d.host)}
                  disabled={d.state === "off"}
                  className={`w-full flex items-center gap-2.5 px-3 py-2 text-left transition-colors ${
                    i > 0 ? "border-t border-nline" : ""
                  } ${d.state === "off" ? "opacity-40 cursor-not-allowed" : "hover:bg-night-3"} ${
                    picked.includes(d.host) ? "bg-night-3" : "bg-night-2"
                  }`}
                >
                  <span className={`w-1.5 h-1.5 rounded-full shrink-0 ${
                    d.state === "ok" ? "bg-ok-n" : d.state === "warn" ? "bg-warn-n" : "bg-cream-3/50"
                  }`} />
                  <span className="min-w-0 flex-1">
                    <span className="block text-cream-2 truncate">{d.host}</span>
                    <span className="block text-cream-3/80 mt-0.5">{d.note}</span>
                  </span>
                  <span className="shrink-0 text-cream-3/70">{d.meta}</span>
                  <span className={`shrink-0 w-3.5 h-3.5 rounded-[2px] border grid place-items-center ${
                    picked.includes(d.host) ? "border-acid-night bg-acid-night/15" : "border-nline-2"
                  }`}>
                    {picked.includes(d.host) && <i className="w-1.5 h-1.5 bg-acid-night" />}
                  </span>
                </button>
              ))}
            </div>
            <p className="mt-2 font-mono text-[0.5625rem] text-cream-3">
              {picked.length > 0 ? `${String(picked.length).padStart(2, "0")} host${picked.length > 1 ? "s" : ""} in scope` : "pick at least one host"}
            </p>
          </div>
        )}

        {step === 1 && (
          <div className="mpanel" key="s1">
            <p className="font-display text-[1rem] text-cream">How does the agent sign in?</p>
            <p className="mt-1 font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
              Staging credentials stay vaulted; production runs stay credential-free by default.
            </p>
            <div className="mt-3 flex flex-col gap-2">
              {[
                { t: "Vaulted test account", d: "signup, reset, upload, checkout — walked like a user", on: true },
                { t: "Read-only seed session", d: "the agent builds its own accounts; none touched", on: false },
                { t: "Credential-free (production default)", d: "unauthenticated surface only", on: false },
              ].map((o, i) => (
                <div key={o.t} className={`border rounded-[3px] px-3.5 py-2.5 ${i === 0 ? "border-acid-night/50 bg-acid-night/5" : "border-nline bg-night-2"}`}>
                  <p className="flex items-center gap-2 font-mono text-[0.6875rem] text-cream-2">
                    <span className={`w-1.5 h-1.5 rounded-full ${i === 0 ? "bg-acid-night" : "bg-cream-3/50"}`} />
                    {o.t}
                  </p>
                  <p className="mt-1 font-mono text-[0.5625rem] text-cream-3 pl-3.5">{o.d}</p>
                </div>
              ))}
            </div>
          </div>
        )}

        {step === 2 && (
          <div className="mpanel" key="s2">
            <p className="font-display text-[1rem] text-cream">Draw the box the harness enforces.</p>
            <p className="mt-1 font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
              Rate ceilings and stop conditions are enforced by the run harness — not by goodwill.
            </p>
            <pre className="mt-3 code-block !bg-night !text-[0.6875rem] !p-3.5">{`rate ceiling    60 req/min per host
forbidden       destructive actions
stop            on scope breach · on kill switch
evidence        every request recorded with its response`}</pre>
            <p className="mt-2.5 font-mono text-[0.5625rem] text-ok-n flex items-center gap-1.5">
              <i className="w-1.5 h-1.5 rounded-full bg-ok-n" aria-hidden="true" /> kill switch armed — one click ends any run
            </p>
          </div>
        )}

        {step === 3 && (
          <div className="mpanel" key="s3">
            <p className="font-display text-[1rem] text-cream">Authorization, in writing.</p>
            <p className="mt-1 font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
              Nothing fires until this is countersigned. The first probe waits for the signature.
            </p>
            <div className="mt-3 border border-nline rounded-[3px] overflow-hidden font-mono text-[0.625rem]">
              {[
                ["scope", picked.length > 0 ? picked.join(" · ") : "—"],
                ["window", "2027-02-14 → 2027-02-21"],
                ["credential", "vaulted test account"],
                ["box", "60 req/min · no destructive actions"],
                ["status", "awaiting countersignature"],
              ].map(([k, v], i) => (
                <p key={k} className={`flex gap-3 px-3 py-2 ${i > 0 ? "border-t border-nline" : ""} bg-night-2`}>
                  <span className="w-20 shrink-0 text-cream-3 uppercase tracking-[0.08em]">{k}</span>
                  <span className="text-cream-2 truncate">{v}</span>
                </p>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* footer nav */}
      <div className="flex items-center justify-between gap-3 px-4 sm:px-5 py-3 border-t border-nline bg-night">
        <button
          type="button"
          onClick={() => setStep((s) => Math.max(0, s - 1))}
          disabled={step === 0}
          className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-3 disabled:opacity-35"
        >
          ← Back
        </button>
        {step < 3 ? (
          <button
            type="button"
            onClick={() => canNext && setStep((s) => s + 1)}
            disabled={!canNext}
            className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-3 disabled:opacity-35"
          >
            Next: {STEPS[step + 1].label} →
          </button>
        ) : (
          <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-3 pointer-events-none">
            Send for countersignature
          </span>
        )}
      </div>
      <p className="px-4 pb-2.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
        Illustrative — Meridian is a fictional target
      </p>
    </div>
  );
}
