import { getTranslations, getLocale } from "next-intl/server";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection, DarkSection, EditorialRows, HonestSplit } from "@/components/site/page-kit";
import { StatusChip, type ChipState } from "@/components/site/brand-v3";
import { RelatedRail } from "@/components/site/related-rail";
import { CATALOGS } from "@/i18n/catalogs";
import type { AppHref } from "@/i18n/navigation";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "company.meta", "/about");
}

export default async function CompanyPage() {
  const t = await getTranslations("company");
  const tChips = await getTranslations("common.chips");
  const locale = await getLocale();

  const corporate = (locale === "fr" ? CATALOGS.fr.corporate : CATALOGS.en.corporate) as Record<
    string,
    { hero: { title: string }; meta: { description: string } }
  >;
  const corporatePages = ["vision", "mission", "principles", "technology-philosophy"].map(
    (slug) => ({
      title: corporate[slug].hero.title,
      line: corporate[slug].meta.description,
      href: `/about/${slug}` as AppHref,
    }),
  );
  const routesLabel = locale === "fr" ? "L'entreprise" : "The company";
  const routesTitle =
    locale === "fr" ? "Quatre pages, une seule entreprise" : "Four pages, one company";

  const stats = t.raw("hero.stats") as Array<{ key: string; value: string; accent?: boolean }>;
  const visionRows = t.raw("vision.rows") as Array<{ num: string; title: string; body: string }>;
  const principleRows = t.raw("principles.rows") as Array<{ num: string; title: string; body: string }>;
  const docs = t.raw("record.docs") as string[];
  const adrs = t.raw("record.adrs") as string[];
  const stages = t.raw("timeline.items") as Array<{
    num: string;
    title: string;
    status: string;
    body: string;
  }>;

  return (
    <>
      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        stats={stats}
        primary={{ label: t("hero.primary.label"), href: t("hero.primary.href") as AppHref }}
        secondary={{ label: t("hero.secondary.label"), href: t("hero.secondary.href") as AppHref }}
      />

      <LightSection label={t("vision.label")} title={t("vision.title")}>
        <EditorialRows rows={visionRows} />
      </LightSection>

      <LightSection bg="neutral-50" label={routesLabel} title={routesTitle}>
        <RelatedRail items={corporatePages} />
      </LightSection>

      <LightSection bg="neutral-50" label={t("principles.label")} title={t("principles.title")} id="principles">
        <EditorialRows rows={principleRows} />
      </LightSection>

      <LightSection label={t("status.label")} title={t("status.title")}>
        <HonestSplit
          built={{ title: t("status.built.title"), items: t.raw("status.built.items") as string[] }}
          notYet={{ title: t("status.notYet.title"), items: t.raw("status.notYet.items") as string[] }}
        />
      </LightSection>

      {/* The engineering record */}
      <LightSection bg="neutral-50" label={t("record.label")} title={t("record.title")} lede={t("record.lede")} id="record">
        <div className="grid gap-6 xl:grid-cols-2 xl:gap-8">
          <div className="rounded-2xl border border-neutral-200 bg-white p-8">
            <h3 className="text-body-lg font-bold text-neutral-950">{t("record.docsTitle")}</h3>
            <ul className="mt-6 space-y-3">
              {docs.map((doc) => (
                <li key={doc} className="font-mono text-caption tracking-wide text-neutral-600">
                  {doc}
                </li>
              ))}
            </ul>
          </div>
          <div className="rounded-2xl border border-neutral-200 bg-white p-8">
            <h3 className="text-body-lg font-bold text-neutral-950">{t("record.adrTitle")}</h3>
            <ul className="mt-6 space-y-3">
              {adrs.map((adr) => (
                <li key={adr} className="font-mono text-caption tracking-wide text-neutral-600">
                  {adr}
                </li>
              ))}
            </ul>
          </div>
        </div>
        <p className="mt-8 text-caption leading-relaxed text-neutral-500">{t("record.testsLine")}</p>
      </LightSection>

      <LightSection label={t("timeline.label")} title={t("timeline.title")}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {stages.map((stage) => (
            <div
              key={stage.num}
              className={`rounded-2xl border p-8 ${
                stage.status === "implemented"
                  ? "border-neutral-200 bg-white"
                  : "border-dashed border-neutral-300 bg-white/60"
              }`}
            >
              <p className="font-mono text-label tracking-widest text-neutral-400">{stage.num}</p>
              <h3 className="mt-4 text-body-lg xl:text-subtitle font-bold text-neutral-950">
                {stage.title}
              </h3>
              <div className="mt-4">
                <StatusChip state={stage.status as ChipState} label={tChips(stage.status)} />
              </div>
              <p className="mt-4 text-caption leading-relaxed text-neutral-600">{stage.body}</p>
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
