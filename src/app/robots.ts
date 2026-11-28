import type { MetadataRoute } from "next";

/**
 * robots: the public site is fully crawlable; the authenticated operator
 * console, the login and the API surface are not. Both locale sitemaps and
 * the sitemap index are registered for discovery
 * (docs/design/05_localization-architecture.md §1.4).
 */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: "*",
        allow: "/",
        disallow: ["/console", "/login", "/api"],
      },
    ],
    sitemap: [
      "https://harchsecurity.tech/sitemap.xml",
      "https://harchsecurity.tech/en/sitemap.xml",
      "https://harchsecurity.tech/fr/sitemap.xml",
    ],
  };
}
