import { getTranslations } from "next-intl/server";
import { getLocale } from "next-intl/server";
import { PageHero, DarkSection } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

/**
 * Shared renderer for the three legal skeleton pages (privacy, terms,
 * cookies). Every binding statement is marked [PENDING LEGAL VERIFICATION] —
 * structure and intent only.
 */
export async function LegalPage({ page }: { page: "privacy" | "terms" | "cookies" }) {
  const t = await getTranslations(`legal.${page}`);
  const tShared = await getTranslations("legal.shared");
  const locale = await getLocale();
  const sections = t.raw("sections") as Array<{ heading: string; body: string }>;
  const legalLabel = locale === "fr" ? "Légal" : "Legal";

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: legalLabel, path: "/legal/privacy" },
          { name: t("title"), path: `/legal/${page}` },
        ]}
      />
      <div className="mx-auto max-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[{ label: legalLabel, href: "/legal/privacy" }, { label: t("title") }]}
        />
      </div>

      <PageHero label={legalLabel} title={t("title")} lede={tShared("pendingTitle")} />

      {/* Pending-verification banner — aligned to the hero container gutter */}
      <div className="bg-white pt-16">
        <div className="mx-auto max-w-wide px-6 pb-12 md:px-12 xl:px-24">
          <div className="max-w-editorial">
          <div className="rounded-2xl border border-dashed border-neutral-300 bg-neutral-50 p-8">
            <p className="text-caption leading-relaxed text-neutral-600">
              {tShared("pendingBody")}
            </p>
            <p className="mt-4 font-mono text-label tracking-wide text-neutral-400">
              {tShared("lastUpdatedLabel")}: {tShared("lastUpdated")}
            </p>
          </div>
          </div>
        </div>
      </div>

      {/* Sections — editorial measure inside the site container */}
      <div className="bg-white pb-8">
        <div className="mx-auto max-w-wide px-6 md:px-12 xl:px-24">
          <div className="max-w-editorial">
            {sections.map((section) => (
              <section key={section.heading} className="border-t border-neutral-200 py-8">
                <h2 className="text-body-lg xl:text-subtitle font-bold text-neutral-950">
                  {section.heading}
                </h2>
                <p className="mt-4 text-body leading-relaxed text-neutral-600">{section.body}</p>
              </section>
            ))}
            <p className="border-t border-neutral-200 pt-8 text-caption text-neutral-500">
              {tShared("questions")}
            </p>
          </div>
        </div>
      </div>

      <DarkSection label={legalLabel} title={tShared("closingTitle")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">
          {tShared("closingLede")}
        </p>
      </DarkSection>
    </>
  );
}
