import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { StatusChip } from "@/components/site/brand-v3";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "knowledge.concepts.meta", "/insights/concepts");
}

export default async function ConceptsPage() {
  const t = await getTranslations("knowledge.concepts");
    const tChips = await getTranslations("common.chips");
  const locale = await getLocale();
  const planned = t.raw("planned.items") as string[];
  const page_title = pageTitle(locale, "knowledge.concepts.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: locale === "fr" ? "Connaissances" : "Insights", path: "/insights" },
          { name: page_title, path: "/insights/concepts" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: locale === "fr" ? "Connaissances" : "Insights", href: "/insights" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      {/* The planned set — 21 explainers, honestly not-yet-published */}
      <LightSection
        label={t("planned.label")}
        title={t("planned.title")}
        lede={t("planned.note")}
      >
        <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
          {planned.map((concept, i) => (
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
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("closing.lede")}</p>
      </DarkSection>
    </>
  );
}
