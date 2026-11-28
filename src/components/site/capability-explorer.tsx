"use client";

import { useMemo, useState } from "react";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { useTranslations } from "next-intl";
import { ArrowRight } from "lucide-react";

/**
 * Cybersecurity Capability Explorer — need-based discovery.
 * Clearly labeled "Guidance, not an assessment": it routes visitors to the
 * capability directions relevant to their situation; it performs no security
 * evaluation.
 */
interface ExplorerOption {
  id: string;
  label: string;
  hint: string;
}
interface ExplorerCapability {
  id: string;
  label: string;
  href: AppHref;
  status: string;
  matches: string[];
  line: string;
}

export function CapabilityExplorer() {
  const t = useTranslations("capabilities");
  const surfaces = t.raw("explorer.surfaces") as ExplorerOption[];
  const needs = t.raw("explorer.needs") as ExplorerOption[];
  const caps = t.raw("explorer.capabilities") as ExplorerCapability[];

  const [surface, setSurface] = useState<string | null>(null);
  const [selected, setSelected] = useState<string[]>([]);

  const results = useMemo(() => {
    if (selected.length === 0) return [];
    const chosen = surface ? [surface, ...selected] : selected;
    return caps
      .map((cap) => ({
        cap,
        score: cap.matches.filter((m) => chosen.includes(m)).length,
      }))
      .filter((r) => r.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, 4);
  }, [caps, surface, selected]);

  function toggleNeed(id: string) {
    setSelected((prev) =>
      prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id],
    );
  }

  return (
    <div className="rounded-2xl border border-neutral-200 bg-white p-6 md:p-8 xl:p-12">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <p className="font-mono text-label uppercase tracking-widest text-neutral-400">
          {t("explorer.guide")}
        </p>
        <span className="font-mono text-[10px] uppercase tracking-wider text-sky-700">
          {t("explorer.guidanceLabel")}
        </span>
      </div>

      {/* Step 1 — surface */}
      <fieldset className="mt-8">
        <legend className="text-body-lg font-bold text-neutral-950">
          {t("explorer.qSurface")}
        </legend>
        <div className="mt-6 grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          {surfaces.map((opt) => (
            <button
              key={opt.id}
              onClick={() => setSurface(surface === opt.id ? null : opt.id)}
              aria-pressed={surface === opt.id}
              className={`min-h-16 rounded-lg border p-4 text-left transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 ${
                surface === opt.id
                  ? "border-sky-600 bg-sky-600/10 text-neutral-950"
                  : "border-neutral-200 bg-neutral-50 text-neutral-600 hover:border-neutral-400"
              }`}
            >
              <span className="block text-caption font-semibold">{opt.label}</span>
              <span className="mt-1 block text-label text-neutral-500">{opt.hint}</span>
            </button>
          ))}
        </div>
      </fieldset>

      {/* Step 2 — needs */}
      <fieldset className="mt-12 border-t border-neutral-200 pt-8">
        <legend className="text-body-lg font-bold text-neutral-950">
          {t("explorer.qNeeds")}
        </legend>
        <div className="mt-6 flex flex-wrap gap-3">
          {needs.map((opt) => (
            <button
              key={opt.id}
              onClick={() => toggleNeed(opt.id)}
              aria-pressed={selected.includes(opt.id)}
              className={`min-h-10 rounded-full border px-5 text-caption font-medium transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 ${
                selected.includes(opt.id)
                  ? "border-sky-600 bg-sky-600/10 text-neutral-950"
                  : "border-neutral-300 bg-white text-neutral-600 hover:border-neutral-500"
              }`}
            >
              {opt.label}
            </button>
          ))}
        </div>
      </fieldset>

      {/* Results */}
      <div className="mt-12 border-t border-neutral-200 pt-8" aria-live="polite">
        {results.length === 0 ? (
          <p className="text-caption text-neutral-500">
            {selected.length === 0 ? t("explorer.empty") : t("explorer.matching")}
          </p>
        ) : (
          <div className="grid gap-6 md:grid-cols-2">
            {results.map(({ cap }) => (
              <Link
                key={cap.id}
                href={cap.href}
                className="group rounded-2xl border border-neutral-200 bg-neutral-50 p-8 transition-colors hover:border-neutral-400"
              >
                <div className="flex items-center justify-between gap-4">
                  <p className="text-body-lg font-bold text-neutral-950 group-hover:text-sky-700">
                    {cap.label}
                  </p>
                  <ArrowRight size={16} aria-hidden="true" className="text-neutral-400" />
                </div>
                <p className="mt-3 text-caption leading-relaxed text-neutral-600">{cap.line}</p>
                <p className="mt-4 font-mono text-[10px] uppercase tracking-wider text-sky-700">
                  {t(`explorer.status.${cap.status}`)}
                </p>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
