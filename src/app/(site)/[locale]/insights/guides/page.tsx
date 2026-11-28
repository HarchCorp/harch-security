import { getTranslations, getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";
import type { AppHref } from "@/i18n/navigation";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;
  return pageMetadata(locale, "knowledge.guides.meta", "/insights/guides");
}

export default async function GuidesPage() {
  const t = await getTranslations("knowledge.guides");
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const planned = t.raw("planned.items") as string[];
  const page_title = pageTitle(locale, "knowledge.guides.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("insights"), path: "/insights" },
          { name: page_title, path: "/insights/guides" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("insights"), href: "/insights" as AppHref }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      <LightSection label={t("planned.label")} title={t("planned.title")}>
        <p className="max-w-[760px] text-body leading-relaxed text-neutral-600">
          {t("planned.note")}
        </p>
        <ul className="mt-8 grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {planned.map((item) => (
            <li
              key={item}
              className="rounded-2xl border border-dashed border-neutral-300 bg-white p-6 text-body font-medium text-neutral-600"
            >
              {item}
            </li>
          ))}
        </ul>
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[760px] text-body-lg leading-relaxed text-neutral-300">
          {t("closing.lede")}
        </p>
      </DarkSection>
    </>
  );
}
