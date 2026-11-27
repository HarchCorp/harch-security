"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";

/**
 * Evidence & Validation Explorer — follows one synthetic finding from
 * proposal to report line: hash at creation, human decision, separation of
 * duties, and the blocked-finalization rule (implemented + tested).
 */
export function EvidenceTimeline() {
  const t = useTranslations("platform");
  const steps = t.raw("evidence.steps") as Array<{
    id: string;
    key: string;
    title: string;
    body: string;
  }>;

  const [validated, setValidated] = useState(false);
  const [finalized, setFinalized] = useState(false);
  const [blocked, setBlocked] = useState(false);

  function attemptFinalize() {
    if (validated) {
      setFinalized(true);
      setBlocked(false);
    } else {
      setBlocked(true);
      setFinalized(false);
    }
  }

  const doneCount = validated ? 3 : 2;

  return (
    <div className="mt-12 xl:mt-16">
      <div className="overflow-hidden rounded-2xl border border-neutral-800 bg-neutral-950 p-6 md:p-8 lg:p-12">
        <div className="flex items-center justify-between border-b border-neutral-800 pb-6">
          <span className="font-mono text-label uppercase tracking-widest text-neutral-500">
            harch://missions/evidence
          </span>
          <span className="font-mono text-label uppercase tracking-wider text-emerald-500">
            finding F-001 · synthetic
          </span>
        </div>

        {/* Timeline */}
        <ol className="relative mt-8 space-y-8" aria-label={t("evidence.aria")}>
          {steps.map((step, i) => {
            const done = i < doneCount || (validated && i < steps.length - 1);
            const isGate = step.id === "validation";
            const isLast = i === steps.length - 1;
            const gateActive = isGate && !validated;
            const lastDone = isLast && finalized;
            return (
              <li key={step.id} className="relative flex gap-6 pl-1">
                <div className="flex flex-col items-center" aria-hidden="true">
                  <span
                    className={`mt-1 h-2.5 w-2.5 rounded-full border ${
                      done || lastDone
                        ? isGate
                          ? "border-sky-400 bg-sky-400"
                          : "border-emerald-400 bg-emerald-400"
                        : gateActive
                          ? "border-sky-500 bg-transparent"
                          : "border-neutral-600 bg-transparent"
                    }`}
                  />
                  {i < steps.length - 1 && (
                    <span
                      className={`mt-2 w-px flex-1 ${done ? "bg-emerald-500/40" : "bg-neutral-800"}`}
                      style={{ minHeight: 24 }}
                    />
                  )}
                </div>
                <div className="min-w-0">
                  <p
                    className={`font-mono text-label uppercase tracking-widest ${
                      done || lastDone ? "text-neutral-400" : "text-neutral-500"
                    }`}
                  >
                    {step.key}
                  </p>
                  <p className="mt-1 text-body-lg font-bold text-white">{step.title}</p>
                  <p className="mt-2 max-w-[760px] text-caption leading-relaxed text-neutral-400">
                    {step.body}
                  </p>
                  {isGate && !validated && (
                    <button
                      onClick={() => setValidated(true)}
                      className="mt-4 min-h-10 border border-sky-500 bg-sky-500/10 px-5 font-mono text-label uppercase tracking-wider text-sky-400 transition-colors hover:bg-sky-500/20"
                    >
                      {t("evidence.validateAction")}
                    </button>
                  )}
                  {isGate && validated && (
                    <p className="mt-3 font-mono text-caption uppercase tracking-wider text-emerald-400">
                      ✓ {t("evidence.validatedBy")} · {t("evidence.sodCheck")}
                    </p>
                  )}
                </div>
              </li>
            );
          })}
        </ol>

        {/* Finalization control */}
        <div className="mt-8 border-t border-neutral-800 pt-8">
          {!finalized ? (
            <button
              onClick={attemptFinalize}
              className="min-h-12 border border-neutral-800 px-6 text-caption font-semibold uppercase tracking-wider text-neutral-300 transition-colors hover:border-neutral-500 hover:text-white"
            >
              {t("evidence.finalizeAction")}
            </button>
          ) : (
            <p className="font-mono text-caption uppercase tracking-wider text-emerald-400">
              ✓ {t("evidence.finalizedLine")}
            </p>
          )}
          {blocked && (
            <p className="mt-4 font-mono text-caption uppercase tracking-wider text-neutral-400" aria-live="polite">
              ✕ {t("evidence.blockedLine")}
            </p>
          )}
        </div>
      </div>
      <p className="mt-6 text-caption text-neutral-500">{t("evidence.footer")}</p>
    </div>
  );
}
