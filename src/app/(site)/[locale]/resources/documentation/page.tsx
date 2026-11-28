import { getTranslations, getLocale } from "next-intl/server";
import { pageMetadata, pageTitle } from "@/lib/seo";
import { PageHero, LightSection, DarkSection, EditorialRows } from "@/components/site/page-kit";
import { Breadcrumbs } from "@/components/site/brand-v3";
import { BreadcrumbJsonLd } from "@/components/site/jsonld";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;
  return pageMetadata(locale, "resources.documentation.meta", "/resources/documentation");
}

export default async function DocumentationPage() {
  const t = await getTranslations("resources.documentation");
  const tFamily = await getTranslations("common.header.families");
  const locale = await getLocale();

  const conceptRows = t.raw("concepts.rows") as Array<{
    num: string;
    title: string;
    body: string;
  }>;
  const routes = t.raw("api.routes") as Array<{ method: string; path: string; purpose: string }>;
  const principles = t.raw("principles.items") as Array<{ title: string; body: string }>;
  const page_title = pageTitle(locale, "resources.documentation.meta");

  return (
    <>
      <BreadcrumbJsonLd
        locale={locale}
        items={[
          { name: pageTitle(locale, "resources.index.meta"), path: "/resources" },
          { name: page_title, path: "/resources/documentation" },
        ]}
      />
      <div className="mx-auto max-w-wide px-6 pt-4 md:px-12 xl:px-24">
        <Breadcrumbs
          homeLabel={locale === "fr" ? "Accueil" : "Home"}
          items={[
            { label: pageTitle(locale, "resources.index.meta"), href: "/resources" },
            { label: page_title },
          ]}
        />
      </div>

      <PageHero
        label={t("hero.label")}
        title={t("hero.title")}
        lede={t("hero.lede")}
        honestyLine={t("hero.honestyLine")}
      />

      <LightSection label={t("concepts.label")} title={t("concepts.title")}>
        <p className="mb-8 max-w-[760px] text-body leading-relaxed text-neutral-600">
          {t("concepts.lede")}
        </p>
        <EditorialRows rows={conceptRows} />
      </LightSection>

      {/* the operator API surface — mono ledger */}
      <DarkSection
        label={t("api.label")}
        title={t("api.title")}
        lede={t("api.lede")}
      >
        <div className="overflow-x-auto">
          <table className="w-full border-collapse text-left">
            <thead>
              <tr className="border-b border-neutral-800">
                <th className="py-4 pr-8 font-mono text-label uppercase tracking-widest text-neutral-500">
                  Method
                </th>
                <th className="py-4 pr-8 font-mono text-label uppercase tracking-widest text-neutral-500">
                  Path
                </th>
                <th className="py-4 font-mono text-label uppercase tracking-widest text-neutral-500">
                  Purpose
                </th>
              </tr>
            </thead>
            <tbody>
              {routes.map((route) => (
                <tr key={`${route.method}${route.path}`} className="border-b border-neutral-800/60">
                  <td className="py-4 pr-8 align-top">
                    <span
                      className={`inline-block font-mono text-label uppercase tracking-wider ${
                        route.method === "GET"
                          ? "text-sky-400"
                          : "text-emerald-400"
                      }`}
                    >
                      {route.method}
                    </span>
                  </td>
                  <td className="py-4 pr-8 align-top font-mono text-caption text-neutral-200">
                    {route.path}
                  </td>
                  <td className="py-4 align-top text-caption leading-relaxed text-neutral-400">
                    {route.purpose}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="mt-8 max-w-[860px] text-caption leading-relaxed text-neutral-500">
          {t("api.note")}
        </p>
      </DarkSection>

      <LightSection bg="neutral-50" label={t("principles.label")} title={t("principles.title")}>
        <div className="grid gap-6 md:grid-cols-3 xl:gap-8">
          {principles.map((p, i) => (
            <div key={p.title} className="rounded-2xl border border-neutral-200 bg-white p-8">
              <p className="font-mono text-label tracking-widest text-sky-700">
                {String(i + 1).padStart(2, "0")}
              </p>
              <h3 className="mt-4 text-body-lg font-bold text-neutral-950">{p.title}</h3>
              <p className="mt-3 text-caption leading-relaxed text-neutral-600">{p.body}</p>
            </div>
          ))}
        </div>
      </LightSection>

      <LightSection label={t("closing.label")} title={t("closing.title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-600">
          {t("closing.lede")}
        </p>
      </LightSection>
    </>
  );
}
