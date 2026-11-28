import { notFound } from "next/navigation";
import { getTranslations, getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection, EditorialRows } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { RelatedRail } from "@/components/site/related-rail";
import type { AppHref } from "@/i18n/navigation";

const SLUGS = [
  "penetration-testing",
  "red-team",
  "vulnerability-management",
  "threat-modeling",
  "security-assessment",
  "attack-surface",
  "zero-trust",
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
  return pageMetadata(locale, `concepts.${slug}.meta`, `/insights/concepts/${slug}`);
}

export default async function ConceptPage({
  params,
}: {
  params: Promise<{ locale: string; slug: string }>;
}) {
  const { slug } = await params;
  if (!SLUGS.includes(slug as Slug)) notFound();

  const t = await getTranslations(`concepts.${slug}`);
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const whatRows = t.raw("whatItIs.rows") as Array<{ num: string; title: string; body: string }>;
  const misconceptions = t.raw("notThis.items") as Array<{ title: string; body: string }>;
  const evidenceRows = t.raw("evidenceAngle.rows") as Array<{
    num: string;
    title: string;
    body: string;
  }>;
  const faq = t.raw("faq") as Array<{ q: string; a: string }>;
  const relatedItems = t.raw("related.items") as Array<{
    title: string;
    line: string;
    href: AppHref;
  }>;
  const page_title = pageTitle(locale, `concepts.${slug}.meta`);

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("insights"), path: "/insights" },
          { name: pageTitle(locale, "knowledge.concepts.meta"), path: "/insights/concepts" },
          { name: page_title, path: `/insights/concepts/${slug}` },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[
            { label: tFamily("insights"), href: "/insights" },
            { label: pageTitle(locale, "knowledge.concepts.meta"), href: "/insights/concepts" },
            { label: t("hero.title") },
          ]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
      />

      <LightSection label={t("whatItIs.label")} title={t("whatItIs.title")}>
        <EditorialRows rows={whatRows} />
      </LightSection>

      <LightSection bg="neutral-50" label={t("notThis.label")} title={t("notThis.title")}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {misconceptions.map((m) => (
            <div
              key={m.title}
              className="rounded-2xl border border-dashed border-neutral-300 bg-white p-8"
            >
              <h3 className="text-body-lg font-bold text-neutral-950">{m.title}</h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{m.body}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <DarkSection
        label={t("evidenceAngle.label")}
        title={t("evidenceAngle.title")}
        lede={t("evidenceAngle.lede")}
      >
        <EditorialRows rows={evidenceRows} dark />
      </DarkSection>

      <LightSection label={t("faqLabel")} title={t("faqTitle")}>
        <div className="grid gap-6 md:grid-cols-2 xl:gap-8">
          {faq.map((item) => (
            <div key={item.q} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <h3 className="text-body-lg font-bold text-neutral-950">{item.q}</h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{item.a}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <LightSection bg="neutral-50" label={t("related.label")} title={t("related.title")}>
        <RelatedRail items={relatedItems} />
      </LightSection>
    </>
  );
}
