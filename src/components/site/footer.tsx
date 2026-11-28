"use client";

import { Link, usePathname } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { useLocale, useTranslations } from "next-intl";

interface FooterLink {
  label: string;
  href: AppHref;
  note?: string;
}
interface FooterGroup {
  label: string;
  links: FooterLink[];
}

export function SiteFooter() {
  const t = useTranslations("common.footer");
  const tNav = useTranslations("common.brand");
  const locale = useLocale();
  const other = locale === "fr" ? "en" : "fr";
  const pathname = usePathname();
  const groups = t.raw("groups") as FooterGroup[];

  return (
    <footer className="border-t border-neutral-800 bg-neutral-950">
      <div className="mx-auto max-w-wide px-6 py-12 md:px-12 md:py-16 xl:px-24 xl:py-24">
        <div className="grid gap-12 xl:grid-cols-[minmax(0,5fr)_minmax(0,11fr)] xl:gap-8">
          {/* Brand block */}
          <div>
            <div className="flex items-center gap-3">
              <span className="flex h-8 w-8 items-center justify-center rounded-sm bg-white font-mono text-xs font-bold text-emerald-500">
                H
              </span>
              <span className="text-caption font-semibold uppercase tracking-[0.15em] text-white">
                {tNav("name")}
              </span>
            </div>
            <p className="mt-4 max-w-sm text-caption leading-relaxed text-neutral-400">
              {t("about")}
            </p>
            <p className="mt-6 font-mono text-label tracking-wide text-neutral-500">
              {t("originLine")}
            </p>
          </div>

          {/* Sitemap groups */}
          <nav aria-label="Footer" className="grid gap-8 sm:grid-cols-2 xl:grid-cols-4">
            {groups.map((group) => (
              <div key={group.label}>
                <p className="font-mono text-label uppercase tracking-widest text-neutral-500">
                  {group.label}
                </p>
                <ul className="mt-4 space-y-3">
                  {group.links.map((link) => (
                    <li key={link.label}>
                      <Link
                        href={link.href}
                        className="text-caption text-neutral-400 transition-colors hover:text-white"
                      >
                        {link.label}
                        {link.note && (
                          <span className="ml-2 font-mono text-[10px] uppercase tracking-wider text-neutral-600">
                            {link.note}
                          </span>
                        )}
                      </Link>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </nav>
        </div>
      </div>

      {/* Bottom bar */}
      <div className="border-t border-neutral-900">
        <div className="mx-auto flex max-w-wide flex-col gap-4 px-6 py-6 text-label text-neutral-400 md:flex-row md:items-center md:justify-between md:px-12 xl:px-24">
          <p className="max-w-xl leading-relaxed">{t("honesty")}</p>
          <div className="flex items-center gap-6">
            <Link
              href={pathname}
              locale={other as "en" | "fr"}
              className="font-mono text-label uppercase tracking-widest text-neutral-400 transition-colors hover:text-white"
              aria-label={t("languageSwitch")}
            >
              {other.toUpperCase()}
            </Link>
            <a
              href="https://github.com/HarchCorp"
              target="_blank"
              rel="noreferrer"
              className="text-neutral-400 transition-colors hover:text-white"
            >
              ← {t("backToCorp")}
            </a>
            <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-500">
              {t("system")}
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
}
