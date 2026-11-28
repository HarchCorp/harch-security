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

const SLUGS = ["vision", "mission", "principles", "technology-philosophy"] as const;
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
  return pageMetadata(locale, `corporate.${slug}.meta`, `/about/${slug}`);
}

export default async function CorporatePage({
  params,
}: {
  params: Promise<{ locale: string; slug: string }>;
}) {
  const { slug } = await params;
  if (!SLUGS.includes(slug as Slug)) notFound();

  const t = await getTranslations(`corporate.${slug}`);
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const rows = t.raw("body.rows") as Array<{ num: string; title: string; body: string }>;
  const cards = t.raw("positions.cards") as Array<{ title: string; body: string }>;
  const page_title = pageTitle(locale, `corporate.${slug}.meta`);

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("company"), path: "/about" },
          { name: page_title, path: `/about/${slug}` },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("company"), href: "/about" }, { label: page_title }]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
      />

      <LightSection label={t("body.label")} title={t("body.title")}>
        <EditorialRows rows={rows} />
      </LightSection>

      <LightSection bg="neutral-50" label={t("positions.label")} title={t("positions.title")}>
        <CardGrid items={cards} columns={3} />
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[760px] text-body-lg leading-relaxed text-neutral-300">
          {t("closing.lede")}
        </p>
      </DarkSection>
    </>
  );
}
