import { notFound } from "next/navigation";
import { getTranslations, getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import {
  PageHero,
  LightSection,
  DarkSection,
  EditorialRows,
  CardGrid,
} from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { RelatedRail } from "@/components/site/related-rail";
import type { AppHref } from "@/i18n/navigation";

const SLUGS = [
  "financial-services",
  "insurance",
  "industrial-ot",
  "saas-technology",
  "healthcare",
] as const;
type Slug = (typeof SLUGS)[number];

export function generateStaticParams() {
  return SLUGS.map((slug) => ({ slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string; slug: string }>;
}) {
  const { locale, slug } = await params;
  if (!SLUGS.includes(slug as Slug)) return {};
  return pageMetadata(locale, `industriesPages.${slug}.meta`, `/industries/${slug}`);
}

export default async function IndustryPage({
  params,
}: {
  params: Promise<{ locale: string; slug: string }>;
}) {
  const { slug } = await params;
  if (!SLUGS.includes(slug as Slug)) notFound();

  const t = await getTranslations(`industriesPages.${slug}`);
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const contextRows = t.raw("context.rows") as Array<{
    num: string;
    title: string;
    body: string;
  }>;
  const requirementCards = t.raw("requirements.cards") as Array<{
    title: string;
    body: string;
  }>;
  const fitRows = t.raw("engagementFit.rows") as Array<{
    num: string;
    title: string;
    body: string;
  }>;
  const relatedItems = t.raw("related.items") as Array<{
    title: string;
    line: string;
    href: AppHref;
  }>;
  const page_title = pageTitle(locale, `industriesPages.${slug}.meta`);

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("industries"), path: "/industries" },
          { name: page_title, path: `/industries/${slug}` },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("industries"), href: "/industries" }, { label: page_title }]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
      />

      <LightSection label={t("context.label")} title={t("context.title")}>
        <p className="mb-8 max-w-[760px] text-body leading-relaxed text-neutral-600">
          {t("context.lede")}
        </p>
        <EditorialRows rows={contextRows} />
      </LightSection>

      <LightSection bg="neutral-50" label={t("requirements.label")} title={t("requirements.title")}>
        <p className="mb-8 max-w-[760px] text-body leading-relaxed text-neutral-600">
          {t("requirements.lede")}
        </p>
        <CardGrid items={requirementCards} columns={4} />
      </LightSection>

      <DarkSection
        label={t("engagementFit.label")}
        title={t("engagementFit.title")}
        lede={t("engagementFit.lede")}
      >
        <EditorialRows rows={fitRows} dark />
      </DarkSection>

      <LightSection label={t("related.label")} title={t("related.title")}>
        <RelatedRail items={relatedItems} />
      </LightSection>
    </>
  );
}
