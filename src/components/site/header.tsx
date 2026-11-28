"use client";

import { useEffect, useRef, useState } from "react";
import { Link, usePathname } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { useLocale, useTranslations } from "next-intl";
import {
  ArrowRight,
  ChevronDown,
  Globe,
  Menu,
  X,
} from "lucide-react";
import type { ChipState } from "./brand-v3";

/* ------------------------------------------------------------------ types */

interface MenuItem {
  label: string;
  href: AppHref;
  status?: ChipState | null;
}
interface MenuGroup {
  label: string;
  items: MenuItem[];
}
interface MenuData {
  groups: MenuGroup[];
  promo: { title: string; line: string; cta: string; href: AppHref };
}
interface AudienceEntry {
  id: string;
  label: string;
  line: string;
}

const FAMILIES = [
  { key: "capabilities", path: "/capabilities" },
  { key: "industries", path: "/industries" },
  { key: "platform", path: "/platform" },
  { key: "audiences", path: "/audiences" },
  { key: "insights", path: "/insights" },
  { key: "resources", path: "/resources" },
] as const;

type FamilyKey = (typeof FAMILIES)[number]["key"];

/* ---------------------------------------------------------------- header */

export function SiteHeader() {
  const t = useTranslations("common.header");
  const tChips = useTranslations("common.chips");
  const tNav = useTranslations("common.brand");
  const locale = useLocale();
  const pathname = usePathname();

  const [openMenu, setOpenMenu] = useState<FamilyKey | null>(null);
  const [audienceOpen, setAudienceOpen] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [langOpen, setLangOpen] = useState(false);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const headerRef = useRef<HTMLElement | null>(null);

  const other = locale === "fr" ? "en" : "fr";

  function scheduleClose() {
    closeTimer.current = setTimeout(() => {
      setOpenMenu(null);
      setAudienceOpen(false);
    }, 120);
  }
  function cancelClose() {
    if (closeTimer.current) clearTimeout(closeTimer.current);
  }
  function openFamily(key: FamilyKey) {
    cancelClose();
    setAudienceOpen(false);
    setOpenMenu(key);
  }
  function togglePanel() {
    cancelClose();
    setOpenMenu(null);
    setAudienceOpen((v) => !v);
  }

  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (e.key === "Escape") {
        setOpenMenu(null);
        setAudienceOpen(false);
        setLangOpen(false);
        setMobileOpen(false);
      }
    }
    function onClick(e: MouseEvent) {
      if (headerRef.current && !headerRef.current.contains(e.target as Node)) {
        setOpenMenu(null);
        setAudienceOpen(false);
        setLangOpen(false);
      }
    }
    document.addEventListener("keydown", onKey);
    document.addEventListener("mousedown", onClick);
    return () => {
      document.removeEventListener("keydown", onKey);
      document.removeEventListener("mousedown", onClick);
    };
  }, []);

  const audiences = t.raw("audiencePanel.items") as AudienceEntry[];
  const menuData = (key: FamilyKey) => t.raw(`menus.${key}`) as MenuData;

  function closeAll() {
    setOpenMenu(null);
    setAudienceOpen(false);
    setMobileOpen(false);
    setLangOpen(false);
  }

  return (
    <header ref={headerRef} className="sticky top-0 z-50">
      {/* Utility bar ------------------------------------------------- */}
      <div className="bg-neutral-950">
        <div className="mx-auto flex h-9 max-w-wide items-center justify-between gap-4 px-6 md:px-12 xl:px-24">
          <p className="hidden font-mono text-label uppercase tracking-widest text-neutral-400 sm:block">
            {t("preview")}
          </p>
          <div className="flex items-center gap-6">
            <Link
              href="/contact"
              className="hidden text-label text-neutral-400 transition-colors hover:text-white sm:block"
            >
              {t("contact")}
            </Link>
            <Link
              href="/login"
              className="text-label text-neutral-400 transition-colors hover:text-white"
            >
              {t("login")}
            </Link>
          </div>
        </div>
      </div>

      {/* Primary row ------------------------------------------------- */}
      <div className="border-b border-neutral-200 bg-white/95 backdrop-blur">
        <div className="mx-auto flex h-16 max-w-wide items-center justify-between gap-6 px-6 md:px-12 xl:px-24">
          <Link href="/" className="flex shrink-0 items-center gap-3" aria-label={tNav("name")}>
            <span className="flex h-8 w-8 items-center justify-center rounded-sm bg-neutral-950 font-mono text-xs font-bold text-emerald-500">
              H
            </span>
            <span className="hidden text-caption font-semibold uppercase tracking-[0.15em] text-neutral-950 sm:block">
              {tNav("name")}
            </span>
          </Link>

          <nav className="hidden items-center gap-6 lg:flex" aria-label="Primary">
            {FAMILIES.map((family) => {
              const active = pathname.startsWith(family.path);
              return (
                <button
                  key={family.key}
                  onMouseEnter={() => openFamily(family.key)}
                  onFocus={() => openFamily(family.key)}
                  onClick={() =>
                    openMenu === family.key ? setOpenMenu(null) : openFamily(family.key)
                  }
                  aria-expanded={openMenu === family.key}
                  aria-haspopup="true"
                  className={`flex items-center gap-1 text-caption font-medium transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 ${
                    active ? "text-neutral-950" : "text-neutral-500 hover:text-neutral-950"
                  }`}
                >
                  {t(`families.${family.key}`)}
                  <ChevronDown size={14} aria-hidden="true" />
                </button>
              );
            })}
          </nav>

          <div className="flex items-center gap-2 md:gap-4">
            {/* Audience entry */}
            <button
              onClick={togglePanel}
              onMouseEnter={cancelClose}
              aria-expanded={audienceOpen}
              aria-haspopup="true"
              className="hidden items-center gap-2 border border-neutral-300 min-h-10 px-4 text-label font-medium text-neutral-700 transition-colors hover:border-neutral-400 hover:text-neutral-950 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 md:inline-flex"
            >
              {t("iam")}
              <ChevronDown size={14} aria-hidden="true" />
            </button>

            {/* Language switcher */}
            <div className="relative">
              <button
                onClick={() => setLangOpen((v) => !v)}
                aria-expanded={langOpen}
                aria-haspopup="menu"
                aria-label={t("language")}
                className="inline-flex h-10 items-center gap-2 px-2 text-neutral-500 transition-colors hover:text-neutral-950 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950"
              >
                <Globe size={16} aria-hidden="true" />
                <span className="font-mono text-label uppercase">{locale.toUpperCase()}</span>
              </button>
              {langOpen && (
                <div
                  role="menu"
                  className="absolute right-0 top-full mt-2 w-32 border border-neutral-200 bg-white p-2 shadow-md"
                >
                  {[locale, other].map((l) => (
                    <Link
                      key={l}
                      href={pathname}
                      locale={l as "en" | "fr"}
                      role="menuitem"
                      onClick={() => setLangOpen(false)}
                      className={`flex items-center gap-2 px-3 py-2 font-mono text-label uppercase tracking-widest transition-colors hover:bg-neutral-100 ${
                        l === locale ? "text-sky-700" : "text-neutral-600"
                      }`}
                    >
                      {l === locale && <span className="h-1.5 w-1.5 rounded-full bg-sky-500" />}
                      {l.toUpperCase()}
                    </Link>
                  ))}
                </div>
              )}
            </div>

            {/* Primary CTA */}
            <Link
              href="/contact"
              className="hidden inline-flex min-h-10 items-center gap-2 bg-emerald-500 px-6 text-label font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 md:inline-flex"
            >
              {t("getInTouch")}
            </Link>

            {/* Mobile trigger */}
            <button
              className="inline-flex h-10 w-10 items-center justify-center lg:hidden"
              onClick={() => setMobileOpen((v) => !v)}
              aria-expanded={mobileOpen}
              aria-label={t("menuToggle")}
            >
              {mobileOpen ? <X size={20} /> : <Menu size={20} />}
            </button>
          </div>
        </div>

        {/* Mega-menu panels ---------------------------------------- */}
        {openMenu && (
          <div
            onMouseEnter={cancelClose}
            onMouseLeave={scheduleClose}
            className="border-b border-neutral-200 bg-white shadow-md"
          >
            <div className="mx-auto max-w-wide px-6 py-12 md:px-12 xl:px-24">
              <div className="grid gap-8 md:grid-cols-2 xl:grid-cols-[1fr_1fr_360px]">
                {menuData(openMenu).groups.map((group: MenuGroup, gi: number) => (
                  <div key={group.label}>
                    <p className="font-mono text-label uppercase tracking-widest text-neutral-400">
                      {group.label}
                    </p>
                    <ul className="mt-6 space-y-4">
                      {group.items.map((item: MenuItem) => (
                        <li key={item.label}>
                          <Link
                            href={item.href}
                            onClick={closeAll}
                            className="group flex items-center justify-between gap-4 text-body text-neutral-600 transition-colors hover:text-neutral-950"
                          >
                            {item.label}
                            {item.status && (
                              <span
                                className={`shrink-0 font-mono text-[10px] uppercase tracking-wider ${
                                  item.status === "implemented"
                                    ? "text-emerald-700"
                                    : item.status === "in-development"
                                      ? "text-sky-700"
                                      : "text-neutral-400"
                                }`}
                              >
                                {tChips(item.status)}
                              </span>
                            )}
                          </Link>
                        </li>
                      ))}
                    </ul>
                    {gi === 1 && menuData(openMenu).groups.length === 1 && null}
                  </div>
                ))}
                <div className="rounded-2xl border border-neutral-200 bg-neutral-50 p-8">
                  <p className="font-mono text-label uppercase tracking-widest text-sky-700">
                    {t(`families.${openMenu}`)}
                  </p>
                  <p className="mt-4 text-body-lg font-bold text-neutral-950">
                    {menuData(openMenu).promo.title}
                  </p>
                  <p className="mt-3 text-caption text-neutral-600">
                    {menuData(openMenu).promo.line}
                  </p>
                  <Link
                    href={menuData(openMenu).promo.href}
                    onClick={closeAll}
                    className="mt-6 inline-flex items-center gap-2 text-caption font-semibold text-neutral-950 hover:text-sky-700"
                  >
                    {menuData(openMenu).promo.cta}
                    <ArrowRight size={16} aria-hidden="true" />
                  </Link>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Audience panel ------------------------------------------- */}
        {audienceOpen && (
          <div
            onMouseEnter={cancelClose}
            onMouseLeave={scheduleClose}
            className="border-b border-neutral-200 bg-white shadow-md"
          >
            <div className="mx-auto max-w-wide px-6 py-12 md:px-12 xl:px-24">
              <p className="text-label font-semibold uppercase tracking-[0.2em] text-sky-700">
                {t("iamTitle")}
              </p>
              <p className="mt-3 max-w-[560px] text-caption text-neutral-500">
                {t("iamNote")}
              </p>
              <div className="mt-8 grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
                {audiences.map((a) => (
                  <Link
                    key={a.id}
                    href={`/audiences#${a.id}` as AppHref}
                    onClick={closeAll}
                    className="group rounded-2xl border border-neutral-200 bg-white p-6 transition-colors hover:border-neutral-400"
                  >
                    <p className="text-body font-bold text-neutral-950 group-hover:text-sky-700">
                      {a.label}
                    </p>
                    <p className="mt-2 text-caption text-neutral-500">{a.line}</p>
                  </Link>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Mobile drawer ------------------------------------------------ */}
      {mobileOpen && (
        <div className="max-h-[75vh] overflow-y-auto border-b border-neutral-200 bg-white lg:hidden">
          <div className="px-6 py-8">
            <p className="font-mono text-label uppercase tracking-widest text-neutral-400">
              {t("iamTitle")}
            </p>
            <ul className="mt-4 grid gap-3">
              {audiences.slice(0, 6).map((a) => (
                <li key={a.id}>
                  <Link
                    href={`/audiences#${a.id}` as AppHref}
                    onClick={closeAll}
                    className="text-body font-medium text-neutral-700 hover:text-neutral-950"
                  >
                    {a.label}
                  </Link>
                </li>
              ))}
            </ul>
            <div className="mt-8 border-t border-neutral-200 pt-8">
              <ul className="space-y-4">
                {FAMILIES.map((family) => (
                  <li key={family.key}>
                    <Link
                      href={family.path}
                      onClick={closeAll}
                      className="text-body font-semibold text-neutral-950"
                    >
                      {t(`families.${family.key}`)}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
            <div className="mt-8 border-t border-neutral-200 pt-8">
              <Link
                href={pathname}
                locale={other as "en" | "fr"}
                onClick={closeAll}
                className="inline-flex items-center gap-2 font-mono text-label uppercase tracking-widest text-neutral-600 hover:text-neutral-950"
              >
                <Globe size={14} aria-hidden="true" />
                {other.toUpperCase()}
              </Link>
              <div className="mt-6 flex flex-col gap-4">
                <Link
                  href="/contact"
                  onClick={closeAll}
                  className="inline-flex min-h-12 items-center justify-center bg-emerald-500 px-8 text-label font-semibold uppercase tracking-wider text-white"
                >
                  {t("getInTouch")}
                </Link>
                <Link
                  href="/login"
                  onClick={closeAll}
                  className="inline-flex min-h-12 items-center justify-center border border-neutral-300 px-8 text-label font-semibold uppercase tracking-wider text-neutral-950"
                >
                  {t("login")}
                </Link>
              </div>
            </div>
          </div>
        </div>
      )}
    </header>
  );
}
