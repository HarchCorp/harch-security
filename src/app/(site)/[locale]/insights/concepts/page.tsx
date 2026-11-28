import { getTranslations, getLocale } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { CATALOGS } from "@/i18n/catalogs";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs, StatusChip } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "knowledge.concepts.meta", "/insights/concepts");
}

export default async function ConceptsPage() {
  const t = await getTranslations("knowledge.concepts");
  const tChips = await getTranslations("common.chips");
  const locale = await getLocale();

  const catalog = locale === "fr" ? CATALOGS.fr.concepts : CATALOGS.en.concepts;
  const published = Object.entries(catalog).map(([slug, entry]) => ({
    slug,
    title: entry.hero.title,
    line: entry.meta.description,
  }));
  const publishedTitles = published.map((p) => p.title.toLowerCase());

  const plannedItems = t.raw("planned.items") as string[];
  const pending = plannedItems.filter((item) => {
    const lower = item.toLowerCase();
    return !publishedTitles.some(
      (p) => p.includes(lower) || lower.includes(p),
    );
  });

  const page_title = pageTitle(locale, "knowledge.concepts.meta");
  const insightsLabel = locale === "fr" ? "Connaissances" : "Insights";

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: insightsLabel, path: "/insights" },
          { name: page_title, path: "/insights/concepts" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: insightsLabel, href: "/insights" as AppHref }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      {/* the seven live explainers */}
      <LightSection label={t("liveLabel")} title={t("liveTitle")}>
        <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-3 xl:gap-8">
          {published.map((concept) => (
            <Link
              key={concept.slug}
              href={`/insights/concepts/${concept.slug}` as AppHref}
              className="group flex h-full flex-col rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-400"
            >
              <StatusChip state="implemented" label={tChips("implemented")} />
              <h2 className="mt-6 text-body-lg font-bold text-neutral-950 group-hover:text-sky-700">
                {concept.title}
              </h2>
              <p className="mt-3 grow text-caption leading-relaxed text-neutral-600">
                {concept.line}
              </p>
              <p className="mt-6 font-mono text-label uppercase tracking-widest text-sky-700">
                →
              </p>
            </Link>
          ))}
        </div>
      </LightSection>

      {/* the remaining planned set */}
      <LightSection
        bg="neutral-50"
        label={t("planned.label")}
        title={t("planned.title")}
        lede={t("planned.note")}
      >
        <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
          {pending.map((concept, i) => (
            <div
              key={concept}
              className="flex items-center justify-between gap-4 rounded-2xl border border-dashed border-neutral-300 bg-white/60 p-6"
            >
              <p className="flex items-center gap-4">
                <span className="font-mono text-label tracking-widest text-neutral-400">
                  {String(i + 1).padStart(2, "0")}
                </span>
                <span className="text-caption xl:text-body font-medium text-neutral-950">
                  {concept}
                </span>
              </p>
            </div>
          ))}
        </div>
        <div className="mt-8">
          <StatusChip state="in-development" label={tChips("in-development")} />
        </div>
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">
          {t("closing.lede")}
        </p>
      </DarkSection>
    </>
  );
}
