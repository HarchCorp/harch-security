import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { StatusChip, type ChipState } from "@/components/site/brand-v3";
import { IndustryExplorer } from "@/components/site/industry-explorer";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "industries.index.meta", "/industries");
}

export default async function IndustriesPage() {
  const t = await getTranslations("industries");
  const tChips = await getTranslations("common.chips");

  const constants = t.raw("index.constant.items") as Array<{ title: string; body: string }>;
  const sectors = t.raw("sectorList") as Array<{
    id: string;
    name: string;
    line: string;
    requirements: string[];
    caps: string[];
  }>;

  const detailPages: Record<string, AppHref> = {
    "financial-services": "/industries/financial-services",
    insurance: "/industries/insurance",
    "industrial-ot": "/industries/industrial-ot",
    "saas-technology": "/industries/saas-technology",
    healthcare: "/industries/healthcare",
  };

  return (
    <>
      <PageHero
        label={t("index.hero.label")}
        title={t("index.hero.title")}
        lede={t("index.hero.lede")}
        primary={{ label: t("index.hero.primary.label"), href: t("index.hero.primary.href") as AppHref }}
        secondary={{ label: t("index.hero.secondary.label"), href: t("index.hero.secondary.href") as AppHref }}
      />

      {/* The constant — what never changes */}
      <LightSection label={t("index.constant.label")} title={t("index.constant.title")}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {constants.map((item, i) => (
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

      {/* The interactive sector map */}
      <LightSection
        label={t("explorer.label")}
        title={t("explorer.title")}
        lede={t("explorer.lede")}
      >
        <IndustryExplorer
          sectors={sectors}
          labels={{
            select: t("explorer.select"),
            detailLabel: t("explorer.detailLabel"),
            open: t("explorer.open"),
            below: t("explorer.below"),
          }}
          detailPages={detailPages}
        />
        <p className="mt-8 text-caption leading-relaxed text-neutral-500">
          {t("explorer.note")}
        </p>
      </LightSection>

      {/* The sectors — editorial ledger with anchors */}
      <LightSection
        bg="neutral-50"
        label={t("index.sectors.label")}
        title={t("index.sectors.title")}
        lede={t("index.sectors.lede")}
      >
        <div className="border-t border-neutral-200">
          {sectors.map((sector, i) => (
            <section
              key={sector.id}
              id={sector.id}
              className="scroll-mt-28 border-b border-neutral-200 py-8 md:py-10"
            >
              <div className="grid gap-4 md:grid-cols-[80px_300px_1fr] md:gap-8">
                <p className="font-mono text-label tracking-widest text-neutral-400">
                  {String(i + 1).padStart(2, "0")}
                </p>
                <h3 className="text-body-lg xl:text-subtitle font-bold text-neutral-950">
                  {detailPages[sector.id] ? (
                    <Link
                      href={detailPages[sector.id]}
                      className="group-hover:text-sky-700 underline decoration-neutral-300 underline-offset-8 hover:decoration-sky-600"
                    >
                      {sector.name} →
                    </Link>
                  ) : (
                    sector.name
                  )}
                </h3>
                <p className="text-caption xl:text-body leading-relaxed text-neutral-600">
                  {sector.line}
                </p>
              </div>
              <ul className="mt-6 grid gap-4 md:grid-cols-[380px_1fr] md:gap-8">
                <div />
                <div className="space-y-3">
                  {sector.requirements.map((req) => (
                    <li key={req} className="flex gap-3 text-caption leading-relaxed text-neutral-500">
                      <span aria-hidden="true" className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-neutral-300" />
                      {req}
                    </li>
                  ))}
                  <li className="pt-2 font-mono text-label uppercase tracking-wider text-sky-700">
                    → {sector.caps.join(" · ")}
                  </li>
                </div>
              </ul>
            </section>
          ))}
        </div>
        <p className="mt-8 text-caption leading-relaxed text-neutral-500">{t("note")}</p>
        <div className="mt-6">
          <StatusChip state="in-development" label={tChips("in-development")} />
        </div>
      </LightSection>

      <DarkSection label={t("index.closing.label")} title={t("index.closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("index.closing.lede")}</p>
      </DarkSection>
    </>
  );
}
