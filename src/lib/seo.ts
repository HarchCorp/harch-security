import type { Metadata } from "next";
import { CATALOGS } from "@/i18n/catalogs";
import { routing } from "@/i18n/routing";

/**
 * Per-page metadata builder — G5 SEO gate.
 *
 * Canonical architecture (binding — docs/design/03_sitemap-v1.md §4.4,
 * 05_localization-architecture.md §1.2/§1.3):
 * - title ≤ 60, description ≤ 155;
 * - self-referencing canonical per locale at /en/{slug} resp. /fr/{slug};
 * - hreflang trio: en → /en/{slug}, fr → /fr/{translated-slug},
 *   x-default → the EN page (not the negotiating root);
 * - never a cross-locale canonical.
 *
 * `path` is the canonical EN pathname key (also the next-intl pathname key);
 * the FR slug is resolved through the routing table.
 */
function resolveMessage(locale: string, namespace: string): Record<string, string> | null {
  const tree: Record<string, unknown> = CATALOGS as unknown as Record<string, unknown>;
  let node: unknown = tree[locale];
  for (const segment of namespace.split(".")) {
    if (node && typeof node === "object" && segment in (node as Record<string, unknown>)) {
      node = (node as Record<string, unknown>)[segment];
    } else {
      return null;
    }
  }
  return typeof node === "object" && node !== null ? (node as Record<string, string>) : null;
}

/** Public URL path for a canonical EN pathname key in a given locale. */
export function localePath(locale: "en" | "fr", key: string): string {
  if (key === "/") return `/${locale}`;
  const entry = (routing.pathnames as Record<string, string | Record<string, string>>)?.[key];
  const frValue =
    typeof entry === "string" ? entry : ((entry as Record<string, string> | undefined)?.fr ?? key);
  return locale === "en" ? `/en${key}` : `/fr${frValue}`;
}

/** Both public URL paths for a canonical EN pathname key (hreflang cluster). */
export function localePaths(key: string): { en: string; fr: string } {
  return { en: localePath("en", key), fr: localePath("fr", key) };
}

export function pageMetadata(
  locale: string,
  namespace: string,
  path: string,
): Metadata {
  const meta = resolveMessage(locale, namespace);
  const title = meta?.title ?? namespace;
  const description = meta?.description ?? "";

  const cluster = localePaths(path);
  const canonical = locale === "fr" ? cluster.fr : cluster.en;

  return {
    title,
    description,
    alternates: {
      canonical,
      languages: {
        en: cluster.en,
        fr: cluster.fr,
        "x-default": cluster.en,
      },
    },
    openGraph: {
      title,
      description,
      type: "website",
    },
  };
}

/** Resolve a page title directly from the catalogs (breadcrumbs, JSON-LD). */
export function pageTitle(locale: string, namespace: string): string {
  return resolveMessage(locale, namespace)?.title ?? namespace;
}
