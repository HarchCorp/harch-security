import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { RoleBoard } from "@/components/site/role-board";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.workforce.meta", "/platform/ai-workforce");
}

export default async function AiWorkforcePage() {
  const t = await getTranslations("platform.workforce");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const page_title = pageTitle(locale, "platform.workforce.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform"), path: "/platform" },
          { name: page_title, path: "/platform/ai-workforce" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("platform"), href: "/platform" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      {/* Role board + separation of duties */}
      <LightSection label={t("hero.label")} title={t("hero.title")}>
        <RoleBoard />
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("closing.lede")}</p>
      </DarkSection>
    </>
  );
}
