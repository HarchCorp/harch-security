"use client";

import { useRef, useState } from "react";
import { useTranslations } from "next-intl";
import { motion, useReducedMotion } from "framer-motion";

/**
 * The mandated Tesla-style interactive stage: three buttons switch one large
 * screen (brand DNA). Content = real platform facts per pipeline phase pair.
 * ARIA tabs pattern with roving focus, arrow keys and a progress bar.
 */
interface StageLine {
  key: string;
  value: string;
}
interface Stage {
  label: string;
  title: string;
  lines: StageLine[];
  note: string;
}

export function MissionStage({ namespace = "platform" }: { namespace?: string }) {
  const t = useTranslations(namespace);
  const stages = t.raw("stage.stages") as Stage[];
  const [active, setActive] = useState(0);
  const reducedMotion = useReducedMotion();
  const stage = stages[active];
  const buttonsRef = useRef<Array<HTMLButtonElement | null>>([]);

  function onTabKeyDown(e: React.KeyboardEvent, index: number) {
    if (e.key === "ArrowRight") {
      e.preventDefault();
      const next = (index + 1) % stages.length;
      setActive(next);
      buttonsRef.current[next]?.focus();
    } else if (e.key === "ArrowLeft") {
      e.preventDefault();
      const prev = (index - 1 + stages.length) % stages.length;
      setActive(prev);
      buttonsRef.current[prev]?.focus();
    } else if (e.key === "Home") {
      setActive(0);
      buttonsRef.current[0]?.focus();
    } else if (e.key === "End") {
      setActive(stages.length - 1);
      buttonsRef.current[stages.length - 1]?.focus();
    }
  }

  return (
    <div className="mt-12 xl:mt-16">
      {/* The screen */}
      <div className="overflow-hidden rounded-2xl border border-neutral-800 bg-neutral-950">
        <div className="flex items-center justify-between border-b border-neutral-800 px-6 py-4">
          <span className="font-mono text-label uppercase tracking-widest text-neutral-500">
            harch://platform
          </span>
          <span className="flex items-center gap-2 font-mono text-label uppercase tracking-wider text-emerald-500">
            <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" aria-hidden="true" />
            synthetic mode
          </span>
        </div>
        <div
          className="p-6 md:p-8 lg:p-12"
          role="tabpanel"
          aria-labelledby={`stage-tab-${active}`}
          aria-live="polite"
        >
          <motion.div
            key={active}
            initial={reducedMotion ? undefined : { opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.25, ease: [0.65, 0, 0.35, 1] }}
          >
            <p className="text-subtitle xl:text-h3 font-bold text-white">{stage.title}</p>
            <ul className="mt-8 grid gap-3 md:grid-cols-2 xl:gap-4">
              {stage.lines.map((line) => (
                <li
                  key={line.key}
                  className="rounded-lg border border-neutral-800 bg-neutral-900 px-4 py-3"
                >
                  <span className="font-mono text-label uppercase tracking-widest text-sky-400">
                    {line.key}
                  </span>
                  <span className="mt-1 block text-caption text-neutral-300">{line.value}</span>
                </li>
              ))}
            </ul>
            <p className="mt-8 max-w-[720px] text-caption leading-relaxed text-neutral-400">
              {stage.note}
            </p>
          </motion.div>
        </div>
      </div>

      {/* The three buttons */}
      <div
        className="mt-6 flex flex-wrap gap-4"
        role="tablist"
        aria-label={t("stage.aria")}
      >
        {stages.map((s, i) => (
          <button
            key={s.label}
            ref={(el) => {
              buttonsRef.current[i] = el;
            }}
            id={`stage-tab-${i}`}
            role="tab"
            aria-selected={i === active}
            tabIndex={i === active ? 0 : -1}
            onClick={() => setActive(i)}
            onKeyDown={(e) => onTabKeyDown(e, i)}
            className={
              i === active
                ? "min-h-12 border border-sky-500 bg-sky-500/10 px-6 text-caption font-semibold uppercase tracking-wider text-sky-400"
                : "min-h-12 border border-neutral-800 px-6 text-caption font-semibold uppercase tracking-wider text-neutral-400 transition-colors hover:border-neutral-600 hover:text-neutral-200"
            }
          >
            {s.label}
          </button>
        ))}
      </div>

      {/* Progress */}
      <div
        className="mt-6 h-0.5 w-full bg-neutral-800"
        role="presentation"
      >
        <div
          className="h-full bg-sky-500 transition-[width] duration-[250ms] ease-stage"
          style={{ width: `${((active + 1) / stages.length) * 100}%` }}
        />
      </div>
    </div>
  );
}
