import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { getTranslations, getLocale } from "next-intl/server";
import { CATALOGS } from "@/i18n/catalogs";
import { localePaths, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";

type Term = {
  slug: string;
  term: string;
  short: string;
  definition: string[];
  inPlatform: { label: string; title: string; body: string };
  related: Array<{ term: string; href: string }>;
  seeAlso: Array<{ label: string; href: string }>;
  meta: { title: string; description: string };
};

function termFor(locale: string, slug: string): Term | undefined {
  const catalog = locale === "fr" ? CATALOGS.fr.glossary : CATALOGS.en.glossary;
  return (catalog.terms as readonly Term[]).find((t) => t.slug === slug);
}

export function generateStaticParams() {
  return CATALOGS.en.glossary.terms.map((t) => ({ term: t.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string; term: string }>;
}): Promise<Metadata> {
  const { locale, term: slug } = await params;
  const entry = termFor(locale, slug);
  if (!entry) return {};
  const cluster = localePaths(`/insights/glossary/${slug}`);
  return {
    title: entry.meta.title,
    description: entry.meta.description,
    alternates: {
      canonical: locale === "fr" ? cluster.fr : cluster.en,
      languages: {
        en: cluster.en,
        fr: cluster.fr,
        "x-default": cluster.en,
      },
    },
    openGraph: {
      title: entry.meta.title,
      description: entry.meta.description,
      type: "website",
    },
  };
}

export default async function GlossaryTermPage({
  params,
}: {
  params: Promise<{ locale: string; term: string }>;
}) {
  const { locale, term: slug } = await params;
  const entry = termFor(locale, slug);
  if (!entry) notFound();

  const t = await getTranslations("glossary.index");
  const tFamily = await getTranslations("common.header.families");

  const definitionLabel = locale === "fr" ? "Définition" : "Definition";
  const relatedLabel = locale === "fr" ? "Termes liés" : "Related terms";
  const seeAlsoLabel = locale === "fr" ? "Pour aller plus loin" : "Where the term is used";

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("insights"), path: "/insights" },
          { name: t("hero.title"), path: "/insights/glossary" },
          { name: entry.term, path: `/insights/glossary/${slug}` },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[
            { label: tFamily("insights"), href: "/insights" as AppHref },
            { label: t("hero.title"), href: "/insights/glossary" as AppHref },
            { label: entry.term },
          ]}
        />
      </div>

      <PageHero label={t("hero.label")} title={entry.term} lede={entry.short} />

      {/* definition — editorial column */}
      <LightSection label={definitionLabel} title={entry.term}>
        <div className="max-w-editorial space-y-6">
          {entry.definition.map((para, i) => (
            <p key={i} className="text-body-lg leading-relaxed text-neutral-700">
              {para}
            </p>
          ))}
        </div>
      </LightSection>

      {/* in the platform */}
      <LightSection bg="neutral-50" label={entry.inPlatform.label} title={entry.inPlatform.title}>
        <div className="max-w-editorial rounded-2xl border border-neutral-200 bg-white p-8">
          <p className="text-body leading-relaxed text-neutral-600">{entry.inPlatform.body}</p>
        </div>
      </LightSection>

      {/* related terms — the vocabulary graph */}
      <DarkSection label={relatedLabel} title={t("hero.title")}>
        <ul className="flex flex-wrap gap-3">
          {entry.related.map((rel) => (
            <li key={rel.term}>
              <Link
                href={rel.href as AppHref}
                className="group inline-flex items-center gap-3 rounded-full border border-neutral-700 bg-neutral-900 px-6 py-3 font-mono text-label uppercase tracking-wider text-neutral-300 transition-colors hover:border-neutral-500 hover:text-white"
              >
                {rel.term}
                <span aria-hidden="true" className="text-neutral-600 group-hover:text-sky-500">
                  →
                </span>
              </Link>
            </li>
          ))}
        </ul>
      </DarkSection>

      {/* see also */}
      <LightSection label={seeAlsoLabel}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {entry.seeAlso.map((ref) => (
            <Link
              key={ref.label}
              href={ref.href as AppHref}
              className="group rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-400"
            >
              <p className="font-mono text-label uppercase tracking-widest text-sky-700 group-hover:text-sky-500">
                {ref.label}
              </p>
              <p className="mt-3 text-body-lg font-bold text-neutral-950 group-hover:text-sky-700">
                →
              </p>
            </Link>
          ))}
        </div>
      </LightSection>
    </>
  );
}
