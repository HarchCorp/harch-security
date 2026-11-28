"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";

/**
 * Mission Lifecycle — the implemented mission state machine, interactive.
 * Legal transitions mirror MISSION_TRANSITIONS in src/lib/domain.ts
 * (PLANNING → EXECUTING → VALIDATION → REPORTING → COMPLETED, with a PAUSED
 * branch); illegal transitions are rejected by the service layer and tested.
 */
const STATES = [
  "PLANNING",
  "EXECUTING",
  "VALIDATION",
  "REPORTING",
  "COMPLETED",
] as const;
const SEQ: Array<(typeof STATES)[number] | "PAUSED"> = [
  "PLANNING",
  "EXECUTING",
  "VALIDATION",
  "REPORTING",
  "COMPLETED",
  "PAUSED",
];
type State = (typeof SEQ)[number];

const LEGAL: Record<State, State[]> = {
  PLANNING: ["EXECUTING", "PAUSED"],
  EXECUTING: ["VALIDATION", "PAUSED"],
  VALIDATION: ["REPORTING", "PAUSED"],
  REPORTING: ["COMPLETED", "PAUSED"],
  COMPLETED: [],
  PAUSED: ["PLANNING"],
};

export function MissionLifecycle() {
  const t = useTranslations("capabilities.methodology");
  const [state, setState] = useState<State>("PLANNING");
  const [message, setMessage] = useState<{ kind: "ok" | "rejected"; text: string } | null>(null);

  function attempt(next: State) {
    const legal = LEGAL[state].includes(next);
    if (legal) {
      setState(next);
      setMessage({ kind: "ok", text: t("lifecycle.transitionOk", { from: state, to: next }) });
    } else {
      setMessage({
        kind: "rejected",
        text: t("lifecycle.transitionRejected", { from: state, to: next }),
      });
    }
  }

  const stateDescriptions = t.raw("lifecycle.states") as Record<
    string,
    { title: string; body: string }
  >;

  return (
    <div className="mt-12 xl:mt-16">
      {/* State rail */}
      <div className="overflow-hidden rounded-2xl border border-neutral-800 bg-neutral-950 p-6 md:p-8 lg:p-12">
        <div className="flex flex-wrap items-center gap-2" role="list" aria-label={t("lifecycle.aria")}>
          {STATES.map((s, i) => (
            <div key={s} className="flex items-center gap-2" role="listitem">
              {i > 0 && (
                <span aria-hidden="true" className="font-mono text-label text-neutral-600">
                  →
                </span>
              )}
              <span
                className={`rounded-full border px-4 py-2 font-mono text-label uppercase tracking-wider ${
                  state === s
                    ? "border-sky-500 bg-sky-500/10 text-sky-400"
                    : (STATES as readonly string[]).indexOf(state) > i
                      ? "border-emerald-500/40 text-emerald-400"
                      : "border-neutral-800 text-neutral-500"
                }`}
              >
                {s}
              </span>
            </div>
          ))}
          <span
            className={`ml-4 rounded-full border px-4 py-2 font-mono text-label uppercase tracking-wider ${
              state === "PAUSED"
                ? "border-sky-500 bg-sky-500/10 text-sky-400"
                : "border-neutral-800 text-neutral-500"
            }`}
          >
            PAUSED
          </span>
        </div>

        {/* Current state */}
        <div className="mt-8" aria-live="polite">
          <h3 className="text-h3 font-bold text-white">
            {stateDescriptions[state]?.title ?? t("lifecycle.pausedTitle")}
          </h3>
          <p className="mt-4 max-w-[760px] text-body leading-relaxed text-neutral-400">
            {stateDescriptions[state]?.body ?? t("lifecycle.pausedBody")}
          </p>
        </div>

        {/* Controls */}
        <div className="mt-8 border-t border-neutral-800 pt-8">
          <p className="font-mono text-label uppercase tracking-widest text-neutral-500">
            {t("lifecycle.tryIt")}
          </p>
          <div className="mt-4 flex flex-wrap gap-3">
            {LEGAL[state].map((next) => (
              <button
                key={next}
                onClick={() => attempt(next)}
                disabled={state === "COMPLETED"}
                className="min-h-10 border border-neutral-800 px-5 font-mono text-label uppercase tracking-wider text-neutral-300 transition-colors hover:border-neutral-500 hover:text-white disabled:border-neutral-900 disabled:text-neutral-600"
              >
                {state} → {next}
              </button>
            ))}
            <button
              onClick={() => {
                const next: State = state === "PLANNING" ? "COMPLETED" : "PLANNING";
                attempt(next);
              }}
              className="min-h-10 border border-dashed border-neutral-700 px-5 font-mono text-label uppercase tracking-wider text-neutral-400 transition-colors hover:border-neutral-500"
            >
              {t("lifecycle.tryIllegal")}
            </button>
          </div>
          {message && (
            <p
              className={`mt-6 font-mono text-caption uppercase tracking-wider ${
                message.kind === "ok" ? "text-emerald-400" : "text-neutral-400"
              }`}
              aria-live="polite"
            >
              {message.kind === "ok" ? "✓ " : "✕ "}
              {message.text}
            </p>
          )}
        </div>
      </div>
      <p className="mt-6 text-caption text-neutral-500">{t("lifecycle.footer")}</p>
    </div>
  );
}
