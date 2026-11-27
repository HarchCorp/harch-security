"use client"

import { useState } from "react"

/**
 * Tesla-style interactive section: three buttons switch the large screen.
 * Shows the operating pipeline from intake to delivery.
 */

interface Stage {
  key: string
  label: string
  title: string
  lines: Array<{ label: string; value: string }>
  note: string
}

const STAGES: Stage[] = [
  {
    key: "intake",
    label: "Intake",
    title: "Client, engagement and authorization",
    lines: [
      { label: "CLIENT", value: "recorded with synthetic fixtures" },
      { label: "ENGAGEMENT", value: "scope + authorization registered" },
      { label: "CLASSIFICATION", value: "SYNTHETIC enforced at entry" },
      { label: "ISOLATION", value: "tenant-scoped from the first record" },
    ],
    note: "Every engagement starts with an explicit authorization record. Nothing runs without a recorded scope.",
  },
  {
    key: "execution",
    label: "Execution",
    title: "Missions run through the Model Gateway",
    lines: [
      { label: "MISSION", value: "planned by the coordinator role" },
      { label: "TASKS", value: "assigned to logical agent roles" },
      { label: "GATEWAY", value: "policy, budget and rate limits enforced" },
      { label: "FINDINGS", value: "proposed as drafts — never final" },
    ],
    note: "Agents hold no credentials. Every model call passes through Harch-owned policy enforcement.",
  },
  {
    key: "delivery",
    label: "Delivery",
    title: "Independent validation before anything ships",
    lines: [
      { label: "EVIDENCE", value: "hash-verified per finding" },
      { label: "VALIDATION", value: "human decision on every finding" },
      { label: "REPORT", value: "finalized only with zero unvalidated work" },
      { label: "AUDIT", value: "complete trace of every state change" },
    ],
    note: "Machine output is a draft until an authorized human validates it. Separation of duties is structural.",
  },
]

export function PipelineDemo() {
  const [active, setActive] = useState(0)
  const stage = STAGES[active]
  return (
    <div>
      <div className="overflow-hidden rounded-2xl border border-neutral-800 bg-neutral-950">
        <div className="flex items-center justify-between border-b border-neutral-800 px-6 py-4">
          <span className="font-mono text-xs uppercase tracking-widest text-neutral-500">
            harch://platform
          </span>
          <span className="flex items-center gap-2 font-mono text-[10px] uppercase tracking-wider text-emerald-500">
            <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
            synthetic mode
          </span>
        </div>
        <div className="p-6 md:p-8" aria-live="polite">
          <p className="mb-6 text-lg font-bold text-white md:text-xl">{stage.title}</p>
          <ul className="grid gap-3 md:grid-cols-2">
            {stage.lines.map((line) => (
              <li
                key={line.label}
                className="rounded-lg border border-neutral-800 bg-neutral-900 px-4 py-3"
              >
                <span className="font-mono text-[10px] uppercase tracking-widest text-sky-400">
                  {line.label}
                </span>
                <span className="mt-1 block text-sm text-neutral-300">{line.value}</span>
              </li>
            ))}
          </ul>
          <p className="mt-6 max-w-xl text-sm leading-relaxed text-neutral-500">{stage.note}</p>
        </div>
      </div>
      <div className="mt-6 flex flex-wrap gap-4">
        {STAGES.map((s, i) => (
          <button
            key={s.key}
            onClick={() => setActive(i)}
            aria-pressed={i === active}
            className={
              i === active
                ? "border border-sky-500 bg-sky-500/10 px-6 py-3 text-sm font-semibold uppercase tracking-wider text-sky-400"
                : "border border-neutral-800 px-6 py-3 text-sm font-semibold uppercase tracking-wider text-neutral-400 transition-colors hover:border-neutral-600 hover:text-neutral-200"
            }
          >
            {s.label}
          </button>
        ))}
      </div>
    </div>
  )
}
