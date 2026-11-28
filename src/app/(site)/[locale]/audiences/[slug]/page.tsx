import { notFound } from "next/navigation";
import { getTranslations, getLocale } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { RelatedRail } from "@/components/site/related-rail";

const SLUGS = [
  "business-leaders",
  "security-professionals",
  "developers-engineering",
  "it-directors",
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
  return pageMetadata(locale, `audiencesPages.${slug}.meta`, `/audiences/${slug}`);
}

export default async function AudiencePage({
  params,
}: {
  params: Promise<{ locale: string; slug: string }>;
}) {
  const { slug } = await params;
  if (!SLUGS.includes(slug as Slug)) notFound();

  const t = await getTranslations(`audiencesPages.${slug}`);
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const steps = t.raw("journey.steps") as Array<{
    num: string;
    title: string;
    body: string;
    href: AppHref;
  }>;
  const questions = t.raw("questions.items") as Array<{ q: string; a: string }>;
  const pathways = t.raw("pathways.items") as Array<{
    title: string;
    line: string;
    href: AppHref;
  }>;
  const page_title = pageTitle(locale, `audiencesPages.${slug}.meta`);

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("audiences"), path: "/audiences" },
          { name: page_title, path: `/audiences/${slug}` },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("audiences"), href: "/audiences" }, { label: page_title }]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
      />

      <LightSection label={t("journey.label")} title={t("journey.title")}>
        <p className="mb-8 max-w-[760px] text-body leading-relaxed text-neutral-600">
          {t("journey.lede")}
        </p>
        <div className="border-t border-neutral-200">
          {steps.map((step) => (
            <Link
              key={step.num}
              href={step.href}
              className="group grid gap-4 border-b border-neutral-200 py-8 transition-colors hover:bg-neutral-50 md:grid-cols-[80px_320px_1fr] md:gap-8"
            >
              <p className="font-mono text-label tracking-widest text-sky-700">{step.num}</p>
              <h3 className="text-body-lg font-bold text-neutral-950 group-hover:text-sky-700">
                {step.title}
              </h3>
              <p className="text-caption leading-relaxed text-neutral-600">{step.body}</p>
            </Link>
          ))}
        </div>
      </LightSection>

      <LightSection bg="neutral-50" label={t("questions.label")} title={t("questions.title")}>
        <div className="grid gap-6 md:grid-cols-2 xl:gap-8">
          {questions.map((item) => (
            <div key={item.q} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <h3 className="text-body-lg font-bold text-neutral-950">{item.q}</h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{item.a}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <LightSection label={t("pathways.label")} title={t("pathways.title")}>
        <RelatedRail items={pathways} />
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[760px] text-body-lg leading-relaxed text-neutral-300">
          {t("closing.lede")}
        </p>
      </DarkSection>
    </>
  );
}
