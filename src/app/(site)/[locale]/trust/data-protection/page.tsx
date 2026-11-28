import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection, EditorialRows } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "trust.dataProtection.meta", "/trust/data-protection");
}

export default async function DataProtectionPage() {
  const t = await getTranslations("trust.dataProtection");
    const locale = await getLocale();
  const rows = t.raw("rules.rows") as Array<{ num: string; title: string; body: string }>;
  const page_title = pageTitle(locale, "trust.dataProtection.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: locale === "fr" ? "Confiance" : "Trust", path: "/trust" },
          { name: page_title, path: "/trust/data-protection" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: locale === "fr" ? "Confiance" : "Trust", href: "/trust" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      <LightSection label={t("rules.label")} title={t("rules.title")}>
        <EditorialRows rows={rows} />
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("closing.lede")}</p>
      </DarkSection>
    </>
  );
}
