import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { MissionStage } from "@/components/site/mission-stage";
import { StatusChip } from "@/components/site/brand-v3";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "platform.index.meta", "/platform");
}

export default async function PlatformPage() {
  const t = await getTranslations("platform.index");
  const tChips = await getTranslations("common.chips");

  const stats = t.raw("hero.stats") as Array<{ key: string; value: string; accent?: boolean }>;
  const modules = t.raw("modules.items") as Array<{ title: string; line: string; href: AppHref }>;

  return (
    <>
      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.statusNote")}
        stats={stats}
        primary={{ label: t("hero.primary.label"), href: t("hero.primary.href") as AppHref }}
        secondary={{ label: t("hero.secondary.label"), href: t("hero.secondary.href") as AppHref }}
      />

      {/* The Tesla stage — the pipeline story */}
      <DarkSection label={t("modules.label")} title={t("hero.title")}>
        <MissionStage namespace="platform" />
      </DarkSection>

      {/* The nine subsystems */}
      <LightSection label={t("modules.label")} title={t("modules.title")} lede={t("modules.lede")}>
        <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4 xl:gap-8">
          {modules.map((mod) => (
            <Link
              key={mod.title}
              href={mod.href}
              className="group rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-400"
            >
              <h3 className="text-body-lg font-bold text-neutral-950 group-hover:text-sky-700">
                {mod.title}
              </h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{mod.line}</p>
              <div className="mt-6">
                <StatusChip state="implemented" label={tChips("implemented")} />
              </div>
            </Link>
          ))}
        </div>
      </LightSection>

      <LightSection bg="neutral-50" label={t("hero.label")} title={t("hero.primary.label")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-600">{t("hero.lede")}</p>
      </LightSection>
    </>
  );
}
