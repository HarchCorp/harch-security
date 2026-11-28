import { getTranslations, getLocale } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs, StatusChip, type ChipState } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;
  return pageMetadata(locale, "resources.index.meta", "/resources");
}

export default async function ResourcesPage() {
  const t = await getTranslations("resources.index");
  const tFamily = await getTranslations("common.header.families");
  const tChips = await getTranslations("common.chips");
  const locale = await getLocale();

  const cards = t.raw("cardsItems") as Array<{
    title: string;
    body: string;
    href: AppHref;
    status: string;
    cta: string;
  }>;
  const page_title = pageTitle(locale, "resources.index.meta");

  return (
    <>
      <BreadcrumbJsonLd locale={locale} items={[{ name: page_title, path: "/resources" }]} />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: page_title }]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
      />

      <LightSection label={t("cards.label")} title={t("cards.title")}>
        <p className="mb-8 max-w-[760px] text-body leading-relaxed text-neutral-600">
          {t("cards.lede")}
        </p>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {cards.map((card) => (
            <Link
              key={card.title}
              href={card.href}
              className={`group flex h-full flex-col rounded-2xl border p-8 transition-colors ${
                card.status === "implemented"
                  ? "border-neutral-200 bg-white hover:border-neutral-400"
                  : "border-dashed border-neutral-300 bg-white/60 hover:border-neutral-400"
              }`}
            >
              <StatusChip state={card.status as ChipState} label={tChips(card.status)} />
              <h2 className="mt-6 text-body-lg font-bold text-neutral-950 group-hover:text-sky-700">
                {card.title}
              </h2>
              <p className="mt-3 grow text-caption leading-relaxed text-neutral-600">{card.body}</p>
              <p className="mt-6 font-mono text-label uppercase tracking-widest text-sky-700">
                {card.cta} →
              </p>
            </Link>
          ))}
        </div>
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[760px] text-body-lg leading-relaxed text-neutral-300">
          {t("closing.lede")}
        </p>
      </DarkSection>
    </>
  );
}
