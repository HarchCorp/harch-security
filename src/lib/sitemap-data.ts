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
export const ORIGIN = "https://harchsecurity.tech";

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

  /* ------------------------------------------------------------- Wave 2 */
  // A — corporate
  { key: "/about/vision", priority: 0.6, changefreq: "yearly" },
  { key: "/about/mission", priority: 0.6, changefreq: "yearly" },
  { key: "/about/principles", priority: 0.6, changefreq: "yearly" },
  { key: "/about/technology-philosophy", priority: 0.5, changefreq: "yearly" },
  // B — capability directions
  { key: "/capabilities/application-security", priority: 0.7, changefreq: "monthly" },
  { key: "/capabilities/infrastructure-cloud-security", priority: 0.7, changefreq: "monthly" },
  { key: "/capabilities/ai-security-posture", priority: 0.7, changefreq: "monthly" },
  { key: "/capabilities/engagement-lifecycle", priority: 0.7, changefreq: "monthly" },
  // C — industry framing pages
  { key: "/industries/financial-services", priority: 0.6, changefreq: "monthly" },
  { key: "/industries/insurance", priority: 0.6, changefreq: "monthly" },
  { key: "/industries/industrial-ot", priority: 0.6, changefreq: "monthly" },
  { key: "/industries/saas-technology", priority: 0.6, changefreq: "monthly" },
  { key: "/industries/healthcare", priority: 0.6, changefreq: "monthly" },
  // D — audience journeys
  { key: "/audiences/business-leaders", priority: 0.6, changefreq: "monthly" },
  { key: "/audiences/security-professionals", priority: 0.6, changefreq: "monthly" },
  { key: "/audiences/developers-engineering", priority: 0.6, changefreq: "monthly" },
  { key: "/audiences/it-directors", priority: 0.6, changefreq: "monthly" },
  // E — trust
  { key: "/trust/privacy", priority: 0.6, changefreq: "monthly" },
  { key: "/trust/evidence", priority: 0.6, changefreq: "monthly" },
  { key: "/trust/quality", priority: 0.6, changefreq: "monthly" },
  // F — concept explainers
  { key: "/insights/concepts/penetration-testing", priority: 0.6, changefreq: "monthly" },
  { key: "/insights/concepts/red-team", priority: 0.6, changefreq: "monthly" },
  { key: "/insights/concepts/vulnerability-management", priority: 0.6, changefreq: "monthly" },
  { key: "/insights/concepts/threat-modeling", priority: 0.6, changefreq: "monthly" },
  { key: "/insights/concepts/security-assessment", priority: 0.6, changefreq: "monthly" },
  { key: "/insights/concepts/attack-surface", priority: 0.6, changefreq: "monthly" },
  { key: "/insights/concepts/zero-trust", priority: 0.6, changefreq: "monthly" },
  // G — glossary
  { key: "/insights/glossary", priority: 0.7, changefreq: "weekly" },
  { key: "/insights/glossary/mission", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/finding", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/hash-verification", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/validation", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/human-in-the-loop", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/severity", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/cvss", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/false-positive", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/remediation", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/authorization", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/scope", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/engagement", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/tenant-isolation", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/role-based-access-control", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/audit-trail", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/model-gateway", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/provider-registry", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/budget-enforcement", priority: 0.5, changefreq: "monthly" },
  { key: "/insights/glossary/synthetic-data", priority: 0.5, changefreq: "monthly" },
  // H — guides index (guides themselves publish wave 3)
  { key: "/insights/guides", priority: 0.4, changefreq: "monthly" },
  // K — resources
  { key: "/resources", priority: 0.6, changefreq: "monthly" },
  { key: "/resources/documentation", priority: 0.6, changefreq: "weekly" },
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
