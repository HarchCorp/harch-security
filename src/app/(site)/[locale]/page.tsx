import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata } from "@/lib/seo";
import { MissionStage } from "@/components/site/mission-stage";
import { AudienceRouter } from "@/components/site/audience-router";
import { HomeHero } from "@/components/site/home-hero";
import { LightSection, DarkSection } from "@/components/site/page-kit";
import { StatusChip, type ChipState } from "@/components/site/brand-v3";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "home.meta", "/");
}

export default async function HomePage() {
  const t = await getTranslations("home");
  const tChips = await getTranslations("common.chips");

  const heroStats = t.raw("hero.stats") as Array<{
    key: string;
    value: string;
    accent?: boolean;
  }>;
  const audienceCards = t.raw("audiences.cards") as Array<{
    label: string;
    line: string;
    href: AppHref;
    cta: string;
  }>;
  const capItems = t.raw("capabilities.items") as Array<{
    id: string;
    title: string;
    line: string;
    href: AppHref;
    status: string;
  }>;
  const industryRows = t.raw("industries.rows") as Array<{
    name: string;
    line: string;
    href: AppHref;
  }>;
  const honestyCols = t.raw("honesty.columns") as Record<
    string,
    { label: string; chip: string; items: string[] }
  >;
  const knowledgeCards = t.raw("knowledge.cards") as Array<{
    label: string;
    line: string;
    href: AppHref;
    cta: string;
  }>;

  return (
    <>
      {/* Hero — the establishing shot: the Operations Canvas plays beneath */}
      <HomeHero
        label={t("hero.badges.0")}
        title={t("hero.h1")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
        canvasCaption={t("hero.canvasCaption")}
        stats={heroStats}
        primary={t.raw("hero.primary") as { label: string; href: AppHref }}
        secondary={t.raw("hero.secondary") as { label: string; href: AppHref }}
      />

      {/* Audience entry — white */}
      <LightSection
        label={t("audiences.label")}
        title={t("audiences.title")}
        lede={t("audiences.lede")}
      >
        <AudienceRouter />
      </LightSection>

      {/* Capability preview — neutral-50 editorial ledger */}
      <LightSection
        bg="neutral-50"
        label={t("capabilities.label")}
        title={t("capabilities.title")}
        lede={t("capabilities.lede")}
      >
        <div className="border-t border-neutral-200">
          {capItems.map((cap, i) => (
            <Link
              key={cap.id}
              href={cap.href}
              className="group grid gap-4 border-b border-neutral-200 py-8 transition-colors hover:bg-white md:grid-cols-[80px_320px_1fr_200px] md:gap-8"
            >
              <p className="font-mono text-label tracking-widest text-neutral-400">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="text-body-lg xl:text-subtitle font-bold text-neutral-950 group-hover:text-sky-700">
                {cap.title}
              </h3>
              <p className="text-caption xl:text-body leading-relaxed text-neutral-600">
                {cap.line}
              </p>
              <div className="flex items-start md:justify-end">
                <StatusChip state={cap.status as ChipState} label={tChips(cap.status)} />
              </div>
            </Link>
          ))}
        </div>
      </LightSection>

      {/* Platform — the Tesla stage, dark */}
      <DarkSection
        label={t("platformSection.label")}
        title={t("platformSection.title")}
        lede={t("platformSection.lede")}
        id="platform-stage"
      >
        <MissionStage namespace="platform" />
      </DarkSection>

      {/* Industries — white ledger */}
      <LightSection
        label={t("industries.label")}
        title={t("industries.title")}
        lede={t("industries.lede")}
      >
        <div className="border-t border-neutral-200">
          {industryRows.map((row, i) => (
            <Link
              key={row.name}
              href={row.href}
              className="group grid gap-4 border-b border-neutral-200 py-8 transition-colors hover:bg-neutral-50 md:grid-cols-[80px_280px_1fr] md:gap-8"
            >
              <p className="font-mono text-label tracking-widest text-neutral-400">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="text-body-lg xl:text-subtitle font-bold text-neutral-950 group-hover:text-sky-700">
                {row.name}
              </h3>
              <p className="text-caption xl:text-body leading-relaxed text-neutral-600">
                {row.line}
              </p>
            </Link>
          ))}
        </div>
        <p className="mt-8 text-caption text-neutral-500">{t("industries.note")}</p>
      </LightSection>

      {/* Honesty ledger — neutral-50, three columns */}
      <LightSection
        bg="neutral-50"
        label={t("honesty.label")}
        title={t("honesty.title")}
        lede={t("honesty.lede")}
      >
        <div className="grid gap-6 xl:grid-cols-3 xl:gap-8">
          {(["implemented", "inDevelopment", "longTerm"] as const).map((key) => {
            const col = honestyCols[key];
            return (
              <div
                key={key}
                className={`rounded-2xl border p-8 ${
                  key === "implemented"
                    ? "border-neutral-200 bg-white"
                    : key === "inDevelopment"
                      ? "border-neutral-200 bg-white"
                      : "border-dashed border-neutral-300 bg-white/60"
                }`}
              >
                <StatusChip
                  state={col.chip as ChipState}
                  label={col.label}
                />
                <ul className="mt-6 space-y-3 text-caption leading-relaxed text-neutral-600">
                  {col.items.map((item) => (
                    <li key={item} className="flex gap-3">
                      <span
                        aria-hidden="true"
                        className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-neutral-300"
                      />
                      {item}
                    </li>
                  ))}
                </ul>
              </div>
            );
          })}
        </div>
      </LightSection>

      {/* Knowledge — white, two cards */}
      <LightSection
        label={t("knowledge.label")}
        title={t("knowledge.title")}
      >
        <div className="grid gap-6 md:grid-cols-2 xl:gap-8">
          {knowledgeCards.map((card) => (
            <Link
              key={card.label}
              href={card.href}
              className="group rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-400"
            >
              <p className="text-body-lg xl:text-subtitle font-bold text-neutral-950 group-hover:text-sky-700">
                {card.label}
              </p>
              <p className="mt-3 text-caption xl:text-body leading-relaxed text-neutral-600">
                {card.line}
              </p>
              <p className="mt-6 font-mono text-label uppercase tracking-widest text-sky-700">
                {card.cta} →
              </p>
            </Link>
          ))}
        </div>
      </LightSection>

      {/* Final CTA — dark */}
      <DarkSection label={t("finalCta.label")} title={t("finalCta.title")}>
        <div className="flex flex-col gap-4 sm:flex-row">
          <Link
            href={t("finalCta.primary.href") as AppHref}
            className="inline-flex min-h-12 items-center justify-center gap-2 bg-emerald-500 px-8 text-sm font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400"
          >
            {t("finalCta.primary.label")}
          </Link>
          <Link
            href={t("finalCta.secondary.href") as AppHref}
            className="inline-flex min-h-12 items-center justify-center gap-2 border border-white/30 px-8 text-sm font-semibold uppercase tracking-wider text-white transition-colors hover:bg-white/10"
          >
            {t("finalCta.secondary.label")}
          </Link>
        </div>
        <p className="mt-8 text-label text-neutral-500">{t("finalCta.footnote")}</p>
      </DarkSection>
    </>
  );
}
