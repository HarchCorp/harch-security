import { getTranslations } from "next-intl/server";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import type { AppHref } from "@/i18n/navigation";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "audiences.index.meta", "/audiences");
}

export default async function AudiencesPage() {
  const t = await getTranslations("audiences");
  const roles = t.raw("roles") as Array<{
    id: string;
    label: string;
    oneLine: string;
    steps: Array<{ title: string; body: string; href: AppHref; link: string }>;
  }>;

  return (
    <>
      <PageHero
        label={t("index.hero.label")}
        title={t("index.hero.title")}
        lede={t("index.hero.lede")}
        primary={{ label: t("index.hero.primary.label"), href: t("index.hero.primary.href") as AppHref }}
        secondary={{ label: t("index.hero.secondary.label"), href: t("index.hero.secondary.href") as AppHref }}
      />

      {/* Journey tiles — 12 audience sections, each with its step path */}
      <LightSection
        label={t("index.journeys.label")}
        title={t("index.journeys.title")}
        lede={t("index.journeys.lede")}
      >
        <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-3 xl:gap-8">
          {roles.map((role) => (
            <div
              key={role.id}
              id={role.id}
              className="scroll-mt-28 rounded-2xl border border-neutral-200 bg-white p-8"
            >
              <p className="text-body-lg font-bold text-neutral-950">{role.label}</p>
              <p className="mt-2 text-caption leading-relaxed text-neutral-600">{role.oneLine}</p>
              <ol className="mt-6 space-y-4">
                {role.steps.map((step, i) => (
                  <li key={step.title} className="flex gap-4">
                    <span className="font-mono text-label tracking-widest text-sky-700">
                      {String(i + 1).padStart(2, "0")}
                    </span>
                    <div>
                      <p className="text-caption font-semibold text-neutral-950">{step.title}</p>
                      <p className="mt-1 text-caption text-neutral-500">{step.body}</p>
                    </div>
                  </li>
                ))}
              </ol>
            </div>
          ))}
        </div>
      </LightSection>

      <DarkSection label={t("index.hero.label")} title={t("index.hero.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-400">
          {t("index.hero.lede")}
        </p>
      </DarkSection>
    </>
  );
}
