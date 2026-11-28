import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";

export default async function NotFound() {
  const t = await getTranslations("common.notFound");
  const tBrand = await getTranslations("common.brand");
  const tFooter = await getTranslations("common.footer");

  return (
    <section className="relative overflow-hidden bg-neutral-950 py-24 md:py-32 dk:py-40">
      <div className="relative mx-auto max-w-wide px-6 md:px-12 xl:px-24">
        <p className="font-mono text-label uppercase tracking-[0.2em] text-sky-500">
          {t("label")}
        </p>
        <h1 className="mt-8 max-w-[900px] text-h2 font-bold tracking-tight text-white md:text-h1 xl:text-display">
          {t("title")}
        </h1>
        <p className="mt-8 max-w-lede text-body-lg leading-relaxed text-neutral-400">
          {t("body")}
        </p>
        <div className="mt-10 flex flex-col gap-4 sm:flex-row">
          <Link
            href={t("ctaHref") as AppHref}
            className="inline-flex min-h-12 items-center justify-center gap-2 bg-emerald-500 px-8 text-caption font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400"
          >
            {t("cta")}
          </Link>
          <Link
            href={t("secondaryHref") as AppHref}
            className="inline-flex min-h-12 items-center justify-center gap-2 border border-white/30 px-8 text-caption font-semibold uppercase tracking-wider text-white transition-colors hover:bg-white/10"
          >
            {t("secondary")}
          </Link>
        </div>
        <p className="mt-16 border-t border-neutral-800 pt-8 font-mono text-label tracking-wide text-neutral-500">
          {tBrand("name")} · {tFooter("system")}
        </p>
      </div>
    </section>
  );
}
