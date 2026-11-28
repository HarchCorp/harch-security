"use client";

import { useState } from "react";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { useTranslations } from "next-intl";
import { ArrowRight } from "lucide-react";

/**
 * Compact audience router (home): selecting one of the three archetype
 * cards reveals a recommended path. Labeled "Guidance, not an assessment" —
 * routing only, no evaluation.
 */
export function AudienceRouter() {
  const t = useTranslations("home.audiences");
  const cards = t.raw("cards") as Array<{
    label: string;
    line: string;
    href: AppHref;
    cta: string;
  }>;
  const [active, setActive] = useState<number | null>(null);

  return (
    <div className="mt-12 xl:mt-16">
      <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
        {cards.map((card, i) => (
          <button
            key={card.label}
            onClick={() => setActive(active === i ? null : i)}
            aria-pressed={active === i}
            className={`rounded-2xl border p-8 text-left transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 ${
              active === i
                ? "border-sky-600 bg-sky-600/5"
                : "border-neutral-200 bg-white hover:border-neutral-400"
            }`}
          >
            <p className="text-body-lg xl:text-subtitle font-bold text-neutral-950">
              {card.label}
            </p>
            <p className="mt-3 text-caption leading-relaxed text-neutral-600">{card.line}</p>
          </button>
        ))}
      </div>
      <div className="mt-6 flex flex-wrap items-center justify-between gap-4" aria-live="polite">
        <p className="font-mono text-label uppercase tracking-wider text-sky-700">
          {t("routerLabel")}
        </p>
        {active !== null ? (
          <Link
            href={cards[active].href}
            className="group inline-flex items-center gap-2 text-caption font-semibold text-neutral-950 hover:text-sky-700"
          >
            {cards[active].cta}
            <ArrowRight size={16} aria-hidden="true" />
          </Link>
        ) : (
          <p className="text-label text-neutral-400">{t("routerNote")}</p>
        )}
      </div>
    </div>
  );
}
