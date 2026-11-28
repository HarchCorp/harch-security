import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.operationalInfrastructure.meta", "/platform/operational-infrastructure");
}

export default async function OperationalInfrastructurePage() {
  const t = await getTranslations("platform.operationalInfrastructure");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const walls = t.raw("items.items") as Array<{ title: string; body: string }>;
  const page_title = pageTitle(locale, "platform.operationalInfrastructure.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform"), path: "/platform" },
          { name: page_title, path: "/platform/operational-infrastructure" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("platform"), href: "/platform" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      {/* Four walls — 2x2 */}
      <LightSection label={t("items.label")} title={t("items.title")}>
        <div className="grid gap-6 md:grid-cols-2 xl:gap-8">
          {walls.map((wall, i) => (
            <div key={wall.title} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <p className="font-mono text-label tracking-widest text-sky-700">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="mt-4 text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {wall.title}
              </h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{wall.body}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <DarkSection label={t("hero.label")} title={t("hero.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-400">{t("hero.lede")}</p>
      </DarkSection>
    </>
  );
}
