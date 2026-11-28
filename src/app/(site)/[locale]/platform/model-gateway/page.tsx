import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { GatewayLadder } from "@/components/site/gateway-ladder";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.gateway.meta", "/platform/model-gateway");
}

export default async function ModelGatewayPage() {
  const t = await getTranslations("platform.gateway");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const page_title = pageTitle(locale, "platform.gateway.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform"), path: "/platform" },
          { name: page_title, path: "/platform/model-gateway" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("platform"), href: "/platform" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      {/* Enforcement ladder + no-failover replay */}
      <DarkSection label={t("hero.label")} title={t("hero.title")}>
        <GatewayLadder />
      </DarkSection>

      <LightSection bg="neutral-50" label={t("hero.label")} title={t("hero.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-600">{t("hero.lede")}</p>
      </LightSection>
    </>
  );
}
