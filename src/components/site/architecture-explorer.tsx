"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";

/**
 * Harch Architecture Explorer — the modular-monolith layer stack as an
 * interactive diagram. Every layer maps to implemented code (see
 * docs/02_ARCHITECTURE.md); the data flow never leaves Harch-owned modules.
 */
interface Layer {
  id: string;
  name: string;
  summary: string;
  facts: string[];
  status: string;
}

export function ArchitectureExplorer() {
  const t = useTranslations("platform");
  const layers = t.raw("architecture.layers") as Layer[];
  const [active, setActive] = useState(0);
  const layer = layers[active] ?? layers[0];

  return (
    <div className="mt-12 xl:mt-16">
      <div className="grid gap-6 xl:grid-cols-[minmax(0,3fr)_minmax(0,4fr)] xl:gap-8">
        {/* Layer stack */}
        <div className="flex flex-col gap-0" role="tablist" aria-label={t("architecture.aria")}>
          {layers.map((l, i) => (
            <button
              key={l.id}
              role="tab"
              aria-selected={i === active}
              onClick={() => setActive(i)}
              className={`group flex min-h-16 items-center justify-between gap-4 border px-6 py-4 text-left transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-700 ${
                i === 0 ? "rounded-t-2xl" : ""
              } ${i === layers.length - 1 ? "rounded-b-2xl" : ""} ${
                i === active
                  ? "border-neutral-950 bg-neutral-950 text-white"
                  : "border-neutral-200 bg-white hover:border-neutral-400"
              }`}
            >
              <span className="flex items-center gap-4">
                <span className="font-mono text-label tracking-widest text-neutral-400">
                  {String(i + 1).padStart(2, "0")}
                </span>
                <span className="text-body-lg font-bold">{l.name}</span>
              </span>
              <span
                className={`font-mono text-[10px] uppercase tracking-wider ${
                  i === active ? "text-emerald-400" : "text-emerald-700"
                }`}
              >
                {t("chips.implemented")}
              </span>
            </button>
          ))}
        </div>

        {/* Detail panel */}
        <div className="rounded-2xl border border-neutral-200 bg-neutral-50 p-8" role="tabpanel">
          <p className="font-mono text-label uppercase tracking-widest text-sky-700">
            {layer.id}
          </p>
          <h3 className="mt-4 text-h3 font-bold tracking-tight text-neutral-950">
            {layer.name}
          </h3>
          <p className="mt-4 text-body leading-relaxed text-neutral-600">{layer.summary}</p>
          <ul className="mt-8 space-y-4">
            {layer.facts.map((fact) => (
              <li key={fact} className="flex gap-3 text-caption text-neutral-600">
                <span aria-hidden="true" className="mt-1 h-1.5 w-1.5 shrink-0 rounded-full bg-sky-500" />
                {fact}
              </li>
            ))}
          </ul>
        </div>
      </div>
      <p className="mt-6 text-caption text-neutral-500">{t("architecture.note")}</p>
    </div>
  );
}
