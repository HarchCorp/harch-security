import { localePath } from "@/lib/seo";

/**
 * Canonical sitemap inventory — the 28 published Wave-1 routes per locale.
 *
 * Source of truth: docs/design/03_sitemap-v1.csv (wave=1 rows that are
 * implemented) plus the two early wave-2 trust pages (E-06, E-07) that were
 * delivered ahead of plan. `key` is the canonical EN pathname (also the
 * next-intl pathname key); the FR URL is derived through the routing table.
 *
 * The 200-page architecture is a content roadmap; only parity-gated,
 * substance-complete pages belong in a sitemap (binding rule — never list
 * thin or placeholder pages).
 */
export const ORIGIN = "https://harchsecurity.com";

export interface SitemapEntry {
  key: string;
  priority: number;
  changefreq: "weekly" | "monthly" | "yearly";
}

export const SITEMAP_PAGES: SitemapEntry[] = [
  { key: "/", priority: 1.0, changefreq: "weekly" },
  { key: "/about", priority: 0.9, changefreq: "monthly" },
  { key: "/contact", priority: 0.9, changefreq: "monthly" },
  { key: "/capabilities", priority: 0.9, changefreq: "monthly" },
  { key: "/capabilities/security-assessments", priority: 0.8, changefreq: "monthly" },
  { key: "/capabilities/vulnerability-management", priority: 0.8, changefreq: "monthly" },
  { key: "/industries", priority: 0.8, changefreq: "monthly" },
  { key: "/audiences", priority: 0.8, changefreq: "monthly" },
  { key: "/platform", priority: 0.9, changefreq: "monthly" },
  { key: "/platform/architecture", priority: 0.8, changefreq: "monthly" },
  { key: "/platform/ai-workforce", priority: 0.8, changefreq: "monthly" },
  { key: "/platform/task-lifecycle", priority: 0.8, changefreq: "monthly" },
  { key: "/platform/model-gateway", priority: 0.8, changefreq: "monthly" },
  { key: "/platform/evidence-engine", priority: 0.8, changefreq: "monthly" },
  { key: "/platform/validation", priority: 0.8, changefreq: "monthly" },
  { key: "/platform/reporting", priority: 0.8, changefreq: "monthly" },
  { key: "/platform/security-architecture", priority: 0.8, changefreq: "monthly" },
  { key: "/trust", priority: 0.7, changefreq: "monthly" },
  { key: "/trust/methodology", priority: 0.7, changefreq: "monthly" },
  { key: "/trust/authorization", priority: 0.7, changefreq: "monthly" },
  { key: "/trust/human-oversight", priority: 0.7, changefreq: "monthly" },
  { key: "/trust/governance", priority: 0.7, changefreq: "monthly" },
  { key: "/trust/data-protection", priority: 0.7, changefreq: "monthly" },
  { key: "/insights", priority: 0.7, changefreq: "weekly" },
  { key: "/insights/concepts", priority: 0.6, changefreq: "monthly" },
  { key: "/legal/privacy", priority: 0.3, changefreq: "yearly" },
  { key: "/legal/terms", priority: 0.3, changefreq: "yearly" },
  { key: "/legal/cookies", priority: 0.3, changefreq: "yearly" },
];

export function pageUrl(locale: "en" | "fr", key: string): string {
  return `${ORIGIN}${localePath(locale, key)}`;
}

/**
 * hreflang cluster for one page pair, inlined per <url> entry
 * (docs/design/05_localization-architecture.md §1.4).
 */
export function hreflangLinks(key: string): string {
  const en = pageUrl("en", key);
  const fr = pageUrl("fr", key);
  return [
    `<xhtml:link rel="alternate" hreflang="en" href="${en}"/>`,
    `<xhtml:link rel="alternate" hreflang="fr" href="${fr}"/>`,
    `<xhtml:link rel="alternate" hreflang="x-default" href="${en}"/>`,
  ].join("");
}
