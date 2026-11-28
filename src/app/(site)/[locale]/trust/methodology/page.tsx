import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection, EditorialRows } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { MissionLifecycle } from "@/components/site/lifecycle";
import type { AppHref } from "@/i18n/navigation";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "capabilities.methodology.meta", "/trust/methodology");
}

export default async function MethodologyPage() {
  const t = await getTranslations("capabilities.methodology");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const phaseRows = t.raw("phases.rows") as Array<{ num: string; title: string; body: string }>;
  const page_title = pageTitle(locale, "capabilities.methodology.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("trust"), path: "/trust" },
          { name: page_title, path: "/trust/methodology" },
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
        primary={{ label: t("hero.primary.label"), href: t("hero.primary.href") as AppHref }}
        secondary={{ label: t("hero.secondary.label"), href: t("hero.secondary.href") as AppHref }}
      />

      {/* Six phases — chapter ledger */}
      <LightSection label={t("phases.label")} title={t("phases.title")}>
        <EditorialRows rows={phaseRows} />
      </LightSection>

      {/* The interactive state machine */}
      <DarkSection
        label={t("lifecycleSection.label")}
        title={t("lifecycleSection.title")}
        lede={t("lifecycleSection.lede")}
        id="lifecycle"
      >
        <MissionLifecycle />
      </DarkSection>

      <LightSection bg="neutral-50" label={t("phases.label")} title={t("hero.primary.label")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-600">{t("hero.lede")}</p>
      </LightSection>
    </>
  );
}
