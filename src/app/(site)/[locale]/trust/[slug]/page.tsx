import { notFound } from "next/navigation";
import { getTranslations, getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection, EditorialRows } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import type { AppHref } from "@/i18n/navigation";

const SLUGS = ["privacy", "evidence", "quality"] as const;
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
  return pageMetadata(locale, `trustPages.${slug}.meta`, `/trust/${slug}`);
}

export default async function TrustPage({
  params,
}: {
  params: Promise<{ locale: string; slug: string }>;
}) {
  const { slug } = await params;
  if (!SLUGS.includes(slug as Slug)) notFound();

  const t = await getTranslations(`trustPages.${slug}`);
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const principles = t.raw("principles.items") as Array<{ title: string; body: string }>;
  const practiceRows = t.raw("practices.rows") as Array<{
    num: string;
    title: string;
    body: string;
  }>;
  const page_title = pageTitle(locale, `trustPages.${slug}.meta`);

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("trust"), path: "/trust" },
          { name: page_title, path: `/trust/${slug}` },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("trust"), href: "/trust" }, { label: page_title }]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
        primary={{ label: t("hero.primary.label"), href: t("hero.primary.href") as AppHref }}
        secondary={{ label: t("hero.secondary.label"), href: t("hero.secondary.href") as AppHref }}
      />

      <LightSection label={t("principles.label")} title={t("principles.title")}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {principles.map((p, i) => (
            <div key={p.title} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <p className="font-mono text-label tracking-widest text-sky-700">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="mt-4 text-body-lg font-bold text-neutral-950">{p.title}</h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{p.body}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <DarkSection label={t("practices.label")} title={t("practices.title")} lede={t("practices.lede")}>
        <EditorialRows rows={practiceRows} dark />
      </DarkSection>

      <LightSection bg="neutral-50" label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-600">
          {t("closing.lede")}
        </p>
      </LightSection>
    </>
  );
}
