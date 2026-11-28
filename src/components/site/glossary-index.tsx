"use client";

import { useMemo, useState } from "react";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";

/**
 * GlossaryIndex — the interactive A–Z shelf.
 * Client-side search across term names and short definitions, plus a
 * first-letter filter rail. Fully keyboard-accessible; the result count
 * is announced to assistive technology via aria-live.
 */
export interface GlossaryTermCard {
  slug: string;
  term: string;
  short: string;
}

export interface GlossaryLabels {
  searchLabel: string;
  searchPlaceholder: string;
  filterAll: string;
  azLabel: string;
}

export function GlossaryIndex({
  terms,
  labels,
}: {
  terms: GlossaryTermCard[];
  labels: GlossaryLabels;
}) {
  const [query, setQuery] = useState("");
  const [letter, setLetter] = useState<string | null>(null);

  const letters = useMemo(
    () =>
      Array.from(new Set(terms.map((t) => t.term.charAt(0).toUpperCase()))).sort((a, b) =>
        a.localeCompare(b, "en", { sensitivity: "base" }),
      ),
    [terms],
  );

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return terms.filter((t) => {
      const matchesQuery =
        !q || t.term.toLowerCase().includes(q) || t.short.toLowerCase().includes(q);
      const matchesLetter =
        !letter || t.term.charAt(0).toUpperCase() === letter.toUpperCase();
      return matchesQuery && matchesLetter;
    });
  }, [terms, query, letter]);

  return (
    <div>
      {/* search + letter rail */}
      <div className="flex flex-col gap-6 md:flex-row md:items-end md:justify-between">
        <div className="max-w-md grow">
          <label htmlFor="glossary-search" className="block font-mono text-label uppercase tracking-widest text-neutral-400">
            {labels.searchLabel}
          </label>
          <input
            id="glossary-search"
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder={labels.searchPlaceholder}
            className="mt-3 h-12 w-full border border-neutral-300 bg-white px-4 text-body text-neutral-950 placeholder:text-neutral-400 focus:border-neutral-950 focus:outline-none"
          />
        </div>
        <nav aria-label={labels.azLabel} className="flex flex-wrap gap-1">
          <button
            type="button"
            onClick={() => setLetter(null)}
            aria-pressed={letter === null}
            className={`h-9 border px-3 font-mono text-label uppercase tracking-wider transition-colors ${
              letter === null
                ? "border-neutral-950 bg-neutral-950 text-white"
                : "border-neutral-300 text-neutral-500 hover:border-neutral-500"
            }`}
          >
            {labels.filterAll}
          </button>
          {letters.map((l) => (
            <button
              key={l}
              type="button"
              onClick={() => setLetter(letter === l ? null : l)}
              aria-pressed={letter === l}
              className={`h-9 w-9 border font-mono text-label uppercase transition-colors ${
                letter === l
                  ? "border-neutral-950 bg-neutral-950 text-white"
                  : "border-neutral-300 text-neutral-500 hover:border-neutral-500"
              }`}
            >
              {l}
            </button>
          ))}
        </nav>
      </div>

      {/* live count */}
      <p aria-live="polite" className="mt-8 font-mono text-label uppercase tracking-widest text-neutral-400">
        {filtered.length} / {terms.length}
      </p>

      {/* the shelf */}
      {filtered.length > 0 ? (
        <ul className="mt-4 grid gap-6 sm:grid-cols-2 xl:grid-cols-3 xl:gap-8">
          {filtered.map((term) => (
            <li key={term.slug}>
              <Link
                href={`/insights/glossary/${term.slug}` as AppHref}
                className="group flex h-full flex-col rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-400"
              >
                <p className="font-mono text-label uppercase tracking-widest text-neutral-400">
                  {term.term.charAt(0).toUpperCase()}
                </p>
                <h2 className="mt-3 text-body-lg font-bold text-neutral-950 group-hover:text-sky-700">
                  {term.term}
                </h2>
                <p className="mt-3 grow text-caption leading-relaxed text-neutral-600">
                  {term.short}
                </p>
                <span className="mt-6 font-mono text-label uppercase tracking-widest text-sky-700">
                  →
                </span>
              </Link>
            </li>
          ))}
        </ul>
      ) : (
        <div className="mt-4 rounded-2xl border border-dashed border-neutral-300 bg-white p-12 text-center">
          <p className="text-body text-neutral-500">—</p>
        </div>
      )}
    </div>
  );
}
