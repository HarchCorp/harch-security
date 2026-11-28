import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { pageMetadata } from "@/lib/seo";
import { PageHero, LightSection, DarkSection } from "@/components/site/page-kit";

export async function generateMetadata({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return pageMetadata(locale, "trust.index.meta", "/trust");
}

export default async function TrustPage() {
  const t = await getTranslations("trust.index");
  const pillars = t.raw("pillars.items") as Array<{
    title: string;
    body: string;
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

      {/* Four pillars — 2x2 */}
      <LightSection label={t("pillars.label")} title={t("pillars.title")}>
        <div className="grid gap-6 md:grid-cols-2 xl:gap-8">
          {pillars.map((pillar, i) => (
            <Link
              key={pillar.title}
              href={pillar.href}
              className="group rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-400"
            >
              <p className="font-mono text-label tracking-widest text-sky-700">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="mt-4 text-body-lg xl:text-subtitle font-bold text-neutral-950 group-hover:text-sky-700">
                {pillar.title}
              </h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{pillar.body}</p>
            </Link>
          ))}
        </div>
      </LightSection>

      <DarkSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("closing.lede")}</p>
      </DarkSection>
    </>
  );
}
