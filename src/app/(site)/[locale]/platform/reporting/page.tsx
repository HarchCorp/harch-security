import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.reporting.meta", "/platform/reporting");
}

export default async function ReportingPage() {
  const t = await getTranslations("platform.reporting");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const anatomy = t.raw("anatomy.items") as Array<{ title: string; body: string }>;
  const page_title = pageTitle(locale, "platform.reporting.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform"), path: "/platform" },
          { name: page_title, path: "/platform/reporting" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("platform"), href: "/platform" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      {/* Anatomy of a finalized report — 2x2 */}
      <LightSection label={t("anatomy.label")} title={t("anatomy.title")}>
        <div className="grid gap-6 md:grid-cols-2 xl:gap-8">
          {anatomy.map((item, i) => (
            <div key={item.title} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <p className="font-mono text-label tracking-widest text-sky-700">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="mt-4 text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {item.title}
              </h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{item.body}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("closing.lede")}</p>
      </DarkSection>
    </>
  );
}
