import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { StatusChip, type ChipState } from "@/components/site/brand-v3";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "knowledge.index.meta", "/insights");
}

export default async function KnowledgePage() {
  const t = await getTranslations("knowledge.index");
  const tChips = await getTranslations("common.chips");
  const lanes = t.raw("lanes.items") as Array<{
    title: string;
    status: string;
    line: string;
    href: AppHref;
  }>;

  return (
    <>
      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        primary={{ label: t("hero.primary.label"), href: t("hero.primary.href") as AppHref }}
        secondary={{ label: t("hero.secondary.label"), href: t("hero.secondary.href") as AppHref }}
      />

      {/* Three lanes */}
      <LightSection label={t("lanes.label")} title={t("lanes.title")}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {lanes.map((lane) => (
            <div
              key={lane.title}
              id={lane.title.toLowerCase().includes("gloss") ? "glossary" : lane.title.toLowerCase().includes("research") ? "research" : undefined}
              className={`scroll-mt-28 rounded-2xl border p-8 ${
                lane.status === "long-term"
                  ? "border-dashed border-neutral-300 bg-white/60"
                  : "border-neutral-200 bg-white"
              }`}
            >
              <StatusChip state={lane.status as ChipState} label={tChips(lane.status)} />
              <h3 className="mt-6 text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {lane.title}
              </h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{lane.line}</p>
              {lane.status !== "long-term" && (
                <Link
                  href={lane.href}
                  className="mt-6 inline-flex items-center gap-2 font-mono text-label uppercase tracking-widest text-sky-700 hover:text-neutral-950"
                >
                  →
                </Link>
              )}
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
