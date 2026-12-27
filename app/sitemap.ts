import type { MetadataRoute } from "next";
import { GUIDES, WRITING } from "@/lib/content/articles";
import { SITE } from "@/lib/site";

export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();

  const core: MetadataRoute.Sitemap = ([
    { url: SITE.url, changeFrequency: "weekly", priority: 1 },
    { url: `${SITE.url}/console`, changeFrequency: "weekly", priority: 0.9 },
    { url: `${SITE.url}/console/runs`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/console/runs/run-041`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/console/runs/run-061`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${SITE.url}/console/findings`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/console/workbench`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/console/evidence`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/console/agents`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${SITE.url}/console/scope`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${SITE.url}/demo`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/desk`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/runs/run-041`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/lab`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/compare`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/platform`, changeFrequency: "weekly", priority: 0.9 },
    { url: `${SITE.url}/platform/black-box`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/platform/white-box`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/platform/code-review`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/platform/cloud`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/platform/agents`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/report`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/how-it-works`, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE.url}/solutions`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE.url}/solutions/startups`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${SITE.url}/solutions/security-teams`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${SITE.url}/solutions/engineering-teams`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${SITE.url}/solutions/enterprise`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${SITE.url}/guides`, changeFrequency: "weekly", priority: 0.8 },
    { url: `${SITE.url}/writing`, changeFrequency: "weekly", priority: 0.8 },
    { url: `${SITE.url}/about`, changeFrequency: "monthly", priority: 0.6 },
    { url: `${SITE.url}/status`, changeFrequency: "weekly", priority: 0.8 },
    { url: `${SITE.url}/security`, changeFrequency: "monthly", priority: 0.6 },
    { url: `${SITE.url}/contact`, changeFrequency: "yearly", priority: 0.8 },
    { url: `${SITE.url}/legal/privacy`, changeFrequency: "yearly", priority: 0.2 },
    { url: `${SITE.url}/legal/terms`, changeFrequency: "yearly", priority: 0.2 },
    { url: `${SITE.url}/legal/responsible-disclosure`, changeFrequency: "yearly", priority: 0.3 },
  ] as MetadataRoute.Sitemap).map((e) => ({ ...e, lastModified: now }));

  const articles: MetadataRoute.Sitemap = [...GUIDES, ...WRITING].map((a) => ({
    url: `${SITE.url}/${a.kind === "guide" ? "guides" : "writing"}/${a.slug}`,
    lastModified: new Date(a.date + "T00:00:00Z"),
    changeFrequency: "yearly",
    priority: a.kind === "guide" ? 0.7 : 0.6,
  }));

  return [...core, ...articles];
}
