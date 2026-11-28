import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.validation.meta", "/platform/validation");
}

export default async function ValidationPage() {
  const t = await getTranslations("platform.validation");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const gates = t.raw("gates.items") as Array<{ title: string; body: string }>;
  const page_title = pageTitle(locale, "platform.validation.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform"), path: "/platform" },
          { name: page_title, path: "/platform/validation" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("platform"), href: "/platform" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      {/* Three gates — editorial ledger */}
      <LightSection label={t("gates.label")} title={t("gates.title")}>
        <div className="border-t border-neutral-200">
          {gates.map((gate, i) => (
            <div
              key={gate.title}
              className="grid gap-4 border-b border-neutral-200 py-8 md:grid-cols-[80px_280px_1fr] md:gap-8"
            >
              <p className="font-mono text-label tracking-widest text-sky-700">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {gate.title}
              </h3>
              <p className="text-caption xl:text-body leading-relaxed text-neutral-600">
                {gate.body}
              </p>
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
