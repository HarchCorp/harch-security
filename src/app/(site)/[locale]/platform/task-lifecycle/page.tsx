import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.missionManagement.meta", "/platform/task-lifecycle");
}

export default async function MissionManagementPage() {
  const t = await getTranslations("platform.missionManagement");
    const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();
  const rules = t.raw("rules.items") as Array<{ title: string; body: string }>;
  const page_title = pageTitle(locale, "platform.missionManagement.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: tFamily("platform"), path: "/platform" },
          { name: page_title, path: "/platform/task-lifecycle" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: tFamily("platform"), href: "/platform" }, { label: page_title }]}
        />
      </div>

      <PageHero label={t("hero.label")} title={t("hero.title")} lede={t("hero.lede")} />

      <LightSection label={t("rules.label")} title={t("rules.title")}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {rules.map((rule, i) => (
            <div key={rule.title} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <p className="font-mono text-label tracking-widest text-sky-700">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="mt-4 text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {rule.title}
              </h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{rule.body}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-400">
          {t("lifecycleNote")}
        </p>
        <div className="mt-8">
          <Link
            href={t("cta.href") as AppHref}
            className="inline-flex min-h-12 items-center justify-center gap-2 bg-emerald-500 px-8 text-caption font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400"
          >
            {t("cta.label")}
          </Link>
        </div>
      </DarkSection>
    </>
  );
}
