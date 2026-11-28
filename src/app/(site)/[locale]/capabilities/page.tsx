import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { CapabilityExplorer } from "@/components/site/capability-explorer";
import { StatusChip, type ChipState } from "@/components/site/brand-v3";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "capabilities.index.meta", "/capabilities");
}

export default async function CapabilitiesPage() {
  const t = await getTranslations("capabilities");
  const tChips = await getTranslations("common.chips");

  const stats = t.raw("index.hero.stats") as Array<{ key: string; value: string; accent?: boolean }>;
  const appSec = t.raw("directionsDetail.applicationSecurity") as { title: string; status: string; body: string; substrate: string };
  const infraSec = t.raw("directionsDetail.infrastructureCloud") as { title: string; status: string; body: string; substrate: string };
  const aiSec = t.raw("directionsDetail.aiSecurityPosture") as { title: string; status: string; body: string; substrate: string };
  const prepBlocks = [appSec, infraSec, aiSec];

  return (
    <>
      <PageHero
        label={t("index.hero.label")}
        title={t("index.hero.title")}
        lede={t("index.hero.lede")}
        stats={stats}
        primary={{ label: t("index.hero.primary.label"), href: t("index.hero.primary.href") as AppHref }}
        secondary={{ label: t("index.hero.secondary.label"), href: t("index.hero.secondary.href") as AppHref }}
      />

      {/* Capability Explorer */}
      <LightSection
        label={t("index.explorerSection.label")}
        title={t("index.explorerSection.title")}
        lede={t("index.explorerSection.lede")}
        id="explorer"
      >
        <CapabilityExplorer />
      </LightSection>

      {/* Directions in preparation */}
      <LightSection
        bg="neutral-50"
        label={t("index.directions.label")}
        title={t("index.directions.title")}
        lede={t("index.directions.lede")}
      >
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {prepBlocks.map((block, i) => (
            <div
              key={block.title}
              id={
                i === 0
                  ? "application-security"
                  : i === 1
                    ? "infrastructure-cloud"
                    : "ai-security-posture"
              }
              className="rounded-2xl border border-dashed border-neutral-300 bg-white p-8 scroll-mt-24"
            >
              <StatusChip state={block.status as ChipState} label={tChips("in-development")} />
              <h3 className="mt-6 text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {block.title}
              </h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{block.body}</p>
              <p className="mt-6 border-t border-neutral-200 pt-4 font-mono text-label tracking-wide text-neutral-500">
                {block.substrate}
              </p>
            </div>
          ))}
        </div>
      </LightSection>

      {/* Methodology */}
      <DarkSection
        label={t("index.methodologySection.label")}
        title={t("index.methodologySection.title")}
        lede={t("index.methodologySection.lede")}
      >
        <div className="flex flex-col gap-4 sm:flex-row">
          <Link
            href={t("index.methodologySection.cta.href") as AppHref}
            className="inline-flex min-h-12 items-center justify-center gap-2 bg-emerald-500 px-8 text-caption font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400"
          >
            {t("index.methodologySection.cta.label")}
          </Link>
          <Link
            href="/platform"
            className="inline-flex min-h-12 items-center justify-center gap-2 border border-white/30 px-8 text-caption font-semibold uppercase tracking-wider text-white transition-colors hover:bg-white/10"
          >
            {t("index.hero.secondary.label")}
          </Link>
        </div>
      </DarkSection>
    </>
  );
}
