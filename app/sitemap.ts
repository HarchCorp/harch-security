import type { MetadataRoute } from "next";
import { GUIDES, WRITING } from "@/lib/content/articles";
import { SITE } from "@/lib/site";

/* The URL set, carried 1:1 from the reference's own sitemap — not more,
   not less. /defend is deliberately absent: a preview product carries
   robots noindex, exactly as the reference leaves it out of its index. */
export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();

  const core: MetadataRoute.Sitemap = (
    [
      { url: SITE.url, changeFrequency: "weekly", priority: 1 },
      { url: `${SITE.url}/products`, changeFrequency: "weekly", priority: 0.9 },
      { url: `${SITE.url}/products/web-app-pentesting`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/products/black-box-pentest`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/products/white-box-pentest`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/products/pentest`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/products/cloud-security`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/products/pr-review`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/products/agents`, changeFrequency: "monthly", priority: 0.8 },
      { url: `${SITE.url}/attack`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/how-it-works`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/integrations`, changeFrequency: "monthly", priority: 0.8 },
      { url: `${SITE.url}/compare`, changeFrequency: "monthly", priority: 0.8 },
      { url: `${SITE.url}/security`, changeFrequency: "monthly", priority: 0.6 },
      { url: `${SITE.url}/government`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/enterprise`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/about`, changeFrequency: "monthly", priority: 0.6 },
      { url: `${SITE.url}/demo`, changeFrequency: "monthly", priority: 0.9 },
      { url: `${SITE.url}/blog`, changeFrequency: "weekly", priority: 0.8 },
      { url: `${SITE.url}/resources`, changeFrequency: "weekly", priority: 0.8 },
      { url: `${SITE.url}/privacy`, changeFrequency: "yearly", priority: 0.2 },
      { url: `${SITE.url}/terms`, changeFrequency: "yearly", priority: 0.2 },
      { url: `${SITE.url}/solutions`, changeFrequency: "monthly", priority: 0.8 },
      { url: `${SITE.url}/solutions/cloud`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/web-app`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/soc-2`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/banks`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/enterprise`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/fintech`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/healthcare`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/hipaa`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/solutions/startups`, changeFrequency: "monthly", priority: 0.7 },
      { url: `${SITE.url}/partner`, changeFrequency: "monthly", priority: 0.6 },
    ] as MetadataRoute.Sitemap
  ).map((e) => ({ ...e, lastModified: now }));

  const guides: MetadataRoute.Sitemap = GUIDES.map((a) => ({
    url: `${SITE.url}/resources/${a.slug}`,
    lastModified: new Date(a.date + "T00:00:00Z"),
    changeFrequency: "yearly",
    priority: 0.7,
  }));

  const posts: MetadataRoute.Sitemap = WRITING.map((a) => ({
    url: `${SITE.url}/blog/${a.slug}`,
    lastModified: new Date(a.date + "T00:00:00Z"),
    changeFrequency: "yearly",
    priority: 0.6,
  }));

  return [...core, ...guides, ...posts];
}
