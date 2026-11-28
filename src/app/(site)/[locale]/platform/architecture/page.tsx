import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import { ArchitectureExplorer } from "@/components/site/architecture-explorer";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.architecture.meta", "/platform/architecture");
}

export default async function PlatformArchitecturePage() {
  const t = await getTranslations("platform.architecture");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const crossLinks = t.raw("crossLinks.items") as Array<{ label: string; href: AppHref }>;
  const page_title = pageTitle(locale, "platform.architecture.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform"), path: "/platform" },
          { name: page_title, path: "/platform/architecture" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("platform"), href: "/platform" }, { label: page_title }]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
      />

      {/* Layer stack explorer */}
      <LightSection label={t("hero.label")} title={t("hero.title")}>
        <ArchitectureExplorer />
      </LightSection>

      <DarkSection label={t("hero.label")} title={t("hero.lede").split(".")[0] + "."}>
        <div className="flex flex-wrap gap-4">
          {crossLinks.map((link) => (
            <Link
              key={link.label}
              href={link.href}
              className="min-h-12 border border-neutral-800 px-6 py-3 text-caption font-semibold uppercase tracking-wider text-neutral-300 transition-colors hover:border-neutral-500 hover:text-white"
            >
              {link.label}
            </Link>
          ))}
        </div>
      </DarkSection>
    </>
  );
}
