import type { Metadata } from "next";
import { CATALOGS } from "@/i18n/catalogs";

/**
 * Per-page metadata builder — G5 SEO gate:
 * title ≤60, description ≤155, self-referencing canonical per locale,
 * hreflang trio (en / fr / x-default→en). Identical slugs keep the
 * mapping 1:1 (docs/research/03-information-architecture.md §4).
 *
 * Reads the message catalogs directly (deterministic for static metadata
 * generation, immune to request-scoped resolution timing).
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

export function pageMetadata(
  locale: string,
  namespace: string,
  path: "" | `/${string}`,
): Metadata {
  const meta = resolveMessage(locale, namespace);
  const title = meta?.title ?? namespace;
  const description = meta?.description ?? "";
  const frPath = path === "" ? "/fr" : `/fr${path}`;
  const enPath = path === "" ? "/" : path;

  return {
    title,
    description,
    alternates: {
      canonical: locale === "fr" ? frPath : enPath,
      languages: {
        en: enPath,
        fr: frPath,
        "x-default": enPath,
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
