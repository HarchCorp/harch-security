"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";

/**
 * Model Gateway enforcement ladder — every model call climbs seven rungs.
 * The live demo replays the tested no-failover behavior: requesting glm/*
 * while only the mock provider is enabled ends in PAUSED, recorded against
 * glm — never rerouted (integration-tested).
 */
interface Rung {
  id: string;
  title: string;
  body: string;
}

export function GatewayLadder() {
  const t = useTranslations("platform");
  const rungs = t.raw("gateway.rungs") as Rung[];
  const [step, setStep] = useState(0); // 0 idle; 1..rungs checked; rungs+1 = decision
  const [decision, setDecision] = useState<"idle" | "allowed" | "paused">("idle");
  const total = rungs.length;
  const done = step >= total;
  const final = step === total + 1;

  function run() {
    setStep(0);
    setDecision("idle");
    let i = 1;
    const tick = () => {
      setStep(i);
      i += 1;
      if (i <= total) {
        window.setTimeout(tick, 320);
      } else {
        // provider decision: glm requested, mock only → PAUSED
        setStep(total + 1);
        setDecision("paused");
      }
    };
    window.setTimeout(tick, 320);
  }

  function reset() {
    setStep(0);
    setDecision("idle");
  }

  const checkedCount = Math.min(step, total);

  return (
    <div className="mt-12 xl:mt-16">
      <div className="overflow-hidden rounded-2xl border border-neutral-800 bg-neutral-950">
        <div className="flex items-center justify-between border-b border-neutral-800 px-6 py-4">
          <span className="font-mono text-label uppercase tracking-widest text-neutral-500">
            harch://gateway/evaluate
          </span>
          <span className="font-mono text-label uppercase tracking-wider text-neutral-400">
            {t("gateway.demoTag")}
          </span>
        </div>
        <div className="p-6 md:p-8 lg:p-12">
          <ol className="space-y-0">
            {rungs.map((rung, i) => {
              const checked = i < checkedCount;
              const isBlocker = decision === "paused" && i === 1 && final;
              return (
                <li key={rung.id} className="relative flex gap-6 pb-8 last:pb-0">
                  {/* rail */}
                  <div className="flex flex-col items-center" aria-hidden="true">
                    <span
                      className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-full border font-mono text-label ${
                        checked
                          ? isBlocker
                            ? "border-sky-500 bg-sky-500/10 text-sky-400"
                            : "border-emerald-500/40 text-emerald-400"
                          : "border-neutral-800 text-neutral-600"
                      }`}
                    >
                      {checked ? (isBlocker ? "✕" : "✓") : String(i + 1).padStart(2, "0")}
                    </span>
                    {i < rungs.length - 1 && (
                      <span
                        className={`mt-2 w-px flex-1 ${
                          i + 1 < checkedCount ? "bg-emerald-500/40" : "bg-neutral-800"
                        }`}
                      />
                    )}
                  </div>
                  <div className="min-w-0 pb-2">
                    <p
                      className={`font-mono text-label uppercase tracking-widest ${
                        checked ? (isBlocker ? "text-sky-400" : "text-emerald-400") : "text-neutral-500"
                      }`}
                    >
                      {rung.id}
                    </p>
                    <p className="mt-2 text-body-lg font-bold text-white">{rung.title}</p>
                    <p className="mt-2 max-w-[760px] text-caption leading-relaxed text-neutral-400">
                      {rung.body}
                    </p>
                    {isBlocker && (
                      <p className="mt-4 inline-flex rounded-full border border-sky-500/40 px-4 py-2 font-mono text-label uppercase tracking-wider text-sky-400">
                        {t("gateway.pausedStatus")}
                      </p>
                    )}
                  </div>
                </li>
              );
            })}
          </ol>

          {final && (
            <div className="mt-8 border-t border-neutral-800 pt-8" aria-live="polite">
              <p className="font-mono text-caption leading-relaxed text-neutral-300">
                {decision === "paused" ? t("gateway.pausedDecision") : t("gateway.allowedDecision")}
              </p>
              <p className="mt-2 font-mono text-label uppercase tracking-wider text-neutral-500">
                {t("gateway.recordedLine")}
              </p>
            </div>
          )}

          <div className="mt-8 flex flex-wrap gap-4">
            <button
              onClick={run}
              disabled={step > 0 && !final}
              className="min-h-12 border border-sky-500 bg-sky-500/10 px-6 text-caption font-semibold uppercase tracking-wider text-sky-400 transition-colors hover:bg-sky-500/20 disabled:opacity-40"
            >
              {t("gateway.runRequest")}
            </button>
            {final && (
              <button
                onClick={reset}
                className="min-h-12 border border-neutral-800 px-6 text-caption font-semibold uppercase tracking-wider text-neutral-400 transition-colors hover:border-neutral-600 hover:text-neutral-200"
              >
                {t("gateway.reset")}
              </button>
            )}
          </div>
        </div>
      </div>
      <p className="mt-6 text-caption text-neutral-500">{t("gateway.footer")}</p>
    </div>
  );
}
