import { notFound } from "next/navigation";
import { getTranslations, getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import {
  PageHero,
  LightSection,
  DarkSection,
  EditorialRows,
} from "@/components/site/page-kit";
import { Breadcrumbs, StatusChip } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import type { AppHref } from "@/i18n/navigation";

const SLUGS = [
  "application-security",
  "infrastructure-cloud-security",
  "ai-security-posture",
  "engagement-lifecycle",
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
  return pageMetadata(locale, `capabilityPages.${slug}.meta`, `/capabilities/${slug}`);
}

export default async function CapabilityPage({
  params,
}: {
  params: Promise<{ locale: string; slug: string }>;
}) {
  const { slug } = await params;
  if (!SLUGS.includes(slug as Slug)) notFound();

  const t = await getTranslations(`capabilityPages.${slug}`);
  const tFamily = await getTranslations("common.header.families");
  const tChips = await getTranslations("common.chips");
  const locale = await getLocale();

  const principles = t.raw("principles.items") as Array<{ title: string; body: string }>;
  const scopeItems = t.raw("scope.items") as string[];
  const evidenceRows = t.raw("evidence.rows") as Array<{
    num: string;
    title: string;
    body: string;
  }>;
  const page_title = pageTitle(locale, `capabilityPages.${slug}.meta`);

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("capabilities"), path: "/capabilities" },
          { name: page_title, path: `/capabilities/${slug}` },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("capabilities"), href: "/capabilities" }, { label: page_title }]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        status="in-development"
        statusPayload={t("hero.statusPayload")}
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

      <LightSection bg="neutral-50" label={t("scope.label")} title={t("scope.title")}>
        <ul className="space-y-4">
          {scopeItems.map((item) => (
            <li
              key={item}
              className="flex gap-4 border-b border-neutral-200 pb-4 text-body leading-relaxed text-neutral-600"
            >
              <span
                aria-hidden="true"
                className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-neutral-300"
              />
              {item}
            </li>
          ))}
        </ul>
        <div className="mt-8">
          <StatusChip state="in-development" label={tChips("in-development")} />
        </div>
      </LightSection>

      <DarkSection label={t("evidence.label")} title={t("evidence.title")}>
        <EditorialRows rows={evidenceRows} dark />
      </DarkSection>

      <LightSection bg="neutral-50" label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-600">
          {t("closing.lede")}
        </p>
      </LightSection>
    </>
  );
}
