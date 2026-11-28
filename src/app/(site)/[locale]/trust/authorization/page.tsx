import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection, EditorialRows } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "trust.authorization.meta", "/trust/authorization");
}

export default async function AuthorizationPage() {
  const t = await getTranslations("trust.authorization");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const rows = t.raw("ladder.rows") as Array<{ num: string; title: string; body: string }>;
  const page_title = pageTitle(locale, "trust.authorization.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform") === "Platform" ? "Trust" : "Confiance", path: "/trust" },
          { name: page_title, path: "/trust/authorization" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: locale === "fr" ? "Confiance" : "Trust", href: "/trust" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      <LightSection label={t("ladder.label")} title={t("ladder.title")}>
        <EditorialRows rows={rows} />
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("closing.lede")}</p>
      </DarkSection>
    </>
  );
}
