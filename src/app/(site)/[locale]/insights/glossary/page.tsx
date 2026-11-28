import { getTranslations, getLocale } from "next-intl/server";
import { CATALOGS } from "@/i18n/catalogs";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { GlossaryIndex } from "@/components/site/glossary-index";
import type { AppHref } from "@/i18n/navigation";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;
  return pageMetadata(locale, "glossary.index.meta", "/insights/glossary");
}

export default async function GlossaryPage() {
  const t = await getTranslations("glossary.index");
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const catalog = locale === "fr" ? CATALOGS.fr.glossary : CATALOGS.en.glossary;
  const terms = catalog.terms.map((term) => ({
    slug: term.slug,
    term: term.term,
    short: term.short,
  })) as Array<{ slug: string; term: string; short: string }>;

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("insights"), path: "/insights" },
          { name: t("hero.title"), path: "/insights/glossary" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("insights"), href: "/insights" as AppHref }, { label: t("hero.title") }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      <LightSection label={t("searchLabel")} title={t("azLabel")}>
        <GlossaryIndex
          terms={terms}
          labels={{
            searchLabel: t("searchLabel"),
            searchPlaceholder: t("searchPlaceholder"),
            filterAll: t("filterAll"),
            azLabel: t("azLabel"),
          }}
        />
        <p className="mt-12 max-w-[760px] text-caption leading-relaxed text-neutral-500">
          {t("footnote")}
        </p>
      </LightSection>
    </>
  );
}
