import type { MetadataRoute } from "next";

/**
 * Sitemap generated from the published Wave-1 pages only (28 routes × 2
 * locales, hreflang-paired). Reserved wave pages never appear until they
 * pass the publication gates (docs/research/03-information-architecture.md
 * §5): bilingual parity, honesty label, cross-links, effort register.
 */
const ORIGIN = "https://harchsecurity.com";

const PAGES: Array<{ path: string; priority: number; changefreq: "weekly" | "monthly" | "yearly" }> = [
  { path: "", priority: 1.0, changefreq: "weekly" },
  { path: "/company", priority: 0.9, changefreq: "monthly" },
  { path: "/contact", priority: 0.9, changefreq: "monthly" },
  { path: "/capabilities", priority: 0.9, changefreq: "monthly" },
  { path: "/capabilities/security-assessments", priority: 0.8, changefreq: "monthly" },
  { path: "/capabilities/vulnerability-management", priority: 0.8, changefreq: "monthly" },
  { path: "/capabilities/methodology", priority: 0.8, changefreq: "monthly" },
  { path: "/industries", priority: 0.8, changefreq: "monthly" },
  { path: "/audiences", priority: 0.8, changefreq: "monthly" },
  { path: "/platform", priority: 0.9, changefreq: "monthly" },
  { path: "/platform/architecture", priority: 0.8, changefreq: "monthly" },
  { path: "/platform/ai-workforce", priority: 0.8, changefreq: "monthly" },
  { path: "/platform/mission-management", priority: 0.8, changefreq: "monthly" },
  { path: "/platform/model-gateway", priority: 0.8, changefreq: "monthly" },
  { path: "/platform/evidence", priority: 0.8, changefreq: "monthly" },
  { path: "/platform/validation", priority: 0.8, changefreq: "monthly" },
  { path: "/platform/reporting", priority: 0.8, changefreq: "monthly" },
  { path: "/platform/operational-infrastructure", priority: 0.8, changefreq: "monthly" },
  { path: "/trust", priority: 0.7, changefreq: "monthly" },
  { path: "/trust/authorization", priority: 0.7, changefreq: "monthly" },
  { path: "/trust/human-oversight", priority: 0.7, changefreq: "monthly" },
  { path: "/trust/governance", priority: 0.7, changefreq: "monthly" },
  { path: "/trust/data-protection", priority: 0.7, changefreq: "monthly" },
  { path: "/knowledge", priority: 0.7, changefreq: "weekly" },
  { path: "/knowledge/concepts", priority: 0.6, changefreq: "monthly" },
  { path: "/legal/privacy", priority: 0.3, changefreq: "yearly" },
  { path: "/legal/terms", priority: 0.3, changefreq: "yearly" },
  { path: "/legal/cookies", priority: 0.3, changefreq: "yearly" },
];

export default function sitemap(): MetadataRoute.Sitemap {
  const lastModified = new Date();
  const entries: MetadataRoute.Sitemap = [];

  for (const page of PAGES) {
    const enUrl = page.path === "" ? ORIGIN : `${ORIGIN}${page.path}`;
    const frUrl = page.path === "" ? `${ORIGIN}/fr` : `${ORIGIN}/fr${page.path}`;
    entries.push({
      url: enUrl,
      lastModified,
      changeFrequency: page.changefreq,
      priority: page.priority,
      alternates: { languages: { en: enUrl, fr: frUrl } },
    });
    entries.push({
      url: frUrl,
      lastModified,
      changeFrequency: page.changefreq,
      priority: page.priority,
      alternates: { languages: { en: enUrl, fr: frUrl } },
    });
  }
  return entries;
}
