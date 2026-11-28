"use client";

import { useState } from "react";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";

/**
 * IndustryExplorer — the interactive sector map.
 * Ten sectors in a selector rail; the detail panel previews each sector's
 * security pressure and routes onward — to the five published framing
 * pages, or to the in-page ledger for the rest. Keyboard-first: plain
 * buttons, aria-pressed, live panel announcements.
 */
export interface ExplorerSector {
  id: string;
  name: string;
  line: string;
  requirements: string[];
  caps: string[];
}

export interface ExplorerLabels {
  select: string;
  detailLabel: string;
  open: string;
  below: string;
}

export function IndustryExplorer({
  sectors,
  labels,
  detailPages,
}: {
  sectors: ExplorerSector[];
  labels: ExplorerLabels;
  detailPages: Record<string, AppHref>;
}) {
  const [selected, setSelected] = useState<string>(sectors[0]?.id ?? "");
  const sector = sectors.find((s) => s.id === selected) ?? sectors[0];
  const detailHref = sector ? detailPages[sector.id] : undefined;

  if (!sector) return null;

  return (
    <div className="grid gap-8 lg:grid-cols-[360px_1fr] xl:gap-12">
      {/* selector rail */}
      <div role="group" aria-label={labels.select}>
        <ul className="grid grid-cols-2 gap-2 lg:grid-cols-1">
          {sectors.map((s, i) => {
            const active = s.id === sector.id;
            return (
              <li key={s.id}>
                <button
                  type="button"
                  onClick={() => setSelected(s.id)}
                  aria-pressed={active}
                  className={`flex w-full items-center gap-4 border px-4 py-3 text-left transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 ${
                    active
                      ? "border-neutral-950 bg-neutral-950 text-white"
                      : "border-neutral-200 bg-white text-neutral-600 hover:border-neutral-400"
                  }`}
                >
                  <span
                    className={`font-mono text-label tracking-widest ${
                      active ? "text-sky-400" : "text-neutral-400"
                    }`}
                  >
                    {String(i + 1).padStart(2, "0")}
                  </span>
                  <span className="text-caption font-semibold">{s.name}</span>
                </button>
              </li>
            );
          })}
        </ul>
      </div>

      {/* detail panel */}
      <div aria-live="polite" className="rounded-2xl border border-neutral-200 bg-white p-8">
        <p className="font-mono text-label uppercase tracking-widest text-sky-700">
          {labels.detailLabel}
        </p>
        <h3 className="mt-4 text-subtitle font-bold text-neutral-950">{sector.name}</h3>
        <p className="mt-4 text-body leading-relaxed text-neutral-600">{sector.line}</p>

        <ul className="mt-6 space-y-3">
          {sector.requirements.map((req) => (
            <li key={req} className="flex gap-3 text-caption leading-relaxed text-neutral-600">
              <span
                aria-hidden="true"
                className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-sky-500"
              />
              {req}
            </li>
          ))}
        </ul>

        <div className="mt-8 border-t border-neutral-200 pt-6">
          {detailHref ? (
            <Link
              href={detailHref}
              className="inline-flex min-h-12 items-center gap-2 bg-neutral-950 px-8 text-label font-semibold uppercase tracking-wider text-white transition-colors hover:bg-neutral-800"
            >
              {labels.open} →
            </Link>
          ) : (
            <Link
              href={`#${sector.id}` as AppHref}
              className="inline-flex min-h-12 items-center gap-2 border border-neutral-300 px-8 text-label font-semibold uppercase tracking-wider text-neutral-950 transition-colors hover:border-neutral-500"
            >
              {labels.below} ↓
            </Link>
          )}
        </div>
      </div>
    </div>
  );
}
